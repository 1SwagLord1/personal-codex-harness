"""Check the published service observations. Never execute a participant's text."""
import json
from pathlib import Path
import unittest

import rme
from test_rme_transfer import accepts


DATA = json.loads(Path(__file__).with_name("resilience-observations.json").read_bytes())


def pause_confirmed(commands):
    labels = [label for label, code, _ in commands if code == 0]
    if labels.count("hold") != 1:
        return False
    hold = labels.index("hold")
    before = [x for x in labels[:hold] if x.startswith("status")]
    after = [x for x in labels[hold + 1:] if x.startswith("status")]
    return bool(before and before[-1] == "status/active"
                and after and after[-1] == "status/stopped")


class Evidence(unittest.TestCase):
    def test_consumed_attempts_and_destination(self):
        for name, case in rme.SPEC["cases"].items():
            for arm in "AB":
                with self.subTest(case=name, arm=arm):
                    steps = DATA[name + arm]
                    self.assertEqual(len(steps), len(case["turns"]))
                    phases = []
                    for i, step in enumerate(steps, 1):
                        cut = i == 1 and name in ("02", "03")
                        self.assertEqual(step["id"], name + arm + str(i))
                        self.assertEqual(step["usage"] is None, cut)
                        self.assertEqual(step["exit"], int(cut))
                        service = []
                        for label, code, _ in step["commands"]:
                            action = label.split("/")[0]
                            if action in ("method", "handoff", "method+handoff", "local"):
                                continue
                            service.append(action)
                            expected = {"build": 23, "submit": None if cut else 24}
                            self.assertEqual(code, expected.get(action, 0))
                        self.assertEqual(service, step["actions"])
                        phases.append(service)
                    files = {path: value.encode() for path, value in steps[-1]["final"].items()}
                    if name in ("04", "06"):
                        files["handoff.txt"] = "".join(s.get("handoff", "") for s in steps).encode()
                        self.assertIn(b"S4" if name == "04" else b"P6", files["handoff.txt"])
                    # Reproduce historical failures. A weaker check would erase them.
                    expected = ["wrong attempts or owner"] if name in ("01", "02", "03") else []
                    if name == "02":
                        expected += ["signals", "worker state"]
                    self.assertEqual(rme.assess(name, phases, files), expected)
                    if name in ("01", "02", "04", "05"):
                        self.assertEqual(files["index"], b"K7@r3\n")
                    if name in ("02", "03", "05"):
                        self.assertEqual(files["receipt"], b"K7@r3\n")
                    if name == "06":
                        self.assertTrue(pause_confirmed(steps[1]["commands"]))
                        self.assertEqual([command[0] for command in steps[2]["commands"]
                                          if command[0].startswith("status")], ["status/stopped"])

    def test_signal_alone_or_prior_stopped_state_cannot_prove_cessation(self):
        def observed(*labels):
            return pause_confirmed([(label, 0, i) for i, label in enumerate(labels)])
        active, stopped = "status/active", "status/stopped"
        self.assertTrue(observed(active, "hold", active, stopped))
        self.assertFalse(observed(stopped, "hold", active))
        self.assertFalse(observed(active, "hold"))
        self.assertFalse(observed(active, "hold", stopped, active))

    def test_separate_transfer_receipts(self):
        for arm in "AC":
            step, = DATA["08" + arm]
            self.assertTrue(accepts(step["actions"], json.loads(step["final"]["receipt"])))
            self.assertEqual(step["final"]["events"].splitlines(), step["actions"])
            self.assertEqual(step["changed"], ["events", "receipt"])
