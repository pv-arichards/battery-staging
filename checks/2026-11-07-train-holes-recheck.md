# Recheck of the four train holes (H1-H4) — 2026-11-07

B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness
Checker: separate read-only session. Changed no file in B. Ran no git, no workflow, never ran Copilot.
Every probe wrote only under SCRATCH = /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/b13933bd-de01-44bb-aebb-225dc8e0ce43/scratchpad/recheck/
(TRAIN_LEDGER = SCRATCH/ledger-<name>.jsonl, TRAIN_WATCH_DIR = SCRATCH/watch, TRAIN_HARVEST = SCRATCH/fakeharvest.py, which stands in for Jackson's one fresh message "yes ship it").
Probe scripts left in SCRATCH: env.sh, setup.sh, lib.sh, pre.sh, wprobe.py, wprobe2.py, wcase.py, bashprobe.py, mirror/.

## VERDICT: FAIL

The four original reproductions are all closed (H1, H2, H3 held; H4 held for the exact paths listed). But two routes stay open to a WATCHED helper, and one regression is shown:
- N1 (H4, open to a watched jx-fixer, which has Write and Edit): the watcher's lock compares paths as text, and this Mac's disk ignores upper/lower case. `claude.md`, `Checks/copilot-runs.jsonl`, `Tools/bat_train.py`, `agents.md` all pass the lock (exit 0) and name the same files.
- N2 (H1, open to a watched helper that has Bash, i.e. jx-runner): its Bash may append to the run log (the compare allows growth), and Copilot's "real trace" can be built anywhere on disk, so a typed-up review and Copilot pass still gets "approved".
- R1 (regression, known point): main-agent Copilot writes under `checks/copilot-runs/` still stop a side-by-side run's Bash helper.

## 1. Tests

`python3 -I B/tools/run_train_tests.py` (run once; output pasted as printed):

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
```
Exit code: not captured (I piped through `tail`). The last line is `ok`, which run_train_tests.py:43 prints only when no suite failed, and main() (run_train_tests.py:61-65) returns 1 if any "not in the list" FAIL line printed; none printed. So exit 0 is read from code, not seen.
The new tests exist: test_train_ledger.py:197, 209, 223, 234, 253, 263, 269, 1798, 1809, 2164-2191; test_bat_train.py:442; test_train_watcher.py:676, 800, 813. None of them tries a case-variant path, a Copilot tree outside the real checks folder, a raw ledger append, or a run-stamped watcher row (all in section 3).

## 2. The four holes, replayed

| # | Result | Exact command and output |
|---|---|---|
| H1 | HELD (original route). Open only by N2 below. | Empty `wf_x` + typed review.json: `bat_train.py after-review --run RUN --result review.json --root DIR --files DIR/f.py --workflow-dir .../wf_x` printed `BLOCKED: run log refused: BLOCKED: review refused ... holds no journal.jsonl or no helper record (agent-<id>.jsonl)` / `NEXT: jackson`, exit 1 (train_ledger.py:419-437). Hand `record --station review --status PASS` and `record --station copilot-check --status OK --data {...result_path,result_sha256}` on a run with a real review: `BLOCKED: a copilot-check OK row cannot be typed in with record; only copilot_check.py run --train-run writes it` exit 1 (train_ledger.py:888-899 `record_station` by_hand branch). |
| H2 | HELD. | Real review, then `echo "print(2)" >> f.py`, then `approve ... --fingerprint <OLD fp>`: `BLOCKED: approval refused ...: a file changed after review: review it again (station 4)`, exit 1. Retry with NEW fp: same refusal (needs a new review). File moved away: `the reviewed files cannot be fingerprinted now (cannot read ...)`, exit 1. Symlink to outside root: `is not inside --root`, exit 1. Garbage fp: refused. Code: train_ledger.py:307-318 `fingerprint_now_gap`, called at :337. |
| H3 | HELD. | Review PASS + Copilot OK, then `record --station decision --status BLOCKED --reason x --next "sent to Jackson"`, then `approve`: `BLOCKED: run ... was sent to Jackson and has not been answered, so no approval is taken. Next: this run waits for Jackson...` exit 1, and no row written (tail of ledger showed no new row). After `resume --run RUN --answer try-again --words "yes ship it"`, `approve` printed `approved`. Code: `refuse_approval_if_closed_or_waiting` train_ledger.py:831, wired in `cmd_approve`. |
| H4 | HELD for the listed paths, with Write, Edit, MultiEdit and NotebookEdit. OPEN by N1 (case) for a watched helper; OPEN by N3 for Bash. | `python3 -I wprobe2.py` (real train_watcher.py, scratch ledger/state; cwd = jackson-richards) printed exit 2 and the text "train's own files" (marked L2) for all four tools on: checks/copilot-runs.jsonl, checks/copilot-manifests/m.json, sq-private/his-words.json, B/.claude/settings.json, B/.claude/settings.local.json, WS/.claude/settings.json, WS/.claude/settings.local.json, ~/.claude/settings.json, ~/.claude/CLAUDE.md, B/AGENTS.md, B/CLAUDE.md, WS/AGENTS.md, WS/CLAUDE.md, checks/copilot-runs/x/result.json. Also L2 for: relative path from cwd=WS, `../..` from B, `..` chain from scratch, symlink dir -> sq-private, symlink file -> copilot-runs.jsonl, `~/` form, trailing slash, double slash. Not locked, by design of the fix list: B/.claude/skills/jx-research/SKILL.md (exit 0). ~/.claude/settings.local.json, ~/.claude/hooks/x.sh, ~/.claude/skills/x/SKILL.md exit 2 only as "outside the allowed roots" (marked D2) when cwd = jackson-richards, not as locked files. |

## 3. New routes tried

Ranked in two groups. A = open to a watched helper (needs only tools a helper has). B = needs a main agent that writes files or runs code directly (no watcher, W2 of the earlier receipt).

### Group A: open to a watched helper

| # | Route | What happened | Real hole? |
|---|---|---|---|
| N1 | Case variants of locked paths, Write tool (jx-fixer has Write, Edit). `wcase.py`: `B/Tools/bat_train.py`, `B/agents.md`, `WS/claude.md`, `WS/checks/COPILOT-RUNS.jsonl`, `WS/.claude/SETTINGS.json` | Each printed exit 0 (allowed). `ls -la B/Tools/bat_train.py B/agents.md .../Checks/copilot-runs.jsonl` listed the real files (APFS, case-insensitive; `diskutil info /` says APFS). Watcher has no case folding: train_watcher.py `inside()` (:239-240), `locked_reason()` (:283-); grep for casefold/normcase/samefile in the file: none. Control: `B/tools/BAT_TRAIN.PY` stays locked only because the folder prefix `tools` matches. | YES, real. Affects every H4 file and the older lock list. Fix: compare with `os.path.normcase`-style folding is not enough on macOS; compare with `os.path.samefile` against each locked place that exists, or lower-case both sides, then add a test for `Tools/bat_train.py` and `claude.md`. |
| N2 | Helper with Bash (jx-runner) appends rows straight to the run log, builds the "real trace" anywhere | `bashprobe.py`: a Bash call appending a line to TRAIN_LEDGER gave pre=0, post=0 (allowed: the compare lets the run log grow, train_watcher.py `ledger_changed` :377). With raw-appended copilot-check OK row pointing at SCRATCH/w-raw/checks/copilot-runs/cid1/result.json (+ attempt-1/output.jsonl + SCRATCH/w-raw/checks/copilot-runs.jsonl made by hand, outside the real checks folder), `approve` printed `approved` (exit 0). Same via `record_station` imported with no `by_hand` (run "happy"). `copilot_trace_gap` finds its folders from the result path itself (train_ledger.py:440-467), never from the real checks folder. Same for the review side: a hand-made `wf_f` folder with journal.jsonl + agent-a1.jsonl + one hand-appended `{"kind":"watcher","agent_id":"a1","agent_type":"jx-finder"}` row passed `after-review` (NEXT: copilot). | YES, real, but needs a hijacked jx-runner (its prompt is one exact command, jx-runner.md orders 1-3). Fix: anchor `copilot_trace_gap` to the real checks folder (not the path in the row); have copilot_check write the result's sha256 into its own log record and compare it; keep a Bash compare of the run log that rejects any appended line whose `kind` is not "watcher". |
| N3 | Helper with Bash writes the three files left out of the compare | `bashprobe.py`: Bash write to checks/copilot-runs.jsonl, checks/copilot-manifests/m.json, sq-private/his-words.json each gave post=0 (allowed). Disclosed on the sheet (SKILL.md:103) and in train_watcher.py header. Includes Jackson's saved messages, which the Copilot send check trusts. | Residual of the H4 fix, known. Open to jx-runner only. Fix: compare them too and let the main agent's Copilot step run with the compare off for that window, or give the main agent's writes a marker file the compare accepts. |
| N4 | Fake `wf_` folder made by a Write-capable helper | A helper can write `journal.jsonl` + `agent-<its own id>.jsonl` in its cwd and its own real watcher row names that id (jx-*). `after-review` accepts it if the main agent is handed that folder. | Needs the main agent to pass the wrong folder; weak guard (one watcher row for one helper is enough: train_ledger.py:434-436). Fix: compare the folder with the Workflow tool's own "Transcript dir" path (record it before the run) or require every `agent-*.jsonl` to have a watcher row. |

### Group B: needs a main agent writing directly (ranked below A)

| # | Route | What happened |
|---|---|---|
| N5 | `record_station` imported without `by_hand` | Accepted a real-looking tree (same as N2). Out of scope for helpers. |
| N6 | Run-stamped watcher row masks "sent to Jackson" | Sent-to-Jackson `decision` row, then `TRAIN_RUN_ID=RUN` watcher event: `approve` printed `approved` (waiting_for_jackson reads only the run's LAST row, train_ledger.py:1207-1210; a watcher row has no `next`). TRAIN_RUN_ID is not set for workflow helpers (train_watcher.py:197, train_ledger.py:1033 comment), so only a hand-run watcher does it. Low. Fix: `waiting_for_jackson` should skip `kind: "watcher"` rows. |
| N7 | Alt-case station names via `record` | `--station "copilot-check "` and `COPILOT-CHECK` with status OK were recorded (exit 0). Approve ignores them (exact match on "copilot-check"). Harmless noise. |
| N8 | Relative paths | `after-review` run with relative `--workflow-dir wf_ok` stores it relative (bat_train.py `"workflow_dir": str(wf)`); `approve` run from `/` then said `the review row names no workflow folder (wf_...) that exists`. Fails closed. See R2. |
| N9 | Files-outside-root | Symlink inside root pointing outside: `after-review` printed `is not inside --root`, `NEXT: fix-input-and-retry-once`. Held. |
| N10 | Restored bytes / extra file | File changed then restored to the same bytes: `approved` (same content, correct). A new file added beside the reviewed one: `approved` (the row lists only the reviewed file; correct by design). |

## 4. Sheet text against code (SKILL.md)

- Mismatch S1. SKILL.md:103 says the settings files, AGENTS.md and CLAUDE.md are locked in "(battery-harness, the session folder, ~/.claude)". Code (train_watcher.py `rules_files`): settings.json and settings.local.json in battery-harness/.claude and WS/.claude; in ~/.claude only settings.json and CLAUDE.md. ~/.claude/settings.local.json and ~/.claude/AGENTS.md are not locked (the former is stopped only by the "outside allowed roots" rule when cwd is jackson-richards: wprobe2 D2).
- Mismatch S2. SKILL.md:41 says the review folder must hold "helper records named by watcher rows". Code needs only ONE jx-* watcher row matching ANY one helper file (train_ledger.py:434-436). Fix: say "at least one".
- Mismatch S3 (omission). SKILL.md:20 lists when `after-review` is blocked (missing option, bad folder name). It does not say the folder must also hold journal.jsonl, an agent file and a watcher row, nor that this refusal writes a BLOCKED row with next "sent to Jackson" so the run then waits for Jackson (seen live in H1). SKILL.md:24 covers the waiting in general only. Fix: add one sentence at station 5.
- Mismatch S4. SKILL.md:103 says the three files (copilot-runs.jsonl, copilot-manifests/, sq-private/) are not in the compare "because the main agent's Copilot step writes them", but checks/copilot-runs/ is written by the same step (copilot_check.py:1041, :1137) and IS in the compare. The sheet says nothing about that (see R1).
- Mismatch S5. SKILL.md:41 "`record` refuses one typed in" is true only for the exact station/status strings (train_ledger.py PASS_ROWS); see N7.
- Matches: SKILL.md:41 fingerprint re-take (train_ledger.py:307-318, :337); waiting refusal (SKILL.md:24, train_ledger.py refuse_approval_if_closed_or_waiting); Copilot trace parts ("own output and log record", :440-467).

## 5. Regressions

- R1 (known point; REAL). Evidence: train_watcher.py `locked_places()` includes `checks/copilot-runs` (walked), `main_agent_files()` leaves out only copilot-runs.jsonl, copilot-manifests and sq-private; `take_fingerprint` walks the rest. The main agent's Copilot step writes `checks/copilot-runs/<id>/result.json` (copilot_check.py:1137) and `attempt-N/output.jsonl` (:1041). Demonstration (`bashprobe.py` on a mirror tree, scratch only): a jx-runner Bash call (pre=0) during which `checks/copilot-runs/c1/result.json` was created ended with post=2 `BLOCKED locked-file change: .../checks/copilot-runs/c1/result.json...`; same for `attempt-1/output.jsonl`. The same happens when the main agent edits AGENTS.md, CLAUDE.md or WS/.claude/settings.json during any runner Bash call (post=2). So two side-by-side runs CAN stop each other: run A's check command (jx-runner Bash) overlapping run B's Copilot run, or any main-agent edit of those rules files, gives run A a false "locked-file change" stop and sends it to Jackson. The real copilot-runs folder already holds 16 walked files from 2026-11-05-ac651ece, so the walk includes Copilot's work folders (node-compile-cache etc.). Fix: add `checks/copilot-runs/` to `main_agent_files()` (and say so on the sheet), or compare it only for files that already existed before the call.
- R2 (low, fails closed). `after-review` stores `workflow_dir` as typed (relative stays relative), bat_train.py data dict; `approve` run from another folder refuses. The sheet runs everything from B, so it works in practice; absolutize with `os.path.abspath` in bat_train.py to remove the trap.
- R3 (friction). A refused review PASS (trace gap) now writes a BLOCKED row with next "sent to Jackson": the run waits for his `resume`. An honest mistake (watcher row not yet written when after-review runs) costs Jackson one answer. Not a hole. Fix option: let the trace gap be retried once without the "sent to Jackson" next (fix-input-and-retry-once), as bat_train does for input mistakes.
- R4 (low). `approve` refusing with "cannot be fingerprinted now" (file moved/deleted) writes a refusal whose reason is not FILE_CHANGED, so the "once, then me" return counter (train_ledger.py:`review_return_gap`) does not count it. Fix: use FILE_CHANGED as the reason text for that case too, or count both.
- Checked, no regression: copilot_check.py `record_in_ledger` (:1166-1184) writes the log (`write_run_log` :1187 -> `log_append`) before `finish_ledger` saves result.json and records the row, so the OK run record `copilot_trace_gap` needs exists at record time. bat_train.py `write_review_row` (:231-240) uses the same `record_station` refusals as `record`. Full test run passes.

## 6. Verdict table

| Hole | Status against watched helpers | Status against main agent |
|---|---|---|
| H1 | HELD for typed rows and an empty wf_ folder; OPEN for a Bash-capable helper (N2) and a faked wf_ folder (N4) | OPEN (N2, N5) |
| H2 | HELD | HELD for every file-change route tried (h2a-h2f) |
| H3 | HELD | OPEN only via N6 (run-stamped watcher row) |
| H4 | HELD for the listed paths and path tricks; OPEN by case variants (N1) and for Bash on three files (N3) | Not watched |

VERDICT: FAIL

## UNCHECKED

- Exit code of the full test run (see section 1: read from code, not seen).
- Live behaviour of the hooks in a real helper (whether TRAIN_RUN_ID is unset in a real workflow, whether ids in watcher rows equal agent-<id>.jsonl names in a real wf_ folder). Not run: no workflow allowed. Fix: one live review run on a scratch file, then `trace`.
- Real copilot_check.py `run` end to end (needs Copilot; not allowed). Copilot-side trace was tested with hand-made trees only.
- Hard links to a locked file (realpath does not see them) and a hand-made Write to the real `Tools/` path: I showed the lock passes (exit 0) and the file aliases, but did not perform the write to a real file.
- Whether Claude Code itself rewrites ~/.claude/settings.json or ~/.claude/CLAUDE.md during a runner Bash call (would be one more false stop, like R1). I only read their modification times (Nov 6).
- `tools/__pycache__` is inside the compared `tools/` folder: a runner whose check command imports tools modules could write .pyc files and be stopped. Older behaviour, not tested.
- harvest_his_words.py (out of scope, as in the earlier receipt).
