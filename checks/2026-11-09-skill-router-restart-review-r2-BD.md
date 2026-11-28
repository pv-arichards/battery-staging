# Review r2, parts B (His words) and D (Battery rules) + S5, plan.md draft 2 (2026-11-09)
Result: FAIL
Blocking: 3

Paths: J=/Users/andre.richardson/Documents/jackson-richards; R=/Users/andre.richardson/.claude/plans/battery-skill-suite.md; OLD=J/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router; plan=J/pv-arichards/battery-harness/docs/specs/2026-11-09-skill-router-restart/plan.md

## S5 (fixed-string search, grep -n -F)
- PASS, exact: "Assess how much ... the entire router is forfeit." (R:353); "Finish the router" (R:351); "Restart small" (R:352); "Yes, no guesses" (R:230); "Name it + basic lock" (OLD/plan.md:29); "Practice folder first" (OLD/plan.md:313 and R:293).
- FAIL: plan.md:25 quotes "Never touch ~/.claude/settings.json before his yes" as R:293. `grep -n -F "Never touch" R` returns nothing. R:293 holds only "each settings change still needs his yes".

## Round-1 findings (parts B and D): status in draft 2
1 (one file per run): FIXED. plan.md:51 splits the independent check per file. A new case is listed as finding 5 below.
2 (commands run before draft): PARTLY FIXED. F2/commands-run.txt now holds wc, ls, grep, hook list, grep -L, gate_reviews grep, test runs and a dry run of all five Check commands. Timing is not established (blocking 2).
3 (plain words): PARTLY FIXED. A Words list was added (plan.md:19). Many terms are still undefined (blocking 3).
4 ("and" changed to "or"): FIXED. plan.md:74 quotes his "and", marks (mine: verdict rule), lists it, and puts it to him.
5 (Practice folder cite): FIXED (plan.md:24 cites OLD/plan.md:313 and R:293; checked).
6 (picks unmarked): PARTLY FIXED. The picks line (plan.md:75) lists them, but several are not marked inline and some are missing (minor 6).
7 (note-taker line): FIXED (plan.md:3 says R:352 is a note-taker's line).
8 (AGENTS cites): FIXED for :35, :43, :55, :59, :63, :79, :107, :91 (each opened this run and matches). The settings-change cite is replaced by a quote that is not in the record (blocking 1).
9 (AGENTS:91 versus jx-query): FIXED as a question (plan.md:70). Pre-decided at plan.md:71 (minor 8).
10 (questions lack choices): PARTLY FIXED. plan.md:71, 73 and 74 have choices; plan.md:70 and 72 have none (minor 7).
11 (lookups to helpers): FIXED. Tasks 1 and 7 now go to Haiku low and Sonnet medium helpers.

## Findings (part | severity | plan.md line | evidence | fix)
1. B/D | blocking | 25 | S5: `grep -n -F "Never touch" R` empty; R:293 says "each settings change still needs his yes" | quote that R:293 sentence exactly, or drop the quote and cite his words only.
2. D | blocking | 28-34, 36 | AGENTS.md:63 "Before the first draft, run every command ... keep the output". `ls -lT`: plan.md 04:55:11, commands-run.txt 04:55:42 (later). The file's last write is after the draft, and the file holds no per-command times | re-run or append with a timestamp on each command, or save the file before the draft is saved; also add the count of all agent files (only the 11 `grep -L` lines are saved).
3. D | blocking | 3, 29-30, 36-45 | AGENTS.md:33-35 "If a technical term cannot be avoided, say what it means in the same sentence". Not in the Words list or the sentence: router, skill, helper, notebook, "agent id", "forged notebook line", "helper event", the hook events Stop/PermissionRequest/PreToolUse/UserPromptSubmit/SubagentStop/SessionStart (29), settings.json, `Skill` tool, trick T1-T12, tamper table, Medium and Low (45; only High is defined), `python3 -I`, `grep -L`, `wc` | add each to the Words list or define it in the sentence, or use a plain word.
4. B | minor | 21 | his instruction at R:351 ("Find the work left behind by a Claude agent working on the skill router and write this into it") is not carried in section 1 | quote it as the end goal.
5. D | minor | 41 | AGENTS.md:107 "A review covers one file per run"; Task 3 reads both gate.py and record.py (and more) in one run | split the table by file, or name it an analysis and not a review, and ask him.
6. B | minor | 37-45, 50, 72, 75 | (mine) marks are missing inline for Haiku low and Sonnet medium, task order, the Done-when text (marked only "unconfirmed") and the words Foundation and Replay. Not marked or listed anywhere: KEEP / FIX FIRST / REPLACE (50), the skills chosen (45), which four files are reviewed (45), where Checkpoint A sits (47) | put (mine: ...) at each place and add the unlisted ones to plan.md:75.
7. D | minor | 70, 72 | AGENTS.md:91 asks for short answer choices; plan.md:70 and plan.md:72 list none. plan.md:74 joins two decisions (what "shaky" or "insecure" means; whether fix-first needs both) and puts a proposed answer in the question | give 70 and 72 options; split 74 into two questions with no proposal inside.
8. B/D | minor | 71 vs 70 | plan.md:71 says "I follow jx-query for the wording" while plan.md:70 asks him which rule to follow; the pick is unmarked | delete the sentence at 71 or mark it (mine) pending his answer to 70.
9. D | minor | 36-45 | AGENTS.md:79: failures go to Jackson at the top of that same reply. Tasks 2 and 4 only mark "not replayed" or "could not check" in files, shown at Checkpoint A | add "a task that cannot run is reported to Jackson at once".
10. D | minor | review-checklist.md:3, 27 | checklist still says "draft 1 of 3" and the Round log is "(empty)" | update the header and log (r1 and r2 receipts).

## Passes
- Plan only the next piece: yes (plan.md:49-54 are one line each).
- Helpers on Sonnet or Haiku with model and effort named, git and settings writes barred in every brief (plan.md:36): yes.
- Checklist 04:50:45 is older than plan.md 04:55:11; each draft is rewritten whole; the plan has a Questions for you section.
- Nothing he decided is dropped or changed; "Name it + basic lock" and "Practice folder first" stand for later pieces (plan.md:24).
- Nothing is built before his yes (plan.md:47, 71).
- Questions 2, 4 and 5 are his to answer. Question 1 (rule conflict) is his to rule on.
