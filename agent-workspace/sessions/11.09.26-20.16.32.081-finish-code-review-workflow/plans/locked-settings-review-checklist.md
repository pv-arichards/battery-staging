# Review checklist: piece 1, the locked settings file (written before the first draft, 2026-11-09)

Target: plans/locked-settings-plan.md in this folder (not written yet), and the drafted settings file it names.
His words this piece carries out: the build order "Locked settings, then small pieces (Recommended)"; "4, locked settings file" (the size check lives there); "Why should it not cover work started by a / command directly? ... If I'm invoking a skill, it's because you didn't."; "Place it in the agent workspace as specified" (notes live in agent-workspace, not private memory or plan folders); helpers on Sonnet or Haiku only. All in memory/jackson-answers-record.md.
Rules: battery-harness AGENTS.md rules "Plans pass review in three rounds at most", "Only tested, sourced facts", "You are never the client", "Git writes wait for Jackson's yes", "Fail closed; nothing fails silently", "Small pieces, never the whole thing at once", "Point to rules by name".
Facts source: research-notes/locked-settings-facts.md and its research record (check must print PASS).

Each finding gives: the part, blocking or minor, the plan line, the evidence (file and line, or command output), and a one-line fix.

## Script checks (run before any reviewer sees the draft)
- S1. Every settings key in the draft is quoted from the saved Claude Code docs (record quote id), with the doc's own wording for what it does.
- S2. The drafted file parses as JSON, and is checked by Claude Code itself where the docs give a way (for example a test run with a settings flag in a scratch folder), with the output saved.
- S3. Every path in a deny rule exists or is named as a folder to protect; ~ and wildcards are written the way the docs show.
- S4. Every quote of Jackson matches the record exactly (fixed-string search).
- S5. Every fact sentence in the plan has a source or is marked ⁱⁿᶠ with the reason it could not be sourced.
- S6. Every rule is pointed to by name, never by line number.

## Reviewer parts (one fresh reviewer per part, side by side)
- A. Facts: each claim about how the file works (path, who can write it, precedence, what each key does, what it would switch off) matches the saved docs.
- B. His words: every setting traces to his words or a rule; anything that is my choice is marked (mine) and goes to him as a question; nothing he decided is dropped (slash-command starts covered; notes in agent-workspace; Sonnet or Haiku helpers).
- C. What it breaks (pre-mortem): for each setting, what stops working (hooks in ~/.claude/settings.json and battery-harness/.claude/settings.json, the review train's watcher, auto mode, plugins), with a guard or a question to him.
- D. Safety and undo: the file is tested before he installs it; he installs it himself (admin rights); undo steps live in a file beside it; no git write, no settings change by an agent.
- E. Plan shape (planning-and-task-breakdown): small tasks, each with a check that fails first, files named, checkpoint with Jackson before install; only this piece planned.

Pass rule: a round with no new blocking item, every minor item fixed or listed as open. At most 3 rounds; if round 3 fails, stop and tell Jackson what is open.

## Round log
(none yet)
- **Round 1 (draft 1)**, started 2026-11-09: script checks run by the author (S4 quotes 9 of 9 found in REC; S6 no line-number pointers; every section under 100 lines). Five fresh Sonnet medium reviewers, one per part A to E, notes J/checks/2026-11-09-locked-settings-plan-r1-{A,B,C,D,E}.md; red-team session ceddb6fd-119a-4136-bd15-34ae8a00ce72 (skeptic, pessimist, auditor). Prototype: the research's own live tests of the deny rule and hooks (research record C23, C42, scratch-t2, scratch-t4).
- Round 1 result: FAIL, 20 blocking (A 4, B 2, C 4, D 4, E 6). Red-team: only the auditor lens ran (skeptic and pessimist failed, CoTProcessingError); its new point (remove a guard, write, restore) added to the failure table; its claim that Write is unrestricted is wrong (Edit(path) covers Write, RR C20). Separately fixed: jx-query and jx-prompt-refining repointed from ~/.claude/plans to REC (finding C-B1). Draft 2 edits draft 1.
- **Round 2 (draft 2)**: five fresh Sonnet medium reviewers, whole plan each, notes J/checks/2026-11-09-locked-settings-plan-r2-{A..E}.md; red-team retry session 5809bab7-867f-46b1-b0fa-dad5d7b96760 (skeptic, pessimist). Author script checks: quotes all found (one option-text phrase reworded as a description, not a quote); no line-number pointers; every section under 100 lines.
- Round 2 result: FAIL, 14 blocking (A 1, B 2, C 3, D 4, E 4; several the same task-number error). Draft 3 edits draft 2 (draft 2 kept as locked-settings-plan-draft-2.md). **Round 3 (draft 3, the last)**: three fresh Sonnet high reviewers (A+B, C+D, E), whole plan each, notes J/checks/2026-11-09-locked-settings-plan-r3-{AB,CD,E}.md. If round 3 fails: stop and tell Jackson what is open.
- Round 3 result: FAIL, 11 blocking (AB 2, CD 4, E 5). Blocking counts by round: 20, 14, 11. STOPPED under the three-rounds rule; Jackson told what is open (notes J/checks/2026-11-09-locked-settings-plan-r3-*.md). Nothing built or installed.
