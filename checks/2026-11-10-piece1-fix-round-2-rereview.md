Verdict: all findings addressed

G1 ADDRESSED.
- score_review.py:118 now prints `FOUND {id} at {where}: {problem}`, same shape as the EXTRA line (:122).
- test_score_review.py:210-216 (test_found_lines_carry_each_findings_own_problem_text): two findings on slugify.js line 7; asserts M1 and N1 FOUND lines each carry their own problem text. Red run (fix-round-2-red.txt) shows it failing on the old output; I ran `python3 -I test_score_review.py` this turn: 33 tests, OK.

New breakage check (changed lines only):
- MISSED (:120), EXTRA (:122), PASS/FAIL (:123) unchanged.
- Exit codes unchanged (:124 returns 0/1; 2 paths at :114 and :102).
- main is lines 111-124, 14 lines, under 40.
No new breakage found.
