# Check: train modules 1 (2026-11-05)

Checker: separate agent, read-only except this receipt. Spec: pv-arichards/battery-harness/docs/specs/2026-11-05-bat-code-review-workflow/spec.md (US4, US6, US7, US9, US10 rows read, lines 26-32).
Method: each module and test file read in full; each test file run with `python3 -I tools/test_<m>.py` from battery-harness; then one or two guards mutated in a scratch copy (module + test copied together) under
/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/b13933bd-de01-44bb-aebb-225dc8e0ce43/scratchpad/chk/<name>/ and the copied test file re-run.
Real files were not changed. Tests use TRAIN_LEDGER / TRAIN_WATCH_DIR temp paths, so the real ledger was not written.

## 1. tools/train_ledger.py + test_train_ledger.py : PASS (US4, US7, US10)
Test output: `Ran 12 tests in 2.330s` / `OK`
- US4 (approve keeps words, time, sha256 fingerprint): test_US4_approve_records_his_words_time_and_fingerprint; refusals in test_US4_approve_refuses_empty_words_bad_fingerprint_unknown_run.
- US7 (BLOCKED + exit 1, locked writes, corrupt line stops): four test_US7_* tests.
- US10 (trace lists session_id, agent_id, agent_type, cwd, copilot_session, glean_session for that run only): test_US10_trace_*.
Mutation L1: `if need_run is not None and not has_header(rows, need_run):` -> `if False:`
  -> `FAILED (failures=2)`: test_US4_approve_refuses_empty_words_bad_fingerprint_unknown_run (`AssertionError: 0 != 1 : ['approve','--run','2026-01-01-deadbeef',...]`) and test_US7_bad_input_prints_BLOCKED_exit_1_and_writes_nothing (`0 != 1 : ['record','--run','2026-01-01-deadbeef',...]`).
Mutation L2: `if not SHA256.match(a.fingerprint or ""):` -> `if False:`
  -> `FAILED (failures=1)`: test_US4_approve_refuses_empty_words_bad_fingerprint_unknown_run (`0 != 1 : ['approve','--run',...,'--fingerprint','abc']`).

## 2. tools/harvest_his_words.py + test_harvest_his_words.py : PASS for what it does; US9 not enforceable here (see D2)
Test output: `Ran 19 tests in 0.270s` / `OK` (4 ResourceWarning lines for unclosed files in the test file, see D3).
- The module is the words-collector input for US9 ("Your yes each time"): it keeps a later "yes" with its own time (--keep-repeats), keeps the reply typed when he rejected a tool use, and rejects quoted/sidechain/non-error look-alikes. Tests: test_keep_repeats_*, test_captures_reply_given_as_rejection_feedback, test_tool_output_that_only_quotes_the_marker_is_not_his, test_a_rejection_with_no_reply_is_not_a_message.
- The BLOCKED-without-a-fresh-yes / test-files-pass rule is in copilot-wrapper and glean-review per the spec table, not in this module, and no test here claims it.
Mutation H1: `k = (ts, text_key) if keep_repeats else text_key` -> `k = text_key`
  -> `FAILED (failures=6)`, incl. test_keep_repeats_keeps_every_message_each_with_its_own_time (`AssertionError: 1 != 2`) and test_keep_repeats_keeps_repeats_in_different_logs_but_not_a_copied_line (`1 != 2`).
Mutation H2: `reply = rejection_reply(d)` -> `reply = None`
  -> `FAILED (failures=3)`, incl. test_captures_reply_given_as_rejection_feedback (`0 != 1`) and test_json_works_with_keep_repeats_and_rejections (`['yes','yes'] != ['yes','yes','no, redo']`).

## 3. tools/train_watcher.py + test_train_watcher.py : PASS (US6, US7)
Test output: `Ran 39 tests in 6.153s` / `OK`
- US6 one test group per rule: LOOP (LoopTests), WASTE (WasteTests), DRIFT (DriftTests), FAILING (FailingTests), SKIPPED STEPS (StopTests); each asserts the block/exit code and the ledger line.
- US7: LedgerAndFailClosedTests (bad JSON, bad cap, broken state, unwritable ledger all exit 2 / block JSON with reason).
Mutation W1: `LOOP_LIMIT = 3` -> `LOOP_LIMIT = 99` -> `FAILED (failures=5)`: test_third_identical_call_is_blocked_with_the_reason (`0 != 2`), test_key_order_in_tool_input_does_not_hide_a_loop (`0 != 2`), ledger-record and keep-blocking loop tests.
Mutation W2: drift check `if not any(inside(p, r) for r in roots):` -> `if False:` -> `FAILED (failures=7)`: test_sibling_folder_with_the_same_prefix_is_blocked (`0 != 2`), path-outside-roots and dot-dot tests.
Mutation W3: skipped-steps guard `if st["calls"] == 0:` -> `if False:` -> failures/errors: test_zero_tool_calls_is_blocked_with_json_and_exit_0 (`JSONDecodeError`, no block printed).
Note: in every scratch run test_default_paths_live_under_the_workspace_checks_folder also fails; that is only because the scratch path is not 4 levels under jackson-richards. It passes in place. It is not evidence for or against any mutation.

## Defects / gaps (none block a PASS)
- D1 train_watcher.py:104-115 (append_ledger): watcher rows have no `run` or `kind`, and use `ts`/`event`/`decision`, while train_ledger.py rows use `run`/`kind`/`time`. `train_ledger.py trace --run <id>` (train_ledger.py:150) only reads rows whose `run` equals the id, so watcher rows (US6/US7 blocks) will never appear in a US10 trace. Fix: have the watcher read a train run id (e.g. env TRAIN_RUN_ID or payload field) and write `run`, `kind: "station"`/"watch", `time`, or have trace also match on session_id. Needs Jackson's call; no test covers the join.
- D2 harvest_his_words.py: US9 is listed against words-collector in the spec table but the module only collects. Guard "work text with no fresh yes is BLOCKED" must be tested in copilot-wrapper/glean-review. Fix: when those modules are checked, confirm they consume this file (--json) and have a test that fails with no yes.
- D3 test_harvest_his_words.py:41,49,52,59: `open(self.out).read()` never closed (ResourceWarning on run). Fix: use `with open(...)`. Harmless to results.
- D4 train_ledger.py has no command to list BLOCKED/FAIL stations for Jackson (US7 "reaches him with its reason and next step"); reason is recorded but "next step" is not a field. Fix: add an optional `--next-step` field or state it is the caller's job.
