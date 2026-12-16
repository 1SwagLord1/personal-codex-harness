"""Offline release, attestation, application and lock checks in disposable homes."""
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("maintain", Path(__file__).parents[1] / "scripts/maintain.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class Maintenance(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.link = self.home / ".local/bin/codegraph"
        self.old = self.home / ".local/opt/codegraph/1.6.7/bin/codegraph"
        self.link.parent.mkdir(parents=True)
        self.old.parent.mkdir(parents=True)
        self.old.write_text("original")
        self.link.symlink_to(self.old)
        self.data = self.home / "config"
        self.data.write_bytes(b"untouched")
        self.release = dict(tag_name="v1.6.8", draft=False, prerelease=False, assets=[])
        self.diff = dict(status="ahead", commits=[dict(sha="b" * 40)],
                         files=[dict(filename="src/extraction/languages/js.ts", status="modified")])
        self.commit = dict(sha="b" * 40, files=[dict(filename="CHANGELOG.md")],
                           parents=[dict(sha="a" * 40)])
        self.archive = self.home / "bundle.tar.gz"
        self.bundle("codegraph-darwin-arm64/bin/codegraph")
        self.commands = []
        self.mock("run", side_effect=self.run_tool)
        self.mock("api", side_effect=self.api)

    def mock(self, name, **kwargs):
        p = patch.object(m, name, **kwargs)
        self.addCleanup(p.stop)
        return p.start()

    def bundle(self, name):
        with tarfile.open(self.archive, "w:gz") as tar:
            info = tarfile.TarInfo(name)
            info.size = 3
            info.mode = 0o755
            tar.addfile(info, io.BytesIO(b"new"))
        digest = hashlib.sha256(self.archive.read_bytes()).hexdigest()
        self.release["assets"] = [dict(name=m.FILE, digest="sha256:" + digest)]

    def api(self, path):
        if path.endswith("/releases/latest"):
            return self.release
        if "/compare/" in path:
            return self.diff
        self.assertIn("/commits/v1.6.8", path)
        return self.commit

    def run_tool(self, *args, **kw):
        self.commands.append(args)
        if args[0] == "/bin/ps":
            return ""
        if args[0] == m.GH:
            if args[1] == "release":
                self.assertEqual(args[3], "v1.6.8")
                (args[-1] / m.FILE).write_bytes(self.archive.read_bytes())
            else:
                self.assertEqual(args[1:3], ("attestation", "verify"))
                self.assertEqual(args[-1], "a" * 40)
                self.assertIn(m.GRAPH + "/.github/workflows/release.yml", args)
            return ""
        self.assertEqual(kw["env"]["CODEGRAPH_TELEMETRY"], "0")
        self.assertEqual(args[0].read_bytes(), b"new")
        return "1.6.8" if args[1] == "--version" else "callers"

    def tearDown(self):
        self.assertEqual(self.data.read_bytes(), b"untouched")
        self.assertEqual(self.old.read_text(), "original")

    def test_release_then_noop(self):
        self.assertEqual(m.graph(self.home), "1.6.7 updated 1.6.8")
        self.assertEqual(self.link.read_bytes(), b"new")
        self.assertEqual(sum(cmd[1] == "attestation" for cmd in self.commands), 1)
        self.commands.clear()
        self.assertEqual(m.graph(self.home), "1.6.8 current")
        self.assertFalse(self.commands)

    def test_invalid_channels_and_unreviewed_scope(self):
        for tag in ("v1.6.8-rc.1", "nightly", "v1.6.8/other"):
            self.release["tag_name"] = tag
            with self.assertRaises(ValueError):
                m.graph(self.home)
        self.release.update(tag_name="v1.6.8", prerelease=True)
        with self.assertRaises(ValueError):
            m.graph(self.home)
        self.release.update(prerelease=False)
        self.diff["files"][0]["filename"] = "src/db/migrate.ts"
        self.assertIn("pending", m.graph(self.home))
        self.assertFalse(self.commands)

    def test_changed_release_after_comparison(self):
        self.commit["sha"] = "c" * 40
        with self.assertRaisesRegex(ValueError, "changed after comparison"):
            m.graph(self.home)
        self.assertEqual(self.link.readlink(), self.old)
        self.assertFalse(any("download" in cmd for cmd in self.commands))

    def test_bad_digest_and_path(self):
        self.release["assets"][0]["digest"] = "sha256:0"
        with self.assertRaisesRegex(ValueError, "digest"):
            m.graph(self.home)
        self.bundle("codegraph-darwin-arm64/../bin/codegraph")
        with self.assertRaisesRegex(ValueError, "unsafe"):
            m.graph(self.home)
        self.assertEqual(self.link.readlink(), self.old)

    def test_rejected_provenance(self):
        def reject(*cmd, **kwargs):
            if cmd[1] == "attestation":
                raise OSError("trust")
            return self.run_tool(*cmd, **kwargs)
        m.run.side_effect = reject
        with self.assertRaisesRegex(OSError, "trust"):
            m.graph(self.home)
        self.assertEqual(self.link.readlink(), self.old)

    def test_network_failure_is_local_and_sanitized(self):
        m.api.side_effect = OSError("private detail")
        state = self.home / "state"
        self.assertEqual(m.daily(state, {"cg": lambda: m.graph(self.home), "other": lambda: "ok"}), 1)
        self.assertEqual(json.loads((state / "history.jsonl").read_text())["results"],
                         {"cg": "error OSError", "other": "ok"})
        self.assertEqual(self.link.readlink(), self.old)

    def test_second_job_skips_locked_state(self):
        with (self.home / "lock").open("a") as lock:
            m.fcntl.flock(lock, m.fcntl.LOCK_EX)
            self.assertEqual(m.daily(self.home, {"x": lambda: m.graph(self.home)}), 0)
        self.assertFalse((self.home / "history.jsonl").exists())
        self.assertFalse(self.commands)

    def test_failed_post_switch_smoke_restores_previous_link(self):
        self.mock("smoke", side_effect=[None, RuntimeError("smoke")])
        with self.assertRaisesRegex(RuntimeError, "smoke"):
            m.graph(self.home)
        self.assertEqual(self.link.readlink(), self.old)

    def test_work_started_during_download(self):
        self.mock("busy", side_effect=[False, True])
        self.assertIn("deferred", m.graph(self.home))
        self.assertEqual(self.link.readlink(), self.old)

    def test_conflicting_plugin_copies(self):
        root = self.home / ".claude/plugins/marketplaces/thedotmack/plugin"
        with patch.object(m, "HOME", self.home):
            for path in (root, self.home / ".claude/plugins/cache/thedotmack/claude-mem/1.6.7",
                         self.home / ".codex/plugins/cache/claude-mem-local/claude-mem/1.6.7"):
                (path / "scripts").mkdir(parents=True)
                for file in ("scripts/mcp-server.cjs", "scripts/worker-service.cjs", ".mcp.json"):
                    (path / file).write_text("same")
            (root / "package.json").write_text('{"version":"1.6.7"}')
            self.assertEqual(m.memory_version(), "1.6.7 pending 1.6.8")
            (root / "scripts/worker-service.cjs").write_text("different")
            with self.assertRaisesRegex(ValueError, "inconsistent"):
                m.memory_version()


if __name__ == "__main__":
    unittest.main()
