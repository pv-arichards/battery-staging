# Review receipt: task 1b-1 tests (test_score_review.py, class KeyHasFaultTexts)
Date: 2026-11-10. Reviewer: fresh Sonnet. Changed no file except this receipt.

Verdicts: spec PASS. quality APPROVED.

## Evidence
- Diff against backups/test_score_review.py.before-2026-11-10-1b-1: adds FAULT_FILE, fault_texts, all_items and class KeyHasFaultTexts with 4 tests. Nothing else changed.
- Spec: test a (fields present, text, fault non-empty), b (fault equals quoted Fault text, read from fault-descriptions.md at run time, and ids match both ways), c (not_this equals the Not-this text, "" when none), d (line_text covers every allowed line, via lines_without_text). All four exist and do what the brief says.
- Real run this turn: full file, all tests OK (green).
- Mutation run on a scratch copy of the folder (real answer-key.json never touched). Each mutation failed the named test(s):
  - delete fault, fault = 5, fault = "": a and b fail.
  - fault typo, trailing space, swapped faults between M2 and M3: b fails.
  - delete not_this: a and c fail. N1 not_this blank, M2 not_this "x", N2 extra full stop, N2 reworded: c fails.
  - drop last item: b fails (id lists differ). Extra item Z9: b, c (error) and d fail.
  - remove a line_text entry (slugify.js line 7): d fails.
  - baseline unmutated: 4 OK.
- Function length: no function in the file is over 25 lines (checked with ast); limit 40.
- Red run file 1b/red-1b-1.txt shows 3 failures (a, b, c) before the key change, as the report says.

## Findings
Critical: none.
Important: none.
Minor:
1. Test d duplicates KeyHasTextForEveryItemLine (known, kept by ruling). It cannot fail first; it passed in the red run.
2. fault_texts strips a final full stop from the Not-this text, so a key value written with the stop would fail (shown by the N2 extra-stop mutation). That is consistent with the key and the implementer's concern 2; Jackson decides whether to keep it.
3. The parser assumes each entry line starts with "- " and has a double-quoted Fault. A malformed line in fault-descriptions.md raises IndexError (a loud failure, not a silent pass), which is acceptable.
