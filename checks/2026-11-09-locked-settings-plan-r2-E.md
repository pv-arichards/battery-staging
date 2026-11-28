# Round 2, part E (plan shape): locked-settings-plan.md draft 2

Reviewer: fresh Sonnet, effort medium. Read the whole plan (87 lines), the checklist, and planning-and-task-breakdown/SKILL.md. Read-only except this file.

## Verdict: FAIL. Blocking count: 4. Minor count: 8.

Passes (checked): plan section 3 is lines 29-60 (32 lines, under 100); Tasks 0 to 5 each name at most 3 files in "Files"; every task has a "Needs" line; Task 0 is the riskiest and first; a checkpoint with Jackson sits before install (line 58); Task 6 is one line waiting on section 6 (line 60); only piece 1 is planned, later pieces are one line each (section 4, lines 62-65); the (mine) picks are listed (line 87).

## Blocking

B1. Part E, blocking. Lines 18, 19, 22, 23 (facts 1, 2, 5, 6). Evidence: each says "Task 2" will run the live test ("Task 2 tests that the guards report such an edit", "Task 2 runs it" for the `~/` deny form, "tested live in Task 2", "Task 2 tests it" for bypass mode). Task 2 (lines 41-44) is only the Bash-folder guard script and has no live run; the live run is Task 4 (lines 51-54). So four promised tests belong to no task. Fix: change those four mentions to Task 4 and list each as a named case in Task 4.

B2. Part E, blocking. Lines 51-54 (Task 4). Evidence: Accept says "every case in W/cases.md behaves as written", but the cases are not in the plan, and the Does line bundles about 7 separate live questions (`~/` deny form, bypass switch from user file, plansDirectory, both hooks, report on SessionStart and Stop, systemMessage reaching the person, a broken guard). The skill says to split when criteria cannot be said in 3 bullets or the title has two jobs; Jackson's limit is 3 done-points. A check that passes cases the author writes later cannot be judged now. Fix: split into Task 4a (settings lines live: deny `~/` form, bypass, plansDirectory) and Task 4b (hooks, report, broken guard, undo.md), and list each task's cases in the plan.

B3. Part E, blocking. Lines 39, 54, 72, 81, 84 (Task 1, Task 4, questions 1 and 4). Evidence: Task 4's "deliberately broken guard script is tested" has no stated expected result, because question 1 (block or let through when a script fails) is unanswered (line 81). Task 1 refuses "a launch with no model" (line 38) while question 4 (line 84) still asks whether launches whose agent file names a model are allowed. The plan rule says a step that depends on an unanswered decision stays one line. Fix: make the broken-script case and the agent-file case one-line "waits on question 1 / 4" entries, or write each test to run both answers and record both.

B4. Part E, blocking. Lines 34, 80, 86 (Task 0 and section 6). Evidence: Task 0 says its call count and per-call cap "go to Jackson before running" (line 34) and question 6 repeats it (line 86), but section 6's heading says all questions go "at the checkpoint" (line 80), which is after Task 5, after Task 0 has run. No step in the order is where he answers cost. Fix: add a one-line "Gate 0: Jackson answers cost (question 6) before Task 0 and Task 4", and move question 6 to it.

## Minor

M1. Lines 31-34 (Task 0). Does covers two unrelated probes (plan mode with deny rule; hook on workflow helper) joined by "(a)... (b)". Files lists 3, but the throwaway folder, test copy of the plans folder and the tiny workflow script are not counted. Skill sizing table: 3-5 files is M, not S. Fix: split into Task 0a and 0b, or label M and list all files.

M2. Lines 36-49 (Tasks 1, 2, 3) sizes. Each lists 2 files and Size XS; the skill table says XS is 1 file, 2 files is S (SKILL.md sizing table). Task 4 lists 4 files and S (table: M). Fix: relabel Tasks 1-3 as S and Task 4 as M, or recount files.

M3. Lines 46-49 (Task 3). Does two problems (hash the two private folders; read guarded lines of US) and says nothing of where the saved fingerprints live or how the first baseline is made, yet "no change prints nothing" needs one. Question 5 (line 85) leaves location open. Fix: add "first run saves the baseline to W/baseline.json (location waits on question 5)" and split folder-hashing from US-reading, so each function stays under 40 lines.

M4. Lines 29, 39, 44, 49. "Test failed before the script existed" is a done-point, but nothing stores proof. After the script exists, no command can show it. Fix: each task saves the failing run's output to W/ (for example W/fail-first-out/) and the check reads it.

M5. Lines 31-60. Five tasks (0 to 4) run before the first Jackson checkpoint; the skill asks for a checkpoint after every 2 to 3 tasks (Step 5), and Task 0 may change the design (plan mode breaks, or plansDirectory falls back). Line 54 reads plansDirectory "from Task 0" but no line says what happens if Task 0 shows plan mode fails. Fix: add "Checkpoint after Task 0: if plan mode fails or falls back, stop and ask Jackson" (one line).

M6. Line 53 (Task 4 accept). "report shown to the person" cannot be checked by a script as written. AGENTS.md says to say how it will be checked when a script cannot. Fix: name the check (for example the `systemMessage` field in the saved stream output) or say a human looks at it.

M7. Line 56 (Task 5). "One file per review run" with 3 scripts, 3 tests and live outputs is about 7 or more runs, yet Size is XS and one criterion. Fix: say "about 7 review runs, one file each" and label S or M.

M8. Plain words: line 5 defines terms, but these appear undefined: "heredoc" (line 43), "fail closed" (line 39), "plansDirectory" (lines 25, 32, 54), "review train" and "watcher's loop rule" (lines 29, 78), "test-first" (lines 36, 41, 46), "locked train file" (line 64). Line 5 defines "matcher", which is not used in the tasks. Fix: define each in one clause where first used; drop "matcher" or use it.

## Not found
Dependencies are stated for every task and none are circular. Parallel work is not noted (Tasks 1, 2, 3 touch different files and could run side by side); optional one-line add.
