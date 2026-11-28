# 5-docs: What KITT is building, from Confluence (read 2026-11-10)

Base link for all pages: https://innotas.atlassian.net/wiki  (page ids below). Every point: ˢʳᶜ = page opened this session; ⁱⁿᶠ = my reading, not stated by a page.

## What KITT is building (plain explanation, each point with short exact quote + link)
- KITT is one of ten "foundation capabilities" teams. Its areas are listed as Governance, "Rules & Policy", "Mutation Store". [Org Structure](https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698) ˢʳᶜ
- Its lead is Elijah Manor; its product manager is Bhavin Patel. [Org Structure](https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698) ˢʳᶜ
- The thing at the centre is the Fact Store: "authoritative fact system of record and single write substrate" for Project 2030 (the PlanviewOne rebuild). [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Plain meaning: one place where every platform write goes through, in order, per customer environment ("tenant"). Quote: "the single write pass" and "each tenant is standalone". [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- It is meant to replace today's systems of record (AdaptiveWork on Oracle, Portfolios on SQL Server) over time, but that is a later decision: "a downstream consequence, sequenced by separate decisions". [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- It stores facts only: "It is not the calculation store." Each capability keeps its own derived data. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- It is not governance: "It’s the write path, not the governance path." Governance (rule engines, authorization) runs on top of it. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- The second KITT job is the Policy Engine for Portfolio Intelligence (PI): "evaluates information against customer-defined policies". [Governance in PI](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737) ˢʳᶜ
- Plain meaning: "When something happens or reaches a condition, then take an approved response." [Governance in PI](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737) ˢʳᶜ
- First version only warns: "should warn and recommend. It should not automatically block work". [Governance in PI](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737) ˢʳᶜ
- KITT's Fact Reader and Fact Writer are the read and write doors to the Fact Store (named on other teams' dependency rows). [Nebula plan](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543) ˢʳᶜ
- Whether those pages (ADR-0021, Governance in PI) were written by KITT is not stated; authors are Daniel Rubinstein and Bhavin Patel. ⁱⁿᶠ (author names only seen in page metadata). Fix: ask Elijah Manor which pages KITT owns.

## Parts and design so far
- Fact Store has a "metadata store plus many tenant-sharded relational data stores". [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Metadata store: tracks which tenant lives in which data store; "routing/metadata only, never tenant data". Technology not chosen yet (DynamoDB, S3, ElastiCache named as candidates). [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Data stores: PostgreSQL. A "group" (a set of tenants) sits in exactly one store; about 200 groups per store. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Each customer can add custom fields, kept in a "_CUSTOM" table with three JSONB columns. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Write path, four steps: resolve tenant, serialised write pass, replicate to at most two read replicas, then "Emit an absolute-value fact event". [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Reads come only from replicas: "Reads are never served from the writing (primary) node". [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Row-level security: per-table "_Secured" views so a read returns only rows the person may see; permissions come from the Nima authorization system. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Moving a group between stores: bulk export, catch-up, freeze writes, atomic switch, resume, clean up. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- ADR-0021 status is PROPOSED. Open questions listed: group sizing, group split, fleet operations, bulk import lane, metadata store technology, secured-view policy, legacy supersession. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Related proposal (author Moshe Torban, not stated as KITT): "Capture enrichment at the commit through registered packages". The Fact Store acts as "host": it runs each capability's small "package" at commit, reads once, and writes notifications to an "outbox" table that a "relay" publishes to an event stream. Status PROPOSED. [ADR-0030](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9053306899) ˢʳᶜ
- ADR-0030 lists ten open questions, all owner "TBD". [ADR-0030](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9053306899) ˢʳᶜ
- Policy Engine design: one generic policy shape (ID, name, type, owner, status, version, scope, target object, trigger, condition, threshold, severity, response). [Governance in PI](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737) ˢʳᶜ
- Policy results: Pass, Warn, Noncompliant, Conditional, Unknown. "The system should not report a false pass when required data is missing or stale." [Governance in PI](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737) ˢʳᶜ
- Policy lifecycle: Draft, In review, Active, Paused, Retired; each change makes a new version. [Governance in PI](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737) ˢʳᶜ
- Naming rule on that page: use "Policy Engine"; avoid "Rule Engine". [Governance in PI](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737) ˢʳᶜ
- Slice 1 (first build) has one policy, the Outcome Alignment Policy: "Every in-scope initiative should have one or more valid linked outcomes." Binary Pass/Fail, warn-only. [S1 - Policies](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802) ˢʳᶜ
- Slice 1 has 15 story pages (B3-1 to B3-6 policy object; C2-1 to C2-9 evaluation). [S1 - Policies](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802) ˢʳᶜ
- Slice 1 open questions include: final policy storage and retrieval API, which team owns the evaluation run id, which team owns the append-only ledger record. [S1 - Policies](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802) ˢʳᶜ
- Read-initiatives flow (draft diagram): "KITT - Fact Reader" and "KITT - Fact Store" give saved facts to Nebula's mapping step. [Live doc 2026-11-06](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9096331265) ˢʳᶜ

## Upstreams, downstreams, other teams and people
- Team members (from the org table): lead Elijah Manor; members Ryan Baumgardner, Stuart Will, Shawn LaCroix, Eric Totte, Andre Richardson, Ryan Niemeyer; PM Bhavin Patel. [Org Structure](https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698) ˢʳᶜ
- Josh Bush and Darren Martin are not in that KITT column. Both appear as "Votes For" on ADR-0021. Fix: ask Elijah where they sit. [Org Structure](https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698), [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Nima (authorization): upstream of KITT for permissions; "Nima is the authority". [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Keystone team: area Authentication / Authorization (lead John Mathis). [Org Structure](https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698) ˢʳᶜ ⁱⁿᶠ (link to Nima not stated on that page). Fix: ask whether Keystone owns Nima.
- Downstream of the Fact Store: capability calculation stores, read models (GMD, Outcome Graph), and Data Fabric / Snowflake for analytics, fed by fact events. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- Nebula (Insight Engine, Ontology Mapping) depends on KITT: Opportunities stored in the Fact Store; policy-violation events from "KITT: Policy Governance"; "Fact Reader and Fact Writer, Fact Store". [Nebula plan](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543) ˢʳᶜ
- The Nebula plan marks several KITT dependencies "(inferred)" and says: "Confirm with KITT before starting so we do not build against a moving shape." [Nebula plan](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543) ˢʳᶜ
- Aurora team (Ontology; Outcome Management; lead Viktor Gustafsson): reads outcomes via KITT; Nebula plan names "Aurora: Outcomes". [Org Structure](https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698), [Nebula plan](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543) ˢʳᶜ
- Matrix team (Gateway, REST API & MCP; lead Chaitanya N): Gateway sits in front of KITT reads. [Org Structure](https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698), [Live doc](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9096331265) ˢʳᶜ
- Arrow team (Ingestion, Arrow Flight; Enrichment): in the read flow, enrichment sits beside the Fact Reader. [Live doc](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9096331265) ˢʳᶜ
- Catapult team (Decision Queue UI): consumes Opportunities. [Org Structure](https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698), [Nebula plan](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543) ˢʳᶜ
- Cerebro team owns Ledger: "Owner Cerebro Team". The Ledger is "the immutable, append-only record of every governed decision". Policy results can be emitted to it. [Ledger HLD](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9031942157), [S1-G](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8864235521), [S1 C2-8](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8972697687) ˢʳᶜ (title/summary only for S1-G and C2-8)
- Lumen team: area "Unit Of Work Tracker" (lead Oren Tamam). So Unit of Work is listed under Lumen, not KITT. [Org Structure](https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698) ˢʳᶜ
- Other people on ADR-0021: author Daniel Rubinstein; voters Matt Muyres, Doug Neiner; confidence poll includes Aaron Luther, Jordi Boehme, Steffen Pingel, Rithwik Anand. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ

## Key terms (term: plain meaning, link)
- Fact Store: the one write-and-record system for platform data. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850)
- Mutation Store: KITT's area name on the org page; Fact Store appears to be its newer name. ⁱⁿᶠ (the Confluence pages I read do not state the rename). Fix: confirm with Elijah. [Org Structure](https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698)
- Fact: a saved record of data ("the mutations"). [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850)
- Tenant: one customer in one environment. Group: a set of tenants stored together (a storage grouping only). [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850)
- Write pass: the single ordered step every write goes through. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850)
- System of record (SoR): the place treated as the true copy. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850)
- Nima: the authorization system whose permissions the store enforces. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850)
- Change record / Notification / Host / Package / Outbox / Relay: defined in a table on [ADR-0030](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9053306899).
- Policy Engine: if-then checks on portfolio data with an explained result. [Governance in PI](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737)
- Atomic check: one policy test on one item using its current data. [Governance in PI](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737)
- Initiative / Outcome: work item and the result it should serve; many-to-many link. [S1 - Policies](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802)
- Ledger: append-only record of decisions (Cerebro). [S1-G](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8864235521)
- Unit of Work: no definition found in the pages read. See Gaps.
- WBS: appears in the live doc ("Transform Common WBS to PI Initiatives"); not defined there. [Live doc](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9096331265)

## Progress (dated, linked)
- 2026-07-09: ADR-0021 dated (author Daniel Rubinstein); last updated 2026-10-23; status PROPOSED, 5 "Votes For". [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850) ˢʳᶜ
- 2026-07-20: ADR-0008 (Topaz as policy engine) marked "Rejected — 2026-07-20" in search summary. [ADR-0008](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8602877955) ˢʳᶜ (summary only, page not opened)
- 2026-10-06: Slice 1 policy story pages show "NOT STARTED" in their summaries. [e.g. S1 C2-3](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8972861460) ˢʳᶜ (summary only)
- 2026-10-06: "S1 - Policies" status "IN PROGRESS". [S1 - Policies](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802) ˢʳᶜ
- Conflict: the S1-C page summary says "C2 - Policy Evaluation - Bhavin Patel DONE". [S1-C](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8863744033) ˢʳᶜ (summary only). Fix: open that page and the story pages to reconcile.
- 2026-10-16: Governance in PI page last updated. [link](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737) ˢʳᶜ
- 2026-11-01: ADR-0030 last updated, PROPOSED. [link](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9053306899) ˢʳᶜ
- 2026-11-06: Nebula plan: all Insight Engine cards "NEW REQUESTS", "unassigned", "size 0"; KITT event contract "may not exist yet". [Nebula plan](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543) ˢʳᶜ
- 2026-11-10: Org Structure page last updated. [link](https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698) ˢʳᶜ
- Nothing in the pages read says the Fact Store is built or running. ⁱⁿᶠ (absence in the pages read). Fix: check code repo (Planview.Capabilities) and Slack #team-kitt.

## Pages read (title, space, last updated, link) and pages left out with reason
Read in full:
- Org Structure - Foundation Capabilities, PlanviewOne, 2026-11-10 (shown as "about 3 hours ago"): https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698
- ADR-0021 Fact Store, PS-P0 (PSP0), Oct 23 2026: https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850
- ADR-0030 Capture enrichment at the commit, PSP0, Nov 01 2026: https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9053306899
- Governance in PI: Definition, Policy Engine, and MVP Scope, PSP0, Oct 16 2026: https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737
- S1 - Policies, PSP0, Oct 06 2026: https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802
- Nebula Execution Plan: Support the Skeleton Initiative - Insights, PSP0, Nov 06 2026: https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543
- Untitled live doc 2026-11-06 (sequence diagrams), PSP0, Nov 06 2026: https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9096331265
- Policy engine (PortfolioIntelligence), Sep 29 2026: https://innotas.atlassian.net/wiki/spaces/PortfolioIntelligence/pages/8950218753 (body empty)
Seen by title/summary only (not opened): S1-G Record the Platform Ledger (8864235521), Ledger Overview and HLD (9031942157), S1-C Evaluate Initiative vs Policy (8863744033), S1 B3-x / C2-x story pages, ADR-0008, Governed Mutation Substrate (8651472901), Exploration: Governed Mutation Under Agentic Write Load (8650653706), Epic: Rules & Policy Engine (8773369857, 8913846435), Governance: Rules and Policy Engine (8773992460).
Left out, reason:
- ADR-0019 Business Rule Engine, ADR-0020 Workflow Rule Engine, ADR-0002, ADR-0033, ADR-0034: governance/identity neighbours; not opened, to stay within scope. Fix: read them next if Jackson wants the rule-engine design.
- Ledger SDK/LLD pages, concept-demo notes, Initiative Mapping pages, Enrichment HLD/LLD: other teams' work (Cerebro, research, Nebula, Arrow).
- Personal-space pages "Team\Component Dependencies" (Oleksii Mohylin): outside the three named spaces; Glean snippets show KITT "Fact Store/Fact Writer" and "Policy governance" rows, not opened.
- SharePoint "Matrix-Team-Overview" and "TechnicalRoadmap": not Confluence; Glean snippets mention "KITT: fact reader and writer, write path, Owner open: Unit of…". Not opened.

## Gaps
- "Unit of Work": no Confluence page defining it found; only the org table (Lumen area). CQL title/text search for "Unit of Work" returned no page about it. Fix: ask Elijah or read the Matrix overview deck.
- No page titled "KITT" and no KITT team home page found in PSP0, PlanviewOne, PortfolioIntelligence (CQL on title ~ "KITT" returned none). Fix: ask for the team space or read Slack #team-kitt.
- No page found for the "Fact Reader"/"Fact Writer" design by name. Fix: search GitHub ps-p0/Planview.Capabilities.
- CQL `text ~ "KITT"` returned few pages; search may be incomplete. Fix: browse the PlanviewOne space tree.
- Page last-updated dates are as shown by the tool (some "about 3 hours ago"); I converted to 2026-11-10.
- Glean returned an AI-generated "Team Activity Digest" claiming Slack renamed Mutation Store to Fact Store; AI-generated, unverified, not used as fact.
