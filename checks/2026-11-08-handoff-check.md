# Handoff check: HANDOVER-2026-11-08-1318 and COMPACT-PROMPTS (2026-11-08 section) — 2026-11-08

B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness, J = /Users/andre.richardson/Documents/jackson-richards, R = B/docs/specs/2026-11-05-bat-code-review-workflow/research_notes/sandbox.
Read in full: the handoff (81 lines), COMPACT-PROMPTS.md (17 lines), AGENTS.md rule "Ready to hand off or compact". Checked by a fresh reader with no other context.

## 1. Paths (ls)

| Path | Result |
|---|---|
| B/memory/HANDOVER-2026-11-08-1318.md, B/memory/COMPACT-PROMPTS.md | FOUND |
| B/docs/specs/2026-11-05-bat-code-review-workflow/task_plan.md, trial-plan.md, open-choices.md | FOUND |
| R/README.md, fit-analysis.md, live-probe-plan.md, notes-A, notes-B, notes-C | FOUND |
| R/source-sandboxing.md, source-hooks.md, source-workflows.md, source-sub-agents.md, source-permissions.md, source-settings-reference.md | FOUND |
| J/checks/2026-11-07-train-independent-check.md, -train-holes-recheck.md, -train-recheck-2.md | FOUND |
| J/checks/2026-11-08-sandbox-fit-check.md, -sandbox-fit-check-2.md | FOUND |
| B/tools/run_train_tests.py, train_waits.json, train_watcher.py, copilot_check.py, train_ledger.py, bat_train.py, check_named_skills.py, harvest_his_words.py | FOUND |
| B/.claude/skills/bat-code-review-workflow/SKILL.md, B/.claude/skills/jx-handoff | FOUND |
| B/memory/his-words-all.md | FOUND |
| ~/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory/inf-to-src-rule-pending.md | FOUND |
| /Users/andre.richardson/Documents/sandbox-probe-2026-11-08 (the proposed probe folder) | MISSING, by design (handoff says do not create before Jackson's yes) |
| `deep-learn` (named as a skill, not a path) | not under B/.claude/skills; FOUND at J/.claude/skills/deep-learn |
| Temp copy of the handoff | FOUND at /var/folders/5n/ljx_sq2j0rz6pk1kjk_5rnnw0000gn/T/HANDOVER-2026-11-08-1318.md, identical to the B copy (diff). Path is NOT written in the handoff or prompts (see section 5). |

## 2. Jackson's quotes (grep -F in B/memory/his-words-all.md, rebuilt this run)

All FOUND: "Yes, fix all 4"; "Both guards"; "Side by side, Copilot waits"; "Stage, then move in"; "Yes, use it"; "Write from memory"; "Set it from data"; "RFC 6298, real data"; "Yes, test it live"; "not the bare minimum"; "Make it work"; "status?"; the full "Build an expertise in sandboxes ... junior minus way." quote; the full "do you stil have the proper skills ... move in ambiguity?" quote; the jx-handoff quote in AGENTS.md. NOT FOUND: none.

## 3. Commands

| Command | Result |
|---|---|
| git status --short | 39 entries: 3 M, 36 ??. Matches "39 (3 modified, rest untracked)". |
| git branch --show-current / git log -1 | chore/setup-supermatt-10x, 199f636. Matches. |
| pgrep -fl server.py | exit 0; only claude-observer.py on 8017. Matches "Running: claude-observer.py port 8017". |
| harvest_his_words.py (as written) | exit 0: "2050 messages; read 2 of 2083 logs". Handoff says "2082 of 2082 logs": the count has moved by one (this session). Not an error; stale number. |
| python3 -I tools/run_train_tests.py | 10 PASS lines, final line "ok", exit 0 (224 s). It takes about 3.7 minutes and the prompt does not say so. |
| claude --version | 2.1.319 (Claude Code). Matches. |

## 4. Facts with pointers (sampled 30)

| Claim | Pointer | Result |
|---|---|---|
| SB:552 covers only working folder and above | source-sandboxing.md:552 | HOLDS |
| SA:594 helper's permissionMode ignored under auto | source-sub-agents.md:594 | HOLDS |
| SH:3083 hook commands run unsandboxed | source-hooks.md:3083 | HOLDS |
| SB:1118 subagents same sandbox config | source-sandboxing.md:1118 | HOLDS |
| SW:121 agents get same permission checks and sandboxing | source-workflows.md:121 | HOLDS |
| permissions.md:229-233 wrapper stripping (timeout, time, nice, nohup, stdbuf, command, builtin, noglob; env assignments; xargs) | R/source-permissions.md:229-233 | HOLDS. Note: SB:331 says exclusion entries "use the same syntax as a Bash(...) permission rule", which bears on the "no source says so for exclusions" wording. The receipt (fit-check-2 N4) already notes this. |
| SB:1092 auto-allow turned on | source-sandboxing.md:1092 | HOLDS |
| SB:241 allowUnsandboxedCommands false ignores dangerouslyDisableSandbox | :241 | HOLDS |
| SB:277, :331, :333, :337-341, :1096, :101, :730, :1050, :256-258, :854, :953, :247, :335, :105-112 | source-sandboxing.md | HOLDS (all opened) |
| SR:1278 failIfUnavailable | source-settings-reference.md:1278 | HOLDS |
| fit-analysis draft 2 verdict "confidence medium", §2, alternatives | fit-analysis.md:38, section 2 starts :14 | HOLDS |
| fit-analysis §6 has Q1-Q4 (scope, auto-allow, copy-back, go) | fit-analysis.md:114-119 | HOLDS |
| live-probe-plan.md has 14 probes | live-probe-plan.md:46-59 | HOLDS |
| sandbox-fit-check-2 has 7 blockers | receipt section 3: N1-N7 marked B | HOLDS by count. Handoff lists them in 6 bullets (N2 and N3, the two `--out` items, merged). |
| N1 copy-back, N2/N3 --out, N4 wrapper forms, N5 harvest, N6 no test of B/.claude + ~/.claude/agents, N7 temp dirs in B/tools | receipt lines 85-135 | HOLDS |
| Receipts' verdicts FAIL: sandbox-fit-check (:127), -2 (:154), train-independent-check (:7), holes-recheck (:9), recheck-2 (:9) | the five receipts | HOLDS |
| X1, X2, X3, G1, G2 in recheck-2 | recheck-2 :46,47,105-107 | HOLDS |
| task_plan correction line about Stop not clearing the mark | task_plan.md:347 | HOLDS |
| open-choices: 28 still open | open-choices.md "Count" section (rows 2,3,4,8,10,... 40; 28) | HOLDS (29 rows contain the words "still open"; row 9 is answered) |
| trial-plan: 22 of 22 answered + clash + Q9 at end | trial-plan.md:216, 243-245 | HOLDS |
| train_waits.json runner 1 s, move 2.25 s | tools/train_waits.json | HOLDS |
| Decisions "Yes, fix all 4", "Both guards", R1, "Stage, then move in", "Set it from data", "Write from memory" recorded in task_plan | task_plan.md:325-341 | HOLDS |
| his-words-all.md "rebuilt 13:18 (2050 messages, 2082 of 2082 logs)" | file header/harvest output | PARTLY: 2050 messages holds; log count now 2083 |
| Dirty count 39, branch, last commit 199f636 | git (section 3) | HOLDS |
| jx-handoff linked in ~/.claude/skills | ls -la | HOLDS |

## 5. Could a fresh agent resume from the handoff alone?

Mostly yes: objective, one next action, order of reading, and the no-go list are clear. Gaps, each with a fix:

1. SB, SA, SH, SW, SR, FA are used (SB:552, SA:594, SH:3083, SW:121, SB:1118, SB:1092) but the handoff and prompts never say what they mean. The legend is only in fit-analysis.md:5. Fix: add one line "SB = R/source-sandboxing.md, SA = source-sub-agents.md, SH = source-hooks.md, SW = source-workflows.md, SR = source-settings-reference.md" to the handoff.
2. "B", "J" and "..." are used in the handoff's Important Files table and decisions; "B" is defined only late, in Session Context (line 77), after its first use; "J" is defined only as "J (jackson-richards)" in that same line, and "..." (the spec folder) is never defined. Fix: define B, J and "..." in one line at the top.
3. The temp copy's full path is not in the handoff or prompts; AGENTS.md says to tell Jackson both paths. Fix: put both full paths in the handoff header, or state them in the reply to Jackson.
4. "Open Questions 1": the proposed probe folder is named, but the handoff does not say it must not exist yet (it does not; correct), and "Rule: start a session only in a place he names" has no source pointer. Fix: cite the memory file or AGENTS.md line for it.
5. The "After" prompt says "(expect 10 PASS and "ok")" but not the ~4 minute run time or that it needs a long timeout (the older 2026-11-06 prompt did say this). Fix: add "about 4 minutes; use a long timeout".
6. Number drift: the handoff states "2082 of 2082 logs"; it is now 2083. Fix: say "log count changes every session; do not compare".
7. "Failed attempts" lists 7 blockers in six bullets; a fresh agent counting will get 6. Fix: write "7 blockers (N1-N7; N2 and N3 are the two --out items)".
8. The "Stops Jackson gave" entry "Interrupted the 'Root fix' question" has no pointer; no file other than the handoff records it (see criterion 2/10). Fix: add it to task_plan.md.

## 6. The ten criteria

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | His-words file rebuilt with the tool | HOLDS | Rerun this check: exit 0, 2050 messages, file mtime Nov 8 13:24. |
| 2 | Everything he said about the work is in its spec or plan, or marked later/dropped | OPEN | "Yes, test it live", the "Build an expertise ..." request, "not the bare minimum", the "status?" interruption and the "do you stil have ..." interruption appear in no spec or plan file. grep -rF over the spec folder finds "test it live" only in R/live-probe-plan.md:3; the others nowhere. The handoff carries them; task_plan.md's last 2026-11-08 line ends "Asked Jackson how to go on." Fix: append his answers and stops to task_plan.md. |
| 3 | Every project check reports zero problems | OPEN | Only run_train_tests.py was run (10 PASS, ok). The handoff names no source, quote, private-word or reference checks. B/docs/specs/.../check-spec-quotes.txt says "quotes checked: 14; not found verbatim: 0" but is dated Nov 5. Fix: run and list those checks, or state they were not run. |
| 4 | Newest changes read by a fresh reviewer, nothing blocking | OPEN | The handoff and prompts were read first by this check. Fit-analysis draft 2 FAILED review (known, recorded). No receipt for the handoff exists before this one. Fix: this receipt counts once its verdict is PASS. |
| 5 | Nothing waits on him but his approval; no unflagged conflict | HOLDS (with note) | Waiting items are all his answers (Open Questions 1-5). One unflagged tension: the handoff says "Do not create the probe folder" while Next Steps item 4 runs it; this is consistent only if he answers first, which Next Steps item 3 says. |
| 6 | Fresh agent could resume from the handoff alone, checked by a separate reviewer | OPEN | This receipt is that check; section 5 lists 8 gaps. Fix: apply fixes 1-8, then recheck. |
| 7 | His rules, taste, lessons are in files every session reads, not only in memory | OPEN | The handoff says the inf-to-src Senior+ rule is only in a memory file (inf-to-src-rule-pending.md), marked PENDING. The "no co-author lines" and "git writes need yes" rules are in AGENTS.md/MEMORY; the pending rule is memory only. Fix: label it pending in the handoff (it is) and add a one-line pointer in AGENTS.md or record it as deferred by his word. |
| 8 | Nothing needed lives only in a temporary folder | HOLDS | The handoff lives in B/memory; the temp copy is a duplicate (diff identical). The probe folder is not created. |
| 9 | No helper still editing files | HOLDS | pgrep -fl server.py shows only claude-observer.py; this check made no edits other than rewriting his-words-all.md. The handoff states no helper is editing. Not independently provable beyond the process list. |
| 10 | Active plan records every answer and every finished step | OPEN | Same gap as criterion 2: the live-test approval, his stops and request are not in task_plan.md. The finished steps (H1-H4, waits, sandbox research) are recorded at task_plan.md:325-347. |

## Summary

- MISSING: the probe folder (by design). NOT FOUND quotes: none. All commands run as written; tests 10 PASS and "ok".
- OPEN: criteria 2, 3, 4, 6, 7, 10; handoff gaps 1-8 in section 5.

VERDICT: FAIL
