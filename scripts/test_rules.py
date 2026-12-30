"""Offline export tests. Run only against disposable projects."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULES = (ROOT / "AGENTS.md").read_bytes()


class ExportTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name) / "test project"
        self.project.mkdir()

    def call(self, *args, ok=True):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/rules.py"), *args],
            cwd=self.project, capture_output=True,
        )
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout

    def test_client_files(self):
        for client in ("agents", "codex", "opencode", "hermes", "claude", "gemini",
                       "copilot", "cline", "aider"):
            with self.subTest(client=client):
                name = client.upper() + ".md" if client in ("claude", "gemini") else "AGENTS.md"
                target = self.project / name
                self.call(client, self.project)
                self.assertEqual(list(self.project.iterdir()), [target])
                self.assertEqual(target.read_bytes(), RULES)
                self.assertIn(b"Already current", self.call(client, self.project))
                target.unlink()

    def test_prompt(self):
        self.assertEqual(self.call("prompt").decode().splitlines(), RULES.decode().splitlines())
        self.assertFalse(list(self.project.iterdir()))

    def test_preserve_existing(self):
        file = self.project / "AGENTS.md"
        file.write_bytes(b"keep")
        self.call("agents", self.project, ok=False)
        self.assertEqual(file.read_bytes(), b"keep")

    def test_symlink(self):
        link = self.project / "CLAUDE.md"
        try:
            link.symlink_to("absent")
        except OSError:
            self.skipTest("No symlink support")
        self.call("claude", self.project, ok=False)
        self.assertTrue(link.is_symlink())
        self.assertFalse(link.exists())

    def test_hard_link(self):
        file = self.project / "AGENTS.md"
        file.write_bytes(b"original")
        try:
            os.link(file, self.project / "copy")
        except OSError:
            self.skipTest("No hard link support")
        self.call("agents", self.project, "--merge", ok=False)
        self.assertEqual(file.read_bytes(), b"original")

    def test_bad_input(self):
        self.call("unknown", self.project, ok=False)
        self.call("prompt", self.project, ok=False)
        self.call("agents", self.project / "absent", ok=False)
        self.assertFalse(list(self.project.iterdir()))

    def test_core_and_multiple_topics(self):
        core = self.call("prompt", "-f", "core")
        self.assertIn(b"## Core", core)
        self.assertNotIn(b"## Android", core)
        self.assertLess(len(core), len(RULES) // 2)
        result = self.call("prompt", "-f", "design", "-f", "android", "-f", "design")
        self.assertTrue(result.startswith(core))
        self.assertEqual(result.count(b"## Design"), 1)
        self.assertIn(b"## Android", result)
        self.assertNotIn(b"## Security", result)
        self.assertEqual(result, self.call("prompt", "-f", "android", "-f", "design"))
        self.call("prompt", "-f", "nonsense", ok=False)

    def test_dry_run_and_check(self):
        args = ("claude", self.project, "--focus", "core")
        self.call(*args, "--check", ok=False)
        self.assertIn(b"## Core", self.call(*args, "--dry-run"))
        self.assertFalse(list(self.project.iterdir()))
        self.call(*args)
        self.call(*args, "--check")
        self.call("claude", self.project, "--check", ok=False)
        self.call("claude", self.project, "--remove", ok=False)
        self.assertEqual((self.project / "CLAUDE.md").read_bytes(), self.call("prompt", "-f", "core"))

    def test_merge_update_and_restore_bytes(self):
        args = ("gemini", self.project)
        file = self.project / "GEMINI.md"
        for original in (b"", b"existing rules", b"first\r\nsecond\r\n", "café\n".encode()):
            file.write_bytes(original)
            self.call(*args, "--merge", "--dry-run")
            self.assertEqual(file.read_bytes(), original)
            self.call(*args, "--merge", "-f", "systems")
            merged = file.read_bytes()
            self.assertTrue(merged.startswith(original))
            self.call(*args, "--merge", "-f", "systems")
            self.assertEqual(file.read_bytes(), merged)
            self.call(*args, "--check", "-f", "systems")
            self.call(*args, "--check", "-f", "games", ok=False)
            file.write_bytes(merged + b"more project rules")
            self.call(*args, "--merge", "-f", "games")
            self.assertNotIn(b"## Systems", file.read_bytes())
            self.assertEqual(file.read_bytes().count(b"## Games"), 1)
            self.call(*args, "--remove")
            self.assertEqual(file.read_bytes(), original + b"more project rules")

    def test_refuse_edited_duplicate_and_broken_blocks(self):
        args = ("agents", self.project)
        file = self.project / "AGENTS.md"
        self.call(*args, "--merge")
        good = file.read_bytes()
        for data in (good.replace(b"## Core", b"edited"), good + good,
                     good[:-8], b"\xff", b"\x00", b"# Fieldkit\nold copy"):
            file.write_bytes(data)
            for action in ("--merge", "--remove"):
                self.call(*args, action, ok=False)
                self.assertEqual(file.read_bytes(), data)

    def test_picker_contains_every_section(self):
        html = self.call("picker").decode()
        data = html.split("const sections = ", 1)[1].split(";\n", 1)[0]
        sections = json.loads(data)
        self.assertEqual("".join(sections.values()).encode(), RULES)
        self.assertNotIn("__FIELDKIT_RULES__", html)
        self.assertIn("default-src 'none'", html)
        self.assertIn("## Core", sections["core"])

    def test_conflicting_actions(self):
        self.call("agents", self.project, "--check", "--merge", ok=False)
        self.call("agents", self.project, "--remove", "-f", "core", ok=False)
        self.call("picker", "-f", "core", ok=False)
        self.call("prompt", "--dry-run", ok=False)
        self.assertFalse(list(self.project.iterdir()))


if __name__ == "__main__":
    unittest.main()
