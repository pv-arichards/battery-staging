# Battery MVP — bounded reuse assessment

Status: author source reconciliation, 2026-11-13. Not an approved MVP, implementation plan, folder choice, independent review or Sound claim. Current user direction is to proceed with the MVP/reuse assessment. No production code, settings, Git state or existing owner's requirements are changed by this note. ˢʳᶜ Source: current chat and this note's scope.

## Authority and source keys

Existing owners retain their requirements. This note does not become another Battery specification. ˢʳᶜ Sources: E, O and H below.

- E: `/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/outputs/BATTERY-ECOSYSTEM-REQUIREMENTS.md`, complete read; E01–E15 are the ecosystem capture, not approved mechanisms.
- O: `/Users/andre.richardson/Documents/Codex/2026-11-11/battery-sdlc-mvp-criteria/outputs/BLUEPRINT-NOTES.md`, exact restricted-toolset, Jury-path, fixed-role and desktop-surface sections read.
- H: `/Users/andre.richardson/Documents/Codex/2026-11-11/battery-sdlc-mvp-criteria/outputs/HARNESS-MAP.md`, complete read; owner assignments and proof gaps.
- C: `/Users/andre.richardson/Documents/Codex/2026-11-11/battery-sdlc-mvp-criteria/outputs/COMPOSITION-COMPARISON.md`, complete read; framework compositions remain unselected and unmeasured.
- R: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/Claude reliability specification.md`, complete read; actual-outcome, current-evidence, containment, correct-work, sibling-fault and authority obligations.
- S: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md`, Required operating contract and Monitoring coverage read; current activity/approval status is not inferred from these requirement sections.
- J: `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/SPEC.md`, Confirmed handoff-readiness criterion and section inventory read; Jury-wide history is not fully audited here.
- P: `/Users/andre.richardson/Documents/Codex/2026-11-11/battery-sdlc-mvp-criteria/outputs/RELIABILITY-CHALLENGE-CASE.md` and `FIRST-PROBE-RESULTS.md`, complete reads; their reported historical experiments were not rerun here.
- T: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/`; function names below identify directly inspected source, without line-number pointers.
- F: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/agents/jx-finder.md`, complete read; declared hooks are not proof of effective running configuration.

These keys describe actual read scope; linked sources inside those records are not all independently opened. ˢʳᶜ Source: this chat's read history.

## Fixed scope that a smaller release must preserve

- Both Claude and Codex are required; Claude orchestrates and Codex supervises/reviews. No duplicate routine checker is selected. ˢʳᶜ Sources: O, Fixed role assignment; H.
- MVP must demonstrate Jury escalation, its decision and return to valid work. Building in stages does not permit early MVP acceptance without that path. ˢʳᶜ Source: O, Jury path required for MVP.
- A restricted supported toolset is permitted, provided unsupported routes are actually withheld, affected work is disclosed and supported work usefully completes. The particular tool list and enforcement remain unselected/unproved in that record. ˢʳᶜ Source: O, Restricted toolset may pass MVP.
- Current Claude use is desktop Code; future Squire integration and likely CLI transport are recorded separately. Terminal-only evidence cannot simply be credited to desktop. ˢʳᶜ Sources: O, Current desktop use and future Squire direction; P.
- Preventing substituted goals must be paired with useful correct work, current evidence and legitimate correction/reporting. A connected supervisor or stored task state alone is insufficient. ˢʳᶜ Sources: R, Required behavior and acceptance; P.
- Learning, live drift recovery and successor continuity belong to the ecosystem goal. An automatic policy-changing mechanism has not been approved by the requirements capture. ˢʳᶜ Source: E, E08–E09 and E14–E15; Authority and current stage.

## Existing pieces: observed value and reuse obligations

No row below grants reuse approval or claims current runtime success. The obligation column is proposed follow-up, not a selected replacement design. ⁱⁿᶠ Reason: this is static source inspection. Fix: verify each selected piece through its actual caller and supported host before accepting its reuse.

| Piece / inspected source | Source-level observation | Obligation before reuse |
|---|---|---|
| `T/bat_train.py → fingerprint` | Reads file bytes, includes names relative to the declared root and rejects a resolved file outside it. ˢʳᶜ | Check intended identity semantics and callers; a fingerprint does not establish test execution or meaningful correctness. |
| Router `after_review`, `record_review`, `write_review_row`; ledger `result_files_gap`, `cmd_approve`, `approval_trace_gap` | Router records current fingerprints/result-file hashes and calls ledger; ledger reopens result files and calls router validation. `record_review` routes CLEAN to Copilot. ˢʳᶜ | Preserve required approval/evidence protections; reconcile the specific review sequence with current owners before adapting it. |
| Router `check_clean_review` | For built work checks supplied `fix`, command, `required`, `ran` and successful `exitCode` fields. For writing it returns after validating the kind. It does not execute the supplied command. ˢʳᶜ | Trace the trusted producer, exact checked revision and actual execution/result. Do not elevate metadata validation into operational proof. |
| Ledger `review_trace_gap`, `copilot_trace_gap`, `trace_gap` | Approval recognizes `wf_*`/journal/helper files and the Copilot result/output/log layout. ˢʳᶜ | Determine the actual supported review route and its record producer. Removing layout checks without replacement would remove existing protections. |
| Ledger `waiting_for_jackson`, `piece_sent_row`, `closed_while_stalled`; router `watcher_warning_line` | Waiting state recognizes wording in `next`; warning counting consumes formatted ledger lines. ˢʳᶜ | Inventory all producers/readers before changing representation or wording. No wording-change failure was reproduced here. |
| Watcher `process`, `allowed_roots`, `locked_places` | Source dispatches selected hook events, handles exempt handback tools, stores per-helper state, and constructs allowed/protected paths. Its documentation states Bash/path and silent-stall limits. ˢʳᶜ | Prove effective installation and relevant action coverage in the actual host; do not claim all-action containment from these hooks. |
| F; watcher `workspace_root`, `default_ledger`, `default_state_dir`; outside checker path definitions | F points hooks to the current Battery location. Watcher derives its workspace by ascending four directories. Ledger has an absolute default path with `TRAIN_LEDGER` override; Copilot derives its checks paths from `B.parent.parent`. ˢʳᶜ | Establish one intended set of paths, configuration and records before relocation; inspect overrides and consumers together. |

The scout's three leads—cross-file review policy, prose carrying state, and reviewer-specific layouts—are corroborated for these inspected functions. This does not independently verify every scout statement, all callers or test coverage. ˢʳᶜ Sources: directly inspected T functions and `work/battery-architecture-reconnaissance.md`.

## Candidate MVP coverage — not accepted DoDs

All rows are scope proposals (mine), not implementation claims. They preserve the captured outcomes while limiting supported routes rather than silently deleting whole lifecycle stages. ⁱⁿᶠ Reason: complete MVP criteria are not agreed. Fix: independently challenge this crosswalk, reconcile remaining owner decisions and confirm observable acceptance with Jackson before planning implementation.

| Ecosystem requirements | Candidate minimum behavior | Evidence still needed |
|---|---|---|
| E01, E05, E07, E09 | An indexed task record carries the original request, criteria, permissions, required reads, current stage, dependencies and next permitted action. | Applicable owner record format, authority binding and real completion/rejection evidence. |
| E02, E03, E04, E12 | Evaluate observed failures and reusable pieces against the complete intended workflow; retain dependency effects, counterevidence and independent challenge. | Native reasoning-service analysis and permitted peer challenge; no framework/folder winner follows from this note. |
| E06, E10, E11 | Claude partitions/delegates with applicable skills and permitted resources; Codex supervises/reviews; Jury escalation returns to valid work; unsupported routes are withheld while valid work completes. | Supported tool manifest, native observation/hold/report/return contract, routing decisions and useful-work proof. Point scale/resource formula remain open. |
| E08, E09 | In-session drift, interruption, compaction and a successor recover the same current scope/permissions, reconcile actual effects and identify unfinished work. | Current-versus-stale evidence, unknown-effect recovery and missing-approval handling. J's confirmed criterion is an owner-specific precedent, not an automatic Battery-wide adopted test procedure. |
| E13, E15 | Observe actual execution, independently assess results and perform approved local deployment/use with visible failure and recovery evidence. | Real host behavior and deployment/rollback contract; no runtime test or activation is authorized by this note. |
| E14, E15 | Record an incident, distinguish observation from suspected cause, verify correction, and retrieve the relevant lesson during later planning/execution. | Learning-change authority, lesson applicability/retirement and proof that subsequent work uses the lesson without weakening checks. No autonomous rule changes are proposed as already permitted. |

Development order remains proposed. The first ordinary completion path must be preceded by enough evidence that the intended host can enforce the required restriction and report trouble. P shows why stored or synthetic checks alone cannot settle that question. ⁱⁿᶠ Reason: full integrated host behavior remains unproved. Fix: define the smallest capability question and expected valid/invalid outcomes with the owners before any separately approved native experiment; do not start another general-purpose framework as a substitute.

## Folder alternatives — current evidence does not select a winner

These are alternatives under assessment, not a fair-reviewed client choice packet. No implementation size, timing or performance ranking has been established. ˢʳᶜ Sources: C's measurement limits and current read-only work.

| Alternative | What it retains / requires | Strongest case | Principal risk and guard |
|---|---|---|---|
| Improve in the existing root | Retain current paths and adapt the selected code/configuration in place after approval. | Keeps the present path conventions available for inspection. | Old and new workflow assumptions may mix. Guard: identify active consumers/configuration and explicit phase ownership before edits. |
| Clean assembly folder with selective reuse | Preserve source records; inspect/adapt selected mechanisms and explicitly wire their paths, instructions and records. | Allows a bounded assembly to be evaluated without treating every old mechanism as required. | Copying code can leave old hooks/shared records or create competing authorities. Guard: complete the relocation/activation map and keep one requirements authority. |
| New implementation of required behavior | Retain agreed requirements, incidents and verified cases; reimplement chosen behavior after comparison/approval. | Can replace a piece whose required behavior cannot fit its existing design. | Discards protections and takes on unproved replacement work. Guard: inventory required behavior, demonstrate replacements and retain the old source until migration is approved. |

Assessment (mine): the evidence supports selective evaluation of existing mechanisms. It does not yet justify either a complete rewrite or a claim that a new folder is safer/faster. My earlier preference for a clean folder is qualified by the directly inspected path and record dependencies above. ⁱⁿᶠ Reason: no relocated or competing implementation has been exercised. Fix: complete the path/consumer map and independent challenge before choosing the location.

## Pre-mortem and review frontier

- Fails if a narrow demo drops required containment, both roles or Jury → guard by retaining the fixed-scope rows and real valid/invalid work. ⁱⁿᶠ Fix: check the candidate scope against E, O and R before any implementation proposal.
- Fails if a copied module keeps the old hook or shares an unintended record store → guard with one explicit path/configuration map. ⁱⁿᶠ Fix: trace hook → code → record → approval consumer before relocating.
- Fails if source inspection becomes a runtime claim → guard by retaining separate source, historical-receipt and current-execution evidence. ⁱⁿᶠ Fix: require actual host proof at the later approved execution gate.
- Fails if new documentation replaces useful completion → guard by making this note an input to one bounded decision, not another specification or accepted MVP. ⁱⁿᶠ Fix: use the note to close the scope/reuse decision and proceed through its actual phase gates.

Independent challenge is incomplete. Current native tool inventory exposes sequential-thinking but not the named decision-matrix/adversarial services. Exposure is not a successful service call. No service was substituted, analysis session invoked or synthetic service trial performed. ˢʳᶜ Source: fresh `ALL_TOOLS` name inspection and this chat's tool record.

Available subagent schema offers GPT models; Battery's default helpers are Sonnet/Haiku and its required review route cannot silently be replaced. The old supplementary GPT exception is scoped to its earlier package and R3 stop. A new bounded challenge needs an established permitted route or explicit exception. ˢʳᶜ Sources: current tool schema; Battery AGENTS.md, Helpers run on Sonnet or Haiku / Plans pass review in three rounds at most; retained transfer and DECISIONS.

The research skill's delegated-research step has not been completed for this note. This is the coordinator's source reconciliation of existing records/scout findings, not a newly completed delegated research or independent-review workflow. Uniform baseline skill bodies were opened; building/profiling/interview/review steps remain phase-gated, and their example limits are not adopted. ˢʳᶜ Source: this chat's skill reads and activity.

Next permitted work: preserve this bounded evidence, prepare the exact independent-challenge input, and continue factual path/consumer inspection. Folder selection, accepted MVP DoDs, implementation, native trials and Sound remain held. ˢʳᶜ Sources: current scope and retained approval boundaries.
