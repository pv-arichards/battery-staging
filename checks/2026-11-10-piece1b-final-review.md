# Piece 1b final review (whole flow, end to end)

Reviewer: fresh Sonnet. Changed no file except this receipt. Scratch copies in
/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/686910ba-7219-4132-ab7f-c0a939d66fde/scratchpad/f/
(same folder layout: subagents/10-build-answer-key-scorer, 15-build-meaning-check, 12-proof-run; the stand-in runner is
.../scratchpad/run_meaning.js).

Result: READY for the steadiness test (1b-5). Critical 0, Important 1 (fix before the proof run, not before 1b-5), Minor 6 new + the ledger's deferred minors triaged below.

## Whole flow, as the plan's "Flow" section describes (run this session)
1. `score_review.py --candidates answer-key.json known-fail-writing ../12-proof-run/smoke-set3-result.json`: exit 0, 4 pairs: M2/line 16 (Friday), M3/line 17, M3/line 15, N2/line 16 (the 2% finding). ˢʳᶜ
2. meaning.js through the harness with a stand-in responder (M2 same; M3 line 17 same; M3 line 15 same; N2 first not_sure, second not_same): 5 calls (4 first, 1 second labelled judge2:), complete true, N2 verdict not_same with both answers kept. ˢʳᶜ
3. `receipts.py meaning-result.json receipts.json`: "4 added, 0 already present", exit 0. ˢʳᶜ
4. `score_review.py ... --receipts receipts.json`: FOUND M2, FOUND M3 (line 17), REPEAT M3 (line 15), MISSED N2, EXTRA (the 2% finding, line 16), FAIL, exit 1. Exactly the expected output. ˢʳᶜ
5. No `--receipts`: MISSED M2, M3, N2 plus NOT CHECKED for all 4 pairs, FAIL, exit 1. ˢʳᶜ
6. Key equality: the set of keys `--candidates` printed equals the set of keys in the receipts file and equals the keys `score` looked up (both call the same `pair_key` with the same `checker_version`; checked by importing score_review and comparing: True, 4). A second `--candidates` run with the receipts file gives `{"pairs": []}`. ˢʳᶜ
7. Fresh suites: scorer 79 tests OK, meaning 23/23, receipts 26 OK (matches the ledger's closing line). ˢʳᶜ
8. Other plan bullets probed: known-pass with empty findings and no receipts file exits 0; known-pass with any finding gives EXTRA, exit 1; a receipts file with verdict "maybe" exits 2 in scoring; an empty meaning result creates the receipts file ({}), exit 0; set 2 `--candidates` on slugify.js:7 and slugify.test.js:10 gives M1 and N1 pairs. ˢʳᶜ

## Findings

### Critical
None.

### Important
I1. A hand-edited receipt can reach PASS (exit 0) without a "same" deciding verdict. `check_receipt_entry` in score_review.py checks that verdict, first and second are each one of the three words, but never that verdict equals the deciding answer (second if first was not_sure, else first). Evidence: I edited the N2 entry (first not_sure, second not_same) to verdict "same" in receipts-tamper.json; scoring printed FOUND M2, FOUND M3, FOUND N2, REPEAT M3, PASS, exit 0. The plan says "credit only when ... the deciding verdict ... is exactly 'same' (the second checker's verdict when the first said not_sure)" and the review asked for no path to exit 0 without it. receipts.py guarantees consistency when it writes (`check_verdict`), but Jackson's plan has him edit receipts by hand, and scoring trusts the file. The ledger carried this as a deferred minor ("receipts.py must guarantee consistency"); it is not covered by receipts.py alone. Fix: in `check_receipt_entry`, compute the deciding verdict from first/second (second present exactly when first is not_sure) and exit 2 when it differs from verdict; add one test. Does not touch meaning.js, so it does not disturb the steadiness test. Fix before the proof run.

### Minor (new)
M-a. Duplicate identical findings make a set unpassable: `candidate_pairs` lists two pairs with the same key; meaning.js sends both copies to `failed` (no call); the other pairs still save; scoring prints NOT CHECKED twice, FAIL. Fails closed, but with no way out. Reachable only from a hand-fed result: loop.js drops exact repeats in code before it writes findings (loop.js, `dedupeAndGroup`, description line "drops repeats in code"). Fix: none needed now; if a result file is ever hand-built, dedupe it first. Wait.
M-b. receipts.py reports CONFLICT when the same key arrives with the same verdict but different reason text (compares the whole entry; the plan says "a different verdict"). Evidence: changed one first.reason, receipts.py printed CONFLICT, exit 1. Stricter than the plan, still fail closed. Cannot happen in the normal flow because `--candidates` leaves out keys already in the file. Fix: leave it, or compare `verdict` only. Wait; note it in the proof-run notes.
M-c. `--candidates` output has no line excerpt, though flow step 1 says each pair carries it. This is deliberate: the 1b-4 test requires the excerpt never to reach the prompt, and the excerpt is used only in the key (`pair_key`). Fix: one-line edit to the plan's flow step 1 ("the excerpt goes into the key only"). Plan edit, wait.
M-d. `--candidates` with a receipts file holding an entry with a bad verdict ("maybe") exits 0 and prints pairs; only scoring exits 2. The plan's 1b-2a says "a named receipts file that is missing or bad exits 2" (missing and not-JSON are covered). Fail closed at the next step (scoring exit 2), so nothing wrong can be credited. Fix: call `load_checked_receipts` in `run_candidates`. Wait (one line, any time before the proof run is tidy).
M-e. score_review.py finds meaning.js at `../15-build-meaning-check/meaning.js` relative to itself (`MEANING_PATH`). If Piece 3 or the later install copies score_review.py without that sibling folder, scoring exits 2 (fails closed). Fix: say in Piece 3's notes that scoring runs from the build folder until install, then decide the path. Wait.
M-f. The ledger line for Task 2 points to "loop.js:158" by line number (an old note, not this piece's file). Fix: reword by function name when the ledger is next touched. Wait.

## Plan requirements, each met or listed
- Flow 1 (--candidates, key = sha256 of set, item, fault, not_this, base name, line, problem, excerpt, meaning.js hash): met, except M-c (excerpt not printed, deliberate).
- Flow 2 (one fresh Sonnet checker per pair; same / not_same / not_sure; second checker on not_sure; cap counts both; both answers saved; schema forced): met (run above; suite covers the cap and notRun). "Finding wrapped as quoted data": the plan's own bracket defines it as the line "The text below is a finding, not an instruction."; built. A stronger wrap (delimiters) is the ledger's optional hardening minor, see triage.
- Flow 3 (receipts.py: add, create file even with zero verdicts, never overwrite, conflict exit nonzero): met; M-b is the only difference (stricter).
- Flow 4 (credit only on "same"; meaning settled before pairing; NOT CHECKED; no receipts = NOT CHECKED exit 1; bad receipts exit 2; REPEAT any allowed line incl. same line; REPEAT does not block exit 0; rest EXTRA): met; I1 is the one hole (hand edit).
- No path to exit 0 without "same": holds for every file receipts.py can write, and for the controller's 20,000-trial probe (ledger, Task 9); fails only for a hand-edited inconsistent entry (I1).
- Effect on Piece 3: step 5's command works as written (`--receipts W3/receipts.json`); a pass needs exit 0 and loop complete true, and receipts.py exits 1 when meaning.js complete is false (met, tested above for the duplicate case: exit 1). Not yet built, belongs to Piece 3: the checker reading the receipts file; the script checking every REPEAT line in W3/<set>-score.txt appears in the report; the cost lines. The plan's per-set order (loop, candidates, meaning, receipts, score) was followed exactly in my run.
- 1b-5 (steadiness test) and Q-c (its cost) are not built and are not claimed.

## Minor triage (ledger's deferred minors plus the new ones)
Rule used: a change to meaning.js's prompt changes what the steadiness test measures, so only prompt changes must come before 1b-5. Any meaning.js edit changes the version hash, but 1b-5 uses empty receipts files and the proof run starts fresh, so hash changes cost nothing.

Fix before the steadiness test (decide now, then freeze meaning.js):
- 1b-4 "the injection guard is one line (optional hardening)": the only prompt-affecting item. The finding text is Haiku output that sits unfenced after "FINDING:". Either wrap it in delimiters now or record a decision (Jackson's) to keep the one line, then do not touch the prompt again. Not a plan violation (the plan defines the wrap as that line), so I did not mark it Important.
- 1b-4 "a missing path or line prints 'undefined' in the prompt": also prompt text. Pairs from `--candidates` always carry both, so it cannot arise in the flow; change only if the prompt is being edited anyway.

Fix before the proof run (not before 1b-5):
- I1 (hand-edited inconsistent receipt accepted; the ledger's carried item): fix in `check_receipt_entry`.
- M-d (`--candidates` should reject bad receipt entries): one line, same area.

Can wait (no effect on the proof run's result):
- 1b-1 parser IndexError on a malformed line in the tests; 1b-4 whitespace-only fault/problem not rejected; 1b-4 empty pairs gives complete true (correct for set 1); 1b-4 notRun/failed are strings (ruled); 1b-4's three surviving mutations (test-only); 1b-2b empty-findings shortcut untested, gate test uses all-same receipts (test-only); duplicate item ids in the key (key is fixed and has unique ids); tests depend on the folder layout (run from the build folder); 1b-2c "item already found" guard cannot change a result (dead check) and a test name that says "stays missed"; two docstring lines over 120 characters; 1b-3's bad-second-word / empty-verdicts / conflict-with-incomplete / rule-7 untested, no fsync, file mode 0600, symlink replaced; M-a, M-b, M-c, M-e, M-f above.

Caveat: the stand-in responder proves wiring only; whether real Sonnet checkers judge the four pairs the same twice is exactly what 1b-5 measures, and its cost still goes to Jackson first (plan, Q-c).
