# Implementation Plan: Review train, Step 1 remaining proof tests

Parent plan (approved 2026-11-05): /Users/andre.richardson/.claude/plans/prompt-optimizer-optimize-make-my-zazzy-russell.md
Built with: sdlc-assist:planning-and-task-breakdown, agent-protocols:incremental-implementation, and the reasoning-services sequential-thinking chain (6 thoughts, overall confidence 0.75), on Jackson's instruction.

## Overview
Two questions are still open, and both decide what drives the review train:
- 1(a): do an agent file's own hooks fire inside a workflow step? This is undocumented for workflow steps.
- 1(d): when the script names a model and the agent file names another, which one runs, and is the file's effort level used?

## Decisions
- 1(a) and 1(d) share one workflow run with three independent calls. They use different agent types and different markers, so neither result can affect the other. This needs one opt-in instead of two. (mine)
- Risk first: 1(a) is the hinge. Addition a and the runner choice both depend on it.
- Drift check j moves to Step 0, after Jackson's original helper files arrive. Run now, it would only test the rebuilt helpers, which are due to be replaced, at up to about 1.7M tokens: 2 runs, each with at most 40 helpers at about 14–21k tokens per helper (T/SKILL.md). Whether to also run it now as a baseline is Jackson's call.
- Every probe file, script, `ls` listing, version and transcript is copied into an evidence folder before cleanup. This fixes the 15 claims the separate checker could not confirm in the 1(b)/(e) receipt.

## Task List
### Phase 1: Setup (no model; reversible)
- [ ] Task 1: Evidence folder, probe agent files and hook script
- [ ] Task 2: Workflow script (after loading the workflow-authoring skill)

### Checkpoint A: Jackson's explicit opt-in to run the workflow

### Phase 2: Run and judge
- [ ] Task 3: Run, collect the evidence, and judge each test pass, fail or inconclusive
- [ ] Task 4: Clean up, write the receipt, and have a separate Haiku checker verify it

### Checkpoint B: Receipts shown to Jackson; he picks the runner

## Risks and Mitigations
| Risk | Impact | Mitigation |
|---|---|---|
| The probe skips the `touch`, so 1(a) proves nothing | High | The transcript must show the Bash call. If it is missing, 1(a) is INCONCLUSIVE; retry once with a firmer prompt, then report to Jackson. |
| The auto-mode permission check denies `touch` before the hook runs (a false fail) | Med | The target is inside the scratchpad. The transcript shows whether the denial came from the hook (stderr with the marker) or from permissions. |
| The transcript doesn't record effort when the script sets the model | Med | Report "effort not observable"; don't guess. |
| The new agent file isn't picked up in time | Low | An unknown agent type is refused loudly (T/reference/helpers.md); wait 10 s, then retry once. |

## Open Questions
- Run drift check j now as a baseline of the rebuilt helpers (about 1.7M tokens at most), or only after the originals arrive?
