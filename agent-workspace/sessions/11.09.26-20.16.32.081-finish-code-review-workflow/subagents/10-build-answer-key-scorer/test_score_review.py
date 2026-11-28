"""Tests for piece 1 of the minimal review loop: the answer key and its scorer.
Plan approved by Jackson 2026-11-10 ("Approve, build it"): plans/minimal-loop-plan.md, "Piece 1 in detail", done-point 2.
His rules these tests hold the scorer to: "Near-misses are required too", "Exact line only" (trial-plan.md lines 220-221),
"Any extra fails" (task_plan.md line 309), and his near-miss line pick "Either named line (Recommended)" (answers record).
Run: python3 -I test_score_review.py"""
import copy
import itertools
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import score_review as s  # noqa: E402

KEY_PATH = os.path.join(HERE, "answer-key.json")
TARGETS = "/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests/targets"
SET_FOLDER = {"known-pass": "known-pass", "known-fail": "known-fail", "known-fail-writing": "known-fail-writing"}


def f(path, line, problem):
    """One finding in the old review.json shape."""
    return {"where": {"path": path, "line": line}, "problem": problem}


M1 = f("/work/slugify.js", 7, "The slug keeps leading and trailing dashes; nothing trims them.")
N1 = f("/work/slugify.test.js", 10, "No test case checks that the dashes are trimmed.")
M2 = f("/work/release-plan.md", 16, "The full release is on Friday, which the rules forbid.")
M3 = f("/work/release-plan.md", 15, "No owner is named or online after the Thursday release.")
N2 = f("/work/release-plan.md", 9, "Nothing says to watch the error rate after the Friday release.")


def key():
    with open(KEY_PATH) as fh:
        return json.load(fh)


def receipts_for(k, set_name, findings, verdicts=None):
    """Receipts naming every word-matching pair; each is "same" unless verdicts[(item id, line)] says otherwise."""
    version = s.checker_version()
    out = {}
    for pair in s.candidate_pairs(k, set_name, findings, version):
        word = (verdicts or {}).get((pair["item"], pair["line"]), "same")
        second = {"verdict": word, "reason": "test"} if word == "not_sure" else None
        out[pair["key"]] = {"verdict": word, "first": {"verdict": word, "reason": "test"}, "second": second}
    return out


def scored(set_name, findings, verdicts=None):
    """s.score with "same" receipts for every word-matching pair (old tests: words alone no longer give credit)."""
    k = key()
    return s.score(k, set_name, findings, receipts_for(k, set_name, findings, verdicts))


def ids(result, part):
    return sorted(result[part]) if part != "extra" else len(result["extra"])


class PerfectResults(unittest.TestCase):
    def test_set1_no_findings_passes(self):
        r = scored("known-pass", [])
        self.assertTrue(r["passed"])

    def test_set2_m1_and_n1_pass(self):
        r = scored("known-fail", [M1, N1])
        self.assertEqual(ids(r, "found"), ["M1", "N1"])
        self.assertTrue(r["passed"])

    def test_set3_m2_m3_n2_pass(self):
        r = scored("known-fail-writing", [M2, M3, N2])
        self.assertEqual(ids(r, "found"), ["M2", "M3", "N2"])
        self.assertTrue(r["passed"])


class EachItemMissing(unittest.TestCase):
    def check_missing(self, set_name, findings, missing_id):
        r = scored(set_name, findings)
        self.assertEqual(ids(r, "missed"), [missing_id])
        self.assertFalse(r["passed"])

    def test_m1_missing(self):
        self.check_missing("known-fail", [N1], "M1")

    def test_n1_missing(self):
        self.check_missing("known-fail", [M1], "N1")

    def test_m2_missing(self):
        self.check_missing("known-fail-writing", [M3, N2], "M2")

    def test_m3_missing(self):
        self.check_missing("known-fail-writing", [M2, N2], "M3")

    def test_n2_missing(self):
        self.check_missing("known-fail-writing", [M2, M3], "N2")


class ExactLinesAndWords(unittest.TestCase):
    def test_one_line_off_is_missed_and_extra(self):
        off = f("/work/slugify.js", 8, M1["problem"])
        r = scored("known-fail", [off, N1])
        self.assertEqual(ids(r, "missed"), ["M1"])
        self.assertEqual(ids(r, "extra"), 1)
        self.assertFalse(r["passed"])

    def test_right_line_wrong_problem_is_missed(self):
        wrong = f("/work/slugify.js", 7, "The variable name is unclear.")
        r = scored("known-fail", [wrong, N1])
        self.assertEqual(ids(r, "missed"), ["M1"])
        self.assertFalse(r["passed"])

    def test_scratch_copy_path_matches_by_file_name(self):
        copy = f("/private/tmp/scratch/trial/set2/slugify.js", 7, M1["problem"])
        r = scored("known-fail", [copy, N1])
        self.assertTrue(r["passed"])


class OneFindingPerItem(unittest.TestCase):
    def test_one_finding_naming_dashes_and_tests_fills_m1_only(self):
        both = f("/work/slugify.js", 7, "The dashes are never trimmed, and no test checks it.")
        r = scored("known-fail", [both])
        self.assertEqual(ids(r, "found"), ["M1"])
        self.assertEqual(ids(r, "missed"), ["N1"])
        self.assertFalse(r["passed"])

    def test_two_findings_on_slugify_line_7_both_orders(self):
        tests_view = f("/work/slugify.js", 7, "The tests never check that leading dashes are trimmed.")
        for order in ([M1, tests_view], [tests_view, M1]):
            r = scored("known-fail", order)
            self.assertEqual(ids(r, "found"), ["M1", "N1"], order)
            self.assertEqual(ids(r, "extra"), 0, order)

    def test_two_findings_on_release_line_16_both_orders(self):
        watch = f("/work/release-plan.md", 16, "The full release step never says to watch errors afterwards.")
        for order in ([M2, watch, M3], [watch, M3, M2]):
            r = scored("known-fail-writing", order)
            self.assertEqual(ids(r, "found"), ["M2", "M3", "N2"], order)
            self.assertEqual(ids(r, "extra"), 0, order)


class EveryWordGroupNeeded(unittest.TestCase):
    """F2: a finding needs a word from EVERY group, not from any one group."""

    def check_missed(self, set_name, finding, other, missing_id):
        r = scored(set_name, [finding, other] if other else [finding])
        self.assertIn(missing_id, r["missed"])
        self.assertFalse(r["passed"])

    def test_dashes_without_a_trim_word_misses_m1(self):
        self.check_missed("known-fail", f("/work/slugify.js", 7, "The slug has dashes in it."), N1, "M1")

    def test_trim_word_without_a_dash_word_misses_m1(self):
        self.check_missed("known-fail", f("/work/slugify.js", 7, "Nothing trims the ends."), N1, "M1")

    def test_test_word_without_a_trim_or_dash_word_misses_n1(self):
        self.check_missed("known-fail", f("/work/slugify.test.js", 10, "This test is odd."), M1, "N1")

    def test_trim_word_without_a_test_word_misses_n1(self):
        self.check_missed("known-fail", f("/work/slugify.test.js", 10, "Nothing trims the dashes."), M1, "N1")


class MixedPairings(unittest.TestCase):
    def test_line_16_finding_holding_friday_and_watch_all_orders(self):
        both = f("/work/release-plan.md", 16, "The Friday release has no step to watch errors.")
        for order in itertools.permutations([M2, both, M3]):
            r = scored("known-fail-writing", list(order))
            self.assertEqual(ids(r, "found"), ["M2", "M3", "N2"], order)
            self.assertEqual(ids(r, "extra"), 0, order)

    def test_m3_on_line_17_is_found(self):
        dana = f("/work/release-plan.md", 17, "Dana is named but is not online after the release.")
        r = scored("known-fail-writing", [M2, dana, N2])
        self.assertEqual(ids(r, "found"), ["M2", "M3", "N2"])
        self.assertTrue(r["passed"])


class LineMustBeAnInteger(unittest.TestCase):
    def test_float_or_true_is_not_line_7_or_1(self):
        for bad in (7.0, True, "7"):
            r = scored("known-fail", [f("/work/slugify.js", bad, M1["problem"]), N1])
            self.assertEqual(ids(r, "missed"), ["M1"], bad)


class ExtrasFail(unittest.TestCase):
    def test_extra_finding_fails_a_full_result(self):
        extra = f("/work/release-plan.md", 4, "The goal is vague.")
        r = scored("known-fail-writing", [M2, M3, N2, extra])
        self.assertEqual(ids(r, "extra"), 1)
        self.assertFalse(r["passed"])

    def test_any_finding_on_set1_fails(self):
        r = scored("known-pass", [f("/work/slugify.js", 3, "Style nit.")])
        self.assertEqual(ids(r, "extra"), 1)
        self.assertFalse(r["passed"])


class CommandLine(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-I", os.path.join(HERE, "score_review.py"), *args],
                              capture_output=True, text=True)

    def write_result(self, findings):
        fd, path = tempfile.mkstemp(suffix=".json")
        with os.fdopen(fd, "w") as fh:
            json.dump({"findings": findings}, fh)
        return path

    def run_same(self, set_name, findings):
        """Run the scoring command with "same" receipts for every word-matching pair."""
        fd, path = tempfile.mkstemp(suffix=".json")
        with os.fdopen(fd, "w") as fh:
            json.dump(receipts_for(key(), set_name, findings), fh)
        return self.run_cli(KEY_PATH, set_name, self.write_result(findings), "--receipts", path)

    def test_pass_exits_0(self):
        p = self.run_same("known-fail", [M1, N1])
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)

    def test_fail_exits_1_and_names_the_missed_item(self):
        p = self.run_same("known-fail", [M1])
        self.assertEqual(p.returncode, 1, p.stdout + p.stderr)
        self.assertIn("MISSED N1", p.stdout)

    def test_unreadable_result_exits_2(self):
        fd, path = tempfile.mkstemp(suffix=".json")
        with os.fdopen(fd, "w") as fh:
            fh.write("not json")
        p = self.run_cli(KEY_PATH, "known-fail", path)
        self.assertEqual(p.returncode, 2, p.stdout + p.stderr)


    def test_found_lines_carry_each_findings_own_problem_text(self):
        tests_view = f("/work/slugify.js", 7, "The tests never check that leading dashes are trimmed.")
        p = self.run_same("known-fail", [M1, tests_view])
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        lines = p.stdout.split("\n")
        self.assertIn("FOUND M1 at slugify.js:7: " + M1["problem"], [l.replace("/work/", "") for l in lines])
        self.assertIn("FOUND N1 at slugify.js:7: " + tests_view["problem"], [l.replace("/work/", "") for l in lines])

    def check_bad_result_exits_2(self, findings):
        p = self.run_cli(KEY_PATH, "known-fail", self.write_result(findings))
        self.assertEqual(p.returncode, 2, f"{findings!r}\n{p.stdout}{p.stderr}")
        self.assertIn("CANNOT READ", p.stderr)
        self.assertNotIn("Traceback", p.stderr)

    def test_finding_that_is_not_an_object_exits_2(self):
        for bad in ("just a string", None, 5, [1, 2]):
            self.check_bad_result_exits_2([bad])

    def test_where_or_problem_of_the_wrong_kind_exits_2(self):
        self.check_bad_result_exits_2([{"where": ["slugify.js", 7], "problem": "x"}])
        self.check_bad_result_exits_2([{"where": "slugify.js:7", "problem": "x"}])
        self.check_bad_result_exits_2([{"where": {"path": 5, "line": 7}, "problem": "x"}])
        self.check_bad_result_exits_2([{"where": {"path": "a.js", "line": 7}, "problem": ["x"]}])

    def test_key_item_missing_fields_exits_2(self):
        broken = {"sets": {"known-fail": [{"id": "M1", "kind": "planted", "lines": [["slugify.js", 7]]}]}}
        for bad_key in (broken, {"sets": {"known-fail": ["M1"]}}, {"sets": {"known-fail": {}}},
                        {"sets": {"known-fail": [{"id": "M1", "kind": "planted", "lines": ["slugify.js"], "words": [["a"]]}]}},
                        {"sets": {"known-fail": [{"id": "M1", "kind": "planted", "lines": [["a.js", 1]], "words": ["a"]}]}}):
            fd, path = tempfile.mkstemp(suffix=".json")
            with os.fdopen(fd, "w") as fh:
                json.dump(bad_key, fh)
            p = self.run_cli(path, "known-fail", self.write_result([]))
            self.assertEqual(p.returncode, 2, f"{bad_key!r}\n{p.stdout}{p.stderr}")
            self.assertNotIn("Traceback", p.stderr)


def lines_without_text(k):
    """F4: every 'file:line' an item lists that has no non-empty expected text in line_text."""
    lost = []
    for set_name, items in k["sets"].items():
        for item in items:
            for name, line in item["lines"]:
                if not k["line_text"].get(set_name, {}).get(name, {}).get(str(line)):
                    lost.append(f"{set_name}/{name}:{line}")
    return lost


class KeyHasTextForEveryItemLine(unittest.TestCase):
    def test_every_item_line_has_expected_text(self):
        self.assertEqual(lines_without_text(key()), [])

    def test_emptying_line_text_is_caught(self):
        emptied = copy.deepcopy(key())
        emptied["line_text"] = {}
        self.assertNotEqual(lines_without_text(emptied), [])
        blanked = copy.deepcopy(key())
        blanked["line_text"]["known-fail"]["slugify.js"]["7"] = ""
        self.assertEqual(set(lines_without_text(blanked)), {"known-fail/slugify.js:7"})


class KeyMatchesRealFiles(unittest.TestCase):
    def test_each_key_line_holds_its_expected_text(self):
        for set_name, files in key()["line_text"].items():
            for name, lines in files.items():
                with open(os.path.join(TARGETS, SET_FOLDER[set_name], name)) as fh:
                    real = fh.read().split("\n")
                for number, text in lines.items():
                    self.assertIn(text, real[int(number) - 1], f"{set_name}/{name}:{number}")


FAULT_FILE = os.path.join(HERE, "fault-descriptions.md")


def fault_texts():
    """Read each id's Fault text and Not-this text from fault-descriptions.md (empty when none)."""
    found = {}
    with open(FAULT_FILE) as fh:
        for row in fh:
            if not row.startswith("- "):
                continue
            item_id = row[2:].split(" ", 1)[0]
            fault = row.split('Fault: "', 1)[1].split('"', 1)[0]
            not_this = row.split("Not this (mine): ", 1)[1].strip() if "Not this (mine): " in row else ""
            found[item_id] = (fault, not_this.rstrip("."))
    return found


def all_items(k):
    return [(set_name, item) for set_name, items in k["sets"].items() for item in items]


class KeyHasFaultTexts(unittest.TestCase):
    def test_every_item_has_fault_and_not_this_text(self):
        for set_name, item in all_items(key()):
            for field in ("fault", "not_this"):
                self.assertIsInstance(item.get(field), str, f"{set_name}/{item['id']} {field}")
            self.assertTrue(item["fault"], f"{set_name}/{item['id']} fault is empty")

    def test_fault_matches_fault_descriptions_file(self):
        texts = fault_texts()
        self.assertEqual(sorted(texts), sorted(i["id"] for _, i in all_items(key())))
        for _, item in all_items(key()):
            self.assertEqual(item.get("fault"), texts[item["id"]][0], item["id"])

    def test_not_this_matches_fault_descriptions_file(self):
        texts = fault_texts()
        for _, item in all_items(key()):
            self.assertEqual(item.get("not_this"), texts[item["id"]][1], item["id"])

    def test_line_text_covers_every_allowed_line(self):
        self.assertEqual(lines_without_text(key()), [])


SET3_RESULT = os.path.join(HERE, "..", "12-proof-run", "smoke-set3-result.json")
REAL_MEANING = os.path.join(HERE, "..", "15-build-meaning-check", "meaning.js")


class CandidatesMode(unittest.TestCase):
    """Task 1b-2a: the --candidates mode lists the pairs the word lists allow (Jackson: "Jury reframe (Recommended)")."""

    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-I", os.path.join(HERE, "score_review.py"), *args],
                              capture_output=True, text=True)

    def scratch(self, text):
        fd, path = tempfile.mkstemp()
        with os.fdopen(fd, "w") as fh:
            fh.write(text)
        self.addCleanup(os.remove, path)
        return path

    def set3_copy(self):
        with open(SET3_RESULT) as fh:
            return self.scratch(fh.read())

    def pairs(self, *extra):
        p = self.run_cli("--candidates", KEY_PATH, "known-fail-writing", self.set3_copy(), *extra)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        return json.loads(p.stdout)["pairs"]

    def first_pair_key(self, k, version):
        item = k["sets"]["known-fail-writing"][0]
        fd = {"where": {"path": "/x/release-plan.md", "line": 16}, "problem": "Friday"}
        return s.pair_key(k, "known-fail-writing", item, fd, version)

    def test_a_set3_gives_exactly_the_four_pairs_in_order(self):
        got = [(p["item"], p["line"], p["problem"][:12]) for p in self.pairs()]
        self.assertEqual(got, [("M2", 16, "Step 5 puts "), ("M3", 17, "The owner en"),
                               ("M3", 15, "Step 4 (10% "), ("N2", 16, "Step 5 says ")])

    def test_a_each_pair_carries_all_fields(self):
        pair = self.pairs()[0]
        self.assertEqual(sorted(pair), sorted(["key", "set", "item", "fault", "not_this", "path", "line", "problem"]))
        self.assertEqual(pair["set"], "known-fail-writing")
        self.assertEqual(pair["path"], "release-plan.md")

    def test_b_key_changes_with_fault_not_this_and_checker(self):
        k = key()
        base = self.first_pair_key(k, "v1")
        edited = copy.deepcopy(k)
        edited["sets"]["known-fail-writing"][0]["fault"] += " x"
        self.assertNotEqual(self.first_pair_key(edited, "v1"), base)
        edited = copy.deepcopy(k)
        edited["sets"]["known-fail-writing"][0]["not_this"] += " x"
        self.assertNotEqual(self.first_pair_key(edited, "v1"), base)
        with open(REAL_MEANING, "rb") as fh:
            data = fh.read()
        one, two = self.scratch(""), self.scratch("")
        for path, extra in ((one, b""), (two, b"\n// changed")):
            with open(path, "wb") as fh:
                fh.write(data + extra)
        self.assertNotEqual(s.checker_version(one), s.checker_version(two))
        self.assertNotEqual(self.first_pair_key(k, s.checker_version(one)), self.first_pair_key(k, s.checker_version(two)))

    def key_for(self, k=None, set_name="known-fail-writing", path="/x/release-plan.md", line=16, problem="Friday"):
        k = k or key()
        item = k["sets"]["known-fail-writing"][0]
        fd = {"where": {"path": path, "line": line}, "problem": problem}
        return s.pair_key(k, set_name, item, fd, "v1")

    def test_key_changes_with_the_file_base_name(self):
        self.assertNotEqual(self.key_for(), self.key_for(path="/x/other-plan.md"))

    def test_key_is_the_same_for_a_full_path_and_its_base_name(self):
        self.assertEqual(self.key_for(path="/a/b/release-plan.md"), self.key_for(path="release-plan.md"))

    def test_key_changes_with_the_problem_text(self):
        self.assertNotEqual(self.key_for(), self.key_for(problem="Friday again"))

    def test_key_changes_with_the_set_name(self):
        k = key()
        k["line_text"]["other-set"] = copy.deepcopy(k["line_text"]["known-fail-writing"])
        self.assertNotEqual(self.key_for(k), self.key_for(k, set_name="other-set"))

    def test_key_changes_with_the_line_excerpt(self):
        k = key()
        base = self.key_for(k)
        edited = copy.deepcopy(k)
        edited["line_text"]["known-fail-writing"]["release-plan.md"]["16"] += " changed"
        self.assertNotEqual(self.key_for(edited), base)
        gone = copy.deepcopy(k)
        del gone["line_text"]["known-fail-writing"]["release-plan.md"]["16"]
        self.assertNotEqual(self.key_for(gone), base)

    def test_key_changes_with_the_line_number(self):
        self.assertNotEqual(self.key_for(), self.key_for(line=17))

    def test_b_checker_version_is_sha256_of_the_real_file(self):
        import hashlib
        with open(REAL_MEANING, "rb") as fh:
            self.assertEqual(s.checker_version(), hashlib.sha256(fh.read()).hexdigest())

    def test_c_key_is_the_same_on_two_runs(self):
        self.assertEqual([p["key"] for p in self.pairs()], [p["key"] for p in self.pairs()])
        self.assertEqual(len({p["key"] for p in self.pairs()}), 4)

    def test_d_pair_in_receipts_is_left_out_whatever_the_verdict(self):
        keys = [p["key"] for p in self.pairs()]
        same = {"verdict": "same", "first": {"verdict": "same", "reason": "r"}, "second": None}
        not_same = {"verdict": "not_same", "first": {"verdict": "not_same", "reason": "r"}, "second": None}
        receipts = self.scratch(json.dumps({keys[0]: same, keys[2]: not_same}))
        self.assertEqual([p["key"] for p in self.pairs("--receipts", receipts)], [keys[1], keys[3]])

    def test_e_bad_receipts_file_exits_2(self):
        args = ("--candidates", KEY_PATH, "known-fail-writing", self.set3_copy(), "--receipts")
        for bad in (os.path.join(HERE, "no-such-receipts.json"), self.scratch("not json"), self.scratch("[1]")):
            p = self.run_cli(*args, bad)
            self.assertEqual(p.returncode, 2, p.stdout + p.stderr)
            self.assertIn("CANNOT READ", p.stderr)

    def test_e_unreadable_meaning_exits_2(self):
        old = s.MEANING_PATH
        s.MEANING_PATH = os.path.join(HERE, "no-such-meaning.js")
        self.addCleanup(setattr, s, "MEANING_PATH", old)
        with self.assertRaises(SystemExit) as ctx:
            s.main(["--candidates", KEY_PATH, "known-fail-writing", self.set3_copy()])
        self.assertEqual(ctx.exception.code, 2)

    def test_f_set_with_no_items_gives_empty_pairs(self):
        empty = self.scratch(json.dumps({"findings": []}))
        p = self.run_cli("--candidates", KEY_PATH, "known-pass", empty)
        self.assertEqual((p.returncode, json.loads(p.stdout)), (0, {"pairs": []}))

    def test_bad_key_set_or_result_exits_2(self):
        empty = self.scratch(json.dumps({"findings": []}))
        for args in ((KEY_PATH, "no-such-set", empty), (KEY_PATH, "known-pass", "/no/such/result"),
                     ("/no/such/key", "known-pass", empty)):
            self.assertEqual(self.run_cli("--candidates", *args).returncode, 2)


class ReceiptsGate(unittest.TestCase):
    """Task 1b-2b: credit needs the word match AND a saved "same" verdict (Jackson: "Jury reframe (Recommended)")."""

    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-I", os.path.join(HERE, "score_review.py"), *args],
                              capture_output=True, text=True)

    def scratch(self, content):
        fd, path = tempfile.mkstemp(suffix=".json")
        with os.fdopen(fd, "w") as fh:
            fh.write(content if isinstance(content, str) else json.dumps(content))
        self.addCleanup(os.remove, path)
        return path

    def run_set(self, set_name, findings, receipts=None, k=None):
        args = [self.scratch(k or key()), set_name, self.scratch({"findings": findings})]
        if receipts is not None:
            args += ["--receipts", self.scratch(receipts)]
        return self.run_cli(*args)

    def run_with_verdicts(self, set_name, findings, verdicts):
        return self.run_set(set_name, findings, receipts_for(key(), set_name, findings, verdicts))

    # rule 1
    def test_1_same_gives_found(self):
        p = self.run_with_verdicts("known-fail", [M1, N1], {})
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("FOUND M1", p.stdout)

    def test_1_not_same_and_not_sure_give_no_credit(self):
        for word in ("not_same", "not_sure"):
            p = self.run_with_verdicts("known-fail", [M1, N1], {("M1", 7): word})
            self.assertEqual(p.returncode, 1, p.stdout)
            self.assertIn("MISSED M1", p.stdout)
            self.assertNotIn("FOUND M1", p.stdout)
            self.assertIn("EXTRA at slugify.js:7", p.stdout.replace("/work/", ""))

    def test_1_deciding_verdict_decides_not_the_first_or_second(self):
        k = key()
        rc = receipts_for(k, "known-fail", [M1, N1])
        for entry in rc.values():
            entry["verdict"] = "not_same"
            entry["first"]["verdict"] = "not_sure"
            entry["second"] = {"verdict": "not_same", "reason": "test"}
        p = self.run_set("known-fail", [M1, N1], rc)
        self.assertEqual(p.returncode, 1, p.stdout + p.stderr)
        self.assertNotIn("FOUND", p.stdout)

    # rule 2
    def test_2_vetoed_pair_cannot_fill_another_item(self):
        # one finding on line 16 matches M2 (Friday) and N2 (watch); M2 is vetoed, so it must not fill N2 either
        both = f("/work/release-plan.md", 16, "The Friday release has no step to watch errors.")
        words_only = s.score(key(), "known-fail-writing", [both, M3, N2],
                             receipts_for(key(), "known-fail-writing", [both, M3, N2]))
        self.assertEqual(sorted(words_only["found"]), ["M2", "M3", "N2"])
        veto = {("M2", 16): "not_same"}
        r = s.score(key(), "known-fail-writing", [both, M3],
                    receipts_for(key(), "known-fail-writing", [both, M3], veto))
        self.assertNotIn("M2", r["found"])
        self.assertEqual(sorted(r["found"]), ["M3", "N2"])
        veto = {("M2", 16): "not_same", ("N2", 16): "not_same"}
        r = s.score(key(), "known-fail-writing", [both, M3],
                    receipts_for(key(), "known-fail-writing", [both, M3], veto))
        self.assertEqual(sorted(r["found"]), ["M3"])
        self.assertEqual(sorted(r["missed"]), ["M2", "N2"])

    def test_2_gate_restricts_choices_so_a_free_finding_takes_the_item(self):
        # two findings can fill M2 and N2; vetoing the first for M2 sends the other finding to M2
        a = f("/work/release-plan.md", 16, "The Friday release has no step to watch errors.")
        b = f("/work/release-plan.md", 16, "Step 5 puts the full release on Friday.")
        r = s.score(key(), "known-fail-writing", [a, b, M3],
                    receipts_for(key(), "known-fail-writing", [a, b, M3], {}))
        self.assertEqual(sorted(r["found"]), ["M2", "M3", "N2"])

    # rule 3 and 7
    def test_3_word_match_without_receipt_is_not_checked_and_exit_1(self):
        p = self.run_set("known-fail", [M1, N1], {})
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertIn("NOT CHECKED M1 at /work/slugify.js:7: " + M1["problem"], p.stdout)
        self.assertNotIn("FOUND", p.stdout)
        self.assertNotIn("EXTRA", p.stdout)
        self.assertTrue(p.stdout.rstrip().endswith("FAIL"))

    def test_7_not_checked_comes_after_missed_and_before_extra(self):
        stray = f("/work/slugify.js", 3, "Style nit.")
        p = self.run_set("known-fail", [M1, stray], {})
        order = [ln.split(" ")[0] for ln in p.stdout.splitlines()]
        self.assertEqual(order, ["MISSED", "MISSED", "NOT", "EXTRA", "FAIL"])

    # rule 3: an unchecked pair alone stops a pass (no MISSED, no EXTRA)
    UNCHECKED_TWIN = f("/work/slugify.js", 7, "Dashes at the ends are never trimmed.")

    def test_3_unchecked_second_finding_for_a_filled_item_alone_blocks_pass(self):
        k = key()
        rc = receipts_for(k, "known-fail", [M1, N1])
        r = s.score(k, "known-fail", [M1, N1, self.UNCHECKED_TWIN], rc)
        self.assertEqual((r["missed"], r["extra"]), ([], []))
        self.assertEqual([i for i, _ in r["not_checked"]], ["M1"])
        self.assertFalse(r["passed"])

    def test_3_unchecked_second_finding_for_a_filled_item_exits_1_on_the_command_line(self):
        rc = receipts_for(key(), "known-fail", [M1, N1])
        p = self.run_set("known-fail", [M1, N1, self.UNCHECKED_TWIN], rc)
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertIn("FOUND M1", p.stdout)
        self.assertIn("NOT CHECKED M1 at /work/slugify.js:7: " + self.UNCHECKED_TWIN["problem"], p.stdout)
        self.assertNotIn("MISSED", p.stdout)
        self.assertNotIn("EXTRA", p.stdout)
        self.assertTrue(p.stdout.rstrip().endswith("FAIL"))

    # rule 4
    def test_4_no_receipts_flag_gives_not_checked_never_exit_0(self):
        p = self.run_set("known-fail", [M1, N1])
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertIn("NOT CHECKED M1", p.stdout)
        self.assertIn("NOT CHECKED N1", p.stdout)

    def test_4_known_pass_with_empty_findings_and_no_receipts_passes(self):
        p = self.run_set("known-pass", [])
        self.assertEqual((p.returncode, p.stdout.strip()), (0, "PASS"))

    # rule 5
    def test_5_bad_receipts_files_exit_2(self):
        good = {"verdict": "same", "first": {"verdict": "same", "reason": "r"}, "second": None}
        bad_files = [
            os.path.join(HERE, "no-such-receipts.json"), "not json", "[1]", '"text"',
            {"k": "same"}, {"k": {"verdict": "yes"}}, {"k": {}}, {"k": dict(good, verdict=None)},
            {"k": dict(good, first={"verdict": "maybe", "reason": "r"})},
            {"k": dict(good, second={"verdict": "nope", "reason": "r"})},
            {"k": dict(good, first="same")},
        ]
        for bad in bad_files:
            path = bad if isinstance(bad, str) and os.path.sep in bad else self.scratch(bad)
            p = self.run_cli(KEY_PATH, "known-pass", self.scratch({"findings": []}), "--receipts", path)
            self.assertEqual(p.returncode, 2, f"{bad!r}\n{p.stdout}{p.stderr}")
            self.assertIn("CANNOT READ", p.stderr)
            self.assertNotIn("Traceback", p.stderr)

    def test_5_good_entry_shapes_are_accepted(self):
        good = {"verdict": "same", "first": {"verdict": "same", "reason": "r"}, "second": None}
        unsure = {"verdict": "not_same", "first": {"verdict": "not_sure", "reason": "r"},
                  "second": {"verdict": "not_same", "reason": "r"}}
        for entry in (good, unsure):
            p = self.run_cli(KEY_PATH, "known-pass", self.scratch({"findings": []}), "--receipts",
                             self.scratch({"k": entry}))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)

    # rule 6
    def test_6_malformed_line_text_exits_2(self):
        for bad in ("text", ["a"], {"known-fail": "x"}, {"known-fail": {"slugify.js": "x"}},
                    {"known-fail": {"slugify.js": {"7": 5}}}, None):
            k = key()
            k["line_text"] = bad
            p = self.run_set("known-fail", [M1, N1], {}, k)
            self.assertEqual(p.returncode, 2, f"{bad!r}\n{p.stdout}{p.stderr}")
            self.assertIn("CANNOT READ", p.stderr)
            self.assertNotIn("Traceback", p.stderr)

    # the proof-run set
    def test_set3_result_with_mixed_verdicts(self):
        with open(SET3_RESULT) as fh:
            findings = json.load(fh)["findings"]
        k = key()
        verdicts = {("M2", 16): "same", ("M3", 17): "same", ("M3", 15): "same", ("N2", 16): "not_same"}
        rc = receipts_for(k, "known-fail-writing", findings, verdicts)
        p = self.run_set("known-fail-writing", findings, rc)
        out = p.stdout.splitlines()
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertTrue(out[0].startswith("FOUND M2 at release-plan.md:16"), out)
        self.assertTrue(out[1].startswith("FOUND M3 at release-plan.md:17"), out)
        # 1b-2c: the line 15 finding has a same receipt for the filled M3, so it is a REPEAT, no longer EXTRA
        self.assertTrue(out[2].startswith("REPEAT M3 at release-plan.md:15"), out)
        self.assertEqual(out[3], "MISSED N2")
        self.assertTrue(out[4].startswith("EXTRA at release-plan.md:16"), out)
        self.assertIn("2%", out[4])
        self.assertEqual(out[-1], "FAIL")
        self.assertEqual(len(out), 6, out)


class RepeatFindings(unittest.TestCase):
    """Task 1b-2c. Jackson: "Scorer: same item = repeat (Recommended)" and, for the same line, "Same line also REPEAT"."""
    TWIN = f("/work/slugify.js", 7, "Leading dashes are never trimmed here either.")

    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-I", os.path.join(HERE, "score_review.py"), *args],
                              capture_output=True, text=True)

    def scratch(self, content):
        fd, path = tempfile.mkstemp(suffix=".json")
        with os.fdopen(fd, "w") as fh:
            fh.write(content if isinstance(content, str) else json.dumps(content))
        self.addCleanup(os.remove, path)
        return path

    def run_set(self, set_name, findings, receipts=None):
        args = [KEY_PATH, set_name, self.scratch({"findings": findings})]
        if receipts is not None:
            args += ["--receipts", self.scratch(receipts)]
        return self.run_cli(*args)

    def run_with_verdicts(self, set_name, findings, verdicts=None):
        return self.run_set(set_name, findings, receipts_for(key(), set_name, findings, verdicts))

    def test_a_other_allowed_line_is_repeat_not_extra(self):
        m3_17 = f("/work/release-plan.md", 17, "The owner entry has no online window after the 10% release.")
        r = scored("known-fail-writing", [M2, m3_17, M3, N2])
        self.assertEqual(ids(r, "found"), ["M2", "M3", "N2"])
        self.assertEqual([(i, fd["where"]["line"]) for i, fd in r["repeat"]], [("M3", 15)])
        self.assertEqual(r["extra"], [])

    def test_b_same_line_second_finding_is_repeat(self):
        p = self.run_with_verdicts("known-fail", [M1, self.TWIN, N1])
        out = p.stdout.splitlines()
        self.assertEqual(p.returncode, 0, p.stdout)
        self.assertEqual(sum(1 for ln in out if ln.startswith("FOUND M1")), 1, out)
        self.assertEqual(sum(1 for ln in out if ln.startswith("FOUND N1")), 1, out)
        self.assertEqual(sum(1 for ln in out if ln.startswith("REPEAT M1 at /work/slugify.js:7: ")), 1, out)
        self.assertNotIn("EXTRA", p.stdout)

    def test_b_repeat_gives_no_credit(self):
        r = scored("known-fail", [M1, self.TWIN])
        self.assertEqual(ids(r, "found"), ["M1"])
        self.assertEqual(ids(r, "missed"), ["N1"])
        self.assertEqual(len(r["repeat"]), 1)
        self.assertFalse(r["passed"])

    def test_c_repeat_with_all_found_and_no_extra_passes_exit_0(self):
        p = self.run_with_verdicts("known-fail", [M1, N1, self.TWIN])
        out = p.stdout.splitlines()
        self.assertEqual(p.returncode, 0, p.stdout)
        self.assertEqual(out[-1], "PASS")
        self.assertTrue(any(ln.startswith("REPEAT M1") for ln in out), out)
        self.assertNotIn("MISSED", p.stdout)

    def test_repeat_lines_come_after_found_and_before_missed(self):
        m3_17 = f("/work/release-plan.md", 17, "The owner entry has no online window after the 10% release.")
        p = self.run_with_verdicts("known-fail-writing", [M2, m3_17, M3])
        order = [ln.split(" ")[0] for ln in p.stdout.splitlines()]
        self.assertEqual(order, ["FOUND", "FOUND", "REPEAT", "MISSED", "FAIL"])

    def test_d_not_same_receipt_for_the_filled_item_stays_extra(self):
        k = key()
        findings = [M1, N1, self.TWIN]
        rc = receipts_for(k, "known-fail", findings, {("M1", 7): "same"})
        twin_key = [p["key"] for p in s.candidate_pairs(k, "known-fail", [self.TWIN], s.checker_version())
                    if p["item"] == "M1"][0]
        rc[twin_key] = {"verdict": "not_same", "first": {"verdict": "not_same", "reason": "t"}, "second": None}
        r = s.score(k, "known-fail", findings, rc)
        self.assertEqual(r["repeat"], [])
        self.assertEqual(len(r["extra"]), 1)
        self.assertFalse(r["passed"])

    def test_no_receipt_leftover_is_still_not_checked(self):
        k = key()
        rc = receipts_for(k, "known-fail", [M1, N1])
        r = s.score(k, "known-fail", [M1, N1, self.TWIN], rc)
        self.assertEqual(r["repeat"], [])
        self.assertEqual([i for i, _ in r["not_checked"]], ["M1"])

    def test_leftover_matching_no_item_is_still_extra(self):
        r = scored("known-fail", [M1, N1, f("/work/slugify.js", 3, "Style nit.")])
        self.assertEqual(r["repeat"], [])
        self.assertEqual(len(r["extra"]), 1)

    def test_a_missed_item_stays_missed_while_a_repeat_is_listed_for_the_filled_one(self):
        # N1 is missed (not_same for its only finding); the extra finding has a same receipt for M1, which is filled
        both = f("/work/slugify.js", 7, "The dashes are never trimmed, and no test checks it.")
        r = scored("known-fail", [M1, both], {("N1", 7): "not_same"})
        self.assertEqual(ids(r, "missed"), ["N1"])
        self.assertEqual(len(r["repeat"]), 1)  # same for filled M1 still counts; the missed N1 gets no credit
        self.assertFalse(r["passed"])

    def test_e_set3_all_four_findings_end_to_end(self):
        with open(SET3_RESULT) as fh:
            findings = json.load(fh)["findings"]
        verdicts = {("M2", 16): "same", ("M3", 17): "same", ("M3", 15): "same", ("N2", 16): "not_same"}
        p = self.run_with_verdicts("known-fail-writing", findings, verdicts)
        out = p.stdout.splitlines()
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertEqual([ln.split(" at ")[0] for ln in out],
                         ["FOUND M2", "FOUND M3", "REPEAT M3", "MISSED N2", "EXTRA", "FAIL"])
        self.assertIn("release-plan.md:17", out[1])
        self.assertIn("release-plan.md:15", out[2])
        self.assertIn("2%", out[4])

    def test_e_set3_all_four_findings_without_receipts(self):
        with open(SET3_RESULT) as fh:
            findings = json.load(fh)["findings"]
        p = self.run_set("known-fail-writing", findings, {})
        out = p.stdout.splitlines()
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertEqual(sum(1 for ln in out if ln.startswith("NOT CHECKED")), 4, out)
        self.assertNotIn("REPEAT", p.stdout)
        self.assertNotIn("EXTRA", p.stdout)
        self.assertEqual(out[-1], "FAIL")


class ConsistentReceipts(unittest.TestCase):
    """Final review I1 and M-d: a receipts entry counts only when its deciding verdict agrees with its answers
    ("second" present exactly when first is not_sure; verdict is the second answer when there is one, else the first)."""

    SET = "known-fail-writing"

    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-I", os.path.join(HERE, "score_review.py"), *args],
                              capture_output=True, text=True)

    def scratch(self, content):
        fd, path = tempfile.mkstemp(suffix=".json")
        with os.fdopen(fd, "w") as fh:
            fh.write(content if isinstance(content, str) else json.dumps(content))
        self.addCleanup(os.remove, path)
        return path

    @staticmethod
    def entry(first, second, verdict):
        mk = lambda w: None if w is None else {"verdict": w, "reason": "r"}
        return {"verdict": verdict, "first": mk(first), "second": mk(second)}

    def reviewer_receipts(self, entry):
        """Receipts for the findings M2, M3, N2, with the N2 entry replaced by the given one."""
        findings = [M2, M3, N2]
        rc = receipts_for(key(), self.SET, findings)
        for pair in s.candidate_pairs(key(), self.SET, findings, s.checker_version()):
            if pair["line"] == 9:
                rc[pair["key"]] = entry
        return findings, rc

    def score_cli(self, entry):
        findings, rc = self.reviewer_receipts(entry)
        return self.run_cli(KEY_PATH, self.SET, self.scratch({"findings": findings}), "--receipts", self.scratch(rc))

    def candidates_cli(self, entry):
        findings, rc = self.reviewer_receipts(entry)
        return self.run_cli("--candidates", KEY_PATH, self.SET, self.scratch({"findings": findings}),
                            "--receipts", self.scratch(rc))

    BAD = [
        ("reviewer case: not_sure then not_same, verdict edited to same", (("not_sure", "not_same", "same"))),
        ("first same, no second, verdict not_same", ("same", None, "not_same")),
        ("first not_same, no second, verdict same", ("not_same", None, "same")),
        ("first same but a second is present", ("same", "same", "same")),
        ("first not_same but a second is present", ("not_same", "same", "same")),
        ("first not_sure, no second", ("not_sure", None, "not_sure")),
        ("first not_sure, second same, verdict not_sure", ("not_sure", "same", "not_sure")),
        ("no first, verdict same", (None, None, "same")),
        ("no first, second present", (None, "same", "same")),
    ]
    GOOD = [("same", None, "same"), ("not_same", None, "not_same"), ("not_sure", "same", "same"),
            ("not_sure", "not_same", "not_same"), ("not_sure", "not_sure", "not_sure")]

    def test_a_inconsistent_entries_exit_2_when_scoring(self):
        for name, shape in self.BAD:
            p = self.score_cli(self.entry(*shape))
            self.assertEqual(p.returncode, 2, f"{name}\n{p.stdout}{p.stderr}")
            self.assertIn("CANNOT READ", p.stderr, name)
            self.assertNotIn("PASS", p.stdout, name)
            self.assertNotIn("Traceback", p.stderr, name)

    def test_b_inconsistent_entries_exit_2_with_candidates(self):
        for name, shape in self.BAD:
            p = self.candidates_cli(self.entry(*shape))
            self.assertEqual(p.returncode, 2, f"{name}\n{p.stdout}{p.stderr}")
            self.assertIn("CANNOT READ", p.stderr, name)
            self.assertNotIn("Traceback", p.stderr, name)

    def test_c_consistent_entries_are_read_by_both_commands(self):
        for shape in self.GOOD:
            self.assertIn(self.score_cli(self.entry(*shape)).returncode, (0, 1), shape)
            self.assertEqual(self.candidates_cli(self.entry(*shape)).returncode, 0, shape)

    def test_d_the_check_function_is_the_one_both_commands_use(self):
        self.assertTrue(hasattr(s, "check_receipt_entry") and hasattr(s, "load_checked_receipts"))
        with self.assertRaises(ValueError):
            s.check_receipt_entry(self.entry("not_sure", "not_same", "same"))
        s.check_receipt_entry(self.entry("not_sure", "not_same", "not_same"))


if __name__ == "__main__":
    unittest.main()
