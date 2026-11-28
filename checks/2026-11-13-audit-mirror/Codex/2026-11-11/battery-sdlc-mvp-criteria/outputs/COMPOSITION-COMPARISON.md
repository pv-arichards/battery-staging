# Battery candidate compositions — shared coverage comparison

2026-11-11. Jackson instructed “attempt your fix”: compare concrete candidate compositions against the same coverage ledger and justify each proposed mechanism. This is the resulting documentation comparison, not permission to install, activate or implement a candidate. Source: current message and prior stated fix. ˢʳᶜ

## Result and evidence limits

Latest requirement-fit assessment: [OPTION-A-TENET-REVIEW.md](OPTION-A-TENET-REVIEW.md) justifies A for first evaluation and maps shortcomings to each recorded tenet. This changes evaluation order, not the evidence: no candidate is selected or proved superior. It also preserves Jackson's build-or-compose direction for all roles. Source: current request and saved assessment. ˢʳᶜ

No candidate presently qualifies as a complete, proved Battery solution. The open host-surface/mediation boundary, client-approved completion criteria, scoring policy and review independence remain common prerequisites. Source: DESIGN-COVERAGE-AUDIT.md, Coverage ledger; current acceptance record. ˢʳᶜ

Earlier recommendation (mine, now challenged by the simplicity review below): carry C forward as the leading feasibility candidate. That preference had no demonstrated integration/overhead advantage. Current recommendation (mine): keep C as a candidate without preferred status; compare the smallest complete host-attachment/recovery boundary before selecting a lifecycle runtime. ⁱⁿᶠ Reason: no local combined behavior or comparative maintenance/performance evidence establishes a winner. Fix: retain A as the comparison baseline, include its custom recovery burden, and require C to demonstrate value against the same accepted behavior.

The decision-matrix skill was read. Its warning against scoring vague criteria applies: no client-approved weights or comparable local performance measurements exist. No numeric score, fabricated saving, model ranking or decision-service verdict is presented. Source: opened decision-matrix skill; current evidence record. ˢʳᶜ

Read-depth limit: Microsoft received pinned implementation and selected test-body inspection; LangGraph received documentation inspection, not equivalent implementation/test-body inspection. This comparison therefore does not establish equal source-level assurance or a tested framework winner. Formal independent review remains incomplete; the permitted Sonnet/Haiku review route is not established here. Source: source scopes in DESIGN-COVERAGE-AUDIT.md and REFERENCE-HARNESSES.md; STARTUP.md workflow limitations. ˢʳᶜ

## Simplicity review — current client challenge

Jackson asks whether C ventures into overengineering and invokes performance-optimization, code-simplification and karpathy-guidelines. Their supplied instructions require measurement before performance claims, behavior-preserving simplification and no speculative abstractions. This is a design assessment, not a completed code-refactoring or profiling workflow. Source: current client message and supplied skill bodies. ˢʳᶜ

Assessment (mine): C risks premature infrastructure selection. It adds a graph runtime, checkpoint/backend configuration and replay obligations while leaving native supervisor attachment, permissions, stopping and external-effect reconciliation to Battery. These responsibilities are visible in the candidate table; no measurements establish either slower operation or net complexity savings. Source: candidate definitions and measurements row below. ˢʳᶜ The judgment that this is excessive for the eventual MVP remains ⁱⁿᶠ because approved end-to-end DoDs and the smallest complete implementation are absent. Fix: settle the bounded host contract before committing to a framework.

New evidence changing the recommendation: the three explicitly invoked skills impose a simplicity/measurement burden that the earlier preferred status did not meet. Supporting precedent: [Anthropic's patterns guidance](https://www.anthropic.com/research/building-effective-agents), sections on simplest solutions/framework abstraction (older pattern guidance with a tooling-age disclaimer), and [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence), which documents checkpoint/storage configuration and retention costs. Neither source establishes Battery-specific latency or superiority. ˢʳᶜ

Proposed decision rule (mine): retain the same required approvals, identities, failure visibility and recovery behavior in both candidates; prefer C only if its concrete reuse reduces total custom logic, verification/debugging and maintenance burden within accepted performance limits. ⁱⁿᶠ Reason: no client-approved limits or comparative results exist. Fix: define those limits and compare identical successful, failed and resumed work when experiments are authorized; count model calls/tokens, latency, recovery behavior and operating burden rather than line count alone.

Pre-mortem of deferring C: fails if A quietly becomes a bespoke workflow framework → guard by comparing its actual transition/recovery implementation with C before broadening it. Fails if simplification deletes required recovery/approval handling → guard by keeping identical accepted behavior and failure cases. ⁱⁿᶠ Reason: neither implementation exists here. Fix: review the bounded contract and its smallest complete realizations; do not adopt A merely because it is called thin.

## Source key

- **N:** [Claude Code hooks](https://code.claude.com/docs/en/hooks), start/resume, blocking decisions and failure behavior; [Codex App Server](https://learn.chatgpt.com/docs/app-server), lifecycle, event streams and interrupt. These are host interfaces, not proof of a working cross-host supervisor. Relevant sections reopened. ˢʳᶜ
- **M:** [Microsoft Harness](https://learn.microsoft.com/en-us/agent-framework/concepts/harness), composition; [Background agents](https://learn.microsoft.com/en-us/agent-framework/agents/background-agents), runtime/approval limits; [Agent Hooks](https://learn.microsoft.com/en-us/agent-framework/agents/agent-hooks), guarded boundaries. Pinned code/test findings M1–M7 in DESIGN-COVERAGE-AUDIT.md are retained rather than rerun. ˢʳᶜ
- **L:** [LangGraph checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers), durability/backend/first-checkpoint sections: SQLite backend is documented for local workflows; synchronous checkpointing waits before advancing. A crash before the first durable checkpoint can still leave no accepted-job record; the page recommends separate admission recording where required. This does not establish transactional external effects or an independently durable worker. Relevant sections opened. ˢʳᶜ
- **E:** [LangGraph fault tolerance](https://docs.langchain.com/oss/python/langgraph/fault-tolerance), retries/effects/unknown outcomes, and [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts), replay: node reexecution can repeat effects; lost acknowledgment needs reconciliation; resumed interrupt nodes rerun their earlier code. Relevant sections reopened. ˢʳᶜ
- **R:** REFERENCE-HARNESSES.md, documented session/event separation, manager-held delegation, stable effect identity, statecharts and role profiles. These are pattern precedents, not new Battery runtime findings. ˢʳᶜ

## Equal-depth candidate definitions

Every candidate below is an unapproved composition (mine), marked ⁱⁿᶠ because no local combined implementation/proof exists. Fix: turn its missing pieces into explicit contracts and compare feasibility/evidence before choosing. All retain the separately owned supervisor and Jury requirements; none grants either role client authority.

| Field | A — native hosts + thin Battery controller | B — Microsoft Python harness/workflows | C — native hosts + LangGraph lifecycle |
|---|---|---|---|
| How it works | Keep native sessions/role profiles. A small external Battery controller owns lifecycle/approval/task records and invokes verified host adapters. | MAF owns its agents/workflow sessions, file-backed checkpoints and approval/hook pipeline. Native Claude/Codex sessions, where required, need explicit adapter executors. | LangGraph owns the lifecycle/checkpoints and human-input waits. Actual Claude/Codex roles remain in native hosts reached through adapters. |
| What must be built | Host adapters, Battery transition rules, durable admission/operation state, recovery and evidence binding. Native session history does not supply all of this. | Battery approval/DoD policy, native adapters, durable-operation reconciliation and modified defaults. Background-worker persistence/child approvals need explicit handling. | Battery graph/guards, durable admission outside graph, effect reconciliation, native adapters and evidence binding. Candidate local backend: SQLite; candidate checkpoint policy: synchronous at authority boundaries. |
| Strongest case for | Retains current host facilities and directly exposes every Battery-owned rule; does not add an agent/workflow framework. | Existing assembled harness, explicit middleware boundaries, checkpoint/request machinery and inspected negative tests provide concrete reusable implementations. | Reuses a documented state/checkpoint/interrupt engine rather than rebuilding that engine while preserving native host agents. |
| Strongest case against | “Thin” can conceal a substantial custom workflow/recovery engine; every persistence/race boundary still needs design and proof. | A provider-backed MAF agent is not the same thing as supervising an existing native session. Controls cover only their configured pipeline; some defaults conflict with Battery. | Adds graph/runtime/backend configuration and replay semantics; adapters still govern native coverage. Durable graph state does not automatically recover active native work. |
| Failure guard | Explicit transition/effect contracts, admission record, unknown-outcome reconciliation and required client-visible failure path. | Override conflicting policies, verify enforcement mode/guard installation, retain worker-loss/partial-effect handling and explicit child-approval routing. | Persist intent before effects; keep effect identity stable; isolate effectful nodes; revalidate current scope/approval on resume; block dependent work on unknown outcomes. |
| Ladder to feasibility | Specify one handoff → establish native coverage → compare custom recovery burden → only then scope implementation. | Map the same handoff into MAF → identify native/outside-pipeline actions → reconcile policies → scope only supported composition. | Map the same handoff into graph states → validate admission/checkpoint/replay boundaries → establish native coverage → compare local overhead with A. |
| Source basis | N/R plus current Battery records. | M and pinned source/test audit. | N/L/E plus current Battery records. |
| Actual measurements | None for proposed Battery composition. | None for proposed Battery composition. | None for proposed Battery composition. |

## Same coverage ledger, all candidates

Legend: **Provided** = the cited framework exposes a relevant primitive, not a Battery pass. **Build** = Battery-specific contract/glue required. **Unproved** = source evidence does not establish the needed host or quality behavior. **Conflict** = an inspected default cannot be adopted unchanged.

Each cell is an interface-fit assessment (mine). ⁱⁿᶠ Reason: this is a comparison of documented components against unimplemented Battery contracts, not observed combined behavior. Fix: retain per-row closure obligations from DESIGN-COVERAGE-AUDIT.md and obtain the missing decisions/proofs; do not total these categories as scores.

| Requirement / boundary | A | B | C |
|---|---|---|---|
| Interview-derived DoDs and phase approvals | Build: authoritative current approval/phase guard | Provided requests; Conflict: prompt/mode defaults; Build binding | Provided interrupt; Build current-scope approval binding |
| Both Claude and Codex | Native surfaces retained; mediation Unproved | Provider agents provided; native session control Unproved | Native surfaces retained; mediation Unproved |
| Orchestrator keeps overall scope | Native orchestration; Build task/handback contract | Provided managers/agents; Build Battery contract | Build graph/task contract; native orchestrator retains role |
| Separate supervisor / independence | Build role/session separation and review ownership | Build separation; manager is not independent review | Build separation; graph is not a reviewer |
| Supervisor attachment / lost contact | Build attachment/readiness/reconnect contract | Build native attachment; background task metadata insufficient | Build native attachment; checkpoint is not supervision |
| Jury route by complexity | Build client-approved router | Build client-approved router | Build client-approved conditional routes |
| Per-partition resource fit | Build scoring/calibration; native resource controls | Provided model configuration; Build scoring/calibration | Native resource controls; Build scoring/calibration |
| Role-specific context and skills | Provided native profiles; Build loading checks | Provided context providers; Build shared-core/loading checks | Native profiles; Build task packet/loading checks |
| Child approval / panic button | Build durable request/delivery/response route | Provided request primitive; Build child approval relay | Provided external wait; Build child approval relay |
| Approval identity / duplicate / late replies | Build binding and reconciliation | Provided approval machinery; Build cross-host binding | Provided wait identity; Build authorization/effect binding |
| Missing/failed checker | Native blocking primitive; Build end-to-end failure route | Provided guarded failure semantics inside pipeline; outside paths Unproved | Build enforced adapter guard; graph errors alone insufficient |
| Crash after effect, before receipt | Build durable intent and effect reconciliation | Provided checkpoints; Build external-effect reconciliation | Provided checkpoints; Build external-effect reconciliation |
| Cancellation / abandoned worker | Host stop behavior Unproved; Build reconciliation | Known abandonment limit; Build confirmed termination route | Host stop behavior Unproved; graph cancellation insufficient |
| Restart / old snapshot / upgrade | Build versioned recovery contract | Provided graph validation; Build semantic/version compatibility | Provided replay/checkpoints; Build semantic/version compatibility |
| Streamed output and early side effects | Native event coverage Unproved; Build release guard | Provided buffering inside guarded pipeline; hosted effects excluded | Build native event/release guard; graph controls only its nodes |
| Deadlock / livelock / exhausted budget | Build bounded recovery and non-success dispositions | Provided caps/stall mechanisms; Build non-success disposition | Provided timeouts/handlers; Build bounds and non-success disposition |
| Plausible wrong answer / weak DoDs | Unproved semantic checks; client criteria required | Unproved semantic checks; model judge is insufficient | Unproved semantic checks; graph validity is insufficient |
| Control tampering / untrusted evidence | Build trust/permissions boundary; native isolation to verify | Hook contract cooperative; Build trust/isolation boundary | Graph cooperative; Build trust/isolation boundary |
| Logging / privacy / retention / learning | Native logs + Build canonical record/access/triage policy | Provided history/telemetry; Build canonical policy | Provided checkpoint history; Build canonical policy |
| Performance / redundant review | Unmeasured; Build single-owner review routing | Unmeasured; avoid duplicate orchestration/review | Unmeasured; separate graph bookkeeping from model judgments |

## Mechanism recommendations — what to borrow and what to keep Battery-specific

These are proposals (mine), not adopted policy. ⁱⁿᶠ Reason: no one source establishes the combined host compatibility, approved authority or performance of this composition. Fix: retain the stated proof boundary for every mechanism and obtain applicable client decisions before adoption.

| Mechanism | Borrow from | Concrete Battery adaptation / failure guard | Required proof or remaining decision |
|---|---|---|---|
| Durable session identity | R1, N | Stable work/session/execution identities; original decision/evidence references survive refreshed agents. | Map actual IDs and access to current records; do not assume a chat summary is the complete record. |
| Admission before dispatch | L/E, R9 | Record accepted task intent before invoking external work; distinguish never-admitted from admitted-but-unacknowledged. | Crash before/after admission and before/after external acceptance; storage authority not selected. |
| Lifecycle/phase guard | R11, M2/M5 | Allow only defined transitions with current applicable approvals; model-selected mode is not authority. | Complete allowed/forbidden transition table; client defines acceptance/approval conditions. |
| Role context assembly | R3, M1 | Mandatory Battery core + relevant role guidance + bounded task/evidence packet. | Verify effective instructions/skills/permissions and missing/stale-context behavior per host. |
| Supervisor binding | N, M3, R8 | Bind distinct supervisor to working session and current scope; acknowledgment must match the intended binding. | Supervisor owner proves event coverage, intervention, unavailable/reconnect behavior. |
| Delegation and evidence handback | R2/R5/R6, M3 | Orchestrator retains scope; each piece has owner/dependencies/point estimate/basis and returned evidence. | Point scale unresolved; integration and lost/late handback protocol required. |
| Approval identity | M5/M7, R9 | Decision refers to exact current action/scope; duplicates/changed input/late replies receive explicit treatment. | Native-host authorization binding and authoritative response source remain unproved. |
| Effect reconciliation | E/R9, M7 | Operation identity persists across resume; inspect actual outcome after lost response before repeating or compensating. | Each external operation needs a real deduplication or inspection capability; an ID alone is insufficient. |
| Guard failure handling | M6, N | Distinguish denied work from broken enforcement; unknown verdict does not release affected work. | Verify exact hook version/configuration and escape/report path, including broken notifier. |
| Cancellation disposition | M3 | A stop request and bounded wait do not count as confirmed termination; do not allow an overlapping replacement to mutate the same work. | Actual process/tool termination or containment proof; policies from component owner. |
| Verdict-before-output release | M6/R5 | Gate protected outward results at a real release boundary; keep evidence metadata without silently exposing rejected payloads. | Inventory native streams, hosted tools and all bypass paths; not established by buffering graph events. |
| Completion and review | M4, existing DoDs | Separate runtime terminal state, verified outcome and Jackson's acceptance; assign each review judgment once. | Finish DoDs/review ownership; preserve independent re-review for supervisor-authored work. |

## Joined-up boundary sketch for candidate C

This sketch is a research proposal (mine). ⁱⁿᶠ Reason: the graph, storage boundary and host adapters are not implemented/approved. Fix: inspect this flow alongside the required source contracts before any implementation plan.

```mermaid
flowchart TB
    J["Jackson: interview, DoDs and required approvals"]
    D["Canonical requirements and current decisions"]
    I["Durable admission / operation intent"]
    G["Battery lifecycle graph<br/>Current phase, dependencies and applicable gates"]
    A["Native-host adapters<br/>Coverage and stop behavior UNPROVED"]
    W["Claude / Codex orchestrator and helpers"]
    S["Distinct supervisor<br/>Own session and proof contract"]
    Q["Jury<br/>Own protocol and proof contract"]
    E["Evidence, failures and pending decisions"]
    J --> D
    D --> G
    I --> G
    G -->|authorized applicable step| A
    A --> W
    W -->|observed results| A
    A --> E
    E --> G
    S -. "judgment / intervention through verified host boundary" .-> A
    G -. "request supervision / help" .-> S
    S -. "escalation boundary to confirm" .-> Q
    Q -->|advice and dissent, not user permission| E
    G -->|verified result and remaining gaps| J
```

The graph never substitutes its own state for host evidence. A native action that bypasses the adapter/guard remains uncovered; this must block a claim of complete mediation, not be hidden by the diagram. Source: N, M6 and the open host-coverage ledger. ˢʳᶜ

## Same boundary, concrete branching comparison

Working-session → supervisor attachment is the bounded comparison case. It does not specify supervisor judgment internals or Jury procedure.

| Condition/event | Required candidate handling under the current fail-closed/evidence rules | A / B / C implementation obligation |
|---|---|---|
| Intent not durably recorded | Do not claim the request accepted or dispatch dependent work. | A: controller record; B: admission outside an uncommitted workflow; C: admission outside initial graph checkpoint. |
| Matching live binding already exists | Inspect current identity/scope and applicable readiness; avoid a second supervisor start. | All: host adapter and binding reconciliation; no generic framework establishes it. |
| Previous launch outcome unknown | Retain unknown state; query actual status before retry/replacement. | All: durable operation identity plus real host query/inspection. |
| No prior launch and prerequisites met | Dispatch one intended launch, retain its identity and await matching acknowledgment. | All: an external effect; framework retry configuration cannot substitute for effect safety. |
| Reply has wrong session/execution/scope | Do not mark supervisor ready; preserve mismatch for correction. | All: validate binding and current authority in application code. |
| Launch fails or acknowledgment never arrives | Hold work depending on supervision; preserve failure/unknown and report it. | A: state/timeout logic; B: workflow/request handling; C: graph timeout/error route. Exact bounds remain undecided. |
| Contact lost after readiness | Invalidate affected readiness and preserve task state; do not infer continued coverage. | All: supervisor owner's loss/intervention contract and adapter events. |
| Client changes scope or withdraws permission | Revalidate dependent readiness/approval before further affected actions. | All: versioned authority record and actor-facing stop/hold route. |
| Cancellation requested but not confirmed | Preserve active/unknown effect; reconcile before overlapping replacement work. | All: native stop/containment evidence; B's bounded release is insufficient. |
| Report delivery fails | Keep observable pending/failure state and a client-reachable recovery path; no silent success. | All: actual independent reporting path remains to specify/verify. |
| Event does not match a defined transition | Preserve evidence, reject advancement of affected work and surface the unmatched event. | All: catch-all disposition plus reviewed transition coverage; not a claim every host path reaches this handler. |

This is a candidate protocol boundary, not a completed or client-approved DoD set. ⁱⁿᶠ Reason: actual host surface, timing bounds, reporting route and component interface decisions remain unresolved. Fix: confirm residual choices after capability inspection and use the authorized independent-review route before readiness claims.

## Pre-mortem of the preferred candidate

- Fails if the graph becomes a second LLM orchestrator competing with the working orchestrator → guard by keeping lifecycle bookkeeping/authorization in deterministic code and substantive planning with the assigned orchestrator. ⁱⁿᶠ Reason: role allocation is not implemented. Fix: trace who can plan, dispatch, judge and approve in each transition before coding.
- Fails if checkpoint recovery is mistaken for exactly-once effects or live-worker recovery → guard with admission/effect records and native outcome reconciliation. ⁱⁿᶠ Reason: source explicitly leaves external effects to the application. Fix: challenge crash windows and delayed replies for the same bounded handoff.
- Fails if framework integration costs more than it removes → guard by comparing C against A on identical requirements and total work/cost, including recovery/review. ⁱⁿᶠ Reason: no calibrated local measurements exist. Fix: keep C provisional and choose A if evidence does not justify the dependency.
- Fails if Microsoft control semantics are copied onto hooks with weaker host guarantees → guard by treating M6 as a contract reference, not a plug-in claim for native hosts. ⁱⁿᶠ Reason: native adapters and complete action coverage are unproved. Fix: reject unsupported routes or revise scope with Jackson before implementation approval.

## Remaining decision boundary

Document checks executed after saving: all 20 ledger labels matched in order without duplicates, each row had all three candidate cells, local Markdown file targets existed, fenced blocks were balanced and SPEC remained below 500 lines (474). Receipt: work/comparison-check-receipt.json. These checks do not validate source truth, rendered diagrams, runtime behavior or independent review. Source: executed Python check and saved receipt, 2026-11-11. ˢʳᶜ

This comparison resolves the previously missing cross-candidate documentation exercise. It does not select a production dependency, close the ledger, establish a supported native host surface or satisfy independent review. Source: current saved comparison and open approvals/evidence. ˢʳᶜ

Next factual dependency: identify the exact Claude/Codex surfaces and establish whether their required action/approval/stop paths can be mediated. The Claude Code versus ordinary desktop/web question is already pending; no answer is inferred here. Supervisor/Jury owners retain their internal protocol work. Source: prior unanswered host question, current scope and coverage audit. ˢʳᶜ
