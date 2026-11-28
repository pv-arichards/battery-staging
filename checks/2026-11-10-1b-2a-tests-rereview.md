# Re-review receipt: 1b-2a tests fix 1 (test_score_review.py, key formula)
Reviewer: one fresh helper. Changed no real file except this receipt.
Scratch: /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/686910ba-7219-4132-ab7f-c0a939d66fde/scratchpad/rr/ (copy of the 10-build-answer-key-scorer folder, plus sibling 12-proof-run and 15-build-meaning-check, since the tests read them by relative path; the test imports score_review from its own folder, so it ran against the scratch copy).

## Verdict: ADDRESSED. Mutations caught 4/4.
Unmutated scratch copy: 53 tests, OK (first run failed only because sibling 12-proof-run was not yet copied; copied, reran, OK).

| Mutation to pair_key in the scratch score_review.py | Result | Test that failed |
|---|---|---|
| file base name dropped (full path used) | caught | test_key_is_the_same_for_a_full_path_and_its_base_name, test_key_changes_with_the_line_excerpt |
| line excerpt replaced with "" | caught | test_key_changes_with_the_line_excerpt |
| problem text replaced with "" | caught | test_key_changes_with_the_problem_text |
| set name replaced with "" | caught | test_key_changes_with_the_set_name |

## New breakage in the fix diff
None found. The diff adds one helper (key_for) and six tests only. Unmutated suite passes. Note (minor): test_key_changes_with_the_file_base_name (different base name gives a different key) was not what caught the base-name mutation; the full-path-equals-base-name test did. Both exist, so coverage is fine.
