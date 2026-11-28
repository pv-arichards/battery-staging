# Check: Squire glossary and scope draft (2026-11-04)

File checked: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/2026-11-04-glossary-and-scope-draft.md
Checker: Sonnet helper, adversarial, read-only (Glean read_document and search only; no Glean write tools, no git writes).
How: opened each cited page with Glean read_document (full text) where the URL was reachable; otherwise used Glean search excerpts and said so.

## VERDICT: FAIL (6 WRONG items, 1 overstated claim; all fixable)

## A. Glossary rows (12 sampled: Part 1 rows 1, 3, 5, 14, 40; Part 2 rows 54, 58, 61, 64, 70, 76, 80)

| Row | Result | Detail |
|---|---|---|
| 1 PS-P0 | CONFIRMED | G1 (Erik Peterson, 2026-10-07): "historical name for the initiative..." G2 (Wendy Willard, 2026-06-16): "the name for this initiative and team". Both opened in full. |
| 3 First Major Release | CONFIRMED | Matches G1 and G2 wording. |
| 5 POC | CONFIRMED | "Proof of life", single workflow, "prove the structure is sound and buildable" in both. |
| 14 Governed recovery | CONFIRMED | G1 "Ontology terms" text matches. |
| 40 Decision (Change Decision) | CONFIRMED | "the only writer. A signed, scoped, atomic changeset." |
| 54 Data Fabric | CONFIRMED (partly) | "Glossary - Data Fabric & BT Anvi Analysis", updated 2026-03-27, no owner shown, ends "Generated March 2026": says "Planview's unified data platform (Snowflake + Timbr). Read-only." The second source (Planview Data Foundation, 2026-10-20) was not opened. |
| 58 PVRN | CONFIRMED | DF glossary says "URN-style unique entity identifier". ADR-0033 (updated 2026-11-04) says "The naming concept of the DF estate... mapped to the service fabric identity" and "PVRN is mapped, not replaced". Note: ADR-0033 status is Proposed (draft does not say). |
| 61 Fact Store | WRONG (half) | ADR-0030 (updated 2026-11-01) does say "A system that holds state. It emits a change record when it commits." CONFIRMED. But the page writing-facts.html (Slack file, 2026-10-26) says writing uses IFactClient (or IFactWriter) and reading uses `facts.GetAsync/ListAsync/GetHistoryAsync` on the same client. The string "IFactReader" does not appear in it. Draft's "read with IFactReader" is not in the source. Also ADR-0030 says the system "does not exist yet", worth flagging. |
| 64 Unit of Work Tracker | CONFIRMED | Gateway - API and MCP (Daniel Rubinstein transcript, updated 2026-10-14): "unit of work tracker was created only for mutation store, but ... is not specific for that capability." Slides (2026-09-28) match the Begin Tx / Commit / Abort(eventId) flow. |
| 70 Policy Engine | CONFIRMED | "The Policy Engine evaluates information against customer-defined policies"; "first MVP should warn and recommend. It should not automatically block" (Governance in PI, Bhavin Patel, 2026-10-16). |
| 76 Ledger (architecture) | WRONG (small) | Ledger HLD (Cerebro Team, Draft, updated 2026-11-04) says "1.2 Phase 1 scope... store them in an S3 bucket... loading into Snowflake is deferred". Draft says "in phase 0". Source says phase 1. Rest (append-only, S3, Cerebro, Draft) is right. |
| 80 Tenant | CONFIRMED | ADR-0033: "The unit of isolation, offboarding and erasure". |

Other Part 1 and Part 2 rows spot-read while checking: rows 60 (Fact), 62, 63, 65, 66, 67, 71, 77, 78, 81 to 83 are supported by the PI_Architecture_Overview slides (2026-09-28, Aaron Luther) and the Aaron Luther architecture transcript (2026-11-01). Row 60's "not data coming from the underlying estate" matches the transcript. Part 1 "10 in both pages" is correct (G2 has 10 program terms).

Further WRONG found outside the 12:
- Row 75 (Consistency Orchestrator "does not itself read or write Facts"): the slides (slide 22 and 30) and the Gateway note both list Fact Writer and Fact Reader as parts of the Consistency Orchestrator. Only a sentence in the Gateway note says it "isn't reading or writing Facts". Contradicted by the slides; mark WRONG or conflicting.

## B. AI-written page dependency

- "Executive summary of scope and responsibilities of Planview Gateway" (SharePoint, owner Chaitanya N, updated 2026-10-07) reads as an AI-synthesized note: it states it "synthesizes... Crystalline project2030 knowledge base engrams", uses second person ("the team you're on", "your Slice 1"), has Obsidian wikilinks and "an earlier version of this note assumed". I cannot prove who wrote it, but it is the kind that needs the AI label.
- Rows resting only on that page (no slide or human page found in what I opened): 69 (Policy Governance), 72 (Gateway composition), 73 (Ontology Router), 75 (Consistency Orchestrator, and see WRONG above), 79 (Estate).
- Draft's Totals line "none of the numbered rows rely on an AI page alone" is therefore WRONG. Fix: mark those rows "(AI note)" or re-source from the slides.

## C. Part 3 team scope (all four sentences)

1. CONFIRMED. Slack thread by Ryan Niemeyer, #p1-pd-pm-all (private), 2026-10-30 13:39: "Our team (KITT) is building the fact (mutation) store and policy functionality... pushing hard to get something end to end (UI -> API -> backend)... unblock a path for others." Slack's own page could not be opened; Glean returned indexed text only ("Document not found in store"), which matches. "for other teams" is a light paraphrase of "for others".
2. CONFIRMED. Org Structure page (Barak Cohen, updated 2026-11-04T13:23): KITT column: Lead Elijah Manor; Area Governance, Rules & Policy, Mutation Store. Full-page read gave a flattened table (no Elijah Manor in the flat text), but a Glean search returned the structured table with the rows aligned: Team Name, Lead, PM, Area. (Authorization sits in the Keystone column, not KITT's.)
3. CONFIRMED (excerpt only). TechnicalRoadmap (Barak Cohen, updated 2026-11-03): KITT M Facts Mutation Store 3; L Workflow Rule Engine 4; XL Business Rule Engine 7; L Business Rules / Workflow Rules / Policy 4; L Write Back - Policy 4. T-size thresholds S1, M3, L4, XL6 match. The excerpt is truncated, so "these items" may not be KITT's full list. The sheet itself was not opened (draft already says so).
4. WRONG (overstated). Source is one page in Oleksii Mohylin's personal space, updated 2026-11-04T21:56. It lists KITT for: initial flow (Policy governance), writing and reading insights (Fact Store/Fact Writer), reading outcomes, reading initiatives, reading policy violations, streaming events for insights lifecycle, subscribing to PolicyViolationCreated. Problems: (a) "Other teams currently list" is one author's page for the Insights Engine, not several teams; (b) the page has KITT reading outcomes and initiatives, not "writing and reading ... outcomes and initiatives" (writing is only for insights). Fix: "One Insights Engine dependency page (Oleksii Mohylin) lists KITT for ...", and say reading only for outcomes and initiatives.

Caveat paragraph in draft: CONFIRMED that the T-size thresholds are S1/M3/L4/XL6 (read in the search excerpt; export not jumbled in the excerpt I saw).

## D. Conflicts (6)

1. Ledger. CONFIRMED. G1 quote exact. Ledger HLD (2026-11-04) is downstream recording to S3. The AI chat "Team Briefing automation cadence" (owner Andre Richardson, updated 2026-10-26) says: "Fact Store is the authoritative write-side concept; Ledger is downstream append-only recording." Correctly labelled AI.
2. Unit of Work Tracker owner. CONFIRMED. Org page lists "Unit Of Work Tracker" in the TBD column (lead Oren Tamam). TechnicalRoadmap excerpt: "MLRS, M, Unit of Work Tracker". Team Briefing chat (AI): "Mutation Store team owns ... Unit of Work Tracker". K.I.T.T. terminology gaps chat (AI, updated 2026-10-22): another team is taking over Unit of Work. Jackson's chat https://app.glean.com/chat/616d2e506c92497fb4e9bcfdb8387454 (AI) contains: "Which team takes Unit of Work (Andre: "I don't know")". Its date was not shown in what I read, so "2026-11-04" is unchecked.
3. "Mutation Store" versus "Fact Store". WRONG in detail. The K.I.T.T. terminology chat (AI) says "Mutation Store, now increasingly called the Fact Store" and "'Fact Store' is the newer name". It does not quote an Oct 8 Slack message "now called 'fact store'"; the string "Oct 8" is not in that chat. Fix: drop the Oct 8 quote; say the AI chat asserts the rename with no cited message.
4. Roadmap wording. CONFIRMED (G2 "evolving, living product plan"; G1 "changing product plan").
5. POC wording. CONFIRMED (G2 "not to be valuable to a customer"; G1 "not to serve a customer").
6. "See also" lines. CONFIRMED. G2's MVP entry lists "Roadmap, First Major Release, MVP"; G1's lists "Roadmap, First Major Release, POC". (Also G2's POC entry says "MVP", which is normal.)

## E. "No source yet" list: terms a quick Glean search DOES define

- 1 Onetology: WRONG. ADR-0034 (Daniel Rubinstein, 2026-11-03, Proposed): "Service Fabric has one unified ontology for the whole platform. We call it the Onetology." The PI_Architecture_Overview slide notes say: "'Onetology' means one entity model." Draft said no definition found.
- 2 WRE: WRONG. ADR-0020 (Daniel Rubinstein, updated 2026-10-23) is titled "Adopt a Workflow Rule Engine for PlanviewOne, Riding Over ADR-0019's Business Rule Engine". WRE = Workflow Rule Engine, a sourced fact, not an inference.
- 4 Dovetail: WRONG. SharePoint page "Dovetail - Dovetail" (updated 2025-10-07): "Dovetail is a front end component integration infrastructure. It allows applications, written in React using Typescript, to be quickly and easily embedded into other Planview applications."
- 8 Orleans, grain: WRONG. Slide notes: "capabilities run on Orleans virtual actors (grains). A grain is keyed by a dimension"; Metaverse Executive Summary (Daniel Rubinstein, 2026-06-19) describes Orleans as a low-level framework wrapped by Metaverse. "Outbox relay" not searched.
- 9 PVDS: WRONG. Confluence "ExtJS to React Migration" (2026-08-20): "React + PVDS (Planview Design System)".
- 3 Portfolios: partly defined. The Dovetail-unrelated sources I read call it a product among "portfolio management tools (Portfolios, AdaptiveWork, ...)" (Gateway note, AI) and Darren Martin's page says "Portfolios remains the system of record for the Projects and funding data". No standalone plain definition; draft's statement holds loosely.
- 5 MRLS / MLRS: CONFIRMED still undefined. Appears as "[MRLS] Event Streams" (dependency page) and "MLRS" rows (Service Bus Queues, Unit of Work Tracker, Events Stream Infra, Distributed Cache) on the roadmap. No expansion.
- 6 Nebula/Hennig, Scotty and 7 "write pass", "estate rule": not re-searched in depth. Note ADR-0021 defines "Write pass - the single per-tenant serialised commit pass through the substrate on the group's primary node" (ADR-0021, updated 2026-10-23), so item 7 "write pass" is also defined. Mark WRONG for "write pass".

## F. Other checks

- Private content: nothing found beyond work names, which are allowed in sq-private. No passwords, keys or personal data seen.
- Dates: G1 2026-10-07, G2 2026-06-16, Org page 2026-11-04, Slack 2026-10-30, roadmap 2026-11-03, Ledger HLD 2026-11-04, ADR-0030 2026-11-01, ADR-0033 2026-11-04, Governance in PI 2026-10-16, slides 2026-09-28, Aaron Luther transcript 2026-11-01: all match Glean updateTime. Draft's own caveat (date is Glean update time) is right.
- Several cited ADRs (0019, 0020, 0021, 0030, 0033, 0034) are marked PROPOSED, not accepted. The draft calls their text "definitions"; Jackson should know they are proposals. (Observed in ADR-0021/0019/0020/0033/0034 headers.)
- Not opened: Planview Data Foundation (Data Fabric) 2026-10-20 (row 54), Slack channel team-kitt, ADR-0021 in full.

## WRONG list (fix before showing Jackson)

1. Row 61: "read with IFactReader" is not in the source.
2. Row 76: "phase 0" should be phase 1.
3. Row 75: contradicted by slides (Fact Writer/Reader sit inside the Consistency Orchestrator).
4. Part 3 sentence 4: one page, not "other teams"; outcomes and initiatives are read-only.
5. Conflict 3: no Oct 8 Slack quote exists in the cited chat.
6. No-source items 1 (Onetology), 2 (WRE), 4 (Dovetail), 7 (write pass), 8 (Orleans/grain), 9 (PVDS) are defined by company pages.
7. Totals line "none rely on an AI page alone" is false for rows 69, 72, 73, 75, 79.

## CANNOT OPEN

- Slack message (Part 3, sentence 1) in Slack itself: only Glean's indexed text. Matches the draft.
- TechnicalRoadmap spreadsheet in full (excerpt only).
- Planview Data Foundation (Data Fabric) page for row 54.
- Date of Jackson's Glean chat in Conflict 2.

---

# Recheck (revision 2), 2026-11-04

Checker: Sonnet helper, adversarial, read-only (Glean read_document and search only; no git writes). Only change: this appended section.
Method: re-opened sources with Glean. Opened in full: PI_Architecture_Overview slides (30 slides + notes), ADR-0030, Ledger HLD, ADR-0021, Insights Engine dependency page (Oleksii Mohylin). Seen as search text only: Org page, TechnicalRoadmap, Dovetail, ExtJS to React, Metaverse, Darren Martin page, Slack threads, what-we-have.html, writing-facts.html, ADR-0034 header, Glean AI chats/artifacts.

## VERDICT: FAIL (2 WRONG, both small; all 7 earlier WRONG items are fixed)

## 1. Earlier WRONG items

| Earlier item | Result |
|---|---|
| Row 61 "IFactReader" not in writing-facts.html | CONFIRMED FIXED. Draft now says writing-facts.html uses IFactClient (or IFactWriter) and reads with the same client; the string IFactReader is attributed to what-we-have.html, where it does appear (policy-server retriever "reads through IFactReader"; Sdk project lists IFactReader, IFactWriter, IFactClient). |
| Row 76 phase 0 vs 1 | CONFIRMED FIXED. Ledger HLD 1.2 "Phase 1 scope ... S3 is a temporary store; loading into Snowflake is deferred". (Older "Before S3" draft says phase 0; the HLD is newer.) |
| Row 75 Consistency Orchestrator | CONFIRMED FIXED. Slides: "owns the write handoff (Fact Writer) and holds reads until a unit of work has settled (Unit of Work Tracker, Fact Reader)"; table: "Fact Writer, Unit of Work Tracker, Fact Reader: open, track, hold reads until consistent". |
| Part 3 sentence 4 | CONFIRMED FIXED. Page lists KITT for: initial flow (Policy governance); writing and reading insights; reading outcomes (Aurora Outcome domain & SDK also listed); reading initiatives; reading policy violations; streaming events (MRLS Event Streams also); subscribing to PolicyViolationCreated (Policy governance, MRLS also). Outcomes/initiatives read-only; "one page" wording correct; owner Oleksii Mohylin, updated 2026-11-04T21:56. |
| Conflict 3 Oct 8 quote | CONFIRMED FIXED. Slack #team-kitt, Elijah Manor, 2026-10-08 (message p1791482256839949): "there is 1 channel for mutation store (now called "fact store") called 2030-face-store-arch ...". Oct 22 thread: Josh Bush "also, we're calling it the fact store"; Elijah "s/mutation store/fact store/ig"; "the ADRs are being updated as well with updated terms". |
| "No source yet" items (Onetology, WRE, Dovetail, write pass, Orleans/grain, PVDS) | CONFIRMED FIXED. Rows 86 to 92 match: ADR-0034 "We call it the Onetology"; slides "'Onetology' means one entity model"; ADR-0020 title; Dovetail page (2025-10-07); ADR-0021 write pass definition (page opened in full; exact text "Governance and business rules (ADR-2/19/20; Nima DSL in the BRE engine) execute here"); slides + Metaverse summary; ExtJS page "PVDS is Planview's forward-looking design system, shared across products". |
| Totals "no row rests only on an AI note" | CONFIRMED FIXED for rows 54 to 94: each cites slides, an ADR, a Confluence page or Slack. Gateway note no longer used. Conflicts 1 and 2 correctly labelled AI. |

## 2. New rows sampled (12 not in first sample, plus Part 3 and Conflicts)

| Row | Result | Detail |
|---|---|---|
| 60 Fact | CONFIRMED | Slide tenet 3 and component table quotes exact. |
| 62 Fact Writer / Fact Reader | WRONG (small) | Draft puts in quotation marks "validate, read, or write facts". Slide 3/4 text: "It validates, reads, or writes facts." Table quote "The only way to write a fact. Tenant-filtered reads through secured views" is exact; "Fact Writer (Mutation Store) runs inside ..." exact. Fix: quote the slide's actual wording. |
| 63 Unit of Work | CONFIRMED | "The unit of work decides what commits together"; "They all commit or none do." |
| 64 UoW Tracker | CONFIRMED | Slide notes steps 7 to 9 match; Daniel Rubinstein quote carried from receipt 1. |
| 65 Dimension | CONFIRMED | Exact, including "as Daniel defined it on Sept 22". |
| 66 Write Path | CONFIRMED | Table quote exact; slide 29 lists "Write Path unit of work and Commit/Abort event" under Mutation Store; "commits to Postgres atomically" in notes. |
| 67 Governed Mutator | CONFIRMED | Slide 6 notes. |
| 68 Service Fabric | CONFIRMED | |
| 69 Policy Governance | CONFIRMED | "Evaluates policies and writes violations"; "Compiles policy facts into evaluable checks and runs them"; "read-side capability with its own read model". |
| 71 BRE | CONFIRMED | |
| 74 Enrichment | CONFIRMED | |
| 77 CQRS, 78 Capability vs component | CONFIRMED | Quotes exact. |
| 82, 83 | CONFIRMED | "Policy violations into suggested actions for the customer (LLM)"; "Unstructured data into proposed facts and onetology extensions (LLM)". |
| 85 Teams | CONFIRMED (search text) | KITT: lead Elijah Manor, PM Bhavin Patel, areas Governance / Rules & Policy / Mutation Store; TBD column lead Oren Tamam, area Unit Of Work Tracker. |
| 87 WRE | CONFIRMED | ADR-0020 title (index list); Darren Martin page (2026-09-02) quotes exact. That page says it describes a "proposed 2030 governance use case", not a current feature. |
| 89 Orleans | CONFIRMED | Slide notes; Metaverse (2026-06-19). |
| 93 Portfolios | CONFIRMED | |
| 94 Nebula/Hennig | CONFIRMED | Roadmap Team column; slide 19 notes "Chris Hennig's team (the PI team) ... Nothing is set in stone. Confirm before presenting." |
| 61 Fact Store | PARTLY WRONG | All quotes verified (ADR-0030 "A system that holds state..."; "does not exist yet"; ADR-0021 title; Slack quote; both HTML files). Problem is the label "(proposed, not yet built)": the same row cites what-we-have.html (Ryan Niemeyer, 2026-10-28), which describes a running fact store process (write grain, Postgres primary, outbox relay to Kafka) and writing-facts.html (Shawn Lacroix, 2026-10-26) with working SDK calls. The draft never states this conflict. Fix: say ADR-0030/ADR-0021 are proposals and ADR-0030 says the system does not exist yet, while two Slack-posted team code guides (2026-10-26, 2026-10-28) describe it as existing code; list as a Conflict or "status unclear". |
| 90 Outbox | PARTLY WRONG | Quotes exact (ADR-0030 Outbox/Relay; what-we-have "The outbox relay publishes events to Kafka"). Same status problem as row 61: label says not built, second cited source describes it as built. |

Authorship note (not WRONG, open): the two HTML guides (writing-facts.html, what-we-have.html) are Slack file posts; I cannot show who or what wrote them. Fix: ask Jackson or Ryan/Shawn, or mark "(authorship unknown)".

## 3. Part 3 (4 sentences)

1. NOT RE-OPENED. Ryan Niemeyer 2026-10-30 message did not come back in my searches; first receipt confirmed it. Status: carried, not rechecked. Fix: re-search with channel p1-pd-pm-all before final.
2. CONFIRMED (Org page search text, 2026-11-04T13:23).
3. CONFIRMED (roadmap search excerpt, 2026-11-03): KITT Facts Mutation Store M 3; Workflow Rule Engine L 4; Business Rule Engine XL 7; Business Rules / Workflow Rules / Policy L 4; Write Back - Policy L 4; thresholds S1 M3 L4 XL6. Draft's own "may have more items" caveat is right (excerpt has "..." gaps). One detail: "Facts Mutation Store" is listed under both "The Slice" heading and KITT; fine.
4. CONFIRMED (see section 1).

## 4. Conflicts (6)

1. CONFIRMED. G1 quote carried from receipt 1. "Team Briefing Workflow Handoff" (Glean artifact, 2026-10-26, flagged AI-generated): "Fact Store and Ledger are distinct complementary components." Ledger HLD and slides match as described. Draft's remark that the sources do not settle how "Plan is a fold of the Ledger" fits is an inference but is not presented as fact.
2. CONFIRMED. Org TBD column; slide 29 Mutation Store; Slack #team-kitt 2026-10-21: Shawn Lacroix "Part of mutation store* is going to someone else"; Elijah Manor "A team is coming over to take the Unit of Work". Glean agent run "KITT Engineering Investigator" (created 2026-10-29, updated 2026-11-04T15:41, AI): lists "Which team takes Unit of Work (Andre: "I don't know")" with reference "V:94" (no date shown). Draft correctly says date of the answer not shown.
3. CONFIRMED (see section 1).
4, 5, 6. CONFIRMED by receipt 1 (G1 and G2 text); not reopened this round.

## 5. Other checks

- Dates: Dovetail 2025-10-07, ExtJS 2026-08-20, Metaverse 2026-06-19, Darren 2026-09-02, ADR-0034 2026-11-03, ADR-0021 2026-10-23, ADR-0020 2026-10-23 (from index; not shown on its own page), what-we-have 2026-10-28, writing-facts 2026-10-26: match Glean updateTime.
- "Proposed things described as built": rows 61 and 90 above. All other ADR-derived rows carry the (proposed) label; ADR-0034, 0033, 0020, 0021 status PROPOSED confirmed in the ADR index.
- Not rechecked: ADR-0033 exact quotes in rows 58, 79, 80 (opened by checker 1; ADR-0033 text shows "ADR-0023 (ACCEPTED)"), G1/G2 rows 1 to 53 beyond what receipt 1 confirmed, Planview Data Foundation page (row 54 second source), ADR-0023.
- Row 94: roadmap lists Aurora, not only Nebula/Hennig, on Onetology mapping; draft's wording ("A team name in the Team column") is correct.

## WRONG list (revision 2)

1. Row 62: quoted words "validate, read, or write facts" differ from the slide ("It validates, reads, or writes facts").
2. Rows 61 and 90: labelled "(proposed, not yet built)" while their own cited team guides (what-we-have.html, writing-facts.html) describe the fact store and outbox relay as existing; conflict not disclosed.

## CANNOT OPEN / not rechecked

- Part 3 sentence 1 Slack message (not returned by my searches this round).
- Slack pages themselves (only Glean text).
- Planview Data Foundation page, ADR-0023.
