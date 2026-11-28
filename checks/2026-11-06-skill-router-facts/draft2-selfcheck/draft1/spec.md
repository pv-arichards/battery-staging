# Spec: automatic skill router, first slice (draft 1, 2026-11-06)

Reviewed by: nobody yet. Nothing outside the practice folder is touched until Jackson says yes to the plan. Every "(mine, Mn)" is my pick, not his, and has a matching question in plan.md section 6a.

Path roots:
- J = /Users/andre.richardson/Documents/jackson-richards
- B = J/pv-arichards/battery-harness
- OUT = B/docs/specs/2026-11-06-skill-router
- I = B/docs/intent/skill-router.md (the confirmed intent)
- R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md (the record of his answers)
- S = B/docs/specs/2026-11-03-skill-map-research/sources (saved Anthropic pages; skills.md is there)
- F = J/checks/2026-11-06-skill-router-facts (facts gathered this session: env.md, battery.md, docs.md, earlier-work.md, probe-logging.md)
- P = /private/tmp/claude-501/router-spike (the practice folder; created by plan.md task 0.1)

Words: a hook is a small script Claude Code runs on its own at set moments; the gate is the hook that runs before each tool use and can refuse it; fail closed means stop the action when a check breaks. More in I:6-16.

## 1. Objective
- What and why: I:18-29 (the router, its purpose, and its test). His words: "When I send a prompt... should signal and trigger automatically... There should be no manual invocation... I asked for a skill router." (I:22)
- Users: Jackson and every agent on this Mac (I:31-33). Success: I:66-69.
- This spec covers the first slice: the always-use layer (his 7 skills) plus the "write a plan" job (I:52, I:55-57). It also covers the practice test that comes first (plan.md section 5).
- Not decided yet: what counts as a new task (Q8), what proof of every step looks like (Q10), which skills the "write a plan" job routes to, the map's path. These wait for Checkpoint A (plan.md section 6b).

## 2. Commands
Only commands that have been run. All were run while the facts in F were gathered (2026-11-06) and their output is in F; from B unless noted.
- Run one Battery test: `python3 -I tools/test_check_commands_run.py` (F/battery.md:18-19: "Ran 10 tests", OK). Same form for any test_x.py: `python3 -I tools/test_x.py` (F/battery.md:10-14). Exception: test_check_merge.py uses `cd tools && python3 -m unittest test_check_merge -v` (F/battery.md:15).
- Run a hook script by hand: `python3 -I tools/check_named_skills.py --text "use /handoff and /supermatt:handoff"` (F/battery.md:51, ran at :70-79). `--text` is its only flag; `--help` falls through to reading standard input (F/battery.md:60).
- Live Claude Code run in the practice folder, from inside the task's own folder `P/<task>/proj`:
  `claude -p "<prompt>" --setting-sources project --permission-mode acceptEdits --max-turns <N> --output-format stream-json --verbose --debug-file <log path> < /dev/null`
  (F/probe-logging.md:4, three runs with N = 6, all exit 0; N per task is plan.md M12). `--setting-sources project` keeps his own hooks out (F/probe-logging.md:28). `< /dev/null` skips a 3-second wait (F/env.md:41, :45). `--max-turns` works but is not in `claude --help` (F/env.md:52).
- Read-only version checks: `claude --version` gives 2.1.316 (F/env.md:4); `python3 --version` gives 3.14.4 and `jq --version` gives jq-1.7.1-apple (F/env.md:33-34). The `timeout` command does not exist here (F/env.md:35).
- Router-specific commands (the hook scripts, the map check) are not listed: none has been written or run. Each is added here when its task has run it.

## 3. Project structure
Real today (F/battery.md:8):
- `B/tools/`: Battery's scripts, one `test_*.py` beside each.
- `B/tools/fixtures/`: test inputs (folders `copilot`, `merge` exist).
- `B/tools/`, `B/docs/` and `B/GLOSSARY.md` are untracked in git (F/battery.md:136), so nothing there is in a commit.
Proposed (mine, M1/M2), none exists yet:
- Skill map: `B/tools/skill-map.json`, read only by the hook (Q12, I:50). The exact path is not decided; it is a question.
- Hook scripts and tests: `B/tools/skill_router_*.py` with `B/tools/test_skill_router_*.py`.
Practice test:
- Spike code lives only in `P` (created by task 0.1). Its evidence and a copy of the spike scripts are copied to `J/checks/2026-11-06-skill-router-spike/` (mine, M3; created by task 0.9), because nothing needed may live only in a temporary folder (B/AGENTS.md:71, item 8).
- Each practice task works in its own folder copied from `P/template`, so logs never mix (plan.md task 0.1).
- The earlier logging probe is at /private/tmp/claude-501/router-probe/proj; its settings copy is F/probe-logs/probe-settings.json (F/probe-logging.md:3).
Spec folder: `OUT/{review-checklist.md, spec.md, plan.md}` (R:292).

## 4. Code style
Every Battery tool follows one header and one shape (F/battery.md:23-27). The real sample, `B/tools/check_named_skills.py` lines 1, 6-7 and 20:
```
"""Find every skill Jackson names in a message (`/name` or `/plugin:name`) and refuse to go on if one cannot be found.
Jackson: "when things like this happen, i must be notified immediately. fail closed on everything should be applied
everywhere. let nothing silently fail."
By hand:  python3 -I tools/check_named_skills.py --text "use /handoff and /supermatt:handoff"
```
Rules, each from the files read:
- Standard library only; run as `python3 -I`; end with `sys.exit(main())` (F/battery.md:24-26).
- Docstring: purpose, a "Why:" paragraph with a dated Jackson quote, how it is wired, then a "By hand:" line (F/battery.md:27). A test asserts the "python3 -I" and "By hand:" text exist (F/battery.md:27).
- A hook script that breaks prints a block decision as JSON and exits 0 (F/battery.md:26; check_named_skills.py:235-238 opened this session).
- Do not copy the `NOT_HIS` skip in check_named_skills.py (F/battery.md:58). It ignores helper reports and scheduled runs because they are not his words; Q11 says the router covers those turns.
- Names are verb plus object and component-prefixed (/Users/andre.richardson/.claude/CLAUDE.md:40, "Self-describing names"); words are plain (B/AGENTS.md:29).

## 5. Testing strategy
His rule: "Whatever I agreed upon is what these tests are to ensure you have implemented." (B/AGENTS.md:45-47). Every test names its source: a decision number, an intent line, or his quoted words. A test of something I chose is labeled (mine). Each ask gets one test written first that fails when the ask is missing.

Ladder, in this order (I:66-69; R:291, R:293):
1. Failing test per ask, offline, against saved real hook inputs (F/probe-logs/*.jsonl).
2. Real `claude -p` runs in the practice folder (the form in section 2). His correction: "Practice folder first" (R:293).
3. An app session in the practice folder, started by his click (plan.md Piece 6).
4. Real sessions after the Mac-wide install, which needs his yes on the settings change.

Asks and the test each needs:
| Ask | Source | Test (fails first) |
|---|---|---|
| Tell the skill, then refuse every tool until it is called | Q1 "Both" (I:39) | prompt with no skill named: refused, then skill called, then allowed |
| Crash, timeout, bad output all block | Q5, R:264 "Everything else is fail close." (I:43) | six faulty-script variants, plus no-onFailure controls that let through |
| Skill tool, reach-him tools, tool loader, hand-back always pass | Q6 "Above + tool loader" (I:44) | each tool name passes while Read is refused |
| No retry limit | Q7 (I:45) | many refusals in a row; record what the agent does |
| Reset on start, resume, clear, compact; each helper owes its calls | Q8 "Missing + per task" (I:46) | after resume the gate refuses again; helper with no call is refused |
| Reply checked at its end; unbacked reply blocked, never let through | Q9 (I:47), R:290 "Never let it through" | always-block reply check keeps blocking past 8 when the limit is raised |
| Script first, then Sonnet checker | Q15 "Script, then agent" (I:53) | script blocks a reply with no source mark; checker blocks a claim with none |
| Every turn is covered | Q11 "Every turn" (I:49) | helper report and scheduled turn get the tell (app part: plan Piece 6) |
| Skill not found: tell him at the top, never block | R:264 "that skill checking script is the one exception where if the skill cannot be found, you don't block, you just tell me so I can fix it." | missing skill name gives a notice and no refusal |
| A "write a plan" request with no prep files is caught | R:89 "Yes, add it" | request with no answered-rulings sheet, command results or review checklist is flagged |
| Each routed skill helps | Q9 "Both" (I:47); S/skills.md:955-962 | with and without run per skill (plan Piece 5) |
| Proof of every step | Q10 (I:48) | held until Checkpoint A |

## 6. Boundaries
Always:
- Fail closed; a failing check tells Jackson at the top of the same reply, with what failed, the cause and options (B/AGENTS.md:73).
- Name the model and effort of every helper; Sonnet or Haiku only (B/AGENTS.md:49).
- Check every claim against a source opened this session (B/AGENTS.md:21); mark my own picks "(mine)" (B/AGENTS.md:61).
- Plain words; plan only up to the next decision he must make (B/AGENTS.md:29, :57-59).
- Keep all practice work inside P until he says yes to the plan.
Ask first (wait for his yes, per command):
- Any git write (B/AGENTS.md:53).
- Any settings change, including raising the 8-in-a-row limit (R:290) and the Mac-wide install (I:75).
- Running a Workflow-started helper in the practice test (plan.md question M9).
- Any helper on a model other than Sonnet or Haiku (B/AGENTS.md:49).
Never:
- Touch ~/.claude/settings.json before his yes (R:291, R:293).
- Block when a skill cannot be found; tell him instead (R:264). Block on everything else that breaks (R:264).
- Put work data in tracked files (I:76).
- Guess, or present a decision of mine as his (B/AGENTS.md:61).
- Treat a call as proof of use: a skill trigger "tells you Claude found it, not that it did what you intended" (S/skills.md:953, F/docs.md:139).
