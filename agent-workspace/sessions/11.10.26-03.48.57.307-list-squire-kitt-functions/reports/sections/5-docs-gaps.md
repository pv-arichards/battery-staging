# 5-docs-gaps: closing the gaps in 5-docs.md and 1-squire.md (run 2026-11-10)

Labels: ˢʳᶜ = opened or returned by a tool this run; ⁱⁿᶠ = my reading, with a fix. Confluence base: https://innotas.atlassian.net/wiki . All queries ran site-wide (so they cover PSP0, PlanviewOne and PortfolioIntelligence together); I did not run a separate query per space.

## Queries run (query -> hit count)
Atlassian CQL (cloud innotas.atlassian.net). Where the count is 50 the tool was capped at my limit of 50, so the true count may be higher.
1. `title ~ "KITT" AND type = page` -> 0 ˢʳᶜ
2. `text ~ "KITT" AND type = page` -> 6 ˢʳᶜ (Nebula Execution Plan 9097281543; Untitled live doc 9096331265; Team\Component dependencies PI Ontology Mapping 9089417248; Team\Component Dependencies Insights Engine 9088237587; Org Structure 8972697698; an unrelated FDT page 6149537793)
3. `title ~ "Fact Store" OR title ~ "Fact Reader" OR title ~ "Fact Writer" OR title ~ "Mutation Store"` -> 1 ˢʳᶜ (ADR-0021 Fact Store, 8657993850)
4. `title ~ "ten open questions" OR title ~ "open questions" AND text ~ "Fact Store"` -> 0 ˢʳᶜ
5. `text ~ "Fact Reader" OR text ~ "Fact Writer"` -> 50 (cap) ˢʳᶜ
6. `title ~ "policy SDK" OR text ~ "policy SDK" OR title ~ "Policy Engine"` -> 50 (cap) ˢʳᶜ. The OR mixes three tests, so I cannot say how many pages say "policy SDK" alone. Two pages titled "Policy Engine" came back (PSP0 8751218720, PortfolioIntelligence 8950218753); neither has body text in the search summary.
7. `title ~ "Slice 1 Questions" OR title ~ "Slice_1_Questions" OR title ~ "what we need" OR title ~ "Policy SDK"` -> 0 ˢʳᶜ
8. `text ~ "Mutation Store"` -> 50 (cap) ˢʳᶜ
Not run: `text ~ "Fact Store"` on its own; `text ~ "Policy Engine"` on its own; separate `title ~ "Policy Engine"`. Fix: run them if section 5 needs a full page list.

Glean search:
9. "Fact Store settled ten open questions" -> 10 shown, more available ˢʳᶜ
10. "Slice_1_Questions" -> 10 shown, more available ˢʳᶜ
11. "slice-1-what-we-need" -> 9 shown, more available ˢʳᶜ
12. "Slice 1 Questions Fact Store mutation store" (app confluence) -> 10 shown, more available ˢʳᶜ
13. "Slice_1_Questions Josh" (app slack) -> 5 shown, more available ˢʳᶜ
Local disk: `find` for `*Slice_1_Questions*`, `*slice-1-what-we-need*`, `*ten-open*` under /Users/andre.richardson -> no file (the only grep hits were notes that mention the names) ˢʳᶜ

## Pages read (title, space, last updated, link, what it adds)

### Team\Component Dependencies (Insights Engine)
- Space: personal, Oleksii Mohylin. Last updated Nov 04, 2026. https://innotas.atlassian.net/wiki/spaces/~637259f8f48fbd9b62d32bea/pages/9088237587 (opened in full) ˢʳᶜ
- A "Concern -> owning team" list. Quotes:
  - "Writing and reading insights" -> "[KITT] Fact Store/Fact Writer"
  - "Reading outcomes" -> "[KITT] Fact Store/Fact Writer" and "[Aurora] Outcome domain & SDK"
  - "Reading initiatives" -> "[KITT] Fact Store/Fact Writer"
  - "Initial flow - what rule policy engine implements" -> "[KITT] Policy governance"
  - "Reading policy violations" -> "[KITT] Policy governance & Fact Store/Fact Writer"
  - "Streaming events for insights lifecycle" -> "[KITT] Fact Store/Fact Writer" and "[MRLS] Event Streams"
  - "Subscribing to the events (PolicyViolationCreated etc)" -> "[KITT] Policy governance" and "[MRLS] Event Streams"
  - "Exposing REST API for insights" -> "[Matrix] Onetology Router/Gateway"
  - "Service token for Data Fabric/ANVI access" -> "[Platform Eng]?"

### Team\Component dependencies (PI Ontology Mapping)
- Space: personal, Oleksii Mohylin. Last updated Nov 04, 2026. https://innotas.atlassian.net/wiki/spaces/~637259f8f48fbd9b62d32bea/pages/9089417248 (opened in full) ˢʳᶜ
- "Writing and reading mappings" -> "[KITT] Fact Store/Fact Writer".
- "Reading RAW records for mapping calculation" and "Reading initiatives (mapped records)" -> "[Arrow] Enrichment - Stitching Data Stream Client".
- "REST API for mapped initiatives" -> "[Matrix] Onetology Router/Gateway".

### Insight Engine Implementation Plan
- Space: personal, Matt Bekhterev. Last updated Oct 05, 2026. https://innotas.atlassian.net/wiki/spaces/~62c70e351bb561c337965841/pages/8968470545 (opened in full) ˢʳᶜ
- Says Fact Reader and Fact Writer are plug-in services the Insight Engine will call: "Wrap database work into pluggable services (Fact Reader, Fact Writer), stub out .read() or .write()". Next lines: "Future switch should not disturb anything" and "Decouple from database as much as possible".
- Meaning: on Oct 05 the Insight Engine used a temporary store and planned to swap in KITT's Fact Reader and Fact Writer later. ⁱⁿᶠ (my reading of the plan). Fix: ask Matt Bekhterev or Oleksii whether the swap has happened.

### Comments found by CQL (summaries only, pages not opened)
- Comment on ADR DRAFT - Insight Engine, Sep 28 2026, by Oleksii Mohylin: "Maybe shape it as “Other architecture components are not defined (Fact Reader, Fact Writer, Ledger)”". https://innotas.atlassian.net/wiki/spaces/~62c70e351bb561c337965841/pages/8934817805/ADR+DRAFT+-+Insight+Engine?focusedCommentId=8944680977 ˢʳᶜ
- Comment on ADR-0029, Oct 15 2026, by Oleksii Mohylin: "Confirmed with Eric Totte, Mutation store will support inplace updates and snapshots versioning." https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8975613975/ADR-0029+Adopt+an+atomic+insight+record+and+event+ledger+for+the+insight+lifecycle?focusedCommentId=9012871170 ˢʳᶜ
- Comment on Initiative Mapping: Overview, Oct 28 2026, by David Ma: "both mutation store and ledger care about changes in domain objects that affect the whole product". https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9024241688/Initiative+Mapping+Overview?focusedCommentId=9067659268 ˢʳᶜ

### PI_Architecture_Overview (SharePoint/OneDrive deck, owner Aaron Luther)
- Updated 2026-09-28. https://planview-my.sharepoint.com/:p:/p/aluther/IQAE_hwvBdEfRKXIDWxhFYWmAdEMEHbXByoD85w2v9CpDjg (opened with Glean read_document: 150,431 characters, 30 slides; I searched the saved text for Fact Reader / Fact Writer / Mutation Store / Unit of Work and read slides 4, 8, 13, 14, 15, 19, 23 passages; I did not read every slide line by line) ˢʳᶜ
- Definitions: "A UPnP module with a contract. It validates, reads, or writes facts." and "Shareable (dashed in the diagrams) when any capability can use it: Fact Writer, Fact Reader, BRE, Auth Evaluator, Data Stream Client."
- Who uses the Fact Writer: "Fact Writer (Mutation Store) runs inside Consistency Orchestrator, Policy Governance, Ingestion, and Insight Engine."
- Who owns them: "Mutation Store owns the Fact Writer and Fact Reader modules wherever they appear. Policy is marked as a contributor because it is the first consumer."
- Write steps (slide 8 notes): "the Fact Writer records the unit of work in the distributed cache", "writes Begin Tx with the full instruction set to the event stream", "hands the mutation instruction set to the Write Path grain", "Each passes the AUTH Evaluator, BRE, and WRE and commits to Postgres atomically. It emits Commit or Abort with the eventId."
- Reads: "the Consistency Orchestrator holds a query until the units of work touching those facts have settled in every capability involved."
- Slice one: "the Consistency Orchestrator can be a pass-through that accepts some staleness."
- Who follows the stream: "Ledger and Policy Governance read the same events and catch up on their own time."
- Policy Governance and storage: "Fact Reader and Fact Writer inside Policy Governance are light green for both Policy and Mutation Store: the module is Mutation Store's, the use of it is Policy's."
- Ownership nuance: "Daniel's view is that whoever owns the mutation store owns Fact Reader, Fact Writer, and Write Path."
- Slide 15 lists for Mutation Store: "fact contract, Fact Writer and Fact Reader usage" and for Policy: "BRE and WRE are owned by the Policy team as shareable components".
- Note: the deck calls the write door "Fact Writer (Mutation Store)", so "Mutation Store" is a team/module name for KITT's side here. This confirms the old name is still used in the Sept 28 deck. Whether "Fact Store" has fully replaced it is not stated by the deck. ⁱⁿᶠ. Fix: ask Elijah Manor.

### Matrix-Team-Overview (SharePoint pptx, owner Chaitanya N)
- Updated 2026-10-28. https://planview.sharepoint.com/sites/PlanviewOne/_layouts/15/Doc.aspx?sourcedoc=%7BA417B2C4-C813-4730-8822-118007DB7FD3%7D&file=Matrix-Team-Overview.pptx&action=edit&mobileredirect=true&web=1 (opened in full, 14 slides) ˢʳᶜ
- "Matrix relies on" list: "KITT: fact reader and writer, write path"; "Owner open: Unit of Work Tracker".
- Dependency table row: "Fact Reader, Exposures contract; fact reader and writer, Open, High". Another: "Unit of Work Tracker, Contracts and Interfaces, Open, High".
- Notes: "The two most critical contracts, KITT's exposures contract and Keystone's authorization contract, sit with US teams..." and "The Unit of Work Tracker must be real for slice one, and its owner is not yet confirmed."
- Next steps: "Contract sessions in order: KITT, Arrow, Aurora, Keystone" and "Plan demo 2 once the KITT contract lands".
- Gateway picture: requests go to "Platform capabilities: Fact store, policy, insights, ledger, Ontology Intelligence".
- This fills the old Gap "Unit of Work: no page defining it": the deck states the owner is open. It does not define the term; the PI_Architecture_Overview deck does (see "Reads").

### Slack threads in #team-kitt (read via Glean search results, full thread text shown) ˢʳᶜ
Not Confluence, but they answer the Unit of Work gap. Posted 2026-10-21 (thread https://planview.slack.com/archives/C0BLM0R93QW/p1792588010345789):
- Shawn Lacroix: "Part of mutation store* is going to someone else". Elijah Manor: "A team is coming over to take the Unit of Work".
- Elijah Manor: "sooo if another team does "unit of work" does that block us?". Eric Totte: "i dont think so (blocking)".
- Josh Bush (thread 1792593317116339): "We lost UoW responsibility, so we need to invent some new stuff to care about".
- Conflict with the Matrix deck: Matrix (Oct 28) says the Unit of Work Tracker owner is still open; KITT (Oct 21) says a team is taking it. Both can be true: "taking it" is not "confirmed". ⁱⁿᶠ. Fix: ask Elijah who the team is.
- Eric Totte (thread 1792435535128989, Oct 19) posted the ten-open-questions page link (see Still not reachable).

### Searched only (page not opened): Org Structure, ADR-0021, ADR-0030
Already read in 5-docs.md. Query 2 shows Org Structure updated "16 minutes ago" at run time, so its content may have changed since 5-docs.md was written. Fix: re-open if exact member lists matter.

## Connections stated by the sources
- Insight Engine -> KITT: reads outcomes, initiatives and insights, and writes insights, through "[KITT] Fact Store/Fact Writer". [Insights Engine dependency page](https://innotas.atlassian.net/wiki/spaces/~637259f8f48fbd9b62d32bea/pages/9088237587) ˢʳᶜ
- Insight Engine -> KITT Policy governance: reads policy violations and subscribes to "PolicyViolationCreated etc", with the event stream owned by "[MRLS] Event Streams". Same page ˢʳᶜ
- Ontology Mapping -> KITT: "Writing and reading mappings" via "[KITT] Fact Store/Fact Writer". [Ontology Mapping dependency page](https://innotas.atlassian.net/wiki/spaces/~637259f8f48fbd9b62d32bea/pages/9089417248) ˢʳᶜ
- Ontology Mapping -> Arrow for raw records and mapped initiatives; Ontology Mapping REST -> Matrix Gateway. Same page ˢʳᶜ
- Matrix Gateway -> KITT: Matrix "relies on" "KITT: fact reader and writer, write path". [Matrix-Team-Overview](https://planview.sharepoint.com/sites/PlanviewOne/_layouts/15/Doc.aspx?sourcedoc=%7BA417B2C4-C813-4730-8822-118007DB7FD3%7D&file=Matrix-Team-Overview.pptx&action=edit&mobileredirect=true&web=1) ˢʳᶜ
- Fact Writer is a shared module used inside four capabilities (Consistency Orchestrator, Policy Governance, Ingestion, Insight Engine); Mutation Store owns the module, the using capability owns its use. [PI_Architecture_Overview](https://planview-my.sharepoint.com/:p:/p/aluther/IQAE_hwvBdEfRKXIDWxhFYWmAdEMEHbXByoD85w2v9CpDjg) ˢʳᶜ
- Write path order: Gateway/Consistency Orchestrator -> Fact Writer records unit of work in cache and writes "Begin Tx" to the event stream -> Write Path grain -> AUTH Evaluator, BRE, WRE -> Postgres -> "Commit or Abort with the eventId" -> Unit of Work Tracker flips status -> caller gets the answer. Ledger and Policy Governance follow the stream afterwards. Same deck ˢʳᶜ
- Read path: Consistency Orchestrator holds reads until units of work have settled, using the Unit of Work Tracker and the Fact Reader. Same deck ˢʳᶜ
- Ledger pipeline picture (Cerebro/Ledger team, Oct 27) lists producers "Gateway REST API, auth evaluator", "Fact writer Write path", "Policy governance", "Insight engine", "Ingestion" feeding the Ledger SDK and event stream. [drawio search summary](https://innotas.atlassian.net/wiki/display/PSP0/customcontent/9060417537) ˢʳᶜ (summary only, diagram not opened)
- Fact Store -> others: ADR-0021 and ADR-0030 (already in 5-docs.md). ADR-0030 says the fact store "emits change records" and a "Host" runs each capability's packages. [ADR-0030](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9053306899) ˢʳᶜ (Glean snippets this run)
- Outcome Store (Aurora, ADR-0027) does NOT use the Fact Store yet: "Put it in the Fact Store (ADR-0021). Rejected for now". The Outcome Ledger engine candidate is the Fact Store, "Owner: TBD". [ADR-0027](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8882683907) ˢʳᶜ (Glean snippets)
- Aurora PostgreSQL ADR (ADR-0021 by Vince Rimkus, a different ADR with the same number): Slice 1 reads and writes on the writer endpoint; "replica-only reads remaining the long-term model". Does not supersede Daniel Rubinstein's Fact Store ADR-0021. [link](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9023815686) ˢʳᶜ (Glean snippets). Note: two ADRs carry the number 0021. ⁱⁿᶠ (risk of mixing them up). Fix: always cite ADR-0021 with its page id.

## Still not reachable
- Confluence "Fact Store - what is settled, and ten open questions" (owner Eric Totte, personal space, page id 9012248583): Atlassian getConfluencePage returned `404 Not Found ... "code":"NOT_FOUND"`. Glean read_document returned `UNKNOWN_ERROR_LINK` ("Glean had issues fetching the content"). CQL title search returned 0. Glean search returned only the Slack message that links to it. Link: https://innotas.atlassian.net/wiki/spaces/~557058393fecdd6bed43209086581d396c2ec6/pages/9012248583/Fact+Store+what+is+settled+and+ten+open+questions . Fix: ask Eric Totte to share it or paste the text; the page may be unshared or deleted (cause unknown ⁱⁿᶠ).
- ADR-0030's "ten open questions" in your task description: ADR-0030 itself (5-docs.md) lists ten open questions with owner "TBD"; the separate Eric Totte page above is a different page by title. I read neither in full this run. Fix: re-open ADR-0030 section "Open questions" if needed.
- Slice_1_Questions document: not found. CQL title returned 0; Glean searches 10 and 13 returned no document with that name; no local file. The only trace is Josh Bush's Slack line (2026-10-20): "Maybe that will help us steer towards concrete detail tomorrow?" (checks/2026-10-22-prep-people-facts.md:92 cites it). Fix: ask Josh Bush for the link.
- slice-1-what-we-need.html: not found in Confluence/Glean/local disk (query 11 and `find`). Probably a local HTML file not on this machine's searched paths. Fix: ask Andre where it lives (team-kitt.md:148 per 1-squire.md Gaps).
- A KITT home page and any Fact Reader / Fact Writer design page: none found. Title search for KITT = 0; Fact Reader/Writer appear only in other teams' dependency lists, plans, comments and decks, never as a page title. Fix: GitHub repos (ps-p0/Planview.Capabilities, ps-p0/policy-playground branches factstore-sdk and fact-writer-and-unit-of-work, named in a Glean artifact; GitHub returned 403 SSO earlier per 1-squire.md) or ask Elijah Manor.
- "policy SDK": no page found by title; text hits cannot be separated from the OR query (query 6). Fix: run `text ~ "policy SDK"` alone.
- PI_Architecture_Overview was read by text search plus selected slides, not every slide. Fix: re-read slides 15, 17, 19, 21, 23, 25, 27 "Open questions" if open questions per team are needed.
- SharePoint tools (ToolSearch "sharepoint") were not needed: Glean read_document opened both decks. The "TechnicalRoadmap" SharePoint sheet named in 5-docs.md was not opened this run. Fix: open it with Glean read_document if roadmap facts are needed.
- Personal-space pages by Oleksii Mohylin were readable; Atlassian search found no page owned by KITT members that describes KITT's design.
- Glean "Team Activity Digest" (AI-generated, Andre's own artifact): says the team moved "toward Fact Store" from "mutation store" and "metadata store". AI-generated, unverified, not used as fact.

## Second pass (run 2026-11-10, after the coordinator asked me to finish the cut-short parts)

### A. PI_Architecture_Overview deck: all 30 slides read
Source: https://planview-my.sharepoint.com/:p:/p/aluther/IQAE_hwvBdEfRKXIDWxhFYWmAdEMEHbXByoD85w2v9CpDjg (owner Aaron Luther, updated 2026-09-28; Glean read_document, whole text saved, 30 slide markers, slide text and speaker notes both read) ˢʳᶜ. Slide numbers are the footer numbers. New items beyond the first pass:
- Slide 3 (what is out of slice one): "A full rules engine. We start with contracts and default strategies". The slice-one policy: "Policy: every initiative should be associated with an outcome." and "Result: a Policy Violation fact is recorded. The Insight Engine reads it and suggests likely outcomes."
- Slide 5, tenet 3: "Facts are the system of record: Policies, policy violations, outcomes, and insights are facts: base fields plus custom fields per tenant, in Postgres, filtered by authorization." Tenet 2: "Every write goes through the Governed Mutator, serialized per dimension (the tenant, in slice one), committed as one unit of work."
- Slide 5, tenet 5: "Every shareable component has a contract and a default strategy on day one, such as a BRE that approves everything or a WRE that fires on a schedule."
- Slide 7 (how a policy moves). Create path: "3 Fact Writer: Opens a unit of work, records Begin Tx to the event stream, sends the instruction set to the Write Path." Evaluate path: "2 Fetch: Policy Governance reads outcome facts (Fact Reader) and streams initiatives from the estates (Data Stream Client)." and "4 Write violation: Policy Violation facts go through the Write Path like any other write." Closing line: "Slice-one minimum for the create path: a REST route, a minimal Auth Evaluator, the Fact Writer, and a Write Path that commits to Postgres. Four teams touch it, so the contracts come first."
- Slide 8 (one write), steps 2 and 7 to 9: "Fact Writer opens a unit of work in the distributed cache: id, expected eventId, status pending."; "The Unit of Work Tracker, on whichever Gateway instance consumes the event, correlates on eventId."; "Fact Reader returns the committed fact."
- Slide 9 (compare with domain services): "A stub or default strategy sits behind every contract (a BRE that approves everything, a Fact Writer that writes straight to Postgres) so a consuming team can build and test now."
- Slide 10 (not decided yet): "Policy and outcome fact schemas and how a capability registers its schema." and "Which engine runs the first rule: relational query or BRE.."
- Slide 13 notes: "Mutation Store owns the Fact Writer and Fact Reader modules wherever they appear. Policy is marked as a contributor because it is the first consumer."
- Slide 15 (Policy team, lists KITT's neighbours): OWNS "Policy Eval (Policy Governance)", "BRE (Policy Governance)", "BRE (Governed Mutator)", "WRE (Governed Mutator)". Notes: "Team as discussed this week: Elijah's team (Josh is on it), under Chris." and "They do not own the mutation store modules they call, but they are the first consumer, so they will shape those contracts." and "One suggestion from the sessions for a first thin path: save a policy with a name and read it back." Also "Policy Governance compiles policies at write time by following the stream (decided Sept 24)."
- Slide 19: "Mutation Store: Fact Reader and Fact Writer usage" appears as a dependency of Ontology Intelligence (the Insight Engine).
- Slide 21 (Authorization): "Mutation Store: ACL tuple tables and the secured views for row-level filtering". Slide 17 (Ontology): "Mutation Store: fact contract for onetology and proposal facts".
- Slide 23 (Mutation Store team, the KITT-side slide): OWNS "Fact Writer (Consistency Orch.)", "Unit of Work Tracker (Consistency Orch.)", "Fact Reader (Service Fabric Reader)", "Write Path (Actor)", "OLTP (Postgres)". Slice-one focus: "Fact Reader: consistent, tenant-filtered reads through secured views. The Consistency Orchestrator can be a shim in slice one". "Fact storage: a table per entity family, base fields plus custom JSONB, ACL joins. Capabilities register schemas in a meta store". "Works closely with Every team: all contribute to or depend on these modules. Fixes come back as PRs to this domain". "Ledger: the event contract (eventId, Begin/Commit/Abort)". Open questions: "Master and meta store design (ADR 21). Partitioning by tenant group. Additive-only schema evolution with a two-release deprecation window".
- Slide 23 notes: "Capabilities register what they store in a meta store. The mutation store adjusts the data store. Teams should not have to file a ticket with this team to add an entity." and "Ownership nuance: Daniel's view is that whoever owns the mutation store owns Fact Reader, Fact Writer, and Write Path."
- Important for the Unit of Work gap: on slide 23 the Unit of Work Tracker is listed as OWNED by the Mutation Store team (Sept 28 deck). In the Matrix deck (Oct 28) the owner is "open", and in #team-kitt (Oct 21) "A team is coming over to take the Unit of Work". So ownership moved after Sept 28. ⁱⁿᶠ (the order is from the three dates, not stated by any page). Fix: ask Elijah Manor which team took it and when.
- Slide 25 (Ledger team): "Works closely with Mutation Store: the event contract and what the Write Path emits"; "Optional for the very first commit path. Needed as soon as the Unit of Work Tracker or Policy Governance follows the stream".
- Slide 29 (contracts table), rows owned by "Mutation Store": "Fact (base fields + custom fields), meta store registration" with first consumers "Policy, Ontology, Ontology Intelligence"; "Fact Writer / Fact Reader" with slice-one minimum "Write a fact and read it back with tenant filtering"; "Write Path unit of work and Commit/Abort event" with slice-one minimum "Serialized commit to Postgres. Event emitted with eventId". Notes: "If the Write Path is not ready, a stub that writes to Postgres unblocks the policy team and gives the Mutation Store team a real consumer to design against."
- Slide 30 (components table): "Fact Writer · Fact Reader: The only way to write a fact. Tenant-filtered reads through secured views" appearing in "Cons. Orch., Policy Gov., Ingestion, Insight".
- Slides 16, 18, 20, 22, 24, 26, 28 (shaded copies of the logical diagram) repeat the slide 6 component list; they add nothing new.

### B. "policy SDK" as its own query
- CQL `text ~ "policy SDK"` (limit 250) -> 44 hits ˢʳᶜ. The match is loose (a mix of words, not the exact phrase): the list includes unrelated pages (AWS security workshop PDFs, ChangePoint, Ledger pages, ADR-0017/0019/0024). I cannot tell from the tool which contain the exact phrase. Fix: Atlassian CQL has no phrase flag in this tool; use Glean (below) for exact-phrase hits.
- CQL `title ~ "policy SDK"` -> 0 ˢʳᶜ
- Glean "policy SDK" -> 29 shown, more available (cursor offered, not followed) ˢʳᶜ. Relevant hits:
  - Transcript - Factreader contract discussion (Nov 04, owner Sudheera Ravichettu), exact quote: "the definition of the routes live in the policy capability SDK.rest. Internally, this is calling the policies SDK." (see section D, read in full)
  - Gateway - API and MCP (SharePoint, Matrix folder, updated 2026-10-14): "So whoever is responsible for the policy governance. They're going to create SDK that already automatically. When you activate in the gateway, going to open the REST API endpoints for that manipulation." https://planview.sharepoint.com/sites/PlanviewOne/_layouts/15/Doc.aspx?sourcedoc=%7BAFA5DDC1-EF69-4F49-A1B9-4254C94DB1D4%7D&file=Gateway+-+API+and+MCP.docx&action=default&mobileredirect=true&web=1 (search excerpt only, not opened)
  - Ledger Architecture discussion (SharePoint recording transcript, 2026-11-03): "every team or owner of some domain create SDK, which obfuscate all the complexities of how that owner of the domain expect you for working" https://planview.sharepoint.com/:w:/s/PlanviewOne/IQBmszTiV37RTbGXBIZp3S9UAVOMHxYBYlNW9ABp0emwZ0U (excerpt only)
  - "K.I.T.T. terminology gaps" (Andre's own Glean chat, 2026-10-22, AI-generated): "It lists the current branches for storage, Fact Store, the policy SDK, and runtime work." https://app.glean.com/chat/091bd351393b45d59ecb0b151d50433f (AI-generated, not used as fact)
  - #team-kitt, Ryan Niemeyer, 2026-10-22: "Branches from our current state: • Planview.Framework feat/storage ... • Planview.Capabilities feat/factstore_domain ... • policy-playground factstore-sdk" https://planview.slack.com/archives/C0BLM0R93QW/p1792686555214239 (message start only)
  - #temp-p1-get-app-running, Rikard Hulten, 2026-11-09: "We would like to have the GW running locally (and wired to the "real" fact store)" https://planview.slack.com/archives/C0CFFV9NLLQ/p1794220118027739 (excerpt)
- Result: no Confluence page is titled "policy SDK"; the idea appears in meetings and Slack, not in a design page. ⁱⁿᶠ.

### C. Paging past the 50 cap (CQL with limit 250; this tool has `limit` and `cursor`, no `start`; one call returned everything, so no paging was needed)
- `text ~ "Fact Reader" OR text ~ "Fact Writer"` -> 84 results (the earlier 50 was the cap) ˢʳᶜ. Types: 80 pages/comments/diagram, many are "Personal Insights.pdf" attachments and old ChangePoint/R&D items that CQL matched loosely.
- `text ~ "Mutation Store"` -> 54 results (earlier 50 was the cap) ˢʳᶜ.
- The two lists overlap; I did not count unique pages. ⁱⁿᶠ. Fix: dedupe by page id if a total is needed.
- Results whose title or excerpt names KITT / Fact Store / Fact Reader / Fact Writer / Mutation Store / policy (by my filter on title+excerpt), and what I did:
  - READ in full this run: Team\Component Dependencies (Insights Engine) 9088237587; Insight Engine Implementation Plan 8968470545; Insights Engine: Execution Plan 9077358631; ADR-0029 8975613975; ADR-0028 8945795123; TA Mapping suggestions change tracking 9077620774; Architecture boundary notes 8911224850 (policy; found by the policy query).
  - READ by keyword context only (page is 52,263 characters; I printed every passage mentioning Fact Reader/Writer/KITT/Fact Store/Mutation Store/policy, not the whole page): HLD: Enrichment & Data Stream Server 9054224386.
  - Read in the first pass (listed in 5-docs.md or section above): Nebula Execution Plan 9097281543; Untitled live doc 9096331265; Team\Component dependencies (PI Ontology Mapping) 9089417248; Org Structure 8972697698; ADR-0021 Fact Store 8657993850; ADR-0030 9053306899; ADR-0027 8882683907 and ADR-0021 Aurora 9023815686 (Glean snippets only).
  - NOT opened, named by title or excerpt (gap, with the reason "not read this run"): ledger-pipeline-hld_v2.drawio 9060417537 (summary lists "Fact writer Write path"); Ledger Overview and HLD 9031942157, Ledger Overview Draft 8984723521 and 9054388225, Ledger Sequence Diagrams 9059663880 (their diagram snippet lists "Fact Writer / Write Path" as a producer; seen via Glean snippets only); ADR DRAFT - Insight Engine 8934817805 and its two comments 8944680977, 8940322823 (comment text seen in search summaries only); Insight Engine UI and User Decisions 8951103522 (Glean snippet mentions "versioned storage of insight records in Mutation Store"); Insights Engine Design 8923873333; Governed - Mutation Substrate 8651472901; PI-ADR-0029 8651407373; PI-ADR-0017 8651046933 ("Change Decision is the only writer"); ADR-0019 8651603973, ADR-0020 8651669507, ADR-0002 8598781973 (rule engine and Nima); Exploration pages 8736768007, 8652587012, 8651210756; Initiative Mapping Overview comment 9067659268 (parent page 9024241688 not opened); Epic: rules and policy engine 8913846435 and 8773369857; Governance: Rules and Policy Engine 8773992460; "Policy Engine" pages 8751218720 and 8950218753 (empty body in search); Technology Options 8990523470; ADR-0003 8599535618; ADR-0014 8614838276; ADR-0013 8614772739; Orchestration & Snapshot Consistency 8607268896; UC2/UC3/UC5/UC6/UC7/UC9 data-requirement pages. Fix: read next, in this order of likely value to KITT: 8651472901, 8651046933, 8651407373, 9031942157, 8934817805, 8651603973, 8773992460.
  - I did not satisfy "read every result": about 40 flagged items remain unopened (the unrelated Personal Insights PDFs, ChangePoint and R&D hits I judged off-topic from their titles).

### D. Page read in full this run: Transcript - Factreader contract discussion
- Title: "Transcript - Factreader contract discussion"; source: Outlook/Teams meeting transcript, owner Sudheera Ravichettu, 2026-11-04. Link: https://graph.microsoft.com/v1.0/users/eace516d-c955-44df-92d3-72127b9f02fb/onlineMeetings/MSplYWNlNTE2ZC1jOTU1LTQ0ZGYtOTJkMy03MjEyN2I5ZjAyZmIqMCoqMTk6bWVldGluZ19aakEwTnpreU5tUXRNekU0WlMwME1EZzRMVGhoT0RBdFpEVTJaREUyTVdJME5tTXpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWmpBME56a3lObVF0TXpFNFpTMDBNRGc0TFRoaE9EQXRaRFUyWkRFMk1XSTBObU16QHRocmVhZC52MqEw2TxjMTcxZDliYi1kYzJhLTRjMWMtYWE4NS02YzBlNzViOWU1NDctMTc5MzgwNDYyNy1UcmFuc2NyaXB0VjLA/content (link as returned by Glean; opened in full, 32,828 characters after removing time stamps) ˢʳᶜ
- Who spoke: Arrow team (Dhiraj Kumar and others) asking KITT members (Josh Bush, Shawn Lacroix, Ryan Niemeyer by name in the transcript text; speaker tags were removed in my text cleanup, so who said each line is not certain ⁱⁿᶠ).
- What it adds about the Fact Reader and Fact Writer:
  - Guidance from the architect: "one of the kind of guidance that we got was maybe to make this look like an entity framework a bit if we could."
  - Two kinds of facts: "Facts can be things that are typed in the system, like policy is a known thing in the system. And then there can be... Facts that are saved that are outside of the system."
  - Registration: "each capability is responsible for registering facts with with the system that basically, when you call that, it's going to create the table structure underneath"
  - Storage connections: "you also need a connection to the metadata store." and "this is actually stored in a metadata, a separate metadata database that's in Dynamo." and "reads come from the replicas and the write goes to the primary."
  - Tenant: "the fact reader is going to expect that it can resolve an iTenant context right now"
  - Read contract: "on the read side, we have just get by ID. For facts, and then we have an IQueryable here" and "You can also pass a snapshot ID."
  - Permissions not in yet: "We don't have the permissions from NEMA, so we don't have a permissions view in place. So this is querying that table directly for now". History: "It will not create that right now" (policy history table).
  - Naming: "On the generic fact reader mutation store facts, I guess we're calling it the fact store".
  - Fact Reader does not call Enrichment: "The fact reader has a, is like just the interface for getting the data from the database that we have internally." and "we have not had any discussions about the fact reader consuming enrichment directly."
  - Arrow's view of the diagram: "Arrow team's understanding was that the fact reader would use any enrichment component. To enrich facts before returning." KITT's answer: "It feels almost more like that should be a higher level thing that's using the fact reader and enriching".
  - Policy does not need Enrichment for the first rule: "I don't think right now policy evaluation will need any enrichment." but later "when we need things like budget ... we will need enrichment".
  - Who writes the REST routes: "for policy, that lives in the rest, in the capability of policy ... the definition of the routes live in the policy capability SDK.rest. Internally, this is calling the policies SDK." and "that calls out to the fact reader." and "The gateway doesn't write the API itself."
  - Which team owns what (stated by Arrow/Matrix voices): "identity translation ... that would be matrix team"; "ontology ... managed by Aurora team"; "Matrix ... REST API and MCP tool and identity translation".
  - Open: "overall it sounds like we need to have a conversation with someone to better understand where enrichment fits into the flow." and KITT to ask Daniel "tomorrow" (2026-11-05) about "who would be our consumers".
  - KITT's two hats: "We have two hats right now. One of them is the policy and one of them is the fact reader."

### E. Other pages read in full this run: what each adds
- Insights Engine: Execution Plan, PS-P0, Nov 04 2026, https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9077358631 ˢʳᶜ. "E5*? Integrate with full system architecture for reading input data and writing insights ... “The engine writes insights to the fact store in dev” ... Move this up or down in priority depending on when the fact writer is available". Mapping Insight step 11: "Real data via Fact Reader / Fact Writer ... read and written through Fact Reader / Fact Writer instead of fixtures." Step 10: "Integrate with policy engine violations". Step 9 TODO: "align with Aaron and maybe Policy team on whether this is a real-time request we receive or a policy violation event that we listen to".
- ADR-0028, PS-P0, Oct 23 2026, https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8945795123 ˢʳᶜ. Constraint 11: "Other architecture components are not defined (Fact Reader, Fact Writer, Ledger)". Open question 5: "How does the engine interact with Fact Writer / Reader, and does it change where insights are stored? Owner: TBD". Q8: "Should insights move to the Fact Store once it is available? Owner: WS3". Decision: "We will leverage Postgres for Insights Table at the start while Fact Store is not available, switch later is cheap."
- ADR-0029, PS-P0, Oct 23 2026, https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8975613975 ˢʳᶜ. "The Fact store/Governed mutator is not set up" and "Fact Reader/Writer is not defined". "Later we can migrate this table to the Fact Store and have all the writes go through the Fact Writer." "version - concept already exists in fact store" and "Fact Store tracks and increments version on each in-place write".
- TA Mapping suggestions change tracking, personal space Oleksii Mohylin, Oct 31 2026, https://innotas.atlassian.net/wiki/spaces/~637259f8f48fbd9b62d32bea/pages/9077620774 ˢʳᶜ. Shows the Insight Engine already codes against a fact-reader interface: "Load initiatives, outcomes and deliveries via `IFactReader`." Non-goal: "Moving insight storage to the Fact Store or Mutation Store." (both names used on the same page).
- Architecture boundary notes, PortfolioIntelligence, Sep 29 2026 (Erik Peterson), https://innotas.atlassian.net/wiki/spaces/PortfolioIntelligence/pages/8911224850 ˢʳᶜ. Locked decisions: "The new Governance engine, which lives in the Service Fabric, is consulted through the API Gateway." Open: "The Data Mutation & Business Rule Engine has no reuse-or-rebuild disposition." and "The Outcome Ledger has no owning workstream and no agreed placement in the architecture." Does not name KITT or the Fact Store; it predates the Fact Store ADR wording. Note: its write path (DTL writing to AdaptiveWork/Portfolios) differs from the Fact Store ADR's single write substrate. ⁱⁿᶠ (my comparison). Fix: ask Erik Peterson or Daniel Rubinstein which is current.
- HLD: Enrichment & Data Stream Server (Arrow, Draft v0.4, Oct 29 2026), https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9054224386 (keyword passages only). "Policy Governance | Enrichment box in Policy Governance | Context lookup during policy evaluation (WRE trigger)". "Both use the **same components** (shared library), deployed in two hosts". Q11: "How does Policy Governance consume Enrichment?" is open. Decision Q3: "v1 does **not** guarantee that a read reflects a specific preceding write." It never mentions Fact Reader, Fact Writer or KITT in the passages printed. ˢʳᶜ

### F. New connections stated by the sources (added to section "Connections")
- Facts' REST door: capability SDK `.rest` module -> loaded by Gateway -> capability SDK (for example policy SDK) -> Fact Reader (reads) or Fact Writer (writes). Source: Factreader transcript, quote above ˢʳᶜ.
- Insight Engine -> `IFactReader` today; planned -> Fact Writer for insights. Sources: TA Mapping change tracking; Insights Engine Execution Plan ˢʳᶜ.
- Policy Governance -> Fact Reader (outcome facts) and Data Stream Client (initiatives); Policy Violation facts -> Write Path -> Insight Engine reads them. Source: PI_Architecture_Overview slide 7 ˢʳᶜ.
- Enrichment (Arrow) is used by Gateway and Policy Governance hosts, not by the Fact Reader. Sources: Enrichment HLD; Factreader transcript ˢʳᶜ.
- Mutation Store team contributes to / is depended on by every team: "all contribute to or depend on these modules. Fixes come back as PRs to this domain". Slide 23 ˢʳᶜ.

### G. Still not reachable after the second pass
- Eric Totte's "ten open questions" page 9012248583: nothing changed (404 / UNKNOWN_ERROR_LINK, see above). I did not retry.
- Slice_1_Questions and slice-1-what-we-need.html: not found (see above).
- The ~40 flagged results in section C that I did not open.
- A page defining the "policy SDK" or a KITT design/home page: still none.
- Glean "policy SDK" had more results available beyond the 29 shown (cursor not followed). Fix: follow the cursor if exact-phrase coverage is needed.

## Third pass (run 2026-11-10, after the coordinator said "Read every result" is the ask)

How this pass was done: 4 Sonnet helpers (effort medium, read-only) each read a batch of pages in full and one read the Enrichment HLD in full from its saved copy; they returned quotes. I did not re-open their pages, so every quote in sections 1 and 2 is the helper's copy of the page text, not one I checked myself. ⁱⁿᶠ (helper output). Fix: spot-check any quote you plan to rely on by opening its link. Headline fact: across all 38 pages read in this pass, the word "KITT" appears on none of them (helpers searched the text they read), so every "added" line below is about the Fact Store / Mutation Store, Fact Reader/Writer, policy or who-calls-whom, not about KITT by name.

### 1. Flagged pages read in full (one line each: what it adds, or "nothing on KITT")
Group A: Ledger and Insight pages (7 read in full; 1 diagram attachment could not be opened)
- 9060417537 ledger-pipeline-hld_v2.drawio (PSP0, Oct 27 2026): could not be opened as a page. Error: `Failed to get page: 404 Not Found ... "Cannot find a page with id [9060417537]"`. Only the search summary was readable: "Producers Ledger pipeline Consumers Gateway REST API, auth evaluator Fact writer Write path Policy governance Insight engine Ingestion Ledger SDK". Link from search: https://innotas.atlassian.net/wiki/display/PSP0/customcontent/9060417537 . Still partial.
- 9031942157 Ledger - Overview and HLD (PSP0, Nov 04): the Fact Writer and Write Path call the Ledger, not the other way round. "The Ledger cannot block a write and is never the source for an operational check (ADR-0021)." Q23: "the Fact Writer emits an "attempted" entry before the write and the Write Path grain emits a "committed" or "aborted" entry after" (still open). Its reference list titles ADR-0021 "Establish the Mutation Store as Project 2030's authoritative fact system of record and single write substrate". https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9031942157
- 8984723521 Ledger - Overview (Draft) (personal space Vinay Dandinashivara, Oct 26): earlier copy of the page above, same producers and the same "Downstream only" line; nothing new. https://innotas.atlassian.net/wiki/spaces/~712020baca42710d354dd4944562b72aa0670e/pages/8984723521
- 9054388225 Ledger - Overview (Draft) - Before S3 (same space, Oct 25): older copy (Snowflake instead of S3); adds only `source_refs`; nothing new on KITT. https://innotas.atlassian.net/wiki/spaces/~712020baca42710d354dd4944562b72aa0670e/pages/9054388225
- 9059663880 Ledger - Sequence Diagrams (Draft) (same space, Oct 27): Diagram 4 shows "FW->>WP: Instruction set", "WP->>WP: AUTH, BRE, WRE", "WP->>DB: Commit (or abort)", and both the Fact Writer and the Write Path publish to the Ledger SDK. https://innotas.atlassian.net/wiki/spaces/~712020baca42710d354dd4944562b72aa0670e/pages/9059663880
- 8934817805 ADR DRAFT - Insight Engine (personal space Matt Bekhterev, Sep 28): "We will leverage Postgres for Insights Table at the start while Mutation Store is not available, switch later is cheap."; constraint 11 "Other architecture components are not defined (Fact Reader, Fact Writer, Ledger)". Comments read (17 inline, 0 footer): "Yeah for now, so we are not blocked on an MVP." (reply to "Does this mean temporary substitution of Mutation store for insights?"); "Missing policy violations is what affect us directly here." https://innotas.atlassian.net/wiki/spaces/~62c70e351bb561c337965841/pages/8934817805
- 8951103522 [DRAFT] Insight Engine - UI and User Decisions (personal space Oleksii Mohylin, Oct 05): "Any previous state (version) of then insight can be reconstructed from ledger." and a struck-through "versioned storage of insight records in Mutation Store"; policy only as a status: "Cancelled - if a related policy violation was dismissed or removed". https://innotas.atlassian.net/wiki/spaces/~637259f8f48fbd9b62d32bea/pages/8951103522
- 8923873333 [DRAFT] Insights Engine Design (personal space Matt Bekhterev, Sep 24): "The calculated insight records are persisted in the mutation store as "current state"." Out of scope: "insights history (expected to be implemented through a feature of Mutation Store)". https://innotas.atlassian.net/wiki/spaces/~62c70e351bb561c337965841/pages/8923873333
- Comments 8944680977 and 8940322823 (on 8934817805): read via the parent page; quotes in the 8934817805 line above.

Group B: ADRs and explorations (10 read in full; all PSP0; helper skipped a 61,000-character image in 8651472901, text on both sides read)
- 8651472901 Governed - Mutation Substrate (Jul 10): "Decision as the only writer, Authority & Tolerance (warn/block/escalate), Plan = fold(Ledger)"; BRE writes the graph, WRE calls BRE, Nima gates both. Uses "Mutation Substrate", not "Fact Store". Nothing on KITT. https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8651472901
- 8651407373 PI-ADR-0029 (Jul 07): "within the rules (Policy), authorized (Authority), and provable later (Record/Ledger)"; which mechanism answers "within the rules" is "open under R-06". https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8651407373
- 8651046933 PI-ADR-0017 Change Decision is the only writer (Jul 07): "Policy and Authority gate it." and "The only writer; writes down into the Ledger." https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8651046933
- 8651603973 ADR-0019 Business Rule Engine (Sep 23): "A Mutator TX grain — one per (tenant, dimension) — owns all transactional state, is the sole transaction boundary, and is the sole committer." and "Capabilities never write back." https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8651603973
- 8651669507 ADR-0020 Workflow Rule Engine (Oct 23): the WRE is "just another external entity ... submits a new mutation request through ADR-0019's own external entry point"; "the BRE always re-adjudicates." https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8651669507
- 8598781973 ADR-0002 Nima transition (Oct 23): only fact-store mention: "discussion pointed to prioritizing the fact store to avoid cross-product live lookups."; "the API Gateway calls both authorities, compares outcomes". https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8598781973
- 8736768007 Exploration: Working Memory (Aug 02): "Serve preload from the fan-on-write projections, not the store." Nothing on KITT. https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8736768007
- 8652587012 Exploration: Third-Party Integration (Jul 08): "Enforcement requires interposition; interposition requires the substrate to be in the write path before anything commits". Nothing on KITT. https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8652587012
- 8651210756 Exploration: BRE as Ad-Hoc Evaluation Engine (Jul 07): "Submitting an ad-hoc constraint is itself a governed act."; which engine evaluates policy is open across ADR-0008, 0018, 0019. Nothing on KITT. https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8651210756
- 9024241688 Initiative Mapping: Overview (Oct 30) with comment 9067659268: "Data Fabric is the only source of truth. We read customer data only through Data Fabric and never keep a copy of it."; comment: "Mapping isn’t a first class object in Portfolio Intelligence. To me both mutation store and ledger care about changes in domain objects that affect the whole product; meanwhile mapping is specific to this service." (the helper could not confirm the commenter's name). https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9024241688

Group C: governance and policy pages (10 read in full; 2 have empty bodies)
- 8913846435 Epic: rules and policy engine (PortfolioIntelligence, Sep 20): "At P2 the write path calls the same contract before a change commits." and "The verdict never blocks, never writes into an estate tool". Policy engine depends on the ingestion lane: "Detect is the estate event feed, a requirement on the ingestion lane; this epic depends on it and does not build it." https://innotas.atlassian.net/wiki/spaces/PortfolioIntelligence/pages/8913846435
- 8773369857 Epic: Rules & Policy Engine (PSP0, Aug 20): older copy of the page above; "Block and escalate execution stay disabled until P2, then turn on per policy." https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8773369857
- 8773992460 Governance: Rules and Policy Engine (PSP0, Aug 13, author Bhavin Patel): "Whichever engine is chosen, the policy layer does not get rewritten." Conflict: it says all three P0.5 policies are native; the newer epic says only two are confirmed. https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8773992460
- 8751218720 Policy Engine (PSP0): empty body. Nothing on KITT. https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8751218720
- 8950218753 Policy engine (PortfolioIntelligence): empty body. Nothing on KITT. https://innotas.atlassian.net/wiki/spaces/PortfolioIntelligence/pages/8950218753
- 8990523470 Technology Options (personal space Vinay Dandinashivara, Oct 09): "Capabilities do not own a database transaction an outbox could join (every write goes through the Governed Mutator)." and "Open: which component emits mutation entries and when (Q23)". https://innotas.atlassian.net/wiki/spaces/~712020baca42710d354dd4944562b72aa0670e/pages/8990523470
- 8599535618 ADR-0003 Change Tracking sidecar (Aug 18): "CT is used only as a committed-change detector." Portfolios change events feed downstream stores. Nothing on KITT. https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8599535618
- 8614838276 ADR-0014 MCP write mutations as batch jobs (Jul 22): "each task is recorded as a governed Decision, never a silent mutation." The "coordinator job" is the nearest thing to a unit-of-work tracker but is not named that. https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8614838276
- 8614772739 ADR-0013 MCP tool surface (Jul 21): "Reads resolve against the Agentic Store and writes flow through the Decision plane". https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8614772739
- 8607268896 Orchestration & Snapshot Consistency (Jun 28): "HybridSolutions propagates a single correlation ID from the inbound request through to the emitted change". Nothing on KITT. https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8607268896

Group D: UC data-requirement pages (10 read in full; none names KITT, Fact Store, Fact Reader/Writer, Unit of Work or Policy Engine)
- 8861319177 UC2 (Deprecated), 8861253641 UC5 (Deprecated), 8861220882 UC6, 8861155365 UC7, 8861155345 UC3 (Deprecated), 8861057048 UC9, 8980561957 UC2, 8980955161 UC3, 8981184557 UC5 (PortfolioIntelligence copies), 8815312919 UC9 Mapping customer documents: all say Portfolio Intelligence keeps its own record: "Revs, first-raised dates, no-action closes and the policy and authority results are the recommendation record that Portfolio Intelligence owns." Policy limits are held by PI: "Approval ceilings (Priya $500K, Daniel $5M) are entered in Portfolio Intelligence, because neither estate holds a dollar ceiling." UC7: "Nothing here writes to a source system". The pages never map the "recommendation record" to the Fact Store. Verdict: nothing on KITT by name; 8 distinct, 2 copies of deprecated pages. Links pattern: https://innotas.atlassian.net/wiki/spaces/PSP0/pages/<id> (PSP0 ones) and https://innotas.atlassian.net/wiki/spaces/PortfolioIntelligence/pages/<id> (the three "Insights & Data" ones).

### 2. Enrichment HLD (9054224386) read in full, 52,263 of 52,263 characters
https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9054224386 (Arrow, Draft v0.4, Oct 29 2026)
- Sections: 1 Purpose; 2 Goals and non-goals; 3 Domain model; 4 Context; 5 Consumer API; 6 Components (6.1 Query Planner, 6.2 Data Stream Client, 6.3 Stitching, 6.4 Data Stream Server, 6.5 Data Fabric Data Stream Server, 6.6 shared scaffolding, 6.7 Data Stream DSL); 7 Upstream contracts (7.1 PI Ontology, 7.2 Ontology Router, 7.3 Identity Translation); 8 Key flows (8.1 by ids, 8.2 discovery, 8.3 Policy Governance read and consistency); 9 Deployment; 10 Cross-cutting (10.1 targets, 10.2 auth); 11 Alternatives; 12 Open questions.
- The words KITT, Fact Store, Mutation Store, Fact Reader, Fact Writer, Unit of Work, Matrix, Aurora, Keystone and Nima are NOT in the page (helper counted 0 for each). Verdict: nothing on KITT.
- What it does say: "Enrichment is the **read path** of the Service Fabric."; non-goal "Writing data (all writes go through the Governed Mutator)."; "Being a data store. Enrichment is stateless apart from caches."
- Callers: "**Policy Governance** ... Context lookup during policy evaluation (WRE trigger); needs data consistent with a given event" and "Enrichment is an **in-process API**, not a network API. It is a library hosted in the Gateway and Policy Governance hosts."
- Policy read rule: "v1 does **not** guarantee that a read reflects a specific preceding write." because "The Engine does not run in real time."
- Dependencies: "Enrichment depends **upward** on the Ontology Router (mappings), **sideways** on Identity Translation (ids), and **downward** on the Data Stream Servers (data)." Identity Translation: "Ownership is unknown and hosting is undecided."
- Open questions: Q11 "How does Policy Governance consume Enrichment?" (open); Q7 "Who builds the Data Fabric Data Stream Server (and later the Jira adapter): this team or another?" (open); partly open: Q2 identity owner/hosting, Q4 how mappings are authored and stored, Q6 Engine call pattern; Q1, Q3, Q5, Q8, Q9, Q10, Q12, Q14 resolved; the table has no Q13.
- Compare with the Nov 4 transcript (second pass, section D): Arrow thought the Fact Reader uses Enrichment; this HLD never mentions the Fact Reader, which fits KITT's answer that "we have not had any discussions about the fact reader consuming enrichment directly."

### 3. Glean "policy SDK" followed to the cursor limit
Pages followed: offset 0 (29 shown earlier), 30 (20 hits), 50 (30 hits), 80 (30 hits) = 109 hits seen ˢʳᶜ. A further cursor (offset 110) was still offered; I stopped because the last two pages were almost all unrelated (AWS SDK READMEs and CHANGELOGs, HR policy PDFs, Cognos "Set Policy", IntelliJ SDK setup). Fix: follow the cursor again only if exact-phrase completeness matters. Further substantive hits (search excerpts only, not opened):
- Slack #temp-p1-get-app-running, Ryan Niemeyer, 2026-11-06: "Sharing this doc about fact store usage. We know that some things will likely change, but our goal is to get it merged into main today or Monday, so folks can start to use it." https://planview.slack.com/archives/C0CFFV9NLLQ/p1793975459270369 (the document itself was not linked in the excerpt; this may be the doc that answers the Fact Reader/Writer design gap; ⁱⁿᶠ). Fix: open the thread and ask Ryan Niemeyer for the doc.
- Gateway API Approach: Integrating Capabilities, Consistency Orchestrator and Generic Entity Endpoint (Matrix, 2026-11-05): "instead we can like let the capability teams or the domains itself have this routes and paths configured in the SDK and then once we inject the SDK itself." https://planview.sharepoint.com/sites/PlanviewOne/_layouts/15/Doc.aspx?sourcedoc=%7BCB24D5F3-9508-48C3-BF29-69B8A4162354%7D&file=Gateway+API+Approach_+Integrating+Capabilities%2C+Consistency+Orchestrator+and+Generic+Entity+Endpoint.docx&action=default&mobileredirect=true&web=1
- Scope for Gateway - Prep for the meeting with Matrix (2026-10-19): "tools, again, like policy governance, SDK for next and expose SPIs, we need to define the way." https://planview.sharepoint.com/sites/PlanviewOne/_layouts/15/Doc.aspx?sourcedoc=%7BFE5C6CC5-CEA2-486B-8FCF-8CC4DA10C6ED%7D&file=Scope+for+Gateway+-+Prep+for+the+meeting+with+Matrix.docx&action=default&mobileredirect=true&web=1
- Contd. Gateway Journey Mapping - 2 (2026-10-22): "that governance check and this policy check, whatever comes in middle, that will be done by some other component, some other SDK." https://planview.sharepoint.com/sites/PlanviewOne/_layouts/15/Doc.aspx?sourcedoc=%7BFE3F9B6F-0436-4788-82F3-F8CD7C934681%7D&file=Contd.+Gateway+Journey+Mapping+-+2.docx&action=default&mobileredirect=true&web=1
- Aligning on contracts and interfaces between Arrow and Matrix (2026-11-04): "we will store the mapping within the identity translation, there will be a SDK, right?" https://planview.sharepoint.com/sites/PlanviewOne/_layouts/15/Doc.aspx?sourcedoc=%7B6ECDF1EF-CF7D-4414-B75F-CCDE60660FC7%7D&file=Aligning+on+contracts+and+interfaces+between+Arrow+and+Matrix.docx&action=default&mobileredirect=true&web=1
- Outcome management API contract (Matrix, 2026-11-05): "the front end will directly call the gateway and we will kind of like call the SDK that you guys are building." https://planview.sharepoint.com/sites/PlanviewOne/_layouts/15/Doc.aspx?sourcedoc=%7BABAE5C8C-54BC-4B44-99C9-B18DE2571D62%7D&file=Outcome+management+API+contract++.docx&action=default&mobileredirect=true&web=1
- Using the Capability Templates (PlanviewOne, Vince Rimkus, 2026-10-23): a capability domain folder has "Svc.Builder write side", "Svc.Retriever read side", "Svc.Sdk client for other domains: gRPC and REST channels". https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/9049931777
- #team-kitt 2026-09-02: Elijah Manor posted the Governance in PI page (8823668737); Josh Bush: "Silly us, looking in the 13th workstream, Startup -> build -> Policy Engine." https://planview.slack.com/archives/C0BLM0R93QW/p1788381107263649
- Still no Confluence page titled "policy SDK".

### 4. Deduped counts for the two text searches
- "Fact Reader" OR "Fact Writer": 84 results. "Mutation Store": 54 results. In both: 17. Unique: 121 (80 pages, 36 attachments, 4 comments, 1 diagram) ˢʳᶜ (counted by script from the two saved result files).
- The 36 attachments are mostly "Personal Insights.pdf" files plus old ChangePoint/R&D files; I did not open them (titles show no KITT relevance). The remaining unique non-attachment items are 85 (80 pages, 4 comments, 1 diagram).
- Opened or read in some form across all passes (this run): first-pass pages, second-pass 7 pages plus 1 partial, third-pass 37 pages plus 1 partial, and 3 comments. I did not open every one of the 85: the unopened ones are old unrelated pages (ChangePoint, R&D, E1 Cloud Infra, PD tooling, Abbott Nutrition meeting notes, ADR-0004/0010/0014 GitOps/Metaverse/tooling ADRs, Aurora ADR-0021 full page, ADR-0023, ADR-0027 full page, Starter Guide, UX requirements, Decision Records index, WS3 page, Portfolios DB background, ADR-0007, Nima Demo Recap). Fix: say if any of those should be read; ADR-0023 and ADR-0027 and the Aurora ADR-0021 matter most to KITT and I have only their Glean snippets.

### Counts for this pass
- Flagged items read in full: 37 pages + Enrichment HLD (38) + 3 comments through their parent pages. Not fully readable: 1 draw.io attachment (404 as a page; summary only).
- Added something on the Fact Store/Mutation Store, Fact Reader/Writer, policy or who-calls-whom: 7 (group A) + 6 strongly (8651407373, 8651046933, 8651603973, 8651669507, 8598781973, 9024241688) + 8 (group C) + 8 distinct (group D, policy/record ownership only) + the HLD = 30.
- Nothing on KITT by name: all 38 (0 pages name KITT); "nothing at all on the asked topics" were 2 empty pages and group B's 3 explorations/ADR pages that only touch policy indirectly.
- New Unit of Work finding: none. The Unit of Work Tracker still appears only in the PI_Architecture_Overview deck, the Matrix deck and the #team-kitt threads.

## Fourth pass (run 2026-11-10)

### 1. The 36 attachments: could NOT be opened with the tools available
- Tried: Glean read_document on 3 of the attachment links (a Personal Insights PDF, the hermeneutic prompting paper, a ChangePoint docx) -> all three returned `LINK_NEEDS_AUTH` ("Glean had issues fetching the content of https://innotas.atlassian.net/wiki/pages/viewpageattachments.action?..."). Atlassian getConfluencePage on attachment id 8651964430 -> `404 NOT_FOUND "Cannot find a page with id [8651964430]"`. CQL `id = 8651964430` with expand body -> 0 hits. The Atlassian "fetch" tool only takes a page or issue ARI. So no attachment text could be downloaded. Fix: ask for a file download by someone with Confluence access, or an attachment-download tool.
- What I can say, from the roughly 350-character text excerpt that Confluence search returned for each (read by script, 0 of 36 mention KITT, Fact Store, Fact Reader, Fact Writer, Mutation or policy in that excerpt) ˢʳᶜ. This is excerpt-only, not a full read:
  - 24 "Personal Insights" PDFs (PS-P0, Jun 15 to Jul 07 2026), one per person, a strengths assessment (excerpt starts "Personal Insights Restorative Josh Bush ..."): Josh Bush, Marcus Klein, Dominique Trimino, Scott Morton, Manpreet Kaur (x2), Erik Lundberg (x2), Steffen Pingel (x2), Aaron Luther (x2), Alex Glabman (x2), Dan Smith (x2), Daniel Rubinstein (x2), Darren Martin (x2), Eric Totte (x2), Krishna Kumar P (x2). Nothing relevant to the Fact Store or KITT in the excerpt. These are personal profiles of named colleagues; I did not try to read more of them.
  - 3 ChangePoint automation docs (Matthew Rack, Aug 24 2023): "AUTOMATION SCRIPT CREATION, DEBUGGING, AND MAINTENANCE", "Ranorex Information", "ChangePoint GUI Based Automation (Start Here)". Nothing relevant.
  - 4 sentiment-prediction CSVs (R&D, Aug 2022): Ideas_Development, Aurora_Sprint_Board_comments, LK_Web, LK_Web_DIV. Nothing relevant.
  - 4 ANVI admin markdown files (Planview Development): ANVI_ADMIN_WINDOWS_SETUP_GUIDE.md (x2 versions) and ANVI_ADMIN_TESTS.md (x2 versions). Nothing relevant.
  - 1 paper: "Prompting meaning: a hermeneutic approach to optimising prompt engineering" (AI & SOCIETY, R&D, 2023). Nothing relevant.
- Why they matched the text search at all: unknown. The search is loose; none of the excerpts contains the searched words. ⁱⁿᶠ
- Counts: 36 attachments, 0 opened in full, 36 classified from excerpts, 0 relevant.

### 2. The six Matrix/Gateway SharePoint transcripts, read in full
Method: Glean read_document returned all six (616,499 characters, saved to one file). Four Sonnet helpers (effort medium) each read their share in full in spans and gave quotes with offsets. I then ran every quote I use below through python `find()` on the saved file myself: all 31 quotes I checked were found word for word ˢʳᶜ (offsets are positions in that combined file; the transcripts are auto-generated, so spellings such as "fax store" are the transcript's own). I did not verify the helpers' speaker names, so I name speakers only where the quote itself or the document's meeting title makes it clear. The helpers confirmed they read every character of their ranges ⁱⁿᶠ (their statement, not mine). The word "KITT" appears in the whole file once (offset 231937, inside Contd. Gateway Journey Mapping - 2).
Links (all https://planview.sharepoint.com/...): see the "policy SDK" list in the Third pass for the five found via search; the sixth is the same site.

Transcript 1: Gateway - API and MCP (Daniel Rubinstein with the Matrix team, 2026-10-07; helper counts 28 passages on the topics)
- Fact Writer in slice zero: "the first phase is basically call the fact writer, you like wait for the factor writer to commit" (offset 52972).
- Where Fact Reader sits: "I defined a composed component called Service Fabric Reader, which is your responsibility." (54969).
- Unit of Work: "unit of of work tracker was created only for mutation store" (49959) and "unit of work tracker is basically for my consideration is not specific for that capability." (50028).
- Matrix owns the orchestrator: "consistency orchestrator is totally the as a the composed component is responsibility of this team." (50450).
- Nothing on KITT by name.

Transcript 2: Scope for Gateway - Prep for the meeting with Matrix (2026-10-13)
- Reader today: "This is why you see the service fabric reader is only contains fact reader." (132564).
- Unit of Work later: "the unit of work in the future going to be a graph." (133151).
- Nothing on KITT by name.

Transcript 3: Contd. Gateway Journey Mapping - 2 (Manpreet Kaur's workshop with the Matrix team, 2026-10-22)
- Which team owns the Fact Store (the only place "KITT" is spoken): "The team name is Fact Store." (231032) and then "Team name is Kit KITT." (231920). Note the transcript is garbled around here ("Elijah", "Aaliyah"); who said which line is not clear. ⁱⁿᶠ
- What the store holds: "the exposures and risks are stored in the fact store" (177205); "I think fact store will only store the IDs within the PI architecture or PI system." (197310); "Now, as per my understanding, Fact Store will not have all the initiatives of that customer. It will only have those initiatives which have mapped with an outcome." (241589).
- Read chain: "then they will call the query planner and query planner will call the fact reader. Fact reader will send us the data." (182540).
- Policy to Fact Store, internal and not through the Gateway: "So, so policy governance already has conveyed this information to fact store." (226831) and "No, internal, internal, yeah." (227386).
- Open contract question (offset 244698): "I think the most crucial part here will be what will fact store return us." (I verified this offset by the helper's report only, not by my own find(). ⁱⁿᶠ)

Transcript 4: Aligning on contracts and interfaces between Arrow and Matrix (2026-11-04)
- "I don't think it's the fact fact reader that will directly have a dependency to enrichment." (303889).
- "fact reader is a usable component which is used inside service fabric gateway and other places" (304968).
- "Fact reader might not have a direct dependency to enrichment, but gateway needs to combine fact reader and the enrichment" (307270).
- Matches KITT's own statement in the Nov 4 Factreader transcript (second pass) and the Enrichment HLD, which never mentions the Fact Reader.

Transcript 5: Outcome management API contract (Arrow and Aurora, 2026-11-03)
- Who owns the SDK: "The fact store team, that's Elijah's team, and they will also, as everybody else, build an SDK, which we will use for storing and reading." (384321). This is the only place the Fact Store team is tied to a named person, Elijah (Manor, per the Org page).
- Disagreement about whether the Gateway should know the Fact Store: "I don't think the gate press should know anything about the fax store." (399162) against "Like we care for writing to the fact store and reading from it. And we do that using their SDKs. You don't really need to know that it exists." (399756).
- Local stand-in: "While we're developing, we're going to create in Postgres, probably, so it's both, but probably in the end, the factor." (433260).
- "Yeah, everything should be stored in the fact store except blobs" (435928).
- Unit of Work and the orchestrator: "Unit of work tracker, yeah." (444309) and "I think the whole consistency orchestrator is sort of a block box for us right now." (found at offset 444707 by my find(); the helper reported 444562 for the start of its longer quote).

Transcript 6: Gateway API Approach: Integrating Capabilities, Consistency Orchestrator and Generic Entity Endpoint (Nov 04 2026, Daniel Rubinstein with the Gateway team)
- Gateway talks to the Fact Store directly for generic entity reads and writes: "This endpoint is, let's call it generic endpoint for getting any entity directly from the database, from the fact store, and should be handled by gateway." (509558).
- Capabilities follow the Fact Store, they do not write to it: "Correct capabilities are CQRS services that follow the fact store." (561169) and "It's actually the system of record." (561313).
- Reader and writer exposed as shareable components: "Those are the components, the shareable components that need to be going to be exposed to the gateway." (549662); "First fact writer is the write pass and fact reader is the read pass." (568015).
- Capabilities should not sit in front of writes: "outcome capability is a proxy to FactWriter, so we can remove that." (560560).
- Nothing on KITT by name; the "Consistency Orchestrator" appears only in the title.

Net result: the six transcripts name KITT once. They say who depends on whom: Gateway (Matrix) calls the Fact Writer/Reader (KITT's modules) directly for generic entity endpoints, and capability SDKs call them for their own entities; the Fact Store team is Elijah's team; the Unit of Work Tracker has no confirmed owner.

### 3. The doc Ryan Niemeyer shared on 2026-11-06
- Found. Slack message, #temp-p1-get-app-running, Ryan Niemeyer, 2026-11-06 09:30:59 EST: "Sharing this doc about fact store usage. We know that some things will likely change, but our goal is to get it merged into main today or Monday, so folks can start to use it." Link https://planview.slack.com/archives/C0CFFV9NLLQ/p1793975459270369 . Thread has no replies; reactions: thank_you (2). Attached file: "Using facts.html" (Slack file id F0CFCPQRDH9, 27.6 KB). I read the Slack message with slack_read_thread and the whole file with slack_read_file, so every quote below is from the raw file I read this run ˢʳᶜ.
- Where it came from: the file's saved-from line is `file:///Users/rniemeyer/Code/Planview/Policy/docs/using-facts.html` (Ryan's laptop; page title "Using facts"; eyebrow "Policy playground · facts"). It ends: "Source of truth: Planview.Capabilities/domains/factstore/GUIDE.md. How the pieces behave at runtime is in design-notes.md." It also links to write-path.html and design-notes.md as local files; those two were not shared and I did not find them. Fix: ask Ryan Niemeyer for write-path.html and design-notes.md, or read GUIDE.md in the Planview.Capabilities repo (private GitHub, SSO 403 earlier).
- What it says (the Fact Store SDK as seen by a consumer):
  - Definition: "A fact is a record with an id, a version and typed fields, stored per tenant. Define the record, register it, then read and write it through the fact store SDK."
  - Registration: `builder.RegisterFact<PolicyFact>();   // sent to the Metadata Store at startup`.
  - Host setup: "Reference Planview.Capabilities.FactStore.Sdk, add the launcher tags, and register the tenant the request acts for." Tags: `factstore metadata sdk storage postgresql      # add Metaverse.Client or Metaverse.Server to write; servicebus kafka for events`.
  - Tenant: "No call takes a tenant. The SDK reads it from ITenantContext."
  - Write door: "Inject IFactWriter, or IFactClient to read and write. Both need Orleans." Several facts in one transaction: `IFactBatch batch = facts.CreateBatch();`.
  - Write results: Committed, Rejected, Failed, "Unknown: no answer in time; it may have committed, so read before you retry". A Rejected result says why: "NotFound, Conflict (the fact changed since the version you hold, so read it again), Invalid or Denied."
  - Read door: "Inject IFactReader. It reads from the replica and needs storage postgresql, not Orleans." Also: "A version is a snapshot id, so it jumps (not 1, 2, 3), and facts changed together share it. The revision is the per-fact change count."
  - Query: "reader.Query<T>() is an IQueryable over the replica. The whole query runs as one SQL statement for the current tenant."
  - Events: "Each commit publishes one event with every changed fact, to the Kafka topic factstore.events. Delivery is at least once, so a handler must be idempotent." Example consumer `PolicyChangeConsumer` filters `c.FactType == "policy"`, registered with `FactEventFeed.Add<PolicyChangeConsumer>(builder, "policy-evaluation", groupId: "policy-evaluation")`.
- Who depends on whom, from the doc: policy code (policy-playground, namespace "policy") uses the Fact Store SDK to write and read `PolicyFact` and `EvaluationRunFact`, and subscribes to Fact Store events to evaluate policies. This is the first concrete statement of the Fact Reader/Writer API that I found, and it answers the Fact Reader/Writer design gap (it is a usage guide, not a design page).
- Glean searches for the likely title: `"Using facts" write-path design-notes factstore GUIDE` (after 2026-11-01) -> 3 hits (the Slack post, "Our understanding of flow for Enrichment needs a discussion", "Outcome management API contract"); no Confluence page or SharePoint file titled "Using facts" found. The doc exists only as the Slack attachment (and, per its footer, in the repo as GUIDE.md). ˢʳᶜ
- New lead found by that search, not opened (excerpt only): SharePoint "Our understanding of flow for Enrichment needs a discussion" (Arrow folder, updated 2026-11-09), https://planview.sharepoint.com/sites/PlanviewOne/_layouts/15/Doc.aspx?sourcedoc=%7B18B6A0FB-0E01-4716-AA29-D48283F5EA73%7D&file=Our+understanding+of+flow+for+Enrichment+needs+a+discussion.docx&action=default&mobileredirect=true&web=1 . Excerpt: "Think about it fact reader. It's only need, it know how to read from system of record, correct?" and "we actually using fact reader again, fact writer." Fix: read it in full next.

### Counts for this pass
- Attachments: 36 listed, 0 opened (tools cannot download them; exact errors above), 36 classified from search excerpts, 0 relevant.
- Transcripts: 6 of 6 read in full by 4 helpers; 31 quotes re-checked by me with find() on the saved file, 31 found, 0 missing; 1 quote not re-checked by me and marked.
- Ryan Niemeyer's doc: found and read in full (Using facts.html, 27.6 KB); linked docs write-path.html and design-notes.md not found.
