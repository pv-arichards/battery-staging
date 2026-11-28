# Review: test_score_review.py, task 1b-2b (receipts gate)
Reviewer: fresh Sonnet. Changed no real file. Mutations ran on copies in the scratchpad folder mut/ (script mut/run.py).
Verdicts: spec PASS. quality APPROVED (two Minor, one Important gap below, none blocking). Mutations caught 13 of 15.

## Evidence
- Real run this session: `python3 -I test_score_review.py` gives 66 tests, OK.
- Diff against backups/test_score_review.py.before-2026-11-10-1b-2b: old tests changed only by swapping s.score(key(), ...) for scored(...), and three CommandLine tests by using run_same; each assertion is untouched. The report's list matches the diff. CandidatesMode untouched.
- Each brief rule has a test: rule 1 (same FOUND; not_same and not_sure no credit; deciding verdict beats first), rule 2 (vetoed pair cannot fill N2), rule 3/7 (NOT CHECKED text, order, no EXTRA), rule 4 (no --receipts exit 1; known-pass empty exit 0), rule 5 (11 bad receipt shapes exit 2, no Traceback), rule 6 (6 bad line_text shapes exit 2), set3 mixed-verdict case with the exact lines the brief names.

## Mutations (each applied to a scratch copy of score_review.py, whole test file run against it)
Caught: credit when no receipt; gate applied after best_pairing; not_sure as credit; not_same as credit; exit 1 for a bad receipts file; exit 1 for a bad verdict word; crash on malformed line_text (check removed); NOT CHECKED also printed as EXTRA; words-only credit when no receipts; first-verdict used instead of deciding verdict; NOT CHECKED printed before MISSED; first/second verdicts not validated; exit 0 always.
Survived: (a) NOT CHECKED does not fail the set; (b) empty-findings shortcut in judge_pairs removed.

## Findings
### Critical
None.
### Important
- Rule 3 ("the set cannot pass") is not pinned alone. Mutation "passed ignores not_checked" survives, because in every test a NOT CHECKED pair also leaves its item MISSED or leaves an EXTRA. Case that would catch it: two findings both word-match item M1 on line 7, one with a "same" receipt, one with no receipt. Item is found, nothing missed, nothing extra, so only the NOT CHECKED rule fails the set (expect exit 1, a NOT CHECKED line, FAIL). Fix: add that test.
### Minor
- test_2_gate_restricts_choices_so_a_free_finding_takes_the_item has a name and comment that talk of a veto, but it passes an all-"same" receipts set (`{}` means every pair is "same"), so it checks no gate. It adds nothing beyond a no-gate score. Fix: pass a veto such as {("N2", 16): "not_same"} on finding a, or rename or delete it.
- Removing the "no word pairs, skip reading the checker file" shortcut survives. Behaviour differs only when meaning.js is missing. The brief's rule 4 wording (scores as today) does not require a test, but the report mentions it. Fix: optional test that sets MEANING_PATH to a missing file, scores known-pass with [] and expects exit 0.
