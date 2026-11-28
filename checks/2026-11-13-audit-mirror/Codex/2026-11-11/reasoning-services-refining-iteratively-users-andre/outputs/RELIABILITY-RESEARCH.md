# Jury — source-grounded reliability research

Historical investigation/preparation record: retain its findings and dated receipts. Current policy and next action are in SPEC.md/TODO.md; current review outcome is INDEPENDENT-REVIEW-OUTCOME.md. Old pending questions or “this turn” test claims below are not current instructions or fresh checks. U62/U64/E01 and the used U74 grant supersede older status. No independent clearance is implied. ˢʳᶜ

Status: initial author research, 2026-11-11. Not an approved design, agreed DoDs, independent review or implementation proof. U38 authorizes research followed by ideas for Jackson's approval; it does not answer the pending no-majority question or approve a harness. Source: REQUESTS.md U38 and prior recorded approval boundaries. ˢʳᶜ

## Research question

Which established practices can turn Jury's proposed safeguards into explicit, verifiable behavior without a large new framework? Research scope: Jury control, evidence, recovery and verification. Battery-wide standards and reasoning-skill compatibility retain their separate owners. Source: REQUESTS.md U12/U36–U38; SPEC.md ownership. ˢʳᶜ

## Primary-source findings

### Predictable workflow versus model judgment

Anthropic distinguishes workflows using predefined code paths from agents directing their own process. It recommends starting with the simplest approach and adding complexity when justified. Its older article now warns that tooling has changed, so this finding supports an architectural distinction, not selection of a current product or SDK. [Building effective agents, “What are agents?” and “When (and when not) to use agents”](https://www.anthropic.com/research/building-effective-agents). ˢʳᶜ

Candidate Jury application (mine): models assess options and interpret evidence; ordinary code checks objective case conditions such as seat count, round identity, required records and closure authority. It cannot establish the truth of every juror's interpretation merely by validating output fields. ⁱⁿᶠ Fix: interview the control boundary, identify judgment-dependent conditions separately and prove the actual enforcement route before relying on it.

### Explicit conditions, priority and error paths

W3C SCXML defines states, event-driven transitions, conditions and transition priority. It describes an error transition for otherwise unhandled errors. It also explicitly limits its determinism guarantee for systems invoking external processors and allows a macrostep not to terminate. [SCXML, sections 3.13 and C](https://www.w3.org/TR/scxml/). ˢʳᶜ

Candidate application (mine): specify what case stage permits each event, the conditions required to advance, which condition wins when failures coincide, and the saved outcome when advancement is refused. This borrows a method; it does not select XML, SCXML software or a workflow engine. ⁱⁿᶠ Fix: obtain the unresolved outcomes, then model permitted and forbidden transitions; verify loop limits and real adapters separately.

### Retry identity and delayed results

AWS explains using explicit request identifiers to recognize retries, avoid repeated side effects, and distinguish a repeated request from changed intent. It separately treats late requests and warns retention requirements vary by service. [Making retries safe with idempotent APIs, “Late arriving requests” and “Same client request ID, different intent”](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). ˢʳᶜ

Candidate application (mine): identify the case revision, deliberation round and seat so a duplicate vote cannot become another juror. This does not prove at-most-once provider calls, billing or completion; an adapter may retry internally. Keep Jackson's one replacement rule distinct from transport retry behavior. ⁱⁿᶠ Fix: inspect actual adapters, interview retry accounting and test delayed, duplicated, interrupted and changed-intent requests.

### Trace each requirement to its proof

NASA's handbook calls for verifiable, source-identified requirements, error detection/reporting/handling/recovery requirements, and a verification matrix associating requirements with verification. It distinguishes compliance with specifications from showing the product meets stakeholder needs. It permits documentation appropriate to smaller projects. [Handbook appendix, B, C.4, D, E and I](https://www.nasa.gov/reference/system-engineering-handbook-appendix/). ˢʳᶜ

Candidate application (mine): extend the existing local records rather than create a second tracking system: exact client decision → rule → allowed/refused behavior → proof → review → acceptance. A danger list alone does not establish these links. This is a method reference, not a claim of NASA certification or mandatory NASA process. ⁱⁿᶠ Fix: interview observable DoDs and link each accepted rule to the actual current-revision evidence.

### Evaluate outcomes and calibrate subjective judging

Anthropic distinguishes the agent transcript from the resulting environment state. It recommends deterministic checks where possible, model grading where needed, and human calibration/validation. It recommends starting evaluation early with realistic cases and actual failures; repeated-trial consistency differs from eventually obtaining one success. [Demystifying evals for AI agents, terminology, grader types and evaluation roadmap](https://www.anthropic.com/research/demystifying-evals-for-ai-agents). ˢʳᶜ

Candidate application (mine): checking three vote files is a control check; whether a proposed fix solves the request is a separate outcome check. Evaluate correct work, wrong work, recovery and combined failures. Retain every attempt rather than report only a successful retry. No generic task count, success percentage or trial budget is adopted from the article. ⁱⁿᶠ Fix: agree the actual Jury cases, expected outcomes, human judgments and affordable trial conditions before evaluation.

## Adversarial limits before selecting an approach

- Fails if code rigorously enforces the wrong requirement → guard with Jackson-confirmed rules and separate review against exact requests. ⁱⁿᶠ Fix: establish the applicable DoDs before enforcement implementation.
- Fails if a field validator is presented as proof that a claim is true → guard by separating case-control evidence from substantive source/outcome verification. ⁱⁿᶠ Fix: label and test both independently.
- Fails if an elegant model omits an event or real provider behavior → guard with interface research, hostile event sequences and live permitted adapter checks. ⁱⁿᶠ Fix: document coverage boundaries and do not claim universal completeness.
- Fails if an outer retry budget hides internal service retries → guard by inspecting actual retry behavior and recording observability gaps. ⁱⁿᶠ Fix: verify service behavior before defining a measurable resource guarantee.
- Fails if every model assessment requires extra model assessment indefinitely → guard by reserving model judgment for semantic questions, checking objective conditions in code, and agreeing escalation/stop rules. ⁱⁿᶠ Fix: interview unresolved loop bounds without weakening accepted all-three reconsideration.
- Fails if assurance creates a second platform larger than Jury → guard with existing Battery precedent, one case record and the smallest proven control mechanism. ⁱⁿᶠ Fix: inspect existing state/recovery/review components before selecting new dependencies.

## Architecture candidates — comparison, not selection

All candidate costs and benefits below are qualitative design judgments; none has a local measurement or approval. ⁱⁿᶠ Fix: resolve the control requirement first, inspect local precedent and then compare actual required mechanisms.

| Field | Instructions alone | Small local control layer | General workflow engine |
|---|---|---|---|
| What it is | Agents follow the Jury skill and save records. | Skills describe the process; code checks case transitions and provider results. | An installed engine manages workflow execution and recovery. |
| What it requires | Shared instructions, provider calls and record format. | Case rules, durable record, narrow adapters and checks. | Engine configuration, deployment/state, adapters and operating procedures. |
| Growth path | Add checks when instruction compliance fails. | Add only demonstrated missing capabilities. | Adopt engine features as requirements justify them. |
| Main risk/guard | Agent can skip prose rules → external checks would still be needed for enforced guarantees. | Custom controller can be wrong → keep it narrow and verify state/recovery behavior. | Operational complexity can exceed need → require a gap an existing component cannot satisfy. |
| Strongest case for | Smallest initial code surface. | Explicit objective controls with a limited scope. | Established execution machinery if requirements already demand it. |
| Strongest case against | Instruction presence does not prove enforcement. | Adds code and adapter maintenance. | No demonstrated Jury requirement yet justifies choosing an engine. |

The middle option is the hybrid: retain useful skill instructions and place only objective case controls in a small existing-or-new component. Proposed research preference (mine), not architecture approval. ⁱⁿᶠ Fix: put the enforcement principle to Jackson, inspect reusable Battery components and return a concrete design only after unresolved authority outcomes are settled.

## Next decision and subsequent work

Proposed first research-informed interview: should objective Jury safeguards be enforced outside the models' discretion, with models supplying assessments rather than choosing whether those safeguards apply? This asks about the enforcement principle; it does not approve an engine, language, adapter or installation. ⁱⁿᶠ Fix: obtain Jackson's answer, then resolve the pending no-majority/evidence outcome and coordinator authority under that boundary.

If that direction is accepted, the next research/design slice would specify one case transition using an approved rule, its source, inputs, allowed/refused outcomes, saved evidence, failure handling, restart condition and proof. Later slices extend the same model; no large implementation plan is selected by this memo. ⁱⁿᶠ Fix: choose the first slice through the confirmed specification process.

## What remains incomplete

This memo reads selected primary-source sections directly; it is not a complete review of all reliability literature or entire source websites. Provider/model/account capability, company data policy, local component reuse, resource baselines, executable state exploration, approved DoDs and formal Battery review remain incomplete. No source establishes Jury's correctness or cost benefit. Source: the scope of the opened sections and this package's unimplemented status. ˢʳᶜ

Research skill background-agent step not performed: this host's available collaboration model options do not include the Sonnet/Haiku helpers required by Battery's governing rule. No different model was silently substituted. This is author research, not independent review; formal review must follow the separately required Battery route. Source: current collaboration tool model options; Battery AGENTS.md, “Helpers run on Sonnet or Haiku” and “Plans pass review in three rounds at most”. ˢʳᶜ
