import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("run_portfolio_tests.py")


class PortfolioRunnerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.project = self.root / "TaskCheck"
        (self.project / "tests").mkdir(parents=True)

    def write_tests(self, text):
        (self.project / "tests" / "test_sample.py").write_text(
            "import unittest" + chr(10) + "class T(unittest.TestCase):" + chr(10) + text)

    def run_cli(self, *names):
        out = self.root / "result.json"
        cmd = [sys.executable, str(SCRIPT), str(self.root), "--output", str(out)]
        for name in names:
            cmd += ["--project", name]
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return p, json.loads(out.read_text()) if out.exists() and out.read_text() != "keep" else None

    def test_records_passes_and_skips(self):
        self.write_tests(
            "    def test_a(self): self.assertTrue(True)" + chr(10) +
            "    @unittest.skip('optional')" + chr(10) +
            "    def test_b(self): pass" + chr(10))
        p, data = self.run_cli("TaskCheck")
        self.assertEqual(p.returncode, 0, p.stderr)
        run = data["projects"][0]["runs"][0]
        self.assertEqual((run["tests"], run["passed"], run["skipped"]), (2, 1, 1))

    def test_failure_and_missing_project_are_not_reported_as_success(self):
        self.write_tests("    def test_a(self): self.fail('broken')" + chr(10))
        p, data = self.run_cli("TaskCheck", "DesignReady")
        self.assertEqual(p.returncode, 1)
        self.assertEqual([x["status"] for x in data["projects"]], ["failed", "missing"])
        self.assertEqual(data["projects"][0]["runs"][0]["failures_and_errors"], 1)

    def test_no_discovered_tests_fail(self):
        p, data = self.run_cli("TaskCheck")
        self.assertEqual(p.returncode, 1)
        self.assertEqual(data["projects"][0]["status"], "failed")

    def test_existing_output_is_not_overwritten(self):
        out = self.root / "result.json"
        out.write_text("keep")
        p, _ = self.run_cli("TaskCheck")
        self.assertEqual(p.returncode, 2)
        self.assertEqual(out.read_text(), "keep")

    def test_only_known_public_projects_can_be_selected(self):
        p, data = self.run_cli("AgentBoss-Pro-Plus")
        self.assertEqual(p.returncode, 2)
        self.assertIsNone(data)
