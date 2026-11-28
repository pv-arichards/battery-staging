"""Tests for check_rule_pointers.py, the check that fails when a Markdown file points at a rules file by line number
instead of by rule name. Source of the ask: Jackson, 2026-11-09, pick "Update all, add a check (Recommended)"; the rule
is "Point to rules by name" in battery-harness/AGENTS.md. The skip list (memory, sq-private, his-words*) and the output
format come from the brief that asked for this check."""
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parent / "check_rule_pointers.py"


def scan(files):
    """Makes a temp folder holding files ({relative path: text}), runs the script on it, gives back (code, output)."""
    with tempfile.TemporaryDirectory() as d:
        root = pathlib.Path(d)
        for rel, text in files.items():
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        p = subprocess.run([sys.executable, "-I", str(SCRIPT), d], capture_output=True, text=True)
        return p.returncode, p.stdout + p.stderr


class Flagged(unittest.TestCase):
    def check_flagged(self, text):
        code, out = scan({"a.md": text})
        self.assertEqual(code, 1, out)
        self.assertIn("a.md:1: " + text, out)

    def test_plain_colon_number(self):
        self.check_flagged("see AGENTS.md:63 for it")

    def test_path_prefixed(self):
        self.check_flagged("see B/AGENTS.md:63 for it")
        self.check_flagged("see battery-harness/AGENTS.md:5 for it")

    def test_range(self):
        self.check_flagged("see AGENTS.md:61-63 for it")

    def test_word_line_form(self):
        self.check_flagged("see AGENTS.md line 19 for it")

    def test_heading_then_line_form(self):
        self.check_flagged('see AGENTS.md "Some heading" (line 61)')

    def test_hit_reports_right_line_number(self):
        code, out = scan({"a.md": "ok\nok\nAGENTS.md:7\n"})
        self.assertEqual(code, 1)
        self.assertIn("a.md:3: AGENTS.md:7", out)


class NotFlagged(unittest.TestCase):
    def check_clean(self, files):
        code, out = scan(files)
        self.assertEqual(code, 0, out)
        self.assertIn("ok, 0 line-number pointers", out)

    def test_pointer_by_name(self):
        self.check_clean({"a.md": 'AGENTS.md rule "Plain words only"'})

    def test_skipped_folders(self):
        bad = "AGENTS.md:63"
        self.check_clean({"memory/a.md": bad, "x/memory/a.md": bad, "sq-private/a.md": bad, "y/sq-private/z/a.md": bad,
                          ".git/a.md": bad, ".enola/a.md": bad, "z/.git/a.md": bad})

    def test_his_words_files(self):
        self.check_clean({"his-words.md": "AGENTS.md:63", "his-words-2026.md": "AGENTS.md:63"})

    def test_non_markdown(self):
        self.check_clean({"a.txt": "AGENTS.md:63", "a.py": "AGENTS.md:63"})


class FailClosed(unittest.TestCase):
    def test_unreadable_file(self):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d) / "locked.md"
            f.write_text("hello", encoding="utf-8")
            os.chmod(f, 0)
            try:
                p = subprocess.run([sys.executable, "-I", str(SCRIPT), d], capture_output=True, text=True)
            finally:
                os.chmod(f, 0o600)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("locked.md", p.stdout + p.stderr)

    def test_bad_encoding_file(self):
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d) / "bad.md").write_bytes(b"\xff\xfe\x00bad")
            p = subprocess.run([sys.executable, "-I", str(SCRIPT), d], capture_output=True, text=True)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("bad.md", p.stdout + p.stderr)

    def test_missing_folder(self):
        p = subprocess.run([sys.executable, "-I", str(SCRIPT), "/nonexistent-folder-xyz"], capture_output=True, text=True)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("/nonexistent-folder-xyz", p.stdout + p.stderr)


if __name__ == "__main__":
    unittest.main()
