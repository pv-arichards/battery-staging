# Plan: piece 1, rules in user settings with a change check (draft 2, 2026-11-09)

Reviewed by: round 1 (draft 1) FAILED, 20 blocking (J/checks/2026-11-09-locked-settings-plan-r1-A to -E.md); this draft edits draft 1 to fix them. Checklist: plans/locked-settings-review-checklist.md (this folder). Plans only this piece; pieces 2 to 5 wait (his "Keep the order").
Short names: J = /Users/andre.richardson/Documents/jackson-richards; SF = this session folder (J/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow); B = J/pv-arichards/battery-harness; REC = SF/memory/jackson-answers-record.md; RR = B/workspace/research/2026-11-09-managed-locked-settings-file-for-claude- (research record, check PASS); US = ~/.claude/settings.json (his user settings).
Words used here (each defined once): a **hook** is a small program Claude Code runs by itself at a set moment, and it can refuse an action by ending with the number 2 (its "exit code"); **PreToolUse** is the moment just before a tool is used; **SessionStart** is when a chat starts; **Stop** is when a reply ends; a **matcher** names which tool a hook watches; **onFailure "block"** makes a hook that crashes or is missing refuse the action instead of letting it through; a **deny rule** is a settings line that refuses an action outright; a **fingerprint** is a short code computed from a file's exact bytes, so any change to the file changes it; **plan mode** is Claude Code's mode for planning before acting; **copy-back** is the review train's step that copies an approved file into its locked folders.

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
1. This Mac gets a company policy that ranks above any local locked file, and by default Claude Code then uses only the highest source (RR C10, C11, C12). That the local file would be ignored here is the record's inference, not tested, because installing it needs sudo (RR C13) ⁱⁿᶠ. So the rules go in US. The keys used below work from the user file (RR sources/s12.txt line 151). An agent can edit US with its file tools like any file it can reach ⁱⁿᶠ (no source tests this; Task 2 tests that the guards report such an edit).
2. The two deny rules: `Edit(~/.claude/plans/**)` and `Edit(~/.claude/projects/*/memory/**)`. `Edit(path)` covers Write, Edit and NotebookEdit (RR C20); `~/` is the home folder (RR C21). Live: Write, Edit, NotebookEdit and a shell redirect into a denied folder were refused, using the `//` form (RR C23); the `~/` form was not run live (RR C22), so Task 2 runs it.
3. A Python script run through Bash still wrote into a denied folder (RR C25).
4. Hooks: exit 2 blocks PreToolUse (RR C43); onFailure "block" makes a crashed, missing or timed-out hook block, and a hook pointing at a missing script with it blocked every Bash call (RR C44); timeout is in seconds (RR C45). A helper launch (Agent) carries a `model` field (RR C42; hooks page lines 1923-1932 in B/workspace/research/2026-11-09-how-can-agents-be-made-to-split-work-int/sources/s1.txt).
5. SessionStart hooks cannot block; their plain output goes to Claude as context, not to Jackson (RR sources/s3.txt lines 825, 1189). A hook's `systemMessage` field is a "Warning message shown to the user" (RR sources/s3.txt line 1079). So reports to Jackson use `systemMessage`, tested live in Task 2.
6. `permissions.disableBypassPermissionsMode: "disable"` blocks bypass mode (RR C70); whether it is honored from the user file is not in the record, so Task 2 tests it.
7. A `--settings` file can test deny rules and hooks, above US (RR C80); `--setting-sources` can leave out his user file during tests (RR C82).
8. `plansDirectory` sends plan files to a folder; it is read relative to the project a session opens in, and falls back to ~/.claude/plans when the path is outside that project (RR C101). From a session opened in J, agent-workspace is inside the project; from one opened in B, it is outside ⁱⁿᶠ (path layout, read from the folder names; Task 0 tests it).
9. Unknown: whether `Edit(~/.claude/plans/**)` breaks plan mode (RR C115); whether a PreToolUse hook on Agent sees helpers that the review train's workflow script starts (RR C112; the script is B/.claude/skills/jx-audit-tree-shake/workflow.js). Task 0 tests both first.
10. The skills jx-query and jx-prompt-refining pointed at the old record in ~/.claude/plans; fixed tonight to point at REC (backups J/backups/jx-*-SKILL.md.before-2026-11-09-recordmove).

## 3. Tasks (each one small piece with a check that fails first; functions at most 40 lines; helpers on Sonnet or Haiku, model and effort set at launch; all work in SF/subagents/03-build-settings-guards/, called W)

**Task 0. Probe the two unknowns first (riskiest first).**
- Does: one live run in a throwaway folder with `claude -p --setting-sources project --settings <probe file>` on Haiku (so his own hooks do not run, fact 7): (a) the deny rule on a test copy of the plans folder, with `plansDirectory` set to a workspace folder, then plan mode is asked to write a plan; (b) a PreToolUse hook on Agent and Workflow that only logs, then a tiny workflow script makes one Haiku helper call.
- Accept: (a) records where the plan file landed, or that plan mode failed; (b) records whether the hook fired for the workflow's helper and what it received.
- Check: W/probe-check.py reads the saved outputs and exits 0 only when both results are written down. Needs: nothing. Files: W/probe-settings.json, W/probe-check.py, W/probe-out/. Size: S. Cost: number of calls and the cap per call go to Jackson before running.

**Task 1. Model guard, test-first.**
- Does: `guard_helper_model.py` reads the hook's input and ends with code 2 and a plain reason ("helpers run on Sonnet or Haiku; set model") unless the launch's model is sonnet or haiku.
- Accept: its test failed before the script existed and passes now; a launch with no model is refused; unreadable input is refused with the reason (fail closed).
- Check: `python3 -I W/test_guard_helper_model.py`. Needs: Task 0 (b) result. Files: 2. Size: XS.

**Task 2. Private-folder guard, test-first.**
- Does: `guard_private_folders.py` ends with code 2 when a Bash command's text names ~/.claude/plans or ~/.claude/projects/<any>/memory (~, $HOME or absolute form), with the reason "write to agent-workspace instead".
- Accept: its test failed first and passes now; must-pass cases (reading transcripts under ~/.claude/projects, running harvest_his_words.py) pass; must-fail cases (a heredoc into the memory folder) are refused.
- Check: `python3 -I W/test_guard_private_folders.py`. Needs: nothing. Files: 2. Size: XS.

**Task 3. Change report, test-first.**
- Does: `report_private_changes.py` compares saved fingerprints of the files in the two private folders and of the guarded lines of US (the deny rules, the hooks, the bypass switch; not his allow list) with the current state, and prints a `systemMessage` naming every new or changed file or rule.
- Accept: its test failed first and passes now; no change prints nothing; a change prints the message; an unreadable file is reported, never skipped.
- Check: `python3 -I W/test_report_private_changes.py`. Needs: nothing. Files: 2. Size: XS.

**Task 4. Live test of the whole set, before anything is installed.**
- Does: W/settings-fragment.json holds the two deny rules, `plansDirectory` (from Task 0), the bypass switch, the two PreToolUse hooks, and the report on both SessionStart and Stop (so removing one still leaves the other); run as in Task 0.
- Accept: every case in W/cases.md behaves as written (refused, allowed, report shown to the person); a deliberately broken guard script is tested and the way back (Jackson edits US by hand from the backup, outside Claude) is written in W/undo.md.
- Check: W/case-check.py exits 0 only when every case matched. Needs: Tasks 0 to 3. Files: 4. Size: S.

**Task 5. Fresh reviewer.** A fresh Sonnet reviewer reads each script, its test and the live outputs, one file per review run. Accept: a receipt in J/checks with no blocking item. Check: the receipt's verdict line. Needs: Task 4. Size: XS.

**Checkpoint with Jackson.** He sees each line exactly as it would go into US, the cost spent, and the way back, and answers yes or no to each line. Nothing is written to US before this.

**Task 6 (one line; waits on his answers to section 6).** Install the approved lines into US with a backup and an undo file beside it, the scripts placed where he says, and the probe from Task 4 run against the real US.

## 4. Later, one line each
- Size checks (piece 2) add to the same hooks once planned, typed slash commands included.
- The report also runs with the full test set; that test set is a locked train file, so it is added through a reviewed copy as its own step.
- Rules move into Battery when its layout is reorganized (task move-rules-into-battery).

## 5. How this fails, and the guard
| Fails if | Guard |
|---|---|
| An agent edits US to remove a rule and one report hook | the report runs on both SessionStart and Stop; removing both is still reported by the full test set (section 4) |
| The report reaches only Claude, not Jackson | it uses `systemMessage`, shown to the user (fact 5); Task 4 checks it shows |
| A guard script crashes or goes missing and every command is refused | tested on purpose in Task 4; the way back (hand edit of US from the backup) is in W/undo.md; whether the hooks block on their own failure is his choice (section 6) |
| An agent edits US to remove a guard, does a forbidden write, then puts US back | the fingerprint of US cannot show a change that was undone, but the file written into a private folder stays and the folder report names it; a write that is also deleted afterwards is not caught ⁱⁿᶠ (no source or test covers it; listed for Jackson) |
| A Bash `cp` or `mv` into a private folder | the Bash guard refuses any command that names the folder; a command that builds the path inside a script is caught only by the folder report afterwards |
| A script writes into the memory folder through Bash | the Bash guard blocks plain cases; the report catches the rest after the fact (fact 3) |
| Plan mode breaks, or falls back to the private folder in sessions opened in Battery | Task 0 tests it before anything is built |
| The model guard refuses the review train's own helpers | Task 0 (b) shows what the hook receives from a workflow helper before the guard is written |
| A refused memory write is retried until the watcher's loop rule blocks it | the refusal says where to write instead ("agent-workspace") |

## 6. Questions for you (each goes to the question box with options at the checkpoint)
1. Should the two command and helper guards block when their own script fails (safer, but a broken script refuses every command until US is fixed by hand) or let the action through?
2. Should the guards apply in every project on this Mac, or only in Battery and jackson-richards?
3. Where should the guard scripts live: B/tools/ through the review train's copy-back (helpers cannot edit them there), or another folder you name?
4. A helper launch that names no model is refused even when its agent file sets one; keep that, or allow launches whose agent file names Sonnet or Haiku?
5. Should the approved fingerprints be saved in git in B (each git command needs your yes), or kept only in this session folder?
6. The live test cost in Tasks 0 and 4: the number of calls and the cap per call, shown before running.
Picks of mine, listed so a veto is one line: timeout 10 seconds per hook; Haiku for the live tests; the folder W; reporting on Stop as a second place; which lines of US count as guarded (deny rules, hooks, bypass switch).
