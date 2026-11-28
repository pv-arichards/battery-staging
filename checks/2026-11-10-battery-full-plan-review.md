# Battery whole-path plan — independent review

## Verdicts

- **Research-plan readiness: PASS for the bounded evidence-design investigation only.** The revised table retains the previously omitted confirmed requirements and makes their proofs or unresolved decisions visible. No blocking contradiction prevents the proposed read-only investigation; the findings below constrain its deliverable before implementation. ˢʳᶜ Sources: revised plan, “Goal and authority”, “Next piece in detail” and “Completion rule”.
- **Requirements coverage: PASS at whole-path research-roadmap level; detailed implementation coverage remains incomplete.** Exact inputs, correction, outside review, approval, connected work, restart, automatic start and the retained intent constraints are now mapped. The contract must preserve the existing detailed protocol or bring any proposed change to Jackson. ˢʳᶜ Sources: revised plan, retained-requirements table and “Whole path”; workflow skill, “Stations, in order”.
- **Implementation feasibility: INCONCLUSIVE; implementation remains blocked.** The plan explicitly leaves controller ownership, input boundaries, available hosts and runner selection to research. Official documentation establishes available patterns, not Battery’s usable permission boundary or live integrations. ˢʳᶜ Sources: reviewed plan, “Next piece in detail” and “Completion rule”; Microsoft links below.
- **Engineering quality of the planning structure: PARTIAL.** Failure guards and ordered outcomes are present. The next research piece lacks an explicit evidence checklist and named pending decisions, and recovery is introduced after the first runnable path. ˢʳᶜ Sources: reviewed plan, “Pre-mortem”, “Whole path”, “Next piece”; Addy skill, “Write Tasks” and “Verification”.

## Implementation blockers and research deliverable requirements

Reopened the entire current section after the author added the retained-requirements table. That new evidence closes the original coverage finding at research-roadmap level. Findings 2–3 are requirements for the next investigation and contract, not reasons to forbid that investigation. An unresolved proposed choice is not a deleted requirement. ˢʳᶜ Source: revised plan, “Goal and authority” through “Completion rule”.

### 1. Confirmed protocol is not fully carried into the current proposal

**Resolved for research-plan readiness by the retained-requirements table.** The account below preserves the initial finding and its evidence; it no longer describes the revised table as absent. Detailed protocol preservation remains a contract check, including Copilot consent and recorded retry rules. ˢʳᶜ Sources: revised plan, retained-requirements table; workflow skill, stations 6–8.

The confirmed intent requires author self-check, exhaustive first round, a separate checker, three rounds and one re-plan, a watcher for skipped/blocked/failing/looping/wasteful/drifting work, no draft-limit hits, no round-two blockers, and tokens below 783,079. It applies across projects using the existing single installation method. The initially reviewed draft omitted explicit outcomes for these requirements; the revised retained-requirements table supplies them. ˢʳᶜ Sources: intent.md, “Outcome”, “Success”, “Applies to”; interview-log.md, Q1–Q4; original and revised current section opened this review.

**Remaining contract check:** preserve each requirement or name the exact client decision needed to change it. Include the existing Copilot-send consent step, one-file review rule, outside-review correction limits and no-skip rule from the workflow skill. Do not ask Jackson to repeat decisions already recorded. ˢʳᶜ Sources: workflow skill, stations 4, 6 and 8; Battery AGENTS.md, “You are never the client” and “Test what Jackson asked for”.

“Jackson finds nothing it missed” is an accepted success criterion in the record; finite evaluations do not establish a universal guarantee of finding every defect. Anthropic states that no single evaluation layer catches every issue. **Revision:** retain his desired outcome, distinguish measured acceptance from an unproven universal guarantee, and put any proposed change to his criterion to him. ˢʳᶜ Sources: intent.md, “Success”; [Anthropic, holistic evaluation](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).

### 2. The next research piece needs an explicit stopping decision

The next piece promises an execution/evidence contract and comparison of two arrangements. The completion rule asks Jackson to review phases, but the plan has no compact list separating answers already held in the record, research-owned unknowns, and choices reserved for Jackson. “Actual supported agent host” is not an enumerated support scope. ˢʳᶜ Source: plan, “Next piece”, piece 6 and “Completion rule”.

**Revision:** finish the next piece with a gate: an inventory of available hosts and identities; tested write permissions for controller/evidence/approval records; one candidate arrangement against every matrix row; a second arrangement against the same rows; unavailable tools/services; remaining failures; and the exact proposed client choice. Research findings do not authorize implementation. Supported hosts and any reduced protection/scope require explicit adoption after the record is searched. ˢʳᶜ Basis: plan’s own next-piece requirements; Battery AGENTS.md, “Never water down Jackson’s request”, “You are never the client”; Addy, task acceptance/verification checklist.

### 3. Recovery and shared-state requirements must constrain the first runnable piece

The plan schedules recovery as piece 5 after pieces 1–3, although piece 1 creates evidence, piece 2 performs corrections, and piece 3 invokes outside review and records approval. Its pre-mortem already identifies duplicate paid calls/edits/approvals and shared-file changes. ˢʳᶜ Source: plan, pieces 1–5 and “Pre-mortem”.

**Revision:** add to the next evidence contract the operation identity, saved-state ownership, interrupted/uncertain result behavior, concurrent-record update rule and proof invalidation rule. Prove these for each newly introduced durable operation; retain piece 5 for the complete restart exercise. Include missing/corrupt records, duplicate starts, change-and-restore during execution, and connected workers modifying the same evidence store. This is a proposed guard, not a claim that a particular mechanism already works. ⁱⁿᶠ Reason: the contract and runtime experiments are not yet available. Fix: specify and probe these boundaries in the next research piece before selecting the runner.

The plan already requires rejection when work changes during a test, but it must not count before/after file equality alone as proof that the tested version remained unchanged. Its execution/evidence contract is the place to establish that property. ⁱⁿᶠ Reason: no selected runtime mechanism has been demonstrated. Fix: test a temporary mutation followed by restoration, and use the observed result when choosing isolation/ownership.

## Coverage map

| Requirement/risk | Current plan evidence | Result |
|---|---|---|
| Exact inputs, invented/stale evidence, changed files | Piece 1 and acceptance matrix | Covered as proposed research; not implemented. ˢʳᶜ |
| Requested behavior, regression, correction and retest | Goal, piece 2, matrix | Covered as proposed outcomes. ˢʳᶜ |
| Separate/outside review and applicable approval | Pieces 2–3, matrix | Covered broadly; exact existing protocol missing as finding 1. ˢʳᶜ |
| Parallel work and final combined checks | Piece 4, pre-mortem | Covered as proposed outcomes; shared records need finding 3. ˢʳᶜ |
| Restart, uncertain side effects, duplicate start | Pieces 5–6, matrix | Covered broadly; earlier contract dependency needs finding 3. ˢʳᶜ |
| Complete real request and negative cases | Piece 7, matrix | Covered as future proof; no feasibility verdict follows. ˢʳᶜ |
| Watcher, rounds, re-plan, budget, install scope | Revised retained-requirements table | Covered for research; cap measurement/scope and installation reconciliation remain explicit contract work. ˢʳᶜ |

## Official-source verification

- [Microsoft workflows](https://learn.microsoft.com/en-us/agent-framework/journey/workflows) supports fixed ordering with agent reasoning inside controlled steps and advises trying simpler patterns first. It does not select Battery’s runner. ˢʳᶜ
- [Microsoft human input](https://learn.microsoft.com/en-us/agent-framework/workflows/human-in-the-loop) supports pausing for an external response. This alone does not establish that the response is Jackson’s approval of exact files. ˢʳᶜ
- [Microsoft execution](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/builder-and-execution), “Supersteps”, explicitly requires synchronization of application-owned shared state; its step barrier does not remove concurrent ordering/race issues. The plan’s shared-state warning is supported. ˢʳᶜ
- [GitHub required checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks) requires the latest commit and accepts success/skipped/neutral; [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) supports stale-approval dismissal. These are design references, not proof for uncommitted local files. ˢʳᶜ
- [SLSA build requirements](https://slsa.dev/spec/v1.2/build-requirements), “Provenance generation”, separates existence, origin and resistance to worker forgery. Applying it as a reference without claiming compliance is appropriate. ˢʳᶜ
- [Python subprocess](https://docs.python.org/3.14/library/subprocess.html) exposes process results; it does not establish isolation from the worker. The plan correctly limits this claim. ˢʳᶜ
- [Matt to-tickets](https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/to-tickets/SKILL.md) calls for independently verifiable complete slices and explicit blocking dependencies. The plan uses these as planning guidance; its phases are not yet implementation tasks. ˢʳᶜ

## Review record and limits

Target: minimal-loop-plan.md, “Current direction after Jackson’s correction” through “Historical work record”; read current text in full. Also opened confirmed intent and interview log, first-repair failure receipt, whole-path assessment, Battery AGENTS.md, workflow instructions, Addy planning-and-task-breakdown, and code-verification plus its verification matrix. Sources above were reopened this review. ˢʳᶜ

The first-repair receipt records a real test passing, target changing, the same test failing, and old proof still routing toward approval. This review read that receipt; it did not rerun the reproduction or certify current implementation. No source/test/config edits, dependency installs, live reviews, external sends or git writes were performed. Repository status was read; existing modified/untracked files were preserved. Only this review receipt was added. ˢʳᶜ

The dedicated reasoning service was not run by this reviewer. This receipt applies adversarial failure-case inspection under code-verification and Addy planning; it does not certify another agent’s claimed skill use. ˢʳᶜ

## Questions for you

No questions from this reviewer. The author must resolve the plan revisions and research-owned unknowns before presenting the remaining client decisions. ˢʳᶜ Basis: findings above and Battery AGENTS.md, “You are never the client”.
