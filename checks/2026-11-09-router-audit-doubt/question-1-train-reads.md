# Open question 1: how the review train reads rounds 2 and 3 (prepared 2026-11-09, after the compact)

Purpose: the sourced material behind the question-box question. Nothing here is approved by Jackson.

## The conflict, both sides his words
- 2026-11-06, written into the train: "Rounds 2 and 3 review only what changed since the last round, not the whole file again." (B/.claude/skills/jx-audit-tree-shake/reference/verdicts.md line 21; code at workflow.js lines 311-312, 330-340, 379-380: whole-work finders run only in round 1; later finders are told "Review only these lines").
- 2026-11-09, asked as "Edit review ... How should edited plans be reviewed?": "Edits, whole plan re-read (Recommended)" (R = ~/.claude/plans/battery-skill-suite.md line 370).
- Evidence behind the 11-09 pick: Squire review-causes-2026-10-31.md line 7 (cause B "Made by a patch"), line 63 ("B: 12" of 44), line 64 ("Round 7 (reviewer 1) signed off after reading only the changed lines; the two fresh reviewers then found 17 must-fixes").
- Cost fact: the router plan's round 1 audit used 40 helpers and stopped BLOCKED at the cap, rounds 1 (J/checks/2026-11-09-router-restart-plan-audit.json: verdict BLOCKED, rounds 1, agentsUsed 40).
- The train already separates work by `kind`: "built" or "writing" (reference/inputs.md line 9).

## Options
A. Keep the train as is; reword AGENTS.md line 63 and memory to match.
B. Train unchanged; one fresh whole-plan reviewer after each round, its findings fed to the next run as outsideFindings.
C. Train re-reads the whole work every round, code and writing.
D. Hybrid: whole re-read in rounds 2-3 for kind "writing"; changed function plus callers stays for kind "built".

## Decision matrix (session train-reads-2026-11-09-postcompact; two runs, disagreement 0)
Weights: his words 5, patch faults 5, helper cost 3, locked-file risk 3, one verdict 2.
Weighted totals (computed from the scores): D 145, B 140, A 82, C 77. D and B are within 4 percent: close; the matrix does not separate them.

## Red-team of D
Session 1ef113e9-99f2-4ef8-be1e-1315f13ff002 (skeptic, pessimist, contrarian, auditor). Results: see below once retrieved.

## Red-team of D (4 of 4 perspectives analysed, all rated critical)
- Cost: round 1 already hit the 40-helper cap with 21 calls not made; more reading in rounds 2-3 makes the cap bite harder (pessimist, contrarian).
- Evidence base is one Squire plan (skeptic: "n=1"); fresh reviewers, not re-reading, may be what caught the 17 (skeptic). Note (mine, reasoning): train helpers are already fresh each round, so D gives fresh eyes on the whole plan.
- Locked-file change risk and copy-back control (auditor, pessimist); the train trusts the fixer's own report of what it changed (auditor), which is a weakness of changed-only reading, not of D.

## Fairness check (fresh Sonnet helper, 2026-11-09): fixes applied
- A and a "round 3 only" option re-ask what R:370 already settles for plans ("every round's reviewers read the whole plan"), so they are not offered (AGENTS.md "You are never the client": a question his words answer is not asked again). He can still type either in Other.
- B corrected: outsideFindings was built for Copilot's findings and goes through the train's checkers and fixer (inputs.md line 20); and "The run gets a fresh 3 rounds (D3)" (inputs.md line 20), so B restarts the round count each time, against the 3-rounds-at-most rule (AGENTS.md line 63). This corrects the matrix score for B on "one verdict" (3 to 8, B total 150 vs D 145) but adds the round-count conflict the matrix did not score.
- C: "up to three times" removed (no source); kept the sourced cap fact only.
- Hidden choices named in each option; jargon glossed in the question.
- Added hybrid E (B now, D later), matrix 130.

## Recommendation: D, because it is the only option that keeps R:370 for plans, keeps the 11-06 code rules, and keeps the 3-round count (B and E restart it, inputs.md line 20). Not settled by sources: whether his 11-06 words were meant to cover writing; R:370 is newer and asked about plans, and the global rule says the newest accepted example wins (~/.claude/CLAUDE.md "Precedent first").
