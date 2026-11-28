# Task 1b-3 report: receipts.py
Status: done. Files in this folder: receipts.py, test_receipts.py, red-1b-3.txt (failing run: 17 failures, 3 errors, exit=1).
Tests: `python3 -I test_receipts.py` gives Ran 21 tests, OK, exit 0 (this session).
Longest function: merge, 15 lines (checked with ast).
Rules covered by tests: 1 create and merge; 2 identical re-add byte-identical, different entry gives CONFLICT, exit 1, nothing written; 3 bad JSON, wrong shapes, bad verdict words, missing key or first, deciding verdict disagreeing with first or second, second missing after not_sure, second present otherwise, one bad entry writes nothing; 4 complete false saves, prints notRun and failed to stderr, exit 1; 5 sorted keys, indent, same bytes on rerun, no temp files left; 6 counts line ("N added, M already present"); end to end: keys from score_review.py --candidates, then --receipts scoring gives FOUND M2, FOUND M3, REPEAT M3, MISSED N2, one EXTRA, FAIL, exit 1.
Choices of mine (not in the brief): result must have a true/false complete and notRun/failed as lists of text; a receipts file whose values are not objects is CANNOT READ; a conflict with complete false still prints the notRun/failed lines; an empty file is created even when no verdicts (so the receipts file always exists after exit 0).
No edits outside this folder; no git; no helpers.

## Fix round 1
Tests added (class TestSafeWriting in test_receipts.py): failed rename leaves old file byte-identical and no .tmp left (calls write_atomic with os.replace patched to raise); write failure through main gives "CANNOT WRITE:", exit 2, old file unchanged, no temp; unwritable folder gives CANNOT WRITE, exit 2, no traceback; a run waits while another process holds the lock (fails without the lock); two simultaneous runs with 40 entries each, 8 rounds, all 80 land.
Failing run before the change: red-1b-3-fix1.txt (3 failures, 1 error, exit=1). The failed-rename test passed before the change too (write_atomic already cleaned up); it is kept as the guard that rule 5 asked for.
Change: receipts.py save() holds fcntl.flock on RECEIPTS + ".lock" from before the read until after the rename; main() catches OSError around the work and prints CANNOT WRITE, exit 2. The .lock file is left in place on purpose (deleting it would open a race); one older test now ignores *.lock files.
Command: python3 -I test_receipts.py; echo "exit=$?"
Output: Ran 26 tests ... OK, exit=0. Longest function: main, 17 lines.
