# Piece 1, fix round 1 of 5: open findings (verbatim from the receipts)
Receipts: J/checks/2026-11-10-piece1-score-review-review.md, J/checks/2026-11-10-piece1-tests-review.md (J = /Users/andre.richardson/Documents/jackson-richards).
Spot-check by the controller: a result with findings ["just a string"] makes score_review.py crash with AttributeError instead of exit 2 (run 2026-11-10).

F1 (score_review.py): "a finding that is not an object (a string, null, or a list "where") crashes score_review.py with a traceback and exit 1 instead of exit 2 (lines 17-18; load at 58 only checks that findings is a list). A key item missing fields also gets no exit 2 (score runs outside the try). Fix: validate the shapes in load and raise ValueError; add tests."
F2 (test_score_review.py): "Changing the word rule in score_review.py line 22 from "a word from every group" to "a word from any one group" leaves all 20 tests passing, so add tests (dashes with no trim word; "test" with no trim/dash word) and a mutation.txt entry."
F3 (test_score_review.py): "The line-16 "both orders" test (test_score_review.py:116-121) uses findings that cannot fill each other's item, so it cannot catch order dependence; add a line-16 finding holding both "Friday" and "watch"."
F4 (test_score_review.py): "The key-line test loops over the key's own line_text, so emptying line_text still passes; assert every item line has a line_text entry."
Minor (deferred unless trivial): line 7.0 or true matches line 7 or 1, so require an int; M3 line 17 is never exercised.
