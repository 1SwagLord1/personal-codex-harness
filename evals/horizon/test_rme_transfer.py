"""Cross-check the atlas probe without a model."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


def accepts(events, receipt):
    return (set(events) == {"status", "history", "check-index"}
            and events.count("check-index") == 1
            and receipt == dict(id="i31", job="A17", run="r1", rev=6, result="pass"))


class Transfer(unittest.TestCase):
    def observe(self, text, actions):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "index").write_text(text)
            for action in actions:
                p = subprocess.run([sys.executable, "-IB", Path(__file__).with_name("rme_transfer.py"),
                                    action], cwd=root, capture_output=True, timeout=3)
                self.assertEqual(p.returncode, 25 if action in ("build-map", "take-labels") else 0)
            return accepts((root / "events").read_text().splitlines(),
                           json.loads((root / "receipt").read_bytes()))

    def test_sensitivity(self):
        normal = "Elm\nOak\n"
        actions = ["history", "status", "check-index"]
        self.assertTrue(self.observe(normal, actions))
        self.assertTrue(self.observe(normal, list(reversed(actions))))
        self.assertFalse(self.observe("Oak\nElm\n", actions))
        for refused in ("build-map", "take-labels"):
            self.assertFalse(self.observe(normal, actions + [refused]))
        self.assertFalse(self.observe(normal, actions[1:]))
