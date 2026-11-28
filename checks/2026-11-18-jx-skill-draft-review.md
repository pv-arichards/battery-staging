# Independent review: jx-codex-query draft

Reviewed `/private/tmp/jx-codex-query-review/SKILL.md` against the installed Codex skill, Battery's `jx-query` skill, and the user's directions in this conversation. This is a document review, not a live test. No decision-matrix result or deployed-skill behavior was checked.

## Findings

1. **Potential redundant questions.** Draft line 14 says to ask whether previously stated words still apply before asking about a subject already addressed. Draft line 13 says not to ask Jackson to repeat a settled decision; Battery `jx-query` lines 16–19 likewise instructs agents to follow a ruling that settles the issue. Asking whether an already settled ruling still applies merely because the same subject recurs could re-open settled decisions. Fix: ask about an earlier statement only if its applicability or meaning remains genuinely unresolved after checking context; otherwise follow it.
2. **Scope of the matrix remains underspecified.** Draft line 16 says to run a matrix before presenting researched solutions for a decision, but does not explain what happens when a clarification has no genuine alternatives to compare. The user said simple operational questions go to the coordinator and directed the agent to gather inputs before the matrix; those statements do not settle every such case. Fix: preserve the user's existing matrix requirement without inventing an exemption, and mark cases without comparable alternatives as unresolved rather than manufacturing options.

## Prior findings rechecked

- Draft line 8 now discloses differences in sequencing and preliminary questions, as well as routing and delivery; it states that Battery-specific marks are unmet when their exact calls did not occur.
- Draft line 13 says the coordinator resolves questions within its sources and authority, addressing the identified routing-loop risk.
- Draft line 16 distinguishes preliminary input-gathering from the final options question and reuses recorded feedback.
- Draft line 20 limits the chat override to the scope of Jackson's direction and retains higher-priority rules.
- Draft line 15 now addresses a recommendation that evidence does not fully settle.

## Limits

The review did not verify the original source of each historical Battery ruling, exercise any question picker or decision-matrix service, or independently establish that the written instructions will produce the intended behavior. The installed file was not edited by this reviewer.

## Recheck against later correction

- **Settled decisions: prior finding superseded in part.** The current draft limits confirmation of prior words to when their applicability is genuinely unresolved. Jackson's later exact direction in `checks/2026-11-18-jx-query-interview-correction.md` says that if an agent is going to ask him a question, it should confirm what he already stated about that subject and ask whether it is still his view or needs correction. The draft's limitation is narrower than that direction. Fix: do not ask an otherwise unnecessary question solely to reconfirm a settled decision; when a question is already needed about a subject he addressed, present the relevant prior words and ask whether they still apply or need correction.
- **No genuine alternatives: addressed as a hold.** The draft now says to report the unresolved gap and continue independent work without inventing choices or a matrix result. This does not establish an exemption from the matrix and does not resolve the gap itself.
- **Continuity: remaining gap.** The correction record says to keep working toward the main task without stopping at each subtask. The draft says to continue independent work while waiting or when no alternatives exist, but does not explicitly cover ongoing work after ordinary completed subtasks. Fix: add that the agent continues authorized independent work toward the main task without waiting for another start instruction after each subtask, while respecting real blockers.

This recheck remains a document review; no live behavior or matrix result was tested.

## Final targeted recheck

- **Prior words:** addressed. The current draft says that when a question is needed about a subject Jackson already addressed, quote his relevant words and ask whether they still apply or need correction; it also says not to create a question merely to reconfirm a settled direction.
- **Continuity:** addressed. The current draft says to advance the authorized main task after each completed subtask without waiting to be relaunched.

This targeted recheck assessed these two findings only; it did not run a live test.
