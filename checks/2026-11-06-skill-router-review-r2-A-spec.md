# Round 2 review, Part A (Facts) + script checks S3, S4, S6: spec.md (draft 2)

Reviewer file: spec.md, all 108 lines read (cat -n). Contract: checks/2026-11-06-skill-router-facts/review-r2-contract.md. Checklist part A and S3/S4/S6 read from review-checklist.md.
Counts: blocking 3, minor 15.
Strictly read-only except this file. No git writes, no settings changes, no live claude runs. Scratch files only under the session scratchpad. Read-only proof: before running the Battery tests I saved `git status --short` (the whole of B/tools is untracked, so git cannot see inside it); afterwards `find B/tools -newer <that file>` listed nothing, `find F/router-proto-copy -newer <input file>` listed nothing, and the only newer file under B outside tools/ was `.harnesskit/session-logs/2026-11-06-0310.json`, written by a session hook, not by a command of mine.

## Round-1 blocking items in this part: confirmed fixed

- A-spec B1 (by-hand command not run): FIXED. spec.md:40 now names `check_named_skills.py --text "/handoff /supermatt:handoff"`; its output is at F/draft2-selfcheck/commands-run.txt:29-32; I re-ran it this turn, same two `found` lines, exit 0.
- A-spec B2 (test_check_merge form unrun and red): FIXED. spec.md:39 lists only run forms (10 and 13 tests, OK) and says test_check_merge.py is parked with 18 failing (R:224). I re-ran `python3 -I tools/test_check_merge.py`: `Ran 294 tests in 31.578s` / `FAILED (failures=18)`.
- A-spec B3 (docs said untracked, only part is): FIXED. spec.md:47 matches `git status --short` this turn (tools/, GLOSSARY.md, .claude/agents/, new skills, docs/{adr,ideas,ideation,intent,specs} untracked; docs/agents tracked via ` M docs/agents/issue-tracker.md`).

## Commands run this turn (all read-only), results match spec.md
- `claude --version` -> `2.1.316 (Claude Code)`; `python3 --version` -> `Python 3.14.4`; `jq --version` -> `jq-1.7.1-apple` (spec.md:38 ok).
- `python3 -I tools/test_check_commands_run.py` -> `Ran 10 tests` / `OK`; `python3 -I tools/test_check_named_skills.py` -> `Ran 13 tests` / `OK` (spec.md:39 ok).
- `check_named_skills.py --text` with the 7 always-use names -> 7 `found` lines, none carries the `(hidden from the agent skill list)` mark (printed at check_named_skills.py:228 for hidden skills). So the hide flag is not set on any of the 7 (see M12 for what that does not cover).
- `grep -L '^tools:.*Skill' .../.claude/agents/*.md` -> all 11 files (spec.md:41 ok). `ls -la ~/.claude/agents` -> 11 symlinks into B/.claude/agents (spec.md:46 ok).
- The code sample at spec.md:58-71 is byte-identical to B/tools/check_named_skills.py lines 232-245 (diff printed IDENTICAL).
- Quotes: the spec contains 7 quotes attributed to Jackson (spec.md:22 twice, :31 twice, :33, :81, :107); all 7 found verbatim in R, B/AGENTS.md or I (fixed-string search). The same search also matched `/handoff /supermatt:handoff` (a command, not his words) and had 3 non-matches that were not his quotes (two spans between quote pairs at spec.md:32, one string from the code sample).
- Prototype claim spec.md:93 reproduced on F/router-proto-copy with the real hook lines: `gate.py --required ''` on a real main-thread Read -> rc 0, empty output (allows; G-1). Setup for G-2: main thread of session d332ac86 credited with probe-skill by `record.py`; control, the real helper Read (agent a0f88e16a4149a732) with its `agent_id` -> deny JSON; same line with `agent_id` deleted -> rc 0, empty output (allows; G-2). Control with `--required probe-skill` and nothing recorded -> deny. So "both pass wrongly on the prototype today" is true.
- Saved doc lines behind spec.md:16, :20-21, :76, :86 opened in hooks-build/research/source/hooks.md: :826-827 (exit 2 wins, bad JSON still blocks), :873, :879, :941-954 (onFailure list and exclusions), :949, :1050-1053 (10,000 cap), :1474-1478, :1557, :2568-2572, :2746. All match F/docs.md.
- S6 path scan of spec.md: every named path exists except B/tools/skill_map.json, J/checks/2026-11-06-skill-router-spike and /private/tmp/claude-501/router-spike, which are the planned ones (see M5).

## Blocking

### B1. S4: spec.md:102 cites the wrong line of B/AGENTS.md for the rubrix rule (drift since draft 2)
- spec.md:102 "wire any rubrix rule, check or gate where it can steer or block an agent (B/AGENTS.md:103)".
- Evidence: `cat -n AGENTS.md` now: line 103 is the body of "Small pieces, never the whole thing at once" ("Split every task into small pieces ..."). "Rubrix is retired" is at lines 113 (heading) and 115 (body). Rules were inserted at :101-111 after the draft was written (the contract says AGENTS.md gained rules).
- Why blocking: the cite now lands on a different rule, not on the right rule's heading as in round-1 M3, so a reader following it reads the wrong rule.
- Fix: cite B/AGENTS.md:115, with the heading name (plan.md:129 and :199 cite :103 too). Cite heading plus line from now on, since another session keeps editing this file.

### B2. S4: spec.md:78 cites the wrong line of ~/.claude/CLAUDE.md (drift after the approved rubrix removal)
- spec.md:78 "Names: verb plus object, component-prefixed (/Users/andre.richardson/.claude/CLAUDE.md:40)".
- Evidence: `cat -n /Users/andre.richardson/.claude/CLAUDE.md`: line 38 is "Self-describing names - verb+object; component-prefixed; atomic"; line 40 is "Keep canon files lean". In backups/rubrix-removal-2026-11-06/CLAUDE.md.before the same rule was line 40; the diff of before and now shows lines 25 and 30 deleted, so the rule moved up 2.
- Why blocking: same as B1, the cite now lands on a different rule.
- Fix: cite CLAUDE.md:38.

### B3. Dropped decision (overlap with Part B): spec.md carries nothing of his new answer on add-on helpers
- R:315 (2026-11-06): "Add-on helpers ... What should happen to them?" -> "Both": add-on helpers that cannot call skills are refused and he is told which one got stuck; work moves to Battery and built-in helpers; the refusal names the Battery or built-in helper to use instead.
- Evidence: `grep -n -i 'add-on' spec.md` -> only :34 (out of scope: turning off add-ons). The first-build list (spec.md:25-31) and the test table (spec.md:82-97) have no line or test for it; plan.md:184-187 (H3) still offers options A-C as open and none is "Both". plan.md:184 gives the size: 199 add-on helper files, 125 name tools without Skill, 74 name no list.
- Fix: add a first-build bullet "Add-on helpers 'Both' (R:315)" and a section 5 row (an add-on helper type with no Skill tool is refused; the reason names the Battery or built-in helper to use). Telling him is a separate channel: a PreToolUse deny reason is shown to Claude, not to him (F/docs.md:30), while SubagentStart exit 2 shows stderr to the user only (F/docs.md:58). Name the channel in the row, or list "how he is told" as a Piece 0 item, or the test cannot be written. Mark H3 answered in plan.md.

## Minor

### M1. Part A: spec.md:28 states "the file on disk still changes" as fact; its source marks it as inference
- spec.md:28 "Claude Code's own ConfigChange check only stops a settings edit applying to the running chat; the file on disk still changes (F/unlock-research/anthropic.md:216)".
- Evidence: F/unlock-research/anthropic.md:216 reads "The file on disk is still changed, so the edit can take effect in the next session ⁱⁿᶠ (the page does not say the edit is reverted)." hooks.md:2965 says only "the new settings are not applied to the running session"; hooks.md:2916 says the hook runs when a file changes. Nothing in hooks.md:2914-2981 says whether the file is kept or reverted. No Piece 0 item (U1-U12) checks it.
- Why minor, not blocking: nothing in the spec changes if the claim is false; the router refuses the writes itself either way (round 1 treated a claim with no design dependence as minor, A-spec M1).
- Fix: write "the saved docs do not say whether the file on disk is reverted (ⁱⁿᶠ)", or add a Piece 0 item that edits a settings file in P under a blocking ConfigChange guard and looks at the disk.

### M2. S4: spec.md:77 cite lands on half of the claim
- spec.md:77 "NOT_HIS, the list that skips helper reports and scheduled runs (F/battery.md:47)". F/battery.md:47 is the first half of a sentence; the name NOT_HIS appears at :48 and the list itself at :58.
- Fix: cite F/battery.md:47-48, :58.

### M3. S4: spec.md:42 flag cites
- `--model sonnet` and `--effort low` are both cited to F/claude-help.txt:84, but `--model` is at claude-help.txt:135 (`--effort` is :84).
- `--max-turns` has no cite; it is absent from `claude --help` (grep "turns" on claude-help.txt: no hit; F/env.md:52) and documented at hooks-build/research/source/best-practices.md:53, :535, :558.
- Fix: cite claude-help.txt:135 and best-practices.md:535; say, as plan.md:73 does, that the stop at the limit is not yet shown.

### M4. S3: spec.md:42 live form with the added flags was never run
- The saved runs (F/probe-logging.md:4) used `--setting-sources project --permission-mode acceptEdits --max-turns 6 --output-format stream-json --verbose --debug-file`. The spec form adds `--plugin-dir`, `--model sonnet`, `--effort low`; no command with those flags is in F/draft2-selfcheck/commands-run.txt (grep of the file: no hit for "plugin-dir", "--model", "--effort").
- Fix: put "(not yet run)" beside the three added flags, or have the author run one one-turn call in scratch and save its output to F (I may not run live claude).

### M5. S6: path patterns and planned paths
- spec.md:53 `P/<task>/proj/.claude/settings.json` and spec.md:42 "from inside a task's own folder" do not match plan.md:96 (task 0.3), where each run is at `P/runs/<card>/<run>/proj` and evidence at `P/evidence/<card>/<run>/`.
- spec.md:17 and :49 say "none exists yet" for B/tools/skill_map.json (confirmed absent) but name no creating task; plan.md:52 says Piece 1. The router scripts (spec.md:50) name no owning piece either.
- Fix: write `P/runs/<card>/<run>/proj/.claude/settings.json`; add "(created by Piece 1)" and "(created by Pieces 2 to 5)".

### M6. Part A: spec.md:46 "so an edit is live in every chat at once" is uncited
- F/battery.md:93 shows only the 11 symlinks. Saved docs: sub-agents.md:246 "Claude Code watches `~/.claude/agents/` ... detects the change within a few seconds and the next delegation uses the updated definition"; :248-251 lists the restart cases. Not shown anywhere: that an edit to a symlink's target outside the watched folder triggers the watcher, or that already-running chats pick it up "at once".
- Fix: cite sub-agents.md:246 and say "next helper start, within seconds; symlink target not yet shown (practice test)". The per-file-yes boundary (spec.md:101) stands either way.

### M7. Part A: spec.md:41 grep pattern is weaker than the check it stands for
- `grep -L '^tools:.*Skill'` matches any tool whose name merely contains "Skill" and misses the YAML-list `tools:` form that sub-agents.md:300 allows. All 11 real files use the one-line comma form today (`grep -n '^tools' *.md`).
- Scratch test, files a-g (Skill last, Skill first, Skill alone, none, SkillFoo, YAML list), run with ugrep and with /usr/bin/grep (BSD): the old pattern does not list the SkillFoo file (false pass). The replacement `grep -L -E '^tools:(.*[ ,])?Skill[[:space:]]*(,|$)'` lists exactly the none, SkillFoo and YAML-list files on both greps, and never lists the Skill-first, Skill-alone or Skill-last files (the YAML-list case fails closed). A pattern I tried first, `^tools: .*(^|[ ,])Skill(,|$)`, wrongly lists Skill-first and Skill-alone files on BSD grep; do not use it.
- Fix: use the replacement pattern for the Piece 5 pass test (spec.md:41 and plan.md task 0.2).

### M8. S4: spec.md:101 "permission deny rules" as Anthropic's advice has no cite
- Evidence available: best-practices.md:294 ("make it a hook, a deny rule, or a managed setting") and permission-modes.md:30 ("Deny rules block in every mode").
- Fix: cite them there, since R:301 requires quoting Anthropic when its advice differs.

### M9. Part A: spec.md:16 definition of the block setting is wider than the docs
- spec.md:16 "Claude Code stops the action as if the check had refused it". hooks.md:949: the failure "does what exit code 2 does on that event". F/docs.md:80 and :58: SessionStart and SubagentStart cannot block (exit 2 shows stderr to the user only); docs.md:73: on PostToolUse the tool already ran; hooks.md:951-954: no effect on Stop, SubagentStop and background hooks. So for the session-start reset and the after-action recorder the setting cannot stop anything.
- Fix: write "on events that can block (prompt-time and before-action checks)" and point to docs.md:49, :58, :80.

### M10. Boundaries drift (overlap with Part D): spec.md:100 omits AGENTS.md rules added after draft 2
- B/AGENTS.md:97-99 "Everything lives in the workspace", :101-103 "Small pieces" (one file per review, functions over 40 lines split), :105-107 "Every number and claim carries its source", :109-111 "Treat the root". spec.md:52 cites :71 (item 8 of the handoff rule) where :99 is now the dedicated rule (plan.md:74 already uses :99).
- Fix: add the four to "Always" and cite :99 at spec.md:52.

### M11. Facts folder stale or incomplete on the helpers and on B/tools, which Piece 5 depends on
- F/battery.md:95-110 lists only name, tools, skills, model. The six jx-* files also carry `hooks:` (PreToolUse, PostToolUseFailure, Stop -> `python3 -I .../tools/train_watcher.py`, e.g. jx-runner.md:9-20), `maxTurns` (jx-runner 10, jx-refuter 12, jx-council and jx-investigator 15, jx-finder 25, jx-fixer 30) and `permissionMode: dontAsk`. train_watcher.py:10-20 blocks at the 3rd identical call and after 40 tool calls (WASTE). Each Skill call the router demands counts toward both limits and toward maxTurns; the cost depends on how many skills each helper owes, which is open question H2 (plan.md:180). Neither spec.md nor plan.md mentions maxTurns or train_watcher (grep: no hit).
- Also stale: F/battery.md:8 line counts (test_train_ledger.py 475 -> 853, copilot_check.py 926 -> 1090, others changed after the facts were gathered) and :27 "test_train_ledger.py:463-468" (the "By hand:" and "python3 -I" assertions are now at test_train_ledger.py:841-846). The spec.md:74 claim itself is still true.
- Fix: add the hooks, maxTurns and permissionMode facts to F/battery.md and one line to spec.md section 3; make H2 state them; add to Piece 0 U7 a variant with a helper that has a frontmatter hook and a low maxTurns, run with the number of skills H2 will set; refresh or re-cite the stale F/battery.md lines.

### M12. Part A: spec.md:32 "none is hidden from the agent" covers only the hide flag
- Evidence: the skill list in this session shows `jx-research` and `bat-incremental-implementation` by name with no description, although both SKILL.md files have a `description:` (jx-research/SKILL.md:3, bat-incremental-implementation/SKILL.md:3). The saved docs say descriptions are dropped to fit a budget: S/skills.md:1224 "drops some descriptions to fit the listing's character budget". The spec's description fallback (spec.md:26, Q2) cannot match on a description the listing dropped.
- Fix: add a U1 check, in a practice run, of how each of the 7 names appears in the listing; reword spec.md:32 to "the hide flag is not set on any of the 7".

### M13. Part A: spec.md:15, :27, :89 list four session-start sources; the docs list five
- F/docs.md:77 and :82: `startup`, `resume`, `clear`, `compact`, `fork`. The record says "all four" (R:271), the spec follows it, plan.md U6 tests fork. What the lock does at a fork is not stated anywhere.
- Fix: add fork to the three lines as a practice-test case (not a decision of his), or list it as a question.

### M14. Part A: spec.md:26 and :84 "helper reports" are broader than the doc
- hooks.md:1477 and F/docs.md:21 name only "a background subagent reporting back to the session that started it"; F/probe-logging.md:14 shows the event did NOT fire inside the helper. Whether a foreground helper's return fires the prompt-time event is not stated.
- Fix: say "background helper reports" in the test row and add a foreground variant to Piece 0 as NOT ESTABLISHED until run.

### M15. Part A: spec.md:42 "ran 3 times at N = 6, all exit 0" says nothing about the turn limit
- The three runs (F/probe-logging.md:4, :8) ended in 4, 2 and 1 turns (`grep -o '"num_turns":[0-9]*'` on F/probe-logs/R1.stream.jsonl, R2, R3), so no run reached N = 6.
- Fix: add "none of the 3 runs reached the turn limit".

## Outside spec.md (not counted above; for the plan author, the plan reviewer and Jackson)
- The author's own S-script now fails: `python3 -I F/draft2-selfcheck/s1_s7_check.py spec.md plan.md` -> `S4: FAIL ... plan:129 cited file does not exist: G/gauntlet-gate.sh`, `S6: FAIL ... plan:129 path does not exist: G/gauntlet-gate.sh`, OVERALL FAIL, exit 1 (the saved draft2-selfcheck-output.txt says PASS; run before the cleanup). Cause: the approved rubrix removal moved ~/.claude/rubrix-gates/ to backups/rubrix-removal-2026-11-06/.
- plan.md fact 15 (plan.md:40), section 5 (plan.md:125-130) and H7 (plan.md:199-202), and F/env.md:15-26, describe four hooks that are gone: current ~/.claude/settings.json holds only the Stop notifier and check_commands_run.py, and the PermissionRequest, PreToolUse AskUserQuestion, UserPromptSubmit, SubagentStop and SessionStart notifiers (python read of settings.json this turn). H7 asks a question the cleanup already settled.
- F/docs.md:136 cites S/skills.md:1219 for "invoke the skill again to restore"; the text is at skills.md:1220 (off by one). spec.md does not cite it.
- `grep -L` exit codes differ by call on this Mac (`grep` is ugrep here): 0 once with output on the terminal, 1 twice with output to /dev/null; commands-run.txt:117 shows 1. spec.md:41 judges by the printed list, which is right; keep it that way.
- Question for Jackson: spec.md:10 names R (/Users/andre.richardson/.claude/plans/battery-skill-suite.md, a home-folder plan file) as the record, and B/AGENTS.md:99 now says nothing may live only in home-folder plan files. Does the record move into the workspace, and do the spec's R: cites then change?
