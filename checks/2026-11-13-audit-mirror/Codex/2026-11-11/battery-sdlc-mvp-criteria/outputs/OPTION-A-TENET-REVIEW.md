# Option A — justification, tenet coverage and limits

2026-11-11. Draft architecture assessment, not an approved implementation or independent-review result. Sources: current client request; SPEC.md approval record. ˢʳᶜ

## Exact current instruction

> Justify A as to why it is the recommendation and how A connects to each tenet of what I said I wanted in this harness. And then show me where it falls short of that. I need you to think outside of the box. Agents need to think outside of the box. Sometimes the solution isn't going to be perfectly packaged. Sometimes you have to build the package yourself from scratch. Sometimes you have to take Lego pieces from other places in order to create the thing you need. That is a paradigm that needs to be preserved so that all agents are thinking that way.

Source: current client message, retained verbatim. ˢʳᶜ

## Pre-mortem before the recommendation

- Fails if “thin controller” conceals a homemade workflow platform → guard by specifying a bounded handoff and comparing its complete recovery/verification burden with existing runtimes before expansion.
- Fails if native hooks are treated as universal control → guard by enumerating actual supported actions, identifying bypasses and refusing a coverage claim for unsupported paths.
- Fails if composing good parts creates incompatible authority, state or retry behavior → guard with explicit contracts and integrated failure checks; isolated component success is insufficient.
- Fails if reducing overhead removes needed checks → guard by preserving the same accepted outcome, permission and failure requirements across candidates.
- Fails if the build-or-compose principle becomes unlimited agent discretion → guard by keeping client scope, approval, evidence and resource limits binding; report an unsupported capability rather than invent it.

These are prospective failure assessments (mine), not observed Battery failures. ⁱⁿᶠ Reason: A is not implemented. Fix: retain these guards in its boundary assessment and required review rather than count them as demonstrated protections.

## Why A is the first candidate to evaluate

A means **native Claude/Codex facilities plus focused Battery integration code**, reusing suitable components. It does not mean writing everything from scratch or forbidding LangGraph/Microsoft components. Source: COMPOSITION-COMPARISON.md, candidate A; current client composition direction. ˢʳᶜ

Recommendation (mine): evaluate A first because its proposed responsibility boundary matches the requested problem: preserve the host agents, give them their appropriate role context, and connect them through Battery's explicit authority, delegation, evidence and recovery contracts. Prefer reusable components where they meet that contract; build only the missing integration/policy. ⁱⁿᶠ Reason: this is a requirement-fit judgment; no combined implementation establishes lower cost, faster operation or fewer failures. Fix: compare the same complete bounded workflow before selecting A or replacing its lifecycle machinery with C/B.

The case for A is therefore **fit and reversibility of the design decision**, not demonstrated performance. All three candidates still require native-host integration and Battery-specific acceptance/review rules; the framework candidates do not remove those obligations. Source: COMPOSITION-COMPARISON.md, candidate definitions and 20-row matrix. ˢʳᶜ

Research basis: [Anthropic's patterns guidance](https://www.anthropic.com/research/building-effective-agents), sections on simplest solutions and frameworks, advises increasing complexity when needed and warns about hidden abstraction. It is older pattern guidance with an explicit tooling-age disclaimer, not a current native-host API contract. [Claude Code hooks](https://code.claude.com/docs/en/hooks) and [Codex App Server](https://learn.chatgpt.com/docs/app-server) document integration surfaces; their presence is not proof of cross-host supervision. Relevant sections were reopened in this chat. ˢʳᶜ

## Tenet-by-tenet fit

Source keys: **S** = SPEC.md, current state and retained client instructions; **B** = BLUEPRINT-NOTES.md, exact blueprint instruction and completeness audit; **D** = DESIGN-COVERAGE-AUDIT.md, 20-row coverage ledger; **P** = COMPOSITION-COMPARISON.md, candidate definitions and mechanism register; **U** = Battery docs/agents/2026-11-11-client-directions.md, current directions and exact U11; **J** = exact current instruction above. These local records were opened for this assessment. ˢʳᶜ

The requirement column identifies recorded client intent. The proposed connection and remedy columns are engineering proposals (mine). ⁱⁿᶠ Reason: A's concrete contracts/implementation, accepted criteria and proofs are incomplete. Fix: validate every connection against the named source, applicable client decisions and actual-host evidence; none is a closed requirement.

| Recorded tenet / source | How A would connect it | Where A falls short; concrete remedy |
|---|---|---|
| Interview/grilling defines DoDs; client retains approvals. S/U | Record current scope, criteria, revision and applicable approval before releasing dependent work. | A cannot decide acceptable outcomes. Finish residual interview; bind decisions to the exact artifact/action. |
| Both Claude and Codex are required. S | Host-specific connections translate to one Battery contract while each host keeps its own capabilities. | Exact surfaces and event/control coverage unresolved. Verify each supported host; report uncovered actions. |
| Orchestrator plans, partitions, delegates and integrates. S/B | Orchestrator owns the whole scope; helpers receive bounded assignments and return evidence/dependency status. | Separate roles do not prevent drift or bad integration. Verify handbacks against the original requirement and combined outcome. |
| Distinct Codex supervisor joins Claude work. B | Start/resume connection binds working session, supervisor, scope revision and readiness acknowledgment. | Native attachment, observation, intervention and loss detection unproved. Obtain supervisor owner's capability contract and host proof. |
| Soundness means fulfilling agreed DoDs; independent review replaces redundant author ceremony. S | Assign each judgment once to an independent eligible reviewer; author still supplies execution/test evidence. | Supervisor-authored corrections can compromise independence. Define alternate review ownership for those contributions. |
| Plans reviewed by supervisor or Jury according to complexity. S/B | Route the saved plan and its evidence to the appropriate owner before applicable execution approval. | Points/routing boundary open. Confirm with concrete cases; do not infer thresholds. |
| Every job split; points on individual pieces; resource/effort fit. B/U | Task record carries partition, dependencies, estimate basis, uncertainty and approved resource choice. | No calibrated mapping to models/effort or performance guarantee. Define scoring then calibrate representative permitted work. |
| Relevant role skills/context rather than loading everything. B | Shared mandatory core plus role guidance and task-specific evidence references. | Loading a file does not prove effective context or permissions. Inspect effective host configuration and missing/stale-context cases. |
| Panic/help hierarchy; workers can get unstuck. S/B | Save a help request with blocker, evidence and requested decision; route to supervisor/Jury according to their contracts. | Delivery, recipient availability and return-to-work rules incomplete. Specify failed/unanswered/late help paths with the owners. |
| Reliable harness rather than assuming reliable agents; no silent bypass. U/D | Put enforceable permission/state checks at actual action boundaries; preserve unknown/denied states. | Cooperative code cannot guarantee control over unmediated actions. Inventory bypasses and prove supported enforcement; narrow claims where unsupported. |
| No neglected failure boundaries; missing/failed checker visible. B/D | Explicit allowed transitions and failure/unknown outcome with owner, affected-work hold and visible reporting. | A must build these boundaries; catch-all handling cannot prove completeness. Analyze combined failures and independent reporting failure. |
| Safe retries after uncertain external effects. D | Persist intent/action identity and reconcile actual outcome before repeating. | Identity alone does not prevent duplicate edits. Verify each operation's deduplication or inspection capability. |
| Stop/cancel, restart, stale replies and changed scope handled. D | Keep execution/scope versions; distinguish requested stop from confirmed stop; revalidate resumed authority. | A supplies no ready-made durable recovery engine. Compare its complete implementation with C, including crash windows and upgrades. |
| Evidence, sources and meaningful result quality. S/U/D | Link outputs and claims to opened sources and independently checked expected outcomes. | Schemas/citations cannot guarantee truth or good judgment. Check source support, counterevidence and semantic fulfillment of DoDs. |
| Local records, continuity and failure learning. S/U | Link current spec, decisions, tasks, evidence, failures and resume state; triage proposed improvements. | Authority/retention/access and learning approval rules incomplete. Define those rules; do not let agents silently rewrite policy. |
| Performance and simplicity; no redundant heavy review. U/P | Deterministic bookkeeping; model judgment only where needed; one owner per review purpose. | “Thin” proves no savings. Compare latency, model calls/tokens, retries, recovery and maintenance on equal required behavior. |
| Supervisor/Jury work remains with their owners. S/B | Integrate their declared inputs, outputs and failure contracts; do not recreate their internals. | Current interfaces are incomplete and may conflict. Reconcile owner decisions before joined-up approval. |
| Universal build-or-compose problem-solving paradigm. J | Shared core requires source-backed reuse/adaptation/custom construction when a complete package is absent. | A cannot ensure every existing session loads or follows it. Preserve requirement now; later verify role loading and decision evidence on both hosts. |

## The package: reuse, compose, build

Proposed assembly approach (mine):

| Concern | Reuse/composition candidate | Battery-specific work that remains |
|---|---|---|
| Native sessions/events/action controls | Supported Claude hooks and Codex host APIs. | Identity translation, verified coverage and supervisor binding. |
| Delegation | Native role agents and researched manager/handback patterns. | Bounded task packet, dependency ownership and integrated result verification. |
| Approval safety | Microsoft request-binding/negative-test precedents. | Native cross-host authorization binding and current client-policy semantics; example tests are not transferable proof. |
| Durable work | Existing storage/runtime facilities meeting the bounded contract; consider C if custom recovery grows. | Persist intent, resolve unknown effects and reconcile actual host state. Storage does not establish live worker recovery. |
| Review/help | Existing supervisor, Jury and required review-workflow components. | Shared handoffs, independent ownership, failed delivery and release conditions. |

Sources for the component precedents: P mechanism register; D Microsoft pinned findings; REFERENCE-HARNESSES.md. Exact reuse versus adaptation remains ⁱⁿᶠ because component compatibility, installed surfaces and adopted versions are not established. Fix: assess the smallest joined-up contract before choosing dependencies; do not stack frameworks merely to collect features.

Concrete example (mine): Claude receives an approved task → the native connection records work identity/current scope and requests the intended Codex supervisor → matching readiness evidence permits the applicable dependent work → orchestrator partitions and delegates → helpers return evidence → eligible independent review checks the agreed DoDs → Jackson receives the result with unresolved gaps. Missing readiness, stale approval or unknown action outcome keeps affected work pending and visible; none becomes success by timeout. ⁱⁿᶠ Reason: this flow is not implemented and actual host coverage is unresolved. Fix: use the attachment boundary already specified in P and obtain component-owner/host evidence before claiming this sequence works.

## Preserve the problem-solving paradigm for all roles

**Client requirement:** absence of a ready-made package does not end the search; agents must consider building the package, combining suitable parts and adapting existing mechanisms. Source: exact J above and Battery AGENTS.md, “Build the package yourself”, opened earlier in this chat. ˢʳᶜ

Proposed operational wording (mine): “Research the requirement and available mechanisms. Reuse what fits; adapt or compose compatible parts; build the missing piece when justified. Verify the assembled behavior against the original requirement. Keep client authority and resource limits intact; report unsupported capabilities and unresolved gaps.” ⁱⁿᶠ Reason: exact shared wording and implementation/enforcement have not been reviewed. Fix: retain this as candidate wording, with the client's original instruction authoritative.

Proposed observable evidence (mine): for a nontrivial solution choice, retain the requirement, relevant reuse candidates, specific incompatibilities, selected composition/custom work, failure guards and verification result. Reuse existing decision/task records rather than add a new document for every action. ⁱⁿᶠ Reason: universal compliance cannot be established by adding prose. Fix: verify effective role loading and audit actual decisions on both hosts under approved checks.

Preservation scope: this instruction is now captured in this chat's indexed blueprint/spec records. No global instructions, installed skills or running agents were modified; universal propagation/enforcement is not claimed. Source: this turn's file changes. ˢʳᶜ

## Decision boundary

### Mitigations versus factual probes — current follow-up

Jackson asks whether to mitigate the shortfall column or test what is real, and requires adversarial senior-level thinking. Source: current two messages. ˢʳᶜ

Recommendation (mine): prioritize evidence on assumptions that could invalidate every candidate, while defining only enough mitigation and expected behavior to make each probe meaningful. Do not finish all mitigation designs first or start broad unstructured testing. ⁱⁿᶠ Reason: exact host capabilities and accepted boundary behavior remain unknown. Fix: resolve the intended host surface, then prepare the smallest discriminating capability probe before selecting architecture or expanding recovery design.

| Shortfall class | Treatment before further architecture commitment |
|---|---|
| Client choice: DoDs, routing boundary, autonomy/acceptable recovery | Recover settled answers; ask only residual choices. A technical test cannot establish client consent. |
| Platform fact: observation, pre-action blocking, intervention, scope/session identity | Inspect exact installed surface/version, then probe real behavior; document bypasses. |
| Integration uncertainty: lost supervisor, stale acknowledgment, unknown effect, resume | State expected disposition first, then probe the joint boundary with deliberate failures; mocks do not prove host behavior. |
| Design obligation: independent reviewer ownership, evidence/approval binding | Specify the smallest contract and challenge it; execution alone cannot establish policy adequacy. |
| Performance: native overhead, duplicate calls, resource fit | Obtain a complete baseline after essential behavior is shown; measure equal successful/failed/resumed work. |

These treatment choices are proposals (mine). ⁱⁿᶠ Reason: no approved probe procedure/criteria or runtime authority is established by this discussion. Fix: retain them as preparation guidance, not activation permission or MVP DoDs.

First proposed disconfirming question (mine): can the intended host let Battery observe a representative governed action, bind it to the correct session/scope, and prevent or interrupt it at the boundary actually required? Next challenge: does losing the supervisor preserve the required hold and visible reporting rather than silently releasing work? ⁱⁿᶠ Reason: exact host and required intervention timing remain unresolved. Fix: confirm those inputs and use an isolated representative action with an independently observable outcome; distinguish before-action prevention from after-action detection and distinguish issued stop from confirmed stop.

Decision consequence (mine): a failed required control probe invalidates the tested host route as designed, not necessarily the whole product. Investigate an alternative supported execution boundary, adapter or component; if none preserves the requirement, return the explicit scope/capability conflict to Jackson. Do not silently replace prevention with reporting. ⁱⁿᶠ Reason: alternatives are not verified. Fix: source and test the concrete alternative before recommending it as a mitigation.

Pre-mortem: fails if testing becomes a happy-path demo → guard with deliberate unavailable-supervisor and incorrect/stale-identity cases. Fails if the prototype selects A through sunk cost → guard with a named question, limited scope and recorded architecture-change consequence. Fails if a simulator is mistaken for host proof → guard with real boundary evidence. ⁱⁿᶠ Reason: no probe exists yet. Fix: include these constraints in the next bounded probe proposal; no runtime test was executed here.

Method precedent: [NASA Product Realization](https://www.nasa.gov/reference/5-0-product-realization/), integration guidance, explicitly includes development testing during design to investigate interactions; verification preparation calls for specified requirements, procedures and environment. This supports early bounded evidence gathering rather than waiting for a complete design or testing without expected outcomes; it does not approve a Battery test procedure. Relevant sections reopened. ˢʳᶜ

A is recommended for first evaluation, not selected as sufficient. The strongest reason against A is the amount of custom durable recovery/control code it may require. If the bounded comparison shows an existing runtime reduces that burden while preserving required authority and native coverage, adopting that runtime remains consistent with the client's build-or-compose principle. ⁱⁿᶠ Reason: no comparative realization exists. Fix: resolve actual host coverage and accepted boundary behavior before dependency selection; independent review and runtime proof remain outstanding.
