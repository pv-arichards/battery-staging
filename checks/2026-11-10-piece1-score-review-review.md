Verdict: BLOCKING (1 item)

File reviewed: score_review.py (only). Checked against plan "Piece 1 in detail". Ran test_score_review.py (20 tests, OK) and my own inputs in a scratch folder.

## Matches the plan (checked)
- Matching rule, one word per group, one finding per item, every pairing tried, ties to planted, leftovers EXTRA: lines 15-47 do this.
- Output lines FOUND / MISSED / EXTRA / PASS or FAIL, exit 0 only on PASS, exit 1 otherwise: lines 71-84.
- Unreadable key or result, missing set, findings not a list: exit 2 (lines 50-63). Wrong argument count: exit 2.
- No function over 40 lines; each does one job.

## Blocking
1. A finding that is not an object crashes the scorer with a traceback and exit code 1, not exit 2. Exit 1 means "missed or extra", so a broken result file reads as an ordinary fail instead of "cannot read". The plan says exit 2 when the result cannot be read (fail closed).
   - Evidence: score_review.py:17 `where = finding.get("where") or {}` and :18 `where.get("path", "")`; line 58 only checks that `findings` is a list, not what is inside it.
   - Inputs I ran (rc is exit code): `{"findings":["oops"]}` -> AttributeError 'str' has no attribute 'get', rc=1. `{"findings":[null]}` -> AttributeError 'NoneType', rc=1. `{"findings":[{"where":["x"],"problem":"p"}]}` -> AttributeError 'list', rc=1.
   - Same hole for a key whose items lack fields: key `{"sets":{"s":[{"id":"A"}]}}` with empty findings prints MISSED A and FAIL (rc=1) with no error, because `score()` (lines 40-47) runs outside the try block in `load`.
   - Fix: in `load`, after the list check, require every finding to be an object and its "where" (if present) to be an object, and require every key item for the chosen set to have id, kind, lines (list of [name, line] pairs) and words (list of lists); raise ValueError otherwise so it exits 2. Add tests for a string finding, a null finding, a list "where", and a key item missing "words".

## Minor (not blocking)
- A line given as 7.0 or true matches line 7 or 1 because Python compares 7 == 7.0 and 1 == True (line 19). Fix: require `type(line) is int` before matching.
- Word match is a plain substring, so "dash" matches "dashboard". This is what the plan's "holds one word" can mean; no change unless Jackson wants whole-word matching.
