BLOCKING 1

# Receipt: review round 3 (triple check) of "### Proof run, draft 4" (Piece 3) and "Piece 1b in detail", fresh reviewer

Changed no file except this receipt. No git. No Workflow run started. Scratch tests ran in /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/7d33f5ad-a930-48d8-9df5-fa97477ed1c6/scratchpad/r3/ (copies and outputs only).

Read in full: the section "Proof run, draft 4" to "## Piece 1b in detail", the whole "Piece 1b in detail", the top of the plan and the older Piece 3 sections (for conflicting "go" statements), the checklist (items 1 to 13), both earlier receipts, the answers record from "Conflict 1 of 4" to the end, cost-notes.md, build_args.py, check_set.py, check_repeats.py, meaning.js, loop.js (cap and complete lines), both reference results, the practice release-plan.md.
Checked his option texts: the quotes in stages B, C and D match the question boxes in session 686910ba's log (words "write one perfect result per set by hand", "one short page of about 9 to 10 verdicts", "rerun the steadiness test before the proof run" found there).

## Checklist results
1 FAIL (B1 below, one failure path only). 2 PASS. 3 PASS. 4 PASS. 5 PASS. 6 PASS. 7 PASS with notes. 8 PASS. 9 PASS. 10 PASS. 11 PASS. 12 PASS. 13 PASS.

## BLOCKING

B1. Step 2's failure path cannot run as written. It says: if the loop result's complete is not true, skip steps 3 to 6 and "run step 7 to print the failing reason".
- Evidence (scratch): with an incomplete loop result and no meaning file or score file, `python3 -I check_set.py t1-known-fail-result.json t1-known-fail-meaning.json t1-known-fail-score.txt` printed "CANNOT READ: ... No such file or directory: 't1-known-fail-meaning.json'", exit 2, and printed no reason. check_set.py opens all three files first (its main function).
- Why it matters: this is the round 2 fix for N4 (skip the meaning spend when the loop failed). The skip is right, but the step that is meant to name the cause (needed for step 9's "exact cause of any failure", review miss against cut short by a limit) fails with exit 2 and no cause. An agent following the plan exactly would stop with an unexplained error.
- Fix (tested): add to step 2, after "skip steps 3 to 6": "write W3/<set>-meaning.json as {"verdicts": [], "notRun": [], "failed": [], "complete": true} and W3/<set>-score.txt as the single line exit=skipped (loop result not complete); then run step 7." Run in scratch: output "FAIL REASON: loop result not complete: notRun=[...] failed=[]", "FAIL REASON: score did not exit 0: exit=skipped (loop result not complete)", "SET FAIL", exit 1. Step 8 then reads those placeholders; check_repeats.py gives "0 of 0", exit 0 on that score file.

## NON-BLOCKING

N1. Stage D's comparison script does not exist yet and the plan does not say it is tested. Fix: add "(mine) built test first; tested in scratch with a planted missing verdict, which must exit nonzero, before he sees the page."

N2. Stage D uses only run 1's four verdicts ("B's 4 verdicts (run 1)"). That is a pick of the author, unmarked. Fix: add (mine), or say what happens if run 2's reasons differ from run 1's.

N3. Stage B says "read each helper's saved transcript" but does not say where those files are. The earlier reading (matrix-conflict2.md) found them through a run's helper transcripts and said 1 of 4 holds a thinking block, so what to look for is unclear. Fix: name the folder where the Workflow tool saves a run's helper transcripts (not verified by me where it is), and say that the answer the helper returned (reason field then verdict field, as the schema in meaning.js lists them) is what is recorded; the thinking block, where present, is reported separately.

N4. "the question tool takes 1 to 4 questions per call, its own description" is a source I cannot open. A source I did open: jx-query SKILL.md, the bullet "One decision per question" ("At most 4 questions in one picker call"). Fix: cite it by that bullet's name.

N5. The two answers to conflict 2 are flagged in the closing note, but the section's "Decision for Jackson" asks only to approve the draft and cost. Fix: add "and confirm that 'Both: effort high + reason first' replaces his earlier 'Reason first'", so it is asked in the same box.

N6. Checker receipt names carry a fixed date ("2026-11-10-proof-t1-...") although trials 2 and 3 may run on another day. Fix: say "date of the run".

N7. Only step 5 has the `test ! -e` guard. Stage B's receipts commands have none (harmless: each run has its own new file name, and receipts.py would print "already present"). Fix, optional: reuse the same guard in stage B.

N8. Cost presentation. Not wrong: everything recomputes (see below). Two things to know: (a) the three-trial figure uses 604,466 per set (304,130 + 300,336) so it reads 6,178,000 to 6,442,000, while the plan's rounded "about 604,000" gives 6,174,000 to 6,438,000; both sit inside "about 6,180,000 to 6,450,000". (b) The approval figure excludes the 353,585 already spent and the plan-review rounds (cost-notes.md lists round 2 alone as 154,879), which is correct for "still to spend" but the totals should not be read as the session's whole spend. Fix: none needed; optionally say "plan-review rounds not counted".

N9. Line numbers in the section ("M2 line 16", "slugify.js line 7") point into the answer key's allowed lines and the hand-made results, not into rule or plan text, so they do not break his "no line pointers" rule; they only need updating if a practice file changes (the frozen-shas check covers answer-key.json, not the practice files). Fix, optional: add the three practice files' hashes to W3/frozen-shas.txt.

## Round 1 and round 2 findings: confirmed fixed, with evidence
Round 1: B1 no-pairs path works (set 1 end to end with t1- names: pairs {"pairs": []}, empty meaning file, receipts "0 added, 0 already present" exit 0, score PASS exit=0, check_set SET PASS, check_repeats "0 of 0" exit 0). B2 cost has formula, ceiling (loop 30 x 76,000 = 2,280,000) and sources (cost-notes.md; the smoke result's usage field shows subagent_tokens 304,130, agent_count 4). B3 build_args.py exists and printed line counts 14/58/12/1/3 for set 1 (same as `wc -l` per R2); loop args hold maxAgents 10, targets, context. B4 check_repeats.py exists, exit 0 on zero REPEAT lines. N1 to N6 present (check_set.py and step 9; redirects with 2> and `echo exit=`; runId and usage saved in steps 2 and 4; cap risk with guard; marks and the "replaces W3/receipts.json" line; short names SF and J defined).
Round 2: B1 approval stop present ("Nothing from stage B onward starts until Jackson approves ... Decision for Jackson"). N1 naming sentence present and works (set name plain, file names t1-). N2 short-names line present. N3 `test ! -e ... &&` step present: run in scratch, first run "0 added, 0 already present" exit 0, second run (file exists) exit=1 and receipts.py not run. N4 present but see B1. N5 wording fixed. N6 "16" is right (13 figures in the first line plus 84,163, 95,548, 88,470 = 16; range 82,231 to 111,473), stage C at 76,000. N7 marks added. N8 (a) shasum record and check run in scratch: `shasum -a 256 M/meaning.js L/loop.js S/score_review.py S/answer-key.json > frozen-shas.txt` then `-c` gave four OK, exit 0; after a changed copy: FAILED, exit 1, so any change is detected. (b) stage D page check present; (c) Piece 1b flow step 3 now reads "even for a set with no pairs, where the caller writes the empty meaning result by hand (mine)".

## Cost, recomputed
- Already spent: 85,404 + 95,548 + 88,470 + 84,163 = 353,585. Matches.
- Stage B: 8 calls x 76,000 = 608,000 (measured 600,672 over 8 calls = 75,084 each; up to 16 calls 1,216,000) + checker 82,000 to 111,000. Stage C: 5 x 76,000 = 380,000 (up to 10 = 760,000). Stage D reviewer 82,000 to 111,000. Low 600,000 + 82,000 + 380,000 + 82,000 = 1,144,000; high 1,216,000 + 111,000 + 760,000 + 111,000 = 2,198,000. Matches.
- One trial 3 x 604,466 + 246,000 to 334,000 = 2,059,398 to 2,147,398; three trials 6,178,194 to 6,442,194; all together 7,322,194 to 8,640,194. Plan's "about 7,320,000 to 8,640,000" matches. Stage C meaning caps 2 x 2 = 4 and 2 x 3 = 6 match his "Twice the pair count".
- Effort high rate unmeasured and the 10% rule (stage B usage reports, before stage C): stated.

## Stop rules and approval
- Approval stop covers B to D and all trials; stage A is the only thing already run. No other section says to start. Reachable stops: shasum mismatch (before C, D and each trial); B mismatch or not_sure after second check; B rate over 10%; C any set not PASS exit 0; D any "wrong"; trial: any set fails, no later trial; step 9: checker disagrees; no rerun without his yes. Each can be hit (all commands run in scratch).
- Tests I reran: test_score_review.py 83 OK, test_receipts.py 26 OK, test_meaning.js 27/27 exit 0 (match the plan). Stage C reference files: `--candidates` gave 2 pairs (M1 7, N1 10) and 3 pairs (M2 16, M3 15, N2 16), exit 0; with stand-in same verdicts the receipts step said "2 added" and "3 added", exit 0, and both scored PASS exit 0.

## Answers vs plan
Trials (3, all must pass, trial 1 of all 3 sets first), conflict 2 (newer answer used, both flagged), conflict 3 (sets 2 and 3, PASS exit 0 before the loop is judged, set 1 none), conflict 4 (about 9 verdicts, he marks, any wrong stops), meeting line (set file line 21 holds his wording): all used exactly, nothing added except labelled picks.
