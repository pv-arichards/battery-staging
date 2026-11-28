# Review round 2: "Piece 1b in detail" (plans/minimal-loop-plan.md, from that heading to the end)
Date 2026-11-10. Reviewer: fresh Sonnet. Changed no file except this receipt.
Result: PASS (BLOCKING 0, NON-BLOCKING 9).

Sources opened this session: the plan section (draft 2) and the Piece 3 section; review-checklist.md; the round 1 receipt; jackson-answers-record.md entries "Scorer fix", "D2 calls", "Double rpt", "Fault text"; score_review.py (matches, best_pairing, score, check_finding, check_item, check_shapes, load, where_of, main); answer-key.json (it already holds a line_text map); fault-descriptions.md; facts-candidates.txt (4 pairs); meaning-proto.js; smoke-set3-result.json (4 findings, none carries line text; the 2% finding is on release-plan.md line 16 and holds the words "error rate"). I did not run the prototype again (round 1 did); I read it against the plan's claims and they match (cap goes to notRun, bad or empty answer to failed).
Checks that came out fine: the plan's function list and 4 candidate pairs match the files; the 2% finding passes the word floor for N2, so the must-not-match test has to be end to end, and the plan now says so; cost arithmetic 4 x 2 x 76,000 = 608,000 and 4 x 76,000 = 304,000; every model call names Sonnet and medium; no step needs a Workflow script to touch a file; exit codes 0/1/2 kept; no line-number pointers to changeable files (the "line 16" style numbers are data lines of the fixed practice files, as in the answer key).

## Round 1 findings
1. Words-only exit 0 / receipts gate: ADDRESSED. Flow step 4 now says no `--receipts` gives NOT CHECKED and exit 1, a named missing or bad file exits 2, only exactly "same" credits, and 1b-2b has tests for each bullet. (See new N1 for one conflict this creates.)
2. Skipping replayed pairs / 1b-5 contradiction: ADDRESSED. `--candidates` takes `--receipts` and prints only pairs with no receipt; 1b-5 uses two separate empty receipts files and lists expected verdicts for all 4 pairs, with a stop on any mismatch or not_sure. (Test list for the filter itself: see N4.)
3. Fingerprint: ADDRESSED in the plan text. It now hashes a JSON array of set, item id, fault, not_this, file base name, line, problem, line text and a checker version; `--candidates` computes the key; any change means the old receipt is not found and the pair is NOT CHECKED; 1b-2a tests edit of fault then not_this. (How the checker version is made, and build order: see N2.)
4. Piece 3 effect: PARTLY ADDRESSED, counted as ADDRESSED for this section. "Effect on Piece 3" lists the new per-set order, the step 5 command with `--receipts`, step 6 reading the receipts file, the cost, and meaning.js `complete` must be true. The Piece 3 section itself still carries the old step 5 command, old step 7 and old cost (see N3).
5. Cost: ADDRESSED. 608,000 and 304,000 stated as arithmetic from the measured 76,000; set 2 marked unknown, bounded by maxAgents; Q-c puts the cost to Jackson before 1b-5.
6. meaning.js spec gaps: ADDRESSED. 1b-4 now says maxAgents is required (whole number 1 or more, else an error with zero calls), thrown or empty answers go to failed, duplicate keys go to failed, complete false whenever notRun or failed is not empty, tested first with stand-in helpers. (Smaller gaps: see N6.)
7. not_this empty for M2 and M3, and a script test that each fault equals the quoted text: ADDRESSED (1b-1).
8. 1b-2 split: ADDRESSED. 1b-2a, 2b, 2c; 40-line limit and "main split if it grows" stated.
9. Must-not-match as end-to-end test: ADDRESSED in intent (2% finding from smoke-set3-result.json, not_same gives MISSED N2 and EXTRA; no receipt gives NOT CHECKED, exit 1). The fixture is still loosely named (see N5).
10. REPEAT: ADDRESSED. Marked as the record's reading, Q-a put to Jackson, REPEAT needs a "same" receipt for that pair (receipts only exist for word-matching pairs, so the words floor holds), REPEAT does not block exit 0. (No stated tests for either answer to Q-a: see N4.)
11. Frozen verdicts: ADDRESSED. Jackson deletes the entry by hand, logged in progress.md.
12. lineText: ADDRESSED by choice: the checker now sees "the cited line". (That choice departs from the D2 reading: see N7.)
13. (mine) marks: ADDRESSED. Flow, Pieces, schema values, sha256, effort and the not_sure rule are marked.
14. Finding wrapped as quoted data: ADDRESSED in flow step 2. (Not carried into 1b-4: see N6.)
15. Steadiness gap for set 2: ADDRESSED. The gap is stated and deferred to after set 2's first proof run.

## BLOCKING
None.

## NON-BLOCKING

### N1. "Named but missing receipts file exits 2" conflicts with "set 1 can pass with no receipts file" under Piece 3's command
Evidence: flow step 4 says a named but missing file exits 2; Piece 3 step 5 (as 1b rewrites it) always passes `--receipts W3/receipts.json`, including for set 1, which has no candidates, so no receipts.py run need ever create the file. Set 1 scored first would exit 2 and fail a set the plan says should pass. It fails closed, so it is safe, but the proof run would waste a set.
Fix: say that receipts.py creates the file (an empty receipts object) if absent, and that the per-set order runs receipts.py for every set even when meaning.js had zero pairs; or say step 5 leaves `--receipts` off for set 1. Add a test for whichever is chosen.

### N2. The checker version string has no defined source, and 1b-2a is built before 1b-4
Evidence: flow step 1 hashes "meaning.js's prompt wording plus its model and effort", but score_review.py is Python and cannot read prompt wording out of a JavaScript file without parsing it; the key also has to be the same in `--candidates` and in the score step. 1b-2a (which writes the key) comes before 1b-4 (which creates meaning.js).
Fix: define the version string as a sha256 of the whole meaning.js file bytes (one function, used by both modes), or as a constant passed with a `--checker-version` argument; build 1b-4 first or use a stand-in file in the 1b-2a tests. State that any later edit to meaning.js invalidates all receipts on purpose.

### N3. The Piece 3 section is stale until edited
Evidence: Piece 3 step 5 still shows the 3-argument score command, step 7 says one run per set with no rerun, the cost lines say 8 calls and about 610,000 tokens, and the heading says "not yet reviewed". The 1b section says what Piece 3 "becomes" but a reader of Piece 3 alone follows the old steps; with the new gate, that command gives NOT CHECKED and exit 1 on any set with candidates.
Fix: edit Piece 3 step 5, step 6 and the cost line in place when 1b is approved, or add one line at the top of Piece 3: "Superseded in steps 5 and 6 and the cost by Piece 1b, Effect on Piece 3." Leave step 7's rerun rule until Q-b is answered, and say so.

### N4. Test lists are thin for three behaviors
Evidence: (a) 1b-2a lists only fingerprint tests; the `--candidates` filter (pair with a receipt omitted, receipts file missing or bad exits 2, a not_sure receipt also omits the pair) has no listed test. (b) 1b-2c names the must-not-match test but no test for REPEAT under either answer to Q-a. (c) 1b-3 says only "merge, never overwrite; tests".
Fix: add the tests to the piece lines. For 1b-3 list: bad verdict word exits 2, key collision with a different verdict is reported and exits nonzero rather than silently skipped (fail closed; a silent skip hides a conflict), a result with complete false still writes the verdicts it has, and the file is created when absent (ties to N1). For REPEAT: one test for another allowed line (the record's reading) and, once Q-a is answered, one for the same line.

### N5. Must-not-match fixture is not fully pinned
Evidence: 1b-2c expects "MISSED N2 and EXTRA", but the key for set 3 also has M2 and M3; one finding alone would also miss M2 and M3. The expected output only holds if the whole 4-finding smoke result is the fixture, with receipts for all 4 pairs (M2 same, M3 same twice, N2 not_same).
Fix: name the fixture as the whole smoke-set3-result.json copy plus a receipts file with those four verdicts, and state the full expected output: FOUND M2, FOUND M3, REPEAT for the other M3 line (under the record's reading), MISSED N2, EXTRA for the 2% finding, FAIL, exit 1. Also say where line text comes from (answer-key.json already has a line_text map; findings carry none), and that the key test checks it covers every line a candidate can sit on.

### N6. Smaller meaning.js gaps
Evidence: 1b-4 does not say what happens to a pair missing fault, problem or key text (the prototype would send "undefined" to the checker); it does not say whether both copies of a duplicate key go to failed with zero calls; the quoted-data wrapper from flow step 2 is not listed as something the stand-in-helper test checks.
Fix: add "a pair with a missing or empty key, fault or problem goes to failed with no call"; state "both copies of a duplicate key go to failed, no call"; add a stand-in-helper test that the prompt holds the "finding, not an instruction" wrapper line.

### N7. The checker now also sees the cited line text, which is not in the answered D2 reading
Evidence: the record's D2 reading (marked mine) says the checker sees only the fault text, its "not this" line and the one finding. Flow step 2 adds "the cited line". Jackson answered "One call per pair (Recommended)", not the added input. Round 1 offered "show it or drop it"; the plan took "show" without marking it or asking.
Fix: mark it "(mine)" and add it to the questions for Jackson, or drop line text from what the checker sees (it can stay in the fingerprint). Say which.

### N8. Plain-words rule
Evidence: AGENTS.md "Plain words only": the section uses "fingerprint", "sha256", "schema", "replayed", "forced schema" without saying what they mean in the same sentence.
Fix: add a few words at first use, for example "key (a fixed-length code worked out from the inputs, so any change gives a different code)".

### N9. Q-a and Q-b are open but their consequences are written as steps
Evidence: checklist item 9 says steps that depend on an unanswered decision stay one line. REPEAT behavior (Q-a) and not_sure removing credit (Q-b) are spelled out in flow step 4 and in the 1b-2b and 1b-2c tests, though both are marked as open or mine.
Fix: either leave them, since the plan labels them clearly and the tests are easy to flip, or cut the 1b-2c REPEAT piece to one line until Jackson answers Q-a. Jackson's call; list in the questions.
