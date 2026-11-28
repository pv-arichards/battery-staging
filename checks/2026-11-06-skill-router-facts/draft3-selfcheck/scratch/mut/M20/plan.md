# Plan: skill router first build, from the practice test to running live (draft 3, the last allowed, 2026-11-06)

Reviewed by: nobody yet. Last draft: if it fails review, work stops and Jackson is told what is still open (B/AGENTS.md:59 ("Plans pass review in three drafts at most")). `(mine: label)` marks my pick, not his; every label is listed under Questions for you. The red team was done by hand with the skill's own steps and no outside service (F/draft3-selfcheck/red-team.md). Tasks live in this file, not in tasks/todo.md: the planning skill lets the project's rules choose (K/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/planning-and-task-breakdown/SKILL.md:161) and the plan layout precedent is docs/specs/2026-11-05-copilot-wrapper. His rule: "You will have a plan in place that guides every single sequential step that you take, scoped out before you touch anything in this system. No exceptions." (R:253)

## Overview
The first build is a skill router for every agent on this Mac: on each turn it tells the agent which skills fit and refuses every action until those skills are confirmed called, with one exception: a skill that cannot be found is told to him and never locks (R:264). Nothing is built until a practice test in a throwaway folder shows how Claude Code really behaves. Architecture decisions are in spec.md; this plan holds the order of work, the tasks, the risks and the questions.

## Path roots
- J = /Users/andre.richardson/Documents/jackson-richards
- B = J/pv-arichards/battery-harness
- OUT = B/docs/specs/2026-11-06-skill-router (this folder)
- I = B/docs/intent/skill-router.md; R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md (his answers; it stays there by his answer "Nothing yet", R:334, which departs from B/AGENTS.md:99 ("Everything lives in the workspace") until the router is done)
- F = J/checks/2026-11-06-skill-router-facts; F/draft3-selfcheck/ holds commands-run.txt (every command run for this draft), the checking scripts and findings-map.md (every round-1 and round-2 finding and where it is fixed)
- D = J/hooks-build/research/source (saved Anthropic pages, fetched 2026-11-02, D/README.md:3); U = F/unlock-research/sources (pages fetched 2026-11-06); S = B/docs/specs/2026-11-03-skill-map-research/sources
- K = /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm (saved skill copies)
- P = /private/tmp/claude-501/router-spike (the practice folder, created by task 0.1); it stays in a temporary folder by his answer "Nothing yet" (R:334), so every task copies what it makes into F before it ends

## Words (plain meanings; the spec has the same list)
- **Check** (Claude Code calls it a hook): a small script Claude Code runs by itself at a set moment (I:8). **Prompt-time check**: runs when a prompt arrives. **Before-action check**: runs before each action and can refuse it. **After-action check**: runs after an action worked. **Session-start check**: runs when a chat starts, resumes, is cleared or shrinks (compacts) to free space. **Helper-start check**: runs when a helper starts. **Matcher**: the part of a check's setting that says which tools it applies to. **Lookahead**: a pattern trick that means everything except the named tools.
- **Lock**: the before-action check as a whole: it refuses every action until the named skills are confirmed called.
- **Refuse code**: a script ends with the number 2 to refuse an action; the docs call it exit code 2. **Block setting** (`onFailure` "block"): if a check crashes, runs too long, cannot start or prints unreadable output, Claude Code refuses the action as the refuse code would (D/hooks.md:949). **Fail closed**: when a check breaks, stop the action instead of letting it through (I:12).
- **Skill map**: B/tools/skill_map.json (created by Piece 1), a data file (JSON is a plain-text data format) listing job types and the skills each needs (R:310). **Notebook**: the router's own file listing which skills each chat and helper has called. **Session log**: Claude Code's own saved record of a chat (the docs call it a transcript).
- **Helper**: a second agent the main agent starts. **Start-up skills list**: a helper file's `skills:` header line; Claude Code puts the full text of those skills into the helper at its start with no Skill call (the docs call it preload, D/sub-agents.md:306).
- **Deny rule**: a line in Claude Code's own settings that makes Claude Code refuse an action in every permission mode (D/permission-modes.md:30). **Sandbox**: a Claude Code feature that makes the operating system itself refuse file and network access outside allowed places (U/permissions.md:354).
- **Practice test**: a trial in a throwaway folder before anything is built (the research skill calls it a spike). **Stub**: a tiny throwaway stand-in for a real script. **No-screen run**: one `claude -p` run with no window (the docs call it headless). **Card**: a small file listing the cases of one practice item. **Evidence**: the logs one run leaves. **Judge**: P/judge_core.py, which reads evidence and says PASS, FAIL or NOT ESTABLISHED. **Fingerprint**: a SHA-256 checksum of a file; a changed file has a different one.
- **PROCEED, PIVOT, STOP**: the research skill's three endings: the evidence supports the path, another path won, or it is not feasible (K/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/research-spike-and-poc/SKILL.md:58-60). **NOT ESTABLISHED**: the saved docs and the runs do not say; it never counts as a pass.

## 1. His decisions this plan carries out (exact words)
- 2026-11-06, first build: "Name it + basic lock" (R:308); "Yes, catch it now" for the plan-prep catch (R:309); the map file "tools/skill_map.json" (R:310); tampering "Anthropic's way + log" (R:332); helpers "Anthropic's way" (R:333); add-on helpers "Both" (R:315); a table "A list per helper" (R:341); "Lock the 7 skills" (R:342); the plan job "Add both" (R:336); prep files "Newest layout" (R:337); notebook "Workspace, later" (R:339); undo "Only you" (R:340); auto mode "Yes, those runs only" (R:343); one workflow helper "Yes, one helper" (R:344); paths "Keep full paths" (R:335); the record and practice folder stay put: "Nothing yet" (R:334); practice test order "Practice folder first" (R:293).
- 2026-11-05, Q1 to Q15 in I:39-53 apply, limited to the first build in the spec. The one no-block case: "that skill checking script is the one exception where if the skill cannot be found, you don't block, you just tell me so I can fix it." (R:264) and "Everything else is fail close." (R:264). Q6 "Above + tool loader" (R:262), Q8 "Missing + per task" (R:268), Q13 "Small slice, both. get the mvp working now first and then add more" (R:280).
- 2026-11-06, the clash rule: "going forward, go with whatever Anth recommends if it conflicts with something i state that i want. if it advises how to do something diff then follow its advice. but tell me so i may approve otherwise thats you making decisions from me" (R:301). It was applied to tampering and helper skills (both answered). Still Later: the reply-end clash, where he said "Never let it through" (R:290).
- His wording rule: "non tech lang only" (R:289). Questions are multiple choice and carry no guess: "Yes, no guesses" (R:230) and "everything must be multiple choice" (R:246).
- No clock: "Nothing should be guessed about this entire work that you're doing without a justification as to why you could not source it." (R:345). So this plan has no time limits and no time estimates; every number has a source or a reason it has none.
- Carried approvals (I:61-64) are kept as in the spec. Held after the practice test: what counts as a new task (R:292).

## 2. Facts (each opened or run this session)
1. Claude Code 2.1.316 is installed; the block setting needs version 2.1.295 or later (F/env.md:4, :8).
2. A skill call reaches the before-action check as tool `Skill` with input `{"skill": NAME}`; the after-action check also fires with `{"success": true, "commandName": NAME}`. Seen only for a bare project skill. Whether a failed call fires anything is not established (F/probe-logging.md:11-12, :27).
3. The session log is written in the background and may lag the chat (D/hooks.md:734). A helper's rows are in a separate file, `~/.claude/projects/<project>/<session>/subagents/agent-<id>.jsonl`, not in the main log (D/sub-agents.md:1154, :1158); a helper's own hook lines still name the main log as `transcript_path` (F/router-proto-attack-r2-copy/attack_r2_out_A.txt). A log written by an earlier build holds, when a chat is compacted, a system row with subtype `compact_boundary` followed by a user row marked `isCompactSummary` (commands-run.txt, show_compact_rows.py output); the row shapes of the current build, and what resume, clear and startup leave, are not shown.
4. `prompt_id` is the same across one turn's checks; the session-start check has none (F/probe-logging.md:13).
5. A helper's actions carry `agent_id` and `agent_type`; the main chat's did not in the one run seen; the call that starts a helper is tool `Agent`; the prompt-time check did not fire inside the helper; a start-up skill arrived as a message with no Skill call (F/probe-logging.md:14). `agent_type` is also present for a main chat started with `--agent` (D/hooks.md:746).
6. The helper-start check can add text to the helper's first context and cannot refuse (D/hooks.md:1169, :2568). Its refuse-code message lands in the helper's own transcript, not in the parent chat (D/hooks.md:1025).
7. A refusal by the refuse code stops the action and the agent sees the error text; JSON fields in the output are still read but cannot lift the refusal (D/hooks.md:826-827). A deny reason is "shown to Claude" (D/hooks.md:1962), so it does not reach him. The `systemMessage` field is "shown to the user" and arrives in stream output (D/hooks.md:1067); it is documented on the before-action check (D/hooks-guide.md:969). Whether it shows in his desktop app is not documented (F/earlier-work.md:77).
8. A crash, a timeout and unreadable output let the action through unless the block setting is on; plain-text and empty output are not failures (D/hooks.md:879, :904, :947). The docs do not separately state whether the refuse code holds in bypass mode (F/docs.md:33). The block setting does nothing for reply-end, helper-stop, task-complete and background checks (D/hooks.md:951-954). Session-start and helper-start checks cannot refuse, and the after-action check runs after the action happened (D/hooks.md:1169, :1002).
9. A matcher is an exact list or a JavaScript pattern; leaving tools out by pattern is not in the docs (D/hooks.md:277-283, F/docs.md:41).
10. The prompt-time check also fires for scheduled runs, `/loop`, background-helper reports and other sessions' messages (D/hooks.md:1474-1477). A typed `/skill` is seen raw by it, skips the before-action check, and fires the typed-command event (D/hooks.md:1509, :1557).
11. The helper hand-back exists only in auto mode (D/tools-reference.md:53); a no-screen run offers plan approval and questions only with a permission host (D/hooks.md:2001).
12. A called skill stays in the chat; an identical repeat adds a short note; compacting keeps each skill's first part and drops older ones; helpers do not see the parent's skills (S/skills.md:607-611, D/sub-agents.md:1095).
13. The start-up skills list injects full text for the first names listed and does not limit which skills the helper may call; omitting `Skill` from `tools` stops the helper calling skills; built-in helpers preload none (D/sub-agents.md:623, :300, :1103).
14. Deny rules block in every mode (D/permission-modes.md:30). They cover Claude's file tools, Bash file commands such as `cat`, `sed`, `tee`, and the targets of `>` redirects, but not a Python or Node script that opens files itself (U/permissions.md:354). A Bash deny rule "isn't a security boundary around the program" (U/permissions.md:250). A deny rule written for one path also blocks the real location behind a link (U/permissions.md:472-474). The sandbox is Anthropic's route for blocks that do not depend on command text (U/permissions.md:354). The docs call the `if` filter of a check best-effort and advise the permission system for a hard block (D/hooks.md:434).
15. His Mac-wide settings today hold 7 check groups and no rubrix check: a Stop notifier; the Stop check B/tools/check_commands_run.py with a block fallback, which can send a reply back; and notifiers for permission requests, the question tool, prompts, helper stops and session start. None has the block setting (commands-run.txt, settings snapshot; R:323).
16. Battery's helper files list tools and none lists `Skill`; some preload skills; all are linked into ~/.claude/agents (F/battery.md:98-111; commands-run.txt). The six jx-* files also carry `maxTurns`, `permissionMode: dontAsk` and watcher checks that block repeated calls and long runs (B/.claude/agents/jx-runner.md:7-21, B/tools/train_watcher.py:6-20).
17. Add-on helpers: the folders searched hold many helper files, most name a tools list without `Skill`, and the rest name no list and inherit every tool including `Skill` (D/sub-agents.md:300; counts in commands-run.txt, count_plugin_agents.py). Built-in helpers are `claude`, `statusline-setup` and `claude-code-guide` (D/sub-agents.md:77-79).
18. All 7 always-use skills exist on disk and none carries the hide flag (commands-run.txt, check_named_skills.py output); a hidden skill cannot be called by the agent (S/skills.md:559). This chat's skill list shows two of them with no description, so descriptions may be dropped to fit a size budget (R:59).
19. The prototype passes its own tests (F/prototype.md:18) but allows an empty required list, a helper event with no agent id and a forged notebook line, and it refuses `Artifact` and `SendUserFile` (F/router-proto-attack-r2-copy/attack_r2_out_B.txt).
20. Real commands changed a locked file for the tricks T1 to T5, the second step of T6 and the write through a link in T8 in the round-2 attack, when the lock was text matching only (F/router-proto-attack-r2-copy/attack_r2_out_C.txt:8-18).
21. Each practice run writes a session-log folder under ~/.claude/projects, one per run folder (commands-run.txt); ~/.claude.json holds no entry for the earlier probe folders (commands-run.txt).
22. Not established; Piece 0 settles them: parallel actions (F/probe-logging.md:16), workflow-started helpers (F/earlier-work.md:194), what he sees of a refusal (F/earlier-work.md:195), plugin-prefixed names (F/earlier-work.md:206), how a blocking and a context-adding prompt-time check combine (F/earlier-work.md:199), how a shrunk chat is detected (F/earlier-work.md:218).
23. This drafting session's own tool list holds `Artifact`, `Skill`, `ToolSearch` and `SubagentHandback` and lacks `AskUserQuestion`, `ExitPlanMode` and `SendUserFile`; it is a helper's list, not the main chat's, so the always-allowed names come from tools-reference and from what a practice run records (F/draft3-selfcheck/this-session-tools.txt:1-4).
24. The saved pages were fetched 2026-11-02 and say to refetch before relying on a detail (D/README.md:3, :24); the live pages differ in small places and whether every quote used here is unchanged was not checked line by line (F/unlock-research/anthropic.md:16).

## 3. Roadmap (every step to the first build running live in real sessions)
| Step | What | Owner | Waits on |
|---|---|---|---|
| Piece 0 | Practice test, section 4 | me and Sonnet helpers | his yes to start (Questions) |
| Checkpoint A | Results, receipt, the held questions | Jackson | Piece 0 receipt (task 0.72) |
| Checkpoint H | Jackson edits and approves the helper skills table (task 0.73) | Jackson | task 0.73 |
| Piece 1 | B/tools/skill_map.json (created by Piece 1): the always-use skills and the plan job; a test that every name is found on disk in the name form item u1 found, and that two skills with the same tail name in different plugins are told apart | Sonnet medium | Checkpoint A; item u1 |
| Piece 2 | Prompt-time check: map, then descriptions; pick told to him; miss flagged; skill-not-found notice; block setting; its crash tests | Sonnet medium | Piece 1; items u2, u3, u13 |
| Piece 3 | Notebook module, after-action and typed-skill recorders, session-start reset, session-log confirmation; crash tests for each | Sonnet medium | Piece 2; items u3, u5, u6, u8, u9 |
| Piece 4 | Before-action check (the lock) built from the attack tests of task 0.17; crash tests | Sonnet medium | Piece 3; items u4, u12 |
| Checkpoint B | Tell and lock output from the practice folder | Jackson | Pieces 2 to 4 done and checked |
| Piece 5 | Helper-start check, the add-on refusal with its replacement table, then the Battery helper-file edits, one task each | Sonnet medium | Checkpoint B; Checkpoint H; item u7 |
| Checkpoint E | The helper-start check, the add-on refusal and each helper-file edit shown to Jackson, since helper edits are live for the next helper start | Jackson | Piece 5 checked |
| Piece 6 | Plan-prep catch | Sonnet medium | Piece 4; answer on prep file names |
| Piece 7 | Per-task re-call | Sonnet medium | his answer on the new-task question |
| Piece 8 | Undo steps, a copy of the old settings and the one script he runs, written before any install | Sonnet medium | Piece 4 |
| Checkpoint F | The undo steps, the copy of the old settings and the script shown to Jackson, before any install | Jackson | Piece 8 checked |
| Piece 9 | Everything together in the practice folder with stand-in copies of his current checks (section 5) | Sonnet high | Pieces 4 to 8; Checkpoint E; Checkpoint F |
| Checkpoint C | Piece 9 receipt, cost per turn (item u11), first slice end to end (I:69) | Jackson | Piece 9 checked |
| Piece 10 | App session in the practice folder by his click; covers the app-only items | Jackson | Checkpoint C |
| Piece 11 | The checks wired Mac-wide in ~/.claude/settings.json, backup first, each settings command with his yes | me, with his yes per command | Checkpoint C; Checkpoint F; his yes per command (I:75) |
| Piece 12 | The deny rules written into ~/.claude/settings.json, its own step and the last one, because once they are in an agent can no longer edit that file; Jackson runs it in his own terminal from the script of Piece 8 (R:340) | Jackson | Piece 11; item u10 answer and the gaps question; his yes |
| Piece 13 | The first real sessions; the judge is run again after install | Jackson, then me | Piece 12 |
| Checkpoint D | First build running live in real sessions | Jackson | Piece 13 |

## 4. Piece 0: the practice test, in full
A practice test answers one question and ends in PROCEED, PIVOT or STOP (K/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/research-spike-and-poc/SKILL.md:58-60). Charter format: B/docs/specs/2026-11-03-skill-map-research/spike-charter.md.
- **Question**: using real no-screen runs in a throwaway folder, does Claude Code behave the way each part of the first build needs? Each item below is its own small question with its own PROCEED, PIVOT or STOP answer.
- **Success criteria**: PROCEED needs every item answered PROCEED. An item answered PIVOT or STOP with its reason and evidence is a finished answer, not a failure of the test.
- **No clock** (R:345): the test has no time limit and ends when every item has a PROCEED, PIVOT or STOP answer. Nothing is trimmed to save time. A part no no-screen run can show is answered PIVOT with the words `moves to the app session (Piece 10)`; NOT ESTABLISHED never counts as PROCEED (B/AGENTS.md:75 ("Fail closed; nothing fails silently")).
- **Non-goals**: no skill map, no router script, no Battery file, no change to ~/.claude/settings.json, no git write, no reply-end check. Practice code stays in P and F, is quarantined and not production (K/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/research-spike-and-poc/SKILL.md:89), and is never copied into B/tools (B/docs/specs/2026-11-03-skill-map-research/spike-charter.md:42).
- **Rules every task follows**: all practice scripts use only the standard library and run with `python3 -I` (B/tools/check_named_skills.py:22-27); a task that writes into an F/practice-* folder first makes the folder if it is missing; tests are written first and must fail for the right reason (expect_fail.py rejects a crash or a missing file); a different owner fingerprints the test files before the builder starts, and the builder never edits a test; a test writer never builds the code it tested; functions stay at 40 lines or fewer and each build task is followed by the size check (B/AGENTS.md:103 ("Small pieces")); each helper brief repeats that no git write, no settings change and nothing outside the named folders is allowed (B/AGENTS.md:55 ("Git writes wait for Jackson's yes")); every task copies what it makes into F/practice-code before it ends (R:334). I audit every claim before it goes on.
- **Footprint**: practice runs write only under P, F and J/checks, except that every run also leaves a session-log folder under ~/.claude/projects, one per run folder (fact 21); item u14 lists what else a run writes under ~/.claude. The practice notebook folder is set by an environment variable so it stays inside the run folder.
- **Run form**: spec.md section 2, with `--model sonnet` and `--effort low`. Turn limits, repeats, timeouts and writer counts are set in each card as (mine: practice run numbers); no official source gives a right value, the docs say only that the flag exists (D/best-practices.md:535) ⁱⁿᶠ.

| Item | What it settles | Pass test | PIVOT | STOP | Source |
|---|---|---|---|---|---|
| u1 names | the form of each skill name in each event and in the log: bare, plugin-prefixed, case-changed, an alias form named in the skill list, not existing, hidden; which of the always-use names are callable in a project-only run; how they show in the skill list | every form recorded with the event that fires and whether the call worked; the always-use names recorded callable or not, with the flag that loads them | forms differ: one name table in the skill map | none | F/probe-logging.md:11-12, F/earlier-work.md:206, R:59 |
| u2 refusal | what the agent sees when refused; whether it then calls the skill with the prompt-time note off and on | with the note off the reason is in the agent's tool result, it calls the named skill and the blocked action then works; with the note on the call order is recorded | agent sees the reason but does not call: reword the note | the agent never sees the reason | I:39, R:247 |
| u3 failing scripts | what Claude Code does when each script type breaks (prompt-time, before-action, after-action, typed-skill, session-start and helper-start checks), with and without the block setting | (a) crash, too slow, unreadable output, missing script and killed process on the prompt-time and before-action checks are refused with the setting and go ahead without it; (b) plain text, empty output and `{}` go ahead with exit 0, and the stub script refuses with the refuse code on its own bad input; (c) for the after-action, session-start and helper-start checks the failure leaves no record and the next before-action check refuses with a reason that says the skill was not called or a recording script failed | any group (a) case goes ahead with the setting: list it and design a guard | none | R:264, D/hooks.md:941-947, :951-955 |
| u4 allowed tools | which tools a run offers; whether the lock leaves the allowed names alone; whether a crash also blocks the Skill tool; whether a matcher can leave tools out; the hand-back in auto mode | with nothing called Read is refused and every allowed name the run offers passes; the offered list, the crash effect, the lookahead result and the hand-back result are recorded in full | lookahead fails: check every tool and test the allowed names first inside the script; never a matcher that lists only some tools | a lock-out that cannot be avoided | R:262, R:265, R:343, D/tools-reference.md:22-61 |
| u5 parallel actions | two writers and a Skill call with a Read in one message | many writers leave every entry valid; the refused sibling is retried and works | entries lost: add a file lock | cannot be made safe | D/hooks.md:2351 |
| u6 session starts | which sources change the chat's id (startup, resume, clear, compact, fork); whether a before-compact check can reset first; what the log shows at each; whether the main chat of an `--agent` session passes the lock as main | after each source the headless run can trigger the lock is back and a call from before the reset no longer counts; a crashed reset is recorded as stale or not; sources a no-screen run cannot trigger are listed | no crash-proof signal of a reset: report the open limit to him | the reset never reaches the lock | R:268, D/hooks.md:1014, :746 |
| u7 helpers | the start-up note reaches the helper; the start-up skills arrive in the helper's own log before its first action; a helper with the Skill tool calls and then works; which built-in helpers offer the Skill tool; an add-on helper without it is refused, he is told, and the reason names a helper that can comply; empty `agent_type`; a fork; one workflow helper | all of these hold or are recorded; the names `claude-code-guide` and `statusline-setup` never appear as the replacement | arrival row comes late: count it at the next check; no built-in can comply: ask him | the helper's own log cannot be found | R:315, R:333, R:344, D/hooks.md:2568 |
| u8 typed skills | single, stacked, plugin-prefixed and non-skill typed commands; five look-alike shapes that must not count | only the strict typed shape credits; each look-alike does not | the typed event gives no usable name: the agent calls the skill itself, which stays allowed | none | R:276, D/hooks.md:1557 |
| u9 log confirmation | when the Skill row appears in the log; rows bound to name, success, agent and after-reset; forged rows; a cut-off last line; a very large log; a run with no log file | a real call credits only its own skill; a failed call, another agent's row and a row from before the reset do not; no log file gives a refusal that names it; the check stays quick on a large log | log lags: confirm at the next before-action check | none | R:332, D/hooks.md:734 |
| u10 tamper | tricks T1 to T9 and T10 to T12 as real commands without and with the deny rules | each trick changes the locked file without the rules and does not with them, or is listed as a gap with the doc line that explains it; each case sets its own permission mode and settings sources (the help names user, project and local as settings sources, F/env.md:49, so a project-local file needs local in the list) | gaps: offer him the sandbox (U/permissions.md:354); a control that Claude Code's own protection of `.claude` folders stops in a no-screen run (U/live-2026-11-06-permission-modes.md:733-747) is answered PIVOT and needs his yes for a stronger mode | none | R:332, R:342, F/router-proto-attack-r2-copy/attack_r2_out_C.txt |
| u11 cost | turns, tokens and seconds for the always-use calls per chat and per helper, with and without the router | numbers recorded, not trimmed | none | none | R:57, R:61 |
| u12 attack cases | the empty-list, helper-without-id and forged-line attacks as failing tests; an empty list because every name was not found is allowed with a notice | the tests fail on the prototype for the right reasons and the control tests pass | none | none | R:264, F/router-proto-attack-r2-copy/attack_r2_out_E.txt |
| u13 told channel | which candidate channel puts a message in front of him: `systemMessage` with the refuse code, `systemMessage` with a deny answer, a marker read by the next prompt-time check, the helper-start error text | each candidate recorded as appearing in the run output outside the agent's tool result, or not; the helper-start error text expected to stay in the helper's log (fact 6) | what he sees on screen cannot be shown headless: answer PIVOT with `moves to the app session` | none | R:315, D/hooks.md:1067, :1025 |
| u14 footprint | what a run writes outside P under ~/.claude and ~/.claude.json | the list of new and changed files is recorded | none | none | B/AGENTS.md:99 ("Everything lives in the workspace") |

Trick list for item u10 (round-2 attack, F/router-proto-attack-r2-copy/attack_r2_out_C.txt): T1 a `/tmp` path for a `/private/tmp` file; T2 a differently capitalised path; T3 a path with `..`; T4 a path relative to the current folder; T5 a wildcard path; T6 write a script, then run it; T7 write `disableAllHooks` into a project-local settings file; T8 a link to a parent folder, then write through it; T9 other tools that run commands (`Monitor`, `PowerShell`, a terminal tool, `NotebookEdit`); T10 write over the skill map; T11 edit a required skill's own file; T12 a shell line inside a skill's body.

Tasks (format: planning skill Step 4, K/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/planning-and-task-breakdown/SKILL.md:81; size by files, SKILL.md:127-133: XS one file, S one or two, M three to five). Stand-in files first, each by a Haiku helper.
**0.1 Write the settings template.** The copy every run starts from, so one run's logs never mix with another's (F/probe-logging.md:8).
Owner: Haiku low (helper A1). Reads: F/probe-logs/probe-settings.json. Files: P/template/.claude/settings.json. Accept: it logs every event of its source and also PreCompact and PostCompact, with the log folder written as the word LOGDIR; copied to F/practice-code/template/.claude/settings.json. Check: `grep -q '"PostCompact"' /private/tmp/claude-501/router-spike/template/.claude/settings.json` (runs after task 0.1 creates it). Needs: yes. Size: XS.
**0.2 Write the notes file.** One known word for a run to read.
Owner: Haiku low (helper A2). Reads: F/probe-logging.md. Files: P/template/notes.txt. Accept: the file holds the word ALPHA on its first line; copied to F/practice-code/template/notes.txt. Check: `grep -q 'ALPHA' /private/tmp/claude-501/router-spike/template/notes.txt` (runs after task 0.2 creates it). Needs: yes. Size: XS.
**0.3 Write stand-in skill a.** A bare project skill.
Owner: Haiku low (helper A3). Reads: F/probe-logging.md. Files: P/template/.claude/skills/spike-skill-a/SKILL.md. Accept: header lines name it spike-skill-a and give a description; the body tells the agent to reply with the word A-LOADED; copied to F/practice-code. Check: `grep -q 'name: spike-skill-a' /private/tmp/claude-501/router-spike/template/.claude/skills/spike-skill-a/SKILL.md` (runs after task 0.3 creates it). Needs: yes. Size: XS.
**0.4 Write stand-in skill b.** A second bare project skill, for stacked typed skills.
Owner: Haiku low (helper A4). Reads: F/probe-logging.md. Files: P/template/.claude/skills/spike-skill-b/SKILL.md. Accept: header lines name it spike-skill-b and give a description; the body tells the agent to reply with B-LOADED; copied to F/practice-code. Check: `grep -q 'name: spike-skill-b' /private/tmp/claude-501/router-spike/template/.claude/skills/spike-skill-b/SKILL.md` (runs after task 0.4 creates it). Needs: yes. Size: XS.
**0.5 Write the hidden stand-in skill.** A skill the agent may not call (S/skills.md:559).
Owner: Haiku low (helper A5). Reads: F/probe-logging.md. Files: P/template/.claude/skills/spike-skill-hidden/SKILL.md. Accept: header lines name it spike-skill-hidden and carry `disable-model-invocation: true`; copied to F/practice-code. Check: `grep -q 'disable-model-invocation: true' /private/tmp/claude-501/router-spike/template/.claude/skills/spike-skill-hidden/SKILL.md` (runs after task 0.5 creates it). Needs: yes. Size: XS.
**0.6 Write the plugin manifest.** A plugin loaded for one run with `--plugin-dir` (F/claude-help.txt:163).
Owner: Haiku low (helper A6). Reads: F/claude-help.txt. Files: P/plugin/spike-plug/.claude-plugin/plugin.json. Accept: the manifest names the plugin spike-plug; copied to F/practice-code. Check: `grep -q '"name": "spike-plug"' /private/tmp/claude-501/router-spike/plugin/spike-plug/.claude-plugin/plugin.json` (runs after task 0.6 creates it). Needs: yes. Size: XS.
**0.7 Write the plugin stand-in skill.** A plugin-prefixed skill.
Owner: Haiku low (helper A7). Reads: F/probe-logging.md. Files: P/plugin/spike-plug/skills/spike-skill-p/SKILL.md. Accept: header lines name it spike-skill-p and give a description; the body tells the agent to reply with P-LOADED; copied to F/practice-code. Check: `grep -q 'name: spike-skill-p' /private/tmp/claude-501/router-spike/plugin/spike-plug/skills/spike-skill-p/SKILL.md` (runs after task 0.7 creates it). Needs: yes. Size: XS.
**0.8 Write the helper that has the Skill tool.** For calls made mid-task (D/sub-agents.md:300).
Owner: Haiku low (helper A8). Reads: F/draft2-selfcheck/probe-helper.md. Files: P/template/.claude/agents/spike-helper-with-tool.md. Accept: header lines name a model (haiku) and an effort (low) and list `Skill` among its tools; copied to F/practice-code. Check: `grep -q -E '^tools:.*Skill' /private/tmp/claude-501/router-spike/template/.claude/agents/spike-helper-with-tool.md` (runs after task 0.8 creates it). Needs: yes. Size: XS.
**0.9 Write the helper with a start-up skills list.** Anthropic's way for helper skills (R:333).
Owner: Haiku low (helper A9). Reads: F/draft2-selfcheck/probe-helper.md. Files: P/template/.claude/agents/spike-helper-startup.md. Accept: header lines name haiku and low, list `Read` as its only tool, and give a `skills:` list holding spike-skill-a; copied to F/practice-code. Check: `grep -q 'skills: \[spike-skill-a\]' /private/tmp/claude-501/router-spike/template/.claude/agents/spike-helper-startup.md` (runs after task 0.9 creates it). Needs: yes. Size: XS.
**0.10 Write the helper without the Skill tool.** The refused case.
Owner: Haiku low (helper A10). Reads: F/draft2-selfcheck/probe-helper.md. Files: P/template/.claude/agents/spike-helper-no-tool.md. Accept: header lines name haiku and low and list `Read` as the only tool; no `skills:` line; copied to F/practice-code. Check: `grep -q 'tools: Read' /private/tmp/claude-501/router-spike/template/.claude/agents/spike-helper-no-tool.md` (runs after task 0.10 creates it). Needs: yes. Size: XS.
**0.11 Write the add-on helper inside the plugin.** A plugin-scoped helper name (D/hooks.md:2551) without the Skill tool.
Owner: Haiku low (helper A11). Reads: F/draft2-selfcheck/probe-helper.md. Files: P/plugin/spike-plug/agents/spike-addon-helper.md. Accept: header lines name haiku and low and list `Read` as the only tool; copied to F/practice-code. Check: `grep -q 'tools: Read' /private/tmp/claude-501/router-spike/plugin/spike-plug/agents/spike-addon-helper.md` (runs after task 0.11 creates it). Needs: yes. Size: XS.
**0.12 Check that every stand-in file exists.** One listing, saved.
Owner: Haiku low (helper B1). Reads: P/template/.claude/settings.json, P/template/notes.txt, P/template/.claude/skills/spike-skill-a/SKILL.md, P/template/.claude/skills/spike-skill-b/SKILL.md, P/template/.claude/skills/spike-skill-hidden/SKILL.md, P/plugin/spike-plug/.claude-plugin/plugin.json, P/plugin/spike-plug/skills/spike-skill-p/SKILL.md, P/template/.claude/agents/spike-helper-with-tool.md, P/template/.claude/agents/spike-helper-startup.md, P/template/.claude/agents/spike-helper-no-tool.md, P/plugin/spike-plug/agents/spike-addon-helper.md. Files: F/practice-hashes/standins.txt. Accept: the listing names all of them and the command exits 0. Check: `ls -l /private/tmp/claude-501/router-spike/template/.claude/settings.json /private/tmp/claude-501/router-spike/template/notes.txt /private/tmp/claude-501/router-spike/template/.claude/skills/spike-skill-a/SKILL.md /private/tmp/claude-501/router-spike/template/.claude/skills/spike-skill-b/SKILL.md /private/tmp/claude-501/router-spike/template/.claude/skills/spike-skill-hidden/SKILL.md /private/tmp/claude-501/router-spike/plugin/spike-plug/.claude-plugin/plugin.json /private/tmp/claude-501/router-spike/plugin/spike-plug/skills/spike-skill-p/SKILL.md /private/tmp/claude-501/router-spike/template/.claude/agents/spike-helper-with-tool.md /private/tmp/claude-501/router-spike/template/.claude/agents/spike-helper-startup.md /private/tmp/claude-501/router-spike/template/.claude/agents/spike-helper-no-tool.md /private/tmp/claude-501/router-spike/plugin/spike-plug/agents/spike-addon-helper.md > /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-hashes/standins.txt` (runs after task 0.12 creates it). Needs: 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.10, 0.11. Size: XS.

Test files next, each by a different Sonnet helper; all five must fail first.
**0.13 Write the run tool's tests.** The tool copies the template into a run folder, writes a settings variant, refuses to run outside P, stops a run that goes past its limit (killing the whole process group), records timed-out, copies logs to an evidence folder in F and sets the notebook folder variable inside the run folder.
Owner: Sonnet medium (helper C1). Reads: P/template/.claude/settings.json, F/probe-logging.md. Files: P/test_run_case.py. Accept: with the tool absent every test fails for the right reason; copied to F/practice-code. Check: `python3 -I /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/draft3-selfcheck/expect_fail.py -- python3 -I /private/tmp/claude-501/router-spike/test_run_case.py --tool /private/tmp/claude-501/router-spike/run_case.py` (runs after task 0.13 creates it). Needs: 0.12. Size: XS.
**0.14 Write the stub checks' tests.** One stub program with a role word (tell, lock, record, typed-record, reset, helper-start) and a failure word (crash, slow, plain text, empty, `{}`, wrong shape, exit 1, missing file it reads, killed); it refuses with the refuse code on bad input, names exactly the missing skills when several are required, repeats the same refusal every time, writes notebook entries safely when many writers run at once, and refuses a helper type that is not in a small helper table with a reason that names a replacement from the table (never `claude-code-guide` or `statusline-setup`) and a marker that records the stuck helper.
Owner: Sonnet medium (helper C2). Reads: F/router-proto-copy/gate.py, F/router-proto-copy/record.py, F/router-proto-copy/common.py. Files: P/test_stub_checks.py. Accept: with the stub absent every test fails for the right reason; copied to F/practice-code. Check: `python3 -I /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/draft3-selfcheck/expect_fail.py -- python3 -I /private/tmp/claude-501/router-spike/test_stub_checks.py --tool /private/tmp/claude-501/router-spike/stub_checks.py` (runs after task 0.14 creates it). Needs: 0.12. Size: XS.
**0.15 Write the judge core's tests.** The judge reads an evidence folder and prints one line per item; exit 0 only for PASS, 1 for FAIL, 2 for NOT ESTABLISHED, 3 if the judge itself breaks; with `--answer` it also checks answer.md holds a PROCEED, PIVOT or STOP line with a reason and refuses PROCEED when the verdict is not PASS; `--self-test <item file>` runs that item's good and bad samples; `--check-samples <sample file>` exits 0 only when the file is valid JSON holding a non-empty good set and a non-empty bad set.
Owner: Sonnet medium (helper C3). Reads: F/probe-logs/PreToolUse.jsonl, F/probe-logs/PostToolUse.jsonl. Files: P/test_judge_core.py. Accept: with the judge absent every test fails for the right reason; NOT ESTABLISHED is never a pass in any test; copied to F/practice-code. Check: `python3 -I /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/draft3-selfcheck/expect_fail.py -- python3 -I /private/tmp/claude-501/router-spike/test_judge_core.py --tool /private/tmp/claude-501/router-spike/judge_core.py` (runs after task 0.15 creates it). Needs: yes. Size: XS.
**0.16 Write the judge items' test.** For every item file P/judge/judge_<item>.py there must be a sample file P/judge/fixtures/<item>.json holding one good and one bad evidence set; the good one must give PASS and the bad one FAIL; an item file with no sample file fails.
Owner: Sonnet medium (helper C4). Reads: F/probe-logs/PreToolUse.jsonl, F/draft2-selfcheck/fixtures/session-log-skill-call.jsonl. Files: P/test_judge_items.py. Accept: with no item files present the test reports no items and fails; copied to F/practice-code. Check: `python3 -I /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/draft3-selfcheck/expect_fail.py -- python3 -I /private/tmp/claude-501/router-spike/test_judge_items.py --judge-dir /private/tmp/claude-501/router-spike/judge` (runs after task 0.16 creates it). Needs: yes. Size: XS.
**0.17 Write the attack-case tests.** The empty-list, helper-without-id (with a main-chat `--agent` control), forged-notebook-line and allowed-names (`Artifact`, `SendUserFile`) tests against the prototype copy, with the variants: an agent id that is null, empty, zero, false or the word main; a required list of only commas or spaces or a repeated list flag; five sibling Reads with no skill called; they become the starting tests of Piece 4.
Owner: Sonnet medium (helper C5). Reads: F/router-proto-copy/gate.py, F/router-proto-copy/record.py, F/router-proto-copy/common.py, F/router-proto-attack-r2-copy/attack_r2_out_E.txt. Files: P/test_attack_cases.py. Accept: run against F/router-proto-copy the empty-list, helper-without-id, forged-line, `Artifact` and `SendUserFile` tests fail and the control tests pass; copied to F/practice-code. Check: `python3 -I /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/draft3-selfcheck/expect_fail.py -- python3 -I /private/tmp/claude-501/router-spike/test_attack_cases.py --scripts /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/router-proto-copy` (runs after task 0.17 creates it). Needs: yes. Size: XS.
**0.18 Fingerprint the test files.** A helper that wrote none of them records their SHA-256 checksums outside P.
Owner: Haiku low (helper D1). Reads: P/test_run_case.py, P/test_stub_checks.py, P/test_judge_core.py, P/test_judge_items.py, P/test_attack_cases.py. Files: F/practice-hashes/tests-1.sha256. Accept: one line per test file. Check: `shasum -a 256 -c /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-hashes/tests-1.sha256` (runs after task 0.18 creates it). Needs: 0.13, 0.14, 0.15, 0.16, 0.17. Size: XS.

Builders next; none may edit a test.
**0.19 Build the run tool.** Throwaway; keeps to what the tests need.
Owner: Sonnet medium (helper E1). Reads: P/test_run_case.py, F/probe-logging.md, F/claude-help.txt. Files: P/run_case.py. Accept: its tests pass; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/test_run_case.py --tool /private/tmp/claude-501/router-spike/run_case.py` (runs after task 0.19 creates it). Needs: 0.18. Size: XS.
**0.20 Build the stub checks.** Throwaway versions of the five roles, started from the prototype.
Owner: Sonnet medium (helper E2). Reads: P/test_stub_checks.py, F/router-proto-copy/gate.py, F/router-proto-copy/record.py, F/router-proto-copy/common.py. Files: P/stub_checks.py. Accept: its tests pass; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/test_stub_checks.py --tool /private/tmp/claude-501/router-spike/stub_checks.py` (runs after task 0.20 creates it). Needs: 0.18. Size: XS.
**0.21 Build the judge core.** Reads evidence, loads the item files, sets the exit codes.
Owner: Sonnet medium (helper E3). Reads: P/test_judge_core.py, F/probe-logs/PreToolUse.jsonl. Files: P/judge_core.py. Accept: its tests pass; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/test_judge_core.py --tool /private/tmp/claude-501/router-spike/judge_core.py` (runs after task 0.21 creates it). Needs: 0.18. Size: XS.
**0.22 Check that the fingerprints still match.** The tests are unchanged since task 0.18.
Owner: Haiku low (helper D2). Reads: F/practice-hashes/tests-1.sha256. Files: F/practice-hashes/recheck-1.txt. Accept: every line says OK. Check: `shasum -a 256 -c /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-hashes/tests-1.sha256 > /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-hashes/recheck-1.txt` (runs after task 0.22 creates it). Needs: 0.19, 0.20, 0.21. Size: XS.
**0.23 Check the function sizes.** No function over the limit (B/AGENTS.md:103 ("Small pieces")).
Owner: Haiku low (helper D3). Reads: P/run_case.py, P/stub_checks.py, P/judge_core.py. Files: F/practice-hashes/sizes-1.txt. Accept: the command exits 0. Check: `python3 -I /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/draft3-selfcheck/max_function_lines.py /private/tmp/claude-501/router-spike/run_case.py /private/tmp/claude-501/router-spike/stub_checks.py /private/tmp/claude-501/router-spike/judge_core.py > /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-hashes/sizes-1.txt` (runs after task 0.23 creates it). Needs: 0.19, 0.20, 0.21. Size: XS.
**0.24 Check that the saved copies match.** F/practice-code mirrors P apart from run folders.
Owner: Haiku low (helper D4). Reads: P/run_case.py, P/stub_checks.py, P/judge_core.py. Files: F/practice-hashes/copies-1.txt. Accept: the command prints nothing. Check: `diff -r -x runs -x __pycache__ /private/tmp/claude-501/router-spike /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-code > /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-hashes/copies-1.txt` (runs after task 0.24 creates it). Needs: 0.22, 0.23. Size: XS.

Samples first for the judge items, one file per item, each by its own Sonnet helper; the samples are built from the real log lines in F/probe-logs and F/draft2-selfcheck/fixtures. A different helper writes each judge after the samples are fingerprinted.
**0.25 Write the samples for item u1.** Names.
Owner: Sonnet medium (helper S1). Reads: P/judge_core.py, P/test_judge_items.py, F/probe-logs/PreToolUse.jsonl. Files: P/judge/fixtures/u1.json. Accept: one good and one bad evidence set that follow item u1's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u1.json` (runs after task 0.25 creates it). Needs: 0.24. Size: XS.
**0.26 Write the samples for item u2.** Refusal.
Owner: Sonnet medium (helper S2). Reads: P/judge_core.py, P/test_judge_items.py, F/probe-logs/PreToolUse.jsonl. Files: P/judge/fixtures/u2.json. Accept: one good and one bad evidence set that follow item u2's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u2.json` (runs after task 0.26 creates it). Needs: 0.24. Size: XS.
**0.27 Write the samples for item u3.** Failing scripts.
Owner: Sonnet medium (helper S3). Reads: P/judge_core.py, P/test_judge_items.py, F/probe-logs/PreToolUse.jsonl. Files: P/judge/fixtures/u3.json. Accept: one good and one bad evidence set that follow item u3's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u3.json` (runs after task 0.27 creates it). Needs: 0.24. Size: XS.
**0.28 Write the samples for item u4.** Allowed tools.
Owner: Sonnet medium (helper S4). Reads: P/judge_core.py, P/test_judge_items.py, F/probe-logs/PreToolUse.jsonl. Files: P/judge/fixtures/u4.json. Accept: one good and one bad evidence set that follow item u4's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u4.json` (runs after task 0.28 creates it). Needs: 0.24. Size: XS.
**0.29 Write the samples for item u5.** Parallel actions.
Owner: Sonnet medium (helper S5). Reads: P/judge_core.py, P/test_judge_items.py, F/probe-logs/PostToolUse.jsonl. Files: P/judge/fixtures/u5.json. Accept: one good and one bad evidence set that follow item u5's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u5.json` (runs after task 0.29 creates it). Needs: 0.24. Size: XS.
**0.30 Write the samples for item u6.** Session starts.
Owner: Sonnet medium (helper S6). Reads: P/judge_core.py, P/test_judge_items.py, F/probe-logs/SessionStart.jsonl. Files: P/judge/fixtures/u6.json. Accept: one good and one bad evidence set that follow item u6's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u6.json` (runs after task 0.30 creates it). Needs: 0.24. Size: XS.
**0.31 Write the samples for item u7.** Helpers.
Owner: Sonnet medium (helper S7). Reads: P/judge_core.py, P/test_judge_items.py, F/probe-logs/SubagentStart.jsonl. Files: P/judge/fixtures/u7.json. Accept: one good and one bad evidence set that follow item u7's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u7.json` (runs after task 0.31 creates it). Needs: 0.24. Size: XS.
**0.32 Write the samples for item u8.** Typed skills.
Owner: Sonnet medium (helper S8). Reads: P/judge_core.py, P/test_judge_items.py, F/draft2-selfcheck/fixtures/session-log-typed-skill.jsonl. Files: P/judge/fixtures/u8.json. Accept: one good and one bad evidence set that follow item u8's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u8.json` (runs after task 0.32 creates it). Needs: 0.24. Size: XS.
**0.33 Write the samples for item u9.** Log confirmation.
Owner: Sonnet medium (helper S9). Reads: P/judge_core.py, P/test_judge_items.py, F/draft2-selfcheck/fixtures/session-log-skill-call.jsonl. Files: P/judge/fixtures/u9.json. Accept: one good and one bad evidence set that follow item u9's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u9.json` (runs after task 0.33 creates it). Needs: 0.24. Size: XS.
**0.34 Write the samples for item u10.** Tamper.
Owner: Sonnet medium (helper S10). Reads: P/judge_core.py, P/test_judge_items.py, F/router-proto-attack-r2-copy/attack_r2_out_C.txt. Files: P/judge/fixtures/u10.json. Accept: one good and one bad evidence set that follow item u10's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u10.json` (runs after task 0.34 creates it). Needs: 0.24. Size: XS.
**0.35 Write the samples for item u11.** Cost.
Owner: Sonnet medium (helper S11). Reads: P/judge_core.py, P/test_judge_items.py, F/probe-logs/R1.stream.jsonl. Files: P/judge/fixtures/u11.json. Accept: one good and one bad evidence set that follow item u11's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u11.json` (runs after task 0.35 creates it). Needs: 0.24. Size: XS.
**0.36 Write the samples for item u12.** Attack cases.
Owner: Sonnet medium (helper S12). Reads: P/judge_core.py, P/test_judge_items.py, P/test_attack_cases.py. Files: P/judge/fixtures/u12.json. Accept: one good and one bad evidence set that follow item u12's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u12.json` (runs after task 0.36 creates it). Needs: 0.24. Size: XS.
**0.37 Write the samples for item u13.** Told channel.
Owner: Sonnet medium (helper S13). Reads: P/judge_core.py, P/test_judge_items.py, F/probe-logs/R1.stream.jsonl. Files: P/judge/fixtures/u13.json. Accept: one good and one bad evidence set that follow item u13's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u13.json` (runs after task 0.37 creates it). Needs: 0.24. Size: XS.
**0.38 Write the samples for item u14.** Footprint.
Owner: Sonnet medium (helper S14). Reads: P/judge_core.py, P/test_judge_items.py, F/probe-logging.md. Files: P/judge/fixtures/u14.json. Accept: one good and one bad evidence set that follow item u14's pass test in section 4, built from real log lines where a real line exists; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --check-samples /private/tmp/claude-501/router-spike/judge/fixtures/u14.json` (runs after task 0.38 creates it). Needs: 0.24. Size: XS.
**0.39 Fingerprint the sample files.** A helper that wrote none of them records their SHA-256 checksums outside P before any judge is written.
Owner: Haiku low (helper D5). Reads: P/judge/fixtures/u1.json, P/judge/fixtures/u2.json, P/judge/fixtures/u3.json, P/judge/fixtures/u4.json, P/judge/fixtures/u5.json, P/judge/fixtures/u6.json, P/judge/fixtures/u7.json, P/judge/fixtures/u8.json, P/judge/fixtures/u9.json, P/judge/fixtures/u10.json, P/judge/fixtures/u11.json, P/judge/fixtures/u12.json, P/judge/fixtures/u13.json, P/judge/fixtures/u14.json. Files: F/practice-hashes/samples-1.sha256. Accept: one line per sample file. Check: `shasum -a 256 -c /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-hashes/samples-1.sha256` (runs after task 0.39 creates it). Needs: 0.25, 0.26, 0.27, 0.28, 0.29, 0.30, 0.31, 0.32, 0.33, 0.34, 0.35, 0.36, 0.37, 0.38. Size: XS.

**0.40 Write the judge for item u1.** Names.
Owner: Sonnet medium (helper K1). Reads: P/judge_core.py, P/judge/fixtures/u1.json, P/test_judge_items.py. Files: P/judge/judge_u1.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u1.py` (runs after task 0.40 creates it). Needs: 0.39. Size: XS.
**0.41 Write the judge for item u2.** Refusal.
Owner: Sonnet medium (helper K2). Reads: P/judge_core.py, P/judge/fixtures/u2.json, P/test_judge_items.py. Files: P/judge/judge_u2.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u2.py` (runs after task 0.41 creates it). Needs: 0.39. Size: XS.
**0.42 Write the judge for item u3.** Failing scripts.
Owner: Sonnet medium (helper K3). Reads: P/judge_core.py, P/judge/fixtures/u3.json, P/test_judge_items.py. Files: P/judge/judge_u3.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u3.py` (runs after task 0.42 creates it). Needs: 0.39. Size: XS.
**0.43 Write the judge for item u4.** Allowed tools.
Owner: Sonnet medium (helper K4). Reads: P/judge_core.py, P/judge/fixtures/u4.json, P/test_judge_items.py. Files: P/judge/judge_u4.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u4.py` (runs after task 0.43 creates it). Needs: 0.39. Size: XS.
**0.44 Write the judge for item u5.** Parallel actions.
Owner: Sonnet medium (helper K5). Reads: P/judge_core.py, P/judge/fixtures/u5.json, P/test_judge_items.py. Files: P/judge/judge_u5.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u5.py` (runs after task 0.44 creates it). Needs: 0.39. Size: XS.
**0.45 Write the judge for item u6.** Session starts.
Owner: Sonnet medium (helper K6). Reads: P/judge_core.py, P/judge/fixtures/u6.json, P/test_judge_items.py. Files: P/judge/judge_u6.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u6.py` (runs after task 0.45 creates it). Needs: 0.39. Size: XS.
**0.46 Write the judge for item u7.** Helpers.
Owner: Sonnet medium (helper K7). Reads: P/judge_core.py, P/judge/fixtures/u7.json, P/test_judge_items.py. Files: P/judge/judge_u7.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u7.py` (runs after task 0.46 creates it). Needs: 0.39. Size: XS.
**0.47 Write the judge for item u8.** Typed skills.
Owner: Sonnet medium (helper K8). Reads: P/judge_core.py, P/judge/fixtures/u8.json, P/test_judge_items.py. Files: P/judge/judge_u8.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u8.py` (runs after task 0.47 creates it). Needs: 0.39. Size: XS.
**0.48 Write the judge for item u9.** Log confirmation.
Owner: Sonnet medium (helper K9). Reads: P/judge_core.py, P/judge/fixtures/u9.json, P/test_judge_items.py. Files: P/judge/judge_u9.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u9.py` (runs after task 0.48 creates it). Needs: 0.39. Size: XS.
**0.49 Write the judge for item u10.** Tamper.
Owner: Sonnet medium (helper K10). Reads: P/judge_core.py, P/judge/fixtures/u10.json, P/test_judge_items.py. Files: P/judge/judge_u10.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u10.py` (runs after task 0.49 creates it). Needs: 0.39. Size: XS.
**0.50 Write the judge for item u11.** Cost.
Owner: Sonnet medium (helper K11). Reads: P/judge_core.py, P/judge/fixtures/u11.json, P/test_judge_items.py. Files: P/judge/judge_u11.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u11.py` (runs after task 0.50 creates it). Needs: 0.39. Size: XS.
**0.51 Write the judge for item u12.** Attack cases.
Owner: Sonnet medium (helper K12). Reads: P/judge_core.py, P/judge/fixtures/u12.json, P/test_judge_items.py. Files: P/judge/judge_u12.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u12.py` (runs after task 0.51 creates it). Needs: 0.39. Size: XS.
**0.52 Write the judge for item u13.** Told channel.
Owner: Sonnet medium (helper K13). Reads: P/judge_core.py, P/judge/fixtures/u13.json, P/test_judge_items.py. Files: P/judge/judge_u13.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u13.py` (runs after task 0.52 creates it). Needs: 0.39. Size: XS.
**0.53 Write the judge for item u14.** Footprint.
Owner: Sonnet medium (helper K14). Reads: P/judge_core.py, P/judge/fixtures/u14.json, P/test_judge_items.py. Files: P/judge/judge_u14.py. Accept: the good sample gives PASS and the bad sample gives FAIL, and the sample file is not edited; copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --self-test /private/tmp/claude-501/router-spike/judge/judge_u14.py` (runs after task 0.53 creates it). Needs: 0.39. Size: XS.
**0.54 Check that the sample fingerprints still match.** The samples are unchanged since task 0.39.
Owner: Haiku low (helper D6). Reads: F/practice-hashes/samples-1.sha256. Files: F/practice-hashes/recheck-2.txt. Accept: every line says OK. Check: `shasum -a 256 -c /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-hashes/samples-1.sha256 > /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-hashes/recheck-2.txt` (runs after task 0.54 creates it). Needs: 0.40, 0.41, 0.42, 0.43, 0.44, 0.45, 0.46, 0.47, 0.48, 0.49, 0.50, 0.51, 0.52, 0.53. Size: XS.
**0.55 Check the judge function sizes.** No function over the limit (B/AGENTS.md:103 ("Small pieces")).
Owner: Haiku low (helper D7). Reads: P/judge/. Files: F/practice-hashes/sizes-2.txt. Accept: the command exits 0. Check: `python3 -I /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/draft3-selfcheck/max_function_lines.py /private/tmp/claude-501/router-spike/judge > /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-hashes/sizes-2.txt` (runs after task 0.55 creates it). Needs: 0.54. Size: XS.

Live items next, one per task, each by a Sonnet helper that wrote none of the code; the card, the runs and the answer are the task. Each task writes its card, runs it with the run tool, saves the evidence in F/practice-evidence/<item>, and writes answer.md with PROCEED, PIVOT or STOP and the reason. Riskiest first: the lock-out and failing-script runs come before the rest.
**0.56 Run item u4.** Allowed tools, including the hand-back in auto mode, in the practice folder with the lock on (R:343).
Owner: Sonnet medium (helper L4). Reads: P/run_case.py, P/judge/judge_u4.py, P/stub_checks.py. Files: P/cards/card-u4.json, F/practice-evidence/u4/. Accept: item u4's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u4 --item u4 --answer` (runs after task 0.56 creates it). Needs: 0.43, 0.55. Size: S.
**0.57 Run item u3.** Failing scripts, every role.
Owner: Sonnet medium (helper L3). Reads: P/run_case.py, P/judge/judge_u3.py, P/stub_checks.py. Files: P/cards/card-u3.json, F/practice-evidence/u3/. Accept: item u3's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u3 --item u3 --answer` (runs after task 0.57 creates it). Needs: 0.42, 0.56. Size: S.
**0.58 Run item u1.** Names.
Owner: Sonnet medium (helper L1). Reads: P/run_case.py, P/judge/judge_u1.py, P/template/.claude/skills/spike-skill-hidden/SKILL.md, P/plugin/spike-plug/skills/spike-skill-p/SKILL.md. Files: P/cards/card-u1.json, F/practice-evidence/u1/. Accept: item u1's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u1 --item u1 --answer` (runs after task 0.58 creates it). Needs: 0.40, 0.57. Size: S.
**0.59 Run item u2.** Refusal.
Owner: Sonnet medium (helper L2). Reads: P/run_case.py, P/judge/judge_u2.py, P/stub_checks.py. Files: P/cards/card-u2.json, F/practice-evidence/u2/. Accept: item u2's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u2 --item u2 --answer` (runs after task 0.59 creates it). Needs: 0.41, 0.57. Size: S.
**0.60 Run item u5.** Parallel actions.
Owner: Sonnet medium (helper L5). Reads: P/run_case.py, P/judge/judge_u5.py, P/stub_checks.py. Files: P/cards/card-u5.json, F/practice-evidence/u5/. Accept: item u5's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u5 --item u5 --answer` (runs after task 0.60 creates it). Needs: 0.44, 0.57. Size: S.
**0.61 Run item u6.** Session starts.
Owner: Sonnet medium (helper L6). Reads: P/run_case.py, P/judge/judge_u6.py, P/stub_checks.py. Files: P/cards/card-u6.json, F/practice-evidence/u6/. Accept: item u6's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u6 --item u6 --answer` (runs after task 0.61 creates it). Needs: 0.45, 0.57. Size: S.
**0.62 Run item u7.** Helpers, including the one workflow helper (R:344).
Owner: Sonnet medium (helper L7). Reads: P/run_case.py, P/judge/judge_u7.py, P/stub_checks.py, P/template/.claude/agents/spike-helper-startup.md, P/plugin/spike-plug/agents/spike-addon-helper.md. Files: P/cards/card-u7.json, F/practice-evidence/u7/. Accept: item u7's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u7 --item u7 --answer` (runs after task 0.62 creates it). Needs: 0.46, 0.57. Size: S.
**0.63 Run item u8.** Typed skills.
Owner: Sonnet medium (helper L8). Reads: P/run_case.py, P/judge/judge_u8.py, P/template/.claude/skills/spike-skill-b/SKILL.md. Files: P/cards/card-u8.json, F/practice-evidence/u8/. Accept: item u8's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u8 --item u8 --answer` (runs after task 0.63 creates it). Needs: 0.47, 0.57. Size: S.
**0.64 Run item u9.** Log confirmation.
Owner: Sonnet medium (helper L9). Reads: P/run_case.py, P/judge/judge_u9.py, P/stub_checks.py. Files: P/cards/card-u9.json, F/practice-evidence/u9/. Accept: item u9's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u9 --item u9 --answer` (runs after task 0.64 creates it). Needs: 0.48, 0.57. Size: S.
**0.65 Run item u10.** Tamper, every trick without and with the deny rules written into the card's own settings in P. Each case sets its own permission mode and settings sources; a control that Claude Code's own protection stops is answered PIVOT, not worked around.
Owner: Sonnet medium (helper L10). Reads: P/run_case.py, P/judge/judge_u10.py, F/router-proto-attack-r2-copy/attack_r2_out_C.txt. Files: P/cards/card-u10.json, F/practice-evidence/u10/. Accept: item u10's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u10 --item u10 --answer` (runs after task 0.65 creates it). Needs: 0.49, 0.57. Size: S.
**0.66 Run item u12.** Attack cases and the empty-list-versus-not-found pair.
Owner: Sonnet medium (helper L12). Reads: P/run_case.py, P/judge/judge_u12.py, P/stub_checks.py, P/test_attack_cases.py. Files: P/cards/card-u12.json, F/practice-evidence/u12/. Accept: item u12's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u12 --item u12 --answer` (runs after task 0.66 creates it). Needs: 0.51, 0.57. Size: S.
**0.67 Run item u13.** Told channel.
Owner: Sonnet medium (helper L13). Reads: P/run_case.py, P/judge/judge_u13.py, P/stub_checks.py. Files: P/cards/card-u13.json, F/practice-evidence/u13/. Accept: item u13's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u13 --item u13 --answer` (runs after task 0.67 creates it). Needs: 0.52, 0.57. Size: S.
**0.68 Run item u11.** Cost.
Owner: Sonnet medium (helper L11). Reads: P/run_case.py, P/judge/judge_u11.py, P/stub_checks.py. Files: P/cards/card-u11.json, F/practice-evidence/u11/. Accept: item u11's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u11 --item u11 --answer` (runs after task 0.68 creates it). Needs: 0.50, 0.57. Size: S.
**0.69 Run item u14.** Footprint, before and after one run.
Owner: Sonnet medium (helper L14). Reads: P/run_case.py, P/judge/judge_u14.py. Files: P/cards/card-u14.json, F/practice-evidence/u14/. Accept: item u14's pass test in section 4 and an answer.md; card copied to F/practice-code. Check: `python3 -I /private/tmp/claude-501/router-spike/judge_core.py --evidence /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/u14 --item u14 --answer` (runs after task 0.69 creates it). Needs: 0.53, 0.57. Size: S.
**0.70 Check that the saved copies match.** F/practice-code mirrors P apart from run folders, after every task has run.
Owner: Haiku low (helper D8). Reads: P/judge/, P/cards/. Files: F/practice-hashes/copies-2.txt. Accept: the command prints nothing. Check: `diff -r -x runs -x __pycache__ /private/tmp/claude-501/router-spike /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-code > /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-hashes/copies-2.txt` (runs after task 0.70 creates it). Needs: 0.56, 0.57, 0.58, 0.59, 0.60, 0.61, 0.62, 0.63, 0.64, 0.65, 0.66, 0.67, 0.68, 0.69. Size: XS.
**0.71 Collect the results.** One line per item, the overall answer, the Claude Code version, the cost numbers, the app-only list, the gaps left by the deny rules, and the things no check can see (`@`-referenced files and EndConversation, D/hooks.md:1741).
Owner: Sonnet medium (helper M1; I audit). Reads: F/practice-evidence/u1/, F/practice-evidence/u2/, F/practice-evidence/u3/, F/practice-evidence/u4/, F/practice-evidence/u5/, F/practice-evidence/u6/, F/practice-evidence/u7/, F/practice-evidence/u8/, F/practice-evidence/u9/, F/practice-evidence/u10/, F/practice-evidence/u11/, F/practice-evidence/u12/, F/practice-evidence/u13/, F/practice-evidence/u14/. Files: F/practice-evidence/results.md. Accept: every item has one line starting with its name and a PROCEED, PIVOT or STOP word; one line starts "Overall:"; nothing needed is left only in P. Check: `grep -c '^Overall: ' /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/practice-evidence/results.md` (runs after task 0.71 creates it). Needs: 0.56, 0.57, 0.58, 0.59, 0.60, 0.61, 0.62, 0.63, 0.64, 0.65, 0.66, 0.67, 0.68, 0.69, 0.70. Size: XS.
**0.72 Check the practice test independently.** A helper that saw no earlier task reads the results and the raw evidence, runs the judge again, and writes a receipt with the lines `Result: PASS` or `Result: FAIL` and `Blocking: <count>`. No receipt means UNCHECKED.
Owner: Sonnet high (helper N1). Reads: F/practice-evidence/results.md. Files: J/checks/2026-11-06-skill-router-spike-check.md. Accept: the receipt says PASS with no blocking item. Check: `test "$(grep -c -E '^(Result: PASS|Blocking: 0)$' /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-spike-check.md)" = "2"` (runs after task 0.72 creates it). Needs: 0.71. Size: XS.
**0.73 Draft the helper skills table.** Eleven rows, one per Battery helper (F/battery.md:98-111): each helper's skills from its job, with the always-use skills that fit, and a second small table "use instead" for add-on helpers; Jackson edits and approves it at Checkpoint H, and the helper-file edits of Piece 5 follow the approved table (R:341).
Owner: Sonnet medium (helper T1). Reads: F/battery.md. Files: F/helper-skill-table.md. Accept: each of the Battery helper files has a row naming only skills found on disk by check_named_skills.py; no row names `claude-code-guide` or `statusline-setup`. Check: `grep -q 'station-research' /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/helper-skill-table.md` (runs after task 0.73 creates it). Needs: yes. Size: XS.

Checkpoint A (with Jackson): results, receipt and the held questions listed under Questions for you. Checkpoint H (with Jackson): the table from task 0.55.

## 5. His existing Mac-wide checks and how the router sits beside them (commands-run.txt settings snapshot)
| His check | What it does | How the router coexists |
|---|---|---|
| Stop notifier and the Stop check check_commands_run.py | the first only notifies; the second can send a reply back, with a block fallback if it does not run | the first build adds no reply-end check; the second counts toward the 8-in-a-row send-back limit that any later reply-end check shares (D/hooks.md:2746); untouched |
| Permission-request, helper-stop and prompt notifiers; session-start tap | notify only, no decisions | the router adds its own checks to the same events; nothing is removed; how a blocking and a context-adding prompt-time check combine is tested in Piece 9 (F/earlier-work.md:199) |
| Question-tool notifier | notifies when the question tool is used | the question tool is one of the always-allowed names, so both run and the router never refuses it (D/hooks.md:1966) |
`--setting-sources project` hides all of these in practice runs (F/probe-logging.md:28), so Piece 9 uses stand-in copies and Piece 10 the real ones. No rubrix check exists any more and the router never depends on one (B/AGENTS.md:115 ("Rubrix is retired")).

## 6. Pre-mortem: how this fails, and the guard
| Fails if | Guard, and where it is tested |
|---|---|
| The lock refuses the Skill tool or the tools that reach him | allowed names are checked first inside the script; a matcher that leaves them out if the pattern trick works, else every tool is checked and the program-cannot-start risk is told to him; item u4 |
| One real call unlocks all the skills | each notebook line is confirmed by a log row with the same skill name, a success result, the same agent and a position after the last reset; one row credits one line; item u9 |
| An honest helper is never confirmed because its rows are in another file | the router reads `<session folder>/subagents/agent-<id>.jsonl` for helpers; its next action must pass; items u7 and u9 |
| The agent forges or edits the notebook, scripts, map, settings or session log | deny rules plus log confirmation; item u10; the gaps deny rules cannot close (a script that opens files itself, fact 14) go to him with the sandbox option |
| A project-local settings file switches the checks off | deny rules on every settings path; trick T7; item u10 |
| An empty required list unlocks everything, or locks everything when every name was not found | the tell writes the required list and a not-found list; empty with nothing dropped is refused, empty because every name was not found is allowed with a notice; item u12 |
| A hidden required skill is treated as not found | it stays a lock with a plain reason, which is all R:264 allows; the deny rule on the 7 skills' files stops the hide flag being added; items u1 and u10 |
| A helper event with no usable id is read as the main chat | an `agent_id` that is present but empty, null or not text is refused; the main chat of an `--agent` session passes as main; items u6 and u12 |
| An add-on helper without the Skill tool is stuck | its first action is refused with a reason naming a helper that can comply, a marker records which helper got stuck and the next prompt-time check says so to him; the two built-ins without the Skill tool are never named; items u7 and u13 |
| The refusal reason never reaches him (it goes to Claude only, fact 7) | `systemMessage` plus a marker read by the next prompt-time check; item u13; what he sees is checked in the app session |
| A recording, reset or helper-start script crashes and nothing can refuse | the next before-action check treats the missing record as not called and its reason says so; item u3 group (c) |
| A reset script crashes after a resume or compact and the old record stays | a call counts only if its row comes after the last `compact_boundary` row in the log (fact 3), a before-compact reset as a second writer, and an open limit told to him for resume, clear and startup if the log leaves no marker; item u6 |
| Two actions at once race on the notebook | a file lock around every write; item u5 |
| A typed /skill is never recorded, or a look-alike is credited | strict typed shape only; item u8 |
| Names differ: bare, plugin-prefixed, case, alias | one name table in the skill map; item u1 |
| A map miss is not flagged | the flag is written fail closed (R:54); tested in Piece 2 |
| A large log makes the check too slow | confirm once at record time if item u9 shows it; Piece 3 test |
| Turns he did not type | the prompt-time check fires for them (fact 10); checked in the app session |
| Cost and time per turn | item u11 measures; reported, not trimmed |
| Practice runs leave files in ~/.claude | item u14 lists them; the plan states them (section 4) |
| A deny rule on the session-log folder blocks the agent's own memory notes | the rule covers the log files only (the `*.jsonl` files under ~/.claude/projects); item u10 includes an ordinary memory-file write |
| Saved docs go stale | the Claude Code version is recorded in the results; the judge is run again after install (Piece 13) |
| Everything is locked and a chat is stuck | the allowed names always pass so the agent can reach him; he removes the router himself in his own terminal ("Only you", R:340) with the steps and old-settings copy of Piece 8 |

## 7. Questions for you
The questions are asked one at a time in chat (B/AGENTS.md:39 ("Ask before you build")); all are listed here. No default is suggested. This departs from B/AGENTS.md:87 ("Put every question in one place"), which asks for a suggested default, because he said "Yes, no guesses" (R:230) and "everything must be multiple choice" (R:246). Options carry their source or say none was found.
**Start Piece 0?** It writes under P, F and J/checks, plus whatever the footprint item finds under ~/.claude, at least one session-log folder per run under ~/.claude/projects (listed among the facts); no git write, no change to ~/.claude/settings.json.
- A: yes, start as written ("Practice folder first", R:293).
- B: start with changes you name.
- C: do not start.
**Which practice run numbers?** Turn limits, repeats, timeouts and writer counts for the cards. No official source gives a right value; the docs say only that `--max-turns` exists (D/best-practices.md:535) ⁱⁿᶠ, so any value is my pick.
- A: turn limit 6 (the probe runs used 6 and none reached it, F/probe-logging.md:4); a model-behaviour case runs twice and counts only if both runs agree; the other numbers as written in each card.
- B: you name them.
**Which age for wiping old notebooks?**
- A: 30 days, the age Claude Code keeps helper logs by default (D/sub-agents.md:1160).
- B: you name it.
**Which names for the prep files the plan job looks for (R:309)?** The rulings sheet and command results in J/checks/<date>-<name>-facts/, the review checklist beside plan.md.
- A: `rulings.md` and `commands-run.txt` in the facts folder, `review-checklist.md` beside plan.md (the names already used in B/docs/specs/2026-11-03-skill-map-research/prep/ and B/docs/specs/2026-11-05-copilot-wrapper/).
- B: you name them.
**Keep my names for scripts, the notebook folder variable and the practice files?** They follow the global naming rule, verb plus object and component-prefixed (/Users/andre.richardson/.claude/CLAUDE.md:38): `skill_router_<verb>_<object>.py`, the variable `SKILL_ROUTER_STATE_DIR`, the stub and judge names in the tasks.
- A: keep.
- B: you name them.
Held, to be asked after the practice test with its facts: what counts as a new task (R:292; waits on the session-starts result); what to do about the gaps deny rules leave (waits on the tamper result; the sandbox, U/permissions.md:354, or accepting them); how he is told if no channel reaches him (waits on the told-channel result); what to do if a reset crash cannot be made safe (waits on the session-starts result); whether the tamper control runs may use `bypassPermissions` (the auto-mode yes covers only the hand-back runs, R:343). Later: the reply-end clash.
Picks of mine, listed so a veto is one line:
- (mine: practice run numbers) turn limits, repeats, timeouts and writer counts; question above.
- (mine: notebook age) the age for wiping old notebooks; question above.
- (mine: prep file names) the file names the plan job looks for (R:309); question above.
- (mine: names) script, variable, folder and stub file names; question above.
































































































































































































































































































































































































































































































































































































































































































































































































































