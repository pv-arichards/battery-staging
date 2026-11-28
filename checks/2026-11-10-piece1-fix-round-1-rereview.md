Verdict: all findings addressed

Re-review of piece 1 fix round 1 (folder W = agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/10-build-answer-key-scorer/). I ran `python3 -I test_score_review.py` this turn: Ran 32 tests, OK. I also ran scratch inputs against the real key.

F1 ADDRESSED. score_review.py:53-61 `check_finding` raises ValueError for a non-dict finding, a where that is not an object with a text path, and a non-text problem. Lines 64-73 `check_item` checks id/kind/lines/words shapes. Line 99 `check_shapes(...)` runs inside load's try (lines 91-102), which prints "CANNOT READ" and raises SystemExit(2). Scratch runs: findings ["s"], [{"where":[1]...}] gave exit 2; [] gave 0; a valid wrong finding gave 1. Tests: CommandLine at test_score_review.py:216, 220, 226 (they also assert no Traceback).
F2 ADDRESSED. Tests EveryWordGroupNeeded (test_score_review.py:126-144), four cases. mutation.txt last line: word rule "from every group" changed to "from any one group" -> FAILED (failures=4). Code line 25 `all(any(...) for group ...)` is the plan's rule.
F3 ADDRESSED. test_score_review.py:148-153 uses a line-16 finding holding "Friday" and "watch", all 6 orders of [M2, both, M3], expects M2, M3, N2 found and no extras. Greedy first-match would fail it.
F4 ADDRESSED. test_score_review.py:250-261: `lines_without_text` plus a test that the real key has text for every item line, and a test that an emptied or blanked line_text is caught.
Minor (line int) ADDRESSED. score_review.py:20 `if isinstance(line, bool) or not isinstance(line, int): return False`; test LineMustBeAnInteger (:162). Scratch run with line 7.0 gave an EXTRA, not a match.
Minor (M3 on line 17) ADDRESSED. MixedPairings.test_m3_on_line_17_is_found (:155).

New breakage: none found.
- Plan rules unchanged: lines 15-25 and 28-40 keep the matching rule, best-pairing, planted-preferred tie-break; items and exit codes 0/1/2 as the plan says (main, lines 111-124).
- Longest function is `best_pairing` at 13 lines; none near 40.
- A valid result is not refused: a missing where, missing line, or non-int line still scores (as missed/EXTRA, exit 1), not exit 2.

Deferred (not blocking):
- A finding with "where": {"path": null} now exits 2 (check_finding line 58 requires path be text if present). The old review.json shape is not shown to carry null paths; confirm against a real result before wiring the scorer in.
- check_item accepts a key line number of true/false (bool is an int); trivial, the key is hand-written.
