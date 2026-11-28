# Battery — deeper reference and design coverage audit

2026-11-11. Research/requirements artifact. No complete-design, independent-review, framework-selection or runtime-pass claim. Source: current action and approval record. ˢʳᶜ

## Exact client challenge

> Do these cover all of the gaps? Does this make this as close to airtight as you can foreseeably verify, outside of actual testing, as possible? Microsoft also has harness examples. Did you truly look to ensure that we have the best of all worlds you could find? Have you looked deeply?

Answer to the prior research's completeness: no. It omitted Microsoft and provided scoped documentation review plus three complete OpenHands examples, not a full requirement-to-design closure audit. Source: REFERENCE-HARNESSES.md, Evidence and workflow limits, and this turn's additional reads. ˢʳᶜ

## What this deeper pass actually inspected

- Microsoft Agent Framework README, current harness documentation, human-input/checkpoint documentation, Magentic, bounded looping, background-agent behavior, Agent Hooks and Durable Task pattern guidance. Named sections supporting findings below were read; this is not a full Microsoft ecosystem audit. ˢʳᶜ
- Pinned Microsoft repository revision: [`22b5e752ba71be3421391ccab4a92631f030aacb`](https://github.com/microsoft/agent-framework/tree/22b5e752ba71be3421391ccab4a92631f030aacb). Downloaded twelve implementation/test files, verified their bytes against Git blob IDs, and inspected the functions/test bodies identified below. Downloading is not a claim to have read every file in full. Manifest: `work/microsoft-source-manifest.json`. ˢʳᶜ
- Read the complete checkpoint-validation test file and selected complete test bodies for approval identity, duplicate decisions, removed tools, stale worker snapshots, bounded cancellation, Magentic limits and hook failures. These use controlled/stub clients. None was executed here. Source: retained source snapshots and read receipts. ˢʳᶜ
- Read three complete design records: chat-history persistence consistency (accepted), .NET hook enforcement (proposed) and unanswered .NET approvals (proposed). A proposed decision record is design evidence, not a shipped-capability claim. Source: opened pinned ADRs, linked below. ˢʳᶜ
- Refreshed the latest two turns of each related session. Supervisor is reconciling its approved supplementary review findings; Jury is still interviewing enforcement/coverage decisions. Their independent work does not approve this harness blueprint or transfer their permissions. Source: current read_thread results for the two named sessions. ˢʳᶜ

## Microsoft findings that materially change the reference set

### M1. An assembled harness reference exists

[Microsoft Agent Harness](https://learn.microsoft.com/en-us/agent-framework/concepts/harness), Architecture/capability matrix/composition: composes model/tool execution, per-call history, context providers, plan/execute modes, todos, approvals, telemetry and optional child agents/looping. Language support/defaults differ; several capabilities remain experimental. This is a direct harness comparator, beyond a generic multi-agent library. ˢʳᶜ

Pinned source inspected: [`_harness/_agent.py`](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/core/agent_framework/_harness/_agent.py), provider assembly, factory options and middleware assembly. Python skills/background agents are opt-in; mode/todo providers and approval coordination have factory defaults. Configuration presence does not establish Battery-approved behavior. ˢʳᶜ

### M2. Plan mode has an important authority boundary

Pinned [`_mode.py`](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/core/agent_framework/_harness/_mode.py), default mode instructions and `AgentModeProvider.before_run`: the supplied instructions ask for client approval, while the injected `mode_set` tool is marked `never_require` and calls the setter. Execute-mode instructions tell the agent to choose a reasonable option when ambiguity appears. Those instructions conflict with Battery's unresolved-client-decision rule. These observations do not assert that every other framework permission check is bypassed. ˢʳᶜ

Candidate Battery guard: phase advancement should be checked against an authoritative current approval record, not inferred from a model selecting execute mode. ⁱⁿᶠ Reason: Battery's phase/approval interface has not been selected or demonstrated. Fix: specify the external approval binding and test missing, stale and forged approval paths after approval of the design.

### M3. Background-task metadata is not durable worker execution

[Background Agents](https://learn.microsoft.com/en-us/agent-framework/agents/background-agents), task lifecycle/release: in-process execution handles and child sessions can be lost across restart; results are text and child structured approval requests are not proxied through the parent. Wait timeout leaves work running. Host release can stop waiting for cancellation without terminating every child. ˢʳᶜ

Pinned [`_background_agents.py`](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/core/agent_framework/_harness/_background_agents.py), `_finalize_task`, `_refresh_task_state`, `release_session`, `_drain_runtime`: observed separate execution identity, LOST handling and bounded abandonment. Selected [test bodies](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/core/tests/core/test_harness_background_agents.py) assert stale snapshots cannot receive a later continuation's result, stale continuation is rejected, and release returns even when a task repeatedly suppresses cancellation. Test intent inspected, not passed here. ˢʳᶜ

Candidate guard: distinguish requested cancellation, acknowledged cancellation, unknown outcome and confirmed termination; retain old execution identity so late work cannot impersonate a replacement. ⁱⁿᶠ Reason: the actual Claude/Codex worker-stop mechanisms remain unproved. Fix: define the host-specific stop/containment contract with its owner before permitting replacement or retry.

### M4. Completion and bounded stopping are different

[Magentic](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic), manager/plan-review sections: progress-aware coordination and plan review exist; Python plan review defaults off, unlike the documented .NET default. Documentation warns against sharing a stateful manager across interleaved workflows and explicitly qualifies performance outside the original Magentic-One setup. ˢʳᶜ

Pinned [`_magentic.py`](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/orchestrations/agent_framework_orchestrations/_magentic.py), inner-loop and limit handling: manager progress can lead to final-answer preparation; exceeded limits produce a termination output. Selected [tests](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/orchestrations/tests/test_magentic.py) assert checkpoint participant mismatch rejection and termination at reset limits. Pinned [`_loop.py`](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/core/agent_framework/_harness/_loop.py), `_evaluate_stop`, checks its cap before its continuation predicate. This proves the inspected branch exists, not that Battery's task meets DoDs. ˢʳᶜ

Candidate guard: retain distinct completed/failed/held/cancelled/unknown dispositions, with independently checked DoD evidence before accepted completion. ⁱⁿᶠ Reason: Battery's exact state vocabulary/DoDs remain unapproved. Fix: reconcile with current records and confirm residual distinctions; do not equate a terminal event with success.

### M5. Approval plumbing supplies useful negative examples

Pinned [`_tool_approval.py`](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/core/agent_framework/_harness/_tool_approval.py), `process`/`_handle_inbound_approval_response`, uses session state and binds responses before creating standing rules. Selected complete [approval tests](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/core/tests/core/test_harness_tool_approval.py) assert fabricated standing approval does not grant later access, a removed tool is not executed by fallback, and a conflicting duplicate decision does not replace the first one. These are source/test assertions, not locally verified runtime results. ˢʳᶜ

The proposed [.NET unanswered-approval ADR](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/docs/decisions/0049-dotnet-unanswered-tool-approvals.md) distinguishes missing answers, replay and late approvals, while expressly retaining partial-success/repeated-execution risks. It is not a complete transaction/recovery guarantee. ˢʳᶜ

### M6. Policy hooks have stronger enforcement semantics—and explicit limits

[Agent Hooks](https://learn.microsoft.com/en-us/agent-framework/agents/agent-hooks), enforcement/current limitations: coordinated agent/model/function interception, blocked failing checks, buffered output and verdict-gated persistence are documented. Hosted provider tools cannot be stopped before execution at the local function seam; outer middleware and paths outside the guarded pipeline are not covered. Python support is experimental. This is not documented as a universal Claude Code/Codex supervisor. ˢʳᶜ

Pinned [`_agent_hooks.py`](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/core/agent_framework/_agent_hooks.py), function middleware block/halt/dispatch and agent middleware persistence gates: inspected enforcement-layer failures separately from ordinary tool failures. Five complete [hook test bodies](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/core/tests/core/test_agent_hooks.py) assert indivisible installation, no streamed output after denial, interceptor-crash halt, explicit evaluate-only nonblocking behavior and enforcement-codec failure halt. None was run here. ˢʳᶜ

[Agent Hooks specification](https://responsibleai.github.io/agent-hooks/spec/), trust model/host obligations, explicitly excludes complete mediation and sandboxing; its [FAQ](https://responsibleai.github.io/agent-hooks/faq/) says conformance concerns contract plumbing, not policy quality or bypass paths. These are primary contract limitations, not reasons to claim all routes protected. ˢʳᶜ

### M7. Checkpoint compatibility and partial persistence require policy

[Checkpoints](https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints), creation/resume: pending work is saved at defined boundaries and reconstruction requires compatible identities/graph structure. [Human input](https://learn.microsoft.com/en-us/agent-framework/workflows/human-in-the-loop), checkpoint requests: restoring can re-emit pending requests. ˢʳᶜ

The complete pinned [checkpoint-validation test file](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/python/packages/core/tests/workflow/test_checkpoint_validation.py) asserts acceptance of matching graphs and rejection of changed parent/subworkflow graphs. The accepted [history-persistence ADR](https://github.com/microsoft/agent-framework/blob/22b5e752ba71be3421391ccab4a92631f030aacb/docs/decisions/0022-chat-history-persistence-consistency.md) records a tradeoff between intermediate recovery and incomplete call/result history after a failed run. Graph checks do not by themselves establish compatibility of every changed prompt, tool or external effect. ˢʳᶜ

## Conflicts that prevent copying defaults wholesale

| Inspected precedent | Battery consequence / action |
|---|---|
| Microsoft mode guidance chooses a reasonable option when ambiguity arises. | Conflicts with Jackson retaining unresolved decisions. Preserve Battery's rule; do not import that prompt. Source: M2 and current client contract. ˢʳᶜ |
| Microsoft plan-review example treats empty input as approval. | Conflicts with required explicit approval; adapt the interaction rather than copy the sample. Source: Magentic plan-review code sample; Battery interview rule. ˢʳᶜ |
| Approval default differs across .NET/Python; some modes merely record verdicts. | Determine exact language/version/configuration before making an enforcement claim. Source: M4/M6. ˢʳᶜ |
| Current Microsoft overview lists Anthropic support; migration-guide table still calls it planned. | Official sources disagree. Use verified current implementation for the chosen adapter, not that table as feature authority. Source: opened overview, migration guide and current provider inventory. ˢʳᶜ |
| Proposed .NET hooks ADR discusses implementation while current Learn documentation says unavailable. | Treat ADR as a design precedent only until exact .NET package/source/release is inspected. Source: proposed ADR 0040 and current Agent Hooks page. ˢʳᶜ |
| Child workers can remain active after bounded cancellation waiting. | A bounded control loop does not prove the worker stopped. Source: M3's implementation/test assertions. ˢʳᶜ |

## Coverage ledger — source precedent does not close the requirement

This ledger maps the opened current SPEC, BLUEPRINT-NOTES and HARNESS-MAP gaps to source findings. Every row remains open for the stated reason; source availability is not an approval or a guard implementation. Sources: those reopened local records and M/R references. ˢʳᶜ

| Requirement / boundary | Existing precedent | Remaining closure work before claiming the design complete |
|---|---|---|
| Interview-derived DoDs and phase approvals | M2/M5/M7; R7 | Confirm applicable criteria and bind approvals to current scope/artifacts; finish interface specification. |
| Both Claude and Codex | R3/R4; Microsoft provider flexibility | Specify exact host surfaces and action coverage; provider APIs do not establish control of native desktop chats. |
| Orchestrator keeps overall scope | R2/R5/R6; M1/M4 | Define bounded assignments, dependencies, evidence handback and integrated outcome checks. |
| Separate supervisor / independence | M4 is a manager, not an independent reviewer; existing supervisor contract | Reconcile authorship/takeover/re-review and prove observer/control routes with its owner. |
| Supervisor attachment / lost contact | R4/R8/R9; M3 | Define binding identity, readiness acknowledgment, reconnect/replacement, coverage loss and affected-work hold. |
| Jury route by complexity | Current client decision; M4 adaptive coordination only | Confirm point scale, consequence/uncertainty treatment and exact routing authority; preserve Jury protocol owner. |
| Per-partition resource fit | R2/R3; M1 configurable agents | No validated point-to-model/effort formula; define scoring then calibrate actual outcomes and total costs. |
| Role-specific context and skills | R1/R3/R6; M1 | Specify mandatory shared rules, role additions, effective permissions and missing/stale context detection. |
| Child approval / panic button | M3/M5/M7; current escalation requirement | Define how child requests reach the authorized recipient and how unanswered/failed delivery remains visible. |
| Approval identity / duplicate / late replies | M5/M7; R9 | Specify identity, freshness, changed-input behavior and authoritative decision storage across processes. |
| Missing/failed checker | M6; R4/R11 | Define per-host failure behavior and an independent client-visible reporting exit. |
| Crash after effect, before receipt | R7/R9; M7 | Define durable operation identity and reconciliation; checkpoints alone do not make edits exactly-once. |
| Cancellation / abandoned worker | M3 | Define confirmed stop versus unknown/active effect and forbid accidental overlap with replacement. |
| Restart / old snapshot / upgrade | M3/M7; R1/R7 | Define protocol/rule/tool versions and compatibility; graph equality alone cannot validate semantic changes. |
| Streamed output and early side effects | M6; R5 | Specify verdict-before-release boundaries, hosted-tool exclusions and protected execution paths. |
| Deadlock / livelock / exhausted budget | M4; R8/R11 | Specify terminal dispositions, bounded recovery and user-reachable intervention; cap exhaustion is not success. |
| Plausible wrong answer / weak DoDs | Current client evidence rules; supervisor/Jury requirements | Confirm source-support and expected-outcome checks; structural hook conformance cannot prove judgment. |
| Control tampering / untrusted evidence | M6 trust model; R3 permissions | Define trusted policy/records, edit authority, content provenance and actual isolation; a cooperative hook is insufficient. |
| Logging / privacy / retention / learning | Existing local records; R1/R10 | Specify authoritative records, access/retention, failure triage and client-approved rule refinement. |
| Performance / redundant review | R2/R12; current client direction | Allocate each judgment once; measure resource/latency overhead against correct and failed cases. |

R references point to REFERENCE-HARNESSES.md; M references point to findings above. These are coverage subjects, not new agent-selected DoDs. Source: existing acceptance/ownership holds. ˢʳᶜ

## What can be established before actual system testing

The completed source pass establishes the cited mechanics, default conflicts and selected test assertions at a pinned revision. It does not establish a completed Battery design. Source: read/snapshot evidence. ˢʳᶜ

Proposed preimplementation closure work (mine): resolve applicable client decisions; complete one source-linked contract/transition table for every required boundary; cross-check that normal/error/unknown/cancel/restart routes name an owner and outcome; analyze combined failures, deadlocks and bypass paths; independently review the assembled model and trace every accepted requirement to later proof. ⁱⁿᶠ Reason: the assembled Battery model, full acceptance contract and independent review are not yet complete, so their completeness cannot be sourced. Fix: finish those concrete artifacts under current authority and obtain required decisions/review before claiming design readiness.

Even a completely checked model only establishes properties under its stated assumptions; actual host action coverage, cancellation, persistence, resource fit and output quality still require experiments. Source basis: M3/M6/M7 expose environment and boundary limits; current Battery proof requirements remain unmet. ˢʳᶜ

## Recommendation revised by new evidence

Microsoft's assembled harness and coordinated hook boundary must now be included as direct comparison references; the earlier shortlist omitted them. Source: M1/M6. ˢʳᶜ Recommendation (mine): compare an existing-host-based Battery design with a Microsoft-composed option and a focused durable-workflow option using the same coverage ledger, rather than selecting by feature count. ⁱⁿᶠ Reason: no comparative Battery integration/overhead proof exists and the native Claude surface remains unresolved. Fix: produce the interface-fit comparison, with explicit unsupported paths, before dependency selection; do not install multiple frameworks to collect features.

Pre-mortem: fails if deeper research keeps growing without closing a design boundary → guard by recording whether each finding resolves an open fact, exposes a conflict or supplies a concrete reusable mechanism. Fails if a feature catalogue becomes a completeness verdict → guard with the open coverage ledger and independent contract review. ⁱⁿᶠ Reason: breadth alone supplies no local completeness or marginal-value measurement. Fix: use the session/supervisor handoff as the next bounded contract and keep the remaining design dependency list explicit.

No “best possible” or “airtight” verdict is supported by this audit. No Microsoft sample, test, model, service or server was executed or installed. Source: current tool/action record and open ledger. ˢʳᶜ
