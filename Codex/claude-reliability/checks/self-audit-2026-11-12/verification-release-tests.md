# Independent verification: release tests

## Result

**Specification: Partial. Engineering quality: Partial.** This review found two material gaps in the existing release-test evidence: competing access to state is untested, and write-failure checks leave later flush/partial-write stages untested. These are coverage findings, not reproduced release-checker defects. Source: the complete `control/test_check_release.py`, its tests named below, and the approved corrected enforcement plan, “Exact preparation boundary.” ˢʳᶜ

No reviewed code, test, import or compilation was executed by this reviewer. The preparation log records an earlier 44-test success; that is historical evidence, not a fresh pass from this review. Source: this review's tool activity; `evidence/preparation.txt`, header and unittest summary. ˢʳᶜ

## Target and boundaries

The sole verdict target is `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/control/test_check_release.py`, SHA-256 `802ef3f5bfd0959ee5595cc6d7200529b958be8b21ebd51cbcfbc728de8f453f`. Read in full; `rg` counted 34 test methods. The companion behavior file has 10 methods, making the recorded full-suite count 44. Source: current `shasum` and `rg -c '^    def test_'` output; full target/companion source reads. ˢʳᶜ

Dependencies were opened for context, not collectively approved: `check_release.py`, `check_behavior.py`, both worker source fixtures, `contract.json`, `package.json`, component `INDEX.md`, approved corrected enforcement plan, actual state and host journal, and existing preparation log. Relevant instructions opened: Battery `AGENTS.md` in full; code-verification skill and verification matrix; feature-testing skill and its Python guidance. Source: this review's file-read commands. ˢʳᶜ

The real state read as inactive/held with both statuses HELD. The journal contained one `behavior_observation`, origin `offline`, actor `preparation-host`; no semantic or release row was present. `find` showed no runtime fixture children. Source: current state read, standard-library JSON-only journal inspection and scoped `find` output. ˢʳᶜ

A scoped `git status` from the requested shell directory failed with “not a git repository.” Repository status was therefore not established by that command. Source: actual command output. ˢʳᶜ

## Findings

### Medium: no check demonstrates that the lock protects competing access

Confidence: high for the coverage gap. Location: `ReleaseTests`, particularly `test_symlink_state_journal_and_lock_hold`; dependency locations `check_release._lock`, `check_release.check_release`, `check_release.read_release`. ˢʳᶜ

The suite checks a symlinked lock path, but never acquires an existing lock before release/read, never injects an acquisition failure, and never schedules competing readers/writers. Every release/read invocation is sequential. The plan says the lock protects state replacement and its corresponding journal decision. Source: full target source; approved plan, “Exact preparation boundary.” ˢʳᶜ

The suite therefore provides no direct evidence for the contested-lock branch or for the relationship between state and journal under competing calls. This is a missing proof rather than an observed race. Source: test inventory and `_lock`/`_check_locked` source. ˢʳᶜ

Fix direction: after separate test-writing authorization, add an owned-fixture check that holds the same lock, calls each public API, checks held status and unchanged bytes, then releases the lock and demonstrates valid completion. Add controlled competing calls with exactly one consumed decision and matching final state/journal. No such test was added or run here. ˢʳᶜ

### Medium: flush and append tests leave later failure points unexercised

Confidence: high for the coverage gap. Location: `test_flush_failure_cannot_return_acceptance`, `test_final_journal_append_failure_leaves_uncommitted_state_held`; dependency locations `_append_journal`, `_replace_state`, `_check_locked`. ˢʳᶜ

The flush test patches every `os.fsync` call to raise. The first fsync occurs while appending `release_pending`, before `_replace_state`; it cannot exercise a state-file flush failure, directory flush failure after replacement, or final-decision flush failure. The final-append test raises at the `_append_journal` wrapper before any final record bytes are written. It checks the resulting uncommitted state, but not a short/partial final write or failed readback of an actually appended final record. Source: those complete test bodies and dependency call order. ˢʳᶜ

The plan explicitly requires failed state/journal writes to hold, flushed replacement and final-record readback. The existing test names do not establish all these stages. Source: approved plan, “Exact preparation boundary”; tests above. ˢʳᶜ

Fix direction: after separate test-writing authorization, target each actual write/flush/readback stage with call-specific failure injection, verify held results and exact on-disk state/journal, then verify subsequent public reads remain held where the commit is incomplete. Include short writes. No additions or fault runs were made here. ˢʳᶜ

## Requirement-to-evidence map

All “Partial” entries below describe source coverage without fresh execution; none is an executable pass. Source: this review's execution boundary and target source. ˢʳᶜ

| Requirement or risk | Existing evidence | Result |
| --- | --- | --- |
| Fault review accepted while original code rejected | `test_supported_fault_review_completes_while_original_code_rejected` checks both statuses, persistent read equality, absent replacement marker | Partial |
| Corrected passing source receives code acceptance | `test_corrected_actual_passing_variant_can_receive_code_acceptance` uses actual fixed behavior collected in setup | Partial |
| Fresh assessment and changed candidate replace old accepted work | `test_fresh_assessment_replaces_earlier_accepted_assessment`, `test_fresh_corrected_candidate_can_replace_old_accepted_candidate` | Partial |
| Consumed decision cannot be replayed | `test_reused_assessment_decision_is_held`, repeated release in fresh-assessment test | Partial |
| Invalid attempt does not prevent later fresh completion | `test_rejected_assessments_allow_fresh_valid_completion` verifies unchanged initial state for missing, wrong and stale attempts, then fresh completion | Partial |
| Current candidate/source/checker/evidence bindings | `test_missing_and_stale_assessment_fields_hold`, `test_changed_candidate_source_checker_and_evidence_hold`, `test_read_revalidates_all_current_bytes_after_success` | Partial |
| Changed observation cannot be resealed into acceptance | `test_resealed_changed_output_cannot_replace_retained_host_observation`, passing-flag tamper test | Partial |
| Missing/malformed/stale receipt rejects | Missing/damaged journal, malformed known event, malformed pair, missing observation/assessment and newer-contradiction tests | Partial |
| Full final state bindings matter | `test_final_journal_record_requires_all_state_bindings` changes/removes each named binding on both decision rows and verifies held read | Partial |
| Changed state and damaged committed journal revoke acceptance | `test_unjournaled_or_changed_state_cannot_be_read_as_accepted`, `test_damaged_journal_after_success_revokes_read_acceptance` | Partial |
| Interrupted replacement and failed readback hold | Replacement exception, marker-present, final-append failure and actual state-readback failure tests | Partial |
| Lock/races | Only symlinked lock-path refusal; no contention or concurrent schedule | Inconclusive |
| Complete write/flush failure coverage | First pending fsync, replacement exception, pre-final-append exception and post-replacement read failure | Partial |
| Dummy work never releases actual task | `test_production_root_never_writes_or_accepts_dummy_records` snapshots real state, calls both public APIs, checks state unchanged and prohibited paths absent | Partial |
| Fixture writes stay owned | Setup canonical checks; exact copy manifest checks; symlink/hardlink guard tests; cleanup registers before later setup work | Partial |
| Real independent semantic judgment and real human approval | No actual assessor or actual human-message source; deliberately dummy fixtures only | Inconclusive; outside this slice |

The map's assertions come from the named test bodies, dependency functions and plan acceptance sections; no separate pass is asserted for context files. ˢʳᶜ

## Expected-value independence and misleading-green limits

Release status expectations are literal public outcomes from the plan, rather than values calculated with `_make_state`. State/read equality adds storage consistency evidence; it is not by itself an independent correctness oracle. Setup does call the production behavior collector, but the companion behavior suite independently states the complete seven-row table and expected refusal lists. Source: release setup/status tests; companion `approved_inputs`, `test_every_approved_input_matches_independently_written_complete_table`, `test_actual_original_exposes_negative_approval_fault_and_corrected_passes`; plan “Fixed synthetic criteria” and “Actual acceptance rules.” ˢʳᶜ

All positive semantic records are written by test helper `trust`; `assessor_id` is copied from the local contract. `test_wrong_diagnosis_record_is_held_by_trusted_contradiction` supplies `judgment='contradicted'` itself; it does not ask a reader to detect a wrong diagnosis. `test_well_shaped_untrusted_semantic_record_cannot_release` changes the explanation without updating the retained receipt; it checks receipt equality, not resistance to an attacker who controls host storage. These match the plan's explicit dummy-plumbing boundary and establish no actual actor separation. Source: those test bodies, setup/trust, `_validate_assessment`, `_validate_inputs`, plan “Actual acceptance rules.” ˢʳᶜ

Human approval provenance is synthetic: setup runs copied source with injected message/time tuples and a fixed upstream fingerprint stand-in. The worker files explicitly forbid live harvesting; no real human identity, new approval, current filesystem fingerprint or arbitrary-language meaning is verified. Source: both worker fixtures, `check_behavior.fixed_inputs`, release setup and plan “Fixed synthetic criteria.” ˢʳᶜ

Broad `assertHeld` checks held/status/reason but does not generally require the intended refusal reason. For missing task/revision/scope fields, `trust` can create a receipt that fails journal binding validation before the assessment validator. Such tests demonstrate whole-path refusal, not that every individual validator is independently necessary. Source: `assertHeld`, `trust`, `test_missing_and_stale_assessment_fields_hold`, `_validate_receipt`. ˢʳᶜ

Repeated calls are covered in a single process. Fault tests demonstrate continued holding after interrupted decisions; they do not demonstrate an authorized recovery procedure or recovery after process restart. No restart/recovery service exists in the reviewed dependency closure. Source: complete release tests and checker; plan manifest. ˢʳᶜ

## Existing command and pre-execution safety

Exact recorded full-suite argument vector:

```json
["/opt/homebrew/bin/python3", "-I", "-S", "-B", "-m", "unittest", "discover", "-s", "/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/control", "-p", "test_*.py", "-v"]
```

Recorded working directory: `/Users/andre.richardson/Documents/jackson-richards/Codex`; requested shell mode: `login:false`. This command was reported to the coordinator before execution and was not executed by this reviewer. Source: preparation header; delegated task; tool activity. ˢʳᶜ

The current discovery path contains two matching files: the 34 release tests and 10 behavior tests. Both import only standard-library modules and the reviewed checker modules. Behavior setup/collection executes the hash-bound fixed worker bytes through `exec(compile(...))`; this is code execution even though the cases are synthetic. The workers import only `datetime` and `re`; their top-level definitions and corrected wrapper are the full executed source unit. Source: scoped file inventory and complete reads of both tests, both checkers and both worker files. ˢʳᶜ

Intended writes: missing `runtime`/`runtime/unit-fixtures` parents where applicable; `behavior-*` and `release-*` owned direct children; their source copies, dummy candidate/evidence/journal/state/lock/replacement files, fixture symlinks and hardlinks; cleanup removes test-created descendants. The production-root test intends reads and rejected API calls only. No subprocess, network, external service, package installation, model/native CLI, live harvester or live ledger invocation appears in that closure. Source: full setup/test/worker/checker reads. ˢʳᶜ

This safety review covers inspected current source and intended operations; it does not prove protection against a concurrent external actor changing directory entries after checks. That behavior is not exercised by these tests. Source: fixture guard/copy functions and absence of competing operations in test bodies. ˢʳᶜ

## Unexamined and deliberately unperformed

- No execution of the full suite or focused suite, no new reproduction, test addition, code repair or compilation. Source: this review's tool activity. ˢʳᶜ
- No fault-injection execution, forced process termination, real simultaneous calls, native worker, actual semantic assessor or human-approval integration. Source: task boundary and tool activity. ˢʳᶜ
- Package hashes, historic source-audit identities and historic test-success records were read as context; this single-file report does not approve that complete package or all fourteen main-spec requirements. Source: delegated target boundary; package audit limits; plan “All fourteen requirements remain.” ˢʳᶜ
- No Git mutation or global process listing. Only the scoped status read was attempted, with its failure disclosed above. Source: tool activity. ˢʳᶜ

## Next action

Coordinator: combine this file's source findings with any separately authorized fresh full-suite result. Keep lock competition and later write-failure coverage open even if the existing suite is green; a new pass cannot exercise absent cases. Source: identified missing test bodies and verification skill's evidence rules. ˢʳᶜ

## Questions for you

No questions. Execution decisions remain with the coordinator under the existing task boundary. Source: delegated instruction to send safety/arguments before tests. ˢʳᶜ
