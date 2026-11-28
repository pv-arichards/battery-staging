# Round 2, Part F (Plan shape): plan.md (draft 2), reviewer findings, 2026-11-06

Read in full: review-r2-contract.md; plan.md (209 lines); review-checklist.md (72 lines, Part F at :59-65); planning-and-task-breakdown SKILL.md (sdlc-assist copy at K/plugin_015Jd5L2zjednqzPtpNHDtGL, 257 lines); research-spike-and-poc SKILL.md (found with the given `find`, K/plugin_01DpdPq66Rsq3m5tJQxkez9d, 89 lines); s1_s7_check.py (370 lines); round-1 receipt r1-F-plan.md; findings-map.md; spike-charter.md:20-52; the last ~45 lines of the record; B/AGENTS.md headings and the rules at :53, :85, :93, :97, :101, :105, :113.

Counts: blocking 10, minor 11.

## Round-1 Part F blockers: status
- B1 (no success criteria / overall rule): FIXED at plan:68-69. The compound Question remains (minor 1).
- B2 (file counts): MOSTLY FIXED. No task lists more than 5 paths; but see blocking 4 (bundled tasks) and minor 5 (sizes).
- B3 (judge never tested to PASS, exit codes undefined): PARTLY FIXED. Exit codes defined at plan:98; good/bad test exists, but see blocking 6 (interface undefined, per-item fixtures missing).
- B4 (acceptance with no command): PARTLY FIXED. Still open for 0.5 (blocking 7).
- B5 (receipt check): FIXED, `Result: PASS` and `Blocking: 0` lines at plan:122.
- B6 (tasks not in full): PARTLY FIXED; run tasks 0.8 to 0.13 are still one or two sentences each (blocking 4).

## Self-check script: did it run, and does it truly test?
I ran it exactly as the plan says: `python3 -I /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/draft2-selfcheck/s1_s7_check.py <OUT>/spec.md <OUT>/plan.md`. Output today:
```
S4: FAIL (1 problems)
    plan:129  cited file does not exist: G/gauntlet-gate.sh
S6: FAIL (1 problems)
    plan:129  path does not exist: G/gauntlet-gate.sh
OVERALL: FAIL      (exit 1)
```
The saved draft2-selfcheck-output.txt says OVERALL PASS, and the record says "self-check script S1-S10 PASS on draft 2". That is no longer true: the rubrix removal moved `/Users/andre.richardson/.claude/rubrix-gates/` (`ls` -> No such file or directory; backups/rubrix-removal-2026-11-06/ holds the move list).

Blind spots. I made 6 broken copies of plan.md in the scratchpad (one fault each) and ran the script on each; I diffed every copy to confirm the fault was in. Results (only the two stale-path failures above appeared, so each of these was NOT caught):
- p1: task 0.9 `Needs: 0.8` changed to `Needs: None` -> S2 silent. S2 (script lines 145-155) only checks that a read file is made by an earlier task in list order; it never reads `Needs`.
- p2: task 0.1 `Needs: 0.15` (forward cycle) -> silent. Same cause. S1 only requires the field to be non-empty (script :133-135).
- p3: the 0.7 Check replaced with `` `true` (runs after task 0.7 creates it) `` -> silent. S3 (script :164-170) accepts ANY backticked text followed by the marker; it does not test that the command touches the task's output.
- p4: a new line "The new rule (mine) is hidden here." -> silent. S10 (script :331-341) takes the last word before "(mine" ("rule") and passes it if that word occurs anywhere in section 7; common words always occur. M15 only caught a word absent from section 7.
- p5: Timebox changed from 8 hours to 1 hour -> silent. Nothing compares the timebox with the task times (they sum to 510 min = 8.5 h, see blocking 5).
- p6: `Size: S, 20 min.` changed to `Size: banana.` -> silent. Size is only checked as non-empty.
Caught correctly: a sixth file in a task (S8 fired). So S2, S3, S10 and the Needs/Size fields can pass while wrong. The script tests nothing from checklist Part F (dependency order, checkpoints, risk order). It is useful for paths, quotes and cites; it is not evidence the plan shape is right.

## BLOCKING (ranked)

### B1. Facts, section 5, H7, Piece 8 and Piece 10 describe his settings as they were before the rubrix removal; one question asks him again what he already approved
- plan:40 (fact 15: "five reply-end checks, a before-action check on Write|Edit"), plan:128-131 (section 5: "three are in his rubrix folder", "Write|Edit ... G/gauntlet-gate.sh:15-16"), plan:60 and :131 (Piece 8 "stand-in copies of his existing checks"), plan:63 (Piece 10 waits on H7), plan:199-202 (H7 "his settings still hold the Write|Edit gate and three reply-end checks").
- Evidence: `python3` over /Users/andre.richardson/.claude/settings.json now lists only: Stop (notifier node script; python3 -I .../tools/check_commands_run.py with a `printf '{"decision":"block"...}'` fallback), PermissionRequest, PreToolUse AskUserQuestion, UserPromptSubmit, SubagentStop, SessionStart. No PreToolUse Write|Edit, no rubrix Stop hooks. Record, last ~30 lines: "On 'Which removals do I have your yes for?' (rubrix, multi-select, 2026-11-06): ... 4 hooks from settings ... All four approved". Note the one reply-end check that remains and CAN block is Battery's own check_commands_run.py; section 5 does not cover it.
- Also stale: plan:129 and :199 cite `B/AGENTS.md:103` for "rubrix retired"; line 103 is now the "Small pieces" rule; the rubrix rule is at :113-115.
- Fix: rewrite fact 15, section 5, Piece 8 and Piece 10 rows from the current settings.json; delete H7 (answered by his approval); re-cite AGENTS.md:113; re-run the self-check to PASS.

### B2. H3 asks again a question his later answer settled, and no task builds what he chose
- plan:57 (Piece 5 waits on H3), plan:145 ("OPEN: H3"), plan:184-187 (options A gate only Battery's / B gate all / C named types). Record, near the end: "On 'Add-on helpers ... What should happen to them?' ...: 'Both'. Add-on helpers that can't call skills are refused and he is told which one got stuck; work moves to Battery and built-in helpers; the refusal names the Battery or built-in helper to use instead." (contract note repeats it.) Brief rule: nothing he decided is asked again.
- No task or piece writes or tests "the refusal names the helper to use instead" (`grep -n -i "instead\|got stuck" plan.md` finds neither in any task; U7 plan:84 only tests refusal of the no-tool stand-in).
- Fix: drop H3; add a Piece 4/5 line and a U7 pass test for "refusal names a Battery or built-in helper".

### B3. Piece 4 is scheduled before the decisions that decide what it builds
- plan:56 (Piece 4 "tamper locks" waits on "Piece 3; U3, U4, U10") versus plan:87 (U10: "lock decision is H9"), plan:203-209 (H8: whether a switch file lifts the lock; H9: lock the 7 required skills' own files and a Mac read-only flag on the router's files). H8 and H9 are asked at Checkpoint A but listed as waiting-on only for Piece 10 (plan:63) and Piece 5 (per-file yes). Checklist F: each later step names the decision it waits on; AGENTS.md:57-59: "a step that depends on an unanswered decision stays one line until he answers".
- Fix: add H8, H9 to Piece 4's "Waits on" cell.

### B4. Tasks bundle several problems and files; the new "Small pieces" rule and the planning skill both say split
- AGENTS.md:101-103: "one piece is one problem or one small change in one file, with a test that fails first." This rule was added after draft 2 (the draft cites rubrix at :103; it is now :113). Skill: "You find yourself writing 'and' in the task title (a sign it is two tasks)", "cannot describe the acceptance criteria in 3 or fewer bullet points", "two or more independent subsystems" (SKILL.md:137-141); "An agent performs best on S and M tasks" (:135).
- Tasks: 0.5 plan:100-101 (about 17 test topics across 2 test files, 4 acceptance conditions); 0.6 plan:102-103 (3 files: spike_common.py, spike_gate.py, spike_record.py); 0.7 plan:104-105 (3 scripts); 0.8 plan:107-108 "Run U3 and U4", card u3 "about 25 runs", 60 min; 0.9 "U1 and U2"; 0.10 "U5 and U6"; 0.12 "U8 and U9" (card u9 = 20 runs); 0.13 "U10 and U11". Titles of 0.4, 0.6, 0.7 also use "and". Run tasks 0.8 to 0.13 do not state each run's prompt, settings variant or log file (round-1 B6, still open).
- Fix: one task per U item for runs (12 runs-tasks max), one task per script file with its own test, and a one-line description of each card's runs.

### B5. Numbers offered to him carry no source, and two are wrong
- AGENTS.md:105-107 (added after the draft): a number or limit offered to Jackson "cites the source it came from, or says plainly that no official source was found and where you looked." Plan:73 and :166 mark 8 hours, 2 seconds, 50 writers, 30 bad inputs, 10 commands, 3 runs, 25 refusals, 6/12 turns, task times only "(mine)".
- Wrong number: "About 60 short runs" (plan:73). Cards named in the plan already exceed that: u3 about 25 (:107), u9 20 (:115), u2 6 (:109: 2 variants x 3), u11 12 (:117: chat/helper x with/without x 3) = 63 before U1, U4 to U8 and U10 are counted.
- Wrong number: Timebox "8 hours" (plan:71) but the task times add to 510 minutes = 8.5 hours (`Size:` minutes summed by script: 15 values, total 510), and the plan never says which tasks run side by side or gives a critical path. "25 refusals" (plan:73, :166) matches no row of the section 4 table (grep `25 ` finds only u3's "about 25 runs").
- Fix: for each number write "no official source found; looked in F/docs.md and the hooks docs" or cite it; recount runs; show the critical path against the timebox.

### B6. The "test file unchanged" guard cannot fail
- plan:97, :99, :101, :103, :105: `cmp test.py test.py.before` prints nothing. The `.before` copy is created by the same helper that has write access to both files, so a helper that edits the test also copies it to `.before` (or copies at the end) and `cmp` still passes. The skill/AGENTS requirement is a test that fails first and is not changed to fit the code (AGENTS.md:45-47). Task 0.6's helper E and 0.7's helper F are told "equals its before copy" but can edit both.
- Fix: after 0.4 and 0.5 finish, I record `shasum -a 256` of each test file in J/checks/ (outside P), and 0.6, 0.7 and Checkpoint 0-a compare against that.

### B7. The judge's command line is never specified, and the judge is not tested per item
- plan:98 (task 0.4) says only "reads an evidence folder and prints one line per item". Checks of 0.8 to 0.13 (plan:108, :110, :112, :114, :116, :118) call `spike_check.py --evidence <dir> --item U3`; neither `--evidence` nor `--item` appears in 0.4's Accept, in spec.md (`grep -n "item\|--evidence" spec.md` -> nothing) or in any test. A helper that writes a different command line makes every later Check fail on usage, not on evidence.
- 0.4's Accept (plan:99) tests the judge with edits of one good evidence set (Skill row deleted, success false, refusal removed, empty folder). Real lines exist only for hook events; U3, U5, U6, U7, U9, U10 and U11 have no saved good or bad example, so the test cannot show the judge fails a wrong U5 or U10. A judge that prints PASS for those items passes task 0.4 and then passes 0.8 to 0.13, whose Check is only "the judge exits 0" (circular).
- Fix: put the interface (`--evidence`, `--item`, exit codes) in 0.4's Accept; require one hand-made good and one bad evidence folder per U item (12 pairs) and a test that each pair gives PASS and FAIL.

### B8. Task 0.5: two acceptance conditions have no command and no way to run them
- plan:101: "run against the prototype, the G-1, G-2 and G-3 tests fail; run with no scripts present, every test fails". The Check lists `python3 -I test_spike_gate.py` "fails and names the three G tests" and a grep comparison, but (a) no command points the tests at the prototype copy (F/router-proto-copy/) rather than P; (b) no command shows "every test fails with no scripts present". With nothing in P the first command fails for all tests, so it also "names the three G tests" and proves nothing about the prototype. Round-1 B4 was "acceptance with no verification command" and was blocking.
- Fix: give the tests a path setting (e.g. an argument naming the scripts folder), and list two commands: one against F/router-proto-copy expecting exactly the three G tests to fail, one against an empty folder expecting all to fail.

### B9. `Needs` is incomplete and nothing checks it
- Task 0.8 reads P/run_card.py (made by 0.3) but Needs "0.4, 0.7" (plan:108); 0.7 Needs 0.5, 0.6 (:105), and 0.3 is not among them. Task 0.9 reads P/plugin/spike-plug/.claude-plugin/plugin.json (0.2) and P/run_card.py (0.3) but Needs only 0.8 (:110). Task 0.10 reads P/run_card.py, Needs 0.8 (:112). Task 0.11 reads helper files made by 0.2, Needs 0.8 (:114). Skill Verification: "Task dependencies are identified and ordered correctly" (SKILL.md:248). Plan:91 then says runs "may go side by side after 0.8", which is only safe if Needs is right.
- The script does not catch it (self-check p1/p2 above).
- Fix: add 0.2, 0.3 to Needs where read; add a check that every Reads path made by a task appears in that task's Needs.

### B10. The self-check claimed in the plan does not prove the plan shape, and it now fails
See the section "Self-check script" above: it FAILS today (stale G/gauntlet-gate.sh path), and its S2, S3, S10 and Size/Needs checks pass wrong plans (six demonstrations). Plan:10 and the record present it as the by-script gate for the draft.
- Fix: repair the five blind spots (S2 reads Needs; S3 requires the command to name a file the task lists; S10 matches the whole phrase, not one word; add a Size/time check and a timebox-vs-sum check), re-run, and add mutations for each.

## MINOR

1. plan:67 Question is still a bundle ("U1 to U11 ... and U12"), not the "single decision or unknown" of the spike skill (SKILL.md:32); the same split as the Piece 0 cards would let each be a small spike with its own PROCEED/PIVOT/STOP.
2. High risk first (checklist F; skill Step 5 "high-risk tasks are early", SKILL.md:113): plan:91, :107 say 0.8 comes first among live runs, but 0.5 to 0.7 build the tell, reset and helper-start scripts first; U3/U4 need only the gate and the tell. Reset (U6) and helper-start (U7) scripts could wait. No ranking of U1 to U12 by risk is shown; U2 ("agent never sees the reason" is STOP, plan:79) is arguably the linchpin and runs after U3/U4 in 0.9.
3. Checkpoints (skill Step 5, SKILL.md:112-123: every 2-3 tasks; checklist F: with Jackson between pieces). Pieces 1 to 4 and Pieces 5 to 8 have no Jackson checkpoint between them (plan:52-60); inside Piece 0 only Checkpoint 0-a (me alone, plan:106) falls between 0.7 and 0.8, so eight tasks (0.8 to 0.15) run with none. No checkpoint states pass items as the skill's format does (plan:106, :123 and rows 56, 61 are one-line descriptions).
4. Plan template (SKILL.md:166-209): no Overview paragraph, no Architecture Decisions, Task List not as checklists with phases, risks table lacks an Impact column (plan:134). Plan:3 cites SKILL.md:161 for "the planning skill allows a project to choose", but :161-164 says default tasks/todo.md and says an issue tracker named in the project's agent rules replaces it; B/AGENTS.md:3 names GitHub issues for tickets. The deviation (tasks inside plan.md) is backed by the record's plan-layout precedent line, not by the skill; cite that and flag the AGENTS.md:3 point to him.
5. Sizes: 0.1 has 4 files labelled "S" (plan:93; skill table S = 1-2 files, SKILL.md:127-133; round-1 minor 1 unfixed); 0.2 lists 5 files labelled "S" (plan:95); 0.1's `grep -c '"type": "command"'` counts lines, not events (round-1 minor 2 unfixed).
6. plan:95 Check `grep -L '^tools:.*Skill' .../agents/*.md` also lists a helper file with no `tools:` line, and that helper inherits every tool (sub-agents.md:300 "Inherits every tool available to subagents if omitted"), so the "no Skill tool" stand-in is not proven. Fix: also `grep -c '^tools:'` equals 2 and the no-tool file's line lacks Skill.
7. plan:101, :108: Check items that say "equals" (two commands compared by eye) and the fragment `` `--item U4` `` (plan:108 and similar) are not single runnable pass/fail commands (SKILL.md:93-95 style); S3 accepted the fragment only because of the marker.
8. Spike skill Verification: "Throwaway spike code either deleted or quarantined" (SKILL.md:89). Plan:74 copies all of P into E/practice-copy and the charter precedent says kept or deleted by his call (spike-charter.md:42); the plan names no keep/delete decision or label that E/practice-copy is not production.
9. Anthropic-versus-want not surfaced: sub-agents.md:300 says "To preload Skills into context, use the `skills` field rather than listing `Skill` here", while his "Give them the tool" (R:297) lists Skill. B/AGENTS.md:93-95 requires quoting both to him. (sub-agents.md:623 says omitting Skill from `tools` is how to stop skill calls, so his route is workable; the plan still should show the case.)
10. plan:42 (fact 17) and :184 (H3): "74 name no tools list" - those helpers inherit Skill (sub-agents.md:300), so the number that "cannot call Skill" is at most 125, not 199; the H3 facts as written imply 199 are stuck.
11. plan:165 "No default is suggested" versus AGENTS.md:85-87 "short answer choices and a suggested default"; the plan resolves a conflict between a Battery rule and a memory rule without telling him.

## Commands run for this review (all read-only; scratch files only in the session scratchpad)
- `find "/Users/andre.richardson/Library/Application Support/Claude" -name SKILL.md -path '*research-spike-and-poc*' | head -1` -> .../plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/research-spike-and-poc/SKILL.md
- the self-check command above (exit 1)
- six mutated copies of plan.md in the scratchpad, each run through s1_s7_check.py (only the stale-path failures and the S8 case printed)
- `python3` listing of ~/.claude/settings.json hooks; `ls /Users/andre.richardson/.claude/rubrix-gates`; `grep -n "^### " B/AGENTS.md`; `sed -n` of AGENTS.md lines 51, 55, 71, 75, 95, 99, 103; sum of the `Size: X, N min` values (510); `grep -n` of sub-agents.md for `tools` and `Skill`.
- Not run: mutation_tests.py (it writes under the facts folder's scratch/, outside this review's one writable file).
