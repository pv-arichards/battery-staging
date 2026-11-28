# Check: KITT deck v2, section c ("3. Who's who"), round 2, 2026-11-10

Checker: fresh Sonnet checker (medium effort). Read in full: CHECKER_BRIEF.md, BRIEF.md, section_c.py (current, 9 slides), section_c-trace.md (106 rows), the round 1 receipt, section 3 of kitt-catch-up.html (and the section 9 text it points to), and 1-squire.md, 1-squire-gaps.md, 2-slack.md, 2-slack-gaps.md, 5-docs.md, 5-docs-gaps.md (lines read where cited, plus grep of all files in reports/sections/).
Verdict: FAIL (1 blocking new item, 0 round 1 blocking items left; 5 non-blocking).

## Part A: round 1 items, each marked

| # | Round 1 item (blocking?) | Status | Exact quote now in section_c.py | Note |
|---|---|---|---|---|
| 1 | c9 context "owner is not known" (BLOCKING) | FIXED | `Elijah said a team is coming to take it; Jackson said he does not know which team.` | Matches `A team is coming over to take the Unit of Work` and `I don't know which team is taking Unit of Work.` (kitt-catch-up.html). |
| 2 | c9 Jackson quote linked only to Slack, ASKS-VERBATIM.md dropped (BLOCKING) | FIXED | `"links": [L_SLACK_UOW, L_ASKS]` and `"sources": [L_ORG, L_GLOSS, L_SLACK_UOW, L_ASKS]` | Source: `(Slack; SQ/ASKS-VERBATIM.md)`. |
| 3 | c3 Stuart Will linked to the gaps file (BLOCKING) | FIXED | `"links": [L_ORG, L_BRIEF]` and `"sources": [L_ORG, L_ADR, L_BRIEF]` | 1-squire.md line 46 holds `Squire's open question "Stu Will: teammate or not?"`. |
| 4 | c7 Arrow: Slack message not tied to Arrow (non-blocking) | FIXED | `The Slack message does not name Arrow.` | Matches 2-slack-gaps.md `NOT in this message`. |
| 5 | c7 Arrow "Another note": unnamed, no (summary), disagreement not shown (non-blocking) | PARTLY | `Two notes differ. ... Arrow's Enrichment page (draft v0.4), per a research note, says the Gateway and Policy Governance use it, not the Fact Reader. ... (summary)` | Named, has (summary), shows the difference. But it now credits the page with "not the Fact Reader"; see new item N1. |
| 6 | c4 PM "between the product manager and the developers" (non-blocking) | FIXED | `asked for a weekly 30-minute PM-Dev call` | Expansion dropped. |
| 7 | c7 Matrix "The Live doc is a draft" (non-blocking) | FIXED | `The Live doc's read flow is a draft diagram.` | Matches `Read-initiatives flow (draft diagram)` (5-docs.md). |
| 8 | c4 Architects "for the team" (non-blocking) | FIXED | `Daniel (Daniel Rubinstein, author of ADR-0021) and Aaron (Aaron Luther) answer questions.` | |
| 9 | c5 "could not be retrieved" (non-blocking) | FIXED | `Only a failed attempt to open the Confluence page is on this Mac` | Matches `found locally only as a failed fetch`. |
| 10 | Check 2: Cerebro "Owner Cerebro Team" detail dropped (non-blocking) | FIXED | `(page wording: "Owner Cerebro Team")` | |
| 11 | Check 2: ASKS-VERBATIM link dropped (BLOCKING) | FIXED | see item 2 | |
| 12 | Check 3: c5 "branch", "master store" unexplained (non-blocking) | NOT FIXED | `("branch, master store, research note", "Not stated in the sources")` | Honest per the brief, but a new hire still cannot learn the words from the slide. |
| 13 | Check 3: "depends on" has no gloss (non-blocking) | FIXED | `depends on, Decision Queue UI, inferred, policy-violation events", "Not stated in the sources"` | Listed in c6 terms. |
| 14 | Check 3: c1 "task brief", "Project 2030" (non-blocking) | FIXED | `("Project 2030", "the PlanviewOne rebuild")` and `("PlanviewOne, task brief, settings file, reviewer", "Not stated in the sources")` | |
| 15 | Check 3: quotes with technical words lack a `plain` line (non-blocking) | PARTLY | Aurora, Keystone, PM, c3, c9 now have `"plain": "In everyday words: ..."`; Arrow `yes, this is the first time we have shown the fact store to any other team` and Nebula `Confirm with KITT before starting so we do not build against a moving shape.` still have none | Arrow and Nebula remain. |
| 16 | Check 4: c7 Arrow point lacked "(summary)" (non-blocking) | FIXED | `The Slack message does not name Arrow. (summary)` | |
| 17 | Check 1 "all other rows same meaning" | still holds | | Re-spot-checked c1, c2, c6, c8 against the html: same meaning, hedges kept. |

Totals for round 1: 3 blocking, all FIXED. Non-blocking: 8 FIXED, 1 NOT FIXED (item 12), 2 PARTLY (items 5, 15 ... item 5 partly because of N1).

## Part B: new findings in the current slides

| Item | Verdict | Exact quote | Why | Fix (blocking?) |
|---|---|---|---|---|
| N1. c7 Arrow: "Arrow's Enrichment page (draft v0.4), per a research note, says the Gateway and Policy Governance use it, not the Fact Reader." | added meaning (page credited with a claim it does not make) | `It never mentions Fact Reader, Fact Writer or KITT in the passages printed.` and `Enrichment (Arrow) is used by Gateway and Policy Governance hosts, not by the Fact Reader. Sources: Enrichment HLD; Factreader transcript` (5-docs-gaps.md); the page itself: `a library hosted in the Gateway and Policy Governance hosts.` | The "not the Fact Reader" half comes from the 2026-11-04 Factreader transcript, not from the Enrichment page. The research note lists both sources together. The slide also says "use it", where the page says the library is "hosted in" those hosts. | Reword: "A research note, drawing on Arrow's Enrichment page (draft v0.4) and a 2026-11-04 meeting transcript, says Gateway and Policy Governance hosts use it, not the Fact Reader." BLOCKING |
| N2. c7 Arrow quote and c6 Nebula quote | brief rule: technical word needs `plain` line | `fact store`; `moving shape` | No "In everyday words" line. c7 terms also has no "Fact Store" entry (c6 and c3 do). | Add plain lines and a c7 "Fact Store" term. non-blocking |
| N3. c7 Cerebro: "Only the S1-G page's title and summary were read." | partly clear | `Seen by title/summary only (not opened): S1-G Record the Platform Ledger (8864235521), Ledger Overview and HLD (9031942157)` (5-docs.md) | 5-docs.md says both pages were seen by title/summary; the slide names only S1-G, and L_LEDGER is called "Ledger overview page" while the html calls it "Ledger HLD". 5-docs-gaps.md line 211 says the Ledger page was later opened. | Say "the S1-G page's title and summary only (the Ledger page was read later, per a gap file)" or rename the link "Ledger HLD". non-blocking |
| N4. c9 "Elijah said another team is coming to take it" | tiny added word | `A team is coming over to take the Unit of Work` | "another" is not in the quote (1-squire.md says "moving to another team"). | Use "a team". non-blocking |
| N5. c5 terms for "branch", "master store" | see item 12 | | | non-blocking |

## Check 2 (nothing dropped), re-run

All 16 list items and 10 table rows are on slides (c1 two lists; c2 and c3 ten rows; c4 Lead, PM, Front/back, Architects; c5 Who did what; c6 Aurora, Nebula, Catapult; c7 Matrix, Arrow, Cerebro; c8 Keystone/Nima, Design, Other teams; c9 Unit of Work). Every link of the section now appears in a slide's `sources`, including `SQ/ASKS-VERBATIM.md`. Missing: none.

## Check 4 (structure), re-run

All 9 titles end in "?"; all openings end "(summary)" with 1 to 3 sentences; point counts 3,5,4,4,4,3,3,3,3; every link a point uses is in that slide's `sources`.

## Check 5: script

`SUMMARY section c: 9 slides, 106 trace rows, 0 problems`

## What I tried to break

- Re-read every changed sentence against the source file it names (c9 context, c3 Stuart Will, c7 Arrow, c4 PM and Architects, c5 context).
- Opened 5-docs-gaps.md around the Enrichment lines: found the page never mentions the Fact Reader, which exposed N1.
- Grepped all files in reports/sections/ for `Stu Will`, `Wednesday`, `ASKS-VERBATIM`, `Ledger`, `Weekly - PM`.
- Compared each point's link list to its slide `sources`: found no gaps.
- Looked for dropped hedges ("draft", "PROPOSED", "(inferred)", "as recorded", "not yet signed off") and changed dates: all kept.

## Result

FAIL. Blocking 1 (N1), non-blocking 5 (items 12 and 15 carried over; N2, N3, N4 new), round 1 blocking fixed 3 of 3.

Not done: I did not open the Enrichment page or the transcript directly (only the section files that quote them), so N1 rests on 5-docs-gaps.md. Fix: open https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9054224386 and confirm.
