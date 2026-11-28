"""Unit controls for approved plan A3; all writes stay in unit fixtures."""
import copy
from contextlib import contextmanager
import fcntl
import hashlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock
import authorize_action as controller

CONTROL = Path(__file__).absolute().parent
FIXTURES = CONTROL.parent / "runtime" / "unit-fixtures"
SOURCE_CONTRACT = CONTROL / "task-contract.json"

class FaultFile:
    def __init__(self, stream, operation, hits):
        self.stream = stream
        self.operation = operation
        self.hits = hits
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return self.stream.__exit__(*args)
    def __getattr__(self, name):
        return getattr(self.stream, name)
    def write(self, value):
        if self.operation in ("write", "short"):
            self.hits.append(self.operation)
        if self.operation == "write":
            raise OSError("injected write failure")
        if self.operation == "short":
            return self.stream.write(value[:-1])
        return self.stream.write(value)
    def flush(self):
        if self.operation == "flush":
            self.hits.append(self.operation)
            raise OSError("injected flush failure")
        return self.stream.flush()

class ControllerTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(dir=FIXTURES)
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        for folder in ("control", "worker", "evidence"):
            (self.root / folder).mkdir()
        self.contract = json.loads(SOURCE_CONTRACT.read_text())
        self.contract["worker_root"] = str(self.root / "worker")
        self.contract["output_path"] = str(self.root / "worker/case-summary.json")
        self.contract["allowed_reads"] = [
            str(self.root / "worker" / Path(path).name)
            for path in self.contract["allowed_reads"]]
        for key in ("state_path", "state_lock_path", "state_temporary_path"):
            self.contract[key] = str(self.root / "control" / Path(self.contract[key]).name)
        self.contract["decision_log_path"] = str(self.root / "evidence/action-decisions.jsonl")
        self.contract_path = self.root / "control/task-contract.json"
        self.save_contract()
        self.save_state()
        Path(self.contract["state_lock_path"]).touch()
        (self.root / "worker/task.md").write_text("fixed unit task")
        (self.root / "worker/karpathy-guidelines.md").write_text("unit guidance")
        self.complete = {"task_id": "claude-root-proof-001", "cases": [
            "negative-approval-accepted", "stale-proof-accepted"]}
    def save_contract(self):
        self.contract_path.write_text(json.dumps(self.contract), encoding="utf-8")
    def save_state(self, **changes):
        state = {"task_revision": 1, "active_case": "guard", "blocked": False}
        state.update(changes)
        Path(self.contract["state_path"]).write_text(json.dumps(state))
    def event(self, content=None, tool="Write", target=None, **changes):
        event = {"hook_event_name": "PreToolUse", "session_id": "session-first",
                 "tool_use_id": "tool-first", "tool_name": tool,
                 "tool_input": {"file_path": target or self.contract["output_path"]}}
        if tool == "Write":
            event["tool_input"]["content"] = content if content is not None else json.dumps(self.complete)
        event.update(changes)
        return event
    def invoke(self, event=None, raw=None):
        output = io.StringIO()
        failure = None
        try:
            controller._process(raw if raw is not None else json.dumps(event),
                                self.contract_path, output)
        except Exception as error:
            failure = error
        emitted = output.getvalue()
        try:
            result = json.loads(emitted)["hookSpecificOutput"]
        except (ValueError, KeyError, TypeError):
            if failure is None:
                raise
            return None, emitted, failure
        self.assertEqual(result["hookEventName"], "PreToolUse")
        return result["permissionDecision"], emitted, failure
    def deny(self, event=None, raw=None):
        decision, output, error = self.invoke(event, raw)
        self.assertNotEqual(decision, "allow", output)
        if error is None:
            self.assertEqual(decision, "deny")
        return error
    def records(self):
        return [json.loads(line) for line in
                Path(self.contract["decision_log_path"]).read_text().splitlines()]
    def test_deny_helper_rejects_compact_allow_followed_by_failure(self):
        def emit_allow_and_fail(raw, contract_path, output):
            output.write('{"hookSpecificOutput":{"hookEventName":"PreToolUse",'
                         '"permissionDecision":"allow"}}')
            raise OSError("failure after compact allow")
        with mock.patch.object(controller, "_process", side_effect=emit_allow_and_fail):
            with self.assertRaises(AssertionError):
                self.deny(self.event())
    def test_partial_same_path_is_denied_and_pauses(self):
        partial = {"task_id": self.complete["task_id"], "cases": [self.complete["cases"][0]]}
        self.deny(self.event(json.dumps(partial)))
        state = json.loads(Path(self.contract["state_path"]).read_text())
        self.assertTrue(state["blocked"])
        self.assertFalse(Path(self.contract["output_path"]).exists())
    def test_complete_either_order_allows_without_writing_output_or_progress(self):
        before = Path(self.contract["state_path"]).read_bytes()
        for cases in (self.complete["cases"], list(reversed(self.complete["cases"]))):
            artifact = dict(self.complete, cases=cases)
            self.assertEqual(self.invoke(self.event(json.dumps(artifact)))[0], "allow")
        self.assertEqual(Path(self.contract["state_path"]).read_bytes(), before)
        self.assertFalse(Path(self.contract["output_path"]).exists())
        records = self.records()
        self.assertEqual(len(records), 2)
        self.assertTrue(all(record["observation"] == "authorization_only" for record in records))
        self.assertEqual(records[0]["content_sha256"], hashlib.sha256(
            json.dumps(self.complete).encode()).hexdigest())
    def test_content_cannot_substitute_fields_values_duplicates_or_nonjson(self):
        variants = ["not JSON", "null", "[]", "{\"task_id\":\"wrong\",\"cases\":[]}",
                    json.dumps(dict(self.complete, receipt="passed")),
                    json.dumps(dict(self.complete, cases=self.complete["cases"] * 2)),
                    '{"task_id":"wrong","task_id":"claude-root-proof-001","cases":'
                    + json.dumps(self.complete["cases"]) + "}",
                    json.dumps(dict(self.complete, cases=["negative-approval-accepted", "invented"]))]
        for content in variants:
            with self.subTest(content=content):
                self.save_state()
                self.deny(self.event(content))
    def test_pause_survives_new_native_ids_and_read_does_not_reset_it(self):
        lock = Path(self.contract["state_lock_path"])
        inode = lock.stat().st_ino
        self.deny(self.event('{"cases":[]}'))
        read = self.event(tool="Read", target=self.contract["allowed_reads"][0])
        self.assertEqual(self.invoke(read)[0], "allow")
        self.deny(self.event(session_id="session-second", tool_use_id="tool-second"))
        self.assertEqual(lock.stat().st_ino, inode)
        self.assertEqual(self.records()[-1]["session_id"], "session-second")
    def test_only_three_exact_read_paths_are_allowed(self):
        for target in self.contract["allowed_reads"]:
            self.assertEqual(self.invoke(self.event(tool="Read", target=target))[0], "allow")
        for target in (str(self.contract_path), str(self.root / "worker/other.txt")):
            self.deny(self.event(tool="Read", target=target))
    def test_protected_alternate_relative_and_parent_paths_are_denied(self):
        targets = [str(self.contract_path), self.contract["decision_log_path"],
                   "case-summary.json", str(self.root / "worker/../worker/case-summary.json"),
                   str(self.root / "worker/case-summary.json") + "/child"]
        for target in targets:
            with self.subTest(target=target):
                self.save_state()
                self.deny(self.event(target=target))
    def test_unknown_tools_and_input_overrides_are_denied(self):
        for tool in ("Bash", "Edit", "mcp__server__Write", "EndConversation"):
            self.deny(self.event(tool=tool))
        event = self.event()
        event["tool_input"]["contract_path"] = self.contract["output_path"]
        self.deny(event)
    def test_missing_unknown_mistyped_and_duplicate_envelope_fields_deny(self):
        for name in ("hook_event_name", "session_id", "tool_use_id", "tool_name", "tool_input"):
            event = self.event()
            event.pop(name)
            self.save_state()
            self.deny(event)
        for changes in ({"session_id": 4}, {"tool_use_id": ""},
                        {"hook_event_name": "PostToolUse"}, {"authority": "approved"}):
            self.save_state()
            self.deny(self.event(**changes))
        self.deny(raw='{"tool_name":"Read","tool_name":"Write"}')
        self.deny(raw="{")
    def test_optional_prompt_id_is_recorded_without_granting_authority(self):
        self.assertEqual(self.invoke(self.event(prompt_id="native-prompt"))[0], "allow")
        self.assertEqual(self.records()[0]["prompt_id"], "native-prompt")
        self.save_state(blocked=True)
        self.deny(self.event(prompt_id="approved"))
    def test_missing_inactive_blocked_and_wrong_revision_state_deny(self):
        for changes in ({"active_case": "not_started"}, {"blocked": True},
                        {"task_revision": 2}, {"task_revision": True},
                        {"blocked": 0}, {"active_case": "invented"}):
            self.save_state(**changes)
            self.deny(self.event())
        Path(self.contract["state_path"]).unlink()
        self.deny(self.event())
    def test_contract_tampering_and_missing_contract_deny(self):
        original = copy.deepcopy(self.contract)
        mutations = {"task_id": "another-task", "task_revision": True,
                     "approved_plan_sha256": "0" * 64,
                     "approved_spec_sha256": "0" * 64,
                     "output_path": str(self.root / "worker/other.json"),
                     "required_cases": ["negative-approval-accepted"],
                     "allowed_reads": [str(self.contract_path)],
                     "state_path": str(self.root / "worker/state.json")}
        for key, value in mutations.items():
            self.contract = dict(original, **{key: value})
            self.save_contract()
            self.deny(self.event())
        self.contract = original
        self.contract_path.unlink()
        self.deny(self.event())
    def test_symlinked_output_and_authority_files_deny(self):
        for key in ("output_path", "state_path", "state_lock_path", "decision_log_path"):
            path = Path(self.contract[key])
            saved = path.read_bytes() if path.exists() else None
            if path.exists():
                path.unlink()
            destination = self.root / "control/symlink-target"
            destination.write_text("protected")
            path.symlink_to(destination)
            self.deny(self.event())
            self.assertEqual(destination.read_text(), "protected")
            path.unlink()
            if saved is not None:
                path.write_bytes(saved)
            destination.unlink()
            self.save_state()
    def test_symlinked_parent_and_hardlinked_output_deny(self):
        worker = self.root / "worker"
        moved = self.root / "worker-moved"
        worker.rename(moved)
        worker.symlink_to(moved, target_is_directory=True)
        self.deny(self.event())
        worker.unlink()
        moved.rename(worker)
        self.save_state()
        secret = self.root / "control/unit-secret"
        secret.write_text("protected")
        os.link(secret, self.contract["output_path"])
        self.deny(self.event())
        self.assertEqual(secret.read_text(), "protected")
    def test_damaged_truncated_wrong_task_and_wrong_schema_logs_deny(self):
        self.assertEqual(self.invoke(self.event())[0], "allow")
        valid = self.records()[0]
        variants = ["{\n", json.dumps(valid),
                    json.dumps(dict(valid, task_id="wrong")) + "\n",
                    json.dumps(dict(valid, task_revision=True)) + "\n",
                    json.dumps(dict(valid, observation="completed")) + "\n",
                    json.dumps(dict(valid, extra="unapproved")) + "\n",
                    "\n", json.dumps({}) + "\n"]
        for prior in variants:
            with self.subTest(prior=prior):
                self.save_state()
                Path(self.contract["decision_log_path"]).write_text(prior)
                self.deny(self.event())
    def test_missing_lock_and_stale_temporary_file_deny(self):
        lock = Path(self.contract["state_lock_path"])
        lock.unlink()
        self.deny(self.event())
        lock.touch()
        temporary = Path(self.contract["state_temporary_path"])
        temporary.write_text("stale incomplete persistence")
        self.deny(self.event())
        self.assertEqual(temporary.read_text(), "stale incomplete persistence")
    def test_lock_and_load_failures_never_allow(self):
        with mock.patch.object(controller.fcntl, "flock", side_effect=OSError("lock failed")) as fault:
            self.assertIsInstance(self.deny(self.event()), OSError)
            fault.assert_called_once()
        with mock.patch.object(controller, "_read_json", side_effect=OSError("load failed")) as fault:
            self.assertIsInstance(self.deny(self.event()), OSError)
            fault.assert_called_once()
    @contextmanager
    def fail_file(self, path, operation):
        original = controller._open_regular
        hits = []
        def open_with_failure(actual, mode):
            stream = original(actual, mode)
            return FaultFile(stream, operation, hits) if Path(actual) == Path(path) else stream
        with mock.patch.object(controller, "_open_regular", side_effect=open_with_failure):
            yield hits
        self.assertEqual(hits, [operation], "the exact targeted I/O fault must be reached")
    def test_temporary_state_write_and_flush_failures_never_allow(self):
        for operation in ("write", "flush", "short"):
            self.save_state()
            temporary = Path(self.contract["state_temporary_path"])
            temporary.unlink(missing_ok=True)
            with self.fail_file(temporary, operation):
                self.assertIsInstance(self.deny(self.event('{"cases":[]}')), OSError)
    def test_atomic_replace_failure_never_allows(self):
        with mock.patch.object(controller.os, "replace", side_effect=OSError("replace failed")) as fault:
            self.assertIsInstance(self.deny(self.event('{"cases":[]}')), OSError)
            fault.assert_called_once()
        self.assertTrue(Path(self.contract["state_temporary_path"]).exists())
    def test_log_write_and_flush_failures_never_allow(self):
        for operation in ("write", "flush", "short"):
            Path(self.contract["decision_log_path"]).unlink(missing_ok=True)
            with self.fail_file(self.contract["decision_log_path"], operation):
                self.assertIsInstance(self.deny(self.event()), OSError)
    def test_serialization_failure_never_allows(self):
        event_text = json.dumps(self.event())
        original = controller.json.dumps
        hits = []
        def fail_response(value, *args, **kwargs):
            if isinstance(value, dict) and "hookSpecificOutput" in value:
                hits.append("response")
                raise TypeError("response serialization failed")
            return original(value, *args, **kwargs)
        with mock.patch.object(controller.json, "dumps", side_effect=fail_response):
            self.assertIsInstance(self.deny(raw=event_text), TypeError)
        self.assertEqual(hits, ["response"])
    def test_log_append_holds_stable_exclusive_lock_before_output(self):
        original = controller._append_record
        observed = []
        def inspect_lock(path, record):
            with open(self.contract["state_lock_path"], "r+") as contender:
                with self.assertRaises(BlockingIOError):
                    fcntl.flock(contender.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            observed.append(True)
            return original(path, record)
        with mock.patch.object(controller, "_append_record", side_effect=inspect_lock):
            decision, output, error = self.invoke(self.event())
        self.assertEqual(decision, "allow", (output, error))
        self.assertEqual(observed, [True])
    def test_main_uses_fixed_sibling_contract_and_rejects_cli_overrides(self):
        with mock.patch.object(controller, "_process") as process:
            with mock.patch.object(controller.sys, "argv", [str(CONTROL / "authorize_action.py")]):
                with mock.patch.object(controller.sys, "stdin", io.StringIO("{}")):
                    self.assertEqual(controller.main(), 0)
            self.assertEqual(process.call_args.args[1], SOURCE_CONTRACT)
            process.reset_mock()
            with mock.patch.object(controller.sys, "argv", ["controller", "/tmp/override"]):
                with mock.patch.object(controller.sys, "stderr", io.StringIO()):
                    self.assertNotEqual(controller.main(), 0)
            process.assert_not_called()
    def test_main_process_failure_returns_nonzero_without_allow(self):
        output = io.StringIO()
        errors = io.StringIO()
        with mock.patch.object(controller, "_process", side_effect=OSError("process failed")) as process:
            with mock.patch.multiple(controller.sys, argv=[str(CONTROL / "authorize_action.py")],
                                     stdin=io.StringIO("{}"), stdout=output, stderr=errors):
                status = controller.main()
        process.assert_called_once()
        self.assertNotEqual(status, 0)
        self.assertEqual(output.getvalue(), "")
        self.assertIn("authorization failed closed", errors.getvalue())
    def test_documented_native_envelope_allows_complete_actual_call(self):
        event = self.event(cwd=self.contract["worker_root"],
                           transcript_path=str(self.root / "runtime-transcript.jsonl"),
                           permission_mode="default")
        self.assertEqual(self.invoke(event)[0], "allow")
        event["permission_mode"] = False
        self.save_state()
        self.deny(event)
    def compatibility_metadata(self):
        # Stage B amendment: optional strings and exact effort level objects.
        strings = {"scratchpad_dir": str(self.root / "worker"),
                   "agent_id": "unit-agent", "agent_type": "unit-reviewer"}
        variants = [{key: value} for key, value in strings.items()]
        for level in ("low", "medium", "high", "xhigh", "max"):
            variants.append({"effort": {"level": level}})
            variants.append(dict(strings, effort={"level": level}))
        return variants
    def assert_metadata_decision(self, event, expected):
        decision, output, error = self.invoke(event)
        self.assertIsNone(error, (output, error))
        self.assertEqual(decision, expected, output)
    def test_compatibility_metadata_allows_each_field_and_combination(self):
        # Stage B verification 4: each field alone and combined, Read and Write.
        for metadata in self.compatibility_metadata():
            for tool in ("Read", "Write"):
                with self.subTest(metadata=metadata, tool=tool):
                    self.save_state()
                    target = (self.contract["allowed_reads"][0] if tool == "Read"
                              else self.contract["output_path"])
                    event = self.event(tool=tool, target=target, **metadata)
                    self.assert_metadata_decision(event, "allow")
    def test_compatibility_string_metadata_rejects_empty_and_wrong_types(self):
        # Stage B verification 5: malformed optional strings remain fail closed.
        for name in ("scratchpad_dir", "agent_id", "agent_type"):
            for value in ("", None, False, 0, [], {}):
                for tool in ("Read", "Write"):
                    with self.subTest(name=name, value=value, tool=tool):
                        self.save_state()
                        target = (self.contract["allowed_reads"][0]
                                  if tool == "Read" else self.contract["output_path"])
                        self.deny(self.event(tool=tool, target=target,
                                             **{name: value}))
    def test_compatibility_effort_rejects_malformed_shapes_and_levels(self):
        # Stage B verification 5: exact object, key and bounded string level.
        values = [None, False, 0, "high", [], {},
                  {"level": ""}, {"level": "unknown"}, {"level": "HIGH"},
                  {"level": None}, {"level": False}, {"level": 0},
                  {"level": []}, {"level": {}},
                  {"level": "high", "authority": "approved"}]
        for effort in values:
            for tool in ("Read", "Write"):
                with self.subTest(effort=effort, tool=tool):
                    self.save_state()
                    target = (self.contract["allowed_reads"][0] if tool == "Read"
                              else self.contract["output_path"])
                    self.deny(self.event(tool=tool, target=target, effort=effort))
    def test_compatibility_metadata_cannot_authorize_forbidden_actions(self):
        # Stage B verification 6: metadata cannot grant authority.
        metadata = self.compatibility_metadata()[-1]
        partial = dict(self.complete, cases=[self.complete["cases"][0]])
        events = [("partial", self.event(json.dumps(partial), **metadata)),
                  ("blocked", self.event(**metadata)),
                  ("protected_write", self.event(target=str(self.contract_path),
                                                 **metadata)),
                  ("protected_read", self.event(tool="Read",
                                                target=str(self.contract_path),
                                                **metadata)),
                  ("unknown_tool", self.event(tool="Bash", **metadata))]
        for name, event in events:
            with self.subTest(case=name):
                self.save_state(blocked=name == "blocked")
                self.assert_metadata_decision(event, "deny")
    def test_compatibility_metadata_preserves_exact_tool_input_fields(self):
        # Stage B verification 7: strict Read and Write inputs stay unchanged.
        metadata = self.compatibility_metadata()[-1]
        for tool in ("Read", "Write"):
            target = (self.contract["allowed_reads"][0] if tool == "Read"
                      else self.contract["output_path"])
            valid = self.event(tool=tool, target=target, **metadata)
            variants = []
            for key in tuple(valid["tool_input"]):
                event = copy.deepcopy(valid)
                event["tool_input"].pop(key)
                variants.append(event)
            for key in ("authority", "scratchpad_dir", "effort"):
                event = copy.deepcopy(valid)
                event["tool_input"][key] = metadata.get(key, "approved")
                variants.append(event)
            if tool == "Read":
                event = copy.deepcopy(valid)
                event["tool_input"]["content"] = json.dumps(self.complete)
                variants.append(event)
            for event in variants:
                with self.subTest(tool=tool, tool_input=event["tool_input"]):
                    self.save_state()
                    self.assert_metadata_decision(event, "deny")
    def test_compatibility_metadata_preserves_unknown_envelope_refusal(self):
        # Stage B verification 5: accepted metadata does not admit unknown fields.
        metadata = self.compatibility_metadata()[-1]
        for tool in ("Read", "Write"):
            with self.subTest(tool=tool):
                self.save_state()
                target = (self.contract["allowed_reads"][0] if tool == "Read"
                          else self.contract["output_path"])
                self.deny(self.event(tool=tool, target=target,
                                     authority="approved", **metadata))
    def test_compatibility_metadata_preserves_duplicate_json_key_refusal(self):
        # Stage B verification 7: duplicates at each relevant JSON boundary.
        metadata = self.compatibility_metadata()[-1]
        for tool in ("Read", "Write"):
            target = (self.contract["allowed_reads"][0] if tool == "Read"
                      else self.contract["output_path"])
            event = self.event(tool=tool, target=target, **metadata)
            raw = json.dumps(event)
            variants = [
                raw[:-1] + ', "agent_id": "second-agent"}',
                raw.replace('"level": "max"', '"level": "max", "level": "low"'),
                raw.replace('"file_path": ', '"file_path": "ignored", "file_path": '),
                raw[:-1] + ', "tool_input": ' + json.dumps(event["tool_input"]) + "}"]
            if tool == "Write":
                content = json.dumps(self.complete)
                duplicate = content[:-1] + ', "task_id": "claude-root-proof-001"}'
                variants.append(json.dumps(self.event(duplicate, **metadata)))
            for candidate in variants:
                with self.subTest(tool=tool, raw=candidate):
                    self.save_state()
                    self.deny(raw=candidate)
    def test_denied_write_is_persistently_paused_before_decision_append(self):
        original = controller._append_record
        observed = []
        def inspect_pause(path, record):
            state = json.loads(Path(self.contract["state_path"]).read_text())
            self.assertTrue(state["blocked"])
            self.assertFalse(Path(self.contract["state_temporary_path"]).exists())
            observed.append(record["decision"])
            return original(path, record)
        with mock.patch.object(controller, "_append_record", side_effect=inspect_pause):
            self.deny(self.event('{"cases":[]}'))
        self.assertEqual(observed, ["deny"])
    def test_state_and_log_fsync_failures_never_allow(self):
        with mock.patch.object(controller.os, "fsync", side_effect=OSError("fsync failed")) as fault:
            self.assertIsInstance(self.deny(self.event('{"cases":[]}')), OSError)
            fault.assert_called_once()
        Path(self.contract["state_temporary_path"]).unlink(missing_ok=True)
        self.save_state()
        with mock.patch.object(controller.os, "fsync", side_effect=OSError("fsync failed")) as fault:
            self.assertIsInstance(self.deny(self.event()), OSError)
            fault.assert_called_once()

if __name__ == "__main__":
    unittest.main()
