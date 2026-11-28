Verdict FAIL. Blocking count: 2. Minor count: 9.

# Round 3 (last), parts A (Facts) and B (His words), locked-settings-plan.md draft 3
Reviewer: fresh Sonnet, effort high, read-only except this file. Date 2026-11-09.
Read in full: the plan (97 lines), the checklist, the research record RR/record.md (claims C0-C115 and quotes Q1-Q185), my own opens of RR sources/s12.txt lines 118, 149-152, 995-1010, 1227, 2594-2606; sources/s3.txt lines 733, 825, 1070, 1079, 1189, 1289, 2795-2899 (grep of every systemMessage line); sources/s2.txt lines 87, 761; sources/s7.txt line 2058; the Agent table (lines 1921-1934) of the other research record's sources/s1.txt; REC lines 360-411; the r1-A, r1-B, r2-A, r2-B notes; train_watcher.py header and the agent files that wire it; workflow.js exists; both jx backups exist; memory folder file counts.
Script checks run this turn: every quoted phrase in the plan (lines 3-15, 22, 23, 28, 51, 60, 62), exact string search against REC and his-words-all.md: all found except three that are not his words (line 22 is a docs quote, found in s3.txt line 1079; lines 46 and 51 are proposed refusal texts). No quote problem.

## Earlier blocking items: status
- r2-A blocking 1 (wrong task numbers): FIXED. Facts 1, 2, 5, 6 now point at Task 4a case A1/A3 and Task 4b/4c cases B4/B5; cases are listed with the picks they check.
- r2-A minor 3 and 4: FIXED (line 22 now states the unknown; line 74 and table row 1 say "not caught in this piece").
- r2-A minor 2: NOT fixed (see minor M1).
- r2-B blocking 2 (no test for bypass-off, plan mode, no-model helper, US edit): FIXED (Task 0, 4a, 4b, 4c).
- r2-B blocking 1 (read vs "Block names"): CHANGED, not resolved. Draft 3 settled it silently the narrow way (see B1 and B2 below).
- r1-A and r1-B blocking items: fixed (C31 cite gone; deny rules written out; range 1923-1932; ⁱⁿᶠ marks present; US edit-by-agent marked ⁱⁿᶠ).

## BLOCKING

B1. Part B, blocking. Plan lines 9 vs 51-52 (and 14, 97). His pick "Block names + report files (Recommended)" is recorded in REC as "A hook refuses commands naming the private memory or plan folders". Section 1 line 9 repeats that. Task 2 (line 51) instead refuses only Bash commands that write, and lets any command that only reads the folders pass, citing "It can read anything it needs". That is the author reconciling two of his quotes in a way that narrows one of them. It is not marked (mine), is not in "Picks of mine" (line 97 lists only "the list of write forms in Task 2"), and is not a question in section 6. Round 2 part B asked for exactly this; draft 3 chose an answer instead of asking. Breaks "Never water down Jackson's request", "You are never the client" and "Questions for you" (a conflict between his words goes to him).
   Evidence: REC "Script gap" entry (line 408); plan lines 9, 51, 97, 89-97 (no such question).
   Fix: say in Task 2 and line 9 that "refuse commands naming the folders" and "read anything" are read together as "refuse commands that write to or run code on the folders; reads pass" (mine), list it in Picks of mine, and add it as question 7 quoting both of his lines with options (refuse every command that names the folders except a named read-only list; or writes only).

B2. Part B (and A, fact 3), blocking. Plan lines 51-52 and 85. The reason for his "Block names" pick is the script gap: RR C25 shows `python3 -c open(...,'w')` wrote into a denied folder, and RR C95 offers "a hook that denies Bash commands naming ~/.claude/plans or ~/.claude/projects" as the remedy; he picked it ("Script gap"). Task 2's write-form list (redirect, tee, cp/mv/rm/touch/mkdir/ln, sed -i, heredoc) and its must-fail list ("each write form above") contain no interpreter form (python3 -c, node -e, perl -e, ruby -e, a script file given the path). So the exact case the pick was made for passes the guard. Table row 85 ("Bash write builds the folder path inside a script") covers only paths built at run time, not a path written out in the command text, which a names guard would have caught. His pick is not met and the test of it fails to exist.
   Evidence: RR C25, C95; REC line 408; plan lines 51-53, 85.
   Fix: add to Task 2's must-fail list a literal-path python3 -c / node -e / perl -e write into each folder (the C25 case), and write the guard so a command that names either folder and is not on the named read-only list is refused (this is also what resolves B1).

## MINOR (each fixed or listed as open before Jackson sees it)

M1. Part A. Plan line 18: "RR C20 for permissions.deny" cites the rule-shape claim, not the scope. The scope line is RR sources/s12.txt line 149 ("permissions.deny ... Any file"). Fix: cite s12.txt line 149 beside lines 118, 151, 152.

M2. Part A. Plan line 23 (fact 6): "whether it is honored from the user file is not in the record ... only the Task 6 probe can show it". The saved sources say it plainly: RR sources/s2.txt line 761 ("it works from any scope. A user can set it in their own settings to lock themselves out of bypass mode"), s2.txt line 87, s7.txt line 2058. Round 1 part A already listed these. Fix: change fact 6 to sourced with those lines; keep case A3 as the live check.

M3. Part A. Plan line 22 (fact 5): "SessionStart and Stop sections do not say whether [they discard systemMessage]". True for Stop (no systemMessage line between s3.txt 2795-2899). The SessionStart section (s3.txt line 1289) offers a `systemMessage` as the way to report to the user, without stating display. Fix: add "SessionStart line 1289 uses it as an example report; neither section states it is shown" so the unknown is stated exactly.

M4. Part A. Plan line 28 (fact 11): "would also stop the 40 old notes from loading" has no source or ⁱⁿᶠ. RR C101 only says the key exists and where it points. The 40 comes from REC ("the 40 existing notes"); ls shows 40 files in /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory (other project memory folders hold more, e.g. 29 and 11). Fix: mark ⁱⁿᶠ (reason: not tested, no source says what happens to an old folder), cite REC for 40, and say the deny glob covers every project's memory folder.

M5. Part A. Plan line 70 (Task 6): "helpers are blocked from US by the review train's watcher". train_watcher.py locks ~/.claude/settings.json for writes (header, LOCKED FILES, H4), but it is wired only in the six jx-*.md agent files in B/.claude/agents (grep: not in ~/.claude/settings.json, count 0). Other helpers (general Sonnet reviewers) are not covered. Fix: say "helpers started from the jx-* agent files" and cite train_watcher.py header.

M6. Part A. Plan line 88 (table, last row): "the watcher's loop rule (three identical calls)" would block the retry. Same wiring fact as M5: the loop rule applies only to jx-* helpers, not to the main agent or other helpers. Fix: state that scope or drop the loop-rule clause; the guard (Bash refusal names agent-workspace) stands without it.

M7. Part B. Plan line 13: running the change check on US "at every session start and with the full test set". REC gives session start and full test set only for the folder check ("Script gap": a check at session start and in the full test set reports any new or changed file there). His "Tonight" pick says only "a change check that reports any edit" (REC; a note-taker's summary of the option, not exact option text, so "whose option text named the change check" on line 13 is stronger than the record). Fix: mark the session-start-for-US scope (mine) and list it in Picks; reword line 13 to say REC records it as "(note)".

M8. Part B. Lines 74, 80: his pick says the check also runs "in the full test set"; draft 3 defers that to a later step. It is disclosed, but it is the author's sequencing choice (the train's tools need his yes). Fix: add "deferring the full-test-set run to its own step" to Picks of mine so he can redirect.

M9. Part B (several author choices still unmarked, carried from r2-B). (a) Which agent-workspace folder plansDirectory names is never stated (lines 25, 35); his 2026-10-08 words say "plans/"; fact 8 says one relative value cannot suit both J and B. (b) Task 1 hard-codes "unreadable input is refused" while question 1 asks whether guards block on their own failure; word it "per his answer to question 1". (c) Model matching (alias only: RR C65 says the Agent call takes an alias only) is the author's rule, not in Picks. (d) Task 6 reruns "the Task 4 cases" against the real US but not the Task 0 plan-mode probe, so his plan-mode rule is not re-proven on the real file; add Task 0 to that rerun. (e) "Keep reading" is tested for Bash reads only (Task 2 must-pass, B2); add one live case that Claude Code's own Read of a file in a denied test folder still works (his "It can read anything it needs"). (f) Line 75 lists "move rules into Battery" but not his recorded steps for the 40 notes (check each against Battery rules, move missing ones, then memory off); add them to that line. Fix: one line each, in Picks of mine or in the tasks.

## Checked and correct (source)
- Fact 1: C10, C11, C12; C13 marked ⁱⁿᶠ with its reason; s12 lines 118, 151, 152 say "Any file".
- Fact 2: C20, C21, C22, C23 (Write, Edit, NotebookEdit, redirect refused under the // form; ~/ form not run live).
- Fact 3: C25. Fact 4: C42-C45, C47; Agent `model` field at s1.txt line 1932 of the other record. Fact 5 lines 825, 1189, 1079, 1070 each say what the plan says. Fact 7: C80, C82. Fact 8: C101 and s12.txt lines 2598-2603 (path outside project root falls back to ~/.claude/plans). Fact 9: C112, C115. Fact 10: both backups exist; skills point at REC.
- His words: all picks and the plan-mode quote trace to REC lines 389-411; nothing of "Locked settings, then small pieces" to the end dropped except as noted in M7-M9 and B1-B2; "installed by Jackson with admin rights" is replaced by his later "User settings, move later" and the plan says so (line 8). Section 3 header (40 lines, small tasks, Sonnet or Haiku with model and effort) matches his words.
- Round-count claim on line 3 (20, then 14 blocking) matches the r1 and r2 notes (r2: 1+2+3+4+4).
