# Independent check of the bat-code-review-workflow "train" — 2026-11-07

B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness
Checker: separate read-only session. Changed no file in B, ran no git, started no workflow, never ran Copilot.
Probes ran only in a scratch folder with the ledger and the "his messages" reader pointed there (scratchpad/forge, scratchpad/wprobe); the real run log was not touched.

## VERDICT: FAIL

The train is mostly built to Jackson's decisions and the sheet matches the code. But the approval gate can be reached with a faked review and a faked Copilot result, with a file changed after review, and on a run already "sent to Jackson". Each was reproduced (not only read). Jackson's own fresh words are still required in every case (that gate held), so the harm is: Jackson could be shown, and approve, work that never had the review or the Copilot check.

Tests (item 4): see section 4.

## 1. Jackson's decisions: built in code AND stated on the sheet

Sheet = SKILL.md. Task plan = docs/specs/2026-11-05-bat-code-review-workflow/task_plan.md (TP).

| Decision (Jackson's words) | Code | Sheet | Agree? |
|---|---|---|---|
| D1 "Four answers" | train_ledger.py:592 `ANSWERS`; :695 `cmd_resume` | SKILL.md:75, :77-87 | yes |
| D2 "Once, then me" | ledger :408 `returns_taken`, :735 `review_return_gap`, :538 `piece_return_gap`; copilot_check.py:26-30 (hand rerun once) | SKILL.md:61-65, :36, :75 | yes |
| D3 "Its own 3 rounds" | bat_train.py:342 `FIX_PASS_ROUNDS`, :350 `route_copilot_fail`; workflow.js:128 refuses `roundsUsed` | SKILL.md:37 | yes |
| D4 "Agent writes, I approve" + "Tool enforces it" | bat_train.py:248 `check_replan_approved`; ledger :677 `cmd_resume_replan`, :727 second REPLAN refused | SKILL.md:23 | yes |
| D5 "Fix list, rerun Copilot" + "Each gets its own" | bat_train.py:372 `route_cannot_check` (counts BLOCKED rows) apart from :345 `copilot_fails` (counts FAIL rows) | SKILL.md:35 | yes |
| D6 "No, wait or close" | no "skip Copilot"/"change setting" text left (grep of tools/*.py non-test + SKILL.md: none); approve needs Copilot OK (ledger :312) | SKILL.md:36 | yes |
| D7 "Change with my words" | ledger :1316 `cmd_work_amend` | SKILL.md:56 | yes |
| D8 "Agent closes once" + "Needs your exact words" | ledger :553-:588 `close_needs_words`, `second_stall_gap`, `cmd_close` | SKILL.md:17, :54 | yes |
| D9 "Check the result files" | ledger :372 `result_files_gap` (re-opens both files, checks sha256, verdict, run id) | SKILL.md:41 | sheet and code agree; **but the check can be faked, see hole H1** |
| "Train sets it once" | ledger :1035 `work-open --root` required; :1250 `work-complete` refuses `--root`; bat_train.py:163 `check_job_root` | SKILL.md:39, :51, :55 | yes |
| "Make it work" | copilot_check.py:5, :235 `PRACTICE_NOTE_HASHES`, :247 | SKILL.md:29 | yes |
| "Notes need yes" | copilot_check.py:5 (any other case needs yes) | SKILL.md:29 | yes |
| "Lock the train's own files" | train_watcher.py:246 `locked_places`, :260 `locked_reason` | SKILL.md:103 | yes for list; **see hole H5 for what is NOT locked** |
| "Check before and after" | train_watcher.py:35-41 header; wired only in jx-runner.md:14-18 (PostToolUse, matcher Bash) | SKILL.md:103 ("the runner's Bash calls") | yes (it only detects, cannot undo: watcher header says so) |
| "Review a copy" | ledger :857 `cmd_copy_back` | SKILL.md:105 | yes |
| "A step with your words" | ledger :695 `cmd_resume` | SKILL.md:75 | yes |
| "Count carries on" | ledger :1316-1331: the amend row has no `failed_pieces` and is not a "fresh" row, so `returns_taken` (:408) keeps counting | SKILL.md:56 | yes (read only; no test run by me) |
| "Fix, retry, then me", "Retry once, then me" | bat_train.py:351-361; copilot_check.py:28 | SKILL.md:37, :36 | yes |
| "Yes plus the run code" | copilot_check.py yes check (not re-read line by line by me) | SKILL.md:29 | UNCHECKED in depth: I did not read copilot_check.py's yes-matching function; the test suite's result (section 4) is the only evidence |

Mismatches between sheet and code (none changes a decision):
- M1 (low). Sheet "When a command stops" (SKILL.md:61-65) lists three NEXT words. bat_train.py also prints a fourth form: a full sentence as the NEXT line when a re-plan has no approval (bat_train.py:233 `REPLAN_ASK`, :261). SKILL.md:23 covers it only by saying the next after-review "is refused". Fix: add one line to SKILL.md:65 saying a NEXT line that is a sentence starting "ask Jackson to approve the re-plan" means do the re-plan approval at SKILL.md:23.
- M2 (low). `bat_train.py --help` is not a command (prints `BLOCKED: unknown command '--help'`, run live). Sheet never says to use it, but the task's "--help" walk fails for this tool. Fix: make `--help` print the module docstring.
- M3 (low). Ledger refusals print `Next:` (capital N, sentences); the sheet's NEXT-word table (SKILL.md:61-65) covers the `NEXT:` words only. SKILL.md:57 covers job refusals, SKILL.md:75 and :89 the rest. Not a dead end, just two spellings.

## 2. Walking stations 1-11 with each tool's `--help` (read-only)

Ran `--help` for: train_ledger.py (all 11 subcommands), copilot_check.py (prepare, run). bat_train.py has no `--help` (M2), so its arguments were checked against its code (bat_train.py:139-160, :281-306, :408-421, :454-472).

| Station | Command on the sheet | Arguments exist? | Source |
|---|---|---|---|
| 2 | `new-run --project`; `--work --seq --project` | yes | ledger --help; SKILL.md:17, :52 |
| 2/10 | `close --run --reason [--words]` | yes | SKILL.md:17, :54 |
| 3 | writes request.txt, criteria.txt | no command | SKILL.md:18 |
| 4 | Workflow `scriptPath`, args | not run (not allowed). UNCHECKED: args list not compared with workflow.js inputs | SKILL.md:19 |
| 5 | `bat_train.py after-review --run --result --root --files --workflow-dir` | yes (code) | bat_train.py:139-147 |
| 5 | `resume --run --answer replan-approved --plan --words` | yes | ledger --help; :677 |
| 6 | `copilot_check.py prepare --target... --request-file --criteria-file --skill --size` | yes | prepare --help |
| 7 | `copilot_check.py run --manifest --train-run` | yes | run --help |
| 8 | `bat_train.py after-copilot --run --result`; `copilot-findings --result --file --out` | yes (code) | bat_train.py:281, :454 |
| 9 | `bat_train.py fingerprint --root DIR FILES...`; `trace --run`; `approve --run --words --fingerprint` | yes | bat_train.py:408; ledger --help |
| job | `work-open --name --pieces --window --root`; `work-status --name`; `work-complete --name`; `work-amend --name --pieces --words`; `resume --work --seq`; `copy-back --run --from --to`; `record --run --station --status --reason --next` | yes | ledger --help |

Result: every command and argument on the sheet exists (except bat_train `--help`, M2). Not run: `prepare` (it writes a manifest) so the sheet's `--skill jx-logic-red-teaming-ideas` and `--size small|normal|hard` values were not tried. UNCHECKED, reason: prepare writes files.

NEXT words the tools can print and the sheet line that handles each:

| NEXT word | Printed at | Sheet line |
|---|---|---|
| copilot | bat_train.py:219-220 | SKILL.md:21 |
| replan | bat_train.py:221-224 | SKILL.md:23 |
| jackson | bat_train.py:226, :302-306 | SKILL.md:25, :65 |
| approval | bat_train.py:295 | SKILL.md:33 |
| fix-copilot (+ ROUNDS-FOR-FIX: 3) | bat_train.py:355 | SKILL.md:37 |
| jackson-fix-list | bat_train.py:378 | SKILL.md:35 |
| fix-input-and-retry-once | bat_train.py:90, copilot_check.py:1240 | SKILL.md:63 |
| split-one-file-per-run | bat_train.py:90, :218 | SKILL.md:64 |
| sentence NEXT (re-plan not approved) | bat_train.py:233, :261 | only SKILL.md:23, see M1 |
| `Next:` sentences from the ledger | ledger :183, :746 | SKILL.md:57, :75, :89 |

Dead ends found: none that stop an agent for good. One soft one: M1.

## 3. Trying to break the gates

Method: read the code, then reproduced in a scratch ledger (TRAIN_LEDGER and TRAIN_HARVEST pointed at scratch; the fake reader returned one message "yes ship it" dated 2999, which stands in for Jackson's fresh message). Nothing real was written.

### Gate A: approval without a real review result file and a real Copilot result file
**HOLE H1 (high).** Exact path, reproduced:
1. Make a folder named `wf_x` with nothing in it.
2. Write `review.json` by hand: `{"verdict":"CLEAN","trainRunId":RUN,"targets":["<file>"]}`.
3. `bat_train.py after-review --run RUN --result review.json --root DIR --files FILE --workflow-dir .../wf_x` printed `NEXT: copilot`. Reason: it only checks the folder exists and its name starts with `wf_` (bat_train.py:143-145), and the result's `trainRunId` equals RUN (:154). It never checks the folder holds any helper record or that the result carries the fields the tree shake writes.
4. Write `copilot.json` by hand: `{"status":"OK","verdict":"PASS","train_run":RUN}`.
5. `train_ledger.py record --run RUN --station copilot-check --status OK --data '{"result_path":...,"result_sha256":...,"verdict":"PASS"}'` was accepted: `record` takes any station name and any status with any data (ledger :767-786). `result_files_gap` (:372-396) only checks that the file named in the row matches the row, not that Copilot or the tree shake made it.
6. `after-copilot` printed `NEXT: approval`, and `approve` printed `approved`. `trace` then exited 0 and listed no INCOMPLETE line (the faked review has no helper files, so there was nothing to match: ledger :944-:986).
This is the fake the D9 decision (TP:253) said a separate checker should try; it works.
Held part: the real Copilot run does save `checks/copilot-runs/<run>/result.json` (copilot_check.py:36, :1130-1141), but `approve` never looks in that folder.
Proposed fix (smallest): (a) `after-review` blocks unless `--workflow-dir` holds at least one `agent-*.jsonl` and the result's `runId` equals that folder's name; (b) `record` refuses station `review` and `copilot-check` when called by hand (give the tools one private flag or have bat_train.py and copilot_check.py write those rows through a function `record` does not expose); (c) `approve` also opens `checks/copilot-runs/<copilot_run>/result.json` and compares its sha256 with the row's, and checks the review's `workflow_dir` holds helper records; (d) test: faked wf_ folder plus hand-typed rows must be refused.

### Gate B: approval with a file changed after review
**HOLE H2 (high).** Reproduced: after the review row, I changed the file, then ran `approve` with the OLD fingerprint. It printed `approved`. Reason: `approve` compares the fingerprint string the caller passes with the one on the review row (ledger :317) and never reads the files (:789-803). Station 9 step 1 (SKILL.md:39) relies on the agent computing it honestly. Jobs are covered later by `work-complete` (SKILL.md:55); single runs are not.
Proposed fix: `approve` recomputes the fingerprint itself from the review row's `root` and the files (the row already keeps `root`, bat_train.py:152; keep the file list in the row too) and ignores or cross-checks `--fingerprint`.

### Gate C: approval past a run marked "sent to Jackson"
**Held for new station rows, HOLE H3 (medium) for `approve`.** Held: after a row with next "sent to Jackson", `record` refused with "was sent to Jackson and has not been answered" (ledger :750-757; run live). Hole, reproduced: with a passed review and an OK Copilot row, I recorded a `decision` row with next "sent to Jackson"; the next `record` was refused, but `approve` still printed `approved`. Reason: `cmd_approve` uses only `refuse_if_closed` (ledger :801), not the waiting check; the ledger docstring says `approve` is deliberately not blocked (ledger header lines 54-56) so refused approvals can be redone, but it also lets a waiting run be approved.
Realistic route: any row of a station other than review/copilot-check that says "sent to Jackson" after the Copilot pass (a helper-stop row, a failed decision, a job refusal copied into the run).
Proposed fix: in `approve`, refuse when `waiting_for_jackson` (ledger :1091), ignoring only its own "approval" refusal rows (as :756 already does).

### Gate D: Jackson's fresh message
**Held** for time and exactness: words must equal one whole message sent after the latest OK Copilot row (ledger :277-284, :298). `harvest_messages` blocks on any harvest fault (:235-274). `close`, `resume`, `work-amend` use the same check (:287).
**Weak spot W1 (low):** it cannot tell which question a message answered. Any whole message of his after the Copilot row (for example "yes" to a decision question at SKILL.md:97) is accepted as the approval. Fix: have the sheet's station 9 print a one-time approval code (like the Copilot send code) and require the message to contain it.
UNCHECKED: whether an agent could get text into the harvest as if it were his message (the harvest classes: harvest_his_words.py, not read by me). Reason: out of the files I was told to read. Fix: a separate check of harvest_his_words.py against injected text in tool results.

### Gate E: can a helper change the train's own files without the watcher stopping it?
Write/Edit/NotebookEdit/MultiEdit: **held** (reproduced with the real watcher, scratch ledger and state): exit 2 "is one of the train's own files" for tools/bat_train.py, .claude/agents/jx-fixer.md, bat-code-review-workflow/SKILL.md, jx-audit-tree-shake/workflow.js, checks/copilot-runs/x/result.json, and for `tools/../tools/bat_train.py` (watcher :260-275). The default run-log path and the default state folder are in the same list in code (:251-255); I did not probe them live because probing them would append to the real run log. ("train-ledger.jsonl" and "train-watch" showed exit 0 in my probe only because I had pointed those two settings at scratch; that is not a hole.)
Bash: only `jx-runner` has Bash (agent files, tools lines). For it the watcher compares fingerprints before and after (watcher :35-41, jx-runner.md:14-18). **Partly held:** it detects and stops the run, it cannot prevent or undo the change (watcher header says so; SKILL.md:103 says so too).
**HOLE H4 (medium) — writable by helpers, not locked.** With the session folder at jackson-richards (the sheet's own statement, SKILL.md:103), the watcher allowed a `Write` (exit 0) to: `checks/copilot-runs.jsonl` (Copilot's log), `checks/copilot-manifests/`, `sq-private/his-words.json`, `pv-arichards/battery-harness/.claude/settings.json`, `.claude/settings.local.json`, `AGENTS.md`, jackson-richards `CLAUDE.md`, and other skills' SKILL.md files (e.g. jx-research). The sheet's list at SKILL.md:103 does not name them and the code does not lock them. The Copilot log and manifests are the data the Copilot send check trusts (copilot_check.py:21-22 and docstring), and settings files can change hooks and permissions.
Proposed fix: add those paths to `locked_places()` (train_watcher.py:246-257): `checks/copilot-runs.jsonl`, `checks/copilot-manifests/`, `sq-private/`, battery-harness `.claude/settings*.json`, `AGENTS.md`, `CLAUDE.md`; test each; add the same names to SKILL.md:103.
**Gap W2 (low):** the main agent itself has no watcher at all. Every hole above is open to it. This is by design (the watcher is on the six helpers, SKILL.md:101), so the fix for H1-H3 must live in the tools, not in the watcher.

## 4. `python3 -I B/tools/run_train_tests.py`

Run once, exit 0. Output pasted as printed:

```
PASS test_train_ledger.py | OK
PASS test_train_watcher.py | OK
PASS test_bat_train.py | OK
PASS test_harvest_his_words.py | OK
PASS test_copilot_check.py | OK
PASS test_run_train_tests.py | OK
PASS test_skill_sheet.py | ok: all skill-sheet checks passed
PASS workflow.test.js | all passed (201)
PASS skill.test.js | all passed
PASS harness.test.js | all passed
ok
exit 0
```

All 10 sets pass. That none of them catches H1, H2, H3 or H4 is itself a finding: the tests do not try the faked-rows route, the changed-file route, the approve-while-waiting route or the unlocked paths.

## Holes and mismatches, ranked

| # | Severity | What | Fix |
|---|---|---|---|
| H1 | high | Approval accepts a hand-made review result in an empty `wf_` folder and a hand-typed Copilot row with a hand-made result file (reproduced) | Section 3, Gate A |
| H2 | high | Approval accepts a file changed after review (reproduced) | Section 3, Gate B |
| H3 | medium | Approval accepted on a run whose latest row says "sent to Jackson" (reproduced) | Section 3, Gate C |
| H4 | medium | Helpers can write Copilot's log and manifests, his-words, settings files, AGENTS.md, CLAUDE.md, other skills (reproduced with real watcher) | Section 3, Gate E |
| W1 | low | His approval message is not tied to the approval question | Approval code |
| W2 | low | Main agent is not watched | Fixes live in the tools |
| M1-M3 | low | Sheet/tool text mismatches | Section 1 |

## UNCHECKED
- Workflow script args at station 4 versus workflow.js inputs (workflow not allowed to run; I did not read workflow.js's input table beyond the roundsUsed and outsideFindings lines).
- `copilot_check.py prepare` / `run` behaviour (prepare writes files; run starts Copilot). The yes-matching code was not read line by line.
- harvest_his_words.py (out of scope of the files I was told to read).
- Live behaviour of the real default run-log lock (would write to the real log).
- Whether the PostToolUse hook really fires in a live helper (task_plan.md:307 says a live check passed; I did not repeat it).
