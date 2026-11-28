# Round 3, part E (plan shape): locked-settings-plan.md draft 3

Reviewer: fresh Sonnet, effort high. Read the whole plan (97 lines, cat -n), the checklist, planning-and-task-breakdown/SKILL.md (Step 4, Step 5, sizing table, Verification), and the r1-E and r2-E notes. Read-only except this file.

## Verdict: FAIL. Blocking count: 5. Minor count: 8.

## Earlier blocking items (r2 B1 to B4; r1 E1 to E6)
- r2 B2 (Task 4 split, cases listed): FIXED. Tasks 4a, 4b, 4c list cases A1-A3, B1-B3, B4-B6 with expected results (plan lines 60-64).
- r2 B3 (steps waiting on question 1 and 4): FIXED for 1 and 4. B6 runs each onFailure choice (line 64); Task 1 says both answers to question 4 get a test (line 47). Questions 2 and 3 are NOT handled, see E4 below.
- r2 B4 (Gate 0): FIXED. Gate 0 at line 32, before Tasks 0 and 0b and, through "Needs", before 4a.
- r2 B1 (live tests promised to Task 2): PARTLY fixed. Facts now point to Task 4a/4b, but two point at the wrong sub-task, see M1.
- r1 items (dependencies, riskiest first, checkpoint, plain-word definitions, Check lines): fixed. Task 0 and 0b are first (lines 34-43); a Needs line is on every task; checkpoint before install (line 68); stop-for-Jackson after Task 0 (line 38).

## Passes (checked)
- Section 3 is lines 30-70 (41 lines); whole plan 97 lines; no section over 100.
- Only piece 1 planned; Task 6 and section 4 are one line each (lines 70, 73-75).
- Gate 0 precedes every live run (Tasks 0, 0b need it; 4a needs 0 and 0b; 4b needs 4a; 4c needs 4b).
- Every task has a check that can fail (script exit codes, saved outputs, receipts), except Task 0 and 0b whose probe-check only tests that results were recorded (acceptable for a probe, stated as such).
- Dependencies are stated, none circular. Tasks 2 and 3 have "Needs: nothing" and touch different files, so they can run beside Task 1 (not stated; optional).

## Blocking

E1. Part E, blocking. Task 3 (plan lines 55-58). Evidence: Accept lists four done-points (test failed first and passes; no change prints nothing; a change prints the message; a crash prints the cannot-run message), and the baseline-only-on---record rule in Does is a fifth testable behaviour with no case. Jackson's limit is 3 per task. The task also does two jobs (fingerprint the two private folders; fingerprint the guarded lines of US) plus a crash path plus `--record`, and says nothing of where the baseline file lives (question 5 is still open), which r2 M3 asked for. Fix: split into 3a (folders) and 3b (US lines), each with at most 3 done-points, and say "baseline is W/baseline.json while testing; final place waits on question 5".

E2. Part E, blocking. Sizes (lines 37, 60, 64). Evidence: SKILL.md sizing table: S = 1-2 files, M = 3-5 files. Task 0 says "Files: 3. Size: S"; Task 4a says "Files: 3. Size: S"; Task 4c says "Files: 3. Size: S". r2 M2 flagged this; Tasks 1 to 3 were corrected, these three were not. The real file count is also higher: Task 0 needs the throwaway settings file, the test copy of the plans folder and three test places besides the 3 listed files. Fix: label Tasks 0, 4a, 4c "M" (or cut each to 2 files) and count the throwaway files.

E3. Part E, blocking. Task 4c (line 64). Evidence: B6 is one case label but two done-points (a guard script deleted, run once with each onFailure choice; and the undo steps carried out on a scratch copy bring Bash back), so 4c has B4, B5, B6a, B6b = 4 done-points against the 3 limit. Task 4b's B1 also asserts two things (refused with no model; allowed with haiku) and B3 asserts two (SessionStart alone, Stop alone), so 4b is 4 and 5 points counted the same honest way. Fix: move the undo walk-through to its own Task 4d (case B7), and count each case as one point only when it has one assertion (split B1 and B3 or move one to another task).

E4. Part E, blocking. Questions 2 and 3 (lines 92-93, Tasks 1, 2, 6). Evidence: AGENTS rule "a step that depends on an unanswered decision stays one line until he answers"; r2 B3 asked for either a one-line wait or tests of both answers. Question 2 (guards in every project, or only in two) changes the guard code (the second needs a folder check in each script), but Tasks 1 and 2 build and Task 5 reviews the scripts before he answers at the checkpoint, so the answer would add unreviewed code at install. Question 3 (where scripts live) changes the path written into US, but Task 4 tests with scripts in W while Task 6 (line 70) lists no step that copies the scripts to their final folder (copy-back into B/tools or his named folder), so the installed hooks would point at a place no task creates. Fix: add a one-line "waits on question 2" to Tasks 1 and 2 (or build the folder check now behind a switch and test both answers), and add "copy scripts to the place he names (question 3), rerun the tests there" to Task 6.

E5. Part E, blocking. Task 5 (line 66). Evidence: "One fresh Sonnet reviewer per script and its test (three review runs, one file each)". A script plus its test is two files per run, and the text contradicts itself (one file each). Jackson's rule, AGENTS "Small pieces": "A review covers one file per run" (quote: "reviewed all 7 files at once" should never happen). Count is really 6 runs plus one for live outputs (and 8 once Task 3 is split), not 3 plus 1; "four receipts" is wrong. Fix: write "one review run per file (about 6, script and test separately), plus one on the live outputs; a receipt for each, none blocking".

## Minor

M1. Part E, minor. Lines 18 and 22. Evidence: fact 1 says "Task 4b case B5" and fact 5 says "Task 4b case B4", but B4 and B5 are listed under Task 4c (line 64). Fix: change both to "Task 4c".

M2. Part E, minor. Lines 60-64 (Tasks 4a to 4c file lists). Evidence: W/fragment-settings.json is used in Task 4a, but no task says who writes it; Task 4b needs hook entries (Bash guard, Agent guard, SessionStart and Stop report) in it and no file list names that edit; W/cases.md and W/undo.md are named but never given to a task as a deliverable. Fix: add "writes fragment-settings.json, cases.md" to 4a's Files and "adds hook entries to fragment" to 4b.

M3. Part E, minor. Line 30 (and Tasks 1 to 3, 5). Evidence: "each test's first failing run is saved as W/<test>-red.txt" but no Check reads those files, so "test failed first" cannot itself fail. Fix: add to each Check "and W/<test>-red.txt exists and holds a failure".

M4. Part E, minor. Lines 40-43 (Task 0b). Evidence: it says it extends W/probe-check.py, which Task 0 creates, yet "Needs: Gate 0" only. Same-file pieces run one after another (AGENTS rule). Fix: "Needs: Gate 0, Task 0".

M5. Part E, minor. Line 70 (Task 6). Evidence: one line holds six actions (backup, write lines, show difference, record baseline, write undo, rerun cases). Allowed as a waiting step, but the rerun is a live run needing Gate 0's cap, not stated. Fix: say "within the Gate 0 cap".

M6. Part E, minor. Lines 5, 70, 74, 88. Evidence: "matcher" and "fail closed" are defined (line 5) but never used in sections 3 to 6; "watcher" (lines 70, 88), "locked train file", "full test set" (lines 13, 74), "fragment" (line 60), "`claude -p`" (lines 32, 35) and "baseline" in section 1 are used with no meaning given. Fix: drop the two unused definitions; define the others in one clause where first used.

M7. Part E, minor. Task 3 and the rule "a function at most 40 lines". Evidence: no task names a function limit check; line 30 states the limit but no Check measures it (for example a script counting function lengths). Fix: add to the Checks of Tasks 1 to 3 "and no function over 40 lines (script counts)".

M8. Part E, minor. Line 64 (B4). Evidence: B4 is a human look ("he looks once in the desktop app; recorded"); the plan says how it is checked, which satisfies the AGENTS rule, but a "no" from him has no stated consequence. Fix: add "if he does not see it, stop and bring Jackson options before install".
