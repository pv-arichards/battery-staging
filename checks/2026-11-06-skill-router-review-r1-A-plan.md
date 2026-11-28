# Round 1 review, part A (Facts) plus script checks S3, S4, S6: plan.md

Reviewed file: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router/plan.md (read in full, 188 lines).
Method: opened every cited file:line (F = facts folder, D/S = saved Anthropic docs, K skill copies, R record, I intent, AGENTS.md, H/G hook scripts) and compared bytes; ran read-only commands (grep -c on probe-settings.json, python3 json read of the raw hook logs, ls checks for every path). No git, no settings change, no claude run.

Counts: 4 blocking, 10 minor.

## Blocking

B1. plan.md:81 says "The prototype is not built yet". It is built.
- Evidence: F/prototype.md:1-18 (prototype in /private/tmp/claude-501/router-proto/, "Ran 10 tests ... OK"); the folder exists now (common.py, gate.py, record.py, test_proto.py, test_output.txt, all dated Nov 6 00:45); F/prototype.md:20-37 lists 17 weaknesses, none carried into plan.md.
- Why it matters: false statement in the plan; the checklist (review-checklist.md part G) and AGENTS.md "Round 1 ... author builds and attacks a working prototype" depend on it; weaknesses such as item 4 (record only on tool_response.success true), item 5 and item 6 are relevant to Pieces 1-2 and the U items.
- Fix: replace the sentence with "prototype built, F/prototype.md; 10 tests pass; weaknesses 1-17 there", and add each open weakness to a U item or section 6b.

B2. Plugin-qualified skill names are treated as established but were never observed (plan.md:37 fact 2; also :100 U9, :113 task 0.3).
- Evidence: the only live Skill payload is the bare project skill "probe-skill" (F/probe-logging.md:11). F/earlier-work.md:206 item 19 lists "Exact form of a plugin skill name in a Skill call" as a live-test-only unknown; F/prototype.md:26 item 6 says "unverified which form the hook reports for plugin skills". I:57 lists 7 always-use skills, 5 of them plugin-qualified (reasoning-services:reasoning-guide, agent-protocols:spec-driven-development, anthropic-skills:doubt-driven-development, agent-protocols:source-driven-development, sdlc-assist:planning-and-task-breakdown). `grep -n -i "plugin skill\|qualified\|alias" plan.md` finds nothing.
- Why it matters: the gate's record and the first slice match on exactly these names; part A requires live-only unknowns to be spike items. It is also missing from fact 20 ("Not established").
- Fix: add a U item (call a plugin-qualified stub skill and a bare one; log tool_input.skill, tool_response.commandName, and the typed-command command_name) and add the item to fact 20; make fact 2 say "observed for a bare project skill name only".

B3. plan.md:42 fact 7 says a typed /skill "fired only the typed-command event (UserPromptExpansion)". Its own source says otherwise.
- Evidence: F/probe-logging.md:15: "events in order SessionStart, UserPromptSubmit, UserPromptExpansion, Stop". Raw log: UserPromptSubmit.jsonl for session 6352b754 holds prompt "/probe-skill" (python3 read of probe-logs/UserPromptSubmit.jsonl); R3.debug.log:190 shows the UserPromptSubmit hook finished. F/docs.md:67 also says UserPromptSubmit sees the raw typed line. The same wrong "only" is in R:294.
- Why it matters: the prompt-time tell does fire on a typed /skill; "only" misstates that and could lead to a tell that is skipped.
- Fix: "A typed /skill fired the prompt-time check and the typed-command event (UserPromptExpansion); the before-tool check did not fire (F/probe-logging.md:15)".

B4. S3 fails: verification commands were not all run, and the one run for this draft is admitted as unsaved.
- Evidence: plan.md:109 "the source copy printed 9 when I ran it for this draft; that output was not saved in F". I re-ran it: `grep -c '"type": "command"' probe-logs/probe-settings.json` prints 9 (and the compact form `"type":"command"` prints 0, so the spaced form in the plan is the right one). F has no saved output for `ls -R` (0.1, 0.9), `cmp` (0.3), `ls` on the receipt (0.10), or any `python3 -I <path> ...` call form for 0.2-0.8. /private/tmp/claude-501/router-spike does not exist yet (`ls` error), so none could have been run in place.
- Fix: run the command forms now in a scratch folder against stand-in files and save the output in F (for example F/commands-run.md); for commands whose script a task creates, write "runs after task N creates it" instead of claiming it was run.

## Minor

m1. plan.md:17 says "the three skills named below" under K. Only two are named with K paths: research-spike-and-poc (:77) and planning-and-task-breakdown (:106) (`grep -n "K/" plan.md`). Fix: "two".

m2. plan.md:50 fact 15 says the Mac-wide settings hold "a before-tool check on Write|Edit". F/env.md:21-22 shows two PreToolUse hooks (AskUserQuestion notifier and Write|Edit). The Write|Edit script says "Scoped to WLU only; all other paths pass" (G/gauntlet-gate.sh:15, resolved symlink), which the plan omits while stating it "ends in exit 2 on blocked paths" (:17-18). Fix: add the AskUserQuestion hook and the WLU scope.

m3. plan.md:52 fact 17 "a repeat call adds a short note" drops the condition. F/docs.md:134 (S/skills.md:609): the note appears only when the rendered content is identical; otherwise the full content is appended again. Fix: add "if the content is identical".

m4. plan.md:167 cites F/battery.md:58 for "a skill hidden from the agent cannot be called". Line 58 does not mention hidden skills; hidden is at F/battery.md:41-42 (docstring) and :67. F/earlier-work.md:246 is correct. Fix: cite :67 or :41-42.

m5. plan.md:165 cites F/docs.md:43, :49 for "the default for the before-tool check is 600 s". Only :43 says 600 s; :49 is onFailure. Fix: cite :43 only.

m6. plan.md:85 "never copied into B/tools (B/AGENTS.md:71, item 8; spike-charter.md:42)". AGENTS.md:71 item (8) is "nothing needed lives only in a temporary folder", which supports copying evidence to E, not the "never into B/tools" half; spike-charter.md:42 supports that half. Fix: split the two cites.

m7. S6: plan.md:134-135 (M1, M2) name B/tools/skill-map.json and B/tools/skill_router_*.py. They do not exist and are not marked as created by a named task (Piece 1 line :62 gives no path). Fix: add "(created in Piece 1)".

m8. Fact 20 (plan.md:55) omits a recording gap: PostToolUseFailure never fired (F/probe-logging.md:27) and whether a failed Skill load still triggers the after-tool record is unobserved (F/prototype.md:24 item 4). Piece 2 records "by after-tool check" (:64). Fix: add to fact 20 and require tool_response.success == true in task 0.3 tests.

m9. U9 (plan.md:100) says "offline: saved helper input gives probe-helper's list". The `skills: [probe-skill]` list exists only in /private/tmp/claude-501/router-probe/proj/.claude/agents/probe-helper.md (volatile, outside F). F/probe-logs/SubagentStart.jsonl carries only agent_type (F/probe-logging.md:25). Fix: copy probe-helper.md into F or build it in task 0.1.

m10. plan.md:54 fact 19 says check_named_skills.py "adds a note and blocks on failure". It blocks when a named skill is missing (F/battery.md:58, hook_output :204-209), the opposite of R:264 and B/AGENTS.md:75 ("do not block because you can't find a skill"). Also F/battery.md:54 says its wiring is not established and env.md:15-25 shows no such hook in user settings. Fix: state "blocks when a skill is missing, so its missing-skill branch cannot be copied; not wired in user settings (F/env.md:15-25)".

## Checked and found correct (no finding)
- Facts 1-4, 6, 8 against F/env.md and F/probe-logging.md lines cited; facts 5, 9-14, 17 against F/docs.md lines and the saved Anthropic pages (D/hooks.md:277-283, :879, :949-954, :1482, :1557, :2746, :4010-4023, :4175-4176; D/hooks-guide.md:972; the 8-block cap text matches byte for byte).
- Fact 15 sources: H/speak-style-gate.sh:5, H/stop-verify.sh:12 and :28, B/tools/check_commands_run.py:133 and :153, H/speak-style-len-backstop.sh:5 ("Does NOT block"), G/gauntlet-gate.sh:17-18; claude-notifier-on-stop.js has no "block" or "decision" text (grep).
- Fact 16, fact 18 and U9 counts (3, 2, 1, 2 skills; 7 with none) against F/battery.md:96-111 and :83-89.
- Fact 20 and the section 5 app-only list against F/earlier-work.md:193-196, :211, :238, :245, :246.
- Every Jackson quote in section 2 (R:253, :264, :289, :290, :291, :293, :89, Q-answers at R:262, :268, :278, :279, :280, :281, :283) matches the record; I:4, :40, :43, :57, :73, :75, :76 say what the plan says.
- Spike skill cites: K/.../research-spike-and-poc/SKILL.md:28-35, :52-60 and K/.../planning-and-task-breakdown/SKILL.md:79-104 match; S/skills.md:955-962 describes the with/without method; spike-charter.md:1-52, :23, :42 match; B/AGENTS.md:49, :53, :57-59 match.
- S6: every other path named exists (J, B, OUT, I, R, F, D, S, K, H, G and its symlink target, B/.claude/agents with 11 files, the memory index with the "Rubrix deprecated for battery" line); P and E are marked as created by tasks 0.1 and 0.9; `ls /private/tmp/claude-501/router-spike` confirms P does not exist yet.
