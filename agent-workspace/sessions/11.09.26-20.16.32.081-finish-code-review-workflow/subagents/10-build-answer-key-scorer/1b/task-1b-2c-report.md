# Task 1b-2c report
Status: done. `python3 -I test_score_review.py; echo "exit=$?"` gives 79 tests, OK, exit=0.
Red run saved: 1b/red-1b-2c.txt (79 tests, 5 failures, 6 errors, exit=1) before the change.

## Change to score_review.py
- header docstring: two new lines naming REPEAT and both Jackson answers.
- score(): leftover findings (not paired, not waiting) are split by the new repeats() helper: a leftover with a "same" receipt for an item already FOUND is a repeat (first such item in key order). Result gains "repeat" (list of item id, finding). Repeats are not in "extra"; "passed" formula unchanged, so a REPEAT never stops exit 0.
- print_report(): REPEAT lines print after FOUND, before MISSED.
- Longest function is 17 lines (checked with ast).
- A leftover with a same receipt only for a MISSED item cannot occur (it would have filled it), so that case keeps today's behaviour; the test for it checks that a missed item stays missed while a repeat is listed for the filled one.

## Tests (test_score_review.py)
New class RepeatFindings: a (other allowed line), b (same line, two tests), c (PASS exit 0), order, d (not_same stays EXTRA), no receipt stays NOT CHECKED, no-item match stays EXTRA, missed item stays missed, e (set3 end to end: FOUND M2, FOUND M3, REPEAT M3, MISSED N2, EXTRA, FAIL, exit 1; and no receipts: 4 NOT CHECKED, exit 1).
Updated 1b-2b test ReceiptsGate.test_set3_result_with_mixed_verdicts: it expected the line 15 M3 finding as a second EXTRA; it now expects REPEAT M3 and one EXTRA (the 2% finding).

## Proof the new tests can fail
Scratch copy (score_review.py with repeat check turned off, in the scratchpad mut/ folder): all RepeatFindings tests that use the real behaviour fail. Real file never edited for this. Caveat: in the scratch folder the relative ../12 and ../15 paths do not resolve, so the set3 tests there error instead of fail (path error, not proof by themselves); the real-folder red run shows them failing on the old code.

## Concerns
- Which item a REPEAT names when a leftover has same receipts for several found items: first in key order (mine, not Jackson's).
- A leftover that has a same receipt for a found item AND no receipt for another item is NOT CHECKED (waiting wins), as before.
