# Review round 3 (triple check): "Piece 1b in detail" plus the "Superseded ..." line under "Piece 3 in detail" (plans/minimal-loop-plan.md)
Date 2026-11-10. Reviewer: fresh Sonnet. Changed no file except this receipt.
Result: PASS (BLOCKING 0, NON-BLOCKING 3).

Sources opened this session: the plan section (draft 3) and the Superseded line; the draft-2 backup (diffed against draft 3); review-checklist.md; the round 2 receipt; jackson-answers-record.md entries "Fault text", "Double rpt", "Scorer fix", "D2 calls"; answer-key.json; fault-descriptions.md; test_score_review.py (33 "def test"); the practice files release-plan.md, slugify.js, slugify.test.js in tests/targets.
Not rerun: the prototype (rounds 1 and 2 did). The cost arithmetic was checked by hand: 4 x 2 x 76,000 = 608,000; 4 x 76,000 = 304,000.

## Round 2 findings
- N1 (missing receipts file exit 2 vs set 1): ADDRESSED. Flow step 3: receipts.py creates the empty file and runs for every set even with zero pairs; 1b-3 tests "the file is created when absent".
- N2 (checker version source, build order): ADDRESSED. Flow step 1: sha256 of the whole meaning.js file, one function for both modes; 1b-2a says built after 1b-4; 1b-4 says "Built before 1b-2a"; a key test edits meaning.js.
- N3 (Piece 3 stale): ADDRESSED. One "Superseded in steps 5 and 6 and in the cost by ..." line sits under the Piece 3 heading, and says step 7's rerun rule waits on Q-b. Diff against the backup shows that line is the only Piece 3 change.
- N4 (thin test lists): ADDRESSED. 1b-2a lists the filter tests (receipt omits the pair, any verdict; bad or missing file exits 2); 1b-2c lists another-line and same-line REPEAT tests; 1b-3 lists five tests.
- N5 (fixture): ADDRESSED. Whole smoke-set3-result.json copy plus four named verdicts, full expected output, line text source named (line_text map), coverage test named. Checked against the key: M2 line 16, M3 lines 15 and 17, N2 lines 9 and 16, so the expected output is consistent.
- N6 (meaning.js gaps): ADDRESSED. 1b-4 now covers missing or empty key, fault or problem, both copies of a duplicate key, and a stand-in test for the "finding, not an instruction" line.
- N7 (checker sees line text): ADDRESSED by dropping it. Flow step 2 "sees only the fault text, its 'not this' line and the finding"; 1b-4 tests the prompt does not hold the line text; line text stays in the key only. Matches the D2 reading.
- N8 (plain words): ADDRESSED for the words round 2 named (key explained as a fixed-length code, "schema" and "replayed" explained). Residue: see new N-c.
- N9 (Q-a and Q-b written as steps): ADDRESSED as a labelled choice. The same-line EXTRA step and the not_sure step are still written out, each marked open or (mine), and the tests are named as flippable. Round 2 said this was Jackson's call; it stays listed in "Questions for Jackson".

## line_text claim (asked specifically)
Coverage: YES, complete. answer-key.json line_text has an entry for every allowed line of every item:
- M1: slugify.js 7 present.
- N1: slugify.test.js 10 and slugify.js 7 present.
- M2: release-plan.md 16 present.
- M3: release-plan.md 15 and 17 present.
- N2: release-plan.md 9 and 16 present.
No missing lines.
But the entries are short fragments, not the full line: for release-plan.md line 9 the map holds "error rate" while the file line is "- The error rate is watched for one hour after release; above 2% means stop."; line 15 holds "Thursday" (file: "4. Release to 10% of users on Thursday at 10:00."); 16 holds "Friday"; 17 holds "Dana"; slugify.js 7 holds the text without its leading spaces. See N-a.

## NEW FINDINGS
BLOCKING: none.

NON-BLOCKING:
- N-a. Plan says "the real line text" (flow step 1, 1b-2a "line text comes from line_text") but the map holds fragments, so 5 of 8 are not the real line. It does no harm to the key (a fixed input is still a fixed input) but the words are false as written. Fix: say "line excerpt", or fill the map with whole lines and add a test that each map entry equals the file's line.
- N-b. The 1b-4 test "the prompt does not hold the line text" cannot work with these fragments: "Friday", "Thursday" and "error rate" already appear in the fault text, so a plain search for the fragment would fail a correct prompt. Fix: use a stand-in pair whose line text is a made-up unique string and check that string is absent from the prompt.
- N-c. Plain words: 1b-4 and Pieces still say "stand-in helpers", "forced schema" and "maxAgents" without a same-sentence meaning (flow step 2 explains the schema, 1b-4 does not point to it). Fix: add a few words at first use in 1b-4 (for example "stand-in helpers (fake helpers that return a fixed answer)", "maxAgents (the most helper calls allowed)").

## Checklist 1 to 9
1 holds (words floor, must-not-match, meaning check, veto only, replay, missing check fails, repeat, steadiness run all present). 2 holds (flow step 4: meaning settled before best pairing). 3 holds (caller saves files; Workflow script touches none). 4 holds (Sonnet, effort medium, marked). 5 holds (one file per piece, tests first, 40-line limit stated). 6 holds (picks marked (mine); sources cited; no line-number pointers to changeable files). 7 holds (cost stated, 608,000 and 304,000; Q-c asks before 1b-5). 8 holds (0/1/2; no receipt gives NOT CHECKED, exit 1; bad file exit 2). 9 holds with the caveat in N9.
