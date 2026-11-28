"""Tests for the run-ledger module of bat-code-review-workflow (spec: docs/specs/2026-11-05-bat-code-review-workflow/spec.md).
Each test names the user story it proves. Jackson's words are quoted from the spec's user-story table.
Run:  python3 -I tools/test_train_ledger.py   (from battery-harness)"""
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import unittest

TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "train_ledger.py")
FP = "a" * 64
FAKE_HARVEST = """# supports --keep-repeats --full-times --json
import json, os, sys
if os.environ.get("FAKE_EXIT"):
    sys.exit(int(os.environ["FAKE_EXIT"]))
if os.environ.get("FAKE_STARTED"):
    open(os.environ["FAKE_STARTED"], "w").write("x")
if os.environ.get("FAKE_SLEEP"):
    import time
    time.sleep(float(os.environ["FAKE_SLEEP"]))
msgs = json.load(open(os.environ["FAKE_MSGS"]))
open(sys.argv[1], "w").write("".join(json.dumps(m) + "\\n" for m in msgs))
problems = [os.environ["FAKE_PROBLEM"]] if os.environ.get("FAKE_PROBLEM") else []
open(sys.argv[1] + ".report.json", "w").write(json.dumps({"problems": problems, "complete": not problems}))
"""
LATE = "2999-01-01T00:00:00Z"   # newer than any ledger row written during a test
EARLY = "2000-01-01T00:00:00Z"  # older than any ledger row written during a test


class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.ledger = os.path.join(self.dir, "checks", "train-ledger.jsonl")
        # (mine) a fake harvest_his_words.py, pointed at by TRAIN_HARVEST, like the fake harvester in test_copilot_check.py
        self.harvest = os.path.join(self.dir, "fake_harvest.py")
        with open(self.harvest, "w") as f:
            f.write(FAKE_HARVEST)
        self.msgs_file = os.path.join(self.dir, "msgs.json")
        self.set_msgs([{"ts": LATE, "text": t, "session": "s"} for t in ("yes", "yes, approved. Ship it.")])
        self.extra_env = {}

    def set_msgs(self, msgs):
        with open(self.msgs_file, "w") as f:
            json.dump(msgs, f)

    def run_cli(self, *args, ledger=None):
        env = dict(os.environ, TRAIN_LEDGER=ledger or self.ledger, TRAIN_HARVEST=self.harvest, FAKE_MSGS=self.msgs_file)
        env.update(self.extra_env)
        p = subprocess.run([sys.executable, "-I", TOOL, *args], capture_output=True, text=True, env=env)
        return p.returncode, p.stdout.strip(), p.stderr.strip()

    def lines(self):
        with open(self.ledger, encoding="utf-8") as f:
            return [json.loads(x) for x in f.read().splitlines()]

    def new_run(self):
        """Start a run. Only one run may be open at once, so the run this helper started before is closed first."""
        prev = getattr(self, "last_run", None)
        if prev:
            self.assertEqual(self.run_cli("close", "--run", prev, "--reason", "test moves on")[0], 0)
        code, out, _ = self.run_cli("new-run", "--project", "/work/proj")
        self.assertEqual(code, 0)
        self.last_run = out
        return out

    def ready_run(self):
        """A run whose review is PASS and whose Copilot check is OK, in that order: the only state `approve` accepts."""
        rid = self.new_run()
        self.run_cli("record", "--run", rid, "--station", "review", "--status", "PASS", "--data", json.dumps({"fingerprint": FP}))
        self.run_cli("record", "--run", rid, "--station", "copilot-check", "--status", "OK")
        return rid

    # Jackson, 2026-11-05: "One at a time": a second new-run while one run is open is refused, naming the open run.
    def test_one_at_a_time_second_new_run_is_refused_while_one_is_open(self):
        first = self.new_run()
        before = self.lines()
        code, out, _ = self.run_cli("new-run", "--project", "/work/other")
        self.assertEqual(code, 1)
        self.assertTrue(out.startswith("BLOCKED"), out)
        self.assertIn(first, out)
        self.assertEqual(self.lines(), before)  # nothing written

    # Jackson, 2026-11-05: "One at a time". `close --run ID --reason TEXT` ends a run at his say; then a new run may start.
    def test_one_at_a_time_after_close_a_new_run_is_allowed(self):
        first = self.new_run()
        code, out, _ = self.run_cli("close", "--run", first, "--reason", "Jackson refused the re-plan")
        self.assertEqual(code, 0, out)
        r = self.lines()[-1]
        self.assertEqual((r["kind"], r["run"], r["reason"], r["next"]),
                         ("close", first, "Jackson refused the re-plan", "none: closed"))
        code, out, _ = self.run_cli("new-run", "--project", "/work/proj")
        self.assertEqual(code, 0, out)
        self.assertNotEqual(out, first)

    # Jackson, 2026-11-05: "One at a time": a run with an approval row is no longer open.
    def test_one_at_a_time_after_approval_a_new_run_is_allowed(self):
        rid = self.ready_run()
        self.assertEqual(self.run_cli("approve", "--run", rid, "--words", "yes", "--fingerprint", FP)[0], 0)
        code, out, _ = self.run_cli("new-run", "--project", "/work/proj")
        self.assertEqual(code, 0, out)

    # Jackson, 2026-11-05: "One at a time". close of a run with no header is BLOCKED and writes nothing; so is a blank reason.
    def test_one_at_a_time_close_of_unknown_run_or_blank_reason_is_refused(self):
        rid = self.new_run()
        before = self.lines()
        for args in (["close", "--run", "2026-01-01-deadbeef", "--reason", "x"],
                     ["close", "--run", rid, "--reason", "  "],
                     ["close", "--run", rid]):
            code, out, _ = self.run_cli(*args)
            self.assertEqual(code, 1, args)
            self.assertTrue(out.startswith("BLOCKED"), (args, out))
        self.assertEqual(self.lines(), before)

    # R1-64, Jackson: review rounds, then the Copilot review, "then it comes to me for approval". approve is refused
    # (BLOCKED, exit 1, a BLOCKED row with next "sent to Jackson") until review PASS and then copilot-check OK are recorded.
    def test_R1_64_approve_is_refused_unless_review_pass_then_copilot_ok(self):
        def refused(rid, why):
            before = len(self.lines())
            code, out, _ = self.run_cli("approve", "--run", rid, "--words", "yes", "--fingerprint", FP)
            self.assertEqual(code, 1, why)
            self.assertTrue(out.startswith("BLOCKED"), (why, out))
            rows = self.lines()
            self.assertEqual(len(rows), before + 1, why)
            self.assertEqual((rows[-1]["kind"], rows[-1]["status"], rows[-1]["next"]), ("station", "BLOCKED", "sent to Jackson"), why)
            self.assertNotIn("approval", [r["kind"] for r in rows], why)
        refused(self.new_run(), "right after new-run")
        rid = self.new_run()
        self.run_cli("record", "--run", rid, "--station", "review", "--status", "PASS")
        refused(rid, "review PASS but no copilot check")
        rid = self.new_run()
        self.run_cli("record", "--run", rid, "--station", "copilot-check", "--status", "OK")
        self.run_cli("record", "--run", rid, "--station", "review", "--status", "PASS")
        refused(rid, "copilot OK came before the review")
        rid = self.new_run()
        self.run_cli("record", "--run", rid, "--station", "review", "--status", "PASS")
        self.run_cli("record", "--run", rid, "--station", "copilot-check", "--status", "OK")
        self.run_cli("record", "--run", rid, "--station", "review", "--status", "FAIL", "--next", "sent to Jackson")
        refused(rid, "latest review row is FAIL")
        rid = self.ready_run()
        code, out, _ = self.run_cli("approve", "--run", rid, "--words", "yes", "--fingerprint", FP)
        self.assertEqual(code, 0, out)
        self.assertEqual(self.lines()[-1]["kind"], "approval")

    # R1-3 second half, Jackson: "then it comes to me for approval". He approves exactly what was reviewed: approve
    # is refused (BLOCKED, exit 1, a BLOCKED row with next "sent to Jackson") unless the fingerprint equals the one
    # on the latest review PASS row.
    def test_R1_3_approve_needs_the_fingerprint_that_was_reviewed(self):
        def approve(rid, fp):
            return self.run_cli("approve", "--run", rid, "--words", "yes", "--fingerprint", fp)
        def refused(rid, fp, why):
            before = len(self.lines())
            code, out, _ = approve(rid, fp)
            self.assertEqual(code, 1, why)
            self.assertTrue(out.startswith("BLOCKED"), (why, out))
            rows = self.lines()
            self.assertEqual(len(rows), before + 1, why)
            self.assertEqual((rows[-1]["kind"], rows[-1]["status"], rows[-1]["next"]), ("station", "BLOCKED", "sent to Jackson"), why)
            self.assertNotIn("approval", [r["kind"] for r in rows if r["run"] == rid], why)
        rid = self.ready_run()
        refused(rid, "b" * 64, "fingerprint differs from the reviewed one")
        code, out, _ = approve(rid, FP)
        self.assertEqual(code, 0, out)
        self.assertEqual(self.lines()[-1]["kind"], "approval")
        rid = self.new_run()
        self.run_cli("record", "--run", rid, "--station", "review", "--status", "PASS")
        self.run_cli("record", "--run", rid, "--station", "copilot-check", "--status", "OK")
        refused(rid, FP, "review row has no fingerprint")
        rid = self.new_run()
        self.run_cli("record", "--run", rid, "--station", "review", "--status", "PASS", "--data", json.dumps({"fingerprint": "b" * 64}))
        self.run_cli("record", "--run", rid, "--station", "review", "--status", "PASS", "--data", json.dumps({"fingerprint": FP}))
        self.run_cli("record", "--run", rid, "--station", "copilot-check", "--status", "OK")
        refused(rid, "b" * 64, "only the latest review row counts")

    # Jackson, 2026-11-05: "Add next-step field". A BLOCKED, FAIL or REPLAN row without --next is refused.
    def test_next_step_is_required_on_block_fail_and_replan_rows(self):
        rid = self.new_run()
        for status in ("BLOCKED", "FAIL", "REPLAN"):
            code, out, _ = self.run_cli("record", "--run", rid, "--station", "copilot-check", "--status", status,
                                        "--reason", "model not on allowed list")
            self.assertEqual(code, 1, status)
            self.assertIn("needs --next", out)
            code, out, _ = self.run_cli("record", "--run", rid, "--station", "copilot-check", "--status", status,
                                        "--reason", "x", "--next", "   ")
            self.assertEqual(code, 1, status + " with a blank next")
        self.assertEqual(len(self.lines()), 1)  # nothing but the header was written
        code, _, _ = self.run_cli("record", "--run", rid, "--station", "copilot-check", "--status", "BLOCKED",
                                  "--reason", "model not on allowed list", "--next", "sent to Jackson")
        self.assertEqual(code, 0)
        self.assertEqual(self.lines()[-1]["next"], "sent to Jackson")
        code, _, _ = self.run_cli("record", "--run", rid, "--station", "round-1", "--status", "OK")
        self.assertEqual(code, 0)  # an OK row needs no next step

    # Jackson, 2026-11-05: "3 rounds, then re-plan once" and "Code blocks it". A second REPLAN on one run reaches him.
    def test_a_second_replan_on_the_same_run_is_refused_and_sent_to_jackson(self):
        rid = self.new_run()
        code, _, _ = self.run_cli("record", "--run", rid, "--station", "round-3", "--status", "REPLAN",
                                  "--next", "re-plan once, then review again")
        self.assertEqual(code, 0)
        code, out, _ = self.run_cli("record", "--run", rid, "--station", "round-3", "--status", "REPLAN",
                                    "--next", "re-plan again")
        self.assertEqual(code, 1)
        self.assertIn("Bring this to Jackson", out)
        last = self.lines()[-1]
        self.assertEqual((last["status"], last["next"]), ("BLOCKED", "sent to Jackson"))
        self.assertEqual(sum(1 for r in self.lines() if r.get("status") == "REPLAN"), 1)
        other = self.new_run()
        code, _, _ = self.run_cli("record", "--run", other, "--station", "round-3", "--status", "REPLAN",
                                  "--next", "re-plan once")
        self.assertEqual(code, 0)  # the limit is per run, not global

    # US10 + checker D1/D2: trace prints every step with its next step, and watcher rows in the run's time window.
    def test_trace_prints_steps_and_watcher_rows_in_the_run_window(self):
        rid = self.new_run()
        with open(self.ledger, "a") as f:
            f.write(json.dumps({"ts": "9999-01-01T00:00:00+00:00", "kind": "watcher", "run": None,
                                "session_id": "late", "agent_id": "late"}) + "\n")
            f.write(json.dumps({"ts": self.lines()[0]["time"], "kind": "watcher", "run": None, "session_id": "S9",
                                "agent_id": "A9", "agent_type": "jx-finder", "event": "PreToolUse",
                                "decision": "block", "reason": "BLOCKED loop", "next": "call refused"}) + "\n")
        self.run_cli("record", "--run", rid, "--station", "review", "--status", "FAIL", "--reason", "GAVE_UP",
                     "--next", "sent to Jackson")
        code, out, _ = self.run_cli("trace", "--run", rid)
        self.assertEqual(code, 0)
        self.assertIn("step: review FAIL | reason: GAVE_UP | next: sent to Jackson", out)
        self.assertIn("agent_id: A9", out)
        self.assertIn("watcher block: jx-finder PreToolUse | BLOCKED loop | next: call refused", out)
        self.assertNotIn("late", out)

    # R1-32, Jackson: "trace it back to the session, to the agent, to the project". A row holding a list or dict value
    # (a --data glean_session, or a watcher field) must still trace: exit 0, value shown (test is mine, from the finding).
    def test_R1_32_trace_survives_list_and_dict_values_in_rows(self):
        rid = self.new_run()
        code, _, _ = self.run_cli("record", "--run", rid, "--station", "glean", "--status", "OK",
                                  "--data", '{"glean_session": ["sA", "sB"]}')
        self.assertEqual(code, 0)
        with open(self.ledger, "a") as f:
            f.write(json.dumps({"ts": self.lines()[0]["time"], "kind": "watcher", "run": rid,
                                "session_id": {"id": "S1"}, "agent_id": ["A1"]}) + "\n")
        code, out, _ = self.run_cli("trace", "--run", rid)
        self.assertEqual(code, 0, out)
        self.assertIn("sA", out)
        self.assertIn("S1", out)
        self.assertIn("A1", out)

    # R1-77, Jackson: "trace it back to the session, to the agent, to the project". trace shows the Copilot run id and
    # the review's workflow run id (both kept in --data), and a watcher row that allowed a stop at the cap.
    def test_R1_77_trace_shows_copilot_run_workflow_run_and_allow_at_cap(self):
        rid = self.new_run()
        code, _, _ = self.run_cli("record", "--run", rid, "--station", "copilot-check", "--status", "OK",
                                  "--data", '{"copilot_run": "CR-123", "workflow_run": "WF-456"}')
        self.assertEqual(code, 0)
        with open(self.ledger, "a") as f:
            f.write(json.dumps({"ts": self.lines()[0]["time"], "kind": "watcher", "run": rid, "session_id": "S1",
                                "agent_id": "A1", "agent_type": "jx-finder", "event": "SubagentStop",
                                "decision": "allow-at-cap", "reason": "0 calls at cap",
                                "next": "main agent must check"}) + "\n")
        code, out, _ = self.run_cli("trace", "--run", rid)
        self.assertEqual(code, 0, out)
        self.assertIn("copilot_run: CR-123", out)
        self.assertIn("workflow_run: WF-456", out)
        self.assertIn("watcher allow-at-cap: jx-finder SubagentStop | 0 calls at cap | next: main agent must check", out)

    # US10 "trace it back to the session, to the agent, to the project": one run id, then a header with the project.
    def test_US10_new_run_prints_id_and_writes_header(self):
        rid = self.new_run()
        self.assertRegex(rid, r"^\d{4}-\d{2}-\d{2}-[0-9a-f]{8}$")
        rows = self.lines()
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]["kind"], rows[0]["run"], rows[0]["project"]), ("header", rid, "/work/proj"))
        self.assertNotEqual(rid, self.new_run())  # ids come from secrets, so two runs differ

    # US10: a station record keeps session, agent, type, cwd and Copilot session so a trace can list them.
    def test_US10_record_appends_one_json_line_with_all_fields(self):
        rid = self.new_run()
        code, _, _ = self.run_cli("record", "--run", rid, "--station", "round-1", "--status", "OK",
                                  "--session-id", "S1", "--agent-id", "A1", "--agent-type", "station-check",
                                  "--cwd", "/work/proj", "--copilot-session", "C1", "--reason", "fine",
                                  "--data", '{"blocking": 0}')
        self.assertEqual(code, 0)
        rows = self.lines()
        self.assertEqual(len(rows), 2)
        r = rows[1]
        self.assertEqual((r["kind"], r["run"], r["station"], r["status"]), ("station", rid, "round-1", "OK"))
        self.assertEqual((r["session_id"], r["agent_id"], r["agent_type"], r["cwd"], r["copilot_session"]),
                         ("S1", "A1", "station-check", "/work/proj", "C1"))
        self.assertEqual((r["reason"], r["data"]), ("fine", {"blocking": 0}))
        self.assertRegex(r["time"], r"^\d{4}-\d{2}-\d{2}T")

    # US7 "so that agents are not failing in silence": a BLOCKED station is written to the ledger with its reason.
    def test_US7_blocked_and_fail_statuses_are_recorded_with_reason(self):
        rid = self.new_run()
        for st in ("BLOCKED", "FAIL", "PASS"):
            self.assertEqual(self.run_cli("record", "--run", rid, "--station", "glean", "--status", st,
                                          "--reason", "why " + st, "--next", "next " + st)[0], 0)
        self.assertEqual([r["status"] for r in self.lines()[1:]], ["BLOCKED", "FAIL", "PASS"])
        self.assertEqual(self.lines()[1]["reason"], "why BLOCKED")
        self.assertEqual(self.lines()[1]["next"], "next BLOCKED")

    # US7: nothing fails in silence; an unknown status, an unknown run or bad data prints BLOCKED and exits 1.
    def test_US7_bad_input_prints_BLOCKED_exit_1_and_writes_nothing(self):
        rid = self.new_run()
        before = self.lines()
        for args in (["record", "--run", rid, "--station", "s", "--status", "MAYBE"],
                     ["record", "--run", "2026-01-01-deadbeef", "--station", "s", "--status", "OK"],
                     ["record", "--run", rid, "--station", "s", "--status", "OK", "--data", "{not json"],
                     ["record", "--run", rid, "--station", "s", "--status", "OK", "--data", "[1]"],
                     ["record", "--run", rid, "--status", "OK"],
                     ["bogus"], []):
            code, out, _ = self.run_cli(*args)
            self.assertEqual(code, 1, args)
            self.assertTrue(out.startswith("BLOCKED"), (args, out))
        self.assertEqual(self.lines(), before)

    # US7: a write that fails (ledger path under a plain file) prints BLOCKED and exits 1, never passes quietly.
    def test_US7_failed_write_prints_BLOCKED_exit_1(self):
        plain = os.path.join(self.dir, "plainfile")
        open(plain, "w").close()
        bad = os.path.join(plain, "sub", "ledger.jsonl")
        for args in (["new-run", "--project", "/p"],
                     ["record", "--run", "2026-01-01-deadbeef", "--station", "s", "--status", "OK"],
                     ["trace", "--run", "2026-01-01-deadbeef"]):
            code, out, _ = self.run_cli(*args, ledger=bad)
            self.assertEqual(code, 1, args)
            self.assertTrue(out.startswith("BLOCKED"), (args, out))

    # US7: two helpers writing at once must not tear or lose lines (fcntl lock).
    def test_US7_parallel_records_keep_every_line_whole(self):
        rid = self.new_run()
        n = 12
        codes = []

        def go(i):
            codes.append(self.run_cli("record", "--run", rid, "--station", f"s{i}", "--status", "OK",
                                      "--reason", "x" * 5000)[0])
        ts = [threading.Thread(target=go, args=(i,)) for i in range(n)]
        [t.start() for t in ts]
        [t.join() for t in ts]
        self.assertEqual(codes, [0] * n)
        rows = self.lines()  # json.loads fails on any torn line
        self.assertEqual(sorted(r["station"] for r in rows[1:]), sorted(f"s{i}" for i in range(n)))

    # R1-55, Jackson: "then it comes to me for approval". `--words` must be exactly one whole message Jackson sent
    # (found by harvest_his_words.py), newer than the run's latest copilot-check OK row. Otherwise BLOCKED, exit 1, a
    # BLOCKED row with next "sent to Jackson", and no approval row.
    def refused_approval(self, rid, words, why):
        before = len(self.lines())
        code, out, _ = self.run_cli("approve", "--run", rid, "--words", words, "--fingerprint", FP)
        self.assertEqual(code, 1, why)
        self.assertTrue(out.startswith("BLOCKED"), (why, out))
        rows = self.lines()
        self.assertEqual(len(rows), before + 1, why)
        self.assertEqual((rows[-1]["kind"], rows[-1]["status"], rows[-1]["next"]), ("station", "BLOCKED", "sent to Jackson"), why)
        self.assertNotIn("approval", [r["kind"] for r in rows if r["run"] == rid], why)

    def test_R1_55_words_that_are_not_his_messages_are_refused(self):
        rid = self.ready_run()
        self.refused_approval(rid, "yes, approved", "text he never sent")
        self.refused_approval(rid, "Ship it.", "only part of a message he sent")

    def test_R1_55_his_exact_newer_message_is_accepted(self):
        rid = self.ready_run()
        self.set_msgs([{"ts": LATE, "text": "approved, go ahead", "session": "s"}])
        code, out, _ = self.run_cli("approve", "--run", rid, "--words", "approved, go ahead", "--fingerprint", FP)
        self.assertEqual(code, 0, out)
        self.assertEqual((self.lines()[-1]["kind"], self.lines()[-1]["words"]), ("approval", "approved, go ahead"))

    def test_R1_55_a_message_older_than_the_copilot_pass_is_refused(self):
        rid = self.ready_run()
        self.set_msgs([{"ts": EARLY, "text": "approved, go ahead", "session": "s"}])
        self.refused_approval(rid, "approved, go ahead", "his message came before the Copilot pass")

    def test_R1_55_an_incomplete_or_failed_harvest_refuses(self):
        rid = self.ready_run()
        self.extra_env = {"FAKE_PROBLEM": "a log was skipped"}
        self.refused_approval(rid, "yes", "harvest report lists problems")
        self.extra_env = {"FAKE_EXIT": "3"}
        self.refused_approval(rid, "yes", "harvest exited 3")
        self.extra_env = {"TRAIN_HARVEST": os.path.join(self.dir, "missing.py")}
        self.refused_approval(rid, "yes", "harvest tool missing")

    # US4 "And when Glean passes it, then it comes to me for approval.": record holds his words, the time, the fingerprint.
    def test_US4_approve_records_his_words_time_and_fingerprint(self):
        rid = self.ready_run()
        words = "yes, approved. Ship it."
        code, out, _ = self.run_cli("approve", "--run", rid, "--words", words, "--fingerprint", FP)
        self.assertEqual(code, 0, out)
        r = self.lines()[-1]
        self.assertEqual((r["kind"], r["run"], r["words"], r["fingerprint"]), ("approval", rid, words, FP))
        self.assertRegex(r["time"], r"^\d{4}-\d{2}-\d{2}T")

    # US4: no empty words, no fingerprint that is not a sha256, no unknown run: BLOCKED, nothing written.
    def test_US4_approve_refuses_empty_words_bad_fingerprint_unknown_run(self):
        rid = self.ready_run()
        before = self.lines()
        for args in (["approve", "--run", rid, "--words", "  ", "--fingerprint", FP],
                     ["approve", "--run", rid, "--words", "yes", "--fingerprint", "abc"],
                     ["approve", "--run", rid, "--words", "yes", "--fingerprint", "g" * 64],
                     ["approve", "--run", "2026-01-01-deadbeef", "--words", "yes", "--fingerprint", FP]):
            code, out, _ = self.run_cli(*args)
            self.assertEqual(code, 1, args)
            self.assertTrue(out.startswith("BLOCKED"), (args, out))
        self.assertEqual(self.lines(), before)

    # US10 "trace it back to the session, to the agent, to the project": lists every id for the run, only that run.
    def test_US10_trace_lists_every_id_for_that_run_only(self):
        a, b = self.new_run(), self.new_run()
        self.run_cli("record", "--run", a, "--station", "r1", "--status", "OK", "--session-id", "SESS-A1",
                     "--agent-id", "AGENT-A1", "--agent-type", "station-check", "--cwd", "/cwd/a1")
        self.run_cli("record", "--run", a, "--station", "copilot", "--status", "PASS", "--copilot-session", "COP-A1",
                     "--session-id", "SESS-A2")
        self.run_cli("record", "--run", a, "--station", "glean", "--status", "PASS",
                     "--data", '{"glean_session": "GLN-A1"}')
        self.run_cli("record", "--run", b, "--station", "r1", "--status", "OK", "--session-id", "SESS-B1")
        code, out, _ = self.run_cli("trace", "--run", a)
        self.assertEqual(code, 0, out)
        for want in ("/work/proj", "SESS-A1", "SESS-A2", "AGENT-A1", "station-check", "/cwd/a1", "COP-A1", "GLN-A1"):
            self.assertIn(want, out)
        self.assertNotIn("SESS-B1", out)
        self.assertTrue(re.search(r"(?m)^session_id: SESS-A1$", out), out)

    # US10 + US7: tracing a run id that is not in the ledger is BLOCKED, never an empty "ok".
    def test_US10_trace_unknown_run_is_BLOCKED(self):
        self.new_run()
        code, out, _ = self.run_cli("trace", "--run", "2026-01-01-deadbeef")
        self.assertEqual(code, 1)
        self.assertTrue(out.startswith("BLOCKED"), out)

    # US7: a corrupt ledger line stops the trace (BLOCKED); it is never skipped quietly.
    def test_US7_trace_with_corrupt_line_is_BLOCKED(self):
        rid = self.new_run()
        with open(self.ledger, "a") as f:
            f.write("{torn\n")
        code, out, _ = self.run_cli("trace", "--run", rid)
        self.assertEqual(code, 1)
        self.assertTrue(out.startswith("BLOCKED"), out)

    # (mine) Not a Jackson ask: a slow message harvest must not hold the ledger lock, or every helper's watcher write waits.
    def test_mine_approve_does_not_hold_the_ledger_lock_while_the_harvest_runs(self):
        rid = self.ready_run()
        started = os.path.join(self.dir, "harvest-started")
        env = dict(os.environ, TRAIN_LEDGER=self.ledger, TRAIN_HARVEST=self.harvest, FAKE_MSGS=self.msgs_file,
                   FAKE_SLEEP="2", FAKE_STARTED=started)
        approve = subprocess.Popen([sys.executable, "-I", TOOL, "approve", "--run", rid, "--words", "yes, approved. Ship it.",
                                    "--fingerprint", FP], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            for _ in range(100):  # wait until the harvester is running
                if os.path.exists(started):
                    break
                time.sleep(0.05)
            self.assertTrue(os.path.exists(started), "the harvest never started")
            t0 = time.time()
            code, out, _ = self.run_cli("record", "--run", rid, "--station", "round-1", "--status", "OK", "--reason", "x")
            waited = time.time() - t0
            self.assertEqual(code, 0, out)
            self.assertLess(waited, 1.0, f"a second writer waited {waited:.2f}s while approve ran the harvest")
        finally:
            approve.communicate(timeout=30)

    # Spec "Code style": stdlib only, run as python3 -I, has "By hand:" line (precedent check_named_skills.py).
    def test_code_style_by_hand_line_and_stdlib_only(self):
        with open(TOOL, encoding="utf-8") as f:
            src = f.read()
        self.assertIn("By hand:", src)
        self.assertIn("python3 -I", src)
        stdlib = set(sys.stdlib_module_names)
        for m in re.finditer(r"(?m)^(?:import|from)\s+([A-Za-z_][\w]*)", src):
            self.assertIn(m.group(1), stdlib, m.group(1))


if __name__ == "__main__":
    unittest.main()
