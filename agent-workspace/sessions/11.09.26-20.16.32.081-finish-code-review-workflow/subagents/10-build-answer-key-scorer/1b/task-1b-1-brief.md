# Task 1b-1 brief: add fault texts to the answer key (test first)
Where it fits: piece 1b (scorer change) of plans/minimal-loop-plan.md, approved by Jackson 2026-11-10 ("Approve, build it (Recommended)"). This is the first piece; later pieces read these fields.
Folder: /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/10-build-answer-key-scorer/ (not in git; do not run any git command).
Change:
1. answer-key.json: add to every item in every set two text fields: "fault" and "not_this", copied exactly from fault-descriptions.md in the same folder (the text inside the double quotes after "Fault:" and the text after "Not this (mine):"). "not_this" is "" for M2 and M3 (they have none). Keep every other field exactly as it is.
2. test_score_review.py: add tests (write them first, run them, save the failing output to 1b/red-1b-1.txt, then change the key):
   a. every item has "fault" and "not_this", both text;
   b. each item's "fault" equals, character for character, the quoted Fault text for that id in fault-descriptions.md, read by the test from that file (so the copy cannot drift);
   c. each item's "not_this" equals its "Not this (mine):" text from fault-descriptions.md, or "" when the id has none;
   d. line_text covers every allowed line of every item (each [file, line] in "lines" has an entry in line_text for that set).
3. Do not change score_review.py. check_item must still accept the key (it requires id, kind, lines, words; extra keys are allowed today; confirm by running the tests).
Done when: `python3 -I test_score_review.py; echo "exit=$?"` shows all tests OK and exit 0, and 1b/red-1b-1.txt holds the failing run from before the key change.
Rules: no helpers of your own; no file outside this folder; functions at most 40 lines; plain words in comments; no line-number pointers in comments.
Report: write the full report to 1b/task-1b-1-report.md (what changed, the red and green test output, any concern); return only status (DONE, DONE_WITH_CONCERNS, NEEDS_CONTEXT or BLOCKED), a one-line test summary and concerns.
