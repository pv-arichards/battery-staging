# Review: score_review.py, task 1b-2b (receipts gate)
Reviewer: fresh Sonnet helper. Files changed: this receipt only. Probes ran on scratch copies of key, result and receipts.
Verdicts: spec PASS. quality APPROVED. Critical 0, Important 1, Minor 3.

## Evidence run (this session)
- `python3 -I test_score_review.py`: 66 tests OK. 1b/red-1b-2b.txt ends "FAILED (failures=12, errors=25)" (red run exists).
- Diff against the before-copy read in full: changes are best_pairing (allowed test), judge_pairs, score, check_line_text, check_receipt_entry, load_checked_receipts, print_report, main. No file written by the scorer.
- Longest function (ast count): 17 lines (run_candidates). No line-number pointers in comments.
- Probes (set known-fail-writing, set3 result): no receipts, empty receipts, wrong-key receipts, partial receipts, all not_same, all not_sure give exit 1 and never FOUND from words alone. Fault text edited after receipts, or line_text edited, makes the old receipts NOT CHECKED (exit 1). Bad verdict words in "verdict", "first", "second" (SAME, Same, yes, null, true, list, empty, number, string instead of object), entry string/null, receipts list, non-JSON, missing file: all exit 2 with CANNOT READ on stderr. Malformed line_text (list, null, string, bad depth, non-text leaf): exit 2. Missing or non-text fault/not_this: exit 2. known-pass with empty findings, no receipts: exit 0. known-pass with a finding: exit 1. Unknown set: exit 2. A finding with no where, or no word match: EXTRA, exit 1.
- Vetoed pair: two items sharing words, one finding, receipts not_same for item A and same for B: B credited, A MISSED; the veto did not fill another item, and the vetoed finding was not credited to A.
- Only exit-0 route found with findings: every credited pair has a "same" receipt under its own key (3 findings, full receipts: exit 0; remove one receipt: exit 1).
- Spec rules 1-8 each match code and a test (set3 case gives FOUND M2, FOUND M3 line 17, MISSED N2, EXTRA, second M3 EXTRA, FAIL, exit 1; probe "all same" output matches).

## Critical
None. No input found that gives exit 0 without a "same" receipt for every credited pair.

## Important
1. The clause `and not not_checked` in score()'s passed expression is untested. I copied the scorer to scratch, removed the clause, and ran the full suite: it reported only the 2 existing errors from running outside the real folder (fault-descriptions file), so no test failed because of the mutation. Case it guards: item M3 credited by a line-17 finding with a "same" receipt, plus a second M3 finding on line 15 with no receipt. Then missed is empty and extra is empty (the waiting finding is hidden from EXTRA by rule 7), so only the clause stops exit 0. The real code gives exit 1 (probe output: FOUND x3, NOT CHECKED M3 at line 15, FAIL). Rule 3 says the set cannot pass, so a test should pin it. Fix: add a test with findings F0, F1, F2, F3 of smoke-set3, "same" receipts for all but the line-15 M3 pair, expect NOT CHECKED line, FAIL, exit 1.

## Minor
1. Receipts with a deciding verdict that disagrees with first/second (verdict "same", first "not_same") are accepted; only the word set is checked. Per the brief the deciding verdict wins, but a hand-edited receipt can grant credit. Fix: leave for receipts.py (the writer) to guarantee, or note it in the receipts piece.
2. Duplicate item ids in a key are not rejected; found is keyed by id, so two credited items with one id collapse into one FOUND line. Not a gate bypass (both pairs still need receipts). Fix: check_item or check_shapes rejects duplicate ids, exit 2.
3. check_fault_texts runs for every scoring call, including a known-pass set with findings, so a key lacking fault text for a different item in that set blocks scoring. Matches the controller ruling; no action beyond noting it.
