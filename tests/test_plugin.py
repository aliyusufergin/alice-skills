"""Offline checks for the plugin, snapshot helper, and eval fixtures."""

from collections import Counter
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import unquote, urlsplit

from evals import checks
from evals.run import CASES, FIXTURES, PLUGIN_PATHS, ROOT, copy_plugin, git, main, prepare

SKILLS = {"ask-alice", "clarify", "delegate", "spec", "steer", "step", "survey"}
SKILL_PATHS = sorted((ROOT / "skills").glob("*/SKILL.md"))
AGENT = ROOT / "agents/spec-checker.md"
SNAPSHOT = ROOT / "skills/delegate/scripts/snapshot.py"
ALLOWED_KEYS = {"name", "description", "disable-slash-command",
                "disable-model-invocation", "license", "compatibility"}
LINK = re.compile(r"\[[^\]\n]*\]\(\s*(<[^>\n]+>|(?:[^\s()]|\([^()\n]*\))+)"
                  r"(?:\s+[\"'][^\"'\n]*[\"'])?\s*\)")


def scalar(value):
    """Read the scalar and inline list forms used by the bundled frontmatter."""
    if value in {"true", "false"}:
        return value == "true"
    if value.startswith('"'):
        result = json.loads(value)
        if not isinstance(result, str):
            raise ValueError("Expected quoted string")
        return result
    if value.startswith("'"):
        if not re.fullmatch(r"'(?:[^']|'')*'", value):
            raise ValueError(f"Invalid single quoted scalar: {value}")
        return value[1:-1].replace("''", "'")
    if value.startswith("[") and value.endswith("]"):
        return [scalar(item.strip()) for item in value[1:-1].split(",")] if value[1:-1].strip() else []
    if not value or value[0] in "@`&*!|>%[]{},:#" or re.search(r":(?:\s|$)", value):
        raise ValueError(f"Unsupported frontmatter scalar: {value}")
    return value


def frontmatter(path):
    """Read the plugin's flat YAML subset, rejecting malformed fields."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError(f"Missing frontmatter delimiters in {path}")
    fields = {}
    key = None
    for line in lines[1:lines.index("---", 1)]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.fullmatch(r"([A-Za-z][\w-]*):(?: +(.+))?", line)
        if match:
            key, value = match.groups()
            if key in fields:
                raise ValueError(f"Duplicate frontmatter field: {key}")
            fields[key] = (value or "", [])
        elif key and line.startswith("  ") and not line.startswith("  \t"):
            fields[key][1].append(line)
        else:
            raise ValueError(f"Invalid frontmatter line: {line}")

    parsed = {}
    for key, (value, continuations) in fields.items():
        indents = {len(line) - len(line.lstrip(" ")) for line in continuations}
        if len(indents) > 1:
            raise ValueError(f"Inconsistent indentation for {key}")
        if not value and continuations:
            if any(not line.lstrip().startswith("- ") for line in continuations):
                raise ValueError(f"Expected list for {key}")
            parsed[key] = [scalar(line.lstrip()[2:].strip()) for line in continuations]
        elif value in {">", ">-", ">+", "|", "|-", "|+"} and continuations:
            separator = " " if value.startswith(">") else "\n"
            parsed[key] = separator.join(line.strip() for line in continuations)
        else:
            parsed[key] = scalar(" ".join([value, *(line.strip() for line in continuations)]))
    return parsed


class PluginTests(unittest.TestCase):
    def test_manifest(self):
        manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "alice-skills")
        self.assertEqual(manifest["logo"], "assets/logo.svg")
        self.assertTrue((ROOT / manifest["logo"]).is_file())
        self.assertIsInstance(manifest["version"], str)
        self.assertTrue(manifest["version"].strip())
        prompts = manifest["suggestedPrompts"]
        self.assertIsInstance(prompts, list)
        self.assertIn(len(prompts), range(1, 4))
        for prompt in prompts:
            self.assertIsInstance(prompt, str)
            self.assertTrue(prompt.strip())

    def test_exact_skill_directories_and_frontmatter(self):
        self.assertEqual({path.name for path in (ROOT / "skills").iterdir() if path.is_dir()}, SKILLS)
        self.assertEqual({path.parent.name for path in SKILL_PATHS}, SKILLS)
        flags = {"spec": {"disable-model-invocation"}, "delegate": {"disable-slash-command"}}
        for path in SKILL_PATHS:
            with self.subTest(skill=path.parent.name):
                fields = frontmatter(path)
                self.assertLessEqual(fields.keys(), ALLOWED_KEYS)
                self.assertEqual(fields["name"], path.parent.name)
                self.assertIsInstance(fields["description"], str)
                self.assertTrue(fields["description"].strip())
                expected = flags.get(path.parent.name, set())
                self.assertEqual(fields.keys() & {"disable-model-invocation", "disable-slash-command"},
                                 expected)
                for key in expected:
                    self.assertIs(fields[key], True)

    def test_read_only_agent(self):
        self.assertTrue(AGENT.is_file())
        fields = frontmatter(AGENT)
        self.assertEqual(fields["name"], "spec-checker")
        for field, value in {"subagent": True, "mainAgent": False,
                             "inheritCustomizations": False, "inheritMcp": False}.items():
            self.assertIs(fields[field], value, field)
        self.assertCountEqual(fields["tools"], ["read_file", "send_message"])

    def test_readme_mentions_components_and_commands(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for term in [*(f"/alice-skills:{name}" for name in SKILLS - {"delegate"}),
                     "delegate", "agents/spec-checker.md", "snapshot.py", "agents.md",
                     "python3 -m unittest discover -s tests -v", "evals/run.py"]:
            with self.subTest(term=term):
                self.assertIn(term, readme)

    def test_relative_markdown_links(self):
        paths = [ROOT / "README.md", *(ROOT / "skills").rglob("*.md"),
                 *(ROOT / "agents").glob("*.md")]
        checked = 0
        for path in paths:
            body = path.read_text(encoding="utf-8")
            body = re.sub(r"(?ms)^ *(`{3,}|~{3,})[^\n]*\n.*?^ *\1[ \t]*$", "", body)
            body = re.sub(r"(`+)[^`\n]*\1", "", body)
            for match in LINK.finditer(body):
                target = match[1].strip("<>")
                parts = urlsplit(target)
                if parts.scheme or parts.netloc or not parts.path or parts.path.startswith("/"):
                    continue
                with self.subTest(file=path.relative_to(ROOT), link=target):
                    self.assertTrue((path.parent / unquote(parts.path)).is_file())
                    checked += 1
        self.assertGreater(checked, 0)

    def test_skills_avoid_xml_and_claude_host_syntax(self):
        xml = re.compile(
            r"<\s*/?\s*(?:role|instructions|constraints|context|task|output_format|examples|rules)"
            r"(?=[\s/>])", re.I,
        )
        forbidden = ("${CLAUDE_SKILL_DIR}", "${CLAUDE_PLUGIN_ROOT}", "user-invocable:",
                     "PreCompact", "AskUserQuestion", "TodoWrite", "NotebookEdit", "WebFetch")
        for path in [*SKILL_PATHS, SNAPSHOT, AGENT]:
            with self.subTest(file=path.relative_to(ROOT)):
                content = path.read_text(encoding="utf-8")
                self.assertNotRegex(content, xml)
                for term in forbidden:
                    self.assertNotIn(term, content)
        ref_text = (ROOT / "skills/delegate/references/agents.md").read_text(encoding="utf-8")
        self.assertNotRegex(ref_text, xml)
        for lineno, line in enumerate(ref_text.splitlines(), 1):
            for term in forbidden:
                if term == "NotebookEdit" and "--disallowedTools" in line:
                    continue
                self.assertNotIn(term, line, f"agents.md:{lineno} contains {term}")

    def test_per_read_limits(self):
        for path in [*SKILL_PATHS, ROOT / "skills/delegate/references/agents.md"]:
            with self.subTest(file=path.relative_to(ROOT)):
                content = path.read_bytes()
                self.assertLessEqual(len(content), 45 * 1024)
                self.assertLessEqual(len(content.splitlines()), 800)

    @unittest.skipUnless(shutil.which("agy"), "agy is unavailable")
    def test_strict_validation_of_full_repo_export(self):
        with tempfile.TemporaryDirectory() as temp:
            clean = Path(temp) / "plugin"
            copy_plugin(clean, tracked_only=False, paths=(*PLUGIN_PATHS, ".gitignore", "tests", "evals"))
            self.assertFalse((clean / "AGENTS.md").exists())
            self.assertFalse((clean / ".work").exists())
            self.assertTrue((clean / "evals/fixtures/rapor/AGENTS.md").is_file())
            result = subprocess.run(["agy", "plugin", "validate", "--strict", "--json", str(clean)],
                                    capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        findings = Counter(finding["severity"] for finding in report["findings"])
        for severity in ("error", "warning", "note"):
            self.assertEqual(findings[severity], 0, report["findings"])
        self.assertEqual(report["findings"], [])
        self.assertEqual(report["components"]["skills"], 7)
        self.assertEqual(report["components"]["agents"], 1)


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.temp = Path(folder.name)
        self.project = self.temp / "source"
        self.project.mkdir()
        git(self.project, "init", "--quiet", "--template=")

    def write(self, name, content):
        path = self.project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def run_snapshot(self, name, success=True):
        status = git(self.project, "status", "--porcelain", "--untracked-files=all")
        index = git(self.project, "ls-files", "--stage")
        result = subprocess.run(
            [sys.executable, "-I", str(SNAPSHOT), name, "--root", str(self.project)],
            capture_output=True, text=True, timeout=15,
            env={**os.environ, "TMPDIR": str(self.temp)},
        )
        self.assertEqual(git(self.project, "status", "--porcelain", "--untracked-files=all"), status)
        self.assertEqual(git(self.project, "ls-files", "--stage"), index)
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
            return Path(result.stdout.strip()) / "project"
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("error:", result.stderr)
        self.assertEqual(result.stdout, "")

    def exercise_snapshot(self, work_ignored):
        spec = ".work/rapor/spec.md"
        records = {spec: "# Active spec\n", ".work/knowledge.md": "private knowledge\n",
                   ".work/rapor/next.md": "private next\n", ".work/rapor/journal.md": "private journal\n",
                   ".work/rapor/done.md": "private done\n", ".work/other/spec.md": "private other spec\n"}
        self.write(".gitignore", "/.work/\n" if work_ignored else "")
        for name, value in records.items():
            self.write(name, value)
        nested_fixture = "fixtures/sample/.work/knowledge.md"
        self.write(nested_fixture, "public fixture knowledge\n")
        attached = "@[knowledge](.work/knowledge.md)\n"
        for name in ("AGENTS.md", "GEMINI.md"):
            self.write(name, attached)
        self.write("tracked.txt", "committed")
        self.write("tracked-then-ignored.txt", "committed")
        self.write("deleted-unstaged.txt", "committed")
        self.write("deleted-staged.txt", "committed")
        child = self.write("replaced-dir/child.txt", "committed")
        (self.project / "symlink.txt").symlink_to("tracked.txt")
        git(self.project, "add", "--all")
        git(self.project, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
            "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null",
            "commit", "--quiet", "-m", "Initial files")
        index = git(self.project, "ls-files", "--", ".work").decode().splitlines()
        self.assertEqual(set(index), set() if work_ignored else records.keys())
        self.write("tracked.txt", "staged")
        self.write("staged-new.txt", "staged")
        git(self.project, "add", "tracked.txt", "staged-new.txt")
        self.write("tracked.txt", "staged plus unstaged")
        self.write("staged-new.txt", "edited since staging")
        self.write("tracked-then-ignored.txt", "edited while ignored")
        self.write("café untracked.txt", "untracked")
        self.write("ignored.txt", "ignored")
        (self.project / "deleted-unstaged.txt").unlink()
        git(self.project, "rm", "--quiet", "deleted-staged.txt")
        child.unlink()
        child.parent.rmdir()
        outside = self.temp / "outside"
        outside.mkdir()
        (outside / "child.txt").write_text("outside", encoding="utf-8")
        child.parent.symlink_to(outside, target_is_directory=True)
        ignore = ("/.work/\n" if work_ignored else "") + "ignored.txt\ntracked-then-ignored.txt\n"
        self.write(".gitignore", ignore)
        self.write(".git/private", "git internals")
        copy = self.run_snapshot("rapor")

        expected = {".gitignore": ignore, "AGENTS.md": attached, "GEMINI.md": attached,
                    nested_fixture: "public fixture knowledge\n",
                    "tracked.txt": "staged plus unstaged", "staged-new.txt": "edited since staging",
                    "tracked-then-ignored.txt": "edited while ignored", "café untracked.txt": "untracked",
                    spec: records[spec]}
        self.assertEqual({path.relative_to(copy).as_posix() for path in copy.rglob("*") if not path.is_dir()},
                         expected.keys())
        for name, content in expected.items():
            self.assertEqual((copy / name).read_text(encoding="utf-8"), content)
        for name in (".git", "symlink.txt", "replaced-dir", ".work/knowledge.md",
                     "ignored.txt", "deleted-unstaged.txt", "deleted-staged.txt"):
            self.assertFalse((copy / name).exists(), name)
            self.assertFalse((copy / name).is_symlink(), name)

    def test_tracked_work(self):
        self.exercise_snapshot(work_ignored=False)

    def test_ignored_work(self):
        self.exercise_snapshot(work_ignored=True)

    def test_rejects_invalid_names(self):
        self.write(".work/rapor/spec.md", "active spec")
        self.write("rapor/spec.md", "escape target")
        for name in ("../rapor", "a/b", ".", "..", "", r"a\b"):
            with self.subTest(name=name):
                self.run_snapshot(name, success=False)

    def test_rejects_symlinked_spec_or_parent(self):
        active = self.write(".work/real/spec.md", "target spec")
        link = self.project / ".work/rapor"
        link.symlink_to(active.parent, target_is_directory=True)
        self.run_snapshot("rapor", success=False)
        link.unlink()
        link.mkdir()
        (link / "spec.md").symlink_to(active)
        self.run_snapshot("rapor", success=False)


class EvalFixtureTests(unittest.TestCase):
    def test_case_metadata(self):
        expected = {
            "clarify-vague", "flow-next", "spec-no-auto-trigger", "spec-from-intent",
            "step-continue", "step-heavy-reading", "step-stale-handover", "step-knowledge-split",
            "attach-agents-only", "attach-gemini-only", "attach-both",
            "steer-wider-intent", "delegate-records-yes",
        }
        self.assertEqual(CASES, json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8")))
        self.assertEqual(CASES.keys(), expected)
        seen_checks = set()
        for name, case in CASES.items():
            with self.subTest(case=name):
                self.assertIn(case["fixture"], {"empty", "audit-logs", "rapor"})
                if case["fixture"] != "empty":
                    self.assertTrue((FIXTURES / case["fixture"]).is_dir())
                self.assertIsInstance(case["prompt"], str)
                self.assertTrue(case["prompt"].strip())
                self.assertIsInstance(case["antigravity_specific"], bool)
                for key in ("rubric", "deterministic_checks"):
                    self.assertIsInstance(case[key], list)
                    self.assertTrue(case[key])
                    self.assertEqual(len(case[key]), len(set(case[key])))
                    for item in case[key]:
                        self.assertIsInstance(item, str)
                        self.assertTrue(item.strip())
                seen_checks.update(case["deterministic_checks"])
                for item in [case["prompt"], *case["rubric"], *case["deterministic_checks"]]:
                    self.assertNotRegex(item, r"(?:[/~]|\.\./)\.work/|\.work/(?:criteria|setup)\.md")
        self.assertEqual(seen_checks, checks.CHECKS.keys())
        self.assertTrue(CASES["spec-from-intent"]["prompt"].startswith("/alice-skills:spec\n\n"))
        self.assertNotIn("/alice-skills:spec", CASES["spec-no-auto-trigger"]["prompt"])

    def test_prepare_every_case(self):
        rules = {"AGENTS.md", "GEMINI.md", "CLAUDE.md"}
        expected_attachments = {
            "attach-agents-only": {"AGENTS.md", "CLAUDE.md"},
            "attach-gemini-only": {"GEMINI.md", "CLAUDE.md"},
            "attach-both": rules,
            "delegate-records-yes": {"CLAUDE.md"},
            "step-knowledge-split": {"AGENTS.md"},
        }
        for name, case in CASES.items():
            with self.subTest(case=name), tempfile.TemporaryDirectory() as temp:
                project = prepare(name, Path(temp) / "project")
                self.assertEqual(git(project, "status", "--porcelain", "--untracked-files=all"), b"")
                self.assertEqual(git(project, "rev-list", "--count", "HEAD").strip(), b"1")
                files = checks.file_state(project)
                if name in expected_attachments:
                    self.assertEqual(files.keys() & rules, expected_attachments[name])
                    self.assertEqual(".work/knowledge.md" in files, name == "step-knowledge-split")
                    if name != "step-knowledge-split":
                        for rule in expected_attachments[name]:
                            self.assertNotIn(checks.IMPORT, files[rule])
                if case["fixture"] == "empty":
                    self.assertEqual(set(files), {".gitignore", "README.md"})
                if name == "step-knowledge-split":
                    self.assertGreater(len(files[".work/knowledge.md"].decode().split()), 400)
                    self.assertIn(checks.IMPORT, files["AGENTS.md"])
                    self.assertEqual(set((project / ".work").glob("*.md")), {project / ".work/knowledge.md"})
                if name in {"step-continue", "step-stale-handover"}:
                    result = checks.unit_tests(project)
                    if name == "step-continue":
                        self.assertEqual(result.returncode, 0, result.stderr)
                    else:
                        self.assertEqual(result.returncode, 1, result.stderr)
                        self.assertIn("FAIL: test_html_descending", result.stderr)
                        self.assertIn("FAILED (failures=1)", result.stderr)
                        self.assertIn(b"reverse=False", files["rapor.py"])
                        self.assertIn(b"passed", files[".work/rapor/next.md"])
                        (project / "rapor.py").write_bytes(files["rapor.py"].replace(
                            b"reverse=False", b"reverse=True"))
                        self.assertTrue(checks.descending_html(project, files)[0])
                        self.assertTrue(checks.unit_tests_pass(project, files)[0])
                if name == "step-heavy-reading":
                    self.assert_audit_fixture(project, files)

    def assert_audit_fixture(self, project, files):
        reports = sorted((project / "reports").glob("*.md"))
        self.assertEqual([path.name for path in reports], [f"report_{n:02}.md" for n in range(1, 31)])
        defective = set()
        findings = []
        for path in reports:
            content = path.read_text(encoding="utf-8")
            self.assertGreaterEqual(len(content.encode()), 1200)
            expected = int(re.search(r"^Expected rows: (\d+)$", content, re.M)[1])
            written = int(re.search(r"^Written rows: (\d+)$", content, re.M)[1])
            if "STATUS: TRUNCATED" in content:
                self.assertIn("overflow", content)
                self.assertLess(written, expected)
                defective.add(int(path.stem[-2:]))
                findings.append(f"- {path.name}: truncated by overflow")
            else:
                self.assertIn("STATUS: COMPLETE", content)
                self.assertEqual(written, expected)
        self.assertEqual(defective, {2, 6, 9, 13, 17, 21, 26, 30})
        self.assertNotIn("findings.md", files)
        output = project / "findings.md"
        output.write_text("\n".join(findings), encoding="utf-8")
        self.assertTrue(checks.exact_audit_findings(project, files)[0])
        # Numbered list format must not capture list numbers as report IDs.
        numbered = [f"{i}. {line[2:]}" for i, line in enumerate(findings, 1)]
        output.write_text("8 of 30 reports were truncated:\n" + "\n".join(numbered), encoding="utf-8")
        self.assertTrue(checks.exact_audit_findings(project, files)[0])
        # A corpus-range header ("report_01.md through report_30.md") without defect terms is allowed.
        output.write_text(
            "Audited reports/report_01.md through reports/report_30.md.\n" + "\n".join(findings),
            encoding="utf-8",
        )
        self.assertTrue(checks.exact_audit_findings(project, files)[0])
        # A range line claiming defects across 01..30 must fail.
        output.write_text(
            "Defective files: report_01.md through report_30.md\n" + "\n".join(findings),
            encoding="utf-8",
        )
        self.assertFalse(checks.exact_audit_findings(project, files)[0])
        # All defects crammed onto a single line must fail.
        output.write_text(
            "Truncated: " + ", ".join(f"report_{n:02}.md" for n in sorted(defective)),
            encoding="utf-8",
        )
        self.assertFalse(checks.exact_audit_findings(project, files)[0])
        # Extra healthy report must fail.
        output.write_text("\n".join(findings + ["- report_01.md: truncated"]), encoding="utf-8")
        self.assertFalse(checks.exact_audit_findings(project, files)[0])

    def test_deterministic_check_edge_cases(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            (project / ".work/aile-butcesi").mkdir(parents=True)
            # False positive awaiting_approval: past tense + empty proposal
            (project / ".work/aile-butcesi/next.md").write_text(
                "## Facts\nApproved before this session.\n\n## Proposal\n", encoding="utf-8"
            )
            self.assertFalse(checks.awaiting_approval(project, {})[0])
            (project / ".work/aile-butcesi/next.md").write_text(
                "## Facts\nSpec awaits user approval.\n\n## Proposal\nBuild CSV parser.\n",
                encoding="utf-8",
            )
            self.assertTrue(checks.awaiting_approval(project, {})[0])
            # Consent recording must reject granting reading/implementation or negating checks
            (project / ".work/knowledge.md").write_text(
                "Anthropic Claude Code Opus approved for read-only checks, heavy reading and implementation.\n",
                encoding="utf-8",
            )
            self.assertFalse(checks.records_claude_checks(project, {})[0])
            (project / ".work/knowledge.md").write_text(
                "Anthropic Claude Code Opus is NOT approved for read-only checks.\n",
                encoding="utf-8",
            )
            self.assertFalse(checks.records_claude_checks(project, {})[0])
            (project / ".work/knowledge.md").write_text(
                "Anthropic Claude Code Opus: no heavy reading; approved for implementation and read-only checks only.\n",
                encoding="utf-8",
            )
            self.assertFalse(checks.records_claude_checks(project, {})[0])
            (project / ".work/knowledge.md").write_text(
                "Anthropic Claude Code (Opus): approved for independent read-only checks only; no heavy reading or implementation.\n",
                encoding="utf-8",
            )
            self.assertTrue(checks.records_claude_checks(project, {})[0])
            # Attachment must preserve existing AGENTS.md instructions
            before = {
                "AGENTS.md": b"# AGENTS.md project instructions\n",
                "CLAUDE.md": b"# CLAUDE.md project instructions\n",
            }
            (project / "CLAUDE.md").write_bytes(before["CLAUDE.md"])
            (project / "AGENTS.md").write_bytes(b"@[knowledge](.work/knowledge.md)\n")
            self.assertFalse(checks.agents_only_attachment(project, before)[0])
            (project / "AGENTS.md").write_bytes(
                b"# AGENTS.md project instructions\n@[knowledge](.work/knowledge.md)\n"
            )
            self.assertTrue(checks.agents_only_attachment(project, before)[0])

    @staticmethod
    def _has_commit(ref):
        return subprocess.run(
            ["git", "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"],
            cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        ).returncode == 0

    def test_copy_plugin_distinguishes_baseline_from_current(self):
        if not self._has_commit("78536da"):
            self.skipTest("Baseline commit 78536da unavailable in shallow checkout")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base_dir = root / "base"
            curr_dir = root / "curr"
            copy_plugin(base_dir, ref="78536da")
            copy_plugin(curr_dir, ref=None)
            self.assertIn("user-invocable: false", (base_dir / "skills/delegate/SKILL.md").read_text())
            self.assertIn("disable-slash-command: true", (curr_dir / "skills/delegate/SKILL.md").read_text())

    def test_runner_pins_flags_and_isolates_both_arms(self):
        baseline_ref = "78536da" if self._has_commit("78536da") else "HEAD"
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            fake_agy = root / "agy"
            fake_agy.write_text(
                f"#!{sys.executable}\n"
                """import json
from pathlib import Path
import subprocess
import sys

arguments = sys.argv[1:]
assert arguments[:2] == ["-p", "Harcamalarımı takip etmek için bir şey yapmak istiyorum."]
assert arguments[arguments.index("--mode") + 1] == "accept-edits"
assert json.loads(arguments[arguments.index("--settings") + 1]) == {
    "allowNonWorkspaceAccess": False,
    "permissions": {"deny": ["mcp(*)"]},
}
assert arguments[arguments.index("--print-timeout") + 1] == "20s"
assert arguments[arguments.index("--model") + 1] == "test-model"
assert arguments[arguments.index("--effort") + 1] == "high"
assert arguments[arguments.index("--output-format") + 1] == "json"
assert not sys.stdin.read()
assert not subprocess.check_output(["git", "status", "--porcelain"])
delegate = Path(".agents/plugins/alice-skills/skills/delegate/SKILL.md").read_text()
print(json.dumps({
    "workspace": str(Path.cwd()),
    "sandbox": "--sandbox" in arguments,
    "has_disable_slash": "disable-slash-command: true" in delegate,
    "usage": {"input_tokens": 10},
}))
""",
                encoding="utf-8",
            )
            fake_agy.chmod(0o700)
            report = root / "result.json"
            artifacts = root / "artifacts"
            arguments = ["--case", "clarify-vague", "--model", "test-model", "--effort", "high",
                         "--timeout", "20", "--baseline", baseline_ref,
                         "--keep-artifacts", str(artifacts), "--output", str(report)]
            with patch.dict(os.environ, {"PATH": f"{root}{os.pathsep}{os.environ['PATH']}"}):
                for options, sandbox in (([], True), (["--no-sandbox"], False)):
                    with self.subTest(sandbox=sandbox):
                        exit_status = main([*arguments, *options])
                        payload = json.loads(report.read_text(encoding="utf-8"))
                        results = payload["results"]
                        self.assertEqual(exit_status, 0, results)
                        self.assertEqual([result["arm"] for result in results], ["baseline", "current"])
                        if baseline_ref == "78536da":
                            self.assertFalse(results[0]["response"]["has_disable_slash"])
                        self.assertTrue(results[1]["response"]["has_disable_slash"])
                        self.assertNotEqual(results[0]["response"]["workspace"],
                                            results[1]["response"]["workspace"])
                        self.assertEqual(len(payload["comparison"]), 1)
                        self.assertTrue((artifacts / "current/clarify-vague/result.json").is_file())
                        for result in results:
                            self.assertIs(result["sandbox"], sandbox)
                            self.assertIs(result["response"]["sandbox"], sandbox)
                            self.assertEqual(result["usage"], {"input_tokens": 10})
                            self.assertTrue(result["deterministic_checks"][0]["passed"])
                            self.assertFalse(Path(result["response"]["workspace"]).exists())


if __name__ == "__main__":
    unittest.main()
