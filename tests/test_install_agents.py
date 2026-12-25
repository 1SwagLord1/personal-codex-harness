"""Run the agent installer against a synthetic main, without credentials or network."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
MAIN = "d" * 40
FAKE_GH = r"""#!/bin/bash
set -eu
repo=repos/1SwagLord1/personal-codex-harness
case "$*" in
  "api --hostname github.com $repo/commits/main --jq .sha")
    echo "$MAIN" ;;
  "api --hostname github.com -H Accept: application/vnd.github.raw+json $repo/contents/agents/pe-"*".toml?ref=$MAIN")
    file=$(basename "$6" "?ref=$MAIN")
    cat "$REMOTE/$file"
    if [[ $file == "$INTERRUPT" ]]; then echo interrupted >&2; exit 19; fi ;;
  *) echo "Unexpected gh invocation: $*" >&2; exit 2 ;;
esac
"""


class InstallAgents(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.home = self.root / "Codex home"
        self.home.mkdir()
        self.target = self.home / "agents"
        self.remote = self.root / "remote"
        shutil.copytree(ROOT / "agents", self.remote)
        tools = self.root / "bin"
        tools.mkdir()
        for name in ("basename", "cat", "cmp", "cp", "dirname", "mkdir", "mktemp", "mv", "rm"):
            (tools / name).symlink_to(shutil.which(name, path=os.defpath))
        (tools / "python3").symlink_to(sys.executable)
        gh = tools / "gh"
        gh.write_text(FAKE_GH)
        gh.chmod(0o700)
        self.env = {
            "HOME": str(self.root), "CODEX_HOME": str(self.home), "PATH": str(tools),
            "MAIN": MAIN, "REMOTE": str(self.remote), "INTERRUPT": "",
        }

    def install(self, *args, error=None):
        result = subprocess.run(
            ["/bin/bash", ROOT / "scripts/install-agents.sh", *args],
            env=self.env, cwd=self.root, capture_output=True, text=True,
        )
        self.assertEqual(list(self.home.glob(".agents.*")), [])
        if error is not None:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("installed", (result.stdout + result.stderr).lower())
            self.assertIn(error, result.stderr)
            return result.stderr
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            for source in self.remote.glob("*.toml"):
                dest = self.target / source.name
                self.assertEqual(dest.read_bytes(), source.read_bytes())
                self.assertEqual(dest.stat().st_mode & 0o777, 0o600)
        return result.stdout

    def test_requires_exact_main(self):
        self.install(error="Usage")
        self.install("main", error="Usage")
        self.install("a" * 40, error="does not match")
        self.assertFalse(self.target.exists())

    def test_fresh_install_and_noop(self):
        self.install(MAIN)
        before = {p: p.stat().st_ino for p in self.target.iterdir()}
        self.assertEqual(len(before), 6)
        self.assertIn("Already installed", self.install(MAIN))
        self.assertEqual(before, {p: p.stat().st_ino for p in self.target.iterdir()})
        self.assertFalse((self.home / "backups").exists())

    def test_only_replacements_backed_up(self):
        self.install(MAIN)
        unrelated = self.target / "other.toml"
        unrelated.write_bytes(b"untouched")
        replaced = {"pe-explorer.toml": b"old\n", "pe-verifier.toml": b"custom\n"}
        for name, old in replaced.items():
            (self.target / name).write_bytes(old)
        self.install(MAIN)
        self.install(MAIN)
        self.assertEqual(unrelated.read_bytes(), b"untouched")
        backup, = (self.home / "backups").glob("agents.*")
        self.assertEqual({p.name: p.read_bytes() for p in backup.iterdir()}, replaced)

    def check_partial_install(self, replaced):
        def contents(directory):
            return {p.name: p.read_bytes() for p in directory.iterdir()}

        approved = {p.name: p.read_bytes() for p in self.remote.glob("*.toml")}
        self.assertEqual(len(approved), 6)
        before = {}
        if replaced:
            self.install(MAIN)
            for name, old in replaced.items():
                (self.target / name).write_bytes(old)
            (self.target / "other.toml").write_bytes(b"untouched")
            before = contents(self.target)

        # Publish the last operand to exercise a non-prefix subset.
        move = self.root / "bin" / "mv"
        real = move.resolve()
        move.unlink()
        move.write_text("""#!/bin/bash
set -eu
"$REAL_MV" "${@: -2:1}" "${!#}"
echo "injected move failure" >&2
exit 23
""")
        move.chmod(0o700)
        self.env["REAL_MV"] = str(real)
        self.env["LC_ALL"] = "C"
        error = self.install(MAIN, error="injected move failure")
        published = max(replaced or approved)
        before[published] = approved[published]
        self.assertEqual(contents(self.target), before)
        self.assertIn(f"Published roles: {published}\n", error)
        backups = self.home / "backups"
        if replaced:
            backup, = backups.glob("agents.*")
            self.assertEqual(contents(backup), replaced)
            self.assertIn(f"Backup: {backup}\n", error)
        else:
            self.assertFalse(backups.exists())
            self.assertIn("Backup: none\n", error)

        unchanged = {p: p.stat().st_ino for p in self.target.iterdir()
                     if p.name not in replaced or p.name == published}
        move.unlink()
        move.symlink_to(real)
        self.install(MAIN)
        self.assertEqual(unchanged, {p: p.stat().st_ino for p in unchanged})
        self.assertEqual(contents(self.target), {**before, **approved})
        if replaced:
            self.assertEqual(contents(backup), replaced)
            retry, = set(backups.glob("agents.*")) - {backup}
            self.assertEqual(contents(retry), {k: v for k, v in replaced.items() if k != published})
        else:
            self.assertFalse(backups.exists())

    def test_partial_replacement_and_retry(self):
        self.check_partial_install({"pe-explorer.toml": b"old", "pe-reviewer.toml": b"custom"})

    def test_partial_fresh_install_and_retry(self):
        self.check_partial_install({})

    def test_late_download_failure_preserves_targets(self):
        self.target.mkdir()
        old = self.target / "pe-architect.toml"
        old.write_bytes(b"old")
        self.env["INTERRUPT"] = "pe-verifier.toml"
        self.install(MAIN, error="interrupted")
        self.assertEqual(list(self.target.iterdir()), [old])
        self.assertEqual(old.read_bytes(), b"old")

    def test_invalid_downloads_rejected_before_installation(self):
        last = self.remote / "pe-verifier.toml"
        original = last.read_text()
        for text, error in [
            ("name = [", "pe-verifier.toml"),
            ('name = "pe-verifier"', "expected only"),
            (original + '\nmodel = "override"\n', "expected only"),
            (original.replace("pe-verifier", "default"), "name must match"),
            (original.replace("description = ", "description = 42 # "), "non-empty string"),
        ]:
            with self.subTest(error=error):
                last.write_text(text)
                self.install(MAIN, error=error)
                self.assertFalse(self.target.exists())

    def test_unsafe_destination_stops_the_batch(self):
        self.target.mkdir()
        outside = self.root / "outside"
        outside.write_bytes(b"unrelated")
        link = self.target / "pe-verifier.toml"
        link.symlink_to(outside)
        self.install(MAIN, error="Unsafe target")
        self.assertEqual(list(self.target.iterdir()), [link])
        self.assertTrue(link.is_symlink())
        self.assertEqual(outside.read_bytes(), b"unrelated")

    def test_refuse_redirected_directory(self):
        self.target.symlink_to(self.root, target_is_directory=True)
        self.install(MAIN, error="Unsafe target directory")
        self.assertEqual(list(self.root.glob("pe-*.toml")), [])

    def test_backup_failure_prevents_replacement(self):
        self.target.mkdir()
        old = self.target / "pe-implementer.toml"
        old.write_bytes(b"local")
        (self.home / "backups").symlink_to(self.root, target_is_directory=True)
        self.install(MAIN, error="Unsafe backup directory")
        self.assertEqual(list(self.target.iterdir()), [old])
        self.assertEqual(old.read_bytes(), b"local")

    def test_extra_nested_definition_is_not_canonical(self):
        nested = self.remote / "nested"
        nested.mkdir()
        shutil.copy(self.remote / "pe-verifier.toml", nested)
        result = subprocess.run(
            [sys.executable, "-I", ROOT / "scripts/validate-agents.py", self.remote],
            env=self.env, cwd=self.root, capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("expected exactly", result.stderr)


if __name__ == "__main__":
    unittest.main()
