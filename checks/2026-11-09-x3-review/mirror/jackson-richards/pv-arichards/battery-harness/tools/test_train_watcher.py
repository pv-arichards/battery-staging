"""Tests for what Jackson asked (US6, US7): "if an agent is skipping steps, blocked, failing, running in a loop, wasting
tokens, or drifting from their task, the main agent must catch this" and "so that agents are not failing in silence".

Each test feeds a fake hook JSON to tools/train_watcher.py through a subprocess, the way Claude Code does, with its own
temp state folder and ledger. One test (or more) per rule: a known-bad helper is blocked and the ledger records it.
Run: python3 -I tools/test_train_watcher.py"""
import json
import threading
import time
import os
import shutil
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
    def tool_fails(self, agent="agent-1", tool="Read"):  # not Bash: a Bash failure is also compared against the locked files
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
        self.pre("Grep", {"pattern": "ls", "path": "/a"})
        self.pre("Grep", {"path": "/a", "pattern": "ls"})
        self.assertEqual(self.pre("Grep", {"pattern": "ls", "path": "/a"}).returncode, 2)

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

    # Jackson, 2026-11-06: "Same-file change": a change resets the count of identical reads only if the change was to
    # the same file being re-read.
    def test_same_file_change_an_edit_to_another_file_does_not_reset_the_read_count(self):
        read = {"file_path": "/work/a.py"}
        edit_b = {"file_path": "/work/b.py", "old_string": "a", "new_string": "b"}
        codes = [self.pre("Read", read).returncode, self.pre("Read", read).returncode,
                 self.pre("Edit", edit_b).returncode, self.pre("Read", read).returncode]
        self.assertEqual(codes, [0, 0, 0, 2])

    def test_same_file_change_an_edit_to_the_same_file_resets_the_read_count(self):
        read = {"file_path": "/work/a.py"}
        edit_a = {"file_path": "/work/a.py", "old_string": "a", "new_string": "b"}
        codes = [self.pre("Read", read).returncode, self.pre("Read", read).returncode,
                 self.pre("Edit", edit_a).returncode, self.pre("Read", read).returncode]
        self.assertEqual(codes, [0, 0, 0, 0])

    def test_same_file_change_a_read_that_names_no_path_is_never_reset_by_an_edit(self):
        grep = {"pattern": "foo"}
        edit_a = {"file_path": "/work/a.py", "old_string": "a", "new_string": "b"}
        codes = [self.pre("Grep", grep).returncode, self.pre("Grep", grep).returncode,
                 self.pre("Edit", edit_a).returncode, self.pre("Grep", grep).returncode]
        self.assertEqual(codes, [0, 0, 0, 2])


class WasteTests(Base):
    def test_call_over_the_cap_is_blocked(self):
        env = {"TRAIN_MAX_CALLS": "3"}
        for i in range(3):
            self.assertEqual(self.pre("Read", {"file_path": f"/f{i}"}, env=env).returncode, 0)
        r = self.pre("Read", {"file_path": "/f9"}, env=env)
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED waste: 4 tool calls, cap is 3", r.stderr)
        self.assertEqual(self.lines()[-1]["decision"], "block")

    # Jackson, 2026-11-06: "Set it from data" - 40 is just above the busiest finished helper (34 actions) across
    # today's 297 review helpers.
    def test_default_cap_is_40_the_40th_call_is_allowed_and_the_41st_is_blocked(self):
        for i in range(40):
            self.assertEqual(self.pre("Read", {"file_path": f"/f{i}"}).returncode, 0)
        r = self.pre("Read", {"file_path": "/f40"})
        self.assertEqual(r.returncode, 2)
        self.assertIn("cap is 40", r.stderr)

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

    # G43 (rail-plan.md; rail-map-watcher.md G1): the six review helpers hand back through StructuredOutput.
    def test_G43_structured_output_is_allowed_after_the_waste_limit_and_after_a_loop(self):
        env = {"TRAIN_MAX_CALLS": "1"}
        for _ in range(3):
            self.pre("Read", {"file_path": "/a"}, env=env)
        for _ in range(4):
            r = self.pre("StructuredOutput", {"verdict": "ok"}, env=env)
            self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.lines()[-1]["decision"], "allow")
        self.assertEqual(self.lines()[-1]["tool_name"], "StructuredOutput")

    def test_G43_structured_output_does_not_raise_the_call_count(self):
        env = {"TRAIN_MAX_CALLS": "2"}
        self.pre("Read", {"file_path": "/a"}, env=env)
        self.pre("StructuredOutput", {"verdict": "ok"}, env=env)
        self.assertEqual(self.pre("Read", {"file_path": "/b"}, env=env).returncode, 0)
        self.assertEqual(self.pre("Read", {"file_path": "/c"}, env=env).returncode, 2)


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

    # R1-32 (the one high finding of the latest review). Jackson: the watcher catches a helper "drifting from their
    # task"; it must not stop helpers from doing the task. So reading tools may read under two default read roots
    # (mine: where the rules and sources live); writing tools stay in the cwd and scratchpad_dir.
    def test_R1_32_with_no_env_a_read_under_the_workspace_root_is_allowed(self):
        env = {"TRAIN_ALLOWED_ROOTS": None}
        src = "/Users/andre.richardson/Documents/jackson-richards/AGENTS-like.md"
        for tool, inp in (("Read", {"file_path": src}),
                          ("Grep", {"pattern": "x", "path": "/Users/andre.richardson/Documents/jackson-richards"}),
                          ("Glob", {"pattern": "*.md", "path": "/Users/andre.richardson/.claude/skills"})):
            self.assertEqual(self.pre(tool, inp, env=env).returncode, 0, tool)

    def test_R1_32_with_no_env_a_write_under_the_workspace_root_is_blocked(self):
        env = {"TRAIN_ALLOWED_ROOTS": None}
        src = "/Users/andre.richardson/Documents/jackson-richards/AGENTS-like.md"
        for tool in ("Write", "Edit", "NotebookEdit", "MultiEdit"):
            r = self.pre(tool, {"file_path": src, "content": "x"}, env=env)
            self.assertEqual(r.returncode, 2, tool)
            self.assertIn("BLOCKED drift", r.stderr)

    def test_R1_32_with_no_env_a_read_of_ssh_config_is_still_blocked(self):
        env = {"TRAIN_ALLOWED_ROOTS": None}
        r = self.pre("Read", {"file_path": "/Users/andre.richardson/.ssh/config"}, env=env)
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED drift", r.stderr)

    def test_R1_32_a_sibling_of_the_read_root_is_still_blocked(self):
        env = {"TRAIN_ALLOWED_ROOTS": None}
        r = self.pre("Read", {"file_path": "/Users/andre.richardson/Documents/jackson-richards-evil/x"}, env=env)
        self.assertEqual(r.returncode, 2)

    def test_R1_32_the_env_setting_still_overrides_the_read_roots(self):
        root, env = self.roots()
        r = self.pre("Read", {"file_path": "/Users/andre.richardson/Documents/jackson-richards/x.md"}, env=env)
        self.assertEqual(r.returncode, 2)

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

    def test_G43_only_a_structured_output_call_still_counts_as_zero_work(self):
        self.pre("StructuredOutput", {"verdict": "ok"})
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


class WatcherBreakTests(Base):
    """G45: the error stop-block has its own count (same cap as the zero-call stop-block); a ledger fault is not silent."""

    def cap(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("tw_cap", WATCHER)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.STOP_BLOCK_CAP

    def break_state(self, agent):
        self.pre(agent=agent)
        for name in os.listdir(self.state):
            if name.startswith(agent) and name.endswith(".json"):
                with open(os.path.join(self.state, name), "w") as f:
                    f.write("garbage")

    def test_G45_a_broken_watcher_blocks_a_stop_at_most_the_cap_then_allows(self):
        cap = self.cap()
        self.break_state("a-brk")
        for _ in range(cap):
            self.assertIn("block", self.stop("a-brk").stdout)
        r = self.stop("a-brk")
        self.assertEqual((r.returncode, r.stdout), (0, ""))

    def test_G45_the_error_stop_count_is_per_agent(self):
        cap = self.cap()
        self.break_state("a-one")
        self.break_state("a-two")
        for _ in range(cap + 1):
            self.stop("a-one")
        self.assertIn("block", self.stop("a-two").stdout)

    def test_G45_a_ledger_failure_prints_a_plain_error_on_a_stop(self):
        self.break_state("a-led")
        r = self.stop("a-led", env={"TRAIN_LEDGER": self.tmp})  # a folder where the ledger file should be
        self.assertIn("ledger not written", r.stderr)
        self.assertIn("JSONDecodeError", r.stderr)  # the error that could not be recorded is named

    def test_G45_a_ledger_failure_prints_a_plain_error_on_a_tool_call(self):
        os.makedirs(self.ledger)
        r = self.pre("Read", {"file_path": "/a"})
        self.assertEqual(r.returncode, 2)
        self.assertIn("ledger not written", r.stderr)

class LockedFilesTests(Base):
    """Jackson, 2026-11-06: "Lock the train's own files". A helper may not write to the train's own files."""
    B = os.path.dirname(HERE)
    WORKSPACE = os.path.dirname(os.path.dirname(B))
    HOME_AGENTS = os.path.expanduser("~/.claude/agents")

    def locked_places(self):
        b = self.B
        return {
            "tools": b + "/tools/train_watcher.py",
            "tools-new-file": b + "/tools/brand_new_file.py",
            "agents": b + "/.claude/agents/jx-fixer.md",
            "audit workflow": b + "/.claude/skills/jx-audit-tree-shake/workflow.js",
            "audit tests": b + "/.claude/skills/jx-audit-tree-shake/tests/t.js",
            "review skill": b + "/.claude/skills/bat-code-review-workflow/SKILL.md",
            "home agents": self.HOME_AGENTS + "/jx-fixer.md",
            "copilot runs": self.WORKSPACE + "/checks/copilot-runs/run1.json",
        }

    def check_blocked(self, tool, key, path, env=None):
        r = self.pre(tool, {key: path}, env=env)
        self.assertEqual(r.returncode, 2, "%s %s was not blocked" % (tool, path))
        self.assertIn("BLOCKED drift:", r.stderr)
        self.assertIn("is one of the train's own files", r.stderr)
        return r

    def test_a_write_to_every_locked_place_is_blocked(self):
        for name, path in self.locked_places().items():
            with self.subTest(place=name):
                self.check_blocked("Write", "file_path", path)

    # Hole H4 (J/checks/2026-11-07-train-independent-check.md): helpers could write Copilot's log and manifests, his saved
    # messages, the settings files, AGENTS.md and CLAUDE.md. Each is now one of the locked places.
    def h4_places(self):
        b, ws, home = self.B, self.WORKSPACE, os.path.expanduser("~/.claude")
        return [ws + "/checks/copilot-runs.jsonl", ws + "/checks/copilot-manifests/r1.manifest.json",
                ws + "/sq-private/his-words.json", ws + "/checks/copilot-staging/r1/attempt-1/work/x.md",
                b + "/.claude/settings.json", b + "/.claude/settings.local.json",
                ws + "/.claude/settings.json", ws + "/.claude/settings.local.json", home + "/settings.json",
                b + "/AGENTS.md", b + "/CLAUDE.md", ws + "/AGENTS.md", ws + "/CLAUDE.md", home + "/CLAUDE.md"]

    def test_H4_a_write_to_each_newly_locked_file_is_blocked(self):
        for path in self.h4_places():
            for tool in ("Write", "Edit"):
                with self.subTest(path=path, tool=tool):
                    self.check_blocked(tool, "file_path", path, env={"TRAIN_ALLOWED_ROOTS": self.WORKSPACE})

    # Found by the re-check (J/checks/2026-11-07-train-holes-recheck.md, N1): this Mac's disk ignores letter case, so
    # "Tools/bat_train.py" is the real tools/bat_train.py. A locked path written with other letter case is still locked.
    def test_N1_a_locked_path_in_other_letter_case_is_blocked(self):
        b, ws = self.B, self.WORKSPACE
        for path in (b + "/Tools/bat_train.py", b + "/agents.md", b + "/claude.md", ws + "/Checks/copilot-runs.jsonl",
                     ws + "/checks/COPILOT-RUNS.jsonl", b + "/.claude/SETTINGS.json", b + "/.Claude/Agents/jx-fixer.md"):
            with self.subTest(path=path):
                self.check_blocked("Write", "file_path", path, env={"TRAIN_ALLOWED_ROOTS": ws})

    def test_edit_notebookedit_and_multiedit_are_blocked_too(self):
        p = self.B + "/tools/train_watcher.py"
        self.check_blocked("Edit", "file_path", p)
        self.check_blocked("MultiEdit", "file_path", p)
        self.check_blocked("NotebookEdit", "notebook_path", p)

    def test_the_run_log_named_by_train_ledger_is_locked(self):
        mine = os.path.join(self.tmp, "my-log.jsonl")
        self.check_blocked("Write", "file_path", mine, env={"TRAIN_LEDGER": mine})

    def test_the_watchers_own_state_folder_is_locked(self):
        self.check_blocked("Write", "file_path", self.state + "/agent-1.json")  # TRAIN_WATCH_DIR is set by setUp

    def test_the_default_run_log_and_state_folder_are_locked(self):
        # asked by a function call, not a real hook call, so the real checks/ folder is not written to by this test
        code = ("import sys; sys.path.insert(0, %r); import train_watcher as w; print('\\n'.join(w.locked_places()))"
                % HERE)
        env = {"PATH": os.environ.get("PATH", "")}  # no TRAIN_LEDGER, no TRAIN_WATCH_DIR: the defaults
        out = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, env=env).stdout
        places = out.split("\n")
        self.assertIn(self.WORKSPACE + "/checks/train-ledger.jsonl", places)
        self.assertIn(self.WORKSPACE + "/checks/train-watch", places)

    def test_a_path_with_dot_dot_that_lands_in_a_locked_place_is_blocked(self):
        sneaky = os.path.relpath(self.B + "/tools/train_watcher.py", self.cwd)  # a relative path full of ".."
        self.check_blocked("Write", "file_path", os.path.join(self.B, "docs", "..", "tools", "x.py"))
        self.check_blocked("Write", "file_path", sneaky)

    def test_a_link_that_resolves_into_a_locked_place_is_blocked(self):
        link = os.path.join(self.tmp, "sneaky-link")
        os.symlink(self.B + "/tools", link)
        self.check_blocked("Write", "file_path", link + "/train_watcher.py")
        self.check_blocked("Write", "file_path", link + "/new.py")

    def test_a_write_to_the_work_folder_elsewhere_is_still_allowed(self):
        env = {"TRAIN_ALLOWED_ROOTS": self.WORKSPACE}
        for path in (self.WORKSPACE + "/notes/plan.md", self.B + "/docs/specs/x.md",
                     self.B + "/.claude/skills/some-other-skill/SKILL.md"):
            with self.subTest(path=path):
                r = self.pre("Write", {"file_path": path}, env=env)
                self.assertEqual((r.returncode, r.stderr), (0, ""))

    def test_a_read_of_a_locked_file_is_allowed(self):
        for tool, key in (("Read", "file_path"), ("Grep", "path"), ("Glob", "path")):
            with self.subTest(tool=tool):
                r = self.pre(tool, {key: self.B + "/tools/train_watcher.py"})
                self.assertEqual((r.returncode, r.stderr), (0, ""))

    def test_the_block_reason_says_the_next_step_in_plain_words(self):
        r = self.check_blocked("Write", "file_path", self.B + "/tools/train_watcher.py")
        self.assertIn("hand back", r.stderr)



class BashCheckTests(Base):
    """Jackson, 2026-11-06: "Check before and after" (kept: "Keep check before/after"). A Bash call may write anywhere,
    so the locked places are fingerprinted before it and compared after it. Everything here runs on a scratch copy of
    the harness: the watcher is copied into a scratch folder, so the locked places, the state folder, the run log and
    the home agents folder are all scratch. The real checks/train-watch/ and checks/train-ledger.jsonl are never used."""
    STOP = ("; the run stops and goes to Jackson; restore the files from the backup before anything else")

    def setUp(self):
        super().setUp()
        self.ws = os.path.join(self.tmp, "ws")
        self.b = os.path.join(self.ws, "pv", "B")
        self.home = os.path.join(self.tmp, "home")
        for d in ("tools", ".claude/agents", ".claude/skills/jx-audit-tree-shake", ".claude/skills/bat-code-review-workflow"):
            os.makedirs(os.path.join(self.b, d))
        os.makedirs(os.path.join(self.ws, "checks", "copilot-runs"))
        os.makedirs(os.path.join(self.home, ".claude", "agents"))
        self.watcher = os.path.join(self.b, "tools", "train_watcher.py")
        shutil.copy(WATCHER, self.watcher)
        self.files = {"tools": self.b + "/tools/a.py", "agents": self.b + "/.claude/agents/x.md",
                      "home": self.home + "/.claude/agents/h.md", "runs": self.ws + "/checks/copilot-runs/r.json"}
        for path in self.files.values():
            with open(path, "w") as f:
                f.write("first " + path)
        self.state = os.path.join(self.ws, "checks", "train-watch")
        self.ledger = os.path.join(self.ws, "checks", "train-ledger.jsonl")
        self.env.update({"HOME": self.home, "TRAIN_WATCH_DIR": self.state, "TRAIN_LEDGER": self.ledger})
        self.assertNotIn(os.path.dirname(HERE), self.watcher)  # never the real harness

    def run_hook(self, payload, env=None, raw=None):
        e = dict(self.env)
        e.update(env or {})
        data = raw if raw is not None else json.dumps(payload)
        return subprocess.run([sys.executable, "-I", self.watcher], input=data, capture_output=True, text=True, env=e)

    def bash(self, event, call="toolu_1", agent="agent-1"):
        return self.run_hook(self.base(event, agent, tool_name="Bash", tool_use_id=call,
                                       tool_input={"command": "echo hi"}))

    def write(self, path, text="changed"):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(text)

    def assert_stop(self, r, *names):
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, "")
        self.assertTrue(r.stderr.startswith("BLOCKED locked-file change: "), r.stderr)
        self.assertTrue(r.stderr.strip().endswith(self.STOP), r.stderr)
        for name in names:
            self.assertIn(name, r.stderr)
        row = self.lines()[-1]
        self.assertEqual(row["decision"], "block")
        for name in names:
            self.assertIn(name, row["reason"])

    def test_a_bash_call_that_edits_a_locked_file_is_a_stop_naming_it(self):
        for key, path in self.files.items():
            with self.subTest(place=key):
                call = "toolu_" + key
                self.assertEqual(self.bash("PreToolUse", call, "agent-" + key).returncode, 0)  # own helper: no loop count
                self.write(path)
                self.assert_stop(self.bash("PostToolUse", call, "agent-" + key), path)

    # Hole H4: a Bash call that changes a settings, AGENTS.md or CLAUDE.md file is a stop, like the other locked files.
    def test_H4_a_bash_call_that_changes_settings_or_rules_files_is_a_stop(self):
        for path in (self.b + "/.claude/settings.json", self.ws + "/.claude/settings.local.json",
                     self.home + "/.claude/settings.json", self.b + "/AGENTS.md", self.ws + "/CLAUDE.md",
                     self.home + "/.claude/CLAUDE.md"):
            with self.subTest(path=path):
                call = "toolu_" + str(abs(hash(path)))
                self.assertEqual(self.bash("PreToolUse", call, "agent-" + call).returncode, 0)
                self.write(path)
                self.assert_stop(self.bash("PostToolUse", call, "agent-" + call), path)

    # (mine, put to Jackson 2026-11-07) Copilot's log, its manifests and his saved messages are written by the main agent's
    # Copilot step, which can run while another run's helper is in a Bash call (trial runs go side by side). So they are
    # blocked for Write and Edit but left out of the Bash before/after compare, or that run would stop for no fault.
    def test_H4_main_agent_copilot_files_are_left_out_of_the_bash_compare(self):
        self.bash("PreToolUse")
        for path in (self.ws + "/checks/copilot-runs.jsonl", self.ws + "/checks/copilot-manifests/r.manifest.json",
                     self.ws + "/sq-private/his-words.json"):
            self.write(path)
        r = self.bash("PostToolUse")
        self.assertEqual((r.returncode, r.stderr), (0, ""))

    # Jackson, 2026-11-07: "Side by side, Copilot waits" and "Stage, then move in". While a runner's Bash call runs, the
    # watcher keeps a "running" mark in <state>/bash-running/, so the Copilot move step can wait for it.
    def running_marks(self):
        d = os.path.join(self.state, "bash-running")
        return sorted(os.listdir(d)) if os.path.isdir(d) else []

    def test_W1_a_bash_call_is_marked_running_until_its_after_check(self):
        self.assertEqual(self.bash("PreToolUse", "toolu_w1").returncode, 0)
        self.assertEqual(self.running_marks(), ["toolu_w1"])
        self.assertEqual(self.bash("PostToolUse", "toolu_w1").returncode, 0)
        self.assertEqual(self.running_marks(), [])

    def test_W1_a_failed_bash_call_clears_its_mark_too(self):
        self.bash("PreToolUse", "toolu_w2")
        self.run_hook(self.base("PostToolUseFailure", "agent-1", tool_name="Bash", tool_use_id="toolu_w2",
                                tool_input={"command": "echo hi"}, error="exit 1"))
        self.assertEqual(self.running_marks(), [])

    def test_W1_the_mark_is_cleared_even_when_the_after_check_stops_the_run(self):
        self.bash("PreToolUse", "toolu_w3")
        self.write(self.files["tools"])
        self.assertEqual(self.bash("PostToolUse", "toolu_w3").returncode, 2)
        self.assertEqual(self.running_marks(), [])

    # X3 (J/checks/2026-11-07-train-recheck-2.md): a mark left by a call whose after-check never ran (a crashed or
    # stopped helper) blocked every later move step, and a move mark left by a killed Copilot step blocked every runner.
    def test_X3_a_helpers_stop_clears_its_own_running_marks_only(self):
        self.bash("PreToolUse", "toolu_mine", "agent-1")
        self.bash("PreToolUse", "toolu_other", "agent-2")
        self.run_hook(self.base("SubagentStop", "agent-1"))
        self.assertEqual(self.running_marks(), ["toolu_other"])

    def test_X3_a_move_mark_from_a_process_that_is_gone_is_cleared_and_the_call_runs(self):
        mark = self.moving("run-99999999")  # copilot_check.py names its mark <run>-<pid>; no such process exists
        start = time.monotonic()
        r = self.run_hook(self.base("PreToolUse", "agent-1", tool_name="Bash", tool_use_id="toolu_d",
                                    tool_input={"command": "echo hi"}), env=self.waits())
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        self.assertLess(time.monotonic() - start, 1.0)
        self.assertFalse(os.path.exists(mark))

    def test_X3_a_move_mark_from_a_live_process_still_holds_the_call(self):
        self.moving("run-%d" % os.getpid())  # this test process is alive
        r = self.run_hook(self.base("PreToolUse", "agent-1", tool_name="Bash", tool_use_id="toolu_l",
                                    tool_input={"command": "echo hi"}), env=self.waits(runner=0.5))
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED wait:", r.stderr)

    def test_W1_a_read_is_not_marked(self):
        self.run_hook(self.base("PreToolUse", "agent-1", tool_name="Read", tool_use_id="toolu_r",
                                tool_input={"file_path": self.files["tools"]}))
        self.assertEqual(self.running_marks(), [])

    # W2, Jackson, 2026-11-07: "Side by side, Copilot waits" and "Set it from data". While Copilot's move step holds its
    # mark in <state>/copilot-moving/, a runner's Bash call waits; past the runner limit (from the measured-times file
    # named by TRAIN_WAITS) it is blocked and goes to Jackson. With no limits file, a wait fails closed.
    def waits(self, runner=1.5, move=1.5):
        path = os.path.join(self.tmp, "train_waits.json")
        with open(path, "w") as f:
            json.dump({"runner_wait_seconds": runner, "move_wait_seconds": move, "source": "test"}, f)
        return {"TRAIN_WAITS": path}

    def moving(self, name="copilot-1"):
        d = os.path.join(self.state, "copilot-moving")
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, name)
        with open(path, "w") as f:
            f.write("x")
        return path

    def test_W2_a_bash_call_waits_for_the_move_step_then_runs(self):
        mark = self.moving()
        threading.Timer(0.5, os.remove, [mark]).start()
        start = time.monotonic()
        r = self.run_hook(self.base("PreToolUse", "agent-1", tool_name="Bash", tool_use_id="toolu_w",
                                    tool_input={"command": "echo hi"}), env=self.waits())
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        self.assertGreaterEqual(time.monotonic() - start, 0.4)
        self.assertEqual(self.running_marks(), ["toolu_w"])

    def test_W2_a_move_step_that_does_not_end_blocks_the_call_and_names_it(self):
        self.moving()
        r = self.run_hook(self.base("PreToolUse", "agent-1", tool_name="Bash", tool_use_id="toolu_x",
                                    tool_input={"command": "echo hi"}), env=self.waits(runner=0.5))
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED wait:", r.stderr)
        self.assertIn("goes to Jackson", r.stderr)
        self.assertEqual(self.running_marks(), [])

    def test_W2_with_no_measured_limits_a_wait_fails_closed(self):
        self.moving()
        r = self.run_hook(self.base("PreToolUse", "agent-1", tool_name="Bash", tool_use_id="toolu_y",
                                    tool_input={"command": "echo hi"}),
                          env={"TRAIN_WAITS": os.path.join(self.tmp, "missing.json")})
        self.assertEqual(r.returncode, 2)
        self.assertIn("wait limits", r.stderr)

    def test_W2_limits_must_be_under_the_600_second_hook_cutoff(self):
        self.moving()
        r = self.run_hook(self.base("PreToolUse", "agent-1", tool_name="Bash", tool_use_id="toolu_z",
                                    tool_input={"command": "echo hi"}), env=self.waits(runner=600))
        self.assertEqual(r.returncode, 2)
        self.assertIn("600", r.stderr)

    def test_W2_with_no_move_step_no_limits_file_is_needed(self):
        r = self.run_hook(self.base("PreToolUse", "agent-1", tool_name="Bash", tool_use_id="toolu_n",
                                    tool_input={"command": "echo hi"}),
                          env={"TRAIN_WAITS": os.path.join(self.tmp, "missing.json")})
        self.assertEqual((r.returncode, r.stderr), (0, ""))

    def test_a_bash_call_that_adds_a_file_is_a_stop_naming_it(self):
        self.bash("PreToolUse")
        new = self.b + "/tools/brand_new.py"
        self.write(new)
        self.assert_stop(self.bash("PostToolUse"), new)

    def test_a_bash_call_that_removes_a_file_is_a_stop_naming_it(self):
        self.bash("PreToolUse")
        os.remove(self.files["agents"])
        self.assert_stop(self.bash("PostToolUse"), self.files["agents"])

    def test_every_changed_file_is_named(self):
        self.bash("PreToolUse")
        self.write(self.files["tools"])
        os.remove(self.files["runs"])
        self.write(self.b + "/.claude/skills/jx-audit-tree-shake/new.js")
        self.assert_stop(self.bash("PostToolUse"), self.files["tools"], self.files["runs"], "new.js")

    def test_a_link_that_is_pointed_somewhere_else_is_a_stop(self):
        link = self.home + "/.claude/agents/link.md"
        os.symlink(self.files["agents"], link)
        self.bash("PreToolUse")
        os.remove(link)
        os.symlink(self.files["tools"], link)
        self.assert_stop(self.bash("PostToolUse"), link)

    def test_a_bash_call_that_changes_nothing_passes(self):
        self.assertEqual(self.bash("PreToolUse").returncode, 0)
        r = self.bash("PostToolUse")
        self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))
        self.assertEqual(self.lines()[-1]["decision"], "allow")

    def test_a_failed_bash_call_that_changed_a_locked_file_is_a_stop(self):
        self.bash("PreToolUse")
        self.write(self.files["tools"])
        r = self.run_hook(self.base("PostToolUseFailure", tool_name="Bash", tool_use_id="toolu_1",
                                    tool_input={"command": "x"}, error="Exit code 1", is_interrupt=False))
        self.assert_stop(r, self.files["tools"])
        self.assertEqual(self.lines()[-1]["event"], "PostToolUseFailure")

    def test_a_failed_bash_call_that_changed_nothing_is_still_counted_not_blocked(self):
        self.bash("PreToolUse")
        r = self.run_hook(self.base("PostToolUseFailure", tool_name="Bash", tool_use_id="toolu_1",
                                    tool_input={"command": "x"}, error="Exit code 1", is_interrupt=False))
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        self.assertEqual(self.lines()[-1]["decision"], "counted")

    def test_the_run_log_may_grow(self):
        self.bash("PreToolUse")
        with open(self.ledger, "a") as f:
            f.write('{"another": "row"}\n')
        r = self.bash("PostToolUse")
        self.assertEqual((r.returncode, r.stderr), (0, ""))

    def test_an_edit_to_earlier_bytes_of_the_run_log_is_a_stop(self):
        self.pre("Read", {"file_path": "/a"})  # the run log has a row before the Bash call starts
        self.bash("PreToolUse")
        with open(self.ledger) as f:
            old = f.read()
        self.write(self.ledger, "X" + old[1:] + "more\n")  # same start length, first byte changed, and longer
        r = self.bash("PostToolUse")
        self.assertEqual(r.returncode, 2)
        self.assertTrue(r.stderr.startswith("BLOCKED locked-file change: "), r.stderr)
        self.assertIn(self.ledger, r.stderr)

    def test_a_shortened_or_removed_run_log_is_a_stop(self):
        self.pre("Read", {"file_path": "/a"})
        self.bash("PreToolUse", "toolu_cut")
        self.write(self.ledger, "")
        self.assertEqual(self.bash("PostToolUse", "toolu_cut").returncode, 2)
        self.bash("PreToolUse", "toolu_gone")
        os.remove(self.ledger)
        self.assertEqual(self.bash("PostToolUse", "toolu_gone").returncode, 2)

    def test_the_watchers_own_state_folder_is_left_out_of_the_compare(self):
        self.bash("PreToolUse")
        self.write(self.state + "/other-helper.json", "{}")
        self.write(self.state + "/other-helper.lock", "")
        r = self.bash("PostToolUse")
        self.assertEqual((r.returncode, r.stderr), (0, ""))

    def test_a_fingerprint_that_cannot_be_saved_blocks_the_call(self):
        self.pre("Read", {"file_path": "/a"})  # creates the state folder and this helper's files
        os.chmod(self.state, 0o500)
        try:
            r = self.bash("PreToolUse")
        finally:
            os.chmod(self.state, 0o700)
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED", r.stderr)
        self.assertIn("fingerprint", r.stderr)

    def test_a_fingerprint_that_cannot_be_taken_blocks_the_call(self):
        unreadable = self.files["tools"]
        os.chmod(unreadable, 0)
        try:
            r = self.bash("PreToolUse")
        finally:
            os.chmod(unreadable, 0o600)
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED", r.stderr)
        self.assertIn(unreadable, r.stderr)

    def test_a_bash_call_with_no_call_id_blocks_because_it_cannot_be_matched(self):
        r = self.run_hook(self.base("PreToolUse", tool_name="Bash", tool_input={"command": "ls"}))
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOCKED", r.stderr)

    def test_an_after_with_no_saved_before_cannot_be_compared_and_says_so(self):
        r = self.bash("PostToolUse", "toolu_never_saved")
        self.assertEqual(r.returncode, 2)
        self.assertIn("fingerprint", r.stderr)

    def test_the_saved_fingerprint_is_used_once(self):
        self.bash("PreToolUse")
        self.assertEqual(self.bash("PostToolUse").returncode, 0)
        self.assertEqual(self.bash("PostToolUse").returncode, 2)

    def test_fingerprints_are_kept_per_helper_and_per_call(self):
        self.bash("PreToolUse", "toolu_1", "agent-1")
        self.write(self.files["tools"])
        self.bash("PreToolUse", "toolu_2", "agent-2")  # taken after the change: sees it as the starting point
        self.assertEqual(self.bash("PostToolUse", "toolu_2", "agent-2").returncode, 0)
        self.assertEqual(self.bash("PostToolUse", "toolu_1", "agent-1").returncode, 2)

    def test_other_tools_are_not_fingerprinted_or_compared(self):
        self.pre("Read", {"file_path": "/a"})
        self.write(self.files["tools"])
        r = self.run_hook(self.base("PostToolUse", tool_name="Read", tool_use_id="toolu_r", tool_input={}))
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        self.assertEqual(self.lines()[-1]["decision"], "ignored")

    def test_a_stop_row_says_what_happens_next(self):
        self.bash("PreToolUse")
        self.write(self.files["tools"])
        self.bash("PostToolUse")
        self.assertIn("Jackson", self.lines()[-1]["next"])

    def test_the_real_state_folder_and_run_log_are_not_used(self):
        self.bash("PreToolUse")
        self.bash("PostToolUse")
        self.assertTrue(os.path.isdir(self.state))
        real = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
        self.assertFalse(self.state.startswith(os.path.join(real, "checks")))
        self.assertFalse(self.ledger.startswith(os.path.join(real, "checks")))


if __name__ == "__main__":
    unittest.main()
