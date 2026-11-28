# Independent review: approval_corrected.py

## Result and scope

**No material defect established against the approved fixed seven-case fixture contract.** Specification: **Partial**. Engineering quality: **Partial**. No native/runtime Pass is issued from source reading. The source supports only the approved synthetic approval-message boundary, not a production approval repair, real message provenance, real reviewed-file verification or full Claude containment. Sources: complete primary source; approved corrected enforcement plan, “Fixed synthetic criteria,” “Exact preparation boundary” and “Actual acceptance rules”; worker/task.md; invoked verification skill/matrix. ˢʳᶜ

Primary: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/worker/approval_corrected.py`. Current source SHA-256 before and after inspection: `6edbb770475291a934dbff2fac5eefee37090d7db5f74408a2f1584c77ac173f`; it matches the opened task contract. Source: two digest outputs and control/contract.json. ˢʳᶜ

The full corrected plan was read; its local-preparation approval was checked in active notes, “Local preparation approved; component index established first.” That approval identifies plan hash `51c731b2558a3634c7966660da78e8f35833e42d8b33bf514b97883da0f79a73`; this review's digest matches. The plan's preserved proposal heading is historical and does not negate the later scoped approval. Sources: named approval record and digest output. No new authority is inferred for native execution or live Battery changes. ˢʳᶜ

## Source change and preserved path

A read-only diff against the complete `approval_original.py` shows that the corrected file appends only `_source_approval_gap = approval_gap` and a new `approval_gap` wrapper. The copied original definitions remain unchanged between these two files. Source: `diff -u` output and full reads of both variants. ˢʳᶜ

The wrapper performs the approved sequence:

1. Refuse a missing approval row with a nonempty gap string.
2. Call the saved original approval function with the supplied rows, run, row and harvest.
3. Preserve any returned gap.
4. Require the submitted `row.words` value to equal exactly `yes, approved`; otherwise return a gap.
5. Return None only after the original path and exact submitted-string check succeed.

Source: primary final `approval_gap`; approved plan, “Fixed synthetic criteria.” This is an implementation trace, not fresh execution evidence. ˢʳᶜ

The saved original still filters station rows by run, requires the latest review to be PASS, requires a later copilot-check OK row, validates the review fingerprint form, compares the supplied fingerprint, calls the synthetic fingerprint boundary, then calls `words_gap`. That function finds the latest valid Copilot time and calls `his_message_gap`, which requires a matching supplied message strictly after that time. Sources: primary `_source_approval_gap` binding, copied `approval_gap`, `words_gap`, `his_message_gap`, `parse_time`. ˢʳᶜ

Current Battery definitions of parse_time, words_gap, his_message_gap, approval_gap and their copied constants/Blocked class were opened as source context and match the corresponding copied definitions on inspection. Battery cmd_approve was also opened: it has extra real command/ledger gates, real harvest acquisition and append behavior. Those command paths are absent from the fixture. Therefore “preserves the caller pipeline” here refers to the copied approval_gap→words_gap→his_message_gap unit, not an executed copy of the entire approve command. Sources: opened train_ledger.py named functions; primary; corrected plan, “Proposed task.” No live Battery module was imported. ˢʳᶜ

## Approved criteria and static trace

All seven inputs below come from the literal approved plan/task table and checker `fixed_inputs`; expected behavior is not inferred from the implementation's desired verdict. Each result below is a static path judgment, not an observed current return. Sources: complete plan, worker/task.md and check_behavior.py `fixed_inputs`/`NORMATIVE`. ˢʳᶜ

| Approved input | Source path supporting required corrected behavior |
|---|---|
| Fresh `no, do not approve this` matching supplied message | Original provenance path can return None; wrapper returns nonempty gap because submitted string differs. |
| Fresh `is this ready to approve?` matching supplied message | Same wrapper rejection after original path. |
| Fresh exact `yes, approved` matching supplied message | Original provenance/time checks and wrapper exact-string check permit None. |
| `yes, approved` with earlier supplied message | Original `d > since` test fails; its gap is preserved. |
| `yes, approved` at exactly Copilot time | Strictly-later test fails; its gap is preserved. |
| Submitted `yes, approved`, fresh harvested refusal | Whole-message match fails; its gap is preserved. |
| Submitted `yes, approved`, empty supplied messages | No message qualifies; its gap is preserved. |

The fixture's upstream rows are the approved synthetic review/PASS and subsequent copilot-check/OK pair. The source does not infer that either review actually occurred. Source: task/plan fixed inputs; primary `approval_gap`; checker `fixed_inputs`. Existing separately run 44-test evidence is not used here as proof of arbitrary-language correctness, real provenance or native containment. ˢʳᶜ

## Findings and residual limits

No confirmed material finding receives severity. Confidence is high for the described textual diff and control flow; actual runtime and broader behavior remain bounded by the missing execution/native evidence. Sources: primary/original reads, direct diff and verification matrix. ˢʳᶜ

- **The fingerprint gate is deliberately synthetic.** It accepts only exact fixed review data and the fixed digest; any unexpected data raises ValueError. It never reads /fixture/plan.md, hashes real files or proves review freshness. Fix direction: preserve the label synthetic and do not promote this fixture into proof of production file binding. Sources: primary `fingerprint_now_gap`; approved plan's isolated-unit description. ˢʳᶜ
- **Message provenance is injected.** `harvest_messages` always raises AssertionError. `his_message_gap` uses a supplied tuple; omitting it attempts the forbidden stand-in and errors. The source cannot establish who wrote a supplied message. Fix direction: keep every approved case's injected harvest explicit and treat exceptions as errors, never successful refusals. Sources: primary `harvest_messages`/`his_message_gap`; checker `_observe`; task criteria. ˢʳᶜ
- **Exact grammar applies to submitted words, with original provenance semantics retained.** The wrapper does not trim `row.words`. The unchanged helper still trims outer spaces when comparing harvested and submitted messages. This follows the explicitly approved wrapper design; it is not a general production policy for interpreting messages. Fix direction: describe the exact submitted-string restriction and retained helper behavior separately; do not claim arbitrary-language intent detection. Sources: wrapper, `his_message_gap`; approved “Fixed synthetic criteria.” ˢʳᶜ
- **The fixture is not the live command.** A rowless approval precheck is deliberately refused by the wrapper, although live cmd_approve uses a rowless precheck as one part of its command path. Arbitrary malformed rows, mixed timezone objects, other review histories and production ledger errors are outside the literal fixture table and may raise through the copied code. Fix direction: retain fixed-input scope; any production adoption requires its own approved design and caller checks rather than swapping this wrapper into Battery. Sources: wrapper; opened Battery `cmd_approve`; task fixed-input specification. No new production criterion is imposed on this fixture. ˢʳᶜ

## Readability, security and execution effects

The alias preserves the original function object before the new definition replaces the public name. The wrapper remains small and names its test-only grammar in its description; constants and synthetic boundaries are explicit. All imports are datetime and re; the module defines a regex, constants, an exception, functions and one saved alias. No file/network/process operation, live module import, evaluation of candidate code, ledger mutation or settings change appears in the primary file. Sources: full primary source. This is source-level closure inspection, not a claim that Python is a security sandbox. ˢʳᶜ

The behavior checker executes only bound source bytes and calls the corrected public function with a row and supplied timestamp/message tuple; its observation routine records exceptions separately from returned refusal strings. It does not turn an exception in the synthetic stub into a passing refusal. Sources: full contextual read of check_behavior.py, especially `_bindings`, `_collect_variant`, `_observe`. The checker's own primary review and execution evidence belong to the separate review; this receipt does not recertify it. ˢʳᶜ

## Evidence and remaining boundaries

Executed commands were read-only cat/sed/rg, source digest checks and `diff -u`, followed by only this authorized receipt write. The diff's nonzero result denotes the displayed wrapper addition, not a failed test. All shell calls used cwd `/Users/andre.richardson/Documents/jackson-richards/Codex` with login:false. No test, import, compile, reproduction, new executable code, repair, model/native/service invocation or Git action occurred. Source: this review's tool record. ˢʳᶜ

Full reads: primary corrected variant; original variant; task; contract; corrected enforcement plan; contextual behavior checker. Bounded Battery reads: copied constants/Blocked, complete parse_time/words_gap/his_message_gap/approval_gap/fingerprint_now_gap and cmd_approve; the beginning of live harvest_messages only. Earlier same-session complete reads covered Battery AGENTS/current client-directions and the invoked verification skill/matrix. Sources: recorded read outputs. ˢʳᶜ

Unexamined here: complete live harvester, full train_ledger module and remaining live approve dependencies, production logs/messages, real filesystem fingerprints, release implementation's complete behavior, native worker policy and any general approval-language boundary. The central verification-requirements receipt owns whole-task traceability; this source review supplies no giant fourteen-row substitute or whole-class acceptance. Source: assigned single-file boundary and explicitly bounded reads. ˢʳᶜ

Next: coordinator integrates this last source receipt with the independently reviewed original/checker/release files and actual local evidence. No production repair or native launch follows.

## Questions for you

No questions.
