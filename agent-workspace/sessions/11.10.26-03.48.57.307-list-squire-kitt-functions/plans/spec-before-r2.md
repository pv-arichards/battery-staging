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
| 4 | Checks a-j only | Piece 1 now states the requirements checks k-s test (fix plan, "Carried to piece 3") | Checks k-s are added to this run's checklist, each labelled with its finding id and source; check q follows his "Yes; reads allowed (Recommended)" (Q6). |
| 5 | Rebuild sq-private/notes/his-words-all.md before searching his words (squire-dashboard AGENTS.md) | Piece 2 line 5: "Do not edit Squire" | Run battery-harness/tools/harvest_his_words.py with its output inside this paperwork folder, not into Squire (mine). |

## Sources and methods (piece 1, with his answers)
- Both Squire copies, every file: squire-dashboard and /Users/andre.richardson/squire (184 files on 2026-11-10, re-counted at read time; "opened N of M").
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
- Never: edit Squire, run a Squire refresh, send/post/edit anything, fill a gap with a guess, opinion in the list.

## Success criteria
His confirmed Done when (answers record line 474), points 1-3, 5, 6 as checks a-g, i-s; point 4 flagged unmet by his review pick.

## Open questions (each goes to him in the question box, one at a time)
1. Approve this spec?
2. Cross-model second opinion (doubt-driven-development offers it every cycle): Gemini CLI, Codex CLI, manual, or skip?
3. find-skills step 3: will he run the npx search himself (command given in the report)?
