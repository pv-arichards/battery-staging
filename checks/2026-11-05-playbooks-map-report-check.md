# Check: Playbooks and skills map (report) against research notes

Report checked: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-05-bat-code-review-workflow/reports/Playbooks and skills map.md`
Notes folder: `.../2026-11-05-bat-code-review-workflow/research_notes/Playbooks and skills map/`
Jackson's words file (HW): `.../2026-11-05-bat-code-review-workflow/his-words-session.txt`
Date: 2026-11-05. Checker: separate read-only agent (Haiku 5.5, effort default). Only this file was written.

## Method

1. Extracted all 155 double-quoted strings (6+ characters) from the report, in document order. Script: `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/b13933bd-de01-44bb-aebb-225dc8e0ce43/scratchpad/pick.py`.
2. Ran `python3 -I` with `random.seed(7)` and `random.sample(list, 25)`.
3. For each pick, located the report's cited notes file and grepped the exact words (case noted when different). Jackson's quotes were checked against HW, using the timestamp header above each line.
4. Five picks had their original source opened (AGENTS.md, workflow-gate.md, workflow-orchestrator SKILL.md).

## Items

| # | Report line | Quoted or cited item | Verdict | Evidence |
|---|---|---|---|---|
| 1 | 122 | "Do not pause to check in" (SDD-SRC:17-18) | CONFIRMED | process-playbooks.md:61 has the exact words, cites SDD-SRC:17-18 |
| 2 | 31 | "Sounds good" (INT:93-101) | CONFIRMED | quality-skills.md:80 has "Sounds good" inside the INT:93-101 step |
| 3 | 130 | "Only report issues with confidence >= 80" (code-reviewer.md:33-41) | CONFIRMED | review-playbooks.md:97 has the exact words with (:33-41) |
| 4 | 13 | "Block live (today wins)" (HW 05:45, 06:05) | CONFIRMED | HW line 102, under header 2026-11-05T06:05 |
| 5 | 15 | "Update it into the train" (HW 06:20) | CONFIRMED | HW line 126, under header 06:20 |
| 6 | 191 | "NOT OPENED" (notes' own label) | CONFIRMED | review-playbooks.md:5, :65, :127; quality-skills.md:3 use the label |
| 7 | 27 | "Declined to judge" (code-reviewer.md:43-48) | CONFIRMED | process-playbooks-remainder.md:99 has the exact words and lines 43-48 |
| 8 | 126 | "a more capable model" (fix-loop.md:29-34) | CONFIRMED for the quote; range not checked | process-playbooks.md:46 has the exact words. The notes cite fix-loop.md:1-77 there, not 29-34. Fix: open fix-loop.md and confirm 29-34 |
| 9 | 155 | "forced re-plan" (GATE:176) | CONFIRMED | structure-skills.md:113 cites GATE:176 with the words. Source: workflow-gate.md:176 reads "Three consecutive failures at a step → forced re-plan." (SOURCE CHECK) |
| 10 | 70 | "Re-run review after fixes" (review-pr.md:65-88) | CONFIRMED | review-playbooks.md:113 has the exact words, cites review-pr.md:87 (inside 65-88) |
| 11 | 12 | "the third round should really be close to impossible to get to" (HW 06:17) | CONFIRMED | HW line 121, under header 2026-11-05T06:17: "...And then the third round should really be close to impossible to get to." |
| 12 | 26 | "before committing" (review-pr.md:156-181) | CONFIRMED (case differs) | review-playbooks.md:38 has "Before committing" with the same range. The report quotes lowercase; the words match. |
| 13 | 134 | "I'll proceed" (SDD:79) | CONFIRMED | quality-skills.md:217 has "Correct me now or I'll proceed with these" (SDD:79) |
| 14 | 132 | "Work from the record" (AGENTS) | CONFIRMED (SOURCE CHECK) | AGENTS.md:65 heading "### Work from the record, not from memory" |
| 15 | 15 | "Workflow script" (HW 07:11) | CONFIRMED | HW line 222 "-> Workflow script", under header 07:11 |
| 16 | 79 | "Never the CLAIM" (DOUBT:69-92) | CONFIRMED | quality-skills.md:56 has the exact words, citing DOUBT:69-92 |
| 17 | 26 | "never replaces the task review" (SDD-SRC:254-257) | CONFIRMED | process-playbooks.md:264 has the exact words; the 254-257 range is cited at process-playbooks.md:68 |
| 18 | 133 | "nothing needed lives only in a temporary folder" (AGENTS handoff rule 8) | CONFIRMED (SOURCE CHECK) | AGENTS.md:71 contains the words in the handoff rule list |
| 19 | 14 | "secondary to Claude" (HW 06:44, 07:39) | CONFIRMED | HW line 280 "...as secondary to Claude...", under header 07:39 |
| 20 | 30 | "After PR feedback" (review-pr.md:175-181) | CONFIRMED | review-playbooks.md:180 has "After PR feedback: run targeted reviews" (review-pr.md:175-181) |
| 21 | 72 | "discover the stack first" (TDD:24-36) | NOT CONFIRMED | No notes file has this phrase for TDD:24-36. quality-skills.md:45 gives TDD:24-36 as "discover the repo's own test commands first". The only "Discover the Stack First" in the notes is at structure-skills.md:98 and :111, where it is a pointer from SDLC-INC:201 to TDD. The report's own Gaps table (line 206) says that TDD section was NOT OPENED. The report cites TDD as read and also as unopened. Fix: change the quote to the notes' wording "discover the repo's own test commands first" (TDD:24-36, quality-skills.md:45), or open the TDD SKILL.md and quote it. |
| 22 | 169 | "don't create loops" (ORCH:343) | CONFIRMED (SOURCE CHECK) | structure-skills.md:46 and :129 state "Don't create loops"; workflow-orchestrator SKILL.md:343 reads "5. **Don't create loops** - Ensure chains terminate" |
| 23 | 242 | "second violation becomes a barrier" (task-observer rule) | CONFIRMED | process-playbooks-remainder.md:72 has the exact words |
| 24 | 241 | "You are never the client" (AGENTS) | CONFIRMED (SOURCE CHECK) | AGENTS.md:61 heading "### You are never the client" |
| 25 | 14 | "Your yes each time" (HW 06:07) | CONFIRMED | HW line 112, under header 2026-11-05T06:07 |

## Source checks (5 of 25, original files opened)

- AGENTS.md (`/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md`): lines 61, 65, 71 hold items 24, 14, 18.
- workflow-gate.md (`/Users/andre.richardson/.claude/plugins/synced/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0_71a9b085-a3fe-470e-9c66-bfb486e4c918/d7c62cb3-03f3-4631-88d0-699bb1c7c7f6/commands/workflow-gate.md`): line 176 holds item 9.
- workflow-orchestrator SKILL.md (`/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/5b5b8580-af83-41cd-8518-616b0baf2269/3cae0860-a21e-48c1-8f97-df33f58e8069/skills/workflow-orchestrator/SKILL.md`): line 343 holds item 22.

Each of these 5 matched the words exactly.

## Count

- CONFIRMED: 24 of 25
- NOT CONFIRMED: 1 of 25 (item 21)
- Source checks run: 5 of 5 passed
- Caveat: item 8 confirms the quote only. Its line range (29-34) is not in the notes.

## Not checked

- The report's other claims that were not sampled (130 quotes were not picked).
- The fix-loop.md, TDD and review-pr.md originals (no path to them in the notes; item 8 and item 21 need them).
- Whether the notes' facts match the live web pages (the report says the notes did that, and this check did not re-open them).

## Result

Confirmed: 24. Not confirmed: 1. Fix for item 21 as stated above.
