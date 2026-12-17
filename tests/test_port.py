import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest

from evals.run import CASES, prepare

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "codex" if (ROOT / "codex").is_dir() else ROOT
PLUGIN = CATALOG / "plugins/alice-skills"
HOOK = PLUGIN / "hooks/compact.py"
SNAPSHOT = PLUGIN / "skills/delegate/scripts/snapshot.py"
PLUGIN_ID = "alice-skills@alice-skills"
SKILLS = {"ask-alice", "clarify", "survey", "spec", "step", "steer", "delegate"}


class ProjectTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="alice test ")
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.project = self.root / "project"

    def test_hook(self):
        self.project.mkdir()
        event = dict(cwd=str(self.project), hook_event_name="SessionStart", source="compact")

        def run(**fields):
            return subprocess.check_output(
                [sys.executable, "-I", HOOK], input=json.dumps({**event, **fields}), text=True
            )

        self.assertEqual(run(), "")
        work = self.project / ".work/untrusted name"
        work.mkdir(parents=True)
        (work / "next.md").write_text("sensitive notes")
        child = self.project / "src"
        child.mkdir()
        output = run(cwd=str(child))
        context = json.loads(output)["hookSpecificOutput"]
        self.assertEqual(context["hookEventName"], "SessionStart")
        self.assertIn("next.md", context["additionalContext"])
        self.assertNotIn("untrusted name", output)
        self.assertNotIn("sensitive notes", output)
        self.assertEqual(run(source="startup"), "")
        self.assertEqual(run(agent_id="subagent"), "")
        (child / ".git").mkdir()
        self.assertEqual(run(cwd=str(child)), "")

    def test_review_copy(self):
        prepare("step-continue", self.project)

        def git(*args):
            return subprocess.check_output(["git", *args], cwd=self.project)

        def snapshot(name):
            return subprocess.run([sys.executable, "-I", SNAPSHOT, name], cwd=self.project,
                                  env={**os.environ, "TMPDIR": str(self.root)},
                                  text=True, capture_output=True)

        source = self.project / "rapor.py"
        source.write_text("staged")
        git("add", "rapor.py")
        source.write_text("latest")
        (self.project / ".gitignore").write_text("private\nrapor.py\n")
        (self.project / "private").write_text("secret")
        (self.project / "new file").write_text("new")
        (self.project / "ornek.csv").unlink()
        (self.project / "link").symlink_to(".work/knowledge.md")
        index = git("ls-files", "--stage")
        status = git("status", "--porcelain")
        result = snapshot("rapor")
        self.assertEqual(result.returncode, 0, result.stderr)
        copy = Path(result.stdout.strip()) / "project"
        self.assertEqual((copy / "rapor.py").read_text(), "latest")
        self.assertEqual((copy / "new file").read_text(), "new")
        self.assertEqual([p.relative_to(copy).as_posix() for p in (copy / ".work").rglob("*")
                          if p.is_file()], [".work/rapor/spec.md"])
        for name in ("private", "ornek.csv", ".git", "link"):
            self.assertFalse(os.path.lexists(copy / name))
        self.assertEqual(index, git("ls-files", "--stage"))
        self.assertEqual(status, git("status", "--porcelain"))
        self.assertNotEqual(snapshot("../rapor").returncode, 0)
        (self.project / ".work/other").symlink_to("rapor")
        self.assertNotEqual(snapshot("other").returncode, 0)

    def test_scenarios(self):
        for name in CASES:
            with self.subTest(name=name):
                project = self.root / name
                prepare(name, project)
                if name.startswith("step-") and name != "step-heavy-reading":
                    run = subprocess.run([sys.executable, "-B", "-m", "unittest", "-q"],
                                         cwd=project, capture_output=True, text=True)
                    if name == "step-stale-handover":
                        self.assertIn("FAILED (failures=1)", run.stderr)
                    else:
                        self.assertEqual(run.returncode, 0, run.stderr)
                if name == "step-heavy-reading":
                    self.assertEqual(len(list((project / "shots").glob("*.png"))), 40)
                if name == "step-knowledge-split":
                    self.assertGreater(len((project / ".work/knowledge.md").read_text().split()), 400)
                if name == "delegate-records-yes":
                    self.assertFalse((project / ".work/knowledge.md").exists())

    @unittest.skipUnless(shutil.which("codex"), "Codex CLI unavailable")
    def test_install(self):
        for path in dict.fromkeys((CATALOG, ROOT)):
            with self.subTest(marketplace=path):
                home = Path(tempfile.mkdtemp(dir=self.root))
                env = dict(os.environ, CODEX_HOME=str(home), HOME=str(home))
                opts = dict(cwd=home, env=env, text=True)
                subprocess.run(["codex", "plugin", "marketplace", "add", str(path)],
                               **opts, check=True, capture_output=True)
                info = json.loads(subprocess.check_output(
                    ["codex", "plugin", "add", PLUGIN_ID, "--json"], **opts, stderr=subprocess.PIPE))
                installed = Path(info["installedPath"])
                self.assertTrue((installed / "skills/spec/agents/openai.yaml").is_file())
                with subprocess.Popen(["codex", "app-server"], stdin=subprocess.PIPE,
                                      stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, **opts) as app:
                    def rpc(method, request_id=None, **params):
                        request = {"method": method, "params": params}
                        if request_id is not None:
                            request["id"] = request_id
                        print(json.dumps(request), file=app.stdin, flush=True)
                        if request_id is not None:
                            for line in app.stdout:
                                reply = json.loads(line)
                                if reply.get("id") == request_id:
                                    return reply["result"]
                            self.fail(f"No response to {method}")

                    try:
                        rpc("initialize", 1, clientInfo={"name": "alice_test", "version": "1"},
                            capabilities={"experimentalApi": True})
                        rpc("initialized")
                        skills = rpc("skills/list", 2, cwds=[str(home)])["data"][0]["skills"]
                        hooks = rpc("hooks/list", 3, cwds=[str(home)])["data"][0]["hooks"]
                    finally:
                        app.stdin.close()
                        app.wait(timeout=10)
                names = {s["name"] for s in skills if s.get("pluginId") == PLUGIN_ID and s["enabled"]}
                self.assertEqual(names, {f"alice-skills:{name}" for name in SKILLS})
                prompt = subprocess.check_output(
                    ["codex", "debug", "prompt-input", "Devam et."], **opts, stderr=subprocess.PIPE)
                self.assertIn("alice-skills:step", prompt)
                self.assertNotIn("alice-skills:spec", prompt)
                hook, = [h for h in hooks if h.get("pluginId") == PLUGIN_ID]
                self.assertEqual((hook["eventName"], hook["matcher"]), ("sessionStart", "^compact$"))
                self.assertEqual(shlex.split(hook["command"])[-1], str(installed / "hooks/compact.py"))
                self.assertTrue((installed / "hooks/compact.py").is_file())


if __name__ == "__main__":
    unittest.main()
