# Receipt: review round 1 of "### Proof run, draft 2" (Piece 3), fresh Sonnet reviewer

Verdict: BLOCKING 4 (plus 6 non-blocking).
Changed no file except this receipt. No Workflow run started. Scratch tests ran in the scratchpad folder r1 (under /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/686910ba-7219-4132-ab7f-c0a939d66fde/scratchpad/).

Read in full: the section; the rest of Piece 3; Piece 1b ("Effect on Piece 3"); the review checklist; the end of jackson-answers-record.md; state.md success criterion 1; loop.js, meaning.js, receipts.py, score_review.py; answer-key.json; smoke-set3-args/result/score; the practice sets and their contract folders.

Checklist results: 1 FAIL (B1, B3, B4); 2 PASS on wording, weak on enforcement (N1); 3 PASS (loop maxAgents 10, meaning 2 x pairs, both match his quoted answers "10 per set (Recommended)" and "Twice the pair count (Recommended)"); 4 FAIL for the no-pairs path (B1), PASS for the pairs path (S/score_review.py ... --receipts accepted, set 2 scratch run gave NOT CHECKED, exit 1); 5 FAIL on the script (B4); 6 FAIL (B2); 7 partial (N5, N6); 8 PASS (meeting line and doubled not_sure are one-line open items; the meeting question is not in the answers record, so it is correctly still open); 9 mostly PASS (N5).

## BLOCKING

B1. Steps 4 and 5 cannot run for a set with no pairs (set 1 is the planned case).
- Step 4 says "If there are none, skip the run"; step 5 says "for a set with no pairs, create an empty receipts file the same way". The same way means `receipts.py MEANING_RESULT RECEIPTS`, which needs a meaning result file that step 4's skip never made.
- Evidence (scratch, set known-pass, empty loop result): `--candidates` printed {"pairs": []}, exit 0. `receipts.py s1-meaning.json s1-receipts.json` with no meaning file: "CANNOT READ ... No such file", exit 2, no receipts file created. Scoring with `--receipts s1-receipts.json`: "CANNOT READ", exit 2. So set 1 ends in exit 2 as written.
- Running meaning.js with zero pairs does not work either: "maxAgents = 2 x the pair count" is 0, and meaning.js `requireCap` throws on anything under 1. Piece 1b's text ("even when meaning.js had zero pairs") also reads as if meaning.js runs; the two plan sections disagree.
- Fix: in step 4 say that for a set with no pairs the caller writes W3/<set>-meaning.json with exactly {"verdicts":[],"notRun":[],"failed":[],"complete":true} (no helper call), then step 5 runs unchanged. I ran that: receipts.py "0 added, 0 already present", exit 0, file holds {}; scoring set 1 gave PASS, exit 0. Alternatively run meaning.js with maxAgents 1 and zero pairs (zero calls); not tested (no Workflow run allowed), so prefer the written file.

B2. The cost section's total does not follow from its own numbers, and it has no ceiling.
- Stated: "about 1,500,000 to 2,000,000 tokens (inf: arithmetic from set 3 only)". Set 3 measured: loop 304,130 (smoke-set3-result.json usage) + meaning about 300,336 (600,672 over two runs, 1b section) = about 604,466. If sets 1 and 2 behave like set 3: 3 x 604,466 + about 300,000 checkers = about 2,113,000, above the stated top. If set 1 needs only its two finders (2 x 76,000 = 152,000): about 1,661,000. So the honest range from those numbers is about 1,660,000 to 2,113,000, not 1,500,000 to 2,000,000 (my arithmetic).
- The only ceiling given is the loop's (30 calls, 2,280,000; 30 x 76,000 checks out). It leaves out the meaning calls (at most 2 x pairs, pairs unknown for sets 1 and 2) and the 3 checkers, so no whole-run ceiling is stated "before anything runs" (checklist item 6).
- "Checker receipts this session used about 85,000 to 110,000 each, from their usage lines": I found no usage line in any checks/ receipt (grepped; the 1b-5 receipt says "Not checked: token cost ... was not re-added from the run journals") nor in the session notes. The source is unreachable, so it needs a source or an inf mark with its reason.
- Fix: replace the total with the formula and recomputed range above; add a ceiling line (loop 30 calls + meaning at most 2 x pairs per set + 3 checkers, each at 76,000 or the checker figure); cite or inf-mark the checker figure and the 600,672 figure (its source is the Workflow usage reports, which are not saved: run1-meaning.json holds no usage, see N3).

B3. Step 1 depends on a script that does not exist, and one input path is wrong.
- "Build args by script from the real files (as for the smoke run)": no builder is on disk. 12-proof-run holds only smoke-set3-args.json (output); a search of the session folder for any script that writes it found none. The caller would write it on the fly, deciding how lines are split (loop.js `quoteMatches` compares the real line after trimming only, and `numbered` counts from 1, so a trailing empty element or dropped line breaks every quote check).
- "context README.md, request.txt, criteria.txt from known-pass-contract": README.md is not in the contract folders. It lives in T/known-pass/ and T/known-fail/ (ls); the contract folders hold only request.txt and criteria.txt. Set 1's README differs from set 2's (known-pass/README.md is longer), so the wrong copy changes what the finders read. Piece 2's text says it right ("README.md and the set's request.txt and criteria.txt (in the sibling folders ...)"); draft 2 blurred it. Set 3's contract folder (known-fail-writing-contract) is not named in step 1 at all.
- Fix: name the builder (file name, where it lives, built and checked by a fresh reviewer before the run) with its rule: files = {name: text.split("\n") without a final empty element}, targets and context lists per set exactly as Piece 2 states, README.md from the target folder, request.txt and criteria.txt from the matching contract folder; and a check that each line count equals `wc -l` of its source.

B4. Step 8's "a script checks each REPEAT line from the score file appears in it" names no script, and its rule is open.
- No such script exists (searched the session folder; only prose mentions it). "Appears in it" is undefined: the whole REPEAT line (item, path:line, long problem text) or just the item id? A set with zero REPEAT lines must pass the check, not fail it.
- Fix: give the command in the plan, for example for each line of `grep '^REPEAT ' W3/<set>-score.txt` run `grep -qF -- "$line" <receipt>`, print MISSING and exit 1 on any miss, exit 0 when there are no REPEAT lines; test it with a planted missing line before the run.

## NON-BLOCKING

N1. Pass rule is read by hand, and the checker receipt is not part of it. Step 7 lists three conditions; score_review.py reads only `findings`, so a set whose finder failed (no findings, `complete` false) scores PASS exit 0 unless the caller reads `complete`. Fix: put one command in step 7: `python3 -I -c` that exits nonzero unless the result's `complete` is true and (if the meaning file exists) its `complete` is true, run before the score counts. Also say a set's pass stands only after its checker receipt exists and agrees with the score output, and what happens if the checker disagrees (stop and tell Jackson). Criterion 1 says "each run gets a checker receipt".

N2. Redirect commands lose the exit code and error text. Steps 3 and 6 write `> file`; stderr ("CANNOT READ") is not captured (scratch: out.txt and pairs.json were 0 bytes with exit 2), and step 6 says "with its exit code" without showing how (the smoke score file used a trailing `exit=` line). A failed step 3 leaves an empty pairs file, which must not be read as "no pairs". Fix: write each command in full with `2>&1` and `; echo exit=$?`, and say the pairs file must parse as JSON with a "pairs" list before step 4 or the skip.

N3. Step 4 saves the meaning result without runId and usage (step 2 does keep them), yet step 9 reports tokens spent. The 1b-5 saved files (run1-meaning.json) have only verdicts, notRun, failed, complete. receipts.py accepts extra keys (scratch: exit 0 with runId and usage added). Fix: step 4 saves runId and usage as step 2 does.

N4. Missing risk: the cap. Loop maxAgents 10 covers finders plus one checker per file-and-line group; if Haiku reports findings on many distinct lines of a set (sets 1 and 2 are 10 to 14 lines each, two files), the stopped calls go to `notRun`, `complete` is false and the set fails for cost, not review quality. Fix: add the risk with its guard (the report names notRun separately from review misses; no rerun without his yes).

N5. Picks of the author not marked (mine), and a difference from Piece 1b not flagged. Unmarked: step 9 "No rerun without his yes" (draft 1 marked its version mine); the checker's model and "reruns step 6 itself"; saving results with run id and usage; the file names W3/<set>-*. Piece 1b's "Effect on Piece 3" says `--receipts W3/receipts.json` (one file); draft 2 uses one file per set (marked mine, reason given) but 1b's section is not updated, so the two sections still read differently (checklist item 9). Fix: add (mine) to those, and add a line to 1b's Effect section or to draft 2 saying it replaces that one name.

N6. Pointers and names. "shared slugify.js line 7" is a line-number pointer into a practice file that was already edited once (the 2% fix); say "the shared line in the key's M1 and N1 entries". Short names J and SF are used in draft 2 but defined nowhere in the plan's "Short names" line (only B, T, TP); T is defined in draft 2 and never used in its steps.

## Verified as correct (no finding)
- Both commands' argument order is accepted: `--candidates KEY SET RESULT` and `KEY SET RESULT --receipts RECEIPTS` (run in scratch).
- Set names match answer-key.json: known-pass (no items), known-fail (M1, N1), known-fail-writing (M2, M3, N2).
- Set 2 path in scratch: candidates listed M1 (slugify.js 7) and N1 (slugify.test.js 10); scoring with no matching receipt gave NOT CHECKED, MISSED, FAIL, exit 1, so no words-only credit.
- Smoke measurements cited: 4 calls, 304,130 tokens, run wf_0770fcc2-bbd (smoke-set3-result.json usage). 30 x 76,000 = 2,280,000.
- Meaning cap 2 x pairs always covers a first call plus one second check per pair (meaning.js: second call only after not_sure).
