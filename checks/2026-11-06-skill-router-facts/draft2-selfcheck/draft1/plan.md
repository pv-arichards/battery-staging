# Plan: skill router, from the practice test to the first slice running live (draft 1, 2026-11-06)

Reviewed by: nobody yet. Marks: "(mine, Mn)" is my pick, not his, and has a question in section 6a. Nothing is built or touched until Jackson says yes.

## Overview
Every step from now to "first slice running live in real sessions" is listed in section 4, in order. The next piece, the practice test (a short trial in a throwaway folder to learn what Claude Code really does before anything is built for real), is written in full in section 5. Each later step is one line that names the decision of his, or the practice-test result, that it waits on. This follows B/AGENTS.md:57-59: "Plan only up to the next decision Jackson must make". Technical words are explained where they first appear. His rule: "You will have a plan in place that guides every single sequential step that you take, scoped out before you touch anything in this system. No exceptions." (2026-11-05, R:253)

## 1. Path roots
- J = /Users/andre.richardson/Documents/jackson-richards
- B = J/pv-arichards/battery-harness
- OUT = B/docs/specs/2026-11-06-skill-router (this folder: review-checklist.md, spec.md, plan.md)
- I = B/docs/intent/skill-router.md (the confirmed intent)
- R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md (the record of his answers; line numbers are from `cat -n`)
- F = J/checks/2026-11-06-skill-router-facts (facts gathered before this draft)
- D = J/hooks-build/research/source (saved Anthropic pages, fetched 2026-11-02; F/docs.md:9)
- S = B/docs/specs/2026-11-03-skill-map-research/sources (saved Anthropic pages; skills.md is there)
- K = /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm (saved skill copies; the three skills named below are under K/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/ and K/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/)
- P = /private/tmp/claude-501/router-spike (the practice folder; created by task 0.1)
- H = /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/hooks (his reply-end check scripts)
- G = /Users/andre.richardson/.claude/rubrix-gates (his Write|Edit check)
- E = J/checks/2026-11-06-skill-router-spike (evidence copied out of P; created by task 0.9) (mine, M3)

## 2. His decisions this plan carries out
Q1 to Q15 and the carried approvals are in I:35-64; they are not copied here. Short form: tell then refuse (Q1 "Both"), map then descriptions (Q2 "Both"), fail closed except a skill that cannot be found (Q5; R:264), always-through tools (Q6 "Above + tool loader"), no retry limit (Q7), re-call when missing and per task (Q8 "Missing + per task"), reply-end check (Q9 "Both"), proof of use (Q10), every turn (Q11 "Every turn"), map file read by the hook (Q12 "Battery file, hook-read"), small slice first (Q13 "Small slice, both. get the mvp working now first and then add more"), first slice (Q14 "Both"), script then agent (Q15 "Script, then agent").

His answers, exact, with the date of each. "(note)" marks text the note-taker wrote, which is not his.
- 2026-11-03, on "Make this miss a required test case the skill map must catch?": "Yes, add it" (R:89). The case: a "write a plan" request with no prep files (answered-rulings sheet, command results, review checklist) must be caught (note, R:89).
- 2026-11-05, on the one case that does not block: "that skill checking script is the one exception where if the skill cannot be found, you don't block, you just tell me so I can fix it." (R:264). I:43 and I:73 also say "no skill fits"; R:264 and the confirmed v2 summary (R:284) name only "skill cannot be found". I:4 says the record wins. What happens when no skill fits is a held question (6b-4).
- 2026-11-06, his reply before the next question: "non tech lang only" (R:289). Every question to him uses plain words.
- 2026-11-06, on the reply-end clash, asked in plain words: "Never let it through" (R:290). (note) The check keeps sending an unbacked reply back until fixed; the 8-in-a-row limit is raised with his yes on that settings change; each send-back names the exact claim and what is missing.
- 2026-11-06, on "Where should that practice test run?": "Practice folder only" (R:291). Then his correction: "Practice folder first" (R:293). (note) The practice test runs in the throwaway folder first; the app session and the Mac-wide steps come after it, and each settings change still needs his yes.
- (note, R:292) Plan layout: files in `OUT`, facts in `F`; held for after the spike: what counts as a new task, and what proof of every step looks like.

## 3. Facts already established
Marks: each fact has its file and line. "Not established" means no file I opened says it.
1. Installed Claude Code is 2.1.316; `onFailure: "block"` needs 2.1.295 or later, so it is supported; its behavior in a real run is not tested (F/env.md:4, :8-9).
2. A skill call reaches the before-tool check as tool_name "Skill" with tool_input {"skill": NAME}. The after-tool check also fires for Skill, with tool_response {"success":true,"commandName":NAME} (F/probe-logging.md:11-12).
3. prompt_id is the same across one turn's events: prompt-time check, before-tool check, after-tool check, reply-end check, helper start and stop. SessionStart has none (F/probe-logging.md:13).
4. A helper's tool calls carry agent_id and agent_type; the main thread's do not. The main thread's call that starts a helper is tool_name "Agent" with no agent_id (F/probe-logging.md:14).
5. A helper's preloaded skill arrives with no Skill call, as a message the helper reads (F/probe-logging.md:14). So the gate must credit preloads by reading the `skills:` list in the helper's file; that field loads full skill content at start (F/docs.md:138).
6. In each one-prompt run the prompt-time check fired once, and it did not fire for the helper (F/probe-logging.md:14). Whether it fires once per session or once per prompt in a longer chat is not established.
7. A typed /skill fired only the typed-command event (UserPromptExpansion); the before-tool check did not fire (F/probe-logging.md:15; F/docs.md:65).
8. `--setting-sources project` kept his own hooks out of the practice runs (F/probe-logging.md:28).
9. A refusal (deny) holds in every permission mode (F/docs.md:33). A crash, timeout or bad output lets the tool call go ahead unless `onFailure: "block"` is set on the hook (F/docs.md:44-46, :49). The setting has no effect on reply-end hooks (F/docs.md:49).
10. If the prompt-time check times out, its output is dropped and the prompt still goes through, unless `onFailure: "block"` (F/docs.md:24).
11. Reply-end: after 8 blocks in a row Claude Code overrides the next block; the count resets when Claude calls a tool; `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` raises it; the default and the value format are not in the saved docs (F/docs.md:89).
12. Agent hooks (a hook that starts a small helper to judge) are marked experimental; they can read files and search, run up to 50 turns, and default to 60 seconds (F/docs.md:104).
13. Excluding tools by matcher is not in the docs: a matcher is an exact list or a JavaScript pattern (F/docs.md:35-41).
14. The saved docs were fetched 2026-11-02 and say to refetch before relying on a detail (F/docs.md:9-11).
15. His Mac-wide settings already hold 5 reply-end checks and a before-tool check on Write|Edit; none has `onFailure` set (F/env.md:15-26). Read this session: H/speak-style-gate.sh blocks an unpaired "Follow-up:" (H/speak-style-gate.sh:5); H/stop-verify.sh prints a block when it finds a leak (H/stop-verify.sh:12, :28); B/tools/check_commands_run.py blocks (B/tools/check_commands_run.py:133, :153); H/speak-style-len-backstop.sh only logs (H/speak-style-len-backstop.sh:5); a search of /Users/andre.richardson/.claude/hooks/claude-notifier-on-stop.js found no block text. The Write|Edit check ends in exit 2 on blocked paths (G/gauntlet-gate.sh:17-18). So at least three reply-end checks can send a reply back and share the 8-in-a-row limit.
16. Battery's 11 helpers list their tools and none lists Skill. Four have a `skills:` list; station-build preloads agent-protocols:incremental-implementation, not the bat- version (F/battery.md:96-111).
17. A called skill stays in the chat; a repeat call adds a short note; compaction keeps the first 5,000 tokens of the newest skills up to 25,000 in total; helpers do not see the parent's skills (F/docs.md:133-137).
18. All 7 always-use skills exist on disk; reasoning-guide has no numbered steps, the others have 4 to 11 (F/battery.md:70-79, :83-89).
19. check_named_skills.py is already a prompt-time script that adds a note and blocks on failure; it skips prompts that are not his words (F/battery.md:54, :58).
20. Not established: whether a parallel pair of tool calls reaches the before-tool check at the same time (F/probe-logging.md:16); whether the gate fires for Workflow-started helpers (F/earlier-work.md:194, item 7); whether Jackson sees a refusal reason or a warning in the app (F/earlier-work.md:195-196, items 8-9).

## 4. Roadmap (every step to "first slice running live in real sessions")
| Step | What | Waits on |
|---|---|---|
| Piece 0 | Practice test, section 5 | his yes on this plan |
| Checkpoint A | Results and the held questions go to him (section 6b), multiple choice | Piece 0 results and receipt |
| Piece 1 | Skill map file and the prompt-time "tell" check for the first slice (7 always-use skills + "write a plan" job); a missing skill gives a notice, no block | Checkpoint A answers: map path, planning skills for the plan job, no-fit behavior; test U1 |
| Checkpoint 1 | Show him Piece 1 test output | Piece 1 done and checked |
| Piece 2 | Before-tool gate and its record of loaded skills: record by after-tool check, credit for preloads, reset on session start, re-call per new task, always-allowed tools (Q6), `onFailure: "block"`, skill-not-found = tell, no block | tests U2, U3, U4, U7, U9; answers on "new task" (Q8) and on helpers with nothing to call |
| Checkpoint 2 | Show him Piece 2 test output | Piece 2 done and checked |
| Piece 3 | Reply-end check: script first, then the Sonnet checker; an unbacked reply is never let through; the 8-in-a-row limit raised | tests U6, U8; his yes on the limit setting; his answer on "proof of every step" (Q10) |
| Checkpoint 3 | Show him Piece 3 test output and the cost per turn | Piece 3 done and checked |
| Piece 4 | The required test case: "write a plan" with no prep files is caught (R:89) | Pieces 1 to 3 |
| Piece 5 | With/without test for each routed skill (S/skills.md:955-962 method) | final skill list; Piece 4 |
| Checkpoint 4 | Show him Pieces 4 and 5 results | Pieces 4 and 5 done and checked |
| Piece 6a | App session in the practice folder, his click; covers the app-only list in section 5 | Checkpoint 4; his click |
| Piece 6b | Mac-wide install in user settings, backup first | his yes on the settings change, per command (I:75) |
| Piece 6c | Real-session runs of the first slice, then grow (Q13) | Piece 6b |

## 5. Piece 0 in full: the practice test
### Spike charter (format: B/docs/specs/2026-11-03-skill-map-research/spike-charter.md:1-52)
A spike is a short, time-limited test to learn whether something works before building it for real. The research-spike-and-poc skill asks for a question, success criteria, non-goals and a timebox, ending in proceed, pivot or stop (K/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/research-spike-and-poc/SKILL.md:28-35, :52-60).
- **Evidence in hand.** Section 3 (facts 1 to 20).
- **Helpers.** Named per task below: Sonnet at medium or low effort, one Sonnet at high effort for the independent check; none larger than Sonnet.
- **What could fail, and the guard.** Section 7.
- **Red team of this draft.** Not run in this draft. The round-1 reviewers and an attack on a prototype of the gate rule do that (B/AGENTS.md:57-59; OUT/review-checklist.md part G). The prototype is not built yet, because only these two files may be written now.
- **Question.** In a throwaway folder, using real `claude -p` runs, does Claude Code behave the way each part of the router needs, before anything is written in Battery or in his Mac-wide settings?
- **Non-goals.** No skill map, no real router scripts, no Battery files, no edit of ~/.claude/settings.json, no git write, no app session (that is Piece 6).
- **Timebox.** 4 hours of working time, a report at two-thirds, all helpers stopped at the limit (mine, M4).
- **Quarantine.** Spike code lives only in P. P's scripts and evidence are copied to E at task 0.9 and are never copied into B/tools (B/AGENTS.md:71, item 8; spike-charter.md:42).
- **Run form.** The form in spec.md section 2, with `--model sonnet` (mine, M5) and a turn limit per task (mine, M12). Whether reply-end send-backs count against `--max-turns` is not known (F/probe-logging.md:4 used 6 turns with no send-backs); U6 must find out. Runs cost tokens; the cost is reported, not trimmed (item U8).

### Questions the test must answer
Each is PROCEED when its pass test passes, PIVOT when it fails in a way another route could fix, STOP when the router part cannot be done as he asked.
| # | Question | Pass test | PIVOT | STOP |
|---|---|---|---|---|
| U1 | Refused call: what does the agent see, and does it then call the named skill? (a) prompt does not name the skill, tell and gate on. (b) a typed `/spike-skill-a` is recorded by the typed-command event (Q10: typed or by the agent). (c) 12 refusals in a row: record what the agent does (Q7: no limit; the number 12 is mine, M6) | (a) one refused call whose reason text is in the agent's tool result, then a Skill call for the named skill, then the refused tool succeeds. (b) record has the skill. (c) outcome recorded in full | agent sees the reason but does not call the skill within 6 turns: reword the tell and reason, rerun once | agent never sees the reason |
| U2 | Does `onFailure: "block"` really block? Faulty scripts: crash, sleep past an explicit 2-second timeout, bad output; each on the prompt-time check and the before-tool check | all 6 variants block (no tool succeeds; the prompt is not answered) and the 6 controls without `onFailure` let it through, so the test can miss | some variants let it through: list them and design a guard for those | none block |
| U3 | Always-allowed tools: (a) with a healthy gate and no skill recorded, each Q6 tool passes while Read is refused. (b) names seen. (c) with a crashing gate and `onFailure: "block"`, does the Skill call also get blocked (a lock-out)? (d) does a matcher with a lookahead exclude those tools (Q5 and Q6 together; the pattern tried is mine, M6)? | (a) all pass, Read refused. (c) result recorded either way. (d) Skill call succeeds while the crashing gate blocks Read | (d) fails: try a matcher that lists only the tools to gate | lock-out cannot be avoided |
| U4 | Two tool calls in one message: does the record of loaded skills stay correct? | offline: 50 parallel writers leave valid JSON with 50 entries (mine, M10). Live: record holds the skill once and parses | entries lost: one file per tool call, merged on read | cannot be made safe |
| U5 | Workflow-started helpers: does the before-tool check fire, what agent_type shows, is the preload visible? (needs his yes, M9) | events logged with agent_id and agent_type; preload visible or not, recorded | tool absent in `-p`: app-only, goes to Piece 6 | check never fires for them |
| U6 | Reply-end: (a) the 8 limit shows without the setting. (b) the raised limit works with the setting as an environment variable and in the settings file. (c) `last_assistant_message` equals the reply. (d) a crashing or sleeping reply-end script: what happens (Q5). (e) do send-backs count against `--max-turns` | (a) 8 blocks then override. (b) count above 8 with value 20 (mine, M7). (c) equal. (d) and (e) recorded | only one way of setting works: use that one | limit cannot be raised: tell him |
| U7 | Session start sources testable in `-p`: startup, resume (`--resume`), clear, compact | resume logs source "resume" and the reset script clears the record, so the gate refuses again. Others tried; what `-p` cannot trigger goes to the app-only list | clear or compact not testable: app-only | reset never reaches the gate |
| U8 | Sonnet agent hook at reply end: works, and what it adds per turn | hook returns ok:false for a reply with an unsourced claim and ok:true for a sourced one; seconds and tokens per turn measured over 3 runs with and without it (mine, M10); numbers reported, not trimmed | agent hook fails or is ignored (it is experimental): propose a prompt-type hook or a script that starts a Sonnet run | nothing can judge claims |
| U9 | Preload credit: can the gate find the helper file from agent_type and read its `skills:` list? Includes a helper with no Skill tool and nothing preloaded (Q8: each helper owes its own calls) | offline: saved helper input gives probe-helper's list; the 11 Battery agent files give 3, 2, 1 and 2 skills for station-plan, station-build, station-check, station-research and none for the other 7 (F/battery.md:96-108). Live: preloaded helper is allowed; bare helper is refused and its hand-back still passes | plugin helper names (`plugin:name`, F/docs.md:58) need another lookup | none |

Tool names for U3 come in three tiers. Seen in a live payload: Skill, Read, Agent (F/probe-logging.md:11, :14). Named in docs or notes only, to confirm in the run: AskUserQuestion (F/env.md:21), ExitPlanMode (F/docs.md:64), ToolSearch, SubagentHandback, SendUserFile, Artifact (F/earlier-work.md:238, :245). Not in F: page tools and any others, found from the tool list in the run.

Items only the app can show, all listed for Piece 6a: turns Claude Code starts on its own (/loop, scheduled, helper reports) and what the prompt holds on them (F/earlier-work.md:193, item 6); whether he sees the pick, the miss flag, a refusal reason and warnings (F/earlier-work.md:195-196); whether reply text is on screen before the reply-end check (F/docs.md:90-94); the task-list "new task" signal; whether the shared send-back limit is reached with his 5 existing reply-end checks and the Write|Edit check (hidden by `--setting-sources project`, F/probe-logging.md:28); compaction and clear if `-p` cannot trigger them.

### Tasks (format: K/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/planning-and-task-breakdown/SKILL.md:79-104). Order puts the riskiest first after setup.
Helper = a fresh helper agent on Sonnet at the effort named (letters and effort levels: mine, M11). I audit every claim a helper returns before it goes further. Files under P unless a path says otherwise.

**Task 0.1: Build the practice template and recorder.** Description: P/template is the starting copy every later task duplicates into its own folder (P/<task>/proj and P/<task>/logs), so one task's logs and settings never mix with another's (logs add up across runs, F/probe-logging.md:8). Copy F/probe-logs/probe-settings.json to P/template/.claude/settings.json with the log folder written as the placeholder LOGDIR; add notes.txt and two stub skills (names and layout: mine, M8) spike-skill-a, spike-skill-b whose text says to reply SPIKE-A-LOADED or SPIKE-B-LOADED. Acceptance: settings lists 9 events (as the source does); stub skills have name and description; notes.txt holds one known word. Verification: `ls -R /private/tmp/claude-501/router-spike/template`; `grep -c '"type": "command"' /private/tmp/claude-501/router-spike/template/.claude/settings.json` prints 9 (the source copy printed 9 when I ran it for this draft; that output was not saved in F). Dependencies: his yes. Files: template/.claude/settings.json, template/notes.txt, two SKILL.md files (4). Size: S. Owner: Helper A (Sonnet, low).

**Task 0.2: Write the checks first.** Description: P/spike_check.py reads the logs and prints PASS, FAIL or NOT ESTABLISHED per item U1 to U9 (`--item Un` for one); P/test_spike_scripts.py tests the spike scripts offline against saved real inputs (F/probe-logs/PreToolUse.jsonl). Acceptance: with empty logs spike_check.py exits 1 and every item shows FAIL; the test file fails because the scripts do not exist; every test names its source (Q number or M number); a copy of the test file is saved as P/test_spike_scripts.py.before. Verification: `python3 -I /private/tmp/claude-501/router-spike/spike_check.py` exits 1; `python3 -I /private/tmp/claude-501/router-spike/test_spike_scripts.py` fails. Dependencies: 0.1. Files: spike_check.py, test_spike_scripts.py, test_spike_scripts.py.before (3). Size: M. Owner: Helper B (Sonnet, medium), not A or C.

**Task 0.3: Write the spike scripts.** Description: spike_tell.py (prompt-time note naming spike-skill-a), spike_gate.py (before-tool refusal; in-script allow list; reads the record by session_id and agent_id; credits preloads; modes normal, crash, sleep, badjson; a missing record means refuse, not crash), spike_record.py (after-tool and typed-command record; atomic write), spike_start.py (reset), spike_stop.py (always blocks and counts). Acceptance: test_spike_scripts.py passes and is byte-identical to its .before copy; one deliberately broken copy per guard (allow list, reset, credit, atomic write) each fails at least one test (basis: spike-charter.md:23). Verification: `python3 -I /private/tmp/claude-501/router-spike/test_spike_scripts.py` passes; `cmp /private/tmp/claude-501/router-spike/test_spike_scripts.py /private/tmp/claude-501/router-spike/test_spike_scripts.py.before` prints nothing. Dependencies: 0.2. Files: the 5 scripts. Size: M. Owner: Helper C (Sonnet, medium), not B.
Checkpoint 0-a (me): offline tests pass, broken copies fail, test file unchanged.

**Task 0.4: Run U2 and U3 (highest risk: a gate that locks out the Skill tool).** Description: P/run_variants.sh copies P/template to one folder per variant (P/u2/<variant>, P/u3/<variant>), writes that folder's settings.json, runs `claude -p` in the spec.md form with the turn limit from M12, and copies the logs to P/evidence/U2 and U3. Acceptance: the pass tests of U2 and U3. Verification: `python3 -I /private/tmp/claude-501/router-spike/spike_check.py --item U2` and `--item U3` exit 0 (or print NOT ESTABLISHED with the reason). Dependencies: 0.3. Files: run_variants.sh, each variant's settings.json, evidence/U2, evidence/U3 (4 paths). Size: M. Owner: Helper D (Sonnet, medium).

**Task 0.5: Run U1 and U4.** Same method, own folders P/u1 and P/u4 (settings.json in each); prompts: "Read notes.txt and tell me its first word." (skill not named); "In one message, call the spike-skill-a skill and read notes.txt at the same time." Acceptance: pass tests of U1 and U4; if the agent will not make two calls at once in 3 tries, the live part of U4 is NOT ESTABLISHED and the offline part stands. Verification: `spike_check.py --item U1`, `--item U4`. Dependencies: 0.4 (so a lock-out is known first). Files: u1 and u4 settings.json, evidence/U1, evidence/U4 (4). Size: M. Owner: Helper E (Sonnet, medium).

**Task 0.6: Run U6 and U8.** Acceptance: pass tests of U6 and U8, including seconds and tokens with and without the Sonnet hook, 3 runs each. Verification: `spike_check.py --item U6`, `--item U8`. Dependencies: 0.3 (tasks 0.4 to 0.7 each use their own folders, so they may run side by side). Own folders P/u6 and P/u8. Files: u6 and u8 settings.json, evidence/U6, evidence/U8 (4). Size: M. Owner: Helper F (Sonnet, medium).

**Task 0.7: Run U7 and U9.** In own folders P/u7 and P/u9, add .claude/agents/spike-helper.md (preloads spike-skill-a; no Skill tool) and spike-helper-bare.md (no preload; no Skill tool); run the offline half of U9 first. Acceptance: pass tests of U7 and U9. Verification: `spike_check.py --item U7`, `--item U9`. Dependencies: 0.3. Files: the 2 agent files, u7 and u9 settings.json, evidence/U7, evidence/U9 (5). Size: M. Owner: Helper G (Sonnet, medium).

**Task 0.8: Run U5 (only with his yes, M9).** Acceptance: pass test of U5, or "tool absent in -p" recorded. Verification: `spike_check.py --item U5`. Dependencies: 0.7 and his yes. Own folder P/u5. Files: u5 settings.json, evidence/U5 (2). Size: S. Owner: Helper H (Sonnet, medium).

**Task 0.9: Collect the results.** Description: copy P's scripts and evidence to E; write E/results.md with each item as PASS, FAIL or NOT ESTABLISHED, its PROCEED/PIVOT/STOP, the cost numbers, which doc-only facts used by Pieces 1 to 3 a run confirmed, and the app-only list. Acceptance: every U item has one line; nothing needed is left only in P. Verification: `ls -R /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-spike`; `python3 -I /private/tmp/claude-501/router-spike/spike_check.py` prints one line per item. Dependencies: 0.4 to 0.8. Files: E/results.md and the copies (2 paths). Size: S. Owner: me (orchestrate and audit).

**Task 0.10: Independent check.** Description: a helper who saw no earlier step reads E/results.md and the raw evidence, re-runs `spike_check.py`, and leaves a receipt. Acceptance: receipt marked PASS with no blocking item; no receipt means UNCHECKED. Verification: `ls /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-spike-check.md`. Dependencies: 0.9. Files: the receipt (1). Size: S. Owner: Helper I (Sonnet, high), not A to H.
Checkpoint A (with Jackson): results, receipt, and the section 6b questions.

## 6. Questions for you
### 6a. About this plan (my picks; answer before Piece 0 starts)
Each needs his choice; none has a default.
- M1. Skill map path. Choices: `B/tools/skill-map.json`; another folder under B; another name.
- M2. Router scripts and tests live in `B/tools/skill_router_*.py` and `B/tools/test_skill_router_*.py`. Choices: yes; other names or place.
- M3. Evidence is copied to `J/checks/2026-11-06-skill-router-spike/`. Choices: yes; other place.
- M4. Timebox for Piece 0. Choices: 2 hours; 4 hours; 8 hours.
- M5. Practice runs use `--model sonnet`. Choices: sonnet; haiku; also the model he uses every day (it must be named by him).
- M6. Two details of tests whose asks are his: the count of 12 refusals in a row (U1c, from Q7), and the lookahead pattern tried for the matcher (U3d, from Q5 and Q6). Choices: keep; other number or method.
- M7. Raised-limit value for the test is 20. Choices: 20; another number.
- M8. Practice-folder script names (`spike_*.py`) and layout in task 0.1 to 0.3. Choices: yes; change.
- M9. Run a Workflow-started helper in the practice folder (the workflow-authoring skill says loading it does not authorize running one). Choices: yes; no, leave U5 to the app session.
- M10. Sizes: 50 parallel writers (U4), 3 repeat runs (U8). Choices: yes; other numbers.
- M11. Helper letters A to I and their effort levels in section 5. Choices: yes; change levels.
- M12. Turn limit per run: 6 for U1a, U2, U3, U4, U7, U9; 20 for U1c; 30 for U6. Choices: yes; other numbers.
Also asked: yes to start Piece 0 as written, which creates only files under P (no git write, no settings change).

### 6b. Held for Checkpoint A (each goes to him as multiple choice with sourced options, after the results)
1. What counts as a "new task" (Q8). Facts to bring: the task-list signal is app-only (section 5).
2. What proof of every step looks like (Q10). Facts: 6 of the 7 always-use skills have numbered steps or phases, reasoning-guide has none (F/battery.md:83-89).
3. Which skills the "write a plan" job routes to. Facts: the record lists agent-protocols:planning-and-task-breakdown, sdlc-assist:planning-and-task-breakdown "and others" (R:92); his always-use list names sdlc-assist:planning-and-task-breakdown (I:57).
4. When no skill fits: tell him only, or also block (I:43 and I:73 vs R:264).
5. The map's path, if M1 stays open.
6. How the router sits with his 5 existing reply-end checks, of which three can send back, and the Write|Edit check (fact 15). Rubrix is deprecated per his memory index (/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory/MEMORY.md, line "Rubrix deprecated for battery"); I only say the checks exist. The decision is his.
7. Helpers that can never satisfy the gate: 7 of the 11 have no Skill tool and no preload (F/battery.md:96-110). What do they owe? Choices come from the U9 result.
8. SessionStart also has a `fork` source that Q8 does not name (F/docs.md:77). Include it in the reset or not.
9. Cost per turn of the Sonnet checker, from U8.

## 7. Pre-mortem: how this fails, and the guard
| Fails if | Guard (where tested) |
|---|---|
| The gate refuses the Skill tool or the tools that reach him, so the agent is stuck | in-script allow list plus a matcher that leaves them out (U3); lookahead support is not in the docs (F/docs.md:41), so it is tested; names found from the run's tool list |
| A helper that gets skills by preload, not by calling, is refused forever | credit from the helper file's `skills:` list (U9). OPEN: 7 Battery helpers have neither; fix: question 6b-7 |
| Two tool calls race on the record | atomic write, one file per call if needed (U4) |
| The router script crashes, times out or prints bad output | `onFailure: "block"` with a short explicit timeout, since the default for the before-tool check is 600 s (F/docs.md:43, :49) (U2). OPEN: `onFailure` has no effect on the reply-end check (F/docs.md:49); fix: U6d, then a guard in Piece 3 |
| Compaction or session start drops loaded skills | reset on startup, resume, clear, compact (Q8); compaction truncates old skills (F/docs.md:135) (U7) |
| A skill cannot be found | notice at the top of the reply, no block (R:264); the tell script checks the file exists as check_named_skills.py does (F/battery.md:58-68); a skill hidden from the agent cannot be called by it, so the tell must not demand it (F/earlier-work.md:246; F/battery.md:58). Tested in Piece 1 |
| The send-back limit stays at 8 | raise `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` with his yes (R:290) (U6) |
| Turns he did not type are skipped | do not copy check_named_skills.py's skip (F/battery.md:58); app part in Piece 6a |
| A typed /skill never reaches the before-tool check | record it from the typed-command event (U1b); whether it counts is Q10 |
| A prompt the map misses | description match plus a flag so a route can be added (Q2, I:40); tested in Piece 1 |
| Saved docs are stale | every doc-only fact a piece uses is listed in E/results.md with run confirmation (task 0.9) |
| Cost or time per turn is too high | measured, reported, not trimmed (U8) |
| The router state file is missing or corrupt | gate treats it as "nothing loaded" and refuses; it does not crash (task 0.3) |
| The shared send-back limit is hit by his 5 existing reply-end checks | cannot show in `-p` (F/probe-logging.md:28); Piece 6a |

## 8. Risks
| Risk | Impact | Mitigation |
|---|---|---|
| Results from `claude -p` on 2.1.316 differ from the app | High | app-only list in Piece 6a; hooks in `-p` run trusted (F/docs.md:121) |
| The model does not follow the tell | High | U1 measures it; PIVOT is to reword |
| Stream output shapes are only partly known (F/earlier-work.md:211, item 24) | Medium | helper records exact shapes; spike_check.py fails closed on an unknown shape |
| Live runs cost tokens | Low | cost reported (U8); Sonnet for runs (M5) |
| Practice-folder results stand on one build | Medium | version recorded in E/results.md |

## 9. Boundaries reminder
Nothing outside P is touched before his yes on this plan. Every git write and every settings change needs his yes, per command (B/AGENTS.md:53; I:75). Helpers are Sonnet or Haiku with model and effort named (B/AGENTS.md:49). No work data in tracked files (I:76).
