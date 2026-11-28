# Battery ecosystem — requirements capture

Date: 2026-11-13. Status: bounded capture check and correction recheck returned; not an approved design, acceptance standard, implementation plan or operational clearance.

## Authority and current stage

Source is Jackson's current conversation, especially the messages identified by their opening quotations below. This record paraphrases requirements; it is not a verbatim transcript or a replacement for existing approved requirements. ˢʳᶜ

Source chat: **Refine the Codex supervisor**, ID `01a1cbb0-4d27-7063-a094-8fad5927b354`. Successors can discover the Codex app `read_thread` tool, read this chat and locate messages by the opening quotations; paginate if needed. If the source is inaccessible, report that limit rather than treating this paraphrase as the full transcript. Exact critical excerpts preserved below supply additional context, not a complete transcript. Chat identity is retained in this session's environment/history; excerpts are from the visible user messages. ˢʳᶜ

> “I don't have to constantly monitor the output of work from agents”
>
> “when that agent begins to drift, it knows exactly where to look to get it re-synced and continue to execute”
>
> “the mechanisms that are put in place to force agents to do things right the right way during planning and execution phases means that there is less that a code-reviewed agent has to Flag.”

- S1: “Should we overhaul the existing battery, or do we start from scratch in a new folder?” — whole-system strategy, research, peer challenge, dependencies, lifecycle, continuity and balanced safeguards.
- S2: “Yes, you need to understand all of that. I mean all of it” — complete ecosystem is the end goal; flesh it out and expose gaps before selecting mechanisms.
- S3: “You're missing a bit about a self-improving system” — incident learning, root correction, reusable knowledge and upstream prevention are required parts of that goal.
- S4: “Now what is your adversarial opinion” — corrections and enhancements must rest on evidence; assistant recommendations are not client decisions.
- S5: “If you have captured everything that we need before moving to the next step” — check readiness; do not advance with known prerequisite gaps.

Current authority covers capture, research and readiness assessment. S3 brings learning into the ecosystem's intended scope; it does not approve autonomous changes to rules, implementation or model training. Older self-improvement deferral text is historical for this discussion's scope, not authority to omit learning. Existing execution, formal-review and acceptance holds are not lifted by S5. ˢʳᶜ

Native source retrieval was exercised this turn using `read_thread` on the named chat. [Exact retrieved user messages](../work/ecosystem-source-messages.json) preserve the eight returned turns' user text, including S1–S5 and the reduced-monitoring requirement. This establishes source access in this session, not future availability or a whole-chat audit. ˢʳᶜ Source: actual tool response.

Expanded preservation after Jackson's “proceed to be able to honestly claim it then”: [discussion archive](../work/discussion-archive/INDEX.md) retains selected original user/assistant message records from both discovered local logs and a readable transcript, including question-call records and the screenshot. The manifest defines the exact snapshot boundary. This supersedes the eight-turn export as the broad preservation source; it does not claim that all historical requirements have already been reconciled into E01–E15. ˢʳᶜ Source: archive artifacts and manifest.

## Requirement coverage

Each row is a paraphrase of S1–S3, not a selected implementation. ˢʳᶜ

| ID | Required outcome | Source |
|---|---|---|
| E01 | Engineer the connected Battery ecosystem: infrastructure, framework, philosophy, methods and workflows; carry prompts from reception to results meeting Jackson's standard while reducing his need to constantly monitor agents. | S1–S2 and preceding “Is this framework the right idea?” message |
| E02 | Understand actual model behavior using research, implementation and observation; distinguish root causes from symptoms and unsupported causal stories. | S1 |
| E03 | Examine what failed, what worked, what to retain, stop and improve; compare overhaul, selective replacement and a new-folder rebuild before choosing. | S1 |
| E04 | Preserve the whole-system view, dependency relationships and indirect effects; then partition work into manageable components with explicit upstream/downstream obligations. | S1 |
| E05 | Make intake and preparation repeatable: clarify purpose, scope and success; determine required reads, consultation, research, confirmation, documentation and setup. | S1 |
| E06 | Determine appropriate skills, model/effort, agent count and responsibilities for the work; consider effectiveness, efficiency and coordination cost. | S1 |
| E07 | Specify conditional execution paths, required prerequisites, outputs, failure branches and evidence for advancement and completion. | S1 |
| E08 | Preserve original scope and exact work state across pre/post-compaction, interruption and successor handoff; also provide an explicit route to detect/reorient in-session drift and resume against the original scope. Make resynchronization explicit and testable. | S1 |
| E09 | Maintain indexed, findable documentation and knowledge that agents can use to recover context and continue work. | S1 |
| E10 | Compare worker self-checking, a following checker and supervisor oversight; prevent avoidable mistakes upstream and reduce review correction work. These mechanisms are candidates, not all selected. | S1 |
| E11 | Balance safeguards: identify failures without excessive blocking, duplicated checks or unnecessary intervention; support legitimate completion. | S1 |
| E12 | Use applicable reasoning skills, primary research and independent peer challenge; do not let one agent become sole architectural authority. | S1, S4 |
| E13 | Use observation, logging, diagrams, tests and appropriately authorized experiments to evaluate the system and its interactions. | S1 |
| E14 | Learn from incidents: investigate root issues, make verified corrections, document reusable knowledge and use relevant past failures during future planning, execution and diagnosis. Translate verified lessons into preventive planning/execution mechanisms and contingency plans, so avoidable defects are addressed before review. The particular mechanisms remain unselected. | S3 |
| E15 | Complete the recurring planning → execution → review → deployment → learning/improvement cycle; evaluate declining recurring defects, faster remedy and less preventable review rework while preserving quality. | S3 |

## Evidence-backed candidates, not adopted policy

The preceding adversarial response proposed: verification before promoting lessons; prevention plus containment/recovery; mandatory evidence/permission checkpoints with flexible methods; reviewer evaluation; relevant retrieval and retirement of lessons; reconciliation with actual execution state on recovery; balanced improvement measurements; and evidence that extra agent layers earn their cost. Jackson has requested readiness checking, not explicitly adopted these mechanisms. ˢʳᶜ Source: S4–S5 and the immediately preceding assistant response.

Research input: [learning-loop evidence challenge](../work/learning-loop-evidence-challenge.md). It records primary sources and read limits. Research supports particular methods and failure modes; it does not demonstrate this combined Battery system. ˢʳᶜ

## Remaining readiness gaps

| Gap | Consequence | Next action |
|---|---|---|
| Fresh omission/authority checking found three capture gaps; the independent recheck reports them textually addressed. Root also exercised native source retrieval and preserved the returned user messages. | Bounded evidence of capture fidelity; not exhaustive design or formal clearance. | Use [the findings and recheck](../work/ecosystem-capture-check.md) and source messages as the strategy input. |
| Existing Battery implementation and the seven task owners' latest records have not been reconciled against E01–E15 in this turn. | No evidence-based rebuild choice, ownership map or implementation order yet. | In strategy analysis, inspect current assets and dependencies; distinguish working, partial, proposed and obsolete pieces. |
| Full ecosystem acceptance criteria, change authority for learning, resource policy and architecture remain undecided. | No implementation-ready specification. | Research factual constraints first; bring concrete client-owned decisions through the agreed interview process. |
| Assistant safeguards remain proposals. | Cannot enforce or silently insert them as accepted requirements. | Preserve their evidence and tradeoffs for strategy review. |

These gaps are disclosed boundaries, not a demand to solve implementation questions before strategy research. The immediate checkpoint is faithful capture and independent coverage checking. Strategy analysis follows that checkpoint; implementation does not. This staging is a proposed interpretation of S5, not a newly approved lifecycle. ⁱⁿᶠ Fix: check it against Jackson's instruction and retain any disputed transition as held.

## Successor instructions

### Initial cross-owner reconciliation — next-stage prerequisite

The current-state section of [Battery SDLC/MVP SPEC](/Users/andre.richardson/Documents/Codex/2026-11-11/battery-sdlc-mvp-criteria/outputs/SPEC.md) was inspected this turn (opening 50 lines only). It records Claude orchestration, Codex supervision/review, no duplicate routine checker, Jury responsibility for larger plans with cutoff open, and detailed ownership retained by Jury/supervisor. These are attributed current-owner records; their linked original decisions were not independently reread here. ˢʳᶜ

Follow-up: DECISIONS U2052/U2771 and their corresponding SESSION-REQUESTS entries were opened. The recorded exact words are “The checker can be substituted for what I'm currently created via the supervisor” and “Codex is supervising Claude. Claude is the orchestrator. Codex is the reviewer.” U2154 also records current desktop use and future Squire integration, with CLI transport tentative; this deployment distinction must survive strategy development. ˢʳᶜ

Consequently, E10's following-checker brainstorming is not permission to override the recorded role decisions. A new ecosystem specification must reconcile with the existing Battery-wide owner rather than silently duplicate or take over that assignment. No rebuild choice or owner reassignment is established. ⁱⁿᶠ Fix: complete the remaining cross-owner requirements comparison before presenting an integrated strategy; bring only a genuine unresolved conflict to Jackson.

Readiness disposition: the reported capture defects are corrected, but advancement to a selected strategy/design remains held on cross-owner reconciliation. Read-only reconciliation is authorized preparation and has begun. No implementation stage has opened.

Read this file and its source messages before narrowing the task. Keep the original supervisor obligations and historical receipts available; do not restart old CLI/auth, frozen-packet or R3 work merely because older records name it as next. Do not edit frozen artifacts to make them appear current. This capture does not retire obligations, install a framework, choose a rebuild, change other chats' assignments or authorize execution. ˢʳᶜ Source: S1–S5 and retained task-specific approval boundaries in the conversation.

Next permitted work: verify this capture against the conversation; correct substantive omissions; then assess readiness for evidence-based strategy. Do not claim universal completeness, Sound or operational readiness from this document.
