"""Exercise the installed plugin verifier offline with a real local Git archive."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


VERIFY = Path(__file__).resolve().parents[1] / "scripts/verify-install.sh"
REPO = "https://github.com/1SwagLord1/personal-codex-harness.git"
PLUGIN = "personal-engineering"
VERSION = "1.2.3"


def snapshot(root):
    return {p.relative_to(root): p.read_bytes() if p.is_file() else None
            for p in root.rglob("*") if ".git" not in p.relative_to(root).parts}


class VerifyInstall(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        home = self.root / "home"
        commands = self.root / "bin"
        self.tmp = self.root / "scratch space"
        self.repo = self.root / "local marketplace"
        for path in (home, commands, self.tmp, self.repo):
            path.mkdir()
        self.env = {
            "HOME": str(home), "TMPDIR": str(self.tmp),
            "EXPECTED_SCRATCH": str(self.tmp),
            "PATH": str(commands) + os.pathsep + os.environ["PATH"],
            "REAL_GIT": shutil.which("git"),
            "GIT_CONFIG_NOSYSTEM": "1", "GIT_ALLOW_PROTOCOL": "",
            "GIT_TERMINAL_PROMPT": "0", "EXPECTED_REPO": REPO,
        }
        self.source = self.repo / "plugins" / PLUGIN
        self.source.mkdir(parents=True)
        (self.source / "plugin.json").write_text(json.dumps({
            "name": PLUGIN, "version": VERSION,
        }))
        (self.source / "payload.txt").write_bytes(b"accepted content\n")
        self.catalog = self.repo / ".agents/plugins/marketplace.json"
        self.catalog.parent.mkdir(parents=True)
        self.catalog.write_text('{"name":"personal-harness"}')
        self.git("init", "-b", "main")
        self.git("add", ".")
        for label in ("previous", "current"):
            self.git("-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                     "commit", "--allow-empty", "-m", label)
        self.main = self.git("rev-parse", "main")
        self.env["MAIN"] = self.main
        self.cache = home / ".codex/plugins/cache/personal-harness" / PLUGIN / VERSION
        shutil.copytree(self.source, self.cache)
        self.env["LIST_JSON"] = json.dumps({"installed": [{
            "pluginId": PLUGIN + "@personal-harness",
            "installed": True, "enabled": True, "version": VERSION,
            "marketplaceSource": {"sourceType": "git", "source": REPO},
            "source": {"path": str(self.source)},
        }]})
        codex = commands / "codex"
        codex.write_text(r"""#!/bin/sh
[ "$*" = "plugin list --marketplace personal-harness --json" ] || exit 2
[ "$(dirname "$PWD")" = "$EXPECTED_SCRATCH" ] || exit 3
if [ "${FAIL_CODEX:-}" = 1 ]; then
    printf 'Controlled codex failure in %s\n' "$PWD" >&2
    exit 42
fi
echo "$LIST_JSON"
""")
        git = commands / "git"
        git.write_text(r"""#!/bin/sh
if [ "$1" = ls-remote ]; then
    [ "$*" = "ls-remote --exit-code $EXPECTED_REPO refs/heads/main" ] || exit 2
    printf '%s\trefs/heads/main\n' "$MAIN"
else
    exec "$REAL_GIT" "$@"
fi
""")
        for command in (codex, git):
            command.chmod(0o700)

    def git(self, *args):
        return subprocess.check_output([self.env["REAL_GIT"], *args], cwd=self.repo,
                                       env=self.env, text=True).strip()

    def verify(self, status, message):
        before = snapshot(self.root)
        result = subprocess.run(["bash", str(VERIFY)], cwd=self.root, env=self.env,
                                text=True, capture_output=True)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, status, output)
        self.assertIn(message, output)
        if status:
            self.assertNotIn("matches main", output)
        self.assertEqual(snapshot(self.root), before)

    def matching(self):
        self.verify(0, f"{PLUGIN}@personal-harness {VERSION} matches main {self.main}")

    def test_exactly_one_target_before_checking_flags(self):
        target = json.loads(self.env["LIST_JSON"])["installed"][0]
        other = dict(target, pluginId="other@personal-harness", version="4.5.6",
                     source={"path": str(self.repo / "plugins/other")})
        for records in ([other], [target, target], [target, dict(target, enabled=False)],
                        [dict(target, installed=False), target]):
            with self.subTest(records=records):
                self.env["LIST_JSON"] = json.dumps({"installed": records})
                self.verify(1, PLUGIN)

        self.env["LIST_JSON"] = json.dumps({"installed": [other, target]})
        self.matching()

    def test_strict_installation_fields(self):
        target = json.loads(self.env["LIST_JSON"])["installed"][0]
        for field in ("installed", "enabled"):
            for value in ("false", "true", 1, False, None, [], {}):
                with self.subTest(field=field, value=value):
                    record = {**target, field: value}
                    self.env["LIST_JSON"] = json.dumps({"installed": [record]})
                    self.verify(1, PLUGIN)

        for field in ("installed", "enabled", "version", "source", "marketplaceSource"):
            with self.subTest(missing=field):
                record = target.copy()
                del record[field]
                self.env["LIST_JSON"] = json.dumps({"installed": [record]})
                self.verify(1, PLUGIN)

        for fields in ({"version": VERSION + "\n"}, {"version": 1},
                       {"source": {"path": str(self.source) + "\n"}},
                       {"source": {"path": None}},
                       {"marketplaceSource": {"sourceType": "git", "source": REPO + ".other"}},
                       {"marketplaceSource": {"sourceType": "local", "source": REPO}}):
            with self.subTest(fields=fields):
                self.env["LIST_JSON"] = json.dumps({"installed": [{**target, **fields}]})
                self.verify(1, PLUGIN)

    def test_ambiguous_or_non_json_evidence(self):
        valid = self.env["LIST_JSON"]
        for field in ('"enabled": false', '"installed": false', '"pluginId": "other"',
                      '"extra": NaN', '"extra": Infinity', '"extra": -Infinity'):
            with self.subTest(field=field):
                self.env["LIST_JSON"] = valid.replace('"pluginId":', field + ', "pluginId":')
                self.verify(1, PLUGIN)

        for evidence in ('{"installed": [], ' + valid[1:],
                         valid.replace('"path":', '"path": null, "path":')):
            with self.subTest(evidence=evidence):
                self.env["LIST_JSON"] = evidence
                self.verify(1, PLUGIN)

    def test_malformed_plugin_list(self):
        valid = self.env["LIST_JSON"]
        target = json.loads(valid)["installed"][0]
        for evidence in ("", "{", valid + "\n{}", json.dumps({"installed": {"a": target}}),
                         json.dumps({"installed": [target, None]}),
                         json.dumps({"installed": [target, {}]})):
            with self.subTest(evidence=evidence):
                self.env["LIST_JSON"] = evidence
                self.verify(1, PLUGIN)

    def test_cache_drift_and_recovery(self):
        self.matching()
        payload = self.cache / "payload.txt"
        original = payload.read_bytes()
        payload.write_bytes(b"changed content\n")
        self.verify(1, "payload.txt")
        payload.write_bytes(original)
        self.matching()

    def test_stale_revision_with_identical_files(self):
        self.git("checkout", "-q", "--detach", "main^")
        previous = self.git("rev-parse", "HEAD")
        self.verify(1, f"Marketplace at {previous}, expected main {self.main}")

    def test_catalog_drift(self):
        self.catalog.write_text('{"name":"changed"}')
        self.verify(1, "marketplace.json")

    def test_source_drift(self):
        (self.source / "payload.txt").write_bytes(b"local edit\n")
        self.verify(1, "payload.txt")

    def test_relative_tmpdir_cleanup_after_plugin_list_failure(self):
        neighbor = self.tmp / "verify-install.keep"
        neighbor.mkdir()
        (neighbor / "payload.txt").write_bytes(b"keep this directory\n")
        self.env["TMPDIR"] = self.tmp.name
        self.env["FAIL_CODEX"] = "1"

        self.verify(42, f"Controlled codex failure in {self.tmp}/")


if __name__ == "__main__":
    unittest.main()
