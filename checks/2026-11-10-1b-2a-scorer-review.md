# Review receipt: score_review.py --candidates (task 1b-2a)
Reviewer: fresh Sonnet reviewer, 2026-11-10. Changed no real file; all runs used scratch copies in the scratchpad.
Verdicts: spec PASS. quality APPROVED. Critical 0, Important 0, Minor 1.

## Evidence
- Diff against the backup: only added code (docstring lines, hashlib import, MEANING_PATH, 7 new functions, a 2-line branch at the top of main). No existing line changed.
- Tests: `python3 -I test_score_review.py` gives 47 tests, OK.
- Brief item 1/2: candidates on a copy of smoke-set3-result.json (set known-fail-writing) printed {"pairs": [...]}, exit 0, 4 pairs in order M2/16, M3/17, M3/15, N2/16.
- Brief item 3 (by hand): rebuilt the key for the first pair in a separate script: json.dumps([set, id, fault, not_this, basename, line, problem, line_excerpt "Friday", sha256 of meaning.js bytes], ensure_ascii=False), sha256 of utf-8 bytes. Result equals the printed key (True). checker_version and pair_key are separate functions; checker_version takes an optional path.
- Item 4: receipts missing, "[]", "x", a JSON string, empty file, a directory, null, non-UTF-8 bytes: all exit 2 with "CANNOT READ: ...". "{}" leaves 4 pairs; a receipt holding one key leaves 3. meaning.js missing: exit 2.
- Item 5: missing KEY, unknown SET, missing RESULT, wrong argument count, dangling --receipts, unknown flag: all exit 2.
- Item 6/old mode: old (backup) and new give byte-identical stdout, stderr and exit code on three sets (known-fail-writing, known-fail, known-pass) and on the usage error. Longest function (AST count) is 17 lines (run_candidates). Header docstring names the mode and "Jury reframe (Recommended)". No line-number pointers in comments.
- Set known-pass: {"pairs": []}, exit 0.
- Ruled extra (exit 2 for an item lacking fault/not_this text): confirmed exit 2 when fault is removed; not counted against spec.

## Critical
None.
## Important
None.
## Minor
1. A key whose line_text for the chosen set is not an object (example: "line_text": {"known-fail-writing": "x"}) makes --candidates crash with an AttributeError traceback and exit 1, not exit 2. Brief item 5 covers bad KEY by "exit 2 as today"; the old mode never read line_text, so this is new exposure, and the existing key file is fine. Fix: have run_candidates (or pair_key's caller) catch AttributeError/TypeError and print "CANNOT READ", or check the line_text shape before use. Not blocking.
