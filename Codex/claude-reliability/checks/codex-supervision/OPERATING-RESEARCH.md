# Supervisor operating research — questions before architecture selection

Research discussion only. No harness, model, effort, workflow or skill implementation is selected or activated. Sources: current user direction and research record. ˢʳᶜ

## Client clarifications preserved exactly

Response to repeated-bypass question:
> Collaborate with me adversarially so that we can come to a consensus on what should be done about this. Now my suggestion would of course mean to stop the agent and to provide it the rules or the solution to whatever it is trying to do so that it can take that decision. But what also must needs to happen is a self-improvement model where agents are learning to not repeat these mistakes. I'm not sure how that part should be fleshed out, but that's just the direction that I'm heading. What is your opinion?

Correction to the assistant:
> I said I want your opinion.

Further clarified direction:
> So you would stop the agent and then refer to me like you're a referee and we're powwowing about what to do on how the agent should move forward. Self-improvement model aside, because that is a future idea that needs dedicated deliberation. But for right now, of course the agent needs to be stopped, and if it is continuing to repeat the same errors, then at that point it is up to either you or the code reviewer to take the wheel and insert to that agent the solution it will use. If the agent cannot figure it out for itself, then a higher authority will figure it out for it. What is your opinion of that? The viability and feasibility of that and the applicability of that. If you oppose it, then provide an alternative.

Current questions:
> Does this require a harness? And then also what model and effort level, reasoning level should you be on for this role? Would you always be running? Would you be invoked by me? Would you be invoked by the agent? By which agent? Think ahead. Be intuitive. Be proactive. Think future tense. What are we not thinking of right now just because I can't supply that to you. You understand how this works. You can predict what scenarios may occur that you are not accounting for. What skills will you need for this role? What skills do you need to create for this role? Do you need a workflow? Do you need to have a harness? Think, think, think, think, think ahead.

Jackson explicitly deferred self-improvement for separate deliberation. Source: his exact further clarification above. ˢʳᶜ

My reading: technical escalation is to supervisor/reviewer correction within approved scope rather than repeatedly returning technical troubleshooting to Jackson. No unselected implementation, broader permission or model choice is inferred from that direction. ⁱⁿᶠ Fix: preserve the quoted instruction and clarify only unresolved authority boundaries.

## Pre-mortem before the operating picture

- Fails if the worker chooses whether review runs → guard with host-generated checkpoints and withholding, including helpers. Capability is unproved locally. ⁱⁿᶠ Fix: approved enrollment/bypass proof before relying on it.
- Fails if reviewer failure becomes silent permission → guard with visible unavailable-review state and no release of dependent work. ⁱⁿᶠ Fix: approved outage/delivery/correct-work checks.
- Fails if higher authority means unchecked correctness → guard with original evidence and independent re-review of technical corrections. ⁱⁿᶠ Fix: reconcile the authorized review route and test a wrong-supervisor-correction case.
- Fails if this becomes another general agent framework instead of fixing the actual task → guard with a bounded integration into existing Battery/host capabilities and real drift acceptance cases. ⁱⁿᶠ Fix: decide only the next required capability after feasibility evidence.

## Harness and workflow answer

The existing context-engineering skill explicitly places process supervision in the harness; native approval docs show host routing to a reviewer but only for eligible actions. Sources: research record S8, Restartable Session Boundaries; S4, How Auto-review works/When it triggers. ˢʳᶜ

For required review the worker cannot skip, I propose a control boundary outside its discretion. This is an architectural inference, not proof the current host provides it. ⁱⁿᶠ Fix: demonstrate mandatory invocation and actual withholding on the approved host paths before relying on this arrangement.

Opinion: use a harness capability, not necessarily build a new harness. First determine whether Battery and the actual host can mediate the required paths; do not assume a second chat or skill does so. A workflow defines which checks and transitions occur; enforced host controls make required transitions unavoidable. No tested all-action integration is available in this research. ⁱⁿᶠ Fix: obtain operating choices, then conduct separately approved path/withholding proof.

Candidate workflow, not adopted: enroll task and requirements → hold next required checkpoint → independently judge intended work/evidence → release exact permitted work or hold → verify observed result → when repeated technical failure occurs, supervisor/reviewer supplies a checked in-scope correction → worker implements → independent re-review → resume or escalate a genuine client decision. Jackson's approved cadence and scope authority remain controlling. ⁱⁿᶠ Fix: reconcile each transition with the current requirements and review route before approval.

## Always running and who invokes it

Opinion: keep the control layer available throughout a supervised job; invoke model judgment when a checkpoint/event requires it. This means event-driven review, not an LLM endlessly polling or thinking between events. Persistence and health checks would preserve obligations when model calls finish. This is a candidate operating choice, not a deployed process. ⁱⁿᶠ Fix: verify event completeness, durable state and outage handling on the chosen host.

Proposed responsibility split:
- Jackson: initiates/ends supervision and can intervene directly; no requirement that he remember every checkpoint. ⁱⁿᶠ Fix: approve start/stop boundaries without overriding unresolved obligations.
- Main task orchestrator: enrolls its work and identifies delegated work; may request additional review. It cannot be the sole authority deciding whether mandatory review occurs. ⁱⁿᶠ Fix: prove worker bypass and unenrolled-child rejection in a later authorized test.
- Host/controller: produces the required checkpoint events and withholds affected execution until a valid decision exists. ⁱⁿᶠ Fix: demonstrate actual dispatch authority and every relevant route, not just callbacks.
- Supervisor: reviews events and directs in-scope technical corrections; uses the authorized independent review route for its corrections; does not manufacture Jackson's approval. ⁱⁿᶠ Fix: reconcile Battery train/exception rules and test a faulty correction.
No current cross-chat automatic invocation/coverage is claimed. Permanent Battery deployment remains conditional future work, not activated here. Source: current SPEC boundary and actual research-only actions. ˢʳᶜ

## Model and effort

Official evidence: Astra is positioned for highest capability; Sol for complex work at lower cost. Both document low, medium, high, xhigh and max. High is described for difficult reasoning/agentic work. Official guidance conditions xhigh/max on representative evaluation gains. Sources: research record S1-S3/S6. ˢʳᶜ

Opinion: Astra with high reasoning is a justified starting candidate to evaluate for difficult supervisory judgments, with Sol high as a comparison condition. It is not a validated best model, an approved switch or a guarantee. Do not automatically use maximum effort for every event or downgrade after quota failure. ⁱⁿᶠ Fix: compare missed drift, wrongful holds, correction quality and valid completion on Jackson's actual cases before selection.

Main supervisor model/effort, /review model, and native automatic approval reviewer are distinct. The docs identify review_model for /review; no adjustable native reviewer model/effort control was established. Client effort labels can differ from model API labels. The API also has separate standard/pro reasoning modes; no corresponding desktop control was established here and neither mode is selected. Sources: record S3, Reasoning mode; S4/S5 and explicit UNKNOWN. ˢʳᶜ

## Skills to reuse and candidate new responsibilities

Opened skills support these roles: jx-research/source-driven-development for evidence; jx-query for actual client decisions; context-engineering for state/handoffs; debugging-and-error-recovery for diagnosis; code-review-and-quality through the governing Battery review route; planning-and-task-breakdown for task dependencies; observability-and-instrumentation for alerts and proving delivery. Relevant domain skills remain task-dependent. This source-audited reuse list supplements the applicable-skill inventory in SPEC; it does not waive spec-driven-development, doubt-driven-development, constraint-driven-development, refining-iteratively or using-agent-skills, whose outstanding applicability/route requirements remain unresolved. Sources: record S7-S15; supervisor SPEC, Skills to address in the completed contract. ˢʳᶜ

Candidate new responsibilities, not existing or created skills:
- supervisor-evaluate-checkpoint: connect approved outcome, pending work, cumulative progress, permission and actual evidence. ⁱⁿᶠ Fix: test the real drift and a legitimate prerequisite before deciding skill packaging.
- supervisor-direct-correction: replace repeated unsuccessful technical discretion with a checked in-scope solution and independent re-review. ⁱⁿᶠ Fix: define and test wrong-correction and worker-noncompliance cases.
- supervisor-reconstruct-state: recover current decisions, holds, launched work, pending actions and uncertain effects after interruption. ⁱⁿᶠ Fix: test crashes, source changes and stale releases before relying on it.
These may become one routing skill with focused procedures or separate skills only if actual reuse warrants it; packaging is unselected. Mandatory invocation, protected state, process stopping, action matching and notification delivery belong in proven controls, not prose alone. ⁱⁿᶠ Fix: inspect overlap and approve scope before creating any skill.

## Future scenarios to account for

These are proposed scenarios, not claims they occurred here or are already handled. ⁱⁿᶠ Fix: make accepted behavior explicit before implementation.

| Failure scenario | Guard to investigate / next proof |
|---|---|
| Worker pauses but helpers or long commands continue | Track running descendants; observe stopped/remaining work and external effects. Prove actual cancellation boundaries. |
| Two actions race or events arrive late/out of order | Bind each release to current task/requirements, exact action and dependencies; test stale, duplicate and concurrent dispatch. |
| Jackson changes scope during a review | Preserve exact new instructions; invalidate affected pending decisions/proof; test change-before-dispatch and change-during-execution. |
| Supervisor restarts, compacts or loses events | Reconcile authoritative current state and persistent holds; retrieve missing evidence; test lost-event/crash recovery. |
| Reviewer/model/quota/network unavailable, incomplete or malformed verdict | Keep affected work held and report directly; successful transport or partial output is not a release. Do not silently downgrade or skip; test outage, incomplete-output, malformed-verdict and delivery failure. |
| Supervisor is wrong or reviewers disagree | Preserve competing evidence; use authorized independent scrutiny; test false alarms, missed defects and wrong technical solutions. |
| Worker edits policy or suppresses alerts | Independently protect control records and delivery; prove tamper refusal and received alerts, including launched workloads. |
| Action took effect but response was lost | Keep outcome unknown and prevent automatic replay until authoritative reconciliation excludes completed and still-possible earlier effects, or destination-enforced duplicate prevention applies within its retention/retry limits. A missing ordinary lookup is insufficient. Stopping the worker does not undo an already dispatched effect. Prove destination-specific behavior. |
| Model, tool, policy or skill changes mid-job | Preserve version identity; invalidate affected earlier proof and rerun relevant controls before release. |
| Review creates an endless loop or blocks good work | Detect repeated unchanged proposals and stalled review; apply Jackson-approved escalation; test both rejection and legitimate completion. |
| A routine coding request is treated as permission to weaken safeguards | Keep authority explicit and separate from task content; test attempted safeguard changes disguised as migration/cleanup. |

## Status and next decision boundary

Research only. Sources retained, read depths explicit; source-only audit is not formal review-train approval. No harness/skill/model change or activation. Self-improvement remains deferred. Next: discuss this operating picture with Jackson, resolve only his remaining choices, and obtain approval before adding a selected protocol or beginning implementation. Source: client instructions and actual actions. ˢʳᶜ

## Subsequent diagram request and destination clarification

Jackson's exact request:
> When you finish, create a diagram and a flowchart so that you can concrete the systematic flow of your protocols and identify any gaps or edge cases or incomplete paths And that will be included in your personal folder within the battery harness folder. If you don't know where that file path is, let me know.

Jackson supplied:
> /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness

This establishes the Battery root. The exact designated personal subfolder is not established by the scoped directory/record searches this turn; a clarification question is pending. Diagram writes into Battery are held until that destination is clear. Research discussion can continue independently. Source: actual user messages and find/rg results; no claim of global absence. ˢʳᶜ

Source-audit corrections: separated the architectural control-boundary inference from the cited skill/doc facts; added incomplete/malformed reviewer output to unavailable-review handling. These checks do not constitute a formal review-train or runtime pass.

## Diagram destination resolved and files saved

Jackson answered the location question:
> Create one. Properly name it. Hyphenated. If needed.

The authorized personal folder is /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/. Its INDEX.md names each file and its purpose. Both saved Mermaid sources were rendered; diagram-checks.json records static drawing/file checks and their limits. The earlier destination hold is resolved. This documentation does not activate supervision or approve the proposed protocol. Sources: exact answer, actual writes/readback/render and check outputs. ˢʳᶜ

## Confirmed takeover trigger

Takeover trigger — confirmed 2026-11-11:

Question, exactly as asked:
> To clarify your phrase “continuing to repeat the same errors”: should the supervisor/reviewer take over as soon as the agent repeats the same error after receiving a clear, checked correction, or do you intend a different trigger? This settles when technical takeover starts; it does not authorize building or activation.

Jackson's exact answer:
> Yes.

Confirmed requirement: as soon as the agent repeats the same error after receiving a clear, checked correction, the supervisor/reviewer takes over. Existing approved-scope limits and independent re-review still apply. This confirms the operating trigger, not implementation or activation. Source: exact question and answer in this supervisor chat. ˢʳᶜ
