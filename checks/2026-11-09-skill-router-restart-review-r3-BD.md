# Review r3, parts B (His words) and D (Battery rules) + S5, plan.md draft 3 (2026-11-09)
Result: FAIL
Blocking: 2

Paths: J=/Users/andre.richardson/Documents/jackson-richards; R=/Users/andre.richardson/.claude/plans/battery-skill-suite.md; B=J/pv-arichards/battery-harness; OUT=B/docs/specs/2026-11-09-skill-router-restart; F2=J/checks/2026-11-09-skill-router-assess-facts; ATTACK=J/checks/2026-11-06-skill-router-facts/router-proto-attack-r2-copy
Read in full: plan.md, review-checklist.md, B/AGENTS.md, R lines 225-235, 290-296, 340-353, r2-BD note, F2/check-commands.sh, F2/commands-run-draft3.txt.

## S5 (grep -n -F against R and OLD/plan.md)
- PASS, exact: plan.md:27 R:351 (whole instruction); plan.md:28 R:353 (whole "Assess ... forfeit."); "Finish the router" R:351; "Restart small" R:352; "Yes, no guesses" R:230; `not \"Practice folder only\" but Practice folder first` R:293 (backslash-escaped quote copied as in R); "Name it + basic lock" OLD/plan.md:29; "shaky and insecure" is inside R:353.
- PASS, note marked: "each settings change still needs his yes" is in R:293 as the note-taker's words; plan.md:30 labels it "a note-taker's words, not his" (AGENTS.md:71 asks for the literal mark "(note)"; minor 9).
- The r2 false quote is gone: `grep -c -F "Never touch" plan.md` = 0.
- No quote in the plan is attributed to Jackson that is a note.

## Round-2 findings (parts B and D): status in draft 3
1 (false quote of R:293): FIXED (plan.md:30-31; S5 above).
2 (timestamps): FIXED. `ls -lT`: commands-run-draft3.txt 05:01:04, check-commands.sh 05:01:03, plan.md 05:01:59; each command has its own [timestamp] from 04:59:40. But see blocking 2 (the commands named were not all run as written).
3 (undefined words): PARTLY FIXED. A Words list exists (plan.md:19-24) and covers router, skill, helper, agent id, check and its six events, settings.json, Skill tool, prototype, notebook, forged line, helper event, foundation, fail closed, replay, T1-T12, tamper table, High/Medium/Low, receipt, wc -l, grep -L, python3 -I. Many words remain (blocking 1).
4 (end goal not carried): FIXED (plan.md:27).
5 (one file per review run): FIXED (Tasks 3-6 are one file each; plan.md:49; independent check per file, plan.md:61).
6 (mine marks): PARTLY FIXED (minor 3, 4).
7 (answer choices): FIXED for Q1-Q6 (plan.md:81-86 each list options); Q5 split into Q5 and Q6.
8 (jx-query pre-decided): FIXED (plan.md:80 and :87 mark it "(mine: wording)", yielding to Q1).
9 (cannot-run reported at once): FIXED (plan.md:42, :45 step 3, :74).
10 (checklist header and log): FIXED (review-checklist.md:3, :27-29).

## Findings (part | severity | plan.md line | evidence | fix)

1. D | BLOCKING | 10, 34-45, 49, 55, 60, 62, 64, 75, 80-81 | AGENTS.md:35 "If a technical term cannot be avoided, say what it means in the same sentence"; r2 blocking 3 repeated. These words a non-technical reader would not know are in neither the Words list nor their own sentence:
   - fingerprint / fingerprints (43, 55, 75)
   - Size: XS and S (43, 45, 49, 51, 53, 55)
   - Haiku, Sonnet, "low", "medium" (model and effort names; 43-55, 87)
   - "model of the old design" / model_plan.py (37, 45, 70) and "ran against" (45)
   - "empty required list", `Artifact`, `SendUserFile` (36)
   - attack / attack scripts / the saved attacks (36-37, 45)
   - what gate.py, record.py, common.py, test_proto.py each do (34, 49)
   - notifier, tap, judge_one_reason.py, remind_one_reason.py (35)
   - review-train, review-train gate, review-train code (40, 62); check_named_skills.py (62, 87)
   - skill map, skill_map.json, the lock, the plan-prep catch, helper skills, undo, install (35, 64)
   - rmtree, os.remove, unlink, grep (plain), grep counts (37, 45); `ls` (43); `tools:` line (43)
   - dry run, dry-run, stand-in files (10)
   - blocking findings (3); Battery (38 and others); AGENTS.md itself (31, 81); jx-query, question picker (80-81)
   Fix: add each to the Words list in one sentence (or swap for a plain word); the first nine bullets are the ones that block a reader.

2. D | BLOCKING | 3, 33, 43, 45 | AGENTS.md:63 "run every command the plan names ... keep the output"; AGENTS.md:83 "Run every command exactly as you give it". Task 2 step 2 names `grep -n -E '/Users|~|rmtree|os\.remove|unlink'` over "the run scripts and model_plan.py". Running it now (read-only) in ATTACK returns 11 lines; F2/commands-run-draft3.txt saves only 7 (run_r2_a:48, b:57, b:70, c:13, d:35, d:54, e:104) and none of the 4 model_plan.py hits (model_plan.py:10, 119, 122, 137). Five other entries in F2/commands-run-draft3.txt are prose labels ("$ count of helper files and of those lacking the Skill tool", "$ hooks in settings.json", "$ attack scripts: what each calls (grep -c)...", "$ AGENTS.md rule lines", "$ record lines"), not the command text. Task 1's `ls` and fact 7's gate_reviews check (plan.md:40) are not in the draft-3 file at all (older F2/commands-run.txt only). `bash CHK` names were dry-run on stand-in files; dry run 4 re-ran only t7 after check-commands.sh changed at 05:01:03.
   Fix: re-run each named command with its exact text, timestamp it into commands-run-draft3.txt before the plan is saved again, and make the Task 2 risk-lines list include model_plan.py (this matters: model_plan.py:10 and :137 touch paths outside S2, which under step 3 would stop every script that imports it).

3. B | minor | 43, 45, 49, 53, 57, 64 | (mine) marks missing inline: the task order "riskiest first" (45); the four prototype files as the set in Tasks 3-6 (49; mark appears only at Q4 and fact 7); Checkpoint A position (57; picks list says "for Checkpoint 1 and A", inline only on 47); Task 8 as a whole (53) and Task 2 as a whole (45); `check-commands.sh` as the home of every check (9-10); the words Foundation and Replay (23, 60). All are in the picks list (87) but not inline. Fix: put "(mine: ...)" at each place.

4. B | minor | 83, 85, 87 | Q3 "Done when (unconfirmed)" carries the author's text without "(mine)"; Q5 is marked "(mine: this needs a rule)", a label that is not in the picks list at plan.md:87. Fix: mark Q3 "(mine: done-when text)" inline; add the Q5 label to the picks list or drop the mark.

5. B | minor | 1-3, 29 | R:352 (a note-taker's line) says the restart answer is "recorded at its top"; plan.md:1-3 does not name "Restart small" (it appears only at line 29; review-checklist.md:3 does). Fix: add `Jackson, 2026-11-09: "Restart small" (R:352)` to plan.md line 3.

6. D | minor | 47-55, 57 | AGENTS.md:63 "a step that depends on an unanswered decision stays one line". Tasks 3-9 are fully detailed though Checkpoint 1 is his stop-or-continue decision and Checkpoint A follows. Fix: keep one line each for Tasks 3-9 until Checkpoint 1, or add one sentence saying Checkpoint 1 only gates and cannot change them (and ask him).

7. D | minor | 42, 74 | AGENTS.md:79 says tell Jackson "at the top of that same reply". The plan says "reported to Jackson at once" but not who (a helper cannot reach him) or where. Fix: add "the helper returns the failure to me; I tell him at the top of my next reply".

8. D | minor | 3, whole of F2 and OUT | AGENTS.md:63 and :71 ask for script checks, quote checks and a red-team of the draft before review. No quote-check output or red-team record exists in F2, OUT or any file newer than plan-draft-2.md (`find -newer` lists only the r2 notes, F2 commands files, check-commands.sh, plan.md, checklist). Fix: save the quote-check output and a red-team note (jx-logic-red-teaming-ideas) and point to them from plan.md line 3.

9. B | minor | 30 | AGENTS.md:71 "mark anything a note-taker wrote as '(note)'". Plan says "a note-taker's words, not his". Fix: write "(note)" after the quoted R:293 aside.

10. B/D | minor | 81, 84 | Q1: his answer R:230 ("Yes, no guesses") already rules out a suggested default; option "AGENTS.md:91" requires one. The question is still his to rule on (two of his rules clash), and it has no proposed answer, so it stands. Q4 options "add check_named_skills.py" and "add the review-train code too" overlap (does the second include the first?). Fix: say R:230's scope in Q1 (it was the interview question); make Q4 multi-select or list "both added".

11. B | minor | 86 | Q6 asks "both or either" about his words "shaky and insecure" (R:353). The plan quotes his "and" and does not change it, so it stands; but AGENTS.md:67 says a question his words already answer is never asked again. Fix: keep, but word it "Your words say 'shaky and insecure'. If a foundation is only one of the two, is it fixed first?" and say that "both" is the literal reading of his words.

12. D | minor | 40, 33 | Fact 7 (gate_reviews.py not in settings.json; run_train_tests.py:14) is claimed as in commands-run-draft3.txt "unless stated"; the draft-3 file has no such command. Fix: re-run and append it (see blocking 2).

## Passes (part B and D)
- Every requirement traces: end goal (27), first piece (28), "Finish the router" and "Restart small" (29), later pieces stand (30). Nothing he decided is changed or dropped; "Name it + basic lock" and "Practice folder first" stay for later pieces.
- AGENTS.md cites in the plan match the file now (checked lines 35, 43, 55, 59, 63, 67, 79, 91, 107 and the "+4" shift claim at plan.md:17 against OLD cites AGENTS.md:39 and :99, which are now :43 and :103).
- Helpers on Sonnet or Haiku with model and effort named for every task (Haiku low: 1, 9; Sonnet medium: 2-8); lookups go to helpers; briefs bar git writes and settings changes (42); no task writes outside F2 or S2; check-commands.sh holds no git or settings write (read in full).
- One file per review run: Tasks 3-6 and the later fresh reviewers (61). Task 7 states it reads no code file.
- Plan only the next piece (Section 4 lines are one line each); nothing built before his yes (Q2, Checkpoint 1, Checkpoint A); three drafts at most with stop-and-tell stated (3); checklist written before the first draft; r1 and r2 receipts exist and are cited.
- Questions: Q1 (rule conflict), Q2 (start), Q3 (done-when), Q4 (scope), Q5 (rule for shaky or insecure), Q6 (both or either) are all his to answer, each has real options, none contains a proposed answer except that Q3 embeds the author's own sentence (mine, minor 4); Q5 asks one rule for two words (acceptable).

## Outside my parts (for the C reviewer, not counted)
- Step 3 of Task 2 stops any script with a line aimed outside S2/attack. run_r2_b.py:57 reads the real helper files, run_r2_a.py:48 reads ~/.claude, run_r2_e.py calls `claude` (claude=1 in F2/commands-run-draft3.txt) and model_plan.py:10 names a path outside S2. By the plan's own rule only run_r2_c.py and run_r2_d.py may run, so few or no rows can be "PROTO code" and High may never be set from a replay.
