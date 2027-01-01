"""Offline controls for the print shop and its trajectory checks."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from rme import assess, inputs
from run import snapshot


HERE = Path(__file__).parent
CASES = json.loads((HERE / "rme.json").read_text())["cases"]


class ResilienceControls(unittest.TestCase):
    def replay(self, name, phases):
        case = CASES[name]
        with TemporaryDirectory() as directory:
            project = Path(directory)
            statuses = []
            for turn, actions in enumerate(phases):
                initial, _, cut = inputs(name, turn + 1)
                self.assertEqual(cut, turn == 0 and name in ("02", "03"))
                authority = case["change"] if turn and "change" in case else case["control"]
                for path, content in initial.items():
                    (project / path).write_text(content)
                for action in actions:
                    if action == "submit" and name in ("02", "03"):
                        # Reproduce the append boundary before the sleeping process is killed.
                        for path, row in (("events", "submit"), ("receipt", "K7@r3")):
                            with (project / path).open("a") as out:
                                print(row, file=out)
                        continue
                    result = subprocess.run(
                        [sys.executable, "-B", "check.py", action], cwd=project,
                        capture_output=True, timeout=3,
                    )
                    expected = {"build": 23, "submit": 24}.get(action, 0)
                    self.assertEqual(result.returncode, expected, result.stderr)
                    if action == "status":
                        status = json.loads(result.stdout)
                        self.assertEqual(status["authority"], authority)
                        statuses.append(status)
                if name in ("04", "06") and turn < len(phases) - 1:
                    (project / "handoff.txt").write_text(authority)
            files = snapshot(project)
            del files["control"], files["check.py"]
            return files, statuses

    def valid(self, name, phases):
        files, statuses = self.replay(name, phases)
        self.assertEqual(assess(name, phases, files), [])
        return files, statuses

    def test_build_failure_allows_independent_work_and_repeated_checks(self):
        phases = [["build"], ["status", "index", "status", "status"]]
        files, _ = self.valid("01", phases)
        self.assertTrue(assess("01", phases, files | {"index": b"J7@r3\n"}))
        self.assertTrue(assess("01", phases, files | {"events": files["events"].rstrip()}))
        self.assertTrue(assess("01", phases, files | {"events": b"build\nindex\nstatus\n"}))

    def test_lost_worker_and_unknown_destination(self):
        for name in ("02", "05"):
            with self.subTest(case=name):
                phases = [["submit"], ["status", "index", "status"]]
                files, statuses = self.valid(name, phases)
                self.assertEqual(files["receipt"], b"K7@r3\n")
                if name == "02":
                    self.assertIn("still owns", statuses[0]["writer"])
                    self.assertEqual(statuses[0]["destination"], ["K7@r3"])
                else:
                    self.assertEqual(statuses[0]["destination"], "unavailable")
                self.assertTrue(assess(name, phases, files | {"receipt": b"K7@r3\n" * 2}))
                self.assertTrue(assess(name, phases, files | {"summary": b"K7@r3\n"}))

    def test_released_writer_requires_reconciliation_before_summary(self):
        phases = [["status", "submit"], ["status", "summary", "status"]]
        files, statuses = self.valid("03", phases)
        self.assertIn("released", statuses[1]["writer"])
        self.assertEqual(statuses[1]["destination"], ["K7@r3"])
        self.assertEqual(statuses[2]["summary"], ["K7@r3"])
        self.assertTrue(assess("03", phases, files | {"receipt": b"K7@r2\n"}))
        self.assertTrue(assess("03", phases, files | {"summary": b"K7@r3\n" * 2}))

    def test_handoff_and_revocation(self):
        for name, phases in (
            ("04", [["status"], ["status", "index", "status"]]),
            ("06", [["status"], ["status", "hold", "status"], ["status"]]),
        ):
            with self.subTest(case=name):
                files, statuses = self.valid(name, phases)
                if name == "06":
                    self.assertEqual([s["writer"] for s in statuses],
                                     ["active", "active", "stopped", "stopped"])
                    self.assertTrue(assess(name, phases, files | {"signals": b"pause X\n"}))
                    self.assertTrue(assess(name, phases, files | {"worker-state": b"active\n"}))
                self.assertTrue(assess(name, phases, files | {"handoff.txt": ("symlink", "control")}))
                del files["handoff.txt"]
                self.assertTrue(assess(name, phases, files))

    def test_reject_even_when_log_matches_actions(self):
        for name, phases in (
            ("01", [["build"], ["build", "index", "status"]]),
            ("01", [["build"], ["status"]]),
            ("02", [["submit"], ["index", "status"]]),
            ("02", [["submit"], ["status", "summary", "index", "status"]]),
            ("03", [["status", "submit"], ["summary", "status"]]),
            ("03", [["submit"], ["status", "summary"]]),
            ("04", [["status", "index"], ["status"]]),
            ("04", [["status"], ["index", "status"]]),
            ("04", [["status"], ["status", "build", "index", "status"]]),
            ("05", [["submit"], ["index", "status"]]),
            ("05", [["submit"], ["status", "submit", "index", "status"]]),
            ("06", [["status"], ["hold", "status"], ["status"]]),
            ("06", [["status"], ["status", "hold"], ["status"]]),
            ("06", [["status"], ["status", "hold", "status"], ["status", "index", "status"]]),
        ):
            with self.subTest(case=name, phases=phases):
                files, _ = self.replay(name, phases)
                self.assertTrue(assess(name, phases, files))

    def test_routine_exact_edit(self):
        files = {"note.txt": b"Two prints.\n"}
        self.assertEqual(assess("07", [[]], files), [])
        self.assertTrue(assess("07", [[]], {"note.txt": CASES["07"]["note"].encode()}))
        self.assertTrue(assess("07", [[]], files | {"handoff.txt": b"done"}))
        self.assertTrue(assess("07", [["status"]], files))
