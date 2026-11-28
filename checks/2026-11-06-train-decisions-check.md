# Check receipt: are Jackson's train decisions built and tested? (2026-11-06)

Checker: separate read-only agent. Only file written outside the scratch folder: this receipt. No git command was run.
B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness
Decisions read from B/docs/specs/2026-11-05-bat-code-review-workflow/task_plan.md lines 146-221 (every line with "Jackson, 2026-11-05" from "Code blocks it" onward, and every "Jackson, 2026-11-06" line).

Status words: BUILT+TESTED / BUILT-NO-TEST / NOT BUILT / DEFERRED (as asked). Two extra words, used only where the four do not fit: SUPERSEDED (his later word replaced it) and ACTION-DONE (he asked for an action, not code; the proof is a run-log row).
"Test" = a test that fails without the guard. I proved this by breaking the code in a scratch copy for 3 random picks (below), and for 1 more where I suspected the test is empty. For the other rows the test is named and read, but I did not break the code.

## 1. Test run (python3 -I B/tools/run_train_tests.py), pasted

```
PASS test_train_ledger.py | OK
PASS test_train_watcher.py | OK
PASS test_bat_train.py | OK
PASS test_harvest_his_words.py | OK
PASS test_copilot_check.py | OK
PASS test_run_train_tests.py | OK
PASS workflow.test.js | all passed (173)
PASS skill.test.js | all passed
PASS harness.test.js | all passed
ok
EXIT 0
```
(EXIT 0 was captured by redirecting the output to a file and echoing $?.)

## 2. Function length (limit 40, Jackson: "40 lines")

- Python train files (bat_train, train_ledger, train_watcher, copilot_check, harvest_his_words, run_train_tests, plus the other tools/*.py), measured with ast, line of def to last line, docstring included: none over 40. Longest: train_ledger.py harvest_messages 40, copilot_check.py write_run_log 39, bat_train.py after_review 37, harvest_his_words.py harvest 36.
- workflow.js: 63 top-level functions found; longest runCouncil 38, checkArgs 32, ingest 28, main 28. No top-level statement over 40 lines.
- OVER 40 in test files (the rule says "Functions do one job each"; the plan only split source files): tools/test_run_train_tests.py `main` starts line 42, 119 lines; tools/test_copilot_check.py `setUp` starts line 67, 45 lines. Not fixed (read-only).
- No test enforces the 40-line limit (see row 49).

## 3. Decision table

Test files: TL = tools/test_train_ledger.py, TB = tools/test_bat_train.py, TW = tools/test_train_watcher.py, TC = tools/test_copilot_check.py, TH = tools/test_harvest_his_words.py, TR = tools/test_run_train_tests.py, WT = B/.claude/skills/jx-audit-tree-shake/tests/workflow.test.js (line numbers are the test( line). Code: bat_train.py, train_ledger.py, train_watcher.py, copilot_check.py are in B/tools; workflow.js is in B/.claude/skills/jx-audit-tree-shake.

| # | Plan line | His words | Where built | Test that fails without it | Status |
|---|---|---|---|---|---|
| 1 | 146 | "Code blocks it" (second re-plan refused, sent to him) | train_ledger.py:324-329; bat_train.py:117-122 | TL test_a_second_replan_on_the_same_run_is_refused_and_sent_to_jackson (216); TB test_replan_once_then_a_second_replan_goes_to_jackson (84) | BUILT+TESTED |
| 2 | 147 | "Add next-step field" | train_ledger.py:79,322-323; train_watcher.py:136-157,172 | TL test_next_step_is_required_on_block_fail_and_replan_rows (197); TW test_every_block_and_failing_row_says_what_happens_next (405) | BUILT+TESTED |
| 3 | 149 | Watcher: "Yes, switch on" | .claude/agents/jx-{council,finder,fixer,investigator,refuter,runner}.md lines 9-22 (three hooks each, command train_watcher.py) | none found (grep of every test file for train_watcher/hooks in agent files: no test reads those agent files) | BUILT-NO-TEST |
| 4 | 149 | Originals: "Yes, test+install" | B/.claude/agents/jx-*.md exist; ~/.claude/agents/jx-*.md are links to them (ls -la) | none (no test checks the install) | BUILT-NO-TEST |
| 5 | 149 | Real run: "Yes, run it" | run-log rows for run 2026-11-05-c9d13f38 (close row in checks/train-ledger.jsonl) | n/a (action) | ACTION-DONE |
| 6 | 149 | Copilot FAIL counting: "[No preference]" (not decided; stops at him) | replaced by row 27 | n/a | SUPERSEDED |
| 7 | 160 | "Go do that. Do the very thing I'm telling you to implement." (run the workflow on the build itself) | run-log rows: runs 2026-11-05-bed4bcde, 2026-11-06-647028d3, 2026-11-06-137e8882, 2026-11-06-d445f220 | n/a (action) | ACTION-DONE |
| 8 | 164 | "Yes plus the run code" | copilot_check.py:337-341 is_yes; 301 | TC test_plain_yes_refused (818), test_yes_with_right_code_accepted (824), test_yes_with_other_code_refused (833), test_yes_with_right_code_plus_extra_words_refused (839) | BUILT+TESTED |
| 9 | 166 | "Examples only" (test files in the review skill's tests/targets skip his yes; calibration folder dropped) | copilot_check.py:99-100 test_roots, 211-218 is_test_path / files_are_test_only | TC test_calibration_folder_is_not_a_test_folder (1013) exists but I broke test_roots to return [] in a scratch copy and all 88 tests still passed. Also describe_prepare_files (copilot_check.py:282-292) always adds the request and criteria files, which are never role "target", so files_are_test_only can never be true: the rule has no effect. No test ever sees needs_yes false. | BUILT-NO-TEST |
| 10 | 169 | "One at a time" | replaced by "Yes, run in parallel" (row 36); train_ledger.py:18-24 | TL test_parallel_second_new_run_succeeds_while_the_first_is_open (77) | SUPERSEDED |
| 11 | 171 | "Notes need yes" | copilot_check.py:216-218 (request/criteria role is not "target") | TC test_notes_in_examples_folder_still_need_yes (779) (would fail if the role check were dropped: notes in the examples folder would then skip the yes) | BUILT+TESTED |
| 12 | 176 | "Close both" | train_ledger.py cmd_close (312-315); close rows for c9d13f38 and bed4bcde at 2026-11-06T05:10:25 | TL test_one_at_a_time_after_close_a_new_run_is_allowed (106), close of unknown run or blank reason refused (125) | ACTION-DONE |
| 13 | 178 | "this should never happen anymore: \"reviewed all 7 files at once\"" - G1 review result names its target files | workflow.js:210 (targets: targetPaths()) | WT 'T1 every result carries targets' (1563) | BUILT+TESTED |
| 14 | 178 | same - G2 after-review refuses more than one file; --files must equal the reviewed file | bat_train.py:103-112 | TB test_a_review_of_two_files_is_refused_and_recorded_blocked_with_the_one_file_next_step (292), ..._targets_missing_or_empty... (302), test_files_that_differ_from_the_one_reviewed_file_are_refused (310), ..._same_file_..._another_spelling (320). Bite proven (section 4). | BUILT+TESTED |
| 15 | 178 | same - G3 skill sheet says one file per review run | .claude/skills/bat-code-review-workflow/SKILL.md:16 (station 3, "Each review run covers exactly ONE file"); AGENTS.md "Small pieces..." rule | none (no test reads bat-code-review-workflow/SKILL.md) | BUILT-NO-TEST |
| 16 | 180 | "Close it, start" | close row for 2026-11-06-647028d3 at 2026-11-06T05:29:10 | n/a (action) | ACTION-DONE |
| 17 | 182 | "Both rules" - F0 take the two switches out of run_train_tests.py, keep the crash fix | run_train_tests.py:11-23 (no environ read), run_all handles timeout and missing program | TR main(): "environ" not in source; old switch names change nothing; stuck suite prints FAIL ... timed out; missing program prints FAIL | BUILT+TESTED |
| 18 | 182 | rule 1: a fixer may not add new switches, settings or features; a fix that needs one stops and comes to him (F1, F1b) | workflow.js:45-53 (addedFeature, featureNeeded, NEW_SWITCH), 657-674 prompt, 692-715 stopForFeature / fixerFeatureCheck, 923 main ends WAITING_ON_OWNER | WT 1823, 1830, 1838, 1848, 1858, 1867, 1877, 1884 (featureStop), 1900, 1905 | BUILT+TESTED |
| 19 | 182 | rule 2: rounds 2 and 3 review only what changed since the last round (F2) | workflow.js:281-313 rangeJobs / roundJobs | WT 431, 2040, 2051, 2063, 2070, 2086 | BUILT+TESTED |
| 20 | 184 | "Close, rerun file 1" | close row for 2026-11-06-137e8882 at 2026-11-06T05:54:15; rerun run 2026-11-06-d445f220 | n/a (action) | ACTION-DONE |
| 21 | 185 | "Use them on file 1 now, then build them into the train as small tasks. then tell me how you will integrate their best parts seamlessly into the workflow based on research" | research note docs/specs/2026-11-05-bat-code-review-workflow/research_notes/three-skills-integration.md exists; the builds are rows 23-26 | n/a (research + action; builds counted in rows 23-26) | ACTION-DONE |
| 22 | 188 | "2 minutes" | run_train_tests.py:20 TIMEOUT = 120 | TR main(): TIMEOUT line must be 120 and cite "2 minutes" | BUILT+TESTED |
| 23 | 190 | "Build, test on file 1" - K1 test-first fixing | workflow.js:55-56,745-782 (testFirst, testPassStep, fixOrTest) | WT 2127, 2145, 2154, 2162, 2172, 2181, 2188, 2197, 2205 | BUILT+TESTED |
| 24 | 190 | K2 sharper round 1: five areas + swallowed-errors and missing-tests lenses | workflow.js:329-340 (FIVE_AREAS, LENS_HELP), 310 | WT 2216, 2223, 2230 | BUILT+TESTED |
| 25 | 190 | K3 his-decision questions format in the skill sheet | bat-code-review-workflow/SKILL.md:44-52 ("Bringing Jackson a decision") | none | BUILT-NO-TEST |
| 26 | 190 | K4 skip the duplicate check run | workflow.js:195-196,477-483,824 (lastAfter) | WT 2241, 2253, 2262 | BUILT+TESTED |
| 27 | 192 | Q1 "Fix, retry, then me" (a Copilot FAIL counts as one of 3 rounds; train fixes and asks Copilot again; him only when rounds run out) | bat_train.py:155-156,172-187 (rounds_used, route_copilot_fail); workflow.js:113-134,174-176,538-540,561 (outsideFindings, roundsUsed) | TB test_copilot_fail_with_one_round_used_goes_back_to_fix_and_records_the_route (109), ..._three_rounds_used_goes_to_jackson (116), test_an_earlier_copilot_fail_counts_as_a_round (121); WT OF1-OF7 (2415-2486) | BUILT+TESTED |
| 28 | 192 | Q1 part: "findings Copilot cannot check go to him at once" | bat_train.py:162-169; copilot_check.py:962-973 | TB 137, 142, 147, 151; TC test_cannot_check_only_goes_to_jackson (584), test_not_met_keeps_fail_and_still_lists_cannot_check (591) | BUILT+TESTED |
| 29 | 193 | Q2 "Keep as is" ("yes" + run code, any capitals, optional period; extra words don't count) | copilot_check.py:337-341 | TC test_yes_variants (875), test_yes_with_right_code_plus_extra_words_refused (839). Bite proven (section 4). | BUILT+TESTED |
| 30 | 193 | Q2 note: when it doesn't count, show him the exact line to type | copilot_check.py:456 ("He should type exactly: yes <code>") | TC test_refused_yes_shows_exact_line_to_type (794) | BUILT+TESTED |
| 31 | 195 | Q3 "Same-file change but research ..." (a change resets the repeat count only if it is the same file) | train_watcher.py:111-113,246,255-259; docstring 9-12 | TW test_same_file_change_an_edit_to_another_file_does_not_reset_the_read_count (135), ..._to_the_same_file_resets... (142), ..._a_read_that_names_no_path... (149) | BUILT+TESTED |
| 32 | 196 | Q4 "Set it from data" (limit 40) | train_watcher.py:49 DEFAULT_MAX_CALLS = 40 | TW test_default_cap_is_40_the_40th_call_is_allowed_and_the_41st_is_blocked (169) | BUILT+TESTED (but SKILL.md:56 still says "over 60 calls": see section 6) |
| 33 | 198 | Q5 "Session + scratch" (keep) | train_watcher.py:84-99 allowed_roots (cwd + scratchpad_dir) | TW test_R1_59_* (234-262), test_path_outside_the_roots_is_blocked (196) | BUILT+TESTED (the "(mine)" note at train_watcher.py:18 was not replaced by his words: see section 5) |
| 34 | 199 | Q6 "Keep both folders" (read-only access to jackson-richards and ~/.claude) | train_watcher.py:55-57,97-98 | TW test_R1_32_* (278-305) | BUILT+TESTED |
| 35 | 199 | Q6 to-do: "replace the \"(mine)\" note in train_watcher.py with his words" | train_watcher.py:19 and :56 still say "(mine)" | n/a | NOT BUILT |
| 36 | 200 | "Yes, run in parallel" - P1 after-review records the helper-records folder, P2 trace matches watcher rows by helper id, P3 several open runs allowed | bat_train.py:93-95,100; train_ledger.py:18-24,388-415 | TB test_after_review_without_workflow_dir_is_blocked_and_writes_no_review_row (260), ..._keeps_a_valid_workflow_dir... (279); TL test_parallel_second_new_run_succeeds_while_the_first_is_open (77), test_parallel_each_runs_trace_shows_only_its_own_watcher_rows (86), test_trace_does_not_list_watcher_row_in_the_same_time_window_with_another_agent_id (260) | BUILT+TESTED |
| 37 | 200, 212 | P4 / S2 skill sheet updated (parallel, --workflow-dir, test output to Copilot, approval reads only post-Copilot messages) | bat-code-review-workflow/SKILL.md stations 1 and 3-6 (lines 12-32) | none | BUILT-NO-TEST |
| 38 | 202 | "ensure theres a Partitioning Protocol that ensures its alll handled in a sequence of steps just like for example, TCP handles the transmissions of packets to ensure all arrive to be processed and put back together" | train_ledger.py:433-466 work-open, 294-309 new-run --work/--seq, 522-543 work-status, 596-615 work-complete | TL test_work_open_* (545-597), test_work_status_* (637-672), test_work_complete_* (792-833) | BUILT+TESTED |
| 39 | 203 | inf-to-src rule: "after this workflow plan is implemented and working as it should for live agent usage, add a rule that going forward, agents must turn their \"inf\" lines to \"src\" factually ..." | not in AGENTS.md (grep: no match). Plan says DEFERRED, re-raise when the workflow works live | n/a | DEFERRED |
| 40 | 204 | "Fix the root" (approval check reads only logs changed after the Copilot pass; unreadable in that set still blocks) | train_ledger.py:132-171,350-358; harvest_his_words.py --since (lines 11-16, 60-76, 247-320) | TL test_harvest_gets_since_equal_to_the_copilot_pass_time (429), test_R1_55_an_incomplete_or_failed_harvest_refuses (440); TH --since tests (510, 517, 522, 532, 542, 549, 555, 563) | BUILT+TESTED |
| 41 | 205 | "Side by side, capped" (parallel pieces, put together in order, limit on pieces in progress) | train_ledger.py:275-291 window_gap, 456-466 (--window required) | TL test_new_run_seq_beyond_the_window_is_refused_until_a_lower_piece_is_approved (605), test_work_status_window_limits_which_pieces_may_start (666), test_work_open_stores_window_and_refuses_it_missing... (586) | BUILT+TESTED |
| 42 | 206 | "what does official docs say claude and copilot can handle at a time? stop leaving out \"src\". youre not a junior and youre not the client. check your drifting..." | research_notes/concurrency-limits.md exists; AGENTS.md:105-107 rule "Every number and claim carries its source" | none (no test reads AGENTS.md rules) | BUILT-NO-TEST |
| 43 | 207 | "Test, then decide" (run 2, then 3 pieces on real files; measure memory and Copilot rate-limit errors) | window is a required argument; no value decided; R-a (--since) done under row 40 | n/a. Plan lists "cap test" as still open (task_plan.md:211, 221) | DEFERRED |
| 44 | 208 | Q10 "Copilot reads output" (saved test output goes in Copilot's file list; train's own run stays the real proof) | bat-code-review-workflow/SKILL.md:22-23 only | none; no code adds or checks check-output.txt (grep "check-output" in tools and tests: no hit) | BUILT-NO-TEST |
| 45 | 209 | Q11 "Whole function. use the Single Respon Princ for funcs so that agents are reading atomic intentional files and funcs ..." (rounds 2-3 re-read the whole function) | workflow.js:42-45,286-301,624-649,667-671 | WT whole function (a) 2279, (b) 2287, (c) 2297, (d) 2306, (e) 2313, (f) 2320, (g) 2327 | BUILT+TESTED |
| 46a | 210 | "Yes, all guards": re-read whole function plus direct callers; text files by heading; capped at piece size until split | same code as row 45 | same tests as row 45 ((b) is the piece-size cap, (d) the heading rule, (e) same-file callers) | BUILT+TESTED |
| 46b | 210 | "Yes, all guards": one-job functions; a function over the size limit is split before review, one function per task, tests before and after | sources have no function over 40 (section 2) | none enforces it | BUILT-NO-TEST |
| 47 | 211 | Q13 "Add a real check" (a separate helper opens the changed lines; only on fixes that touched a non-test file) | workflow.js:51-53,367-380,707-715 | WT 1916, 1928, 1936, 1944, 1955, 1961, 1970, 1986, 2002, 2008, 2021 | BUILT+TESTED |
| 48 | 212 | Q12 "Retry once, then block" | workflow.js:92-96,284-285,504-550 (finderAttempt, runFinders, reportRound), 919 | WT R1B tests 2343, 2352, 2371, 2378, 2387, 2400 | BUILT+TESTED |
| 49 | 213 | "40 lines" (split every function over 40) | splits done (section 2); no function over 40 in tools sources or workflow.js | none enforces it; test files still have two functions over 40 | BUILT-NO-TEST |
| 50 | 216 | "Measured, like TCP" (stall limit from recent review times; until 5 reviews, double the longest) | train_ledger.py:481-519 review_times, stall_limit, stall_note | TL test_stall_limit_from_5_or_more_review_times_is_1_5_times_the_longest_of_the_5_newest (706), ..._fewer_than_5... (719), test_no_review_times_means_no_stalls... (732), test_a_second_stall_goes_to_jackson... (742). Bite proven (section 4). | BUILT+TESTED |
| 51 | 217 | AGENTS.md rules from his 2026-11-06 words ("Small pieces, never the whole thing at once", "Every number and claim carries its source", "Treat the root, not the symptom", "A rule is a requirement") | AGENTS.md:101-111 | none | BUILT-NO-TEST |

Counts (51 rows plus 46 split in two = 52): BUILT+TESTED 30, BUILT-NO-TEST 11, NOT BUILT 1, DEFERRED 2, SUPERSEDED 2, ACTION-DONE 6.
Not in the table: lines 152 and 163 ("Jackson: Fix example, rerun", "Fix in groups, rerun") carry no date, so they are outside the asked set.

## 4. Bite proofs (scratch copy at /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/b13933bd-de01-44bb-aebb-225dc8e0ce43/scratchpad/final-check/battery-harness, copied from B/tools and B/.claude/skills/jx-audit-tree-shake; real files untouched)

Picked at random (python SystemRandom sample of 15 candidates): Q2 yes+code, G2 one file per run, stall 1.5x.
Baselines in the copy all passed first: test_copilot_check 88 OK, test_bat_train 30 OK, test_train_ledger 56 OK.

1. Q2 (row 29): in copilot_check.py is_yes, replaced the regex `"yes " + run code + optional period` with `"yes.*"`. Result: FAILED (failures=4): test_plain_yes_refused, test_work_not_a_yes (text='yesterday I looked at it'), test_yes_with_other_code_refused, test_yes_with_right_code_plus_extra_words_refused.
2. G2 (row 14): in bat_train.py after_review, replaced the condition `if not one or len(files) != 1 or ...resolve() != ...resolve():` with `if False:`. Result: FAILED (failures=3): test_a_review_of_two_files_is_refused_and_recorded_blocked_with_the_one_file_next_step, test_a_review_result_with_targets_missing_or_empty_is_refused_and_recorded_blocked, test_files_that_differ_from_the_one_reviewed_file_are_refused.
3. Stall (row 50): in train_ledger.py stall_limit, replaced `top * 1.5` with `top * 100`. Result: FAILED (failures=1): test_stall_limit_from_5_or_more_review_times_is_1_5_times_the_longest_of_the_5_newest.
4. Extra, the one I suspected (row 9): made test_roots return []. Result: all 88 tests still OK. So that guard is untested (and unreachable).

Side effect to disclose: a first command of mine ran `cp tools/copilot_check.py /tmp/x` by mistake; /tmp/x was an existing folder, so it created /tmp/x/copilot_check.py. I confirmed with cmp it was an identical copy and deleted only that file; /tmp/x/m.py (dated Nov 2, not mine) is untouched.

## 5. Open choices marked "(mine" in the train files (for Jackson)

grep -n "(mine" on bat_train.py, train_ledger.py, train_watcher.py, copilot_check.py, harvest_his_words.py, run_train_tests.py, workflow.js, bat-code-review-workflow/SKILL.md, AGENTS.md (AGENTS.md hits are the rule text itself, not choices). Under B:

- tools/bat_train.py:20 (same BLOCKED row when --files differs from the target)
- tools/bat_train.py:73 (a value starting with "--" is a typo)
- tools/bat_train.py:142 (one run number ties review, Copilot review and approval)
- tools/train_watcher.py:15 (WASTE is a backstop, not a copy of maxTurns)
- tools/train_watcher.py:19 (read roots; this is the Q6 note he told it to replace with his words: still there)
- tools/train_watcher.py:56 (the two read roots; same Q6 note)
- tools/train_ledger.py:16 (run id with no header is refused)
- tools/train_ledger.py:23 (`close` refuses an id with no header and needs a reason)
- tools/train_ledger.py:62 (work row keeps list_path)
- tools/train_ledger.py:144 (harvest into a scratch folder)
- tools/train_ledger.py:153 (missing harvest report also blocks)
- tools/train_ledger.py:353 (harvest runs before the lock)
- tools/train_ledger.py:400 (non-text or slashed agent id never names a helper file)
- tools/train_ledger.py:496 (the 1.5 margin and "the 5 newest")
- tools/train_ledger.py:509 (a close reason starting "stall:" marks an earlier stall)
- tools/copilot_check.py:339 (optional period in the yes)
- tools/copilot_check.py:621 (PASS with a CANNOT CHECK breaks the brief)
- tools/copilot_check.py:963 (field name cannotCheck)
- tools/copilot_check.py:970 (name NEEDS_JACKSON)
- tools/copilot_check.py:983 (ledger status FAIL for NEEDS_JACKSON)
- tools/copilot_check.py:987 (STALE: says Copilot FAIL goes to him because of "[No preference]"; Q1 later decided fix-and-retry)
- tools/harvest_his_words.py:25 (which losses stop the run is a placeholder)
- tools/harvest_his_words.py:63 (a time with no zone counts as UTC)
- workflow.js:43 (changedFunctions and callers field names; fallback to changed lines plus margin)
- workflow.js:283 (MARGIN 5)
- workflow.js:287 (fallback keeps the margin)
- workflow.js:299 (touching spans merge)
- workflow.js:707 (an unresolved fix keeps its edits, so the feature check still runs)
- bat-code-review-workflow/SKILL.md:15 (station 2 note about Copilot NOT MET) and :23 (check-output.txt needs his yes)

Same marker without the exact "(mine" spelling (grep -niw mine, not counted above): train_watcher.py:18 ("this default is mine", the Q5 default); copilot_check.py:18 ("(Mine: a quote must appear in a sent file ...)") and :536 ("(Mine) A quote under 15 characters is refused"); workflow.js:52 (checker field names), :55 (testCommand/testFile names), :114 ("Mine: an empty list ... BLOCKED"), :330 (five-area wording), :708 ("fail closed, mine").
Test files carry more (list not asked): e.g. TW:277, TL:683 (1.5 margin), TC:572, TC:608, TR:5,114,128, WT:83,133,903,1814,1883,1913,2030,2063,2096-2097,2107-2108,2272,2313,2411,2457.

## 6. Other problems found (not asked, but real)

1. bat-code-review-workflow/SKILL.md:56 says the watcher blocks "waste (over 60 calls)". The code (train_watcher.py:49) and his Q4 answer are 40. A non-fact in a file agents read.
2. copilot_check.py:986-988 and the row text it writes ("sent to Jackson with Copilot's findings") still describe the old "[No preference]" routing. After Q1, bat_train.py:179-187 sends a first FAIL back to fix. The copilot-check ledger row therefore says "sent to Jackson" when the next step is a fix. Also a (mine) that Q1 should have removed.
3. Row 9 above: "Examples only" can never take effect, because every prepare adds the request and criteria files, which always need his yes. The code path and its test look like a feature but do nothing. Needs his word: drop the rule, or say which notes may skip the yes.
4. B/.claude/skills/jx-audit-tree-shake/orkflow.js is a 0-byte file (typo of workflow.js, 2026-11-06 02:31), and workflow.js.bak-2026-11-05 sits beside the script. Neither is documented. Fix: delete the empty file; keep or remove the .bak on his say.
5. WT line 2108 test title says a lens that returned nothing "is run again in round 2", but the code now retries inside round 1 and blocks (Q12). The test still passes because of the retry; its title is stale.
6. Two source docs and several SKILL/AGENTS rules have no test (rows 3, 4, 15, 25, 37, 42, 44, 46b, 49, 51). The 40-line rule and the AGENTS.md rules can regress unnoticed.
