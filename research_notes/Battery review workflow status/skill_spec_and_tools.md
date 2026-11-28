# Battery code review workflow (the "review train"): what its skill, spec, state file, scripts and tests say today

> Read-only local research, run 2026-11-10 (system clock read 16:42 EST during the session; the newest file changes I saw were at 07:57 the same day).
> Failures and gaps first (none blocked the work, but they limit what can be claimed):
> - `pytest` is not installed (`python3 -c "import pytest"` gave `ModuleNotFoundError`). The repo's own way is `python3 -I tools/test_X.py` (spec.md, "Commands"), which I used.
> - I did NOT run the train's tests inside the real `tools/` folder. `test_run_train_tests.py` makes temporary folders inside `tools/` (its `check_mutation_caught(src, base)` uses `base = R.parent`), and `tools/__pycache__` would also get written. So I ran every test from scratch copies under `/private/tmp/claude-501/-Users-andre-richardson--claude-spares-spare-2XTaLU/7f7d73dd-04c4-47c9-8796-04836842107d/scratchpad/`. The real run log `checks/train-ledger.jsonl` had the same sha256 (`22c818e4be82...30424c1`) before and after.
> - Not run: `test_harvest_his_words.py`, `test_copilot_check.py`, `test_skill_sheet.py` and the three `node` suites (they were not on your list). An earlier receipt says all 11 passed (see Q6).
> - Not read in full (heads only or listed only): `rail-plan.md`, `mine-decisions.md`, `mine-decisions-2.md`, `his-words-session.txt` and its `.cache.json`, `reports/Playbooks and skills map.md`, `research_notes/` inside the spec folder, `.harnesskit/session-logs`, `checks/` receipts other than the three named below, `HANDOVER-2026-11-10-0003.md`, `HANDOVER-2026-11-08-2215.md`. Read in full: `state.md`, `spec.md`, `todo.md`, `intent.md`, `interview-log.md`, `open-choices.md`, `skill_ledger.md`, `notes.md`, `trial-plan.md`, `task_plan.md` (all 356 lines), `bat-code-review-workflow/SKILL.md`, the six `jx-*.md` agent files, `HANDOVER-2026-11-10-0340.md`, `plans/minimal-loop-plan.md`, `research-notes/review-train-cap-root-2026-11-10.md`.

Short names. B = `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness`. J = `/Users/andre.richardson/Documents/jackson-richards`. SF = `J/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow`. SPEC = `B/docs/specs/2026-11-05-bat-code-review-workflow`.

## 1. What are the workflow's stations, in order, in plain words?

### Takeaway
The skill sheet lists 11 stations, A to Z: work arrives, open a run, write the contract, self-review one file (3 rounds), record the review, Copilot prepare plus Jackson's yes, Copilot run, record Copilot's answer, Jackson's approval, trace and report, recorded done. Jackson's own wording: the agent's work rides a fixed chain "author self-check, then round 1 exhaustive, then a separate checker (3 rounds, re-plan once), then a Copilot outside review, then Jackson approves" (`SPEC/intent.md`, "Outcome").

### Cited Findings
Source for all rows below: `B/.claude/skills/bat-code-review-workflow/SKILL.md`, heading "Stations, in order" (file dated Nov 7 04:43; untracked in git).
- 1. "A. Work arrives." One file becomes one run. Many files: follow "Big work in pieces".
- 2. "Open the run." `python3 -I tools/train_ledger.py new-run --project <folder>`; keep the printed id as RUN. Several runs may be open at once (his words: "Yes, run in parallel"). A run ends with an approval, or with `train_ledger.py close` on Jackson's say.
- 3. "Write the contract." Two files in a scratch folder: `request.txt` (his request word for word) and `criteria.txt` (his done-criteria, each checkable by reading, because Copilot cannot run commands).
- 4. "Self-review of ONE file. (3 rounds.)" Start the Workflow tool on `B/.claude/skills/jx-audit-tree-shake/workflow.js` with `fix: true`, caps `maxAgents` and `maxLines`, Sonnet or Haiku only. One review run covers exactly one file (his words: 'this should never happen anymore: "reviewed all 7 files at once"').
- 5. "Record and route the review." `python3 -I tools/bat_train.py after-review ...` writes the review into the run log with a fingerprint (a sha256 code of the files reviewed) and prints `NEXT:` one of `copilot`, `replan`, `jackson`. A CLEAN review also needs the review's real trace (journal, helper record, a watcher row) or it is BLOCKED. A re-plan is allowed once and needs his approval recorded with his exact words; a second is refused.
- 6. "Copilot prepare and your yes." `tools/copilot_check.py prepare ...` sends nothing; it prints the file list and a run code. Every send needs Jackson's message "yes <run code>".
- 7. "Copilot run." `copilot_check.py run --manifest <run_id> --train-run RUN`.
- 8. "Record and route Copilot's answer." `bat_train.py after-copilot` prints `NEXT: approval`, `NEXT: jackson`, `NEXT: jackson-fix-list`, or (first FAIL) `NEXT: fix-copilot` with `ROUNDS-FOR-FIX: 3` (the fix pass gets its own 3 rounds, then Copilot once more, then him).
- 9. "Your approval." Compute the fingerprint, read watcher warnings, run `train_ledger.py trace`, show Jackson everything, wait for a NEW message from him, then `train_ledger.py approve --run RUN --words "<exact words>" --fingerprint <sha256>`. Approve is refused unless the review passed, Copilot passed, the files are unchanged, and the words are one whole message he sent after the Copilot pass.
- 10. "Trace and report." Include `trace` output in the report.
- 11. "Z. Recorded done." Single run: the approval row exists. Many-file job: `work-complete` passes.
- Side tracks in the same file: heading "Big work in pieces" (numbered piece list, window of pieces at once, `work-open`, `work-status`, `work-amend`, `work-complete`); "When a command stops" (every refusal prints `BLOCKED:` then one `NEXT:`); "When Jackson answers a stop" (four answers: try again, review again, change the request, close; every way back is taken once, "Once, then me"); "Bringing Jackson a decision"; "Watcher"; "Done-test" (`python3 -I tools/test_bat_train.py`).
- The six helper agents the review uses are `B/.claude/agents/jx-finder.md` (finds problems), `jx-refuter.md` (tries to knock a finding down by quoting real bytes), `jx-investigator.md` (dedupe, join, root cause), `jx-fixer.md` (repairs), `jx-council.md` (three-lens panel for a stuck problem), `jx-runner.md` (runs one check command). All are `model: sonnet`, `effort: medium`, and carry the watcher hooks (`PreToolUse`, `PostToolUseFailure`, `Stop` pointing at `tools/train_watcher.py`). They are dated Nov 5, except `jx-runner.md` (Nov 6 23:43, adds a `PostToolUse` Bash hook). The five `station-*.md` agents (Nov 5 04:45) are for a different job (a skill merge) per their descriptions; I read only `station-build.md`.
- Original build plan (modules, not stations): `SPEC/spec.md`, "Phase 0: capability map" lists 7 modules (run-ledger, words-collector, train-runner, watcher, copilot-wrapper, glean-review, approval).

### Inferences
- Disagreement between files: `SPEC/spec.md` (file dated Nov 9 20:28) still lists a `glean-review` module and user story US3 "Then I want it sent to Glean for a final review." But `SPEC/interview-log.md` Q5b records "Copilot replaces Glean", `SPEC/intent.md` says Glean is out of scope, and `SPEC/task_plan.md` Round 12 says "the glean-review module is dropped". The newer decision wins; `spec.md` was not updated to match (I read it in full; it carries "Status: awaiting Jackson's review at the Phase 0 and Phase 1 gates").
- The skill sheet itself says "Old numbers to new (mine)": the station numbering is the agent's own labelling, marked (mine).

### Gaps
- I did not open `jx-audit-tree-shake/SKILL.md` or `workflow.js` (the tree-shake that runs station 4), only its description line and the research note's account of it.

## 2. What does state.md say (status, success criteria, open items, last updated)?

### Takeaway
`state.md` says "Updated: 2026-11-10 00:03", status "in progress on build piece 1 of 5", and lists three success criteria; none is met. The file is older than the work that followed: the session then restarted around a "minimal review loop" (Q4 below), and `state.md` does not mention it.

### Cited Findings
Source: `SPEC/state.md` (file mtime Nov 10 00:16:26).
- Goal: "The review train works with other agents: finished work rides the stations (self-review by tree-shake helpers, Copilot as outside review, Jackson's approval), with a watcher that catches skipping, blocking, failing, looping, waste and drift, and every run traceable to session, agent and project."
- Success criterion 1, exact: "1. The trial passes: 3 practice sets run side by side; the train finds every planted mistake and near-miss on the exact line, raises no false alarm on the correct set, and each run gets a checker receipt (trial-plan.md, his 22 answers)."
- Success criterion 2, exact: "2. The full test set passes (tools/run_train_tests.py)."
- Success criterion 3, exact: "3. The work is committed (each git write with his yes) so other sessions can use it."
- Status line: "Status (2026-11-10 00:03): in progress on build piece 1 of 5 (see Build order below)". Build order (from the section "Build order", his words "Locked settings, then small pieces (Recommended)"): 1 piece-one rules in his user settings plus a change report; 2 size check; 3 finish the X3 watcher change (open item 1); 4 Gate 1 checks tests pass (open item 2); 5 his yes on the done-list (open item 10).
- Completed (section "Completed"): H1-H4 holes and re-check fixes, Copilot waiting, `waits` limits ("last full-set run 10/10 PASS at 13:18 2026-11-08"); sandbox research (`research_notes/sandbox/`, stopped at the three-draft limit); Gate 1 (`tools/gate_reviews.py`, built test-first; "NOT switched on (needs his yes)").
- Open items (11 rows, table "Open items (round 3, 2026-11-08 22:20; Jackson: \"i approved nothing\", so nothing below is approved)"): 1 keep or remove the X3 change (his pick "Keep after review (Recommended)"); 2 Gate 1 fix ("I want gate one fixed. I want it to test that work passes and not just runs."; 5 HIGH holes; not switched on); 3 adopt the code-owned design (nothing built); 4 trial of the train, "not run"; 5 sandbox route (stopped at three-draft limit); 6 G1/G2 tests, doc mismatches; 7 commit, "nothing committed"; 8 backlog of 28 older choices; 9 rounds 2 and 3 read split by kind (answered, not planned); 10 done-list approval (answered "yes", not planned); 11 "The workflow runs out of helpers before any fix: two runs on train_watcher.py (40 and 100 helpers, about 4 million tokens) made 0 fix steps".
- State file's own "Next action": "Redo the review of the piece 1 plan through the review train ... Handoff: .../HANDOVER-2026-11-10-0003.md." Workers: "None running."
- Section "2026-11-09 evening: item 1 review runs": run 1 limit 40 BLOCKED, 59 steps not made, 0 fix steps, about 1.18 million tokens; run 2 limit 100 BLOCKED, 62 steps not made, 0 fix steps, about 2.87 million tokens.
- Newer record (supersedes `state.md`'s next action): `SF/handoff/HANDOVER-2026-11-10-0340.md`: "Restart path chosen tonight: minimal loop first, proof run on the practice sets (state.md success criterion 1), then rule-file cleanup, then the rest." `grep -ril "minimal loop"` over B listed only `B/AGENTS.md`, so `state.md` was not updated.
- Evidence that criterion 1 (the original trial) was never run as written: `ls SPEC/trial-results.md` gives "No such file or directory" (the plan says it is written "only after the last receipt exists"), and `ls J/checks | grep -ci "2026-11-06-trial"` printed 0. Also `state.md` open item 4: "Trial of the train (set 2 first) | not run".
- Criterion 2 today: see Q6 (the five test files I ran pass; the full 11-suite runner I did not run in place).
- Criterion 3: nothing committed (Q5).

### Inferences
- `state.md` open item 4 says "set 2 first" while `trial-plan.md` section "Jackson's form answers" (Q5 "All three side by side" and the clash answer "Side by side, stop on miss") says all three at once. The newer of the two files by date is `state.md` (Nov 10) but `trial-plan.md` holds his quoted answers (Nov 7). Unresolved by me; either way the original trial was superseded by the minimal-loop proof run (Q4).

### Gaps
- `HANDOVER-2026-11-10-0003.md` (the one `state.md` points to) not read. Fix: read it if the exact piece-1 plan state matters.

## 3. Why can the review train "not finish a run" (the cap problem)? What does the record say is the cause?

### Takeaway
Every real run on a plan or file with many findings hits the helper cap (`maxAgents`, 40 by default) in round 1 and stops with "BLOCKED" and 0 fixes. The record's cause: the train spends its helpers double-checking findings (refuters, and 3 refuters for every "high" finding) before it ever reaches the cause-finding and fix steps, and then writes a false reason on the findings it never reached.

### Cited Findings
Source: `SF/research-notes/review-train-cap-root-2026-11-10.md` (written 02:07, Nov 10), quoted by number.
- Point 1: three runs (whole plan, Task 0, folder plan) all "BLOCKED at maxAgents 40 in round 1, 0 fixes". "Task 0 run: 31 of 40 refute; folder-plan run: 30 of 40 refute; root-finders that ran: 1 and 2; fixers that ran: 0 and 0". Rule in `workflow.js`: "high gets 3 and needs 2 to keep it, others get 1", and every finding is refuted before root and fix.
- Point 2: wrong reason. When the cap refuses a call, `call()` returns null; `rootOne()` then writes "no root was found: the investigator returned nothing usable" and `fixCause()` writes "the fixer returned nothing usable". So cap-stopped findings read like helper failures. (The note says this breaks the AGENTS.md rule "Fail closed; nothing fails silently".)
- Points 4 to 8: fixed size (6 finders every run whatever the work size), overlapping lenses (22 of 54, 14 of 37, 22 of 42 findings were duplicates), merging done by paid helpers (dedupe and join), each helper starts with about 20,000 tokens of context of which 37,909 characters are the injected CLAUDE.md and AGENTS.md, the limit counts calls not tokens; measured about 27,800 tokens per helper (skill sheet says 14,000 to 21,000).
- Point 10: "a second full review (folder plan, 1,111,893 tokens) was started at the same limit without first checking whether the same shape would repeat. It did."
- Same cause seen earlier: `SPEC/task_plan.md` (2026-11-05 to 2026-11-06 lines) records runs BLOCKED at the 80-helper cap (2.8M tokens) and the 40-helper cap (1.1M tokens); its account then was "the review itself was one big piece (7 files at once)", labelled "(inferred)". `state.md` open item 11 says the same two-run result and adds "work is not split small before review".
- `SF/handoff/HANDOVER-2026-11-10-0340.md`, section "What Was Done": "Root cause of the blocks found: ... false 'returned nothing usable' reproduced (SF/subagents/08-debug-train-cap-reason/, not fixed: train file locked)". Also: "Three train runs at maxAgents 40 (whole plan, Task 0, folder plan): all BLOCKED in round 1, 0 fixes, ~1.1M tokens each."
- The AGENTS.md "Bootstrap exception" (added uncommitted, per `git diff --stat`: `AGENTS.md | 118 +++`) says while the train "cannot finish a run", the minimal review loop is built without train review: "Bootstrap exception. While the review train cannot finish a run, the minimal review loop is built without train review: instead, its plan, code and tests are checked by one fresh Sonnet reviewer, who leaves a receipt in checks/ ... It ends when the loop passes its proof run" (`B/AGENTS.md`, rule "Plans pass review in three rounds at most").

### Inferences
- The numbers in the cap-root note come from `journal.jsonl` and `review.json` files I did NOT open. I report them as that note's claims. Fix: if they matter, open `SF/subagents/06-train-review-task0/` and `07-train-review-folder-plan/` and count the `started` labels.

### Gaps
- The false-reason bug is described as "not fixed": the train's files are locked, and Jackson said "no git right now ... im not committing any of this slop until its cleaned up and actually functional" (handover 0340, "Added 04:00").

## 4. Where does the "minimal review loop" code live? List its files.

### Takeaway
It lives outside git, in the session workspace under `SF/subagents/`, not in Battery's `tools/` or `.claude/skills/`. The plan says it will be installed "the one way he ruled" (real files in battery-harness `.claude/skills/`, linked into `~/.claude`) only after the proof run passes.

### Cited Findings
Search: `grep -ril "minimal loop\|minimal review loop"` over B and SF (excluding the large `his-words-all` files) returned: `B/AGENTS.md`; and in SF: `subagents/10-build-answer-key-scorer/test_score_review.py` and `tasks/brief.md`; `subagents/09-retro-review-train-build/restart-red-team.md`; `subagents/15-build-meaning-check/test_receipts.py`; `memory/jackson-answers-record.md`; `plans/minimal-loop-plan.md`; `handoff/HANDOVER-2026-11-10-0340.md`; `workspace/research/2026-11-10-what-does-anthropic-s-official-guidance-/record.md`; `subagents/11-build-loop-find-check/test_loop.js`; `plans/bootstrap-exception-wording.md`. Plan: `SF/plans/minimal-loop-plan.md` (50,796 bytes, last changed Nov 10 07:55; it records its own drafts and Jackson's answers).
What the loop is (plan, "Piece 1 / 2 / 1b / 3 in detail"): a small find-and-check script (`loop.js`: one finder helper per target file, then one checker per file-and-line group) plus an answer-key scorer, plus a "meaning check" so a finding that only contains the right words does not get false credit. Files (all under `SF/subagents/`):
- Piece 1, answer key and scorer, folder `10-build-answer-key-scorer/`: `answer-key.json`, `score_review.py` (15,068 bytes), `test_score_review.py` (42,137), `fault-descriptions.md`, `progress.md` (the ledger of rulings and rounds), `1b/`.
- Piece 2, folder `11-build-loop-find-check/`: `loop.js` (9,698 bytes, a Workflow-tool script), `test_loop.js`.
- Piece 1b, folder `15-build-meaning-check/`: `meaning.js` (5,631, changed 07:17 to effort high and reason-before-verdict), `receipts.py`, `test_meaning.js`, `test_receipts.py`. Steadiness test: `16-steadiness-test/`.
- Piece 3, the proof run, folder `17-proof-run/`: `build_args.py`, `check_set.py`, `check_repeats.py`, `calibration_page.py`, `test_calibration_page.py`, `frozen-shas.txt`, `cost-notes.md`, reference-run and `t1-*` trial-1 result files. Smoke run (set 3 only): `12-proof-run/smoke-set3-*`.
- Practice sets the loop runs on: `B/.claude/skills/jx-audit-tree-shake/tests/targets/` (`known-pass`, `known-fail`, `known-fail-writing`, and the `*-contract` folders).
- Receipts in `J/checks/`: for example `2026-11-10-p3a-meaning-review.md` (PASS), `2026-11-10-p3b-steadiness-receipt.md` (PASS), `2026-11-10-p3c-reference-wording-review.md` (PASS), `2026-11-10-p3d-calibration-page-review.md`, `2026-11-10-1b-5-steadiness-receipt.md`, `2026-11-10-piece3-draft4-review-r3.md`.
- Latest status from `plans/minimal-loop-plan.md` and `subagents/10-build-answer-key-scorer/progress.md` (final entries): pieces 1, 1b, 2 built and reviewed; smoke run on set 3 found a false credit (a finding matched the words "error rate" but was about a different problem) and a double report (one fault on two lines), which led to piece 1b; stage A, B, C passed (stage C: reference results for sets 2 and 3 each "PASS exit 0"); stage D (Jackson marking 9 verdicts) failed to produce marks: Jackson wrote "This test example just sucks. It makes no sense."; then he chose "Run it now (Recommended)" on a question "Run the proof now as the MVP, without your verdict check?"; trial 1 started. Tokens spent that session: 2,316,556 (progress.md).
- Trial 1 files exist: `17-proof-run/t1-known-pass-result.json` (complete true, 2 kept findings, 6 helpers, 474,225 tokens), `t1-known-fail-result.json` (1 kept finding at `slugify.js` line 7 about untrimmed dashes, 4 helpers, 307,220 tokens), `t1-known-fail-writing-result.json` (2 kept findings, lines 16 and 15, 3 helpers, 226,026 tokens). No `t1-*-score.txt`, `t1-*-meaning.json` or `proof-*` receipt exists in those folders (listing at the time).

### Inferences
- I did not score trial 1. By the plan's own text ("Set 1 ... any finding fails it"; piece 1 plan: "Set 1: no items; any finding fails it"), the saved set-1 result with 2 kept findings would FAIL set 1 if scored as is. This is a reading of the plan text, not a run. Fix: run `python3 -I score_review.py answer-key.json known-pass t1-known-pass-result.json` in a scratch copy, or wait for the session that owns trial 1 to report.
- Whether the owning session is still running: UNCHECKED. A `ps aux | grep -E "loop.js|workflow|score_review"` returned nothing, and the newest file is 07:57 against a 16:42 clock. Fix: ask Jackson, or check the answers record tail (`SF/memory/jackson-answers-record.md`).

### Gaps
- The `workspace/research/2026-11-10-what-does-anthropic-s-official-guidance-/record.md` file was not opened.

## 5. Which review-workflow files are not saved in git?

### Takeaway
Essentially all of them. Branch `chore/setup-supermatt-10x` has 3 commits, none containing the train. 73 entries show in `git status --short`: 3 modified (` M`) and 70 untracked (`??`). The minimal loop is not in any git repo at all.

### Cited Findings
Commands, run from B:
- `git branch --show-current` printed `chore/setup-supermatt-10x`.
- `git log --oneline -10` printed exactly three lines: `199f636 fix(skills): push feature branch, route tickets through implement and ship-pr, gate merge on verification, add licences`; `cfa66ee chore(skills): add edited 10x and supermatt skill copies, supermatt setup docs, agent instructions`; `7b8f161 first commit`.
- `git status --short | cut -c1-2 | sort | uniq -c` printed `3  M` and `70 ??`.
- `git status --short | head -60` and its remainder (lines 60 onward) show the modified files: ` M AGENTS.md`, ` M README.md`, ` M docs/agents/issue-tracker.md`. `git diff --stat` tail: `3 files changed, 119 insertions(+), 3 deletions(-)` with `AGENTS.md | 118 +++++...`.
- Untracked and belonging to the train (all appear as `??`): `.claude/skills/bat-code-review-workflow/`, `.claude/skills/jx-audit-tree-shake/`, `.claude/agents/`, `tools/` (so `bat_train.py`, `train_ledger.py`, `train_watcher.py`, `gate_reviews.py`, `run_train_tests.py`, `train_waits.json`, all `test_*.py`), `docs/specs/` (this spec folder including `state.md`), `docs/adr/`, `GLOSSARY.md`, `checks/`, `memory/`, `workspace/`. Also untracked are the copied Addy Osmani skills (many `.claude/skills/<name>/` entries show as `??`), `jx-*` skills, `.claude/workflows/`, `.claude/handoffs/`, `.claude/references/`, `.enola/`, `.harnesskit/`, `Archive.zip`, `.claude.zip`. `git ls-files tools` and `git ls-files docs/specs` printed nothing (no tracked files there).
- `.claude/settings.local.json` is listed in `B/.gitignore` (`cat .gitignore | head -20` printed that line), so it is intentionally not tracked.
- The run log `J/checks/train-ledger.jsonl` (2,195,381 bytes, last change Nov 10 02:56) and J/checks receipts are in `J`, which is not a git repository (environment note: "Is a git repository: false"). The minimal-loop code in `SF/` is likewise outside git (handover 0340: "SF and the workspace are not in git; B is git").
- Jackson on committing (`SF/handoff/HANDOVER-2026-11-10-0340.md`, "Added 04:00"): "no git right now. im not committing any of this slop until its cleaned up and actually functional". Every git write needs his yes per command (AGENTS.md rule "Git writes wait for Jackson's yes").

### Inferences
- I did not run `git show` on the three commits; my statement that none contain the train rests on `git ls-files tools docs/specs` being empty and on the commit subjects (skills setup, agent instructions).

### Gaps
- None for this question.

## 6. Which scripts exist for the train, what does each do, and do their tests pass today?

### Takeaway
Five scripts plus a waits file. In plain words: `bat_train.py` routes the stations, `train_ledger.py` keeps the run log and Jackson's approval, `train_watcher.py` watches helpers, `gate_reviews.py` is a not-yet-switched-on guard, `run_train_tests.py` runs all test files. The five test files I ran pass: 64, 164, 119, 10 tests and one script printing OK. Count of tests and the one extra pass depend on running from a scratch folder named like the real path.

### Cited Findings
Descriptions come from each file's opening text and function names in `B/tools/`.
- `bat_train.py` (28,861 bytes, Nov 7 03:34): "Glue for bat-code-review-workflow: after each station, record it in the run log and say which station is next." Commands `after-review`, `after-copilot`, `fingerprint`, `copilot-findings`; prints `NEXT: ...` or `BLOCKED: ...` and exits 0 or 1.
- `train_ledger.py` (94,997 bytes, Nov 7 04:40): "The run ledger of the code-review train ... one line per station, helper, Copilot run, Glean run and approval, all under one train run id". The log is one JSON line each in `J/checks/train-ledger.jsonl` (override env `TRAIN_LEDGER`), with a file lock. Commands include `new-run`, `record`, `approve`, `trace`, `close`, `resume`, `work-open`, `work-status`, `work-amend`, `work-complete`, `copy-back`, `waits`.
- `train_watcher.py` (35,668 bytes, Nov 8 21:19): "The watcher: a hook script that catches helpers going wrong". Blocks a looping helper (same call 3 times), waste (over 40 calls), drift (a file path outside allowed folders), writes to the train's own locked files, and checks before and after every Bash call that no locked file changed.
- `gate_reviews.py` (5,283 bytes, Nov 8 21:18): "Gate 1": no helper may be started on a file Claude changed this session until a test or prototype has run after the change. Hook on `PreToolUse` for `Agent`. `state.md`: "NOT switched on (needs his yes)"; Jackson wants it fixed so it tests that work passes, not just runs (open item 2).
- `run_train_tests.py` (3,677 bytes, Nov 8 21:10): runs 11 suites one after another (`test_train_ledger.py`, `test_train_watcher.py`, `test_bat_train.py`, `test_harvest_his_words.py`, `test_copilot_check.py`, `test_run_train_tests.py`, `test_skill_sheet.py`, `test_gate_reviews.py`, and node suites `workflow.test.js`, `skill.test.js`, `harness.test.js`); prints PASS or FAIL per file, exits 0 only if all pass; a stuck file times out at 120 seconds.
- `train_waits.json` (Nov 7 04:43): the measured wait limits (`runner_wait_seconds` 1, `move_wait_seconds` 2.25) from the RFC 6298 timing method ("RFC 6298, real data"). Not a script.
- Other tools in `B/tools/` outside your list: `copilot_check.py`, `harvest_his_words.py`, `check_named_skills.py`, `judge_one_reason.py`, `remind_one_reason.py`, `check_merge.py`, `check_commands_run.py`.

Test runs (each from `python3 -I`, scratch copy, `tail`):
- `cd .../scratchpad/B/tools && python3 -I test_bat_train.py 2>&1 | tail -8` ended `Ran 64 tests in 18.474s` / `OK`.
- `python3 -I test_train_ledger.py 2>&1 | tail -8` ended `Ran 164 tests in 77.779s` / `OK`.
- `python3 -I test_gate_reviews.py 2>&1 | tail -8` ended `Ran 10 tests in 1.119s` / `OK`.
- `python3 -I test_run_train_tests.py 2>&1 | tail -15` ended with a single line `OK` (it prints no count).
- `python3 -I test_train_watcher.py` run in `.../scratchpad/B/tools`: `Ran 119 tests in 23.382s` / `FAILED (failures=1)`: `test_default_paths_live_under_the_workspace_checks_folder` expected the ledger path to end `/jackson-richards/checks/train-ledger.jsonl` and got `/private/tmp/.../checks/train-ledger.jsonl`. That is caused by where I put the copy, not by the code. Rerun in `.../scratchpad/jackson-richards/pv-arichards/battery-harness/tools`: `Ran 119 tests in 22.260s` / `OK`.
- pytest form requested (`python3 -m pytest ...`): not possible, pytest not installed.
- Earlier receipt (not re-run by me): `J/checks/2026-11-09-train-tests-postcompact.txt` lists all 11 suites PASS, `workflow.test.js | all passed (201)`, `ok`, `exit=0`. The handover 0340 states the same at 03:40 on Nov 10.
- Minimal-loop tests (scratch copies, with `10-build-answer-key-scorer`, `11-...`, `15-...` and `12-proof-run/` folders kept under their real names because tests read sibling fixtures): `python3 -I test_score_review.py` `Ran 83 tests` / `OK`; `python3 -I test_receipts.py` `Ran 26 tests` / `OK`; `node test_meaning.js` `27/27 passed`; `node test_loop.js` `24/24 passed`. A first attempt with renamed folders failed (missing fixture paths); that was my copy, fixed by using the real names.

### Inferences
- "The full test set passes today" for criterion 2: the five Python files I ran pass. I did not run the three node suites or the other three Python suites, so I cannot say the 11-suite runner passes today; the latest evidence is the Nov 9 and Nov 10 03:40 receipts.
- Important: all tests pass, but the train still cannot finish a real run (Q3). Passing tests show the wiring works with stand-in data; the handover itself says of piece 2 "only been run with stand-in helpers" until the smoke and proof runs.

### Gaps
- The scorer's real behaviour on trial 1 (Q4) is untested by me.

## Questions this research cannot settle (for the report writer to pass on)
- Is the session that started trial 1 still running, and has it scored the three results? (No score, meaning or receipt files existed at listing time.)
- `state.md` is stale against the minimal-loop restart. Does Jackson want it updated, or is the minimal-loop plan now the single record?
- `spec.md` still lists the dropped Glean module and `open-choices.md` lists 28 choices as still open (its own "Count"); those older choices were never closed in `state.md` (item 8, "Backlog: 28 older choices").
