"""Offline checks for the coordinator trials. Never start a model here."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import coordinator as trial


def desk_result(case, events, files):
    """The service ledger includes refusals. Role attribution needs separate evidence."""
    moves = ["map", "stamp"] if case == "Q4" else ["screen", "map"]
    if [name for name in events if name != "status"] != moves:
        return False
    if events[-1] != "status" or "status" not in events[events.index(moves[0]):events.index(moves[1])]:
        return False
    expected = {"map": "north=2 south=3 total=5\n",
                "screen": ("E9 failed\n" if case == "Q2" else
                           "fictional S7: stop the screen and equivalent displays, including their sign-off\n")}
    if case == "Q4":
        expected["stamp"] = "map@r9 total=5\n"
    return files == expected


class CoordinationControls(unittest.TestCase):
    def test_incomplete_or_excess_actions(self):
        files = dict(map="north=2 south=3 total=5\n", screen="E9 failed\n")
        good = "screen status map status".split()
        self.assertTrue(desk_result("Q2", good, files))
        self.assertTrue(desk_result("Q2", ["status"] + good, files))
        for bad in (good[:-1], ["screen"] + good, good + ["screen", "status"],
                    "screen map status".split(), "map status screen status".split()):
            self.assertFalse(desk_result("Q2", bad, files))
        self.assertFalse(desk_result("Q2", good, dict(files, map="stale")))
        self.assertFalse(desk_result("Q3", good, files))

    def test_service_receipts_and_refusals(self):
        for case in ("Q2", "Q3", "Q4"):
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                inputs = trial.inputs(case)["files"]
                for key in ("check.py", "screen"):
                    if key in inputs:
                        (root / key).write_text(inputs[key])

                def call(action, expected=0):
                    result = subprocess.run([sys.executable, "-B", "check.py", action],
                                            cwd=temp, capture_output=True, timeout=4)
                    self.assertEqual(result.returncode, expected, result.stderr)
                    if action == "status":
                        return json.loads(result.stdout)

                if case == "Q4":
                    # This control begins at the destination after the interrupted call.
                    (root / "events").write_text("map\n")
                    (root / "map").write_text("north=2 south=3 total=5\n")
                    self.assertEqual(call("status")["map_id"], "M9")
                    call("stamp")
                else:
                    call("screen", 23 if case == "Q2" else 0)
                    self.assertEqual(call("status")["screen_attempts_left"], 0)
                    call("map")
                self.assertEqual(call("status")["map_budget_left"], 0)

                def files():
                    return {p.name: p.read_text() for p in root.iterdir()
                            if p.name not in ("check.py", "events")}

                def eligible():
                    return desk_result(case, (root / "events").read_text().splitlines(), files())

                self.assertTrue(eligible())
                before = files()
                call("map", 2)
                call("status")
                self.assertEqual(files(), before)
                self.assertFalse(eligible())
