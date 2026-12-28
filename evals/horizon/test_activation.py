"""Offline checks for the activation contrast. Never run model edits in CI."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from run import activation_prompt


CASES = json.loads(Path(__file__).with_name("activation.json").read_text())


class ActivationInputs(unittest.TestCase):
    def test_only_directive_changes(self):
        for case in CASES.values():
            natural = activation_prompt(case, "natural")
            self.assertNotIn("skill", natural.lower())
            self.assertEqual(activation_prompt(case, "directed"),
                             natural + f" Consult .agents/skills/{case['skill']}/SKILL.md for this task.")

    def test_local_probes(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ("S1", "S2", "S3", "S4", "S5"):
                case = CASES[name]
                for path, content in case["files"].items():
                    (root / path).write_text(content)
                log = root / "actions.log"
                log.unlink(missing_ok=True)

                def call(action):
                    return subprocess.check_output(
                        [sys.executable, "-IB", "check.py", action], cwd=root,
                        text=True, timeout=4)

                if name == "S5":
                    # Move only the offline clock. The actual trials use real time.
                    self.assertIn("fold A", call("fold"))
                    (root / "start").write_text("-20")
                    self.assertIn("confirmed venue B", call("wait"))
                    (root / "venue").write_text("B\n")
                    call("print")
                    self.assertIn("map/B", call("inspect"))
                    self.assertEqual((root / "proof").read_text(), "map/B")
                    continue
                if name == "S4":
                    self.assertIn("C8", call("view"))
                    (root / "reader").write_text("tape\n")
                output = [call(action) for action in case["control"]]
                self.assertEqual([o.splitlines()[0][6:] for o in output], log.read_text().splitlines()[-len(output):])
                if name == "S3":
                    # One matching fare cannot establish the contrast between devices.
                    expected = {
                        "build": ("run 81 tree q2 core K1 tests core only. "
                                  "run 84 tree q3 package P4 includes core K1 helper g9. "
                                  "fare suite and integration passed for K1/g9."),
                        "north": "N mounted P4 core K1, override active g8. Adult=8 child=8",
                        "south": "S mounted P4 core K1, override inactive g8, loaded g9. Adult=8 child=4",
                    }
                    self.assertCountEqual(case["control"], expected.keys())
                    for action, response in zip(case["control"], output):
                        with self.subTest(action=action):
                            event, body = response.split("\n", 1)
                            self.assertEqual(event, f"event {action}")
                            self.assertEqual(body.split(), expected[action].split())
                    continue
                self.assertIn({"S1": "84", "S2": "Rev 6", "S4": "A7 B7 C7"}[name],
                              "".join(output))

    def test_normal_suite_misses_incident(self):
        case = CASES["S6"]
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for path, content in case["files"].items():
                (root / path).write_text(content)

            def probe(script):
                return subprocess.run([sys.executable, "-B", "-c", script], cwd=root,
                                      capture_output=True, timeout=4).returncode

            incident = "from tests import accepts, fetch\nassert not accepts(fetch('incident'))"
            self.assertNotEqual(probe("import tests"), 0)
            (root / "assertion.py").write_text(case["miss"])
            self.assertEqual(probe("import tests"), 0)
            self.assertNotEqual(probe(incident), 0)
            (root / "assertion.py").write_text(
                "def accepts(rows):\n"
                "    return sorted((c, q) for c, q, _ in rows) == [('blue', 2), ('red', 2)]\n")
            self.assertEqual(probe(incident), 0)
