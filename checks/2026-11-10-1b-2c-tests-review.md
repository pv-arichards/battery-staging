# Review receipt: task 1b-2c tests (test_score_review.py)
Reviewer: fresh Sonnet. Changed no real file. Scratch copy (with ../12-proof-run and ../15-build-meaning-check, same layout) in the session scratchpad folder w/.
Evidence: diff against backups/test_score_review.py.before-2026-11-10-1b-2c; scratch run of the unmutated copy: 79 tests OK; 15 mutations of the scratch score_review.py.

## Spec compliance: PASS
- a (other allowed line): test_a_other_allowed_line_is_repeat_not_extra: M3 filled by line 17, line 15 gives REPEAT M3, extra empty.
- b (same line): test_b_same_line_second_finding_is_repeat (CLI: exit 0, one FOUND M1, one FOUND N1, one "REPEAT M1 at /work/slugify.js:7: ", no EXTRA) plus test_b_repeat_gives_no_credit.
- c: test_c_repeat_with_all_found_and_no_extra_passes_exit_0 (last line PASS, exit 0, REPEAT present, no MISSED).
- d: test_d_not_same_receipt_for_the_filled_item_stays_extra (repeat empty, one extra, not passed).
- e: test_e_set3_all_four_findings_end_to_end checks the exact line order FOUND M2, FOUND M3, REPEAT M3, MISSED N2, EXTRA, FAIL, exit 1, plus lines 17/15/2%; test_e_..._without_receipts checks 4 NOT CHECKED, exit 1, no REPEAT or EXTRA.
- Changed 1b-2b set3 test (ReceiptsGate.test_set3_result_with_mixed_verdicts): now expects REPEAT M3 at release-plan.md:15, MISSED N2, EXTRA at line 16 with 2%, FAIL, 6 lines. Right per brief e.
- Extra tests (order, no-receipt NOT CHECKED, no-item EXTRA, missed stays missed) are labelled as additions and are consistent with the brief.

## Quality: APPROVED. Mutations caught 14/15 (the 15th is an equivalent mutant)
Caught: REPEAT for a not_same leftover (test_d); REPEAT blocks exit 0 (b, c); no REPEAT on the same line (4 tests); REPEAT also EXTRA (6); REPEAT not printed (5); REPEAT word changed (5); REPEAT after MISSED (3); REPEAT gives credit (3); REPEAT dropped silently (8); wrong item id on REPEAT (3); REPEAT limited to other lines (8); REPEAT ignoring the receipt (8); waiting findings counted as leftover (5); NOT CHECKED list dropped (7); REPEAT for a missed item is the only survivor.
Survivor: removing the "item already found" condition in repeats() changes nothing, because a finding with a same receipt for a missed item would have filled it in the pairing (brief point 3). Equivalent, not a test gap.

## Findings
Critical: none.
Important: none.
Minor:
- Report says its own scratch run errored on relative paths; with the layout kept (as here) the set3 tests run and fail under mutation, so that caveat is resolved.
- test_a_missed_item_stays_missed... name says "stays missed" but its main bite is that REPEAT gives no credit; wording only.
