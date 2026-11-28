# Battery review workflow assessment

## Current verdict

The code review workflow has unresolved failures. The first repair is incomplete. The later audit reproduced acceptance of old passing test proof after the code changed and the same test failed. Earlier passing test results missed this case. ˢʳᶜ [Independent reproduction](/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-10-code-verification-first-repair.md)

This assessment covers the review workflow and its inspected control steps. The rest of Battery has not received a complete assessment in this chat. The existing records do not establish that the whole system should be discarded.

The current research and planning draft is at the start of the [active plan](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/plans/minimal-loop-plan.md). It preserves the confirmed requirements, official sources, failure tests, dependencies and unresolved execution boundary. Implementation remains stopped while that boundary is assessed.

## Required path

Jackson’s confirmed intent requires author checks, separate review and corrections, outside review, and his approval. His latest request requires examining the path whenever an agent claims code is completed. ˢʳᶜ [Confirmed intent](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-05-bat-code-review-workflow/intent.md) and the current chat.

Required/proposed path — code claimed finished → agreed requirements → test the exact code → separate review → corrections and retest → test connected files together → outside review → Jackson approves the unchanged code.

The connected-files check is a proposed guard for the observed gaps below. It has not been adopted as an implemented feature.

## Whole path

| Step | Evidence and current limit | What would establish it |
|---|---|---|
| Start review | The inspected user-level Claude Stop hooks notify, check displayed commands, and judge wording. They do not invoke Battery’s review. This is source inspection, not a live trigger test. ˢʳᶜ | Observe an actual completion claim enter review before it can be presented as approved. |
| Test the current code | Failed or missing reported results are rejected. Old passing proof can still be accepted after a code change. Reproduced failure. ˢʳᶜ | Pass the exact changed-code reproduction in the independent audit. |
| Review, correct, and retest | Local stand-in cases pass. Historical runs exhausted their helper limit without fixes. A successful live complete repair has not been established by this assessment. ˢʳᶜ | Finish one real correction and retest within the agreed limits. |
| Work side by side | Separate review runs are allowed. The job completion code checks individual approved files, without executing a final combined test. This is source inspection, not an observed collision. ˢʳᶜ | Prove connected files work together and overlapping changes cannot invalidate another review unnoticed. |
| Outside review | The wrapper and local tests exist. Earlier live history includes a Copilot failure caused by an agent-written criterion asking read-only review to prove command execution. ˢʳᶜ | An available outside reviewer checks saved test output and the same code version, under Jackson’s agreed requirements. |
| Jackson’s approval | The wording check verifies a later exact message, without requiring affirmative approval of a particular run. Source inspection and an earlier local negative check exposed this gap. ˢʳᶜ | Refusal, a question, and approval for another change must all be refused. Explicit approval of the unchanged reviewed code must succeed. |
| Resume interrupted work | Manual pickup records exist. Automatic safe recovery across the complete path has not been demonstrated in the assessed evidence. ˢʳᶜ | Interrupt and resume a real review without skipping checks or losing a pending decision. |

Sources for these rows are the [workflow instructions](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/bat-code-review-workflow/SKILL.md), [Claude settings](/Users/andre.richardson/.claude/settings.json), [review code](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/workflow.js), [approval and completion code](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/train_ledger.py), [historical failed runs](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-05-bat-code-review-workflow/state.md), [earlier live run record](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-05-bat-code-review-workflow/task_plan.md), [manual pickup record](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/handoff/RESUME-NOTES-2026-11-10.md), and [current independent audit](/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-10-code-verification-first-repair.md).

## What went wrong in this chat

The whole assessment was displaced by a local repair. The local checks passed, but the accepted requirement that old proof must fail after a code edit was not exercised. Calling the repair complete exceeded the evidence. The independent audit exposed that missed requirement. ˢʳᶜ [Accepted repair and correction](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/plans/minimal-loop-plan.md)

## Next evidence required

The first unresolved question is whether the actual execution path can produce trustworthy proof tied to the exact tested code. Proposed next work is to establish that mechanism against the already failing reproduction before another completion claim. This proposal is incomplete until the execution path and its limits are inspected. No promise of success or completion time is supported.

Passing this one check would establish one part of the path. The other rows still need their own evidence, followed by one complete real-work run. This is the basis for deciding what to retain or replace in Battery.
