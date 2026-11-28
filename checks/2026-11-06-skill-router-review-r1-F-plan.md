# Round 1, Part F (Plan shape): plan.md (reviewer findings, 2026-11-06)

Read in full: plan.md (187 lines), review-checklist.md (71 lines), spec.md (104 lines), B/AGENTS.md (the "Plans pass review" rule), the planning-and-task-breakdown skill (sdlc-assist copy, K/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/planning-and-task-breakdown/SKILL.md, 257 lines; a differing agent-protocols copy sits at K/plugin_01DpdPq66Rsq3m5tJQxkez9d/...; plan.md:106 correctly cites the sdlc-assist one, lines 79-104 are Step 4), and the research-spike-and-poc skill (K/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/research-spike-and-poc/SKILL.md, 89 lines).

Note on the skill search: the `find` strings in the prompt return nothing as typed (`-path '*sdlc-assist*...'` and `-path '*agent-protocols*...'` match no path). Plugin folders are named `plugin_<id>`; I found the files with `find ... -name SKILL.md -path '*planning-and-task-breakdown*'`.

Counts: blocking 6, minor 11.

## Checked and found fine
- Roadmap (plan.md:57-73) lists Pieces 0 to 6c in order, each later piece one line with a "Waits on" cell; checkpoints A, 1, 2, 3, 4 fall between pieces. Task format fields (acceptance, verification, dependencies, files, size, owner) are present on all of 0.1 to 0.10.
- Cited line ranges are right: research-spike SKILL.md:28-35 (charter) and :52-60 (outcomes); planning SKILL.md:79-104 (task format); B/AGENTS.md:57-59 (plan only to next decision); B/AGENTS.md:71 item 8; S/skills.md:955-962 (with/without method, opened); spike-charter.md exists (52 lines).
- 0.1 count: `grep -c '"type": "command"' F/probe-logs/probe-settings.json` printed 9 when I ran it, and `json.load` shows 9 event keys (UserPromptSubmit, PreToolUse, PostToolUse, PostToolUseFailure, Stop, SubagentStart, SubagentStop, SessionStart, UserPromptExpansion).

## BLOCKING (ranked)

### B1. The charter has no success-criteria field and no overall decision rule
- plan.md:77-86. The charter bullets are Evidence, Helpers, What could fail, Red team, Question, Non-goals, Timebox, Quarantine, Run form. The skill's step 1 requires "Success criteria: What evidence will count as 'answered'?" (research-spike SKILL.md:30-35) and its Verification list repeats it (SKILL.md:85). The format the plan says it follows has a "Success criteria" section with a combining rule: spike-charter.md:22-27 ("PROCEED = 1 to 4 all pass"). plan.md only has per-item pass tests in the section 5 table (:90-100) and the "Question" at :82 is a nine-part catch-all, not "a single decision" (SKILL.md:32).
- Task 0.9 (plan.md:126) records each item's PROCEED/PIVOT/STOP but never gives one spike-level Proceed/Pivot/Stop (SKILL.md:54-60, :88). What happens if the timebox ends with items unrun is also not stated ("all helpers stopped at the limit", :84, but no rule for partial results).
- Fix: add a "Success criteria" bullet to the charter naming what counts as answered (e.g. which of U1 to U9 must PASS for PROCEED, which STOPs end the spike), plus one overall outcome line and a partial-results rule; add the overall outcome to task 0.9.

### B2. Tasks 0.4 and 0.6 (and 0.3) touch far more than 5 files; the file counts in the plan are wrong
- plan.md:116 (0.4) lists "4 paths". Per plan.md:93 U2 alone is 6 faulty variants plus 6 controls = 12 variant folders, each with its own settings.json (plan.md:116 says "one folder per variant"), and U3 adds at least variants a, c, d (:94). That is 15+ settings files plus run_variants.sh plus evidence, size "M" (3-5 files). Checklist F: "no task touches more than about 5 files"; skill Verification: "No task touches more than ~5 files" (SKILL.md:251); XL = 8+ "Too large - break it down" (SKILL.md:133).
- plan.md:120 (0.6) says "(4)": U6 has parts a, b (two ways), d (crash and sleep), e (plan.md:97) and U8 has with/without runs (:99), so at least 8 settings variants.
- plan.md:113 (0.3): "Files: the 5 scripts" but the acceptance also creates "one deliberately broken copy per guard (allow list, reset, credit, atomic write)" = 4 more files; 9 files.
- Fix: split 0.4 into 0.4a (U2) and 0.4b (U3), 0.6 into U6 and U8, and 0.3 so broken copies are their own listed task or listed in Files; or state the generated variant folders as one folder per task and count them honestly. Re-size by the skill's file table (SKILL.md:127-133).

### B3. The only judge of every live result, spike_check.py, is never tested to PASS; its exit codes are undefined
- plan.md:111 (0.2) acceptance tests spike_check.py only on empty logs ("exits 1 and every item shows FAIL"). Nothing in 0.2 to 0.10 shows it can print PASS on known-good logs or FAIL on known-bad ones, even though saved real logs exist (F/probe-logs/*.jsonl, which plan.md:111 already uses for the scripts' tests). A checker that always prints FAIL passes task 0.2; one that always prints PASS passes nothing until the live runs, and 0.10 re-runs the same checker. The project's own rule is "A check that cannot miss is not a check" (spike-charter.md:23, cited at plan.md:113 for the scripts but not for spike_check.py).
- Verification of 0.4 to 0.8 (plan.md:116-124) is "`spike_check.py --item Un` exit 0 (or print NOT ESTABLISHED with the reason)". An exit code that is 0 for both PASS and NOT ESTABLISHED cannot tell a pass from an unproven item, and the exit codes for FAIL and NOT ESTABLISHED are never defined (only "exits 1" with empty logs, :111). Against the fail-closed rule (B/AGENTS.md "Fail closed") an unproven item must not look like a pass.
- Fix: in 0.2 add acceptance that spike_check.py (a) prints PASS for a crafted good log set and FAIL for a crafted bad one per item, (b) has fixed exit codes (0 only for PASS; distinct nonzero for FAIL and NOT ESTABLISHED), and name the fixture files; change the 0.4 to 0.8 verification to "exit 0" only, with NOT ESTABLISHED recorded in results.md as a separate path.

### B4. Task 0.3 has an acceptance condition with no verification command, and its broken copies are not in Files
- plan.md:113. Acceptance: "one deliberately broken copy per guard ... each fails at least one test". Verification lists only the test run and `cmp`. No command runs the four broken copies, and no path names where they live. The same happens in 0.2: "every test names its source (Q number or M number)" (:111) has no command (a grep for `Q[0-9]+|M[0-9]+` per test would do).
- Fix: add to 0.3 Verification a loop over the four broken-copy files expecting each run to fail (non-zero), and list the broken copies in Files; add the grep to 0.2.

### B5. The 0.10 verification cannot tell a failing receipt from a passing one
- plan.md:128. Acceptance: "receipt marked PASS with no blocking item". Verification: `ls /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-spike-check.md`, which succeeds for a receipt marked FAIL or full of blocking items. (The "no receipt means UNCHECKED" rule is the only thing it proves.)
- Fix: `grep -c '^Result: PASS' <receipt>` equals 1 and `grep -ci 'blocking' ...` is checked against a defined field (e.g. a "Blocking: 0" line); define the receipt line format in the task.

### B6. Tasks 0.5 to 0.8 are not "written in full": missing descriptions and missing setups for several sub-items
- plan.md:118-124 (0.5, 0.6, 0.7, 0.8). The skill's task has a Description paragraph (SKILL.md:86); 0.6 and 0.8 have none, and 0.5/0.7 give only a partial one.
- 0.5 title is "Run U1 and U4" but only gives prompts for U1(a) and U4. Nothing says how U1(b) (a typed `/spike-skill-a`) or U1(c) (12 refusals in a row, plan.md:92) is produced. U1(c) needs a setup that makes an agent keep calling a refused tool 12 times; that is not specified, though the turn limit of 20 exists in M12 (:145).
- 0.6 gives nothing for how U6(a) to (e) run (env variable vs settings-file form, crashing and sleeping reply-end scripts, the 30-turn limit, counting send-backs against `--max-turns`) or how U8's Sonnet agent hook is configured and its "3 runs with and without" measured.
- 0.7: U7's four sources (startup, resume, clear, compact; plan.md:98) are not broken into runs; only the agent files are described.
- Fix: for each of 0.5 to 0.8 add a Description that states, per sub-item, the folder, the settings variant, the exact prompt, the turn limit and the log file the checker reads; or split into one task per U item.

## MINOR

1. plan.md:109 (0.1) labels the size "S" but lists 4 files; the skill's table makes S = 1-2 files, M = 3-5 (SKILL.md:127-133). Fix: size M.
2. plan.md:109 (0.1) says the grep "prints 9 ... that output was not saved in F". Checklist S3 requires saved output. I re-ran it now: prints 9. Fix: save the output into F, and use a `json.load` event count rather than a line count, since `grep -c` counts lines, not events.
3. plan.md:111, :113 (0.2/0.3): `python3 -I` removes the script's own folder from the module path (I ran a two-file test with and without `-I`: the plain run printed `ok 1`; the `-I` run raised `ModuleNotFoundError: No module named 'helper_mod'`). Battery's tests avoid this with `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))` (B/tools/test_check_commands_run.py:11, test_check_named_skills.py:12). Task 0.2's "fails because the scripts do not exist" would pass on an import failure that persists after 0.3. Fix: add the sys.path line to the 0.2 acceptance, or test the scripts only by running them as subprocess commands.
4. plan.md:120 vs :118 and :124. 0.6 says "tasks 0.4 to 0.7 each use their own folders, so they may run side by side", but 0.5 depends on 0.4 (:118) and 0.8 on 0.7 (:124). Fix: say exactly which of them may run side by side. Also no reason is given for 0.8 depending on 0.7.
5. plan.md:106 says "Order puts the riskiest first after setup" but: setup (0.1 to 0.3) builds all five scripts, including the full gate with credit logic and four modes (:113), before any live run, so the first live answer is late and the slicing is horizontal (skill Step 3, SKILL.md:57-77; fail-fast, SKILL.md:113). U2/U3 only need a minimal crashing/sleeping gate. U6 (STOP if the limit cannot be raised, his "Never let it through", plan.md:30, :97) runs after U1 and U4 (U4 has an offline fallback and low STOP risk, :95), and U6 depends only on 0.3. Fix: split 0.3 so a minimal gate precedes 0.4; order or run 0.6 beside 0.4; write the risk rank per item in section 5.
6. plan.md:114 and :129. Checkpoint 0-a is "(me)", not with Jackson, and has no checklist (skill checkpoint format SKILL.md:117-123). Piece 0 runs 10 tasks with one human checkpoint at the end; the skill wants one every 2-3 tasks (SKILL.md:112). No checkpoint sits after 0.4 to 0.8. Also nothing closes the roadmap after 6c (plan.md:73). Fix: add a checkpoint (me, with a command list) after 0.4/0.5 and after 0.8; add a closing checkpoint after 6c.
7. plan.md:60 vs :132, :146. Piece 0 "waits on his yes on this plan", but section 6a says twelve answers (M1 to M12) come "before Piece 0 starts". Of those M1 and M2 (map path, script names) are not used by Piece 0 at all and duplicate 6b-5 (:153). Fix: put M3 to M12 in Piece 0's "Waits on" cell; move M1 and M2 to Checkpoint A (AGENTS.md "a step that depends on an unanswered decision stays one line").
8. plan.md:69 Piece 5 waits on "final skill list", but no question in 6b asks for it and no owner is named. Fix: add it to 6b, or name the source (Piece 1 map).
9. plan.md:126 (0.9): `spike_check.py` printing "one line per item" proves nothing about E/results.md content. Fix: `grep -c '^U[1-9]' E/results.md` equals 9.
10. The plan states no task-list target (skill SKILL.md:161-164: default `tasks/todo.md`, or name the tracker). B/tasks does not exist (ls: No such file or directory). Fix: one line saying tasks live in plan.md section 5 and the roadmap, not in tasks/todo.md.
11. Sizing rules in the skill: more than ~2 hours of agent work per task, "and" in the title, and more than 3 acceptance bullets mean break it down (SKILL.md:137-141). Titles 0.4 to 0.7 all say "and"; 0.2 and 0.3 have 4 to 5 acceptance conditions; no per-task time is given against the 4-hour timebox (plan.md:84). Fix: split as in B2/B6 and add a time estimate per task so the timebox is checkable.

## Verification commands run for this review (read-only)
- `python3 -c "import json;d=json.load(open('.../probe-logs/probe-settings.json'));print(list(d['hooks'].keys()),len(d['hooks']))"` printed the 9 event names and 9.
- `grep -c '"type": "command"' .../probe-settings.json` printed 9.
- Two-file `python3 t.py` vs `python3 -I t.py` test in the scratchpad (outputs quoted in minor 3).
- `ls /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tasks` -> No such file or directory.
- `diff` of the two planning-and-task-breakdown copies (sdlc-assist version adds Output Files and a "no more than ~5 files" Verification line at SKILL.md:251).
