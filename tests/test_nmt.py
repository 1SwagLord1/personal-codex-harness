"""Exercise packaging using synthetic sources, without a checkout or network."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("nmt", Path(__file__).resolve().parents[1] / "scripts/prepare-nmt.py")
nmt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nmt)


class Preparation(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = Path(temp.name).resolve()
        self.root = home / "library with spaces"
        self.src = home / "public"
        self.skills = self.src / "Skills/codex"
        self.skills.mkdir(parents=True)
        (self.src / "LICENSE").write_text("fixture license")
        (self.src / nmt.CANON).mkdir()
        (self.src / nmt.CANON / "jobs.md").write_text("public chapter")
        for contract in ("PRODUCER-CONTRACT.md", "READABILITY-CONTRACT.md"):
            (self.skills / contract).write_text("contract")
        for name in (*nmt.SKILLS, "nmt-update"):
            entry = self.skills / name
            entry.mkdir()
            (entry / "SKILL.md").write_text(
                f"---\nname: {name}\ndescription: Example.\n---\n"
                "Consider the evidence. Next-Move-Theory-Canon/jobs.md\n"
                "../PRODUCER-CONTRACT.md ../READABILITY-CONTRACT.md\n"
                "> **Update check — example\nNMT_NO_UPDATE_CHECK\nexample\ncurl\n$nmt-update\n")
        (self.skills / "nmt-chat/glossary.md").write_text("example")
        self.before = nmt.files(self.src)
        nmt.PIN = nmt.digest(self.before)

    def test_prepare_only_and_repeat(self):
        release = nmt.prepare(self.src, self.root)
        self.assertEqual(nmt.files(release / "source"), self.before)
        self.assertEqual(nmt.files(self.src), self.before)
        self.assertEqual([p.name for p in self.root.iterdir()], ["releases"])
        prepared = nmt.files(release)
        receipt = json.loads(prepared.pop("receipt.json"))
        self.assertEqual(receipt["prepared_sha256"], nmt.digest(prepared))
        self.assertEqual(receipt["commit"], nmt.COMMIT)
        self.assertEqual(len(nmt.SKILLS), 7)
        catalog = release / "codex"
        self.assertEqual({p.parent.name for p in catalog.glob("*/SKILL.md")}, set(nmt.SKILLS))
        self.assertEqual((catalog / "nmt-chat/glossary.md").read_text(), "example")
        for name in nmt.SKILLS:
            entry = catalog / name
            text = (entry / "SKILL.md").read_text()
            self.assertTrue(text.startswith(f"---\nname: {name}\n"))
            self.assertIn("Consider the evidence.", text)
            self.assertIn("NMT_NO_UPDATE_CHECK=1", text)
            self.assertNotRegex(text, r"curl|nmt-update")
            self.assertIn("allow_implicit_invocation: false", (entry / "agents/openai.yaml").read_text())
            for path in (release / "source" / nmt.CANON / "jobs.md",
                         catalog / "PRODUCER-CONTRACT.md", catalog / "READABILITY-CONTRACT.md"):
                self.assertIn(str(path), text)
                self.assertTrue(path.is_file())
        self.assertEqual(nmt.prepare(self.src, self.root), release)

    def assert_overlap_rejected(self, source, root):
        paths = set(source.rglob("*"))
        with self.assertRaisesRegex(ValueError, "inside source"):
            nmt.prepare(source, root)
        self.assertEqual(set(source.rglob("*")), paths)
        self.assertEqual(nmt.files(source), self.before)

    def test_output_inside_source(self):
        alias = self.src.with_name("alias")
        alias.symlink_to(self.src)
        for root in (self.src, self.skills / "new/output", alias / "new/output"):
            with self.subTest(root=root):
                self.assert_overlap_rejected(self.src, root)
        alternate = self.src.with_name("PUBLIC")
        if alternate.exists():
            self.assert_overlap_rejected(self.src, alternate / "new/output")

    def test_release_inside_source(self):
        source = self.src.rename(self.src.parent / "releases")
        self.assert_overlap_rejected(source, source.parent)

    def test_disjoint_outputs(self):
        for root in (self.src.with_name("public library"), self.src.parent):
            release = nmt.prepare(self.src, root)
            self.assertEqual(release, root / "releases" / nmt.COMMIT)
            self.assertEqual(nmt.prepare(self.src, root), release)
            self.assertEqual(nmt.files(self.src), self.before)

    def test_reject_writable_release_files(self):
        cases = (("source/LICENSE", 0o600),
                 ("codex/nmt-chat/SKILL.md", 0o420),
                 ("receipt.json", 0o402))
        for name, mode in cases:
            with self.subTest(name=name, mode=oct(mode)):
                root = self.root / str(mode)
                release = nmt.prepare(self.src, root)
                prepared = nmt.files(release)
                path = release / name
                self.assertEqual(path.stat().st_mode & 0o777, 0o400)
                path.chmod(mode)
                before = path.stat()
                with self.assertRaisesRegex(ValueError, "writable"):
                    nmt.prepare(self.src, root)
                after = path.stat()
                self.assertEqual(after.st_mode, before.st_mode)
                self.assertEqual(after.st_ino, before.st_ino)
                self.assertEqual(after.st_mtime_ns, before.st_mtime_ns)
                self.assertEqual(nmt.files(release), prepared)

    def test_repeat_accepts_read_only_permissions(self):
        release = nmt.prepare(self.src, self.root)
        path = release / "receipt.json"
        path.chmod(0o444)
        self.assertEqual(nmt.prepare(self.src, self.root), release)
        self.assertEqual(path.stat().st_mode & 0o777, 0o444)

    def test_drift_never_replaces_output(self):
        release = nmt.prepare(self.src, self.root)
        path = release / "source/LICENSE"
        path.chmod(0o600)
        path.write_text("changed")
        with self.assertRaisesRegex(ValueError, "existing release"):
            nmt.prepare(self.src, self.root)
        self.assertEqual(path.read_text(), "changed")

    def test_reject_input_changes_and_links(self):
        entry = self.src / "LICENSE"
        entry.write_text("mismatch")
        with self.assertRaisesRegex(ValueError, "fingerprint"):
            nmt.prepare(self.src, self.root)
        entry.unlink()
        entry.symlink_to(self.skills / "nmt-chat/SKILL.md")
        with self.assertRaisesRegex(ValueError, "source entry"):
            nmt.prepare(self.src, self.root)
        self.assertFalse(self.root.exists())

    def test_fallback_keeps_the_evidence_requirement(self):
        body = ("Verify the source.\n- **Web-MCP fallback.** When blocked, add a connector.\n"
                "  > Some sources require you to enable a web-research MCP today.\n"
                "  If such an MCP is connected, prefer it.\nReport the sample size.\n")
        scoped = nmt.research_scope(body)
        self.assertNotRegex(scoped, "enable|add a connector|prefer it")
        for expected in ("Verify the source.", "Report missing evidence", "Report the sample size."):
            self.assertIn(expected, scoped)

    def test_reject_redirected_releases(self):
        self.root.symlink_to(self.src)
        with self.assertRaises(ValueError):
            nmt.prepare(self.src, self.root)
        self.root.unlink()
        self.root.mkdir()
        (self.root / "releases").symlink_to(self.src)
        with self.assertRaises(ValueError):
            nmt.prepare(self.src, self.root)
        self.assertEqual(nmt.files(self.src), self.before)


if __name__ == "__main__":
    unittest.main()
