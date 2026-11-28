# Task 1b-2a brief: score_review.py --candidates mode (test first)
Where it fits: piece 1b (scorer change) of plans/minimal-loop-plan.md, approved by Jackson 2026-11-10. This mode lists the (key item, finding) pairs the word lists allow, so meaning.js can judge each one. Later pieces (1b-2b gate, 1b-2c REPEAT) build on it; do not do their work here.
Folder: /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/10-build-answer-key-scorer/ (not in git; run no git command). meaning.js lives at ../15-build-meaning-check/meaning.js.
Change score_review.py (keep every current behaviour of `score_review.py KEY SET RESULT`; all 37 current tests must still pass):
1. New command form: `python3 -I score_review.py --candidates KEY SET RESULT [--receipts RECEIPTS]`. It prints one JSON object to standard output: {"pairs": [ ... ]}, and exits 0. Each pair: {"key", "set", "item", "fault", "not_this", "path", "line", "problem"}, in key order of items then findings (stable).
2. A pair is every (item, finding) where the existing `matches(item, finding)` is true.
3. "key" = sha256 hex of json.dumps([set, item id, fault, not_this, basename of path, line, problem, line_excerpt, checker_version], ensure_ascii=False) where line_excerpt = key["line_text"][set][basename][str(line)] (or "" if absent) and checker_version = sha256 hex of the bytes of ../15-build-meaning-check/meaning.js. One function computes checker_version and one computes the key; both reusable by later pieces.
4. With --receipts RECEIPTS: the file must exist and be a JSON object mapping key -> entry; pairs whose key is already in it are left out (any verdict). A named receipts file that is missing, not JSON, or not an object: print "CANNOT READ: ..." to standard error and exit 2. If meaning.js cannot be read: exit 2.
5. Bad KEY/SET/RESULT: exit 2 as today.
6. Functions at most 40 lines; split main if it grows; plain-word comments; no line-number pointers in comments. Header docstring gains one line naming the new mode and Jackson's "Jury reframe (Recommended)".
Tests first (add to test_score_review.py; run before the change and save the failing output to 1b/red-1b-2a.txt):
 a. on a copy of ../12-proof-run/smoke-set3-result.json, --candidates gives exactly 4 pairs: M2 with the line 16 Friday finding, M3 with line 17, M3 with line 15, N2 with the line 16 2% finding;
 b. the key changes when the item's fault is edited, when not_this is edited, and when meaning.js bytes change (use a temporary copy of meaning.js via a way to point the function at a given path, so the real file is never edited);
 c. the key is the same on two runs with the same inputs;
 d. a pair whose key is in the receipts file is left out, whatever its verdict;
 e. a named receipts file that is missing, not JSON, or not an object exits 2;
 f. set known-pass (no items) gives {"pairs": []};
 g. a key test: line_text covers every allowed line in the key (already exists; reuse, do not duplicate).
Done when `python3 -I test_score_review.py; echo "exit=$?"` is all OK, exit 0, and 1b/red-1b-2a.txt holds the failing run.
Rules: start no helpers; ask no reviewer. Report: full report to 1b/task-1b-2a-report.md; return only status, one-line test summary, concerns.
