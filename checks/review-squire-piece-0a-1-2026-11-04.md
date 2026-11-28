# Receipt: Squire piece 0a-1 (check_private.py "all" mode), 2026-11-04
Reviewer: fresh Sonnet helpers (medium effort), read-only, two rounds.
Round 1 found: git failure passed clean; unreadable file counted as zero; odd file names skipped; brittle real-tree test; short terms dropped silently. All fixed test-first.
Round 2 found: short words outside company_terms unflagged (fixed); odd-name and non-repo listing untested (tests added); KITT/Glean filter differed between modes (fixed, one filter in sensitive_words).
Not fixed (listed as follow-ups): UTF-16 files skipped; file names not scanned; git-missing traceback in staged/range; staged/range still pass when settings file is missing; whole-word match misses glued text.
Tests after fixes: tools 43 OK. Round 2 reviewed the code before its last three fixes; those fixes were not re-read by a third reviewer: STATUS partial.

Update after Jackson's drift check: also fixed test-first: commit and push modes fail closed without words; UTF-16 text scanned; file names with a work name withheld in output; git-missing returns a failed result, not a traceback. Tools: all tests OK.
Third review of the final code was started and stopped by Jackson (a command prompt he could not read). STATUS: UNCHECKED for these last fixes.

Round 3 and 4 (after Jackson's drift check): three parallel Sonnet reviewers per round, each one slice of workspace/scratch/0a-1-review-checklist.md, Read-only. Round 3 found the same faults sitting in the old staged/range copies; fixed by one shared scan. Round 4 found 14 more (type-changed files, wide text, symlinks, deletion-only commits, new-branch false block, wrong-shape settings, accent forms, labels); all fixed test-first.
Evidence: tools 74 tests OK; tools/mutation_check_private.py 32 of 32 guards CAUGHT; backend 84 OK.
STATUS: round 5 NOT run. The round-4 fixes are covered by tests and the mutation check but no fresh reviewer has read them.
Known open (decided out of this piece): range checks the net diff only; binary files other than known images/fonts are decoded as wide text; names glued to other letters or split by odd spaces are not matched; commit messages are not scanned.
Mine, to confirm: an empty staged or range list passes (a deletion-only commit must be possible); "all" still fails on an empty list.

Round 5, independent reviewer = Glean chat (Jackson's instruction), sent the code only (no names, no settings). 8 findings; I traced each against the code: 1 real (any non-OSError while reading gave a traceback and exit 1, not 2) fixed test-first and under the mutation check; 7 not faults (paths from git ls-files cannot hold "..", symlinks are scanned as git stores them, KITT/Glean exemption is the documented rule, Unicode case folding only adds matches, git argument cases fail by blocking and the arguments come from git).
Evidence now: tools 75 tests OK; mutation check 33 of 33 CAUGHT; backend 84 OK.
The Sonnet round 5 was declined by Jackson before it started and was replaced by the Glean review.
STATUS: reviewed by an independent reviewer; the single fix from it is covered by a test and a mutation, not re-read by a second reviewer.
