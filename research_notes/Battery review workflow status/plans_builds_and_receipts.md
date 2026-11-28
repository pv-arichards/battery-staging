# Battery "minimal review loop" build: plans, builds, tests and receipts (local files only)

Read-status, at the top as required: every named file and folder could be opened. Not read line by line (said plainly): the six session-extract files in SF/subagents/09-retro-review-train-build/evidence/ (about 1.2 MB; I only listed them and read the first line of one), SF/subagents/09-retro-review-train-build/friction.md (97 KB: I read its header, totals table and heading list, not every excerpt), and the big test files (test_score_review.py, test_meaning.js, test_loop.js, test_receipts.py, test_calibration_page.py: I read the build reports, red-run files and reviewer receipts that describe them, not every test). Counts from those files are taken from the reports and receipts and are labelled with their source. I did not run any build script and ran no git command. The only commands I ran were read-only listings, `cat`, `grep`, `date`, and two small Python snippets that only read JSON files (one compared the text in the trial-1 pairs files with the trial-1 result files; one read a Workflow run journal under ~/.claude/projects).

Short names used below (each is a real absolute path):
- J = /Users/andre.richardson/Documents/jackson-richards
- SF = J/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow
- B = J/pv-arichards/battery-harness
- PLAN = SF/plans/minimal-loop-plan.md
- Receipts = files in J/checks/ (all names below start 2026-11-10- unless stated)
- Time now (command `date`): Tue Nov 10 16:44 2026. All times below are Nov 10 2026.

Plain-word glossary (needed to read the rest):
- Practice set: a small fixed folder of code or a memo with known mistakes planted in it. Set 1 = known-pass (correct code, should get no findings). Set 2 = known-fail (broken code). Set 3 = known-fail-writing (a fake release memo). Source: PLAN "Facts gathered", item 1.
- Planted mistake (M1, M2, M3) and near-miss (N1, N2): the mistakes a reviewer must find, and two related "something is missing" gaps. Source: PLAN "Facts gathered", items 2 and 3.
- Scorer: a Python script (score_review.py) that compares a review result with the answer key and exits 0 only if everything was found and nothing extra was reported. Source: PLAN "Piece 1 in detail", "Scorer".
- Loop: loop.js, a Workflow script that starts small helper agents: finders look for problems, checkers keep or knock down each one. Source: PLAN "Piece 2 in detail".
- Meaning check: meaning.js, added later; one Sonnet helper per (key item, finding) pair says "same", "not_same" or "not_sure" about whether the finding truly describes the item's fault. Source: PLAN "Piece 1b in detail".
- Receipt (two meanings): (a) a file in J/checks/ that a separate fresh reviewer writes; (b) a saved meaning-check verdict file (receipts.json). I say which one each time.

---

# 1. What pieces does the plan define, in order, and what does "done" mean for each?

### Takeaway
PLAN names Piece 1 (answer key + scorer), Piece 2 (loop: find and check), Piece 2b (fix and re-check half, one line only), Piece 3 (proof run). Two more were added during the work: Piece 1b (scorer change with the meaning check) and, inside Piece 3, stages A to D plus three trials. "Done" for Pieces 1 and 2 is three numbered points each: a test that failed first, a passing test list, and a fresh Sonnet reviewer receipt plus Jackson's read. The whole build ends only when the proof run passes.

### Cited Findings
- Order in the plan: "Piece 1: the answer key and its scorer, test-first"; "Piece 2: the loop's find-and-check half"; "Piece 2b (one line): the fix and re-check half, planned after piece 2 passes"; "Piece 3 (one line): proof run on the three sets side by side, with a checker receipt; a set passes only when piece 1's scorer exits 0 and the loop's result says `complete` true". Source: PLAN, heading "Pieces (one file each; each checked by a fresh Sonnet reviewer, then Jackson, per the exception)".
- Review rule for the whole build ("Bootstrap exception"): plan, code and tests are checked by one fresh Sonnet reviewer who leaves a receipt in checks/, then by Jackson's own read before the next piece starts; it ends when the loop passes its proof run; then the paragraph is removed. Source: B/AGENTS.md, paragraph starting "**Bootstrap exception.**" (it is already in AGENTS.md; same wording as SF/plans/bootstrap-exception-wording.md, which still says "waits for Jackson's yes" and is therefore older). Compared by eye, not diffed (UNCHECKED as to byte-for-byte equality).
- Piece 1 "Done when": (1) test_score_review.py run before the scorer existed and failed (saved as red.txt); (2) it now passes, covering a long list (perfect result per set, each item missing, one line off, wrong problem, one finding that could fill M1 and N1, order of findings, scratch-copy paths, extra finding, set 1 any finding, unreadable result, key lines hold expected real text); (3) a fresh Sonnet reviewer receipt with nothing blocking and Jackson's read. Functions at most 40 lines. Source: PLAN, "Piece 1 in detail: answer key and scorer, test-first", "Done when".
- Piece 2 "Done when": (1) test_loop.js failed before loop.js existed (red.txt); (2) it passes, covering one finder per target file, dropped context-file findings, repeats dropped, one checker per file-and-line group, quote mismatch knocked down, non-integer line to `failed`, missing maxAgents refused with zero calls, cap listed in `notRun`, every call carrying model and effort (Sonnet or Haiku only), and the result accepted by piece 1's real scorer (exit 0 or 1, never 2); (3) one fresh Sonnet reviewer per file leaves a receipt, Jackson reads. Source: PLAN, "Piece 2 in detail: find and check, test-first", "Done when".
- Piece 1b (scorer change) sub-pieces, in plan order: 1b-1 answer-key.json gets "fault" and "not_this"; 1b-4 meaning.js (built before 1b-2a); 1b-2a --candidates mode; 1b-2b --receipts gate; 1b-2c REPEAT; 1b-3 receipts.py; 1b-5 steadiness test (two meaning.js runs on the smoke run's 4 pairs, same verdicts needed). Source: PLAN, "Piece 1b in detail", section "Pieces (one file each, test first ...)".
- Piece 3 pass rule in plan: "A set passes only when step 7 exits 0, its checker agrees, and step 8's script exits 0"; "The run passes only when all 9 set runs pass" (3 trials x 3 sets); "No rerun without his yes". Source: PLAN, "Proof run, draft 4", steps 7 to 9 and "Trials".
- Other plans in the same plans/ folder are different work, not the minimal loop: locked-settings-plan.md and -draft-2.md (rules in Jackson's user settings; review rounds blocked with 20, 14 and 11 blocking findings, stopped under the three-rounds rule, "Nothing built or installed"), locked-settings-review-checklist.md, session-folder-move-plan.md (draft 1, "nothing moved yet"). Sources: SF/plans/locked-settings-review-checklist.md, section "Round log"; SF/plans/session-folder-move-plan.md heading line.

### Inferences
- Piece 2b was never planned in detail or built: no file, folder or receipt mentions it beyond the one plan line. Basis: nothing found in SF/subagents/ 08-17 or J/checks/ 2026-11-10-*; absence of evidence, not a proof of absence.

### Gaps
- None for the plan's structure.

---

# 2. For each piece: built? tests? reviewer receipt verdict?

### Takeaway
Pieces 1, 2, 1b and stages A, B, C of Piece 3 were built, tested and reviewed by fresh Sonnet reviewers; every code-file receipt ended with nothing blocking after fix rounds. Stage D (Jackson's own verdict check) was built and reviewed but then dropped. Piece 3 trial 1 was started (loop runs saved) but not scored, and no proof-run checker receipt exists.

### Cited Findings

**Piece 1: answer key + scorer (folder SF/subagents/10-build-answer-key-scorer/)**
- Built: answer-key.json, score_review.py, test_score_review.py. Source: SF/subagents/10-build-answer-key-scorer/ listing; progress.md first lines ("Task 1 (piece 1): built by the controller before the skill was invoked (key, red test, scorer; 20 tests passed; 5 mutations caught)").
- Red-first evidence: red.txt ends "ModuleNotFoundError: No module named 'score_review'". Source: SF/subagents/10-build-answer-key-scorer/red.txt.
- Test counts through the fix rounds: round 1 final "Ran 32 tests ... OK" (final-r1.txt); round 2 "Ran 33 tests ... OK" (final-r2.txt); fix-round-1-red.txt "FAILED (failures=4)"; fix-round-2-red.txt "FAILED (failures=1)". mutation.txt lists 6 mutations, each makes the suite fail (for example "first pairing kept (greedy) -> FAILED (failures=11)"). Source: those files.
- Reviewer receipts: answer key "Verdict: PASS" (2026-11-10-piece1-answer-key-review.md); score_review.py "Verdict: BLOCKING (1 item)" (a non-object finding crashed with exit 1 instead of 2) (2026-11-10-piece1-score-review-review.md); tests "Verdict: BLOCKING (3 items)" (2026-11-10-piece1-tests-review.md); fix round 1 re-review "Verdict: all findings addressed" (2026-11-10-piece1-fix-round-1-rereview.md); fix round 2 re-review "Verdict: all findings addressed" (2026-11-10-piece1-fix-round-2-rereview.md).
- A second gap (G1: the FOUND line did not show which finding matched) was found by the main agent's own re-verification, not by a reviewer, and fixed in round 2. Source: SF/subagents/10-build-answer-key-scorer/verification-2026-11-10.md, "GAP FOUND".
- Jackson's approvals recorded: "Approve piece 1", then "Approve both" (pieces 1 and 2). Source: progress.md lines for Task 1 and "Task 1 and Task 2: approved by Jackson 2026-11-10 ("Approve both")"; PLAN "Piece 1 in detail" mention of "Approve piece 1".
- Plan reviews of Piece 1: round 1 "Verdict: BLOCKING (3 items)", round 2 "Verdict: BLOCKING (2 items)", round 3 "Verdict: PASS". Source: 2026-11-10-minimal-loop-plan-piece1-review.md, -review-r2.md, -review-r3.md.

**Piece 2: loop.js (folder SF/subagents/11-build-loop-find-check/)**
- Built: loop.js (9,698 bytes), test_loop.js (16,676 bytes). Source: `ls -lT` of that folder.
- Red-first: red.txt ends "0/21 passed" (cause: missing loop.js). After the implementer: 21/21; after fix round 1 (empty targets, missing file names, repeat of a knocked finding): fix-round-1-red.txt ends "21/24 passed", final output in task-2-report.md ends "24/24 passed". Source: red.txt, fix-round-1-red.txt, task-2-report.md "Final full output of `node test_loop.js` (exit 0)".
- Receipts: loop.js "Verdict: BLOCKING (2 items)" (empty/missing targets pass as clean; a name missing from files hides a failure) (2026-11-10-piece2-loop-review.md); tests "Verdict: PASS" (mutation checks, 19 mutations caught per progress.md) (2026-11-10-piece2-tests-review.md); fix round "Verdict: all findings addressed" (2026-11-10-piece2-fix-round-1-rereview.md).
- Deferred minors still open: the quote match ignores leading/trailing whitespace; a repeat pointing at a finding with no verdict has no dedicated test. Source: progress.md "Task 2: minor (deferred)" lines.
- Plan reviews of Piece 2: "Verdict: BLOCKING (6 items)", "BLOCKING (3 items)", then "Verdict: PASS" (round 3). Source: 2026-11-10-minimal-loop-plan-piece2-review.md, -review-r2.md, -review-r3.md.
- Honest limit stated by the plan: stand-in test helpers "only prove the wiring"; whether real helpers find the planted mistakes is the proof run. Source: PLAN, "Piece 2 in detail", "What these tests cannot show".

**Piece 1b: scorer change with the meaning check (folders 10, 14, 15; plan reviewed three rounds)**
- Why it exists: the smoke run (folder 12) gave two problems: the 2% boundary finding got false credit as N2 only because it held the words "error rate", and one fault reported on two lines (15 and 17) counted the second as EXTRA. Source: PLAN "Smoke run result"; SF/subagents/12-proof-run/smoke-set3-score.txt (FOUND M2, FOUND M3, FOUND N2, EXTRA line 15, FAIL, exit=1).
- Jackson's rulings recorded: "Fix the practice file", "Step 5: at or below 2% (Recommended)", "Scorer: same item = repeat (Recommended)", "Jury reframe (Recommended)", "Yes, plan it", "One call per pair (Recommended)", "Same line also REPEAT", "Second fresh checker (Recommended)", "Approve, build it (Recommended)". Source: PLAN, "Smoke run result" and "Piece 1b in detail" lines.
- Plan review: round 1 "Result: BLOCKING 5", round 2 "Result: PASS (BLOCKING 0, NON-BLOCKING 9)", round 3 "Result: PASS (BLOCKING 0, NON-BLOCKING 3)", answers re-review "BLOCKING 1" then re-review 2 "all 4 ADDRESSED, 0 open". Source: 2026-11-10-piece1b-plan-review-r1.md, -r2.md, -r3.md, -plan-answers-rereview.md, -rereview-2.md.
- 1b-1 (answer-key.json fields): red 37 tests with 3 failures, green "Ran 37 tests ... OK"; receipts "spec PASS. quality APPROVED" for key and tests (14 mutations caught). Source: SF/subagents/10-build-answer-key-scorer/1b/red-1b-1.txt, green-1b-1.txt; 2026-11-10-1b-1-answer-key-review.md, -1b-1-tests-review.md; progress.md.
- 1b-4 (meaning.js, first version): red "0/23 passed"; green 23/23; receipts "spec PASS. quality APPROVED" for meaning.js; tests "mutations caught 59 of 62". Source: SF/subagents/15-build-meaning-check/red.txt, task-1b-4-report.md; 2026-11-10-1b-4-meaning-review.md, -1b-4-tests-review.md.
- 1b-2a (--candidates): red "failures=5, errors=4" on 47 tests; test review first "quality: NOT approved. 17 of 21 mutations caught; 4 survived", fixed to 53 tests, re-review "ADDRESSED. Mutations caught 4/4". Source: 1b/red-1b-2a.txt, task-1b-2a-report.md; 2026-11-10-1b-2a-tests-review.md, -1b-2a-tests-rereview.md; -1b-2a-scorer-review.md ("spec PASS. quality APPROVED").
- 1b-2b (--receipts gate): red "failures=12, errors=25" on 66 tests; fix round added 2 tests (68). Receipts "spec PASS. quality APPROVED" with one Important (the "and not not_checked" clause untested), re-review "ADDRESSED". Source: 1b/red-1b-2b.txt, task-1b-2b-report.md; 2026-11-10-1b-2b-scorer-review.md, -tests-review.md, -tests-rereview.md.
- 1b-2c (REPEAT): red "failures=5, errors=6" on 79 tests; receipts "spec PASS, quality APPROVED" (scorer 2 minors; tests 14 of 15 mutations, survivor equivalent). A 20,000-trial random probe found 0 violations. Source: 1b/red-1b-2c.txt, task-1b-2c-report.md, probe_1b2c.py; progress.md "Task 9 (1b-2c)"; 2026-11-10-1b-2c-scorer-review.md, -tests-review.md.
- 1b-3 (receipts.py + test_receipts.py): red "failures=17, errors=3" on 21 tests; green 21, then 26 after fix round (file lock for simultaneous runs, clean exit 2 on write failure, atomic-write test). Receipts first "spec PASS; quality APPROVED" for receipts.py with Important 2 and tests "NOT APPROVED" (atomic write untested); re-review "3 of 3 addressed" (360 of 360 entries landed across 12 simultaneous runs). Source: SF/subagents/15-build-meaning-check/red-1b-3.txt, red-1b-3-fix1.txt, task-1b-3-report.md; 2026-11-10-1b-3-receipts-review.md, -tests-review.md, -rereview.md.
- Whole-piece final review: "Result: READY for the steadiness test (1b-5). Critical 0, Important 1 ... Minor 6 new". Important I1: a hand-edited receipt with a wrong deciding verdict reached PASS. Fixed in a final fix wave (scorer 83 tests OK, meaning 26/26, receipts 26 OK; prompt fence markers "<<<FINDING" / "FINDING>>>"); re-review "3 of 3 ADDRESSED". Source: 2026-11-10-piece1b-final-review.md; SF/subagents/10-build-answer-key-scorer/1b/final-fix-report.md, red-final-fix.txt ("Ran 83 tests ... FAILED (failures=3)"); 2026-11-10-piece1b-final-fix-rereview.md.

**Piece 3 stage A: meaning.js change (effort high, reason before verdict)**
- Built per brief; red "23/27 passed" (4 failures); green "27/27", scorer 83 OK, receipts 26 OK. Receipt: first line "PASS", "Critical: none. Important: none." with 2 minors. Source: SF/subagents/15-build-meaning-check/red-p3a.txt, task-p3a-report.md; 2026-11-10-p3a-meaning-review.md.
- Reviewer's stated limit: no saved pre-change copy, so "unchanged" means consistent with the brief and tests, not a diff (ⁱⁿᶠ in the receipt). Source: 2026-11-10-p3a-meaning-review.md section "1. Spec".

**Piece 3 stage B: steadiness rerun** (see question 4 below).

**Piece 3 stage C: reference run (hand-made perfect results through the real meaning check and scorer)**
- Files: SF/subagents/17-proof-run/reference-known-fail-result.json (M1, N1) and reference-known-fail-writing-result.json (M2, M3, N2); wording is the agent's ("wording mine"). Wording receipt first line "PASS" (J/checks/2026-11-10-p3c-reference-wording-review.md).
- Real runs: wf_ae8aeafc-54a (2 calls, 149,599 tokens) and wf_8d2a0fe0-782 (3 calls, 224,363 tokens); all 5 verdicts "same"; both scores end "PASS" and "exit=0". Source: SF/subagents/17-proof-run/reference-known-fail-meaning.json, reference-known-fail-writing-meaning.json, reference-known-fail-score.txt, reference-known-fail-writing-score.txt; progress.md "Task 13 (stage C)".
- Note: this tests the scorer plus the meaning check on hand-written input. It does not test the loop. Source: PLAN "Proof run, draft 4", stage C description.

**Piece 3 stage D: Jackson's own verdict check (built, then dropped)**
- Built: calibration_page.py and test_calibration_page.py, red "9 of 13 failed", green 13, then after a review fix round 25 tests OK; page calibration-page.md with 9 entries. Receipts: script "PASS" (J/checks/2026-11-10-p3d-page-script-review.md), re-review "PASS" (…-p3d-page-script-rereview.md), page "PASS" with "Blocking items: none" (…-p3d-calibration-page-review.md). Source: SF/subagents/17-proof-run/task-p3d-report.md, calibration-page.md.
- Outcome: Jackson would not or could not mark the verdicts. His words in the record include "I don't understand. I'm telling you, I don't understand. ... This test example just sucks. It makes no sense." Then he picked "Run it now (Recommended)" on a question "Run the proof now as the MVP, without your verdict check?", which "replaces" his earlier "Reference verdicts only (Recommended)". Source: SF/memory/jackson-answers-record.md, last entries; progress.md last line ("Task 13 (stage D): BLOCKED").

**Piece 3 plan reviews**
- Section review "BLOCKING 3" then re-review "all addressed, 0 open"; draft 2 round 1 "BLOCKING 4 (plus 6 non-blocking)"; draft 4 round 2 "BLOCKING 1"; draft 4 round 3 "BLOCKING 1" ("Round 3 did not pass: stop and tell Jackson" per progress.md); then after Jackson's "One check, then go (Recommended)" a fresh reader wrote "PASS" on the round-3 edits. Source: 2026-11-10-piece3-plan-section-review.md, -rereview.md, -piece3-draft2-review-r1.md, -piece3-draft4-review-r2.md, -r3.md, -piece3-draft4-r3-edits-check.md; progress.md "Task 13: plan round 3".

### Inferences
- Only three receipts in J/checks/ carry a plain "BLOCKING" first line without a later "addressed" receipt: none found. Every blocking receipt for code files has a matching re-review receipt saying addressed. Basis: matching names in the J/checks listing above (my reading of the names; not every re-review re-read for equal scope).

### Gaps
- Piece 2b: nothing exists.
- No reviewer receipt names the plan's Piece 3 "step 8" proof receipts (see question 3).

---

# 3. The proof run: pass rule, has any been done, folder 12 versus folder 17

### Takeaway
Pass rule is strict and clear. No proof run has been completed. Folder 12 is a one-set smoke run (FAIL, not counted as proof). Folder 17 holds stages B and C, the dropped stage D, and the start of trial 1: loop results saved for all three sets, meaning-check candidate pairs computed for sets 2 and 3, but no meaning runs, no scores and no proof checker receipts.

### Cited Findings
- Pass rule (source sentence): "The trial passes: 3 practice sets run side by side; the train finds every planted mistake and near-miss on the exact line, raises no false alarm on the correct set, and each run gets a checker receipt". Source: B/docs/specs/2026-11-05-bat-code-review-workflow/state.md, success criterion 1; carried in PLAN's top lines and in B/AGENTS.md "Bootstrap exception".
- Plan's operational form: loop result `complete` true AND meaning result `complete` true AND score file ends `exit=0` (script check_set.py), plus one fresh Sonnet checker receipt per set at J/checks/<date>-proof-<set>-receipt.md and script check_repeats.py exit 0; Jackson's limit "3 trials, all must pass (Recommended)" means 9 set runs; "no rerun without his yes". Source: PLAN "Proof run, draft 4", steps 1 to 9 and "Trials"; SF/subagents/17-proof-run/check_set.py.
- Set 1 rule: key lists no items, so any kept finding fails it ("false alarm"). Source: PLAN "Piece 1 in detail", "Set 1: no items; any finding fails it"; SF/subagents/10-build-answer-key-scorer/answer-key.json ("known-fail" ... "known-pass": []).
- "Any extra fails", "Exact line only", "Near-misses are required too" are Jackson's earlier words behind the key. Source: PLAN "Facts gathered" items 3 and 4; SF/subagents/13-jury-false-credit/brief.md "Jackson's earlier rulings".
- Folder 12 (SF/subagents/12-proof-run/ in time order; contents: smoke-set3-args.json, smoke-set3-result.json, smoke-set3-score.txt, drift-audit-2026-11-10.md and decision-matrix notes): a smoke run of set 3 only with maxAgents 4. Result: 4 helpers, 304,130 tokens, `complete` true, score: FOUND M2 (line 16), FOUND M3 (line 17), "FOUND N2" (line 16, the 2% finding, a false credit), EXTRA line 15, "FAIL", "exit=1". Plumbing worked (Workflow tool loaded loop.js, args arrived, model and effort accepted). The plan says it "does not count as the proof". Source: smoke-set3-result.json; smoke-set3-score.txt; PLAN "Smoke run result"; J/checks/2026-11-10-smoke-set3-checker-receipt.md (section "4. Pass or fail under approved fault descriptions: FAIL"; "true credit is 2 of 3").
- Folder 17 (the later working folder; plan names it W3 in "Proof run, draft 4"): contains the stage B steadiness files (steady-run1/2-*), stage C reference files, stage D page files, tools build_args.py, check_set.py, check_repeats.py, and the trial 1 files t1-known-pass-*, t1-known-fail-*, t1-known-fail-writing-*. No file named t1-*-meaning.json, t1-*-receipts.json or t1-*-score.txt exists (full `ls -lT` of the folder). Source: SF/subagents/17-proof-run/ listing.
- Trial 1 loop results (all `complete` true, `notRun` and `failed` empty, 10-per-set limit not hit): set 1: 6 helpers, 474,225 tokens, 2 findings kept (slugify.test.js line 6 "Comments cite README by line number", line 44 untested input types) and 3 knocked down; set 2: 4 helpers, 307,220 tokens, 1 finding kept (slugify.js line 7, trimming) and 1 knocked (slugify.test.js line 10, "quote does not match the real line"); set 3: 3 helpers, 226,026 tokens, 2 findings kept (line 16 Friday, line 15 no owner), none knocked. Sum of the three usage figures: 1,007,471 (my addition). Source: SF/subagents/17-proof-run/t1-known-pass-result.json, t1-known-fail-result.json, t1-known-fail-writing-result.json (fields "usage", "findings", "knocked", "complete").
- Trial 1 candidate pairs (step 3, done for sets 2 and 3 only, both `.err` files read "exit=0"): set 2 has 1 pair (M1); set 3 has 2 pairs (M2 line 16, M3 line 15). I checked that the text in each pairs file equals the text now in the result file (all identical). Source: t1-known-fail-pairs.json, t1-known-fail-writing-pairs.json, their .err files.
- No proof-run checker receipt exists: J/checks/ has no file with "proof" or "t1" in its name for this work (listing; the only hits for "proof|t1" were old squire and kitt files, which are other work). Source: `ls J/checks | grep -i -E "proof|t1"`.
- AGENTS.md "Bootstrap exception" paragraph is still present, as expected before the proof run passes. Source: B/AGENTS.md.

### Inferences
- UNCHECKED (no score was run), but derived from the files above: if trial 1 were scored as the plan describes, set 1 would fail (2 kept findings, key has no items), set 2 would fail (N1 has no candidate pair because its only finding was knocked down; M1 would depend on the meaning check), and set 3 would fail (N2 has no candidate pair: no finding about missing error-watching after the full release exists). Basis: the t1 result and pairs files plus PLAN "Set 1: no items" and the key. Fix: run plan steps 4 to 9 for trial 1 as written (no scoring was done), or have Jackson decide first, because the quote-knock cause below is a plan-level change.
- Cause of the N1 knock (from a run journal, outside the folders you named, read-only): the Sonnet checker quoted the line as "10:   ['', '']," (with the "10: " number prefix), while loop.js compares the trimmed quote with the plain real line, so a true finding was knocked. Source: ~/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/7d33f5ad-a930-48d8-9df5-fa97477ed1c6/subagents/workflows/wf_1cb102e5-66d/journal.jsonl ("quote": "10:   ['', ''],"); loop.js function quoteMatches (trim only). This is the risk the plan itself named: PLAN "Proof run, draft 2 ... Risks found by reading loop.js", bullet "Quotes". Changing the match rule is "plan-level" per PLAN ("Any change to loop.js prompts, models, matching or the answer key is plan-level and goes to Jackson").
- The real loop has never been shown to find N2 (the "missing watch after the full release" near-miss): the smoke run found only the 2% wording, and trial 1 set 3 found only M2 and M3. Basis: the two result files above.

### Gaps
- Whether the 2 kept set-1 findings are true flaws or false alarms is not judged anywhere; the plan counts any kept finding on set 1 as a failure. No file argues otherwise. Fix: Jackson's call on what "false alarm" means for set 1 if the findings look real.
- Trial 1's three results were rewritten at 07:57:48 by SF/subagents/17-proof-run/fix_texts_from_journal.py ("Replaces each finding's problem text ... with the exact text from the run journal"); why the saved text differed from the journal is not stated in any file I read (UNCHECKED). Fix: ask the proof-run session or compare a result with its journal before trusting it.

---

# 4. What did the steadiness test find?

### Takeaway
There were two steadiness tests, both passed with identical verdicts each time. Folder 16 is the first one (1b-5, old meaning.js at effort medium); stage B in folder 17 is the repeat after meaning.js changed (effort high), whose checker receipt is 2026-11-10-p3b-steadiness-receipt.md. Both found: M2 same, M3 line 17 same, M3 line 15 same, N2 (the 2% finding) not_same, no not_sure, and the same scorer output each run.

### Cited Findings
- Folder 16 (first test, plan name "1b-5"), runs wf_95f4290e-fda and wf_2c96265a-2b4: both `complete` true, same four verdicts in both runs, no second checks; scoring each gives "FOUND M2, FOUND M3, REPEAT M3, MISSED N2, EXTRA, FAIL, exit=1" (this exact FAIL is the expected result because the old smoke result never contained a true N2 finding). Cost 300,326 + 300,346 = 600,672 tokens. Source: SF/subagents/16-steadiness-test/run1-meaning.json, run2-meaning.json, run1-score.txt, run2-score.txt; PLAN "Piece 1b in detail", "1b-5 steadiness test result"; receipt J/checks/2026-11-10-1b-5-steadiness-receipt.md ("Verdict: PASS").
- Stage B (second test, new meaning.js), runs wf_f46dd5be-eda and wf_2560b7f4-3cb, files SF/subagents/17-proof-run/steady-run1-*, steady-run2-*: same four verdicts, same score lines, cost 299,137 and 299,158 tokens (about 74,790 per call). Receipt first line "PASS": journals match the saved files word for word; `shasum -a 256 -c frozen-shas.txt` printed 17 OK; the reasons were read against the memo and judged right. Source: J/checks/2026-11-10-p3b-steadiness-receipt.md; SF/subagents/17-proof-run/steady-run1-meaning.json, steady-run1-score.txt, cost-notes.md, frozen-shas.txt.
- Field order finding (reported in the plan as "not a stop rule"): even after the schema was changed to list `reason` before `verdict`, the helpers' stored answers still list verdict first in 8 of 8; a thinking block appeared in 2 of 4 (run 1) and 1 of 4 (run 2). Source: SF/subagents/17-proof-run/steady-field-order.txt; receipt section "6. Field order".
- Receipt notes that did not stop it: the N2 test finding misreads the memo ("under 2%" vs "at or below 2%"), only affecting the EXTRA line; run 2's meaning file was rebuilt from its journal with from_journal.py (no duration field). The receipt also says it did not check that receipts.py printed "K added, 0 already present". Source: J/checks/2026-11-10-p3b-steadiness-receipt.md "Notes (not stops)" and "Not checked".
- Coverage gap stated by the plan: set 2's M1/N1 pairs (shared line 7) were not in the first steadiness test; stage C's reference run supplied one verdict each for them (both "same"). Source: PLAN "Piece 1b in detail", 1b-5 bullet "Gap stated"; reference-known-fail-meaning.json.

### Inferences
- The meaning check is steady on the 4 smoke pairs (2 runs, then 2 more at higher effort). That is 8 verdicts with no disagreement, plus 5 reference verdicts, all as expected. This says nothing yet about how it judges real trial-1 findings, which are different text. Basis: the counts above.

### Gaps
- Whether the reason-first answer order is real model behavior is not established by any source (the plan says so: "rests on no source that says the model fills fields in the listed order"). Source: PLAN "Proof run, draft 4", "Risks". Fix: none needed for the pass rule; report it as measured.

---

# 5. Newest file by modification time and what was in progress

### Takeaway
Among all non-KITT files I examined, the newest are four files stamped Nov 10 07:57:48 2026: SF/subagents/17-proof-run/t1-known-pass-result.json, t1-known-fail-result.json, t1-known-fail-writing-result.json and fix_texts_from_journal.py. Work stopped in the middle of trial 1, step 3 to 4, about 8 hours 46 minutes before now (16:44).

### Cited Findings
- Time ordering of the last files (command: `find ... -newermt` with `stat`): 07:40:44 reference scores and receipts; 07:40:50 calibration-page.md; 07:44:10 cost-notes.md; 07:45:03 matrix-reask.md; 07:49:57 matrix-stage-d.md; 07:53:59 progress.md (last line "Task 13 (stage D): BLOCKED. ... Spent this session: 2,316,556 tokens"); 07:55:45 minimal-loop-plan.md, jackson-answers-record.md and the three t1-*-loop-args.json files; 07:56:39 and 07:57:00 pairs files for sets 3 and 2; 07:57:48 the three t1 result files and fix_texts_from_journal.py. Newest receipt in J/checks/ for this work: 2026-11-10-p3d-calibration-page-review.md at 07:41:33 (KITT deck files at 07:38 and 07:43 ignored as instructed).
- The plan's last lines: "Jackson (2026-11-10): "Run it now (Recommended)" — stage D dropped (replaces "Reference verdicts only"); trial 1 starts." Source: PLAN, end of file.
- The record's last entry is Jackson's mid-turn message: "If this is how you handle an MVP, then I can't imagine how long it will take you to do an actual full-fledged feature." Source: SF/memory/jackson-answers-record.md, final bullet.
- progress.md was NOT updated after "Run it now": its last line still says stage D BLOCKED. So the trial-1 start is recorded in the plan and in files, not in the ledger. Source: progress.md last line vs PLAN last line.
- State at stop, per files: trial 1 steps 1 and 2 done for all three sets; step 3 done for sets 2 and 3 (set 1 not done, and not needed because its key has no items; plan step 4 then writes the empty meaning file by hand); steps 4 to 9 not done for any set.

### Inferences
- I cannot tell from files whether the proof-run session was stopped by Jackson, by a limit, or by a crash (no file says). UNCHECKED. Fix: read the last entries of the session log SF names as 7d33f5ad (under ~/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/) before resuming.

### Gaps
- Session folder SF/handoff/ holds handoffs dated before this work (the newest is HANDOVER-2026-11-10-0340.md); I did not open them, so I do not know whether a later handoff exists elsewhere. Fix: search J/agent-workspace/sessions/ for a handoff newer than 07:57.

---

# 6. Recorded failures, open defects, reviewer findings not yet fixed

### Takeaway
No reviewer finding rated blocking is left open for built code files. What remains open are: deferred minors, one parked item, the quote-prefix weakness that knocked a true finding in trial 1, the unscored trial 1, and a few plan-level questions.

### Cited Findings
- Failed runs so far: smoke run set 3 (exit 1), caused by the 2% flaw in the practice file and the loose N2 words (both then fixed). Source: smoke-set3-score.txt; PLAN "Smoke run result".
- Earlier train failures this session (context, not the minimal loop): three review-train runs in a row blocked at the 40-helper cap with 0 fixes; about 27,800 tokens per helper measured then. Source: SF/research-notes/review-train-cap-root-2026-11-10.md; the retro in SF/subagents/09-retro-review-train-build/reflection.md (item 1: "Things were built around a core that never finished one run"). The fix to the train's false "returned nothing usable" reason was NOT applied: "workflow.js is a locked train file; needs Jackson's yes". Source: SF/subagents/08-debug-train-cap-reason/tasks/brief.md "Fix not applied".
- Deferred minors (not fixed), all from progress.md "(deferred)" lines: Piece 2 quote whitespace and a repeat with no verdict; 1b-1 fault-descriptions parser raises IndexError on a malformed line; 1b-4 whitespace-only fault not rejected, missing path or line, injection guard only one line, three surviving test mutations; 1b-2b empty-findings shortcut untested, gate-restricts test uses all-same receipts, duplicate item ids not rejected, tests depend on folder layout; 1b-2c dead "item already found" guard, two long docstring lines, one test name; 1b-3 missing tests for bad second-answer word, empty verdicts, conflict with complete false, no fsync, file mode 0600, symlink replaced.
- Parked with a ruling: a finding containing a "FINDING>>>" line could close the prompt fence early; ruling "the gate is veto-only ... revisit if a real run shows it". Source: progress.md "Piece 1b final fix re-review" entry.
- Stricter-than-plan behavior (fail-closed, not fixed): receipts.py reports CONFLICT when the same key returns the same verdict with different reason text. Source: J/checks/2026-11-10-piece1b-final-review.md, item "M-b".
- Reviewer minors for stages A, C, D not applied: P3-A (new prompt test packs five assertions; unchanged prompt lines untested); P3-C wording (M3 finding could mention that Dana covers only the full-release day); P3-D page review: plain-words list of terms (finding, fault, NOT THIS, not_same, record id) suggested but not added. Sources: J/checks/2026-11-10-p3a-meaning-review.md, -p3c-reference-wording-review.md, -p3d-calibration-page-review.md.
- Open question in the plan: "may a set failed only by a doubled not_sure rerun its meaning check? (Q-b's held part.)" Source: PLAN "Proof run, draft 4", Risks last bullet.
- Meeting-line wording risk (reworded line does not say which release the week counts from): unsettled; "if a finding names it, the report names it". Source: PLAN "Proof run, draft 4", Risks first bullet; J/checks/2026-11-10-release-plan-meeting-line-review.md.
- Cost used: 2,316,556 tokens spent this session per progress.md before the trial; trial 1's loop runs add 1,007,471 (my sum of the three result "usage" fields). Plan total estimate still to spend was about 7,320,000 to 8,640,000. Sources: progress.md last line; t1 results; PLAN "Approval stop".
- Contradiction inside the plan text (not fixed): the body of "Proof run, draft 4" still lists stage D as a required stage and the line "Approval stop", while its last lines say stage D is dropped and the run was approved. The later lines are newer (same file, end of file). Source: PLAN.

### Inferences
- The largest open technical risk is loop.js's quote match, because it has now knocked down a true finding in a real run. Basis: journal quote plus quoteMatches code plus the t1-known-fail result. This is one example (UNCHECKED whether it happens on other runs).

### Gaps
- No one has yet shown the loop passes any set. Fix: score trial 1 per plan steps 4 to 9 and report FOUND/MISSED/EXTRA, with the cause of each failure kept apart (review miss vs quote knock vs limit), as plan step 9 says.

---

# What is proven, what is not, and the next unfinished piece

Proven (with file evidence above):
- Scorer (piece 1 plus 1b): 83 tests pass, written test-first, many mutations caught, reviewed by fresh Sonnet reviewers with all blocking items fixed (J/checks/2026-11-10-piece1b-final-review.md and re-review).
- Loop wiring (piece 2): 24/24 test-helper tests pass; real Workflow run plumbing works (smoke run and three trial-1 runs all `complete` true).
- Meaning check: steady across 2 + 2 runs on 4 smoke pairs (stages 1b-5 and B) and gives "same" to 5 hand-made correct reference findings (stage C).
- Reference result files score PASS, exit 0 on sets 2 and 3 (hand-made results, not loop output).

Not proven:
- That the loop finds every planted mistake and near-miss on the exact line, raises no false alarm on set 1, and passes three trials. No scored proof run exists, and no proof-run checker receipt exists.
- That the meaning check judges real loop output correctly (only hand-written and smoke findings so far; Jackson declined to mark any verdict, so no human has confirmed any).
- That Jackson accepts the practice sets as a fair test (his words in the record call the practice example one that "sucks" and "makes no sense"; he still chose "Run it now (Recommended)").

Newest evidence says the next unfinished piece is Piece 3, trial 1, steps 4 to 9: run meaning.js for set 2 (1 pair, maxAgents 2) and set 3 (2 pairs, maxAgents 4), write the empty meaning file for set 1, build receipts, score all three, run check_set.py, then three fresh Sonnet checker receipts at J/checks/<date>-proof-t1-<set>-receipt.md. Source: PLAN "Proof run, draft 4", steps 3 to 9 and "Trials"; state of t1-* files in SF/subagents/17-proof-run/. Because the quote-match weakness may change the loop, and the plan says such a change goes to Jackson, a decision from him may come before or after that scoring (UNCHECKED which order he wants).

Files I wrote: only this notes file.
