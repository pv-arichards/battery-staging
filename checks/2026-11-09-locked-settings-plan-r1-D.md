# Round 1, part D (safety and undo), locked-settings-plan.md draft 1
Reviewer: fresh Sonnet, medium. Read-only except this file. Date 2026-11-09.

Verdict: FAIL. Blocking: 4. Minor: 3.

Sources opened: plan (lines cited below), checklist, B/AGENTS.md rules, bat-code-review-workflow SKILL.md ("Lock the train's own files", "Review a copy"), research record C44 line 213, ~/.claude/settings.json (hooks listing), `git rev-parse` in jackson-richards.

## Blocking

1. Part D. BLOCKING. Plan line 27 (Task 4); line 4 ("J" is never defined). No undo file exists in the plan. Task 4 only says "Back up US to J/backups/". Checklist part D requires "undo steps live in a file beside it"; AGENTS.md "Check it before you say it" says "Undo steps live in a file beside what they undo". Evidence: grep of plan for undo/restore/revert finds nothing. Fix: add a task that writes `US.undo.md` (exact restore command, run once in a scratch copy first) next to the backup, and define J.

2. Part D. BLOCKING. Lockout. Plan lines 25, 38 (Bash hook with "onFailure": "block"), line 27. Research record C44 (line 213): "a hook pointing at a missing script with onFailure "block" blocked every Bash call." If guard_private_folders.py is moved, misnamed, or breaks after install, every Bash call in every session is blocked, including the copy-back command and any restore command; the scripts also live in a locked folder (B/tools/) the agent cannot fix. The plan's row 2 of section 5 treats blocking as the safe outcome and names no way back. Fix: state the way back outside Claude (Jackson edits ~/.claude/settings.json in an editor or plain Terminal, using the undo file from finding 1), and test that exact recovery in Task 2 with a deliberately broken hook before install. Also decide, as his choice, whether the Bash hook fails closed at all (he said "Fail closed", so ask him; do not pick).

3. Part D. BLOCKING. Plan line 27 and line 41. "record the approved fingerprint state" and "it is saved in git with his yes". Saving into git is a git write (add, commit); AGENTS.md "Git writes wait for Jackson's yes" needs his yes per command. The plan does not ask for it, names no repo, and `git rev-parse` in jackson-richards says "not a git repository" (only battery-harness has .git). Fix: name the repo and the exact git commands, ask his yes for each in Task 3 or 4, or drop the git claim from line 41 and use a different guard.

4. Part D. BLOCKING. Plan line 27 against SKILL.md "Lock the train's own files". The train's locked list names ~/.claude/settings.json and battery-harness `tools/`. Task 4 routes only the scripts through copy-back; the edit of US itself has no stated route, and the plan does not say who writes US (an agent, or Jackson) or how that squares with the lock ("blocked for writes", hole H4). "Review a copy" also requires the approved file, not just the scripts, to come back by copy-back with a matching fingerprint. Fix: Task 4 states US is edited by Jackson (or by copy-back from the reviewed settings-fragment), with the reviewed copy's fingerprint checked first.

## Minor

5. Part D. MINOR. Lines 25 to 26 (Task 2, Task 3). Tested before install: yes (Task 2 live, Task 3 reviewer). Jackson approves each rule before it is written: yes (Task 3). Gap: the extras (SessionStart hook, onFailure choice, 10 second timeout) are listed as "picks of mine" at line 46 but are not in the Task 3 yes/no list. Fix: add each of those as its own yes/no item in Task 3.

6. Part D. MINOR. Line 25. `claude -p --settings` runs above US, so the real Stop and UserPromptSubmit hooks (settings.json lists check_commands_run.py, judge_one_reason.py, notifier hooks) also fire during the live tests. Fix: say so and run tests with a scratch HOME or accept the side effects in Jackson's list; record which.

7. Part D. MINOR. Lines 25, 36. The SessionStart report exits 1 on a change, but the plan does not show it reaches Jackson rather than only Claude's context (fail closed rule: tell him at the top of the reply). Existing hooks use a `systemMessage` JSON fallback. Fix: have the script print `{"systemMessage": ...}` and test that it shows in a live session.

## Checked and fine
- No settings or git write by an agent before his yes in Tasks 1 to 3 (scratch folder only).
- Helpers on Sonnet or Haiku: Task 3 names a Sonnet reviewer; Task 2 uses Haiku. Model and effort at launch stated at line 23.
- Cost report before live runs: line 25 and question 2.
- Question 1 default is marked (mine) (lines 44, 46).
- Open for later rounds (not part D): plan-mode test outcome (line 25) has no fallback if the deny rule breaks plan mode.
