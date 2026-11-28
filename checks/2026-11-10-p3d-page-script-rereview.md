PASS

# P3-D re-review: calibration_page.py fix round 1
Folder: /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/17-proof-run
Reviewer: fresh scoped re-reviewer. Changed no file except this receipt. Attacks ran on scratchpad copies of a page built from ../16-steadiness-test/candidates.json + run1-meaning.json.

Run `python3 -I test_calibration_page.py; echo exit=$?`: 25 tests OK, exit=0 (src, this turn). Fresh build exit 0, check exit 0.

## Findings
- Important 1 ADDRESSED: annotated verdict, appended reason word, extra fault text, duplicated verdict line each give check exit 1 (src).
- Important 2 ADDRESSED: verdict with no `first` gives "CANNOT USE ... first answer: missing or non-text verdict", exit 2 from check and build, no traceback (src).
- Important 3 ADDRESSED: duplicate verdict key gives "key ... appears more than once", exit 2 from check and build (src).
- Minor 1 ADDRESSED: heading renamed to "## 5. extra" gives exit 1; duplicated Record id line gives exit 1 (src).
- Minor 2 ADDRESSED / Minor 3 ADDRESSED: per report; appended-word tests exist and the same attacks fail check (src). (Not opened line by line: the `with open` change; tests pass.)
- Readability: key moved to last "Record id" line, headings now carry file line and "finding 2 of 2 for this item", intro defines same / not_same / not_sure, label "Known wrong match to watch for" added (src, page read).

## Mine-text accuracy
- Intro: accurate to the data (pair = a finding vs a known fault; three verdict words). not_sure appears in review-checklist.md.
- Label: accurate. Note: entry 4's text still carries "(the smoke run's false credit, run wf_0770fcc2-bbd)", harness wording, still jargon for a non-technical reader. Fix: put that run id in the data text or drop it from the page.

## New breakage: none found.
Notes: the "Jackson marks" line is not checked, so a marked page still passes check (by design, ok: 4 entries).
