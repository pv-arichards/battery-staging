# Check receipt, round 2: KITT deck v2, frame slides (f1-f4)

Checker: fresh Sonnet helper, medium effort, read-only. Date: 2026-11-10.
S = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions
Checked: `S/reports/deck-v2/parts/section_frame.py`, `section_frame-trace.md`, round 1 receipt `checks/check-kitt-deck-v2-section-frame-2026-11-10.md`.
Sources read: `S/reports/kitt-catch-up.html` (sections 4, 8, 9 in full; sections 1, 2, 5, 6 where claims touch them), all 11 files in `S/reports/sections/` (searched by script for every claim and every "Not stated" term; read in place: 5-docs-gaps.md Group A/B and Enrichment HLD parts, 5-docs.md, 2-slack-gaps.md, 1-squire.md), and `parts/section_i.py` (titles).
Skipped by instruction: "nothing dropped".
Script checks: all 57 backticked trace quotes found in their named files (0 misses). All 6 Part 3 slide titles named on f2/f3 exist word for word in `section_i.py` (each count 1): "Who is on the KITT team?", "Who owns the Unit of Work?", "Is the Fact Store already built?", "How many policies does the first build (Slice 1) have?", "Where does Slice 1 stand: in progress, not started, or done?", "Where does the Fact Store keep its data?".

## Part A: round 1 items, one by one

| Round 1 item | Status | Exact quote now on the slide | Note |
|---|---|---|---|
| f1 "11 documents" | FIXED | "lists 11 points to read first" | matches `8. Documents to read first 11 points` |
| f2 context grouping "words it uses" | FIXED | "a gap or a disagreement that section 9 of the catch-up states about KITT, its team and the Fact Store" | |
| f2 p1 dropped "Searched: Glean review" | FIXED | "No written KITT mission statement was found in the Glean review notes." | "The notes suggest asking Elijah Manor" is the catch-up page's Fix line, not the Glean notes (new, non-blocking, see B1) |
| f2 p2 add "(task brief)" | FIXED | "Jackson's list (his task brief)" | |
| f2 p3 "pages read" hedge | FIXED | "No definition was found on the Confluence pages read." | |
| f2 p3 owner sentence unsourced, Lumen side missing | FIXED | "the Org Structure page says a Lumen area, Squire's notes say the TBD column" | trace row present |
| f2 p3 Elijah dates dropped | FIXED (sentence removed) | no Elijah sentence now | |
| f2 p4 "describe it" | FIXED | "describe the fact reader and write path" | |
| f2 p4 "does not exist yet" side missing | PARTLY | "ADR-0030 describes a system that does not exist yet" | added, but the speaker and hedge are lost (new blocking, B2) |
| f3 context "Two of them are disagreements" | FIXED | "Each point is a gap or a disagreement that section 9 ... states" | miscount removed |
| f3 p1 "Bhavin said" vs decision | FIXED | "Bhavin decided on 2 hardcoded policies on 2026-10-21" | source: section 6 `Bhavin's decision:  2 Hardcoded policies for the slice 1`. Trace row quote lacks "decision" (non-blocking, B5) |
| f3 p1 Elijah wording, date, 10-28 link | FIXED | "On 2026-10-28 Elijah said he did not remember 3 or 4 being part of the story" and L_SLK_1028 in links | |
| f3 p1 "a stretch" | FIXED | "Bhavin: stretch goals." | page section 6: `Bhavin: stretch goals.` |
| f3 p2 "summary only" hedge | FIXED | "show NOT STARTED in their summaries" | |
| f3 p3 "DynamoDB a candidate" dropped | FIXED | "with DynamoDB a candidate" | matches `(DynamoDB a candidate)` |
| f3 p3 Shawn's list wording | FIXED | "Shawn's to-do list (a summary) includes DynamoDB for the store; PR #104 puts the metadata store on DynamoDB" | |
| f3 p4 transcripts point | NOT ON SLIDE NOW | f3 has 3 points | allowed (3+ points); trace header says "fit". Teams-transcript and Slack-thread gaps from section 9 are not on any frame slide (B6) |
| f4 p3 correction not in trace | FIXED | trace header: "f4 ... follow later notes in 5-docs-gaps.md where they correct the catch-up page" | |
| f4 p4 "unread" list outdated (blocking) | FIXED | "Later notes say ADR-0019, ADR-0020, ADR-0002 and the Enrichment HLD were read later" | verified in 5-docs-gaps.md: `8651603973 ADR-0019 Business Rule Engine`, `8651669507 ADR-0020 Workflow Rule Engine`, `8598781973 ADR-0002 Nima transition` under `Group B: ADRs and explorations (10 read in full`; `Enrichment HLD (9054224386) read in full, 52,263 of 52,263 characters`. "and others" now kept. One leftover: B3 |
| f4 p4 stale suggestion (blocking) | FIXED | suggestion removed | |
| false "Not stated" terms: Fact Store, Policy Engine, Confluence, Unit of Work, PR, Slice 1, PostgreSQL, metadata store (blocking) | FIXED, all 8 | e.g. "Fact Store: the one write-and-record system for platform data (the catch-up page, section 4)"; "Unit of Work: \"They all commit or none do\" (a draft in Squire's glossary, not yet signed off)" | each matches section 4 / section 2 wording and keeps hedges |
| PlanviewOne, DynamoDB partly false | PARTLY / FIXED | PlanviewOne: "Project 2030 is the PlanviewOne rebuild"; DynamoDB: "a storage service named as a candidate" | PlanviewOne term says what Project 2030 is, not what PlanviewOne is (non-blocking) |
| f1 missing term KITT (blocking) | FIXED | f1/f2/f4 terms "KITT: the team: lead Elijah Manor, PM Bhavin Patel; ..." | uses "PM", see B4 |
| missing terms f2/f3/f4 (Org Structure, Mutation Store, S1, S1-C, C2, story pages, stretch, Ledger, Enrichment, PortfolioIntelligence, ADR-0021) | FIXED (added) | terms lists f2-f4 | but several carry a false "Not stated", see B2 table below |
| f3 sources lists unused L_SL2 | FIXED | f3 sources: `[L_PAGE, L_S1, L_S1C, L_SLK_1021, L_SLK_1028, L_ADR21, L_SLK_DYNAMO, L_PR104]` | |
| f1 sources omit catch-up page | FIXED | f1 sources `[L_ORG, L_ADR21, L_GOV, L_PAGE]` | |
| disagreements side by side (`comparison`) | CHANGED BY RULING | "Shown side by side in Part 3, on the slide ..." | now rows that name a Part 3 slide, all 6 titles exist |
| stale trace rows | PARTLY | trace still has rows with no slide sentence, e.g. `Are 3 & 4 more stretch goals`, and no rows for the "Shown side by side in Part 3" sentences or most terms | non-blocking, B5 |

Round 1 correction by me: round 1 called f1/f4 term "ADR: Not stated" honest after a search for "architecture decision". The page does define it (see B2). Round 1 missed it.

## Part B: round 2 check of every sentence

### B1. Sentences on f1-f4 (SAME = same meaning, ADDED = added/changed meaning, NOSRC = no source)

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| f1 title | SAME | `8. Documents to read first` | question form | OK |
| f1 context "first three, in its own order" | SAME | list order in section 8 | Org Structure, ADR-0021, Governance in PI | OK |
| f1 p1 Org Structure | SAME | `who is on KITT and which teams own what (Confluence, PlanviewOne, updated 2026-11-10).` | | OK |
| f1 p2 ADR-0021 | SAME | `the design of the Fact Store (Confluence, status PROPOSED, updated 2026-10-23).` | hedge PROPOSED kept | OK |
| f1 p3 Governance | SAME | `what the Policy Engine is and its first version (updated 2026-10-16).` | | OK |
| f2 p1 no mission | SAME | `No written KITT mission statement found. Searched: Glean review (` | scope now kept | OK |
| f2 p1 "The notes suggest asking Elijah Manor" | ADDED (small) | `Fix: ask Elijah Manor.` is the catch-up page's fix line | "The notes" reads as the Glean review notes | say "The catch-up page suggests asking Elijah Manor". Non-blocking |
| f2 p2 two team lists | SAME | `Josh Bush and Darren Martin not in that column.` / `Stuart Will out.` / members list incl. `Stuart Will` | | OK |
| f2 p3 no definition | SAME | `no definition found on the Confluence pages read` | | OK |
| f2 p3 "The owner is disputed" | SAME | `Unit Of Work Tracker is a Lumen area (lead Oren Tamam). Squire's notes: it sits in the TBD column.` | from the "Disagreements" table | OK |
| f2 p4 "ADR-0030 describes a system that does not exist yet" | ADDED (hedge/speaker dropped) | `SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md: ADR-0030 describes a system that does not exist yet` ; section 9 gap: `Squire's glossary draft ... is unapproved` | the slide states it as plain fact; source is an unapproved Squire draft note. The other side (`a shared HTML guide (10-28) describes a running one with Postgres and an outbox relay to Kafka`) is also missing | write "Squire's draft notes say ADR-0030 describes a system that does not exist yet; a shared HTML guide (10-28) describes a running one". **BLOCKING** |
| f2 p4 "Confluence pages read do not say it is built" | SAME | `Build status unclear. Confluence pages read do not say it is built.` | | OK |
| f2 p4 PR #104 / walkthrough / PR #64 | SAME | `Framework PR #104 merged 2026-11-06 (storage engine) and the 2026-11-04 walkthrough describe the fact reader and write path; PR #64 says it is far from complete.` | | OK |
| f3 p1 first sentence | SAME | `S1 - Policies: one policy, the Outcome Alignment Policy.` / `Bhavin's decision: 2 Hardcoded policies for the slice 1` | the same-day Teams line `just consider there is only one policy` (Bhavin) is missing | add it. Non-blocking |
| f3 p1 Elijah / Bhavin | SAME | `Elijah disputed that checks 3 and 4 were ever in Slice 1; Bhavin: stretch goals.`; `I don't remember 3 or 4 being part of the story` (2-slack-gaps.md) | date 2026-10-28 matches page | OK |
| f3 p2 status | SAME | `IN PROGRESS; story pages NOT STARTED`; `show "NOT STARTED" in their summaries` (5-docs.md); `C2 - Policy Evaluation - Bhavin Patel DONE. Not reconciled.` | | OK |
| f3 p3 data store | SAME | `PostgreSQL data stores; metadata store technology not chosen (DynamoDB a candidate).` / `DynamoDB for the store` / `metadata store on DynamoDB.` | | OK |
| f4 p1 who wrote | SAME | `Whether ADR-0021 and Governance in PI were written by KITT is not stated (authors shown: Daniel Rubinstein and Bhavin Patel).` | | OK |
| f4 p2 no KITT page | SAME | `No Confluence page titled KITT and no KITT team home page found in PSP0, PlanviewOne or PortfolioIntelligence.` | | OK |
| f4 p3 three documents | SAME, with correction | `Not opened in this research`; 5-docs-gaps.md: `getConfluencePage returned 404 Not Found`, `Slice_1_Questions document: not found.`, `slice-1-what-we-need.html: not found in Confluence/Glean/local disk` | 5-docs-gaps.md also says Glean returned `UNKNOWN_ERROR_LINK` for Eric's page; slide gives only the 404 | add "Glean also failed" or leave. Non-blocking |
| f4 p4 pages unread, with later correction | SAME | see Part A | `Ledger SDK/LLD` stays "not shown as read", but 5-docs-gaps.md reads `Ledger - Overview and HLD` and `Ledger - Sequence Diagrams (Draft)` in full; it is not stated whether those are the "Ledger SDK/LLD" pages | add one line: "Ledger Overview and HLD and Ledger Sequence Diagrams were read later; the notes do not say if those are the SDK/LLD pages". Non-blocking (B3) |
| f2-f4 "Shown side by side in Part 3, on the slide ..." (6 rows) | SAME | titles exist in `section_i.py` (script) | rows are 3-4 sentences, 45-65 words, not "short" as requested | shorten each row to the topic, the two sides in one line, and the slide pointer. Non-blocking |

### B2. Terms (words a new hire would look up; "Not stated in the sources" must be true)

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| f1, f4 term "ADR: Not stated in the sources" | FALSE | section 2: `ADR-0021 (ADR = a written design decision; wording mine)` | stated, with "wording mine" | use it, keep "wording mine". **BLOCKING** |
| f1 term "PI: Not stated in the sources" | FALSE | 5-docs.md: `the Policy Engine for Portfolio Intelligence (PI)` | stated | use it. **BLOCKING** |
| f2 term "Lumen: Not stated in the sources" | FALSE | 5-docs.md: `Lumen team: area "Unit Of Work Tracker" (lead Oren Tamam).` | Lumen is stated to be a team on the Org page | use it. **BLOCKING** |
| f2 term "ADR-0030: Not stated in the sources" | FALSE | section 8: `ADR-0030 Capture enrichment at the commit : a related proposal (updated 2026-11-01).`; section 4: `defined in a table on the ADR-0030 page` | stated | use it. **BLOCKING** |
| f3, f4 term "ADR-0021: Not stated in the sources" | FALSE | section 8: `ADR-0021 Fact Store : the design of the Fact Store` | also contradicts f1 point 2 | use it. **BLOCKING** |
| f4 term "Governance in PI: Not stated in the sources" | FALSE | section 8: `what the Policy Engine is and its first version (updated 2026-10-16)` | contradicts f1 point 3 | use it. **BLOCKING** |
| f1 term "Foundation Capabilities: Not stated" | PARTLY FALSE | page section 1: `KITT is one of ten foundation capabilities teams in Project 2030` | says what it groups, not a definition | say "one of ten teams in Project 2030, KITT among them". Non-blocking |
| f3 term "S1-C: Not stated" | PARTLY FALSE | 5-docs.md: `S1-C Evaluate Initiative vs Policy (8863744033)` | title is stated | use the title. Non-blocking |
| f4 term "SDK, LLD, HLD: Not stated" | PARTLY FALSE for SDK | 5-docs-gaps.md: `every team or owner of some domain create SDK, which obfuscate all the complexities` (transcript excerpt) | not a definition; LLD/HLD no source (3-teams-gaps.md: `low-level designs` for LLD) | leave or split SDK from LLD/HLD. Non-blocking |
| "stretch goals: Not stated" | WEAK | 1-squire.md: `checks 3 ... and 4 ... are stretch goals after 1 and 2` | context given, no definition | OK; may add the context. Non-blocking |
| "Glean, MVP, PROPOSED, PSP0, PortfolioIntelligence, Enrichment, story pages, hardcoded: Not stated" | not found false | search of all 11 files and the page: no definition | honest | OK |
| Confluence, PlanviewOne, KITT, Fact Store, Policy Engine, Unit of Work, Slice 1, PostgreSQL, metadata store, DynamoDB, PR, Ledger, Mutation Store, Org Structure, C2 | SAME | match section 4 / section 2 wording | | OK. PlanviewOne term still defines Project 2030, not PlanviewOne itself (non-blocking) |
| Words used with no term | MISSING | section 3: `PM: Bhavin Patel (product manager ...)`; `Tenant: one customer in one environment.` | "PM" in the KITT term (f1, f2, f4); "tenant" in the metadata store term (f3); "TBD column" (f2 p3); "fact reader and write path" (f2 p4; section 4 `Fact Reader / Fact Writer: the read door and write door to the Fact Store.`) | write "product manager"; add Tenant, TBD ("to be decided", no source: mark "Not stated"), Fact Reader. Non-blocking |

### B3-B6 other findings (all non-blocking)

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| B3 f4 p4 Ledger | see B1 | | | one added line |
| B4 "PM" | see B2 | | | |
| B5 trace gaps | non-blocking | trace row `f3: Bhavin decided on 2 hardcoded policies on 2026-10-21` quotes `2 Hardcoded policies for the slice 1` | quote lacks "decision" (`Bhavin's decision:` is in section 6); no rows for the six "Shown side by side in Part 3" sentences or for most terms | add rows; drop `Are 3 & 4 more stretch goals` row (no slide sentence) |
| B6 gaps not on a frame slide | note | section 9: `Teams: no transcripts for Weekly PM & KITT on 10-14, 10-28, 11-04 ...`; `Slack: threads were not opened ...` | dropped from f3 (Part 2) | allowed by "3+ points"; if wanted, add as a point |

## Check 4: slide rules

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Question titles | pass | f1-f4 end "?" | | |
| Opening line 1-3 sentences ending "(summary)" | pass | f1 2, f2 2, f3 2, f4 2 sentences | each ends "(summary)" | |
| 3+ points | pass | f1 3, f2 4, f3 3, f4 4 | | |
| Every link a point uses is in `sources` | pass | f1-f4 (checked by hand and by check_part) | | |
| f1 = first three of section 8 in order | pass | Org Structure, ADR-0021, Governance in PI | | |
| f2-f4 = Part 1 / 2 / 3 | pass | `where` fields "Part 1/2/3 · What is still unknown" | f3 shows 3 of the section 9 items for Part 2; f4 4 for Part 3 | |
| Disagreement rows name Part 3 slides that exist | pass | script: 6 of 6 titles found once in `section_i.py` | | |

## Check 5: writer's command

Run exactly as given (S substituted, cwd /tmp). Last line of output: `ok`

(It checks shape, trace presence and fit, not meaning; it passes while six false "Not stated in the sources" terms remain.)

## What I tried to break

- Compared all 57 trace quotes against their files by script (0 misses), then judged meaning by hand.
- Re-tested every "Not stated in the sources" term by script across all 11 files and the page: six false (ADR, PI, Lumen, ADR-0030, ADR-0021, Governance in PI), three partly false; also found that round 1 missed ADR (the page says `ADR = a written design decision; wording mine`).
- Re-tested the f4 "unread" list against 5-docs-gaps.md: ADR-0019, 0020, 0002 and Enrichment HLD are read; ADR-0033 and ADR-0034 have 0 hits in the gaps files; Ledger pages are read in full but under titles that may or may not be the "SDK/LLD" pages.
- Looked for dropped hedges: found "draft/unapproved" lost on the ADR-0030 sentence (f2 p4); "pages read", "in the Glean review notes", "a candidate", "summaries", "(a summary)" are kept.
- Checked speakers and dates: Elijah 2026-10-28 and Bhavin 2026-10-21 match the page; Slack link ids match section 9 (p1792601770379909, p1793202062471419, p1793024455647619); epoch check of the 10-28 messages = 2026-10-28 UTC.
- Checked that every named Part 3 slide title exists word for word.
- Checked that f1 and the term lists agree (found f1 point 2 and 3 describe ADR-0021 and Governance in PI while f3/f4 terms say "Not stated").

## Result

FAIL. Blocking: 2 groups. (1) False "Not stated in the sources" terms: ADR (f1, f4), PI (f1), Lumen (f2), ADR-0030 (f2), ADR-0021 (f3, f4), Governance in PI (f4); 7 terms in 9 places. (2) f2 p4 "ADR-0030 describes a system that does not exist yet" states an unapproved Squire draft note as fact and drops the other side. Round 1: the six blocking groups are fixed in substance, but the false-term group has new instances (above); 2 round 1 items are partly fixed (f2 p4 other side, stale trace rows). Non-blocking: about 14.

## Not done

- "Nothing dropped" check (skipped by instruction).
- I did not open live Confluence, Slack or GitHub pages; verdicts rest on the local report and section files.
- I did not read every line of the 11 section files; I read the parts named above and searched all 11 by script for each claim and term. ADR-0033, ADR-0034 and "Enrichment LLD" gave 0 hits in the gaps files, which supports "not shown as read" but does not prove they were never read.
