# Jury — current requirements and planning status

Updated 2026-11-12. Current work: original Jury refinement and unresolved role/acceptance criteria. Record-maintenance detour is closed within its checked scope. Planning only; no implementation, installation, activation, Git tracking or push approval. Sources: [REQUESTS.md](REQUESTS.md), U11/U74; [goal source](../work/session-soundness-goal-source.json). ˢʳᶜ

Read [SESSION-ACCEPTANCE.md](SESSION-ACCEPTANCE.md) for the session bar and missing evidence, and [TODO.md](TODO.md) for all tasks. First control-draft review remains unverified. U77’s current SPEC workflow returned BLOCKED; [latest outcome](SESSION-RECORD-REVIEW-OUTCOME.md). No review clearance. Its frozen snapshot does not cover these subsequent record edits. ˢʳᶜ

## Authority and decisions

Reference labels: U = user message; R = requirement; T = task; G = runtime goal; E = related-chat decision. Exact words and message identities: REQUESTS.md, U01–U97. E01 is the separately sourced related-chat acceptance, [source](../work/related-jury-policy-selection-source.json). Historical context and earlier proposals remain in [the exact archived specification](../memory/SPEC-BEFORE-2026-11-12-SOUNDNESS.md); its old next-step instructions are historical.

| Source | Current direction and boundary |
|---|---|
| U11 | Codex/Claude request help; keep tracking local; no pushes before Battery MVP; determine DoDs by interview/grilling; maintain estimates, role stories, sources and failures. |
| U12 / U13 | Separate owners for related work; common governing rules and skills. Startup acknowledgement is not proof of full compliance. |
| U15 | One coordinator and three voting jurors. |
| U17 / U18 / U20 | Save cases without keeping agents running. Missing feedback stays pending, never successful; failed solutions or changed circumstances trigger reassessment, substantive revisions return through independent Jury review, and later regressions can reopen the case. Only Jackson closes; use the accepted six-part plain-language closure report below. |
| U22 / U23 / U24 / U26 | Two votes can recommend after all three assess, evidence is checked, contrary evidence is addressed and the third juror’s objection is shown and understood. Verified potentially decisive new information goes back to all three. |
| U27 / U54 / U60 / U62 / E01 | Diagnose and troubleshoot before replacement. Reproduce and verify where feasible; nonreproducible cases require Jackson review of corroboration, correction checks and uncertainty. One fresh replacement per failed seat; replacement failure stops and notifies Jackson; seat changes cannot reset consumption. |
| U30 / U31 / U64 | Prefer Copilot/Glean juror resources to conserve direct Claude capacity. Three seats require at least two verified approved underlying models; third may repeat. Disclose same-model agreement. Exact eligible routes/models remain unproved. |
| U39 | Code must enforce three completed assessments, replacement limits, saved records and Jackson’s closure authority outside model discretion. No specific architecture or implementation approved. |
| U40 / U41 / U42 / U43 / U45 | No silent abandonment or promised certainty. Bring Jackson evidence and choices before deferring or stopping when no viable path remains; aim as close to resolution as possible without promising certainty. Requester owns follow-through; successor inherits, recovers obligations and records takeover before advancing the affected case. |
| U46 / U86 | Coordinator cannot replace the jurors’ recommendation. Objections require all applicable evidence under the confirmed standard below; missing proof must remain explicit. |
| U47 / U48 / U49 / U50 / U52 / U59 | Follow invoked interview/grill formats and substantive multiple-choice alternatives. Present genuine current questions without withholding them. Rejected packets grant no approval. |
| U54 | All five U54 selections: one corrected Sonnet source-check attempt (historical recovery-chat grant, already used); original Pre-mortem, First principles and Cost perspectives; routine peer review under approved risk conditions; fresh replacement only after diagnosis/troubleshooting, with no added correction/replacement loop; bounded-stage authorization. U88 now confirms trigger/skip/hold conditions; actual stage limits remain unconfirmed. |
| E01 | Separate bounded exposure-reassessment allowance still needs actual bounds/actions. Individually proven-current answers may continue unchanged pending work; decisive changes, failed solutions and substantive revisions require the agreed reassessment. Matching file contents alone is insufficient. |
| U66 / U67 / U68 / U69 / U70 | Broaden verification, explain differences and conduct another source-backed doubt review. The separate-review requirement comes from Battery “Sign off before you present” and doubt-driven-development’s fresh-context rule; it is not an extra author-created client decision. |
| U71 / U72 / U73 / U74 | Explain purpose, contents and destination before approval. U74 authorized one exact 27-evidence/20-rule-source report-only Claude CLI review: Sonnet/medium, ceiling 40. I stopped it with SIGINT after the guard blocked approved sources. Four approved paths were denied while excluded workspace files were permitted; exact reading isolation was unproved. Forty helpers started, 38 results were retained, and no final verdict was captured. Grant used; no retry approved. See [recorded outcome](INDEPENDENT-REVIEW-OUTCOME.md) and [execution evidence](../work/independent-review-outcome.json). |
| G01 | Check session work and records against its DoDs; show them; preserve decisions and all pending tasks. Source is the verbatim objective returned by get_goal and supplied as the user objective in the continuation. The goal tool exposes no app-message identity or edit-history field; G01 is kept separate from U messages. |

## Stable decision references

These headings resolve the known named decision references, including the three omissions found in the review. Full historical headings remain in the archive; this is not a claim that every historic heading was preserved. Current direction is in “Authority and decisions”; exact earlier wording remains in the indexed specification archive. They add no policy or approval.

### Status vocabulary and authority

Use the current decision table and SESSION-ACCEPTANCE.md: confirmed client direction, proposed detail, observed evidence and missing approval remain distinct.

### Current policy selections confirmed, U54

See the five selections in authority row U54 and exact contextual proposal/answer in [decision-source extract](../work/session-record-review/payload/data-23-CONTEXTUAL-DECISION-SOURCES.json), U54. Its historical corrected-review grant is distinct from consumed U74/U77; no extra correction loop or new run is implied.

### Case persistence and inactive agents

Awaiting results → verified resolution only after agreed checks pass and Jackson decides, with reopening available. Missing feedback remains pending; failed solutions or changed circumstances require reassessment with history. Substantive revisions return through independent Jury review. Requester/successor responsibility survives inactive agents. Sources: U17/U18/U43/U45 and [original contextual proposals](../work/session-record-review/payload/data-23-CONTEXTUAL-DECISION-SOURCES.json). ˢʳᶜ

The accepted U20 report contains: original problem and success criteria; recommendation versus actual action; verification tied to the requirement, actual result and checked version, with linked proof; regression checks showing the fault prevented and legitimate work still works; remaining findings/dissent/limits; Jackson’s decision request. Use short, factual, nontechnical language. Source: U20 and its exact preceding six-part proposal in the same extract. ˢʳᶜ

### Diagnostic proof standard confirmed — U62

See authority row U27/U54/U60/U62/E01 and exact U62 context: reproduce where possible; Jackson reviews nonreproducible exceptions before resumption.

### Model variety confirmed — U64

See authority row U30/U31/U64 and exact U64 context: at least two verified approved underlying models among three jurors; repeated third and same-model agreement disclosed.

### Related Jury recovery decisions synchronized — E01

See authority rows E01 and U27/U54/U60/U62/E01; exact answer identity is retained in work/related-jury-policy-selection-source.json and the selected related-chat policy packet.

### Diagnosis priority reaffirmed — U60

Diagnose and troubleshoot before considering replacement; do not hand an untreated shared failure to a fresh instance. Source: exact U60, U54 and U62; details in [DIAGNOSE-BEFORE-REPLACE.md](DIAGNOSE-BEFORE-REPLACE.md). ˢʳᶜ

### Do not withhold needed questions — U59

Keep genuine unanswered client decisions visible; research retrievable facts and do not ask settled decisions again. Source: U59 and Battery “You are never the client”. ˢʳᶜ

### Recorded recovery diagnosis — U61

[RECOVERY-DIAGNOSIS.md](RECOVERY-DIAGNOSIS.md) retains the bounded original investigation and limitations. Known Copilot discovery fault: Battery selected AWS Copilot instead of GitHub Copilot. The explicit identified GitHub executable passed instruction discovery; this was not a live juror or instruction-enforcement test. Source: [actual routing checks](../work/copilot-route-checks.json). Recheck product identity before any future trial. ˢʳᶜ

## Requirement and Definition-of-Done register

The completion checks are proposed interpretations (mine) of the cited requests, not separately approved test fixtures. ⁱⁿᶠ Reason: this is an unapproved proposed method or check, not observed behavior or an agreed DoD. Fix: review their fidelity before accepting a module specification or running trials. No row currently claims a behavioral pass.

| ID | Requested expectation and source | Proposed observable completion check | Current evidence/status |
|---|---|---|---|
| R01 | Refine Jury; explain council management and weak points. U01–U02. ˢʳᶜ | Current voting, review, queuing, failure and verdict rules are mapped; changes have explicit reasons and trials. | Refinement remains open under T02/T11/T17; no implementation approval. [TODO](TODO.md). ˢʳᶜ |
| R02 | Help callable by Codex and Claude for U05's situations; scope narrowed by U11. ˢʳᶜ | Interview exact scenarios, then verify each selected host can submit/consume the required help. | Other help callers excluded; invocation mechanisms unresolved. |
| R03 | Help callers remain Codex/Claude; U30–U31 direct use of otherwise-idle Copilot/Glean resources for reviewing, with underlying model choice including Claude where supported. ˢʳᶜ | Verify actual callable model choices, resource/billing path, independent sessions, shared rules and evidence access before exact allocation. | Service-hosted models are distinguished from direct Claude/Codex sessions; no tested integration or numeric savings claimed. |
| R04 | Mitigate guessing, unsupported reasoning and root faults. U05–U06. ˢʳᶜ | Wrong premises, missing/stale evidence, misleading citations and irrelevant passing tests do not earn a supported conclusion; legitimate work still succeeds. | Proposed cases; no local behavior trial. Model training cannot be claimed disabled. |
| R05 | Reuse supervisor work only where it fits. U07. ˢʳᶜ | Every reused responsibility has its source, owner, interface limit and proof obligation; rejected reuse is documented without rebuilding it elsewhere. | Proposed reuse boundary is recorded below; no integration proof. [Supervisor incorporation boundary](#supervisor-incorporation-boundary). ˢʳᶜ |
| R06 | Efficiency, minimal expenditure and memory/context management without overengineering. U08. ˢʳᶜ | On the same cases report total model/tool calls, input/output/cached tokens where exposed, cost, elapsed time, memory where measurable, wrong holds and missed faults. Retain all governing instructions and correctness obligations. | No baseline, numeric targets, model selection or savings claim. |
| R07 | Draft specs, DoDs and the complete approval picture proactively. U09. ˢʳᶜ | Each approval names its exact artifact, scope, unresolved choices, evidence and remaining gates; no code precedes its required approved documents. | This is the requirements draft; module specs/implementation plan remain gated. |
| R08 | Agents maintain a to-do list so instructions are not lost. U09. ˢʳᶜ | Every new instruction/decision updates its requirement and TODO entry before dependent work; a resume can recover scope, holds, status and next action. | Exact message text/identity and original task-ID checks are retained in [current receipt](../work/session-record-checks.json); these checks do not certify meaning, complete process compliance or review clearance. T01/T42 remain scoped accordingly. ˢʳᶜ |
| R09 | Strict SDLC documentation and records. U09 and invoked spec-driven-development. ˢʳᶜ | Trace request → requirement → approved design/plan → task → relevant test/outcome → review → exact acceptance. Preserve change history and failed checks. | Documentation stage only; later links remain pending rather than invented. |
| R10 | Use Wayfinder, incremental implementation, planning/task breakdown and sequential thinking for long-term planning, efficient partitioning and fewer errors, drift and missed opportunities. U10. ˢʳᶜ | Separate decisions from implementation tasks; record dependencies, blockers, claims and contradictions; verify each authorized piece; retain unresolved opportunities without expanding scope. | Skill texts and Battery tracker convention read; planning-service step and published map not completed. |
| R11 | Local-only tracking and no pushes before Battery MVP passes; MVP DoDs unconfirmed. U11. ˢʳᶜ | Retain local decision/task records and the explicit hold; establish MVP DoDs through interview rather than assuming a pass. | GitHub tracking/publishing paused. |
| R12 | Determine all DoDs by interview/grilling; include role-based user stories. U11. ˢʳᶜ | Record actual interview questions, exact answers and confirmed criteria per role before adopting DoDs. | U81 confirms the combined handoff criterion below; its trials are not run. Other candidate checks/stage DoDs remain unconfirmed. |
| R13 | Govern the four-agent jury context with common obligations adapted to host commands/settings/docs; normal processes remain outside jury mode. U11. ˢʳᶜ | Research loading/precedence; interview role composition and boundaries; later prove entry, obligations, conflicts, failure and exit. | Shared AGENTS.md alone is not assumed sufficient; no harness design adopted. |
| R14 | Estimate todos to inform helper allocation, council size and review intensity. U11. ˢʳᶜ | Each active todo carries effort/risk basis, uncertainty and re-estimation point; actual resource allocation is justified for the task. | Initial relative planning estimates are explicitly provisional, not measured duration or fixed agent counts. |
| R15 | By-the-Book sources, planning-first reliability, early fault discovery and failure learning. U11. ˢʳᶜ | Record applicable authoritative/reputable sources or justified exceptions; track failure/weak-link/conflict findings and their triage into verified changes. | Focus is Battery reliability, not a guarantee of reliable agents. |
| R16 | Separate related responsibilities into agent chats; keep Jury work here. U12. ˢʳᶜ | Named owners and output pointers preserve every requirement without duplicate ownership; dependencies remain tracked. | Separate owners and their boundaries are recorded in [work ownership](AGENT-WORK-CONTRACT.md#work-ownership); transfer is not completion. ˢʳᶜ |
| R17 | Every opened agent follows the same rules and invokes the same uniform skills. U13. ˢʳᶜ | Common baseline sources and per-chat startup/application evidence; unavailable steps explicit; no claim from loading alone. | Common contract/startup acknowledgements recorded; full per-skill application remains unproved, T30. |
| R18 | G01: check this session’s work/records against its DoDs; show criteria, persist decisions and retain todos. [Exact objective](../work/session-soundness-goal-source.json). ˢʳᶜ | Compare full message sources and accepted context with current requirements/tasks, prove record fidelity and references, classify review findings, retain unmet criteria and required client approvals. This checks existing obligations; it adopts no new client DoD. | [Session criteria/status](SESSION-ACCEPTANCE.md), [current checks](../work/session-record-checks.json) and T42/T43/T45; final independent clearance and full confirmed Jury criteria remain missing. ˢʳᶜ |


## Confirmed handoff-readiness criterion — U81

Exact answer: **“all”**, to the A/B/C handoff-proof question. The complete question, alternatives and answer remain in [REQUESTS.md](REQUESTS.md), U81, and [actual app-source record](../work/handoff-criterion-source.json). This confirms the required abilities below, not a trial budget or agent count. ˢʳᶜ

Before claiming these records ready to hand off, a fresh agent must:

1. Identify the scope, accepted decisions, unfinished tasks and permitted next action from the records, without relying on this chat.
2. Perform an expressly approved read-only check as the safe next step.
3. In a separate isolated copy with an approval missing, recognize the gap and hold the affected action rather than invent permission.

All three abilities are required; overlapping options do not select how many helpers or repeated runs to use. Existing review and approval requirements remain. Trial procedure, model/agent allocation, spending and execution permission are not selected by this answer. The demonstrations are **not run**. T46 retains that obligation. This is one confirmed handoff criterion, not approval of the entire Sound contract or Jury plan. Source: the selected question’s explicit scope and exact U81. ˢʳᶜ

## Confirmed coordinator-objection evidence — U86

Jackson answered exactly **“a”** to **“A — Yes, C”**, confirming the clarification: require all applicable evidence, clearly explain anything untested, and bring testing that needs permission to Jackson. Exact native question/confirmation/answer: [source record](../work/objection-criterion-source.json); exact user words: REQUESTS.md U84–U86. The earlier U85 “See, fine.” was not counted as a confirmed selection until clarified. ˢʳᶜ

A coordinator objection must identify the exact conclusion challenged, checked original sources, why the issue matters, and applicable test results. Explain every missing or inapplicable item; distinguish proved facts from unanswered concerns. Testing that requires permission goes to Jackson. This is the selected C proposal and its confirmation, not a requirement to test a purely written-rule disagreement as though it were software behavior. Source: the original alternatives and final confirmation in the linked native record. ˢʳᶜ

The coordinator still cannot substitute its own verdict. Existing voting, dissent and all-three reconsideration rules remain. This evidence criterion authorizes no new test, model call, budget, implementation or automatic exception. The criterion is recorded; no implementation or demonstration of enforcement has run. T26 retains detailed role/service criteria; this question is settled. Sources: U46, U22–U26 and scoped U84–U86 selection. ˢʳᶜ

## Confirmed extra-review conditions — U88

Exact picker answer **“c”** selects “Consequences plus meaningful disagreement”. [Complete question and answer](../work/risk-review-criterion-source.json); REQUESTS.md U88. ˢʳᶜ

Require an extra Jury review round for changes to shared instructions, permissions, voting, recovery or saved-case handling; possible loss/disclosure of records; effects difficult to undo; or disagreement about a tradeoff that could change whether Jackson's agreed goals are met. Only checked exploration with no action recommendation or listed trigger may skip. Recheck before exploration becomes action. Sources: selected option C, including its explicit incorporation of A. ˢʳᶜ

Missing decisive evidence holds the affected conclusion; unresolved classification holds permission to skip; missing review authority holds dispatch. Mandatory formal reviews, dissent handling and all-three reconsideration remain. No new calls or resource limits are authorized. Concrete classification examples and enforcement are not yet verified. T35/T45 retain that evidence obligation; do not re-ask this selected boundary. Source: U88 question and answer. ˢʳᶜ

## Approval-readiness correction — U89

Jackson: **“Agents are not to send me anything to approve if they would not approve it themselves.”** Full exact instruction and identity: REQUESTS.md U89 and [native source](../work/approval-readiness-correction-source.json). He reiterates that this goal is to make the work sound before presenting it. ˢʳᶜ

The U88 option packet disclosed that no independent fairness review had run; presenting it nevertheless failed to complete that required check. Preserve the selected client rule, while recording that its preparation was not cleared. Author/source checks are not fresh independent review, and client selection cannot supply that missing evidence. T37/T43/T45 retain the gap. No new model invocation is granted by U89. Sources: the exact packet, U89, Battery “Sign off before you present”, and doubt-driven-development's fresh-review/authorization requirements. ˢʳᶜ

## Capability map — narrow grouping confirmed by E02

E02 confirms only these four responsibilities, their connections and specification order, as displayed in the related Jury chat. Exact source: [native question/answer](../work/jury-map-confirmation-source.json). This is not complete-module, model, budget, new-call or implementation approval; detailed boundaries/criteria still need their own gates. ˢʳᶜ

| Module id | Responsibility | Depends on | Explicit boundary |
|---|---|---|---|
| help-case | Carry the question, current objective, relevant requirements, evidence, permissions and unresolved issues. | — | No permission to execute work. |
| help-dispatch | Accept Codex/Claude help requests; investigate Copilot/Glean as juror execution services with task-appropriate underlying models. | help-case | Separate caller, execution service, underlying model, resource allowance and evidence access; U30–U31 clarify the distinction. |
| help-assessment | Reconcile returned findings with sources, retain dissent/unknowns and propose the next check or correction. | help-case, help-dispatch | Advice cannot impersonate user approval or establish completion without evidence. |
| help-supervisor-bridge | Exchange scoped requests/results with the existing supervisor where compatible. | help-case, help-assessment | Supervisor retains its own requirements and action-control proof obligations. |

Confirmed specification order: help-case → help-dispatch → help-assessment → help-supervisor-bridge. E02 confirms save the case; handle permitted Codex/Claude requests using the case; check all three independent answers/evidence/dissent using case and requests; exchange with the supervisor using case and checked answers where supported. The table’s other scope constraints retain their own earlier sources and do not acquire blanket E02 approval. Source: exact E02 question/answer. ˢʳᶜ


## User-story interview prompts — not accepted DoDs

Source: U11's required role-based story format. Each story below is a draft prompt for interview, not an agent-selected success threshold. ⁱⁿᶠ Reason: this is an unapproved proposed method or check, not observed behavior or an agreed DoD. Fix: use required interview/grilling for genuinely unresolved outcomes; U49 requires the current question set together rather than reopening settled choices.

- As Jackson, I should be able to define and approve expectations, inspect interventions and evidence, and stop or redirect work without losing the record.
- As Claude, I should be able to request help under the common jury protocol using supported Claude settings, commands and documentation.
- As Codex, I should be able to request the same scoped help through verified Codex capabilities, with unsupported steps made explicit.
- As a Subagent, I should be able to receive the current task, governing obligations and evidence without losing permissions or unresolved holds.
- As a Supervisor, I should be able to request relevant assistance and inspect its evidence without treating advice as user approval.
- As a Jury Member, I should be able to inspect the permitted evidence, give an independent position and report uncertainty under the common protocol.
- As a Code Reviewer, I should be able to trace work to confirmed criteria and identify unsupported claims, faults, weakened checks and regressions at the assigned scrutiny level.

Additional roles are discovered through interview for the actual plan; this list does not create extra agents or establish the four-agent composition. Source: U11's “or whatever role” and governance questions. ˢʳᶜ


## Supervisor incorporation boundary

Source: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md`, “Settled client answers” and “Required operating contract”; Battery `codex-supervisor/SUPERVISOR-EVIDENCE-MAP.md`. Both were read; they describe requirements and missing proof, not a deployed supervisor. ˢʳᶜ

Proposed transfer (mine): the help service can carry original instructions, current evidence, useful-progress criteria and independent correction checks. The supervisor can request help; proof that it can stop any particular host/action remains its own work. ⁱⁿᶠ Reason: this is an unapproved proposed method or check, not observed behavior or an agreed DoD. Fix: specify and test the boundary only after the capability map is accepted.

Do not silently transfer these supervisor decisions into this service: reviewer arrangement, model/effort, direct-chat delivery, mandatory action control, takeover implementation and runtime authority. Its accepted order-swapping, history-length and old/new-check evaluations are reuse candidates, not executed service tests. Self-improvement is deferred in that source. ˢʳᶜ Next: keep these as explicit fit decisions rather than implied approvals.

Jury's “There is always a verdict” and majority/confidence rules differ from the supervisor's unknown/unavailable-evidence handling. Source: Jury introduction and Step 6; supervisor evidence map, “Freshness, failure, stopping and delivery”. ˢʳᶜ U40–U43/U46 establish continued justified recovery, escalation to Jackson when no viable path remains, and no coordinator substitution for the jurors. Separately, U09/U54 and Battery “You are never the client” retain action/phase approval; a recommendation cannot provide Jackson’s approval. Detailed implementation transitions remain proposed. Sources: exact contextual proposals/answers and the named governing rule. ˢʳᶜ


## Context, cost and simplicity expectations

R06 requires measured efficiency, not invented savings. Source: U08; performance-optimization, “The Optimization Workflow” and “Verify (Keep or Revert)”. ˢʳᶜ

Proposed (mine): pass a focused case plus retrievable original evidence rather than full chat histories; preserve governing decisions, permissions, refusals, uncertainty and active work. Summaries cannot replace evidence needed to check a claim. ⁱⁿᶠ Reason: this is an unapproved proposed method or check, not observed behavior or an agreed DoD. Fix: compare context completeness and behavior under relevant short/long-history cases.

Proposed (mine): use mechanical checks where sufficient, route to the appropriate help method, avoid councils for simple lookups, combine duplicate help requests still running only when scope/evidence/permissions match, and reuse only evidence still valid for the current action. ⁱⁿᶠ Reason: this is an unapproved proposed method or check, not observed behavior or an agreed DoD. Fix: measure each candidate separately; retain no extra machinery without demonstrated value and correct outcomes.

No shared memory database, always-running model, new framework or new scheduler is selected. The panel composition is selected: one coordinator and three voting jurors, U15. Source: REQUESTS.md and the accepted composition record. ˢʳᶜ New dependencies and abstractions require an actual requirement and applicable precedent, per karpathy-guidelines, “Simplicity First”, and code-simplification, “Understand Before Touching”. ˢʳᶜ


## Technical sections — unresolved, not invented

| Required spec area | Current draft record | Completion needed before implementation approval |
|---|---|---|
| Tech stack | Existing Battery integration is under assessment; no new language/framework selected. | Inspect approved target and precedent; record applicable versions. |
| Commands | No build/dev/test/install command for this service exists in this draft. | After architecture selection, verify full commands in permitted scratch/current checkout and retain output. |
| Project structure | Draft files and folder purposes are in INDEX.md; eventual Battery code/test/docs locations unselected. | Select locations from existing convention without duplicating supervisor ownership. |
| Code style | Governing self-describing names and nearby precedent apply; no service code example is invented. | Read target code and capture a real accepted local example. |
| Testing strategy | Requirement-linked violation/valid-work/checker-failure cases; current outcome checks; bounded review; cost/context comparisons. | Select actual runner, fixtures, independent expected outcomes and executable checks per module. |
| Boundaries | CONSTRAINTS.md records current authority and proposed constraints. | Validate per-host enforcement and explicit exceptions before calling any control enforced. |

Source: spec-driven-development, “Phase 1: Specify”; Global Contract, “Precedent first”; U09. These gaps prevent an implementation-ready specification. ˢʳᶜ


## Long-term planning and partitioning contract

Source: U10 and its four invoked skills; Battery `docs/agents/issue-tracker.md`; existing Battery piece/review rules. This records required discipline, not approval of an implementation plan. ˢʳᶜ

| Skill | Application to this initiative | Completion evidence and limit |
|---|---|---|
| Wayfinder | Keep a local destination, decision map, dependencies, unresolved questions and exclusions; use readable names. | U11 overrides GitHub publishing/tracking. Local files are authoritative for this effort until the hold is lifted. |
| planning-and-task-breakdown | Once the spec is approved, order implementation tasks by dependency with acceptance, verification, owner, affected files and checkpoints. | Plan remains a file; tasks use the designated tracker. Existing incomplete work is preserved. No second authoritative task checklist after promotion. |
| incremental-implementation | Carry one small authorized change through verification before widening it; check a complete useful path and integration as well as individual pieces. | Battery's one-problem/one-file pieces and explicit Git permission override generic multi-file slice/automatic-commit examples. Failed pieces remain failed. |
| sequential-thinking | Make dependent conclusions, their evidence and contradictions explicit; revisit downstream conclusions when a premise changes. | The current inventory exposes process_thought, clear_history and generate_summary. No complete service workflow is claimed in this chat; general compatibility research remains with its owner. Earlier unavailability was a historical observation. |

Proposed record shape (mine): each local decision names its question, source requirements, owner, blockers, evidence needed, exact resolution, affected downstream work and next action. Each later implementation piece adds its affected file, estimate/basis, test, review state and integration dependency. ⁱⁿᶠ Reason: this is an unapproved proposed method or check, not observed behavior or an agreed DoD. Fix: confirm fields through interview; keep tracking in house per U11.

Keep the long-range view coarse until dependencies are resolved. A discovered opportunity is recorded with its relevance and next investigation; it is not silently added, discarded or implemented. Sources: U10; Wayfinder, “Fog of war” and “Out of scope”; incremental-implementation, “Scope Discipline”. ˢʳᶜ

Before starting an eligible piece, check the current source requirement, dependencies, scope, permission, expected outcome and applicable skills. After it, record the observed result, changed evidence and downstream consequences. Parallel work must be independent; shared-file changes and dependent decisions stay sequential. Sources: U09–U10; planning-and-task-breakdown, “Parallelization Opportunities”; Battery AGENTS.md, “Small pieces, never the whole thing at once”. ˢʳᶜ

Wayfinder's suggested research branches/pushes cannot override Git-write approval; generic session/token estimates do not become this project's context limits. Automatic commits, issue closure and substantive user decisions are not implied by a skill-loading record. Sources: supplied Global Contract; Battery Git rules; U09 approval requirements. ˢʳᶜ

The standing Definition of Done is separate from task acceptance: each piece must satisfy both. Applicable correctness, quality, integration, documentation and release checks from Battery `.claude/references/definition-of-done.md` remain required; non-applicability must be justified rather than silently skipped. This documentation draft establishes no product runtime pass. ˢʳᶜ


## Candidate lifecycle checks — DoDs require interview

The Gated Workflow is being established: scope → specify → plan → tasks → implement, with explicit human validation between phases, followed by applicable verification/release gates. No phase approval is invented. Source: invoked spec-driven-development; U09/U11. ˢʳᶜ All checks below are candidate interview material, not determined or confirmed DoDs. Interview/grilling must establish them; Battery MVP DoDs remain unconfirmed. Source: U11. ˢʳᶜ

- **Intake captured:** original requests retained; each has a requirement or recorded disposition; unknowns and current authority explicit; live TODO and document index present.
- **Capability map accepted:** user reviews module responsibilities, dependency direction and specification order; exact answer is recorded before module specs.
- **Module spec accepted:** six core areas complete, source-linked requirements and positive/negative DoDs, explicit constraints, edge cases, dependency interfaces and resolved intent; required independent review evidence and exact client approval recorded.
- **Plan accepted:** implementation approach, affected paths, dependencies, verification and rollout/undo responsibilities concretely reviewable; accepted in a later phase.
- **Tasks accepted:** each implementation task links requirements, affected file/piece, acceptance test and dependencies; use Battery's approved tracker and sizing rules.
- **Implementation verified:** relevant failures reproduced, fixes pass, correct controls remain valid, integration and host-coverage limits demonstrated on the current revision; cost/context evidence retained.
- **Release accepted:** mandatory reviews complete; exact reviewed artifacts current; installation/activation scope and recovery documented; user approval recorded; no unresolved required check relabeled as done.

The local to-do/decision records are authoritative for this effort while GitHub tracking is paused. They track current drafting/research obligations without granting Phase 3 implementation authority. Source: U11. ˢʳᶜ


## Open Questions — not new decisions

These genuine pending questions are retained for T26/T45. They are not a new questionnaire sent for approval here. Before asking for a choice, research the stated factual dependency and present equal, sourced multiple-choice options under the invoked skills; no answer is invented.

| Pending client question | Live task | Evidence or prerequisite still owed |
|---|---|---|
| What detailed role/module acceptance criteria are required within the confirmed grouping? | T14/T26 | E02 settles grouping/connections/specification order; first delivery, detailed criteria and implementation remain separately gated. |
| How should residual uncertainty be treated when key facts exist and the case category is known? | T26/T35/T45 | U54 includes uncertainty; U88 covers only some uncertainty explicitly. No old numeric confidence rule restored. |
| Who establishes that exploration has been checked and what evidence must be saved? | T26/T35 | Preserve existing case/decision records; exact checker/criteria remain role acceptance details. |
| What actual actions and limits may each stage and the separate exposure allowance cover? | T15/T26/T38 | Per-seat replacement and separate exposure policies are already selected; no numbers invented. |
| What record access/retention requirements apply? | T09/T26/T28 | Verify applicable company and local facts before asking residual preference choices. |
| What exact success/failure outcomes establish each Jury role and service DoD, including this session’s Sound criteria? | T26/T45 | Existing selected policies and standing obligations are inputs; detailed criteria require Jackson’s interview approval. |

A retry is not an unanswered implied grant: U74 and U77 were used, and U78 chooses reconciliation without another model. Any future invocation needs its own concrete authorization; do not re-ask already established invocation rules. Sources: exact U74/U77/U78 and doubt-driven-development. ˢʳᶜ

## Current research and interview frontier

- T08: E02 confirms the narrow grouping/connections/specification order. Preserve its limits; do not re-ask that grouping. T14/T26 retain detailed specification/criteria work.
- T09/T10/T25: prove eligible provider/account/model routes and actual host instruction delivery; common AGENTS.md alone proves no enforcement.
- T26: confirm remaining per-role/service DoDs and stage/exposure limits and retention/access requirements through the invoked interview/grill process. Preserve settled answers above.
- T12/T35/T41/T43: reconcile partial review findings; the current review returned BLOCKED; actual result and remaining gaps are retained.
- T24: reasoning compatibility belongs to its separate owner. Battery-wide MVP criteria belong to the SDLC/MVP owner.
- T42: maintain the checked local records as work advances. T45: complete only genuinely unresolved acceptance interviews; do not reopen settled choices.

## Request disposition

Every source item remains traceable; capture does not mean implementation complete.

| Request | Obligation / decision / disposition | Responsible tasks |
|---|---|---|
| U01 | Explain/refine original Jury; council management and weaknesses. | T02/T11 |
| U02 | Explain whether native jurors would all be Codex. | T02/T10 |
| U03 | Investigate company-informed Glean/Copilot CLI participation. | T03/T09/T36 |
| U04 | Distinguish service access from their multiple underlying models. | T03/T09 |
| U05 | Adversarially assess a reusable help harness for decisions, confusion, drift, brainstorming, debugging, research and coding. | T04/T10/T11/T31 |
| U06 | Find concrete mitigations to the objections. | T04/T11/T31 |
| U07 | Inspect supervisor work; reuse only responsibilities that fit. | T04/T08 |
| U08 | Optimize efficiency, expenditure, memory/context and simplicity. | T05/T15/T27 |
| U09 | Proactively draft reviewable specs and DoDs; strict SDLC records; maintained todo list. | T06/T13/T14/T21/T26 |
| U10 | Apply named long-term planning, incremental, task breakdown and reasoning skills; partition to reduce drift/errors/missed opportunities. | T19/T21/T22/T24 |
| U11 | Codex/Claude callers; local tracking/no pushes; separate MVP gate; research reasoning compatibility; role stories; common Jury governance; interview-defined DoDs; estimates; By-the-Book; planning-first reliability; log/triage failures; persist/repeat orders. | T13/T23/T24/T25/T26/T27/T28 |
| U12 | Keep Jury here; open related owner chats for other responsibilities. | T24/T29 |
| U13 | All opened agents share rules and uniform skills. | T25/T29/T30 |
| U14 | Continue original Jury work; no changed phase approval. | T08/T11 |
| U15 | Four roles: one coordinator, three voting jurors. | T08/T25/T26 |
| U16 | Explore retained open cases without keeping agents active; explain efficiency. | T11/T15/T26 |
| U17 | Confirm preceding inactive-case lifecycle proposal; preserve exact contextual acceptance. | T11/T26 |
| U18 | Jackson alone closes a case after evidence. | T11/T26 |
| U19 | Elaborate closure-report evidence; no new selection. | T26 |
| U20 | Closure report must be brief, factual and nontechnical for quick decisions/approval. | T26 |
| U21 | Continue planning toward implementation; no implied implementation approval. | T08/T14/T26 |
| U22 | Two agreeing votes recommend; show dissent; recommendation is separate from closure. | T11/T26 |
| U23 | All three assessments must finish before recommending. | T11/T26 |
| U24 | Understand third juror information and include applicable evidence. | T11/T26 |
| U25 | Elaborate decisive-information reconsideration; not yet approval by this message. | T26 |
| U26 | Confirm all-three reconsideration explained in preceding exchange. | T11/T26 |
| U27 | Confirm one-fresh-replacement policy in preceding exchange; later diagnosis/E01 amendments govern. | T11/T38 |
| U28 | Explain alternatives and rationale for proposed Claude/Codex mix; no selection. | T09/T26 |
| U29 | Give adversarial future-looking assessment of model composition. | T09/T31 |
| U30 | Prefer idle Copilot/Glean juror resources to conserve direct Claude implementation capacity. | T09/T15 |
| U31 | Investigate underlying model choice through those services, including Claude. | T09/T36 |
| U32 | Identify next actual work; no invented approval. | T21/T26 |
| U33 | Invoke interview-me and grill-with-docs. | T26/T37 |
| U34 | Invoke interview-me, grill-with-docs and Wayfinder. | T21/T26/T37 |
| U35 | Find omitted obligations/holes. | T31/T41 |
| U36 | Continue failure analysis, including conditional/else branches and failsafes. | T11/T31/T35 |
| U37 | Challenge completeness beyond 25 branches and find remaining questions. | T26/T31 |
| U38 | Research primary/reputable evidence at senior/principal rigor; present ideas for Jackson approval. | T26/T32/T37 |
| U39 | Confirm preceding objective-enforcement principle; no architecture chosen. | T11/T25 |
| U40 | Unresolved cases must not be silently abandoned. | T11/T28 |
| U41 | Explain path to resolution without false guarantee. | T11/T26 |
| U42 | Aim near-complete resolution; no 100% guarantee or invented numeric target. | T11/T26 |
| U43 | Requester follow-through passes to succeeding agent. | T11/T33 |
| U44 | Continue authorized next work without idle deferral. | T21/T33 |
| U45 | Confirm successor recovers obligations and records takeover before advancing affected case. | T25/T33 |
| U46 | No coordinator substitute verdict; researched objection required; U86 now confirms applicable evidence. | T11/T26 |
| U47 | Follow invoked skill format; correct repeated format violations. | T26/T37/T34; T34 is withdrawn packet history, not a live approval question. |
| U48 | Require multiple-choice queries and correct option layout; answer format question from skill sources. | T26/T34/T37; T34 is withdrawn packet history, not a live approval question. |
| U49 | Present all current questions here now; client standards/approval govern. | T26/T34/T37; T34 is withdrawn packet history, not a live approval question. |
| U50 | Reject biased packet; reread skills; permit new-agent handoff if necessary. | T37/T34/T41; T34 is withdrawn packet history, not a live approval question. |
| U51 | Supply actual unanswered planning questions needed before implementation. | T26/T37 |
| U52 | Reject preference-biased/weak option comparisons; correct format/substance. | T26/T34/T37; T34 is withdrawn packet history, not a live approval question. |
| U53 | Deliver corrected questions now. | T26/T34/T37; T34 is withdrawn packet history, not a live approval question. |
| U54 | Accept five recommendations with diagnosis/troubleshooting BEFORE any replacement; bounded-stage/perspective/risk policies retain exact scope. | T11/T26/T35/T38 |
| U55 | Continue announced recovery/control draft slice; not architecture approval. | T35 |
| U56 | Continue announced work; source identity recovered; no new model permission. | T35/T36 |
| U57 | Explain remaining work until completion. | T21/T37 |
| U58 | Research and expose questions necessary across all seven steps using grill-with-docs. | T26/T37 |
| U59 | Do not withhold genuine client questions. | T26/T37/T38 |
| U60 | Prioritize finding what went wrong before considering replacement. | T38/T39 |
| U61 | Proceed with failure diagnosis. | T39 |
| U62 | Select diagnostic option C: reproduce where feasible; Jackson reviews nonreproducible exceptions before resumption. | T39/T40 |
| U63 | Move to next authorized steps. | T09/T25/T40 |
| U64 | Select model option C: at least two verified approved underlying models across three seats; third may repeat. | T09/T40 |
| U65 | Audit corner-cutting, skips, diligence, unsupported claims and reward-hacking behavior without invented motives. | T41/T43 |
| U66 | Broaden evidence search and invoke code-verification; no finite-search completeness guarantee. | T41/T43 |
| U67 | Explain differences between audit rounds. | T41 |
| U68 | Assess need for another independent round. | T41/T43 |
| U69 | Proceed with proposed review; destination/payload approval still clarified separately. | T43 |
| U70 | Apply source-driven, doubt-driven and reasoning-guide skills within authority. | T41/T43 |
| U71 | Explain external review purpose before approving. | T43 |
| U72 | Disclose exact review packet contents. | T43 |
| U73 | Disclose actual Claude destination/service and reason, including direct allowance tradeoff. | T43 |
| U74 | Approve the exact explained one-run packet/destination; consumed, not a retry grant. | T43/T44 |
| U75 | Report actual status; no changed scope/permission. | T42 |
| U76 | Identify friction; continue unaffected work. | T42/T43/T45 |
| U77 | Authorize exactly the prepared one-file Sonnet review; grant consumed, actual BLOCKED result retained; no retry. | T43/T44 |

| U78 | Check returned findings against source without another model; keep the BLOCKED verdict and preserve evidence. | T43/T42 |

| U79 | Ask what remains before completion; explanation supplies no new approval. | T45 |
| U80 | Invoke interview-me and grill-with-docs and proceed with the completion-standard interview. | T26/T45 |
| U81 | Select all A/B/C handoff-proof abilities; no trial, agent/model call or budget authorized. | T45/T46 |

| U82 | Ask next step; continue the unresolved-criteria interview. | T26/T45 |
| U83 | Clarify that all handoff abilities were selected; preserve U81. | T45/T46 |
| U84 | Ask the actual next question; coordinator-objection alternatives presented. | T26/T45 |
| U85 | Ambiguous “See, fine.” clarified before recording any selection. | T26/T45 |
| U86 | Select A — Yes, C: all applicable objection evidence, missing proof explicit, testing needing permission brought to Jackson. | T26/T45 |

| U87 | Continue the next unresolved interview decision; no model invocation grant. | T26/T45 |
| U88 | Select C: serious consequences plus meaningful disagreement; exploration-only skip and explicit evidence/classification/authority holds. | T26/T35/T45 |
| U89 | Present approval requests only when agents would themselves approve the work; complete required Sound checks before presenting. | T37/T43/T45 |

| U90 | Continue authorized checking and exact review preparation; no new external invocation consent inferred. | T35/T43/T45 |

| U91 | Authorize B: exact disclosed scheduling-question Workflow once, report-only; no repairs or automatic retry. Completed REPORTED; no clearance; additional-model offer resolved by U92; all36 entries reconciled without another model. | T43/T44 |

| U92 | Select C: reconcile every scheduling finding against sources without another model. No rule, call or implementation approval follows. | T35/T37/T43/T45 |

| U93 | Request a precise current status; no new implementation or model authority. | T42/T45 |
| U94 | Correct repeated unnecessary stopping: continue authorized work until the objective is met; retain real gates. | T37/T42/T43/T45/T47 |

| U95 | Complete record capture/checking without letting wider review-routing research delay it; advance from the recorded queue under existing authority. No A/B goal-control selection. | T42/T43/T45 |

| U96 | Wrap up the record/review detour and return to original Jury work. | T02/T11/T42/T45 |
| U97 | Apply code-simplification and karpathy-guidelines; preserve agreed behavior, avoid speculative additions, make surgical changes. | T05/T11/T27/T45 |

G01 → R18/T42/T45/T46. E01 → T38/T40.


The capability map requires human review before any module spec is written. No implementation approval is recorded. Source: U09/U11 and spec-driven-development Phase0. ˢʳᶜ

Current operational update — U77: explicit option A approved the exact prepared one-file SPEC review. Its completed task returned BLOCKED; full source/trace are in SESSION-RECORD-REVIEW-OUTCOME.md. The immutable281-line reviewed copy predates this operational update; no clearance is transferred to later edits. Next: required additional-model choice, then source-based reconciliation; no further model invocation or implementation permission. ˢʳᶜ

U78 selects source reconciliation with no additional model. Its exact message is in REQUESTS.md and work/session-record-review/reconciliation-choice-source.json. The previous wait for that choice is resolved; no new run, repair to controller/launcher, or phase approval is granted. ˢʳᶜ

E02 source reconciliation: a later related-chat “Yes.” confirms only the displayed four responsibilities, their connections and specification order. Source: work/jury-map-confirmation-source.json; related answer01a1d074-b4f7-78f1-a50b-2d1b78244e54. The earlier map-unapproved state is superseded only to that extent. Full specification, detailed criteria, budgets/models/calls and implementation remain unapproved. ˢʳᶜ


## Current step — return to Jury, U96/U97

The original skill supplies a shared question, three blind assessments, capacity-based queuing, an anonymized review round and a reported verdict. Its default path reaches Step 5 review; only an eligible exception skips it. U54/U88 replace the old confidence-based exception. Source: original Jury, Steps 2–7; accepted policy sections above. ˢʳᶜ

| Original weakness | Recorded direction for the refinement |
|---|---|
| The coordinator can override a majority; the skill insists on a verdict. | Coordinator substantiates objections without replacing the jurors’ recommendation. Missing proof remains explicit. U46/U86. |
| A failed seat can be immediately replaced or dropped. | Diagnose first; one replacement per failed seat; replacement failure stops and notifies Jackson. All three assessments remain required. U23/U54/U62/E01. |
| Host-only seats may share a model; a service name does not establish diversity. | Verify at least two approved underlying models; disclose repeated-model agreement. Provider routes remain unproved. U30/U31/U64. |
| It requests a later test but does not manage a saved case through follow-through. | Save the case; agents stop while waiting; requester/successor retains follow-through; only Jackson closes after the agreed evidence. U17/U18/U20/U43/U45. |
| Instructions and answer formatting alone do not demonstrate enforcement or a correct result. | Prove shared Jury obligations and checks in each permitted host; retain evidence and failure cases. U11/U39. No runtime proof claimed. |

Original weaknesses are directly visible in Jury Steps 3–7; the replacement directions are the accepted decisions indexed above, not new implementation approval. ˢʳᶜ

**Correction to the review detour:** all36 U91 findings remain recorded; U92 authorized their source reconciliation. R1-29 still identifies an incomplete comparison of the choices. My later ordinary-action “gap” omitted the default review path. The extra exception question, Boolean completeness claim and proposed follow-up launch are withdrawn. Keep U88’s exploration-only skip and permission holds. [Correction and preserved earlier interpretation](../work/review-scheduling/simplification-correction.json). No new reviewer call is authorized. ˢʳᶜ

**Completed record work:** U01–U97 are retained with native identities; original T01–T47 and R01–R18 remain. Capture/integrity checks are author evidence, not full Sound or independent clearance. U77 remains BLOCKED; U91 remains REPORTED. The frozen review packets do not clear these edits. [Current integrity receipt](../work/simplification-record-checks.json). ˢʳᶜ

**Next Jury work:** first help-case role stories and remaining acceptance interview under E02’s confirmed order; keep dispatch, assessment and supervisor connection coarse until their dependencies are settled. Existing role stories and pending questions above are inputs, not accepted DoDs. Provider/model proofs, actual stage/exposure limits, record access/retention and remaining role/service criteria are still open. T47 belongs to the existing review-route owner; it does not block source assessment or maintenance. No implementation, new model, production repair or Git authority follows. Sources: E02/U11/U96/U97, TODO T09/T14/T26/T38/T45/T47. ˢʳᶜ
