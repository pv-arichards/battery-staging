# Re-review: 1b-2b tests fix (pass-rule "and not not_checked")

Verdict: ADDRESSED.

- Real score_review.py: score() still returns "passed": not missed and not extra and not not_checked (read this session). Full suite on the real folder: 68 tests, OK.
- Fix diff (tests only) adds a constant UNCHECKED_TWIN and two tests in ReceiptsGate: one calls score() on one item with two word-matching findings (one "same" receipt, one none), asserts missed and extra empty, not_checked is M1, passed False; one runs the command line and asserts exit 1, FOUND M1, NOT CHECKED line, no MISSED/EXTRA, ends FAIL.
- Mutation in a scratch copy (clause removed): the two new tests FAIL. With the clause restored in the copy, the two new tests pass.
- Scratch-copy caveat: 7 other tests ERROR in the copy both with and without the clause (same 7 names), and pass in the real folder; so they are copy-environment errors (likely absolute paths), not caused by the clause or the fix. No breakage found in the fix diff.
