# Research record
QUESTION: Research supervisor framework examples
SUCCESS: Primary-source mechanisms, counterevidence, explicit proof limits, mapping to supervisor gaps and candidate enhancements; no adoption.
STARTED: 2026-11-11T12:44:15

## Search log
(one line per search: query | date | opened | blocked | stopped)

## Quotes
(forms of the quote and claim lines: see SKILL.md step 6)

## Claims

## Research plan before searches
Scope: research only, as Jackson requested on 2026-11-11; no protocol decisions, implementation, activation, model runtime experiments or settings changes.
Decision informed: which researched supervisor practices Jackson wishes to approve later.
Subquestions: checkpoint boundaries; independent access to actual evidence; action withholding and bypasses; review of supervisor; disagreement/escalation; failure/recovery/freshness; meaningful evaluation; additional useful protections.
Evidence: opened first-party documentation, implementation source, and primary evaluation reports, each distinguished from live local proof. Current local fit is unproved.
Dependencies: discover sources, open evidence, seek contradictions, compare with existing requirements, then ask client intent questions.
Strongest rival: multiagent coordination and model judgments provide no independently enforced goal-alignment guarantee. Seek explicit limits, failure evaluations and permission bypass conditions.
Research bound (mine; governs research effort only, not a client budget): up to three search/follow-up rounds per lane; deepen unresolved critical claims; stop on answered questions or dry round and report unresolved evidence.
Pre-mortem: Fails if snippets become facts → open originals. Fails if a framework example becomes local feasibility proof → label host fit unknown. Fails if more reviewers are treated as correctness → search failure evidence. Fails if research becomes implementation → no runtime or protocol changes.
Source map: expected vendor docs, source code, primary evaluations, current local requirements and client words. Found/read/not-read lists updated after collection.
Record-write note: helper sandbox did not inherit parent grant; parent creates records and saves sources. Helpers use web tools and return evidence; parent independently opens relied-on sources. This is not a formal review-train pass.

## Search log
All dates 2026-11-11; three bounded rounds.
- LangGraph supervisor full_history/last_message; interrupts durable execution; Magentic-One ledgers; Agent Framework checkpoint/HITL | opened S1-S10 | initially none blocked | no stop
- Magentic-One failure/ablation; Agent Framework pending requests/checkpointing | opened S5,S6,S8-S10 | /workflows/checkpointing tool error; HITL Edit link 404 | no stop
- Agent Framework exact checkpoint duplicate replies; LangGraph independent review verification; Magentic-One insufficient verification | opened S11,S12 and reopened S6 | no new blocks | bounded follow-up ended
Raw evidence downloaded by parent after helper's research.py start permission failure. No further permission request or workaround by this helper.

## Reading status
Expected: supervision routing/history, pause/retry, progress recovery/evaluation, lifecycle and persisted approval. Found/read: S1-S12 relevant sections/functions. S1 intro/history; S2 _make_call_agent/_process_output; S3 wrapper/context/HITL; S4 pause/replay; S5 handle_agent_response/save/load/_orchestrate_step/_thread_to_context; S6 ablation/error methods; S7 lifecycle; S8 router/finaliser/coordinator/save/restore/main; S9 approval/request restore; S10 boundary/security; S11 archive banner; S12 _load_replies/_CheckpointApprovals. Not read: whole repositories, unrelated page sections, complete benchmark logs or framework suites. No full repository/page audit is claimed. Microsoft Learn S9/S10 returned article text publicly while displaying an authorization banner; no login attempted.

## Source fragments
Q1 S1 "We now recommend using the **supervisor pattern directly via tools** rather than this library for most use cases."
Q2 S2 "if output_mode == "full_history":"
Q3 S2 "messages = messages[-2:]"
Q4 S3 "only the sub-agent’s final response"
Q5 S3 "only the request string from the supervisor."
Q6 S3 "allow users to approve, edit, and reject actions"
Q7 S4 "saves the graph state using its persistence layer"
Q8 S4 "waits indefinitely until you resume execution."
Q9 S4 "retrying the node can repeat the effect."
Q10 S5 "if progress_ledger["is_request_satisfied"]["answer"]:"
Q11 S5 "if self._n_stalls >= self._max_stalls:"
Q12 S5 "if isinstance(m, ToolCallRequestEvent | ToolCallExecutionEvent):"
Q13 S6 "persistent-inefficient-actions and insufficient-verification-steps"
Q14 S6 "we use GPT-4o to distill the team logs"
Q15 S7 "This project has been archived and is no longer actively maintained by Microsoft."
Q16 S8 "excerpt = draft.content.splitlines()[0]"
Q17 S8 "if reply != "approve":"
Q18 S8 "# Rebuild fresh instances to mimic a separate process resuming"
Q19 S9 "require human approval before execution."
Q20 S9 "do not pause for free-form user input on their own"
Q21 S9 "any pending requests will be re-emitted"
Q22 S10 "Checkpoints are created at the end of each superstep"
Q23 S10 "Checkpoint storage is a trust boundary."
Q24 S11 "This repository was archived by the owner on Sep 20, 2026. It is now read-only."
Q25 S12 "An approval reply requires its exact ID"
Q26 S12 "Duplicate workflow replies are not allowed."
Q27 S12 "The approval is unavailable in this exact pending checkpoint."

## Claims
C1 FACT [Q1]: The LangGraph supervisor-package README recommends direct tool-based supervision for most use cases; this is published guidance, not runtime evidence. ˢʳᶜ
C2 FACT [Q2,Q3]: In _make_call_agent/_process_output, full_history preserves returned messages; last_message trims them, including a two-message branch when the final item is a ToolMessage. Inspected code only. ˢʳᶜ
C3 FACT [Q4,Q5,Q6]: The personal-assistant tutorial normally passes a supervisor request to workers and their final response back; it also illustrates approve/edit/reject action review. It does not expose all worker evidence by default. ˢʳᶜ
C4 FACT [Q7,Q8,Q9]: LangGraph documents persisted interrupts awaiting resumption and warns that retries can repeat a committed side effect. ˢʳᶜ
C5 FACT [Q10,Q11,Q12]: Magentic-One uses a model-produced progress ledger for completion and stall-driven re-planning. Its _thread_to_context skips tool request/execution event types. Inspected code, not executed. ˢʳᶜ
C6 FACT [Q13,Q14]: The Magentic-One paper uses model-assisted log analysis and identifies inefficient repetition and insufficient verification among error themes. Not an independent validation of its judgments. ˢʳᶜ
C7 FACT [Q15]: AutoGen currently marks itself archived and no longer actively maintained. This code is historical mechanism evidence, not a current deployment recommendation. ˢʳᶜ
C8 FACT [Q16,Q17,Q18]: The Agent Framework checkpoint sample submits a first-line draft excerpt, routes non-approval to another iteration, and rebuilds instances for restore. It uses scripted approval and placeholder final content, demonstrating checkpoint plumbing rather than effective human review or preservation of the reviewed draft. The sample was not run. ˢʳᶜ
C9 FACT [Q19,Q20,Q21]: Agent Framework documents approval pauses and re-emission of pending requests after restore; several orchestration types need added request/response handling for free-form input. ˢʳᶜ
C10 FACT [Q22,Q23]: Agent Framework documents superstep-end checkpoints and trusted checkpoint storage. Starting with Python package version 1.13.0, it also documents input-entry and response-delivery entry checkpoints. This is its documented behavior, not a Codex guarantee. ˢʳᶜ
C11 FACT [Q24]: The LangGraph supervisor-package repository page marks that package archived/read-only on September 20, 2026. This does not establish that LangGraph itself is archived. ˢʳᶜ
C12 FACT [Q25,Q26,Q27]: The Foundry-hosting adapter validates exact pending approval IDs and rejects duplicate pending-request IDs within one submitted batch. This is a specific inspected adapter, not every framework host. ˢʳᶜ
C13 UNKNOWN []: Current Codex desktop mandatory interception, complete worker evidence and checkpoint-bound approval support remain unproved by these framework sources. Next evidence: separately approved host-specific proof. 
C14 UNKNOWN []: No reviewed framework supplies a demonstrated resolution rule for supervisor disagreements on Jackson's real tasks. Next evidence: obtain his unresolved intent and test against original evidence. 
C15 INFERENCE [Q4,Q9,Q12,Q23,Q25]: Candidate transfers include independently supplied raw evidence, bounded re-planning, trusted persisted approvals, exact pending-action matching and safe retry handling. These are not adopted or proven for Battery. Next action: put researched requirements to Jackson before selecting or implementing them. ⁱⁿᶠ

## Mechanism relevance and objections
- History controls (S1-S3): an orchestration summary is not full worker evidence. Candidate transfer: independently sourced user messages and actual relevant tool results. Fails if full history is treated as trusted authority → guard by retaining provenance and comparing claims with results. Next evidence: an omitted-tool-result case under an approved proof. ⁱⁿᶠ
- Action review and persistence (S3,S4,S9,S10,S12): pending decisions and saved state offer concrete review points. Fails if approval is reused for changed work or untrusted restore data → guard by exact pending-action matching and trusted storage. Next evidence: stale/duplicate/altered approval and restart cases under approved scope. ⁱⁿᶠ
- Progress ledgers (S5,S6): separate task requirements from model-reported progress and re-plan when stalled. Fails if the same model marks itself done → guard with observed outcomes and independent check relevance. Next evidence: a false completion with an omitted outcome. ⁱⁿᶠ
- Resume warnings (S4): a persisted approval does not atomically commit an external effect. Fails if retry duplicates effects → guard with destination-enforced deduplication or authoritative outcome reconciliation. Next evidence: crash after effect/before completion, separately approved. ⁱⁿᶠ
All transfers need Jackson's approval. No reviewer count, framework or code stack selected.

## Status
Research-only discovery and relevant source reading finished for this bounded set. External adversarial-service and armoury persona unavailable; no full research-workflow, formal train or readiness pass claimed. Parent source audit/check remains separate from adoption. No runtime tests, configuration changes, installation, Git writes or supervisor activation.

Checker correction: first run rejected Q1 because the original Markdown contains emphasis markers; quote now preserves those original markers. No source copy changed.

## Source-only audit corrections
An independently assigned researcher checked relevant sections/functions against C1-C15. Root reopened S8 create_draft/on_review_decision/main, S10 When Are Checkpoints Created, and S12 _load_replies. C8 now distinguishes scripted demonstration from effective human review and notes changed placeholder final content; C10 includes the additional entry checkpoints in Python package version 1.13.0; C12 limits duplicate rejection to pending IDs in one submitted batch, not cross-submission replay proof. The sample's rejection loop has no explicit limit in this file. No formal review-train or protocol-readiness pass claimed.
