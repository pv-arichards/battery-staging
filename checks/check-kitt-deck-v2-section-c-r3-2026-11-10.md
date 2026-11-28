# Check: KITT deck v2, section c ("3. Who's who"), round 3 (last), 2026-11-10

Checker: fresh Sonnet checker (medium effort). Read in full: CHECKER_BRIEF.md, the round 2 receipt, section_c.py (current, 9 slides), section_c-trace.md (113 rows). Source: section 3 and section 9 of kitt-catch-up.html; 5-docs.md, 5-docs-gaps.md, 2-slack.md, 2-slack-gaps.md, 1-squire.md (lines read where cited, plus grep of all files in reports/sections/); /Users/andre.richardson/squire/ASKS-VERBATIM.md and research/week-2026-10-15/team-kitt.md (opened for the c9 quotes).
Verdict: PASS (0 blocking; 4 non-blocking left).

## Part A: round 2 items, each marked

| # | Round 2 item | Status | Exact quote now in section_c.py | Note |
|---|---|---|---|---|
| N1 | c7 Arrow credited the Enrichment page with "not the Fact Reader" (BLOCKING) | PARTLY (no longer blocking) | `A research note, drawing on Arrow's Enrichment page (draft v0.4) and a 2026-11-04 transcript, says Enrichment is hosted in the Gateway and Policy Governance hosts, not used by the Fact Reader.` | The claim is now credited to the research note, which names both sources. Remaining gap: see C7-a and C7-b below. |
| 5 | c7 Arrow "Another note" named, (summary), difference shown (PARTLY in r2) | FIXED | `Two notes differ. The Live doc puts enrichment beside the Fact Reader.` | Both sides shown and attributed. |
| N2 | Arrow quote and Nebula quote lack a plain line; c7 terms lack "Fact Store" | FIXED | `"plain": "In everyday words: the Fact Store was first shown to another team. (summary)"`; c7 terms: `("Fact Store", "meant to be the one place where every platform write goes through")`; Nebula: `so Nebula does not build on something that keeps changing.` | Nebula has no `quote` field now (the quote is retold in plain words). |
| 15 | quotes with technical words lack a plain line | FIXED | see N2 | Every quote slide now has a plain line or no technical words. |
| N3 | c7 Cerebro "Only the S1-G page's title and summary were read" / Ledger link name | FIXED (link renamed; sentence unchanged) | `L_LEDGER = (..., "Ledger HLD page")`; `Only the S1-G page's title and summary were read.` | Sentence matches `title/summary only for S1-G and C2-8` (5-docs.md). See C7-c for the residual. |
| N4 | c9 "another team" | FIXED | `Elijah said a team is coming to take it` | Matches `A team is coming over to take the Unit of Work`. |
| N5 / 12 | c5 terms for "branch", "master store" | NOT FIXED | `("branch, master store, research note", "Not stated in the sources")` | Honest per the brief; a new hire still cannot learn the words from the slide. Non-blocking. Fix: leave, or add a gloss from a source that defines them (none found). |

Round 2 blocking: 1 item (N1), now PARTLY and no longer blocking after the re-check below. Round 2 non-blocking: 4 FIXED (N2, N3, N4, 15), 1 NOT FIXED (N5/12).

## Part B: every sentence on c6, c7, c9 against its source

### c6 "Which teams use what KITT stores?"

| Sentence | Exact source words | Verdict | Blocking? |
|---|---|---|---|
| Context: "each point shows the link its own source states between that team and KITT" | html: `depends on KITT.`; `consumes Opportunities.` | same meaning | no |
| Aurora (Ontology, Outcome Management; lead Viktor Gustafsson) depends on KITT | html: `Aurora (Ontology, Outcome Management; lead Viktor Gustafsson): depends on KITT.` | same meaning | no |
| Quote "we have a very clear dependency on Fact Store." by Viktor Gustafsson, relayed by Elijah, 2026-10-22 | 2-slack.md: `"we have a very clear dependency on Fact Store." (Viktor Gustafsson, relayed by Elijah) - 2026-10-22`; 2-slack-gaps.md: `the "very clear dependency on Fact Store" quote is Viktor Gustafsson's Slack text, pasted by Elijah` | same meaning | no |
| Plain: "Aurora says it clearly needs the Fact Store." | same quote | same meaning | no |
| Nebula depends on KITT for Opportunities in the Fact Store, policy-violation events from "KITT: Policy Governance", and "Fact Reader and Fact Writer, Fact Store" | html: `depends on KITT for Opportunities in the Fact Store, policy-violation events from KITT: Policy Governance, and Fact Reader and Fact Writer, Fact Store.` | same meaning | no |
| "several are marked '(inferred)'" | 5-docs.md: `The Nebula plan marks several KITT dependencies "(inferred)"` | same meaning, hedge kept | no |
| "The plan says to confirm with KITT before starting, so Nebula does not build on something that keeps changing." | `Confirm with KITT before starting so we do not build against a moving shape.` | same meaning (retelling of "moving shape") | no |
| Catapult (Decision Queue UI) uses Opportunities | html: `Catapult (Decision Queue UI): consumes Opportunities.` | same meaning ("uses" for "consumes") | no |
| Terms: Fact Reader and Fact Writer "the read and write doors to the Fact Store" | 5-docs.md: `KITT's Fact Reader and Fact Writer are the read and write doors to the Fact Store (named on other teams' dependency rows).` | same meaning | no |

c6 finding C6-a (non-blocking): the title says teams "use what KITT stores", but Aurora's source says "depends on KITT" and Catapult's says "consumes Opportunities"; the title is a retelling, not a source claim. Fix: none needed; the context line already says each point shows its own source's link.

### c7 "Which teams connect to KITT's reads and policy results?"

| Sentence | Exact source words | Verdict | Blocking? |
|---|---|---|---|
| Matrix (Gateway, REST API & MCP; lead Chaitanya N): the Gateway sits in front of KITT reads | html: `Matrix (Gateway, REST API & MCP; lead Chaitanya N): the Gateway sits in front of KITT reads.` | same meaning | no |
| "The Live doc's read flow is a draft diagram." | 5-docs.md: `Read-initiatives flow (draft diagram)` | same meaning | no |
| Arrow: "Two notes differ." | html: `in the read flow, enrichment sits beside the Fact Reader.`; 5-docs-gaps.md: `not by the Fact Reader` | same meaning (a fair summary of the two) | no |
| "The Live doc puts enrichment beside the Fact Reader." | html: `in the read flow, enrichment sits beside the Fact Reader.` (Live doc link) | same meaning | no |
| "A research note ... says Enrichment is hosted in the Gateway and Policy Governance hosts, not used by the Fact Reader." | 5-docs-gaps.md section F: `Enrichment (Arrow) is used by Gateway and Policy Governance hosts, not by the Fact Reader. Sources: Enrichment HLD; Factreader transcript`. And the page's words: `Enrichment is an **in-process API**, not a network API. It is a library hosted in the Gateway and Policy Governance hosts.` | same meaning as the note, with "hosted in" taken from the page; see C7-a, C7-b | no |
| "(draft v0.4)" | 5-docs-gaps.md: `HLD: Enrichment & Data Stream Server (Arrow, Draft v0.4, Oct 29 2026)` | same meaning | no |
| "a 2026-11-04 transcript" | 5-docs-gaps.md: `Transcript - Factreader contract discussion (Nov 04, owner Sudheera Ravichettu)`; `Source: Outlook/Teams meeting transcript ... 2026-11-04` | same meaning | no |
| "The Slack message does not name Arrow." | 2-slack-gaps.md: `The "(Arrow, Enrichment)" detail in 2-slack.md is NOT in this message and has no thread.` | same meaning | no |
| Quote "yes, this is the first time we have shown the fact store to any other team", Elijah, 2026-11-04 | 2-slack-gaps.md: `Real text: "yes, this is the first time we have shown the fact store to any other team".` (elijah 11-04 10:08) | same meaning | no |
| Plain: "the Fact Store was first shown to another team" | same quote | same meaning | no |
| Cerebro owns the Ledger ("Owner Cerebro Team"), a record of every governed decision that can only be added to, never changed | html: `Cerebro owns the Ledger (Owner Cerebro Team), the immutable, append-only record of every governed decision` | same meaning | no |
| "policy results can be sent to it" | html: `policy results can be emitted to it.` | same meaning | no |
| "Only the S1-G page's title and summary were read." | 5-docs.md: `(title/summary only for S1-G and C2-8)` | same meaning for S1-G; see C7-c | no |

"Not used by the Fact Reader": exact source words are `Enrichment (Arrow) is used by Gateway and Policy Governance hosts, not by the Fact Reader. Sources: Enrichment HLD; Factreader transcript` (5-docs-gaps.md, section F "New connections stated by the sources"). The note's own two supports: the HLD "never mentions Fact Reader, Fact Writer or KITT in the passages printed" (line for HLD, keyword passages) and, in the transcript, `we have not had any discussions about the fact reader consuming enrichment directly.` The slide matches the note's wording; the note states it flat.

Findings on c7 (all non-blocking):

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| C7-a. Hedge dropped from the transcript | partly added meaning | slide: `not used by the Fact Reader`; transcript: `we have not had any discussions about the fact reader consuming enrichment directly.` and Arrow's side: `Arrow team's understanding was that the fact reader would use any enrichment component. To enrich facts before returning.` (5-docs-gaps.md); another transcript: `Fact reader might not have a direct dependency to enrichment, but gateway needs to combine fact reader and the enrichment` | The people involved said "no discussions" / "might not", and Arrow thought the opposite. The research note is flat ("not by the Fact Reader"); the slide copies the note, so the slide is faithful to the note, but a reader gets a firmer claim than the transcript gives. | Reword: "...says Enrichment is hosted in the Gateway and Policy Governance hosts; in the 2026-11-04 transcript KITT said there had been no talk of the Fact Reader using it, while Arrow had understood it would." Non-blocking |
| C7-b. "hosted in" attributed to the note | tiny added meaning | note: `is used by Gateway and Policy Governance hosts`; page: `library hosted in the Gateway and Policy Governance hosts` | Slide gives the note one sentence that blends the note's "used by" and the page's "hosted in". Both appear in the sources the note lists; no new fact. | Optional: "hosted in" if citing the page, "used by" if citing the note. Non-blocking |
| C7-c. Cerebro: "Only the S1-G page's title and summary were read" | partly clear | 5-docs.md: `(title/summary only for S1-G and C2-8)` and `Seen by title/summary only (not opened): S1-G Record the Platform Ledger (8864235521), Ledger Overview and HLD (9031942157)`; 5-docs-gaps.md: `9031942157 Ledger - Overview and HLD (PSP0, Nov 04): the Fact Writer and Write Path call the Ledger` (read later) | Sources disagree on whether the Ledger HLD was opened. The slide names only S1-G, which both agree on. | Optional: "...the Ledger HLD page is described as read in a later gap file." Non-blocking |
| C7-d. Research note and transcript not linked | no link | slide text: `A research note ... and a 2026-11-04 transcript` | The two sources the sentence rests on are named but have no link in `links` or `sources` (only the Enrichment page, Live doc, Slack link are). | Add a link to `reports/sections/5-docs-gaps.md` (as L_GAPS1 does for 1-squire-gaps.md). Non-blocking |

### c9 "Which team owns Unit of Work?"

| Sentence | Exact source words | Verdict | Blocking? |
|---|---|---|---|
| Context: org page and Squire's notes "show it in different places" | html s9: `Org Structure: Unit Of Work Tracker is a Lumen area (lead Oren Tamam).` `Squire's notes: it sits in the TBD column.` | same meaning | no |
| "Elijah said a team is coming to take it; Jackson said he does not know which team." | html: `Elijah 2026-10-21: A team is coming over to take the Unit of Work; you (2026-10-22): I don't know which team is taking Unit of Work.` | same meaning | no |
| "The sources do not settle it." | 1-squire.md: `Not settled.` | same meaning | no |
| Org Structure page: "Unit Of Work Tracker" is a Lumen area (lead Oren Tamam) | html: `Unit Of Work Tracker is a Lumen area (lead Oren Tamam).` | same meaning | no |
| Squire's notes: sits in the "TBD column" of the org page, lead Oren Tamam | 1-squire.md: `Org page lists "Unit Of Work Tracker" under the TBD column (lead Oren Tamam).` | same meaning | no |
| Elijah said a team is coming to take it (2026-10-21) | team-kitt.md line 69: `09:07 elijah: "A team is coming over to take the Unit of Work"`; html date 2026-10-21 | same meaning | no |
| Jackson, 2026-10-22: quote | ASKS-VERBATIM.md: `## M17 · 2026-10-22T08:01:56.542Z` then `I don't know which team is taking Unit of Work.` | same meaning, exact (opened) | no |
| Plain line | same quote | same meaning | no |
| Term: Unit of Work "They all commit or none do" (draft not yet signed off) | html: `They all commit or none do`; `(draft, not yet signed off)` | same meaning, hedge kept | no |

c9 finding C9-a (non-blocking): the slide shows the org page (Lumen area) and Squire's notes (TBD column) as two points; source 5-docs.md says `So Unit of Work is listed under Lumen, not KITT`, which the slide does not state. Not required by the html. Fix: none.

## Check 2 (nothing dropped), re-run

All 16 list items and 10 table rows of section 3 appear on slides (c1 two lists; c2 and c3 ten rows; c4 Lead, PM, Front/back, Architects; c5 Who did what; c6 Aurora, Nebula, Catapult; c7 Matrix, Arrow, Cerebro; c8 Keystone/Nima, Design, Other teams; c9 Unit of Work). Every link of the section appears in a slide's `sources`, including `SQ/ASKS-VERBATIM.md`. Missing: none.

## Check 3 (new-hire words), c6, c7, c9

All technical words on c6, c7, c9 are either glossed in `terms` or listed as `"Not stated in the sources"` (honest, but no gloss for a new hire): Ontology, Outcome Management, Insight Engine, Ontology Mapping, Opportunities, Policy Governance, Decision Queue UI, read flow, hosted in, hosts, REST API, MCP, Ingestion, Arrow Flight, Enrichment, Lumen, TBD. Non-blocking, as in rounds 1 and 2; no source defines them.

## Check 4 (structure), re-run

All 9 titles end in "?"; all openings end "(summary)" with 1 to 3 sentences; point counts 3,5,4,4,4,3,3,3,3; every link a point uses is in that slide's `sources`.

## Check 5: script

`SUMMARY section c: 9 slides, 113 trace rows, 0 problems`

## What I tried to break

- Searched all 11 files in reports/sections/ for "Fact Reader", "Enrichment", "inferred", "moving shape", "Ledger", "Lumen" to find any sentence that contradicts or hedges the slide wording: found the hedged transcript lines behind C7-a.
- Opened the real files behind c9 (ASKS-VERBATIM.md line 94, team-kitt.md line 69) instead of trusting the html: quote, date and speaker match.
- Checked that the c9 Slack link (p1792588010345789) is the thread root named in team-kitt.md, not a different message: matches.
- Checked the Enrichment page claim two ways (page words vs note words) to separate "hosted in" from "used by".
- Compared each trace row for c6, c7, c9 (rows 57-80, 91-119) to the slide text; the c7 Arrow row 70 quote exists word for word in 5-docs-gaps.md.
- Looked for dropped hedges ("draft", "(inferred)", "not yet signed off", "title/summary only") and changed dates: all kept except the C7-a transcript hedge.

## Result

PASS. Blocking 0; non-blocking 4 on c6/c7/c9 (C7-a, C7-b, C7-c, C7-d) plus 1 carried over (round 2 N5/12) and 2 informational (C6-a, C9-a). Round 2: N1 PARTLY (no longer blocking), N2 / N3 / N4 / 15 / 5 FIXED, N5/12 NOT FIXED.

Not done: I did not open the Enrichment page or the 2026-11-04 transcript directly (their words come from 5-docs-gaps.md, whose own note says the HLD was read by keyword passages in one place and "in full" in another; line for HLD vs "2. Enrichment HLD (9054224386) read in full"). Fix: open https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9054224386 and confirm "hosted in the Gateway and Policy Governance hosts". I also did not re-read c1 to c5 and c8 sentence by sentence this round (scope was c6, c7, c9 plus the round 2 items).
