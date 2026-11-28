"""Tests for calibration_page.py (task P3-D). Run: python3 -I test_calibration_page.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "calibration_page.py")
REAL_DIR = os.path.join(HERE, "..", "16-steadiness-test")


def run(*args):
    """Run the script; return (exit code, stdout, stderr)."""
    p = subprocess.run([sys.executable, "-I", SCRIPT, *args], capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def make_pair(key, set_name, item, fault, not_this="", line=3):
    return {"key": key, "set": set_name, "item": item, "fault": fault, "not_this": not_this,
            "path": "memo.md", "line": line, "problem": f"Finding text for {key}: step on line {line} is wrong."}


def make_verdict(key, verdict, reason, second=None):
    return {"key": key, "verdict": verdict, "first": {"verdict": verdict, "reason": reason}, "second": second}


def write_json(path, data):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh)


class Fixtures(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.d = self.tmp.name
        self.p1 = self.path("p1.json")
        self.m1 = self.path("m1.json")
        self.p2 = self.path("p2.json")
        self.m2 = self.path("m2.json")
        write_json(self.p1, {"pairs": [make_pair("k1", "setA", "M1", "fault one"),
                                       make_pair("k2", "setA", "M2", "fault two", "not this two", 5)]})
        write_json(self.m1, {"verdicts": [make_verdict("k1", "same", "reason alpha beta"),
                                          make_verdict("k2", "not_same", "reason gamma delta")],
                             "notRun": [], "failed": [], "complete": True})
        write_json(self.p2, {"pairs": [make_pair("k3", "setB", "M1", "fault three", "", 9)]})
        second = {"verdict": "same", "reason": "second answer epsilon"}
        write_json(self.m2, {"verdicts": [make_verdict("k3", "not_same", "reason zeta", second)],
                             "notRun": [], "failed": [], "complete": True})
        self.out = self.path("page.md")

    def path(self, name):
        return os.path.join(self.d, name)

    def build(self):
        code, _, err = run("build", self.out, self.p1, self.m1, self.p2, self.m2)
        self.assertEqual(code, 0, err)

    def page(self):
        with open(self.out, encoding="utf-8") as fh:
            return fh.read()

    def write_page(self, text):
        with open(self.out, "w", encoding="utf-8") as fh:
            fh.write(text)

    def check(self):
        return run("check", self.out, self.p1, self.m1, self.p2, self.m2)


class TestBuildAndCheck(Fixtures):
    def test_built_page_passes_check(self):
        self.build()
        code, _, err = self.check()
        self.assertEqual(code, 0, err)

    def test_page_has_three_entries_and_texts(self):
        self.build()
        text = self.page()
        for want in ("fault one", "not this two", "(none)", "reason alpha beta", "memo.md"):
            self.assertIn(want, text)

    def test_deleted_entry_fails_and_is_named(self):
        self.build()
        text = self.page()
        start = text.index("## 2.")
        end = text.index("## 3.")
        self.write_page(text[:start] + text[end:])
        code, out, _ = self.check()
        self.assertEqual(code, 1)
        self.assertIn("k2", out)

    def test_changed_reason_word_fails(self):
        self.build()
        self.write_page(self.page().replace("reason gamma delta", "reason gamma omega"))
        code, out, _ = self.check()
        self.assertEqual(code, 1)
        self.assertIn("k2", out)

    def test_extra_entry_fails_count(self):
        self.build()
        self.write_page(self.page() + "\n## 4. extra\n")
        code, _, _ = self.check()
        self.assertEqual(code, 1)

    def test_second_answer_is_shown(self):
        self.build()
        text = self.page()
        self.assertIn("second answer epsilon", text)
        self.assertIn("Second answer", text)

    def test_second_answer_removed_fails(self):
        self.build()
        self.write_page(self.page().replace("second answer epsilon", "x"))
        code, _, _ = self.check()
        self.assertEqual(code, 1)


class TestExitTwo(Fixtures):
    def test_key_without_pair(self):
        write_json(self.p1, {"pairs": [make_pair("k1", "setA", "M1", "fault one")]})
        code, _, err = run("build", self.out, self.p1, self.m1)
        self.assertEqual(code, 2)
        self.assertTrue(err.strip())

    def test_pair_without_verdict(self):
        write_json(self.m1, {"verdicts": [make_verdict("k1", "same", "r")], "complete": True})
        code, _, _ = run("build", self.out, self.p1, self.m1)
        self.assertEqual(code, 2)

    def test_complete_false(self):
        with open(self.m1, encoding="utf-8") as fh:
            data = json.load(fh)
        data["complete"] = False
        write_json(self.m1, data)
        code, _, _ = run("build", self.out, self.p1, self.m1)
        self.assertEqual(code, 2)

    def test_unreadable_file(self):
        code, _, _ = run("build", self.out, self.path("nope.json"), self.m1)
        self.assertEqual(code, 2)
        self.build()
        code, _, _ = run("check", self.out, self.path("nope.json"), self.m1)
        self.assertEqual(code, 2)

    def test_bad_usage(self):
        self.assertEqual(run("build", self.out, self.p1)[0], 2)
        self.assertEqual(run("bogus")[0], 2)


class TestFix1(Fixtures):
    def edit_fails(self, old, new):
        """Build, replace old with new in the page, and require check to exit 1 naming k1 or k2 or k3."""
        self.build()
        text = self.page()
        self.assertIn(old, text)
        self.write_page(text.replace(old, new, 1))
        code, out, _ = self.check()
        self.assertEqual(code, 1, out)

    def test_verdict_with_annotation_fails(self):
        self.edit_fails("- Deciding verdict: same\n", "- Deciding verdict: same (WRONG: really not_same)\n")

    def test_reason_with_appended_word_fails(self):
        self.edit_fails("reason alpha beta", "reason alpha beta NOT.")

    def test_fault_with_extra_text_fails(self):
        self.edit_fails("- Fault: fault one", "- Fault: fault one, NOT")

    def test_duplicated_verdict_line_fails(self):
        self.edit_fails("- Deciding verdict: same\n", "- Deciding verdict: same\n- Deciding verdict: not_same\n")

    def test_duplicated_record_id_fails(self):
        self.build()
        text = self.page().replace("- Record id: k2", "- Record id: k1")
        self.write_page(text)
        self.assertEqual(self.check()[0], 1)

    def test_changed_heading_fails(self):
        self.edit_fails("## 1. ", "## 7. ")

    def test_verdict_without_first_is_exit_two(self):
        data = {"verdicts": [{"key": "k1", "verdict": "same", "second": None},
                             make_verdict("k2", "same", "r")], "complete": True}
        write_json(self.m1, data)
        code, _, err = run("build", self.out, self.p1, self.m1)
        self.assertEqual(code, 2)
        self.assertIn("k1", err)
        self.assertNotIn("Traceback", err)
        code, _, err = run("check", self.out, self.p1, self.m1)
        self.assertEqual(code, 2)
        self.assertNotIn("Traceback", err)

    def test_duplicate_verdict_key_is_exit_two(self):
        write_json(self.m1, {"verdicts": [make_verdict("k1", "same", "r"), make_verdict("k2", "same", "r"),
                                          make_verdict("k1", "same", "r")], "complete": True})
        code, _, err = run("build", self.out, self.p1, self.m1)
        self.assertEqual(code, 2)
        self.assertIn("k1", err)

    def test_duplicate_pair_key_is_exit_two(self):
        write_json(self.p1, {"pairs": [make_pair("k1", "setA", "M1", "f"), make_pair("k1", "setA", "M1", "f"),
                                       make_pair("k2", "setA", "M2", "g")]})
        self.assertEqual(run("build", self.out, self.p1, self.m1)[0], 2)

    def test_intro_explains_verdict_words(self):
        self.build()
        text = self.page()
        for want in ("same = the checker says", "not_same = it says", "not_sure = it could not tell"):
            self.assertIn(want, text)

    def test_long_key_is_not_in_heading_but_in_record_id(self):
        key = "ab12" * 16
        write_json(self.p1, {"pairs": [make_pair(key, "setA", "M1", "f one"), make_pair("k2", "setA", "M2", "g")]})
        write_json(self.m1, {"verdicts": [make_verdict(key, "same", "r"), make_verdict("k2", "same", "r")],
                             "complete": True})
        self.assertEqual(run("build", self.out, self.p1, self.m1)[0], 0)
        text = self.page()
        headings = [ln for ln in text.splitlines() if ln.startswith("## ")]
        self.assertTrue(all(key not in h for h in headings))
        self.assertIn(f"- Record id: {key}", text)

    def test_headings_differ_for_same_item(self):
        write_json(self.p1, {"pairs": [make_pair("k1", "setA", "M3", "f", "", 4), make_pair("k2", "setA", "M3", "f", "", 6)]})
        self.assertEqual(run("build", self.out, self.p1, self.m1)[0], 0)
        headings = [ln for ln in self.page().splitlines() if ln.startswith("## ")]
        self.assertEqual(len(set(headings)), 2)
        self.assertIn("finding 1 of 2 for this item", headings[0])
        self.assertIn("finding 2 of 2 for this item", headings[1])
        self.assertIn("memo.md line 4", headings[0])


class TestRealFiles(unittest.TestCase):
    def test_real_candidates_and_run1(self):
        cand = os.path.join(REAL_DIR, "candidates.json")
        meaning = os.path.join(REAL_DIR, "run1-meaning.json")
        with open(cand, encoding="utf-8") as fh:
            self.assertIn("pairs", json.load(fh))
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "page.md")
            code, _, err = run("build", out, cand, meaning)
            self.assertEqual(code, 0, err)
            with open(out, encoding="utf-8") as fh:
                self.assertEqual(sum(1 for ln in fh if ln.startswith("## ")), 4)
            code, _, err = run("check", out, cand, meaning)
            self.assertEqual(code, 0, err)


if __name__ == "__main__":
    unittest.main()
