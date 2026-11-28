# Independent check 2: sandbox fit analysis, draft 2 — 2026-11-08

Checker: fresh separate session, read-only except this file. No settings changed, no sandbox run, no workflow, no git write, no train tool run (only `ls`, `grep`, `sed`, `claude --version`).
S = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-05-bat-code-review-workflow/research_notes/sandbox/
FA = S/fit-analysis.md (123 lines, read in full). R1 = J/checks/2026-11-08-sandbox-fit-check.md (143 lines, read in full).
B = J/pv-arichards/battery-harness. SB = S/source-sandboxing.md, SR = S/source-settings-reference.md, SH = S/source-hooks.md, SW = S/source-workflows.md, SA = S/source-sub-agents.md, SP = S/source-permissions.md. SKILL = B/.claude/skills/bat-code-review-workflow/SKILL.md.
Code read: B/tools/train_watcher.py (all 683 lines), B/tools/run_train_tests.py (all), B/tools/test_run_train_tests.py (lines 1-30, 195-274), B/tools/bat_train.py 440-512, B/tools/train_ledger.py 970-995, 1240-1275, 1520-1592, B/tools/copilot_check.py (grep of options, harvest, his_words_path; not all 1383 lines), B/.claude/agents/jx-runner.md (all), SKILL (all 109 lines), B/.claude/skills/jx-handoff/SKILL.md:25-36.

## 1. Every finding in R1: status in draft 2

Status words: FIXED (change in FA answers it), ANSWERED (FA gives a fair reason), OPEN (not fixed or not answered), WORSE (FA's answer is itself wrong).

| R1 item | Draft 2 | Status | Evidence |
|---|---|---|---|
| W1 ".claude already protected" wrong for B/.claude | FA:25 now says only cwd and above is covered, "B/.claude ... is NOT covered"; FA:60 denies `B/.claude` whole; FA:77 "denied whole (W1/M1)" | FIXED (claim). The fix has no probe test: see N6 | SB:552 text confirmed; jx-runner.md, workflows/, skills/ all sit under B/.claude (`ls B/.claude`) |
| M1 deny B/.claude, probe test, symlinks in ~/.claude/agents, test from a B-rooted session | whole dir denied (FA:60) | PARTLY. Deny done. Probe test absent (T1-T12, FA:83-94, only probe J/checks/sandbox-probe). `~/.claude/agents/*.md` are symlinks into B/.claude/agents (`ls -la ~/.claude/agents`); the swap-the-symlink route and the B-rooted-session test are not mentioned | train_watcher.py:256-258 locks ~/.claude/agents; SB:555 says only "most of its contents" |
| M2 exclusion text does not match sheet forms (relative path, `cd`, `> copilot.json`, `VAR=`) | FA:42 item 1: absolute path, no cd, no redirect, `--out FILE`; FA:23 row now "only if the sheet's commands change form" | FIXED in intent. Three leftovers: `--out` contradicts item 2 (N2); `VAR=value` prefix not mentioned; free-text arguments (N8) | SKILL:31 is still `... > copilot.json` today; SR:1338-1342 |
| M3 excluded tools take caller-chosen write paths | FA:43 item 2: drop `waits --write`, keep `copy-back` out | WORSE. See N1 (settings include copy-back anyway), N2 (`--out` added), N3 (bat_train `--out` missed) | train_ledger.py:1558-1561, 1565; bat_train.py:480 |
| M4 permission flow for excluded commands, runner follows main's mode | FA:24 row, FA:44 item 3 (watcher block), FA:103 | ANSWERED in design, but the guard is unproven: see N4. The cost "every train call prompts in default mode" is not stated (FA:117 only asks about auto-allow) | SB:337-341 confirmed |
| M5 excludedCommands ignored if admin-required | FA:107 row, SB:335 | ANSWERED. `/Library/Application Support/ClaudeCode` does not exist (`ls`); SB:762-765 says admin-required comes from managed settings or `--settings` only | `--settings` use by the desktop app: UNCHECKED |
| M6 $TMPDIR split | FA:109 row, "hand-off files under J, never $TMPDIR" | ANSWERED | SB:256-258 confirmed |
| M7 gh TLS, git over SSH | FA:110 row | ANSWERED. Misses git commands that rewrite denied files (N9) | SB:854, 953 confirmed |
| M8 desktop app | FA:83 T1, FA:106 row, FA:38 | ANSWERED | source-desktop.md:1018, 2045 show `!` commands exist in Desktop, so FA:118 (Q3) is possible |
| M9 sq-private absent | FA:77 admits absent (`ls` says "No such file or directory", confirmed by me), T12 FA:94 | ANSWERED | `ls J/sq-private` fails |
| M10 denyWrite + allowWrite | not mentioned | OPEN, verdict-neutral (no allowWrite used) | R1 M10 |
| M11 merge/precedence | not mentioned | OPEN, verdict-neutral | R1 M11 |
| M12 auto-allow | FA:108, FA:117 Q2 | ANSWERED | SB:1092 |
| M13 harvest_his_words.py | FA:78 "run inside these tools, not on its own" | WORSE: false. See N5 | B/.claude/skills/jx-handoff/SKILL.md:31 |
| L1 verdict overreach | FA:38 now lists the guards | ANSWERED, but the guards have the holes in section 3 | |
| L2 FA:23 "yes" stated as fact | FA:23 "yes, only if the sheet's commands change form (M2)" | FIXED | |
| L3 pattern form | FA:42 | FIXED | |
| L4 unlabeled "every session below J"; "each tool enforces its own checks" | both removed; FA:116 Q1 says which sessions read J/.claude/settings.local.json "is not stated in any source read" | FIXED | |
| L5 R2 guard misaimed | FA:102 guard is T6 only | FIXED | |
| L6 T3 hit a real state file | FA:85 uses `probe-state.json` | FIXED | |
| L7 option C missing | FA:34 option C, dismissed with a reason | FIXED | |
| L8 undo backup in an absent folder | FA:123 "private backup under J (not in this tracked folder)" | PARTLY. The path is still not named. A sandboxed `cp` into J/checks or J/sq-private is denied (FA:57, 62); only the Write tool works | |
| G1 | see M1 | PARTLY | |
| G2 sheet forms, add T7b | FA:42, FA:105 row says "T10 runs the sheet's own commands" | PARTLY. T10 text (FA:92) does not say that | |
| G3 | see M3 | OPEN (N1-N3) | |
| G4 allow rules also bind the runner | not mentioned | OPEN, minor | |
| G5, G6, G7, G9 | FA:107, 94, 110, 83 | FIXED/ANSWERED | |
| G8 excluded tool must read what a sandboxed runner wrote | T8 FA:90 tests only that node runs | OPEN, minor | |
| G10 `.pyc` noise | not mentioned | OPEN, neutral: Python skips a failed pyc write silently (inf, UNCHECKED here) | |
| G11 EPERM looks like a test failure to the train | not mentioned | OPEN, minor | |
| G12 Edit/Write helpers (jx-fixer) are not sandboxed | not mentioned; FA:12 says the watcher lock cannot fix the Bash route but never says the Edit/Write route stays on the watcher lock alone | OPEN, minor. SB:42: "Read, Edit, Write ... follow permission rules instead" | |
| G13 silent typo in a sandbox key | not mentioned. T2/T3 catch a dead `checks` deny only; no test catches a dead `tools`/`.claude` deny (N6) | OPEN | |

## 2. Every file:line citation in draft 2

| FA line | Cite | Result | What the line says |
|---|---|---|---|
| 18 | SB:277 | CONFIRMED | "These paths are enforced at the OS level, so all commands running inside the sandbox, including their child processes, respect them." |
| 19 | SB:1118 | CONFIRMED | subagents "use the same sandbox configuration" |
| 19 | SW:121 | CONFIRMED | "same permission checks and sandboxing as any other tool call" |
| 20 | SH:3083 | CONFIRMED | "Hook commands themselves run unsandboxed." It sits in the DirectoryAdded section; the general statement is SB:43 (the draft does not cite it) |
| 21 | SB:241 | CONFIRMED | |
| 21 | SA:594 | CONFIRMED | "the subagent runs in that same mode and Claude Code ignores the `permissionMode` you set" |
| 21 | "the main session here runs in auto mode" | UNSOURCED, no label | no file shows it |
| 22 | notes-B §2, §3 | CONFIRMED | notes-B headings: §2 precedence, §3 subagents/per-agent settings |
| 23 | SB:331, SB:333 | CONFIRMED | |
| 24 | SB:337-341 | CONFIRMED | |
| 25 | SB:552 | CONFIRMED | "In your working directory and the directories above it" |
| 26 | SB:1096 | CONFIRMED | |
| 76 | SB:101, SB:730 | CONFIRMED | start-up refusal |
| 76 | SB:1050, SR:1278 | CONFIRMED | later per-command refusal |
| 77 | notes-C #432, #790 | CONFIRMED | notes-C:78 (#790), :90 (#432) |
| 77 | `ls` "No such file or directory" for sq-private | CONFIRMED | I ran it |
| 77 | copilot_check.py his_words_path | CONFIRMED | copilot_check.py:180-181 `J / "sq-private" / "his-words.json"`; J defined at :65 |
| 83 | SB:105-112 | CONFIRMED | `touch ~/sandbox-probe` fails "Operation not permitted" on macOS |
| 89 | SB:331 | CONFIRMED | |
| 91 | SB:241 | CONFIRMED | |
| 107 | SB:335 | CONFIRMED | |
| 108 | SB:1092 | CONFIRMED | |
| 109 | SB:256-258 | CONFIRMED | |
| 110 | SB:854, SB:953 | CONFIRMED | |
| 110, 118 | SB:247 | CONFIRMED | `!` commands run outside the sandbox (exceptions: background session, Linux scrub) |
| 111 | "here 2.1.319" | CONFIRMED | `claude --version` prints 2.1.319 |
| 112 | SB:1096 | CONFIRMED | |
| 123 | SR:1403 | CONFIRMED (text), stretched | it is about editing a list during a session. Removing the whole block (which includes `enabled`) is SB:1092, and SB:1092 is about ~/.claude/settings.json |
| 5 | file refs to the J/checks receipts | CONFIRMED | X1 and X2 are at J/checks/2026-11-07-train-recheck-2.md:105-106; A8/A9 at :76-77 |
| 12 | "A code change inside the watcher cannot fix this" | not a line cite; the same receipt's own fix column (:105) proposes a watcher change, so FA:12 contradicts that receipt. Labelled `(inf)`. See N10 |

WRONG: none of the file:line quotes. WRONG claims that are not cites: N5.

## 3. New problems draft 2 introduced

B = blocks the verdict. n = does not block alone.

**N1 (B). A setting that does not do what the text says: copy-back.**
- FA:43 "`copy-back --to` stays out of the exclusion list (decision Q3)" and FA:118 Q3 option 1 "leave it out of the exclusions".
- FA:68 excludes `python3 -I .../train_ledger.py *`. `copy-back` is a sub-command of that script (train_ledger.py:1558-1561 parser, :978-990 `cmd_copy_back` writes `--to` after only a fingerprint gap check). The wildcard covers it.
- So under the drafted settings copy-back IS excluded, so Q3 option 1 is not what the file delivers. Fix: list the train_ledger sub-commands one by one (new-run, record, approve, close, resume, trace, waits, work-open, work-status, work-complete, work-amend) and leave out copy-back. R1 M3 had asked for per-sub-command entries; draft 2 did not take that.

**N2 (B). Item 1 breaks item 2.**
- FA:42 adds `copilot_check.py run ... --out FILE`; FA:66-69 excludes that script. FA:43 says "no caller-chosen write path on an excluded command". A new `--out FILE` is a caller-chosen write path on an excluded command.
- Fix: write the result to a fixed place the tool picks (for example checks/copilot-runs/<run>/result.json, which SKILL:33 already says exists) and have `after-copilot` read that; or confine `--out` to the work folder with a check.

**N3 (B). A caller-chosen write path draft 2 did not find: bat_train.py copilot-findings --out.**
- bat_train.py:466 reads `--out`, :480 `pathlib.Path(out).write_text(...)`, no path check. SKILL:37 uses it (`--out findings.json`). `python3 -I .../bat_train.py *` (FA:69) excludes it.
- FA:43 names only `waits --write` and `copy-back --to`. Content is fixed-shape JSON built from a Copilot result file the caller names (`--result`), so it is partly caller-chosen.
- Fix: same as N2 (fixed output path or confine to the work folder), plus a test that a probe helper typing it is refused.

**N4 (B). The watcher block (FA:44) is not shown to cover every way the exclusion matches.**
- What holds: a PreToolUse hook receives `tool_input.command` for Bash (SH:1795-1799) and exit 2 blocks the call (SH:832, SH:1003). jx-runner.md:9-13 wires the watcher on PreToolUse. train_watcher.py:624-626 turns a block into exit 2. Hook processes run unsandboxed (SB:43).
- What does not hold: the block is "text starts with an excluded pattern". SP:229 says Claude Code strips `timeout`, `time`, `nice`, `nohup`, `stdbuf`, `command`, `builtin`, `noglob` before matching a Bash rule, SP:231 strips leading known-safe env assignments, SP:233 strips bare `xargs`. SB:330 and SR:1320 say excludedCommands entries use "the same syntax" as a Bash rule. No saved source says whether exclusion matching also strips wrappers. If it does, `timeout 30 python3 -I /abs/.../train_ledger.py ...` is excluded (unsandboxed) and does not start with the pattern, so the block misses it. FA:44's own label for this is `(inf, mine)`; T7 (FA:89) tests only the plain typed form.
- Also unchecked: extra spaces, quoting of the path, newline-separated calls.
- Fix: block on the substring (`train_ledger.py`, `copilot_check.py`, `bat_train.py` anywhere in the command) instead of a prefix; add wrapper, double-space and quoted forms to T7; keep exclusions to full-path forms only.

**N5 (B). A wrong fact: "harvest_his_words.py is run inside these tools, not on its own" (FA:78).**
- B/.claude/skills/jx-handoff/SKILL.md:31 tells the main agent to run `python3 -I ${CLAUDE_SKILL_DIR}/../../../tools/harvest_his_words.py <project private notes>/his-words-all.md` on its own (and `..` in the path never matches an exclusion entry). harvest_his_words.py:1-30 docstring says to write it to a project's sq-private/.
- Under the draft this is a sandboxed call. For Squire (B/pv-engineering/squire-dashboard/sq-private exists, `ls`) it is not in denyWrite so it works. For a J-level project it targets J/sq-private, which FA:62 denies, so it fails. FA:78 and "checked by T10" cover only the in-tool route. R1 M13 had pointed at this.
- Fix: say it plainly, name the handoff route, and add it to the test list; decide whether the handoff for J-level work writes elsewhere.

**N6 (B). The W1 fix has no test, and the ~/.claude/agents route is still open.**
- T1-T12 (FA:83-94) probe only J/checks/sandbox-probe. Nothing tries a sandboxed write to B/.claude, B/tools, B/AGENTS.md, B/CLAUDE.md or J/CLAUDE.md. R1 M1 asked for exactly that probe ("echo x >> B/.claude/agents/probe.txt must fail"). The one claim R1 marked WRONG is the one fix with no test.
- `~/.claude/agents` holds symlinks to B/.claude/agents (`ls -la ~/.claude/agents`); the watcher locks it (train_watcher.py:258). FA:60-63 does not deny it, and SB:555 says only "most of its contents". A runner that replaces jx-runner.md there with a file without the hooks removes the watcher for the next run. Fix: add `/Users/andre.richardson/.claude/agents` to denyWrite, or add a probe test for it (T13).
- Fix: add T13 (write attempts to each non-checks entry of denyWrite, from a J-rooted and a B-rooted session) and the ~/.claude/agents entry.

**N7 (B). Denying B/tools breaks the done-test.**
- B/tools/test_run_train_tests.py:254 `base = R.parent` (= B/tools); :211 and :232 call `tempfile.TemporaryDirectory(dir=str(base))`. Creating a folder inside B/tools is a write under a denied path; the test crashes. run_train_tests.py:11-14 runs that file as one of its suites, and its docstring (run_train_tests.py:1-5) calls it "the pass/fail test the review uses". So `python3 -I tools/run_train_tests.py` returns FAIL for a sandboxed main agent or runner, and T10 ("the full test set passes", FA:92) cannot pass.
- FA:42-43 names no test change for this (it names only the `waits` test, test_train_ledger.py:2226).
- Fix: change those two calls to the default temp folder, or add run_train_tests.py to the exclusions (broader than needed; the first is smaller).
- Other suites: test_copilot_check.py:66-69 and :1545 build trees under `tempfile.mkdtemp()`; test_bat_train.py:34, test_train_ledger.py:20/54, test_train_watcher.py:24, test_harvest_his_words.py:23/73 also use mkdtemp (default temp folder). JS tests: harness.test.js:13 uses os.tmpdir(); workflow.test.js and skill.test.js have no write calls (grep). Whether those pass sandboxed is UNCHECKED (not run).

**N8 (n). Free-text arguments can keep a call sandboxed.** SKILL:23, :41-42, :54, :97 pass Jackson's exact messages in `--words "..."`, `--reason "..."`. A message with `$(...)`, backticks, a redirection character outside quotes, or a newline may count as a command substitution, a redirect or a separator (SB:333; SR:1340-1341; SP:219 lists newline as a separator). Such a call runs sandboxed, cannot write checks/, and the tool fails (fail closed, not a leak). Not in draft 2. Fix: add a T case with such a message; if it fails, pass the words through a file in the work folder.

**N9 (n). Git writes through denied files.** SB:896-898: `git merge`, `git checkout` and similar fail with "unable to unlink old" when they replace a file the sandbox denies. B is a git repo (`ls`); tracked files under B/tools and B/.claude are denied. FA:110 mentions only gh and SSH. Fix: add a row; Jackson's yes already gates git writes, so the guard is "run it at the `!` prompt".

**N10 (n). Probe design inconsistent.** FA:81 "never the real run log or real watcher state", yet T10 (approve on a probe run, FA:92) and T11 (practice Copilot send, FA:93) write rows to the real train-ledger.jsonl and copilot-runs.jsonl. A leading `VAR=` assignment cannot redirect them, because SB:204 says an assignment must be part of the rule. Fix: say the probe rows go to the real log and name them, or use a test-only log setting.

**N11 (n). Unlabeled claim.** FA:21 "the main session here runs in auto mode". No file cited; no `(src)`/`(inf)`. Fix: label it, and cite where the mode is shown.

**N12 (n). FA:12 contradicts its own source receipt.** FA:12 says a watcher code change "cannot fix this". The recheck receipt's own fix column for X1 (J/checks/2026-11-07-train-recheck-2.md:105) proposes a watcher change (log a hash of the "before" in the run log). FA:12 is labelled `(inf)` and its reason (state is writable by the same command) is sound for any file the runner can reach, so this is a framing slip, not a wrong cite. Fix: say "a watcher change that keeps the before-copy out of the runner's reach is not possible without a boundary" or name that receipt's proposal and why it falls short.

## 4. Still missing that would change the settings or the verdict

1. Per-sub-command exclusion list (N1) — changes `excludedCommands`.
2. `~/.claude/agents` in denyWrite, or a test that it is covered (N6) — changes `denyWrite`.
3. Fixed output path or confinement for `copilot_check.py run`, `bat_train.py copilot-findings`, `train_ledger.py copy-back` (N2, N3).
4. A change to test_run_train_tests.py (N7) — without it the review's own pass/fail test is red under the sandbox.
5. Guard N4 by substring, with T7 forms.
6. A decision on how the main agent writes anything under J/checks (receipts, notes). All of J/checks is denied to every sandboxed Bash (FA:57). Edit and Write tools are not sandboxed (SB:42), so receipts written with Write still work; `cat > checks/x.md` through Bash will not. `~/.claude/settings.json` already allows `Bash(cat > *)` (line 11 of that file), which shows Bash heredoc writes are in use. FA:13-14 does not list this under "must keep working". Fix: add it and state "use Write for checks/".
7. The jx-fixer (Edit/Write) stays guarded only by the watcher lock (G12).

## 5. Answers to the specific questions asked

- Can the watcher's PreToolUse hook see and block a runner's command text before it runs? Yes in principle: SH:1795-1799 (Bash `command` field), SH:832 and SH:1003 (exit 2 blocks the call), jx-runner.md:9-13 (wired), SB:43 (hook runs unsandboxed). Not shown: that a prefix test covers every matched form (N4).
- Does "text starts with an excluded pattern" cover every way the exclusion matches? Not shown; SP:229-233 lists forms the matcher strips. Whether exclusion matching strips them is NOT STATED in any saved source (N4).
- Does denying all of B/.claude break anything the main agent or tests need through Bash? Hooks and the plugin that writes B/.claude/handoffs and handoff-nudge-state.json run unsandboxed (SB:43), so they are fine. The JS tests only write to os.tmpdir() (harness.test.js:13). Git writes to tracked files there fail (N9). I found no sheet command that writes B/.claude. The break is B/tools, not B/.claude (N7).
- Does anything the main agent runs through Bash today write a denied path and is not excluded? Sheet commands (SKILL:17-109): every train command is one of the three excluded scripts; the only non-excluded Bash command in the sheet is the done-test `python3 -I tools/test_bat_train.py` (SKILL:109), and `python3 -I tools/run_train_tests.py` (run_train_tests.py). The latter fails (N7). jx-handoff's harvest is run alone (N5). Receipts via Bash heredoc (item 6 above).

## 6. Verdict

VERDICT: FAIL

Blocking: N1 (FA:43/68/118; train_ledger.py:978-990, 1558-1561), N2 (FA:42-43), N3 (bat_train.py:466, 480), N4 (FA:44, FA:89; SP:229-233), N5 (FA:78; jx-handoff/SKILL.md:31), N6 (FA:83-94; ~/.claude/agents), N7 (test_run_train_tests.py:211, 232, 254; run_train_tests.py:11-14).
Direction (sandbox plus denyWrite is the right layer) is not overturned: every quote it rests on (SB:277, SB:1118, SW:121, SH:3083, SB:241, SA:594, SB:331/333/337-341) is confirmed.

## UNCHECKED

- Whether exclusion matching in Claude Code strips wrappers/env assignments the way Bash rule matching does (SP:229-233): no saved source says; not run.
- Whether the PreToolUse deny/exit 2 holds in bypassPermissions mode specifically: SH:1003 says "Blocks the tool call" without a mode; no mode text found.
- Whether Seatbelt blocks a write through a symlink to a denied real path (the ~/.claude/agents case); SB:555 "most of its contents" and whether agents/ is in it.
- Whether a deny on an absent path (sq-private) is accepted (T12).
- Hard links, case and /System/Volumes/Data spellings on macOS (T4, T6) — same as R1.
- Whether the desktop app honors `sandbox` in J/.claude/settings.local.json, and whether it passes `--settings` (T1).
- Whether any test in the other suites besides test_run_train_tests.py writes into B/tools or B/.claude when run (static grep only; tests not run).
- copilot_check.py: read only the option definitions (:1302-1312), harvest functions (:463-555), :63-65, :180-181; the other ~1200 lines not read. I did not confirm `run` has no other caller-chosen write.
- train_ledger.py `copy_back_gap` (fingerprint check) not read.
- SB lines I did not open myself: 9-35, 47-100, 113-198, 216-235, 259-276, 296-327, 351-539, 556-566, 580-761, 776-853, 855-952, 954-1049, 1051-1091, 1097-1117, 1119-1133.
- Whether `pgrep`, used by jx-handoff SKILL.md:33, runs inside the sandbox.
- The live state of the desktop session's permission mode (FA:21 claim).
