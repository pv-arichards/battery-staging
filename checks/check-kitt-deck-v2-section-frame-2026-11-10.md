# Check receipt: KITT deck v2, frame slides (f1-f4)

Checker: fresh Sonnet helper, medium effort, read-only. Date: 2026-11-10.
Files checked: `parts/section_frame.py`, `parts/section_frame-trace.md` (S = agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions).
Sources read: `reports/kitt-catch-up.html` (sections 4, 8, 9 in full, plus sections 2, 3, 5, 6 where claims touch them), `reports/sections/2-slack-gaps.md`, `3-teams-gaps.md`, `5-docs-gaps.md`, `1-squire-gaps.md`, `4-github-gaps.md`, `5-docs.md`, `3-teams.md`, `2-slack.md`, `1-squire.md`.
Skipped by instruction: the "nothing dropped" check.
Script check: every backticked quote in the trace was matched against its named source file by script: 0 misses. This proves the quotes exist, not that the slide sentence keeps their meaning (the tables below judge that).

Verdict key for sentences: SAME = same meaning, ADDED = added or changed meaning, NOSRC = no source.

## Check 1: every sentence

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| f1 title "What should I read first?" | SAME | `8. Documents to read first` | question form of the section | OK |
| f1 context: "lists 11 documents to read first" | ADDED | `8. Documents to read first 11 points` | source counts 11 points, not 11 documents: one point holds two PRs, one is a "Not opened" line | say "11 points". Non-blocking |
| f1 context: "its first three, in its own order" | SAME | list order in section 8 | Org Structure, ADR-0021, Governance in PI match | OK |
| f1 p1: "shows who is on KITT and which teams own what ... Confluence page in the PlanviewOne space, updated 2026-11-10" | SAME | `who is on KITT and which teams own what (Confluence, PlanviewOne, updated 2026-11-10).` | "space" is in the URL path | OK. Note 5-docs-gaps.md says the page showed "16 minutes ago" at run time, so content may have changed (not stated on slide). Non-blocking |
| f1 p2: "design of the Fact Store ... status PROPOSED, updated 2026-10-23" | SAME | `the design of the Fact Store (Confluence, status PROPOSED, updated 2026-10-23).` | hedge PROPOSED kept | OK |
| f1 p3: "what the Policy Engine is and what its first version is ... updated 2026-10-16" | SAME | `what the Policy Engine is and its first version (updated 2026-10-16).` | | OK |
| f2 title "What is still unknown about the team and its work?" | SAME (framing) | n/a | question title | OK |
| f2 context: "open questions about what KITT is, who is on it and the words it uses" | ADDED | none | groups the 4 points under a theme the sources do not state; "Fact Store built?" is not about words | use "Not stated in the sources" or drop the grouping. Non-blocking |
| f2 p1: "No written KITT mission statement was found. The research notes suggest asking Elijah Manor." | ADDED (hedge dropped) | `No written KITT mission statement found. Searched: Glean review (SD/sq-private/notes/2026-11-04-glean-review-facts-page-dod.md). Fix: ask Elijah Manor.` | source scope is "Searched: Glean review"; slide reads as a wide search. Also 1-squire-gaps.md line 92 holds an AI-generated (Glean) description of KITT's purpose, unverified, not a written statement | add "in the Glean review notes". Non-blocking |
| f2 p2: lists do not match; Josh Bush and Darren Martin not in page column; Stuart Will out vs member | SAME | `Josh Bush and Darren Martin not in that column.` / `Stuart Will out.` / members list | omits "(task brief)" source of Jackson's list and "not reconciled" | OK. Non-blocking: add that it is Jackson's answer in the task brief |
| f2 p3: "No Confluence page defines Unit of Work" | ADDED (hedge dropped) | section 4: `no definition found on the Confluence pages read` | "pages read" hedge dropped. Also 5-docs-gaps.md says the PI_Architecture_Overview deck (SharePoint, not Confluence) describes it | add "among the Confluence pages read". Non-blocking |
| f2 p3: "it is not settled which team owns it" | NOSRC in trace | closest: 5-docs-gaps.md `Matrix (Oct 28) says the Unit of Work Tracker owner is still open`; page row: `Unit Of Work Tracker is a Lumen area (lead Oren Tamam)` vs `it sits in the TBD column` | trace has no row for this sentence; the slide drops the Org page's Lumen / Oren Tamam claim, which is the other side of the disagreement. Same file notes a Sept 28 deck listed it as owned by the Mutation Store team | add trace row; say Org page says Lumen area, Squire's notes say TBD column. Non-blocking |
| f2 p3: "Elijah said a team is coming to take it; you said you did not know which." | ADDED (dates dropped) | `Elijah 2026-10-21: A team is coming over to take the Unit of Work; you (2026-10-22): I don't know which team is taking Unit of Work.` | dates 2026-10-21 and 2026-10-22 dropped | add dates. Non-blocking |
| f2 p4: "Build status is unclear. The Confluence pages read do not say it is built" | SAME | `Build status unclear. Confluence pages read do not say it is built.` | | OK |
| f2 p4: "merged code and a 2026-11-04 walkthrough describe it" | ADDED | `PR #104 ... merged 2026-11-06 (storage engine) and the 2026-11-04 walkthrough ... describe the fact reader and write path` | source says they describe the fact reader and write path, not "it" (the Fact Store whole) | say "describe the fact reader and write path". Non-blocking |
| f2 p4: other side of the disagreement dropped | ADDED | `ADR-0030 describes a system that does not exist yet; a shared HTML guide (10-28) describes a running one with Postgres and an outbox relay to Kafka` | the "does not exist yet" side is not on the slide | add it. Non-blocking |
| f3 title | SAME (framing) | n/a | | OK |
| f3 context: "Two of them are disagreements the sources never reconcile" | NOSRC | section 9 table: `Disagreements (both shown, none picked)`; only Slice 1 status has `Not reconciled.` | the section shows three of the f3 points as disagreements (policies, status, data store), not two; "never" is stronger than "Not reconciled" | delete or recount from the source. BLOCKING |
| f3 p1: "S1 - Policies page says one policy" | SAME | `one policy, the Outcome Alignment Policy.` | | OK |
| f3 p1: "Bhavin said on 2026-10-21 there are 2 hardcoded policies" | ADDED | `Bhavin's decision: 2 Hardcoded policies for the slice 1` (section 6, 2026-10-21) | source calls it a decision; slide states it as a fact. Same-day Teams line `just consider there is only one policy` (Bhavin) is the other half and is missing | say "decided on 2". Non-blocking |
| f3 p1: "Elijah said he never remembered 3 or 4 being part of Slice 1" | ADDED | `I don't remember 3 or 4 being part of the story` (2-slack-gaps.md, 10-28) | "never remembered" vs "don't remember"; "story" vs "Slice 1"; date 2026-10-28 dropped; the 10-28 Slack link (p1793202062471419) is not on the point, only the 10-21 link is | change wording, add date and the 10-28 link. Non-blocking |
| f3 p1: "Bhavin said they were a stretch" | ADDED | `Bhavin said they are stretch and he added them after the UI walkthrough` (2-slack.md); `stretch goals after 1 and 2` (1-squire.md) | "a stretch" reads as "unlikely", source means "stretch goals" | write "stretch goals". Non-blocking |
| f3 p2: "S1 - Policies says IN PROGRESS and its story pages say NOT STARTED" | ADDED (hedge dropped) | `IN PROGRESS; story pages NOT STARTED`; 5-docs.md: `NOT STARTED in their summaries ... (summary only)` | "summary only" hedge dropped | add "in their summaries". Non-blocking |
| f3 p2: "The S1-C page summary says C2 is DONE. The sources do not reconcile this." | SAME | `C2 - Policy Evaluation - Bhavin Patel DONE. Not reconciled.` | | OK |
| f3 p3: "ADR-0021 says PostgreSQL data stores and that the metadata store technology is not chosen." | ADDED (hedge dropped) | `PostgreSQL data stores; metadata store technology not chosen (DynamoDB a candidate).` | the parenthesis "(DynamoDB a candidate)" is dropped. With it, ADR-0021 names DynamoDB as a candidate, so the claimed conflict with "PR #104 says DynamoDB" is much weaker. The slide makes it look like ADR-0021 is silent on DynamoDB | restore "DynamoDB a candidate". BLOCKING |
| f3 p3: "Shawn's to-do list on 2026-10-26 and PR #104 say DynamoDB" | ADDED | `Shawn's to-do list includes DynamoDB for the store (summary). PR #104: metadata store on DynamoDB.` | "to-do list ... (summary)" is an agent summary; slide loses "for the store" vs "metadata store" split | say "includes DynamoDB for the store"; "PR #104 puts the metadata store on DynamoDB". Non-blocking |
| f3 p4: transcripts not found list | SAME | `no transcripts for Weekly PM & KITT on 10-14, 10-28, 11-04, or KITT Chat 10-26, 11-02, 11-09` | | OK. Non-blocking: `Calendar search was incomplete after 2026-11-03` (section 9) bears on "not found" and is dropped |
| f3 p4: "10-20 Slice 1 meeting and 10-21 Fact Store meet were not found" | SAME | `the 2026-10-20 Slice 1 meeting and the 2026-10-21 Fact Store meet were not found` | (3-teams-gaps.md names one 10-20 "slice-1 Fact Store meeting"; the page text is followed) | OK |
| f4 title | SAME (framing) | n/a | | OK |
| f4 context: "None is filled in." | SAME-ish | `Gaps (shown as gaps, not filled)` | but see the "unread" rows below: a later pass filled some | OK on its own |
| f4 p1: authors / not stated if written by KITT | SAME | `Whether ADR-0021 and Governance in PI were written by KITT is not stated (authors shown: Daniel Rubinstein and Bhavin Patel).` | | OK |
| f4 p2: no KITT page / home page | SAME | `No Confluence page titled KITT and no KITT team home page found in PSP0, PlanviewOne or PortfolioIntelligence.` | 5-docs-gaps.md confirms (title search = 0) | OK |
| f4 p3: Eric Totte page not opened, later try 404 | SAME | `Not opened in this research (listed in Squire's notes): Eric Totte's Confluence page`; 5-docs-gaps.md `getConfluencePage returned 404 Not Found` | | OK. Note 5-docs-gaps.md also says Glean read returned `UNKNOWN_ERROR_LINK`; "404" alone is the Atlassian result |
| f4 p3: Slice_1_Questions and slice-1-what-we-need.html "were not found" | SAME | `Slice_1_Questions document: not found.` / `slice-1-what-we-need.html: not found in Confluence/Glean/local disk` | the page says "not opened"; the gaps file says "not found"; slide follows the gaps file (a correction) but its trace does not say so | note correction in trace. Non-blocking |
| f4 p4: "ADR-0019, ADR-0020, ADR-0002, ADR-0033, ADR-0034, Ledger SDK/LLD and Enrichment HLD/LLD were not read" | ADDED / now false | page: `Pages left unread: ADR-0019, ADR-0020, ADR-0002, ADR-0033, ADR-0034, Ledger SDK/LLD, Enrichment HLD/LLD, and others.` BUT 5-docs-gaps.md: `8651603973 ADR-0019 Business Rule Engine (Sep 23)` and `ADR-0020 Workflow Rule Engine (Oct 23)` and `ADR-0002 Nima transition (Oct 23)` are listed under "Group B: ADRs ... (10 read in full)", and `Enrichment HLD (9054224386) read in full, 52,263 of 52,263 characters` | the brief says use a gaps-file correction and say so in the trace. At least ADR-0019, ADR-0020, ADR-0002 and the Enrichment HLD were read later; the slide says unread. The "and others" hedge is also dropped | rewrite: ADR-0019, 0020, 0002 and Enrichment HLD were read in a later pass (5-docs-gaps.md); ADR-0033, ADR-0034, Ledger SDK/LLD and Enrichment LLD not shown as read there; add "and others". BLOCKING |
| f4 p4: "The notes suggest ADR-0019 and ADR-0020 for the rule-engine design." | ADDED (outdated) | `Fix: read ADR-0019 and ADR-0020 for the rule-engine design.` | same correction: these were read later, so the suggestion is stale | drop or mark done with the 5-docs-gaps.md source. BLOCKING (same fix as above) |
| Trace rows with no matching slide sentence | n/a | rows for f2 rename, f3 Slack threads, f4 Glean digest | the trace lists sentences that are not on the slides (stale rows); Mutation Store vs Fact Store disagreement is not on any slide | delete stale rows or add the content. Non-blocking |

## Check 2: nothing dropped

Skipped by instruction (full list lives in Part 3's own slides).

## Check 3: words a new hire would have to look up

Section 4 of the source defines several words the slides mark "Not stated in the sources". That is false for each of these:

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| f1/f2 term "Fact Store: Not stated in the sources" | false | `Fact Store: the one write-and-record system for platform data.` (section 4) | meaning is stated | use it. BLOCKING |
| f1 term "Policy Engine: Not stated" | false | `Policy Engine: if-then checks on portfolio data with an explained result.` (section 4); `The Policy Engine checks information against customer-defined policies. Its first version only warns` (section 2) | stated | use it. BLOCKING |
| f1 term "MVP: Not stated" | not checked as false | `MVP` appears only in a page title; no definition found by search of the page | honest | OK |
| f1/f2/f4 term "Confluence: Not stated" | false | `Org Structure is a page on Confluence (the company wiki; wording mine).` (section 2) | stated with "wording mine" | use it, keep the hedge. BLOCKING |
| f1 term "PlanviewOne: Not stated" | partly false | `Project 2030 (the PlanviewOne rebuild)` (section 2) | the page links the name to the Project 2030 rebuild | use it or note. Non-blocking |
| f2 term "Unit of Work: Not stated" | false | `Unit of Work: They all commit or none do. ... (draft, not yet signed off)` (section 4) | a draft meaning exists; also 5-docs-gaps.md deck text `committed as one unit of work` | use it with the "draft, not yet signed off" hedge. BLOCKING |
| f2 term "PR: Not stated" and f3 "PR" | false | `A PR (pull request, a proposed code change; wording mine)` (section 2) | stated | use it. BLOCKING |
| f3 term "Slice 1: Not stated" | false | `Slice 1: the first build; see section 2.` (section 4) | stated | use it. BLOCKING |
| f3 term "PostgreSQL: Not stated" | false | `PostgreSQL (a database product; wording mine)` (section 2) | stated | use it. BLOCKING |
| f3 term "metadata store: Not stated" | false | `The metadata store tracks which tenant lives in which data store` (section 2) | stated | use it. BLOCKING |
| f3 term "DynamoDB: Not stated" | partly | `DynamoDB, S3, ElastiCache named as candidates; storage services, wording mine` (section 2) | stated as a storage service (wording mine) | use it. Non-blocking |
| f3 term "hardcoded: Not stated" | weak | `because it's hard-coded, there's no way to create a new one` (section 6) | used in context, no definition | OK; could add that context. Non-blocking |
| Missing from f1 terms: KITT, ADR, PI, "Foundation Capabilities" | missing | `KITT: the team: lead Elijah Manor, PM Bhavin Patel; areas ...` (section 4) | KITT is used in f1 text but has no term. ADR, PI, Foundation Capabilities are used in titles with no entry | add KITT (meaning stated); add ADR, PI with "Not stated in the sources" if no source. KITT: BLOCKING; others non-blocking |
| Missing from f2 terms: Org Structure, Mutation Store | missing | `Mutation Store: KITT's area name on the org page.` (section 4) | words used on slide, not explained | add. Non-blocking |
| Missing from f3 terms: KITT, PM, S1, S1-C, C2, "story pages", "stretch", Weekly PM & KITT Dev Team, KITT Chat | missing | `PM: Bhavin Patel (product manager ...)` (section 3) | PM is defined in the source; others are used with no entry | add; "Not stated" where no source. Non-blocking (PM and KITT: blocking with the other term fixes) |
| Missing from f4 terms: Ledger, Enrichment, PortfolioIntelligence, "ADR-0021" | missing | `Ledger: append-only record of decisions (Cerebro team).` (section 4) | Ledger is defined in the source; term "Ledger" not listed | add. Non-blocking |
| f4 term "ADR: Not stated" | not checked as false | grep for "architecture decision" across all 11 files: 0 hits | honest | OK |
| f4 term "Governance in PI: Not stated" | weak | section 8: `what the Policy Engine is and its first version` | page title only; fine | OK. Non-blocking |

## Check 4: slide rules

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| Question titles | pass | f1-f4 titles end "?" | | OK |
| Opening line 1-3 sentences ending "(summary)" | pass | f1 2 sentences, f2 2, f3 2, f4 1 | each ends "(summary)" | OK |
| 3+ points | pass | f1 3, f2 4, f3 4, f4 4 | | OK |
| Every link a point uses is in `sources` | pass | f1-f4 | all point links present | OK |
| `sources` lists links no point uses | minor | f3 `sources` includes `L_SL2` (2-slack-gaps.md), no f3 point uses it | | remove or use it. Non-blocking |
| f1 `sources` omits the catch-up page | minor | f1 context cites "Section 8 of the catch-up" | page link `L_PAGE` not in f1 sources | add. Non-blocking |
| Disagreements shown side by side (BRIEF: style `comparison` with `axis`) | not followed | brief: `Disagreements between sources are shown side by side (style comparison, with an axis line), never settled by you` | f2 "Two team lists" and f3 "How many Slice 1 policies", "Slice 1 status", "Where the store keeps data" are disagreements shown as one-sentence key-concept rows, not side by side | the frame slides are summaries and the full side-by-side sits in Part 2; confirm with the client that key-concept is allowed here, or switch f3 to `comparison`. Non-blocking (needs client ruling) |
| Command output | pass | `ok` | see Check 5 | |

## Check 5: the writer's check command

Command run exactly as given (S substituted, cwd /tmp):

`python3 -c "import sys; sys.path.insert(0,'S/reports/deck-v2/parts'); import check_part as c, importlib.util as u; s=u.spec_from_file_location('f','S/reports/deck-v2/parts/section_frame.py'); m=u.module_from_spec(s); s.loader.exec_module(m); f=[]; [c.check_slide(x,f) for x in m.SLIDES]; c.check_trace('frame',f); c.check_fit(m.SLIDES,f); print(f or 'ok')"`

Last line of output: `ok`

Note: this script passes while the slides carry false "Not stated in the sources" terms and an outdated "unread" list. It checks shape, trace presence and fit, not meaning.

## What I tried to break

- Matched every trace quote to its source file by script (0 misses), then judged meaning by hand: the quotes exist but several slide sentences stretch them.
- Compared each "Not stated in the sources" term against section 4 and section 2 of the page: 8 were false.
- Compared f4's "unread" list against 5-docs-gaps.md (the correction file): found ADR-0019, ADR-0020, ADR-0002 and Enrichment HLD read in a later pass.
- Compared f3's "Two of them are disagreements" with the section 9 table: three f3 points are in that table.
- Looked for dropped hedges ("pages read", "summary only", "DynamoDB a candidate", "and others", "Searched: Glean review"): five found.
- Looked for changed speakers and dates: f3 dates for the 10-28 dispute and the Unit of Work remarks are dropped; speakers are correct.
- Checked point order of f1 against section 8: correct. Checked f1 dates: correct.
- Checked that gap sources outside section 9 might fill a gap (Unit of Work, mission, KITT home page, Fact Store built): Unit of Work and "unread pages" are partly filled by 5-docs-gaps.md; mission and home page are not.

## Result

FAIL. Blocking findings: 6 groups. (1) f3 context "Two of them are disagreements" is unsourced and miscounted. (2) f3 p3 drops "(DynamoDB a candidate)". (3) f4 p4 "unread" list is outdated against 5-docs-gaps.md. (4) false "Not stated in the sources" terms (Fact Store, Policy Engine, Confluence, Unit of Work, PR, Slice 1, PostgreSQL, metadata store). (5) f1 missing term KITT. (6) f4 p4 stale suggestion (same fix as 3). Non-blocking: about 20.

## Not done

- "Nothing dropped" check (skipped by instruction).
- I did not open the live Confluence, Slack or GitHub pages; every verdict rests on the local report and section files, so any claim about what a live page says now is unchecked.
- I did not check whether 3-teams-gaps.md or 1-squire-gaps.md corrects f2 points beyond the lines I searched (mission, Unit of Work, build status, 11-02 transcript); a full read of those files was not done, only keyword searches and the specific lines cited.
