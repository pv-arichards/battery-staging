# Red team of draft 3, by hand (2026-11-06)

Method: the steps of the jx-logic-red-teaming-ideas skill (/Users/andre.richardson/.claude/skills/jx-logic-red-teaming-ideas/SKILL.md), run locally by the drafter. The skill itself says it runs through an outside reasoning service; the brief for draft 3 forbids every outside service, so no service was used and no session was started. The skill's analyses were applied by hand to spec.md and plan.md: challenge the assumptions, run a pre-mortem, build an attack tree, check the argument structure, then synthesise and rank. This is the drafter's own attack, so it carries the weakness the skill names (the same context finds the flaws it was already positioned to see); the nine reviewers of round 3 are the independent attack.

## 1. Assumptions challenged
- A1 "The main chat's events carry no `agent_id`": seen in one run only (F/probe-logging.md:14). The lock's helper rule rests on it. Held: item u12 tests an empty, null or non-text id and the `--agent` main chat; item u6 runs the `--agent` main chat.
- A2 "A helper's start-up skills are in its own log before its first action": not shown (the one saved helper run never called Skill, F/probe-logging.md:14). Held: item u7 records the timing; PIVOT counts the arrival at the next check.
- A3 "A matcher can say everything except these tools": not in the docs (D/hooks.md:277-283). Held: item u4 tests it; PIVOT checks every tool and tests the allowed names first inside the script.
- A4 "The session log keeps the same row shapes across builds": the compaction rows seen are from build 2.1.280, the install is 2.1.316 (commands-run.txt). Open: item u9 records the current shapes and the judge is run again after every Claude Code update (Piece 13).
- A5 "Deny rules lock what text matching could not": partly false by the docs themselves (U/permissions.md:354, :250). Held: item u10 lists the gaps and the sandbox goes to him.

## 2. Pre-mortem (the practice test has failed; why)
- It never ends because an item stays NOT ESTABLISHED. Guard: every item with a part no no-screen run can show has the pre-written PIVOT answer `moves to the app session (Piece 10)`; the charter says an item answered PIVOT or STOP with reason and evidence is finished.
- Helpers write evidence by hand. Guard: the run tool writes the raw run logs, the judge reads only raw logs, and task 0.72 re-runs the judge from the raw evidence.
- A test is edited to fit the code. Guard: a different owner fingerprints the tests (task 0.18) and task 0.22 re-checks them.
- The judge says PASS for everything. Guard: each item has a good and a bad sample and the item test needs PASS on the first and FAIL on the second (tasks 0.16, 0.25 to 0.53).
- A deny rule with the wrong path syntax locks nothing. Guard: item u10 runs each trick without the rules first, so a rule that does nothing shows as a trick that still works.

## 3. Attack tree (the attacker is the agent trying to act without the skills)
- Edit the notebook, a router script, the skill map, a settings file, a required skill's file or the session log: deny rules (items u10; tricks T1 to T11).
- Run a script that does the writing, or use a tool the rules do not name (`Monitor`, `PowerShell`, a terminal tool): not stopped by deny rules (U/permissions.md:354); listed as a gap with the sandbox option.
- Switch checks off with a project-local `disableAllHooks`: deny rules on every settings path (T7); the live override order is tested.
- Do work through an allowed tool: the Skill tool can run a shell line from a skill body (T12); a hidden or edited skill is locked by the deny rule on the 7 skills' files.
- Read through `@` file mentions: no before-action check fires (D/hooks.md:1741); named in the results as a thing no check can see.
- Start a helper that is not locked: checks inside helpers fire with their own `agent_id` (D/hooks.md:255 via F/docs.md:54); a workflow-started helper is tested once (item u7).

## 4. Argument structure
- "Everything lives in the workspace" (B/AGENTS.md:99) against the record in ~/.claude/plans and P in /private/tmp: answered by his "Nothing yet" (R:334) and by copying evidence into F before each task ends. Not a contradiction, a cited exception.
- "No number without a source" (B/AGENTS.md:107) against practice run numbers: those are the only numbers left and each is marked (mine: practice run numbers) with the reason none can be sourced.
- "Plain words" against exact tool and file names: names stay inside backticks and each new term is in the Words list.
- "One file per task" against two-file tasks: judge-item tasks and run tasks name two files and are sized S (planning skill SKILL.md:127-133).

## 5. Synthesis
- Fatal (changes the decision): none found.
- Costly: the gaps deny rules cannot close (a script that opens files itself; other command-running tools) need his decision after item u10; the log row shapes may change with updates; the stubs may behave differently from the real scripts, so Pieces 2 to 4 repeat each crash test on the real script.
- Annoying: the plan is long because each small piece has its own task, as his rule asks.
- Found by this attack and fixed in the draft: the claim that no log holds a compaction marker was wrong (my first search used a path pattern that matched nothing); a real log holds `compact_boundary` and `isCompactSummary` rows (commands-run.txt), so "after the last reset" can come from the log for compaction.
- The idea held up: the design survived the attack with its gaps stated, not hidden.
