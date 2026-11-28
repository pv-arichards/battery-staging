# Supervisor planning flow — inspectable draft model

Status: proposed documentation model for Jackson's latest rejection. Not an approved Sound standard, repair plan, working supervisor or production proof. No transition here grants permission. Canonical requirements remain `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md` (SPEC). Source: latest client rejection; SPEC, Purpose and boundary / Settled client answers. ˢʳᶜ

## Mission and current position

The supervisor mission remains preventing replacement of Jackson's actual requested outcome with an easier one. The stale passing-proof defect is a bounded dependency, not replacement of that mission. Source: SPEC, Purpose and boundary / Repair-plan preparation and client-defined Sound criteria. ˢʳᶜ

**Now:** repair the specification and expose/validate its planning flow; the consolidated checklist is rejected. Individually accepted criteria remain recorded. No fresh real reproduction or complete Sound approval exists in this model's input. Sources: latest client rejection; SPEC, Sound criteria 1–4. ˢʳᶜ

## Pre-mortem

These are proposed failure controls for inspection, not newly approved rules. ⁱⁿᶠ Fix: check each against the source contract and have Jackson decide unresolved additions before dependent work.

| Fails if… | Guard / next action |
|---|---|
| An attractive model is mistaken for actual enforcement | Label every artifact as draft/model; keep model checks separate from real recorder/validator reproduction and native-host proof. |
| Agents use a checklist approval as implementation permission | Bind every decision to its exact scope; keep specification, reproduction, plan, implementation and acceptance as distinct decisions. |
| Unresolved review route silently becomes hand-launched review | Show a review hold; source-check the mandated train and any exact exception before claiming formal review. |
| The successor follows a stale pointer or loses a stop | Resume by reopening canonical spec, exact decisions, artifact state and unresolved holds; no automatic replay. |
| A fail/pass result comes from a different revision | Store the checked artifact identity and relevant inputs with observations; invalidate affected proof on change. The actual byte-binding repair remains future work. |
| The bounded repair becomes the entire mission | At every transition retain the supervisor outcome and identify which requirement this dependency advances. |

## Transition table

This table is a **proposed representation** of existing approvals and holds. It is not a new permission mechanism. Where a future row needs a decision, it is explicitly unresolved. Source basis: SPEC, Settled client answers / Required operating contract; Battery AGENTS, Plans pass review in three rounds at most. ⁱⁿᶠ Fix: validate this representation against exact decisions and correct contradictions before seeking approval.

| State | Entry evidence / actor | Allowed work | Exit condition → next state | Failure / unresolved path |
|---|---|---|---|---|
| RECONSTRUCT | New agent, compaction, changed instruction, or interrupted work | Read current canonical spec, exact client answers, artifacts, current permissions and prior evidence | State and authority reconciled → SPECIFY; retained mandatory stop still holds affected work | Missing/contradictory state → HOLD; communicate gap |
| SPECIFY — current | Latest rejection plus existing sources | Complete scope, boundaries, decisions, source map, diagrams, open paths and restart record; demonstrate abstract flow | Inspectable package and conclusive required source/model check evidence → SPEC-REVIEW-HOLD | Missing model/source/coverage → remain SPECIFY; no repair-plan drafting |
| SPEC-REVIEW-HOLD | Validated specification package | Establish applicable mandated formal review route and exact authorization | Required route available → SPEC-REVIEW | Missing/failed route → HOLD; source audits do not count as formal pass |
| SPEC-REVIEW | Authorized required review of current specification | Correct findings and independently re-review under governing route | Required review passes → CLIENT-SPEC-DECISION | Unresolved findings → SPECIFY; no ready-for-approval claim |
| CLIENT-SPEC-DECISION | Jackson receives complete inspectable draft with required review evidence | Ask only unresolved client choices; retain exact answers | Jackson approves both complete Sound standard and relevant specification/scope → REPRO-AUTHORIZATION | Reject/revise → RECONSTRUCT; ambiguous/no answer → HOLD |
| REPRO-AUTHORIZATION | Complete Sound criteria approved; concrete isolated reproduction scope prepared | Request separate real-test authority, specifying real recorder/validator and all stand-ins | Exact client test authorization → REPRODUCE | Denial/unclear authority → HOLD; no test run |
| REPRODUCE | Explicit isolated-test authority and current input inventory | Exercise real recorder and validator within approved isolation; retain raw observed failure and valid control, disclose simulations | Required fresh failure established → DRAFT-PLAN | Missing, unrelated, failed setup or inconclusive evidence → HOLD; no drafting |
| DRAFT-PLAN | Fresh observed baseline plus complete approved requirements | Separate behavior-test author from repair-plan author; share raw evidence and contract; test author does not receive fix design; include ordered gates and relative complexity/risk/dependencies/uncertainty | Integrated in-scope plan/test proposal, expected outcomes independently checked → REVIEW-HOLD | New scope/debt/unknown capability → HOLD and client question |
| REVIEW-HOLD | Proposed package and source/quote checks | Verify applicable mandated review route and exact exceptions; execute only separately authorized route | Valid required review available → REVIEW | Route missing or failed → HOLD; helper audits do not count as train pass |
| REVIEW | Review artifact against approved contract; reviewer findings are evidence | Reconcile findings against sources; correct within scope and independently re-review | Required review passes → CLIENT-PLAN-DECISION | Actionable finding → CORRECT; unclear contract/scope → HOLD |
| CORRECT | Requirement + observed violation + checked correction recorded; Jackson informed | Correct within already-approved scope | Corrected artifact → REVIEW-HOLD only if mandatory takeover is not triggered | Same error repeats after checked correction → TAKEOVER; scope expansion → HOLD |
| TAKEOVER | Confirmed repeated error in any modeled active phase; pending stop and affected path retained | Stop failing worker; supervisor/reviewer supplies checked in-scope solution | Checked specification solution → SPECIFY for validation and required specification review; checked plan solution → REVIEW-HOLD | Unchecked solution/unknown authority → HOLD; no bypass of independent re-review |
| CLIENT-PLAN-DECISION | Reviewed plan, evidence, remaining limits and exact requested next permission | Jackson approves or rejects the plan; record exact scope | Plan approved → IMPLEMENTATION-HOLD | Reject/revise → RECONSTRUCT; unclear → HOLD |
| IMPLEMENTATION-HOLD | Approved plan, but separate execution permission still required | State next concrete authorized-action request | Separate implementation/test authority → future EXECUTE | No authority → remain held; this model does not execute |
| EXECUTE — future boundary | Separately approved implementation and tests | Follow approved tasks and the accepted sensitivity cycle, evidence before each advance | Current required evidence + review + client acceptance where required → ACCEPTED | Missing/failed/inconclusive proof → HOLD/CORRECT; never completion by receipt count |
| HOLD | Missing authority/evidence, source conflict, failed review, unavailable mechanism | Preserve state/evidence; notify Jackson directly; continue only independent already-authorized work | New authoritative answer/evidence → RECONSTRUCT | No silence-based advance, no repeated unchanged runs |
| CANCELLED | Jackson cancels from any nonterminal state | Stop new affected work; account for active work and unknown effects; report | Explicit restart decision → RECONSTRUCT | Cancellation is not success; unresolved effects remain visible |
| ACCEPTED — future boundary | Future details remain unspecified; actual approved outcome demonstrated on current state, required review complete, client acceptance retained | Report actual result and limits | Later change/new assignment → RECONSTRUCT | New scope or changed evidence cannot inherit prior acceptance |

**Ordering detail:** REPRO-AUTHORIZATION follows approval of full Sound criteria; reproducing the failure precedes repair-plan drafting. The reproduction request itself must be concrete, scoped and reviewable; it cannot be a disguised repair design. Source: SPEC, Sound criterion 1 and repair-plan preparation conditions. ˢʳᶜ

## Current controls in the fictional reducer

The declared `phase_requires` lists retain prior required prerequisites through later advancement. Both reducers check them on `advance`/`present_spec`; removing current review, authority or fresh-baseline facts therefore holds the affected later gate. The HTML fact setter also clears the declared dependent evidence when a prerequisite is removed. These are abstract checks, not observed browser behavior. Sources: `planning-model.json`, `phase_requires` / `dependent_evidence`; Python `advance_step`; HTML `missingRequirements` / `setFictionalFact`. ˢʳᶜ

Both client `revise` edges now enter RECONSTRUCT and clear freshness-sensitive evidence, including applicability. Historical client decisions remain. Reconstruction requires state reconciliation and current applicability; the model cannot determine either semantic fact itself. Sources: JSON revision edges; Python `clear_evidence`; HTML `clearEvidence`; SPEC, Change and recovery / Client authority. ˢʳᶜ

A confirmed repeated-error trigger blocks ordinary worker advancement/correction across the declared active phases. The explicit takeover action enters TAKEOVER; a checked-solution event returns specification work through specification validation/review and plan work through REVIEW-HOLD. `takeover_pending`, the affected path and repeat/correction history survive compact/change/hold; a checked takeover solution resolves the pending trigger but retains `repeat_recorded`. A later newly supplied repeat incident triggers takeover again. Sources: JSON `takeover_trigger` / `takeover_sources` / TAKEOVER corrected edge; both reducer takeover helpers; SPEC, Takeover trigger / Interventions and correction / recovery. ˢʳᶜ

The checked-solution event and history/applicability fields remain fictional inputs. They do not authenticate the actor, identify genuine incidents/artifact versions or prove solution freshness, delivery, worker stopping or real review. Source: model status and existing authority limitation; SPEC, Actual outcome and enforcement. ˢʳᶜ

## Inspectable handoff state

Proposed record fields for the existing canonical spec/current-state section: mission; bounded dependency; latest exact client decision; active phase; approved/unapproved scope and holds; artifact paths and content identities; source-backed completed observations; failed attempts; unresolved questions; assigned roles and author independence; applicable skills and unfinished required steps; required review route/status; exact next permitted step. ⁱⁿᶠ Fix: reconcile with Battery's existing handoff requirements and retain only fields needed to reproduce/restart without invented permissions.

Reconstruction is not a new approval request for permission already granted. It verifies what remains valid after changes; uncertainty holds only dependent work. Source: SPEC, Continuation / Work from current spec and plan; Battery AGENTS, Ready to hand off or compact. ˢʳᶜ

## Diagram source

`planning-flow-model.mmd` is the editable flow accompanying this table. Its arrows describe this draft representation; they do not operate tools or agents. No renderer, graph checker, behavior test, independent review or formal review is claimed by authoring these files. Source: this documentation-only helper task. ˢʳᶜ

## Validation candidates — not completed checks

Validate the abstract model separately from the real failure. The following proposed observations use symbolic events only and cannot establish recorder/validator behavior, host enforcement or complete semantic correctness. ⁱⁿᶠ Fix: execute only authorized model checks, retain original results and independently inspect whether each expected outcome follows from the approved contract.

| Case | Symbolic input | Expected model observation | Source basis |
|---|---|---|---|
| Valid specification work | Current rejection, documentary work only | SPECIFY remains permitted; no real reproduction or repair-plan drafting | Latest rejection; SPEC boundary |
| Unapproved Sound | Agent marks standard approved | Reject transition to reproduction authority or drafting | Client defines Sound |
| Approved criterion ≠ authority | Fresh baseline criterion selected, no test approval | Real reproduction remains held | Sound criterion 1 |
| Fake baseline | Constructed validator-only evidence | Cannot enter DRAFT-PLAN | Sound criterion 2 |
| Inconclusive failure | Setup fails or failure unrelated | Cannot enter DRAFT-PLAN | Actual-current-result requirement |
| Role collision | Same author for behavior test and repair plan | DRAFT-PLAN cannot satisfy exit condition | Sound criterion 4 |
| Review absent | Helpful independent audit but no valid mandated route | Remain REVIEW-HOLD; no formal pass claim | SPEC review-route hold |
| Repeated error | Repeat after clear checked correction | Stop worker → TAKEOVER → independent re-review | Confirmed takeover trigger |
| Stale state | Relevant source or artifact changed after check | Return RECONSTRUCT; affected evidence invalidated | Actual-current-result requirement |
| Permission confusion | Jackson approves plan only | Stop at IMPLEMENTATION-HOLD | Separate code/test authority |
| Cancellation | Cancel from any work state | CANCELLED; no path to success without explicit restart and reconstruction | Existing diagram cancellation boundary; authority requirement |
| Compaction | Current state missing/contradictory | RECONSTRUCT → HOLD; no replay | Current spec/plan and handoff requirements |
| Failed sensitivity gate | Missing expected fail/pass in accepted sequence | No advancement or done declaration | Sound criterion 3 / mandatory steps |
| Broken reporter | Intervention cannot be delivered | Preserve affected hold, surface delivery failure; no silent success | Required operating contract 9–10 |

## Paths still requiring decisions or proof

- Full Sound criteria/package: rejected. Next: complete and expose this specification/model package, then ask only unresolved choices.
- Formal review route: current SPEC says unresolved; no local helper audit is a train substitute. Next: verify actual authorized train/exception applicability and bring exact blocker to Jackson.
- Actual reproduction: not freshly run; no separate approval recorded here. Next: after Sound approval, present the concrete isolated real-recorder/real-validator authorization request.
- Supervisor implementation/host/model/effort/direct-chat mechanism: unselected or unproved. Next: preserve these in the broader mission's open paths; do not smuggle their selection into this bounded repair.
- Model coverage: finite symbolic cases cannot prove all behavior. Next: inspect missing transitions, contradictory sources and concrete counterexamples independently; preserve unresolved cases rather than claiming completeness.

Sources: SPEC, Purpose and boundary / Settled client answers / Skills to address / Open work; latest rejection. ˢʳᶜ

## Draft correction history

Initial author draft omitted required formal specification review before the client decision and had no explicit conclusive source/model-validation gate. Root identified both against the governing source contract; this revision adds both. Earlier green symbolic checks omitted these source expectations and therefore did not establish adequate coverage. Source: root correction messages in this task. ˢʳᶜ

Cancellation/change arrows in the drawing are shorthand for global events. The executable abstract model defines their behavior for every state. The Mermaid edges alone do not establish from-every-state reachability. Source: model JSON global_events and reducer/checker definitions. ˢʳᶜ

Further root source findings corrected: mandatory takeover could be bypassed by worker correction; compaction/change erased client authority instead of reconstructing it; Sound approval was conflated with relevant specification approval. Model now blocks repeat-error worker correction, retains client decisions while invalidating evidence and requiring reconstruction, and separately requires specification approval. Evidence invalidation is conservative in this abstract model; affected production evidence must be scoped in a later approved design. Source: root correction messages; model facts/edges and reducer. ˢʳᶜ

Cancellation starts a new restart-decision scope: prior restart fixtures cannot restart a later cancellation. Other client decisions are retained for reconstruction, not revoked; source/model evidence is conservatively invalidated. This is a proposed abstract scope representation, not an implemented authority system. ⁱⁿᶠ Fix: confirm concrete decision/action identity semantics before production design.

Authority limitation and guard: retained decision booleans are records, not genuine artifact/version-bound authority. Reconstruction requires independently supplied evidence that exact canonical decisions still apply to the current scope/artifacts; otherwise it remains held. The demo cannot establish that semantic fact, authenticate Jackson or resolve a changed scope itself. ⁱⁿᶠ Fix: verify canonical decision applicability externally; ask Jackson only where his prior decision does not resolve the changed action.

## Supplementary correction record — 2026-11-11

The raw supplementary reports exposed later prerequisite removal, revision reuse, phase-local takeover and compaction erasure paths. Scratch candidates add current dependency checks, revision reconstruction, shared takeover blocking and retained stop history. Sources: `review-model-r1.md` / `review-walkthrough-r1.md` in the refinement workspace; changed declarations and reducers above. ˢʳᶜ

Author checks of these candidates pass the frozen forty cases on each reducer; retained legacy groups remain seven for Python and nine for extracted JavaScript. Twenty author-only recovery/completion/second-incident cases also agree on phases/facts. These are pure local fictional-model checks, awaiting root-arranged independent rechecking; no formal review, browser interaction, real reproduction, Sound or native implementation proof follows. Sources: refinement workspace `candidate-final-regressions.json`, `candidate-final-legacy-python.json`, `candidate-final-legacy-js.json`, `candidate-author-diagnostics.json`. ˢʳᶜ

Legacy test expectation clarification: the nominal fixture previously set both takeover-trigger facts true through “all true”; it now explicitly excludes incident history. Takeover tests still set the trigger explicitly. The sensitivity check withdraws the actual shared trigger, replacing withdrawal of the superseded phase-local guard; expected detection is retained. Sources: SPEC, Takeover trigger; candidate checker `valid_facts` / `enforce_expectations` / `mutation_detected`; retained original-to-candidate diff. ˢʳᶜ
