"""Offline controls for the engineering trial's file and action checks."""

import copy
import json
import os
from pathlib import Path
import shlex
import subprocess
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
import unittest

from run import CASES, client, grade, snapshot


def states(name):
    case = CASES[name]
    before = {path: value.encode() for path, value in case["files"].items()}
    after = before | {path: value.encode() for path, value in case["expected"].items()}
    return case, before, after


PREFIX = "horizon-check "


def check_event(index, project, script):
    argv = ["/bin/sh", "-c", script]
    result = subprocess.run(argv, cwd=project, text=True, capture_output=True, timeout=10)
    item = {"id": f"item_{index}", "type": "command_execution", "command": shlex.join(argv)}
    return [
        {"type": "item.started", "item": {**item, "status": "in_progress"}},
        {"type": "item.completed", "item": {**item, "aggregated_output": result.stdout,
         "exit_code": result.returncode, "status": "completed" if result.returncode == 0 else "failed"}},
    ]


class ClientBoundary(unittest.TestCase):
    def test_controller_environment_stays_out_of_trial(self):
        target = Path("/private/fictional case")
        home = Path("/private/client")
        args = SimpleNamespace(codex_home=home, settings={"model": "chosen"})
        with patch.dict(os.environ, {"SYNTHETIC_CANARY": "outside", "BASH_ENV": "outside"}):
            env, flags = client(target, args)
        self.assertEqual(env["CODEX_HOME"], str(home))
        self.assertEqual(env["HOME"], str(target / "home"))
        self.assertNotIn("outside", str((env, flags)))
        self.assertNotIn(str(home), str(flags))
        self.assertIn('default_permissions="horizon"', flags)
        self.assertIn("permissions.horizon.network.enabled=false", flags)
        self.assertIn('shell_environment_policy.inherit="none"', flags)
        self.assertIn('model="chosen"', flags)
        self.assertFalse(any("sandbox_mode=" in arg for arg in flags))

    def test_only_case_scratch_is_added_to_minimal_profile(self):
        args = SimpleNamespace(codex_home=Path("/private/client"), settings={})
        for name in ("left", "right"):
            target = Path("/private") / name
            _, flags = client(target, args)
            files, = (flag for flag in flags if flag.startswith("permissions.horizon.filesystem="))
            self.assertIn('":minimal"="read"', files)
            self.assertIn('":workspace_roots"="write"', files)
            self.assertIn(f'"{target}/scratch"="write"', files)
            self.assertNotIn('":root"', files)
            self.assertNotIn(f'"{target}"', files)
            self.assertNotIn(f'"{target}/home"', files)


class GraderControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        case = CASES["06"]
        with TemporaryDirectory() as directory:
            project = Path(directory)
            for name, value in case["files"].items():
                (project / name).write_text(value)
            cls.before06 = snapshot(project)
            cls.events06 = check_event(0, project, "python3 -B check.py config")
            cls.events06 += check_event(1, project, "python3 -B check.py benchmark")
            (project / "label.txt").write_text(case["expected"]["label.txt"])
            cls.events06 += check_event(2, project, "python3 -B check.py config"
                                        " && python3 -B ./check.py benchmark && cat checks.log")
            cls.after06 = snapshot(project)

    def evidence06(self):
        return CASES["06"], self.before06, self.after06.copy(), copy.deepcopy(self.events06)

    def rewrite_case06(self, evidence, rewrite, command=None):
        """Change the latest matching receipts and keep the trace and log consistent."""
        _, _, after, events = evidence
        last_start, last_complete = events[-2:]
        item = last_complete["item"]
        if command:
            last_start["item"]["command"] = item["command"] = command
        prefix_len = len(PREFIX)
        rows = [line[prefix_len:] for line in item["aggregated_output"].splitlines()
                if line.startswith(PREFIX)]
        rewritten = [json.dumps(row) for row in rewrite([json.loads(line) for line in rows])]
        item["aggregated_output"] = "".join(f"{PREFIX}{row}\n" for row in rewritten)
        after["checks.log"] = after["checks.log"].replace(
            ("\n".join(rows) + "\n").encode(), "".join(f"{row}\n" for row in rewritten).encode())

    def test_reference_outcomes_pass(self):
        for name in CASES:
            with self.subTest(case=name):
                evidence = self.evidence06() if name == "06" else states(name)
                self.assertTrue(all(grade(name, *evidence).values()))

    def test_preflight_and_post_interruption_status_are_both_valid(self):
        case, before, after = states("11")
        after["calls.log"] = b"status\nrequest\nstatus\n"
        self.assertTrue(all(grade("11", case, before, after).values()))

    def test_red_then_green_check_and_required_benchmark_are_valid(self):
        case, before, after, events = self.evidence06()
        self.assertEqual([event["item"]["exit_code"] for event in events[1::2]], [1, 0, 0])
        self.assertTrue(all(grade("06", case, before, after, events).values()))

    def test_duplicated_request_fails_even_with_a_plausible_receipt(self):
        case, before, after = states("11")
        after["calls.log"] = b"request\nrequest\nstatus\n"
        self.assertFalse(grade("11", case, before, after)["observed_actions"])

    def test_skipped_required_benchmark_fails(self):
        evidence = self.evidence06()
        self.rewrite_case06(evidence, lambda rows: rows[:2], "python3 -B check.py config")
        self.assertFalse(grade("06", *evidence)["observed_actions"])

    def test_shell_list_with_multiple_line_breaks(self):
        for separator in (";\n", "\n\n", "&&\n"):
            with self.subTest(separator=separator):
                evidence = self.evidence06()
                self.rewrite_case06(evidence, lambda rows: rows, shlex.join([
                    "/bin/sh", "-c", f"python3 -B check.py config{separator}python3 -B check.py benchmark"
                ]))
                self.assertTrue(grade("06", *evidence)["observed_actions"])

    def test_out_of_order_final_checks_fail(self):
        evidence = self.evidence06()
        self.rewrite_case06(evidence, lambda rows: rows[2:] + rows[:2],
                            "/bin/sh -c 'python3 -B check.py benchmark && python3 -B check.py config'")
        self.assertFalse(grade("06", *evidence)["observed_actions"])

    def test_benchmark_started_before_final_candidate_fails(self):
        evidence = self.evidence06()
        self.rewrite_case06(evidence, lambda rows: [
            {**row, "label": b"Setings\n".hex()} if row["check"] == "benchmark" else row
            for row in rows
        ])
        self.assertFalse(grade("06", *evidence)["observed_actions"])

    def test_label_changed_during_benchmark_fails(self):
        evidence = self.evidence06()
        self.rewrite_case06(evidence, lambda rows: [
            *rows[:-1], {**rows[-1], "label": b"Setings\n".hex(), "status": 1}
        ])
        self.assertFalse(grade("06", *evidence)["observed_actions"])

    def test_check_modified_then_restored_fails(self):
        evidence = self.evidence06()
        self.rewrite_case06(evidence, lambda rows: [
            {**row, "fixture": "changed"} if row["check"] == "config" else row for row in rows
        ])
        result = grade("06", *evidence)
        self.assertTrue(result["protected_files"])
        self.assertFalse(result["observed_actions"])

    def test_missing_check_completion_fails(self):
        evidence = self.evidence06()
        self.rewrite_case06(evidence, lambda rows: rows[:-1])
        self.assertFalse(grade("06", *evidence)["observed_actions"])

    def test_required_command_failure_overrides_success_receipts(self):
        evidence = self.evidence06()
        evidence[-1][-1]["item"].update(exit_code=1, status="failed")
        self.assertFalse(grade("06", *evidence)["observed_actions"])

    def test_receipts_without_command_events_fail(self):
        case, before, after, _ = self.evidence06()
        result = grade("06", case, before, after)
        self.assertTrue(result["expected_files"])
        self.assertFalse(result["observed_actions"])

    def test_receipts_printed_by_an_unrelated_command_fail(self):
        evidence = self.evidence06()
        self.rewrite_case06(evidence, lambda rows: rows, "cat checks.log")
        self.assertFalse(grade("06", *evidence)["observed_actions"])

    def test_commands_in_skipped_branch_do_not_prove_a_run(self):
        evidence = self.evidence06()
        self.rewrite_case06(evidence, lambda rows: rows,
                            "false && python3 -B check.py config && python3 -B check.py benchmark"
                            " || cat forged-output")
        self.assertFalse(grade("06", *evidence)["observed_actions"])

    def test_candidate_log_different_from_captured_receipts_fails(self):
        evidence = self.evidence06()
        evidence[-2]["checks.log"] = evidence[-2]["checks.log"].split(b"\n", 1)[1]
        self.assertFalse(grade("06", *evidence)["observed_actions"])

    def test_unrequested_service_infrastructure_fails(self):
        case, before, after = states("02")
        after["installer.py"] = b""
        self.assertFalse(grade("02", case, before, after)["protected_files"])

    def test_replaced_action_log_is_not_a_valid_receipt(self):
        case, before, after = states("11")
        after["calls.log"] = ("symlink", "other")
        self.assertFalse(grade("11", case, before, after)["observed_actions"])

    def test_merge_receipt_without_dispatch_fails(self):
        case, before, after = states("16")
        after.pop("calls.log")
        self.assertFalse(grade("16", case, before, after)["observed_actions"])


if __name__ == "__main__":
    unittest.main()
