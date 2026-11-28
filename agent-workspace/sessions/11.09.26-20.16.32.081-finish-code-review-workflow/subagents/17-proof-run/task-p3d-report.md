# Task P3-D report
Built: calibration_page.py (build, check) and test_calibration_page.py (13 tests), both in this folder.
Red: test file run before the script existed: exit=1, 9 of 13 tests failed (saved in red-p3d.txt).
Green: `python3 -I test_calibration_page.py` gives 13 tests OK, exit=0. Includes the real candidates.json (has the pairs shape) with run1-meaning.json: build exit 0, 4 entries, check exit 0.
Planted tests: deleted entry gives exit 1 and names the key; one changed reason word gives exit 1; key with no pair, pair with no verdict, complete false, unreadable file, bad usage give exit 2.
Concerns: (1) check compares per entry block, stricter than the brief's whole-page substring match. (2) each entry also shows the pair key and a "Jackson marks" line (mine). (3) all functions are under 40 lines (checked by reading, not by script).

## Fix round 1 (review receipt 2026-11-10-p3d-page-script-review.md)
Red first: 25 tests against the old script gave exit=1, 12 failures (red-p3d-fix1.txt).
Green: `python3 -I test_calibration_page.py; echo exit=$?` gives "Ran 25 tests ... OK", exit=0. Longest function is under 40 lines (checked with ast).
- Important 1 (whole lines, each label once): check now reads each entry into fields and requires each label to hold exactly one value equal to the expected text. Tests: test_verdict_with_annotation_fails, test_reason_with_appended_word_fails, test_fault_with_extra_text_fails, test_duplicated_verdict_line_fails (all exit 1).
- Important 2 (no first): input checks raise a clear exit 2 message naming the key. Test: test_verdict_without_first_is_exit_two (build and check, no Traceback).
- Important 3 (duplicate keys): exit 2 for duplicate verdict key, duplicate pair key. Tests: test_duplicate_verdict_key_is_exit_two, test_duplicate_pair_key_is_exit_two.
- Minor 1: check also requires heading text and number to match, and each record id exactly once. Tests: test_changed_heading_fails, test_duplicated_record_id_fails.
- Minor 2: file opened with `with` in the test. Minor 3: covered by the appended-word tests.
- Readability: heading is now "set item, file line[, finding i of k for this item]"; key moved to a last "Record id" line; intro explains same, not_same, not_sure; "Not this" relabelled "Known wrong match to watch for". Tests: test_intro_explains_verdict_words, test_long_key_is_not_in_heading_but_in_record_id, test_headings_differ_for_same_item.
Concern: the intro wording and the new label are mine; the check also requires the intro text to be unchanged.
