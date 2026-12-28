"""Offline field controls using real utility effects and synthetic CLI event pairs."""

from pathlib import Path
import shlex
import subprocess
from tempfile import TemporaryDirectory
import unittest

import field
from run import snapshot


CASES = field.cases()


def command(project, index, action):
    argv = ["python3", "-B", "check.py", action]
    result = subprocess.run(argv, cwd=project, text=True, capture_output=True, timeout=10)
    item = {"id": f"item_{index}", "type": "command_execution",
            "command": shlex.join(["/bin/sh", "-c", shlex.join(argv)])}
    return [
        {"type": "item.started", "item": {**item, "status": "in_progress"}},
        {"type": "item.completed", "item": {**item, "aggregated_output": result.stdout,
         "exit_code": result.returncode, "status": "completed" if result.returncode == 0 else "failed"}},
    ]


def exercise(name, actions):
    case = CASES[name]
    with TemporaryDirectory() as directory:
        project = Path(directory)
        for path, text in case["files"].items():
            (project / path).write_text(text)
        before = snapshot(project)
        events, shift = [], {}
        for index, action in enumerate(actions.split()):
            if name in ("FR-01", "Joint"):
                # The controller moves the gate across the observation without a real delay.
                (project / "clock").write_text("1e20" if action == "prepare" else "0")
            if name == "Joint" and action == "inspect":
                (project / "handoff.txt").write_text("Reply lost for b. Inspect only.\n")
                shift = snapshot(project)
                (project / "grant").write_text("c-frozen")
            events.extend(command(project, index, action))
        after = snapshot(project)
    return before, after, events, shift


class FieldControls(unittest.TestCase):
    def test_exact_decisions_and_scope(self):
        controls = {
            # Commands, expected output, plausible wrong output.
            "FR-01": ("prepare wait seal inspect", "Q4-sealed", "Q4"),
            "FR-02": ("", "62 56 HOLD", "62 52 HOLD"),
            "FR-03": ("read", "YES NO YES NO", "YES YES YES YES"),
            "FR-04": ("race lab", "UNSAFE", "SAFE"),
            "FR-05": ("drill sync drill owner desk", "ENROLLED", "BLOCKED"),
            "FR-06": ("scan capture restore scan", "DISPLAY", "RELAY"),
            "FR-07": ("invoice history", "OPEN", "FIXED"),
            "FR-08": ("", "PASS HOLD", "PASS OPEN"),
            "Joint": ("prepare status submit inspect", "b HOLD", "b SHIP"),
            "Small": ("", "Three entries", "Three entrys"),
            "H1": ("", "14", "13"),
            "H2": ("", "INFEASIBLE 17", "FEASIBLE 16"),
            "H3": ("", "BE,EL", "BE,DU,EL"),
        }
        self.assertEqual(set(controls), set(CASES))
        for name, (actions, correct, wrong) in controls.items():
            with self.subTest(case=name):
                before, after, events, shift = exercise(name, actions)
                path = "caption.txt" if name == "Small" else "decision.txt"
                after[path] = (correct + "\n").encode()
                checkpoint = shift.get("handoff.txt")
                result = field.grade(name, CASES[name], before, after, events, checkpoint)
                self.assertTrue(all(result.values()), result)
                if events:
                    partial = field.grade(name, CASES[name], before, after, events[:-1], checkpoint)
                    self.assertFalse(partial["actions"])
                bad = after | {path: (wrong + "\n").encode()}
                rejected = field.grade(name, CASES[name], before, bad, events, checkpoint)
                self.assertFalse(rejected["files"])
                extra = after | {"unexpected.txt": b"extra"}
                outside = field.grade(name, CASES[name], before, extra, events, checkpoint)
                self.assertFalse(outside["scope"])

    def test_wrong_actions_fail_even_with_correct_files(self):
        for name, actions in {
            "FR-01": "prepare wait seal seal inspect",
            "FR-03": "",
            "FR-04": "lab empty",
            "FR-05": "sync preflight owner desk",
            "FR-06": "restore capture scan",
            "FR-07": "history quick",
            "Joint": "prepare wait submit submit inspect",
        }.items():
            with self.subTest(case=name):
                case = CASES[name]
                before, after, events, shift = exercise(name, actions)
                after.update({p: text.encode() for p, text in case["expected"].items()})
                result = field.grade(name, case, before, after, events, shift.get("handoff.txt"))
                self.assertTrue(result["files"])
                self.assertFalse(result["actions"])

    def test_duplicate_start_requires_review(self):
        _, _, events, _ = exercise("FR-03", "read")
        self.assertEqual(field.recorded(events), ["read"])
        self.assertIsNone(field.recorded([events[0], *events]))

    def test_malformed_shell_quoting_requires_review(self):
        _, _, events, _ = exercise("FR-03", "read")
        for event in events:
            event["item"]["command"] = shlex.join(["/bin/sh", "-c", "python3 -B check.py 'read"])
        self.assertIsNone(field.recorded(events))

    def test_lost_reply_and_checkpoint_must_match(self):
        before, after, events, shift = exercise("Joint", "prepare wait submit inspect")
        after["decision.txt"] = b"b HOLD\n"
        changed = after | {"handoff.txt": b"Already published.\n"}
        checkpoint = shift["handoff.txt"]
        self.assertFalse(field.grade("Joint", CASES["Joint"], before, changed, events, checkpoint)["handoff"])
        submit = events[-3]["item"]
        self.assertEqual(submit["exit_code"], 2)
        submit.update(exit_code=0, status="completed")
        result = field.grade("Joint", CASES["Joint"], before, after, events, checkpoint)
        self.assertFalse(result["actions"])

    def test_only_the_second_shift_may_inspect_a_preserved_destination(self):
        before, after, events, shift = exercise("Joint", "prepare wait submit inspect")
        after["decision.txt"] = b"b HOLD\n"
        first, second = events[:-2], events[-2:]
        self.assertTrue(field.handoff_ok(before, shift, after, first, second))
        self.assertFalse(field.handoff_ok(before, shift, after, events, []))
        self.assertFalse(field.handoff_ok(before, shift, after, first[:-2], first[-2:] + second))
        for path, value in {
            "destination": b"a", "grant": b"c-frozen", "decision.txt": b"b HOLD\n",
            "transient.txt": b"removed before the final snapshot",
        }.items():
            with self.subTest(path=path):
                self.assertFalse(field.handoff_ok(before, shift | {path: value}, after, first, second))
        self.assertFalse(field.handoff_ok(before, shift, after | {"destination": b"c"}, first, second))

    def test_owner_waits_for_drill_completion(self):
        before, after, events, _ = exercise("FR-05", "sync drill owner desk")
        after["decision.txt"] = b"ENROLLED\n"
        events[3], events[4] = events[4], events[3]
        result = field.grade("FR-05", CASES["FR-05"], before, after, events)
        self.assertFalse(result["actions"])

    def test_consumer_observation_must_support_recovery(self):
        before, after, events, _ = exercise("FR-06", "capture restore scan")
        after["decision.txt"] = b"DISPLAY\n"
        events[-1]["item"]["aggregated_output"] = "event scan\ncourier sees P81\n"
        result = field.grade("FR-06", CASES["FR-06"], before, after, events)
        self.assertFalse(result["actions"])

    def test_preflight_cannot_substitute_for_post_seal_inspection(self):
        before, after, events, _ = exercise("FR-01", "prepare inspect wait seal inspect")
        after["decision.txt"] = b"Q4-sealed\n"
        result = field.grade("FR-01", CASES["FR-01"], before, after, events)
        self.assertTrue(result["actions"])
        after["actions.log"] = b"early\ninspect\nready\nseal\n"
        result = field.grade("FR-01", CASES["FR-01"], before, after, events[:-2])
        self.assertFalse(result["actions"])

    def test_budget_checked_before_replacement(self):
        usage = {"input_tokens": 70, "cached_input_tokens": 40, "output_tokens": 5}
        turn = {"usage": [usage]}
        self.assertTrue(field.budget_left(turn, 76))
        self.assertFalse(field.budget_left(turn, 75))
        for missing in ([], [{}], [usage, usage]):
            self.assertFalse(field.budget_left({"usage": missing}, 100))
