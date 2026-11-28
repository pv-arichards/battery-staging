# Battery — bird's-eye map

2026-11-11. Requirements map, not an approved architecture or proof of a running system. Confirmed roles can still have unproved implementations. Sources: [Battery spec](SPEC.md), “Current specification state”; supervisor and Jury records below. ˢʳᶜ

## How the responsibilities fit

Solid arrows show recorded responsibilities. Dotted arrows show handoffs or role assignments still needing definition or proof. No arrow means that enforcement has been demonstrated. The layout is an explanatory synthesis (mine). ⁱⁿᶠ Fix: reconcile and verify each handoff before treating this as an implementation contract.

```mermaid
flowchart TB
    J["Jackson + interview / grilling<br/>Sets outcome and DoDs<br/>Approves required gates"]
    subgraph B["BATTERY — both Claude and Codex required for MVP"]
        R["Shared rules + relevant role skills<br/>Restricted toolset allowed for MVP<br/>Unsupported routes must be withheld<br/>Manifest and enforcement UNPROVED"]
        O["Claude orchestrator<br/>Plans, delegates, manages and integrates"]
        P["Partition and estimate each piece in points<br/>Review route by complexity<br/>Supervisor or Jury<br/>Scale and boundary OPEN"]
        W["Helpers<br/>Implement bounded assigned pieces<br/>Return results and test evidence"]
        S["Codex supervisor + reviewer<br/>Claude-session trigger REQUIRED<br/>Reviews against approved DoDs<br/>Host control UNPROVED"]
        Q["Jury — escalation/return path REQUIRED for MVP<br/>1 coordinator + 3 voting jurors<br/>All assessments required<br/>Host mix OPEN"]
        E["Local records<br/>Spec, decisions, tasks, evidence<br/>Failures and resume state"]
        R --> O
        O --> P
        P -. "review + required client approval before execution" .-> W
        O -->|delegates and manages| W
        W -->|results and evidence| O
        O -->|plan, results and evidence for review| S
        S -. "findings / checked correction" .-> O
        S -. "observe / intervene: exact connections need proof" .-> O
        O -. "help request: interface open" .-> S
        S -. "complex help: escalation boundary open" .-> Q
        P -->|higher-complexity plan officiation| Q
        P -->|lesser-complexity plan officiation| S
        Q -. "recommendation, dissent, verification needed" .-> O
        O --> E
        S --> E
        Q --> E
    end
    J -->|request and agreed completion criteria| O
    S -->|evidence and remaining gaps| J
    Q -->|case closure reserved to Jackson| J
```

Source basis: Battery spec “Settled in this discussion”, “MVP interview — host coverage”, “Review overlap and escalation discussion”, “Plan officiation and supervisor candidate comparison”, “Soundness follows the agreed Definitions of Done”; supervisor “Current phase and resumption point”/“Purpose and boundary”; Jury “Status vocabulary and authority”/“Case persistence and inactive agents”. These record requirements, not operating proof. ˢʳᶜ

Latest fixed assignment: Claude orchestrates; Codex supervises Claude and reviews. The map therefore uses one Codex supervisor/reviewer role rather than a parallel result-review box. Codex-authored corrections/takeover still require eligible independent re-review; this does not authorize self-clearance. Source: exact current answer in BLUEPRINT-NOTES, “Fixed role assignment”; retained correction/re-review requirement. Rendering and runtime enforcement are not proved by this edit. ˢʳᶜ

Jury readiness is now an explicit MVP dependency: demonstrate escalation, its decision and return to valid work. Staged development cannot substitute for that accepted scope. Source: exact current selected answer in BLUEPRINT-NOTES, “Jury path required for MVP.” ˢʳᶜ

MVP may use restricted tools, with unsupported routes withheld, affected work disclosed and supported tasks demonstrably completing. The allowed-tool manifest and working restriction are not established by this map. Source: exact current answer in BLUEPRINT-NOTES, “Restricted toolset may pass MVP.” ˢʳᶜ

## Who owns which part now

Candidate implementation compositions and a separate provisional lifecycle sketch are saved in [COMPOSITION-COMPARISON.md](COMPOSITION-COMPARISON.md). They do not replace this requirements map or establish approval. Source: saved candidate comparison. ˢʳᶜ

| Current session / work | What we have in the inspected record | What remains missing or unresolved |
|---|---|---|
| **Define Battery SDLC and MVP criteria** — this chat | Draft requirements, source reconciliation, interview log; both hosts required; role directions. | Full confirmed MVP DoDs, review-routing boundary, joined-up handoff contract, approved spec and implementation plan. |
| **Harden Claude Harness Reliability** | Required challenge case; reported goal substitution and requirements for enforceable refusal, trusted current evidence and valid completion. | Owner reports native containment unfinished. Blueprint must preserve this substantive target; attachment/offline fixtures alone are insufficient. Bounded sources: [challenge record](RELIABILITY-CHALLENGE-CASE.md). |
| **Refine the Codex supervisor** | Supervisor mission/requirements; visible planning-flow model and validation records; package-specific supplementary review authorized. | Full Sound/spec approval, formal review route, real failure reproduction and demonstrated host enforcement. Its abstract-model checks do not prove these. |
| **Review jury skill weaknesses** | Coordinator plus three jurors; all assessments; checked dissent; reconsideration; bounded replacement; saved cases; Jackson-only closure. | Host/model distribution, completed protocol/DoDs, implementation and operating proof. |
| **Research reasoning skill compatibility** | Research and live-test records; some service calls succeeded. | Its index reports refinement persistence failure and a mismatched sequential-thinking summary; cross-host trials and independent review incomplete. |
| **Existing review workflow and skill router work** | Earlier intent, specifications, trials and first-slice decisions recovered. One native Sonnet review ran and returned BLOCKED; an approved resume then failed in the Codex consent reader. [Observed evidence](NATIVE-CONSENT-READER-FAILURE.md). | Current integrated behavior not freshly audited here; older review stages must be reconciled with the rejection of redundant author review. |

Sources: [this specification](SPEC.md); supervisor snapshot “Current phase and resumption point”; Jury spec “Objective and scope interpretation”/“Status vocabulary and authority”; compatibility INDEX “Status”; this spec “Reconciliation after the rejected question”. Current-state inspection is bounded; this table is not an exhaustive inventory of all existing code or all session messages. ˢʳᶜ

## Gaps between the pieces

| Gap | Concrete next action |
|---|---|
| **Acceptance:** both hosts are required, but complete MVP pass conditions remain unconfirmed. | Continue the interview from recorded decisions; approve observable outcomes and evidence. |
| **Routing:** which plans need Jury, and when does supervisor escalate? | Confirm the boundary using concrete cases; preserve Jury ownership of its internal protocol. |
| **Review overlap:** supervisor, independent reviewer and existing review train could repeat the same judgment. | Assign each required judgment once; specify independent review of supervisor-authored contributions. |
| **Human approval input:** the train reader did not recognize the actual approved Codex reply. | Preserve U6060 approval and establish a permitted consent-input path; current evidence and owner coordination are in [the failure record](NATIVE-CONSENT-READER-FAILURE.md) and [current review request](CURRENT-REVIEW-REQUEST.md). |
| **Handoffs:** request, evidence, permissions and return-to-work conditions are not one approved contract. | Reconcile the two owners' requirements and expose unsupported host paths. |
| **Host coverage:** worker delegation across hosts, cross-host supervision and mixed-host juries are separate choices. | Resolve each in its owning scope; do not infer one from another. |
| **Proof:** documents and abstract models do not establish actual intervention or reliable execution. | Define authorized demonstrations of failure, intervention, correction and valid work against approved DoDs. |
| **Succession and learning:** information exists in several workstreams. | Preserve one authoritative owner per decision, linked resume state and tracked unresolved failures. |

These are recorded open work and proposed reconciliation actions, not additional approved runtime machinery. ⁱⁿᶠ Fix: resolve each against its source owner and Jackson's decisions before implementation planning.

## Sources and read scope

- [Battery requirements](SPEC.md): current state, roles, host interview, recovered component requirements and cross-session dependency section, reopened for this map.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/outputs/SUPERVISOR-SPEC-SNAPSHOT.md`: current phase/resumption, artifact status and purpose/boundary; relevant sections inspected, not complete history.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/SPEC.md`: objective/scope, status/authority and case lifecycle; relevant sections inspected, not complete history.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-skill-compatibility/outputs/INDEX.md`: full current index; reported service-test results were not rerun by this chat.

Map verification: labels checked against those opened sections and current local decisions. No runtime experiment, formal independent review or implementation approval is claimed. Mermaid source is retained above; rendering has not been independently verified in this chat. ˢʳᶜ
