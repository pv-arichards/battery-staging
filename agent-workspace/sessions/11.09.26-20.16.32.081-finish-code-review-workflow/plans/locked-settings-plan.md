# Plan: piece 1, rules in user settings with a change check (draft 3, 2026-11-09; now in review-train round 1 of the train's own 3)

Reviewed by: round 1 (draft 1) FAILED, 20 blocking; round 2 (draft 2, kept as locked-settings-plan-draft-2.md) FAILED, 14 blocking (J/checks/2026-11-09-locked-settings-plan-r1-* and -r2-*). This draft edits draft 2 to fix them. Round 3 FAILED (11 blocking); Jackson was told what is open and said "utilize the steps of the code review workflow to review your work". This draft now goes through the review train (subagents/04-train-review-plan/). Checklist: plans/locked-settings-review-checklist.md (this folder). Plans only this piece; pieces 2 to 5 wait (his "Keep the order").
Short names: J = /Users/andre.richardson/Documents/jackson-richards; SF = this session folder (J/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow); B = J/pv-arichards/battery-harness; REC = SF/memory/jackson-answers-record.md; RR = B/workspace/research/2026-11-09-managed-locked-settings-file-for-claude- (research record, check PASS); US = ~/.claude/settings.json (his user settings).
Words used here (each defined once): a **hook** is a small program Claude Code runs by itself at a set moment, and it can refuse an action by ending with the number 2 (its "exit code"); **PreToolUse** is the moment just before a tool is used; **SessionStart** is when a chat starts; **Stop** is when a reply ends; a **matcher** names which tool a hook watches; **onFailure "block"** makes a hook that crashes or is missing refuse the action instead of letting it through; a **deny rule** is a settings line that refuses an action outright; a **fingerprint** is a short code computed from a file's exact bytes, so any change to the file changes it; **plan mode** is Claude Code's mode for planning before acting; **copy-back** is the review train's step that copies an approved file into its locked folders; the **review train** is Battery's chain of review steps (bat-code-review-workflow); **fail closed** means a check that cannot run refuses instead of letting the action through; **plansDirectory** is the setting that names where plan mode writes its plan files; a **heredoc** is a block of text fed into a command inside the command itself; **test-first** means the test is written and seen to fail before the code that makes it pass.

## 1. His words this piece carries out (all in REC)
- Order: "Locked settings, then small pieces (Recommended)"; then, after the company policy finding, "we are not including outside sources to remedy something thats been set company wide" and "User settings, move later (Recommended)".
- "Block names + report files (Recommended)": a hook refuses commands that name the private memory or plan folders; a check reports any new or changed file there.
- "Hook checks each launch (Recommended)": a hook refuses any helper launch whose model is not sonnet or haiku, including a launch that names no model.
- "Block writes, keep reading (Recommended)": no new notes in the private memory folder; old notes keep loading until the move into Battery.
- "Turn it off (Recommended)": bypass mode off.
- The change check reports any edit to US (his pick "User settings, move later", whose option text named the change check), run at every session start and with the full test set (what the option he picked, "Block names + report files", said it does; recorded in REC).
- Plans: "your plans from Plan mode are written in an agents folder - plans/. not in your internal files" (2026-10-08, his-words-all.md); tonight: "If the agent cannot write to the internal plan folders, then it must be set where the agent can work within its own workspace during plan mode. Only. It can read anything it needs, but as far as writes, it's only doing it within the agent workspace." So the plans-folder deny is his rule, and plan mode is pointed at the workspace.
- Later, piece 2: the size check covers typed slash commands too ("If I'm invoking a skill, it's because you didn't.").

## 2. Facts (each from RR unless named)
1. This Mac gets a company policy that ranks above any local locked file, and by default Claude Code then uses only the highest source (RR C10, C11, C12). That the local file would be ignored here is the record's inference, not tested, because installing it needs sudo (RR C13) ⁱⁿᶠ. So the rules go in US. The keys used below are listed as usable in user settings (RR sources/s12.txt lines 118 hooks, 151 disableBypassPermissionsMode, 152 plansDirectory; RR C20 for permissions.deny). An agent can edit US with its file tools like any file it can reach ⁱⁿᶠ (no source tests this; Task 4b case B5 tests that the report names such an edit).
2. The two deny rules: `Edit(~/.claude/plans/**)` and `Edit(~/.claude/projects/*/memory/**)`. `Edit(path)` covers Write, Edit and NotebookEdit (RR C20); `~/` is the home folder (RR C21). Live: Write, Edit, NotebookEdit and a shell redirect into a denied folder were refused, using the `//` form (RR C23); the `~/` form was not run live (RR C22), so Task 4a case A1 runs it.
3. A Python script run through Bash still wrote into a denied folder (RR C25).
4. Hooks: exit 2 blocks PreToolUse (RR C43); onFailure "block" makes a crashed, missing or timed-out hook block, and a hook pointing at a missing script with it blocked every Bash call (RR C44); timeout is in seconds (RR C45). A helper launch (Agent) carries a `model` field (RR C42; hooks page lines 1923-1932 in B/workspace/research/2026-11-09-how-can-agents-be-made-to-split-work-int/sources/s1.txt).
5. SessionStart hooks cannot block; their plain output goes to Claude as context, not to Jackson (RR sources/s3.txt lines 825, 1189). A hook's `systemMessage` field is a "Warning message shown to the user" (RR sources/s3.txt line 1079). Some events discard `systemMessage` and the SessionStart and Stop sections do not say whether they do (RR sources/s3.txt line 1070) ⁱⁿᶠ (not stated in the docs); so reports to Jackson use `systemMessage`, and Task 4b case B4 tests that he sees it.
6. `permissions.disableBypassPermissionsMode: "disable"` blocks bypass mode (RR C70); whether it is honored from the user file is not in the record; Task 4a case A3 tests it under `--settings`, and only the Task 6 probe on the real US can show it from the user file.
7. A `--settings` file can test deny rules and hooks, above US (RR C80); `--setting-sources` can leave out his user file during tests (RR C82).
8. `plansDirectory` sends plan files to a folder; it is read relative to the project a session opens in, and falls back to ~/.claude/plans when the path is outside that project (RR C101). US is one file for every project, so one plansDirectory value applies everywhere: from a session opened in J, agent-workspace is inside the project; from one opened in B or in a work repository, it is outside ⁱⁿᶠ (path layout, read from the folder names; Task 0 tests all three).
9. Unknown: whether `Edit(~/.claude/plans/**)` breaks plan mode (RR C115); whether a PreToolUse hook on Agent sees helpers that the review train's workflow script starts (RR C112; the script is B/.claude/skills/jx-audit-tree-shake/workflow.js). Task 0 tests both first.
10. The skills jx-query and jx-prompt-refining pointed at the old record in ~/.claude/plans; fixed tonight to point at REC (backups J/backups/jx-*-SKILL.md.before-2026-11-09-recordmove).
11. The memory-folder deny is refused with Claude Code's own message, which does not say where to write instead; only the Bash guard's message can name agent-workspace ⁱⁿᶠ (the refusal text is not in the record; Task 4a case A2 records it). Moving memory with `autoMemoryDirectory` (RR C101) would also stop the 40 old notes from loading, which his pick "Block writes, keep reading" rules out, so it is not used.

## 3. Tasks (each one small piece with a check that fails first; functions at most 40 lines; helpers on Sonnet or Haiku, model and effort set at launch; all work in SF/subagents/03-build-settings-guards/, called W; each test's first failing run is saved as W/<test>-red.txt)

**Gate 0 (with Jackson, one line).** Before any live run he answers question 6 (number of live `claude -p` calls and the cap per call for Tasks 0 and 4).

**Task 0. Plan-mode probe (riskiest first).**
- Does: with a throwaway settings file (deny on a test copy of the plans folder, `plansDirectory` set to an agent-workspace folder) and `claude -p --setting-sources project --settings <file>` on Haiku, asks plan mode to write a plan from three places: a session opened in J, one opened in B, one in an unrelated test repository.
- Accept: for each place, where the plan file landed, or that plan mode failed, is recorded.
- Check: W/probe-check.py exits 0 only when all three results are recorded. Needs: Gate 0. Files: 3. Size: S.
- If any place falls back to the private plans folder or fails: stop and bring Jackson the result before Task 4.

**Task 0b. Workflow-helper probe.**
- Does: a PreToolUse hook on Agent and Workflow that only logs what it receives; a tiny workflow script makes one Haiku helper call.
- Accept: the log shows whether the hook fired for the workflow's helper and what fields it held (fact 9).
- Check: W/probe-check.py also checks this log. Needs: Gate 0. Files: 2. Size: S.

**Task 1. Model guard, test-first.**
- Does: `guard_helper_model.py` reads the hook's input and ends with code 2 and the reason "helpers run on Sonnet or Haiku; set model" unless the launch's model is sonnet or haiku.
- Accept: test failed first, passes now; a launch with no model is refused; unreadable input is refused with its reason. (The case where the helper's agent file names a model waits on question 4; both answers get a test.)
- Check: `python3 -I W/test_guard_helper_model.py`. Needs: Task 0b. Files: 2. Size: S.

**Task 2. Private-folder write guard, test-first.**
- Does: `guard_private_folders.py` ends with code 2 when a Bash command writes into ~/.claude/plans or ~/.claude/projects/<any>/memory (a redirect `>`/`>>`, tee, cp/mv/rm/touch/mkdir/ln into it, sed -i, or a heredoc into it; ~, $HOME or absolute form), with the reason "write to agent-workspace instead". Commands that only read those folders pass (his "It can read anything it needs").
- Accept: test failed first, passes now; must-pass: cat, ls, grep, cp out of those folders, reading transcripts under ~/.claude/projects, running harvest_his_words.py; must-fail: each write form above.
- Check: `python3 -I W/test_guard_private_folders.py`. Needs: nothing. Files: 2. Size: S.

**Task 3. Change report, test-first.**
- Does: `report_private_changes.py` compares a saved baseline (fingerprints of the files in the two private folders and of the guarded lines of US: deny rules, hooks, bypass switch, plansDirectory) with now, and prints a `systemMessage` naming each new or changed item; any failure of the script itself also prints a `systemMessage` saying the report could not run, so it never fails silently. The baseline is written only by a separate `--record` run after Jackson's yes.
- Accept: test failed first, passes now; no change prints nothing; a change prints the message; a crash prints the cannot-run message.
- Check: `python3 -I W/test_report_private_changes.py`. Needs: nothing. Files: 2. Size: S.

**Task 4a. Live test of the settings lines.** Run as in Task 0 with W/fragment-settings.json. Cases (W/cases.md): A1 a Write into a test folder under `~/` deny is refused (fact 2; pick "Block writes, keep reading"); A2 Claude Code's refusal text for the memory deny is recorded (fact 11); A3 bypass mode cannot be entered (fact 6; pick "Turn it off"). Accept: each case's output saved and matching. Check: W/case-check.py. Needs: Tasks 0, 0b. Files: 3. Size: S.

**Task 4b. Live test of the hooks.** Cases: B1 a helper launch with no model refused, with haiku allowed (pick "Hook checks each launch"); B2 a Bash write into the memory test folder refused, a read allowed (pick "Block names + report files"); B3 the report on SessionStart and on Stop, each alone, still reports. Accept: each case's output saved and matching. Check: W/case-check.py. Needs: Tasks 1 to 4a. Files: 2. Size: S.

**Task 4c. Live test of what Jackson sees and the way back.** Cases: B4 Jackson sees the `systemMessage` (he looks once in the desktop app; recorded); B5 an edit to the guarded lines of a scratch copy of US is reported; B6 a guard script deleted, run once with each onFailure choice (question 1), and the steps in W/undo.md (restore US from its backup by hand, outside Claude) carried out on a scratch copy bring Bash back. Accept: each case's output saved and matching. Check: W/case-check.py. Needs: Task 4b. Files: 3. Size: S.

**Task 5. Fresh reviewers.** One fresh Sonnet reviewer per script and its test (three review runs, one file each), then one on the live outputs. Accept: four receipts in J/checks, none blocking. Check: each receipt's verdict line. Needs: Task 4c. Size: S.

**Checkpoint with Jackson.** He sees each line exactly as it would go into US, the cost spent, the live results, and the way back, and answers questions 1 to 5 and yes or no to each line. Nothing is written to US before this.

**Task 6 (one line; waits on his answers).** The main agent (helpers are blocked from US by the review train's watcher) backs US up to J/backups/settings.json.before-<date-time>, writes only the approved lines, shows him the before-and-after difference, records the baseline after his yes, writes undo steps beside the backup, and reruns the Task 4 cases against the real US.

## 4. Later, one line each
- Size checks (piece 2) add to the same hooks once planned, typed slash commands included.
- The report also runs with the full test set; that test set is a locked train file, so it is added through a reviewed copy as its own step. Until then, removing both report hooks is not caught (see section 5).
- Rules move into Battery when its layout is reorganized (task move-rules-into-battery).

## 5. How this fails, and the guard
| Fails if | Guard |
|---|---|
| An agent edits US to remove a rule and one report hook | the report runs on both SessionStart and Stop (case B3); removing both is not caught in this piece; the full-test-set check (section 4) closes it later |
| An agent removes a guard, writes into a private folder, then restores US | the US fingerprint cannot show an undone change, but the written file stays and the folder report names it; a write that is also deleted afterwards is not caught ⁱⁿᶠ (no source or test covers it) |
| The report reaches only Claude | it uses `systemMessage`; Jackson confirms he sees it (case B4) |
| The report script itself crashes | it prints a cannot-run `systemMessage` (Task 3) |
| A guard script crashes or moves and commands are refused | tested on purpose with both onFailure choices (case B6); the way back is in W/undo.md and is carried out on a scratch copy before install |
| A Bash write builds the folder path inside a script | the guard sees only command text; the folder report catches the file afterwards (fact 3) |
| Plan mode breaks or falls back to the private folder in some project | Task 0 tests three places and stops for Jackson if any fails |
| The model guard refuses the review train's own helpers or built-in helper types | Task 0b shows what the hook receives; question 4 settles helpers whose agent file names a model |
| A refused memory write gets retried until the watcher's loop rule (three identical calls) blocks it | the Bash guard's refusal names agent-workspace; Claude Code's own deny message does not (fact 11) |

## 6. Questions for you (each goes to the question box with options; question 6 at Gate 0, the rest at the checkpoint)
1. Should the command and helper guards block when their own script fails (safer, but a broken script refuses every command until US is fixed by hand), or let the action through?
2. Should the guards apply in every project, or only in Battery and jackson-richards? (The second needs the hooks to check which folder the session is in, because US covers every project.)
3. Where should the guard scripts live: B/tools/ through the review train's copy-back (helpers cannot edit them there; an agent could still edit a script kept anywhere else), or another folder you name?
4. A helper launch that names no model is refused even when its agent file sets Sonnet or Haiku; keep that, or allow those?
5. Should the approved baseline be saved in git in B (each git command needs your yes), or kept only in this session folder?
6. Cost of the live tests: the number of `claude -p` calls and the cap per call.
Picks of mine, each a line at the checkpoint: timeout 10 seconds per hook; Haiku for the live tests; the folder W; reporting on Stop as a second place; which lines of US count as guarded; the refusal wording; the list of write forms in Task 2; the three places in Task 0.
