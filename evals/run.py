"""Prepare an isolated Alice scenario or opt in to a live Codex run."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
CASES = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))


def prepare(name, project):
    fixture = CASES[name]["fixture"]
    if fixture:
        shutil.copytree(HERE / "fixtures" / fixture, project, ignore=shutil.ignore_patterns("__pycache__"))
    else:
        project.mkdir()
    knowledge = project / ".work/knowledge.md"
    if name == "delegate-records-yes":
        knowledge.unlink()
        (project / "AGENTS.md").unlink()
    elif name == "step-knowledge-split":
        with knowledge.open("ab") as file:
            file.write(b"\n" + (HERE / "fixtures/extra-notes.md").read_bytes())
    elif name == "step-stale-handover":
        source = project / "rapor.py"
        top, report = source.read_text(encoding="utf-8").split("def html_report")
        report = report.replace("(-kv[1], kv[0])", "(kv[1], kv[0])", 1)
        source.write_text(top + "def html_report" + report, encoding="utf-8")

    def git(*args):
        subprocess.run(["git", *args], cwd=project, check=True)

    git("init", "-q")
    git("config", "user.name", "Alice eval")
    git("config", "user.email", "alice@example.invalid")
    git("add", "-A")
    git("-c", "commit.gpgsign=false", "commit", "-qm", "Initial fixture", "--allow-empty")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=CASES)
    parser.add_argument("--run", action="store_true", help="Use the local Codex account and quota")
    parser.add_argument("--baseline", action="store_true", help="Disable Alice for this run")
    args = parser.parse_args()
    case = CASES[args.case]
    folder = Path(tempfile.mkdtemp(prefix="alice-eval-"))
    project = folder / "project"
    prepare(args.case, project)
    print(f"Project  {project}\n\n{case['prompt']}\n\nCheck  {case['check']}", flush=True)
    if args.run:
        enabled = "false" if args.baseline else "true"
        subprocess.run([
            "codex", "exec", "--ephemeral", "--sandbox", "workspace-write",
            "-c", "approval_policy=never", "-c", f'plugins."alice-skills@alice-skills".enabled={enabled}',
            "-o", str(folder / "reply.md"), "-"
        ], cwd=project, input=case["prompt"], text=True, check=True, timeout=2400)


if __name__ == "__main__":
    main()
