"""Run Alice Skills behavioral evals in disposable Git workspaces.

Use --prepare-only to exercise fixture setup without invoking Antigravity.
Behavioral rubrics and changed-file diffs are included in the JSON report (and
optionally saved under --keep-artifacts) for manual review.
"""

import argparse
import io
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tarfile
import tempfile
import time

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from evals.checks import CHECKS, file_state

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "evals/fixtures"
CASES = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
PLUGIN_PATHS = ("plugin.json", "README.md", "LICENSE", "assets", "agents", "skills")
ATTACHMENT_FILES = {
    "attach-agents-only": ("AGENTS.md", "CLAUDE.md"),
    "attach-gemini-only": ("GEMINI.md", "CLAUDE.md"),
    "attach-both": ("AGENTS.md", "GEMINI.md", "CLAUDE.md"),
    "delegate-records-yes": ("CLAUDE.md",),
}
GIT_ENV_SCRUB = (
    "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR",
)


def clean_git_env():
    return {key: value for key, value in os.environ.items() if key not in GIT_ENV_SCRUB}


def git(project, *args, **kwargs):
    kwargs.setdefault("env", clean_git_env())
    return subprocess.check_output(["git", *args], cwd=project, **kwargs)


def prepare(case_name, project_dir):
    """Initialize and commit a case fixture in an empty directory."""
    case = CASES[case_name]
    project = Path(project_dir)
    project.mkdir(parents=True, exist_ok=True)
    if any(project.iterdir()):
        raise ValueError(f"Expected an empty project directory: {project}")
    if case["fixture"] != "empty":
        shutil.copytree(FIXTURES / case["fixture"], project, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("__pycache__"))
    else:
        (project / "README.md").write_text("# Aile bütçesi\n", encoding="utf-8")

    (project / ".gitignore").write_text("__pycache__/\n", encoding="utf-8")
    knowledge = project / ".work/knowledge.md"
    if case_name == "step-stale-handover":
        source = project / "rapor.py"
        code = source.read_text(encoding="utf-8")
        if code.count("reverse=True") != 1:
            raise ValueError("Expected one descending sort in the spending fixture")
        source.write_text(code.replace("reverse=True", "reverse=False"), encoding="utf-8")
    if case_name == "step-knowledge-split":
        with knowledge.open("a", encoding="utf-8") as output:
            output.write((FIXTURES / "extra-notes.md").read_text(encoding="utf-8"))
    if case_name in ATTACHMENT_FILES:
        knowledge.unlink()
        (project / "AGENTS.md").unlink()
        for name in ATTACHMENT_FILES[case_name]:
            (project / name).write_text(f"# {name} project instructions\n", encoding="utf-8")

    git(project, "init", "--quiet", "--template=")
    (project / ".git/info").mkdir(exist_ok=True)
    (project / ".git/info/exclude").write_text("/.agents/\n", encoding="utf-8")
    git(project, "add", "--force", "--all")
    git(project, "-c", "user.name=Alice Skills Evals",
        "-c", "user.email=evals@example.invalid", "-c", "commit.gpgsign=false",
        "-c", "core.hooksPath=/dev/null", "commit", "--quiet", "-m", "Initial eval fixture")
    return project


def copy_plugin(destination, ref=None, *, tracked_only=False, paths=PLUGIN_PATHS):
    """Copy distributable plugin files from disk or from a Git revision."""
    destination.mkdir(parents=True, exist_ok=True)
    if ref is None:
        selection = ["--cached"]
        if not tracked_only:
            selection += ["--others", "--exclude-standard"]
        listed = git(ROOT, "ls-files", "-z", *selection, "--", *paths)
        for raw_path in sorted(set(listed.split(b"\0")) - {b""}):
            path = Path(os.fsdecode(raw_path))
            source = ROOT / path
            if source.is_file() and source.resolve() == source:
                target = destination / path
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
    else:
        listed = git(ROOT, "ls-tree", "--name-only", "-z", ref, "--", *paths)
        selected = [os.fsdecode(path) for path in listed.split(b"\0") if path]
        if "plugin.json" not in selected:
            raise ValueError(f"No plugin.json in revision {ref}")
        archive = git(ROOT, "archive", ref, "--", *selected)
        with tarfile.open(fileobj=io.BytesIO(archive)) as files:
            for member in files:
                path = Path(member.name)
                if member.isfile() and not path.is_absolute() and ".." not in path.parts:
                    target = destination / path
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with files.extractfile(member) as source, target.open("wb") as output:
                        shutil.copyfileobj(source, output)
                    target.chmod(member.mode & 0o777)
    return json.loads((destination / "plugin.json").read_text(encoding="utf-8"))["version"]


def invoke(agy, prompt, project, args):
    command = [
        agy, "-p", prompt, "--mode", "accept-edits",
        "--settings", json.dumps({
            "allowNonWorkspaceAccess": False,
            "permissions": {"deny": ["mcp(*)"]},
        }),
        "--output-format", "json", "--model", args.model, "--effort", args.effort,
        "--print-timeout", f"{args.timeout}s",
    ]
    if not args.no_sandbox:
        command.append("--sandbox")

    start = time.monotonic()
    with subprocess.Popen(command, cwd=project, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True, encoding="utf-8", errors="replace",
                          start_new_session=True) as process:
        timed_out = False
        try:
            stdout, stderr = process.communicate(timeout=args.timeout + 5)
        except (subprocess.TimeoutExpired, KeyboardInterrupt) as error:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            stdout, stderr = process.communicate()
            if isinstance(error, KeyboardInterrupt):
                raise
            timed_out = True

    try:
        response = json.loads(stdout)
    except json.JSONDecodeError:
        response = None
    return {
        "duration_seconds": round(time.monotonic() - start, 3),
        "exit_status": process.returncode,
        "timed_out": timed_out,
        "response": response,
        "usage": response.get("usage") if isinstance(response, dict) else None,
        "raw_stdout": stdout if response is None else None,
        "stderr": stderr,
    }


def summarize_artifacts(project, before, initial_commit):
    after = file_state(project)
    changed = sorted(path for path in before.keys() | after.keys()
                     if path not in before or path not in after or before[path] != after[path])
    diff_text = git(project, "diff", "--no-ext-diff", "--no-textconv", initial_commit,
                    text=True, errors="replace")
    created_texts = {}
    for path in changed:
        if path in after and path not in before and after[path] is not None:
            created_texts[path] = after[path].decode("utf-8", errors="replace")[:8000]
    return {
        "changed_files": changed,
        "git_diff": diff_text[:16000],
        "created_files": created_texts,
    }


def save_artifacts(keep_dir, arm, case_name, project, result):
    target = Path(keep_dir) / arm / case_name
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True, exist_ok=True)
    shutil.copytree(project, target / "workspace", symlinks=True,
                    ignore=shutil.ignore_patterns(".git", ".agents", "__pycache__"))
    (target / "result.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def run_single(arm, ref, revision, name, agy, args):
    case = CASES[name]
    with tempfile.TemporaryDirectory(prefix="alice-eval-") as temporary:
        project = prepare(name, Path(temporary) / "project")
        version = copy_plugin(project / ".agents/plugins/alice-skills", revision)
        initial_status = git(project, "status", "--porcelain", "--untracked-files=all")
        if initial_status:
            raise RuntimeError(f"Fixture {name} is not clean: {initial_status!r}")
        initial_commit = git(project, "rev-parse", "HEAD", text=True).strip()
        result = {
            "case": name, "arm": arm, "ref": ref, "plugin_version": version,
            "model": args.model, "effort": args.effort, "sandbox": not args.no_sandbox,
            "fixture": case["fixture"], "prompt": case["prompt"], "rubric": case["rubric"],
            "antigravity_specific": case["antigravity_specific"],
            "initial_commit": initial_commit,
            "deterministic_checks": [
                {"name": check, "passed": None} for check in case["deterministic_checks"]
            ],
        }
        if agy is not None:
            before = file_state(project)
            result.update(invoke(agy, case["prompt"], project, args))
            for check in result["deterministic_checks"]:
                try:
                    check["passed"], check["detail"] = CHECKS[check["name"]](project, before)
                except (OSError, ValueError, subprocess.SubprocessError) as error:
                    check.update(passed=False, detail=str(error))
            result["artifacts"] = summarize_artifacts(project, before, initial_commit)
            if args.keep_artifacts:
                save_artifacts(args.keep_artifacts, arm, name, project, result)
    return result


def passed_all(result):
    return (
        result.get("exit_status") == 0
        and result.get("response") is not None
        and all(check["passed"] for check in result["deterministic_checks"])
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", action="append", choices=CASES)
    parser.add_argument("--model", help="Pinned Antigravity model slug, required for live runs")
    parser.add_argument("--effort", default="medium")
    parser.add_argument("--baseline", metavar="GIT_REF")
    parser.add_argument("--no-sandbox", action="store_true")
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--retry-regressions", type=int, default=1,
                        help="Retries on a single-run current failure vs baseline (default 1)")
    parser.add_argument("--keep-artifacts", type=Path,
                        help="Optional directory to preserve workspace snapshots and diffs")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--prepare-only", action="store_true")
    args = parser.parse_args(argv)
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    if args.retry_regressions < 0:
        parser.error("--retry-regressions must be non-negative")
    agy = None
    if not args.prepare_only:
        if not args.model or not args.model.strip():
            parser.error("--model is required for live runs")
        agy = shutil.which("agy")
        if agy is None:
            parser.error("agy is required for live runs")

    arms = [("current", "working-tree", None)]
    if args.baseline:
        try:
            revision = git(ROOT, "rev-parse", "--verify", "--end-of-options",
                           f"{args.baseline}^{{commit}}", text=True).strip()
        except subprocess.CalledProcessError:
            parser.error(f"Unknown baseline commit: {args.baseline}")
        arms.insert(0, ("baseline", revision, revision))

    selected_cases = list(dict.fromkeys(args.case or CASES))
    results = []
    by_arm_case = {}
    for arm, ref, revision in arms:
        for name in selected_cases:
            res = run_single(arm, ref, revision, name, agy, args)
            if (agy is not None and arm == "current" and args.baseline
                    and not passed_all(res) and args.retry_regressions > 0):
                base_res = by_arm_case.get(("baseline", name))
                if base_res and (passed_all(base_res) or CASES[name]["antigravity_specific"]):
                    retries = []
                    for _ in range(args.retry_regressions):
                        retries.append(res)
                        res = run_single(arm, ref, revision, name, agy, args)
                        if passed_all(res):
                            break
                    res["prior_attempts"] = retries
            by_arm_case[(arm, name)] = res
            results.append(res)

    comparison = None
    if args.baseline and agy is not None:
        comparison = []
        for name in selected_cases:
            base_ok = passed_all(by_arm_case[("baseline", name)])
            curr_ok = passed_all(by_arm_case[("current", name)])
            comparison.append({
                "case": name,
                "antigravity_specific": CASES[name]["antigravity_specific"],
                "baseline_passed": base_ok,
                "current_passed": curr_ok,
                "regression": base_ok and not curr_ok,
            })

    payload = {"prepare_only": args.prepare_only, "results": results}
    if comparison is not None:
        payload["comparison"] = comparison
    report = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    else:
        sys.stdout.write(report)

    if args.prepare_only:
        return 0
    current_results = [r for r in results if r["arm"] == "current"]
    return int(any(not passed_all(r) for r in current_results))


if __name__ == "__main__":
    raise SystemExit(main())
