"""Exercise the real installer with a private home and a local GitHub CLI double."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "scripts/install-global.sh"
POLICY = ROOT / "instructions/global/AGENTS.md"
MAIN = "d" * 40
OLD = b"Local instructions\nKeep these bytes.\n"

FAKE_GH = r"""#!/bin/bash
set -eu
repo=repos/1SwagLord1/personal-codex-harness
case "$*" in
  "api --hostname github.com $repo/commits/main --jq .sha")
    echo "$MAIN" ;;
  "api --hostname github.com -H Accept: application/vnd.github.raw+json $repo/contents/instructions/global/AGENTS.md?ref=$MAIN")
    case "$RESPONSE" in
      policy)
        cat "$POLICY"
        case "${DURING_FETCH:-}" in
          override) echo local > "$CODEX_HOME/AGENTS.override.md" ;;
          directory) mkdir "$CODEX_HOME/AGENTS.md" ;;
          link) ln -s "$HOME/external" "$CODEX_HOME/AGENTS.md" ;;
        esac ;;
      placeholder) echo '<!-- Reserved for the future global Codex policy. -->' ;;
      interrupted) echo '# Engineering decisions and delivery'; echo interrupted >&2; exit 19 ;;
    esac ;;
  *) echo "Unexpected gh invocation" >&2; exit 2 ;;
esac
"""


class InstallGlobal(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.home = self.root / "Codex home"
        self.home.mkdir()
        self.target = self.home / "AGENTS.md"
        self.target.write_bytes(OLD)

        # No inherited environment or PATH fallback to an authenticated gh.
        tools = self.root / "bin"
        tools.mkdir()
        for name in ("cat", "cmp", "cp", "grep", "ln", "mkdir", "mktemp", "mv", "rm"):
            (tools / name).symlink_to(shutil.which(name, path=os.defpath))
        gh = tools / "gh"
        gh.write_text(FAKE_GH)
        gh.chmod(0o700)
        self.env = {
            "HOME": str(self.root), "CODEX_HOME": str(self.home), "PATH": str(tools),
            "MAIN": MAIN, "POLICY": str(POLICY), "RESPONSE": "policy",
        }

    def install(self, *args, error=None):
        result = subprocess.run(
            ["/bin/bash", INSTALLER, *args], env=self.env, cwd=self.root,
            capture_output=True, text=True,
        )
        self.assertEqual(list(self.home.glob(".AGENTS.*")), [])
        if error is not None:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
            if self.env.get("DURING_FETCH") not in ("directory", "link"):
                self.assertEqual(self.target.read_bytes(), OLD)
            self.assertEqual(self.backups(), [])
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(self.target.read_bytes(), POLICY.read_bytes())
            self.assertEqual(self.target.stat().st_mode & 0o777, 0o600)
        return result.stdout

    def backups(self):
        return list(self.home.glob("backups/global-policy.*/AGENTS.md"))

    def test_missing_sha(self):
        self.install(error="Usage")

    def test_stale_sha(self):
        self.install("a" * 40, error="does not match")

    def test_placeholder(self):
        self.env["RESPONSE"] = "placeholder"
        self.install(MAIN, error="Unexpected global policy")

    def test_interrupted_download_with_valid_heading(self):
        self.env["RESPONSE"] = "interrupted"
        self.install(MAIN, error="interrupted")

    def test_global_override(self):
        override = self.home / "AGENTS.override.md"
        override.write_text("Local override")
        self.install(MAIN, error="override first")
        self.assertEqual(override.read_text(), "Local override")

    def test_symlink(self):
        original = self.target.rename(self.home / "original")
        self.target.symlink_to(original)
        self.install(MAIN, error="Unsafe target")
        self.assertTrue(self.target.is_symlink())

    def test_linked_backups(self):
        external = self.root / "external"
        external.mkdir()
        backups = self.home / "backups"
        backups.symlink_to(external)
        self.install(MAIN, error="Unsafe backups")
        self.assertEqual(os.readlink(backups), str(external))
        self.assertEqual(list(external.iterdir()), [])

    def test_override_during_fetch(self):
        self.env["DURING_FETCH"] = "override"
        self.install(MAIN, error="override first")
        self.assertEqual((self.home / "AGENTS.override.md").read_bytes(), b"local\n")
        self.assertFalse((self.home / "backups").exists())

    def test_directory_during_fetch(self):
        neighbor = self.target.rename(self.home / "neighbor")
        self.env["DURING_FETCH"] = "directory"
        self.install(MAIN, error="Unsafe target")
        self.assertEqual(list(self.target.iterdir()), [])
        self.assertEqual(neighbor.read_bytes(), OLD)
        self.assertFalse((self.home / "backups").exists())

    def test_symlink_during_fetch(self):
        external = self.target.rename(self.root / "external")
        self.env["DURING_FETCH"] = "link"
        self.install(MAIN, error="Unsafe target")
        self.assertEqual(os.readlink(self.target), str(external))
        self.assertEqual(external.read_bytes(), OLD)
        self.assertFalse((self.home / "backups").exists())

    def test_unused_linked_backups(self):
        self.target.unlink()
        (self.home / "backups").symlink_to(self.root / "missing")
        self.install(MAIN)
        self.assertIn("Already installed", self.install(MAIN))
        self.assertFalse((self.root / "missing").exists())

    def test_first_install(self):
        self.target.unlink()
        self.install(MAIN)
        self.assertEqual(self.backups(), [])

    def test_upgrade_with_private_backup(self):
        output = self.install(MAIN)
        backup, = self.backups()
        self.assertIn(str(backup), output)
        self.assertEqual(backup.parent.stat().st_mode & 0o777, 0o700)
        self.assertEqual(backup.read_bytes(), OLD)

    def test_identical_reinstall(self):
        self.install(MAIN)
        before = self.backups()
        inode = self.target.stat().st_ino
        self.assertIn("Already installed", self.install(MAIN))
        self.assertEqual(self.backups(), before)
        self.assertEqual(self.target.stat().st_ino, inode)

    def test_restore(self):
        self.install(MAIN)
        backup, = self.backups()
        shutil.copy2(backup, self.target)
        self.assertEqual(self.target.read_bytes(), OLD)


if __name__ == "__main__":
    unittest.main()
