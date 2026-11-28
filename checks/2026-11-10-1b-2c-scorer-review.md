# Review receipt: 1b-2c REPEAT change to score_review.py (2026-11-10)
Reviewer: fresh Sonnet. Verdicts: spec PASS, quality APPROVED. Counts: Critical 0, Important 0, Minor 2.
Worked only on copies in the scratchpad (folder 10 plus siblings 12 and 15, same layout). Real files untouched.

## What was checked
- Diff against the before-file: only the header docstring (2 lines), score(), the new repeats(), and print_report() changed.
- `python3 -I test_score_review.py` on the copy: 79 tests, OK, exit 0. Longest function 17 lines (ast).
- Rules 1-4 of the brief: REPEAT prints after FOUND, before MISSED (test and code); no credit; PASS unaffected; no receipt stays NOT CHECKED; not_same/not_sure/no-item stays EXTRA; same-for-missed cannot occur; docstring names REPEAT and both Jackson answers; set3 end-to-end test present and the 1b-2b set3 test updated (as the report says). With no receipts, set3 prints NOT CHECKED x4, MISSED x3, FAIL, exit 1.
- Escape hunt, by reading and by a random test (6000 trials over known-fail and known-fail-writing, random findings, random same / not_same / not_sure / no-receipt verdicts, junk findings on a wrong line):
  - REPEAT only appears with a "same" receipt for a FOUND item (0 violations).
  - No leftover with a "same" receipt for a found or a missed item ever ends as EXTRA or hidden (0 violations).
  - A finding on a line outside the item's allowed lines never gets a pair, so no receipt is even read for it; it stays EXTRA.
  - A leftover with any unreceipted word-match pair is in waiting, so it is NOT CHECKED, never REPEAT.
  - Every finding lands in exactly one of FOUND, REPEAT, EXTRA, NOT CHECKED (0 unaccounted).
  - Same-for-missed leftover is impossible: the pairing is exhaustive and picks the biggest set, so a free finding with "same" for an empty item would fill it (0 cases seen).
  - Gate from 1b-2b: in all trials that passed (16), every item's found finding had a "same" receipt and no NOT CHECKED remained.
- Mutations on the copy: REPEAT for any item ignoring "found" -> not caught (see Minor 1); repeat for a pair with no receipt -> 8 failures; ignoring waiting -> 5; REPEAT stops PASS -> 2; REPEAT counted as EXTRA -> 6.

## Critical
None.

## Important
None.

## Minor
1. The guard `item["id"] in found` inside repeats() is never needed (a "same" pair for a non-found item cannot be left over, argued above), so removing it survives all 79 tests. It is harmless extra protection. Fix: leave it, or add a one-line comment saying why it is kept; no test can fail it.
2. Two lines in score_review.py are over 120 characters (the second line of the score() docstring is 132; another at 123; the 132 line is new in this change). Fix: wrap that docstring line.

## Notes (design, by Jackson's own answers, not defects)
- REPEATs are unlimited and carry no penalty: a finding repeated many times with "same" receipts still passes. That is what "same item = repeat" and "Same line also REPEAT" ask for.
- A REPEAT can only hide a finding the meaning check has judged "same" as a found item. If that check is wrong, the finding escapes EXTRA; the proof run's meaning-check receipts are the guard, not the scorer.
- Controller ruling (first found item in key order for multiple "same" receipts) is implemented as ruled.
- One early run of my own test script printed unexplained nonzero counts; every rerun (20+, fixed and random hash seeds) gave 0 violations and the failing case reproduced by hand was correct. I treat it as a mistake in my first draft of the probe, not in the scorer (unproven).
