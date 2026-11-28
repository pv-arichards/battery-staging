# Round 1 review, Part A (Facts) + script checks S3, S4, S6 — spec.md

Reviewer file: spec.md (all 105 lines read). Contract: checks/2026-11-06-skill-router-facts/review-r1-contract.md. Checklist part A and S3/S4/S6 read from review-checklist.md.
Counts: blocking 3, minor 5.

## Blocking

### B1. S3/S4: the "run a hook script by hand" command was not run in the facts folder (spec.md:24-26)
- spec.md:26 says the command `python3 -I tools/check_named_skills.py --text "use /handoff and /supermatt:handoff"` "ran at :70-79" of F/battery.md, and spec.md:24 says "All were run while the facts in F were gathered ... their output is in F".
- Evidence: F/battery.md:70-79 is a run of a DIFFERENT input. The command line itself is not recorded there, and the output lists 7 skills (reasoning-services:reasoning-guide, jx-research, spec-driven-development, doubt-driven-development, source-driven-development, bat-incremental-implementation, planning-and-task-breakdown). Neither `/handoff` nor `/supermatt:handoff` appears anywhere in :70-79. F/battery.md:51 is only the docstring text of the "By hand:" line.
- My own run this turn (cwd = B): `python3 -I tools/check_named_skills.py --text "use /handoff and /supermatt:handoff"` gave `found  /handoff: /Users/andre.richardson/.claude/skills/handoff/SKILL.md` and `found  /supermatt:handoff: /Users/andre.richardson/.claude/plugins/synced/.../skills/handoff/SKILL.md`, rc=0. So the command works, but its output is not saved in F, which S3 requires.
- Fix: rerun the exact command, save its output into F/battery.md, and cite that line (or change the cited command to the one actually at :70-79 and record its command line).

### B2. S3: the test_check_merge.py "exception" form was never run in F, and it FAILS when run (spec.md:25)
- spec.md:25 lists `cd tools && python3 -m unittest test_check_merge -v` under "Only commands that have been run", cited F/battery.md:15. F/battery.md:15 is only a quote of the file's own "Run:" comment, not a run. The only runs in F are test_check_commands_run.py (:19) and test_check_named_skills.py (:20).
- I ran it (read-only; the tests use scratch files): `cd tools && python3 -m unittest test_check_merge` -> `Ran 294 tests in 33.249s` / `FAILED (failures=18)`. The generic form `python3 -I tools/test_check_merge.py` gives the same `Ran 294 tests ... FAILED (failures=18)` (31 s). Failing tests include test_d50_..., test_d53_..., test_r1_23_..., test_r1_49_..., test_r1_65_..., test_r1_71_..., test_a_base_that_is_a_list_or_dict_... (example: `named_skills lists code-review but the text does not name it as an installed skill`; `merged file has 247 lines, rebuild has 246 lines`).
- Also spec.md:25 "Same form for any test_x.py" is backed by F runs of only two files. Run this turn: `python3 -I tools/test_check_commands_run.py` -> `Ran 10 tests` / `OK`; `python3 -I tools/test_check_named_skills.py` -> `Ran 13 tests` / `OK` (both match F).
- Fix: remove "Only commands that have been run" for the unrun forms, or run each and save output in F; state in the spec that test_check_merge.py is red today (294 run, 18 fail) so no pass/fail command in the plan relies on it as a baseline.

### B3. S4: false fact, "B/docs/ ... untracked ... nothing there is in a commit" (spec.md:37)
- spec.md:37 cites F/battery.md:136. F/battery.md:135-136 name `tools/`, `GLOSSARY.md`, `.claude/agents/`, new skills and (at :135) `docs/adr`, `docs/ideas`, `docs/ideation`, `docs/intent`, `docs/specs` as untracked. It never says all of `docs/` is untracked.
- Evidence (read-only, cwd = B): `git ls-files docs` -> `docs/agents/domain.md`, `docs/agents/issue-tracker.md`, `docs/agents/triage-labels.md` (3 tracked files). `git ls-files tools` and `git ls-files GLOSSARY.md` return 0 files (those two claims are true).
- Fix: change to "`B/tools/`, `B/GLOSSARY.md`, and `B/docs/` except `docs/agents/` are untracked" and cite F/battery.md:135.

## Minor

### M1. Part A: "`--max-turns` works" is not shown (spec.md:29)
- F/env.md:52 says only that the flag "was accepted without error" with `--max-turns 1` (a one-turn answer). The three probe runs used N = 6 and ended at `num_turns` 4, 2, 1 (grep of F/probe-logs/R1/R2/R3.stream.jsonl), so no run ever hit the limit. Nothing in F shows the limit stops a run. The flag is in the saved docs (hooks-build/research/source/best-practices.md:53, :535, :558), not in `claude --help` (grep "turns" in claude-help.txt: no match).
- Fix: say "accepted; documented at best-practices.md:535; the stop at the limit is not yet shown" and add a one-line spike item (run a prompt that needs more turns than N and check the stream output).

### M2. S4: "A test asserts the 'python3 -I' and 'By hand:' text exist" is stated as a Battery-wide rule (spec.md:57)
- F/battery.md:27 supports it only for test_train_ledger.py:463-468. Fix: write "test_train_ledger.py:463-468 asserts ..." and say whether the other tests do (F/battery.md:16 lists tests with no Run line).

### M3. S4: citations of B/AGENTS.md land on headings, not the rule text (spec.md:60, :89, :90, :95, :103)
- Lines 29, 49, 53, 61, 73 of AGENTS.md are the `###` headings; the rule body sits 2 lines later (31, 51, 55, 63, 75). Lines :21, :45-47, :57-59, :71 are fine in content (:47 holds the exact quote "Whatever I agreed upon is what these tests are to ensure you have implemented."; :71 holds "(8) nothing needed lives only in a temporary folder").
- Fix: cite the heading plus body (for example :73-75) so a line-number check lands on the rule.

### M4. Part A: helpers that get skills by preload are not mentioned in the Facts the spec relies on (spec.md:78, :81)
- Row "each helper owes its calls ... helper with no call is refused" has no fact beside it. Facts in F: none of the 11 Battery helpers lists the `Skill` tool (F/battery.md:110), and the probe helper got its skill by preload and never called Skill (F/probe-logging.md:14; docs.md:14 quoting sub-agents.md:306). A test that "refuses a helper with no call" would refuse these helpers forever.
- Fix: add one sentence to spec.md section 5 (or section 6 Ask first) pointing to F/battery.md:110 and F/probe-logging.md:14, and mark "what counts as a helper's call" as a spike item (plan U9).

### M5. S4: section 6 line numbers refer to the heading in the plan's own "8-in-a-row" source (spec.md:96)
- The "8-in-a-row limit" is correctly sourced only to R:290. The docs line that backs the number (hooks.md:2746: "8-consecutive-continuation cap ... CLAUDE_CODE_STOP_HOOK_BLOCK_CAP") is not cited in spec.md. Fix: add `hooks-build/research/source/hooks.md:2746` beside R:290 (I opened it: the text matches). Note F/env.md:27 records the variable is not set in settings.json env; shell env and other layers were not checked.

## Checked and clean (no finding)
- Part A claims that match a saved line or run: `claude --version` 2.1.316 (F/env.md:4; re-run, same); python 3.14.4 and jq-1.7.1-apple (F/env.md:33-34; re-run, same); `timeout` absent (F/env.md:35; `command -v timeout` rc=1); `< /dev/null` skips the 3 s wait (F/env.md:41, :45); `--help` falls through to stdin (F/battery.md:60; re-run with `--help </dev/null` gives the block JSON, rc=0); three probe runs N=6 exit 0 (F/probe-logging.md:4, :8); `--setting-sources project` keeps his hooks out (F/probe-logging.md:28); hook scripts print block JSON and exit 0 (check_named_skills.py:234-238 opened); docstring sample at lines 1, 6-7, 20 matches the file byte for byte; skills.md:953 quote and F/docs.md:139 match; S/skills.md:955-962 describes with/without baseline runs; fixtures `copilot` and `merge` exist.
- Cites into the intent and record all resolve and say what the spec says: I:6-16, 18-29, 22, 31-33, 39, 43-48, 49, 50, 52-53, 55-57, 66-69, 75, 76; R:89, 264 (quote exact), 290, 291, 292, 293; global CLAUDE.md:40 ("Self-describing names").
- Plan cross-refs resolve: plan.md section 5, 6a, 6b, Piece 5/6, tasks 0.1 and 0.9, M3, M9, M12 (turn limit per task, plan.md:145).
- S6 (paths): every path exists or is marked as created. Existing: OUT folder, I, R, S (skills.md), F (all 6 named files plus probe-logs with 12 .jsonl files), B/GLOSSARY.md, B/AGENTS.md, /private/tmp/claude-501/router-probe/proj. Marked "created by" a task and absent now (correct): P (router-spike, task 0.1), J/checks/2026-11-06-skill-router-spike (task 0.9), B/tools/skill-map.json and B/tools/skill_router_* (proposed, none exist: confirmed by ls, 0 matches).
- S7 private words: one grep for `@`, "employer", "wlu" in spec.md found nothing (the only hit is the "pv-arichards" folder name in the path root B, which is part of the repo path).
