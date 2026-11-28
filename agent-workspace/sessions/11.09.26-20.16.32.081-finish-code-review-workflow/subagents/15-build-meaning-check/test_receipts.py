"""Tests for receipts.py (piece 1b of the minimal review loop; plan section "Piece 1b in detail").
Each test names the rule of task-1b-3-brief.md it holds receipts.py to.
Run: python3 -I test_receipts.py"""
import fcntl
import io
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCORER = os.path.join(HERE, "..", "10-build-answer-key-scorer", "score_review.py")
KEY = os.path.join(HERE, "..", "10-build-answer-key-scorer", "answer-key.json")
SMOKE = os.path.join(HERE, "..", "12-proof-run", "smoke-set3-result.json")
SCRIPT = os.path.join(HERE, "receipts.py")


def answer(word, reason="r"):
    return {"verdict": word, "reason": reason}


def verdict(key, word="same"):
    return {"key": key, "verdict": word, "first": answer(word), "second": None}


def meaning(verdicts, not_run=(), failed=(), complete=True):
    return {"verdicts": list(verdicts), "notRun": list(not_run), "failed": list(failed), "complete": complete}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.result = os.path.join(self.tmp.name, "result.json")
        self.receipts = os.path.join(self.tmp.name, "receipts.json")

    def write(self, path, obj):
        with open(path, "w") as fh:
            fh.write(obj if isinstance(obj, str) else json.dumps(obj))

    def run_it(self, result_obj=None, receipts_obj=None):
        if result_obj is not None:
            self.write(self.result, result_obj)
        if receipts_obj is not None:
            self.write(self.receipts, receipts_obj)
        return subprocess.run([sys.executable, "-I", SCRIPT, self.result, self.receipts], capture_output=True, text=True)

    def read_bytes(self):
        with open(self.receipts, "rb") as fh:
            return fh.read()

    def saved(self):
        return json.loads(self.read_bytes())


class TestCreateAndMerge(Base):
    def test_rule1_creates_file_with_entries(self):
        r = self.run_it(meaning([verdict("a"), verdict("b", "not_same")]))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.saved(), {"a": {"verdict": "same", "first": answer("same"), "second": None},
                                        "b": {"verdict": "not_same", "first": answer("not_same"), "second": None}})
        self.assertIn("2 added", r.stdout)
        self.assertIn("0 already present", r.stdout)

    def test_rule1_merges_into_existing(self):
        old = {"z": {"verdict": "same", "first": answer("same"), "second": None}}
        r = self.run_it(meaning([verdict("a")]), old)
        self.assertEqual(r.returncode, 0, r.stderr)
        got = self.saved()
        self.assertEqual(sorted(got), ["a", "z"])
        self.assertEqual(got["z"], old["z"])

    def test_rule1_second_answer_saved(self):
        v = {"key": "k", "verdict": "same", "first": answer("not_sure"), "second": answer("same")}
        r = self.run_it(meaning([v]))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.saved()["k"], {"verdict": "same", "first": answer("not_sure"), "second": answer("same")})


class TestNeverOverwrite(Base):
    def test_rule2_identical_readd_is_byte_identical(self):
        self.run_it(meaning([verdict("a")]))
        before = self.read_bytes()
        r = self.run_it(meaning([verdict("a")]))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.read_bytes(), before)
        self.assertIn("0 added", r.stdout)
        self.assertIn("1 already present", r.stdout)

    def test_rule2_different_entry_conflicts_and_changes_nothing(self):
        self.run_it(meaning([verdict("a")]))
        before = self.read_bytes()
        r = self.run_it(meaning([verdict("new"), verdict("a", "not_same")]))
        self.assertEqual(r.returncode, 1)
        self.assertIn("CONFLICT a", r.stderr)
        self.assertEqual(self.read_bytes(), before)

    def test_rule5_reruns_give_identical_bytes(self):
        r1 = os.path.join(self.tmp.name, "one.json")
        r2 = os.path.join(self.tmp.name, "two.json")
        self.write(self.result, meaning([verdict("b"), verdict("a")]))
        for path in (r1, r2):
            subprocess.run([sys.executable, "-I", SCRIPT, self.result, path], check=True, capture_output=True)
        with open(r1, "rb") as f1, open(r2, "rb") as f2:
            b1, b2 = f1.read(), f2.read()
        self.assertEqual(b1, b2)
        self.assertLess(b1.index(b'"a"'), b1.index(b'"b"'))
        self.assertIn(b"\n  ", b1)

    def test_rule5_no_temporary_files_left(self):
        self.run_it(meaning([verdict("a")]))
        self.assertEqual(sorted(n for n in os.listdir(self.tmp.name) if not n.endswith(".lock")),
                         ["receipts.json", "result.json"])


class TestCannotRead(Base):
    def assert_refused(self, result_obj, receipts_obj=None, want_file_unchanged=True):
        if receipts_obj is not None:
            self.write(self.receipts, receipts_obj)
        before = self.read_bytes() if os.path.exists(self.receipts) else None
        r = self.run_it(result_obj)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertIn("CANNOT READ:", r.stderr)
        after = self.read_bytes() if os.path.exists(self.receipts) else None
        self.assertEqual(before, after)

    def test_rule3_result_not_json(self):
        self.assert_refused("not json {")

    def test_rule3_result_wrong_shape(self):
        self.assert_refused([1, 2])
        self.assert_refused({"verdicts": "x", "notRun": [], "failed": [], "complete": True})
        self.assert_refused({"verdicts": [], "notRun": [], "failed": []})

    def test_rule3_receipts_not_json(self):
        self.assert_refused(meaning([verdict("a")]), "oops {")

    def test_rule3_receipts_wrong_shape(self):
        self.assert_refused(meaning([verdict("a")]), [1])

    def test_rule3_bad_verdict_word(self):
        self.assert_refused(meaning([verdict("a", "maybe")]))
        v = verdict("a")
        v["first"]["verdict"] = "SAME"
        self.assert_refused(meaning([v]))

    def test_rule3_entry_lacks_key_or_first(self):
        v = verdict("a")
        del v["key"]
        self.assert_refused(meaning([v]))
        v = verdict("a")
        del v["first"]
        self.assert_refused(meaning([v]))

    def test_rule3_deciding_verdict_disagrees_with_first(self):
        v = verdict("a", "same")
        v["verdict"] = "not_same"
        self.assert_refused(meaning([v]))

    def test_rule3_deciding_verdict_disagrees_with_second(self):
        v = {"key": "a", "verdict": "not_sure", "first": answer("not_sure"), "second": answer("same")}
        self.assert_refused(meaning([v]))

    def test_rule3_second_missing_after_not_sure(self):
        v = {"key": "a", "verdict": "not_sure", "first": answer("not_sure"), "second": None}
        self.assert_refused(meaning([v]))

    def test_rule3_second_present_without_not_sure(self):
        v = {"key": "a", "verdict": "same", "first": answer("same"), "second": answer("same")}
        self.assert_refused(meaning([v]))

    def test_rule3_one_bad_entry_saves_nothing(self):
        bad = verdict("b", "maybe")
        self.assert_refused(meaning([verdict("a"), bad]))
        self.assertFalse(os.path.exists(self.receipts))


class TestSafeWriting(Base):
    def test_rule5_failed_rename_leaves_old_file_and_no_temp(self):
        sys.path.insert(0, HERE)
        import receipts as rc
        self.run_it(meaning([verdict("a")]))
        before = self.read_bytes()
        self.write(self.result, meaning([verdict("b")]))
        real = os.replace

        def boom(*a, **k):
            raise OSError("rename failed")
        os.replace = boom
        try:
            with self.assertRaises(OSError):
                rc.write_atomic(self.receipts, {"b": {}})
        finally:
            os.replace = real
        self.assertEqual(self.read_bytes(), before)
        self.assertFalse([n for n in os.listdir(self.tmp.name) if n.endswith(".tmp")])

    def test_write_failure_is_cannot_write_exit_2(self):
        sys.path.insert(0, HERE)
        import receipts as rc
        self.run_it(meaning([verdict("a")]))
        before = self.read_bytes()
        self.write(self.result, meaning([verdict("b")]))
        real, err = os.replace, io.StringIO()

        def boom(*a, **k):
            raise OSError("rename failed")
        os.replace = boom
        old_err, sys.stderr = sys.stderr, err
        try:
            code = rc.main([self.result, self.receipts])
        finally:
            os.replace, sys.stderr = real, old_err
        self.assertEqual(code, 2)
        self.assertIn("CANNOT WRITE:", err.getvalue())
        self.assertEqual(self.read_bytes(), before)
        self.assertFalse([n for n in os.listdir(self.tmp.name) if n.endswith(".tmp")])

    def test_unwritable_folder_is_cannot_write_exit_2(self):
        sub = os.path.join(self.tmp.name, "ro")
        os.mkdir(sub)
        self.receipts = os.path.join(sub, "receipts.json")
        self.write(self.result, meaning([verdict("a")]))
        os.chmod(sub, 0o500)
        self.addCleanup(os.chmod, sub, 0o700)
        r = subprocess.run([sys.executable, "-I", SCRIPT, self.result, self.receipts], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertIn("CANNOT WRITE:", r.stderr)
        self.assertNotIn("Traceback", r.stderr)

    def test_run_waits_while_lock_is_held(self):
        self.write(self.result, meaning([verdict("a")]))
        with open(self.receipts + ".lock", "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            p = subprocess.Popen([sys.executable, "-I", SCRIPT, self.result, self.receipts],
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            time.sleep(0.7)
            self.assertIsNone(p.poll(), "receipts.py did not wait for the lock")
            self.assertFalse(os.path.exists(self.receipts))
        out, err = p.communicate(timeout=20)
        self.assertEqual(p.returncode, 0, err)
        self.assertEqual(sorted(self.saved()), ["a"])

    def test_two_simultaneous_runs_both_land(self):
        for round_no in range(8):
            receipts = os.path.join(self.tmp.name, f"r{round_no}.json")
            files = []
            for name in ("x", "y"):
                path = os.path.join(self.tmp.name, f"{name}{round_no}.json")
                self.write(path, meaning([verdict(f"{name}{i}") for i in range(40)]))
                files.append(path)
            procs = [subprocess.Popen([sys.executable, "-I", SCRIPT, f, receipts], stdout=subprocess.PIPE,
                                      stderr=subprocess.PIPE, text=True) for f in files]
            for p in procs:
                p.communicate(timeout=30)
                self.assertEqual(p.returncode, 0)
            with open(receipts) as fh:
                self.assertEqual(len(json.load(fh)), 80, f"round {round_no} lost entries")


class TestIncomplete(Base):
    def test_rule4_incomplete_saves_and_exits_1(self):
        r = self.run_it(meaning([verdict("a")], not_run=["k2: not run: helper limit reached"],
                                failed=["k3: first call returned nothing usable"], complete=False))
        self.assertEqual(r.returncode, 1)
        self.assertIn("k2: not run: helper limit reached", r.stderr)
        self.assertIn("k3: first call returned nothing usable", r.stderr)
        self.assertEqual(sorted(self.saved()), ["a"])
        self.assertIn("1 added", r.stdout)

    def test_rule4_not_run_must_be_list_of_text(self):
        r = self.run_it(meaning([verdict("a")], not_run=[5], complete=False))
        self.assertEqual(r.returncode, 2)


class TestEndToEnd(Base):
    def run_scorer(self, *args):
        return subprocess.run([sys.executable, "-I", SCORER, *args], capture_output=True, text=True)

    def test_keys_from_candidates_then_score(self):
        c = self.run_scorer("--candidates", KEY, "known-fail-writing", SMOKE)
        self.assertEqual(c.returncode, 0, c.stderr)
        pairs = json.loads(c.stdout)["pairs"]
        by = {(p["item"], p["line"]): p["key"] for p in pairs}
        words = {("M2", 16): "same", ("M3", 17): "same", ("M3", 15): "same", ("N2", 16): "not_same"}
        self.assertEqual(sorted(by), sorted(words))
        res = meaning([verdict(by[k], w) for k, w in words.items()])
        r = self.run_it(res)
        self.assertEqual(r.returncode, 0, r.stderr)
        s = self.run_scorer(KEY, "known-fail-writing", SMOKE, "--receipts", self.receipts)
        self.assertEqual(s.returncode, 1, s.stdout + s.stderr)
        lines = s.stdout.splitlines()
        self.assertEqual(sum(1 for x in lines if x.startswith("FOUND M2")), 1, s.stdout)
        self.assertEqual(sum(1 for x in lines if x.startswith("FOUND M3")), 1, s.stdout)
        self.assertEqual(sum(1 for x in lines if x.startswith("REPEAT M3")), 1, s.stdout)
        self.assertEqual(sum(1 for x in lines if x.startswith("MISSED N2")), 1, s.stdout)
        self.assertEqual(sum(1 for x in lines if x.startswith("EXTRA")), 1, s.stdout)
        self.assertEqual(lines[-1].strip(), "FAIL", s.stdout)


if __name__ == "__main__":
    unittest.main()
