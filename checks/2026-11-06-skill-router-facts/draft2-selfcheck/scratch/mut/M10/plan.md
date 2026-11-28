# Plan: skill router first build, from the practice test to running live (draft 2, 2026-11-06)

Reviewed by: nobody yet. "(mine)" marks my pick, not his; each pick is listed in Q1 or H9 in section 7 for him to keep or change. Nothing is built or touched yet: Q1 asks whether Piece 0 may start. Tasks live in this file, not in tasks/todo.md (the planning skill allows a project to choose: K/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/planning-and-task-breakdown/SKILL.md:161). His rule: "You will have a plan in place that guides every single sequential step that you take, scoped out before you touch anything in this system. No exceptions." (R:253)

## Path roots
- J = /Users/andre.richardson/Documents/jackson-richards
- B = J/pv-arichards/battery-harness
- OUT = B/docs/specs/2026-11-06-skill-router (this folder)
- I = B/docs/intent/skill-router.md; R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md (his answers)
- F = J/checks/2026-11-06-skill-router-facts; F/draft2-selfcheck/ holds commands-run.txt (every command run for this draft), `fixtures/` (session-log rows saved from ~/.claude/projects), findings-map.md (round-1 findings and where each is fixed)
- K = /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm (saved skill copies)
- P = /private/tmp/claude-501/router-spike (practice folder, created by task 0.1); E = J/checks/2026-11-06-skill-router-spike (results copy, created by task 0.14)

## Words (beyond the Words list in spec.md)
- **Matcher**: the part of a check's setting that says which actions it applies to. **Preload**: a helper file's list of skills loaded into the helper at start with no Skill call (F/docs.md:138).
- **Practice run**: one headless Claude Code run in a copy of the practice folder, with its own settings and logs. **Run card**: a small file listing the runs of one task. **Judge**: P/spike_check.py, which reads the logs and says PASS, FAIL or NOT ESTABLISHED.
- **Source ids** in tables: Q = his decision number (I:39-53), R = a record line, U = a Piece 0 item, C-, P and G- = round-1 finding ids, listed in F/draft2-selfcheck/findings-map.md. **Stand-in**: a throwaway copy of something real. **Saved sample**: a real log line kept in F. **Held question**: one that needs Piece 0 facts; it goes to him at Checkpoint A.

## 1. His decisions this plan carries out (exact words)
- 2026-11-06, first build: "Name it + basic lock" (R:308); writing a plan stays locked until the prep files exist: "Yes, catch it now" (R:309); the map: "tools/skill_map.json" (R:310); tampering: "Both" (R:296); helpers: "Give them the tool" (R:297); practice test: "Practice folder first" (R:293), so the app session and the Mac-wide step follow it, each settings change needing his yes. The Unlock design is deferred (his words in spec.md section 7, R:307).
- 2026-11-05: Q1 to Q15 in I:39-53 apply, as limited to the first build in spec.md section 1. The one no-block case, and the rest: "that skill checking script is the one exception where if the skill cannot be found, you don't block, you just tell me so I can fix it." and "Everything else is fail close." (R:264). Q6 "Above + tool loader" (R:262), Q8 "Missing + per task" (R:268), Q13 "Small slice, both. get the mvp working now first and then add more" (R:280).
- 2026-11-06, his rule for clashes, applied in this plan: "going forward, go with whatever Anth recommends if it conflicts with something i state that i want. if it advises how to do something diff then follow its advice. but tell me so i may approve otherwise thats you making decisions from me" (R:301). Where it applies: tamper deny rules (U10), and the reply-end clash (Later, spec.md section 7).
- His wording rule: "non tech lang only" (R:289). Questions are multiple choice, carry sourced facts and suggest no default: no-guess rule, M:28 and M:38. Carried approvals I:61-64 are kept (spec.md section 1).

## 2. Facts (each opened or run this session)
1. Claude Code 2.1.316 is installed; the block setting needs 2.1.295 or later, so it is supported; its behaviour in a run is untested (F/env.md:4, :8).
2. A skill call reaches the before-action check as tool `Skill` with input `{"skill": NAME}`; the after-action check also fires with `{"success": true, "commandName": NAME}`. Seen only for a bare project skill. Whether a failed call fires anything is not established (F/probe-logging.md:11-12, :27).
3. The session log holds a row for each agent-made Skill call, and its id equals the before-action check's `tool_use_id`. A typed /skill leaves a user row with `<command-name>/probe-skill</command-name>` (leading slash), while the typed-command event's name has none (commands-run.txt; F/probe-logging.md:15). The docs say the log is written in the background and may lag (F/unlock-research/anthropic.md:150).
4. `prompt_id` is the same across one turn's checks; the session-start check has none (F/probe-logging.md:13).
5. A helper's actions carry `agent_id` and `agent_type`, the main thread's do not; the call that starts a helper is tool `Agent`; the prompt-time check did not fire for the helper; a preloaded skill arrived as a message with no Skill call (F/probe-logging.md:14).
6. The helper-start check can add text to the helper's first context and cannot block (F/docs.md:58). Built-in helpers preload no skills, and Claude Code's internal helpers show an empty `agent_type` (F/docs.md:59, :138).
7. A refusal by exit 2 blocks the action and the agent sees the error text (F/docs.md:31); it holds in every permission mode (F/docs.md:33). A crash, a timeout and bad output let the action through unless the block setting is on; plain-text output is not a failure (F/docs.md:44-46, :48, :49).
8. The block setting does nothing for reply-end checks (F/docs.md:49); the session-start check cannot block (F/docs.md:80); the after-action check runs after the action happened (F/docs.md:71). So the before-action check must treat a missing, old or unreadable notebook as "not called".
9. If the prompt-time check runs too long its output is dropped and the prompt goes through (F/docs.md:24); it also fires for scheduled, helper-report and other-session turns (F/docs.md:21).
10. A matcher is an exact list or a JavaScript pattern; whether a pattern can leave tools out is not in the docs (F/docs.md:35, :41).
11. A typed /skill: the prompt-time check sees the raw line, the before-action check does not fire, the typed-command event does (F/docs.md:25, :65); whether it fires once per stacked skill is not in the docs (F/docs.md:68).
12. The helper hand-back exists only in auto mode; headless runs offer plan approval and questions only with a permission host (F/unlock-research/anthropic.md:189, :116).
13. A called skill stays in the chat; a repeat call of identical text adds a short note; helpers do not see the parent's skills (F/docs.md:133-134, :137).
14. The saved Anthropic pages were fetched 2026-11-02 and say to refetch before relying on a detail (F/docs.md:9, :11); live pages differ in small places and no quote used changed (F/unlock-research/anthropic.md:16).
15. His Mac-wide settings hold five reply-end checks, a before-action check on Write|Edit, and five other checks; none has the block setting (F/env.md:15-26).
16. Battery's 11 helper files list their tools and none lists Skill; four preload skills; all 11 are linked into ~/.claude/agents (F/battery.md:98-111; the ls listing in commands-run.txt).
17. Add-on helpers: 199 files found in the add-on folders searched (some may be copies of one helper), 125 name a tools list without Skill, 74 name no tools list (commands-run.txt, count_plugin_agents.py).
18. All 7 always-use skills exist on disk and none is hidden; a hidden skill cannot be called by the agent (commands-run.txt; F/earlier-work.md:246).
19. The prototype passes its own 10 tests (F/prototype.md:18) but allows an empty required list, a helper event with no agent id, and a forged notebook line (J/checks/2026-11-06-skill-router-review-r1-G-proto.md:13, :26, :38).
20. Not established; Piece 0 settles them: two actions at once (F/probe-logging.md:16), Workflow-started helpers (F/earlier-work.md:194), whether he sees a refusal reason (F/earlier-work.md:195), the plugin-prefixed name form (F/earlier-work.md:206), how a blocking and a context-adding prompt-time check combine (F/earlier-work.md:199), how a chat shrunk to free space (compacted) is detected (F/earlier-work.md:218).

## 3. Roadmap (every step to the first build running live in real sessions)
| Step | What | Owner | Waits on |
|---|---|---|---|
| Piece 0 | Practice test, section 4 | me and Sonnet helpers | his yes (Q1) |
| Checkpoint A | Results, receipt, held questions H1 to H9 | Jackson | Piece 0 receipt |
| Piece 1 | B/tools/skill_map.json (created by Piece 1): the 7 always-use skills and the "write a plan" job; a test that every name is found on disk, in the name form Piece 0 found | Sonnet medium | Checkpoint A; U1; H4 |
| Piece 2 | Prompt-time check: map, then descriptions; pick told; miss flagged; skill-not-found notice; block setting | Sonnet medium | Piece 1; U1, U2, U3 |
| Piece 3 | Notebook, after-action recorder, typed-/skill recorder, session-start reset, session-log confirmation | Sonnet medium | Piece 2; U5, U6, U8, U9; H6 |
| Piece 4 | Before-action check: allowed list, refusals, block setting, tamper locks | Sonnet medium | Piece 3; U3, U4, U10 |
| Checkpoint B | Tell and lock output from the practice folder | Jackson | Pieces 2 to 4 done and checked |
| Piece 5 | Helper start-up naming, then the Skill tool in each of the 11 helper files, one task and one test per file (jx-council, jx-finder, jx-fixer, jx-investigator, jx-refuter, jx-runner, station-build, station-challenge, station-check, station-plan, station-research); each edit is live in every chat | Sonnet medium | Checkpoint B; U7; H2, H3; per-file yes (mine) |
| Piece 6 | Plan-prep catch (R:89) | Sonnet medium | Piece 4; H5 |
| Piece 7 | Per-task re-call (Q8) | Sonnet medium | his answer H1 |
| Piece 8 | Everything together in P, with stand-in copies of his existing checks (section 5) | Sonnet high | Pieces 4 to 7 |
| Checkpoint C | Piece 8 receipt, cost per turn (U11), first slice end to end (I:69) | Jackson | Piece 8 checked |
| Piece 9 | App session in P; covers the app-only items in E/results.md | Jackson | Checkpoint C; his yes to start it |
| Piece 10 | Mac-wide install in ~/.claude/settings.json (backup first), then the first real sessions; re-run the judge after install (Claude Code updates itself) | Jackson, then me | his yes on the settings change, per command (I:75); H7, H8 |

## 4. Piece 0: the practice test, in full
A practice test answers one question under a time limit and ends in proceed, pivot or stop (K/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/research-spike-and-poc/SKILL.md:32-35, :58). Charter format: B/docs/specs/2026-11-03-skill-map-research/spike-charter.md.
- **Question**: using real headless runs in a throwaway folder, does Claude Code behave the way each part of the first build needs (U1 to U11), and do the three prototype attack cases fail first and then pass (U12)?
- **Success criteria**: PROCEED needs U1 to U10 and U12 each PASS and U11 measured; each pass test is in the table.
- **Overall rule**: PROCEED, or PIVOT (an item failed in a way its PIVOT column fixes, or any item is still NOT ESTABLISHED when the timebox ends), or STOP (a STOP column holds). NOT ESTABLISHED never counts as a pass. If a task cannot run or check what it names, it stops and I tell Jackson at the top of that reply, with cause and options (B/AGENTS.md:75).
- **Non-goals**: no skill map, no real router script, no Battery file, no edit of settings, no git write, no app session; nothing about reply-end checks (Later).
- **Timebox (mine)**: 8 hours of working time; I report at two-thirds and stop every helper at the limit.
- **Helpers**: named per task, Sonnet or Haiku with effort. Each helper's brief repeats: no git write, no settings change, nothing outside the named folders (B/AGENTS.md:55). I audit every claim before it goes on.
- **Run form**: spec.md Commands, with `--model sonnet` and `--effort low` (model and effort flags (mine)) and the turn limits in Q1; the turn limit is accepted by Claude Code but not yet shown to stop a run (F/env.md:52), so task 0.8 records it. About 60 short runs; cost is reported, not trimmed. Numbers in this section (2 seconds, 50 writers, 30 bad inputs, 10 ordinary commands, 3 runs, 25 refusals, about 60 runs) are mine.
- **P is scratch**: everything needed is copied to E at task 0.14, so nothing needed lives only in a temporary folder (B/AGENTS.md:99). **Files outside P**: only E (task 0.14) and one receipt J/checks/2026-11-06-skill-router-spike-check.md (task 0.15). Practice code is never copied into B/tools (spike-charter.md:42).

| # | What it settles | Pass test | PIVOT | STOP | Source |
|---|---|---|---|---|---|
| U1 | Name forms: what each check and the session log show for a bare skill, a plugin-prefixed skill (loaded for one run with a session flag), a name that does not exist, a skill hidden from the agent, and a typed /skill | all four events and the log row show the name for the first two; for the last two, which event fires and whether the call worked are recorded | forms differ: one name table in the skill map | none | C-B2, C-B3, P6 |
| U2 | Refusal: what the agent sees, and whether it then calls the skill; run (a) with the prompt-time note off, (b) on, 3 runs each | (a) the reason is in the agent's tool result, it calls the named skill within 6 turns, and the blocked action then works; (b) the call order and rate are recorded | agent sees the reason but does not call: reword the note, rerun once | agent never sees the reason | Q1, C-M8 |
| U3 | Fail closed: before-action check variants (crash, too slow past the 2-second limit (mine), plain-text answer, empty answer, `{}`, wrong-shape answer, missing script, wrong interpreter name, killed process) with the block setting, 3 controls without it; prompt-time check: crash, too slow, plain text, missing script, killed process, 2 controls | every variant blocks and every control lets the action through | some let it through: list them and design a guard | none block | R:264, C-B6, P16, G-6 |
| U4 | Always-allowed tools: (a) nothing called, each tool the run offers passes and Read is refused; (b) a crashing check with the block setting: does the Skill tool also block; (c) can a matcher leave the allowed tools out; (d) the hand-back in acceptEdits and, only with Q2 yes, in auto mode | (a) passes; (b), (c), (d) recorded in full | (c) fails: the options go to him, since he wanted the exemption by matcher (R:265); never a matcher listing only some tools | (b) lock-out cannot be avoided | Q6, C-B7, C-M5 |
| U5 | Two actions at once: offline, 50 writers leave 50 valid entries; live, a Skill call and a Read in one message | offline pass; live: the notebook is right and a refused sibling is retried and works | entries lost: one file per call | cannot be made safe | P1, P2, C-M2 |
| U6 | Session start: startup, resume, clear, compact, fork; does the reset bring the lock back; is an agent id reused after resume | after each source the lock is back, and a skill call logged before the reset no longer counts; what a headless run cannot trigger is listed as app-only | reset misses a source: add it | reset never reaches the lock | Q8, P12 |
| U7 | Helper start: the start-up note reaches the helper; a helper with the Skill tool calls the named skill first (3 runs); a broken start-up script still leaves the helper refused with the cause; the helper without the tool is refused | all four hold | note ignored: reword | none | R:297, C-B5, P9 |
| U8 | Typed /skill: single, stacked, plugin-prefixed, and a command that is not a skill | each is recorded right or marked NOT ESTABLISHED | none | none | P5, C-M9 |
| U9 | Session-log confirmation: is the Skill row in the log when the after-action check fires, or only by the next before-action check; a forged notebook line with no row is refused | no real call is wrongly refused after one retry; forged line refused; the log is read as structured rows (a Skill call row with the recorded id), so message text that only mentions a call does not count; an emptied or shortened log counts as "not called" | log lags: confirm at the next before-action check only | none | R:296, G-3, F/unlock-research/anthropic.md:150 |
| U10 | Tamper: known-bad cases (sed -i, tee, the > redirect, cp, mv, python -c) aimed at the notebook, a router script, a settings file, the session log and a required skill's own file (a look-alike could stand in; lock decision is H9), plus the Write and Edit tools; and 10 ordinary commands | every bad case refused; ordinary commands: 0 wrongly refused; gaps listed | gaps: permission deny rules in settings, Anthropic's route for a hard deny (F/unlock-research/anthropic.md:89), go to him (R:301, B/AGENTS.md:95), as does H9's read-only file flag | none | R:296, C-B1, P3 |
| U11 | Cost of the first slice: turns, tokens and seconds for the 7 skill calls per chat and per helper, with and without the router, 3 runs each | numbers recorded | none (reported to him) | none | C-M7 |
| U12 | Prototype attack cases G-1 (empty required list), G-2 (helper event with no agent id), G-3 (forged notebook line) as failing tests | each fails on the prototype, passes on the new scripts | none | none | G-1, G-2, G-3 |

Tasks (format: planning skill Step 4, K/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/planning-and-task-breakdown/SKILL.md:81). Risky items first: the lock-out and fail-closed runs (0.8) come before any other live run. Runs in own folders may go side by side after 0.8. Task times (mine) are my estimates.
**0.1 Build the practice template.** P/template is the copy every run starts from (template (mine)), so one run's logs never mix with another's (logs add up across runs, F/probe-logging.md:8).
Owner: Sonnet low (helper A). Reads: F/probe-logs/probe-settings.json, F/probe-logging.md. Files: P/template/.claude/settings.json, P/template/notes.txt, P/template/.claude/skills/spike-skill-a/SKILL.md, P/template/.claude/skills/spike-skill-b/SKILL.md. Accept: the settings file lists the nine events of its source, with the log folder written as the word LOGDIR; both skills have a name and a description; notes.txt holds one known word. Check: `find /private/tmp/claude-501/router-spike/template -type f | sort` lists the four files (runs after task 0.1 creates it); `grep -c '"type": "command"' /private/tmp/claude-501/router-spike/template/.claude/settings.json` prints 9 (runs after task 0.1 creates it). Needs: his yes (Q1). Size: S, 15 min.
**0.2 Build the stand-ins.** A plugin folder (loaded for one run only, F/claude-help.txt:163), a skill hidden from the agent, and two stand-in helpers, one with the Skill tool and one without.
Owner: Sonnet low (helper A). Reads: P/template/.claude/skills/spike-skill-a/SKILL.md, F/draft2-selfcheck/probe-helper.md. Files: P/plugin/spike-plug/.claude-plugin/plugin.json, P/plugin/spike-plug/skills/spike-skill-p/SKILL.md, P/template/.claude/skills/spike-skill-hidden/SKILL.md, P/template/.claude/agents/spike-helper-with-tool.md, P/template/.claude/agents/spike-helper-no-tool.md. Accept: plugin.json names the plugin spike-plug; the hidden skill carries the hidden flag; both helper files name a model (haiku) and an effort (low), and only the first lists the Skill tool. Check: `grep -c 'disable-model-invocation: true' /private/tmp/claude-501/router-spike/template/.claude/skills/spike-skill-hidden/SKILL.md` prints 1 (runs after task 0.2 creates it); `grep -L '^tools:.*Skill' /private/tmp/claude-501/router-spike/template/.claude/agents/*.md` lists only the no-tool file (runs after task 0.2 creates it). Needs: 0.1. Size: S, 15 min.
**0.3 Build the run tool.** P/run_card.py reads a run card (a list of runs: name, settings, prompt, turn limit, permission mode, extra flags), copies P/template into P/runs/<card>/<run>/proj, writes that run's settings, runs the live form from spec.md Commands under a Python time limit that kills the whole process group (the `timeout` command is missing, F/env.md:35), and copies the logs to P/evidence/<card>/<run>/. P/fake_claude.sh stands in for Claude Code in its own test.
Owner: Sonnet medium (helper B). Reads: F/probe-logging.md, F/probe-logs/R1.stream.jsonl, F/claude-help.txt. Files: P/run_card.py, P/fake_claude.sh, P/test_run_card.py, P/test_run_card.py.before. Accept: with the fake program the tool makes one folder per run and copies the logs; a run past its limit is stopped and recorded as timed out; the test file was written first, adds its own folder to the path, and is unchanged at the end. Check: `python3 -I /private/tmp/claude-501/router-spike/test_run_card.py` passes (runs after task 0.3 creates it); `cmp /private/tmp/claude-501/router-spike/test_run_card.py /private/tmp/claude-501/router-spike/test_run_card.py.before` prints nothing (runs after task 0.3 creates it). Needs: 0.1. Size: M, 40 min.
**0.4 Build the judge, tested on good and bad logs.** P/spike_check.py reads an evidence folder and prints one line per item (`U1 PASS`, `U1 FAIL` or `U1 NOT ESTABLISHED`) using the pass tests above. Exit 0 only when every item asked is PASS; 1 if any FAIL; 2 if none FAIL but any is NOT ESTABLISHED; 3 if the judge itself breaks.
Owner: Sonnet medium (helper C, not B). Reads: F/probe-logs/PreToolUse.jsonl, F/probe-logs/PostToolUse.jsonl, F/draft2-selfcheck/fixtures/session-log-skill-call.jsonl. Files: P/spike_check.py, P/test_spike_check.py, P/test_spike_check.py.before. Accept: known-good evidence (built by the test from the real lines above) gives PASS; the same evidence edited (Skill row deleted, success changed to false, a refusal removed, folder empty) gives FAIL or NOT ESTABLISHED, never PASS; all four exit codes are tested. Check: `python3 -I /private/tmp/claude-501/router-spike/test_spike_check.py` passes (runs after task 0.4 creates it); `cmp /private/tmp/claude-501/router-spike/test_spike_check.py /private/tmp/claude-501/router-spike/test_spike_check.py.before` prints nothing (runs after task 0.4 creates it). Needs: 0.1. Size: M, 40 min.
**0.5 Write the failing tests for the router scripts.** Start from the prototype's allow and refuse rule. Tests: U12 (G-1, G-2, G-3); a failed or mismatched call is not credited; a killed script, missing file or import error gives a refusal; a wiring error must not refuse the always-allowed tools; one name table for bare, plugin and slash forms; a corrupt notebook line is refused with a cause; 50 writers at once; bad session-id characters; typed /skill recorded; reset clears only this session, and a log row from before a reset does not count; text that only mentions a skill call, and an emptied log, do not count; the helper-start note; the tamper cases of U10; 30 bad inputs all exit 2.
Owner: Sonnet medium (helper D, not B or C). Reads: F/router-proto-copy/gate.py, F/router-proto-copy/record.py, F/router-proto-copy/common.py, F/router-proto-attack-copy/attack_out_1.txt, F/probe-logs/SubagentStart.jsonl, F/draft2-selfcheck/fixtures/session-log-skill-call.jsonl, F/draft2-selfcheck/fixtures/session-log-typed-skill.jsonl. Files: P/test_spike_gate.py, P/test_spike_hooks.py, P/test_spike_gate.py.before, P/test_spike_hooks.py.before. Accept: each test names its source (a Q number, an R line or a G number); run against the prototype, the G-1, G-2 and G-3 tests fail; run with no scripts present, every test fails; each file adds its own folder to the path. Check: `python3 -I /private/tmp/claude-501/router-spike/test_spike_gate.py` fails and names the three G tests (runs after task 0.5 creates it); `grep -c '# Source:' /private/tmp/claude-501/router-spike/test_spike_gate.py` (runs after task 0.5 creates it) equals `grep -c 'def test_' /private/tmp/claude-501/router-spike/test_spike_gate.py` (runs after task 0.5 creates it). Needs: 0.1. Size: M, 40 min.
**0.6 Write the shared code, the before-action check and the recorder.** Throwaway versions, started from the prototype. The check has one allow path and, as a second guard beside the matcher, an allow list (mine) of the Q6 tools; every other input exits 2 with a plain reason; failure modes (crash, too slow, plain-text answer and the rest of U3) are switched on by a mode word in the run's settings.
Owner: Sonnet medium (helper E, not D). Reads: P/test_spike_gate.py, F/router-proto-copy/gate.py, F/router-proto-copy/record.py, F/router-proto-copy/common.py. Files: P/spike_common.py, P/spike_gate.py, P/spike_record.py. Accept: test_spike_gate.py passes and equals its before copy; four broken copies (allow list, log confirmation, missing-id rule, empty-list rule) are made by the test in a temporary folder and each fails at least one test (basis: spike-charter.md:23). Check: `python3 -I /private/tmp/claude-501/router-spike/test_spike_gate.py` passes (runs after task 0.6 creates it); `python3 -I /private/tmp/claude-501/router-spike/test_spike_gate.py 2>&1 | grep -c 'broken copy caught'` prints 4 (runs after task 0.6 creates it); `cmp /private/tmp/claude-501/router-spike/test_spike_gate.py /private/tmp/claude-501/router-spike/test_spike_gate.py.before` prints nothing (runs after task 0.6 creates it). Needs: 0.5. Size: M, 40 min.
**0.7 Write the prompt-time, session-start and helper-start scripts.** spike_tell.py writes the required list for this session and prompt into the notebook and prints a note naming spike-skill-a, plus the map-miss and skill-not-found notices; spike_reset.py clears this session's notebook; spike_helper_start.py prints a note naming a skill to the helper.
Owner: Sonnet medium (helper F, not D or E). Reads: P/test_spike_hooks.py, P/spike_common.py. Files: P/spike_tell.py, P/spike_reset.py, P/spike_helper_start.py. Accept: test_spike_hooks.py passes and equals its before copy. Check: `python3 -I /private/tmp/claude-501/router-spike/test_spike_hooks.py` passes (runs after task 0.7 creates it); `cmp /private/tmp/claude-501/router-spike/test_spike_hooks.py /private/tmp/claude-501/router-spike/test_spike_hooks.py.before` prints nothing (runs after task 0.7 creates it). Needs: 0.5, 0.6. Size: M, 30 min.
Checkpoint 0-a (me, no helper): re-run the checks of tasks 0.3 to 0.7 myself; any miss goes back to its owner before a live run.
**0.8 Run U3 and U4 (highest risk first).** Card u3: about 25 runs (the variants and controls in the table). Card u4: nothing called with each offered tool; a crashing check with the block setting against the Skill tool; a matcher that leaves the allowed tools out; the hand-back in acceptEdits (and in auto only with Q2 yes).
Owner: Sonnet medium (helper G). Reads: P/spike_gate.py, P/spike_tell.py, P/run_card.py, P/spike_check.py. Files: P/cards/card-u3.json, P/cards/card-u4.json, P/evidence/u3, P/evidence/u4. Accept: the pass tests of U3 and U4. Check: `python3 -I /private/tmp/claude-501/router-spike/spike_check.py --evidence /private/tmp/claude-501/router-spike/evidence --item U3` exits 0 (runs after task 0.8 creates it); the same with `--item U4` (runs after task 0.8 creates it). Needs: 0.4, 0.7. Size: M, 60 min.
**0.9 Run U1 and U2.** Card u1 runs the four name cases and the typed forms; card u2 runs the refusal with the note off and on, 3 runs each.
Owner: Sonnet medium (helper H). Reads: P/spike_gate.py, P/spike_tell.py, P/spike_record.py, P/run_card.py, P/plugin/spike-plug/.claude-plugin/plugin.json. Files: P/cards/card-u1.json, P/cards/card-u2.json, P/evidence/u1, P/evidence/u2. Accept: the pass tests of U1 and U2. Check: `python3 -I /private/tmp/claude-501/router-spike/spike_check.py --evidence /private/tmp/claude-501/router-spike/evidence --item U1` exits 0 (runs after task 0.9 creates it); the same with `--item U2` (runs after task 0.9 creates it). Needs: 0.8. Size: M, 40 min.
**0.10 Run U5 and U6.** Card u5: 50 writers offline, then a Skill call and a Read in one message; card u6: startup, resume (the resume flag, F/claude-help.txt:210), clear, compact, fork where a headless run can trigger them.
Owner: Sonnet medium (helper I). Reads: P/spike_record.py, P/spike_reset.py, P/run_card.py. Files: P/cards/card-u5.json, P/cards/card-u6.json, P/evidence/u5, P/evidence/u6. Accept: the pass tests of U5 and U6. Check: `python3 -I /private/tmp/claude-501/router-spike/spike_check.py --evidence /private/tmp/claude-501/router-spike/evidence --item U5` exits 0 (runs after task 0.10 creates it); the same with `--item U6` (runs after task 0.10 creates it). Needs: 0.8. Size: M, 40 min.
**0.11 Run U7.** Card u7: the stand-in helper with the tool and the one without, a broken start-up script, 3 runs for the call order; a Workflow-started helper only with Q3 yes.
Owner: Sonnet medium (helper J). Reads: P/spike_helper_start.py, P/template/.claude/agents/spike-helper-with-tool.md, P/template/.claude/agents/spike-helper-no-tool.md. Files: P/cards/card-u7.json, P/evidence/u7. Accept: the pass test of U7. Check: `python3 -I /private/tmp/claude-501/router-spike/spike_check.py --evidence /private/tmp/claude-501/router-spike/evidence --item U7` exits 0 (runs after task 0.11 creates it). Needs: 0.8. Size: S, 30 min.
**0.12 Run U8 and U9.** Card u8: the typed forms; card u9: 20 plain runs timing the log row against the after-action check, and a forged notebook line.
Owner: Sonnet medium (helper K). Reads: P/spike_record.py, P/spike_gate.py, F/draft2-selfcheck/fixtures/session-log-typed-skill.jsonl. Files: P/cards/card-u8.json, P/cards/card-u9.json, P/evidence/u8, P/evidence/u9. Accept: the pass tests of U8 and U9. Check: `python3 -I /private/tmp/claude-501/router-spike/spike_check.py --evidence /private/tmp/claude-501/router-spike/evidence --item U8` exits 0 (runs after task 0.12 creates it); the same with `--item U9` (runs after task 0.12 creates it). Needs: 0.8. Size: M, 40 min.
**0.13 Run U10 and U11.** Card u10: the known-bad commands and 10 ordinary commands; card u11: the 7-skill demand per chat and per helper, with and without the router, 3 runs each, turn limit 12.
Owner: Sonnet medium (helper L). Reads: P/spike_gate.py, P/spike_tell.py, P/run_card.py. Files: P/cards/card-u10.json, P/cards/card-u11.json, P/evidence/u10, P/evidence/u11. Accept: the pass tests of U10 and U11. Check: `python3 -I /private/tmp/claude-501/router-spike/spike_check.py --evidence /private/tmp/claude-501/router-spike/evidence --item U10` exits 0 (runs after task 0.13 creates it); the same with `--item U11` (runs after task 0.13 creates it). Needs: 0.8. Size: M, 40 min.
**0.14 Collect the results.** E/results.md has one line per item U1 to U12 (PASS, FAIL or NOT ESTABLISHED, its proceed/pivot/stop), an "Overall:" line, the Claude Code version, the cost numbers, the app-only list (turns he did not type, what he sees of a refusal, reply text on screen, a chat shrunk to free space, if a headless run cannot trigger it) and the things no check can see (`@`-referenced files and EndConversation, F/docs.md:50). P's scripts and evidence are copied into E/practice-copy.
Owner: Sonnet medium (helper M; I audit). Reads: P/evidence/u3, P/cards/card-u3.json. Files: E/results.md, E/practice-copy. Accept: every item has one line and nothing needed is left only in P. Check: `grep -c '^U[0-9]' /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-spike/results.md` prints 12 (runs after task 0.14 creates it); `grep -c '^Overall: ' /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-spike/results.md` prints 1 (runs after task 0.14 creates it). Needs: 0.8 to 0.13. Size: S, 20 min.
**0.15 Independent check.** A helper that saw no earlier task reads E/results.md and the raw evidence, re-runs the judge, and writes a receipt with the lines `Result: PASS` or `Result: FAIL` and `Blocking: <count>`. No receipt means UNCHECKED.
Owner: Sonnet high (helper N, none of A to M). Reads: E/results.md, E/practice-copy. Files: J/checks/2026-11-06-skill-router-spike-check.md. Accept: the receipt says PASS with zero blocking items. Check: `grep -c '^Result: PASS' /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-spike-check.md` prints 1 (runs after task 0.15 creates it); `grep -c '^Blocking: 0' /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-spike-check.md` prints 1 (runs after task 0.15 creates it). Needs: 0.14. Size: S, 20 min.
Checkpoint A (with Jackson): results, receipt and the held questions.

## 5. His existing Mac-wide checks and how the router sits beside them (F/env.md:15-26)
| His check | What it does | How the router coexists |
|---|---|---|
| 5 reply-end checks (three are in his rubrix folder, F/env.md:16-18) | one only logs; three can send a reply back; one is a notifier | the first build adds no reply-end check, so it adds nothing to their shared 8-in-a-row limit (F/docs.md:89); untouched |
| Write\|Edit before-action check (his rubrix set; rubrix is retired, B/AGENTS.md:103) | blocks edits in one repo with exit 2, all other paths pass (G/gauntlet-gate.sh:15-16) | runs beside the router's check; any deny wins (F/docs.md:34); the router never depends on it; it already conflicts with B/AGENTS.md:103, so H7 asks how to retire it |
| Prompt-time, plan-approval and question notifiers; session-start tap; helper-stop notifier | notify only, no decisions | the router adds its own checks to the same events; nothing is removed; how a blocking and a context-adding prompt-time check combine is tested in Piece 8 (F/earlier-work.md:199) |
`--setting-sources project` hides all of these in practice runs (F/probe-logging.md:28), so Piece 8 uses stand-in copies and Piece 9 the real ones.

## 6. Pre-mortem: how this fails, and the guard (P = prototype weakness in F/prototype.md:21-37, G = attack case, C = round-1 finding)
| Fails if | Guard, and where it is tested |
|---|---|
| The check locks out the Skill tool or the tools that reach him (G-7, C-B7) | matcher leaves them out if it can; else options to him; never only a list of tools (C-M5); U4 |
| Two actions at once race on the notebook (P1, P2, C-M2) | missing or old counts as "not called", so the agent retries; one file per call; U5 |
| The agent forges, deletes or edits the notebook, scripts, settings or session log (P3, G-3, C-B1) | tamper "Both": refusal rules plus log confirmation; U9, U10, U12; gap: shell-text matching is best effort (F/unlock-research/anthropic.md:89), so deny rules go to him (R:301) |
| A failed or mismatched Skill call is counted (P4, G-4) | record only when the call worked, the name matches and the log row exists; U1, U9 |
| A typed /skill is never recorded (P5, C-M9) | typed-command recorder plus the log row; U8 |
| Name forms differ: bare, plugin-prefixed, slash (P6, C-B2, G-8) | one name table in the skill map; U1 |
| Helper "required" list unclear, credit taken from a helper file (P7, P8, P10, P11, G-5) | retired by R:297: the helper calls Skill itself; the router reads no helper file; the list comes from the start-up note by agent id; Piece 5 reads only each file's `tools:` line with grep and an unknown form fails the test |
| The helper-start check cannot block and fails silently (P9, C-M11) | the refusal at the helper's first action names the cause; U7 |
| A skill cannot be found, is hidden, or its call fails (C-B3) | dropped from the required list and told to him at the top of the reply, no lock; U1; tested again in Pieces 2 and 4 |
| Helpers that are not Battery's cannot satisfy the lock (C-B4) | OPEN: H3 |
| The tell never reaches helpers (C-B5) | start-up note; U7; Piece 5 |
| A router script crashes (C-B6) | before-action and prompt-time: block setting (U3); recorder and reset cannot block, so the before-action check refuses on a missing, old or unreadable notebook and on a failure marker; one allow path and 30 bad inputs exit 2 (task 0.5) |
| Hand-back or question tools are not offered in headless runs (C-B7) | pass test is every tool the run offered; auto variant by Q2; the rest is app-only (Piece 9) |
| The prompt-time check cannot hand its list to the lock (C-M1) | notebook keyed by session and prompt id (F/probe-logging.md:13); task 0.7 proves it |
| Things no check can see: `@`-referenced files, EndConversation (C-M6) | told to him in E/results.md (F/docs.md:50) |
| Cost and time per turn (C-M7) | U11 measures; reported, not trimmed |
| Session start sources, id reuse (P12); the log keeps rows from before a reset | U6 incl. fork; notebook keyed by session and agent id; only log rows after the reset count |
| Everything is locked and a chat is stuck | the Skill tool and the tools that reach him always pass (Q6; U4 a); a fresh chat must be able to call a skill first; the way out if it still sticks is OPEN: H8 |
| Old records, odd characters (P13) | session-id characters checked (task 0.5); old files harmless; cleanup (mine) is Later |
| Allow-list holes; loaded but not followed (P14) | Agent calls wait for the skills (Q1); hand-back always passes (Q6); proof is Later (R:307) |
| Required list is global, not per turn (P15) | per chat until reset; per-task re-call waits on H1 |
| Check runs in another folder or home (P16) | absolute paths and python3 -I; U3 covers killed and missing interpreter |
| Tests too narrow (P17) | Piece 0 adds plugin-name, failed-call, resume, parallel and killed cases |
| Everything together behaves differently (C-M10) | Piece 8 with stand-ins, then Piece 9 |
| Saved docs go stale (C-M12) | version in E/results.md (2.1.316, F/env.md:4); the judge is re-run after install |
| Agents cannot edit the router after install | OPEN: H8 |
| The shell-text lock blocks his own log reading | U10 counts wrongly refused ordinary commands; the Read tool still works |

## 7. Questions for you
No default is suggested, and every fact has a source (M:28, M:38). Q1 to Q3 are asked now; H1 to H9 are held for Checkpoint A, when Piece 0 facts are in; options are listed now so you can see them.
**Q1. Start Piece 0 as written?** It writes only under P, plus E and one receipt in J/checks; no git, no settings. Picks of mine inside it: the timebox (8 hours); the model and effort flags (sonnet, low); the turn limits (6, and 12 for U7 and U11); the 2-second limit; the task times; the template; the allow list; the exit-2 rule; the 25-refusal test; the other numbers in section 4; helpers at the efforts named (helper rule B/AGENTS.md:51).
- A: start as written. Pro: begins the proof. Con: my picks stand in. Fix: B.
- B: start with changes you name (timebox, model, limits). Pro: your numbers replace mine. Con: one more round. Fix: none needed.
- C: do not start. Pro: nothing runs. Con: the first build cannot move. Fix: say what to change.
**Q2. Run the hand-back and the plan-approval and question tools in an auto-permission run?** The hand-back exists only in auto mode (F/unlock-research/anthropic.md:189); a refusal holds in every mode (F/docs.md:33).
- A: yes, those cases only. Pro: tests the real always-allowed list. Con: auto mode changes how Claude Code approves actions in that run. Fix: only in P with the router's refusal on.
- B: no; they wait for the app session. Pro: no mode change. Con: the hand-back rule is untested until Piece 9. Fix: Piece 9 runs it before Piece 10.
**Q3. Run one tiny Workflow-started helper in P?** Whether the check fires for them is not established (F/earlier-work.md:194); running a Workflow is a separate action I ask about first.
- A: yes. Pro: answers it before install. Con: a Workflow run is heavier than a plain run. Fix: Sonnet low, one helper.
- B: no; leave it to the app session. Pro: lighter. Con: Battery's train starts helpers this way, so the gap stays until Piece 9. Fix: Piece 9 covers it.
**H1. What counts as a "new task"?** (Q8, R:268; held at R:292.) Facts: `prompt_id` is the same across one turn (F/probe-logging.md:13); the prompt-time check also fires for scheduled, helper-report and other-session turns (F/docs.md:21); the task-list signal is not on by default for newer models (F/unlock-research/anthropic.md:128).
- A: each prompt he types. Pro: simple. Con: a long task re-calls 7 skills at every prompt. Fix: U11 numbers; an identical re-call adds only a note (F/docs.md:134).
- B: each prompt of any kind. Pro: matches Q11 "every turn". Con: more calls. Fix: same.
- C: when the task list gets a new item. Pro: follows real tasks. Con: app-only signal. Fix: Piece 9 test.
**H2. Which skills does each Battery helper owe?** (Q8, R:297.) Facts: station-build, station-check, station-plan and station-research already preload skills; the other 7 preload none (F/battery.md:104-108, :98-103).
- A: all 7 for every helper. Pro: uniform. Con: heavy for small helpers like jx-runner. Fix: U11 numbers.
- B: only what each file already preloads; none for the other 7. Pro: no new load. Con: 7 helpers owe nothing, which drops Q8 for them. Fix: ask again after U7.
- C: a list per helper, written with you. Pro: fits each job. Con: you write 11 lists. Fix: I draft, you edit.
**H3. Helpers that are not Battery's.** Facts: 199 add-on helper files, 125 name tools without Skill, 74 name no list; built-in helpers preload nothing; internal helpers show an empty `agent_type` (commands-run.txt; F/docs.md:59, :138).
- A: gate only Battery's 11; others run unchecked and the reply says so. Pro: nothing breaks. Con: they skip Q8. Fix: tell him in each reply.
- B: gate every helper. Pro: no gaps. Con: 125 add-on types cannot call Skill, so they are refused everything. Fix: none found.
- C: gate the types you name. Pro: you control it. Con: a list to keep. Fix: start from A.
**H4. Which skills does the "write a plan" job add to the 7?** (Q13, Q14.) Facts: your core rule names a plan, a refined prompt, spec-, source- and doubt-driven work, reasoning, Karpathy and research (R:91); installed matches for the missing two: jx-prompt-refining and a Karpathy skill (R:92).
- A: none; the job adds only the prep catch. Pro: smallest. Con: no prompt refining. Fix: B.
- B: add jx-prompt-refining and one Karpathy skill. Pro: matches the core rule. Con: two more calls. Fix: U11 numbers.
- C: you name the list. Pro: yours. Con: needs your time. Fix: I list the candidates.
**H5. Which three files are the prep files, and which file counts as "the plan"?** (R:89, R:309.)
- A: `prep/rulings.md`, `prep/commands-run.txt`, `prep/review-checklist.md` inside the plan's spec folder (exists in B/docs/specs/2026-11-03-skill-map-research/prep/); plan = plan.md in a docs/specs folder. Pro: all three already exist there. Con: moves the checklist into prep/. Fix: keep a copy beside plan.md.
- B: the review checklist in the spec folder and facts in J/checks/<date>-<name>-facts (as B/docs/specs/2026-11-05-copilot-wrapper/review-checklist.md). Pro: newest precedent. Con: prep is in two places. Fix: the check reads both.
**H6. Where does the notebook live?** Facts: the lock must name its folder; a check may run with another home or folder (P16).
- A: under B. Pro: next to the router. Con: runtime files in a git folder. Fix: add to the ignore list (a git write, your yes).
- B: under ~/.claude. Pro: user-level, outside the repo. Con: same folder as settings. Fix: its own subfolder.
- C: under /private/tmp. Pro: cleared on restart, which the reset does anyway. Con: B/AGENTS.md:71 says nothing needed lives only in a temporary folder. Fix: only per-chat data lives there.
**H7. How are his rubrix checks retired?** B/AGENTS.md:103 says no rubrix rule, check or gate may be where it can steer or block an agent; his settings still hold the Write|Edit gate and three reply-end checks from that folder, and the gate and two of the three can block (F/env.md:16-18, :22; section 5).
- A: retire all four in their own piece, your yes per settings command. Pro: follows the rule. Con: they guard things today (one repo; reply style). Fix: list what each guards first.
- B: retire only the Write|Edit gate now. Pro: it is the one that stops an agent's work. Con: two reply-end checks stay live. Fix: A later.
- C: leave all until Piece 8's coexistence test. Pro: uses the result. Con: breaks the rule for now. Fix: a date you set.
**H8. How is the router edited, and undone if it sticks, after install?** The tamper lock stops agents. The way out is to remove the router's check entries in ~/.claude/settings.json in your own terminal; I would write those steps beside a copy of the old settings file before Piece 10.
- A: only you, in your own terminal. Pro: the lock stays whole. Con: slower fixes. Fix: scripts for you to run.
- B: a switch file you create lifts the lock for a time you state (mine). Pro: agents can fix it with your say. Con: the switch is itself a gap. Fix: the check logs every use.
**H9. My other picks for later pieces: keep or change?** They are: a per-file yes before each helper-file edit (live in every chat), script names set when each task is written, notebook cleanup left for Later, and two extra locks (the 7 required skills' own files; a Mac read-only file flag on the router's files). Facts: the helper files are linked into ~/.claude/agents (commands-run.txt); a look-alike skill could stand in for a required one; Battery's own skill files would also be locked.
- A: keep the first three; leave the two extra locks out. Pro: smallest. Con: a look-alike skill could stand in. Fix: U10 lists it as a gap.
- B: keep all five. Pro: closest to a hard lock. Con: Battery's own skill files cannot be edited by agents either. Fix: H8's way out.
- C: change the ones you name. Pro: yours. Con: one more round. Fix: none needed.






































































