# Review receipt: 1b-2a tests (test_score_review.py, CandidatesMode)
Reviewer: one fresh helper. Changed no file except this receipt. Scratch copies in
/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/686910ba-7219-4132-ab7f-c0a939d66fde/scratchpad/mut/
(mutation runner: .../mut/run.py).

## Verdicts
- Spec compliance: PASS. Tests a-g all exist (diff against the backup shows only the new CandidatesMode class and two constants).
- Quality: NOT approved. 17 of 21 mutations caught; 4 survived (Important).

## Spec check, per brief item (source: task-1b-2a-brief.md, diff vs backup)
- a: test_a_set3_gives_exactly_the_four_pairs_in_order checks the four pairs and order (M2 line 16, M3 line 17, M3 line 15, N2 line 16) on a scratch copy of the set-3 result; plus a fields test.
- b: test_b_key_changes_with_fault_not_this_and_checker edits fault, not_this, and a temporary meaning.js copy via checker_version(path). Extra test: checker_version equals sha256 of the real file.
- c: test_c_key_is_the_same_on_two_runs (also checks 4 distinct keys).
- d: test_d_pair_in_receipts_is_left_out_whatever_the_verdict (verdicts "yes" and "no", leaves keys 2 and 4).
- e: test_e_bad_receipts_file_exits_2 (missing, not JSON, JSON list; also checks "CANNOT READ"); plus unreadable meaning.js exits 2.
- f: test_f_set_with_no_items_gives_empty_pairs (known-pass gives {"pairs": []}, exit 0).
- g: reused. test_line_text_covers_every_allowed_line exists once, unchanged; not duplicated.
- Real meaning.js never edited: tests open it only with mode "rb"; md5 before and after my runs both 3ce76c7092c177107d2b2cca66b29d4a. Real suite run this session: 47 tests, OK.

## Mutations (scratch copy of score_review.py, copied test pointed at it by directory copy)
Caught (17): drop checker_version from key; drop fault from key; drop not_this from key; skip receipts filter entirely;
receipts filter that skips only the first key; bad receipts file exits 0; non-object receipts accepted; missing receipts
file accepted; pairs reversed; pairs sorted by line; checker_version returns a constant; checker_version ignores its path
argument; unreadable meaning.js not exit 2; --candidates returns exit 1; key includes a timestamp (not repeatable);
pairs built for every finding ignoring matches().
Survived (4):
- drop basename from the key (name becomes the full path): all 47 tests still OK.
- drop line_excerpt from the key (replaced with ""): all 47 OK.
- drop the finding's problem text from the key: all 47 OK.
- drop the set name from the key: all 47 OK.

## Findings
### Critical
None.
### Important
1. The key's basename, line_excerpt, problem and set parts are untested. The brief's item 3 puts all of them in the key, and the key exists so an old verdict stops applying when any input changes. If excerpt or problem dropped out, a changed line or finding would reuse a stale verdict, with no test failing. Test b covers only fault, not_this and meaning.js (that is all the brief's test b asks for, so this is a gap in the brief too). Fix: in test_b (or a new test) edit each of these in turn on a copied key or finding and assert the key changes: line_text excerpt, finding problem, set name, and a finding whose path differs only by folder keeps the same key (basename).
### Minor
1. test_e_bad_receipts_file_exits_2 loops three bad files in one test; a failure names the loop, not the file. Fix: use subTest.
2. test_e_unreadable_meaning_exits_2 calls s.main in process and patches a module constant; it works (mutation caught) but does not cover the command line path. Fix: optional, add one subprocess case if a way to point the CLI at another meaning.js is added.
3. Key order of items-then-findings is checked only on one set (set 3). Acceptable for brief test a.
