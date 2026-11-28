# Drafting brief: skill router spec.md and plan.md (draft 1)

J = /Users/andre.richardson/Documents/jackson-richards
B = J/pv-arichards/battery-harness
OUT = B/docs/specs/2026-11-06-skill-router/
F = J/checks/2026-11-06-skill-router-facts/

## Read in full before writing (every line)
1. B/docs/intent/skill-router.md — the confirmed intent. Everything in it must be carried; nothing added as his decision that isn't there.
2. /Users/andre.richardson/.claude/plans/battery-skill-suite.md lines 228 to the end — every answer, including 2026-11-06: "Never let it through" (send-backs) and "Practice folder first" (his correction of "Practice folder only").
3. OUT/review-checklist.md — the draft is judged against it; run checks S1-S7 on your own draft before returning.
4. F/env.md, F/battery.md, F/docs.md, F/earlier-work.md, F/probe-logging.md — the facts. Cite them by file:line.
5. Precedents: B/docs/specs/2026-11-05-copilot-wrapper/plan.md (plan layout: path roots, his decisions with exact words, facts, tasks) and B/docs/specs/2026-11-03-skill-map-research/spike-charter.md (spike charter sections).
6. Skills whose format you must follow (read the files): planning-and-task-breakdown (sdlc-assist; find its SKILL.md with `find /Users/andre.richardson/Library/Application\ Support/Claude -path '*sdlc-assist*planning-and-task-breakdown/SKILL.md' | head -1`), spec-driven-development (agent-protocols), research-spike-and-poc (agent-protocols).

## Write two files
### OUT/spec.md — the six spec-driven areas
- Objective: point to the intent file; do not restate it at length.
- Commands: only commands that have been run (they are in F). Test command form: `python3 -I tools/test_x.py` from B (F/battery.md). Live run form: the `claude -p ... --setting-sources project --permission-mode acceptEdits --output-format stream-json --verbose --debug-file ... < /dev/null` form from F/probe-logging.md.
- Project structure: Battery tools live in B/tools/, tests B/tools/test_*.py, fixtures B/tools/fixtures/ (F/battery.md). The skill map's exact path is NOT decided: write "(mine) proposed: ..." and list it as a checkpoint question. Spike code lives only in the practice folder /private/tmp/claude-501/router-spike/ and its evidence is copied to J/checks/ (nothing needed may live only in a temp folder, B/AGENTS.md handoff rule 8).
- Code style: quote the real header sample from F/battery.md (check_named_skills.py:1-21 style): stdlib only, `python3 -I`, `sys.exit(main())`, docstring with "Why:" and dated Jackson quote and "By hand:" line.
- Testing strategy: every test traces to his asks (decision Q-number, intent line, or his quote); one failing test first per ask; then real `claude -p` runs in the practice folder; then app session; then real sessions (intent "Success").
- Boundaries: Always / Ask first / Never, from B/AGENTS.md and the intent constraints (git writes and settings changes need his yes per command; helpers Sonnet/Haiku with model+effort; fail closed except no-fit / not-found = tell him at top of reply; no work data in tracked files).

### OUT/plan.md
Overview paragraph must say plainly: every step from now to "first slice running live in real sessions" is listed in order; the next piece (the practice test) is written in full; each later step is one line naming the decision or practice-test result it waits on, per B/AGENTS.md "Plan only up to the next decision Jackson must make". Plain words throughout; explain any technical word in the same sentence.

Sections:
1. Path roots.
2. His decisions this plan carries out (exact words): Q1-Q15 short form pointing to the intent file, plus 2026-11-06 answers.
3. Facts already established (each with F file:line), especially from F/probe-logging.md: Skill call seen by the before-tool check as tool_name "Skill", tool_input {"skill": NAME}; after-tool check fires for Skill; prompt_id same across the turn's events; helpers' tool calls carry agent_id/agent_type; a helper's preloaded skill arrives with NO Skill call (so the gate must credit preloads read from the helper file's `skills:` list); the prompt-time check fires once per session, not for helpers; a typed /skill fires only the typed-command event (UserPromptExpansion), not the before-tool check; `--setting-sources project` keeps his own hooks out of practice runs. From F/docs.md: deny holds in every permission mode; crash/timeout/bad output lets things through unless onFailure "block" (installed version 2.1.316 is new enough, F/env.md); prompt-time check timeout drops the context but the prompt still goes through; reply-end 8-in-a-row limit and the setting that raises it; agent hooks experimental. From F/env.md: his Mac-wide settings already have 5 reply-end checks (one can send back) and a Write|Edit before-tool check (rubrix gauntlet gate) — these share the send-back limit and must be accounted for; Battery's 11 helpers have no Skill tool (F/battery.md).
4. Roadmap: ordered pieces, each one line, each naming what it waits on:
   - Piece 0: practice test (this plan, in full).
   - Checkpoint A with Jackson: practice-test results + held questions.
   - Piece 1: skill map file + prompt-time "tell" check for the first slice (7 always-use skills + "write a plan" job).
   - Piece 2: before-tool gate + its record of loaded skills (after-tool record of Skill calls, preload credit, session-start reset on startup/resume/clear/compact, per-task re-call, always-allowed tools per Q6, fail closed with onFailure block, skill-not-found = tell, no block).
   - Piece 3: reply-end check: script first, then Sonnet checker; never let an unbacked reply through; raise the 8-in-a-row limit (his yes on that setting).
   - Piece 4: the required test case: a "write a plan" request with no prep files (answered-rulings sheet, command results, review checklist) is caught (record 2026-11-03).
   - Piece 5: with/without tests per routed skill (skills.md:955-962 method).
   - Piece 6: app session in the practice folder (his click), then Mac-wide install (his yes on the settings change, backup first), then real-session runs.
   Checkpoints with Jackson between pieces.
5. Piece 0 in full, as a spike charter (spike-charter.md sections) AND as tasks in planning-and-task-breakdown format (description, acceptance, verification command, dependencies, files, size, owner with model+effort). Questions it must answer, each PROCEED/PIVOT/STOP with a pass/fail test:
   U1 refused call: what the agent sees, and whether it then calls the named skill (does the agent follow the tell);
   U2 onFailure "block": a crashing / timing-out / bad-output prompt-time check and before-tool check really block;
   U3 the always-allowed tools (Q6) pass through an in-script allow list; and the exact tool names involved (Skill, AskUserQuestion, ExitPlanMode, ToolSearch, SubagentHandback/hand-back, file send, page tools) — take names from F where seen, else mark to find in the run;
   U4 two tool calls in one turn at the same time: does the record of loaded skills stay correct (race);
   U5 Workflow-started helpers: does the before-tool check fire, what agent_type shows, is the preload visible;
   U6 reply-end: the raised limit setting works; how the check sees the reply (last_assistant_message);
   U7 session start sources testable in practice runs (resume via --resume; compact if possible); mark what only the app can show;
   U8 Sonnet agent-hook at reply end: works, and tokens and seconds it adds per turn (measure; report to him, do not trim);
   U9 preload credit: the gate can find the helper file from agent_type and read its `skills:` list.
   Items only the app can show (self-started turns, warnings shown to him, task-list "new task" signal, reply text visible before the check) go to Piece 6, listed.
   Timebox: "(mine) proposed" value, listed as a question. Owner of each task: a named helper (Sonnet, effort stated) or me (orchestrate and audit) or Jackson.
6. Checkpoint A questions (held until the practice test; each must later be put to him as multiple choice with sourced options): what counts as a "new task" (Q8); what proof of every step looks like (Q10); which planning skills the "write a plan" job routes to (Q14 said "the planning skills"; record lists several); the skill map's path; how the router sits with his 5 existing reply-end checks and the rubrix gauntlet gate (rubrix is deprecated per his memory "Rubrix deprecated for battery" — say only that it exists, the decision is his); cost per turn.
7. Pre-mortem: each failure mode with its guard (checklist part C list) — "Fails if X → guard Y". Mark unguarded ones as open with a proposed fix.
8. Risks table (risk, impact, mitigation).
9. Boundaries reminder: nothing touched outside the practice folder before his yes on this plan; every git write and settings change needs his yes per command.

Rules: no guesses; every fact sourced to F or a doc line you opened; anything you decide yourself is marked "(mine)" and listed as a question; no work email/org names; plain words; no "Recommended" labels. Keep plan.md under ~250 lines and spec.md under ~120.

Before returning: run S1-S7 from the checklist on your draft yourself (by grep/script where possible) and fix what fails. Return: paths written, line counts, and the S1-S7 results.
