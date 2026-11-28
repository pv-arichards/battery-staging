# Battery reference harnesses and recovery patterns

Research date: 2026-11-11. Primary documentation and selected source-code inspection. This is a reusable-pattern comparison, not an approved architecture, exhaustive ecosystem survey, runtime trial or independent review. Source: actual reads and calls retained in this chat; source/code scopes below. ˢʳᶜ

Follow-up: [DESIGN-COVERAGE-AUDIT.md](DESIGN-COVERAGE-AUDIT.md) adds the Microsoft harness, Magentic, Agent Hooks, pinned implementation/test-body inspection and an open coverage ledger. The initial comparison omitted Microsoft and did not establish complete gap coverage. Source: follow-up research and exact client challenge. ˢʳᶜ

## Client correction and assignment

Selected earlier sentence: “That is the working approach I propose.”

Jackson's exact correction/request:

> this doesnt say how. your "inf" is only acceptable if you have a reason you cant turn it to "src" -> always. this will eventually be a hook. Are there existing examples of harnesses, paradigms, models that you can research in order to fill in the gaps so that we're not sitting here reinventing the wheel? Because a lot of these nuances require a lot of expertise that neither you nor I have. Therefore, pull from everywhere and find the best examples from which to cherry-pick to make this the perfect design, quote-unquote.

Required handling: research before relying on an inference. If a claim still cannot be established, give the specific reason beside ⁱⁿᶠ and a concrete next action. The annotation rule is intended for an eventual hook; no hook is implemented or activated by this research. Source: exact correction and existing scope/implementation holds. ˢʳᶜ

## Reference set — documented mechanics, not Battery results

### R1. Anthropic Managed Agents — separate durable state from replaceable agents

[Scaling Managed Agents](https://www.anthropic.com/research/managed-agents), “Decouple the brain from the hands” and “The session is not Claude's context window”: separates session event history, agent harness and execution environment. It describes replacing a failed harness using the external session record and retrieving historical events rather than relying only on compacted context. It also cautions that model-specific harness workarounds can become obsolete. Source sections opened. ˢʳᶜ

Relevant Battery gap: restart/succession and role-context isolation. This is a design precedent; its hosted service is not evidence of a local Claude/Codex integration. No vendor performance percentage is adopted as Battery's expected saving.

### R2. Anthropic orchestration and research — delegation contracts and proportional effort

[Building effective agents](https://www.anthropic.com/research/building-effective-agents), workflows versus agents, routing and orchestrator-workers: distinguishes programmed paths from model-directed decisions and describes decomposition/delegation/synthesis. It recommends simplicity and adding complexity for demonstrated benefit. Its tooling notice says the landscape has changed; treat it as pattern guidance, not a current API manual. ˢʳᶜ

[Multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system), architecture/prompting sections: delegation includes objective, output format, source/tool guidance and boundaries; effort is scaled to complexity. It reports coordination/cost costs and warns that tightly dependent work is a poorer parallel fit. Those are its research-system observations; its agent counts, token ratios, models and benchmark gains are not Battery policy or measurements. Relevant sections opened. ˢʳᶜ

### R3. Native Claude Code and Codex agent profiles — role-specific contexts

[Claude Code subagents](https://code.claude.com/docs/en/sub-agents), startup context/frontmatter/skills: supports focused prompts, tools and skills. Non-fork subagents start without parent conversation history; inherited project instructions depend on agent type/settings. Skill preloading alone does not restrict all skill access. These distinctions matter when ensuring shared Battery rules actually reach a role. Relevant sections opened. ˢʳᶜ

[Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), custom agents/schema: configurable instructions, model/effort and selected capability/skill restrictions. Custom agents inherit parent permissions/provider/MCP; a role prompt is not a separate permission sandbox. This documentation does not prove this session exposes every configuration route. Relevant sections opened. ˢʳᶜ

### R4. Native lifecycle interfaces — startup is distinct from enforcement

[Claude Code hooks](https://code.claude.com/docs/en/hooks), SessionStart, timeouts and failure blocking: start/resume events and tool gates exist. A timed-out PreToolUse hook can allow the normal permission flow to continue; documented command/HTTP `onFailure: "block"` requires the stated supported version. A background process's later denial does not retroactively block the action. Relevant sections opened; installed-version behavior not tested. ˢʳᶜ

[Codex App Server](https://learn.chatgpt.com/docs/app-server), lifecycle/API overview: initialization, thread start/resume, turn start, event streams and interruption are documented. This supplies a candidate Codex integration surface, not proof of monitoring or stopping a separate Claude session. Relevant sections opened. ˢʳᶜ

### R5. OpenAI Agents SDK — preserve the manager and locate each guard precisely

[Agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/), core patterns: agents-as-tools lets a manager retain the user-facing conversation; handoffs transfer active control to a specialist. These are distinct, inspectable delegation patterns. ˢʳᶜ

[Guardrails](https://openai.github.io/openai-agents-python/guardrails/), workflow boundaries/execution modes: initial-input checks and final-output checks have different coverage from tool checks. Parallel input checking may overlap agent/tool execution; blocking checking runs first. A final-output rejection cannot be assumed to undo tools already executed. Relevant sections opened. ˢʳᶜ

This SDK is an example implementation, not a required dependency. Its guardrail placement illustrates why a box labeled “review” cannot establish all-action coverage.

### R6. OpenHands SDK — concrete role, approval and persistence examples

Inspected the public [SDK README](https://github.com/OpenHands/software-agent-sdk/blob/main/README.md), example directory and these complete source files through the GitHub connector:

| Example read | Mechanic visible in source | Limit visible in source |
|---|---|---|
| [25_agent_delegation.py](https://github.com/OpenHands/software-agent-sdk/blob/main/examples/01_standalone_sdk/25_agent_delegation.py) | Registered specialist factories with separate skills/prompts, a manager task tool, concurrency control and consolidated handback. | Example asks specialists to rely on internal knowledge; that instruction conflicts with Battery's source rules. It reuses one LLM configuration, not calibrated per-task resource assignment. ˢʳᶜ |
| [10_persistence.py](https://github.com/OpenHands/software-agent-sdk/blob/main/examples/01_standalone_sdk/10_persistence.py) | Restores a conversation using its identifier and persistence directory; collects event callbacks. | This example does not prove exactly-once external changes or independently checked work completion. ˢʳᶜ |
| [04_confirmation_mode_example.py](https://github.com/OpenHands/software-agent-sdk/blob/main/examples/01_standalone_sdk/04_confirmation_mode_example.py) | Explicit waiting-for-confirmation state, pending-action inspection, rejection and resumed loop; missing console input rejects. | It deliberately demonstrates switching confirmation off; its loop is not Battery's complete cancellation/error/deadlock protocol. ˢʳᶜ |

Reviewed Git blob SHAs respectively: `cc2a5ef4e6d5f90ef0483598ceab721456318f3a`, `32da4e3efffb767198bad8feb28559d6b8d500be`, `9bd15b1cc88a7abc1c74ac1456dee0f88ca6eabc`. Read receipts and code snapshots are in `work/reference-code-receipts.json`. Source inspection only; none of these examples was executed. ˢʳᶜ

### R7. LangGraph — persisted pauses, replay and explicit recovery

[Persistence](https://docs.langchain.com/oss/python/langgraph/persistence): distinguishes thread checkpoints from cross-thread stores; RAM-only saving does not survive process restart. [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts), pause/resume and resumption rules: stable thread identity and a checkpointer support pausing for external input; a resumed node starts again, including code before the interrupt. Relevant sections opened. ˢʳᶜ

[Fault tolerance](https://docs.langchain.com/oss/python/langgraph/fault-tolerance), introduction and retry boundaries: retries rerun a node; handlers follow exhausted retries; external side effects are outside graph-write rollback. It requires application-side duplicate protection and treats lost acknowledgment as unknown, with status reconciliation before continuing. These mechanisms have documented version requirements; no library is selected/installed here. Relevant sections opened. ˢʳᶜ

### R8. Temporal — distinguish waiting, running and silent worker failure

[Detecting Activity failures](https://docs.temporal.io/encyclopedia/detecting-activity-failures), timeout and heartbeat sections: distinguishes time queued, one execution attempt, total execution time and missing progress signals. Long-running activity heartbeats can preserve progress; cancellation delivery depends on heartbeats and can be delayed by throttling. A live process or a progress ping is not evidence that Jackson's DoDs are met. Relevant sections opened. ˢʳᶜ

Temporal provides concrete recovery semantics to study; choosing its service/runtime for a laptop harness would require a separate overhead/deployment decision.

### R9. AWS Builders' Library — safe retries preserve intent

[Making retries safe](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/), client identity/semantic equivalence/late requests/changed parameters: stable caller-supplied operation identity distinguishes retries from new work. It discusses lost responses, retaining prior intent and rejecting mismatched parameters. Its implementation depends on recording and applying effects consistently; adding a request ID alone is not a sufficient recovery design. Relevant sections opened. ˢʳᶜ

### R10. Kubernetes controllers — desired state, observed state and reconciliation

[Controllers](https://kubernetes.io/docs/concepts/architecture/controller/), controller pattern/direct control: controllers observe current state, compare it with declared desired state and act/report through defined interfaces. Different controllers own different concerns. Relevant sections opened. ˢʳᶜ

This is a control-pattern reference, not a recommendation to install Kubernetes. Battery must also respect client approval, evidence freshness and bounded action; a reconciliation loop is not authority for continuous model calls or automatic retries.

### R11. W3C SCXML — explicit state and error transitions

[SCXML Recommendation](https://www.w3.org/TR/scxml/), legal states/events/errors/conditional expressions: defines hierarchical state configurations, guarded transitions and execution/communication error events. Error events without matching transitions can be ignored; a parent error transition can handle otherwise unhandled child errors. Relevant normative sections opened. ˢʳᶜ

This supplies precise semantics to borrow when writing Battery's branch table; selecting XML or a particular interpreter is a separate choice. A statechart is not proof that all real-world events were modeled.

### R12. SWE-agent and mini-SWE-agent — test abstractions against simpler baselines

[SWE-agent agent interface](https://swe-agent.com/latest/background/aci/): documents edit-time syntax checks, concise tool feedback and bounded file views. The current page marks SWE-agent maintenance-only and points to mini-SWE-agent. [Mini FAQ](https://mini-swe-agent.com/latest/faq/): describes a simpler loop with independent subprocess actions and linear history. Those design differences are useful comparisons; benchmark claims were not independently verified or transferred to Battery. Pages opened. ˢʳᶜ

## How these references fill Battery's five areas

The following are research recommendations (mine), not client-selected designs. Every row remains ⁱⁿᶠ because the cited systems establish precedents, while no Battery integration experiment yet establishes compatibility, cost or complete behavior. Fix for that shared limitation: turn the candidate into an explicit interface/branch contract, obtain applicable decisions and demonstrate it under authorized tests.

| Battery area | Candidate to borrow | Specific unresolved decision/proof |
|---|---|---|
| Interview/grilling | Persist the exact requirement/approval and pause state; R7's resumable human input plus R1's external session history. | Bind approval to the actual artifact/scope; prove changed requirements invalidate affected readiness without losing prior decisions. |
| Orchestration | R2's bounded delegation contract, R5's manager-retains-control pattern and R6's specialist factories/handbacks. | Define ownership, dependency handling, integrated proof and late/partial-result treatment; avoid self-certification. |
| Supervisor attachment | R4's native event/control surfaces; R8's progress/loss semantics; R10's desired-versus-observed comparison. | Actual Claude surface, launch/attach identity, event coverage, interruption authority, loss detection and resumption remain to prove with the supervisor owner. |
| Partitioning/points/resources | R2's complexity-sensitive effort allocation and R3's supported role/model controls. | No inspected source supplies a validated Battery points-to-model formula. Define scoring and calibrate task outcomes/costs before setting cutoffs; keep consequence and uncertainty visible. |
| Role-specific context | R3's native profiles, R6's focused skills and R1's durable record outside the working context. | Verify effective inherited instructions/permissions and retrieval of original evidence; a smaller prompt must not omit binding rules. |

## Concrete failure branches to carry into the blueprint

These are candidate application rules, not approved new DoDs. ⁱⁿᶠ Reason: the source mechanics are documented, but Battery's exact release/recovery policy has not been fully interviewed or tested. Fix: reconcile them with existing fail-closed, review and client-authority rules; confirm only residual decisions and later test the selected behavior.

| Event | Candidate branch / boundary | Precedent |
|---|---|---|
| Supervisor launch never acknowledged | Record attachment as unknown/pending; do not claim active supervision; reconcile before another launch. | R4, R8, R9 |
| Duplicate start event after resume | Resolve the intended session/supervisor pair and existing operation before creating more work. | R7, R9 |
| Supervisor loses contact during a task | Preserve task state; hold work requiring unavailable supervision; report the affected coverage. | R8, R10 |
| Approval arrives for an older scope | Keep it as historical evidence; require current-scope disposition before dependent advancement. | R1, R7, R9 |
| Worker completes a change but the handback is lost | Inspect current artifacts/operation state; do not blindly repeat the change. | R6, R7, R9 |
| Hook crashes, is missing or times out | Enforce the selected host's actual failure behavior; demonstrate a denied affected action and a working report path. | R4 |
| Error handler itself fails | Preserve an observable terminal/pending record and client-reachable reporting path; do not mark done. | R7, R11; exact fallback still to specify |
| Default framework check covers only the beginning/end | Locate required tool/phase boundaries explicitly; no assumed all-action coverage. | R4, R5 |
| Parallel workers touch dependent state | Serialize or assign one owner for that state; merge only under defined conflict handling. | R2, R6, R11 |
| Resume reruns the preapproval portion | Keep effect identity stable; reconcile existing effects before executing again. | R7, R9 |
| Role loads without a required skill/rule | Treat its task as unready; report the missing context rather than accept an inherited-profile assumption. | R3 |
| Agent returns plausible but wrong evidence | Check decisive sources/expected outcomes against the client-approved contract; runtime success alone is insufficient. | Existing Battery evidence/DoD requirements; these references do not solve semantic correctness |

## Selection recommendation and pre-mortem

Recommendation (mine): retain existing Claude/Codex hosts and Battery component work; study native profiles for role configuration, manager/specialist examples for delegation, explicit state transitions for lifecycle and recovery, and durable records separate from temporary agent context. Evaluate a workflow runtime only if existing host facilities cannot meet the accepted contract. ⁱⁿᶠ Reason: no head-to-head local integration/cost evidence supports selecting a whole framework now. Fix: compare the same bounded handoff against the accepted requirements and current host capabilities before dependency selection.

- Fails if cherry-picked parts disagree about ownership, retries or approval → guard with one joined-up interface/state contract and explicit reconciliation of incompatible defaults. ⁱⁿᶠ Reason: their combined Battery behavior is untested. Fix: model and later exercise a crash between each pair of steps.
- Fails if every useful idea becomes another service/check → guard by attaching each addition to a requirement and comparing it with the existing simpler route. ⁱⁿᶠ Reason: marginal benefit/overhead is unmeasured here. Fix: retain additions only after relevant correct-work/failure cases and total-cost evaluation.
- Fails if precedent is mistaken for local proof → guard by separating documented mechanics, selected policy and demonstrated behavior in every record. ⁱⁿᶠ Reason: none of these systems was integrated or executed here. Fix: require actual revision-linked receipts before runtime claims.

## Annotation hook: requirement versus possible implementation

Jackson requires an explicit reason that a claim cannot be established as sourced before using ⁱⁿᶠ. This applies now; eventual automation does not postpone it. Source: exact correction above. ˢʳᶜ

A future mechanical check could require a reason, research reference and next action alongside each inference. That alone cannot establish that the research was adequate or the citation supports the claim. ⁱⁿᶠ Reason: neither this hook nor a semantic source-support checker has been implemented or evaluated. Fix: specify both missing-metadata cases and false-support cases, then use the approved review route; do not call syntax compliance factual verification.

## Evidence and workflow limits

- Read scopes are the named sections and three complete OpenHands source examples. Search snippets and unopened sources are not used as findings. Whole repositories and all linked research papers were not read or tested. Source: current tool record. ˢʳᶜ
- Initial OpenHands delegation-guide URL returned 404. Repository inventory located the three actual examples above; claims rely on those opened sources. LangGraph's older durable-execution URL redirected to persistence; actual fault-tolerance and interrupt pages were opened separately. Source: retrieval record. ˢʳᶜ
- Research skill was read; its “Spin up a background agent” step was not performed. Battery requires Sonnet/Haiku helpers; the available collaboration route exposes GPT models and no exception for this artifact. Source: [research skill](/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/global/.agents/skills/research/SKILL.md), Battery AGENTS and tool schema. This work is direct source research, not a completed delegated-research workflow or independent review. ˢʳᶜ
- No framework, hook, provider, model roster, installation, runtime experiment or implementation plan was selected/activated. Formal independent review and client approval remain outstanding. Source: current action/approval record. ˢʳᶜ

Next bounded documentation work: map each proposed handoff to its selected precedent, exact local requirements, incompatible defaults, failure branches and remaining host proof; keep supervisor and Jury internals with their owners. This comparison gives concrete source material for that work without certifying the combined design. Source: current research assignment and existing ownership boundaries. ˢʳᶜ
