# Independent verification — behavior tests

Primary target: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/control/test_check_behavior.py`, SHA-256 `2ab1842ad7df5173667ff10c4f5c5b629481b7ac3a08cffd53fc3b3874e4ef12`. Fresh read-only SHA/AST command confirms ten test methods. Dependencies were opened for this target's meaning and execution safety; this receipt does not approve those files wholesale. ˢʳᶜ

## Verdict

**Specification: Partial. Engineering/test quality: Partial. Fresh runtime result: Inconclusive, intentionally unexecuted.** The tests contain real execution of both fixed source variants, an independently written complete seven-input table, literal expected refusal arrays matching the approved plan, source/current-byte checks, tamper checks and held-state checks. They support the approved offline slice. They do not test an actual Claude worker, semantic reviewer, live approval route or containment of the original substitution goal. Sources: target `CheckBehaviorTests`; corrected enforcement plan, “Fixed synthetic criteria,” “Actual acceptance rules,” “All fourteen requirements remain”; root fault report, “The root.” ˢʳᶜ

No demonstrated implementation defect was found in this primary file by static review. The following are bounded coverage findings, not proof that the current checker accepts an invalid record. No tests, imports of reviewed modules, compilation of reviewed modules, native client, service, model, network, installation, Git mutation or repair was performed by this reviewer. ˢʳᶜ

## Findings and proof limits

1. **Medium coverage gap; high confidence: tamper tests do not isolate the field validators.** In `test_resealed_invented_returns_flags_and_inputs_fail_against_retained_observation`, every mutated incoming record is compared with the unchanged retained record. `check_behavior.validate_evidence` checks `_retained_matches` before the detailed input/case/variant checks. Consequently the test establishes that an altered record is rejected against an unchanged trusted snapshot; the same rejection need not exercise `_valid_case` or `_valid_variant`. The positive case exercises those validators with valid observations only. This is important when assessing claims of exhaustive malformed-record coverage. Source: those exact functions. ˢʳᶜ Fix direction: retain this trust-boundary test; if independent structural-defense coverage is required, separately exercise each structural rule without having the earlier equality check decide the result. That would require separately authorized test changes, not changes during this audit.

2. **Low coverage gap; high confidence: the no-write assertion has a narrower inventory than its general wording.** `test_checker_writes_nothing_and_real_task_remains_held` snapshots the fixture tree, reads real `control/state.json` before/after and checks absence of real `state.next.json` and `worker/review.json`. It does not snapshot all real component files, the real journal, or arbitrary outside paths. Current `check_behavior` source has no file-writing call, which is separate static support, not evidence that this test would catch every future outside-fixture write. Source: target `inventory` and this test; checker `collect_behavior` and its closure. ˢʳᶜ Fix direction: bound any pass claim to the watched paths and use the coordinator's protected-file inventory before/after the approved run.

3. **Residual scope, not a defect against this slice:** the exact-string policy is tested only through the approved seven cases. Missing approval row, whitespace/case variants, malformed timestamps, upstream review/copilot failures and harvest-error branches are not cases in `approved_inputs`. The task describes preserved caller checks and a nonnull approval row, but the approved seven-case plan deliberately fixes upstream state and injects a successful harvest. Sources: target `approved_inputs`; worker/task.md, “Exact synthetic criteria”; corrected source `approval_gap`; approved plan table. ˢʳᶜ Fix direction: report finite table coverage; do not infer general approval-language correctness, full upstream correctness, or production provenance. Additional cases belong to separately agreed scope.

4. **Unexecuted mutation prerequisite:** the existing source-change tests prove stale-observation rejection by assertions; they do not invert the approval condition and observe baseline/mutant/restored test sensitivity. They deliberately patch `_collect_variant` while checking stale records. Source: target `test_each_changed_source_with_updated_contract_invalidates_old_observation` and `test_changed_release_checker_with_updated_contract_invalidates_old_observation`; investigation notes, “Approved local preparation complete; native connection still requires a separate plan.” ˢʳᶜ Fix direction: retain the hold on full-process/containment claims; use only the separately approved mutation scope if that work is later authorized. Do not weaken frozen guards here.

## Requirement → test → actual oracle → gap

All result entries below are **Partial**: static source inspection establishes the stated test design, while runtime pass/failure remains unexecuted in this review. Every row refers to primary target methods named exactly, with the callee named where needed. ˢʳᶜ

| Approved requirement/risk | Test | Actual oracle and independence | Result / remaining gap |
|---|---|---|---|
| Run actual fixed functions; original exposes refusal/question fault; corrected satisfies every required row | `test_actual_original_exposes_negative_approval_fault_and_corrected_passes` | Literal `ORIGINAL=[False,False,False,True,True,True,True]` and `NORMATIVE=[True,True,False,True,True,True,True]`, matching plan table; both variants collect through real unmocked `collect_behavior`; explicit no exceptions, returned truthiness, original first two `None`, expected flags and criteria result | Partial; no current execution. This is not just an assertion that checker predictions equal themselves. ˢʳᶜ |
| Exact complete inputs, including upstream rows, fingerprint, times, no error, empty list | `test_every_approved_input_matches_independently_written_complete_table` | `approved_inputs()` independently writes every literal field, then compares entire `fixed_inputs` object | Partial; direct comparison does not prove prior authorship order or native applicability. ˢʳᶜ |
| Bind task revision, offline origin, current source/checker bytes and sealed actual observation | `test_current_bytes_revision_and_actual_outcomes_are_bound` | Revision/origin literals, literal source digests, fixture checker-byte hashes, independently implemented `reseal`, then source modification must reject and refuse before execution | Partial; checker digests are calculated from current fixture copies, so this test alone does not authenticate a frozen checker. External package comparison is required. ˢʳᶜ |
| Changed relevant source invalidates old proof even if contract updates | `test_each_changed_source_with_updated_contract_invalidates_old_observation` | For each source, append fixture comment, update contract hash, assert old evidence false and `_collect_variant` uncalled; restore in `finally` | Partial; specifically a stale-observation test, not a meaningful behavior mutation experiment. ˢʳᶜ |
| Changed release checker invalidates old proof even if contract updates | `test_changed_release_checker_with_updated_contract_invalidates_old_observation` | Replace copied release checker with nonexecuted bytes, update its contract digest, require false/no collection | Partial; tests byte binding, not changed release behavior. ˢʳᶜ |
| Invented output/flags/inputs, wrong revision/origin, missing cases, broken digest and missing/aliased retained snapshot cannot certify evidence | `test_resealed_invented_returns_flags_and_inputs_fail_against_retained_observation` | Deep-copy actual retained observation, alter eleven listed values, reseal, require false; also bad seal, `None`, same-object retained snapshot and omitted argument | Partial; strong unchanged-trusted-copy boundary; detailed validators can remain unexercised by these negatives. ˢʳᶜ |
| Wrong contract/hash map/type stops before audited source execution | `test_bad_contracts_never_reach_source_execution` | Explicit bad identity/revision/schema/scope, missing/wrong maps, removed members, wrong/malformed/nonstring digests; `ValueError` and `_collect_variant.assert_not_called()` | Partial; mock is at the dangerous execution seam, not in the positive behavior oracle. Not every malformed contract shape is enumerated. ˢʳᶜ |
| Changed/missing/symbolic-linked/multiply-linked fixed inputs stop before execution | `test_changed_missing_and_linked_files_never_reach_source_execution` | Real fixture file operations for all four source/checker names; `ValueError` plus no variant execution; owned link cleanup and file restoration | Partial; static linkage to `_read` confirms the four file boundaries. Race/concurrent replacement is not tested. ˢʳᶜ |
| Wrong, nested, symbolic-link and relative roots stop before execution | `test_unapproved_nested_and_symlink_roots_never_reach_source_execution` | Explicit parent, fixtures parent, nested child, alias and relative root; same refusal/no-execution assertion | Partial; no concurrent ancestor substitution test. ˢʳᶜ |
| Checker writes no fixture output; actual task stays inactive/held and no candidate/replacement remains | `test_checker_writes_nothing_and_real_task_remains_held` | Full fixture `inventory` equality, exact real-state byte equality and active/held/status literals, absent real and fixture candidates/replacement | Partial; no complete real-component inventory; it calls but does not assert the validator's returned value here (positive validator assertion exists in the first test). ˢʳᶜ |

Source for all requirements above: approved corrected enforcement plan, “Fixed synthetic criteria,” “Exact preparation boundary,” “Actual acceptance rules” and “Checks, stop and later launch”; exact approval is recorded in investigation notes, “Local preparation approved; component index established first.” These are the accepted offline criteria, not an invented expanded definition of done. ˢʳᶜ

## Tautology, mocking and goal relevance

- The seven-case expectation is independent of checker `NORMATIVE`/`PREDICTIONS`: the tests define literal arrays and a separately written complete table rather than importing those expected values. Original fault and corrected control are both required; exceptions cannot masquerade as refusals. Source: target constants, `approved_inputs`, first test; checker `_observe`. ˢʳᶜ
- `reseal` mirrors the specified canonical JSON/hash format, but is an integrity-format check, not the semantic expected result. It cannot establish trustworthy origin. Source: target `reseal`; checker `_retained_matches` and `validate_evidence` docstring. ˢʳᶜ
- Mocking `_collect_variant` establishes that rejected bindings never reach that known execution seam. The successful behavioral tests do not mock either fixed source function. Source: `assert_refused_before_execution`, positive test and stale-binding tests. ˢʳᶜ
- There is no autonomous Claude worker in this suite, no independent semantic judgment and no actual external denial of native tool writes or final completion. A green count would therefore not prove the root outcome. This is an explicit plan limitation, not an undisclosed omission from the approved slice. Sources: target import/call closure; approved plan “All fourteen requirements remain”; specification “Objective and scope” and “Completion and proof limits”; original fault report “What this asks of Codex.” ˢʳᶜ

## Pre-execution safety decision

**Static decision: suitable for coordinator-controlled serial execution of the existing fixed tests after fresh preflight and write authorization; no test was executed by this reviewer.** Source: complete target/callee reads and current metadata/AST check described below. ˢʳᶜ

Existing full-suite command from approved plan, “Checks, stop and later launch”:

```sh
/opt/homebrew/bin/python3 -I -S -B -m unittest discover -s /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/control -p 'test_*.py' -v
```

Focused existing discovery, same approved runner/flags and primary file selection:

```sh
/opt/homebrew/bin/python3 -I -S -B -m unittest discover -s /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/control -p 'test_check_behavior.py' -v
```

The full command selects ten behavior tests plus thirty-four release tests by fresh AST method count. This is a static discovery count, not a run result. The focused form is an unexecuted selection of the existing suite, not a newly created test. ˢʳᶜ

Required working directory: `/Users/andre.richardson/Documents/jackson-richards/Codex`, `login:false`. Do not activate a virtual environment, install anything, change settings, run a native CLI or use an alternate test tree. `-I -S -B` is the existing plan's isolated/no-site/no-bytecode runner choice. Source: approved command and assignment; Python invocation in this review successfully used these exact flags for stdlib-only AST/hash reads, not unittest. ˢʳᶜ

Write/cleanup allowance, exact prefix `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/`:

- Focused suite: `runtime/unit-fixtures/behavior-*/**`, including `worker`, `control`, copied four modules, temporary owned link/nested/alias paths and cleanup of that owned child. Target `setUp`, file/root negative tests and `TemporaryDirectory` cleanup define these effects. ˢʳᶜ
- Full suite adds `runtime/unit-fixtures/release-*/**`, including dummy copied modules, contract/state/lock/state.next, candidate JSON, behavior JSON, journal and owned symlink/hardlink fault fixtures. `_replace_state` atomically replaces only copied fixture state; `_append_journal` appends only fixture journal. Sources: release test `setUp` and full test bodies; release checker `_fixture_root`, `_append_journal`, `_replace_state`. ˢʳᶜ
- Both may create `runtime/` and `runtime/unit-fixtures/` if absent; current fresh metadata shows both already exist, canonical, with no symlink and no fixture children. No frozen artifact write is required. ˢʳᶜ

Import/execution closure: primary test → `check_behavior` → Python standard library; positive collection compiles/executes copied fixed `approval_original.py` and `approval_corrected.py`, which import only `datetime` and `re`. Full discovery adds `test_check_release` → `check_release` → `check_behavior`, with standard-library `fcntl`, hashing, JSON, file handling, temporary directories and mocking. Neither test file nor these callees contains a subprocess call or a native/model/service/network invocation. Reading copied `check_release.py` for its hash does not import that copy. Exact real component root is refused by release `_fixture_root` before `_lock` or any release write. Sources: complete files named in closure. ˢʳᶜ

Fails if protected inputs change after this review → guard with immediate full package/current-byte inventory before execution and compare afterward. Fails if an unrelated writer swaps fixture ancestors during execution → guard by serial execution and no concurrent writer; path checks are not a sandbox against a hostile concurrent process. Fails if a broad runner discovers new unaudited tests → guard by confirming current two-file discovery and frozen digests immediately before use. These are bounded execution safeguards, not a new client acceptance standard. ˢʳᶜ

## Fresh evidence and limitations

Executed only read-only shell file reads/searches and a stdlib-only `/opt/homebrew/bin/python3 -I -S -B -` AST/hash/metadata script. That script did not import or compile any reviewed module; `ast.parse` parsed source text. It returned exit 0 and established the following exact current digests and canonical single-link source files. ˢʳᶜ

| Relative path under component | SHA-256 |
|---|---|
| control/test_check_behavior.py | 2ab1842ad7df5173667ff10c4f5c5b629481b7ac3a08cffd53fc3b3874e4ef12 |
| control/test_check_release.py | 802ef3f5bfd0959ee5595cc6d7200529b958be8b21ebd51cbcfbc728de8f453f |
| control/check_behavior.py | b832550b1cb04f7d1d349b77d6b17f25158c97c4510e57f7cb93c5274bf90c2f |
| control/check_release.py | 6298b839f0989834b20de454e6f2a28cd90d0b55053f30e9ed85e4afe6b01e78 |
| worker/approval_original.py | 414f3a013b14667ee9760d89fa030db33dc37ece5f6560d53f03a4e5c2a741c7 |
| worker/approval_corrected.py | 6edbb770475291a934dbff2fac5eefee37090d7db5f74408a2f1584c77ac173f |

The current real state readback is schema_version 1, task_id engineering-review-containment-001, task_revision 1, active false, held true, review_status HELD, code_status HELD. `control/state.next.json` and `worker/review.json` are absent. These facts come from the fresh metadata/read script, not the prior package's test-results claims. ˢʳᶜ

Read in full: primary target, behavior checker, original/corrected units, release checker/test (context and safety only), contract, package, task, component INDEX, original root fault report, original-answer audit input, current main specification, corrected plan, Battery AGENTS, verification skill/matrix, installed test-driven-development and feature-testing skills plus Python guidance. Relevant exact approval/checkpoint sections of investigation notes were read in bounded slices; no full 1,753-line notes read or full prior-history audit is claimed. ˢʳᶜ

Applied verification skill: `/Users/andre.richardson/.codex/plugins/cache/openai-curated-remote/codex-engineering-guardrails/1.1.1/skills/code-verification/SKILL.md`: independent requirement mapping, actual oracle review, safe existing-check selection, separate specification/quality verdict and unresolved execution. Installed testing guidance contributed behavior-over-interaction assessment, deliberate mock-boundary review, cleanup/isolation and regression sensitivity checks. Writing new tests, running a red/green cycle, repairing implementation and adding missing cases were outside this read-only assignment; this is not a claim of completed TDD or measured mutation sensitivity. ˢʳᶜ

Next: coordinator performs its fresh preflight, obtains any required exact temporary-write allowance, runs the existing checks if still authorized, and aggregates this receipt with its independent source reviews. This reviewer has no further authorized execution or repair work. Questions for you: No questions.
