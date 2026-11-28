# Piece 1 re-verification (2026-11-10, after Jackson: "challenge your work on piece 1 to ensure its actually done")
Skills: superpowers:verification-before-completion, reasoning-services:proving-with-logic, reasoning-services:refining-iteratively.
Fresh evidence (all run in this check):
- python3 -I test_score_review.py: Ran 32 tests, OK.
- red.txt: ModuleNotFoundError before the scorer existed (done-point 1). fix-round-1-red.txt: FAILED (failures=4) before the round 1 fix.
- answer-key.json vs the plan: every item's lines and word groups match the plan text exactly (script compare).
- Exit 2: missing key file, unknown set, malformed finding (earlier), malformed key item: all exit 2 with CANNOT READ.
- Matching rule: an independent brute force over all 4,096 patterns of which finding can fill which item (3 items, 4 findings): 0 mismatches in items filled or planted preferred; 0 cases where finding order changes the filled items.
- Exit-code promise proved with the formal-logic solver (entails, proof_status proved): from the code's rules (score line 47: passed = no missed and no extra; main: exit 0 when passed, 1 otherwise; load: exit 2 when unreadable), it follows that exit 0 implies readable, nothing missed, nothing extra; any miss or extra on readable input gives exit 1; unreadable gives exit 2; exit 0 and 2 never both.
GAP FOUND: the plan says the scorer prints "per key item, FOUND with the finding that matched"; it prints only path:line ("FOUND M1 at /w/slugify.js:7"). When M1 and N1 both match on slugify.js line 7, the output cannot show which finding filled which item. No test checks the FOUND output. Sent to fix round 2.
Not applied: reasoning-services:refining-iteratively. Its own text: "Not this tool when: the task has a verifiable correct answer (use a solver or a test)" and "Using it for factual accuracy" is an anti-pattern; piece 1 is code with tests, so a solver and tests were used instead.
Fix round 2 result (controller rerun): 33 tests OK; FOUND lines now carry the matched finding's problem text.
Piece 2 re-verification (same method): 24/24 pass fresh; each done-point 2 case has a named test in test_loop.js; an end-to-end probe (loop through the harness, then piece 1's scorer on its result) worked; no new gap. Two probe errors were mine (finder answers use a flat path/line/problem shape; checker numbers start at 1, loop.js lines 20, 92, 166).
