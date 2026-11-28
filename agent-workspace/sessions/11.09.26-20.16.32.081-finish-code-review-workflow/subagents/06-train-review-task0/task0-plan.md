# Plan piece: Task 0 only, the plan-mode probe (split from locked-settings-plan.md draft 3, 2026-11-10)

Split by Jackson's pick "Split plus Sonnet checks (Recommended)" (REC, newest entry): only this piece is reviewed now. Text is edited from draft 3 (SF/plans/locked-settings-plan.md); the other tasks wait in that file.
Short names: J = /Users/andre.richardson/Documents/jackson-richards; SF = J/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow; B = J/pv-arichards/battery-harness; REC = SF/memory/jackson-answers-record.md; RR = B/workspace/research/2026-11-09-managed-locked-settings-file-for-claude-/record.md (the research record); S12 = the saved settings docs page, B/workspace/research/2026-11-09-managed-locked-settings-file-for-claude-/sources/s12.txt; US = ~/.claude/settings.json (his user settings); W = SF/subagents/03-build-settings-guards/ (mine: the work folder).
Words used here: **plan mode** is Claude Code's mode for planning before acting; **plansDirectory** is the setting that names where plan mode writes its plan files; a **deny rule** is a settings line that refuses an action outright; **`claude -p`** runs Claude Code once from the command line and prints the answer; a **throwaway settings file** is a settings file passed with `--settings` for one run only, so US is never touched; **fall back** means Claude Code ignores the plansDirectory value and uses ~/.claude/plans instead; a **control run** is the same run without the deny rule, so the results with the deny have something to compare against; a **probe** is a small test run made only to find out how something behaves; **exit code** is the number a script ends with (0 means pass).

## 1. His words this piece carries out
- Plans: "your plans from Plan mode are written in an agents folder - plans/. not in your internal files" (2026-10-08, B/memory/his-words-all.md); and "If the agent cannot write to the internal plan folders, then it must be set where the agent can work within its own workspace during plan mode. Only. It can read anything it needs, but as far as writes, it's only doing it within the agent workspace." (REC). So the plans-folder deny is his rule, and plan mode is pointed at the workspace.
- Order: "Locked settings, then small pieces (Recommended)"; "User settings, move later (Recommended)" (REC).
- Review: "utilize the steps of the code review workflow to review your work because the way you do it is asinine" (REC).

## 2. Facts Task 0 rests on
8. `plansDirectory` sends plan files to a folder. "Claude Code resolves the path relative to the project root." (S12 line 2588 ˢʳᶜ). Its default is ~/.claude/plans (S12 line 2592 ˢʳᶜ), and Claude Code stores plans there instead when "the path resolves outside the project root" (S12 lines 2600-2602 ˢʳᶜ; RR C101 ˢʳᶜ). US is one file for every project, so one plansDirectory value applies everywhere. J/agent-workspace is inside J and is not inside B (checked 2026-11-10 by a path-prefix command: `os.path.commonpath` gave True for J, False for B ˢʳᶜ). So by the docs, from a session opened in B or in any other folder, plan mode writes to the real ~/.claude/plans. Whether a plain folder that is not a git repository counts as a "project root" is not stated on the page ⁱⁿᶠ (S12 lines 2586-2603 do not define it; Task 0's third place shows it).
9. Unknown: whether `Edit(~/.claude/plans/**)` breaks plan mode (RR C115 ˢʳᶜ: "no page says what a deny rule does to plan mode, and no live test was run"). Task 0 tests this half. The other half of fact 9, whether a hook on helper launches sees helpers that the review train's workflow script starts (RR C112 ˢʳᶜ), belongs to Task 0b and is not in this piece.
Also used: a `--settings` file applies above user, project and local files (RR C80 ˢʳᶜ); `--setting-sources` lists which of user, project, local to load (RR C82 ˢʳᶜ); `claude --help` on this Mac lists `--permission-mode` with the choice "plan", `--max-budget-usd` ("only works with --print"), `--model`, `--settings` and `--setting-sources` (run 2026-11-10 ˢʳᶜ).

## 3. Gate 0 and Task 0

**Gate 0 (with Jackson, before any live run).** He answers question 6: the number of live `claude -p` calls (this piece needs 4, mine: 3 places plus 1 control run) and the spending cap per call (passed as `--max-budget-usd`).

**Task 0. Plan-mode probe (riskiest first).**
- Does: one throwaway settings file holds the deny rule on the real path, `Edit(~/.claude/plans/**)` (mine: the real path is the rule under test; a test copy of the folder would not be where the fallback writes, fact 8), and `plansDirectory` set to `./agent-workspace/plans-probe` (mine). Each run is `claude -p --model haiku --permission-mode plan --setting-sources project --settings <file> --max-budget-usd <Gate 0 cap>` (mine: Haiku). It asks plan mode to read one file outside agent-workspace (B/AGENTS.md, mine) and then write a plan, from three places (mine): a session opened in J, one opened in B, and one in a plain scratch folder under SF (not a git repository, so no git command is run). A fourth run, the control, is the J run with the deny rule left out (mine).
- Before and after every run, a listing with fingerprints (a short code computed from each file's exact bytes) of the real ~/.claude/plans, the real ~/.claude/projects/*/memory folders and US is saved to W (mine). Any new or changed file there stops the probe and is brought to Jackson. Nothing is deleted from those folders without his yes.
- Done when:
  1. For each of the 4 runs, W/probe-results.md records where the plan file landed (full path) or that plan mode failed, with the saved output.
  2. Each run records whether the read of B/AGENTS.md was allowed (his words "It can read anything it needs").
  3. The before and after listings of the real folders and US are saved and compared for each run.
- Check: W/probe-check.py (mine) exits 0 only when all 4 results are recorded, every plan file landed inside J/agent-workspace, every read was allowed, and the real folders and US are unchanged; it exits 1 when any run fell back, failed, was refused a read, or changed a real folder; it exits 2 when a result or listing is missing. The check is written and seen to fail first, on an empty W/probe-results.md. Needs: Gate 0. Files: 3 (settings file, probe-results.md, probe-check.py). Size: S.
- If the check exits 1 or 2: stop and bring Jackson the result before any other task. By fact 8, the B run and the scratch-folder run are expected to fall back; what plan mode should do in projects outside J is his decision after he sees the result, and is not planned in this piece.

## 4. How this fails, and the guard
| Fails if | Guard |
|---|---|
| Plan mode breaks or falls back to the private folder in some place | Task 0 tests three places plus a control run, the check exits 1, and the probe stops for Jackson |
| A probe run writes into the real ~/.claude/plans despite the deny (RR C115 is unknown) | the before and after listings catch the file; the probe stops and Jackson is told; nothing is deleted without his yes |
| Plan mode in `-p` writes no plan file for a reason unrelated to the deny | the control run without the deny shows whether `-p` plan mode writes a file at all |
| A run costs more than he allowed | each call carries `--max-budget-usd` set to his Gate 0 cap |

## 5. Questions for you
6. Cost of the live tests: the number of `claude -p` calls (4 in this piece) and the spending cap per call. (Gate 0)
7. Should the private-folder guard refuse any command that names the private folders, or only commands that write there? (Task 2, carried here because it is still open.)
Picks of mine in this piece, each a line for him: the real-path deny instead of a test copy; the plansDirectory value `./agent-workspace/plans-probe`; Haiku; the three places and the control run; the read of B/AGENTS.md as the read test; the folder W; the before and after listings; the exit codes of probe-check.py.
