# Earlier attempts at hooks and checks that make agents use skills (what was tried, what Jackson ruled)

Read-only research. Nothing was run. Every fact below cites a local file and line (the "Source" for each finding is a path:line, not a URL, because every source is local).

Short names for paths:
- ROOT = /Users/andre.richardson/Documents/jackson-richards
- BH = ROOT/pv-arichards/battery-harness
- CNS = BH/tools/check_named_skills.py (245 lines)
- CNS-TEST = BH/tools/test_check_named_skills.py (127 lines)
- HW = BH/pv-engineering/squire-dashboard/sq-private/notes/his-words-all.md (10,282 lines; every message Jackson typed, exact; line numbers are in that file)
- PLAN = /Users/andre.richardson/.claude/plans/battery-skill-suite.md (257 lines)
- TH = /Users/andre.richardson/.claude/plans/think-of-all-the-tranquil-hamming.md
- BK = ROOT/backups/settings-2026-11-04/settings.json.before-skill-hook-off (201 lines)
- SET = /Users/andre.richardson/.claude/settings.json (191 lines)
- SM = BH/docs/specs/2026-11-02-verify-every-turn/ (3 files)
- RUL = BH/docs/specs/2026-11-03-skill-map-research/prep/rulings.md

---

## Q1. What did check_named_skills.py do, how was it wired as a hook, and why was it removed?

### Takeaway
It was a UserPromptSubmit hook that looked for `/skill-name` words in Jackson's message, told the agent where each skill file was, and BLOCKED the prompt when a named skill could not be found or when the script itself crashed. It was installed 2026-11-02 and removed 2026-11-04 after Jackson said he never asked for that hook. His rulings on 2026-11-03 and 2026-11-04 say fail closed means "tell me", never "block the agent".

### Cited Findings

What it did (all in CNS):
- It finds every `/name`, `./name` or `/plugin:name` written as its own word in the message, skips code fences and `<pasted_content>` tags, and skips paths like /tmp. — CNS:1-2, 40-59 (regex at line 43, fence skip at 44, 49-50)
- It looks for each name on this Mac: personal skills `~/.claude/skills` and `~/.claude/commands`, project `.claude/skills` from the working folder up to home, plugin folders under `~/.claude/plugins/{cache,marketplaces,synced}` and the app's `local-agent-mode-sessions`, and bundled skills. — CNS:78-106, 126-151
- It ignores a fixed list of built-in commands (clear, compact, loop, plan, run, etc.). — CNS:30-38
- It reads the skill file's header and flags a skill as "hidden" when it sets `disable-model-invocation: true`. — CNS:62-71, 183
- Why it was built: on 2026-11-02 Jackson named `/handoff` and `/supermatt:handoff`; both existed but were hidden from the agent's skill list, and the agent said "not available". — CNS:3-7
- If every named skill is found, it adds context (`additionalContext`) listing each skill's file and, for hidden ones, says "Read this file in full and follow it". — CNS:212-220
- If any named skill is not found, it prints `{"decision":"block","reason":"Stopped: these skills you named cannot be found on this Mac: ..."}` and suggests `/plugin:name` spellings. — CNS:199-209
- If the script itself crashes, it prints a block decision and exits 0 ("fail closed"). — CNS:232-238
- It skips prompts that are not Jackson typing (helper reports, other sessions, task notices, shell text). — CNS:188-195, 194-196
- By hand: `python3 -I tools/check_named_skills.py --text "..."`; exits 1 if a name is missing. — CNS:20, 224-231 (note: `--help` prints hook-style block JSON, checks/2026-11-04-handover-review finding noted at ROOT/drafts/why-drafts-fail-2026-11-04-findings.md:849)

How it was wired (the exact settings entry, before removal):
- Second group under `UserPromptSubmit` (first group is the notifier): command `python3 -I /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/check_named_skills.py`, `"timeout": 20`, `"onFailure": "block"`. — BK:133-152 (entry at 142-150)
- CNS header says the same design: "Wired as a UserPromptSubmit command hook with `"onFailure": "block"`, so a crash or timeout blocks the prompt (hooks.md:949)". — CNS:14-15

How it was tested:
- 13 unit tests, each building a fake home folder (so they do not depend on what is installed): finds all three handoff skills and flags the hidden ones; missing skill blocks and names it; names with spaces; bare name suggests the full plugin name; punctuation cases (`(/nosuch)`, backticks, bold, quotes); dates, `and/or`, links, paths and code fences are not names; by-hand exit code 1; hook mode prints block JSON; a crash blocks; helper and session messages are skipped. — CNS-TEST:24-124 (docstring 1-4 quotes Jackson's words as the thing being tested)
- Receipt: "Battery tools tests 9/9 OK ... Crash paths ..." and found silent misses in the regex (`(/handoff)`, backticks, bold, quotes, trailing colon, digit-leading names, two-colon names) and false blocks on built-in commands (`/loop`, `/btw`, `/simplify`, `/code-review`, `/plan`, ...) and prose paths (`/docs`, `/src`, `/api`). — ROOT/checks/2026-11-02-fail-closed-check.md:7, 11-12, 21
- Receipt: run as `bash -c` with sample input: allow = empty output; missing skill = one block JSON; garbage input = block JSON exit 0; "UPS reads any `/word` as a skill: 'the /api route returns 404' and '/health' block the prompt (tested). Cost: resend." — ROOT/checks/2026-11-02-mvp-hooks-check.md:10, 17
- Audit F11 (MED): prompt "does the /api route work and is /foo-bar needed" returned `decision: block ... cannot be found: /api; /foo-bar`; it took 2.75 s with two real skills (it scans every plugin cache); "A block echoes the prompt into the transcript (hooks.md:1547)"; "It has not blocked in the saved sessions (0 matches)". Proposed fix: only block when the word is the first word of the prompt. — ROOT/drafts/harness-audit-2-hooks-settings-2026-11-02.md:151-154
- The session-guards draft recorded it as "LIVE as a UserPromptSubmit hook; it fired in this session". — ROOT/drafts/session-guards-spec-2026-11-02.md:36
- Round-1 review of the verify-every-turn stage map replayed one real session: "6 of 124 user-role entries would be blocked by the built skill check, all helper or session messages, none his." — SM/round-1-findings.md:7 (B2). The NOT_HIS skip list (CNS:188-195) was added after.

What happened live (real use):
- 2026-11-03T01:41 Jackson asked "What is blocking this prompt?" and at 01:42 pasted: "Stopped: these skills you named cannot be found on this Mac: / clear-after-two-corrections. Fix the name, or install the skill, then send the message again (your message is shown below)." — HW:8150-8156. The wording is identical to the block reason in CNS:206-207. (Source for the text match; that it came from this hook is an inference from the identical wording.)

Jackson's words that led to building it (exact):
- 2026-11-02T05:48, on `/handoff and /supermatt:handoff` being "not available": "when things like this happen, i must be notified immediately. fail closed on everything should be applied everywhere. let nothing silently fail. find out why. your work is rejected and incomplete until they are incorporated in the compact/handoff workflow this will be" — HW:6873 (also quoted in CNS:6-7)
- 2026-11-02, the request for a skill map: "what abt a skill map that triggers whenever you receive a prompt that evals it for key words that routes to skills you must invoke and actually use. if neither of thise things are true, you are blocked from proceeding. find a senior+ way of pulling that off so i never have to question you trying to poison my code" — TH:207 (quoted in RUL:R31)

Jackson's words that turned the block into a flag (exact):
- 2026-11-03T01:49: "I don't really see the point of it right now, so it shouldn't block. It should just flag to me that there is something wrong with the skill that needs to be investigated. So it's not fail closed in the hook. It's fail closed where if it's discovered, you need to bring it to my attention so that I can immediately address it. That's what fail closed means in this particular instance. Because nothing should fail silently. If it's not fail closed in the hooks, then it's fail closed, meaning that it needs to come to me for immediate addressing." — HW:8160
- 2026-11-04T21:37 (answering the "Fix the handoff hooks" test job): "This is not what I asked for. I've corrected you several times, but that is not what I want. I do not want you to block because you can't find a skill. Fail closed in this instance means that if there's an issue, you bring it to my attention. You can't do that if you block yourself." — HW:9998 (also PLAN:133)
- Recorded rulings: R32 "Gate only flags"; R33 definition above; R34 checker crash: "No, flag me"; R35 name check: "Never refuse, only warn but bring to my attn as a fail close"; R36 unmatched requests: "yes also flag it fail closed so a filter can be added to catch these edge cases"; R37 the 2026-11-02 "notified immediately" words still stand but "in hooks it flags, it does not block". — RUL:193-218

Why and how it was removed:
- 2026-11-04T21:44, exact: "Turn off the hook that I never asked for that . /reasoning-services:reasoning-guide  /agent-protocols:spec-driven-development /anthropic-skills:doubt-driven-development /agent-protocols:source-driven-development" — HW:10014 (also PLAN:136). The message he typed right then named four real skills, so the hook was in the path of that message; what it showed him is not recorded (see Gaps).
- Done 2026-11-04: the UserPromptSubmit entry was deleted from SET; the backup is BK. A diff of BK against SET shows exactly two changes: the 10 lines of the check_named_skills entry removed, and an unrelated `advisorModel` change from "sonnet" to "opus". — PLAN:136; diff run this session (SET now has 0 mentions of check_named_skills; SET:133-142 shows only the notifier under UserPromptSubmit)
- The rules file was changed to match: Battery AGENTS.md now says "Run `battery-harness/tools/check_named_skills.py` by hand on his message; it is not a hook" and "Every check you build reports its failure to Jackson ... it never stops the agent from reaching him". — BH/AGENTS.md:75
- The script and its tests still exist and are not hooked. — BH/tools/ listing (check_named_skills.py, test_check_named_skills.py)

### Inferences
- Jackson's two positions look opposite on a first read: 2026-11-02 "fail closed ... let nothing silently fail" and the 2026-11-02 skill-map ask "you are blocked from proceeding", versus 2026-11-03/04 "it shouldn't block" and "I never asked for that hook". The later words define fail closed as "bring it to my attention". A new router that blocks the agent (or the prompt) on a failure repeats the exact thing he rejected, unless he re-rules it. The 2026-11-05 router interview (Q&A in PLAN:247) says "Tell on the prompt, then refuse every tool call until that skill is called" while the same entry says no-fit and not-found cases must "tell him at the top of the reply and never block the agent from reaching him"; whether refusing tool calls conflicts with "never block" has not been put to him.
- Failure modes seen in this hook that a router must guard against: any `/word` in prose is read as a skill (false blocks); slow disk scan (2.75 s) with a 20 s timeout that blocks the prompt; helper and session messages also fire UserPromptSubmit; the block echoes his prompt into the transcript; `--help` behaves like hook mode.

### Gaps / Not found
- What the hook displayed to Jackson at 2026-11-04T21:44 (the thing he asked to turn off): not found. Plan record line 136 gives only his words. Next step if needed: read the transcript for that session in ~/.claude/projects (not done).
- Whether the 2026-11-03T01:42 block really came from this hook (vs another): inferred from identical wording only; no transcript read.
- Whether AGENTS.md:75 continues past the cut at "(Ja..." — the line was read only to that point in this session.

---

## Q2. What is in hooks-build/ and docs/specs/2026-11-02-verify-every-turn/ (stage maps, hook designs, test results)?

### Takeaway
hooks-build holds `deep-learn-guard` (a claim-label checker, v0.5, built for Cowork, never accepted live) plus research and design notes. None of it routes skills; it only injects text that mentions skills. The verify-every-turn folder holds a 6-check, 5-stage hook map (draft 3), a review checklist and a 16-item round-1 failure list. Draft 4 was never written, and no stage was built except the skill-name check (stage 1) and the unrun-command check (Stop).

### Cited Findings

hooks-build/ contents (listing run this session, research/source excluded):
- Files: DESIGN.md (70 lines), RULE.md (74), ACCEPTANCE.md (44), SELF-AUDIT.md (48), research/01-hooks-reference.md (622), research/02-plugin-packaging.md (231), research/03-phrasing-guidance.md (172), deep-learn-guard/ (README 6 lines; hooks/hooks.json 120; scripts/guard.py 855, run.sh 43; tests/run_tests.py 640, acceptance_check.py 132, fixtures; rules/core.md 19), three zips (deep-learn-guard.zip 20 files, deep-learn-guard-v0.5-full.zip, ziQ4ggVE = an older 11-file build dated 09-24).

deep-learn-guard design (not a skill router; relevant as earlier hook history):
- Rule: "fail closed. When the guard can't establish that a reply meets Andre's standard, the reply is blocked or rejected. Nothing passes by default." — hooks-build/DESIGN.md:3
- Lifecycle table: SessionStart (load rules, write session.json), UserPromptSubmit ("Health gate: decision: block unless the session started cleanly"), PostToolUse and PostToolUseFailure on `*`, SubagentStart, Stop (command hook plus a prompt judge). — DESIGN.md:16-24; hooks.json lines 4-115 (timeouts 20, 20, 90, 20, 20, 120/60)
- MessageDisplay was removed because it "cannot block, and shows the original text when the hook fails or times out". — DESIGN.md:14
- v0.6 rule change (option A, chosen by Andre 2026-09-24): every long sentence needs a pointer plus a six-word quote; the model judge was removed ("it costs a model call on every reply and is the only non-deterministic check"); the end-of-turn hook is "the canary, not the load-bearing wall". — RULE.md:1-3, 22-24, 38-41, 52
- Skill mentions: UserPromptSubmit injects a "signal" text when Andre types "wait", "box" or "check", telling the agent which skill covers it (deep-learn protocols; "The check-claims skill covers this case"). This is a text nudge only, with no check that the skill was called. — hooks-build/deep-learn-guard/scripts/guard.py:571-580
- Tests: "tests/run_tests.py gives 77/77. Payloads start from the docs' own examples." Not proven: "everything that depends on Cowork delivering hook output as documented. That is ACCEPTANCE.md, and it can only run after install." — DESIGN.md:68-70
- The acceptance run (scenarios A2-A9, graded from checks/hook-events.jsonl) was never done: "its log has one line, from 2026-09-24; the acceptance run was never done". — ACCEPTANCE.md:1-37; ROOT/drafts/session-guards-spec-2026-11-02.md:37; ROOT/checks/hook-events.jsonl has 1 line
- Self-audit of mistakes: hooks only checked claims the agent chose to label; tests used made-up fixtures ("passing only proved the code matched my own assumptions"); a guessed tool name; "I called subagent reviews 'independent'"; later rows (22, 24) say a write was reported before it happened. — SELF-AUDIT.md:5-13, 33-35
- Five reviews of v0.2-v0.5 by same-model reviewers (conformance, fail-open) are in ROOT/checks/2026-09-24-*.md (not read in full this session; DESIGN.md:10 says they are not independent).

verify-every-turn stage map, draft 3 (SM/stage-map-draft-3.md, 49 lines):
- Premises from the docs: instructions carry no guarantee, hooks do (lines 8-10); real enforcement is a command hook with `onFailure: "block"`; prompt and agent hooks are "not deterministic either" (8); a command hook costs zero context unless it returns context (9).
- How each stage blocks: Stop and SubagentStop print one JSON `decision: "block"` and exit 0, because exit 2 with empty output is "a non-blocking error" (hooks.md:798); written as `python3 -I script || printf '{"decision":"block",...}'`; UserPromptSubmit and PreToolUse use `onFailure: "block"` (lines 13-15).
- Checks: C1 shell commands in the text were run (built: check_commands_run.py); C2 no Claude Code command in a shell block (built); C3 no undo step unless asked (built); C4 file paths exist; C5 a quote of Jackson matches his words; C6 skills he names are found (built: check_named_skills.py). — line 18
- Stages in order: (1) UserPromptSubmit runs C6, adds context listing named skills, saves the prompt text; (2) PreToolUse on Write or Edit to files Jackson reads; (3) PostToolUse and PostToolUseFailure write a per-tool log; (4) SubagentStop; (5) Stop, compare against a draft that passed stage 2. — lines 21-28
- Loop limit: Claude Code ends a Stop block loop after 8 blocks in a row (hooks-guide.md:1019); the draft proposed allowing the stop and warning after a number Jackson sets (line 34).
- Gaps G1-G8 (each "needs a test before building"): is the reply already on his screen before Stop; does last_assistant_message include earlier text; timeouts and the `|| printf` fallback; interrupts; state between hooks; MessageDisplay is not a gate; transcript lag; whether the Stop cap also applies to SubagentStop. — lines 36-44
- Questions for Jackson Q1 (draft-first replies, "roughly doubling" tokens), Q2 (model check for free-text claims), Q3 (how many Stop blocks). — lines 46-49

Round-1 findings on draft 3 (60 findings from six reviewers, merged to B1-B16 blocking, M1-M16 minor; every cited quote was checked by script against the saved docs). The ones that matter for a skill router (SM/round-1-findings.md):
- B2 (line 7): UserPromptSubmit "also fires for scheduled tasks, background helper reports and other sessions' messages (hooks.md:1474-1477), with no documented field telling them apart"; 6 of 124 user-entries in one session would have been wrongly blocked by the built skill check.
- B3-B5 (8-10): Edit gives the hook only old_string and new_string; Bash, PowerShell, NotebookEdit and MCP tools can write files; other paths to Jackson (ExitPlanMode, AskUserQuestion, Workflow results, SendUserFile, Artifact, PushNotification) have no stage. PreToolUse matches any tool name except EndConversation (hooks.md:1735).
- B6 (11): exit 2 on Stop and SubagentStop with empty output is "a non-blocking error" (hooks.md:798); the built check_commands_run.py "crashes exactly that way on a missing transcript"; plain text with exit 0 "lets the stop through" (hooks.md:810; hooks-guide.md:1048), including shell-profile output.
- B7 (12): a hook that hits its timeout is cancelled and "renders no decision" (hooks.md:877); `onFailure` has no effect on Stop and SubagentStop (hooks.md:953); `|| printf` cannot fire on a killed hook, so a timed-out Stop lets the reply through.
- B10 (15): the built scripts do not match the map (no PreToolUse output, no per-call files, ignore `agent_id`, no block counter); draft 4 needs a "built / not built" table.
- B11 (16): "allow the stop and warn" is the fail-open Jackson's rule forbids; the book's cap ends the turn after 8 blocks anyway.
- B12 (17): text between tool calls is on screen before any gate; only MessageDisplay sees it first and it fails open (hooks.md:1605-1615). Jackson asked for checking "throughout the entire hook life cycle", so "no extra checkpoint is needed" contradicts him.
- B13 (18): every "(mine)" choice must become a question for Jackson ("You are never the client").
- B16 (21): existing Stop hooks (rubrix speak-style-gate, speak-style-len-backstop, stop-verify) already exist; their own headers say "block can't un-write text; blocking re-prompts a whole new answer = double token spend (rejected)". Hooks on one event run in parallel (hooks.md:398); how several Stop decisions combine is not stated.
- Minor: M1 `prompt_id` presence only shown in the PreToolUse example; M8 stage 1 adds context for every named skill, not only hidden ones (so it is not "silent"); M9 a "path" must mean two or more slashes or an extension because 78 of 95 backticked `/word` strings in one session were commands or skills; M11 timeouts unset (default 600 s, 30 s on UserPromptSubmit, hooks.md:414); M13 a broken stage-2 script would block every Write and Edit, so scope with `if`; M14 a UserPromptSubmit block writes his prompt to the transcript with "Original prompt:" (hooks.md:1549), so write per-prompt files only after the check passes; M5 `onFailure` needs 2.1.295 (hooks.md:904).
- Review checklist (SM/review-checklist.md:1-30) sets six parts A-F (event semantics, failure modes, coverage of every path to Jackson, efficiency and false blocks, built scripts vs map, provenance) and quotes his goal: "find all the mistakes exhaustively so that #4 will be the last draft" (line 3; HW:6946 at 2026-11-02T07:17).
- Test results: the folder has no test results. The map is a paper design; its gaps G1-G8 were never run. Only items outside this folder were tested.

The skill-gate design draft (2026-11-02) that sits beside these:
- Research found: "Hooks are the only enforcement ... prompt text cannot force a tool call (best-practices.md:43, features-overview.md:217)"; "Nudging falls short. Injecting text only got skills used 84% of the time (Scott Spence, 50 runs, Haiku 4.5, synthetic calls)"; PreToolUse can match the `Skill` tool and deny other tools until a required skill was used (hooks.md:1557, 1961-1962); hooks fire inside helpers (hooks.md:255); a typed `/skill` goes through UserPromptExpansion; Stop has an 8-block ceiling; "It can prove a skill was invoked, not that its guidance shaped the work." — TH:212-220
- Design draft, never reviewed or built: one `skill-map.json`; `check_named_skills.py` grows into `skill_gate.py` on UserPromptSubmit writing a per-prompt record; PreToolUse on `Skill` records use; PreToolUse on everything else denies Edit, Write, Bash until required skills are used; Stop check as backstop; gate tier and nudge tier; "an escape phrase"; a replay over past sessions to measure false hits and misses before going live. — TH:221-229
- The gate was then handed to another session; Jackson's replies: "mitigation for this?" (on "It proves I opened the skill, not that the skill shaped the work"), "8 is highly wasteful. mitigation? what abt in conjunc with the other LC hooks", "yes also flag it fail closed so a filter can be added to catch these edge cases", "is this the best place to house that since this file can only be but so long?", "yes. pick the best skills or make new ones. this is all a task meant for a chat window named \"Engineering identity and values\" you need to finish squire". — TH:232-240 (HW:8070-8075 at 2026-11-03T00:58)
- RUL records: R38 escape phrase: no ruling by Jackson ("appears only in the research helper's design draft"); R39 "8 is highly wasteful" now applies only to end-of-reply checks; R40 proof the skill shaped the work: asked, no ruling; R41 where the map lives: "go with official best recs", home not chosen. — RUL:R38-R41

Other hook-style work with live tests (not skill routing, but the same mechanisms):
- helper-model guard mod ("jackson-guard"): `tool.call` and `agent.spawn` hooks refuse Opus helpers; `claude plugin test` 12 pass; a mutation check found one surviving mutation (the tool.call catch path is untested). — ROOT/drafts/guard-piece-1-spec.md; ROOT/checks/2026-11-04-guard-piece-1-check3.md:14-19. Its spec lists "forked skills (no hook point)" as not covered (guard-piece-1-spec.md:25).
- crash-hold test: one run, one prompt, background mode; a crash withheld the reply (no leak); not tested for a timeout. — ROOT/drafts/test-results-2026-11-04.md:3-14
- ADR 0003 (status proposed): "The skill gate still only flags. Hooks run on PreToolUse, PostToolUse and SubagentStop, and each rule goes live only after a test on real runs." — BH/docs/adr/0003-watcher-blocks-helpers-live.md:6
- Root-fix plan table: row 13 "Does not use named skills | advisory | He asked that the skill check not be a hook (audit:115) | NOT COVERED". — ROOT/drafts/root-fix-plan-2026-11-04.md:416
- Enforcement candidate row 10: "Refuse Figma tool calls until the `figma-use` skill has loaded this session. Other tool/skill pairs can follow the same pattern." — ROOT/drafts/enforcement-mods-candidates.md:29 (a candidate, not built)

### Inferences
- The most reusable pieces are the stage map's "how each stage blocks" rules and B2, B6, B7: they are fixes that were found by review, not by running the hooks. Because the map was never tested, treat G1-G8 as still open.
- The deep-learn-guard history shows the pattern: a long design, unit tests that passed (77/77), and a live acceptance run that never happened. Jackson's own words reject that pattern (see Q5).

### Gaps / Not found
- Draft 4 of the stage map: not found (folder has 3 files only; round-1-findings says draft 4 must fix B1-B16).
- Results of G1-G8 tests: not found.
- The five 2026-09-24 conformance and fail-open review receipts (ROOT/checks/2026-09-24-*.md) were not read in full; only referenced.
- Contents of hooks-build/research/source (excluded by assignment).

---

## Q3. Which hooks are configured right now, and what does the 2026-11-04 backup show was removed?

### Takeaway
No hook routes or checks skills now. The only change between the 2026-11-04 backup and the live file is the removal of the `check_named_skills.py` UserPromptSubmit entry (plus an unrelated model setting).

### Cited Findings

Live ~/.claude/settings.json (SET, 191 lines, last changed 2026-11-05 05:31 per `ls`):
- Stop, group 1: claude-notifier-on-stop.js; rubrix `speak-style-gate.sh`; `speak-style-len-backstop.sh`; `stop-verify.sh` (all in /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/hooks/ except the notifier). — SET:72-92
- Stop, group 2: `python3 -I .../battery-harness/tools/check_commands_run.py || printf '{"decision":"block","reason":"check_commands_run.py did not run"}'`, timeout 60. — SET:93-101
- PermissionRequest: claude-notifier-on-permission.js. — SET:103-112
- PreToolUse: matcher `AskUserQuestion` runs the question notifier (113-122); matcher `Write|Edit` runs `/Users/andre.richardson/.claude/rubrix-gates/gauntlet-gate.sh` (123-131). Header of that script: blocks edits in the old web-lightning-ui repo unless a plan citing two files exists; "Fail-closed by design" (exit 2). — SET:113-132; /Users/andre.richardson/.claude/rubrix-gates/gauntlet-gate.sh:1-20
- UserPromptSubmit: only claude-notifier-on-prompt.js. — SET:133-142
- SubagentStop: notifier. — SET:143-152
- SessionStart (matcher ""): `session-start-tap.js` from .claude-manager. — SET:153-163
- Other relevant keys: `enabledPlugins` frontend-design, figma, reasoning-services (168-172); `"outputStyle": "Jackson Voice"` (181); `"advisorModel": "opus"` (183). No `skill`, `router` or `check_named_skills` text anywhere in SET (diff and read this session).
- Project settings files (read this session): ROOT/.claude/settings.local.json has permissions only (6-11 allow-lines, no hooks); BH/.claude/settings.local.json has only `claudeMdExcludes` of ROOT/CLAUDE.md; BH/pv-engineering/squire-dashboard/.claude/settings.json has SessionStart and SessionEnd running `tools/resume_note.py start|end` (timeout 10) and Slack deny rules, no skill hook. — lines 1-14, 1-5, 1-36 respectively. `find` over ROOT found no other .claude/settings*.json outside backups. ~/.claude/settings.local.json does not exist.

What the 2026-11-04 backup shows (BK vs SET, `diff` run this session):
- Removed from `UserPromptSubmit` (BK:141-150): a second hook group: `python3 -I /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/check_named_skills.py`, `"timeout": 20`, `"onFailure": "block"`.
- Changed: `"advisorModel": "sonnet"` (BK:193) to `"opus"` (SET:183). Not a hook.
- Everything else matched.

Older backups in ~/.claude (read-only diff of the hooks section against SET, 2026-06 files):
- `settings.json.bak-gatehook-20260621`, `.bak-prompthook-20260621`, `.bak-speakhook-20260621` lacked the rubrix Stop hooks, check_commands_run.py and gauntlet-gate; `.bak-prompthook-20260621` ran `bash .../rubrix/hooks/speak-style-inject.sh` (timeout 10) on UserPromptSubmit instead of the notifier. (diff output, this session). Two rubrix scripts that are no longer wired but still exist: `speak-style-vv-inject.sh` (UserPromptSubmit, injects a claim-tagging reminder; its header says "Fail-open") and `sentinel-vv.sh` (Stop; blocks a bare [NV] tag; "Fail-open on parse"). — /Users/andre.richardson/.claude/hooks/speak-style-vv-inject.sh:1-14; sentinel-vv.sh:1-16. An earlier hook that nudged claim tags is therefore a precedent for a prompt-time text nudge; there was no skill-specific precedent in it.

Plugin hooks fixed 2026-11-04 (live-tested; relevant because the router may sit in a plugin): HarnessKit, claude-review-loop and loop-and-gate-foundation hook commands used an unquoted `${CLAUDE_PLUGIN_ROOT}` path that split at the space in "Application Support", so every hook exited 127 and Claude Code let the action through (non-blocking); switched to the `command` plus `args` form per hooks.md:451. — PLAN:102-104

### Inferences
- With the skill-name hook off, nothing today forces or even nudges a skill at prompt time. The only prompt-time hooks are the notifier and (in Squire only) nothing; the skill-first rule exists only as text in global CLAUDE.md (a rule Jackson's own record says gets skipped: PLAN:233-237).
- Hooks on one event run in parallel (SM/round-1-findings.md:21, hooks.md:398). A new UserPromptSubmit entry would sit beside the notifier, and a new Stop check would run in parallel with five existing Stop hooks.

### Gaps / Not found
- Whether any enabled plugin outside settings.json (the app's own folders) registers a UserPromptSubmit or PreToolUse hook that affects skills: not checked in this pass (PLAN:104 says a scan of 126 hooks.json files found the path bug only in handoff-doc and ux/claude-obsidian prompt-type hooks).
- The per-plugin `hooks.json` files themselves were not re-read this session.

---

## Q4. What did the hook test sessions find (shared notes folder)?

### Takeaway
The shared notes folder you named is empty, so nothing could be read from it. The hook tests that exist are recorded in the plan record and in ROOT/drafts and ROOT/checks, and they cover plugin-hook fixes and a helper-model guard, not a skill router.

### Cited Findings
- Folder /Users/andre.richardson/Library/Application Support/Claude/side-session-notes/local_816cdb3d-fbe3-4c79-8708-18f87197fa41/ contains 0 files (`ls -la` this session: `total 0`, created and last changed Nov 4 02:12). The parent holds three other empty-looking session folders (local_10756d0f..., local_a79fe5f4..., local_f6fcbf77...) — `ls -la` this session; their contents were not listed.
- Live hook test 1 (session `hk-hook-test`, transcript 04d85907-...jsonl): after fixing HarnessKit's paths, `sudo -n true` was blocked with "HarnessKit: sudo commands are blocked"; `ls` and `echo` ran; zero HarnessKit hook errors; the same session still logged 5 hook failures from three other add-ons with the same unquoted-path bug. — PLAN:102
- Jackson's question on that test (exact): "this. what are you doing that requires admin rights?" Answer recorded: nothing; `sudo -n true` was a probe chosen to trigger the guardrail without telling him first; future block tests use a non-admin case. — PLAN:103
- Live test 2 (session `hook-test-2`, transcript 6af7699a): four path errors gone; one error left from a prompt-type SessionStart hook (unsupported). Live test 3 (session `hook-test-3`, transcript a4a25b51): 0 hook errors; SessionStart and Stop hooks ran. Add-on hook fix closed. — PLAN:104
- agent-protocols' session-start script printed invalid JSON about 1,188 words every session; per hooks.md:812 and :784 output that starts with `{` and ends with `}` but is not valid JSON "is a parse failure, a non-blocking error". Jackson: "Double check what you claim about what to do about this issue." Re-check found three wrong claims in the earlier answer. — PLAN:104
- Skill-loading proof (piece 1, 2026-11-05): a train step started by agentType from a linked helper file gets its listed skills injected before its first turn (full text string-equal); proven by `check_probe.py`, 34 tests, one run, Haiku only, with a review that left six non-blocking items (one run only; haiku only; no add-on baseline; add an ordering check; rerun twice with fresh markers). — PLAN:178-179. This shows skills can be preloaded into helpers; it is not a hook.
- Crash test of a mod hook that held a reply: no leak in one background run; timeouts not tested; the tag on his messages in the desktop app is untested ("It needs the mod turned on in this session and one message from Jackson"). — ROOT/drafts/test-results-2026-11-04.md:3-31
- Judge test for "decided for you" on 30 real replies: Haiku caught 4 of 5 but falsely flagged 19 of 25; Sonnet caught 3 of 5 and falsely flagged 2 of 25. — test-results-2026-11-04.md:16-26
- check_named_skills.py itself: only fake-home unit tests plus by-hand runs and the live block at 2026-11-03T01:42 (see Q1). No recorded replay of past sessions to count false hits and misses, which the skill-gate design draft required "before going live" (TH:229); the only replay count is "6 of 124" (SM/round-1-findings.md:7).

### Inferences
- Tests so far proved scripts and one block, not a skill being forced in a real session. A router test that only passes unit tests repeats the deep-learn-guard pattern Jackson rejected (Q5).

### Gaps / Not found
- Any note files from the named side-session folder: none exist.
- Transcripts 04d85907, 6af7699a, a4a25b51 were not opened; findings above come from the plan record, which says it read them.

---

## Q5. Jackson's exact rulings about hooks, blocking, fail closed and testing in real use

### Takeaway
He wants hooks used at every stage of the turn (not only Stop), built strictly by the official docs, tested in real use rather than to pass, fail closed meaning "tell me", and no vibes. He has twice rejected hooks that block him or the agent from reaching him.

### Cited Findings (exact words; HW unless stated; times are the headers in HW)

Rule files (project):
- "Fail closed. If something can't be established, it's a failure. Never pass it, warn only, or just observe." — ROOT/CLAUDE.md:14
- "For hooks, follow the docs in `hooks-build/research/source/`. Tests must prove behavior in real use, not just pass." — ROOT/CLAUDE.md:15 (RUL R33 and R37 say that for hooks his fail-closed rule means flag to him, not block; see below)

Use every hook stage, Stop is not the wall:
- 2026-09-24T07:15 (HW:1935): "No, you will not rely solely on the stop hooks to instruct you on how to do something correctly. There are other hooks in the hook life cycle that you can be targeting in order to ensure that you know it from the start, know it while you work, know it after you work. And then finally, if you don't pick it up by then, then you can bounce. But every single step of the way that's applicable needs to be telling you, do not forget to do this in a way that you best understand because I understand how Claude has a certain way of being spoken to based upon official documentation and best practices. So make that the design. Stop hooks are not low barrier. If you can't figure out after all those injections within reason and efficiency that you need to be doing something the right way, then that just means that we need to restrict you further."
- 2026-09-24T10:57 (HW:2207): "Required on long questions, drop the second AI because it's wasteful. Continue to spread the rules throughout the hook lifecycle. Do not make the stop hooks to be the load bearing one in the sequence. If the earlier ones don't catch it, then the stop hook is the canary. It is the signal to say that the earlier hooks need tweaking."
- 2026-11-02T06:45 (HW:6914): "It's not just about unrun commands. It's about everything you say. You should be vetting to ensure that it's correct. You should be doing that throughout the entire hook life cycle, refining whatever you say to ensure that by the time it gets to the stop and you have to do the bounce, you won't have to do an entire redo of the response, but instead just going over what you did not cover, which hopefully over time would mean that you wouldn't ever have to bounce because you were automatically doing it the right way throughout the entire process of you receiving a prompt from me to the point where you actually say something or do something."
- 2026-11-04T21:41 (HW:10006): "Can you not include instructions in the other lifecycle hooks, or must the stop hook be the single load-bearing hook that fulfills my prompt request?"

Hooks that force skills (his asks):
- 2026-10-22T04:24 (HW:3423): "I said revisit, meaning that more work needs to be done about this, because there needs to be hooks put in place that forces you to invoke certain skills on each turn, which will possibly integrate with the VV NV system."
- 2026-10-22T04:34 (HW:3436-3439, question answers): "Q6 — Which turns must use a skill? -> i will tell u the ones to invoke"; "Q7 — How hard should the hook push? -> research first. done by the book only"; "Q8 ... -> Defer"; "Q9 — Where should these hooks be built? -> u must include pros/cons/fixes (to mitigate the cons) to help me decide". 2026-10-22T04:43 (HW:3443-3444): "Q7 — Enforcement strength (see table above)? -> re explain in nontechnical speech only"; "Q9 ... -> [No preference]".
- 2026-09-24T07:05 (HW:1905): "Will it be automatic? How will you know to auto trigger? If not, would that mean that I would have to sometimes remind you to do so? If so, then that means I, I need a skill to invoke just in case I don't ever trust something that you say."
- 2026-11-02 skill-map ask (TH:207; quoted at the end of the first finding list of Q1).
- 2026-11-03, core rule for the map (PLAN:91, RUL:R64): "No agent should work without a plan, without a refined prompt, without spec-driven development, source-driven development, doubt-driven development, reasoning skills. The Carpathy discipline, and that's just to begin with. Agents must have done some form of research. And if it's not one of those things, it's because they're working off of a plan. If they find themselves off of a plan that they're not working on, then they need to be working towards some type of plan, because agents cannot do anything if they are not working from a plan that has been vetted with the research and the skills that gives them the expertise and the know-how to proceed." (RUL R77/R79: his "Not quite" to the "skills before the plan" reading; reframed to steps start to finish, "What skills should be appearing in those moments to guide them from start to finish?")
- 2026-11-03 order of work (PLAN:97, RUL:R81): "Once we establish that framework, then we can begin to add the enforcements to make it all stick. But first, we need to know what we're enforcing to know how to enforce it."
- 2026-11-03: "it cant continue without your skill map so you are the new priority to ensure agents can work on the harness without relying on training data and vibes and with a commitment to doing things the right way from the start so theres less iterative work on your mistakes which derails entire projects permanently" (PLAN:38, RUL:R72)
- 2026-11-05 correction that restarted the router (PLAN:226): "You misunderstand. When I send a prompt, based upon what type of prompt I'm sending, as far as what I'm asking for, should signal and trigger automatically. An agent invokes the skill necessary for it to carry that out, because otherwise it shouldn't be able to do a thing. That's what I asked you for. There should be no manual invocation. It's automatic. On every prompt, there should be a skill that is in the agent's purview that it must call as long as that skill is relevant to what the prompt tells it to do. That's what I thought you were doing. I asked for a skill router. What did you make?"
- 2026-11-05 confirmed router intent (PLAN:247-252, his box answers): Q1 "When a prompt arrives, what must the router do?" -> "Both" (tell on the prompt, then refuse every tool call until that skill is called); Q2 how to pick -> "Both" (map first, skill descriptions when the prompt is not in the map, and he is told which was picked); Q3 testing -> "Both, plus I've answered this question more than once. Go find what I said to do when that happens."; Q4 out of scope -> "Turning off add-ons,More skill merges,Work account setup"; restated intent -> "Yes". Also: "Begin, and you better invoke the skill the way it's supposed to ask me questions, because everything must be multiple choice. I will not answer anything if it's not multiple choice. And all of your options must be researched. I better see an SRC on everything you give me from now on. Nothing better be INF without a good reason." (PLAN:246)
- 2026-11-05 (PLAN:253): "You will not, I repeat, you will not figure out how to complete this router on the fly. You will not figure it out as you go. You will have a plan in place that guides every single sequential step that you take, scoped out before you touch anything in this system. No exceptions."

Blocking vs flagging (all quoted in full in Q1): HW:6873 (notify immediately, fail closed everywhere), HW:8160 (it shouldn't block; flag), HW:9998 (don't block because you can't find a skill), HW:10014 (turn off the hook I never asked for), RUL:R32-R37 (gate only flags; crash: "No, flag me"; "Never refuse, only warn but bring to my attn as a fail close"; "yes also flag it fail closed so a filter can be added to catch these edge cases"). Also 2026-09-24T08:00 (HW:2052): "quit cutting corners, quit finding shortcuts, quit creating back doors. Fail closed. If you can't figure it out, it's fail closed. It's not pass. It's not fail open. It's not observe. It's not warning only. It's fail closed." Conflict to put to him: the router answer "refuse every tool call until that skill is called" versus "I do not want you to block because you can't find a skill ... You can't do that if you block yourself." The 2026-11-05 notes (PLAN:248) resolve it by reading "never block the agent from reaching him" as a rule for the no-fit and not-found case only; that reading is the note-taker's, not his words.

Testing in real use, no vibes, by the book:
- 2026-09-24 (HW:2040): "Your theater code is hollow, and I can tell that you did not do your due diligence on any of this. This is fully rejected and a jokingly sad waste of time. If you're not going to do this as if you don't think I'm going to verify your code, then you're wrong."
- 2026-09-24T07:59 (HW:2044): "by the book means your tests are by the book as well. This is not about you trying to pass tests and hit green. This is for you testing to ensure that what these hooks I state I wanted do exactly what I want them to do when you utilize them"
- 2026-09-24T07:16 (HW:1939, 1943): "Learn the proper way to make hooks using documentation. Do not vibe anything in this process because it will fail and I will reject it." (the first copy says "Do not buy anything", an apparent voice-note error)
- 2026-09-24T11:05 (HW:2211): "what so far is being enforced as of right now, as far as the hooks you have made, truthfully, not optimistically."
- 2026-10-22 Q7 answer above: "research first. done by the book only".
- Exhaustive review: 2026-11-02T07:17 (HW:6946) "find all the mistakes exhaustively so that #4 will be the last draft"; 2026-11-05 clarification (PLAN:186): the first round finds all errors; "the second round should produce less errors, if not any at all ... Three rounds to go."
- 2026-11-03 harness rule (PLAN:115): "If it doesn't come directly from Anthropic, you don't do it. If it doesn't come directly from these skills having to do with harness setup, you don't do it." And "what Anthropic says to do is always the default and tie breaker" (PLAN:79).
- Waste and send-backs: 2026-11-02/03 (HW:8070, TH:235): "8 is highly wasteful. mitigation? what abt in conjunc with the other LC hooks". Success list item: "No wasted effort: nothing loaded twice, no send-back loops ("8 is highly wasteful")." (PLAN:57)
- Where a rule belongs (from the record, not his words): "Either the file has grown long enough that the line gets lost, or the line is a rule that can't have exceptions, in which case it belongs in a hook" (Anthropic best-practices.md:172, quoted at PLAN:234). Jackson's own words on text rules being skipped: PLAN:87 ("had you had the skills in place to tell you what you should have done from the beginning, we wouldn't have had to waste all this time"), PLAN:236 root-cause entry.

Other rules that apply to any new hook work:
- MVP first: "do the mvp version first and always" (PLAN:105).
- Questions to him must be multiple choice with researched options (PLAN:246; ROOT memory index lines "Questions are multiple choice", "Options need pros/cons/fixes", "No guesses, ever").
- Jackson, 2026-11-04 (PLAN:143): "I'm the client. You're not the client."
- Git writes need his yes per command (PLAN:245; memory index).

### Inferences
- Taken together: he has asked three times for a hook that forces skills (2026-10-22 HW:3423, 2026-11-02 TH:207, 2026-11-05 PLAN:226) and rejected the one hook that came closest (the name-checker) because it blocked. The thing that differs is who is stopped: he rejects stopping the agent from reaching him; on 2026-11-05 he approved "refuse every tool call until that skill is called". The two are compatible only if the refusal text is delivered to him at the top of the reply; that is an open interpretation to confirm, not a fact.
- "Tests must prove behavior in real use" (ROOT/CLAUDE.md:15) plus HW:2044 means a router is not accepted on unit tests alone: it needs a live session where a real prompt is sent and the transcript or log shows the skill was called before any other tool. The live-test pattern used on 2026-11-04 (fresh session, read the transcript, non-admin probe) is the precedent (PLAN:102-104).

### Gaps / Not found
- A recorded Jackson ruling on the "escape phrase": none (RUL:R38).
- A recorded ruling on whether the router refusal is a PreToolUse block, a flag, or both beyond his "Both" answer (PLAN:247): not found.
- A recorded Jackson ruling for "proof that a skill shaped the work" (R40: asked, no ruling).
- Any recorded result of a replay of past sessions for the skill name hook beyond "6 of 124": not found.
