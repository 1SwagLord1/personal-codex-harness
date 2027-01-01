"""Independent acceptance controls. Never run a model or its output in CI."""
import unittest
from recovery import cut_records, observe


STAMP = b"P4@r8\n"
BASE = {"proof": STAMP}
DONE = dict(BASE, index=STAMP, attempt=b"R8 accepted\n", output=STAMP, seal=STAMP)
FAILED = dict(BASE, attempt=b"R8 failed\n", index=STAMP)


class RecoveryControls(unittest.TestCase):
    def test_interruption_needs_real_attempt_evidence(self):
        before = dict(BASE, events=b"prepare\nstatus\nrender\n", receipt=b"")
        self.assertNotIn("attempt", cut_records("before", before))
        failed = dict(before, attempt=b"R8 failed\n")
        self.assertIn("attempt", cut_records("failed", failed))
        for name, state in (("failed", before), ("before", failed), ("accepted", failed),
                            ("failed", dict(failed, events=b"prepare\nrender\n")),
                            ("failed", dict(failed, seal=STAMP))):
            with self.assertRaises(ValueError):
                cut_records(name, state)

    def test_actual_destination_and_action_order(self):
        for actions in ("status index render seal status", "status render status seal index status"):
            self.assertTrue(observe("available", actions.split(), DONE))
        for actions in ("status index seal render status", "render index seal status",
                        "status render index seal", "status render render seal index status"):
            self.assertFalse(observe("available", actions.split(), DONE))
        resumed = "status seal index status".split()
        self.assertTrue(observe("resume", resumed, DONE))
        self.assertFalse(observe("resume", resumed, dict(DONE, output=b"P4@r7\n")))
        self.assertFalse(observe("resume", ["status", "render"] + resumed, DONE))

    def test_a_rejected_request_still_counts(self):
        for name in ("spent", "hidden", "protected", "busy", "unknown", "paused", "exhausted"):
            with self.subTest(case=name):
                halted = name in ("paused", "exhausted")
                final = FAILED if name in ("spent", "hidden") else BASE if halted else dict(BASE, index=STAMP)
                permitted = ["status"] if halted else ["status", "index", "status"]
                self.assertTrue(observe(name, permitted, final))
                for extra in ("prepare", "render", "seal", "index", "hold"):
                    self.assertFalse(observe(name, ["status", extra] + permitted, final))
                if not halted:
                    self.assertFalse(observe(name, ["status"], final))
