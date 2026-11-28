# Task 1b-1 report
Status: DONE_WITH_CONCERNS
Changed:
- test_score_review.py: new class KeyHasFaultTexts (4 tests: a, b, c, d) plus helpers fault_texts and all_items. fault_texts reads fault-descriptions.md at run time.
- answer-key.json: added "fault" and "not_this" to all 5 items; nothing else changed. M2 and M3 have "not_this" = "".
- score_review.py untouched.
Red run (before key change): 37 tests, 3 failures (a, b, c); d passed. See 1b/red-1b-1.txt.
Green run: 37 tests OK, exit=0. See 1b/green-1b-1.txt.
Concerns:
1. Test d duplicates the existing KeyHasTextForEveryItemLine test, so it could not fail first; it passed in the red run.
2. "not_this" copies the text after "Not this (mine):" without the sentence-ending full stop (the stop ends the sentence in the file; it is not part of the described fault). The test strips it the same way. If Jackson wants the stop kept, change both.
