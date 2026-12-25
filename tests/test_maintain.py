"""Offline release, attestation, application and lock checks in disposable homes."""
import base64
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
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
        self.mock("INITIAL", new=dict(m.INITIAL, bundle=m.bundle_digest(self.old.parent.parent)))
        self.requests = []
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

    def test_security_cli_detects_only_verified_installations(self):
        with patch.object(m, "stable") as latest:
            for name, (repo, current, _) in m.SECURITY_CLI.items():
                with self.subTest(name=name):
                    latest.reset_mock()
                    link = self.link.parent / name
                    exe = self.home / ".local/opt" / name / current / "bin" / name
                    self.assertEqual(m.security_cli(self.home, name), "inactive")
                    link.symlink_to(exe)
                    self.assertIn("unknown", m.security_cli(self.home, name))
                    exe.parent.mkdir(parents=True)
                    exe.write_bytes(b"fixture")
                    exe.chmod(0o700)
                    self.assertIn("unknown", m.security_cli(self.home, name))
                    latest.assert_not_called()
                    fixture = repo, current, hashlib.sha256(b"fixture").hexdigest()
                    with patch.dict(m.SECURITY_CLI, {name: fixture}):
                        latest.return_value = current, {}
                        self.assertEqual(m.security_cli(self.home, name), current + " current")
                        latest.assert_called_once_with(repo)
                        latest.return_value = "99.0.0", {}
                        self.assertEqual(m.security_cli(self.home, name), current + " pending 99.0.0")
                        self.assertEqual(link.readlink(), exe)
                        self.assertEqual(exe.read_bytes(), b"fixture")
                        exe.chmod(0o600)
                        self.assertIn("unknown", m.security_cli(self.home, name))
            self.assertFalse(self.commands)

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
        self.requests.append(path)
        if path.endswith("/releases/latest"):
            return self.release
        if "/compare/" in path:
            return self.diff
        self.assertIn("/commits/v1.6.8", path)
        return self.commit

    def run_tool(self, *args, **kw):
        self.commands.append(args)
        if args[0] == "/bin/ps":
            return "/bin/idle"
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
        self.assertEqual(args[0], "/usr/bin/sandbox-exec")
        self.assertIn("(deny default)", args[-3])
        self.assertEqual(args[-2].read_bytes(), b"new")
        return "1.6.8" if args[-1] == "--version" else "callers"

    def tearDown(self):
        self.assertEqual(self.data.read_bytes(), b"untouched")
        self.assertEqual(self.old.read_text(), "original")

    def test_nmt_detection_only(self):
        self.assertEqual(m.nmt(self.home), "inactive")
        self.assertFalse(self.requests)
        root = self.home / ".local/share/personal-harness/nmt"
        commit, tree = "a" * 40, "b" * 40
        release = root / "releases" / commit
        release.mkdir(parents=True)
        (root / "current").symlink_to(release)
        receipt = json.dumps(dict(commit=commit, tree=tree, version="0.6.18"))
        (release / "receipt.json").write_text(receipt)
        head = dict(sha=commit, commit=dict(tree=dict(sha=tree)))
        with patch.object(m, "api", return_value=head) as get:
            self.assertIn("current", m.nmt(self.home))
            get.assert_called_once()
            head["commit"]["tree"]["sha"] = "c" * 40
            with self.assertRaises(ValueError):
                m.nmt(self.home)
        head["sha"] = "d" * 40
        for value in ("0.6.18", "0.6.19", "0.7.0-beta.1", "unknown"):
            body = base64.b64encode(f"## Versioning\n## {value} — update\n## 0.6.17".encode()).decode()
            with patch.object(m, "api", side_effect=[head, dict(encoding="base64", content=body)]) as get:
                if value in ("0.6.18", "0.6.19"):
                    self.assertIn("pending review " + value, m.nmt(self.home))
                else:
                    with self.assertRaises(ValueError):
                        m.nmt(self.home)
                self.assertTrue(get.call_args.args[0].endswith("CHANGELOG.md?ref=" + head["sha"]))
        self.assertEqual((root / "current").resolve(), release)
        self.assertEqual((release / "receipt.json").read_text(), receipt)
        self.assertFalse(self.commands)

    def test_release_then_noop(self):
        self.assertEqual(m.graph(self.home), "1.6.7 updated 1.6.8")
        self.assertEqual(self.link.read_bytes(), b"new")
        receipt = json.loads((self.old.parents[2] / "1.6.8.installed.json").read_text())
        self.assertEqual(receipt["source"], "a" * 40)
        self.assertEqual("sha256:" + receipt["archive"], self.release["assets"][0]["digest"])
        self.assertTrue(receipt["installed"])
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

    def test_old_tag_cannot_move_the_base(self):
        def redirected(path):
            if "v1.6.7" in path:
                return self.diff
            if "/compare/" in path:
                self.assertIn("/compare/" + m.INITIAL["source"] + "...v1.6.8", path)
                return dict(self.diff, files=[dict(filename="src/migration.ts", status="added")])
            return self.api(path)
        m.api.side_effect = redirected
        self.assertIn("pending", m.graph(self.home))
        self.assertEqual(self.link.readlink(), self.old)

    def test_drifted_bundle_blocks_next_update(self):
        m.graph(self.home)
        self.link.write_text("changed")
        with self.assertRaisesRegex(ValueError, "unverified installation"):
            m.graph(self.home)

    def test_no_sandbox_no_execution(self):
        def unavailable(*cmd, **kwargs):
            if cmd[0] == m.SANDBOX:
                raise FileNotFoundError("isolation unavailable")
            return self.run_tool(*cmd, **kwargs)
        m.run.side_effect = unavailable
        with self.assertRaises(FileNotFoundError):
            m.graph(self.home)
        self.assertEqual(self.link.readlink(), self.old)
        self.assertFalse(self.old.parents[2].joinpath("1.6.8.installed.json").exists())

    def test_process_check_includes_direct_and_node_invocations(self):
        for command in ("codegraph", "/bin/codegraph callers", "node /x/codegraph/lib/node.js", ""):
            m.run.side_effect = None
            m.run.return_value = command
            self.assertTrue(m.busy())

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

    def test_status_uses_only_latest_local_result(self):
        state = self.home / "state"
        m.daily(state, {"one": lambda: "old"})
        m.daily(state, {"one": lambda: "pending 2.0.0", "two": lambda: 1 / 0})
        with patch("sys.stdout", new_callable=io.StringIO) as out:
            m.status(state)
            self.assertEqual(out.getvalue().splitlines()[1:],
                             ["one pending 2.0.0", "two error ZeroDivisionError"])
        self.assertFalse(self.commands)

    def read_status(self):
        # Stop accidental job or external calls before they can have effects.
        probe = """
import runpy, sys
sys.argv = sys.argv[1:]
def guard(frame, event, arg):
    if (event == 'call' and frame.f_code.co_filename == sys.argv[0]
            and frame.f_code.co_name not in ('<module>', 'status', 'reject_constant', '<genexpr>')):
        raise SystemExit('unexpected maintenance activity')
def audit(event, args):
    if event in ('subprocess.Popen', 'socket.connect', 'socket.getaddrinfo'):
        raise SystemExit('unexpected external activity')
sys.addaudithook(audit)
sys.setprofile(guard)
runpy.run_path(sys.argv[0], run_name='__main__')
"""

        return subprocess.run(
            [sys.executable, "-I", "-B", "-c", probe, spec.origin, "--status"],
            env={"HOME": str(self.home), "TZ": "UTC"}, capture_output=True, text=True)

    def test_status_cli_is_passive(self):
        state = self.home / "Library/Application Support/Personal Codex Harness/Updates"
        history = state / "history.jsonl"
        valid = b'{"at":1704067200,"results":{"one":"current","two":"error TimeoutError"}}\n'
        def snapshot():
            return {p.relative_to(state): p.read_bytes() if p.is_file() else None
                    for p in state.rglob("*")}

        complete = (valid, valid[:-1], valid[:-1] + b'\r\n')
        constants = [valid.replace(b'{', b'{"extra":' + token + b',', 1)
                     for token in (b'NaN', b'Infinity', b'-Infinity')]
        for last in (None, b'', b'\n', b'{private', b'\xff', b'[]', b'{}',
                     b'{"at":true,"results":{"one":"ok"}}',
                     b'{"at":1,"results":[]}', b'{"at":1,"results":{}}',
                     b'{"at":1,"results":{"one":"ok","two":null}}',
                     valid.replace(b'error TimeoutError', br'\ud800'),
                     valid.replace(b'two', br'\udcff'),
                     valid.replace(b'current', b'bad\x00'),
                     valid.replace(b'current', br'bad\u001b'),
                     b'\xff\r' + valid, *constants, *complete):
            with self.subTest(last=last):
                if last is not None:
                    state.mkdir(parents=True, exist_ok=True)
                    (state / "lock").write_bytes(b"untouched")
                    history.write_bytes((valid.replace(b'current', b'old') if last else b'') + last)
                before = snapshot()
                result = self.read_status()
                self.assertEqual(snapshot(), before)
                self.assertEqual(state.exists(), last is not None)
                if last in complete:
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stdout.splitlines(),
                                     ["2024-01-01 00:00:00 UTC", "one current", "two error TimeoutError"])
                    self.assertEqual(result.stderr, "")
                else:
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(result.stdout, "")
                    self.assertRegex(result.stderr, r"^Maintenance status unavailable[^\n]{1,140}\n$")

    def test_daily_rotates_damaged_history_and_publishes_status(self):
        state = self.home / "Library/Application Support/Personal Codex Harness/Updates"
        state.mkdir(parents=True)
        history = state / "history.jsonl"
        retained = b"".join(str(i).encode() + b"\n" for i in range(26))
        retained += b"\xff\rbroken\r\n\nlast\xe2\x80\xa8part"
        for ending in (b"", b"\n"):
            with self.subTest(ending=ending):
                history.write_bytes(b"older\nold\n" + retained + ending)
                with patch.object(m.time, "time", return_value=1704067200):
                    self.assertEqual(m.daily(state, {"one": lambda: "current"}), 0)
                latest = b'{"at": 1704067200, "results": {"one": "current"}}\n'
                self.assertEqual(history.read_bytes(), retained + b"\n" + latest)
                result = self.read_status()
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, "2024-01-01 00:00:00 UTC\none current\n")

    def test_daily_records_failed_check_after_unterminated_record(self):
        state = self.home / "Library/Application Support/Personal Codex Harness/Updates"
        state.mkdir(parents=True)
        history = state / "history.jsonl"
        previous = b'{"at":1,"results":{"one":"old"}}'
        history.write_bytes(previous)
        self.assertEqual(m.daily(state, {"one": lambda: 1 / 0}), 1)
        self.assertTrue(history.read_bytes().startswith(previous + b"\n"))
        result = self.read_status()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[1:], ["one error ZeroDivisionError"])

    def test_daily_write_failure_preserves_history(self):
        history = self.home / "history.jsonl"
        history.write_bytes(b"old\n")
        (self.home / "history.new").mkdir()
        with self.assertRaises(IsADirectoryError):
            m.daily(self.home, {"one": lambda: "current"})
        self.assertEqual(history.read_bytes(), b"old\n")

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
        self.assertFalse((self.old.parents[2] / "1.6.8.installed.json").exists())

        candidate = self.old.parents[2] / "1.6.8"
        digest = m.bundle_digest(candidate)
        m.run.reset_mock()
        state = self.home / "Library/Application Support/Personal Codex Harness/Updates"
        state.parent.mkdir(parents=True)
        self.assertEqual(m.daily(state, {"codegraph": lambda: m.graph(self.home)}), 0)
        result = self.read_status()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("codegraph 1.6.7 reconcile 1.6.8", result.stdout.splitlines())
        self.assertEqual(self.link.readlink(), self.old)
        self.assertEqual(m.bundle_digest(candidate), digest)
        m.run.assert_not_called()

    def test_occupied_publication_slot(self):
        for name, dangling in (("1.6.8", True), ("1.6.8.installed.json", True),
                               ("1.6.8.installed.json", False)):
            with self.subTest(name=name, dangling=dangling):
                slot = self.old.parents[2] / name
                if dangling:
                    slot.symlink_to("missing")
                else:
                    slot.write_text("evidence")
                self.assertEqual(m.graph(self.home), "1.6.7 reconcile 1.6.8")
                self.assertEqual(self.link.readlink(), self.old)
                if dangling:
                    self.assertEqual(slot.readlink(), Path("missing"))
                else:
                    self.assertEqual(slot.read_text(), "evidence")
                m.run.assert_not_called()
                slot.unlink()

    def test_work_started_during_download(self):
        self.mock("busy", side_effect=[False, True])
        self.assertIn("deferred", m.graph(self.home))
        self.assertEqual(self.link.readlink(), self.old)

    def test_work_started_during_smoke_can_defer_and_retry(self):
        self.mock("busy", side_effect=[False, False, True, False, False, False])
        self.assertIn("deferred", m.graph(self.home))
        self.assertEqual(self.link.readlink(), self.old)
        self.assertFalse((self.old.parents[2] / "1.6.8").exists())
        self.assertIn("updated", m.graph(self.home))

    def test_conflicting_plugin_copies(self):
        root = self.home / ".claude/plugins/marketplaces/thedotmack/plugin"
        launcher = root.parent / "src/launcher/launcher-protocol.ts"
        launcher.parent.mkdir(parents=True)
        launcher.write_text("export const LAUNCHER_PROTOCOL = 8;")
        catalog = root.parent / ".claude-plugin/marketplace.json"
        catalog.parent.mkdir()
        catalog.write_text('{"plugins":[{"name":"claude-mem","version":"1.6.7"}]}')
        with patch.object(m, "HOME", self.home), patch.object(m, "running_version", return_value="1.6.6"):
            m.run.side_effect = None
            m.run.return_value = "7"
            for path in (root, self.home / ".claude/plugins/cache/thedotmack/claude-mem/1.6.7",
                         self.home / ".codex/plugins/cache/claude-mem-local/claude-mem/1.6.7"):
                (path / "scripts").mkdir(parents=True)
                for file in ("scripts/mcp-server.cjs", "scripts/worker-service.cjs", ".mcp.json",
                             ".codex-plugin/plugin.json", ".claude-plugin/plugin.json"):
                    (path / file).parent.mkdir(exist_ok=True)
                    (path / file).write_text("same")
                (path / "package.json").write_text('{"version":"1.6.7"}')
            status = m.memory_version()
            self.assertIn("1.6.7 pending 1.6.8", status)
            self.assertIn("launcher-protocol=7 expected=8 worker=1.6.6 check required", status)
            (root / "scripts/worker-service.cjs").write_text("different")
            self.assertIn("Claude=mismatch Codex=mismatch MCP-bundle=1.6.7", m.memory_version())
            (root / ".mcp.json").write_text("changed")
            self.assertIn("MCP-bundle=mismatch", m.memory_version())
            self.assertTrue(all(c.args[1:] == ("--version",) for c in m.run.call_args_list))

    def test_worker_probe_is_passive_and_requires_listener(self):
        with patch.object(m.http.client, "HTTPConnection") as client:
            conn = client.return_value
            response = conn.getresponse.return_value
            response.status = 200
            response.read.return_value = b'{"version":"1.6.6","pid":34,"initialized":true,"mcpReady":true}'
            m.run.side_effect = None
            m.run.return_value = "35"
            self.assertEqual(m.running_version(), "unknown")
            m.run.return_value = "34"
            self.assertEqual(m.running_version(), "1.6.6")
            response.status = 302
            self.assertEqual(m.running_version(), "unknown")
            conn.request.side_effect = ConnectionRefusedError()
            self.assertEqual(m.running_version(), "unknown")
            self.assertTrue(all(c.args == ("GET", "/api/health") for c in conn.request.call_args_list))
            self.assertTrue(all(c.args[0] == "/usr/sbin/lsof" for c in m.run.call_args_list))


class Sandbox(unittest.TestCase):
    @unittest.skipUnless(os.getenv("HARNESS_TEST_NODE"), "requires a trusted standalone macOS Node")
    def test_scratch_allowed_sibling_and_network_denied(self):
        with tempfile.TemporaryDirectory() as h, socket.socket() as listener:
            root = Path(h).resolve() / "bundle"
            root.mkdir()
            node = shutil.copy(os.environ["HARNESS_TEST_NODE"], root / "node")
            canary = root.parent / "private"
            canary.write_text("unchanged")
            listener.bind(("127.0.0.1", 0))
            listener.listen(1)
            probe = """
                const fs = require('fs'), net = require('net'), file = process.argv[1]
                const denied = e => ['EPERM', 'EACCES'].includes(e.code)
                fs.writeFileSync(process.env.TMPDIR + '/ok', 'scratch')
                for (const op of [() => fs.readFileSync(file), () => fs.writeFileSync(file, 'changed')]) {
                    try { op(); process.exit(1) } catch (e) { if (!denied(e)) throw e }
                }
                net.connect(+process.argv[2], '127.0.0.1')
                    .on('connect', () => process.exit(2))
                    .on('error', e => { if (!denied(e)) throw e; console.log('denied') })
            """
            result = m.isolated(root, node, "-e", probe, canary, str(listener.getsockname()[1]))
            self.assertEqual(result, "denied")
            self.assertEqual(canary.read_text(), "unchanged")


if __name__ == "__main__":
    unittest.main()
