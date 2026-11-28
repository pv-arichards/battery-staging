"""Tests for what Jackson asked (US6, US7): "if an agent is skipping steps, blocked, failing, running in a loop, wasting
tokens, or drifting from their task, the main agent must catch this" and "so that agents are not failing in silence".

Each test feeds a fake hook JSON to tools/train_watcher.py through a subprocess, the way Claude Code does, with its own
temp state folder and ledger. One test (or more) per rule: a known-bad helper is blocked and the ledger records it.
Run: python3 -I tools/test_train_watcher.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
WATCHER = os.path.join(HERE, "train_watcher.py")


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.state = os.path.join(self.tmp, "state")
        self.ledger = os.path.join(self.tmp, "ledger.jsonl")
        # TRAIN_ALLOWED_ROOTS="/" lets the loop/waste/stop tests use made-up paths like /a; folder tests remove it
        # (env value None) to run the real default (the hook's cwd), which is how the six jx-*.md agents run.
        self.env = {"PATH": os.environ.get("PATH", ""), "TRAIN_WATCH_DIR": self.state, "TRAIN_LEDGER": self.ledger,
                    "TRAIN_ALLOWED_ROOTS": "/"}
        self.cwd = os.path.join(self.tmp, "proj")
        os.makedirs(self.cwd)

    def run_hook(self, payload, env=None, raw=None):
        e = dict(self.env)
        e.update(env or {})
        e = {k: v for k, v in e.items() if v is not None}
        data = raw if raw is not None else json.dumps(payload)
        return subprocess.run([sys.executable, "-I", WATCHER], input=data, capture_output=True, text=True, env=e)

    def base(self, event, agent="agent-1", **extra):
        d = {"session_id": "sess-1", "cwd": self.cwd, "hook_event_name": event, "agent_id": agent,
             "agent_type": "station-research"}
        d.update(extra)
        return d

    def pre(self, tool="Read", tool_input=None, agent="agent-1", env=None, **extra):
        return self.run_hook(self.base("PreToolUse", agent, tool_name=tool,
                                       tool_input=tool_input if tool_input is not None else {"file_path": "/a"},
                                       **extra),
                             env=env)

    # NOT named "fail": unittest's list/tuple/dict assertEqual calls self.fail() to report a mismatch, so a method of
    # that name made every such assertion pass without checking anything (found 2026-11-05, R1-39 work).
    def tool_fails(self, agent="agent-1", tool="Bash"):
        return self.run_hook(self.base("PostToolUseFailure", agent, tool_name=tool, tool_input={"command": "x"},
                                       error="Exit code 1", is_interrupt=False))

    def stop(self, agent="agent-1", env=None):
        return self.run_hook(self.base("SubagentStop", agent, stop_hook_active=False, last_assistant_message="done"),
                             env=env)

    def lines(self):
        with open(self.ledger) as f:
            return [json.loads(x) for x in f.read().splitlines()]


class LoopTests(Base):
    def test_third_identical_call_is_blocked_with_the_reason(self):
        a = self.pre("Grep", {"pattern": "foo"})
        b = self.pre("Grep", {"pattern": "foo"})
        c = self.pre("Grep", {"pattern": "foo"})
        self.assertEqual((a.returncode, b.returncode), (0, 0))
        self.assertEqual(c.returncode, 2)
        self.assertEqual(c.stderr.strip(), "BLOCKED loop: Grep repeated 3 times; try a different approach")
        self.assertEqual(c.stdout, "")

    def test_ledger_records_the_loop_block(self):
        for _ in range(3):
            self.pre("Grep", {"pattern": "foo"})
        last = self.lines()[-1]
        self.assertEqual(last["decision"], "block")
        self.assertEqual(last["event"], "PreToolUse")
        self.assertIn("BLOCKED loop: Grep repeated 3 times", last["reason"])

    def test_different_input_or_other_agent_does_not_count(self):
        self.pre("Grep", {"pattern": "foo"})
        self.pre("Grep", {"pattern": "bar"})
        self.pre("Grep", {"pattern": "foo"}, agent="agent-2")
        self.assertEqual(self.pre("Grep", {"pattern": "foo"}).returncode, 0)  # 2nd for agent-1
        self.assertEqual(self.pre("Grep", {"pattern": "bar"}).returncode, 0)  # 2nd for agent-1

    def test_key_order_in_tool_input_does_not_hide_a_loop(self):
        self.pre("Bash", {"command": "ls", "description": "d"})
        self.pre("Bash", {"description": "d", "command": "ls"})
        self.assertEqual(self.pre("Bash", {"command": "ls", "description": "d"}).returncode, 2)

    def test_it_keeps_blocking_after_the_third(self):
        for _ in range(3):
            self.pre("Grep", {"pattern": "foo"})
        self.assertEqual(self.pre("Grep", {"pattern": "foo"}).returncode, 2)


    # R1-39. Jackson: "running in a loop". A helper that fixes a file must re-read it after each edit; that is not a loop.
    def test_R1_39_reading_a_file_again_after_each_edit_is_not_a_loop(self):
        read = {"file_path": "/work/f.py"}
        edit = {"file_path": "/work/f.py", "old_string": "a", "new_string": "b"}
        edit2 = {"file_path": "/work/f.py", "old_string": "b", "new_string": "c"}
        steps = [("Read", read), ("Edit", edit), ("Read", read), ("Edit", edit2), ("Read", read), ("Read", read)]
        codes = [self.pre(t, i).returncode for t, i in steps]
        self.assertEqual(codes, [0, 0, 0, 0, 0, 0])

    def test_R1_39_reading_the_same_file_three_times_with_no_edit_is_still_a_loop(self):
        read = {"file_path": "/work/f.py"}
        codes = [self.pre("Read", read).returncode for _ in range(3)]
        self.assertEqual(codes, [0, 0, 2])

    def test_R1_39_an_edit_does_not_hide_an_alternating_loop_of_other_calls(self):
        # A, B, A, B, A with no edit between is still the 3rd A
        a, b = {"pattern": "x"}, {"pattern": "y"}
        codes = [self.pre("Grep", i).returncode for i in (a, b, a, b, a)]
        self.assertEqual(codes[-1], 2)

    def test_R1_39_the_same_edit_repeated_three_times_is_still_a_loop(self):
        edit = {"file_path": "/work/f.py", "old_string": "a", "new_string": "b"}
        codes = [self.pre("Edit", edit).returncode for _ in range(3)]
        self.assertEqual(codes, [0, 0, 2])

    def test_R1_39_a_write_also_clears_the_read_count(self):
        read = {"file_path": "/work/f.py"}
        self.pre("Read", read)
        self.pre("Read", read)
        self.pre("Write", {"file_path": "/work/f.py", "content": "z"})
        self.assertEqual(self.pre("Read", read).returncode, 0)


class WasteTests(Base):
    def test_call_over_the_cap_is_blocked(self):
        env = {"TRAIN_MAX_CALLS": "3"}
        for i in range(3):
            self.assertEqual(self.pre("Read", {"file_path": f"/f{i}"}, env=env).returncode, 0)
        r = self.pre("Read", {"file_path": "/f9"}, env=env)
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED waste: 4 tool calls, cap is 3", r.stderr)
        self.assertEqual(self.lines()[-1]["decision"], "block")

    def test_default_cap_is_60(self):
        for i in range(60):
            self.assertEqual(self.pre("Read", {"file_path": f"/f{i}"}).returncode, 0)
        r = self.pre("Read", {"file_path": "/f60"})
        self.assertEqual(r.returncode, 2)
        self.assertIn("cap is 60", r.stderr)

    def test_the_cap_is_per_agent(self):
        env = {"TRAIN_MAX_CALLS": "1"}
        self.assertEqual(self.pre("Read", {"file_path": "/a"}, agent="a1", env=env).returncode, 0)
        self.assertEqual(self.pre("Read", {"file_path": "/a"}, agent="a2", env=env).returncode, 0)
        self.assertEqual(self.pre("Read", {"file_path": "/b"}, agent="a1", env=env).returncode, 2)

    def test_handing_back_is_never_blocked_by_waste_or_loop(self):
        env = {"TRAIN_MAX_CALLS": "1"}
        self.pre("Read", {"file_path": "/a"}, env=env)
        for _ in range(4):
            r = self.pre("SubagentHandback", {"message": "report"}, env=env)
            self.assertEqual(r.returncode, 0, r.stderr)


class DriftTests(Base):
    def roots(self):
        root = os.path.join(self.tmp, "allowed")
        os.makedirs(root)
        return root, {"TRAIN_ALLOWED_ROOTS": root + ":" + os.path.join(self.tmp, "other")}

    def test_path_outside_the_roots_is_blocked(self):
        root, env = self.roots()
        r = self.pre("Read", {"file_path": "/etc/passwd"}, env=env)
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED drift: /etc/passwd is outside the allowed roots", r.stderr)
        self.assertEqual(self.lines()[-1]["decision"], "block")

    def test_path_inside_the_roots_is_allowed(self):
        root, env = self.roots()
        self.assertEqual(self.pre("Read", {"file_path": root + "/sub/x.md"}, env=env).returncode, 0)
        self.assertEqual(self.pre("Glob", {"path": root, "pattern": "*.md"}, env=env).returncode, 0)

    def test_dot_dot_escape_is_blocked(self):
        root, env = self.roots()
        self.assertEqual(self.pre("Read", {"file_path": root + "/../secret"}, env=env).returncode, 2)

    def test_sibling_folder_with_the_same_prefix_is_blocked(self):
        root, env = self.roots()
        self.assertEqual(self.pre("Read", {"file_path": root + "-evil/x"}, env=env).returncode, 2)

    def test_relative_path_is_resolved_against_cwd(self):
        # cwd is tmp/proj, not under tmp/allowed, so a relative path is outside.
        root, env = self.roots()
        self.assertEqual(self.pre("Read", {"file_path": "notes.md"}, env=env).returncode, 2)
        env2 = {"TRAIN_ALLOWED_ROOTS": self.cwd}
        self.assertEqual(self.pre("Read", {"file_path": "notes.md"}, env=env2).returncode, 0)

    def test_a_symlink_out_of_the_root_is_blocked(self):
        root, env = self.roots()
        os.symlink("/etc", os.path.join(root, "link"))
        self.assertEqual(self.pre("Read", {"file_path": root + "/link/hosts"}, env=env).returncode, 2)

    def test_list_valued_paths_are_all_checked(self):
        root, env = self.roots()
        self.assertEqual(self.pre("Read", {"paths": [root + "/a", "/etc/hosts"]}, env=env).returncode, 2)

    # R1-59. Jackson: "drifting from their task". The six jx-*.md agents call the watcher with no environment, so the
    # default roots must come from the hook input itself (cwd, scratchpad_dir; hooks.md lines 734-735).
    def test_R1_59_with_no_env_a_path_outside_the_cwd_is_blocked(self):
        env = {"TRAIN_ALLOWED_ROOTS": None}
        outside = os.path.join(self.tmp, "home", ".ssh", "config")
        r = self.pre("Read", {"file_path": outside}, env=env)
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED drift", r.stderr)
        self.assertEqual(self.lines()[-1]["decision"], "block")

    def test_R1_59_with_no_env_a_write_outside_the_cwd_is_blocked(self):
        env = {"TRAIN_ALLOWED_ROOTS": None}
        r = self.pre("Edit", {"file_path": os.path.join(self.tmp, "other", "f.py"), "old_string": "a",
                              "new_string": "b"}, env=env)
        self.assertEqual(r.returncode, 2)

    def test_R1_59_with_no_env_paths_inside_the_cwd_are_allowed(self):
        env = {"TRAIN_ALLOWED_ROOTS": None}
        self.assertEqual(self.pre("Read", {"file_path": self.cwd + "/sub/x.md"}, env=env).returncode, 0)
        self.assertEqual(self.pre("Read", {"file_path": "notes.md"}, env=env).returncode, 0)
        self.assertEqual(self.pre("Grep", {"pattern": "x"}, env=env).returncode, 0)

    def test_R1_59_with_no_env_the_scratchpad_dir_from_the_hook_input_is_allowed(self):
        env = {"TRAIN_ALLOWED_ROOTS": None}
        pad = os.path.join(self.tmp, "pad")
        os.makedirs(pad)
        self.assertEqual(self.pre("Write", {"file_path": pad + "/n.txt", "content": "x"}, env=env,
                                  scratchpad_dir=pad).returncode, 0)
        self.assertEqual(self.pre("Write", {"file_path": pad + "/n.txt", "content": "x"}, env=env).returncode, 2)

    def test_R1_59_an_empty_env_value_means_the_default_not_unchecked(self):
        r = self.pre("Read", {"file_path": "/etc/passwd"}, env={"TRAIN_ALLOWED_ROOTS": ""})
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED drift", r.stderr)

    def test_R1_59_with_no_env_and_no_cwd_a_path_call_fails_closed(self):
        env = {"TRAIN_ALLOWED_ROOTS": None}
        p = self.base("PreToolUse", tool_name="Read", tool_input={"file_path": "/etc/passwd"})
        del p["cwd"]
        r = self.run_hook(p, env=env)
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED watcher error", r.stderr)

    def test_a_tool_with_no_path_is_not_drift(self):
        root, env = self.roots()
        self.assertEqual(self.pre("Grep", {"pattern": "x"}, env=env).returncode, 0)

    def test_a_path_that_is_not_text_fails_closed(self):
        root, env = self.roots()
        r = self.pre("Read", {"file_path": 7}, env=env)
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED watcher error", r.stderr)


class FailingTests(Base):
    def test_three_failures_record_failing_without_blocking(self):
        for _ in range(3):
            r = self.tool_fails()
            self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))
        rows = [x for x in self.lines() if x["event"] == "PostToolUseFailure"]
        self.assertEqual([x["decision"] for x in rows], ["counted", "counted", "failing"])
        self.assertIn("3 tool failures", rows[-1]["reason"])

    def test_failures_are_counted_per_agent(self):
        self.tool_fails("a1")
        self.tool_fails("a1")
        self.tool_fails("a2")
        self.assertEqual(self.lines()[-1]["decision"], "counted")


class StopTests(Base):
    def test_zero_tool_calls_is_blocked_with_json_and_exit_0(self):
        r = self.stop()
        self.assertEqual(r.returncode, 0)
        out = json.loads(r.stdout)
        self.assertEqual(out["decision"], "block")
        self.assertIn("0 tool calls", out["reason"])
        self.assertEqual(self.lines()[-1]["decision"], "block")

    def test_only_a_handback_call_still_counts_as_zero_work(self):
        self.pre("SubagentHandback", {"message": "all done"})
        self.assertEqual(json.loads(self.stop().stdout)["decision"], "block")

    def test_an_agent_that_did_work_may_stop(self):
        self.pre("Read", {"file_path": "/a"})
        r = self.stop()
        self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))
        self.assertEqual(self.lines()[-1]["decision"], "allow")

    def test_it_never_blocks_more_than_twice(self):
        self.assertIn("block", self.stop().stdout)
        self.assertIn("block", self.stop().stdout)
        r = self.stop()
        self.assertEqual((r.returncode, r.stdout), (0, ""))
        last = self.lines()[-1]
        self.assertEqual(last["decision"], "allow-at-cap")  # R1-61: an explicit value, not a word in the reason
        self.assertIn("cap", last["reason"])
        self.assertTrue(last["next"])

    def test_the_stop_cap_is_per_agent(self):
        self.stop("a1")
        self.stop("a1")
        self.assertIn("block", self.stop("a2").stdout)


class LedgerAndFailClosedTests(Base):
    def test_every_decision_writes_a_ledger_line_with_the_asked_fields(self):
        self.pre("Read", {"file_path": "/a"})
        self.tool_fails()
        self.stop()
        rows = self.lines()
        self.assertEqual([r["event"] for r in rows], ["PreToolUse", "PostToolUseFailure", "SubagentStop"])
        for row in rows:
            for k in ("session_id", "agent_id", "agent_type", "cwd", "event", "decision", "reason"):
                self.assertIn(k, row)
            self.assertEqual(row["session_id"], "sess-1")
            self.assertEqual(row["agent_id"], "agent-1")
            self.assertEqual(row["agent_type"], "station-research")
            self.assertEqual(row["cwd"], self.cwd)

    def test_watcher_rows_carry_the_train_run_id_so_trace_finds_them(self):
        # US10 (Jackson: "trace it back to the session, to the agent, to the project")
        ledger_tool = os.path.join(os.path.dirname(WATCHER), "train_ledger.py")
        e = {"TRAIN_LEDGER": self.ledger, "PATH": os.environ.get("PATH", "")}
        made = subprocess.run([sys.executable, "-I", ledger_tool, "new-run", "--project", "p1"],
                              capture_output=True, text=True, env=e)
        self.assertEqual(made.returncode, 0, made.stderr)
        run = made.stdout.strip().split()[-1]
        for _ in range(3):
            self.pre("Read", {"file_path": "/a"}, agent="agent-9", env={"TRAIN_RUN_ID": run})
        rows = [r for r in self.lines() if r.get("kind") == "watcher"]
        self.assertTrue(rows)
        self.assertTrue(all(r["run"] == run for r in rows))
        tr = subprocess.run([sys.executable, "-I", ledger_tool, "trace", "--run", run],
                            capture_output=True, text=True, env=e)
        self.assertEqual(tr.returncode, 0, tr.stderr)
        self.assertIn("agent-9", tr.stdout)

    def test_every_block_and_failing_row_says_what_happens_next(self):
        # Jackson, 2026-11-05: "Add next-step field"
        for _ in range(3):
            self.pre("Read", {"file_path": "/a"})
        for _ in range(5):
            self.tool_fails()
        self.stop(agent="agent-2")
        rows = self.lines()
        flagged = [r for r in rows if r["decision"] in ("block", "failing", "error")]
        self.assertTrue(any(r["event"] == "PreToolUse" for r in flagged))
        self.assertTrue(any(r["event"] == "PostToolUseFailure" for r in flagged))
        self.assertTrue(any(r["event"] == "SubagentStop" for r in flagged))
        for r in flagged:
            self.assertTrue(r.get("next"), r)
        plain = [r for r in rows if r["decision"] in ("allow", "counted")]
        self.assertTrue(plain)
        self.assertTrue(all(r["next"] is None for r in plain))

    # R1-61. Jackson: "so that agents are not failing in silence". A fault in the watcher must never trap a helper
    # that is trying to hand its report back, and every kind of error row must say what really happens next.
    def test_R1_61_handback_gets_through_a_broken_state_file(self):
        self.pre()
        for name in [n for n in os.listdir(self.state) if n.endswith(".json")]:
            with open(os.path.join(self.state, name), "w") as f:
                f.write("garbage")
        r = self.pre("SubagentHandback", {"message": "report"})
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_R1_61_handback_gets_through_an_unwritable_ledger_and_says_so(self):
        os.makedirs(self.ledger)
        r = self.pre("SubagentHandback", {"message": "report"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("watcher error", r.stderr)  # not silent: the fault is still reported

    def test_R1_61_an_unwritable_ledger_still_blocks_other_tools(self):
        os.makedirs(self.ledger)
        self.assertEqual(self.pre("Read", {"file_path": "/a"}).returncode, 2)

    def test_R1_61_error_rows_say_what_really_happens_for_each_event(self):
        # make the state file unreadable for each event in turn, so the watcher itself errors
        def break_state(agent):
            self.pre(agent=agent)
            for name in os.listdir(self.state):
                if name.startswith(agent) and name.endswith(".json"):
                    with open(os.path.join(self.state, name), "w") as f:
                        f.write("garbage")
        break_state("a-pre")
        self.pre(agent="a-pre")
        break_state("a-fail")
        self.tool_fails("a-fail")
        break_state("a-stop")
        self.stop("a-stop")
        errs = {r["event"]: r for r in self.lines() if r["decision"] == "error"}
        self.assertEqual(set(errs), {"PreToolUse", "PostToolUseFailure", "SubagentStop"})
        for r in errs.values():
            self.assertTrue(r.get("next"), r)
        self.assertIn("call", errs["PreToolUse"]["next"])
        self.assertNotIn("refused", errs["PostToolUseFailure"]["next"])  # a failed call cannot be refused after the fact
        self.assertIn("sent back", errs["SubagentStop"]["next"])
        self.assertEqual(len({r["next"] for r in errs.values()}), 3)

    def test_R1_61_the_stop_cap_row_keeps_its_next_step_whatever_the_reason_says(self):
        code = ("import sys; sys.path.insert(0, %r); import train_watcher as t; "
                "print(t.next_step('SubagentStop', 'allow-at-cap', 'any words at all')); "
                "print(t.next_step('SubagentStop', 'allow', 'the word cap is here')); "
                "print(t.next_step('PreToolUse', 'allow', 'ok'))" % HERE)
        r = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True,
                           env={"PATH": os.environ.get("PATH", "")})
        self.assertEqual(r.returncode, 0, r.stderr)
        first, second, third = r.stdout.split("\n")[:3]
        self.assertNotEqual(first, "None")
        self.assertEqual((second, third), ("None", "None"))

    def test_watcher_rows_without_a_train_run_id_say_so(self):
        self.pre("Read", {"file_path": "/a"})
        self.assertIsNone(self.lines()[0]["run"])

    def test_the_main_session_without_agent_id_is_tracked_by_session(self):
        p = self.base("PreToolUse", tool_name="Read", tool_input={"file_path": "/a"})
        del p["agent_id"]
        del p["agent_type"]
        codes = [self.run_hook(p).returncode for _ in range(3)]
        self.assertEqual(codes, [0, 0, 2])
        self.assertIsNone(self.lines()[-1]["agent_id"])

    def test_bad_json_fails_closed(self):
        r = self.run_hook(None, raw="{not json")
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED watcher error", r.stderr)

    def test_pre_tool_use_without_a_tool_name_fails_closed(self):
        r = self.run_hook(self.base("PreToolUse"))
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED watcher error", r.stderr)

    def test_a_bad_cap_setting_fails_closed_with_the_reason(self):
        r = self.pre(env={"TRAIN_MAX_CALLS": "lots"})
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED watcher error", r.stderr)
        self.assertIn("TRAIN_MAX_CALLS", r.stderr)

    def test_a_broken_state_file_fails_closed(self):
        self.pre()
        names = [n for n in os.listdir(self.state) if n.endswith(".json")]
        self.assertTrue(names)
        for name in names:
            with open(os.path.join(self.state, name), "w") as f:
                f.write("garbage")
        r = self.pre()
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED watcher error", r.stderr)

    def test_an_unwritable_ledger_blocks_a_tool_call(self):
        os.makedirs(self.ledger)  # a folder where the file should be
        r = self.pre()
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED watcher error", r.stderr)

    def test_a_crash_on_subagent_stop_prints_block_json(self):
        os.makedirs(self.ledger)
        r = self.stop()
        self.assertEqual(r.returncode, 0)
        out = json.loads(r.stdout)
        self.assertEqual(out["decision"], "block")
        self.assertIn("watcher error", out["reason"])

    def test_a_crash_on_failure_event_exits_2_so_claude_sees_it(self):
        os.makedirs(self.ledger)
        r = self.tool_fails()
        self.assertEqual(r.returncode, 2)
        self.assertIn("watcher error", r.stderr)

    def test_an_event_it_does_not_watch_is_logged_and_allowed(self):
        r = self.run_hook(self.base("PostToolUse", tool_name="Read", tool_input={}))
        self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))
        self.assertEqual(self.lines()[-1]["decision"], "ignored")

    def test_unsafe_agent_id_cannot_escape_the_state_folder(self):
        r = self.pre(agent="../../escape")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "escape.json")))
        self.assertFalse(os.path.exists(os.path.join(os.path.dirname(self.tmp), "escape.json")))
        for n in os.listdir(self.state):
            self.assertNotIn("..", n)

    def test_parallel_identical_calls_are_counted_exactly(self):
        with ThreadPoolExecutor(6) as ex:
            codes = list(ex.map(lambda _: self.pre("Grep", {"pattern": "p"}).returncode, range(6)))
        self.assertEqual(sorted(codes), [0, 0, 2, 2, 2, 2])
        self.assertEqual(len(self.lines()), 6)

    def test_default_paths_live_under_the_workspace_checks_folder(self):
        # With no env override the watcher must point at J/checks/ (the jackson-richards checks folder).
        code = ("import sys; sys.path.insert(0, %r); import train_watcher as t; "
                "print(t.default_ledger()); print(t.default_state_dir())" % HERE)
        r = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True,
                           env={"PATH": os.environ.get("PATH", "")})
        self.assertEqual(r.returncode, 0, r.stderr)
        ledger, state = r.stdout.split("\n")[:2]
        self.assertTrue(ledger.endswith("/jackson-richards/checks/train-ledger.jsonl"), ledger)
        self.assertTrue(state.endswith("/jackson-richards/checks/train-watch"), state)


if __name__ == "__main__":
    unittest.main()
