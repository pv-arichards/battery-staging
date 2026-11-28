"""Tests for what Jackson asked (2026-11-02, "yes and yes"): the collector reads only logs that changed since
the last run, keeps the same messages, and catches every kind of his message."""
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harvest_his_words as h  # noqa: E402


def line(**d):
    return json.dumps(d) + "\n"


class HarvestTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.logs = os.path.join(self.dir, "logs", "proj")
        os.makedirs(self.logs)
        self.out = os.path.join(self.dir, "words.md")
        self.a = os.path.join(self.logs, "a.jsonl")
        with open(self.a, "w") as f:
            f.write(line(type="user", timestamp="2026-11-01T10:00", message={"role": "user", "content": "typed message"}))
            f.write(line(type="attachment", timestamp="2026-11-01T10:01",
                         attachment={"type": "queued_command", "prompt": "said while working", "origin": {"kind": "human"}}))
            f.write(line(type="user", timestamp="2026-11-01T10:02", toolUseResult={"answers": {"Q?": "yes"}}))
            f.write(line(type="user", timestamp="2026-11-01T10:03", message={"role": "user", "content":
                         "<artifact-view-context artifact=\"x\">{}</artifact-view-context>\nwith page data"}))
            f.write(line(type="user", timestamp="2026-11-01T10:04", message={"role": "user", "content": "<system-reminder>not his</system-reminder>"}))
            f.write(line(type="assistant", timestamp="2026-11-01T10:05", message={"role": "assistant", "content": "not his"}))

    def run_harvest(self):
        return h.harvest(self.out, [os.path.join(self.dir, "logs", "*")])

    def test_catches_every_kind_of_his_message(self):
        n, _, _ = self.run_harvest()
        text = open(self.out).read()
        for want in ("typed message", "said while working", "Q? -> yes", "with page data"):
            self.assertIn(want, text)
        self.assertNotIn("not his", text)
        self.assertEqual(n, 4)

    def test_second_run_reads_only_changed_logs_and_keeps_the_same_file(self):
        self.run_harvest()
        first = open(self.out).read()
        _, read, total = self.run_harvest()
        self.assertEqual(read, 0, "an unchanged log was read again")
        self.assertEqual(open(self.out).read(), first)
        b = os.path.join(self.logs, "b.jsonl")
        time.sleep(0.01)
        with open(b, "w") as f:
            f.write(line(type="user", timestamp="2026-11-02T09:00", message={"role": "user", "content": "new message"}))
        n, read, total = self.run_harvest()
        self.assertEqual((read, total, n), (1, 2, 5))
        self.assertIn("new message", open(self.out).read())


REJECT = ("The user doesn't want to proceed with this tool use. The tool use was rejected (eg. if it was a file "
          "edit, the new_string was NOT written to the file). To tell you how to proceed, the user said:\n")


class WordsCollectorTests(unittest.TestCase):
    """Task from the bat-code-review-workflow build (2026-11-05): keep repeated messages, full times, replies given
    as plan-rejection feedback, and one JSON line per message. Each test names the ask it proves."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.logs = os.path.join(self.dir, "logs", "proj")
        os.makedirs(self.logs)
        self.out = os.path.join(self.dir, "words.md")
        self.glob = [os.path.join(self.dir, "logs", "*")]

    def write_log(self, name, *lines):
        path = os.path.join(self.logs, name)
        with open(path, "w") as f:
            for d in lines:
                f.write(line(**d))
        return path

    @staticmethod
    def typed(ts, text):
        return dict(type="user", timestamp=ts, message={"role": "user", "content": text})

    @staticmethod
    def rejection(ts, content, is_error=True, **extra):
        d = dict(type="user", timestamp=ts, message={"role": "user", "content": [
            {"type": "tool_result", "content": content, "is_error": is_error, "tool_use_id": "toolu_1"}]})
        d.update(extra)
        return d

    def read_out(self):
        with open(self.out, encoding="utf-8") as f:
            return f.read()

    def harvest(self, **kw):
        return h.harvest(self.out, self.glob, **kw)

    def headers(self):
        return [x for x in self.read_out().splitlines() if x.startswith("## ")]

    # ask 1: --keep-repeats
    def test_default_still_drops_an_exact_repeat(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "yes"), self.typed("2026-11-01T11:00:00.000Z", "yes"))
        n, _, _ = self.harvest()
        self.assertEqual(n, 1)

    def test_keep_repeats_keeps_every_message_each_with_its_own_time(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "yes"), self.typed("2026-11-01T11:00:00.000Z", "yes"))
        n, _, _ = self.harvest(keep_repeats=True)
        self.assertEqual(n, 2)
        self.assertEqual([x.split(" ")[1] for x in self.headers()], ["2026-11-01T10:00", "2026-11-01T11:00"])

    def test_keep_repeats_keeps_repeats_in_different_logs_but_not_a_copied_line(self):
        # a resumed session copies old lines into a new log with the same time; that is one message, not a repeat
        first = self.typed("2026-11-01T10:00:00.000Z", "yes")
        self.write_log("a.jsonl", first)
        self.write_log("b.jsonl", first, self.typed("2026-11-02T09:00:00.000Z", "yes"))
        n, _, _ = self.harvest(keep_repeats=True)
        self.assertEqual(n, 2)

    # ask 2: --full-times
    def test_default_header_keeps_only_the_minute(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:07.123Z", "hello"))
        self.harvest()
        self.assertTrue(self.headers()[0].startswith("## 2026-11-01T10:00 ("), self.headers())

    def test_full_times_puts_the_second_in_the_header(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:07.123Z", "hello"))
        self.harvest(full_times=True)
        self.assertTrue(self.headers()[0].startswith("## 2026-11-01T10:00:07Z ("), self.headers())

    def test_full_times_tells_apart_two_repeats_in_the_same_minute(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:07.000Z", "yes"), self.typed("2026-11-01T10:00:41.000Z", "yes"))
        self.harvest(keep_repeats=True, full_times=True)
        self.assertEqual([x.split(" ")[1] for x in self.headers()], ["2026-11-01T10:00:07Z", "2026-11-01T10:00:41Z"])

    # ask 3: replies given as rejection feedback
    def test_captures_reply_given_as_rejection_feedback(self):
        self.write_log("a.jsonl", self.rejection("2026-11-05T06:15:01.006Z", REJECT + "i wont review it til you review this plan"))
        n, _, _ = self.harvest()
        self.assertEqual(n, 1)
        text = self.read_out()
        self.assertIn("i wont review it til you review this plan", text)
        self.assertNotIn("To tell you how to proceed", text)
        self.assertNotIn("The user doesn't want to proceed", text)

    def test_captures_rejection_feedback_kept_as_text_blocks_and_keeps_all_lines(self):
        self.write_log("a.jsonl", self.rejection("2026-11-05T06:15:01.006Z", [{"type": "text", "text": REJECT + "line one\nline two"}]))
        self.harvest()
        self.assertIn("line one\nline two", self.read_out())

    def test_a_rejection_with_no_reply_is_not_a_message(self):
        self.write_log("a.jsonl", self.rejection("2026-11-05T06:15:01.006Z", "The user doesn't want to proceed with this tool use. The tool use was rejected."))
        n, _, _ = self.harvest()
        self.assertEqual(n, 0)

    def test_tool_output_that_only_quotes_the_marker_is_not_his(self):
        quote = "notes: " + REJECT + "not him"
        self.write_log("a.jsonl",
                       self.rejection("2026-11-05T06:15:01.006Z", quote, is_error=False),
                       self.rejection("2026-11-05T06:15:02.006Z", quote, is_error=True),
                       self.rejection("2026-11-05T06:15:03.006Z", REJECT + "from a helper", isSidechain=True))
        n, _, _ = self.harvest()
        self.assertEqual(n, 0)

    def test_other_tool_results_are_still_not_his(self):
        self.write_log("a.jsonl", self.rejection("2026-11-05T06:15:01.006Z", "file contents here", is_error=False))
        n, _, _ = self.harvest()
        self.assertEqual(n, 0)

    # ask 4: --json
    def test_json_writes_one_object_per_message_with_ts_text_session(self):
        self.write_log("sess-1.jsonl", self.typed("2026-11-01T10:00:00.000Z", "first"), self.typed("2026-11-01T10:05:00.000Z", "multi\nline"))
        n, _, _ = self.harvest(as_json=True)
        rows = [json.loads(x) for x in self.read_out().splitlines()]
        self.assertEqual(n, 2)
        self.assertEqual([sorted(r) for r in rows], [["session", "text", "ts"]] * 2)
        self.assertEqual([r["text"] for r in rows], ["first", "multi\nline"])
        self.assertEqual(rows[0]["ts"], "2026-11-01T10:00:00.000Z")
        self.assertEqual(rows[0]["session"], "sess-1")

    def test_json_works_with_keep_repeats_and_rejections(self):
        self.write_log("s.jsonl", self.typed("2026-11-01T10:00:00.000Z", "yes"), self.typed("2026-11-01T10:01:00.000Z", "yes"),
                       self.rejection("2026-11-01T10:02:00.000Z", REJECT + "no, redo"))
        self.harvest(keep_repeats=True, as_json=True)
        rows = [json.loads(x) for x in self.read_out().splitlines()]
        self.assertEqual([r["text"] for r in rows], ["yes", "yes", "no, redo"])

    # command line
    def test_command_line_flags_work_end_to_end(self):
        self.write_log("sess-9.jsonl", self.typed("2026-11-01T10:00:07.000Z", "yes"), self.typed("2026-11-01T10:09:08.000Z", "yes"))
        tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), "harvest_his_words.py")
        run = subprocess.run([sys.executable, "-I", tool, self.out, "--root", self.glob[0], "--keep-repeats", "--json"],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(len(self.read_out().splitlines()), 2)
        self.assertIn("2 messages", run.stdout)
        run = subprocess.run([sys.executable, "-I", tool, self.out, "--root", self.glob[0], "--keep-repeats", "--full-times"],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("## 2026-11-01T10:09:08Z (", self.read_out())

    def test_no_arguments_prints_usage_and_fails(self):
        tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), "harvest_his_words.py")
        run = subprocess.run([sys.executable, "-I", tool], capture_output=True, text=True)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("usage", (run.stdout + run.stderr).lower())

    # nothing breaks for people who already have a cache file
    def test_a_cache_file_from_the_old_version_is_re_read_not_trusted(self):
        path = self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "typed"))
        st = os.stat(path)
        with open(self.out + ".cache.json", "w") as f:
            json.dump({path: {"key": [st.st_mtime, st.st_size], "entries": [["2026-11-01T10:00:00.000Z", "proj", "typed"]]}}, f)
        n, read, _ = self.harvest(as_json=True)
        self.assertEqual((n, read), (1, 1))
        self.assertEqual(json.loads(self.read_out().splitlines()[0])["session"], "a")

    def test_changing_flags_needs_no_re_read(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "yes"), self.typed("2026-11-01T11:00:00.000Z", "yes"))
        self.harvest()
        n, read, _ = self.harvest(keep_repeats=True)
        self.assertEqual((n, read), (2, 0))


class NothingLostSilentlyTests(unittest.TestCase):
    """AGENTS.md "Fail closed; nothing fails silently" (Jackson, 2026-11-02: "let nothing silently fail. find out why.")
    and the file's own claim to hold every message he wrote. Review findings R1-7, R1-8, R1-9, R1-11 (2026-11-05).
    Which losses should stop a run is a placeholder (mine); Jackson decides the level."""

    TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "harvest_his_words.py")

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.logs = os.path.join(self.dir, "logs", "proj")
        os.makedirs(self.logs)
        self.out = os.path.join(self.dir, "words.md")
        self.glob = [os.path.join(self.dir, "logs", "*")]

    @staticmethod
    def typed(ts, text):
        return dict(type="user", timestamp=ts, message={"role": "user", "content": text})

    def write_log(self, name, *lines, raw=""):
        path = os.path.join(self.logs, name)
        with open(path, "w") as f:
            for d in lines:
                f.write(line(**d))
            f.write(raw)
        return path

    def harvest(self, **kw):
        rep = {}
        n, read, total = h.harvest(self.out, kw.pop("roots", self.glob), report=rep, **kw)
        return n, read, total, rep

    def text(self):
        with open(self.out, encoding="utf-8") as f:
            return f.read()

    def cli(self, *roots, extra=()):
        args = [sys.executable, "-I", self.TOOL, self.out]
        for r in roots:
            args += ["--root", r]
        return subprocess.run(args + list(extra), capture_output=True, text=True)

    # R1-7: a message that mentions tool_result is his
    def test_message_that_mentions_tool_result_is_kept(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "why does tool_result break the harvest?"))
        n, _, _, rep = self.harvest()
        self.assertEqual(n, 1)
        self.assertIn("why does tool_result break the harvest?", self.text())
        self.assertTrue(rep["complete"], rep)

    # R1-8: only known machine text is dropped, and each drop is counted
    def test_message_starting_with_a_html_tag_is_kept(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "<div> is wrong, redo it"))
        n, _, _, rep = self.harvest()
        self.assertEqual(n, 1)
        self.assertIn("<div> is wrong, redo it", self.text())
        self.assertEqual(rep["unknown_tag"], 1, "a kept message with an unlisted tag must be counted")
        self.assertEqual(rep["dropped"], {})

    def test_message_that_only_quotes_machine_text_is_kept(self):
        for i, quote in enumerate(("the log says SYSTEM NOTIFICATION twice", "Another Claude session sent a message, why?",
                                   "he wrote: [Request interrupted by user] in the middle")):
            self.write_log(f"q{i}.jsonl", self.typed(f"2026-11-01T10:0{i}:00.000Z", quote))
        n, _, _, rep = self.harvest()
        self.assertEqual(n, 3, self.text())
        self.assertEqual(rep["dropped"], {})

    def test_machine_text_is_dropped_and_each_drop_is_counted_by_reason(self):
        self.write_log("a.jsonl",
                       self.typed("2026-11-01T10:00:00.000Z", "<system-reminder>not his</system-reminder>"),
                       self.typed("2026-11-01T10:01:00.000Z", "<command-name>/clear</command-name>"),
                       self.typed("2026-11-01T10:02:00.000Z", "[SYSTEM NOTIFICATION - NOT USER INPUT]\nautomated"),
                       self.typed("2026-11-01T10:03:00.000Z", "This session is being continued from a previous one"),
                       self.typed("2026-11-01T10:04:00.000Z", "real words"))
        n, _, _, rep = self.harvest()
        self.assertEqual(n, 1)
        self.assertEqual(rep["dropped"], {"machine_tag": 2, "machine_start": 2})
        self.assertTrue(rep["complete"], "machine text left out is counted, not a loss of his words")

    def test_drop_counts_survive_a_cached_second_run(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "<system-reminder>x</system-reminder>"),
                       self.typed("2026-11-01T10:01:00.000Z", "hi"))
        self.harvest()
        n, read, _, rep = self.harvest()
        self.assertEqual((n, read), (1, 0))
        self.assertEqual(rep["dropped"], {"machine_tag": 1})

    # R1-8 (found while checking the real run): a subagent hand-back is not his
    def test_a_subagent_hand_back_that_contains_the_word_human_is_not_his(self):
        peer = dict(type="attachment", timestamp="2026-11-01T10:00:00.000Z", attachment={
            "type": "queued_command", "prompt": "<agent-message from=\"a1\">\n[Subagent hand-back] report</agent-message>",
            "origin": {"kind": "peer", "from": "a1", "body": "NOT a message from the user; a human would not say this"}})
        mine = dict(type="attachment", timestamp="2026-11-01T10:01:00.000Z", attachment={
            "type": "queued_command", "prompt": "sent while you work", "origin": {"kind": "human"}})
        self.write_log("a.jsonl", peer, mine)
        n, _, _, _ = self.harvest()
        self.assertEqual(n, 1, self.text())
        self.assertIn("sent while you work", self.text())
        self.assertNotIn("Subagent hand-back", self.text())

    def test_a_typed_line_whose_origin_is_not_human_is_not_his_and_is_counted(self):
        # Cowork logs write a subagent hand-back as an ordinary user line with origin kind "peer"
        self.write_log("a.jsonl", dict(type="user", timestamp="2026-11-01T10:00:00.000Z", origin={"kind": "peer", "from": "a1"},
                                       message={"role": "user", "content": "[Subagent hand-back] report"}),
                       dict(type="user", timestamp="2026-11-01T10:01:00.000Z", origin={"kind": "human"},
                            message={"role": "user", "content": "typed by him"}))
        n, _, _, rep = self.harvest()
        self.assertEqual(n, 1, self.text())
        self.assertEqual(rep["dropped"], {"machine_origin": 1})
        self.assertTrue(rep["complete"])

    # R1-9: the repeat key is the whole text
    def test_two_messages_sharing_their_first_400_characters_are_both_kept(self):
        head = "pasted page data " * 40  # 680 characters, the same in both
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", head + "then do A"),
                       self.typed("2026-11-01T10:01:00.000Z", head + "then do B"))
        n, _, _, _ = self.harvest()
        self.assertEqual(n, 2)
        n, _, _, _ = self.harvest(keep_repeats=True)
        self.assertEqual(n, 2)
        self.assertIn("then do A", self.text())
        self.assertIn("then do B", self.text())

    def test_two_different_long_messages_at_the_same_instant_are_both_kept_with_keep_repeats(self):
        head = "x" * 500
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", head + " one"),
                       self.typed("2026-11-01T10:00:00.000Z", head + " two"))
        n, _, _, _ = self.harvest(keep_repeats=True)
        self.assertEqual(n, 2)

    def test_an_exact_repeat_is_still_dropped_and_counted(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "yes"), self.typed("2026-11-01T11:00:00.000Z", "yes"))
        n, _, _, rep = self.harvest()
        self.assertEqual((n, rep["duplicates_dropped"]), (1, 1))

    # R1-11: a failure to read is counted, reported, and gives a non-zero exit
    def test_a_damaged_line_is_counted_not_skipped_silently(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "before"), raw="{not json\n\n[1, 2]\n")
        n, _, _, rep = self.harvest()
        self.assertEqual(n, 1)
        self.assertEqual(rep["bad_lines"], 2, "the damaged line and the non-object line count; the empty line does not")
        self.assertFalse(rep["complete"])
        self.assertTrue(any("not valid JSON" in p for p in rep["problems"]), rep["problems"])
        self.assertTrue(rep["bad_line_examples"][0].endswith("a.jsonl:2"), rep["bad_line_examples"])
        self.assertIn("INCOMPLETE", self.text())

    def test_a_damaged_line_stays_reported_when_the_log_is_unchanged(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "before"), raw="{not json\n")
        self.harvest()
        _, read, _, rep = self.harvest()
        self.assertEqual(read, 0)
        self.assertEqual(rep["bad_lines"], 1)
        self.assertFalse(rep["complete"])

    def test_command_line_exits_non_zero_and_says_why_on_a_damaged_line(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "before"), raw="{not json\n")
        run = self.cli(self.glob[0])
        self.assertEqual(run.returncode, h.EXIT_INCOMPLETE, run.stderr)
        self.assertTrue(run.stderr.startswith("INCOMPLETE:"), run.stderr)
        self.assertIn("damaged log lines: 1", run.stdout)
        self.assertIn("1 messages", run.stdout)

    def test_command_line_prints_the_drop_counts_and_exits_zero_when_nothing_is_lost(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "<system-reminder>x</system-reminder>"),
                       self.typed("2026-11-01T10:01:00.000Z", "hi"))
        run = self.cli(self.glob[0])
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("machine_tag 1", run.stdout)
        with open(self.out + ".report.json", encoding="utf-8") as f:
            rep = json.load(f)
        self.assertEqual((rep["dropped"], rep["complete"], rep["messages"]), ({"machine_tag": 1}, True, 1))

    def test_a_mistyped_root_exits_non_zero(self):
        run = self.cli(os.path.join(self.dir, "no-such-folder", "*"))
        self.assertEqual(run.returncode, h.EXIT_INCOMPLETE, run.stdout + run.stderr)
        self.assertIn("no log was found", run.stderr)
        self.assertIn("0 messages", run.stdout)

    def test_one_mistyped_root_beside_a_good_one_is_still_a_problem(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "hi"))
        bad = os.path.join(self.dir, "typo", "*")
        n, _, _, rep = self.harvest(roots=[self.glob[0], bad])
        self.assertEqual(n, 1)
        self.assertFalse(rep["complete"])
        self.assertEqual(rep["empty_roots"], [bad])

    def test_an_existing_folder_with_no_logs_is_a_problem(self):
        n, _, total, rep = self.harvest()
        self.assertEqual((n, total), (0, 0))
        self.assertFalse(rep["complete"])

    def test_an_unreadable_log_is_skipped_loudly_not_with_a_traceback(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "hi"))
        os.makedirs(os.path.join(self.logs, "b.jsonl"))  # matches *.jsonl, but opening it fails
        n, _, total, rep = self.harvest()
        self.assertEqual((n, total), (1, 2))
        self.assertEqual(len(rep["skipped_logs"]), 1)
        self.assertTrue(rep["skipped_logs"][0]["path"].endswith("b.jsonl"))
        self.assertFalse(rep["complete"])
        run = self.cli(self.glob[0])
        self.assertEqual(run.returncode, h.EXIT_INCOMPLETE, run.stderr)
        self.assertNotIn("Traceback", run.stderr)

    def test_a_log_that_cannot_be_stat_ed_is_skipped_loudly(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "hi"))
        self.write_log("b.jsonl", self.typed("2026-11-01T10:01:00.000Z", "there"))
        real = os.stat

        def fake(p, *a, **k):
            if str(p).endswith("b.jsonl"):
                raise OSError("boom")
            return real(p, *a, **k)

        with mock.patch.object(h.os, "stat", side_effect=fake):
            n, _, total, rep = self.harvest()
        self.assertEqual((n, total), (1, 2))
        self.assertEqual(len(rep["skipped_logs"]), 1)
        self.assertIn("stat failed", rep["skipped_logs"][0]["why"])
        self.assertFalse(rep["complete"])

    def test_a_clean_run_is_complete(self):
        self.write_log("a.jsonl", self.typed("2026-11-01T10:00:00.000Z", "hi"))
        _, _, _, rep = self.harvest()
        self.assertTrue(rep["complete"], rep)
        self.assertEqual(rep["problems"], [])


class CopilotCheckReadsTheReportTests(unittest.TestCase):
    """copilot_check.harvest_messages must refuse a harvest that says words may be missing (R1-11: "The caller
    accepts the output as complete")."""

    def setUp(self):
        import copilot_check as cc
        self.cc = cc
        self.dir = tempfile.mkdtemp()
        self.fake = os.path.join(self.dir, "fake_harvest.py")
        for k, v in (("J", cc.pathlib.Path(self.dir)), ("HARVEST", cc.pathlib.Path(self.fake))):
            old = getattr(cc, k)
            setattr(cc, k, v)
            self.addCleanup(setattr, cc, k, old)

    def write_fake(self, report):
        src = ("# supports --keep-repeats --full-times --json\n"
               "import sys, json\n"
               "open(sys.argv[1], 'w').write(json.dumps([{'ts': '2026-11-05T10:00:00Z', 'text': 'yes', 'session': 's'}]))\n")
        if report is not None:
            src += f"open(sys.argv[1] + '.report.json', 'w').write({report!r})\n"
        with open(self.fake, "w") as f:
            f.write(src)

    def test_a_report_with_problems_blocks(self):
        self.write_fake(json.dumps({"problems": ["2 log line(s) are not valid JSON"], "complete": False}))
        with self.assertRaises(self.cc.Blocked) as ctx:
            self.cc.harvest_messages()
        code, text = ctx.exception.reasons[0]
        self.assertEqual(code, "YES")
        self.assertIn("incomplete", text)
        self.assertIn("not valid JSON", text)

    def test_a_clean_report_passes(self):
        self.write_fake(json.dumps({"problems": [], "complete": True}))
        self.assertEqual(len(self.cc.harvest_messages()), 1)

    def test_an_unreadable_report_blocks(self):
        self.write_fake("not json")
        with self.assertRaises(self.cc.Blocked):
            self.cc.harvest_messages()
        self.write_fake(json.dumps({"complete": True}))
        with self.assertRaises(self.cc.Blocked):
            self.cc.harvest_messages()


if __name__ == "__main__":
    unittest.main()
