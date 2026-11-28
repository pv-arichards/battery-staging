# Fix round 1 report (piece 1)
Failing run before any code change: fix-round-1-red.txt (Ran 32 tests, FAILED (failures=4)).

F1 (non-object finding / malformed key crashed): tests CommandLine.test_finding_that_is_not_an_object_exits_2, test_where_or_problem_of_the_wrong_kind_exits_2, test_key_item_missing_fields_exits_2. Failing run: "AssertionError: 1 != 2 : ['just a string']" and a Traceback from score_review.py main (exit 1). Change: score_review.py new check_finding, check_item, check_shapes (before load), load now calls check_shapes inside its try so ValueError -> "CANNOT READ" on stderr, exit 2.

F2 (word rule not pinned): tests EveryWordGroupNeeded (4 tests: dashes only, trim only, test only, trim-without-test). They pass on the correct code (the code was already right); proof they bite: scratch copy with "any one group" -> FAILED (failures=4), line appended to mutation.txt. No code change.

F3 (line-16 order test weak): test MixedPairings.test_line_16_finding_holding_friday_and_watch_all_orders (all 6 orders of M2, a Friday+watch finding, M3). Passes on current code (no code change needed); it fills M2 and N2 from two findings that can swap roles, so a greedy first-match would fail it.

F4 (key line_text could be emptied): helper lines_without_text and tests KeyHasTextForEveryItemLine (real key has text for every item line; emptied or blanked copy is caught). First run failed once because of my own duplicate-line bug in the test (N1 and M1 both list slugify.js:7); fixed in the test.

Minors: LineMustBeAnInteger.test_float_or_true_is_not_line_7_or_1 failed first (7.0 and True matched); fixed in score_review.py matches (line must be int, not bool). M3 on line 17: MixedPairings.test_m3_on_line_17_is_found.

Final full run (final-r1.txt):
----------------------------------------------------------------------
Ran 32 tests in 0.623s

OK

# Fix round 2
G1 (FOUND line lacked the finding's problem text): test CommandLine.test_found_lines_carry_each_findings_own_problem_text (two findings on slugify.js line 7). Failing run (fix-round-2-red.txt): Ran 33 tests, FAILED (failures=1), AssertionError: 'FOUND M1 at slugify.js:7: The slug keeps ...' not found in ['FOUND M1 at slugify.js:7', 'FOUND N1 at slugify.js:7', 'PASS', '']. Change: score_review.py line 118, FOUND line now ends with ": <problem text>" like the EXTRA line.
Final full run (final-r2.txt):
----------------------------------------------------------------------
Ran 33 tests in 0.690s

OK
