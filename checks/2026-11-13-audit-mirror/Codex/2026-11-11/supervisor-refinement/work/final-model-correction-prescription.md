# Proposed final bounded correction prescription

Status: revised proposal for root source review before release to the implementation helper. No target edits, implementation, test pass, final recheck, formal clearance or Sound claim. Frozen primary SHA-256: `3770619f92c70c618864188932ca1d79c874d210a56c27f56fa4339be9574c65`. Source: current assignment; local final hash check. ˢʳᶜ

**New evidence changes the earlier prescription:** root identified the source distinction exercised by the independently frozen controls: fresh direct Sound/specification grant fixtures assert approval of the current relevant artifact, whereas restored historical records need the explicit *recovery* applicability check; specification takeover returns through SPECIFY validation, and REVIEW takeover returns to REVIEW_HOLD with review proof cleared. The earlier proposal's blanket initial applicability requirement, new CORRECTION_REVIEW state and new reviewed action would change those controls. They are withdrawn. Preserve the public interfaces and valid milestones below. Source: canonical SPEC **Client authority**, **Change and recovery**; model `sound_client`/`spec_client` labels and `RECONSTRUCT/reconciled`; root's compatibility/source clarification. The controls exercise this interpretation; they are not client policy. ˢʳᶜ

Scope: four existing contract defects only—withdrawal of recovered-decision applicability at later gates; editable derived stop bypass; early takeover returned to the wrong work stage; and delayed detection during interruption losing its affected origin. No new client criterion, production authority design, actor/artifact/temporal identity system, limit or execution permission is selected. Source: assigned scope and canonical SPEC **Cross-model offer — continue with GPT findings**. ˢʳᶜ

## Pre-mortem before the proposed correction

These are proposed design guards (mine), not observed test results. ⁱⁿᶠ Fix: root reviews them against the cited sources before releasing the prescription, then separate agents perform implementation and final verification.

| Fails if… | Guard |
|---|---|
| A fresh direct approval path is blocked by a newly invented criterion | Recovery applicability is required only after recovery/change has retained grants; the initial direct-grant path is unchanged. |
| An actual checkbox/function call erases the stop | Reject writes to derived fields in the setter itself; retain read-only UI output. Trigger-input removal cannot resolve a recognized incident. |
| The current screen phase replaces the interrupted work identity | Retain the ordinary affected checkpoint separately from the current phase and interruption return phase. |
| An early corrected request needs future plan proof to receive re-review | Reuse REVIEW_HOLD/REVIEW with explicit early-correction context; its review requires route/current correction-review evidence, then returns to the affected incomplete checkpoint. |
| The fix replaces valid specification or plan review milestones | Keep existing SPECIFY and ordinary REVIEW_HOLD/REVIEW paths for specification and plan work. Only early-stage correction uses contextual review. |
| Hold/compaction loses an outstanding correction/review obligation | Retain the interruption return phase and review context; invalidate evidence, not the obligation; reconstruction returns to that phase. |
| A later repeat is exempted by old incident history | Checked solution consumes the old repeat input; a later newly supplied repeat relatches takeover using the retained work checkpoint. Historical repeat_recorded never suppresses it. |
| A stale review result survives a new solution/change | Clear review_pass at each checked solution/new incident and through existing evidence invalidation. Never derive it from the trigger/history or reuse it as full-plan acceptance after contextual review. |
| Guards prevent reporting/cancellation | Handle report/cancel before ordinary release guards, preserve sticky cancellation and its explicit restart decision. |

## Source mapping and established defects

Canonical contract: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md`, reopened this task for **Required operating contract**, **Monitoring coverage**, takeover/correction and recovery. **Interventions and correction** requires checked in-scope correction and independent re-review; **Client authority** and **Change and recovery** forbid stale permission/proof reuse; **Work from the current spec and plan** preserves unfinished obligations; **Enforce refusals without destroying valid completion** retains legitimate progress and reporting. ˢʳᶜ

| Defect | Actual source seam | Prescribed correction |
|---|---|---|
| Model F1 / walkthrough F1 | JSON `authority_applicable` guarded only at RECONSTRUCT/reconciled; absent later phase requirements/dependencies | Persist a recovery-applicability obligation, honor withdrawal at later gates and invalidate dependent evidence. |
| Walkthrough F2 | HTML `setFictionalFact` writes all keys; every fact gets an editable checkbox | Declare and enforce input versus derived state; do not let the setter clear latched obligations. |
| Model F2 | `takeover_sources.REPRO_AUTH/REPRODUCE=false`; TAKEOVER corrected false destination REVIEW_HOLD has full plan requirements | Refine only these incomplete-work cases with explicit correction-review context and return to the early checkpoint. |
| Model F3 | HOLD/RECONSTRUCT not recognized by the incident latch; resumption defaults to SPECIFY | Retain interrupted checkpoint and return phase; latch during temporary phases rather than rediscovering origin from the new phase. |

Sources: `/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work/recheck-model-r2.md` and its reachable non-preseeded traces; `work/recheck-walkthrough-r2.md`, especially the actual-setter bypass; reopened JSON, Python reducer and HTML reducer. ˢʳᶜ

## Proposed minimal representation and compatibility

The following is the proposed implementation prescription (mine), pending root review. It refines the fictional state machine; no representation choice becomes a client acceptance criterion. ⁱⁿᶠ Fix: implement only after root checks this revision and the independent RED evidence is retained.

Preserve `initial()` and `transition(input,event)` and Python `step(model,state,facts,event)` with its `(state,facts,message)` return. Preserve ordinary event names and meanings. Add no reviewed event or CORRECTION_REVIEW state. Carry explicit derived control metadata in returned state, not global memory. To preserve the Python signature, use one reserved metadata entry in facts, `_workflow`, containing:

| Field | Initial value and meaning |
|---|---|
| `checkpoint` | `SPECIFY`: affected ordinary workflow checkpoint, distinct from a temporary display/control phase. |
| `return_phase` | `SPECIFY`: phase to restore after interruption; may be CORRECT, TAKEOVER, REVIEW_HOLD or REVIEW. |
| `review_context` | `ordinary`; only other value is `checkpoint_correction`. |
| `applicability_required` | `false`; becomes true when recovery/change retains grants and demands current applicability. |

Use the same explicit metadata in HTML/Python fixtures and returned copies. `_workflow` is **not** a factual input, not in the checkbox list, and not editable through the fact setter. Every state copy must copy this nested object. Evidence clearing must iterate declared evidence facts, not blindly treat this metadata as a fact. No public signature change is required. ⁱⁿᶠ Fix: retain interface smoke controls and inspect copies for shared nested mutation during independent verification.

The ordinary checkpoint domain is the existing ordinary source set: SPECIFY, SPEC_REVIEW_HOLD, SPEC_REVIEW, CLIENT_SPEC, REPRO_AUTH, REPRODUCE, DRAFT_PLAN, REVIEW_HOLD, REVIEW, CLIENT_PLAN, IMPLEMENTATION_HOLD. CORRECT/TAKEOVER/HOLD/RECONSTRUCT/CANCELLED are temporary. During `checkpoint_correction`, the reused REVIEW_HOLD/REVIEW screens are temporary too: their affected checkpoint stays REPRO_AUTH, REPRODUCE or DRAFT_PLAN. Source for existing phases: JSON edges/takeover_sources. Proposed separation: ⁱⁿᶠ Fix: test source phase transitions with meaningful prerequisites, not a phase-count proxy.

Ordinary successful transitions update checkpoint and return_phase to their ordinary destination. REVIEW/correct retains checkpoint REVIEW and enters/records return_phase CORRECT. SPEC_REVIEW/correct keeps its existing SPECIFY validation loop. HOLD/RECONSTRUCT/CANCELLED never overwrite checkpoint with themselves. On interruption, record the current non-interruption phase in return_phase once; nested hold/change/compact must preserve it. On checked solution, update return_phase to its existing or contextual destination below. ⁱⁿᶠ Fix: exercise nested interruptions before/after solution and during independent review.

For compatibility with direct ordinary-state fixtures, the reducer may initialize missing metadata from the explicitly supplied ordinary phase. For an ambiguous temporary state without origin, do not invent a SPECIFY/plan origin: report missing recovery context and hold dependent resumption. Every direct temporary-state fixture, including TAKEOVER, must provide explicit checkpoint/return/context metadata. Neither old takeover_specification=false nor true supplies an exact checkpoint; false includes unfinished reproduction and drafting, so it cannot establish a completed-plan origin. Legacy fixtures may receive explicit metadata plumbing supported by their declared scenario, without changing their expected outcome. If their scenario does not establish the origin, hold/report missing context rather than choose a lane. Do not silently rewrite frozen oracles or weaken outcomes to fit this adaptation. ⁱⁿᶠ Fix: root/implementer must expose any genuinely incompatible fixture rather than treating a missing origin as permission to guess.

## Proposed input boundary and incident latch

Keep checked_correction/repeat_error as fictional incident observations. Mark takeover_pending, repeat_recorded and takeover_specification `editable:false`; the last remains read-only display/history only and loses continuation authority. Client-decision and ordinary evidence fixtures remain explicit inputs. No field authenticates chronology or a genuine actor/artifact. ⁱⁿᶠ Fix: retain the existing limitation labels and future-design hold.

In HTML `setFictionalFact` and the corresponding Python fixture-update seam:

1. Reject unknown keys, `_workflow`, and any `editable:false` key without changing state. Build read-only UI controls for derived fields; hiding controls alone is insufficient.
2. Apply allowed input changes and declared dependent invalidation.
3. Recognize checked_correction && repeat_error immediately, including while HOLD/RECONSTRUCT/CORRECT or contextual review is displayed. Latch takeover_pending and repeat_recorded; retain the affected checkpoint; clear current review_pass so an earlier review cannot resolve the new incident. Never replace the checkpoint with a temporary screen phase.
4. Unsetting trigger inputs cannot clear the latched stop/history/context. Only the existing checked takeover solution transition resolves takeover_pending; a whole-demonstration reset starts an explicitly new scenario.
5. Reducer entry also recognizes the conjunction for callers that supply raw fixtures. It preserves known metadata rather than reconstructing origin from a temporary phase.

This is the proposed repair for the alternate setter and delayed-detection paths. ⁱⁿᶠ Fix: independently exercise the actual setter and reducer, both before and after latching.

The checked-solution event retains its existing fictional meaning. It consumes repeat_error=false, retains repeat_recorded=true and clears review proofs, so a later newly supplied repeat can create another mandatory takeover. Do not use repeat_recorded to exempt a new incident; do not keep re-triggering the consumed incident. If a new repeat occurs while early correction review is pending, retain that incomplete checkpoint and require takeover again. ⁱⁿᶠ Fix: test the second incident during review and after legitimate resumed work.

## Proposed minimal continuation refinement

Preserve these existing source-valid positive milestones:

| Affected work at takeover | Checked-solution destination and review |
|---|---|
| Specification checkpoints | Existing corrected → SPECIFY; normal package/model validation → SPEC_REVIEW_HOLD → SPEC_REVIEW remains required. Preserve the relevant existing invalidation. |
| Plan-review/client checkpoints: REVIEW_HOLD, REVIEW, CLIENT_PLAN, IMPLEMENTATION_HOLD | Existing corrected → ordinary REVIEW_HOLD; existing phase requirements/review route → REVIEW → CLIENT_PLAN remain required. Preserve cleared review proofs and all remaining ordinary prerequisites. |
| **Incomplete-work checkpoints: REPRO_AUTH, REPRODUCE, DRAFT_PLAN** | corrected → REVIEW_HOLD with review_context checkpoint_correction; retain the exact incomplete checkpoint. Use contextual review below, then return there without advancing its ordinary gate. A DRAFT_PLAN solution/re-review needs no invented authorship/expected-outcome/full-plan-review proof. |

DRAFT_PLAN is incomplete work: REPRODUCE enters it with real_chain/fresh_failure, while separate_authors/expected_checked are required only by its later outgoing edge. Canonical Sound criterion 4 requires that work before completed-plan review, not before a correction to unfinished drafting can be independently reviewed. Source: actual JSON REPRODUCE/advance and DRAFT_PLAN/advance; SPEC **Sound criterion 4** and **Interventions and correction**. ˢʳᶜ

The table refines the established binary misclassification; it does not replace valid specification/plan lanes. `takeover_specification` may still describe historical category but must not choose the return path over retained explicit context. Proposed control: ⁱⁿᶠ Fix: preserve root's SPECIFY and REVIEW positive controls exactly while checking all three incomplete checkpoints separately.

For `checkpoint_correction` only:

- REVIEW_HOLD/advance requires the required review_route and the scoped current-applicability guard below. It must **not** import ordinary plan phase_requires such as fresh_failure/separate_authors/expected_checked.
- REVIEW/advance requires review_route, current review_pass and the scoped applicability guard. Here review_pass explicitly concerns the current checked incomplete-work solution, not a complete plan. This is the same existing fact's “required independent review passes on current artifact” meaning applied to the affected artifact.
- Success returns phase and return_phase to the retained REPRO_AUTH, REPRODUCE or DRAFT_PLAN, clears checkpoint_correction context, and clears/consumes review_pass so this request review cannot later pass complete-plan review. Do not take that checkpoint's outgoing gate in the same event.
- Returning to REPRO_AUTH still requires repro_authority for its ordinary next gate. Returning to REPRODUCE still requires real_chain/fresh_failure before DRAFT_PLAN. Returning to DRAFT_PLAN still requires separate_authors/expected_checked before ordinary full-plan review; neither is demanded merely to review the correction to unfinished drafting. Later plan review/client gates stay intact. No downstream proof is manufactured by contextual review.
- While checkpoint-correction review context exists, any ordinary-work event outside that contextual review sequence is held. Global report/cancel/interruption remain available, and a newly latched repeat takes precedence. If review finds a defect, existing correct enters CORRECT while retaining incomplete-work context/checkpoint; corrected returns to contextual REVIEW_HOLD and clears review proof again. This also makes corrective progress possible without asserting that a new repeat occurred.

These are proposed representations of the same independent re-review and ordered-prerequisite contract, not a new review standard. ⁱⁿᶠ Fix: test checked incomplete-work correction/re-review with only facts available at that stage, followed by its remaining original gates; do not preload future plan proof.

## Proposed recovery applicability scope

The initial direct-grant path leaves applicability_required=false. It does not gain a new requirement to supply authority_applicable merely because fresh Sound/specification grant inputs are set. This is an explicit fictional representation assumption: a newly supplied direct grant means approval of the current relevant item, as its input label asserts; retained decision records after recovery do not establish that applicability. It is grounded in SPEC **Client authority** / **Change and recovery**, current grant labels and the existing reconstruction applicability guard, not derived from a test as a standard. Genuine freshness/version binding remains unproved. ⁱⁿᶠ Fix: root must confirm this source interpretation before implementation; preserve both direct-current and recovered-record controls without treating either as new policy.

Set applicability_required=true on every actual entry to RECONSTRUCT, including changed, compact, client revise, HOLD/resume and CANCELLED/restart; retain the existing invalidation-specific behavior. Keep it true for retained-grant cancellation as prescribed. Also enforce it at RECONSTRUCT/reconciled itself, so an explicitly restored reconstruction state cannot consume authority_applicable and then lose the ongoing obligation merely because a preceding entry handler was not observed. Retain the flag through all later resumption. RECONSTRUCT/reconciled already requires state_reconciled and authority_applicable; retain that guard. Once this recovery obligation exists, require authority_applicable at **all subsequent ordinary advance/present_spec and contextual correction/review release** gates. It must not stop report/cancel, documentary inspection, recognition of an incident or entering the stopped takeover role. The obligation is not editable and checking applicability true once does not discharge it permanently. ⁱⁿᶠ Fix: test changed/compact/revise, plain HOLD/resume and cancelled restart, plus successful reconciliation and a later true→false withdrawal at multiple later gates, while retaining the initial direct-grant positive path.

When applicability_required=true and the setter withdraws authority_applicable, invalidate authority-dependent current proof using the existing dependency pattern: real_chain, fresh_failure, expected_checked, spec_review_pass and review_pass. Retain the recorded client decisions, author-separation observation and derived history/context. Setting applicability true again does not restore discarded proof. When the recovery obligation is false, do not invent a dependency that invalidates an otherwise valid fresh-direct path merely because the unused recovery field is false. Sources for the existing analogous dependencies: JSON sound_client/spec_client/repro_authority; SPEC Change and recovery. Proposed scope: ⁱⁿᶠ Fix: make the conditional dependency explicit in declarations/reducers and independently check the actual setter.

No claim is made that the tool can authenticate “fresh” versus “retained” real grants. The distinction here is the explicit modeled recovery event, not a hidden clock, actor or version heuristic. Genuinely changed client intent/authority still requires canonical clarification, never fabricated applicability. Source: existing fictional boundary; canonical Client authority. ˢʳᶜ

## Proposed interruption and action ordering

1. Recognize incident input without losing metadata. Honor sticky CANCELLED: report remains available; only its separately guarded restart can reconstruct. Incident observation may be retained while cancelled but cannot restart work.
2. Handle report/cancel/hold/changed/compact as control actions before ordinary release guards. Cancel preserves checkpoint/incident/correction context, clears evidence and resets restart_client as before. Hold preserves proof as before; changed/compact/revise/cancel retain the existing conservative evidence clearing.
3. `takeover` is available when a confirmed latch is pending from any non-cancelled screen, including HOLD/RECONSTRUCT; it retains affected checkpoint/context and records return_phase TAKEOVER. Missing current authority still blocks supplying a claimed in-scope solution when the recovery-applicability obligation requires it; entering the stopped role is not new execution authority.
4. Ordinary correction/advance cannot bypass a pending latch. A checked solution retains the original corrected-event meaning and valid destinations, clears the old incident input/latch and current review proof, and establishes the proper existing/contextual re-review path.
5. Every reconstruction entry and RECONSTRUCT/reconciled activates/preserves applicability_required before restoration. The reconciled event restores retained return_phase/context after its existing state/applicability checks. If a new pending takeover was recognized, route to TAKEOVER instead. It does not default to SPECIFY, take an ordinary gate, lose incomplete-work review context or turn a pending CORRECT into an accepted REVIEW.
6. An ordinary/contextual advance performs its appropriate original or contextual guards, including the recovery-applicability obligation if present; then updates metadata only for a successful genuine ordinary progression.

These are proposed control rules, not established working behavior. ⁱⁿᶠ Fix: independent recovery tests must cover pending TAKEOVER, CORRECT, contextual REVIEW_HOLD/REVIEW and ordinary work, with report/cancel still reachable.

Keeping the return phase/context prevents a checked solution from being stranded after hold/compaction: it can re-establish invalidated current review proof at its review stage and continue to the affected early checkpoint or existing spec/plan milestone. Missing required current proof stays a genuine hold. No new downstream fact is needed to review an earlier request. Proposed rationale: ⁱⁿᶠ Fix: require executed independent positive-work paths before claiming this avoids deadlock.

## Exact implementation seams after root review and independent RED

| Source seam | Bounded change |
|---|---|
| JSON facts/control declarations | Editability metadata; explicit derived workflow metadata definition; remove boolean-origin destination authority; no new actor/version/chronology mechanism. |
| JSON phase/dependency/context declarations | Explicit recovery-applicability scope and conditional invalidation; incomplete-work correction-review requirements and saved-checkpoint destination. Existing ordinary guards/milestones remain. |
| Python step/global_step/advance_step/takeover helpers | Preserve signature/return; carry returned metadata explicitly; recognize incident in all relevant screens; use actual affected checkpoint and contextual review, not temporary phase. Clear evidence by declared keys. |
| HTML initial/transition/recordTakeover/completeTakeover/applyGlobalEvent/missingRequirements | Same state/control behavior, returned copies and retained public signatures/actions; no new reviewed event. |
| HTML setFictionalFact and fact-control loop | Enforce input/derived boundary in the function; read-only derived UI; latch recognition on updates; conditional applicability invalidation. |
| Existing checkers/fixtures | Update only interface metadata plumbing where indispensable, preserving source-valid ordinary expectations. Never relax frozen independent oracles. Disclose any incompatibility before implementing a behavioral reinterpretation. |
| Flow Markdown/Mermaid | Show affected checkpoint versus display/control phase, scoped recovery applicability, early correction review returning to its checkpoint, and retained ordinary spec/plan milestones. Retain all real-execution/formal/Sound limits. |

Original model-correction-candidate remains frozen; implementation uses root's designated working copy only. Root reviews this proposal before release after RED. The design author does not final-recheck its own design and has not contacted the independent test author or exposed the design to them. Source: current assignment and actual tool record. ˢʳᶜ

Genuine actor/artifact/version/incident chronology proof, actual review-route operation/formal clearance, browser/host enforcement, real recorder/validator reproduction, full Sound and production execution remain unselected/unproved/held as recorded in SPEC. No target changes or tests have established this proposed correction. ˢʳᶜ

## Root source-review corrections retained as audit history

The earlier proposal included these superseded instructions; they are preserved here solely as the correction record, never operative fallback. Source: prior saved proposal and root source-review findings in this assignment. ˢʳᶜ

| Superseded proposal text | Source defect and operative replacement |
|---|---|
| “Plan checkpoints, including REVIEW and DRAFT_PLAN” used ordinary full-plan review after takeover | DRAFT_PLAN precedes separate_authors/expected_checked and remains incomplete. The checked table now uses contextual review and returns to DRAFT_PLAN; ordinary REVIEW→REVIEW_HOLD takeover milestone remains. |
| “On changed, compact, client revise, or cancel, set applicability_required=true” | The list omitted plain HOLD/resume and restart reconstruction. Every actual reconstruction entry/consuming exit now activates/preserves the obligation. Fresh direct approvals remain unaffected. |
| “a valid legacy plan fixture using the explicit old false/specification-origin value may be normalized as the declared ordinary plan lane” | False only means nonspecification and includes reproduction/drafting. No boolean fallback remains; temporary fixtures require explicit affected context, with missing context held/reported. |

This revision corrects proposal text only. It changes no target bytes, client standard or test oracle and does not constitute a new review round or executed implementation. Source: assignment and unchanged baseline hash check. ˢʳᶜ

Next: root checks this revised prescription and releases only a checked in-scope version after independent RED; implementation and final fresh-context recheck remain separate. Source: current assignment. ˢʳᶜ

Questions for you: No questions; root review pending. ˢʳᶜ
