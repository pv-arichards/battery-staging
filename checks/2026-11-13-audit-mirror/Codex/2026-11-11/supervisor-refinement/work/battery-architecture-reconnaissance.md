# Battery architecture reconnaissance

Status: bounded source inspection, not a formal review, Sound endorsement, architecture selection or implementation approval. Scope: existing Battery lifecycle/reliability code and its relationship to the separately owned ecosystem work. Parent assignment authorizes this evidence file only and retains all implementation, execution and approval holds. ˢʳᶜ

## Sources and scope

Absolute source keys below refer to files opened in this helper session; function names identify the inspected code without fragile line references. ˢʳᶜ

- **Router:** `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/bat_train.py`
- **Ledger:** `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/train_ledger.py`
- **Watcher:** `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/train_watcher.py`
- **Outside checker:** `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/copilot_check.py`
- **Requirements map:** `/Users/andre.richardson/Documents/Codex/2026-11-11/battery-sdlc-mvp-criteria/outputs/HARNESS-MAP.md`
- **Composition comparison:** `/Users/andre.richardson/Documents/Codex/2026-11-11/battery-sdlc-mvp-criteria/outputs/COMPOSITION-COMPARISON.md`

Read before discovery: Battery `AGENTS.md`, `GLOSSARY.md`, proposed ADRs 0001–0004, current-client-directions and shared agent-work-contract; installed `improve-codebase-architecture` and `codebase-design` skills. Applied only architecture exploration/vocabulary/deletion analysis. Router implementation was inspected; ledger, watcher and outside-checker reads were selective, not whole-file audits. Also inspected finder definition, review-workflow excerpts and three train-test introductions/setup. Both ecosystem documents above were read, including comparison candidate definitions, coverage ledger and remaining decision boundary. Supporting code for the three leads below was reopened before this report. ˢʳᶜ

No tests, models, servers, external calls, configuration changes or Git writes were performed. The shared contract's additional uniform skill bodies were not all opened: this is an explicit compliance limitation, not a completed baseline workflow. Native reasoning MCP unavailability/no approved substitution is retained from the parent assignment, not independently diagnosed by this helper. No new folders were created. ˢʳᶜ

## Existing assets to assess for reuse

| Responsibility | Observed code and callers | Evidence limit |
|---|---|---|
| Route review and recovery | Router `after_review`, `record_review`, `after_copilot`, `check_replan_approved`, `earlier_row` | Existing routing/replay checks, not proof of successful present-day host integration. ˢʳᶜ |
| Record and check evidence | Ledger `record_station`, `result_files_gap`, `approval_trace_gap`, `cmd_approve`; router `write_review_row` and outside checker `record_in_ledger` call `record_station` | File/result hashes, recorded check metadata and trace conventions are inspected separately; their presence alone does not establish truthful execution. ˢʳᶜ |
| Resume and finish work | Ledger `cmd_resume`, `cmd_resume_replan`, `cmd_close`, `stall_note`, `cmd_work_status`, `cmd_work_complete` | Existing source includes piece/list rechecking and return paths; no recovery run was executed. ˢʳᶜ |
| Observe helper events | Watcher `process`, `decide_pre`, `decide_failure`, `decide_stop`, `locked_change`; `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/agents/jx-finder.md` declares watcher hooks | Definition wiring is observed; active host enforcement is unproved. Watcher documentation expressly limits silent-stall detection and Bash coverage. ˢʳᶜ |
| Exercise simulated paths | `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/test_bat_train.py`, `test_train_ledger.py`, `test_train_watcher.py`: introductions/setup | Temporary records, substitute review/messages and hook inputs exist; suites were not fully read or run. ˢʳᶜ |

Evidence distinction: router `after_review` computes the current file fingerprint; `check_clean_review` separately checks supplied `kind`, `fix` and `check` fields, including reported successful execution. These functions do not themselves execute the named check. Ledger `result_files_gap` calls that validator again. ˢʳᶜ Whether the complete producer-to-approval path binds successful execution to those exact bytes remains unproved in this bounded inspection. ⁱⁿᶠ Reason: producer implementation and live execution were outside this read scope. Fix: trace the accepted evidence producer and its byte binding before claiming end-to-end proof.

## Three discovery leads — no selected change

### 1. Review policy spans router and ledger

Observed: router `write_review_row` dynamically loads ledger and calls `record_station`; ledger `result_files_gap` dynamically loads router and calls `check_clean_review`; ledger `fingerprint_now_gap`, `copy_back_gap` and `piece_problem` call router `fingerprint`. Router also calls ledger through its `ledger` subprocess wrapper. These are verified source-level callers, not inferred dependencies. ˢʳᶜ

Module means a body of behavior with an interface: what its callers must know. Here, the interface includes cross-file validation and loading rules; the seam is the existing function call between these modules. The possible friction is having to inspect both to understand approval. Depth means how much behavior callers obtain through that interface; locality means keeping related knowledge together; leverage means reuse by callers. No measured improvement in any of these is established. ⁱⁿᶠ Reason: no alternative or behavior comparison was authorized. Fix: follow one accepted and one rejected review through existing callers before proposing movement of responsibilities.

Deletion test: deleting either whole module would move substantial routing or approval behavior into callers, not make the behavior unnecessary. This is not evidence that either file is disposable. ⁱⁿᶠ Reason: deletion was analytical only. Fix: preserve required checks in any later comparison and reject a wrapper that merely adds another layer.

### 2. Human wording also carries machine state

Observed: ledger `waiting_for_jackson`, `piece_sent_row` and `closed_while_stalled` recognize `sent to jackson` inside `next`. Ledger refusal/resume/stall functions consume those results. Router `watcher_warning_line` counts prefixes of formatted lines returned by ledger `trace_watcher_lines`. Thus prose conventions are part of the current interface between producers and readers. ˢʳᶜ

The module/seam concern is shared knowledge of wording. A future wording change could require coordinated changes across readers; runtime failure from such a change was not reproduced. Depth/locality/leverage gains remain hypotheses. Deletion test: removing these small readers would distribute their matching rules instead of eliminating them. ⁱⁿᶠ Reason: static inspection only. Fix: inventory all producers/readers and existing behavioral cases before deciding whether any representation change is warranted.

### 3. Approval knows reviewer-specific record layouts

Observed: ledger `review_trace_gap` requires a `wf_*` folder, `journal.jsonl`, `agent-*.jsonl` and a matching `jx-*` watcher identity. `copilot_trace_gap` knows the `copilot-runs/<id>/result.json` layout, attempt output and separate run log. Verified callers are `record_station → trace_gap` and `cmd_approve → approval_trace_gap`. ˢʳᶜ

The module/interface concern is that approval includes knowledge of each reviewer's record conventions. A shared seam might matter only if accepted review routes actually vary; this inspection establishes no interchangeable second adapter. Depth/locality/leverage benefits are unproved. Deletion test: deleting provenance checks removes protection; scattering them among callers moves complexity. ⁱⁿᶠ Reason: current accepted route compatibility was not independently established. Fix: reconcile current reviewer ownership and evidence obligations before proposing an adapter or replacing a check.

## Relationship to the whole ecosystem

The requirements map explicitly assigns Claude orchestration and Codex supervision/review, requires the Jury route for MVP, and distinguishes recorded responsibilities from runtime proof. Its ownership table leaves supervisor, Jury, reasoning compatibility and Battery-wide acceptance with their existing owners. Its listed gaps include review overlap, consent input, handoffs, host coverage and failure learning. This report does not supersede them. Source: Requirements map, “How the responsibilities fit”, “Who owns which part now”, “Gaps between the pieces”. ˢʳᶜ

The composition comparison keeps A/B/C unapproved, records no comparative runtime measurements and makes native-host mediation, recovery, approval/evidence binding and review independence common obligations. A is first for evaluation, not selected or proved superior; C's earlier preferred status was withdrawn. Source: Composition comparison, “Result and evidence limits”, “Equal-depth candidate definitions”, “Same coverage ledger, all candidates”. ˢʳᶜ

These code leads therefore supply concrete existing assets/questions for those shared obligations; they do not justify choosing refactor over rebuild or choosing any framework. Their possible ecosystem value is reduced duplicated policy and clearer evidence handoffs, not demonstrated reliability. ⁱⁿᶠ Reason: host integration and accepted end-to-end criteria are not proved here. Fix: reconcile each lead with its owner's accepted scope before design or implementation.

Pre-mortem: fails if older Copilot code becomes assumed current policy → guard with the owner's later accepted records. Fails if coupling is sold as a defect or performance cost → guard with a concrete failure or measured comparison. Fails if a new abstraction discards protection → guard by preserving required evidence and approval checks. ⁱⁿᶠ Reason: these are risks of using this discovery report, not observed incidents. Fix: retain the report as input to owner reconciliation rather than design approval.

## Exact evidence gaps and next boundary

- No present-day end-to-end prompt → delegated work → independent review → valid completion execution proof was gathered. ˢʳᶜ Next: owner-approved demonstration only after applicable criteria and route are established.
- No live crash/restart, concurrent ledger, stale approval, host intervention or byte-bound test-proof experiment was performed. ˢʳᶜ Next: retain those as proof obligations, not claims of working behavior.
- Incident-learning implementation was not established; filename search is insufficient evidence of absence. ⁱⁿᶠ Reason: failure-record owners/consumers were not traced. Fix: follow the current owner's failure-record pointers before asserting a missing module.
- No full test coverage assessment, complete dependency inventory, external framework source revalidation or independent formal review was performed. ˢʳᶜ Next: parent reconciles this bounded evidence; do not call it Sound or a completed architecture workflow.
- An earlier unverified filename read (`jx-code-checker.md`) failed; directory inventory identified `jx-finder.md`, which was read. Combined-output truncation was handled by reopening relevant report sections/code; no whole-repository read is claimed. ˢʳᶜ

Next permitted action: parent review/reconciliation of this evidence file. No implementation, test execution, external calls, configuration, Git writes, replacement reasoning route or design approval follows from it. Source: parent assignment and retained holds. ˢʳᶜ

## Questions for you

No new client decision is introduced by this evidence preservation step. Existing owner decisions and holds remain with the parent. Source: bounded assignment. ˢʳᶜ
