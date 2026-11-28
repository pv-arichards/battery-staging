# Review receipt: answer-key.json, task 1b-1 (2026-11-10)
Verdicts: spec compliance PASS. Quality APPROVED.
Counts: Critical 0, Important 0, Minor 2.

## Evidence (all run this session)
- Parsed the backup and the new key with python3 -I. With "fault" and "not_this" removed from every object, the new key equals the backup exactly (output: "whole same True"). No other field changed.
- All 5 items (M1, N1, M2, M3, N2) have both new fields as text.
- "fault" for each id equals the quoted Fault text in fault-descriptions.md, compared by script with ==: M1 True, N1 True, M2 True, M3 True, N2 True.
- "not_this" equals the Not this (mine) text for M1, N1, N2, and is "" for M2 and M3 (which have none in the file). The only difference is the final full stop, see Minor 1.
- python3 -I test_score_review.py: Ran 37 tests, OK.
- score_review.py was not in scope of this review beyond the brief saying it stays unchanged; the green run shows check_item accepts the key.

## Critical
None.

## Important
None.

## Minor
1. "not_this" for M1, N1, N2 leaves off the sentence-ending full stop that follows the text in fault-descriptions.md. The brief says "the text after Not this (mine):", which can be read to include the stop. The implementer disclosed this and the test strips it the same way. Fix if Jackson wants the stop kept: add it to the three values and to the test.
2. Test d (line_text covers every allowed line) duplicates the existing KeyHasTextForEveryItemLine test and passed in the red run, so it cannot fail first. Disclosed by the implementer; harmless, but it does not prove anything new.
