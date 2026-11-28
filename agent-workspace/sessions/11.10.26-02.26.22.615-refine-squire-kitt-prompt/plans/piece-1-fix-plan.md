# Plan: hand fixes for piece 1's 20 open review findings (draft 1, 2026-11-10, session dbd0ca46)

His words: "Fix by hand, then new loop (Recommended)"; "Yes, start piece 1"; "Restart under the rules (Recommended)"; "no git right now"; "skip this part" (the backups-folder description). All in the answers record (`agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/memory/jackson-answers-record.md`, end of file).
Target file: P = `pv-arichards/battery-harness/workspace/reviews/2026-11-10-squire-kitt-prompt/piece-1-goal-sources.md` (review copy).
Findings: `review-1.json` in the same folder (20 with status "unresolved").
Facts: the five helper reports in this session's `research-notes/piece1-*.md`. They are UNCHECKED: no separate-agent receipt yet.

## Rules this plan follows
- One finding is one task, one change in P, made one after another (same file; AGENTS.md "Small pieces").
- Before each edit, copy P into `backups/`. After the edit, a script shows that only the intended lines changed and that every quote still matches its source.
- A fresh Sonnet checker (medium effort) leaves a receipt in `jackson-richards/checks/` (CLAUDE.md). How often is question Q11.
- No git writes ("no git right now").
- Checks that belong in piece 3 are written when piece 3 is fixed, not now (one piece at a time). They are listed under "Carried to piece 3".

## Findings: verdict, fix, waits on
| # | Finding | Verdict (helper, with source) | Fix in P | Waits on |
|---|---|---|---|---|
| 1 | R1-28 old quotes | Does not stand (this row is a wording repair only, not a fix for the finding): both quotes exact, line numbers right (REQUIREMENTS.md:11, feasibility:5) | Line 26: restore the dropped words "underlying data fetch" in the paraphrase | Q0 |
| 2 | R1-27 guard | Partly: the guard is tools/train_watcher.py, wired only into the six jx-* helpers (research note). This session's main agent read both paths with `sed -n` and was not blocked: `/Users/andre.richardson/squire/REQUIREMENTS.md` line 11 and `/Users/andre.richardson/Downloads/squire-contribution-digest-feasibility.md` line 5 (session dbd0ca46 command output) ˢʳᶜ | Line 16: replace "(the review guard blocked the old Squire)" with the sourced fact | Q0 |
| 3 | R1-26 Done when pointer | Stands | Line 15: cite record line 474 (point 5) and line 462 (his yes); folder name is not his words (line 423) | Q0 |
| 4 | R1-32 labels | Stands: no ˢʳᶜ or ⁱⁿᶠ in P | Add a label and source after each Context line (lines 19-28) | runs last, after all other tasks |
| 5 | R1-2 failed quote check | Stands | Line 16 (wording mine, shown to him in Q0): a failed, broken or skipped jx-research check is named at the top of stop 1, and the quotes stay unchecked | Q0 (check k goes to piece 3) |
| 6 | R1-33 plain words | Stands | Explain each term in its own sentence from the sources found; terms with no source file go to Q10 | Q10 |
| 7 | R1-1 reachable test | Stands | Line 9: a stated test for "reachable". The test is the helper's proposal (mine), so its wording goes to him in Q1; Glean's own instructions say empty answers are expected for documents he cannot open | Q1 |
| 8 | R1-6 complete vs partial read | Stands: 184 files (command in research note; reproduced by the plan checker) ˢʳᶜ | Line 16: save the file list first, then report "opened N of M" (both mine, the helper's proposal; Q2 asks him) | Q2 |
| 9 | R1-29 repo quote | Partly: the words are exact, but they come from a Glean chat tool result (cf6a3d03 .jsonl line 576), and kitt-repos.json names repositories | Lines 15, 21: correct the citation; line 21's "not in his words" depends on Q3 | Q3 |
| 10 | R1-7 repo confirmation | Stands | Line 21: where the confirmation is recorded | Q3, Q4 |
| 11 | R1-18 registry sign-in (also the registry half of R1-14) | Stands: no rule file names it | Line 15: mark it (mine), or drop it | Q5 |
| 12 | R1-34 Mac only (also the Mac-only half of R1-14) | Stands | Line 15: keep (mine), add the sources | Q6 |
| 13 | R1-20 same method, broken down | Stands | Add his request.txt words to stops 2-4 | Q7 |
| 14 | R1-21 Confluence | Partly: "you pick more" meant Jackson (T index 1005); the two Confluence rules differ in scope | Line 7: cite both, mark the reading (mine) | Q8 |
| 15 | R1-23 digest definition | Stands: not his words; contradicts line 28 | Line 9: replace with his word and the source | Q9 |
| — | R1-8, R1-9, R1-13, R1-14 (its two checks), R1-15 | Stand: P already states the behaviour (R1-14's text in P is fixed by tasks 11-12) | No other change in P | carried to piece 3 |

## Carried to piece 3 (checks k to s, from research-notes/piece1-R1-2-7-8-9-13-14-15-checks.md)
k (R1-2), l (R1-7), m (R1-8), n (R1-9), o (R1-13), p (R1-14a), q (R1-14b, blocked on Q6), r (R1-15), s (R1-15). Facts to look up (helper) before then: where the model-check hook logs and whether it records effort; the transcript time of "im saying so".

## Questions for Jackson (one at a time, question box)
Q0 Approve the exact new wording for tasks 1-3 and 5 (shown to him in full before saving)?
Q1 What test makes a source "reachable" (the helper's proposed wording shown), and is "NOT READ" (empty, filtered, error, cut short, mismatch) a reason under "not reachable" or a third mark?
Q2 Must stop 1 open all 184 old-Squire files, or only code, docs and settings? And should it save the file list first and report "opened N of M" (helper's proposal, shown)?
Q3 kitt-repos.json (its note: "From Jackson 2026-11-04 (sq-private/notes/sources-from-jackson.md)") lists five repositories: ps-p0/policy-playground, pv-platforma/dovetail (path projects/PI), ps-p0/Planview.Framework, ps-p0/Planview.Capabilities, ps-p0/Planview.Runtime ˢʳᶜ. Are his three "Plan view capabilities, plan view framework, and the dovetail section or slice that Ryan B is working in" the Capabilities, Framework and dovetail entries? sources-from-jackson.md is opened (by a helper) first.
Q4 Does stop 1 read inside the repositories, or only mark each one reachable?
Q5 Sign the new paperwork folder in on agent-registry.json, as earlier sessions did?
Q6 Do the facts from this work stay on this Mac only, and do read-only reads count as leaving it?
Q7 Does "apply that same method" for stops 2-4 mean a search record plus a further full pass?
Q8 Which rule decides the Confluence list: every title, or only pages that pertain, with the rest listed as left out?
Q9 What form does the three-source digest take? Does "Add a short plain summary" apply to it?
Q10 Terms with no source file (cache, Confluence space, Opus/Sonnet/Haiku, quotes file, scope check): look them up in official docs (jx-research), or rewrite each in plain words marked (mine)?
Q11 Receipt after every fix, or after each group of 2-3 fixes? Measured cost of one Sonnet checker this session: 84,826 tokens (piece 4 check) and 119,766 tokens (this plan's check), from each helper's finish notice ˢʳᶜ.
Q12 Which item did "n" answer?

## Order
Q0 first, then Q11. On his yes to Q0, tasks 1-3 and 5, one at a time (receipts as Q11 decides). Then Q1-Q12, one at a time. Then tasks 6-15, one at a time. Task 4 (labels) runs last, so no line is edited twice. Then the piece 1 changes go to him before piece 2 starts.

## Words used here
verdict: the fact helper's judgement of whether a review finding is right. Receipt: the checker's written result in `jackson-richards/checks/`. Backups go in `/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-02.26.22.615-refine-squire-kitt-prompt/backups/`.
