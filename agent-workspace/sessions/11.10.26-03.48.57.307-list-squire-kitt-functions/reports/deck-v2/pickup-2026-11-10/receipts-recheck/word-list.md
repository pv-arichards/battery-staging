Blocking: 0 still there, 6 gone, 0 changed but not fixed, 0 cannot tell. Non-blocking: 14 still there, 11 gone, 1 changed but not fixed, 0 cannot tell.

# Recheck of the word-list receipt (checks/check-kitt-deck-v2-glossary-2026-11-10.md), done 2026-11-10

Read-only. Nothing was edited, moved or deleted; build.py and tests were not run.

## What was opened, and how slide numbers were matched

- Receipt: read in full (verdict FAIL; 6 blocking entries; non-blocking notes in the table and in "Check 4 setup").
- Word list: parts/glossary.py, read in full. It holds 64 keys now; the receipt checked 76. The 12 keys that are gone: adr, adr-0021, adr-0030, enrichment, evaluation, hard-coded, hardcoded, pi, portfolio intelligence / 2030, ps-p0, psp0, walkthrough (script: receipt's 76 key names minus today's keys; today's keys add nothing new). The file's first line now says "wrong-sense keys removed after that check."
- Deck: kitt-catch-up-slides.html (built Nov 10 07:56:43; glossary.py last saved 07:43:32, so the deck is newer than the word list). A script (python3) split it into 78 slide blocks and read each `<aside class="words">` panel. Panel text below is exactly what that script printed.
- The receipt's "S" numbers are 0-based positions in the deck. Position 0 = s0-1, 9 = s1-7, 10 = s1-8, 11 = s1-9, 18 = s1-16, 32 = s2-3, 41 = s2-12, 51 = s2-22, 56 = s2-27, 73 = s3-14, 77 = s3-18. Check that the numbering still matches: slide s1-7 still has the sentence the receipt quotes for S9 ("In the 2026-11-04 walkthrough: facts are registered by type (for example policy)...").
- Pictures: I opened one (10-s1-7.png). Its panel entries match the HTML panel for s1-7 in the same order. The other pictures were not opened (see Not done).
- Source page: kitt-catch-up.html, text pulled out of the HTML by script and searched by script. Quotes below from it are exact strings found in that text (spacing around links tidied by the text pull-out).
- Important: the panel is not made from the word list alone. build.py (read, not run) first swaps a few words for fixed texts (a table called CANON, with planviewone, mutation store, poc, enrichment, fact store and others), then fills "Not stated" entries from the word list. So a word can lose its word-list text without the word-list entry being deleted. Where that happened I say so.

## BLOCKING items (6)

### B1. walkthrough (S9, slide s1-7): GONE
- Receipt: "walkthrough | BLOCKING (WRONG sense, S9)". Problem: the word list gave the 2026-10-21 design-team meeting, but S9 means the 2026-11-04 Fact Reader meeting.
- Word list today: no key "walkthrough". Only "design walkthrough" (meaning: "a Teams meeting (2026-10-21) where the design team showed the policy screens for the first slice").
- Panel today, s1-7: dt "dependency rows, walkthrough, commit, TBD, Teams transcript" / dd "Not stated in the sources". "design walkthrough" shows only on s1-8 and s1-9 (the 2026-10-21 meeting), which the receipt called right.
- Source words: "In the 2026-11-04 walkthrough: facts are registered by type (for example policy), which creates the database tables" and "2026-10-21 Policy Mgmt. – UI Walkthrough with Design Team". The bare word is used for two different meetings, so no single meaning fits; "Not stated" does not give the wrong meeting.
- Side note (new, not in the receipt): the source page does use the word "walkthrough" and describes the 2026-11-04 one ("Fact reader contract walkthrough with the enrichment team"), so "Not stated in the sources" on s1-7 says the meaning is not given, not that the source lacks the word. The 2026-11-04 meaning could be added from the source page.

### B2. hardcoded, hard-coded (S41, slide s2-12): GONE
- Receipt: "hardcoded, hard-coded | BLOCKING (ADDED, contradicts S41)". Problem: the word list stated a meaning ("fixed in the system ahead of time") on a slide whose own line says the meaning is not stated.
- Word list today: no key "hardcoded" and no key "hard-coded".
- Panel today, s2-12: dt "Figma, comps, evaluations, states, UI, hard-coded" / dd "Not stated in the sources". Slide text: "(what hard-coded means is not stated in the sources)". Panel and slide now agree. Other slides (s2-4, s2-11, s2-30 "hardcoded") also say "Not stated in the sources"; s3-8 says "Not stated in the sources; the plain line on this slide, "built into the code", is our plain retelling".
- Source words: "Right, because it's hard-coded, there's no way to create a new one. (Elijah Manor)" and "2 Hardcoded policies for the slice 1" - neither defines the word.

### B3. evaluation (alias of policy evaluation) (S11, slide s1-9): GONE
- Receipt: "evaluation (alias of policy evaluation) | BLOCKING (WRONG sense, S11)". Problem: the alias gave the Policy Eval architecture part on a slide that uses "evaluation" for the activity and for the story pages.
- Word list today: no key "evaluation". "policy evaluation" remains (meaning: "Policy Governance's Policy Eval part turns policy facts into checks that can be run, and runs them").
- Panel today, s1-9: dt "in-scope, story pages, policy object, evaluation, predefined, version tab, filters, screens (UI)" / dd "Not stated in the sources".
- Source words: "15 story pages (B3-1 to B3-6 policy object; C2-1 to C2-9 evaluation)" and "as soon as the evaluation result displays, slice one stop". Used as the activity/result, not as the architecture part.

### B4. pi (S51 slide s2-22, S56 slide s2-27): GONE
- Receipt: "pi | BLOCKING (unsourced sense, S51, S56)". Problem: the folder name "projects/PI" was split at "/" and the bare word "PI" got the Portfolio Intelligence meaning.
- Word list today: no key "pi".
- Panels today: s2-22 dt "merged, created, open, API, UI, data model, scaffolding, feat(PI), default branch, projects/PI, Outcome Tracking, grid, toolbar, filter" / dd "Not stated in the sources". s2-27 dt "back end, front end, ps-p0, pv-platforma, projects/PI" / dd "Not stated in the sources". The folder name is no longer given a meaning.
- Source words: "4 commits touch projects/PI in dovetail" and "dovetail #10444 feat(PI): initial policy api and ui scaffolding with policy grid" - the page does not say what PI in a folder name means.
- Note: "PI" still has its own entry as "Portfolio Intelligence" on s0-3, s1-20, s1-23, s3-3 (from the slide data, not the word list). Those are outside the receipt's S51/S56 items and I did not check how those slides use the word (see Not done).

### B5. ps-p0, psp0 (S56 slide s2-27, S73 slide s3-14, S77 slide s3-18): GONE
- Receipt: "ps-p0, psp0 | BLOCKING (sense not shown, S56, S73, S77)". Problem: the word list gave only the initiative-name sense, while the slides use it as a code-folder owner and as a Confluence space.
- Word list today: no key "ps-p0" and no key "psp0".
- Panels today: s2-27 dt "back end, front end, ps-p0, pv-platforma, projects/PI" / dd "Not stated in the sources". s3-14 dt "Glean, PSP0, #team-kitt, Matrix overview deck, mission statement" / dd "Not stated in the sources". s3-18 dt "PSP0" / dd "Not stated in the sources".
- Source words: "ps-p0/Planview.Framework (back end), ps-p0/Planview.Capabilities (back end), ps-p0/policy-playground (front end)" and "No Confluence page titled KITT and no KITT team home page found in PSP0, PlanviewOne or PortfolioIntelligence." Neither says what the name stands for. (The glossary draft file does say: "G2 = Confluence "Glossary", space PS-P0" - that is a draft, not the source page.)

### B6. enrichment (S18 slide s1-16, S9 slide s1-7, S36 slide s2-7, S64 slide s3-5): GONE
- Receipt: "enrichment | BLOCKING (contested on S18; team vs part on S9, S36, S64)". Problem: the word list called it settled as "a Gateway part", while the slides say two notes disagree (S18) or mean the team (S9, S36, S64).
- Word list today: no key "enrichment".
- Panels today: s1-16 dt "Enrichment" / dd "Not stated in the sources (where it fits is open)"; s1-7 dt "enrichment" same text; s2-7 dt "enrichment" same text; s3-5 dt "enrichment / interface / database" / dd "Not stated in the sources". Also s2-14, s2-15, s2-17, s3-4, s3-18 carry the same "(where it fits is open)" text. (build.py's CANON table holds that text.)
- Source words: "Arrow (Ingestion, Arrow Flight; Enrichment): in the read flow, enrichment sits beside the Fact Reader." and "Josh and Shawn walked the enrichment team through the fact reader." The page itself never says what Enrichment is. Slide s1-16 states "Two notes differ."

## NON-BLOCKING items (26 counted; 1 more row had no fix asked)

Verdicts: GONE means the problem no longer shows in the deck. Where the word-list entry itself is unchanged but the deck no longer shows it, I say so.

| # | Item (receipt words) | Slides named | Today | Verdict |
|---|---|---|---|---|
| N1 | "adr / OK (dead key)" ... "Non-blocking: delete or leave." | none shown | No key "adr" in glossary.py. | GONE |
| N2 | "adr-0021 / OK (dead key)" | none shown | No key in glossary.py. | GONE |
| N3 | "adr-0030 / OK (dead key)" | none shown | No key in glossary.py. | GONE |
| N4 | "portfolio intelligence / 2030 / OK (dead key) ... can never display" | none | No such key in glossary.py. | GONE |
| N5 | "Two keys on one slide give the same text twice: `registered by type` + `database tables` (slide 9)" and table fix "Non-blocking: merge." | S9 = s1-7 | One entry: dt "registered by type, database tables" / dd "each kind of fact (for example, policy) is registered by its type, and registering it creates the database tables (research note, section 3 (Teams))". build.py now merges words that share a meaning into one line. | GONE |
| N6 | "`noncompliant` + `conditional` + `unknown` (slide 10)" and "Non-blocking: merge into one box." | S10 = s1-8 | One entry: dt "Noncompliant, Conditional, Unknown" / dd "one of the possible results of a policy check (the page lists Pass, Warn, Noncompliant, Conditional, Unknown) (the catch-up page's wording)". | GONE |
| N7 | "policy evaluation / OK (non-blocking note) ... Non-blocking: add "(named C2 on the S1-C page)" or leave." | S38 s2-9, S39 s2-10, S68 s3-9 | s3-9 panel: dt "Policy Evaluation" / dd "Policy Governance's Policy Eval part turns policy facts into checks that can be run, and runs them (draft)". Slide text there: "C2 - Policy Evaluation - Bhavin Patel DONE". No "named C2" note added. | STILL THERE |
| N8 | "arrow flight / OK (ADDED, non-blocking)" - "first slice may bring data in another way" is outside the quoted words; "widen the quote" | s1-16 | Word-list quote still "Arrow Flight is the target transport"; meaning still ends "the first slice may bring data in another way". Panel s1-16 shows it with "(draft)". The draft row does say: "the first slice may bring data in another way." (same row, outside the quote). | STILL THERE |
| N9 | "wre / OK (non-blocking)" - "(proposed)" outside the quote; "widen quote" | S27 s1-25, S28 s1-26 | Word-list entry unchanged (meaning still has "(proposed)"), but no panel shows it now: s1-25 says "defined on the next slide (draft)" and s1-26 says "Workflow Rule Engine (draft)". | GONE (from the deck; entry unchanged in glossary.py, unused) |
| N10 | "capability / OK (non-blocking)" - "the "component" half is in the previous sentence"; "widen quote to include "If it only validates and reads or writes facts, it is a component"". Also "Slide 47 ... may or may not be the same sense" | s1-5, s1-7, s1-22, s1-25, s1-26, s2-15, s2-18 (= S47), s3-4 | Quote today: "If it needs its own read model or has to scale separately from the Gateway, it is a capability." Meaning still adds "(a simpler part that only reads or writes facts is called a component)". Draft row says: "If it only validates and reads or writes facts, it is a component and can be deployed in any capability." - outside the quote. s2-18 panel still gives the meaning "a part of the platform that needs its own read model or has to scale separately from the Gateway..." next to Darren Martin's "we are missing the capability that provides it from the architecture." | STILL THERE |
| N11 | "create-policy / OK" - "past Slice 1" is in the next note line; "widen quote" | S42 s2-13 | Quote still "and a create-policy screen"; meaning "...the design showed it, but it is past Slice 1". The catch-up page itself supports it: "New versions, notify-when-complete and create-policy are past Slice 1." (so the claim is true; the quote still does not cover it). | STILL THERE |
| N12 | "depends on / OK (ADDED, non-blocking)" - general definition from one message; "say "as Aurora uses it:"" | S17 s1-15 | Meaning unchanged: "needs something from another team before it can do its own work; for example the Aurora team says it depends on the fact store and asked when it could read and write (research note, section 2 (Slack))". Quote still "we have a very clear dependency on Fact Store". | STILL THERE |
| N13 | "decision / OK (non-blocking)" - "Not everyday words"; add a plain line | S26 s1-24 | Panel: dt "Decision" / dd "the only writer: a signed, scoped, atomic changeset (draft)". No plain line added. | STILL THERE |
| N14 | "dovetail / OK (ADDED, non-blocking)" - React/TypeScript sentence outside the quote; "widen quote" | s1-26, s2-27, s2-22 | Word-list entry unchanged (quote still "A front end component integration infrastructure."), but not shown from it. s2-27 now shows the whole draft sentence: "...It allows applications, written in React using Typescript, to be quickly and easily embedded into other Planview applications." s1-26: "embeds applications into other Planview applications (draft)". | GONE (from the deck) |
| N15 | "mutation store / OK (non-blocking)" - stated flat; "add "(per a Slack message)"" | S5 s1-3, S21 s1-19 | Word-list entry unchanged and not shown. build.py's table now gives, on s1-3, s2-9, s2-14, s1-27, s3-13, s3-17: "KITT's area name on the org page; Slack: "calling it the fact store"; Confluence does not state a rename". It names Slack. | GONE (from the deck) |
| N16 | "mutation / OK (non-blocking)" - note "in this deck, only the Fact Store sense" | S21 s1-19 | Panel s1-19 unchanged: dt "mutation" / dd "the saved records of data, in the team's wording ("the fact (mutation) store") (catch-up page)". No note. Only s1-19 uses the entry. Source page: "Fact: a saved record of data ( the mutations )." | STILL THERE |
| N17 | "mvp / OK (non-blocking)" - add "(company glossary meaning)" | S2 s0-3, S62 s3-3 | Both panels: dt "MVP" / dd "the first product a customer could use: the first slice useful enough that a Lighthouse customer would want to test and run it in their own environment with their own data (draft)". Slides use it in the page title "Governance in PI: Definition, Policy Engine, and MVP Scope". No added note. | STILL THERE |
| N18 | "poc / OK (non-blocking)" - Elijah's loose use on S41; add "(company glossary meaning; Elijah's use on S41 is not defined)" | S41 s2-12 | Word-list entry unchanged and not shown. Panel s2-12 now: dt "POC" / dd "Squire's glossary draft says "proof of life" (draft); your answer: "probably proof of concept"" (from build.py's table). It no longer states one flat meaning, but it still does not say that Elijah's use ("the earlier POC was from before "our meeting yesterday"") is not defined in the sources. The "your answer" wording is in build.py; I did not find Jackson's original answer text this session (inferred that it is his). Draft row: ""Proof of life." A functional test of the end-to-end architecture...". | CHANGED BUT NOT FIXED (still missing: a line that the source does not define Elijah's use) |
| N19 | "ontology router / OK (ADDED, non-blocking)" | S46 | The words "ontology router" no longer appear anywhere in the deck (script search of every slide's panel and text found nothing). | GONE |
| N20 | "onetology / OK (ADDED, non-blocking)" - "one unified ontology" outside the quote; "widen quote" | s1-26 | Word-list entry unchanged, not shown. Panel s1-26: dt "Onetology" / dd "one entity model (draft)" - only what the quote says. | GONE (from the deck) |
| N21 | "planviewone / OK (non-blocking)" - also a Confluence space; add "(also a Confluence space)" | S73 s3-14 (also s0-3, s1-3, s1-10, s3-3, s3-18) | Panels: dt "PlanviewOne" / dd "the product Project 2030 rebuilds ("the PlanviewOne rebuild", catch-up page)". Slide s3-14 text: "found in PSP0, PlanviewOne or PortfolioIntelligence" - used as a space. Not added. | STILL THERE |
| N22 | "rest module / OK (non-blocking)" - stated as fact; "say "planned:"" | S44 s2-15 | Panel: dt "REST module" / dd "a module each capability exposes that the gateway loads (research note, section 3 (Teams))". Source page: "the plan is a REST module per capability that the gateway loads". | STILL THERE |
| N23 | "forecast cost variance, critical resource over-allocation / OK (non-blocking)" - add "(Bhavin's 10-28 list)" | S35 s2-6, S40 s2-11 | Panels: "check 3 of the four policy checks listed; a stretch goal after checks 1 and 2 (research note, section 1 (Squire))" and the same for check 4. No "10-28 list" note. Source page: "Bhavin: stretch, added after the UI walkthrough, 2026-10-28." | STILL THERE |
| N24 | "topaz / OK (non-blocking)" - "product" is added; say "named as a policy engine in ADR-0008" | S32 s2-3 | Panel s2-3: dt "Topaz" / dd "a product named in ADR-0008 ("Topaz as policy engine"), marked Rejected 2026-07-20 in a search summary (research note, section 5 (Confluence))". Still says "a product". Research note: "ADR-0008 (Topaz as policy engine) marked "Rejected - 2026-07-20" in search summary" (the word "product" is not there). The source page does not mention Topaz (script search). | STILL THERE |
| N25 | "unit of work tracker / OK (non-blocking)" - gives one action, not what it is; add "holds reads until a unit of work has settled" | S20 s1-18 | Panel s1-18: dt "Unit Of Work Tracker" / dd "per the slide notes, on whichever Gateway instance consumes the event, it "flips the unit's status in the cache to committed or aborted" (draft)". Still one action. Draft row 75: "holds reads until a unit of work has settled (Unit of Work Tracker, Fact Reader)." Source page says: "Unit Of Work Tracker is a Lumen area (lead Oren Tamam)." | STILL THERE |
| N26 | "write path / OK (ADDED, non-blocking)" - S50 means the Fact Store engine path; say "(Governed Mutator's write path in the draft)" | S50 s2-21, s3-10 | Panels: dt "write path" / dd "the part that puts units of work in order and commits them ("Serializes units of work") (draft)". Slide s2-21: "the write path, the reader's server side, per-tenant id blocks and the DynamoDB metadata store" (the storage engine code change). Not marked as the Governed Mutator's. | STILL THERE |

One row with no fix asked: "erik peterson | OK (non-blocking) ... Non-blocking: none needed." Panel s2-11 unchanged: "owner of the company "Glossary" page in the PortfolioIntelligence Confluence space (draft)". Not counted.

Rows the receipt marked OK with fix "none" (architect, bre, c2, channel, confluence, derived data, event stream, package, host, identity translation, ingestion, initiative/linked outcome, insight engine, kafka, lumen, master store, outcome alignment policy, foundation capabilities, pm-dev, policy governance, portfoliointelligence, proposed, pvds, search excerpt, service fabric, stretch, team activity digest, versions, governance in pi, governance quick sync, demo) were not rechecked for slide fit; only the quote check below covered them.

Extra quote check (script): for all 64 keys, the word-list quote is still found word for word in its file (plain test, none needed the fallback). That is the receipt's Check 1, redone; it shows the quote exists in the file, not that the file is right.

## Count: "Not stated in the sources" panels (script on the deck file)

- Panel entries in the whole deck: 538 (70 of the 78 slides have a panel; the 8 title, roadmap and part-divider slides have none).
- Entries whose meaning starts with "Not stated": 109, spread over 66 slides. (This includes variants such as "Not stated in the sources (where it fits is open)" and "Not stated which meeting; a Teams meeting on 2026-10-21 is titled ...".) 5 more entries contain "not stated" later in the text (for example the team-change watch entry); not counted.
- Word-spots: each entry lists one or more words (split at commas and " and ", as build.py does; "/" not split). 317 word-spots, 210 distinct words (lower-cased). Spelling variants count as different words ("back end" and "backend"; "in-scope" and "inscope").
- The 30 words on the most slides. Ranks 1-20 are clear (3 or more slides). 30 different words are tied at 2 slides; ranks 21-30 are the first ten of those in alphabetical order (my rule, not a given), so words 21-30 are not "the top ten" in any deeper sense.
- "Source page uses it?" = case-insensitive whole-word search of kitt-catch-up.html. All 30 are used.

| Rank | Word | Slides marked "Not stated" | Source page uses it? | One quoted piece from the source page |
|---|---|---|---|---|
| 1 | slack | 11 | yes | "Slack: A team is coming over to take the Unit of Work" |
| 2 | enrichment | 8 | yes | "2026-11-01: ADR-0030 (enrichment at commit) last updated, PROPOSED." |
| 3 | teams | 8 | yes | "Teams 2026-10-21 : just consider there is only one policy." |
| 4 | merged | 7 | yes | "2026-11-09: dovetail PR #10444 (policy grid) merged;" |
| 5 | api | 6 | yes | "Dhiraj Kumar said Matrix owns the REST API, MCP tool and identity translation for initiatives;" |
| 6 | hardcoded | 5 | yes | "2 Hardcoded policies for the slice 1" |
| 7 | story pages | 5 | yes | "15 story pages" |
| 8 | ui | 5 | yes | "2026-10-21 Policy Mgmt. – UI Walkthrough with Design Team" |
| 9 | commit | 4 | yes | "They all commit or none do" |
| 10 | pm | 4 | yes | "PM Bhavin Patel." |
| 11 | reviewer | 4 | yes | "Elijah Manor (reviewer)" |
| 12 | storage engine | 4 | yes | "Framework PR #104 merged 2026-11-06 (storage engine)" |
| 13 | tbd | 4 | yes | "Squire's notes: it sits in the TBD column" |
| 14 | transcript | 4 | yes | "no transcript; meeting chat only" |
| 15 | glean | 3 | yes | "Searched: Glean review" |
| 16 | josh bush | 3 | yes | "Josh Bush shared Slice_1_Questions" |
| 17 | platform | 3 | yes | "the one write-and-record system for platform data" |
| 18 | ryan niemeyer | 3 | yes | "Ryan Niemeyer's next-week notes, 2026-11-03" |
| 19 | shawn lacroix | 3 | yes | "Shawn Lacroix on branch fact-writer-and-unit-of-work" |
| 20 | teams transcript | 3 | yes | "Teams transcript: Policy Mgmt UI Walkthrough, 2026-10-21" |
| 21 | applies_to | 2 | yes | "applies_to, predicate, effect (warn, block, escalate)" |
| 22 | architecture | 2 | yes | "we are missing the capability that provides it from the architecture" |
| 23 | back end | 2 | yes | "is back end" |
| 24 | backend | 2 | yes | "Shawn Lacroix's backend to-dos, 2026-10-26" |
| 25 | branch | 2 | yes | "Darren Martin worked on the master store (branch factstore-master-store)" |
| 26 | created | 2 | yes | "I've created the focused section for slice 1" |
| 27 | effect | 2 | yes | "applies_to, predicate, effect (warn, block, escalate)" |
| 28 | eventing | 2 | yes | "run policy evaluation every 24 hours instead of eventing" |
| 29 | fact contracts | 2 | yes | "review fact contracts, read at a snapshot id, policy run columns" |
| 30 | figma | 2 | yes | "Kaitlin Noonan published the focused Slice 1 Figma section, 2026-10-21" |

- Reading (inferred): "Not stated in the sources" in the panel means the meaning is not given, not that the word is missing from the source page; all 30 appear on it. A reader could take the label the other way.

## Not done

- Slide pictures: only s1-7 was opened (it matches the HTML panel). The other 77 were not opened because the deck HTML is the source of the panel text and the check was done by script on it.
- Other slides that show "PI" as Portfolio Intelligence (s0-3, s1-20, s1-23, s3-3): not checked against how each slide uses the word; outside the receipt's S51/S56 items.
- The "rows marked OK with fix none" were not rechecked for slide fit (receipt did them; the task asked for items with problems).
- Where a word-list entry is unchanged but no panel shows it (wre, dovetail, mutation store, onetology, bre, pvds, service fabric, poc), I did not check whether build.py would show it again if slide data changed.
- build.py was read only; it was not run, so I did not confirm the deck HTML equals a fresh build.
- The original text of Jackson's answer behind "your answer: "probably proof of concept"" was not looked up.
- No web requests; no Confluence, Slack or Teams pages re-opened (the source facts are from kitt-catch-up.html, the glossary draft and research notes 1-squire, 2-slack, 3-teams, 5-docs).
