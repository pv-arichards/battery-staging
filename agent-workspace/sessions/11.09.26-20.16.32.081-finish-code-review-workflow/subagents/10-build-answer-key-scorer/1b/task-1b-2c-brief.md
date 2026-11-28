# Task 1b-2c brief: REPEAT and the end-to-end must-not-match test (test first)
Where it fits: piece 1b of plans/minimal-loop-plan.md, approved by Jackson 2026-11-10; last change to score_review.py. 1b-2b added the receipts gate (credit only with a "same" receipt; NOT CHECKED; exit 2 on bad receipts).
Folder: /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/10-build-answer-key-scorer/ (not in git; run no git command).
Jackson's answers: "Scorer: same item = repeat (Recommended)" and, for the same line, "Same line also REPEAT".
Change:
1. After the best pairing is chosen, a leftover finding that has a "same" receipt for an item that is already FOUND, on any of that item's allowed lines (the same line included), prints `REPEAT <item id> at <path>:<line>: <problem>` and is not EXTRA. It gives no credit. REPEAT lines come after FOUND lines and before MISSED.
2. A REPEAT does not stop exit 0. A leftover finding with no receipt is still NOT CHECKED; one whose receipts are all not_same / not_sure, or that matches no filled item, is still EXTRA.
3. A finding whose "same" receipt is for an item that is MISSED cannot be a REPEAT (it would have filled it); keep today's behaviour there.
4. Functions at most 40 lines; plain-word comments; header docstring gains one line naming REPEAT and both Jackson answers.
Tests first (save the failing run to 1b/red-1b-2c.txt):
 a. another allowed line: M3 filled by the line 17 finding, the line 15 finding with a same receipt for M3 gives REPEAT, not EXTRA;
 b. the same line: two findings on slugify.js line 7 both with same receipts for M1 (and none for N1 beyond words) — the second prints REPEAT M1 (build the case so N1 is filled by its own finding on slugify.test.js line 10, so the set can pass);
 c. a REPEAT with everything else found and no EXTRA gives PASS, exit 0;
 d. a leftover finding with a not_same receipt for the filled item stays EXTRA;
 e. the end-to-end must-not-match test: a copy of ../12-proof-run/smoke-set3-result.json (all 4 findings) plus receipts M2/line16 same, M3/line17 same, M3/line15 same, N2/2%-finding not_same gives exactly: FOUND M2, FOUND M3, REPEAT M3 (the other line), MISSED N2, EXTRA for the 2% finding, FAIL, exit 1; and with no receipts: NOT CHECKED for all 4, exit 1. Update the 1b-2b set3 test that expected the second M3 finding as EXTRA, and say so in the report.
Done when `python3 -I test_score_review.py; echo "exit=$?"` is all OK, exit 0, and the red file holds the failing run. Never edit score_review.py to test your tests on the real file; use a scratch copy if you need to prove a test can fail.
Rules: start no helpers; ask no reviewer. Report: full report to 1b/task-1b-2c-report.md; return only status, one-line test summary, concerns.
