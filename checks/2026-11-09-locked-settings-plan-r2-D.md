# Round 2, part D (safety and undo), locked-settings-plan.md draft 2
Reviewer: fresh Sonnet, medium. Read-only except this file. Date 2026-11-09.

Verdict: FAIL. Blocking: 4. Minor: 5.

Sources opened: whole plan (87 lines), checklist, B/AGENTS.md rules, bat-code-review-workflow SKILL.md ("Lock the train's own files" line 103, "Review a copy" line 105), round 1 part D notes, train_watcher.py (settings.json locked, line 270-271).

Round 1 D findings now fixed: undo file named (line 53, 60); lockout way back named (lines 53, 72); git no longer used silently (question 5, line 85); SessionStart report uses systemMessage (fact 5).

## Blocking

1. Part D. BLOCKING. Plan lines 18, 19, 23 (facts 1, 2, 6) and line 22 (fact 5) say "Task 2 runs it / Task 2 tests it / tested live in Task 2". Task 2 (line 41-44) is the Bash guard script test; it runs nothing live. The live tests are only Tasks 0 and 4, and Task 4 (line 53) says only "every case in W/cases.md", with no case list. Evidence: grep of the plan; the `~/` deny form, systemMessage reaching Jackson, bypass switch from the user file, and "guards report an edit to US" have no task that names them. Fix: renumber those references to Task 4 and list those four cases in Task 4's Accept so each fails first.

2. Part D. BLOCKING. Line 53 (Task 4) and line 60 (Task 6). The way back is "written in W/undo.md" but nothing runs it. AGENTS.md "Check it before you say it": run every command exactly as given before giving it. Also the broken-guard test uses `--settings`, which sits above US, so it never proves a hand edit of a real US recovers. Fix: Task 4 Accept adds: undo.md is run once against a scratch copy of US (scratch HOME or copied file) with a broken hook, and the copy is shown working again; Task 6 repeats the same on the real backup before the install.

3. Part D. BLOCKING. Line 60 (Task 6). It does not say who writes US. US is on the train's locked list (SKILL.md line 103, train_watcher.py line 271 "~/.claude/settings.json"), and "Review a copy" (line 105) requires an approved fingerprint to match. The plan says an agent can edit US (fact 1) and Task 6 says "Install ... into US" with no actor and no fingerprint of the approved lines. The backup location is also unnamed. Fix: Task 6 states Jackson pastes the approved lines himself (or copy-back with the fragment's fingerprint matched), names the backup and undo paths (J/backups/ with date), and shows the diff of US before and after.

4. Part D. BLOCKING. Lines 47, 70-71. Fail-closed rule: "Every check you build reports its failure to Jackson, including when the check itself breaks." Task 3 reports an unreadable guarded file, but not a crash, missing or timed-out report script. SessionStart cannot block and its plain output goes to Claude only (fact 5), so a broken or deleted report script is silent, and the table's "removing both is still reported" row relies on a full test set that does not exist yet (line 63). Fix: wrap the report hook so any exception, missing script or timeout still prints a `systemMessage` ("change report failed: <reason>"), and add a Task 4 case with the script deleted that shows this message.

## Minor

5. Part D. MINOR. Line 47 (Task 3). Nothing creates the approved baseline fingerprints or says Jackson approves them; the report with no baseline either floods or passes. Fix: add a baseline step in Task 3 or Task 6, shown to Jackson, and a test for "baseline missing is reported".

6. Part D. MINOR. Lines 72, 83 (question 1, question 3). Task 4 tests the fragment in one failure mode only. Also, if scripts live in W or any folder an agent can edit, the guards can be rewritten by an agent. Fix: test both onFailure choices in Task 4; add to question 3 that only a locked folder (B/tools via copy-back) keeps agents from editing the guard.

7. Part D. MINOR. Line 23 (fact 6). The bypass key test uses `--settings` (above US), which cannot show it is honored from the user file; only the Task 6 probe does, after install. Fix: say so, and make Task 6's probe a named accept item with the undo ready.

8. Part D. MINOR. Line 87. "Picks of mine" lists timeout and Haiku but not whether the fragment lines (timeout, SessionStart plus Stop duplication) are separate yes/no items at the checkpoint (line 58 says "each line", good). Fix: confirm each pick appears as its own line in the checkpoint list.

9. Part D. MINOR. Line 34, 54. Live cost goes to Jackson before running (good) but the Task 4 run's cap is not stated as separate from Task 0. Fix: give one cost line per task.

## Checked and fine
- No write to US or git before the checkpoint (line 58); all work in W (line 29).
- Helpers on Sonnet or Haiku with model and effort set (line 29, Task 0 Haiku, Task 5 Sonnet).
- Git: only question 5, each command needs his yes (line 85).
- Lockout way back exists in principle (hand edit from backup, outside Claude, lines 53, 72); needs Blocking 2 to be proven.
- Failure modes carry guards or are listed as open for Jackson (lines 67-78).
