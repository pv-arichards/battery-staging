# Part E (plan shape), round 1, locked-settings-plan.md (46 lines)
Reviewer: fresh Sonnet, medium. Read: the plan (cat -n), the checklist, planning-and-task-breakdown SKILL.md (Step 4 task structure; Task Sizing Guidelines; "Verification" list).

Verdict: FAIL. Blocking: 6. Minor: 4.

Done-point count (the plan's "Accept:" items): Task 1 = 3 (but see E1), Task 2 = 2, Task 3 = 2, Task 4 = 2. All within 3. No plan section is over 100 lines (whole plan is 46).
What passes: checkpoint with Jackson before install exists (Task 3, line 26, before Task 4); only piece 1 planned (section 4 is one line each); tasks 1, 2 name a failing-capable check; failure table has guards.

## Blocking

E1. Task 1 is too big (plan line 24). Evidence: it names 3 scripts plus 3 test files = 6 files; SKILL.md "No task touches more than ~5 files" and sizing table (M = 3-5, L = 5-8); it is labelled "Size: S". Also AGENTS rule "one piece is one problem or one small change in one file", and "a review covers one file per run". The 3-point Accept hides this by saying "each script". Fix: split into Tasks 1a/1b/1c (one script + its test each, 2 files, S), each with its own 3 or fewer done-points.

E2. No "Dependencies" on any task (lines 24-27). Evidence: SKILL.md Step 4 template has Dependencies; Verification list "Task dependencies are identified". Order is only implied. Fix: add a Dependencies line to each task (for example Task 2: Task 1a-1c; Task 4: Task 3 and Jackson's yes).

E3. Riskiest first is not followed (lines 21, 24-25). Evidence: fact 7 lists the two real unknowns (does the deny rule break plan mode; does an Agent hook see helpers started inside a workflow run). Both come after Task 1 builds three scripts. SKILL.md Step 5: "High-risk tasks are early (fail fast)". The workflow-run unknown is not tested by any task at all; the failure table (line 40) covers it only with an uncited claim about workflow.js. Fix: add a first task: a tiny live probe (a one-line hook on Agent, one deny rule, plan mode run) before any script is written; add a case for a helper started inside a workflow run, or state it stays unknown with its reason (mark ⁱⁿᶠ).

E4. Task 2 and Task 4 are too large and the sizes are wrong (lines 25, 27). Evidence: Task 2 files = fragment + 5 saved case outputs + a checking script (the script is required by "Check" but named in no Accept or file list) and it does two things (draft AND test live, "and" in the title; SKILL.md "writing 'and' in the task title is a sign it is two tasks"); labelled S (1-2 files). Task 4 touches US, a backup, 3 scripts, the fingerprint list, plus the probe = 6+ files; labelled S. Task 4's Check says "the probe script from Task 2" but Task 2 never lists that script as a deliverable. Fix: split Task 2 into (2a) write the fragment file and (2b) run the live cases plus write the checking script; split Task 4 (install rules; install scripts and record the clean-start state); size honestly (M); add the checking script to the files and to Task 2's Accept.

E5. Task 4 is planned in detail while a decision it depends on is unanswered (lines 27, 44). Evidence: AGENTS rule "a step that depends on an unanswered decision stays one line until he answers"; Q1 (where the scripts live) is open and Task 4 already carries "(mine: B/tools/ as the default)" and the copy-back path. Fix: cut Task 4's script-placement detail to one line ("scripts go where Jackson says, Question 1") until he answers.

E6. Plain words broken throughout (whole plan). Evidence: AGENTS rule "Plain words only": these appear with no same-sentence meaning: hook, deny rule, PreToolUse, matcher, onFailure, exit 2, standard input, fingerprints (line 24), fragment, SessionStart, scratch session, plan mode, copy-back step, timeout. Section 3 tasks are also single very long lines. Fix: add a one-sentence meaning at first use of each (for example "hook = a small program Claude Code runs before an action and can refuse it"), and break each task into the SKILL.md layout (Accept / Check / Depends / Files / Size on separate lines).

## Minor

E7. Task 3 has no "Check" that can fail (line 26). Evidence: it lists Accept and Size only; the others each have a Check. Fix: add "Check: reviewer receipt exists in checks/ and says no blocking items; his yes or no for each rule is in REC."

E8. Undefined short name "J" (lines 26, 27 "J/checks", "J/backups"). Evidence: the short-names line (4) defines SF, B, REC, RR, US but not J. Fix: add J = /Users/andre.richardson/Documents/jackson-richards to line 4.

E9. Section 5 last row (line 41) relies on "saved in git with his yes" but no task includes that git step. Evidence: Task 4 (line 27) says "record the approved fingerprint state" only; AGENTS rule "Git writes wait for Jackson's yes". Fix: add the git step to Task 4 as "ask Jackson for his yes to the git save", or change the guard.

E10. Task 3 mixes two jobs (review and Jackson checkpoint, line 26) and the skill's checkpoint is better as its own line. Fix: keep Task 3 as the review, add "Checkpoint: Jackson reviews each exact rule; no install before his yes" as a separate line.
