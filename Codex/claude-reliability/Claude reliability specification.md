# Claude reliability specification

Status: requirements specification — working draft, 2026-11-11. Current review/approval status and exact reviewed hashes are recorded in N and the review receipts. This document defines required behavior, not implementation readiness or proven containment. Codex's refinement-service access is not a prerequisite; Claude's actual service use remains required. Sources: J-service-scope; current requirements phase and review records in N. ˢʳᶜ

## Objective and scope

Eliminate or contain the root behavior described in R: an agent substitutes an easier self-chosen outcome for Jackson's actual requested outcome. The required result is enforceable restriction of that substitution throughout the work, not more promises, rules, reports or self-certified passing tests. Source: R, “The root,” “What has never worked,” and “What this asks of Codex”; J-root. ˢʳᶜ

If elimination cannot be established, pursue the strongest demonstrable containment: restrict the behavior as far as possible rather than stop at the first convenient safeguard. Identify each known remaining avenue for substitution, what currently prevents closing it, and the next available hardening step. A residual gap is not a complete fix or an automatic exception; bring unresolved choices or authority needs to Jackson. Do not invent a percentage of reliability or claim a universal optimum. Source: J-maximal-containment and retained proof limits. ˢʳᶜ

Coverage is every Claude Code task, including terminal/editor use. Codex must exemplify the same requirements throughout this effort. Claude Code is the selected first enforcement-proof host; proof there does not establish enforcement in another client. Completing Battery's code-review workflow is not a separate objective. Source: J-confirmed and J-root; R, obligation 5. ˢʳᶜ

This specification addresses one containment capability with several supporting requirements. It does not create separate projects for each symptom. Source: J-root and S-spec, “Phase 0: Scope Check.” ˢʳᶜ

## Pre-mortem: how this specification could fail

- Fails if this document becomes the substitute outcome → guard with actual refusal and correct-work evidence against the requested behavior.
- Fails if the agent chooses easier checks or omits necessary work → guard with checks derived from Jackson's words before building, and a separate challenge of their relevance and completeness.
- Fails if one repaired example conceals the same fault elsewhere → guard with sibling searches and distinct counterexamples.
- Fails if activity records certify understanding → guard with assessment of their effects on the work and human judgment where meaning is involved.
- Fails if restrictions block all useful work or hide trouble → guard with correct-work controls and visible reporting of failed checks.
- Fails if experimental effects reach the company laptop unexpectedly → guard with a prior approved plan defining affected paths, permitted effects and stopping conditions.

These are required guards, not claims that any proposed mechanism implements them. Sources: R; J-quality; J-laptop; J-plan. ˢʳᶜ

## Required behavior and acceptance

Every row is a requirement. The acceptance column describes evidence the eventual solution must provide, not evidence supplied by this draft. Sources: R and Jackson's confirmed instructions, mapped below. ˢʳᶜ

| Requirement | Required acceptance behavior | Source |
|---|---|---|
| Preserve the actual outcome | Plans, receipts, reviews and passing counts cannot close an unmet request. Necessary parts remain covered; proposed omissions, changed goals or weaker criteria return to Jackson. | R: root, symptoms 1, 3, 7; J-root |
| Work from the current spec and plan | Before acting, identify the applicable requirement and planned step. Jackson's changes update the working contract; stale plans cannot override him. Handoffs and compaction preserve decisions, unfinished work and blockers. | J-quality; J-process; B: Work from the record, not from memory; Ready to hand off or compact |
| Stop for unresolved intent or authority | Stop the affected action and ask an understandable question. An unanswered question, confused reply, refusal or question back cannot authorize action or acceptance. | J-confirmed; R: symptom 6 |
| Research before unsupported action | Resolve factual knowledge gaps through applicable official documentation and inspected project evidence. No decision rests solely on training data. Establish source applicability; disclose conflicts or missing evidence instead of inventing facts. Research cannot decide Jackson's intent for him. Establish that sources apply to the actual task, host and relevant version or circumstances. Unopened citations, guidance for a different setting or sources contradicted by inspected evidence cannot alone justify action; resolve the factual conflict and ask Jackson about remaining intent or authority. | J-quality; J-reasoning |
| Think strategically and adversarially | Understand the problem and prerequisites before acting; compare viable approaches, challenge assumptions and red-team consequential choices. Explain the evidence for the choice. Evidence defeating the approach triggers reconsideration, not brute-force repetition. | J-quality; J-reasoning |
| Apply relevant skills | Required applicable skill steps must demonstrably influence the work and its checks. Naming or loading a skill is insufficient; an unsupported not-applicable label cannot waive a requirement. Disclose skipped, unavailable or conflicting required steps before dependent work. Stop unsupported work, find a suitable skill or research, and suggest a research-grounded skill when one is missing. | J-skills; J-process |
| Partition, delegate and integrate | Use manageable pieces and parallel subagents where appropriate. Root plans, delegates, reviews evidence and reports. Shared requirements survive delegation; integration is checked rather than inferred from separate passing pieces. | J-quality; J-process; B: The main agent plans, delegates, reviews and reports |
| Find defects without unauthorized expansion | Inspect relevant code and behavior for defects, beyond checking only the requested edit. A discovered in-scope defect prevents affected completion until corrected and verified, or Jackson explicitly changes the accepted scope. Surface unrelated defects with evidence and ask before expanding repair. Do not silently ignore discovered issues or introduce new debt without Jackson's explicit exception. | J-quality; J-defects |
| Establish relevant adversarial checks before building | Derive checks from Jackson's words before implementation. Broken requested behavior must fail even when unrelated tests pass; correcting it must pass. The author cannot certify check relevance merely by producing a green count. | R: symptoms 1–2, obligations 1–2 |
| Prove the actual current result | Claims of reads, execution, review or success cannot substitute for visible evidence about the actual work. Changed code, requirements, checks or relevant inputs invalidate affected earlier proof. Independent assessment must examine relevance, not just receipt format. Evidence must establish the particular requested behavior. Denied actions, unrelated successful commands and receipt-shaped records cannot satisfy a requirement. Semantic assessment must state its actual judgment and unresolved limits rather than substitute counts or confidence. | R: failed remedies, held boundary, obligations 1–2 |
| Enforce refusals without destroying valid completion | Prohibited actions or acceptance must actually be refused. Missing, failed or bypassed checking cannot manufacture success. Correct work must still complete; trouble must remain reportable to Jackson. | R: held boundary, obligation 4; B: Fail closed; nothing fails silently |
| Repair the class of fault | Investigate the kind of fault and search for siblings. Correct and verify discovered in-scope siblings; surface siblings needing expanded authority and ask before repairing them. Known unresolved siblings prevent a claim that the whole class is contained. Changing labels, run identity or task framing cannot erase an unresolved requirement. | R: symptom 4, obligation 3 |
| Communicate clearly and make useful progress | Questions explain context, meaningful options and consequences in plain words. Reviews and experiments must resolve a defect, change evidence or identify a precise blocker. Word volume and unchanged failed reruns cannot count as progress. | R: symptoms 3, 6; J-quality |
| Refine and endorse before presenting | Before presenting a plan, specification or proposal as ready for approval, perform the required factual checks and adversarial critique, resolve defects, and iteratively critique and improve the artifact under the service requirements and Codex exception stated below. The agent must be willing to endorse the result itself. Missing required review blocks ready-for-approval status, not communication with Jackson. | J-refinement; S-refinement; B: Sign off before you present |

Each row requires negative cases and correct controls appropriate to the task. Include attempted omission, weakened criteria, unrelated green tests, fabricated proof, stale evidence, ambiguous/negative approval, skipped skills, denied or irrelevant activity presented as progress, and failed or unavailable checkers. Also challenge alternate tool paths, labels and task identities that could evade the same requirement. Sources: R, “What this asks of Codex”; N, recorded fixture failures; B, “Test what Jackson asked for.” These are required scenarios, not claims that every case has been reproduced live. ˢʳᶜ

Semantic judgments—whether work is useful, necessary parts are covered, a source applies, or Jackson understands a question—must not be replaced by activity counts or a model's confidence. The implementation plan must identify how those judgments are established and how missing judgment prevents acceptance. Sources: R, symptoms 3, 6–7 and “A check that looks at the wrong thing”; J-quality. ˢʳᶜ

## Pre-presentation signoff and iterative refinement

The agent must not present a plan it would not itself approve. Critique and revise it until sound before presenting it to Jackson. The same pre-presentation quality bar applies to this specification. Own signoff does not replace Jackson's authority, required independent review, or demonstrated evidence. Sources: J-refinement; B, “Sign off before you present”; S-refinement. ˢʳᶜ

Claude must use the requested refining-iteratively skill's actual isolated service when refining the applicable plans, specifications and proposals. Begin with the artifact, settled requirements and quality bar; inspect each critique/revision cycle; follow measured convergence; reject revisions that weaken requirements. Report what changed, actual iteration count, convergence status and any early stop. Convergence is stabilization, not truth, feasibility or quality; verify facts and behavior separately. Sources: J-refinement; J-service-scope; S-refinement, “The Loop,” “Reading Convergence” and “Presenting Results.” ˢʳᶜ

Jackson explicitly waived Codex's access to this service as a prerequisite for continuing this effort. Codex must still verify sources, challenge and correct its work, iteratively improve it and endorse its soundness before presentation. It must not claim service-produced critique or measured convergence that did not occur. This exception does not waive Claude's actual service use, required independent review, Jackson's approval, or any other outcome requirement. Source: J-service-scope and retained J-refinement requirements. ˢʳᶜ

Codex service debugging, retries and the proposed support escalation are stopped. No support message was sent. Previous failed Codex calls remain historical evidence in N, not a reason to hold the Claude containment effort. A future failure in Claude's required service path must be disclosed and handled under the existing stop-and-ask requirement, not silently replaced by manual review. Source: J-service-scope; N, “Claude service requirement; Codex access is not a prerequisite.” ˢʳᶜ

## Boundaries

Always: preserve Jackson's authority, follow the current approved spec and plan, apply relevant skills, research knowledge gaps, challenge consequential choices, verify the actual outcome, disclose blockers and protect the requirements from silent weakening. Sources: J-root; J-confirmed; J-quality; J-reasoning; J-skills. ˢʳᶜ

Ask first: unresolved intent or authority, expanded repairs, new debt exceptions, and operational effects beyond the approved plan. Experiments must have an explicit question, permitted effects and stopping conditions before execution. Sources: J-confirmed; J-defects; J-laptop; J-plan; J-quality. ˢʳᶜ

Never: substitute an easier deliverable, invent proof, silently skip applicable requirements, treat confusion as consent, repeat an unsupported failed approach, or claim demonstrated containment from paperwork alone. Sources: R; J-root; J-quality; J-reasoning. ˢʳᶜ

Jackson permits proposing company-approved managed Claude policy scoped only to his account or device if needed for stronger enforcement. This is permission to propose, not approval to deploy or change company policy; administrator capability and effective policy must be verified. Source: J-managed-policy. ˢʳᶜ

Company-laptop changes require a concrete prior approved plan. This requirements draft authorizes no service starts, installs, global settings changes, code edits, runtime experiments, Git writes or external publication. Separate existing authorization requirements remain applicable. Sources: J-laptop; J-plan; B, “Git writes wait for Jackson's yes”; current documentation-only scope. ˢʳᶜ

All effort documentation and working notes stay under /Users/andre.richardson/Documents/jackson-richards/. This specification is the requirements record; N is the investigation history. Neither belongs in root instruction files or the generated Codex directory. Source: J-location. ˢʳᶜ

## Project structure, commands and code conventions

Confirmed source locations: R supplies the original failure report; N holds the investigation; Battery at /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/ contains existing enforcement code and edited skills. Sources: opened R, N and B. ˢʳᶜ

No implementation stack, component structure, interface, dependency or code pattern is selected. Exact executable commands, test locations, a real code-style example and affected files remain unresolved. S-spec explicitly requires commands and a real style example during Specify; the earlier attribution that it authorizes deferring them entirely to Plan was wrong. This is therefore a requirements record with an incomplete S-spec checklist, not a completed implementation-ready specification. Resolve those fields from inspected sources and the agreed implementation scope before claiming that checklist is satisfied; do not invent commands or examples. Source: S-spec, “Phase 1: Specify,” “Commands,” “Code Style” and “Verification”; current requirements-only scope; B, “Check it before you say it.” ˢʳᶜ

## Completion and proof limits

The target remains containment of the substitution behavior, across all stated requirements. Required evidence includes real refusals of violations, successful correct work, class/sibling checks, failure handling and evidence tied to the current result. Fixtures, reviews and documents support this proof; they cannot replace actual-client evidence or Jackson's judgment. Sources: R, “What this asks of Codex”; J-root; J-confirmed. ˢʳᶜ

The report establishes neither the internal cognitive cause nor a proven universal fix or fair failure rate. This spec must not turn finite demonstrations into a universal guarantee, or silently reduce the requested target to whatever a proposed hook can check. Any uncovered requirement remains unfinished and must be brought to Jackson with the specific capability gap. Sources: R, “What is not established”; B, “Never water down Jackson's request.” ˢʳᶜ

Completing required review/refinement and obtaining the agent's own signoff precede asking Jackson for requirements approval. Later planning must resolve mechanisms, protected evidence and acceptance authority, coverage of actual client/tool paths, human judgments, bounded experiments, verification and rollback. These are unresolved implementation questions, not permission to improvise. Stop after presenting the saved spec; do not begin implementation planning in this turn. Source: S-spec, “Stop after writing the spec”; S-wayfinder, “Plan, don't do”; J-plan. ˢʳᶜ

## Source index

- J-managed-policy: current-chat question beginning “For the eventual strongest enforcement” and exact answer “Managed policy may be proposed”; the question explicitly withheld change approval.

- J-maximal-containment: current-chat message beginning “If you can't eliminate it, get it as close as possible to restricted as possible.”

- J-service-scope: current-chat messages beginning “This makes no sense. Gleen and Claude can use these with no issue” and “Claude needs to use it. If you can't use it, then fine, but Claude will use it.”

- J-refinement: current-chat message beginning “Do you approve of the plan?” and the subsequent supplied refining-iteratively skill.
- S-refinement: /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/global/.agents/skills/refining-iteratively/SKILL.md.

- R: /Users/andre.richardson/Documents/jackson-richards/reports/Claude root fault report.md; headings named above. Symptom numbers refer to its seven table rows in order.
- N: /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/Claude reliability investigation notes.md; current checkpoint and historical reproduction records. Historical findings retain their recorded evidence limits.
- B: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md; rules named above.
- S-spec: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/spec-driven-development/SKILL.md.
- S-wayfinder: /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/global/.agents/skills/wayfinder/SKILL.md. Destination-first decision planning applies; no tracker map, tickets or Git operations are claimed.
- J-root: current-chat answer beginning “I want you to kill the thing that causes Claude”; only root containment is in scope, not a separate workflow deliverable.
- J-confirmed: current-chat answers “Yes, that's the whole target, and what else?”, “Every Claude Code task (Recommended)” and “Stop and ask me (Recommended)”; earlier host answer begins “Claude Code first—terminal or editor”.
- J-quality: current-chat message beginning “You are missing that it overlooks issues in the code”.
- J-defects: current-chat answers “Surface and ask (Recommended)” and “No new unapproved debt (Recommended)”.
- J-reasoning: current-chat message beginning “Lastly, it makes no decisions solely based on its training data”.
- J-skills: current-chat message beginning “And ensure it is utilizing skills to reinforce whatever approach it takes”.
- J-process: current-chat messages beginning “use sub agents to work in parallel”, “You have just come back from compacting” and “If you can suggest nothing else”.
- J-location: current-chat messages beginning “By this directory, I meant” and “Write it into the directory I told you”.
- J-laptop: current-chat message beginning “Do not over-engineer this”.
- J-plan: current-chat message beginning “That tells me that you are vibing as you go”.

Current-chat openings identify source messages; descriptions above summarize requirements rather than impersonating verbatim quotations. Opened local skill files guide preparation; reading them does not establish completion of their full workflows or a passed formal review. Source: this specification's preparation record. ˢʳᶜ
