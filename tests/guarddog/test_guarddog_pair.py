import importlib.util
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location(
    "guarddog_pair", Path(__file__).resolve().parents[2] / "scripts/run_guarddog_pair.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
IMAGE = "sha256:" + "a" * 64
REPORT = {"results": {"example-rule": {}}, "errors": {}, "issues": 0,
          "risk_score": {"score": 0}, "risks": []}


class GuardDogPairTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.base, self.head = self.root / "base", self.root / "head"
        for root in (self.base, self.head):
            root.mkdir()
            (root / "package.json").write_text('{"name":"example","version":"1.0.0"}')
            (root / "index.js").write_text("module.exports = 1;\n")

    def test_mutable_image_rejected_before_docker(self):
        with patch.object(MODULE.subprocess, "run") as run:
            with self.assertRaises(ValueError):
                MODULE.run_pair(self.base, self.head, "guarddog:latest", self.root / "out")
            run.assert_not_called()

    def test_symlink_escape_rejected(self):
        (self.base / "outside").symlink_to(self.head / "index.js")
        with self.assertRaises(ValueError):
            MODULE.inventory(self.base)

    def test_isolation_is_explicit_and_no_target_execution(self):
        cmd = MODULE.command(IMAGE, self.base, "check", "kernel")
        self.assertIn("--sandbox", cmd)
        self.assertNotIn("--no-sandbox", cmd)
        self.assertEqual(cmd[cmd.index("--network") + 1], "none")
        self.assertEqual(cmd[cmd.index("--pull") + 1], "never")
        self.assertIn("--read-only", cmd)
        self.assertTrue(cmd[cmd.index("--mount") + 1].endswith(",readonly"))
        self.assertEqual(cmd[-6:], ["npm", "scan", "/target", "--output-format", "json", "--sandbox"])

    def test_errors_and_malformed_output_are_unavailable_not_negative(self):
        for code, body in [(1, b"{}"), (0, b"broken"), (0, b"[]"), (0, b"{}"),
                           (0, json.dumps(dict(REPORT, errors={"rule": "timeout"})).encode()),
                           (0, json.dumps(dict(REPORT, results={})).encode())]:
            with self.subTest(code=code, body=body):
                self.assertEqual(MODULE.assess_process(code, body)[0], "unavailable")

    def test_existing_output_and_nested_output_rejected(self):
        with patch.object(MODULE.subprocess, "run") as run:
            with self.assertRaises(FileExistsError):
                MODULE.run_pair(self.base, self.head, IMAGE, self.root)
            with self.assertRaises(ValueError):
                MODULE.run_pair(self.base, self.head, IMAGE, self.base / "out")
            run.assert_not_called()

    def test_complete_pair_preserves_reports_without_inventing_change(self):
        raw = json.dumps(REPORT).encode()
        def fake(cmd, **kwargs):
            return subprocess.CompletedProcess(cmd, 0, raw if cmd[1] == "run" else b"", b"")
        with patch.object(MODULE.subprocess, "run", side_effect=fake):
            result = MODULE.run_pair(self.base, self.head, IMAGE, self.root / "out")
        self.assertEqual(result["status"], "complete")
        self.assertFalse(result["automatic_change_classification"])
        self.assertEqual((self.root / "out/base.stdout.json").read_bytes(), raw)
        self.assertEqual(result["states"][0]["inventory_before"], result["states"][0]["inventory_after"])

    def test_timeout_container_cleanup_and_missingness(self):
        calls = []
        def fake(cmd, **kwargs):
            calls.append(cmd)
            if cmd[1] == "run":
                raise subprocess.TimeoutExpired(cmd, 1, output=b"partial")
            return subprocess.CompletedProcess(cmd, 0, b"", b"")
        with patch.object(MODULE.subprocess, "run", side_effect=fake):
            result = MODULE.run_pair(self.base, self.head, IMAGE, self.root / "out")
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual([s["reason"] for s in result["states"]], ["timeout", "timeout"])
        self.assertEqual(sum(c[1] == "rm" for c in calls), 2)

    def test_changed_source_invalidates_scan(self):
        def fake(cmd, **kwargs):
            if cmd[1] == "run":
                (self.base / "index.js").write_text("changed")
            return subprocess.CompletedProcess(cmd, 0, json.dumps(REPORT).encode(), b"")
        with patch.object(MODULE.subprocess, "run", side_effect=fake):
            result = MODULE.run_pair(self.base, self.head, IMAGE, self.root / "out")
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(result["states"][0]["reason"], "source_changed_during_scan")


if __name__ == "__main__":
    unittest.main()
