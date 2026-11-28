# Review r1, parts C (pre-mortem) and E (plan shape): skill router restart plan.md, draft 1
Reviewer: fresh helper, read-only. Read in full: plan.md (71 lines), review-checklist.md, planning-and-task-breakdown/SKILL.md. Also ran: ls of F2; sed of OLD/plan.md lines 55 and 114 (saved attacks and trick list exist); grep of OLD/plan.md hook facts; ls of hooks-build/research/source (exists).

Result: FAIL
Blocking: 5

## Findings (part, severity, plan.md line, evidence, fix)

1. C, blocking, line 37-38 and 58. No task runs the saved attacks. Tasks 2-6 only read code. Fact 3 (line 26) says the attacks were "Not re-run this session"; Task 5 only asks by reading whether tests could pass while attacks succeed. "Shaky" is defined (line 15) by behaviour: a saved attack still makes it allow or refuse wrongly. A reading cannot show that. OLD/plan.md:55 and :114 name the attacks and the trick list T1-T8+. Also AGENTS.md "Plans pass review in three drafts" says round 1 attacks a working prototype. Fix: add a task right after Task 1 (high-risk, early): replay the saved attacks against a scratch copy of PROTO, save output in F2/attack-replay.txt (pass/fail per attack); Tasks 5 and 8 must cite it.

2. C, blocking, lines 15, 31, 59, 41. "Insecure" is defined as "an agent could change or get around it", but no task checks it. Task 7 only lists hooks and helper tool lines. Nothing checks who can write the router files or settings, which tools or events skip the check (helper events with no agent id, Artifact, SendUserFile, project-local settings, per OLD/plan.md:114 T7), or whether a crashed check lets the action through (OLD/plan.md:44: crash lets action through unless block setting). The guard on line 59 is "security-and-hardening is run on every allow or refuse decision", which is a stated skill, not a test of tamper-resistance. Fix: add to Task 7 acceptance a table: for each wired or would-be-wired file, who can write it and how a crash, timeout or missing agent id is handled, each row with a source line.

3. C, blocking, line 56. The "partial read" guard is not testable. Line 39 check counts only five label lines. A line like "Security: none" passes. The line range ("none found after reading lines 1 to N") is never compared with the file's real line count. Fix: make the check script compare N to `wc -l` of the reviewed file (or require a `Read: lines 1 to <wc -l>` line and test it equals the real count), and require each finding line to contain `file:line`.

4. E, blocking, lines 36-45 versus 66-68. Tasks 2-9 are fully specified (five fixed files, count of exactly 5 in Task 8 check, verdict rule) while the two decisions they depend on are unanswered: which code counts (line 66) and what makes the foundation shaky (line 67). AGENTS.md says a step that depends on an unanswered decision stays one line. Line 60 even says the set is listed "for his edit before any helper starts", which contradicts hard-coding. Fix: keep Task 1 detailed (it is read-only and in scope either way); reduce Tasks 2-9 to one line each until he answers the two questions, then expand them in draft 2. Or add a Checkpoint 0 after Task 1 that holds those answers.

5. C, blocking, line 62. "Old doc facts are stale" guard has no task. Fact 6 (line 29) says Claude Code moved 2.1.316 to 2.1.319, and the guard says "any fact the verdict relies on is rechecked in this piece". But the verdict's "insecure" call rests on hook behaviour (exit code 2, crash lets action through, helper events) from OLD/plan.md:41-44, citing D/hooks.md; no task rereads those saved pages or checks them against 2.1.319. Fix: add a small task: reread the hook pages in J/hooks-build/research/source, list each hook fact the verdict uses, mark current or unchecked for 2.1.319; Task 8 may cite only the current ones.

6. C, minor, lines 15, 43, 67. The verdict rule makes "any high-severity finding means FIX FIRST", severity is a Sonnet helper's own pick, and fact 3 (line 26) already says attacks land, so the answer is close to decided before the reviews run. There is also no rule linking the five KEEP/FIX FIRST/REPLACE lines to the single Foundation line. Fix: state the mapping (for example, Foundation is the worst of the per-file lines) and define High by a fixed test (a replayed attack that lands, per finding 1), not helper judgment.

7. C, minor, line 45. Task 9 check only tests two receipt lines, which a rubber stamp satisfies. "Compares" is not in the acceptance. A legitimate `Result: FAIL` also makes the check command fail with no stated next step. Fix: add to Task 9 acceptance a section listing each helper-found finding it did not see in assessment.md, and say what happens on FAIL (back to Task 8, counts as a draft round).

8. E, minor, lines 35 and 41. Weak check commands. Task 1: the loop prints nothing on an empty or missing inventory-paths.txt (the redirect error would print, but an empty file passes silently); add `test -s`. Task 7: `grep -c '^| '` counts header and separator rows, so 20 can pass with about 16 real rows; and "9 hooks" is not sourced anywhere in the plan (fact 2 only names kinds). Fix: `test -s` first; count only rows not matching `^\| *-` and not the header, and cite the hook count source.

9. E, minor, line 47. Checkpoints. The skill wants one every 2-3 tasks; there is only A after Task 9. Fix: add a checkpoint after Tasks 2-6 (all five reviews exist and pass the script check) before Task 8 starts. Cheap since it is read-only.

10. E, minor, line 40-41. Task 7 overlaps Task 1 (both read settings hooks and B/.claude/agents; Task 1 already records "whether it is wired"; fact 5 already has the helper-tools result). Fix: fold the wiring table into Task 1, or keep Task 7 only for the finding-2 tamper table.

## Checked and found fine (Part E)
- Every task has an owner, an output path, acceptance and a check command; sizes XS to S, none over 5 files.
- Dependencies are acyclic: 1 -> 2-7 -> 8 -> 9 -> Checkpoint A. Each task leaves things working (read-only, writes only into F2).
- "Later" section (lines 49-51) is correctly one line each.
- Task 2-6 one-file-per-review follows AGENTS.md "A review covers one file per run".

## Smallest-set judgement
- Five file reviews + verdict + independent check is not the smallest set that answers his words; it is missing items 1, 2 and 5 (replay, tamper check, current hook docs), which his words ("shaky and insecure", "an agent could ... get around it") need.
- Cuttable: Task 7 as a separate task (finding 10); Task 6 (check_named_skills.py) is a sample to copy, not built router foundation, and is already behind the scope question (line 66). Reviews of gate.py, record.py, common.py cannot be merged (one file per run).
