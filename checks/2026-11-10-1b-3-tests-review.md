# Review receipt: test_receipts.py (task 1b-3), 2026-11-10
Reviewer: one fresh reviewer. Files changed: this receipt only. Mutations ran on a copy in the scratchpad (m/15-build-meaning-check, with siblings 10-build-answer-key-scorer, 12-proof-run); real files untouched.

## Verdicts
- Spec compliance: PASS (one gap, Minor 1).
- Quality: NOT APPROVED (Important 1: the atomic write is not tested).
- Mutations caught: 6 of 7 of the ones you named (counting "skip the second-answer rule" as two, missing and extra). 18 of 24 across all 24 I tried.

## Evidence
- Unmutated copy: `python3 -I test_receipts.py` gives Ran 21 tests, OK. Real folder: same, OK. red-1b-3.txt ends "Ran 21 tests ... FAILED (failures=17, errors=3)", exit=1.
- Layout note: the scorer's `--candidates` reads `../15-build-meaning-check/meaning.js`, so the end-to-end test also needs meaning.js beside it. Without it the copy failed with "No such file or directory ... meaning.js" until I copied it in.
- Spec, rule by rule (test name proves it): rule 1 test_rule1_creates_file_with_entries, _merges_into_existing, _second_answer_saved; rule 2 test_rule2_identical_readd_is_byte_identical, _different_entry_conflicts_and_changes_nothing; rule 3 the test_rule3_* set (not JSON, wrong shape, bad word, lacks key or first, deciding disagrees with first and with second, second missing, second extra, one bad entry saves nothing); rule 4 test_rule4_incomplete_saves_and_exits_1; rule 5 test_rule5_reruns_give_identical_bytes, _no_temporary_files_left; rule 6 the "N added" / "N already present" asserts. End to end: test_keys_from_candidates_then_score gets keys from `score_review.py --candidates`, uses the four verdicts the brief names, asserts exactly one FOUND M2, FOUND M3, REPEAT M3, MISSED N2, EXTRA, last line FAIL, exit 1. Matches the brief (line counts, not a whole-output compare).

## Mutations (scratch receipts.py, one change each)
CAUGHT: overwrite on conflict (rule2 test); write before conflict (rule2 test); accept inconsistent deciding verdict (two rule3 tests); skip second missing rule; skip second extra rule; exit 0 when complete false (rule4 test); unsorted keys (rule5 reruns test); no indent; no counts; notRun not printed; failed not printed; incomplete skips save; skip missing first; skip missing key; skip receipts shape check; CANNOT READ exit code changed; deciding verdict always from first; second dropped from saved entry; complete not required to be a bool.
SURVIVED (tests stayed OK): 
1. non-atomic write (write straight to the target, no temp file and rename).
2. rewrite the file when every key is already present.
3. skip the first-answer word check alone.
4. skip the top-level verdict word check alone.
5. skip the second-answer word check alone.
6. do not create an empty file when there are no verdicts.

## Findings
### Critical
None.
### Important
1. Rule 5 "write atomically" has no test that can fail. test_rule5_no_temporary_files_left passes for a plain direct write too (mutation 1 survived). Fix: run receipts.main in the test process with os.replace patched to raise, and assert the old file bytes are unchanged and no .tmp file remains.
### Minor
1. Rule 3 second answer with a bad word (first not_sure, second "maybe") is never tested alone; mutation 5 survived. Fix: add that case to test_rule3_bad_verdict_word.
2. Mutations 3 and 4 survive because the same bad word trips two checks at once, and the top-level word is also caught by the deciding-match check. Fix: either accept as overlapping checks, or add cases (first "maybe" with top-level same is already overlapping; a test of top-level "maybe" with valid first would pin it, but it is the same refusal).
3. Mutation 2 changes nothing but the file's modified time; the byte-identical test cannot see it. Likely harmless; not worth a test unless Jackson wants it (rule 2 says "left as is").
4. Mutation 6 (empty file created when no verdicts) is the author's own choice, listed in the report, untested. Fix: one test, or drop the choice.
5. Rule 4 combined with a conflict (author's choice: still print notRun/failed) is untested.
6. Rule 7 (functions at most 40 lines, docstring words, no line-number pointers) has no test. Source: brief says tests are "one per rule". Fix: say how it is checked (report says ast length check was run by hand: unchecked by me) or add an ast test.
