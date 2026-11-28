# Round 2 review, parts D and E, FILE spec.md (draft 2)

Reviewer: Sonnet helper. Read-only except this file. No git writes, no settings changes, no live claude runs.
Opened in full this session: review-r2-contract.md, review-checklist.md, spec.md (all 108 lines), AGENTS.md (all 115 lines, including the four end rules and the rest), the intent file (all 81 lines), the record lines 40-100 and 224-329, the spec-driven-development skill file (all 200 lines), F/docs.md sections 2-4 and 13, F/battery.md (sections 2, 3, 5), the r1 DE-spec receipt (read to line 50).
Commands I ran (all read-only): `grep -L '^tools:.*Skill' B/.claude/agents/*.md | wc -l` printed 11; frontmatter scan of the 11 helper files (all `model: sonnet`); `sed -n 228,245p` of check_named_skills.py (sample matches spec lines 58-71 byte for byte); `grep -cF` of 7 quotes against the record (each found) and of the tests quote against AGENTS.md (found); an `ast` scan of three Battery tools for functions over 40 lines (none); `ls` of tools/ (no skill_map.json, no skill_router_* files, as spec says); `find` for a workspace copy of battery-skill-suite.md (none).

Counts: blocking 9, minor 12.

Round-1 DE-spec blocking items (B1 by-hand command not run, B2 unrun test commands, B3 Q2 and Q12 tests missing): confirmed fixed (commands-run.txt:29-31 holds the `/handoff /supermatt:handoff` run; spec.md:85 has the Q2 and Q12 row). B4 (plain words) is NOT fully fixed: see B4 below.

## BLOCKING

### B1. The record that every citation points to lives only in a home-folder plan file.
- Where: spec.md:10 (`R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md`), and every `R:` cite after it.
- Evidence: AGENTS.md:99 "Nothing lives only in the agent's private memory, home-folder plan files, or temporary folders." `find /Users/andre.richardson/Documents/jackson-richards -iname "*battery-skill-suite*"` printed nothing; the only copy is the 106,802-byte file at ~/.claude/plans (ls -la). The record is the source of his decisions (AGENTS.md:67 "Write each answer he gives into the active plan file").
- Fix: copy the record into the workspace (for example B/memory/), re-point R there, and say in the spec which copy is the live one; or ask him which home the record keeps.

### B2. His add-on helper answer ("Both", R:315) is missing from the spec: no requirement, no test, no boundary.
- Where: spec.md:25-35 (first build list), spec.md:82-97 (test table), spec.md:99-102. `grep -n -i "add-on" spec.md` finds only line 34 (out of scope: turning off add-ons).
- Evidence: record line 315: `"Both". Add-on helpers that can't call skills are refused and he is told which one got stuck; work moves to Battery and built-in helpers; the refusal names the Battery or built-in helper to use instead.` The contract names it as a change since draft 2. plan.md:184 (H3) still offers it as an open question with options.
- Why: AGENTS.md:35 (never change his request without his knowledge) and :47 (a test that fails when it is missing); intent Q8 says each helper owes its own calls, and 125 of 199 add-on helper files name tools without Skill (plan.md:42).
- Fix: add a bullet to section 1 ("Add-on helpers 'Both'", R:315), a test row ("an add-on helper with no Skill tool is refused; the refusal names that helper and a Battery or built-in helper to use instead"), and tell the plan author H3 is answered.

### B3. spec.md:102 cites the wrong line of AGENTS.md for the rubrix rule.
- Where: spec.md:102 "wire any rubrix rule, check or gate where it can steer or block an agent (B/AGENTS.md:103)". The same wrong cite is at plan.md:199 (H7).
- Evidence: AGENTS.md:103 is the "Small pieces, never the whole thing at once" rule. The rubrix rule is the heading at AGENTS.md:113 and its text at :115. AGENTS.md grew after draft 2 was written.
- Fix: cite B/AGENTS.md:115. Re-run the citation check on every `B/AGENTS.md:N` in spec.md and plan.md (I checked the others in spec.md: :23, :31, :35, :39, :43, :47, :51, :55, :59, :63, :71, :75, :87, :91, :95 all land on the right rule).

### B4. Plain words rule broken: technical terms with no meaning in the same sentence (round-1 B4 only partly fixed).
- Where and what (spec.md): `python3 -I` (lines 39, 40, 73-75, 81; never explained, only "hides it" at 75); "Standard library only" (73); `lower_snake_case`, `UPPER_SNAKE` (73); "Docstring" (74); "put their own folder on the path first" (75); "exits 2 ... error output; exit 2 blocks" (76; exit code never explained); "Python unittest" and "jsonl" and "prototype" (81); `stream-json`, `--verbose`, `--debug-file`, `acceptEdits`, `--max-turns` (42; only three flags get a reason); the codes "G-1, G-2, G-3" (92-93) with no plain meaning; "ConfigChange check" (28).
- Evidence: AGENTS.md:31 "If a technical term cannot be avoided, say what it means in the same sentence." Record line 289 (his words): "non tech lang only". Round 1 B4 flagged the same family (docstring, standard library, JSON, stream-json) and these are still there.
- Fix: gloss each term in the same sentence (for example "python3 -I: run Python in isolated mode, ignoring the user's own folders and settings") or add them to the Words block at spec.md:14-19 and say "terms in code and commands are the tool's own names".

### B5. Two things he asked for have no test that fails when they are missing.
- Where: spec.md:84 (Q11 row) and spec.md:86 (R:57/R:56 row).
- Evidence 1: intent I:49 and record line 278: Q11 "Every turn" covers "Typed prompts plus scheduled runs, /loop, helper reports and session messages." The row at spec.md:84 tests a plain prompt, a helper-report prompt and a scheduled-turn prompt only. No /loop turn, no session (other-session) message. F/docs.md:21 lists these as separate firing cases (scheduled task incl. /loop iteration, background subagent report, another session's message).
- Evidence 2: spec.md:33 says "the map stays out of rules files (R:56)". The test at spec.md:86 for "R:57, R:56" checks only that the note is under 10,000 characters (a docs limit, F/docs.md:20). Nothing fails when map text is put in AGENTS.md or CLAUDE.md.
- Rule: AGENTS.md:47 "For each thing he asked for, there is a test that fails when it is missing; if it cannot be tested by a script, say how it will be checked instead."
- Fix: add /loop and other-session-message prompts to the Q11 row (saved inputs or built from F/docs.md:21); split R:56 into its own row ("a script search of AGENTS.md and both CLAUDE.md files finds no skill-map content") and keep the 10,000-character check as a docs-limit test labelled with F/docs.md:20.

### B6. No test or rule that a router failure still lets the always-allowed tools through (fail closed must never stop him being reached).
- Where: spec.md:27 (always-allowed list), spec.md:88 (each allowed name passes), spec.md:91 (crash, too slow, bad output, missing script, killed process each block).
- Evidence: AGENTS.md:75 "Every check you build reports its failure to Jackson, including when the check itself breaks; it never stops the agent from reaching him." Record line 265: "The Q6 pass-through tools stay exempt by matcher so a blocking failure cannot lock the agent out of the skill tool or out of reaching him." F/docs.md:49: with `onFailure` "block" a crash does what exit 2 does. So a crashing gate that also covers the Skill tool or the question box locks the agent with no way out. The row at 91 says every variant "blocks" without saying that the Q6 tools are excluded; row 88 tests the allow list only when the router works.
- Fix: add to row 91: "with the router broken (each failure variant), the Q6 tools still pass and the refusal for other tools names the failure"; write in section 1 that the Q6 exemption is by the check's matcher so a broken router cannot refuse them (R:265).

### B7. AGENTS.md "Small pieces" rule (end of file) is absent from Code style and Boundaries.
- Where: spec.md:73-78 (code style), spec.md:100 (Always list).
- Evidence: AGENTS.md:103: "A review covers one file per run. Functions do one job each; a function over 40 lines is split before review, one function per task, with tests run before and after." The spec lists 11 Always rules and omits this one, and the Code style section gives naming and docstring rules but no function-size rule. Checklist part D lists "one file per review run". AGENTS.md:91: skipping a rule is a violation.
- Fix: add to Code style "one job per function; no function over 40 lines (AGENTS.md:103); sample file's longest function is main at 23 lines (check_named_skills.py:223-245)", and to Always "one file per review run; tests run before and after any split".

### B8. The tamper lock is planned his way only; Anthropic's route for a hard deny is not planned first or put to him with both quotes.
- Where: spec.md:28 (tamper "Both"), spec.md:101 (Ask first mentions "permission deny rules for the tamper lock" only as a step to tell him about).
- Evidence: AGENTS.md:95 "plan it Anthropic's way, then put each such case to Jackson for approval, quoting both, before applying it." F/docs.md:42 (hooks.md:434): "the `if` filter is best-effort... use the permission system... to enforce a hard allow or deny." The spec's design has the router script refuse shell commands that name its files, which is the pattern-matching the page advises against; the plan itself names the Anthropic route as a gap to send to him (plan.md:87, U10; F/unlock-research/anthropic.md:89). The spec never says Anthropic advises differently, and never quotes both.
- Fix: in spec.md:28 state: "Anthropic's route for a hard deny is the permission system, not a hook pattern (hooks.md:434). Plan the deny rules first; ask him to approve, quoting R:296 ('Both') and hooks.md:434." Keep the router-side refusal as the second guard.

### B9. The spec says the settings files inside the practice folder are "covered by his yes to Q1"; that yes does not exist, and Q1 says no settings.
- Where: spec.md:101.
- Evidence: plan.md:166 (Q1, unanswered): "It writes only under P, plus E and one receipt in J/checks; no git, no settings." plan.md:70 non-goals: "no edit of settings". plan.md:93 task 0.1 writes P/template/.claude/settings.json. His actual words are in the record: line 291 ("Spike runs in a throwaway folder with its own .claude/settings.json") and line 293 ("Practice folder first"; "each settings change still needs his yes"). "Q1" in spec.md:27 and :101 means two different things (intent Q1 "Both" vs plan.md Q1 "Start Piece 0?"). Intent I:75: "Every git write and every settings change needs his yes, per command."
- Fix: replace with "the practice-folder settings files follow from his choice 'Practice folder first' (R:291, R:293); plan.md Q1 asks him to start Piece 0", say "plan.md Q1" and "intent Q1" in full each time, and make plan.md:166 and :70 say they write project-level settings inside P only.

## MINOR

### m1. spec.md:78 cites `/Users/andre.richardson/.claude/CLAUDE.md:40` for "verb plus object, component-prefixed".
- Evidence: after the approved rubrix removal (record line 323) the rule is at line 38; line 40 is now "Keep canon files lean". Fix: cite :38.

### m2. spec.md:28 states "the file on disk still changes" as fact.
- Evidence: F/unlock-research/anthropic.md:216 tags that sentence ⁱⁿᶠ: "The file on disk is still changed... ⁱⁿᶠ (the page does not say the edit is reverted)". The saved page (hooks.md:2965) says only "the new settings are not applied to the running session". Fix: write "the page does not say the edit is undone, so the file may still change (unchecked; a practice-test item)".

### m3. spec.md:32 "'no skill fits' cannot happen in the first build" is the author's reasoning, written as fact with no cite.
- Fix: label it as reasoning from the 7 skills applying to every turn (inference), or drop it.

### m4. spec.md:92-93 tests are sourced to the prototype attack (G-1, G-2, G-3), not to something he asked.
- Evidence: AGENTS.md:47 "A test of a detail you chose yourself is labeled as yours." Fix: tie them to Q1 (nothing runs until called) and Q8 (each helper owes its call) and R:296, and add "(mine)" where no ask covers them.

### m5. spec.md:90 treats a typed /skill as counted once the session log shows it; his Q10 says it counts only with proof of use (record line 276).
- Evidence: his proof demand is parked as Later (R:308), so the first-build rule is a stand-in. It is not marked mine. Fix: mark it "(mine, until proof is built: Q10)" and list it in the plan questions.

### m6. How he is told (map miss, missing skill) is not specified.
- Where: spec.md:26, :33, :91 ("gives a notice").
- Evidence: AGENTS.md:75 "stop and tell Jackson at the top of that same reply". F/docs.md:16-19: `additionalContext` reaches the agent; `systemMessage` is "Warning message shown to the user" (hooks.md:1067). A note only to the agent can be dropped from the reply. Fix: say which channel tells him (user-visible message plus agent note) and add a test that a user-visible message exists.

### m7. E, objective: no stated success criteria for the first build in the spec.
- Evidence: the skill file lines 53 ("What does success look like?"), 110-111 (template "Success Criteria") and 198 ("Success criteria are specific and testable"). spec.md:23 gives the purpose; the pass conditions sit in plan.md Checkpoint C (spec.md:96 points to it); the skill's "assumptions I'm making" list is not present either, only (mine) marks. Fix: add a short "Success looks like" list drawn from I:66-69 and the test table, and list the assumptions in one place.

### m8. E, commands: no command to run the new router tests, and the project's own pre-review script checks are not listed.
- Evidence: skill file lines 55-61 (full executable commands; test, lint). spec.md:39-41 lists two existing test files only. AGENTS.md:67 "Before any review, run the citation and quote checks by script". The scripts exist (F/draft2-selfcheck/s1_s7_check.py). Fix: add `python3 -I B/tools/test_skill_router_<verb>_<object>.py` (marked "runs after the task creates it"), the S1-S7 check command, and a line saying no lint or format tool exists in Battery (if `ls`/grep confirms it).

### m9. E, project structure: new folders have no stated purpose.
- Where: spec.md:51-52 (notebook folder, J/checks/2026-11-06-skill-router-spike, P).
- Evidence: record line 287: for the new docs/intent/ he chose "README inside folder"; global CLAUDE.md:39 "never create an undocumented folder". Fix: add one line per new folder with its purpose, and a task (or note) for a README where he has chosen that pattern.

### m10. spec.md:42 omits that `--max-turns` is not in `claude --help`.
- Evidence: F/env.md:52 "max turns: NOT ESTABLISHED in help ... accepted without error... not documented in --help". Round-1 M3 raised the same. Fix: add "accepted by Claude Code, not listed in --help (F/env.md:52); whether it stops a run is a practice-test item (plan.md:73)".

### m11. spec.md:28 has a stray space before the semicolon ("settings files ;").
- Fix: remove the space.

### m12. Stale neighbours (outside this file, noted so they are not missed).
- plan.md:40 item 15 says his Mac-wide settings hold "five reply-end checks"; four rubrix hooks were removed (record line 323). plan.md:199 (H7, "How are his rubrix checks retired?") is answered by record lines 321-327. plan.md:184 (H3) is answered by record line 315. Fix: update plan.md in the plan reviewer's pass.

## Checked and found sound (not findings)
- All six areas of the skill are present (objective, commands, project structure, code style, testing strategy, boundaries with always / ask first / never).
- All 7 quotes attributed to him in spec.md match the record by fixed-string search.
- The code sample at spec.md:58-71 is byte-identical to check_named_skills.py:232-245; `BUILT_IN` (line 31) and `NOT_HIS` (line 189) exist.
- All 11 helper files list tools without Skill and carry `model: sonnet` (grep output 11); the grep command in spec.md:41 behaves as stated.
- B/AGENTS.md cites other than :103 land on the right rule; F/ cites I spot-checked (docs.md:20, :32, :46, :49, :138, :139; env.md:35, :45; probe-logging.md:4, :8, :15, :28; claude-help.txt:84, :163; battery.md:93, :135-136) are right.
- No work email, employer name or work-account data in spec.md (grep for wlu, squire, kitt, gallant, armoury, "@", employer found nothing).
