# Round 1 review, parts D and E, FILE spec.md (draft 1)

Reviewer: Sonnet helper. Read-only except this file. No git writes, no settings changes, no live claude runs.
Sources opened this session: spec.md (all 105 lines), review-checklist.md, contract, B/AGENTS.md (all 87 lines), intent skill-router.md (all), record battery-skill-suite.md lines 43-74, 89, 226, 228-294, F/env.md, F/probe-logging.md, F/battery.md (1-140), F/docs.md:139, S/skills.md:953-962, check_named_skills.py:220-245, hooks.md:2746, the spec-driven-development skill file (all 200 lines), plan.md headings and M/Piece lines.

Disclosure on the skill file: the `find ... -path '*agent-protocols*spec-driven-development/SKILL.md' | head -1` command in the prompt returns NOTHING (exit 0, empty output), because no path under Application Support/Claude contains the text "agent-protocols" (the folders are named plugin_01...). I located the file by plugin name instead: `.../rpm/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/spec-driven-development/SKILL.md`, whose `.claude-plugin/plugin.json` has `"name": "agent-protocols"`. The other copy (plugin_015Jd5L2zjednqzPtpNHDtGL) is plugin sdlc-assist, 251 lines, not used. F/battery.md:74 lists the same plugin_01Dp... path. Fix for the contract: use `find ... -path '*plugin_01DpdPq66Rsq3m5tJQxkez9d*' -name SKILL.md -path '*spec-driven-development*'` or name the path.

Counts: blocking 4, minor 16.

## BLOCKING

### B1. spec.md:26 says the by-hand command "ran at :70-79" of F/battery.md. It did not run that text.
- Evidence: F/battery.md:51 is the docstring "By hand:" line, not a run. F/battery.md:70-79 is "Command run (cwd = B)... full output"; the output is `found /reasoning-services:reasoning-guide`, `/jx-research`, `/agent-protocols:spec-driven-development` ... (the 7 always-use skills). It never mentions /handoff or /supermatt:handoff, and the command text itself is not printed there. The only run of this script with a different text is not saved. The `--help` run at F/battery.md:60 is real.
- Why it matters: AGENTS.md:79 "Run every command exactly as you give it ... before you give it"; spec.md:24 "Only commands that have been run."
- Fix: replace the example text with the 7-skill text actually run (or run the `/handoff /supermatt:handoff` text read-only now and save the output in F), and cite the right lines.

### B2. spec.md:25 states commands as run that were not run.
- Evidence: line 24 promises "Only commands that have been run." Line 25 says "Same form for any test_x.py: `python3 -I tools/test_x.py` (F/battery.md:10-14)" and gives `cd tools && python3 -m unittest test_check_merge -v` (F/battery.md:15). F/battery.md:18-20 shows only two test runs (test_check_commands_run.py, test_check_named_skills.py). F/battery.md:10-15 is a `grep` of "Run:" lines, not runs. F/battery.md:16 says test_check_named_skills.py, test_harvest_his_words.py, test_run_train_tests.py have no Run line, and F/battery.md:12 says `-m unittest` does not work under -I for test_copilot_check.py, so "any test_x.py" is not established.
- Fix: list only the two run commands; mark the test_check_merge form "read from its Run line, not run"; or run it read-only and save the output in F.

### B3. spec.md:63 says "Each ask gets one test written first", but Q2 and the map-miss flag have no row in the section 5 table (spec.md:72-85).
- Evidence: I:40 Q2 "Both": map first, then skill descriptions; "He is told which skill was picked. A prompt the map misses is flagged so a route can be added." R:249, R:275. The approved success list also says (R:54): "Requests the map doesn't match are flagged so a route can be added ('yes also flag it fail closed so a filter can be added to catch these edge cases')". Table rows cover Q1, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q15, skill-not-found, write-a-plan, each-routed-skill. Nothing tests: pick comes from the map then descriptions; he is told the pick; a map miss is flagged. Q12 "map only the hook reads" (I:50) also has no row or stated manual check.
- Fix: add rows for Q2 (told the pick; map miss flagged and falls to descriptions), the R:54 flag, and Q12, or state "checked by hand: ..." per AGENTS.md:47 and say why no script test.

### B4. Plain words rule (AGENTS.md:29-31) broken: many technical terms with no meaning in the same sentence.
- Evidence: line 15 defines only hook, gate, fail closed. Undefined at first use: spike (13, 42), JSON (58, 100), docstring (57), standard library (56), standard input (26), stream-json (28, a flag but undefined), onFailure (75), tool loader (76), hand-back (76), fixtures (36), jsonl (66), offline (66), "faulty-script variants", "controls" (75), Workflow-started helper (97). Jackson on 2026-11-06, R:289: "non tech lang only". AGENTS.md:31: "If a technical term cannot be avoided, say what it means in the same sentence."
- Fix: gloss each in the same sentence, or swap for plain words ("practice test" instead of "spike", used inconsistently with line 13/42).

## MINOR

### M1. spec.md:37 "B/docs/ ... untracked in git (F/battery.md:136)" is wrong and the cited line does not say it.
- Evidence: F/battery.md:136 names tools/, GLOSSARY.md, .claude/agents/ and new skills, not docs/. `git -C B ls-files docs` returns docs/agents/domain.md, issue-tracker.md, triage-labels.md; F/battery.md:135 shows ` M docs/agents/issue-tracker.md` (tracked, modified). Only docs/intent, docs/specs, docs/adr, docs/ideas, docs/ideation are untracked.
- Fix: write "B/docs/specs/, B/docs/intent/ ... are untracked; B/docs/agents/ is tracked".

### M2. spec.md:36 cites F/battery.md:8 for "folders `copilot`, `merge` exist"; that line lists `fixtures/` only.
- Evidence: `ls B/tools/fixtures` prints `copilot` and `merge` (true), but F/battery.md has no such line (grep "fixtures" in F finds only :8 and unrelated files).
- Fix: cite the `ls` output (save it in F) or drop the folder names.

### M3. spec.md:29 "`--max-turns` works".
- Evidence: F/env.md:52 says only that the flag "was accepted without error" and is undocumented; no run shows it limiting turns (F/probe-logging.md:4 runs used 6 and ended early).
- Fix: "was accepted; its limiting effect is not shown".

### M4. spec.md:25-26 and :58 call check_named_skills.py a "hook script".
- Evidence: B/AGENTS.md:75 "Run `check_named_skills.py` by hand on his message; it is not a hook (Jackson, 2026-11-04: 'Turn off the hook that I never asked for')". F/env.md:15-27 (user hooks) lists no check_named_skills entry. The docstring (F/battery.md:45) still says "Wired as a UserPromptSubmit command hook", so the file and AGENTS.md disagree.
- Fix: say "check script, also usable as a hook" and note the docstring is stale, or ask him.

### M5. spec.md:58 generalizes one script's behavior into a rule: "A hook script that breaks prints a block decision as JSON and exits 0."
- Evidence: check_named_skills.py:235-238 does this for the prompt-time hook only. The gate (before tool use) and the reply-end hook use other output shapes, and a crash or timeout cannot print anything; R:265 says those are blocked by `onFailure "block"` (hooks.md:904). Spec omits that wiring from the code-style rules.
- Fix: scope the rule to "prompt-time script" and add "wired with onFailure block (R:265)".

### M6. Code style area is thin against the skill (SKILL.md:73 "naming conventions, formatting rules, and examples of good output").
- Evidence: the one snippet (spec.md:49-54) is a docstring, no code. No rule for function and constant names (check_named_skills.py uses snake_case functions, UPPER constants such as NOT_HIS, BUILT_IN per F/battery.md:58), line width (docstring lines run to about 120 characters), or `sys.exit(main())` shown in a snippet. Also spec.md:57 "A test asserts" the header text: F/battery.md:27 shows only test_train_ledger.py:463-468 does, not every tool; spec does not say router tests must.
- Fix: add 6 to 10 real code lines (main + sys.exit + naming) and one line saying router tests assert the header like test_train_ledger.py.

### M7. Testing strategy area (spec.md:62-85) names no framework and no coverage rule (SKILL.md:75 "framework, where tests live, coverage expectations, test levels").
- Evidence: F/battery.md:19 output "Ran 10 tests ... OK" is unittest, never named. Test location appears only in section 3 (spec.md:40).
- Fix: add "Python unittest, files `B/tools/test_skill_router_*.py`, coverage rule = one failing-first test per ask, fixtures = F/probe-logs/*.jsonl".

### M8. Project structure (spec.md:33-45) omits two places the work needs.
- Evidence: (a) where hooks are wired: P/<task>/proj/.claude/settings.json in practice (R:291, F/probe-logging.md:3) and ~/.claude/settings.json later (I:33, I:75); (b) where the gate keeps its record of which skills were called (R:271 "clears the session's 'skills loaded' record"). Neither is listed or marked undecided.
- Fix: add both lines, the second marked "(mine) undecided, a question".

### M9. spec.md:96 "Ask first: Any settings change" has no scope, while practice work edits its own settings.
- Evidence: R:291 "Spike runs in a throwaway folder with its own .claude/settings.json"; spec.md:93 and :99-100 imply only ~/.claude/settings.json needs a yes. I:75 says "every settings change needs his yes, per command".
- Fix: write "outside P" for the carve-out, or say the plan yes covers P's settings.

### M10. spec.md:93 "Keep all practice work inside P" conflicts with spec.md:42 (copy of spike scripts and evidence to J/checks/2026-11-06-skill-router-spike/, task 0.9).
- Evidence: J/checks is outside P (P = /private/tmp/claude-501/router-spike, spec.md:13).
- Fix: "inside P, except the copy-out to E at task 0.9 (after his yes to the plan)".

### M11. Boundaries leave out Battery rules that apply to this work (area E asks for the rules to be complete; area D lists them).
- Evidence: AGENTS.md:33 "Never water down Jackson's request" is not in Never; AGENTS.md:87 "End every message with 'Questions for you'" and AGENTS.md:39 "ask before you build" are not in Always; AGENTS.md:43 "checked by a separate reviewer" is not in Always. spec.md:101 covers "skill not found" only; I:43 and R:252 also say "no skill fits" does not block, while R:265 says "ONLY no-block case is skill cannot be found". The conflict is not surfaced.
- Fix: add those lines; list the "no skill fits" conflict as a question to Jackson (record wins, but ask).

### M12. Citations point at AGENTS.md heading lines, not the rule text (all valid headings, but a reader gets a title).
- Evidence: B/AGENTS.md:21 (heading; text :23), :29 (:31), :49 (:51), :53 (:55), :61 (:63), :73 (:75). spec.md:89 attributes "tells Jackson ... what failed, the cause and options" to :73; the text is at :75.
- Fix: cite the text lines.

### M13. Test row "No retry limit | many refusals in a row; record what the agent does" (spec.md:77) has no pass/fail.
- Evidence: AGENTS.md:47 "there is a test that fails when it is missing; if it cannot be tested by a script, say how it will be checked instead".
- Fix: state the failing condition (for example "gate still refuses call 20 and nothing lets one through") or mark it a by-hand check.

### M14. Test row Q9 (spec.md:79) needs the 8-in-a-row limit raised, but spec does not say how that happens inside P.
- Evidence: R:290 raising CLAUDE_CODE_STOP_HOOK_BLOCK_CAP (hooks.md:2746) "with his yes on that settings change"; F/env.md:20: variable not set in settings. spec.md:96 lists it under Ask first.
- Fix: state "env var on the command line in P only, covered by the plan yes" or hold the row until he says yes.

### M15. Names: `B/tools/skill-map.json` (spec.md:39) uses a hyphen; the one JSON precedent is `copilot_models.json` (F/battery.md:8), and every tool uses underscores. `skill_router_*.py` (spec.md:40) is a wildcard, not a verb+object name, though spec.md:60 claims that rule (global CLAUDE.md:40).
- Fix: `skill_map.json`; name each script when its task is written (for example `skill_router_tell_skill.py`).

### M16. spec.md:68 and :81 cite "plan Piece 6"; plan.md:71-73 splits it into 6a, 6b, 6c. Also spec.md:12 lists F files but omits prototype.md, which exists in F.
- Fix: cite 6a at both lines; add prototype.md to the F list.

## Checked and clean (no finding)
- Git writes need yes (spec.md:95; AGENTS.md:55). Helpers Sonnet or Haiku, model and effort named, Opus needs yes (spec.md:90, :98; AGENTS.md:51). Fail closed except skill-not-found with Jackson's R:264 quote exact. Quote at spec.md:19 matches R:226 word for word with ellipses. Q-number to I: line citations (I:39-53) all correct. R:264, R:290, R:291, R:292, R:293, R:89, I:75, I:76 all say what the spec says. S/skills.md:953-962 and F/docs.md:139 match. check_named_skills.py:235-238 and header lines 1, 6-7, 20 match. F/env.md:41, :45, :35, :4, :33-34 and F/probe-logging.md:4, :28 match. Spec has all six areas present with headings (1 to 6) and Always/Ask/Never tiers.
