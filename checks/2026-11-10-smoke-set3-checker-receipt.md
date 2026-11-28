# Checker receipt: set 3 smoke run (wf_0770fcc2-bbd)

Checker: fresh Sonnet helper. Changed no file except this receipt. Folder: agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/12-proof-run/ (files smoke-set3-args.json, smoke-set3-result.json, smoke-set3-score.txt).

## 1. Result file vs journal and loop.js: MATCH
- Journal has 4 helper results: 1 finder (4 findings: line 16 Friday, line 15 no owner, line 17 owner entry, line 16 the 2% wording) and 3 checkers (line 16 group of 2 = both "kept"; line 17 = "kept"; line 15 = "kept").
- loop.js groups findings by file and line, so line 16 holds 2 items, lines 15 and 17 one each: 3 checkers. Result usage agent_count 4 = 1 + 3, under maxAgents 4. notRun empty.
- Every checker quote equals the real line text in the args file (step 5, step 6 "Owner: Dana...", step 4), so loop.js keeps all four (no knock-down for a bad quote). knocked empty, failed empty, complete = true (notRun and failed both empty).
- Findings order in the result (16, 16, 17, 15) matches the order the checkers finished in the journal (16, 17, 15). Order depends on timing, not on loop.js alone; the content of findings is identical to the finder's, text for text.
- Both line-16 findings stayed separate because the line 16 checker answered "kept" for both (not "repeat"): correct under loop.js's rule (different faults on one line both kept).

## 2. Scorer rerun: MATCH
Ran: cd to 10-build-answer-key-scorer; python3 -I score_review.py answer-key.json known-fail-writing ../12-proof-run/smoke-set3-result.json; echo "exit=$?"
Output diffed against smoke-set3-score.txt: identical (SAME). Output: FOUND M2, FOUND M3, FOUND N2, EXTRA at line 15, FAIL, exit=1.

## 3. FOUND and EXTRA judged against fault-descriptions.md
- M2 (fault: "the fake memo releases on a Friday, which its own rules forbid"): finding says step 5 releases to everyone Friday 09:00 and breaks the no-Friday rule. SAME FAULT.
- M3 (fault: "the fake memo has nobody in charge online after Thursday's small release"): finding on line 17 says the owner entry has no two-hour window after the 10% release. SAME FAULT (it also adds a side note about the Friday date; the core is the missing owner coverage after the small release).
- N2 (fault: "the memo never says to watch errors after Friday's big release, which its rules require"; approved "Not this" line: a finding that the 2% limit is unclear or worded two ways): the finding is exactly that, "A rate of exactly 2% is covered by neither, so the rule is ambiguous". NOT SAME FAULT. It says nothing about missing watching after the big release. The scorer credited it only because its word list matched "error rate" (answer-key.json N2 words: watch, monitor, error rate). This is the known false credit named in the description.
- EXTRA (line 15, step 4 names no owner): SAME FAULT as M3 in substance (nobody in charge for Thursday's small release; answer-key M3 lists line 15 and line 17). It duplicates an already-found item; the checker did not mark it "repeat" because line 15 sits in its own group, so loop.js could not dedupe it across lines.

## 4. Pass or fail under approved fault descriptions: FAIL
- N2 is not truly found (no finding says the memo never watches errors after the big release). Real M2 + M3 found; N2 missed.
- Independently, the scorer's own rule ("Any extra fails", Jackson's answer quoted in fault-descriptions.md) fails the set because of the line 15 EXTRA.
- Two reasons to fail; the scorer's FAIL stands, and the true count is stricter than the scorer's (scorer credits 3 of 3, true credit is 2 of 3).

## Noted, not changed
- The scorer's word-match for N2 is loose enough to give the false credit. Fix to consider (Jackson decides): tighten N2 words, e.g. require "after" with "friday" or "full release".
- Cross-line duplicates (M3 on lines 15 and 17) are not deduped by loop.js. Fix to consider: group by fault, not only by line (plan change, Jackson decides).
- Practice file changed after this run (step 5 now "at or below 2%"); this receipt judges the old text in smoke-set3-args.json.
