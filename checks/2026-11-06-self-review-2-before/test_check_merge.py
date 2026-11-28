"""Tests for the merge check, tools/check_merge.py (cycle 1, cycle 2, review gaps, hardening).

What Jackson asked for: "Merge one duplicate" (plan line 165) and the goal "i dont want any redundant skills anymore
on this system as a goal" (plan line 17). The check passes a merged skill only if it is exactly the base original plus
the edits he approved. Decisions come from merge-check-decisions.md (D1-D6) and the spec merge-check-spec.md; where
they differ, the decisions win. Every test names the ask or decision it proves.

The file covers: command-line arguments and exit codes (D2, D34), pinned originals (D1), edits-file parsing (D3, D25,
D28, D31), R1 edit positions (D4, D5, D33), R2 rebuild byte for byte, R3 characters (D6, D27, D29, D30, D32), then
(from "Cycle 2" on) R4-R10 (D7-D17, D35-D48) and the review/hardening additions. The `--report` mode (D18-D24) is NOT
built yet and has no tests here: it is the next cycle. The suite is run in full against the code that exists. Tests added by the 2026-11-05 audit triage are in class
AuditHardening and in places marked "audit triage"; see prep/train-2/audit-triage-2026-11-05.md.

Every test runs the script as `python3 -I check_merge.py --merged ... --folder-name ... --edits ...`. If the script
is missing, every test fails (not exit 2 by accident). Run: cd tools && python3 -m unittest test_check_merge -v
Marked (mine): choices not in the spec or the decisions; they are listed in each docstring that has one."""
import contextlib
import copy
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

TOOLS = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(TOOLS, "check_merge.py")
BATTERY = os.path.dirname(TOOLS)
SPEC_DIR = os.path.join(BATTERY, "docs", "specs", "2026-11-03-skill-map-research")
ORIGINALS = os.path.join(SPEC_DIR, "prep", "train-2", "originals")
SDLC_ORIGINAL = os.path.join(ORIGINALS, "sdlc-assist-SKILL.md")
AGENT_ORIGINAL = os.path.join(ORIGINALS, "agent-protocols-SKILL.md")
INSTALLED_LIST = os.path.join(SPEC_DIR, "prep", "installed-skills-2026-11-04.txt")
VALID_EDITS = os.path.join(TOOLS, "fixtures", "merge", "valid-sdlc-assist-edits.json")
FOLDER = "merged-incremental-delivery"

PIN_AGENT = "78546428e57422cbb9f0b59f422dd5ab"  # spec: Pinned inputs
PIN_SDLC = "4bf69e4ab81601c958335bc1e938f657"
PIN_LIST = "8c8d918e642f88a92ba944c00b0a715b"

ASK_MERGE = 'Jackson: "Merge one duplicate"'
ASK_GOAL = 'Jackson: "i dont want any redundant skills anymore on this system as a goal"'

# The 13 non-ASCII characters the two originals already use (spec, Allowed characters; D6).
ALLOWED_13 = "─│—→✗✓┐└┘┌▲◄▼"


def read_text(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def lines_of(text):
    """The lines of a file that ends with a line feed, without the line feeds."""
    assert text.endswith("\n")
    return text[:-1].split("\n")


BASE_LINES = lines_of(read_text(SDLC_ORIGINAL))
AGENT_LINES = lines_of(read_text(AGENT_ORIGINAL))


def apply_edits(base_lines, edits):
    """Independent rebuild, written from the spec: `at` is the 1-based first base line replaced; an empty old inserts
    new before line `at`; an empty new removes old."""
    out, pos = [], 1
    for e in edits:
        out += base_lines[pos - 1:e["at"] - 1]
        out += e["new"]
        pos = e["at"] + len(e["old"])
    out += base_lines[pos - 1:]
    return "".join(line + "\n" for line in out)


def base_edit(at, count, new, reason="Change these lines for the test of the rebuild rule."):
    return {"at": at, "old": BASE_LINES[at - 1:at - 1 + count], "new": list(new), "reason": reason}


class MergeCheckCase(unittest.TestCase):
    def setUp(self):
        # Guard: a missing script is a failure of every test, not an accidental exit-2 pass.
        self.assertTrue(os.path.isfile(SCRIPT), "tools/check_merge.py does not exist: %s" % SCRIPT)
        self.tmp = tempfile.mkdtemp(prefix="merge-test-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.counter = 0

    # -- helpers --------------------------------------------------------------------------------------------
    def valid_edits(self):
        with open(VALID_EDITS, encoding="utf-8") as f:
            return json.load(f)

    def valid_merged(self, edits=None):
        edits = edits or self.valid_edits()
        return apply_edits(BASE_LINES, edits["edits"])

    def path(self, name):
        return os.path.join(self.tmp, name)

    def write(self, name, data):
        p = self.path(name)
        with open(p, "wb") as f:
            f.write(data if isinstance(data, bytes) else data.encode("utf-8"))
        return p

    def edits_bytes(self, edits):
        if isinstance(edits, (bytes, str)):
            return edits
        return json.dumps(edits, indent=2, ensure_ascii=False)

    def run_args(self, args, script=SCRIPT):
        proc = subprocess.run([sys.executable, "-I", script] + args, cwd=TOOLS, capture_output=True, timeout=120)
        out = proc.stdout.decode("utf-8", "replace") + proc.stderr.decode("utf-8", "replace")
        return proc.returncode, out

    def check(self, merged, edits, folder=FOLDER, script=SCRIPT):
        """Write the merged file and edits file to the temp folder, run the script, return (exit code, output)."""
        m = self.write("merged.md", merged)
        e = self.write("edits.json", self.edits_bytes(edits))
        return self.run_args(["--merged", m, "--folder-name", folder, "--edits", e], script)

    def check_valid_merge_with(self, edits):
        """Edits changed; merged file rebuilt by the independent helper from those same edits."""
        return self.check(apply_edits(BASE_LINES, edits["edits"]), edits)

    # -- assertions -----------------------------------------------------------------------------------------
    def assertRuleLine(self, out, word, rule):
        self.assertRegex(out, r"(?m)^%s %s\b" % (word, rule), "no '%s %s' line in output:\n%s" % (word, rule, out))

    def assertNoRuleLine(self, out, word, rule):
        self.assertNotRegex(out, r"(?m)^%s %s\b" % (word, rule), "unexpected '%s %s' line in output:\n%s" % (word, rule, out))

    def assertBadInput(self, result, rule=None, mention=None):
        """Exit 2 with an ERROR line (D2, D26). The ERROR must be a deliberate bad-input message: the script's catch-all
        'unexpected failure' and a Python traceback also print ERROR and exit 2, so they are refused here (D31: no Python
        error text; mine: applied to every bad-input test). `mention` is a word the message must hold, so the test is
        proven by the right cause and not by any exit 2 (mine)."""
        code, out = result
        self.assertEqual(code, 2, "expected exit 2, got %s. Output:\n%s" % (code, out))
        self.assertIn("ERROR", out)
        self.assertNotIn("unexpected failure", out)
        self.assertNotIn("Traceback", out)
        if rule:
            self.assertIn("ERROR %s" % rule, out)
        if mention:
            self.assertIn(mention, out)

    def assertRuleFails(self, result, rule):
        code, out = result
        self.assertEqual(code, 1, "expected exit 1, got %s. Output:\n%s" % (code, out))
        self.assertRuleLine(out, "FAIL", rule)

    def assertRulePasses(self, result, rule):
        code, out = result
        self.assertIn(code, (0, 1), "expected exit 0 or 1, got %s. Output:\n%s" % (code, out))
        self.assertRuleLine(out, "PASS", rule)


# ======================================================================================================
# Command-line arguments and exit codes (D2)
# ======================================================================================================
class ArgumentsAndExitCodes(MergeCheckCase):
    def test_the_valid_merge_passes_every_rule_and_exits_0(self):
        """Proves "Merge one duplicate" end to end (D2): the sdlc-assist base, a rename, the dead pointer removed,
        honest not_taken, named_skills per D17. Exit 0, PASS on R1-R10, no FAIL line, no ERROR (audit triage R1-9: the
        test used to accept exit 1 and look only at R1-R3)."""
        code, out = self.check(self.valid_merged(), self.valid_edits())
        self.assertEqual(code, 0, out)
        for rule in ALL_RULES:
            self.assertRuleLine(out, "PASS", rule)
            self.assertNoRuleLine(out, "FAIL", rule)
        self.assertNotIn("ERROR", out)

    def test_a_merged_file_that_differs_from_the_edits_exits_1_not_0(self):
        """Proves D2 (exit 1 = any rule FAIL) and the goal 'i dont want any redundant skills anymore': a merged file
        that is not the approved result is never a pass."""
        merged = self.valid_merged().replace("Build in thin vertical slices", "Build in tiny vertical slices")
        code, out = self.check(merged, self.valid_edits())
        self.assertEqual(code, 1, out)
        self.assertRuleLine(out, "FAIL", "R2")

    def test_each_rule_is_printed_as_pass_or_fail_with_its_number(self):
        """Proves the spec line 'each rule is printed as PASS R<n> or FAIL R<n>' (D2)."""
        merged = self.valid_merged() + "\n"
        code, out = self.check(merged, self.valid_edits())
        self.assertRuleLine(out, "FAIL", "R2")
        self.assertRuleLine(out, "PASS", "R1")
        self.assertRuleLine(out, "PASS", "R3")

    def test_missing_merged_argument_is_bad_input_exit_2(self):
        """Proves D2 (exit 2 = bad input, printed as ERROR) for a missing --merged."""
        e = self.write("edits.json", self.edits_bytes(self.valid_edits()))
        self.assertBadInput(self.run_args(["--folder-name", FOLDER, "--edits", e]))

    def test_missing_folder_name_argument_is_bad_input_exit_2(self):
        """Proves D2 for a missing --folder-name."""
        m = self.write("merged.md", self.valid_merged())
        e = self.write("edits.json", self.edits_bytes(self.valid_edits()))
        self.assertBadInput(self.run_args(["--merged", m, "--edits", e]))

    def test_missing_edits_argument_is_bad_input_exit_2(self):
        """Proves D2 for a missing --edits."""
        m = self.write("merged.md", self.valid_merged())
        self.assertBadInput(self.run_args(["--merged", m, "--folder-name", FOLDER]))

    def test_no_arguments_at_all_is_bad_input_exit_2(self):
        """Proves D2: running with nothing is bad input, never a pass."""
        self.assertBadInput(self.run_args([]))

    def test_an_unknown_argument_is_bad_input_exit_2(self):
        """Proves D2 (fail closed) and D1: an unknown argument is bad input (mine: also stops anyone passing a
        different base original on the command line)."""
        m = self.write("merged.md", self.valid_merged())
        e = self.write("edits.json", self.edits_bytes(self.valid_edits()))
        self.assertBadInput(self.run_args(["--merged", m, "--folder-name", FOLDER, "--edits", e, "--base", SDLC_ORIGINAL]))

    def test_a_stray_positional_argument_is_bad_input_exit_2(self):
        """Proves D2 (fail closed): a loose extra word is bad input, not ignored."""
        m = self.write("merged.md", self.valid_merged())
        e = self.write("edits.json", self.edits_bytes(self.valid_edits()))
        self.assertBadInput(self.run_args(["--merged", m, "--folder-name", FOLDER, "--edits", e, "extra"]))

    def test_a_repeated_argument_is_bad_input_exit_2(self):
        """Proves D34: giving --merged, --folder-name or --edits twice is exit 2, even with the same value."""
        m = self.write("merged.md", self.valid_merged())
        e = self.write("edits.json", self.edits_bytes(self.valid_edits()))
        full = ["--merged", m, "--folder-name", FOLDER, "--edits", e]
        for name, value in (("--merged", m), ("--folder-name", FOLDER), ("--edits", e)):
            with self.subTest(arg=name):
                self.assertBadInput(self.run_args(full + [name, value]))

    def test_a_merged_file_that_does_not_exist_is_bad_input_exit_2(self):
        """Proves D2 (fail closed): an unreadable merged path is bad input, not a pass."""
        e = self.write("edits.json", self.edits_bytes(self.valid_edits()))
        self.assertBadInput(self.run_args(["--merged", self.path("nope.md"), "--folder-name", FOLDER, "--edits", e]))

    def test_an_edits_file_that_does_not_exist_is_bad_input_exit_2(self):
        """Proves D2 (fail closed): an unreadable edits path is bad input, not a pass."""
        m = self.write("merged.md", self.valid_merged())
        self.assertBadInput(self.run_args(["--merged", m, "--folder-name", FOLDER, "--edits", self.path("nope.json")]))

    def test_the_merged_path_being_a_folder_is_bad_input_exit_2(self):
        """Proves D2 (fail closed): a folder where the merged file should be is bad input."""
        e = self.write("edits.json", self.edits_bytes(self.valid_edits()))
        self.assertBadInput(self.run_args(["--merged", self.tmp, "--folder-name", FOLDER, "--edits", e]))

    def test_exit_2_output_never_contains_a_pass_for_every_rule(self):
        """Proves D2 'Exit 2 ... never a pass': bad edits input prints no 'PASS R' line at all (mine: reading of
        'never a pass')."""
        edits = self.valid_edits()
        edits["surprise"] = 1
        code, out = self.check(self.valid_merged(), edits)
        self.assertBadInput((code, out))
        self.assertNotRegex(out, r"(?m)^PASS R")


# ======================================================================================================
# Pinned originals (D1)
# ======================================================================================================
class PinnedOriginals(MergeCheckCase):
    def test_the_frozen_originals_and_installed_list_are_the_exact_files_the_spec_pins(self):
        """Proves D1 / spec 'Pinned inputs': the real frozen files used by these tests have the pinned md5s, so the
        tests run on the originals the spec names."""
        import hashlib
        for path, md5 in ((AGENT_ORIGINAL, PIN_AGENT), (SDLC_ORIGINAL, PIN_SDLC), (INSTALLED_LIST, PIN_LIST)):
            with open(path, "rb") as f:
                self.assertEqual(hashlib.md5(f.read()).hexdigest(), md5, path)

    def test_the_script_has_the_pinned_md5s_written_inside_it(self):
        """Proves spec 'md5s written inside the script' and checklist 4: the pins live in the script, not in an
        argument."""
        src = read_text(SCRIPT)
        for md5 in (PIN_AGENT, PIN_SDLC, PIN_LIST):
            self.assertIn(md5, src)

    def test_the_script_has_no_option_to_name_a_different_original(self):
        """Proves D1 (originals pinned; caller cannot supply them): --base-file style options are bad input."""
        m = self.write("merged.md", self.valid_merged())
        e = self.write("edits.json", self.edits_bytes(self.valid_edits()))
        for opt in ("--base-file", "--original", "--originals", "--other", "--pin"):
            with self.subTest(opt=opt):
                # The message must name the refused option, so exit 2 is proven to come from that option (audit triage R1-11).
                self.assertBadInput(self.run_args(["--merged", m, "--folder-name", FOLDER, "--edits", e, opt, SDLC_ORIGINAL]),
                                    mention=opt)

    def _tampered_run(self, which):
        """Copy the script to a temp folder, point its originals folder at a temp copy of the originals, optionally
        with one changed byte. `which` is an original's file name, "installed-list" (a copy of the installed-skills list
        is changed), or None. Fails (never skips) when the design does not allow pointing the pins at copies."""
        src = read_text(SCRIPT)
        if ORIGINALS not in src:
            self.fail("design does not allow pointing the pin at a copy: originals folder path not in the script")
        if INSTALLED_LIST not in src:
            self.fail("design does not allow pointing the pin at a copy: installed-skills list path not in the script")
        copy_dir = self.path("originals")
        shutil.copytree(ORIGINALS, copy_dir)
        list_copy = self.path("installed-skills-copy.txt")
        shutil.copyfile(INSTALLED_LIST, list_copy)
        if which == "installed-list":
            data = read_text(list_copy)
            self.assertIn("10x-team", data)
            with open(list_copy, "w", encoding="utf-8", newline="") as f:
                f.write(data.replace("10x-team", "10x-teaM", 1))
        elif which:
            p = os.path.join(copy_dir, which)
            data = read_text(p)
            with open(p, "w", encoding="utf-8", newline="") as f:
                f.write(data.replace("Incremental Implementation", "Incremental Implementatiom", 1))
        s = self.path("check_merge_copy.py")
        with open(s, "w", encoding="utf-8") as f:
            f.write(src.replace(ORIGINALS, copy_dir).replace(INSTALLED_LIST, list_copy))
        return self.check(self.valid_merged(), self.valid_edits(), script=s)

    def test_an_unchanged_copy_of_the_originals_still_works_control_for_the_tamper_tests(self):
        """Control for D1: pointing the script at an identical copy of the originals gives the normal exit 0, so the
        tamper tests below fail only because of the changed byte."""
        code, out = self._tampered_run(None)
        self.assertIn(code, (0, 1), out)
        self.assertNotIn("ERROR", out)
        self.assertRuleLine(out, "PASS", "R2")

    def test_an_altered_sdlc_assist_original_is_bad_input_exit_2(self):
        """Proves D1 / spec 'any other content at these paths is exit 2': one changed byte in the sdlc-assist
        original is exit 2, not a pass."""
        self.assertBadInput(self._tampered_run("sdlc-assist-SKILL.md"))

    def test_an_altered_agent_protocols_original_is_bad_input_exit_2(self):
        """Proves D1 for the other original: one changed byte in the agent-protocols original is exit 2."""
        self.assertBadInput(self._tampered_run("agent-protocols-SKILL.md"))

    def test_an_altered_installed_skills_list_is_bad_input_exit_2(self):
        """Proves D1 / spec 'Pinned inputs': the installed-skills list is pinned by md5 too; one changed byte in a
        copy of it is exit 2, not a pass. (The control test above shows an unchanged copy works.)"""
        self.assertBadInput(self._tampered_run("installed-list"))


# ======================================================================================================
# Edits-file parsing (D3, every case)
# ======================================================================================================
class EditsFileParsing(MergeCheckCase):
    def bad(self, edits, **kw):
        """Run with a bad edits file and the (valid) merged file; must be exit 2."""
        return self.check(self.valid_merged(), edits, **kw)

    # --- file level -------------------------------------------------------------------------------------
    def test_an_empty_edits_file_is_exit_2(self):
        """Proves D3 'empty file'."""
        self.assertBadInput(self.bad(b""))

    def test_an_edits_file_with_only_whitespace_is_exit_2(self):
        """Proves D3 'empty file' (mine: whitespace-only counts as empty / not an object)."""
        self.assertBadInput(self.bad(b"  \n"))

    def test_an_edits_file_with_a_byte_order_mark_is_exit_2(self):
        """Proves D3 'BOM'."""
        self.assertBadInput(self.bad(b"\xef\xbb\xbf" + json.dumps(self.valid_edits()).encode("utf-8")))

    def test_a_non_utf8_edits_file_is_exit_2(self):
        """Proves D3 'non-UTF-8' and spec 'a non-UTF-8 file is exit 2'."""
        good = json.dumps(self.valid_edits())
        for raw in (good.encode("utf-8").replace(b"Rename", b"R\xffname"), good.encode("utf-8") + b"\xc3\x28",
                    good.encode("utf-16")):
            with self.subTest(raw=raw[:12]):
                self.assertBadInput(self.bad(raw))

    def test_an_edits_file_that_is_not_json_is_exit_2(self):
        """Proves D3 (fail closed): text that is not JSON is bad input."""
        self.assertBadInput(self.bad("this is not json"))

    def test_an_edits_file_with_text_after_the_json_is_exit_2(self):
        """Proves D3 (fail closed) (mine: trailing junk after the object is not valid JSON)."""
        self.assertBadInput(self.bad(json.dumps(self.valid_edits()) + " {}"))

    def test_a_top_level_that_is_not_an_object_is_exit_2(self):
        """Proves D3 'top level not an object'."""
        for text in ("[]", '"edits"', "7", "null", "true", "[%s]" % json.dumps(self.valid_edits())):
            with self.subTest(text=text[:20]):
                self.assertBadInput(self.bad(text))

    # --- keys -------------------------------------------------------------------------------------------
    def test_an_unknown_top_level_key_is_exit_2(self):
        """Proves D3 'unknown key at any level' (top level) and spec 'Keys, exactly'."""
        e = self.valid_edits()
        e["extra"] = []
        self.assertBadInput(self.bad(e))

    def test_a_missing_top_level_key_is_exit_2(self):
        """Proves D3 'missing key at any level' (top level), each of the five keys."""
        for key in ("base", "edits", "not_taken", "named_skills", "open"):
            with self.subTest(key=key):
                e = self.valid_edits()
                del e[key]
                self.assertBadInput(self.bad(e))

    def test_an_unknown_key_inside_an_edit_is_exit_2(self):
        """Proves D3 'unknown key at any level' (inside an edit)."""
        e = self.valid_edits()
        e["edits"][0]["note"] = "x"
        self.assertBadInput(self.bad(e))

    def test_a_missing_key_inside_an_edit_is_exit_2(self):
        """Proves D3 'missing key at any level' (inside an edit), each of at/old/new/reason."""
        for key in ("at", "old", "new", "reason"):
            with self.subTest(key=key):
                e = self.valid_edits()
                del e["edits"][0][key]
                self.assertBadInput(self.bad(e))

    def test_an_unknown_key_inside_a_not_taken_entry_is_exit_2(self):
        """Proves D3 'unknown key at any level' (inside not_taken)."""
        e = self.valid_edits()
        e["not_taken"][0]["why"] = "x"
        self.assertBadInput(self.bad(e))

    def test_a_missing_key_inside_a_not_taken_entry_is_exit_2(self):
        """Proves D3 'missing key at any level' (inside not_taken), text and reason."""
        for key in ("text", "reason"):
            with self.subTest(key=key):
                e = self.valid_edits()
                del e["not_taken"][0][key]
                self.assertBadInput(self.bad(e))

    def test_a_repeated_top_level_key_is_exit_2(self):
        """Proves D3 'repeated key at any level' (top level) and spec 'a repeated key at any level'."""
        text = json.dumps(self.valid_edits())
        self.assertBadInput(self.bad('{"open": ["x"], ' + text[1:]))

    def test_a_repeated_key_inside_an_edit_is_exit_2(self):
        """Proves D3 'repeated key at any level' (inside an edit)."""
        text = json.dumps(self.valid_edits())
        text = text.replace('"at": 2,', '"at": 2, "at": 2,', 1)
        self.assertIn('"at": 2, "at": 2', text)
        self.assertBadInput(self.bad(text))

    def test_a_repeated_key_inside_a_not_taken_entry_is_exit_2(self):
        """Proves D3 'repeated key at any level' (inside not_taken)."""
        text = json.dumps(self.valid_edits())
        text = text.replace('"not_taken": [{"text"', '"not_taken": [{"reason": "Duplicate reason here for the test.", "text"', 1)
        self.assertIn("Duplicate reason here", text)
        self.assertBadInput(self.bad(text))

    def test_a_repeated_key_written_with_a_unicode_escape_is_exit_2(self):
        """Proves D3 'repeated key at any level (also via \\u escapes)': "b\\u0061se" repeats "base"."""
        text = json.dumps(self.valid_edits())
        self.assertBadInput(self.bad('{"b\\u0061se": "agent-protocols", ' + text[1:]))

    def test_a_repeated_key_inside_an_edit_written_with_a_unicode_escape_is_exit_2(self):
        """Proves D3 (also via \\u escapes) inside an edit: "\\u0061t" repeats "at"."""
        text = json.dumps(self.valid_edits()).replace('"at": 2,', '"at": 2, "\\u0061t": 3,', 1)
        self.assertBadInput(self.bad(text))

    # --- types ------------------------------------------------------------------------------------------
    def test_base_that_is_not_a_known_name_is_exit_2(self):
        """Proves D3 'unknown base'."""
        for value in ("", "SDLC-ASSIST", "sdlc-assist ", "incremental-implementation", "other", "agent_protocols"):
            with self.subTest(value=value):
                e = self.valid_edits()
                e["base"] = value
                self.assertBadInput(self.bad(e))

    def test_base_of_the_wrong_type_is_exit_2(self):
        """Proves D3 'wrong type' for base."""
        for value in (None, 1, True, ["sdlc-assist"], {"a": 1}):
            with self.subTest(value=value):
                e = self.valid_edits()
                e["base"] = value
                self.assertBadInput(self.bad(e))

    def test_edits_of_the_wrong_type_is_exit_2(self):
        """Proves D3 'wrong type' for edits (must be a list of objects)."""
        for value in (None, "x", 1, {}, [1], ["x"], [[]], [None]):
            with self.subTest(value=value):
                e = self.valid_edits()
                e["edits"] = value
                self.assertBadInput(self.bad(e))

    def test_at_that_is_a_string_is_exit_2(self):
        """Proves D3 'string where an integer belongs'."""
        e = self.valid_edits()
        e["edits"][0]["at"] = "2"
        self.assertBadInput(self.bad(e))

    def test_at_that_is_a_boolean_is_exit_2(self):
        """Proves D3 'boolean where an integer belongs' (true would be read as 1 by a careless check)."""
        # An insert at line 1 with an empty old is a valid edit when at is the integer 1, so with `true` only the type
        # rule can give exit 2. `false` equals 0, which R1 would also reject, so for it the test asserts that the
        # message is not an R1 error (the type rule runs before R1); both values are checked the same way.
        for value in (True, False):
            with self.subTest(value=value):
                e = self.valid_edits()
                e["edits"] = [{"at": 1, "old": [], "new": ["A first line."], "reason": "Add one line before the first base line."}]
                merged = apply_edits(BASE_LINES, e["edits"])
                e["edits"][0]["at"] = value
                res = self.check(merged, e)
                self.assertBadInput(res)
                self.assertNotIn("ERROR R1", res[1])

    def test_at_that_is_a_float_is_exit_2(self):
        """Proves D3 'float where an integer belongs', including a float with a whole value (2.0)."""
        text = json.dumps(self.valid_edits())
        for literal in ("2.0", "2.5", "2e0", "1e1"):
            with self.subTest(literal=literal):
                self.assertBadInput(self.bad(text.replace('"at": 2,', '"at": %s,' % literal, 1)))

    def test_at_that_is_nan_or_infinity_is_exit_2(self):
        """Proves D3 'NaN' (and, mine: Infinity and -Infinity the same way)."""
        text = json.dumps(self.valid_edits())
        for literal in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(literal=literal):
                self.assertBadInput(self.bad(text.replace('"at": 2,', '"at": %s,' % literal, 1)))

    def test_at_that_is_null_or_a_list_is_exit_2(self):
        """Proves D3 'wrong type' for at."""
        for value in (None, [2], {"n": 2}):
            with self.subTest(value=value):
                e = self.valid_edits()
                e["edits"][0]["at"] = value
                self.assertBadInput(self.bad(e))

    def test_old_and_new_that_are_not_lists_of_strings_are_exit_2(self):
        """Proves D3 'wrong type' for old and new."""
        for key in ("old", "new"):
            for value in (None, "a line", 1, {}, [1], [None], [["x"]], [True]):
                with self.subTest(key=key, value=value):
                    e = self.valid_edits()
                    e["edits"][0][key] = value
                    self.assertBadInput(self.bad(e))

    def test_reason_that_is_not_a_string_is_exit_2(self):
        """Proves D3 'wrong type' for reason."""
        for value in (None, 5, ["a reason"], True):
            with self.subTest(value=value):
                e = self.valid_edits()
                e["edits"][0]["reason"] = value
                self.assertBadInput(self.bad(e))

    def test_not_taken_named_skills_and_open_of_the_wrong_type_are_exit_2(self):
        """Proves D3 'wrong type' for not_taken, named_skills and open (lists; entries objects or strings)."""
        for key, values in (("not_taken", (None, "x", 1, {}, ["x"], [1])),
                            ("named_skills", (None, "x", 1, {}, [1], [None], [["x"]])),
                            ("open", (None, "x", 1, {}, [1], [None]))):
            for value in values:
                with self.subTest(key=key, value=value):
                    e = self.valid_edits()
                    e[key] = value
                    self.assertBadInput(self.bad(e))

    def test_not_taken_text_or_reason_that_is_not_a_string_is_exit_2(self):
        """Proves D3 'wrong type' inside a not_taken entry."""
        for key in ("text", "reason"):
            for value in (None, 1, ["x"], False):
                with self.subTest(key=key, value=value):
                    e = self.valid_edits()
                    e["not_taken"][0][key] = value
                    self.assertBadInput(self.bad(e))

    def test_an_edit_with_both_old_and_new_empty_is_exit_2(self):
        """Proves D28: an edit that removes nothing and adds nothing is exit 2 (no-op edit)."""
        e = self.valid_edits()
        e["edits"] = [{"at": 60, "old": [], "new": [], "reason": "This edit changes nothing at all."}]
        self.assertBadInput(self.check(read_text(SDLC_ORIGINAL), e))

    def test_a_base_that_is_a_list_or_dict_is_exit_2_naming_base_without_python_error_text(self):
        """Proves D31: a list or dict `base` is exit 2, the message names `base`, and shows no Python error text."""
        for value in (["sdlc-assist"], {"a": 1}, []):
            with self.subTest(value=value):
                e = self.valid_edits()
                e["base"] = value
                res = self.bad(e)
                self.assertBadInput(res)
                self.assertIn("base", res[1])
                self.assertNotIn("TypeError", res[1])
                self.assertNotIn("unexpected failure", res[1])
                # D31: the message says `base` has the WRONG TYPE (audit triage R1-30, D31 part). "base must be one of [...]"
                # is the message for an unknown name, and says nothing about the type. (The word "type" is mine.)
                self.assertRegex(res[1], r"(?i)\btype\b")

    # --- line breaks inside strings ---------------------------------------------------------------------
    def test_a_line_feed_or_carriage_return_inside_any_string_is_exit_2(self):
        """Proves D3 'a line break (LF or CR) inside any string' and spec 'Every string is one line': checked in
        old, new, reason, not_taken text, not_taken reason, named_skills and open."""
        spots = {
            "edit reason": lambda e, v: e["edits"][0].__setitem__("reason", "Rename so the merged skill" + v + "has a fresh name."),
            "edit old": lambda e, v: e["edits"][0].__setitem__("old", ["name: incremental" + v + "implementation"]),
            "edit new": lambda e, v: e["edits"][0].__setitem__("new", ["name: merged" + v + "delivery"]),
            "not_taken text": lambda e, v: e["not_taken"][1].__setitem__("text", e["not_taken"][1]["text"] + v + "more"),
            "not_taken reason": lambda e, v: e["not_taken"][0].__setitem__("reason", "Keep the sdlc-assist wording" + v + "for this line."),
            "named_skills entry": lambda e, v: e["named_skills"].__setitem__(0, "git-workflow" + v + "and-versioning"),
            "open entry": lambda e, v: e.__setitem__("open", ["Which name" + v + "does he want?"]),
        }
        for spot, mutate in spots.items():
            for label, v in (("LF", "\n"), ("CR", "\r"), ("CRLF", "\r\n")):
                with self.subTest(spot=spot, kind=label):
                    e = self.valid_edits()
                    mutate(e, v)
                    # "line break" is D3's own phrase. Without it, an `old` or `not_taken text` change would give exit 2
                    # for another reason (R1 or the not_taken rule) even with the line-break rule deleted (audit triage R1-42).
                    self.assertBadInput(self.bad(e), mention="line break")

    # --- not_taken content ------------------------------------------------------------------------------
    def test_not_taken_text_that_is_in_neither_original_is_exit_2(self):
        """Proves D3 'a not_taken text that is not a line found only in the other original' and spec 'fake
        not_taken text'."""
        e = self.valid_edits()
        e["not_taken"][1]["text"] = "This line is in neither original skill file."
        self.assertBadInput(self.bad(e), mention="not_taken")

    def test_not_taken_text_that_is_a_line_of_the_base_is_exit_2(self):
        """Proves D3 (same rule): a line from the base is not 'found only in the other original'."""
        # Line 12 is removed by an edit first, so the text is not a line of the result and the not-also-in-the-result
        # rule cannot be what gives exit 2.
        e = self.valid_edits()
        e["edits"].insert(1, base_edit(12, 1, []))
        e["not_taken"][1]["text"] = "## When to Use"
        self.assertEqual(BASE_LINES[11], "## When to Use")
        merged = apply_edits(BASE_LINES, e["edits"])
        self.assertNotIn("## When to Use", lines_of(merged))
        self.assertBadInput(self.check(merged, e), mention="not_taken")

    def test_not_taken_text_that_is_in_both_originals_is_exit_2(self):
        """Proves D3 (same rule): a line found in both originals is not 'only in the other original'."""
        # Line 14 is removed by an edit first, so only the not_taken rule can give exit 2.
        e = self.valid_edits()
        e["edits"].insert(1, base_edit(14, 1, []))
        e["not_taken"][1]["text"] = "- Implementing any multi-file change"
        self.assertEqual(BASE_LINES[13], "- Implementing any multi-file change")
        self.assertIn("- Implementing any multi-file change", AGENT_LINES)
        merged = apply_edits(BASE_LINES, e["edits"])
        self.assertNotIn("- Implementing any multi-file change", lines_of(merged))
        self.assertBadInput(self.check(merged, e), mention="not_taken")

    def test_not_taken_text_that_is_only_a_part_of_a_line_is_exit_2(self):
        """Proves D3 / spec 'each text must be a line' (mine: a piece of an agent-protocols-only line is not a
        whole line)."""
        e = self.valid_edits()
        e["not_taken"][3]["text"] = "After each increment, verify"
        self.assertBadInput(self.bad(e), mention="not_taken")

    def test_not_taken_text_with_changed_spacing_is_exit_2(self):
        """Proves D3 whole-line match (mine: extra trailing space makes it a different line)."""
        e = self.valid_edits()
        e["not_taken"][3]["text"] = e["not_taken"][3]["text"] + " "
        self.assertBadInput(self.bad(e), mention="not_taken")

    def test_not_taken_text_that_is_an_empty_line_is_exit_2(self):
        """Proves D3 (mine: an empty string is in both originals, so it is not found only in the other)."""
        e = self.valid_edits()
        e["not_taken"][1]["text"] = ""
        self.assertBadInput(self.bad(e), mention="not_taken")

    def test_not_taken_text_from_the_base_itself_is_exit_2_when_base_is_agent_protocols(self):
        """Proves D3 with the other base: for base agent-protocols, a line only in sdlc-assist is allowed and a line
        only in agent-protocols is not."""
        e = {"base": "agent-protocols", "edits": [], "named_skills": [], "open": [],
             "not_taken": [{"text": AGENT_LINES[2], "reason": "This line belongs to the base so it is not left out."}]}
        self.assertEqual(AGENT_LINES[2].split(":")[0], "description")
        self.assertBadInput(self.check(read_text(AGENT_ORIGINAL), e), mention="not_taken")

    def test_not_taken_text_that_is_also_a_whole_line_of_the_result_is_exit_2(self):
        """Proves D3 'a not_taken text that is also a whole line of the result': the line is kept by an insert and
        also listed as not taken."""
        e = self.valid_edits()
        line = "After each increment, verify:"
        e["edits"].insert(1, {"at": 201, "old": [], "new": [line], "reason": "Keep the agent-protocols line in the merged skill."})
        e["edits"].sort(key=lambda x: x["at"])
        self.assertIn(line, [n["text"] for n in e["not_taken"]])
        self.assertBadInput(self.check(apply_edits(BASE_LINES, e["edits"]), e), mention="not_taken")

    def test_two_identical_not_taken_texts_are_exit_2(self):
        """Proves D3 'two identical not_taken texts'."""
        e = self.valid_edits()
        e["not_taken"].append(copy.deepcopy(e["not_taken"][0]))
        self.assertBadInput(self.bad(e), mention="not_taken")

    def test_two_identical_named_skills_entries_are_exit_2(self):
        """Proves D3 'two identical named_skills entries'."""
        e = self.valid_edits()
        e["named_skills"].append(e["named_skills"][0])
        self.assertBadInput(self.bad(e), mention="named_skills")

    def test_a_not_taken_line_from_the_other_original_is_accepted_not_exit_2(self):
        """Control for D3: an honest not_taken entry (a line only in agent-protocols) does not cause exit 2."""
        code, out = self.check(self.valid_merged(), self.valid_edits())
        self.assertNotEqual(code, 2, out)


# ======================================================================================================
# R1 edit positions (D4, D5)
# ======================================================================================================
class R1Positions(MergeCheckCase):
    def with_edits(self, *edits):
        e = self.valid_edits()
        e["edits"] = list(edits)
        return e

    def r1_breach(self, *edits):
        """A breach is exit 2 with 'ERROR R1' (D2). The merged file is the independent rebuild when the edits can be
        applied, else the unchanged base."""
        e = self.with_edits(*edits)
        try:
            merged = apply_edits(BASE_LINES, e["edits"])
        except Exception:
            merged = read_text(SDLC_ORIGINAL)
        return self.check(merged, e)

    def test_the_base_has_the_line_count_the_position_tests_assume(self):
        """Fixture sanity for D4: the frozen sdlc-assist base has 249 lines (spec: 249 lines)."""
        self.assertEqual(len(BASE_LINES), 249)

    def test_at_0_is_an_r1_breach_exit_2(self):
        """Proves D4 'at is 1-based': 0 is out of range."""
        self.assertBadInput(self.r1_breach({"at": 0, "old": [], "new": ["x"], "reason": "Insert before the first line of the file."}), "R1")

    def test_a_negative_at_is_an_r1_breach_exit_2(self):
        """Proves D4: negative positions are out of range."""
        self.assertBadInput(self.r1_breach({"at": -1, "old": [], "new": ["x"], "reason": "Insert before the first line of the file."}), "R1")

    def test_at_more_than_base_length_plus_one_is_an_r1_breach_exit_2(self):
        """Proves D4 'allowed 1 to base length + 1': 251 is out of range for a 249-line base."""
        self.assertBadInput(self.r1_breach({"at": 251, "old": [], "new": ["x"], "reason": "Insert far past the end of the file."}), "R1")

    def test_at_250_is_allowed_and_inserts_after_the_last_line(self):
        """Proves D4: base length + 1 (250) is allowed and appends at the end."""
        e = self.with_edits({"at": 250, "old": [], "new": ["A last line."], "reason": "Add one line after the final base line."})
        merged = apply_edits(BASE_LINES, e["edits"])
        self.assertEqual(merged, read_text(SDLC_ORIGINAL) + "A last line.\n")
        self.assertRulePasses(self.check(merged, e), "R1")
        self.assertNotIn("ERROR", self.check(merged, e)[1])

    def test_at_1_is_allowed_and_inserts_before_the_first_line(self):
        """Proves D4: 1 is the first allowed position; an empty old inserts before line 1."""
        e = self.with_edits({"at": 1, "old": [], "new": ["A first line."], "reason": "Add one line before the first base line."})
        res = self.check(apply_edits(BASE_LINES, e["edits"]), e)
        self.assertRulePasses(res, "R1")
        self.assertNotIn("ERROR", res[1])

    def test_old_that_does_not_equal_the_base_lines_from_at_is_an_r1_breach_exit_2(self):
        """Proves spec R1 'each old equals the base lines from its at' (spec: any breach is exit 2)."""
        e = self.with_edits({"at": 2, "old": ["name: something-else"], "new": ["name: x-y"], "reason": "Rename to a name the test made up."})
        self.assertBadInput(self.check(read_text(SDLC_ORIGINAL), e), "R1")

    def test_old_that_is_off_by_one_line_is_an_r1_breach_exit_2(self):
        """Proves spec R1: old copied from the line above (at is one too high) is a breach."""
        e = self.with_edits({"at": 3, "old": [BASE_LINES[1]], "new": ["name: x-y"], "reason": "Rename to a name the test made up."})
        self.assertBadInput(self.check(read_text(SDLC_ORIGINAL), e), "R1")

    def test_old_that_runs_past_the_end_of_the_base_is_an_r1_breach_exit_2(self):
        """Proves spec R1: old lines beyond line 249 do not exist in the base."""
        e = self.with_edits({"at": 249, "old": [BASE_LINES[248], "one line too many"], "new": [], "reason": "Remove lines that run past the end."})
        self.assertBadInput(self.check(read_text(SDLC_ORIGINAL), e), "R1")

    def test_old_with_a_changed_space_is_an_r1_breach_exit_2(self):
        """Proves spec R1 exact-line equality (mine: one space added inside the line)."""
        e = self.with_edits({"at": 12, "old": ["## When  to Use"], "new": ["## When to Use"], "reason": "Fix the spacing in this heading line."})
        self.assertBadInput(self.check(read_text(SDLC_ORIGINAL), e), "R1")

    def test_edits_out_of_order_are_an_r1_breach_exit_2(self):
        """Proves D5 'each at must be greater than the previous edit's at' and spec 'increasing order'."""
        e = self.with_edits(base_edit(100, 1, ["Changed line one."]), base_edit(50, 1, ["Changed line two."]))
        self.assertBadInput(self.r1_breach(*e["edits"]), "R1")

    def test_two_edits_with_the_same_at_are_an_r1_breach_exit_2(self):
        """Proves D5 'two edits with the same at are exit 2'."""
        e = self.with_edits(base_edit(50, 1, ["Changed line one."]), base_edit(50, 1, ["Changed line two."]))
        self.assertBadInput(self.r1_breach(*e["edits"]), "R1")

    def test_two_inserts_at_the_same_position_are_an_r1_breach_exit_2(self):
        """Proves D5 (same at is exit 2 even when both only insert)."""
        a = {"at": 60, "old": [], "new": ["First added line."], "reason": "Add the first line at this place."}
        b = {"at": 60, "old": [], "new": ["Second added line."], "reason": "Add the second line at this place."}
        self.assertBadInput(self.r1_breach(a, b), "R1")

    def test_an_insert_and_a_replace_at_the_same_position_are_an_r1_breach_exit_2(self):
        """Proves D5 (same at is exit 2, an insert then a replace of the same line)."""
        a = {"at": 60, "old": [], "new": ["First added line."], "reason": "Add the first line at this place."}
        self.assertBadInput(self.r1_breach(a, base_edit(60, 1, ["Changed line."])), "R1")

    def test_an_edit_that_starts_inside_the_previous_edits_old_lines_is_an_r1_breach_exit_2(self):
        """Proves D5 'at at least the previous edit's at + length of its old': replace 10-12, then edit line 11."""
        self.assertBadInput(self.r1_breach(base_edit(10, 3, ["Replaced block."]), base_edit(11, 1, ["Overlap line."])), "R1")

    def test_replace_10_to_12_then_insert_at_12_is_an_r1_breach_exit_2(self):
        """Proves D5 example verbatim: 'replace 10-12, then insert at 12 is exit 2'."""
        ins = {"at": 12, "old": [], "new": ["Inserted line."], "reason": "Insert a line at the end of the replaced block."}
        self.assertBadInput(self.r1_breach(base_edit(10, 3, ["Replaced block."]), ins), "R1")

    def test_an_edit_at_the_line_after_the_previous_old_lines_is_allowed(self):
        """Proves D5 boundary: replace 10-12, then an edit at 13 (the line after the last removed line) is fine."""
        e = self.with_edits(base_edit(10, 3, ["Replaced block."]), base_edit(13, 1, ["Next changed line."]))
        res = self.check(apply_edits(BASE_LINES, e["edits"]), e)
        self.assertRulePasses(res, "R1")
        self.assertNotIn("ERROR", res[1])

    def test_an_insert_at_the_line_after_the_previous_old_lines_is_allowed(self):
        """Proves D5 boundary: replace 10-12, then insert at 13 is fine."""
        ins = {"at": 13, "old": [], "new": ["Inserted line."], "reason": "Insert a line right after the replaced block."}
        e = self.with_edits(base_edit(10, 3, ["Replaced block."]), ins)
        res = self.check(apply_edits(BASE_LINES, e["edits"]), e)
        self.assertRulePasses(res, "R1")
        self.assertNotIn("ERROR", res[1])

    def test_an_insert_then_an_edit_on_the_next_line_is_allowed(self):
        """Proves D5: an insert has an empty old (length 0), so the next edit may start at insert-at + 1."""
        ins = {"at": 60, "old": [], "new": ["Inserted line."], "reason": "Insert a line before base line sixty."}
        e = self.with_edits(ins, base_edit(61, 1, ["Changed line."]))
        res = self.check(apply_edits(BASE_LINES, e["edits"]), e)
        self.assertRulePasses(res, "R1")
        self.assertNotIn("ERROR", res[1])

    def test_an_edit_may_start_at_the_last_base_line_after_an_earlier_edit(self):
        """Proves D4/D5: the last line (249) is a valid position after earlier edits."""
        e = self.with_edits(base_edit(2, 1, ["name: merged-incremental-delivery"]), base_edit(249, 1, []))
        res = self.check(apply_edits(BASE_LINES, e["edits"]), e)
        self.assertRulePasses(res, "R1")
        self.assertNotIn("ERROR", res[1])

    def test_an_empty_list_of_edits_passes_r1(self):
        """Proves D4/D5 (nothing to breach): no edits is a valid R1 (the merged file is then the base)."""
        e = self.with_edits()
        res = self.check(read_text(SDLC_ORIGINAL), e)
        self.assertRulePasses(res, "R1")
        self.assertNotIn("ERROR", res[1])

    def test_an_r1_breach_prints_the_error_r1_line_and_no_pass_line(self):
        """Proves D2 'R1 breaches are exit 2 with a line ERROR R1: ...' and 'never a pass'."""
        e = self.with_edits(base_edit(100, 1, ["x"]), base_edit(50, 1, ["y"]))
        code, out = self.check(read_text(SDLC_ORIGINAL), e)
        self.assertEqual(code, 2, out)
        self.assertRegex(out, r"(?m)^ERROR R1: ")
        self.assertNotRegex(out, r"(?m)^PASS R")

    def test_an_r1_error_names_the_edit_number_and_its_at(self):
        """Proves D33: the R1 ERROR line names the failing edit's number and its `at` (edit 2, at 50)."""
        e = self.with_edits(base_edit(100, 1, ["x"]), base_edit(50, 1, ["y"]))
        code, out = self.check(read_text(SDLC_ORIGINAL), e)
        self.assertEqual(code, 2, out)
        line = [l for l in out.splitlines() if l.startswith("ERROR R1")]
        self.assertTrue(line, out)
        self.assertRegex(line[0], r"edit 2\b")
        self.assertRegex(line[0], r"\b50\b")

    def test_the_real_pair_of_edits_in_the_fixture_passes_r1(self):
        """Proves "Merge one duplicate" on real data: rename at 2 and removal of 246-249 are in order and match."""
        res = self.check(self.valid_merged(), self.valid_edits())
        self.assertRulePasses(res, "R1")


# ======================================================================================================
# R2 rebuild byte for byte
# ======================================================================================================
class R2Rebuild(MergeCheckCase):
    def test_a_merged_file_equal_to_the_rebuild_passes_r2(self):
        """Proves spec R2 'applying the edits to the frozen base gives the merged file byte for byte'."""
        self.assertRulePasses(self.check(self.valid_merged(), self.valid_edits()), "R2")

    def test_a_merged_file_with_no_final_line_feed_fails_r2(self):
        """Proves R2 byte for byte: the same text without the last newline is not the rebuild."""
        self.assertRuleFails(self.check(self.valid_merged().rstrip("\n"), self.valid_edits()), "R2")

    def test_a_merged_file_with_an_extra_blank_line_at_the_end_fails_r2(self):
        """Proves R2 byte for byte: one extra empty line at the end is not the rebuild."""
        self.assertRuleFails(self.check(self.valid_merged() + "\n", self.valid_edits()), "R2")

    def test_a_merged_file_with_an_extra_blank_line_in_the_middle_fails_r2(self):
        """Proves R2 byte for byte: one extra empty line between two sections is not the rebuild."""
        merged = self.valid_merged().replace("## When to Use\n", "\n## When to Use\n", 1)
        self.assertNotEqual(merged, self.valid_merged())
        self.assertRuleFails(self.check(merged, self.valid_edits()), "R2")

    def test_a_merged_file_with_a_blank_line_removed_fails_r2(self):
        """Proves R2 byte for byte: one missing empty line is not the rebuild."""
        merged = self.valid_merged().replace("# Incremental Implementation\n\n", "# Incremental Implementation\n", 1)
        self.assertNotEqual(merged, self.valid_merged())
        self.assertRuleFails(self.check(merged, self.valid_edits()), "R2")

    def test_a_merged_file_with_trailing_space_on_one_line_fails_r2(self):
        """Proves R2 byte for byte (mine: invisible trailing space on one line)."""
        merged = self.valid_merged().replace("## When to Use\n", "## When to Use \n", 1)
        self.assertRuleFails(self.check(merged, self.valid_edits()), "R2")

    def test_a_merged_file_with_one_changed_letter_fails_r2(self):
        """Proves R2: one changed letter anywhere is not the rebuild."""
        merged = self.valid_merged().replace("Build in thin vertical slices", "Build in thin vertical slicez", 1)
        self.assertRuleFails(self.check(merged, self.valid_edits()), "R2")

    def test_a_merged_file_that_is_the_unchanged_base_fails_r2_when_edits_change_it(self):
        """Proves R2: the approved edits (rename, removal) were not applied."""
        self.assertRuleFails(self.check(read_text(SDLC_ORIGINAL), self.valid_edits()), "R2")

    def test_a_merged_file_that_is_the_other_original_fails_r2(self):
        """Proves R2 and the goal (no half-merged copy): the agent-protocols original is not the sdlc-assist rebuild."""
        self.assertRuleFails(self.check(read_text(AGENT_ORIGINAL), self.valid_edits()), "R2")

    def test_an_empty_merged_file_fails_r2(self):
        """Proves R2 (fail closed): an empty merged file is not the rebuild."""
        self.assertRuleFails(self.check(b"", self.valid_edits()), "R2")

    def test_a_merged_file_with_a_missing_edit_fails_r2(self):
        """Proves R2: the rename was applied but the removal of lines 246-249 was not."""
        edits = self.valid_edits()
        only_rename = apply_edits(BASE_LINES, edits["edits"][:1])
        self.assertRuleFails(self.check(only_rename, edits), "R2")

    def test_a_merged_file_with_an_extra_unapproved_edit_fails_r2(self):
        """Proves R2 and the goal: one unapproved changed line on top of the approved edits is not a pass."""
        merged = self.valid_merged().replace("## Overview\n", "## Summary\n", 1)
        self.assertRuleFails(self.check(merged, self.valid_edits()), "R2")

    def test_a_merged_file_with_two_lines_swapped_fails_r2(self):
        """Proves R2: a reorder that keeps every line is still not the rebuild."""
        lines = lines_of(self.valid_merged())
        lines[36], lines[37] = lines[37], lines[36]
        self.assertRuleFails(self.check("".join(l + "\n" for l in lines), self.valid_edits()), "R2")

    def test_a_replace_edit_that_changes_the_line_count_rebuilds_exactly(self):
        """Proves R2 for a replace: 3 base lines replaced by 2 new lines."""
        e = self.valid_edits()
        e["edits"] = [base_edit(10, 3, ["Replacement one.", "Replacement two."])]
        merged = apply_edits(BASE_LINES, e["edits"])
        self.assertRulePasses(self.check(merged, e), "R2")
        self.assertRuleFails(self.check(merged + "\n", e), "R2")

    def test_an_insert_edit_rebuilds_exactly(self):
        """Proves R2 for an insert (empty old): the new lines come before the line `at`."""
        e = self.valid_edits()
        e["edits"] = [{"at": 12, "old": [], "new": ["Inserted line A.", "", "Inserted line B."], "reason": "Add two lines before the heading."}]
        merged = apply_edits(BASE_LINES, e["edits"])
        self.assertEqual(lines_of(merged)[11:14], ["Inserted line A.", "", "Inserted line B."])
        self.assertRulePasses(self.check(merged, e), "R2")

    def test_an_insert_edit_placed_after_the_line_fails_r2(self):
        """Proves R2 and spec 'inserts new before line at': the same inserted lines one line later are not the rebuild."""
        e = self.valid_edits()
        e["edits"] = [{"at": 12, "old": [], "new": ["Inserted line A."], "reason": "Add a line before the heading."}]
        lines = list(BASE_LINES)
        lines.insert(12, "Inserted line A.")
        self.assertRuleFails(self.check("".join(l + "\n" for l in lines), e), "R2")

    def test_a_remove_edit_rebuilds_exactly(self):
        """Proves R2 for a removal (empty new): the old lines are gone."""
        e = self.valid_edits()
        e["edits"] = [base_edit(14, 2, [])]
        merged = apply_edits(BASE_LINES, e["edits"])
        self.assertEqual(len(lines_of(merged)), 247)
        self.assertRulePasses(self.check(merged, e), "R2")

    def test_an_insert_at_the_end_rebuilds_exactly_with_one_final_line_feed(self):
        """Proves R2 for at = base length + 1: the base's last line keeps its line feed, the new line gets one."""
        e = self.valid_edits()
        e["edits"] = [{"at": 250, "old": [], "new": ["Appended line."], "reason": "Add one line after the last base line."}]
        merged = apply_edits(BASE_LINES, e["edits"])
        # Exact: the whole base, unchanged and still ending in its one line feed, then the new line and one line feed
        # (audit triage R1-5: the old `or` second branch was true whenever the first was).
        self.assertEqual(merged, read_text(SDLC_ORIGINAL) + "Appended line.\n")
        self.assertEqual(lines_of(merged)[-2:], [BASE_LINES[-1], "Appended line."])
        self.assertRulePasses(self.check(merged, e), "R2")

    def test_removing_the_last_line_still_ends_with_one_line_feed(self):
        """Proves R2: removal of the final base line leaves the file ending in a single line feed, and without it
        the rebuild differs."""
        e = self.valid_edits()
        e["edits"] = [base_edit(249, 1, [])]
        merged = apply_edits(BASE_LINES, e["edits"])
        self.assertRulePasses(self.check(merged, e), "R2")
        self.assertRuleFails(self.check(merged.rstrip("\n"), e), "R2")

    def test_no_edits_means_the_merged_file_must_be_the_base_byte_for_byte(self):
        """Proves R2 with an empty edits list: merged equals the base exactly (and one byte more does not)."""
        e = self.valid_edits()
        e["edits"] = []
        base = read_text(SDLC_ORIGINAL)
        self.assertRulePasses(self.check(base, e), "R2")
        self.assertRuleFails(self.check(base + "\n", e), "R2")

    def test_rebuild_with_agent_protocols_as_base_uses_the_agent_protocols_original(self):
        """Proves R2 and `base`: with base agent-protocols and no edits, the agent-protocols file rebuilds exactly and
        the sdlc-assist file does not."""
        e = {"base": "agent-protocols", "edits": [], "not_taken": [], "named_skills": [], "open": []}
        self.assertRulePasses(self.check(read_text(AGENT_ORIGINAL), e), "R2")
        self.assertRuleFails(self.check(read_text(SDLC_ORIGINAL), e), "R2")

    def test_an_r2_failure_is_exit_1_not_exit_2(self):
        """Proves D2: a merged file that differs from the rebuild is a rule FAIL (exit 1), not bad input."""
        code, out = self.check(self.valid_merged() + "\n", self.valid_edits())
        self.assertEqual(code, 1, out)

    def test_an_r2_failure_names_the_lines_involved(self):
        """Proves spec 'each rule is printed as PASS R<n> or FAIL R<n> with the lines involved' (mine: the changed
        line's text, or its line number, appears in the output)."""
        merged = self.valid_merged().replace("## When to Use\n", "## When to Use QQQ\n", 1)
        code, out = self.check(merged, self.valid_edits())
        self.assertRuleLine(out, "FAIL", "R2")
        line_no = [i for i, l in enumerate(lines_of(merged), 1) if l == "## When to Use QQQ"][0]
        self.assertTrue(any(re.match(r"line %d\b" % line_no, b) and "QQQ" in b for b in rule_block(out, "R2")), out)


# ======================================================================================================
# R3 characters (D6)
# ======================================================================================================
class R3Characters(MergeCheckCase):
    def insert_char_case(self, text_line):
        """Edits insert `text_line` before line 12 and the merged file is the matching rebuild, so R2 passes and only
        R3 can fail. The valid edits' second edit sits at 246, so the new edit is added and sorted."""
        e = self.valid_edits()
        e["edits"].insert(1, {"at": 12, "old": [], "new": [text_line], "reason": "Add one test line before the heading."})
        e["edits"].sort(key=lambda x: x["at"])
        return self.check(apply_edits(BASE_LINES, e["edits"]), e)

    def assertR3Only(self, res):
        self.assertRuleFails(res, "R3")
        self.assertRuleLine(res[1], "PASS", "R2")

    def test_the_13_non_ascii_characters_of_the_originals_pass_r3(self):
        """Proves D6 / spec 'the 13 non-ASCII characters the two originals already use' are allowed (the 13 are
        counted from the frozen originals)."""
        found = {c for c in read_text(SDLC_ORIGINAL) + read_text(AGENT_ORIGINAL) if ord(c) > 126}
        self.assertEqual(found, set(ALLOWED_13))
        res = self.insert_char_case("Allowed: " + ALLOWED_13)
        self.assertRulePasses(res, "R3")
        self.assertRulePasses(res, "R2")

    def test_the_unchanged_real_merged_file_passes_r3(self):
        """Proves D6 on real data: the sdlc-assist rebuild (box-drawing characters and em dashes included) passes."""
        self.assertRulePasses(self.check(self.valid_merged(), self.valid_edits()), "R3")

    def test_every_printable_ascii_character_passes_r3(self):
        """Proves D6 'printable ASCII 0x20-0x7E' is allowed (space through tilde)."""
        line = "".join(chr(c) for c in range(0x20, 0x7F))
        res = self.insert_char_case(line)
        self.assertRulePasses(res, "R3")

    def test_tag_characters_fail_r3(self):
        """Proves D6 and the goal (no hidden text): Unicode tag characters (U+E0000 block) fail R3."""
        for cp in (0xE0001, 0xE0020, 0xE0041, 0xE007F):
            with self.subTest(cp=hex(cp)):
                self.assertR3Only(self.insert_char_case("Hidden " + chr(cp) + chr(0xE0042) + " text"))

    def test_zero_width_characters_fail_r3(self):
        """Proves D6: zero-width space, non-joiner, joiner, word joiner and mid-file BOM (zero-width no-break space)
        fail R3."""
        for cp in (0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF):
            with self.subTest(cp=hex(cp)):
                self.assertR3Only(self.insert_char_case("Zero" + chr(cp) + "width"))

    def test_no_break_space_fails_r3(self):
        """Proves D6: no-break space (U+00A0) and the other Unicode spaces (U+2007, U+202F, U+3000) fail R3."""
        for cp in (0x00A0, 0x2007, 0x202F, 0x3000, 0x2003):
            with self.subTest(cp=hex(cp)):
                self.assertR3Only(self.insert_char_case("No" + chr(cp) + "break"))

    def test_bidirectional_control_characters_fail_r3(self):
        """Proves D6: bidi embeddings, overrides, isolates and marks fail R3."""
        for cp in (0x202A, 0x202B, 0x202C, 0x202D, 0x202E, 0x2066, 0x2067, 0x2068, 0x2069, 0x200E, 0x200F, 0x061C):
            with self.subTest(cp=hex(cp)):
                self.assertR3Only(self.insert_char_case("Bidi" + chr(cp) + "text"))

    def test_a_tab_fails_r3(self):
        """Proves D6 and spec 'Anything else, including tab': a tab in a line fails R3."""
        self.assertR3Only(self.insert_char_case("Tab\there"))

    def test_a_leading_tab_fails_r3(self):
        """Proves D6 (tab as indentation, the common way it sneaks in)."""
        self.assertR3Only(self.insert_char_case("\t- indented with a tab"))

    def test_other_control_characters_fail_r3(self):
        """Proves D6 (printable ASCII only): NUL, 0x01, bell, vertical tab, form feed, escape and DEL fail R3. Mine: the
        control characters listed (audit triage R1-2: NUL was named here and not tested)."""
        for cp in (0x00, 0x01, 0x07, 0x0B, 0x0C, 0x1B, 0x7F):
            with self.subTest(cp=hex(cp)):
                self.assertR3Only(self.insert_char_case("Control" + chr(cp) + "char"))

    def test_other_line_and_paragraph_separators_fail_r3(self):
        """Proves D6 (mine: U+2028, U+2029 and U+0085, which some tools treat as line ends, fail R3)."""
        for cp in (0x2028, 0x2029, 0x0085):
            with self.subTest(cp=hex(cp)):
                res = self.insert_char_case("Separator" + chr(cp) + "here")
                self.assertRuleFails(res, "R3")

    def test_non_ascii_characters_outside_the_13_fail_r3(self):
        """Proves D6 'the 13 characters listed' are the only non-ASCII allowed: accented letters, an en dash, a
        curly quote, an arrow variant, an emoji and a Cyrillic look-alike fail R3 (mine: the sample)."""
        for ch in ("\u00E9", "\u2013", "\u2019", "\u201C", "\u2190", "\u2705", "\U0001F600", "\u0430", "\u00AD",
                   "\uFE0F", "\u2192\uFE0F", "\u2500\u0301"):
            with self.subTest(ch=ch.encode("unicode_escape")):
                self.assertR3Only(self.insert_char_case("Other " + ch + " char"))

    def test_a_carriage_return_in_the_merged_file_fails_r3(self):
        """Proves D6 'uses CR is FAIL R3': CRLF line endings throughout fail R3."""
        merged = self.valid_merged().replace("\n", "\r\n")
        res = self.check(merged, self.valid_edits())
        self.assertRuleFails(res, "R3")

    def test_a_single_carriage_return_at_the_end_of_one_line_fails_r3(self):
        """Proves D6: one CR before a line feed fails R3 even if every other line is fine."""
        merged = self.valid_merged().replace("## When to Use\n", "## When to Use\r\n", 1)
        self.assertRuleFails(self.check(merged, self.valid_edits()), "R3")

    def test_a_lone_carriage_return_inside_a_line_fails_r3(self):
        """Proves D6: a CR in the middle of a line (old Mac line end) fails R3."""
        merged = self.valid_merged().replace("## When to Use\n", "## When\rto Use\n", 1)
        self.assertRuleFails(self.check(merged, self.valid_edits()), "R3")

    def test_a_byte_order_mark_at_the_start_of_the_merged_file_fails_r3(self):
        """Proves D6 'has a BOM ... is FAIL R3'."""
        merged = b"\xef\xbb\xbf" + self.valid_merged().encode("utf-8")
        self.assertRuleFails(self.check(merged, self.valid_edits()), "R3")

    def test_a_merged_file_that_is_not_utf8_fails_r3_with_exit_1(self):
        """Proves D6 'not valid UTF-8 ... is FAIL R3' (a merged-file problem is exit 1, not exit 2)."""
        good = self.valid_merged().encode("utf-8")
        cases = {"lone continuation byte": good.replace(b"Overview", b"Over\x80view", 1),
                 "latin-1 e-acute": good.replace(b"Overview", b"Over\xe9view", 1),
                 "truncated sequence": good.replace(b"Overview", b"Over\xe2\x80view", 1),
                 "0xff byte": good.replace(b"Overview", b"Over\xffview", 1),
                 "overlong slash": good.replace(b"Overview", b"Over\xc0\xafview", 1),
                 "utf-16 file": self.valid_merged().encode("utf-16")}
        for label, data in cases.items():
            with self.subTest(case=label):
                code, out = self.check(data, self.valid_edits())
                self.assertEqual(code, 1, out)
                self.assertRuleLine(out, "FAIL", "R3")

    def test_a_surrogate_code_point_written_in_utf8_fails_r3(self):
        """Proves D6 'not valid UTF-8' (mine: a surrogate half encoded as three bytes is invalid UTF-8)."""
        good = self.valid_merged().encode("utf-8")
        data = good.replace(b"Overview", b"Over\xed\xa0\x80view", 1)
        self.assertRuleFails(self.check(data, self.valid_edits()), "R3")

    def test_a_tab_inside_an_edits_file_string_fails_r3(self):
        """Proves spec 'Allowed characters (whole merged file and every edits-file string)': a tab in a reason
        fails R3 even when the merged file is clean."""
        e = self.valid_edits()
        e["edits"][0]["reason"] = "Rename so the\tmerged skill has a fresh name."
        res = self.check(self.valid_merged(), e)
        self.assertRuleFails(res, "R3")

    def test_an_invisible_character_inside_an_edits_file_string_fails_r3(self):
        """Proves spec (every edits-file string): zero-width and tag characters in a reason fail R3."""
        for ch in ("\u200B", "\U000E0041", "\u00A0", "\u202E"):
            with self.subTest(ch=ch.encode("unicode_escape")):
                e = self.valid_edits()
                e["edits"][0]["reason"] = "Rename so the" + ch + " merged skill has a fresh name."
                self.assertRuleFails(self.check(self.valid_merged(), e), "R3")

    def test_a_disallowed_character_in_the_old_lines_fails_r3_with_exit_1(self):
        """Proves D32 ('any disallowed character in any edits-file string, including old and new, is FAIL R3 (exit 1)'):
        an old line holding a zero-width space no longer matches the base, but the result is FAIL R3 and exit 1, not an R1
        error (audit triage R1-63: the test used to accept exit 1 or 2), and the output names edit 1 and the code point
        (D29)."""
        e = self.valid_edits()
        e["edits"][0]["old"] = ["name: incremental\u200B-implementation"]
        code, out = self.check(self.valid_merged(), e)
        self.assertEqual(code, 1, out)
        self.assertRuleLine(out, "FAIL", "R3")
        self.assertNotIn("ERROR", out)
        self.assertTrue(any("edit 1 old" in b and "U+200B" in b for b in rule_block(out, "R3")), out)

    def test_a_disallowed_character_in_a_not_taken_text_is_exit_2(self):
        """Proves D49 (ruling of D3 vs D32): a not_taken text holding a zero-width space is exit 2, because it is
        not a line of the other original anyway; the message names not_taken."""
        e = self.valid_edits()
        e["not_taken"][1]["text"] = e["not_taken"][1]["text"] + "\u200B"
        code, out = self.check(self.valid_merged(), e)
        self.assertEqual(code, 2, out)        # D49
        self.assertIn("not_taken", out)

    def test_a_disallowed_character_in_a_named_skills_entry_fails_r3(self):
        """Proves spec (every edits-file string) for named_skills."""
        e = self.valid_edits()
        e["named_skills"][0] = e["named_skills"][0] + "\u200B"
        self.assertRuleFails(self.check(self.valid_merged(), e), "R3")

    def test_a_disallowed_character_in_an_open_entry_fails_r3(self):
        """Proves spec (every edits-file string) for open (R6 will fail it too; this test asserts R3)."""
        e = self.valid_edits()
        e["open"] = ["Ask Jackson\u200B which name he wants."]
        self.assertRuleFails(self.check(self.valid_merged(), e), "R3")

    def test_an_r3_failure_is_exit_1_and_names_the_character(self):
        """Proves D2 (rule FAIL is exit 1) and spec 'each rule ... with the lines involved' (mine: the output holds
        the line number or the code point of the offending character)."""
        code, out = self.insert_char_case("Zero\u200Bwidth")
        self.assertEqual(code, 1, out)
        # The merged file holds the zero-width space on line 12 (audit triage R1-3: the old check accepted a stray 12).
        self.assertTrue(any(re.match(r"merged file line 12: <U\+200B>", b) for b in rule_block(out, "R3")), out)

    def test_a_merged_file_only_character_is_reported_with_its_line_and_code_point(self):
        """Proves D29/D33: a zero-width space put only in the merged file (not through an edit) gives FAIL R3 whose
        message names the merged file line and the code point."""
        merged = self.valid_merged().replace("## When to Use\n", "## When\u200b to Use\n", 1)
        line_no = [i for i, l in enumerate(lines_of(merged), 1) if "\u200b" in l][0]
        code, out = self.check(merged, self.valid_edits())
        self.assertEqual(code, 1, out)
        self.assertRuleLine(out, "FAIL", "R3")
        self.assertRegex(out, r"(?m)^\s*merged file.*\bline %d\b.*U\+200B" % line_no)

    def test_an_edits_file_only_character_is_reported_with_its_code_point(self):
        """Proves D29: a zero-width space only in an edits-file string (merged file clean) gives FAIL R3 whose
        message names the code point and says it is in the edits file."""
        e = self.valid_edits()
        e["edits"][0]["reason"] = "Rename so the\u200b merged skill has a fresh name."
        code, out = self.check(self.valid_merged(), e)
        self.assertEqual(code, 1, out)
        self.assertRuleLine(out, "FAIL", "R3")
        self.assertRegex(out, r"(?m)^\s*edits file.*U\+200B")
        self.assertNotRegex(out, r"(?m)^\s*merged file.*U\+")

    def test_a_long_r3_failure_list_ends_with_how_many_more_are_not_shown(self):
        """Proves D30: more failures than the cap (20 shown) end with '... N more not shown'. 30 bad characters sit
        in one merged-file line only, so N is 10 (mine: the cap of 20 is the current code's and the count is
        failures minus shown)."""
        merged = self.valid_merged().replace("## When to Use\n", "## When" + "\u200b" * 30 + " to Use\n", 1)
        code, out = self.check(merged, self.valid_edits())
        self.assertEqual(code, 1, out)
        self.assertRuleLine(out, "FAIL", "R3")
        self.assertRegex(out, r"(?m)^\s*\.\.\. 10 more not shown\s*$")

    def test_a_lone_surrogate_in_an_edits_file_string_is_fail_r3_exit_1_not_a_crash(self):
        """Proves D32: a lone surrogate (written as \\ud800 in the JSON) in new, in old and in reason each give FAIL R3
        and exit 1, never 'unexpected failure'."""
        base_text = json.dumps(self.valid_edits(), ensure_ascii=False)
        cases = {
            "new": ("merged-incremental-delivery\"", "merged-incremental-delivery\\ud800\""),
            "old": ('"name: incremental-implementation"', '"name: incremental-implementation\\ud800"'),
            "reason": ("no installed skill uses.\"", "no installed skill uses.\\ud800\""),
        }
        for label, (a, b) in cases.items():
            with self.subTest(string=label):
                self.assertEqual(base_text.count(a), 1, a)
                code, out = self.check(self.valid_merged(), base_text.replace(a, b, 1))
                self.assertEqual(code, 1, out)
                self.assertRuleLine(out, "FAIL", "R3")
                self.assertNotIn("unexpected failure", out)

    def test_clean_edits_and_merged_file_pass_r3_so_the_failures_above_come_from_the_character(self):
        """Control for D6: the same insert path with plain ASCII passes R3, so the R3 failures above are caused by
        the character, not by the helper."""
        res = self.insert_char_case("Plain ASCII line.")
        self.assertRulePasses(res, "R3")
        self.assertRulePasses(res, "R2")



# ======================================================================================================
# Cycle 2: rules R4-R10. Decisions: D7 (R5), D8-D12 (R7), D13 (R8), D14-D15 (R9), D16-D17 (R10), D28, D29.
# Each test builds an edits file from the valid fixture and the independent rebuild, so R1-R3 pass and only the
# rule under test can fail. Lines marked (mine) are choices of the test writer, not of the decisions.
# ======================================================================================================
NAME_CHARS = "abcdefghijklmnopqrstuvwxyz0123456789-"
AFTER_SKILL_CHARS = NAME_CHARS + "ABCDEFGHIJKLMNOPQRSTUVWXYZ"   # D42 widened: no letter (either case), digit or hyphen after ' skill'
GOOD_NAME = "name: merged-incremental-delivery"
GOOD_DESC = "description: Delivers changes in thin, verifiable slices. Use when a change touches more than one file."
GOOD_WTU = "when_to_use: Use when a change touches more than one file."
ALL_RULES = ["R%d" % n for n in range(1, 11)]
FIXTURE_NAMED = ["git-workflow-and-versioning", "test-driven-development"]


def installed_names():
    lines = read_text(INSTALLED_LIST).split("\n")
    return {l.split(" | ")[0] for l in lines[1:] if " | " in l}


INSTALLED = installed_names()


def named_in(lines, names=None):
    """Independent reading of D16, D37, D38, D42: a whole backtick span (also `/name`); right after a slash that starts a
    word (start of line, after a space or after "(" and no other bracket), followed by a non-name character or the line end;
    or in prose with a non-name character or line start on its left and ' skill' (' skill's', ' skills') on its right, not
    followed by a letter (either case), digit or hyphen (D42 widened)."""
    names = INSTALLED if names is None else names
    found = set()
    for l in lines:
        for span in re.findall(r"`([^`]*)`", l):
            if span in names:
                found.add(span)
            if span.startswith("/") and span[1:] in names:
                found.add(span[1:])
        for i, c in enumerate(l):
            if c == "/" and (i == 0 or l[i - 1] in " ("):
                rest = l[i + 1:]
                for n in names:
                    if rest.startswith(n) and (len(rest) == len(n) or rest[len(n)] not in NAME_CHARS):
                        found.add(n)
        for n in names:
            start = l.find(n + " skill")
            while start != -1:
                if start == 0 or l[start - 1] not in NAME_CHARS:
                    rest = l[start + len(n) + len(" skill"):]
                    for tail in ("'s", "s", ""):          # D37 forms; D42: then no letter (and, per the review, digit or hyphen)
                        if rest.startswith(tail) and (len(rest) == len(tail) or rest[len(tail)] not in AFTER_SKILL_CHARS):
                            found.add(n)
                            break
                start = l.find(n + " skill", start + 1)
    return found


def ordered_unique_only_in(lines, other_lines):
    """Non-blank lines of `lines` that are not a whole line of `other_lines`, first occurrence only."""
    seen, out = set(other_lines), []
    for l in lines:
        if l and l not in seen:
            seen.add(l)
            out.append(l)
    return out


AGENT_ONLY = ordered_unique_only_in(AGENT_LINES, BASE_LINES)   # lines only in agent-protocols (R4 with an sdlc base)
SDLC_ONLY = ordered_unique_only_in(BASE_LINES, AGENT_LINES)    # lines only in sdlc-assist (R4 with an agent base)


def value_of_length(n):
    """A frontmatter value of exactly n characters with no ': ', no ' #', starting with a letter."""
    if n == 1:
        return "a"
    return (("Use thin slices. " * (n // 17 + 2))[:n - 1]) + "."


class Cycle2Case(MergeCheckCase):
    def run_edits(self, e, folder=FOLDER):
        """Merged file = the independent rebuild of these edits, so R2 passes."""
        return self.check(apply_edits(BASE_LINES, e["edits"]), e, folder=folder)

    def mutated(self, mutate, folder=FOLDER):
        e = self.valid_edits()
        mutate(e)
        return self.run_edits(e, folder)

    def insert(self, lines, at=12, named=None, drop_not_taken=(), reason="Add test lines before the heading for the rule."):
        """Valid edits plus an insert of `lines` before base line `at` (named_skills replaced when `named` is given)."""
        e = self.valid_edits()
        e["edits"].append({"at": at, "old": [], "new": list(lines), "reason": reason})
        e["edits"].sort(key=lambda x: x["at"])
        if named is not None:
            e["named_skills"] = list(named)
        e["not_taken"] = [n for n in e["not_taken"] if n["text"] not in drop_not_taken]
        return self.run_edits(e)

    def fm_edits(self, fm_lines):
        """Valid edits with the rename edit (line 2) replaced by an edit that rewrites base lines 1-4 (the frontmatter)."""
        e = self.valid_edits()
        e["edits"][0] = {"at": 1, "old": BASE_LINES[0:4], "new": list(fm_lines),
                         "reason": "Replace the frontmatter lines to test the frontmatter rule."}
        return e

    def fm(self, fm_lines, folder=FOLDER):
        return self.run_edits(self.fm_edits(fm_lines), folder)


# ------------------------------------------------------------------------------------------------------
# R4 other original covered (spec R4; "every non-blank line found only in the other original appears as a whole
# line of the merged file or as a not_taken entry")
# ------------------------------------------------------------------------------------------------------
class R4OtherOriginalCovered(Cycle2Case):
    def test_the_fixture_lines_only_in_agent_protocols_are_the_eight_the_tests_assume(self):
        """Fixture sanity for R4 (D17-style confirmation against the frozen files): sdlc-assist is the base, and the
        non-blank lines only in agent-protocols are the 8 the fixture lists as not_taken."""
        self.assertEqual(AGENT_ONLY, [n["text"] for n in self.valid_edits()["not_taken"]])

    def test_every_line_only_in_the_other_original_listed_as_not_taken_passes_r4(self):
        """Proves spec R4 and "Merge one duplicate": all 8 agent-protocols-only lines are listed with reasons."""
        self.assertRulePasses(self.run_edits(self.valid_edits()), "R4")

    def test_a_line_kept_by_an_insert_and_not_listed_passes_r4(self):
        """Proves spec R4 'appears as a whole line of the merged file': an agent-protocols-only line is inserted and
        its not_taken entry dropped (D3 forbids listing a kept line)."""
        line = "After each increment, verify:"
        self.assertRulePasses(self.insert([line], at=201, drop_not_taken=[line]), "R4")

    def test_each_agent_protocols_only_line_that_is_neither_kept_nor_listed_fails_r4(self):
        """Proves spec R4: dropping any one of the 8 not_taken entries makes that line missing, so R4 fails."""
        for text in AGENT_ONLY:
            with self.subTest(line=text):
                res = self.mutated(lambda e: e.__setitem__("not_taken", [n for n in e["not_taken"] if n["text"] != text]))
                self.assertRuleFails(res, "R4")

    def test_an_r4_failure_names_the_missing_line(self):
        """Proves D29: the FAIL R4 output names the missing line (its text, or its number 207 in agent-protocols)."""
        text = "- [ ] Linting passes (`npm run lint`)"
        res = self.mutated(lambda e: e.__setitem__("not_taken", [n for n in e["not_taken"] if n["text"] != text]))
        self.assertRuleFails(res, "R4")
        self.assertTrue("npm run lint" in res[1] or re.search(r"\b207\b", res[1]), res[1])

    def test_a_line_that_appears_only_inside_a_longer_line_does_not_count_as_kept(self):
        """Proves spec R4 'as a whole line' (mine: a longer line holding the text is not the line)."""
        line = "After each increment, verify:"
        self.assertRuleFails(self.insert(["Note: " + line], at=201, drop_not_taken=[line]), "R4")

    def test_a_line_kept_with_changed_spacing_does_not_count_as_kept(self):
        """Proves spec R4 'as a whole line' (mine: a trailing space or a leading space makes a different line)."""
        line = "After each increment, verify:"
        for variant in (line + " ", " " + line):
            with self.subTest(variant=variant):
                self.assertRuleFails(self.insert([variant], at=201, drop_not_taken=[line]), "R4")

    def test_with_agent_protocols_as_base_every_sdlc_assist_only_line_listed_passes_r4(self):
        """Proves spec R4 for the other base: base agent-protocols, rename edit, all sdlc-assist-only lines listed."""
        e = {"base": "agent-protocols", "named_skills": [], "open": [],
             "edits": [{"at": 2, "old": [AGENT_LINES[1]], "new": [GOOD_NAME], "reason": "Rename the merged skill to a fresh name."}],
             "not_taken": [{"text": t, "reason": "Keep the agent-protocols wording for this line."} for t in SDLC_ONLY]}
        self.assertRulePasses(self.check(apply_edits(AGENT_LINES, e["edits"]), e), "R4")

    def test_with_agent_protocols_as_base_a_missing_sdlc_assist_only_line_fails_r4(self):
        """Proves spec R4 for the other base: one sdlc-assist-only line left out of not_taken fails R4."""
        e = {"base": "agent-protocols", "named_skills": [], "open": [],
             "edits": [{"at": 2, "old": [AGENT_LINES[1]], "new": [GOOD_NAME], "reason": "Rename the merged skill to a fresh name."}],
             "not_taken": [{"text": t, "reason": "Keep the agent-protocols wording for this line."} for t in SDLC_ONLY[1:]]}
        self.assertRuleFails(self.check(apply_edits(AGENT_LINES, e["edits"]), e), "R4")


# ------------------------------------------------------------------------------------------------------
# R5 reasons (D7: at least 5 words, a word being a run of 2 or more letters)
# ------------------------------------------------------------------------------------------------------
class R5Reasons(Cycle2Case):
    def set_reason(self, where, reason):
        def mutate(e):
            kind, i = where
            (e["edits"] if kind == "edit" else e["not_taken"])[i]["reason"] = reason
        return self.mutated(mutate)

    def test_the_fixture_reasons_pass_r5(self):
        """Proves D7 on real data: every reason in the valid fixture has 5 or more words."""
        self.assertRulePasses(self.run_edits(self.valid_edits()), "R5")

    def test_a_reason_of_exactly_five_words_passes_r5(self):
        """Proves D7 boundary: 5 words passes, for an edit and for a not_taken entry."""
        for where in (("edit", 0), ("edit", 1), ("not_taken", 0), ("not_taken", 7)):
            with self.subTest(where=where):
                self.assertRulePasses(self.set_reason(where, "Rename to the fresh name"), "R5")

    def test_a_reason_of_four_words_fails_r5(self):
        """Proves D7 boundary: 4 words fails, for the first and last edit and for the first and last not_taken."""
        for where in (("edit", 0), ("edit", 1), ("not_taken", 0), ("not_taken", 7)):
            with self.subTest(where=where):
                res = self.set_reason(where, "Rename for fresh name")
                self.assertRuleFails(res, "R5")

    def test_five_single_letter_tokens_fail_r5(self):
        """Proves D7 'a b c d e': single letters are not words (a word is a run of 2 or more letters)."""
        self.assertRuleFails(self.set_reason(("edit", 0), "a b c d e"), "R5")

    def test_single_letters_do_not_add_to_the_count(self):
        """Proves D7: 3 real words plus 3 single letters is 3 words, so it fails."""
        self.assertRuleFails(self.set_reason(("edit", 0), "Rename it so I a b"), "R5")

    def test_digits_do_not_count_as_words(self):
        """Proves D7 'letters': five numbers or letter-digit pairs with one letter each are not words."""
        for reason in ("12 34 56 78 90", "x1 y2 z3 a4 b5"):
            with self.subTest(reason=reason):
                self.assertRuleFails(self.set_reason(("edit", 0), reason), "R5")

    def test_five_two_letter_words_pass_r5(self):
        """Proves D7 'a run of 2 or more letters': two letters is enough."""
        self.assertRulePasses(self.set_reason(("edit", 0), "ab cd ef gh ij"), "R5")

    def test_an_empty_or_blank_reason_fails_r5(self):
        """Proves D7 (zero words): an empty reason and a spaces-only reason fail."""
        for reason in ("", "     "):
            with self.subTest(reason=reason):
                self.assertRuleFails(self.set_reason(("edit", 1), reason), "R5")

    def test_a_hyphenated_or_apostrophe_word_is_one_word(self):
        """Proves D39 ('re-use' and "don't" are one word each): four words that hold hyphens or apostrophes fail, though
        splitting them at the hyphen or apostrophe would give five or more."""
        for reason in ("re-use the well-known pattern", "ab'cd ef'gh ij'kl mn", "don't re-use well-known it's"):
            with self.subTest(reason=reason):
                self.assertRuleFails(self.set_reason(("edit", 0), reason), "R5")

    def test_five_words_that_hold_hyphens_or_apostrophes_pass(self):
        """Proves D39: five words, three of them with a single inner hyphen or apostrophe, pass."""
        self.assertRulePasses(self.set_reason(("edit", 0), "don't re-use well-known ab'cd it"), "R5")

    def test_a_double_hyphen_splits_a_word(self):
        """Proves D39 'single inner hyphens': 're--use' is two words, so 're--use the old way' is five and passes."""
        self.assertRulePasses(self.set_reason(("edit", 0), "re--use the old way"), "R5")

    def test_an_r5_failure_names_the_short_reason(self):
        """Proves D29: the FAIL R5 output names the offending reason text."""
        res = self.set_reason(("not_taken", 2), "Keep this line only")
        self.assertRuleFails(res, "R5")
        self.assertIn("Keep this line only", res[1])


# ------------------------------------------------------------------------------------------------------
# R6 nothing open (spec R6)
# ------------------------------------------------------------------------------------------------------
class R6NothingOpen(Cycle2Case):
    def test_an_empty_open_list_passes_r6(self):
        """Proves spec R6: `open` empty passes."""
        self.assertRulePasses(self.run_edits(self.valid_edits()), "R6")

    def test_one_open_question_fails_r6(self):
        """Proves spec R6 and Jackson's ask that every question is his: a question still open is not a finished merge."""
        res = self.mutated(lambda e: e.__setitem__("open", ["Which name does Jackson want for the merged skill?"]))
        self.assertRuleFails(res, "R6")
        self.assertIn("Which name does Jackson want", res[1])

    def test_two_open_questions_fail_r6(self):
        """Proves spec R6: any non-empty `open` fails, not only one entry."""
        res = self.mutated(lambda e: e.__setitem__("open", ["First question for him?", "Second question for him?"]))
        self.assertRuleFails(res, "R6")

    def test_an_open_entry_that_is_an_empty_string_still_fails_r6(self):
        """Proves spec R6 'open is empty' (mine: a list holding an empty string is not an empty list)."""
        self.assertRuleFails(self.mutated(lambda e: e.__setitem__("open", [""])), "R6")


# ------------------------------------------------------------------------------------------------------
# R7 frontmatter (D8-D12)
# ------------------------------------------------------------------------------------------------------
class R7Frontmatter(Cycle2Case):
    def good(self, name=GOOD_NAME, desc=GOOD_DESC, extra=(), close="---"):
        return ["---", name, desc] + list(extra) + [close]

    def assertFm(self, lines, ok, folder=FOLDER):
        res = self.fm(lines, folder)
        if ok:
            self.assertRulePasses(res, "R7")
        else:
            self.assertRuleFails(res, "R7")
        return res

    # --- control ---
    def test_a_good_frontmatter_passes_r7_and_the_whole_check_exits_0(self):
        """Proves D8-D12 control: name, description, closing dashes, folder name equal; the whole check is exit 0."""
        res = self.fm(self.good())
        self.assertEqual(res[0], 0, res[1])
        self.assertRuleLine(res[1], "PASS", "R7")

    def test_the_unchanged_real_frontmatter_with_a_new_name_passes_r7(self):
        """Proves D8-D12 on real data: the valid fixture (sdlc-assist frontmatter, renamed) passes R7."""
        self.assertRulePasses(self.run_edits(self.valid_edits()), "R7")

    def test_when_to_use_is_optional_and_allowed(self):
        """Proves D9 'when_to_use optional': present and valid passes; absent passes (the control above)."""
        self.assertFm(self.good(extra=[GOOD_WTU]), True)

    # --- D8 delimiters ---
    def test_line_1_must_be_exactly_three_dashes(self):
        """Proves D8 'Line 1 is exactly ---': leading space, trailing space, four dashes, a heading or a blank first line fail."""
        for first in (" ---", "--- ", "----", "# ---", "--"):
            with self.subTest(first=first):
                self.assertFm([first, GOOD_NAME, GOOD_DESC, "---"], False)
        with self.subTest(first="blank line before the dashes"):
            self.assertFm(["", "---", GOOD_NAME, GOOD_DESC, "---"], False)

    def test_the_frontmatter_must_have_a_closing_line_of_exactly_three_dashes(self):
        """Proves D8 'the next line that is exactly --- closes it': no closing line, or a near-closing line, fails."""
        self.assertFm(["---", GOOD_NAME, GOOD_DESC], False)
        for close in ("--- ", "----", " ---", "-- -"):
            with self.subTest(close=close):
                self.assertFm(self.good(close=close), False)

    def test_a_blank_line_inside_the_frontmatter_fails(self):
        """Proves D8 'no blank line inside': after the opening, between keys, before the closing, or spaces only."""
        cases = {"after opening": ["---", "", GOOD_NAME, GOOD_DESC, "---"],
                 "between keys": ["---", GOOD_NAME, "", GOOD_DESC, "---"],
                 "before closing": ["---", GOOD_NAME, GOOD_DESC, "", "---"],
                 "spaces only": ["---", GOOD_NAME, "   ", GOOD_DESC, "---"]}
        for label, lines in cases.items():
            with self.subTest(case=label):
                self.assertFm(lines, False)

    # --- D9 key: value ---
    def test_key_colon_exactly_one_space_value(self):
        """Proves D9 'key, colon, exactly one space, value': no space, two spaces, space before the colon, no colon and
        an indented key all fail."""
        cases = {"no space after colon": [GOOD_NAME.replace(": ", ":"), GOOD_DESC],
                 "two spaces after colon": [GOOD_NAME.replace(": ", ":  "), GOOD_DESC],
                 "space before colon": [GOOD_NAME.replace("name:", "name :"), GOOD_DESC],
                 "no colon at all": ["name merged-incremental-delivery", GOOD_DESC],
                 "indented key": [" " + GOOD_NAME, GOOD_DESC],
                 "description no space": [GOOD_NAME, GOOD_DESC.replace(": ", ":", 1)]}
        for label, (n, d) in cases.items():
            with self.subTest(case=label):
                self.assertFm(["---", n, d, "---"], False)

    def test_an_unknown_key_fails(self):
        """Proves D9 'Keys: name and description required, when_to_use optional; nothing else'."""
        for extra in ("license: MIT", "allowed-tools: Read", "tags: delivery", "Name: Merged", "when-to-use: Use it."):
            with self.subTest(extra=extra):
                self.assertFm(self.good(extra=[extra]), False)

    def test_a_repeated_key_fails(self):
        """Proves D9 'no repeats': name, description or when_to_use given twice fails."""
        cases = {"name": [GOOD_NAME], "description": [GOOD_DESC], "when_to_use": [GOOD_WTU, GOOD_WTU]}
        for key, extra in cases.items():
            with self.subTest(key=key):
                self.assertFm(self.good(extra=extra), False)

    def test_name_is_required(self):
        """Proves D9 'name and description required': a frontmatter without name fails."""
        self.assertFm(["---", GOOD_DESC, "---"], False)

    def test_description_is_required(self):
        """Proves D9 'name and description required': a frontmatter without description fails."""
        self.assertFm(["---", GOOD_NAME, "---"], False)

    # --- D10 YAML-safe values ---
    def test_block_scalar_values_fail(self):
        """Proves D10 and spec 'A > or | value ... is FAIL': a folded or literal description, with its lines, fails."""
        for indicator in (">", "|", ">-", "|+"):
            with self.subTest(indicator=indicator):
                self.assertFm(["---", GOOD_NAME, "description: " + indicator, "  Delivers changes in thin slices.", "---"], False)

    def test_a_continuation_line_fails(self):
        """Proves spec R7 'a continuation line is FAIL': an indented line after the description."""
        self.assertFm(self.good(extra=["  and a second line of the description"]), False)

    def test_a_colon_followed_by_a_space_inside_a_value_fails(self):
        """Proves D10 'no ': ' inside': in description and in when_to_use."""
        self.assertFm(self.good(desc="description: Use this skill: it delivers changes."), False)
        self.assertFm(self.good(extra=["when_to_use: Use this: it helps."]), False)

    def test_a_space_then_hash_inside_a_value_fails(self):
        """Proves D10 'no ' #' inside' (YAML reads it as a comment): in description and in when_to_use."""
        self.assertFm(self.good(desc="description: Delivers changes in slices #1 of many."), False)
        self.assertFm(self.good(extra=["when_to_use: Use it for thin slices # always."]), False)

    def test_colons_and_hashes_that_yaml_reads_as_text_pass(self):
        """Proves D10 boundary: ':' without a following space and '#' without a space before it are fine."""
        for desc in ("description: Delivers changes at 10:30 each day.", "description: Works with F#, C# and a#b names."):
            with self.subTest(desc=desc):
                self.assertFm(self.good(desc=desc), True)

    def test_a_value_starting_with_a_yaml_indicator_character_fails(self):
        """Proves D10 'not starting with any of - ? : , [ ] { } # & * ! | > ' " % @ or a backtick' for description
        and when_to_use."""
        for ch in "-?:,[]{}#&*!|>'\"%@`":
            value = ch + "abc and more words"
            with self.subTest(key="description", ch=ch):
                self.assertFm(self.good(desc="description: " + value), False)
            with self.subTest(key="when_to_use", ch=ch):
                self.assertFm(self.good(extra=["when_to_use: " + value]), False)

    def test_a_value_starting_with_a_plain_character_passes(self):
        """Proves D10 (the list is closed): a bracket, a digit, a letter, a plus, an equals sign or a dollar sign at the
        start are not indicators."""
        for start in ("(Use when", "1 step at a time", "Use when", "+plus one", "=equals one", "$dollar one"):
            with self.subTest(start=start):
                self.assertFm(self.good(desc="description: " + start + " a change touches files."), True)

    def test_a_quoted_value_fails_but_a_quote_inside_a_value_passes(self):
        """Proves D10 (quotes): a value that starts with a single or double quote fails; a quote in the middle is fine."""
        self.assertFm(self.good(desc='description: "Delivers changes in thin slices."'), False)
        self.assertFm(self.good(desc="description: 'Delivers changes in thin slices.'"), False)
        self.assertFm(self.good(name='name: "merged-incremental-delivery"'), False)
        self.assertFm(self.good(desc='description: Use the "thin slice" way to deliver changes.'), True)

    # --- D11 name ---
    def test_a_name_that_breaks_the_pattern_fails(self):
        """Proves D11 pattern ^[a-z][a-z0-9]*(-[a-z0-9]+)*$: digits first, uppercase, underscore, hyphen at an end,
        double hyphen, space and an empty name all fail (the folder name is set equal so only the pattern can fail)."""
        for name in ("123", "1abc", "Merged-Skill", "merged_skill", "-merged", "merged-", "merged--skill", "merged skill", ""):
            with self.subTest(name=name):
                res = self.assertFm(self.good(name="name: " + name), False, folder=name or "x")
                # '' and '-merged' also fail other R7 checks (empty value, YAML start), so the pattern's own message must be
                # there too (audit triage R1-15; the wording "lowercase letters" is the code's, mine).
                self.assertTrue(any("lowercase letters" in b for b in rule_block(res[1], "R7")), res[1])

    def test_a_name_of_64_characters_passes_and_65_fails(self):
        """Proves D11 'at most 64 characters'."""
        ok, too_long = "m" + "x" * 63, "m" + "x" * 64
        self.assertEqual((len(ok), len(too_long)), (64, 65))
        self.assertFm(self.good(name="name: " + ok), True, folder=ok)
        self.assertFm(self.good(name="name: " + too_long), False, folder=too_long)

    def test_the_name_incremental_implementation_fails(self):
        """Proves D11 and spec R7 'differs from incremental-implementation' (both originals' name); the folder name is
        set equal so only this rule can fail."""
        self.assertFm(self.good(name="name: incremental-implementation"), False, folder="incremental-implementation")

    def test_the_name_of_an_installed_skill_fails(self):
        """Proves D11 'is not the name of any installed skill in the pinned list' and the goal 'i dont want any
        redundant skills anymore': code-review, commit and verify are installed names; the folder name is set equal."""
        for name in ("code-review", "commit", "verify"):
            with self.subTest(name=name):
                self.assertIn(name, INSTALLED)
                self.assertFm(self.good(name="name: " + name), False, folder=name)

    def test_a_name_that_yaml_reads_as_a_special_word_fails(self):
        """Proves D35 'name must not be a YAML special word: null, true, false, yes, no, on, off, ~ (any letter case)'; the
        folder name is set equal so only this rule (or the pattern) can fail."""
        for name in ("null", "true", "false", "yes", "no", "on", "off", "~", "Null", "NULL", "True", "FALSE", "Yes", "NO", "On", "OFF"):
            with self.subTest(name=name):
                self.assertFm(self.good(name="name: " + name), False, folder=name)

    def test_a_name_that_only_starts_with_a_special_word_passes(self):
        """Proves D35 boundary: 'null-pointer-delivery' is not the word null, so it passes."""
        self.assertNotIn("null-pointer-delivery", INSTALLED)
        self.assertFm(self.good(name="name: null-pointer-delivery"), True, folder="null-pointer-delivery")

    def test_a_value_with_a_trailing_space_fails(self):
        """Proves D40 'a value with a trailing space ... fails': in description and in when_to_use."""
        self.assertFm(self.good(desc=GOOD_DESC + " "), False)
        self.assertFm(self.good(extra=[GOOD_WTU + " "]), False)

    def test_a_value_ending_in_a_colon_fails(self):
        """Proves D40 'a value ... ending in : fails': in description and in when_to_use."""
        self.assertFm(self.good(desc="description: Delivers changes in thin slices. Use when:"), False)
        self.assertFm(self.good(extra=["when_to_use: Use it when:"]), False)

    def test_key_order_is_free(self):
        """Proves D40 'key order is free': description, when_to_use, name in any order passes."""
        self.assertFm(["---", GOOD_DESC, GOOD_WTU, GOOD_NAME, "---"], True)
        self.assertFm(["---", GOOD_WTU, GOOD_DESC, GOOD_NAME, "---"], True)

    def test_a_name_that_is_not_the_folder_name_fails(self):
        """Proves D11 'equals --folder-name': a valid, unused name with a different folder name fails."""
        self.assertFm(self.good(), False, folder="some-other-folder")

    def test_a_name_equal_to_the_folder_name_passes(self):
        """Proves D11 'equals --folder-name' (control for the test above): a different valid, unused name passes."""
        self.assertFm(self.good(name="name: merged-thin-slice-delivery"), True, folder="merged-thin-slice-delivery")

    # --- D12 not empty ---
    def test_an_empty_description_fails(self):
        """Proves D12 'description ... not empty' (key, colon, one space, nothing)."""
        self.assertFm(self.good(desc="description: "), False)

    def test_an_empty_when_to_use_fails(self):
        """Proves D12 'if present, when_to_use ... not empty'."""
        self.assertFm(self.good(extra=["when_to_use: "]), False)

    def test_an_r7_failure_names_the_offending_line(self):
        """Proves D29: the FAIL R7 output names the offending frontmatter line (its number 3 or its text)."""
        res = self.assertFm(self.good(extra=["license: MIT"]), False)
        # The offending line is the 4th line of the merged file; both its number and its key are in the R7 block
        # (audit triage R1-14: the old check accepted any stray 4 or the word license anywhere in the output).
        self.assertTrue(any(re.match(r"line 4\b", b) and "license" in b for b in rule_block(res[1], "R7")), res[1])


# ------------------------------------------------------------------------------------------------------
# R8 length (D13: characters of the description value plus characters of the when_to_use value)
# ------------------------------------------------------------------------------------------------------
class R8Length(Cycle2Case):
    def lengths(self, d, w=None, desc_value=None):
        lines = ["---", GOOD_NAME, "description: " + (desc_value if desc_value is not None else value_of_length(d))]
        if w is not None:
            lines.append("when_to_use: " + value_of_length(w))
        return self.fm(lines + ["---"])

    def test_a_description_of_exactly_1536_characters_passes_r8(self):
        """Proves spec R8 / D13 boundary: 1536 passes, and only the value counts (the line is longer)."""
        self.assertRulePasses(self.lengths(1536), "R8")

    def test_a_description_of_1537_characters_fails_r8(self):
        """Proves spec R8 / D13 boundary: 1537 fails."""
        self.assertRuleFails(self.lengths(1537), "R8")

    def test_description_and_when_to_use_together_of_1536_pass_r8(self):
        """Proves D13 'plus': 700 + 836 = 1536 passes."""
        self.assertRulePasses(self.lengths(700, 836), "R8")

    def test_description_and_when_to_use_together_of_1537_fail_r8(self):
        """Proves D13 'plus': 700 + 837 = 1537 fails although each is under the cap alone."""
        self.assertRuleFails(self.lengths(700, 837), "R8")

    def test_a_one_character_description_with_a_long_when_to_use_counts_the_sum(self):
        """Proves D13: 1 + 1535 passes, 1 + 1536 fails (the sum, not the longer one)."""
        self.assertRulePasses(self.lengths(1, 1535), "R8")
        self.assertRuleFails(self.lengths(1, 1536), "R8")

    def test_length_is_counted_in_characters_not_bytes(self):
        """Proves D13 'characters': 1536 characters made of the 3-byte em dash pass; 1537 fail (mine: the em dash is one of
        the 13 allowed characters)."""
        self.assertRulePasses(self.lengths(0, desc_value="A" + "—" * 1535), "R8")
        self.assertRuleFails(self.lengths(0, desc_value="A" + "—" * 1536), "R8")

    def test_the_real_description_is_well_under_the_cap(self):
        """Proves spec R8 on real data: the sdlc-assist description (356 characters) passes."""
        self.assertRulePasses(self.run_edits(self.valid_edits()), "R8")


# ------------------------------------------------------------------------------------------------------
# R9 pointers (D14, D15)
# ------------------------------------------------------------------------------------------------------
class R9Pointers(Cycle2Case):
    def test_the_real_merge_passes_r9_and_keeps_the_line_with_a_slash_in_a_backtick_span(self):
        """Proves D14 on real data: sdlc-assist line 204 holds `./gradlew test` (a slash in a backtick span) and stays in
        the merged file because it is a whole line of an original; R9 passes."""
        self.assertIn("`./gradlew test`", BASE_LINES[203])
        self.assertRulePasses(self.run_edits(self.valid_edits()), "R9")

    def test_markdown_links_in_new_text_fail(self):
        """Proves D15 'any Markdown link [..](..)': inline link, image link, anchor link."""
        for line in ("See [the guide](guide) first.", "![logo](logo) is shown.", "Jump to [top](#top) now."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    def test_reference_links_in_new_text_fail(self):
        """Proves D15 'reference link [..]: ..'."""
        for line in ("[guide]: notes", "[1]: the-guide"):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    def test_an_autolink_in_new_text_fails(self):
        """Proves D15 'autolink <..>' and D36 'any <...> whose inside contains :, / or .': a colon, a slash or a dot inside
        the angle brackets fails."""
        for line in ("Mail <someone:here> now.", "See <a/b> for more.", "See <notes.md> for more.", "See <https://x.y> now."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    def test_angle_brackets_without_a_colon_slash_or_dot_inside_pass_r9(self):
        """Proves D36 boundary: <guide-file>, <T> and a 'less than ... greater than' sentence have none of : / . inside, so
        they are not autolinks."""
        for line in ("See <guide-file> for more.", "Use <T> as the type.", "If a < b and b > c then stop."):
            with self.subTest(line=line):
                self.assertRulePasses(self.insert([line]), "R9")

    def test_src_and_href_in_new_text_fail(self):
        """Proves D15 'src= or href='."""
        for line in ("Use src=logo here.", "Use href=page here."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    def test_urls_with_a_scheme_in_new_text_fail(self):
        """Proves D15 'any URL with a scheme (http, https, file, any word://)' and D41 'Web addresses fail R9 (D15 wins over the spec's earlier wording)'."""
        for line in ("See https://example.com now.", "See http://example.com now.", "See file:///tmp/notes now.",
                     "See ftp://host/data now.", "See custom://thing now.", "See vscode://open now."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    def test_backtick_spans_with_a_slash_or_backslash_in_new_text_fail(self):
        """Proves D15 'any backtick span containing / or \\', including a span with spaces."""
        for line in ("Run `src/main` now.", "Run `a\\b` now.", "Run `npm run a/b` now."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    def test_backtick_spans_ending_in_a_dot_and_one_to_five_letters_in_new_text_fail(self):
        """Proves D15 'ending in a dot plus 1-5 letters': a file name with 2, 4 and 5 letters after the dot, and 1."""
        for span in ("notes.md", "data.json", "x.abcde", "x.a"):
            with self.subTest(span=span):
                self.assertRuleFails(self.insert(["Open `%s` now." % span]), "R9")

    def test_look_alikes_that_the_rule_does_not_name_pass_r9(self):
        """Proves D15 boundaries (the list is closed): a six-letter ending, a dot plus digits, a plain command, 'and/or'
        outside backticks, a slash or at-sign not followed by a letter."""
        for line in ("Run `x.abcdef` now.", "Version `v1.2` is out.", "Run `npm test` now.", "Use this and/or that.",
                     "Take 1/2 of it now.", "Meet @ noon, a / b.", "Pick /2 or @5 now."):
            with self.subTest(line=line):
                self.assertRulePasses(self.insert([line]), "R9")

    def test_words_that_start_like_a_path_in_new_text_fail(self):
        """Proves D15 'any word starting with ./, ../, ~/, / or @ followed by a letter'."""
        for line in ("Run ./script now.", "Open ~/notes now.", "See /etc for it.", "Ask @agent now.", "Open ../notes now."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    def test_a_path_word_at_the_start_of_a_line_fails(self):
        """Proves D15: a path word is a word even at the start of the line."""
        for line in ("/etc is a folder.", "@agent is a name.", "./run is a script."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    def test_any_line_with_dot_dot_slash_fails_even_inside_other_text(self):
        """Proves D14 'no line contains ../' for new text in places D15 does not list."""
        for line in ("Go up with a/../b today.", "Climb ../ today."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    def test_a_line_with_dot_dot_slash_copied_verbatim_from_an_original_still_fails(self):
        """Proves D14 'plus one rule for every line': keeping sdlc-assist line 249 (the dead pointer
        `../../references/definition-of-done.md`) fails R9 although it is a whole line of an original."""
        e = self.valid_edits()
        e["edits"] = e["edits"][:1]
        self.assertIn("../", BASE_LINES[248])
        self.assertRuleFails(self.run_edits(e), "R9")

    def test_forms_in_lines_copied_verbatim_from_an_original_pass(self):
        """Proves D14 'R9 looks only at new text lines': sdlc-assist line 204 (a slash in a backtick span) inserted a
        second time is a whole line of an original, so it passes."""
        self.assertRulePasses(self.insert([BASE_LINES[203]]), "R9")

    def test_a_near_copy_of_an_original_line_is_new_text(self):
        """Proves D14 'lines not a whole line of either original': line 204 with one word changed is new text, and its
        `./gradlew test` span now fails."""
        e = self.valid_edits()
        e["edits"].insert(1, {"at": 204, "old": [BASE_LINES[203]], "new": [BASE_LINES[203].replace("still pass", "all pass")],
                              "reason": "Change one word in this checklist line."})
        self.assertNotEqual(e["edits"][1]["new"], e["edits"][1]["old"])
        self.assertRuleFails(self.run_edits(e), "R9")

    def test_a_form_in_the_frontmatter_new_text_fails(self):
        """Proves D14/D15 for the frontmatter lines too: a new description holding a URL fails R9."""
        e = self.fm_edits(["---", GOOD_NAME, "description: Delivers changes. See https://example.com for the details.", "---"])
        self.assertRuleFails(self.run_edits(e), "R9")

    def test_an_r9_failure_names_the_offending_text(self):
        """Proves D29: the FAIL R9 output names the offending line (its text or its merged-file line number)."""
        res = self.insert(["See https://example.com now."])
        self.assertRuleFails(res, "R9")
        # Both the merged-file line number (12) and the offending text, inside the R9 block (audit triage R1-17: the old
        # check accepted a stray 12 anywhere in the output).
        self.assertTrue(any(re.match(r"line 12\b", b) and "https://example.com" in b for b in rule_block(res[1], "R9")), res[1])


# ------------------------------------------------------------------------------------------------------
# R10 named skills (D16, D17)
# ------------------------------------------------------------------------------------------------------
class R10NamedSkills(Cycle2Case):
    def named(self, lines, extra):
        """Insert `lines` and set named_skills to the fixture's two plus `extra`."""
        return self.insert(lines, named=FIXTURE_NAMED + list(extra))

    def test_the_real_named_skills_are_the_two_of_d17(self):
        """Proves D17: from the frozen sdlc-assist file the set is `git-workflow-and-versioning` (backtick, line 41) and
        `test-driven-development` (prose, line 201), and the valid fixture names exactly those."""
        self.assertEqual(named_in(BASE_LINES), set(FIXTURE_NAMED))
        self.assertEqual(sorted(self.valid_edits()["named_skills"]), sorted(FIXTURE_NAMED))
        self.assertIn("`git-workflow-and-versioning`", BASE_LINES[40])
        self.assertIn("the test-driven-development skill's", BASE_LINES[200])
        self.assertRulePasses(self.run_edits(self.valid_edits()), "R10")

    def test_a_plain_word_after_a_slash_that_is_inside_a_word_does_not_count(self):
        """Proves D16 'right after a / that starts a word': sdlc-assist line 229 'test/verify' names no skill although
        test and verify are installed names, so the fixture (which omits them) passes."""
        self.assertEqual(BASE_LINES[228], "- Skipping the test/verify step to move faster")
        self.assertTrue({"test", "verify"} <= INSTALLED)
        self.assertRulePasses(self.run_edits(self.valid_edits()), "R10")

    def test_a_named_skill_missing_from_the_list_fails_r10(self):
        """Proves spec R10 'named_skills must equal that set': one of the two found names left out fails."""
        for keep in (["git-workflow-and-versioning"], ["test-driven-development"], []):
            with self.subTest(keep=keep):
                self.assertRuleFails(self.mutated(lambda e: e.__setitem__("named_skills", list(keep))), "R10")

    def test_an_extra_name_in_the_list_fails_r10(self):
        """Proves spec R10 'must equal': an installed skill that the text does not name fails when listed."""
        res = self.mutated(lambda e: e["named_skills"].append("code-review"))
        self.assertRuleFails(res, "R10")
        self.assertIn("code-review", res[1])

    def test_a_listed_name_that_is_not_an_installed_skill_fails_r10(self):
        """Proves spec R10 'must equal' (mine: this is a rule FAIL, exit 1, not bad input)."""
        self.assertRuleFails(self.mutated(lambda e: e["named_skills"].append("no-such-skill")), "R10")

    def test_the_order_of_named_skills_does_not_matter(self):
        """Proves spec R10 'that set': the same two names in the other order pass."""
        self.assertRulePasses(self.mutated(lambda e: e["named_skills"].reverse()), "R10")

    def test_each_form_of_naming_a_skill_counts(self):
        """Proves D16 forms: a whole backtick span (alone or among other spans), a name right after a slash at the start of
        a line, after a space or after an opening bracket and before a non-name character, and a name followed by ' skill'."""
        lines = ["Use `code-review` here.", "Use `npm test` or `code-review` here.", "/code-review now.",
                 "Then run /code-review now.", "Then (see /code-review) now.", "Run /code-review, then stop.",
                 "Run /code-review. Then stop.", "Run /code-review) now.", "Ask the code-review skill for help."]
        for line in lines:
            with self.subTest(line=line):
                self.assertIn("code-review", named_in([line]))
                self.assertRulePasses(self.named([line], ["code-review"]), "R10")
                self.assertRuleFails(self.named([line], []), "R10")

    def test_forms_that_do_not_count_as_naming_a_skill(self):
        """Proves D16 limits: a slash inside a word, a span with other text, other letter case, a longer name after the
        slash, a bare name in prose, a longer name inside backticks."""
        lines = ["Skipping the test/code-review step.", "Use x/code-review now.", "Use `code-review now` here.",
                 "Use `Code-Review` here.", "Ask the Code-Review skill now.", "Run /code-reviews now.",
                 "Run /code-review2 now.", "Use code-review alone here.", "Use `my-code-review` here.",
                 "Run [/code-review] now.", "Run {/code-review} now.",          # D16 names "(" only, no other bracket
                 "Ask the code-review skillX now.", "Ask the code-review skillsX now."]  # D42 widened: an uppercase letter after ' skill' too
        for line in lines:
            with self.subTest(line=line):
                self.assertNotIn("code-review", named_in([line]))
                self.assertRulePasses(self.named([line], []), "R10")

    def test_prose_forms_skill_skills_and_skills_with_apostrophe_count(self):
        """Proves D37: the name followed by ' skill', ' skill's' or ' skills', with a non-name character or the line start on
        its left (a space, an opening bracket, the start of the line)."""
        lines = ["Ask the code-review skill now.", "Ask the code-review skill's text.", "Ask the code-review skills now.",
                 "code-review skill is first.", "Ask (code-review skill) now."]
        for line in lines:
            with self.subTest(line=line):
                self.assertIn("code-review", named_in([line]))
                self.assertRulePasses(self.named([line], ["code-review"]), "R10")
                self.assertRuleFails(self.named([line], []), "R10")

    def test_prose_with_a_name_character_on_the_left_does_not_count(self):
        """Proves D37 left side: a name character just before the name ('my', a digit, a hyphen) means it is a different
        word, so the line names no skill."""
        for line in ("Ask the mycode-review skill now.", "Ask the 2code-review skill now.", "Ask the x-code-review skill now."):
            with self.subTest(line=line):
                self.assertNotIn("code-review", named_in([line]))
                self.assertRulePasses(self.named([line], []), "R10")

    def test_a_slash_name_at_the_end_of_a_line_counts(self):
        """Proves D38 'a name right after a word-starting / counts also at line end'."""
        for line in ("Then run /code-review", "/code-review"):
            with self.subTest(line=line):
                self.assertIn("code-review", named_in([line]))
                self.assertRulePasses(self.named([line], ["code-review"]), "R10")
                self.assertRuleFails(self.named([line], []), "R10")

    def test_a_slash_name_inside_backticks_counts(self):
        """Proves D38 '/name inside backticks counts'."""
        line = "Run `/code-review` now."
        self.assertIn("code-review", named_in([line]))
        self.assertRulePasses(self.named([line], ["code-review"]), "R10")
        self.assertRuleFails(self.named([line], []), "R10")

    def test_a_name_used_twice_is_one_entry(self):
        """Proves spec R10 'that set': two lines naming the same skill need one named_skills entry."""
        res = self.named(["Use `code-review` here.", "Use `code-review` again."], ["code-review"])
        self.assertRulePasses(res, "R10")

    def test_removing_the_only_line_that_names_a_skill_removes_it_from_the_set(self):
        """Proves D16/D17: with sdlc-assist line 41 replaced by text that names nothing, `git-workflow-and-versioning`
        is no longer named, so listing it fails and leaving it out passes."""
        def drop_line_41(e):
            e["edits"].insert(1, {"at": 41, "old": [BASE_LINES[40]], "reason": "Remove the line that named a skill.",
                                  "new": ["4. **Commit** -- save your progress with a descriptive message"]})
        self.assertRuleFails(self.mutated(drop_line_41), "R10")
        def drop_and_unlist(e):
            drop_line_41(e)
            e["named_skills"] = ["test-driven-development"]
        self.assertRulePasses(self.mutated(drop_and_unlist), "R10")

    def test_with_agent_protocols_as_base_only_the_backtick_name_is_found(self):
        """Proves D16 for the other base: agent-protocols names `git-workflow-and-versioning` (line 41) and not
        test-driven-development (no 'skill' prose in that file)."""
        self.assertEqual(named_in(AGENT_LINES), {"git-workflow-and-versioning"})
        def agent(named):
            e = {"base": "agent-protocols", "not_taken": [], "open": [], "named_skills": named,
                 "edits": [{"at": 2, "old": [AGENT_LINES[1]], "new": [GOOD_NAME], "reason": "Rename the merged skill to a fresh name."}]}
            return self.check(apply_edits(AGENT_LINES, e["edits"]), e)
        self.assertRulePasses(agent(["git-workflow-and-versioning"]), "R10")
        self.assertRuleFails(agent(FIXTURE_NAMED), "R10")


# ------------------------------------------------------------------------------------------------------
# The spec's real data cases (Testing strategy, "Real data") with every rule built: exit codes 0, 0, 1
# ------------------------------------------------------------------------------------------------------
class RealDataCases(Cycle2Case):
    def assertAllRulesPass(self, res):
        code, out = res
        self.assertEqual(code, 0, out)
        for rule in ALL_RULES:
            self.assertRuleLine(out, "PASS", rule)
            self.assertNoRuleLine(out, "FAIL", rule)
        self.assertNotIn("not built", out)
        self.assertNotIn("ERROR", out)

    def test_real_pass_sdlc_assist_with_rename_and_dead_pointer_removed_exits_0(self):
        """Proves "Merge one duplicate" and the goal "i dont want any redundant skills anymore": the spec's first real PASS
        (sdlc-assist base, rename, lines 246-249 removed, honest not_taken) exits 0 with PASS on R1-R10."""
        self.assertAllRulesPass(self.run_edits(self.valid_edits()))

    def test_real_pass_with_one_insert_that_keeps_an_agent_protocols_only_line_exits_0(self):
        """Proves the spec's second real PASS: the same plus one insert keeping an agent-protocols-only line (and that
        line no longer listed) exits 0 with PASS on R1-R10."""
        line = "After each increment, verify:"
        self.assertAllRulesPass(self.insert([line], at=201, drop_not_taken=[line]))

    def test_real_fail_sdlc_assist_copy_without_the_other_originals_lines_exits_1_with_fail_r4(self):
        """Proves the spec's real FAIL: a copy of the sdlc-assist original (renamed, dead pointer removed) that neither keeps
        nor lists agent-protocols' unique lines exits 1 with FAIL R4, and R1-R3 still pass."""
        res = self.mutated(lambda e: e.__setitem__("not_taken", []))
        self.assertEqual(res[0], 1, res[1])
        self.assertRuleFails(res, "R4")
        for rule in ("R1", "R2", "R3"):
            self.assertRuleLine(res[1], "PASS", rule)

    def test_real_fail_agent_protocols_copy_without_the_other_originals_lines_exits_1_with_fail_r4(self):
        """Proves the spec's real FAIL the other way round: a renamed copy of the agent-protocols original that neither
        keeps nor lists sdlc-assist's unique lines exits 1 with FAIL R4."""
        e = {"base": "agent-protocols", "not_taken": [], "named_skills": ["git-workflow-and-versioning"], "open": [],
             "edits": [{"at": 2, "old": [AGENT_LINES[1]], "new": [GOOD_NAME], "reason": "Rename the merged skill to a fresh name."}]}
        res = self.check(apply_edits(AGENT_LINES, e["edits"]), e)
        self.assertEqual(res[0], 1, res[1])
        self.assertRuleFails(res, "R4")


# ======================================================================================================
# Cycle 2 review gaps: tests that close the survivors the cycle-2 spec review found.
# Decisions: D9, D11, D14, D16, D40 (R7/R9/R10 forms), D42-D48 (added after the cycle-2 tests).
# ======================================================================================================
def rule_block(out, rule):
    """The detail lines (leading spaces removed) printed under 'FAIL <rule>' or 'PASS <rule>', up to the next rule line."""
    lines, grab, block = out.split("\n"), False, []
    for l in lines:
        if re.match(r"^(PASS|FAIL) R\d+\b", l):
            grab = bool(re.match(r"^(PASS|FAIL) %s\b" % rule, l))
            continue
        if grab and l.strip():
            block.append(l.strip())
    return block


class CycleTwoReviewGaps(Cycle2Case):
    def assertCapped(self, res, rule, more):
        """D46: the rule FAILs, shows exactly 20 entries and then the exact line '... <more> more not shown'."""
        self.assertRuleFails(res, rule)
        block = rule_block(res[1], rule)
        self.assertEqual(block[-1], "... %d more not shown" % more, "\n".join(block))
        self.assertEqual(len(block), 21, "20 entries and the marker expected:\n" + "\n".join(block))

    def timed(self, merged, e, limit=5.0, hard=90):
        """Run the check; return (code, out, seconds). A run past `hard` seconds is a failure, never an error."""
        m = self.write("merged.md", merged)
        ef = self.write("edits.json", self.edits_bytes(e))
        start = time.monotonic()
        try:
            proc = subprocess.run([sys.executable, "-I", SCRIPT, "--merged", m, "--folder-name", FOLDER, "--edits", ef],
                                  cwd=TOOLS, capture_output=True, timeout=hard)
        except subprocess.TimeoutExpired:
            self.fail("the check ran longer than %s seconds (D45 asks for under %s)" % (hard, limit))
        secs = time.monotonic() - start
        out = proc.stdout.decode("utf-8", "replace") + proc.stderr.decode("utf-8", "replace")
        self.assertLess(secs, limit, "D45: the check took %.1f seconds, the limit is %s. Output:\n%s" % (secs, limit, out[:500]))
        return proc.returncode, out, secs

    # --- D44: /name of an installed skill is a skill mention (R10), not a file path (R9) ---------------------
    def test_d44_a_slash_name_of_an_installed_skill_in_new_text_passes_r9_and_r10(self):
        """Proves D44: new text 'Then run /test-driven-development for each step.' passes R9 and R10 (the fixture's
        named_skills already lists test-driven-development)."""
        res = self.insert(["Then run /test-driven-development for each step."])
        self.assertRulePasses(res, "R9")
        self.assertRulePasses(res, "R10")

    def test_d44_a_slash_word_that_is_not_an_installed_skill_still_fails_r9(self):
        """Proves D44 limit: '/etc/passwd' and '/no-such-skill' are not installed skills, so they are still paths (R9)."""
        self.assertNotIn("no-such-skill", INSTALLED)
        for line in ("See /etc/passwd for it.", "Then run /no-such-skill now."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    # --- D42: ' skill' counts only when not followed by another letter -------------------------------------
    def test_d42_a_name_followed_by_skillful_does_not_count(self):
        """Proves D42: 'the code-review skillful helper' names no skill, so it needs no named_skills entry (R10 passes)."""
        for line in ("Ask the code-review skillful helper now.", "code-review skillfully now."):
            with self.subTest(line=line):
                self.assertNotIn("code-review", named_in([line]))
                self.assertRulePasses(self.named_fixture([line]), "R10")

    def test_d42_a_name_followed_by_skill_and_a_digit_or_a_hyphen_does_not_count(self):
        """Proves the review's rule (caller's words: 'skill2, skill-based do not count'); D42 itself only says 'not followed by
        another letter', so a digit and a hyphen after 'skill' are the review's addition (mine to confirm with Jackson)."""
        for line in ("Ask the code-review skill2 now.", "Ask the code-review skill-based helper now."):
            with self.subTest(line=line):
                self.assertNotIn("code-review", named_in([line]))
                self.assertRulePasses(self.named_fixture([line]), "R10")

    def named_fixture(self, lines):
        return self.insert(lines, named=FIXTURE_NAMED)

    # --- D43: R5 words ------------------------------------------------------------------------------------
    def test_d43_a_two_letter_hyphenated_word_counts_as_one_word(self):
        """Proves D43: 'a-b' is one word of two letters and counts, so 'a-b one two three four' is 5 words and passes."""
        self.assertRulePasses(R5Reasons.set_reason(self, ("edit", 0), "a-b one two three four"), "R5")

    def test_d43_a_word_with_two_hyphens_is_one_word(self):
        """Proves D39/D43: 'well-known-thing' is ONE word, so 'well-known-thing one two three' is 4 words and fails, and with
        one more word it passes."""
        self.assertRuleFails(R5Reasons.set_reason(self, ("edit", 0), "well-known-thing one two three"), "R5")
        self.assertRulePasses(R5Reasons.set_reason(self, ("edit", 0), "well-known-thing one two three four"), "R5")

    # --- D16: an opening bracket before the slash -----------------------------------------------------------
    def test_d16_a_slash_name_after_an_opening_bracket_counts(self):
        """Proves D16 'after a space or (': '(/code-review)' at the start of a line and inside a line names code-review (R10
        passes when listed, fails when not)."""
        for line in ("(/code-review) now.", "Run (/code-review) now.", "Run (/code-review, then stop)."):
            with self.subTest(line=line):
                self.assertIn("code-review", named_in([line]))
                self.assertRulePasses(self.insert([line], named=FIXTURE_NAMED + ["code-review"]), "R10")
                self.assertRuleFails(self.insert([line], named=FIXTURE_NAMED), "R10")

    # --- D14: lines copied from the OTHER original are not new text ------------------------------------------
    def agent_base_edits(self, insert_line):
        keep = [t for t in SDLC_ONLY if t != insert_line]
        return {"base": "agent-protocols", "named_skills": ["git-workflow-and-versioning"], "open": [],
                "edits": [{"at": 2, "old": [AGENT_LINES[1]], "new": [GOOD_NAME], "reason": "Rename the merged skill to a fresh name."},
                          {"at": len(AGENT_LINES) + 1, "old": [], "new": [insert_line], "reason": "Keep one line of the other original here."}],
                "not_taken": [{"text": t, "reason": "Keep the agent-protocols wording for this line."} for t in keep]}

    def test_d14_a_line_copied_verbatim_from_the_other_original_with_a_pointer_form_passes_r9(self):
        """Proves D14 'R9 looks only at new text (lines not a whole line of either original)': with base agent-protocols, the
        sdlc-assist-only line holding `./gradlew test` is kept whole; it is a whole line of the OTHER original, so R9 passes."""
        line = [t for t in SDLC_ONLY if "`./gradlew test`" in t][0]
        self.assertNotIn(line, AGENT_LINES)
        self.assertFalse(any("../" in l for l in AGENT_LINES))
        e = self.agent_base_edits(line)
        self.assertRulePasses(self.check(apply_edits(AGENT_LINES, e["edits"]), e), "R9")

    def test_d14_the_dot_dot_slash_rule_still_applies_to_a_line_copied_from_the_other_original(self):
        """Proves D14 'plus one rule for every line': the sdlc-assist-only line with `../../references/definition-of-done.md`,
        kept whole in an agent-protocols merge, still fails R9."""
        line = [t for t in SDLC_ONLY if "../" in t][0]
        e = self.agent_base_edits(line)
        self.assertRuleFails(self.check(apply_edits(AGENT_LINES, e["edits"]), e), "R9")

    # --- D9 / D40: exactly one space after the colon, in every key -------------------------------------------
    def test_d9_two_spaces_after_the_colon_in_description_or_when_to_use_fail_r7(self):
        """Proves D9 'exactly one space' and D40 for description and for when_to_use (the existing test covers name only)."""
        # Control, once: the same frontmatter with one space passes (audit triage R1-20: this was re-run inside the loop).
        self.assertRulePasses(self.fm(["---", GOOD_NAME, GOOD_DESC, GOOD_WTU, "---"]), "R7")
        for label, lines in (("description", ["---", GOOD_NAME, GOOD_DESC.replace(": ", ":  ", 1), "---"]),
                             ("when_to_use", ["---", GOOD_NAME, GOOD_DESC, GOOD_WTU.replace(": ", ":  ", 1), "---"])):
            with self.subTest(key=label):
                self.assertRuleFails(self.fm(lines), "R7")

    # --- D11: lowercase from the first character ----------------------------------------------------------------
    def test_d11_an_uppercase_letter_anywhere_in_the_name_fails_r7(self):
        """Proves D11 pattern ^[a-z][a-z0-9]*(-[a-z0-9]+)*$ ('lowercase'): 'Merged-skill' and 'Mskill' (only the first
        letter is uppercase) and 'mERGED-skill' (lowercase first letter, uppercase after it) all fail; folder set equal, and
        the pattern's own message must be in the R7 block (audit triage R1-21)."""
        for name in ("Merged-skill", "Mskill", "mERGED-skill"):
            with self.subTest(name=name):
                res = self.fm(["---", "name: " + name, GOOD_DESC, "---"], folder=name)
                self.assertRuleFails(res, "R7")
                self.assertTrue(any("lowercase letters" in b for b in rule_block(res[1], "R7")), res[1])

    # --- D46: every failure list is cut at 20 with the exact count -----------------------------------------------
    def test_d46_r4_cannot_pass_20_entries_with_the_pinned_originals(self):
        """Fixture fact for D46/R4 (mine): only 8 (sdlc base) or 13 (agent base) lines are only in the other original, so
        an R4 list cannot pass 20 with these two files. Proves the 13-line list is complete and not cut."""
        self.assertEqual(len([l for l in AGENT_LINES if l and l not in BASE_LINES]), 8)
        s = [l for l in BASE_LINES if l and l not in AGENT_LINES]
        self.assertEqual(len(s), 13)
        e = {"base": "agent-protocols", "named_skills": ["git-workflow-and-versioning"], "open": [], "not_taken": [],
             "edits": [{"at": 2, "old": [AGENT_LINES[1]], "new": [GOOD_NAME], "reason": "Rename the merged skill to a fresh name."}]}
        res = self.check(apply_edits(AGENT_LINES, e["edits"]), e)
        self.assertRuleFails(res, "R4")
        block = rule_block(res[1], "R4")
        self.assertEqual(len(block), 13, block)
        self.assertFalse(any("more not shown" in b for b in block))

    def test_d46_r5_list_over_20_ends_with_the_exact_count(self):
        """Proves D46 for R5: 25 edits with a 2-word reason give 25 failures, 20 shown, then '... 5 more not shown'."""
        e = self.valid_edits()
        e["edits"] += [{"at": 20 + i, "old": [], "new": ["Added line number %d here." % i], "reason": "Too short"} for i in range(25)]
        e["edits"].sort(key=lambda x: x["at"])
        self.assertCapped(self.run_edits(e), "R5", 5)

    def test_d46_r6_list_over_20_ends_with_the_exact_count(self):
        """Proves D46 for R6 (extra to the review's list, mine): 25 open questions give 25 entries, 20 shown, then '... 5 more'."""
        res = self.mutated(lambda e: e.__setitem__("open", ["Question number %d for Jackson?" % i for i in range(25)]))
        self.assertCapped(res, "R6", 5)

    def test_d46_r7_list_over_20_ends_with_the_exact_count(self):
        """Proves D46 for R7: 25 keys that are not allowed give 25 problems, 20 shown, then '... 5 more not shown'."""
        lines = ["---", GOOD_NAME, GOOD_DESC] + ["extra%d: some value here" % i for i in range(25)] + ["---"]
        self.assertCapped(self.fm(lines), "R7", 5)

    def test_d46_r9_list_over_20_ends_with_the_exact_count(self):
        """Proves D46 for R9: 25 new-text lines with a URL give 25 failures, 20 shown, then '... 5 more not shown'."""
        self.assertCapped(self.insert(["See https://example.com/%d now." % i for i in range(25)]), "R9", 5)

    def test_d46_r9_exactly_20_failures_are_all_shown_and_21_shows_one_more(self):
        """Proves D30/D46 boundary: 20 failures print no 'more not shown' line; 21 print '... 1 more not shown'."""
        res = self.insert(["See https://example.com/%d now." % i for i in range(20)])
        self.assertRuleFails(res, "R9")
        block = rule_block(res[1], "R9")
        self.assertEqual(len(block), 20, block)
        self.assertFalse(any("more not shown" in b for b in block))
        self.assertCapped(self.insert(["See https://example.com/%d now." % i for i in range(21)]), "R9", 1)

    def usable_names(self, count):
        merged_found = named_in(lines_of(self.valid_merged()))
        names = [n for n in sorted(INSTALLED) if re.match(r"^[a-z][a-z0-9-]*$", n) and n not in merged_found and n not in FIXTURE_NAMED]
        return names[:count]

    def test_d46_r10_extra_names_over_20_end_with_the_exact_count(self):
        """Proves D46 for R10: 25 listed names the text does not name give 25 failures, 20 shown, then '... 5 more not shown'."""
        extra = self.usable_names(25)
        self.assertEqual(len(extra), 25)
        self.assertCapped(self.mutated(lambda e: e["named_skills"].extend(extra)), "R10", 5)

    def test_d46_r10_missing_names_over_20_end_with_the_exact_count(self):
        """Proves D46 for R10: 25 skills named in new text and not listed give 25 failures, 20 shown, then '... 5 more'."""
        names = self.usable_names(25)
        res = self.insert(["Use `%s` here." % n for n in names], named=FIXTURE_NAMED)
        self.assertCapped(res, "R10", 5)

    # --- D47: a failure names the offending text -------------------------------------------------------------
    def test_d47_r7_names_the_bad_key(self):
        """Proves D47: the R7 failure for a key that is not allowed prints that key."""
        res = self.fm(self.good_fm(extra=["zzlicense: MIT"]))
        self.assertRuleFails(res, "R7")
        self.assertTrue(any("zzlicense" in b for b in rule_block(res[1], "R7")), res[1])

    def test_d47_r7_names_the_bad_value(self):
        """Proves D47: the R7 failure for a bad value prints that value (a YAML-start, a ': ' inside, a trailing colon), and for a
        bad name the name itself."""
        cases = {"[qqq and more words": "description: [qqq and more words",
                 "Use qqq: it helps": "description: Use qqq: it helps",
                 "ending with qqq:": "description: ending with qqq:"}
        for shown, line in cases.items():
            with self.subTest(value=shown):
                res = self.fm(self.good_fm(desc=line))
                self.assertRuleFails(res, "R7")
                self.assertTrue(any(shown in b for b in rule_block(res[1], "R7")), res[1])
        res = self.fm(["---", "name: Qqq-name", GOOD_DESC, "---"], folder="Qqq-name")
        self.assertRuleFails(res, "R7")
        self.assertTrue(any("Qqq-name" in b for b in rule_block(res[1], "R7")), res[1])

    def test_d47_r7_names_an_installed_skill_used_as_the_name(self):
        """Proves D47: the R7 failure for a name that is an installed skill prints that name (folder set equal)."""
        res = self.fm(self.good_fm(name="name: code-review"), folder="code-review")
        self.assertRuleFails(res, "R7")
        self.assertTrue(any("installed" in b and "code-review" in b for b in rule_block(res[1], "R7")), res[1])

    def test_d47_r7_names_the_name_and_the_folder_when_they_differ(self):
        """Proves D47: the R7 failure for a name that is not the folder name prints both."""
        res = self.fm(self.good_fm(), folder="some-other-folder")
        self.assertRuleFails(res, "R7")
        block = " ".join(rule_block(res[1], "R7"))
        self.assertIn("merged-incremental-delivery", block)
        self.assertIn("some-other-folder", block)

    def good_fm(self, name=GOOD_NAME, desc=GOOD_DESC, extra=()):
        return ["---", name, desc] + list(extra) + ["---"]

    def test_d47_r8_shows_both_lengths(self):
        """Proves D47: R8 over the cap prints the description length (1111) and the when_to_use length (777), not only the sum."""
        lines = ["---", GOOD_NAME, "description: " + value_of_length(1111), "when_to_use: " + value_of_length(777), "---"]
        res = self.fm(lines)
        self.assertRuleFails(res, "R8")
        block = " ".join(rule_block(res[1], "R8"))
        self.assertRegex(block, r"\b1111\b")
        self.assertRegex(block, r"\b777\b")

    def test_d48_r8_without_a_description_fails_with_cannot_measure(self):
        """Proves D48: no readable description fails R8 with 'cannot measure' (R7 fails it too)."""
        res = self.fm(["---", GOOD_NAME, "---"])
        self.assertRuleFails(res, "R8")
        self.assertTrue(any("cannot measure" in b for b in rule_block(res[1], "R8")), res[1])
        self.assertRuleFails(res, "R7")

    def test_d47_r10_names_the_missing_and_the_extra_skill(self):
        """Proves D47: R10 prints each skill the text names but the list leaves out, and each listed skill the text does not name."""
        res = self.mutated(lambda e: e.__setitem__("named_skills", []))
        self.assertRuleFails(res, "R10")
        block = " ".join(rule_block(res[1], "R10"))
        for n in FIXTURE_NAMED:
            self.assertIn(n, block)
        res = self.mutated(lambda e: e["named_skills"].append("code-review"))
        self.assertRuleFails(res, "R10")
        self.assertIn("code-review", " ".join(rule_block(res[1], "R10")))

    # --- D45: long lines and big files are fast ---------------------------------------------------------------------
    def test_d45_a_100000_character_line_fails_r9_and_the_run_is_fast(self):
        """Proves D45: one 100,000-character new-text line fails R9 (a line over 2,000 characters) in under 5 seconds."""
        e = self.valid_edits()
        e["edits"].append({"at": 12, "old": [], "new": ["x" * 100000], "reason": "Add one very long line before the heading."})
        e["edits"].sort(key=lambda x: x["at"])
        code, out, secs = self.timed(apply_edits(BASE_LINES, e["edits"]), e)
        self.assertEqual(code, 1, out[:500])
        self.assertRuleLine(out, "FAIL", "R9")

    def test_d45_a_100000_character_line_that_is_slow_for_the_patterns_is_fast(self):
        """Proves D45 'before any pattern runs': 100,000 opening brackets (slow for a link pattern that scans on) fail R9 in
        under 5 seconds."""
        e = self.valid_edits()
        e["edits"].append({"at": 12, "old": [], "new": ["[" * 100000], "reason": "Add one very long line before the heading."})
        e["edits"].sort(key=lambda x: x["at"])
        code, out, secs = self.timed(apply_edits(BASE_LINES, e["edits"]), e)
        self.assertEqual(code, 1, out[:500])
        self.assertRuleLine(out, "FAIL", "R9")

    def test_d45_the_line_length_limit_is_2000_characters(self):
        """Proves D45 boundary 'longer than 2,000': a 2,000-character new-text line passes R9, 2,001 fails."""
        self.assertRulePasses(self.insert(["x" * 2000]), "R9")
        self.assertRuleFails(self.insert(["x" * 2001]), "R9")

    def test_d45_a_2000_line_file_with_many_skill_and_slash_words_is_fast(self):
        """Proves D45: a merged file of 2,000 added lines, each with 20 ' skill' words and 20 '/' words, finishes in under 5
        seconds with a normal result (exit 0 or 1, never 2)."""
        e = self.valid_edits()
        e["edits"].append({"at": 12, "old": [], "new": ["x/y skill " * 20 for _ in range(2000)],
                           "reason": "Add many lines before the heading for the speed test."})
        e["edits"].sort(key=lambda x: x["at"])
        code, out, secs = self.timed(apply_edits(BASE_LINES, e["edits"]), e)
        self.assertIn(code, (0, 1), out[:500])
        self.assertNotIn("ERROR", out[:2000])
        # The rules really ran on the big file (audit triage R1-22): every rule is printed and the 2,000 added lines
        # are exactly the rebuild, so R2 passes.
        for rule in ALL_RULES:
            self.assertRegex(out, r"(?m)^(PASS|FAIL) %s\b" % rule)
        self.assertRuleLine(out, "PASS", "R2")


# ------------------------------------------------------------------------------------------------------
# Review additions: each test pins one decision the earlier tests left open (found by mutating check_merge.py).
# ------------------------------------------------------------------------------------------------------
class ReviewAdditions(Cycle2Case):
    def test_x1_a_backticked_slash_name_that_is_installed_passes_r9_and_r10(self):
        """Proves D44: `/git-workflow-and-versioning` in backticks names an installed skill, so it is not a path (R9) and
        counts as a named skill (R10)."""
        res = self.insert(["Then run `/git-workflow-and-versioning` first."])
        self.assertRulePasses(res, "R9")
        self.assertRulePasses(res, "R10")

    def test_x2_a_bare_slash_name_with_hyphens_is_read_whole_and_passes_r9(self):
        """Proves D44: in /git-workflow-and-versioning the whole hyphenated name is matched, not just 'git' (which is not
        installed), so R9 and R10 pass."""
        self.assertNotIn("git", INSTALLED)
        res = self.insert(["Then run /git-workflow-and-versioning first."])
        self.assertRulePasses(res, "R9")
        self.assertRulePasses(res, "R10")

    def test_x3_an_indented_reference_link_fails_r9(self):
        """Proves D15: a reference link '[id]: notes' still counts as a pointer when it is indented."""
        self.assertRuleFails(self.insert(["  [id]: notes"]), "R9")

    def test_x4_file_scheme_without_slashes_fails_r9(self):
        """Proves D15: 'file:notes' is a pointer even without '//' after the scheme."""
        self.assertRuleFails(self.insert(["See file:notes now."]), "R9")

    def test_x5_a_path_start_after_a_bracket_or_with_a_capital_fails_r9(self):
        """Proves D15: a path start counts after '(' and before a capital letter, and '~/' and '@' count as path starts."""
        for line in ("See (./notes) now.", "See ./README now.", "See ~/Notes now.", "Ask @Alice now."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    def test_x6_a_dot_slash_before_an_installed_name_still_fails_r9(self):
        """Proves D44 limit: only a bare '/name' is a skill name; './name', '~/name' and '@name' are paths even when the name
        is installed."""
        for line in ("See ./code-review now.", "See ~/code-review now.", "See @code-review now."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line]), "R9")

    def test_x7_the_exit_2_message_prints_non_ascii_as_code_points(self):
        """Proves D24: an exit-2 error message shows a non-ASCII character as <U+2502>, never as the character itself."""
        text = "\u2502   Implement \u2500\u2500\u2192 Test \u2500\u2500\u2192 Verify \u2500\u2500\u2510  \u2502"
        self.assertIn(text, BASE_LINES)
        e = self.valid_edits()
        e["not_taken"].append({"text": text, "reason": "Keep the base wording for this line."})
        code, out = self.check(self.valid_merged(), e)
        self.assertEqual(code, 2)
        self.assertIn("<U+2502>", out)
        self.assertNotIn("\u2502", out)

    def test_x8_an_r4_failure_names_the_right_line_number_of_the_other_original(self):
        """Proves D29: the R4 message counts the other original's lines from 1."""
        text = "- [ ] Linting passes (`npm run lint`)"
        n = AGENT_LINES.index(text) + 1
        res = self.mutated(lambda e: e.__setitem__("not_taken", [x for x in e["not_taken"] if x["text"] != text]))
        self.assertIn("line %d of the other original" % n, res[1])

    def test_x9_a_frontmatter_failure_names_the_right_line_number(self):
        """Proves D29: the frontmatter message counts lines from 1 ('line 3' for the third line)."""
        res = self.fm(["---", "name: " + FOLDER, "bad line", "description: A fine description.", "---"])
        self.assertIn("line 3 is not 'key: value'", res[1])

    def test_x10_an_edits_file_string_label_counts_edits_from_1(self):
        """Proves D29: a bad character in the first edit is reported as 'edit 1 new', not 'edit 0 new'."""
        e = self.valid_edits()
        e["edits"][0]["new"][0] += "\t"
        res = self.check(apply_edits(BASE_LINES, e["edits"]), e)
        self.assertIn("edit 1 new", res[1])

    def test_x11_an_unexpected_failure_is_exit_2_with_an_error_line(self):
        """Proves D2 (fail closed): if the checker itself breaks, main() prints ERROR and returns 2, never 0 or 1."""
        sys.path.insert(0, TOOLS)
        try:
            import check_merge
        finally:
            sys.path.remove(TOOLS)
        buf = io.StringIO()
        with mock.patch.object(check_merge, "run", side_effect=ZeroDivisionError), contextlib.redirect_stdout(buf):
            code = check_merge.main()
        self.assertEqual(code, 2)
        self.assertIn("ERROR", buf.getvalue())


# ------------------------------------------------------------------------------------------------------
# Audit triage 2026-11-05 (prep/train-2/audit-triage-2026-11-05.md). Each test below was written to FAIL on the
# check_merge.py of that date (ef20f31e...) unless its docstring says it is a control. They are the specification the
# next code change must meet; (mine) marks wording or numbers the decisions do not give.
# ------------------------------------------------------------------------------------------------------
class AuditHardening(Cycle2Case):
    # --- R1-49 (D16, D37, D44): installed names are not only [a-z0-9-] ------------------------------------------------
    def test_r1_49_d37_a_capitalised_installed_name_followed_by_skill_counts_as_named(self):
        """Proves D16/D37 (audit triage R1-49): 'Architecture' is an installed skill name (case-sensitive), and 'the
        Architecture skill' names it, so R10 fails when named_skills leaves it out and passes when it lists it. The code reads
        only [a-z0-9-] before ' skill', so it never sees the name. (Names with spaces or symbols, such as 'API Design', are
        not tested: D16 does not say what a non-name character is next to them.)"""
        line = "Ask the Architecture skill for help."
        self.assertIn("Architecture", INSTALLED)
        self.assertIn("Architecture", named_in([line]))
        self.assertRuleFails(self.insert([line], named=FIXTURE_NAMED), "R10")
        self.assertRulePasses(self.insert([line], named=FIXTURE_NAMED + ["Architecture"]), "R10")

    def test_r1_49_d16_d44_a_capitalised_installed_name_after_a_slash_is_a_skill_mention(self):
        """Proves D16 and D44 (audit triage R1-49): '/Architecture' names the installed skill 'Architecture', so R10 counts it
        and R9 does not flag it as a path. The code reads only [a-z0-9-] after the slash, so R10 misses it and R9 flags it."""
        line = "Then run /Architecture for help."
        self.assertIn("Architecture", named_in([line]))
        res = self.insert([line], named=FIXTURE_NAMED + ["Architecture"])
        self.assertRulePasses(res, "R9")
        self.assertRulePasses(res, "R10")
        self.assertRuleFails(self.insert([line], named=FIXTURE_NAMED), "R10")

    # --- R1-71 (D2, D29): a merged file without a final line feed -----------------------------------------------------
    def test_r1_71_a_merged_file_without_a_final_line_feed_is_read_whole_by_the_other_rules(self):
        """Proves D2/D29 (audit triage R1-71, mine: R4-R10 judge the text as written). The merged file lacks its final line
        feed, so R2 fails (existing test); the last line '... `code-review`' still names code-review, so R10 passes and no
        rule reports a character that is in the file as missing. The code cuts the last character of the last line before
        R4-R10 read it, so R10 fails on a lost closing backtick."""
        e = self.valid_edits()
        e["edits"].append({"at": 250, "old": [], "new": ["Then use `code-review`"], "reason": "Add one last line naming a skill here."})
        e["named_skills"] = FIXTURE_NAMED + ["code-review"]
        merged = apply_edits(BASE_LINES, e["edits"])
        self.assertRulePasses(self.check(merged, e), "R10")                       # control: with the final line feed
        res = self.check(merged.rstrip("\n"), e)
        self.assertRuleFails(res, "R2")
        self.assertRulePasses(res, "R10")

    # --- R1-65 (D30, D46): R2 cuts its list silently --------------------------------------------------------------
    def test_r1_65_d46_r2_with_many_differing_lines_says_how_many_are_not_shown(self):
        """Proves D30/D46 (audit triage R1-65): 40 merged lines differ from the rebuild, R2 shows only some of them, so its
        list must end with '... N more not shown'. Shown differences plus N must come to 40 (mine: within 1, because the
        decisions do not say whether the 'merged file has N lines' line is an entry). The code cuts at 5 and prints no
        marker."""
        lines = lines_of(self.valid_merged())
        for i in range(60, 100):
            lines[i] += " X"
        res = self.check("".join(l + "\n" for l in lines), self.valid_edits())
        self.assertRuleFails(res, "R2")
        block = rule_block(res[1], "R2")
        marker = re.match(r"^\.\.\. (\d+) more not shown$", block[-1])
        self.assertTrue(marker, "no '... N more not shown' line at the end of the R2 block:\n" + "\n".join(block))
        shown = len([b for b in block if re.match(r"line \d+:", b)])
        self.assertLessEqual(abs(shown + int(marker.group(1)) - 40), 1, "\n".join(block))

    # --- R1-23 (D29): R2 names the wrong line and counts ----------------------------------------------------------------
    def test_r1_23_d29_r2_names_the_line_that_differs_and_counts_lines_right(self):
        """Proves D29 (audit triage R1-23): a merged file with one extra blank line at the end has one more line than the
        rebuild; R2 must name that line by its number (K) and not a line past the end of the file. The code numbers it K+1.
        The two counts in the 'merged file has N lines, rebuild has M lines' line must be K and K-1 (mine: the line is the
        code's wording; the decisions give no counts)."""
        rebuilt_lines = len(lines_of(self.valid_merged()))
        k = rebuilt_lines + 1
        res = self.check(self.valid_merged() + "\n", self.valid_edits())
        self.assertRuleFails(res, "R2")
        block = rule_block(res[1], "R2")
        self.assertTrue(any(re.match(r"line %d:" % k, b) for b in block), "\n".join(block))
        self.assertFalse(any(re.match(r"line %d:" % (k + 1), b) for b in block), "\n".join(block))
        counts = [re.search(r"merged file has (\d+) lines, rebuild has (\d+) lines", b) for b in block]
        counts = [c for c in counts if c]
        self.assertTrue(counts, "\n".join(block))
        self.assertEqual((int(counts[0].group(1)), int(counts[0].group(2))), (k, rebuilt_lines))

    # --- D50 (was R1-64): a real R1 breach stays exit 2 even when another string holds a bad character ----------------
    def test_d50_a_real_r1_breach_plus_an_unrelated_bad_character_stays_exit_2_error_r1(self):
        """Proves D50: out-of-order edits (a real R1 breach, edit 2 at 50 after edit 1 at 100) stay exit 2 `ERROR R1`, naming
        edit 2 and its at (D33), when a different string holds a disallowed character: a tab in an edit reason, a zero-width
        space in a new line, a named_skills entry, an open entry, a not_taken reason. No FAIL R3 line is printed instead.
        The code now returns exit 1 and a lone FAIL R3."""
        spots = {
            "edit reason": lambda e: e["edits"][0].__setitem__("reason", "Change line\tone for the test of the rebuild."),
            "edit new": lambda e: e["edits"][0].__setitem__("new", ["Changed line\u200Bone."]),
            "named_skills": lambda e: e["named_skills"].__setitem__(0, e["named_skills"][0] + "\u200B"),
            "open": lambda e: e.__setitem__("open", ["Ask Jackson\u200B which name he wants."]),
            "not_taken reason": lambda e: e["not_taken"][0].__setitem__("reason", "Keep the sdlc-assist\twording for this line."),
        }
        for label, mutate in spots.items():
            with self.subTest(spot=label):
                e = self.valid_edits()
                e["edits"] = [base_edit(100, 1, ["Changed line one."]), base_edit(50, 1, ["Changed line two."])]
                mutate(e)
                code, out = self.check(read_text(SDLC_ORIGINAL), e)
                self.assertEqual(code, 2, out)
                self.assertRegex(out, r"(?m)^ERROR R1: ")
                line = [l for l in out.splitlines() if l.startswith("ERROR R1")][0]
                self.assertRegex(line, r"edit 2\b")
                self.assertRegex(line, r"\b50\b")
                self.assertNoRuleLine(out, "FAIL", "R3")
                self.assertNotRegex(out, r"(?m)^PASS R")

    def test_d50_control_a_bad_character_that_causes_the_r1_breach_is_fail_r3_exit_1(self):
        """Proves D50 second half ('R3 wins only when the R1 breach is caused by that character'): an `old` line holding a
        zero-width space no longer equals the base, the breach is caused by the character, so the result is FAIL R3, exit 1.
        Control: passes on the current code."""
        e = self.valid_edits()
        e["edits"][0]["old"] = ["name: incremental\u200B-implementation"]
        code, out = self.check(self.valid_merged(), e)
        self.assertEqual(code, 1, out)
        self.assertRuleLine(out, "FAIL", "R3")
        self.assertNotIn("ERROR", out)

    # --- D53: a bare /name/... or /name.ext is a path; /name before a non-path character is a skill mention ---------
    def test_d53_a_bare_slash_name_followed_by_a_path_or_file_extension_fails_r9(self):
        """Proves D53: in new text '/code-review/notes' and '/code-review.md' fail R9 although code-review is an installed
        skill (listed in named_skills, so only R9 is under test). The code reads only the run of name characters after the
        slash and so lets both through."""
        self.assertIn("code-review", INSTALLED)
        for line in ("Open /code-review/notes now.", "Open /code-review.md now.", "See /code-review/references/a.txt now.",
                     "/code-review/notes is the place.", "Open (/code-review.md) now."):
            with self.subTest(line=line):
                self.assertRuleFails(self.insert([line], named=FIXTURE_NAMED + ["code-review"]), "R9")

    def test_d53_control_a_slash_name_before_a_non_path_character_still_passes_r9_and_r10(self):
        """Proves D53 second half and D44: '/code-review' followed by a space, a full stop (then a space or the line end), the
        line end, a comma or a closing bracket is a skill mention: R9 passes and R10 counts it. Control: passes on the current
        code, so a fix for the test above cannot break it."""
        for line in ("Open /code-review now.", "Run /code-review. Then stop.", "Then run /code-review.", "Then run /code-review",
                     "Run /code-review, then stop.", "Then (see /code-review) now."):
            with self.subTest(line=line):
                res = self.insert([line], named=FIXTURE_NAMED + ["code-review"])
                self.assertRulePasses(res, "R9")
                self.assertRulePasses(res, "R10")


if __name__ == "__main__":
    unittest.main()
