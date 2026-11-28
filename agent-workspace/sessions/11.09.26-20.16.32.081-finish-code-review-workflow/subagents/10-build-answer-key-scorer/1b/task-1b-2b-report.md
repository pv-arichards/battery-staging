# Task 1b-2b report: the receipts gate in score_review.py
Status: done. `python3 -I test_score_review.py; echo "exit=$?"` gives 66 tests OK, exit=0. Red run (12 failures, 25 errors, before the code change) is in 1b/red-1b-2b.txt. No git command, no helper, no reviewer.

## What changed (score_review.py)
- best_pairing(items, findings, allowed=None): choices are limited to pairs the allowed test accepts (default is the old word match). The gate is passed in, so a vetoed pair is never a choice.
- judge_pairs: for each word-matching pair, looks up pair_key (the 1b-2a key function, same keys --candidates prints). "same" gives a credit pair, no receipt gives NOT CHECKED, other verdicts give neither.
- score(key, set, findings, receipts=None, version=None): returns also "not_checked"; passed also needs no NOT CHECKED. A finding with a NOT CHECKED pair is not printed as EXTRA.
- check_line_text (called from check_shapes): a bad line_text exits 2 (rule 6; also applies to --candidates).
- check_receipt_entry / load_checked_receipts: verdict, and first/second when present and not null, must be same, not_same or not_sure; else CANNOT READ to stderr, exit 2. load_receipts (shared with --candidates) is unchanged, so --candidates still accepts any verdict words.
- main: accepts `KEY SET RESULT [--receipts R]`; print_report prints FOUND, MISSED, NOT CHECKED, EXTRA, PASS/FAIL. Scoring also requires fault/not_this text on the key items (exit 2 if absent); the checker file is read only when a word-matching pair exists, so empty-finding sets score as before.
- Longest function is under 30 lines.

## Tests
New class ReceiptsGate (13 tests), one or more per rule 1 to 7 plus the set3 case (FOUND M2, FOUND M3 on line 17, MISSED N2, EXTRA 2% finding, EXTRA second M3 finding, FAIL, exit 1). Helpers receipts_for and scored build "same" receipts from the real keys and real meaning.js hash.
Old tests changed, and why:
- All 17 direct `s.score(key(), ...)` calls in PerfectResults, EachItemMissing, ExactLinesAndWords, OneFindingPerItem, EveryWordGroupNeeded, MixedPairings, LineMustBeAnInteger, ExtrasFail now call `scored(...)`, which passes "same" receipts for every word match (words alone no longer give credit).
- CommandLine: test_pass_exits_0, test_fail_exits_1_and_names_the_missed_item, test_found_lines_carry_each_findings_own_problem_text now use run_same (a "same" receipts file). The exit-2 tests are unchanged.
- CandidatesMode tests untouched.

## Concerns
- Rule 5/2 edge: a receipt that exists for a pair under a different key (changed text) is simply NOT CHECKED; no stale-receipt message. This is intended by the key design.
- In the set3 case the credited M3 finding is the line-17 one only because the pairing tie goes to the first finding in order; 1b-2c (REPEAT) will touch this.
- The brief says "a finding that matches the words but is vetoed is EXTRA"; I print it as EXTRA (tested), which fails the set as before.

## Fix round 1 (the "and not not_checked" gap)
Added two tests to class ReceiptsGate in test_score_review.py (score_review.py not changed):
- test_3_unchecked_second_finding_for_a_filled_item_alone_blocks_pass (score level): findings M1, N1 with "same" receipts plus a second slugify.js:7 finding with no receipt. Asserts no missed, no extra, one NOT CHECKED for M1, passed is False.
- test_3_unchecked_second_finding_for_a_filled_item_exits_1_on_the_command_line: same case through the command; exit 1, FOUND M1, NOT CHECKED M1 line, no MISSED or EXTRA, ends with FAIL.
Proof they pin the clause: with " and not not_checked" removed from score() in place, both new tests fail (failures=2, 68 run); file restored afterwards.
Command: `python3 -I test_score_review.py; echo "exit=$?"` gives "Ran 68 tests ... OK", exit=0.
