Verdict FAIL. Blocking: 4. Minor: 6.
Part C (what it breaks). Reviewer: Sonnet, effort medium, fresh, read-only except this file.
Read this session: the plan, the checklist, ~/.claude/settings.json, the research record (RR), B/tools/train_watcher.py (head), B/.claude/skills/jx-audit-tree-shake/workflow.js (grep), B/tools/harvest_his_words.py (grep), skill files that name ~/.claude/plans (grep).
B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness. Claims are source-marked; "unchecked" means I did not run it.

## Blocking

C-B1. The plans deny rule and the Bash name guard break the files the review skills use as live rulings.
- Plan lines: 8 (hook refuses commands that name the plan folder), 16 and 25 (`Edit(~/.claude/plans/**)` deny).
- Evidence: B/.claude/skills/jx-query/SKILL.md line 12 names /Users/andre.richardson/.claude/plans/battery-skill-suite.md as "the record of Jackson's answers", and line 122 (M3) requires an edit to that file whenever an answer is a ruling. B/.claude/skills/jx-prompt-refining/SKILL.md line 24 reads the same file. The file exists now (`ls ~/.claude/plans` listed it). After install, the M3 edit is refused by the deny rule, and a `cat` of the file is refused by the name guard, so the ruling record can no longer be read or updated.
- The plan never mentions this file or a move of it. Jackson's own rule "Everything lives in the workspace" says it should move, but the plan has no step that moves it or repoints the two skills first.
- Fix: add a task before install that moves battery-skill-suite.md into the workspace and repoints jx-query and jx-prompt-refining (plus any other grep hit in B/.claude), with a script check that no file under B or ~/.claude/skills still names ~/.claude/plans.

C-B2. The tamper guard can be switched off by the same edit it is meant to catch, and its message may not reach Jackson.
- Plan lines: 12 and 36 (row 1: "report_private_changes.py at every session start reports the change"), 25 (SessionStart hook).
- Evidence: the report runs only because a hook entry in US (settings.json) starts it. An agent that edits US to remove the deny rules can remove that SessionStart entry in the same edit; then nothing runs and nothing is reported. The plan says the check "reports any edit to US" (line 13), but the check lives inside US. Separately, the plan says "exit 1 if any" (line 24), but a SessionStart hook's stdout or non-blocking exit code goes to the agent's context or the debug log, not necessarily to Jackson. I did not run this (unchecked), but it is not tested in Task 2 either. Row 1 depends on it.
- Fix: run the same report from a second place that is not in US (for example the Stop hook that already runs B/tools/check_commands_run.py, which is in the locked tools folder, or a check run by hand at /jx-handoff), emit the result as `systemMessage` JSON so Jackson sees it, and add a Task 2 case: remove the hook entry and confirm the other place still reports.

C-B3. The helper-model hook is never tested against helpers started by the review train's Workflow script, and a misfire would stop the train.
- Plan lines: 21 (fact 7, "Unknown ... whether a hook on Agent sees helpers started inside a workflow run"), 25 (Task 2 cases: only a plain Agent launch), 40 (row relies on the workflow's own models check).
- Evidence: RR C42 says the Workflow part of the matcher "was not exercised"; RR C112 is UNKNOWN. workflow.js launches every helper through `agent(prompt, opts)` (lines 89-97) with model and effort set from `MODELS_OK` / `DEFAULT_RUN` (lines 61-70). Two outcomes are possible and both are bad: (a) the hook sees those launches and the `model` field is absent or in a different shape, so exit 2 refuses every train helper (the plan's own `"onFailure": "block"` and "no model is refused" rule make that hard, not soft); (b) the hook never sees them, which the plan accepts (line 40) but never proves. The plan's Task 2 acceptance does not list a Workflow case, and RR C112 gave the fix ("one live test with a Workflow call under --settings").
- Fix: add a Task 2 case that runs a tiny Workflow script with one agent() call on haiku and records whether the hook fired and what `tool_input` held; if it fires with a different shape, change the guard before install.

C-B4. A global hook with `"onFailure": "block"` stops every Bash and Agent call in every project if its script moves, is mid-edit, or has a syntax error.
- Plan lines: 25 (both hooks `"onFailure": "block"`), 27 (Task 4: scripts "go through its copy-back step, or another home he names"), 44 (home in B/tools).
- Evidence: US is the user-wide file (it also serves his work repos under Desktop/ajcode; ~/.claude/projects lists them). RR C44: a hook pointing at a missing script with onFailure block "blocked every Bash call". The plan moves the scripts at install time (copy-back) and B/tools is locked against helpers, so a fix after a bad copy is a hand job by Jackson while every Bash call, including the one that would repair it, is refused. The existing hooks in US use `|| printf` fallbacks so they fail soft; these would fail hard everywhere. Also the model guard would refuse launches in his work repos where his "all LLM action happens within Battery" rule may not be meant to apply (unchecked, that is his call).
- Fix: (1) install order: copy scripts, run them by hand, only then add the hook entries; (2) a one-file undo (backup of US) written beside the install step, since Bash may be blocked; (3) put to Jackson as a question whether the hooks cover all projects or only battery-harness and jackson-richards (a project settings file would scope them).

## Minor

C-M1. The report fingerprints all of US, and US changes often for legitimate reasons.
- Plan lines: 24, 36. Evidence: US holds about 60 allow entries (settings.json lines 3-65) added by "always allow" clicks, plus model, theme and voice keys. Each click changes the file, so the report will fire often and Jackson will learn to ignore it.
- Fix: fingerprint only the guarded parts (the two deny rules, disableBypassPermissionsMode, the three hook entries), not the whole file.

C-M2. Task 2's live runs would also run Jackson's own user hooks.
- Plan line: 25. Evidence: `claude -p --settings` sits above US (RR C80), so US Stop hooks (check_commands_run.py, judge_one_reason.py, settings.json lines 81-98) and the notifier hooks also run in the test. RR C82 shows the method that avoids it: `--setting-sources project` plus `--settings`.
- Fix: name `--setting-sources project` in Task 2's command and say so in the plan.

C-M3. No fallback if the plans deny rule breaks plan mode.
- Plan lines: 39 (row: "Task 2 tests plan mode"), 25. Evidence: RR C115 UNKNOWN; RR C101 names `plansDirectory` as a redirect. The plan tests but says nothing about what happens if the test fails.
- Fix: add "if plan mode breaks: drop the plans deny rule, set plansDirectory instead (RR C101), and ask Jackson", so the task does not stall.

C-M4. The memory deny rule makes Claude Code's own memory writes fail every time, and the watcher counts failures.
- Plan lines: 11, 16. Evidence: the auto-memory folder is ~/.claude/projects/<project>/memory/ (RR Q179); this session's memory index is there. His pick was "Block writes, keep reading", so the block is intended, but each refused write returns an error the agent may retry, and train_watcher.py's LOOP rule blocks the 3rd identical changing call (docstring lines 5-8). Unchecked: how the main session behaves after a refusal.
- Fix: add one line to the plan that a refused memory write is expected, and make the refusal message (hook or rule) say "write notes to the workspace instead" so an agent does not retry.

C-M5. The Bash name guard will refuse commands that only mention the folders, such as a heredoc that writes a plan or note.
- Plan lines: 24 (`guard_private_folders.py`: "names"), 8. Evidence: the plan file itself names `~/.claude/plans` in many lines; `cat > file <<EOF` writing such text is already allowed by `Bash(cat > *)` (settings.json line 11), but the hook (exit 2 comes before allow rules, RR Q65) would refuse it. B/tools/harvest_his_words.py line 38 holds the string `~/.claude/projects/*jackson-richards*`; the guard only names `projects/<any>/memory`, so transcript reads such as `grep` in ~/.claude/projects/...jsonl pass, but any command text containing `claude/plans` or `/memory` after projects does not.
- Fix: say in the plan that this is the accepted cost of "block names", list in Task 1 tests the commands that must pass (reading a transcript under ~/.claude/projects, running harvest_his_words.py) and must fail, and tell Jackson plainly.

C-M6. The guard on `Agent` also refuses launches whose agent file already sets a model.
- Plan lines: 9 ("including a launch that names no model"), 24. Evidence: RR C65: model order is the call parameter, then the agent file, then env, then the main session. A launch with only `subagent_type` and an agent file with `model: sonnet` would be refused although it runs on Sonnet. That matches his words ("names no model"), so it is a cost rather than a fault; I did not open the jx-*.md agent files to see whether they set a model (unchecked).
- Fix: put it to Jackson as one line in Task 3 ("a launch that relies on the agent file's model is refused too").

## Checked, no finding
- Existing user hooks (settings.json Stop, PermissionRequest, PreToolUse AskUserQuestion, UserPromptSubmit, SubagentStop, SessionStart): the plan adds PreToolUse matchers `Agent` and `Bash` and one SessionStart entry; matcher groups sit beside the existing ones and do not replace them (RR C40, C48; the only existing PreToolUse is matcher AskUserQuestion). No `allowManagedHooksOnly`, so none stop (RR C50 applies only under that key). Plugin hooks (Cognee, RR C53) keep running for the same reason.
- Auto mode: `disableBypassPermissionsMode` names bypass only, not auto mode (RR C71, INFERENCE); a deny rule and an exit-2 hook still apply in auto mode (RR Q39, Q65). One caution: the record does not say whether `disableBypassPermissionsMode` is honored when it sits in the user file; RR Q130 and C70 do not state the scope. Fix: Task 2 should run `claude --dangerously-skip-permissions` or check `claude doctor` under `--settings` to see it is honored, since the plan puts it in US, not managed.
- Advisor: `advisorModel: opus` (settings.json line 180) is untouched; the plan does not use `availableModels` (that is what would disable it, RR C62). No break.
- Train watcher: its own locks already refuse helper edits to US, B/tools and the train's folders (docstring lines 25-31), so the new scripts do not conflict; the watcher and the new hook can both exit 2 on the same call without a problem. The watcher reads ~/.claude only for Read, Grep, Glob (docstring line 22), which the plan does not touch.
- Reading a transcript under ~/.claude/projects is not blocked by the deny rule (`Edit` only) and not by the guard unless the command names `projects/<any>/memory`.
