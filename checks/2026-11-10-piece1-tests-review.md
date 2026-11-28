Verdict: BLOCKING (3 items)

Reviewed: test_score_review.py (folder 10-build-answer-key-scorer), against plan "Piece 1 in detail" done-points 1 and 2. I ran the tests (20 pass) and ran my own breaks of the scorer in a scratch folder, writing nothing else.

Done-point 1: OK. red.txt shows ModuleNotFoundError for score_review before the scorer existed (a missing-file failure, which the plan accepts).
Done-point 2 coverage: all 12 listed cases have a test. Each listed case I broke (greedy pairing, ignoring extras, full path, no planted preference, dropping the line check, exit code) was caught. The 5 breaks in mutation.txt are real and caught. Docstring quotes Jackson's asks (lines 2-4).

## BLOCKING

1. A weakened word rule slips through. I changed score_review.py line 22 from `all(any(word...) for group...)` to `any(any(word...) for group...)` (a finding needs a word from only ONE group, not each group). All 20 tests still passed. The key says each group needs a word (answer-key.json note; plan "must contain one of ... and one of ..."). The only word-related test (test_score_review.py:89-93) uses text with no key word at all, so it cannot see this. mutation.txt "word check removed" does not cover it. Fix: add tests such as a line-7 finding that says "dashes" but never trim/leading/trailing (M1 missed), and a slugify.test.js line 10 finding that says "test" but no trim/dash/hyphen (N1 missed); add this break to mutation.txt.

2. The "two findings on release-plan.md line 16, both orders" test cannot fail on order (test_score_review.py:116-121). The watch finding (line 117) has no "Friday" and M2 (line 29) has no watch/monitor/error rate, so neither can ever fill the other's item. A scorer that takes the first match would pass. The plan's point is that a line-16 finding that could fit both M2 and N2 is paired correctly in either order. Fix: add a version where the line-16 finding holds both "Friday" and "watch", given before and after the plain M2 finding, and require M2, M3, N2 all FOUND with no EXTRA.

3. The key-line test can pass while checking nothing. It loops over the key's own `line_text` (test_score_review.py:167). I emptied `line_text` in a scratch copy of the key: all tests still passed. Nothing ties each item's allowed lines to a `line_text` entry either. Plan done-point 2 requires the key lines be confirmed against the real files. Fix: have the test assert that every (file, line) in every item's `lines` has a `line_text` entry, and that `line_text` is not empty.

## Lesser (not blocking)

- M3's second allowed line (release-plan.md 17) is never used by any test; removing it from the key left all tests passing. Fix: add a perfect-result case for set 3 with M3 given at line 17.
- Right-line-wrong-problem and one-line-off are tested on M1 only (lines 82-93); the plan does not require more.
- slugify.test.js line 10 is `['', ''],` and is the last of the 5 cases (real file lines 5-11), matching the plan's "last test case".
