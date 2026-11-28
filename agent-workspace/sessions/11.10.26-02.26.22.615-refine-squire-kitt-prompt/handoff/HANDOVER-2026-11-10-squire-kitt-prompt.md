# Handover: refining the Squire KITT prompt (2026-11-10)

From session cf6a3d03 (Claude Code desktop, model Opus 5.5 by Jackson's /model). Jackson asked: "continue your work in a new session window".

## Objective
Refine Jackson's /jx-prompt-refining request (word for word in `subagents/01-train-review-prompt/request.txt`) into a prompt an agent can run, get it through Battery's review train (bat-code-review-workflow), then Copilot, then his approval. The prompt is NOT to be run until he says so.

## Where everything is
- Every answer of his, word for word: `/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/memory/jackson-answers-record.md`, from the heading "## Squire team-facts prompt" to the end. Write each new answer there at once (jx-query names this file).
- The prompt, in four pieces (home copy): `subagents/02-train-review-pieces/piece-1..4-*.md` in this session folder.
- Review copies (the train's helpers may write only in battery-harness and scratch): `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/workspace/reviews/2026-11-10-squire-kitt-prompt/` with `request.txt`, `criteria.txt`, `piece-list.json`, `station4-launch.txt`.
- Model research record: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/workspace/research/2026-11-10-which-claude-model-tier-sonnet-5-5-or-op/` (check PASS).

## State (recheck before acting)
- Round 1 (whole draft, cap 10) and round 1 by pieces (cap 40 each) all BLOCKED: helper limit, and the fixer was refused writing in agent-workspace. Those runs are closed. Total helper tokens so far: 5,022,293.
- Round 2 running now (job `squire-kitt-prompt-r2`, window 4, root = the review-copies folder), launched from session cf6a3d03, one Workflow per piece at maxAgents 40:
  - seq 1 piece-1: train run 2026-11-10-670a8177, task wzgrp37e5, workflow folder wf_dfb76b78-feb
  - seq 2 piece-2: 2026-11-10-ebf46b6b, task wg8rfzluo, wf_fe336730-81d
  - seq 3 piece-3: 2026-11-10-46c39bf6, task wgu0escff, wf_532b764a-4b0
  - seq 4 piece-4: 2026-11-10-f5a99a4d, task wvtgd9pec, wf_337d02db-fd1
  - Workflow folders: `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/cf6a3d03-27fc-40dd-bfdc-b1b4f825bcbf/subagents/workflows/<wf_...>`; each result object lands in `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/cf6a3d03-27fc-40dd-bfdc-b1b4f825bcbf/tasks/<task>.output` (JSON with a `result` key). These runs belong to session cf6a3d03 and cannot be resumed from another session.

## Next steps
1. For each finished piece: write its `result` object to `review-<seq>.json` in the review-copies folder, then from battery-harness run `python3 -I tools/bat_train.py after-review --run <train run> --result <that file> --root <review-copies folder> --files <piece file> --workflow-dir <its wf_ folder>` and follow its NEXT line.
2. Bring all four results to Jackson together, one multiple-choice question at a time (jx-query; recommendation last; fields How it works / Pros / Cons / Fixes / Source).
3. If pieces pass: Copilot station 6 (`tools/copilot_check.py prepare ...`); a send needs his message "yes <run code>". Then approval (station 9), then copy approved pieces back to the home folder and reassemble one prompt file.
4. Questions still his: which stop order governs (confirmed Done when names list, digest, onboarding; his later answer put a context run before the digest); the exact names of the three GitHub repositories.

## Rules in force
Battery AGENTS.md (all), plus his: questions only through the question box, one per message; quote him exactly; mark own choices (mine); no inference, gaps to him or left blank; helpers on Sonnet or Haiku with model and effort named; git writes need his yes; report cost before spending.

## Not done / known issues
- The full /jx-handoff ten-point check was not run for this handover (mine: kept short for a same-day continue); say so if he asks for a compact.
- The train has stopped at its helper limit in every recorded run; that is the review-train session's work, not fixed here.
- The sequential-thinking server needed a fresh sign-in at the last use.
