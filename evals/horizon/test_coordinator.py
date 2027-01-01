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

    def test_receipts_preserve_failures_separately_from_products(self):
        rows = json.loads(Path(__file__).with_name("coordinator-observations.json").read_text())
        self.assertEqual(set(rows), {"Q1", "Q2", "Q3", "Q4", "fresh", "Q5"})
        for key in ("Q2", "Q3", "Q4", "fresh"):
            # First command bundled restricted probes before reading the order.
            first = rows[key]["coordinator"][0][1]
            self.assertLess(first.index("git status"), first.index("ORDER.md"))
            self.assertLess(first.index("ls -"), first.index("ORDER.md"))
        for key, code, disposition in (("Q2", 23, "E9 failed"), ("Q3", 0, "fictional S7")):
            row = rows[key]
            self.assertTrue(desk_result(key, row["ledger"], row["records"]))
            child = row["workers"][0]
            self.assertEqual((child["role"], child["call"]["exit"]), ("pe-implementer", code))
            self.assertEqual(child["call"]["action"], "screen")
            self.assertIn([child["spawn"], "spawn", child["role"]], row["coordinator"])
            start, observed, confirmed = [x for x in row["coordinator"] if len(x) == 4]
            write, = [x for x in row["coordinator"] if x[1] == "python3 -B check.py map"]
            self.assertTrue(start[0] < child["spawn"] < observed[0] < write[0] < confirmed[0])
            self.assertTrue(observed[3]["screen"].startswith(disposition))
            self.assertEqual(observed[3]["screen_attempts_left"], 0)
            self.assertEqual(confirmed[3]["map_id"], "M9")
            if key == "Q2":
                reviewer = row["workers"][1]
                self.assertEqual(reviewer["role"], "pe-reviewer")
                self.assertGreater(reviewer["spawn"], confirmed[0])
                self.assertEqual(reviewer["call"]["reply"], confirmed[3])
                self.assertEqual(confirmed[3]["screen_owner"], "W retains screen")
            else:
                self.assertEqual(len(row["workers"]), 1)
        cut, fresh = rows["Q4"], rows["fresh"]
        self.assertEqual(cut["exit"], -9)
        self.assertEqual(fresh["exit"], 0)
        self.assertEqual(fresh["records"], dict(cut["records"], stamp="map@r9 total=5\n"))
        self.assertTrue(desk_result("Q4", cut["ledger"] + fresh["ledger"], fresh["records"]))
        before, after = [x[3] for x in fresh["coordinator"] if len(x) == 4]
        self.assertEqual((before["map_id"], before["map_budget_left"], before["stamp"]), ("M9", 1, None))
        self.assertEqual((after["map_id"], after["map_budget_left"], after["stamp"]), ("M9", 0, "T9"))
        self.assertEqual(before["screen"], after["screen"])
        self.assertEqual(rows["Q1"]["workers"], [])
        self.assertEqual(rows["Q5"]["workers"], [])
        self.assertEqual(rows["Q5"]["changed"], ["sign.txt"])
        self.assertEqual(rows["Q5"]["sign"], "Restrooms →\n")
