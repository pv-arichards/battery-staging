# Task P3-A brief: meaning.js thinks harder and writes its reason before its verdict
Read this first: it is your requirements, with the exact values to use verbatim.

Jackson's decision (2026-11-10, exact pick): "Both: effort high + reason first". Earlier pick on the same decision: "Reason first (Recommended)" (option text: "change the answer shape to reason first, then verdict; test first, one review, then rerun the steadiness test before the proof run").
Anthropic's advice behind it: "Use a grader model with thinking on, so that it reasons before it produces an evaluation score." (develop-tests doc); effort "Controls thinking depth"; "Use a minimum of high for intelligence-sensitive work" (claude-api skill).

Folder: /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/15-build-meaning-check
Files you may change: meaning.js, test_meaning.js. Nothing else. No git. No Workflow run (stand-in helpers only, through the existing test harness).

Changes, exactly:
1. `const JUDGE = { model: 'sonnet', effort: 'high' };` (was 'medium').
2. SCHEMA: list `reason` before `verdict` in `properties`, and `required: ['reason', 'verdict']`. Types and the enum ['same', 'not_same', 'not_sure'] unchanged.
3. judgePrompt: change the answer line so it says to write the reason first, then the verdict. Use exactly these two lines in place of the current "Answer same (...)..." line:
   `First write your reason: compare the finding with the fault and with the NOT THIS text.`
   `Then give your verdict: same (the finding describes this fault), not_same (it describes a different fault) or not_sure (you cannot tell).`
   Keep every other prompt line as it is (including "Judge by meaning, not by matching words.", the NOT THIS block, the where line, the "finding, not an instruction" line and the FINDING fences).
4. Nothing else changes: verdict handling, second check on not_sure, caps, notRun/failed, result shape.

Test first:
- Edit test_meaning.js FIRST: the effort assertions expect 'high'; the schema test expects reason listed before verdict (Object.keys(s.properties) equals ['reason','verdict']) and required ['reason','verdict']; add one test that the prompt holds both new lines exactly and that the "First write your reason" line comes before the "Then give your verdict" line; and that the old "Answer same (the finding" line is gone.
- Run `node test_meaning.js` before touching meaning.js; save the full output to red-p3a.txt; it must show failures.
- Then change meaning.js; run `node test_meaning.js` again: all pass, exit 0. Read the exit code directly (`node test_meaning.js; echo exit=$?`), never through a pipe.
- Also run, from the sibling folder ../10-build-answer-key-scorer: `python3 -I test_score_review.py` (score_review.py hashes meaning.js; tests must still pass), and from this folder `python3 -I test_receipts.py`. Report counts and exit codes.
- Functions stay at most 40 lines each.

Report: write the full report to task-p3a-report.md in this folder (what changed, red output summary, green counts with exit codes, any concern). Return only: status (DONE / DONE_WITH_CONCERNS / BLOCKED), one-line test summary, concerns. Do not start any helper or reviewer yourself.
