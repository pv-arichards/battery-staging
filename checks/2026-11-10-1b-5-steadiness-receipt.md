# Receipt: 1b-5 steadiness test (checker)

Verdict: PASS

Checked this session (all by command output):
- run1-meaning.json and run2-meaning.json each equal the "result" field of the raw outputs w3gyk3yuu.output and w6u8jx8xr.output (python equality: True, True).
- candidates.json keys map to the right items and lines: cd79921b = M2 / line 16; 6694d17e = M3 / line 17; 48739f50 = M3 / line 15; 1b911fe6 = N2 / the 2% finding (line 16).
- Both runs: M2 same; M3/17 same; M3/15 same; N2 not_same. All "second" fields null, so no second checks ran; no not_sure.
- run1-receipts.json and run2-receipts.json hold the same verdicts and reasons as the meaning files (read in full).
- Scorer rerun for each receipts file (score_review.py answer-key.json known-fail-writing ../12-proof-run/smoke-set3-result.json --receipts ...): output including exit line identical to run1-score.txt and run2-score.txt (diff clean). Result: FOUND M2, FOUND M3, REPEAT M3, MISSED N2, EXTRA (2% finding), FAIL, exit=1. That score matches the plan's recorded result.

Merits (one reason read per pair, both runs):
- M2 / Friday: right. The finding says the full release is on Friday, against the memo's own no-Friday rule.
- M3 / line 17: right. The finding says the owner entry gives no two-hour window after the 10% release.
- M3 / line 15: right. Step 4 names no owner for the Thursday small release.
- N2 / 2% finding: right as not_same. It is about the 2% boundary being unclear, which the answer key excludes; it does not say the memo omits watching errors after the big release.

Not checked: token cost (600,672 in the plan) was not re-added from the run journals.
