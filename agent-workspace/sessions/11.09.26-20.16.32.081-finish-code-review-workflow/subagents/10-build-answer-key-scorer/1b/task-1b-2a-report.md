# Task 1b-2a report
Status: done. score_review.py has `--candidates KEY SET RESULT [--receipts RECEIPTS]`; the old `KEY SET RESULT` form is unchanged.
Tests: 47 run (37 old + 10 new), all OK, exit 0. Red run (5 failures, 4 errors before the change) is in red-1b-2a.txt.
Added functions: checker_version(path=None), pair_key(key, set, item, finding, version), candidate_pairs, load_receipts, check_fault_texts, split_candidates_args, run_candidates. Longest function 17 lines. MEANING_PATH is a module constant (tests point it elsewhere).
New tests cover brief a to f (g reused: test_line_text_covers_every_allowed_line), plus checker_version = sha256 of the real file, unreadable meaning.js exits 2, bad KEY/SET/RESULT exits 2.
Concerns: (1) not_this is "" on M2 in the real key (output shows it); it is a string so accepted. (2) A key item lacking fault/not_this text exits 2 in --candidates mode only (my addition). (3) pair_key stores the finding's path basename; a finding with no where/path makes no pair (matches() is already false). meaning.js not edited; no git run.

## Fix round 1
Added 6 tests to CandidatesMode in test_score_review.py: key changes with the file base name; a full path and its base name give the same key; key changes with the problem text; with the set name; with the line excerpt (edited and removed); with the line number. score_review.py unchanged.
Command: python3 -I test_score_review.py; echo "exit=$?"  Output: Ran 53 tests ... OK, exit=0.
I also checked by hand: dropping set, problem, excerpt, or using the full path (instead of base name) in the key formula each made the suite fail (restored afterwards).
Correction: the set-name test first survived dropping set from the formula (the excerpt changed too); it now copies line_text under a second set name so only the set differs. After that, dropping set fails the suite. Final: 53 tests OK, exit=0.
