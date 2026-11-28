# Task P3-D brief: build the calibration page and the script that checks it
Read this first: it is your requirements.

Jackson's decision (2026-11-10, exact option text he picked, "Reference verdicts only (Recommended)"): "after the steadiness rerun and the reference run, you get one short page of about 9 to 10 verdicts, each with the finding, the fault text and the checker's reason; you mark each right or wrong before the proof run starts ... any verdict you mark wrong stops the run."
Plan text (minimal-loop-plan.md, "Proof run, draft 4", stage D): the page lists stage B's 4 verdicts (run 1) and stage C's 5 verdicts (plus any second answers), each with finding, fault, not-this text, verdict and reason; a script compares the page with the meaning files (every verdict present, words copied exactly); built test first, tested with a planted missing verdict, which must exit nonzero.

Folder W3 = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/17-proof-run
Files you create (only these): W3/calibration_page.py, W3/test_calibration_page.py. No git. No Workflow run. No helpers.

Inputs (real files do not exist yet; tests use fixtures you write in a temporary folder):
- A pairs file (the output of `score_review.py --candidates`): {"pairs": [{key, set, item, fault, not_this, path, line, problem}, ...]} (read ../10-build-answer-key-scorer/score_review.py, function that prints candidates, for the exact field names; also see ../16-steadiness-test/candidates.json for a real example).
- A meaning result: {"verdicts": [{key, verdict, first: {verdict, reason}, second: null or {verdict, reason}}], "notRun": [], "failed": [], "complete": true} (example: ../16-steadiness-test/run1-meaning.json).

Two commands:
1. `python3 -I calibration_page.py build OUT.md PAIRS1 MEANING1 [PAIRS2 MEANING2 ...]`: writes a plain Markdown page; one numbered entry per verdict, joining pair and verdict by key. Each entry shows: set, item id, file and line, the finding text, the fault text, the not-this text (or "(none)"), the deciding verdict, the first answer's reason, and the second answer (verdict and reason) when there is one. Text copied exactly, no shortening. Exit 2 (with a message) if a verdict's key has no pair, a pair has no verdict, a meaning result has complete not true, or any file cannot be read.
2. `python3 -I calibration_page.py check OUT.md PAIRS1 MEANING1 [...]`: exit 0 only if every verdict appears in the page with every field text present exactly (substring match of each exact text) and the entry count equals the verdict count; otherwise print each missing item and exit 1; exit 2 on unreadable input.

Test first: write test_calibration_page.py first, run `python3 -I test_calibration_page.py; echo exit=$?` before calibration_page.py exists, save the output to W3/red-p3d.txt (must fail). Tests cover: a page built from 2 fixture sets passes check (exit 0); a page with one entry deleted (planted missing verdict) fails check (exit 1) and names it; a page with one reason changed by one word fails (exit 1); a second answer is shown; a key with no pair gives exit 2; complete false gives exit 2; the real ../16-steadiness-test/candidates.json with run1-meaning.json builds and checks (exit 0, 4 entries) if candidates.json has the pairs shape (if not, say so in the report). Functions at most 40 lines. Read exit codes directly, never through a pipe.

Report: write W3/task-p3d-report.md (what you built, red summary, green counts and exit codes, concerns). Return only status (DONE / DONE_WITH_CONCERNS / BLOCKED), one test-summary line, concerns.
