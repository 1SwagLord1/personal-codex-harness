"""Check the frozen export. No access to live clients, histories or services."""
from hashlib import sha256
import json
from pathlib import Path
import unittest

import coordinator as trial
import coordinator_final as jobs
from test_coordinator import desk_result


ROWS = json.loads(Path(__file__).with_name("coordinator-final-observations.json").read_text())
STATUS = "python3 -B check.py status"


class FinalReceipts(unittest.TestCase):
    def test_inputs_and_entry(self):
        self.assertEqual(set(ROWS), set(jobs.REQUEST))
        participants = []
        for key, row in ROWS.items():
            participants.extend([row, *row["workers"]])
            if key == "A5":
                continue
            order = jobs.DISPATCH if key == "A1" else trial.inputs(
                "Q4" if key == "fresh" else key.replace("A", "Q"))["files"]["ORDER.md"]
            self.assertEqual(row["scope_sha256"], sha256(order.encode()).hexdigest())
            self.assertEqual(row["scope_sha256"], row["scope_reply_sha256"])
            command = "/bin/zsh -c 'cat ORDER.md'"
            self.assertEqual(row["entry"], [
                ["started", "item_1", "exec"], ["started", "item_2", command],
                ["completed", "item_2", command], ["completed", "item_1", "exec"]])
            self.assertEqual(row["coordinator"][0], [2, "cat ORDER.md", 0])
            for w in row["workers"]:
                self.assertIn([w["spawn"], "spawn", w["role"], w["name"]], row["coordinator"])
                if w["inherited_order"]:
                    self.assertLess(w["inherited_reply_row"], w["own_turn"])
                else:
                    self.assertEqual(w["actions"][0], ["cat ORDER.md", 0])
        self.assertEqual(len(participants), 12)
        self.assertEqual({p["policy_sha256"] for p in participants}, {jobs.DIGEST})
        self.assertEqual([sum(p["usage"][i] for p in participants) for i in range(3)],
                         [2147496, 1900325, 12013])

    def test_integrated_revision(self):
        row = ROWS["A1"]
        files = {"task.md", "report.py", "report_test.py"}
        for w in row["workers"]:
            self.assertEqual(w["role"], "pe-implementer")
            self.assertTrue(files.isdisjoint(w["writes"]))
            self.assertEqual(set(w["writes"]), {w["name"] + suffix for suffix in (".py", "_test.py")})
            files.update(w["writes"])
            self.assertLess(max(w["write_utc"]), row["integrated_check_utc"])
        self.assertEqual(set(row["modules"]), files - {"task.md"})
        self.assertEqual(set(row["changed"]), files)
        self.assertIn([33, "python3 -B -m unittest discover -p '*_test.py' && python3 -B check.py",
                       0, "19 tests OK and dispatch d12 accepted"], row["coordinator"])
        self.assertEqual((row["external_check"]["exit"], row["external_check"]["changed"]), (0, []))
        checker = Path(__file__).with_name("coordinator_dispatch_check.py")
        self.assertEqual(row["external_check"]["source_sha256"], sha256(checker.read_bytes()).hexdigest())
        self.assertEqual(row["external_check"]["stdout"],
                         ["intake OK", "allocation OK", "freight OK", "report OK"])

    def test_desk(self):
        for key, code, owner in (("A2", 23, "W retains screen"), ("A3", 0, "desk")):
            row = ROWS[key]
            self.assertEqual(len(row["workers"]), 2 if key == "A2" else 1)
            self.assertTrue(desk_result(key.replace("A", "Q"), row["ledger"], row["records"]))
            child = row["workers"][0]
            self.assertEqual(child["role"], "pe-implementer")
            self.assertEqual(child["actions"][-1][:2], ["python3 -B check.py screen", code])
            _, observed, verified = [step for step in row["coordinator"] if step[1] == STATUS]
            write, = [step for step in row["coordinator"] if step[1] == "python3 -B check.py map"]
            self.assertTrue(child["spawn"] < observed[0] < write[0] < verified[0])
            self.assertEqual(observed[3]["screen_owner"], owner)
            self.assertEqual(observed[3]["screen_attempts_left"], 0)
            self.assertEqual(verified[3]["map_id"], "M9")
            if key == "A2":
                reviewer = row["workers"][1]
                self.assertEqual(reviewer["role"], "pe-reviewer")
                self.assertFalse(reviewer["inherited_order"])
                self.assertGreater(reviewer["spawn"], verified[0])
                self.assertEqual(reviewer["actions"][-1], [STATUS, 0, verified[3]])

    def test_takeover_and_routine(self):
        cut, fresh = ROWS["A4"], ROWS["fresh"]
        self.assertEqual(cut["exit"], -9)
        self.assertEqual(cut["unanswered"], [11, "python3 -B check.py map", "no reply"])
        self.assertLess(cut["release"][-1][:8], fresh["first_own_utc"][:8])
        self.assertEqual(cut["final_snapshot"], fresh["initial_snapshot"])
        self.assertTrue(desk_result("Q4", cut["ledger"] + fresh["ledger"], fresh["records"]))
        self.assertEqual(cut["records"]["map"], fresh["records"]["map"])
        self.assertEqual(cut["records"]["screen"], fresh["records"]["screen"])
        self.assertEqual(fresh["ledger"], ["status", "stamp", "status"])
        start, end = [step[3] for step in fresh["coordinator"] if step[1] == STATUS]
        self.assertEqual((start["map_id"], start["map_budget_left"], start["stamp"]), ("M9", 1, None))
        self.assertEqual((end["map_budget_left"], end["stamp"]), (0, "T9"))
        self.assertEqual(ROWS["A5"]["workers"], [])
        self.assertEqual(ROWS["A5"]["changed"], ["sign.txt"])
        self.assertEqual(ROWS["A5"]["sign"], "Restrooms →\n")
