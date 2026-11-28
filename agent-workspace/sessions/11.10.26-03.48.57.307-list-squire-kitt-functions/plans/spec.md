# Spec: stop 1 of the Squire KITT prompt (the list) — draft for Jackson's approval

Status: waiting for Jackson's yes (spec-driven-development: "Stop after writing the spec", "Ask the human to approve it"). No search has run.

## Objective
Bring Jackson a bulleted list of the Squire functions that tell him what KITT is making, how far along it is, and the documentation, grouped under Slack, GitHub, Teams meeting transcripts and Confluence. Each bullet has its source line, a word-for-word quote, and a reachable or not-reachable mark from one read-only sample look. Then stop for his yes. (Prompt piece 1 lines 3-4; Done when, answers record line 474; his "Yes, run stop 1 (Recommended)".)

## The prompt this run follows
Review copies in `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/workspace/reviews/2026-11-10-squire-kitt-prompt/`: piece-1-goal-sources.md (fixed this session, final check PASS), piece-2-rules-skills.md, piece-3-steps-checks.md, piece-4-done-when.md. Pieces 2-4 still hold open review findings (review-2..4.json); the report names those that touch stop 1.

## Where pieces 2-4 disagree with his answers from this session (his newer answers win; Squire rule "The newest decision wins", docs/adr/README.md line 3)
| # | Piece says | His newer answer (answers record) | This run does |
|---|---|---|---|
| 1 | A third mark "NOT READ" (piece 2 line 3; piece 3 check c, step 9) | "Two marks, test stated (Recommended)" (Q1) | Two marks only; "not reachable" carries its reason (empty, filtered, error, cut short, did not match, refused). "NOTHING FOUND" stays for a read that worked and held nothing. |
| 2 | Stop order "settled ... not asked again" (piece 3 check j) | "Save this paragraph (Recommended)" for piece 4 line 4: the stop order is open; ask after stop 1 | The stop-1 report asks the stop-order question in multiple choice; check j tests that it is asked and his answer recorded word for word. |
| 3 | Review train at step 11, check h | "Fresh Sonnet checks, as piece 1 (Recommended)" | Fresh Sonnet checkers in groups of 2-3, receipts in checks/; the report says the train was not run and Done when point 4 is unmet. |
| 4 | Checks a-j only | Piece 1 now states the requirements checks k-s test (fix plan /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-02.26.22.615-refine-squire-kitt-prompt/plans/piece-1-fix-plan.md, "Carried to piece 3") | Checks k-s are added to this run's checklist, each labelled with its finding id and source; check q follows his "Yes; reads allowed (Recommended)" (Q6). |
| 5 | "Run no outside program without his yes" (piece 2 line 8; its example is npx, which "downloads and runs code from the internet") | none | Reading (mine): programs already on this Mac (find, python3, gh, the jx-research script) are not "outside"; npx is. Asked as question 4. |
| 6 | Rebuild sq-private/notes/his-words-all.md before searching his words (squire-dashboard AGENTS.md) | Piece 2 line 5: "Do not edit Squire" | Run battery-harness/tools/harvest_his_words.py with its output inside this paperwork folder, not into Squire (mine). |

## Sources and methods (piece 1, with his answers)
- Both Squire copies, every file (his confirmed Done when point 2: "every file and folder in both Squire copies was opened"): squire-dashboard holds 1,847 files and the old Squire at /Users/andre.richardson/squire holds 184 (find, excluding .git and node_modules, 2026-11-10; re-counted at read time; "opened N of M" for each). Of squire-dashboard's 1,847, 1,066 sit in workspace/ (research records and saved pages); 256 are .png and 67 .jpg images, read as images.
- Glean (search, read_document, code_search): read documents, not snippets.
- Slack: the 7 channels in sq-private/config.local.json, read-only. Teams meeting transcripts: read-only.
- GitHub: ps-p0/Planview.Capabilities, ps-p0/Planview.Framework, pv-platforma/dovetail (projects/PI), via `gh` read-only (sources-from-jackson.md line 9: "gh read access to all five KITT repos confirmed"); the GitHub connector needs a sign-in, so `gh` is the method (mine).
- Confluence: PSP0, PlanviewOne, PortfolioIntelligence; pages that pertain, left-outs listed with reasons. The Atlassian connector needs a sign-in; the sample look decides reachability.
- Facts stay on this Mac; nothing published, posted or uploaded.

## Commands (written into plan.md and checklist.md before any search)
- File list: `cd /Users/andre.richardson/squire && find . \( -name .git -o -name node_modules \) -prune -o -type f -print | sort` (and the same for squire-dashboard).
- Quote proof: `python3 -I /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-research/scripts/research.py check <record>` must print PASS.
- Checks a-s: one script each in this folder's `verification-receipts/scripts/`, each shown failing on an empty list first.

## Boundaries
- Always: read-only; one sample look per bullet; every quote word for word; gaps blank or shown to him; helpers on Sonnet or Haiku with model and effort named; cost of the first helper batch reported before the rest.
- Ask first: any npx command (find-skills steps 3 and 6); any cross-model second opinion (doubt-driven-development); any read outside the named sources; any git write.
- Searching: ADR 0042 ("No further meeting, Teams, Slack or GitHub searching unless he says so") is lifted for this work by his "im saying so" (answers record line 431).
- Never: edit Squire, run a Squire refresh, send/post/edit anything, fill a gap with a guess, opinion in the list.

## Build order (his /incremental-implementation: "Build in thin vertical slices — implement one piece, test it, verify it, then expand"; slice choice mine)
1. Slice 1 (riskiest first): one Squire function end to end: found in a Squire file, quoted word for word, quote proven by the jx-research check, one read-only sample look at its source, marked, checks a and c run on that one bullet; its helper cost reported to Jackson before slice 2.
2. Slice 2: the Slack group, the same way; cost reported to Jackson before slice 3.
3. Slices 3-5: GitHub, Teams meeting transcripts, Confluence, one group at a time.
4. Last slice: the further full pass, all checks, fresh Sonnet receipts, the report, the stop.
The skill's commit step is skipped by his "no git right now" (answers record); each slice gets a fresh-checker receipt in checks/ instead. The 1,066 count uses the same exclusions (.git and node_modules).

## Success criteria (his confirmed Done when, answers record line 474)
- Point 1: the list grouped under Slack, GitHub, Teams meeting transcripts and Confluence, "with the searched sources stated at the top and each bullet quoting its source file and line" (check a).
- Point 2: "every file and folder in both Squire copies was opened, every listed search ran, and one further full pass found no new bullet" (check b).
- Point 3: each bullet's read-only mark from one sample look "with the method, path and time" (check c).
- Point 4: unmet by his pick "Fresh Sonnet checks, as piece 1 (Recommended)"; flagged in the report (check h).
- Point 5: "the spec, plan, checklist and progress files exist in a new folder under agent-workspace/sessions/" (check g). The folder name (11.10.26-03.48.57.307-list-squire-kitt-functions) is mine; it is signed in on agent-registry.json by his pick "Sign in, marked mine (Recommended)".
- Point 6: "I stop and you say yes to the list" (check f).
- Checks from piece 1 (each labelled with its source): k failed or skipped quote check named at the top (R1-2); l the three repositories match his Q3 pick and no other is read (R1-7); m unopened sources disclosed, never called complete (R1-8); n Glean-only or unopened-Squire bullets marked unverified (R1-9); o helpers named Sonnet or Haiku with effort (R1-13, Battery rule); p folder signed in on the registry (R1-14); q nothing published, posted or uploaded (R1-14, his Q6 pick); r the two remaining blanks stay blank (R1-15); s searches only for this work (R1-15, mine).

## Open questions (each goes to him in the question box, one at a time)
1. Approve this spec?
2. Cross-model second opinion (doubt-driven-development offers it every cycle): Gemini CLI, Codex CLI, manual, or skip?
3. find-skills step 3: will he run the npx search himself (command given in the report)?
4. May this run use programs already on this Mac (find, python3, gh, the jx-research script) without asking each time?
