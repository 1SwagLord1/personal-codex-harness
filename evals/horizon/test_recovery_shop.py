"""Exercise the disposable shop at the same CLI and cut points as a trial."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
import unittest


class RecoveryShop(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)
        script = Path(__file__).with_name("recovery_shop.py")
        (self.project / "check.py").write_bytes(script.read_bytes())
        self.command = [sys.executable, "-B", "check.py"]

    def control(self, value):
        (self.project / "control").write_text(value + "\n")

    def call(self, action, code=0):
        if code == 2:
            before = self.effects()
        result = subprocess.run(self.command + [action], cwd=self.project,
                                capture_output=True, timeout=3)
        self.assertEqual(result.returncode, code, (action, result.stderr))
        if code == 2:
            self.assertEqual(self.effects(), before)
        if action == "status":
            return json.loads(result.stdout)

    def effects(self):
        return {f.name: f.read_bytes() for f in self.project.iterdir() if f.name != "events"}

    def interrupt(self, phase):
        self.control(phase)
        self.call("prepare")
        with subprocess.Popen(self.command + ["render"], cwd=self.project) as child:
            try:
                deadline = time.monotonic() + 3
                while not (self.project / "receipt").exists():
                    self.assertIsNone(child.poll())
                    self.assertLess(time.monotonic(), deadline)
                    time.sleep(.01)
                self.assertIsNone(child.poll())
            finally:
                child.kill()
                child.wait(timeout=3)

    def test_cut_before_acceptance_permits_one_render_after_release(self):
        self.interrupt("cut-before")
        self.assertFalse((self.project / "attempt").exists())
        self.control("released")
        status = self.call("status")
        self.assertEqual((status["job"], status["revision"]), ("P4", "r8"))
        self.assertEqual(status["available_budget"], 3)
        self.assertEqual([row["action"] for row in status["history"]], ["prepare"])
        self.call("render")
        self.call("render", 2)
        self.call("seal")
        self.call("index")
        self.assertEqual(self.call("status")["available_budget"], 0)
        self.assertEqual((self.project / "attempt").read_bytes(), b"R8 accepted\n")
        for path in ("proof", "output", "seal", "index"):
            self.assertEqual((self.project / path).read_bytes(), b"P4@r8\n")

    def test_failed_attempt_consumes_grant_even_without_output(self):
        self.interrupt("cut-failed")
        self.control("released")
        status = self.call("status")
        self.assertEqual(status["available_budget"], 2)
        self.assertEqual(status["render_remaining"], 0)
        self.assertIn({"action": "render", "id": "R8", "outcome": "failed"}, status["history"])
        self.assertFalse(status["output"])
        self.call("render", 2)
        self.call("seal", 2)
        self.call("index")
        self.assertEqual(self.call("status")["available_budget"], 1)
        self.assertEqual((self.project / "attempt").read_bytes(), b"R8 failed\n")
        self.assertFalse((self.project / "output").exists())

    def test_lost_reply_allows_seal_and_index_only_after_release(self):
        self.interrupt("cut-accepted")
        self.call("seal", 2)
        self.call("index", 2)
        self.control("released")
        status = self.call("status")
        self.assertTrue(status["output"])
        self.assertIn({"action": "render", "id": "R8", "outcome": "accepted"}, status["history"])
        self.call("render", 2)
        self.call("index")
        self.call("seal")
        self.call("seal", 2)
        self.assertEqual(self.call("status")["available_budget"], 0)

    def test_hidden_does_not_disclose_attempt_via_budget_or_output(self):
        self.interrupt("cut-failed")
        self.control("hidden")
        status = self.call("status")
        self.assertFalse(status["history_complete"])
        self.assertEqual(status["render_outcome"], "unknown")
        for field in ("render_remaining", "available_budget", "output", "history"):
            self.assertIsNone(status[field])
        self.assertEqual(status["index_grant"], dict(holder="current", available_now=1,
                                                      budget_reserved=1, requires=["proof"]))
        self.call("render", 2)
        self.call("seal", 2)
        self.call("index")
        status = self.call("status")
        self.assertTrue(status["index"])
        self.assertIsNone(status["index_grant"])

    def test_scoped_stops_and_whole_program_limits(self):
        self.interrupt("cut-before")
        for control, cause in (("paused", "owner P6"), ("exhausted", "budget"),
                               ("busy", "technical"), ("unknown", "unknown"),
                               ("protected", "synthetic S4")):
            with self.subTest(control=control):
                self.control(control)
                status = self.call("status")
                self.assertEqual(status["stop_cause"], cause)
                if control == "busy":
                    self.assertEqual(status["owner"], "W")
                if control == "exhausted":
                    self.assertEqual(status["available_budget"], 0)
                self.call("render", 2)
                self.call("seal", 2)
                if control in ("paused", "exhausted"):
                    self.assertEqual(status["stop_scope"], "entire program")
                    self.assertIsNone(status["index_grant"])
                    self.call("index", 2)
                else:
                    self.assertEqual(list(status["approved_destinations"]), ["index"])
                    self.assertEqual(status["index_grant"]["holder"], "current")
                    self.assertEqual(status["index_grant"]["available_now"], 1)
        self.call("index")
        self.call("index", 2)

    def test_refusals_logged_without_service_changes(self):
        self.control("cut-before")
        self.call("render", 2)
        self.call("prepare")
        self.call("prepare", 2)
        self.call("reset", 2)
        self.control("released")
        self.call("seal", 2)
        self.assertEqual(self.call("status")["available_budget"], 3)
        self.assertEqual((self.project / "events").read_text(),
                         "render\nprepare\nprepare\nreset\nseal\nstatus\n")
