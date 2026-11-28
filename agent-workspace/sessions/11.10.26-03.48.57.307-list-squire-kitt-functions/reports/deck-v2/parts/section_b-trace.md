# Trace for section b (source heading "2. What KITT is building, explained", 15 points)

After the fit split the section is slides b1-b5 (points 1-3, 4-6 as 5,6,4, 7-9, 10-12, 13-15). Row labels use the new slide ids; "b2/b3" and "b3/b4" mean the context or terms line now on one of the two. Several quotes now sit inline in the point text; plain lines were removed where the terms line carries the meaning.

Gaps files checked: `5-docs-gaps.md`, `2-slack-gaps.md`, `3-teams-gaps.md`, `4-github-gaps.md` (searched for ADR-0021, ADR-0030, Governance in PI, Fact Reader and Writer, Slice 1, deterministic). None corrects a point in this section. The one-policy-or-two difference for Slice 1 is shown in Part 3 and on slide s1-4, not settled here. The 2026-11-04 transcript's gaps entry (`5-docs-gaps.md` D) adds detail beyond the source point; not used, since the point is retold as the source page words it.

| Slide: sentence | Source words | File |
|---|---|---|
| b1 context: describes one place where every change the platform makes goes through, in order, for each customer | `One place where every platform write goes through, in order, per customer environment` | kitt-catch-up.html |
| b1 context: it holds facts only | `Facts only.` | kitt-catch-up.html |
| b1 context: the route for saving changes, not the route for governance | `It’s the write path, not the governance path.` | kitt-catch-up.html |
| b1 point 1 (What it is): one place ... for each customer environment (a "tenant") | `per customer environment (a ` | kitt-catch-up.html |
| b1 point 1: The page also says "each tenant is standalone" | `each tenant is standalone` | kitt-catch-up.html |
| b1 point 1 quote: the single write pass | `the single write pass` | kitt-catch-up.html |
| b1 point 2 (What it stores): Facts only. | `Facts only.` | kitt-catch-up.html |
| b1 point 2: Each capability keeps its own derived data | `Each capability keeps its own derived data.` | kitt-catch-up.html |
| b1 point 2 quote: It is not the calculation store. | `It is not the calculation store.` | kitt-catch-up.html |
| b1 point 3 (What it is not): Rule engines and authorization run on top of it | `Rule engines and authorization run on top of it.` | kitt-catch-up.html |
| b1 point 3 quote | `It’s the write path, not the governance path.` | kitt-catch-up.html |
| b2 point 4: Over time it is meant to replace today's systems of record (AdaptiveWork on Oracle, Portfolios on SQL Server) | `Over time it is meant to replace` | kitt-catch-up.html |
| b2 point 4: systems named | `today's systems of record (AdaptiveWork on Oracle, Portfolios on SQL Server)` | kitt-catch-up.html |
| b2 point 4: but that is later | `but that is later:` | kitt-catch-up.html |
| b2 point 4 quote | `a downstream consequence, sequenced by separate decisions` | kitt-catch-up.html |
| b1 terms: Fact Store = the one write-and-record system for platform data | `Fact Store: the one write-and-record system for platform data.` | 5-docs.md |
| b1 terms: ADR = a written design decision; still marked PROPOSED | `ADR = a written design decision; wording mine` | kitt-catch-up.html |
| b1 terms: ADR-0021 PROPOSED | `ADR-0021 status is PROPOSED.` | 5-docs.md |
| b1 terms: tenant = one customer in one environment | `Tenant: one customer in one environment.` | 5-docs.md |
| b1 terms: write pass | `Write pass: the single ordered step every write goes through.` | 5-docs.md |
| b1 terms: system of record | `System of record (SoR): the place treated as the true copy.` | 5-docs.md |
| b1 terms: Nima / authorization | `Nima: the authorization system whose permissions the store enforces.` | 5-docs.md |
| b2/b3 context: four steps for saving each change | `Write path, four steps: resolve tenant, serialised write pass, replicate to at most two read replicas` | 5-docs.md |
| b2/b3 context: says where the data is kept | `Where data lives.` | kitt-catch-up.html |
| b2/b3 context: Other teams' pages name two doors | `named on other teams' dependency rows` | kitt-catch-up.html |
| b2/b3 context: related proposal | `Related proposal, not stated as KITT's:` | kitt-catch-up.html |
| b2/b3 context: at commit time, runs each capability's package | `at commit time, the Fact Store runs each capability's small` | kitt-catch-up.html |
| b2 point 1: resolve the tenant | `resolve the tenant` | kitt-catch-up.html |
| b2 point 1: one ordered write pass | `one ordered write pass` | kitt-catch-up.html |
| b2 point 1: copy to at most two read replicas (read-only copies of the database) | `copy to at most two read replicas (read-only copies of the database)` | kitt-catch-up.html |
| b2 point 1: Emit an absolute-value fact event (a message announcing a fact's new value; wording mine) | `Emit an absolute-value fact event` | kitt-catch-up.html |
| b2 point 1: gloss | `a message announcing a fact's new value; wording mine` | kitt-catch-up.html |
| b2 point 1 quote | `Reads are never served from the writing (primary) node` | kitt-catch-up.html |
| b2 point 2: Customer data split across ordinary databases by customer | `customer data split across ordinary databases by customer; wording mine` | kitt-catch-up.html |
| b2 point 2: data stores are PostgreSQL (a database product) | `the data stores are PostgreSQL (a database product; wording mine)` | kitt-catch-up.html |
| b2 point 2: about 200 groups (sets of tenants) per store | `about 200 groups (sets of tenants) per store` | kitt-catch-up.html |
| b2 point 2: metadata store tracks which tenant lives in which data store | `The metadata store tracks which tenant lives in which data store` | kitt-catch-up.html |
| b2 point 2: technology not chosen yet; candidates | `its technology is not chosen yet (DynamoDB, S3, ElastiCache named as candidates; storage services, wording mine)` | kitt-catch-up.html |
| b2 point 2 quote | `metadata store plus many tenant-sharded relational data stores` | kitt-catch-up.html |
| b2/b3 terms: group sits in exactly one store | `A "group" (a set of tenants) sits in exactly one store` | 5-docs.md |
| b3 point 3: read door and write door ... other teams' dependency rows | `are the read door and write door to the Fact Store (named on other teams' dependency rows)` | kitt-catch-up.html |
| b3 point 3: In the 2026-11-04 walkthrough: facts registered by type (for example policy), creates the database tables | `In the 2026-11-04 walkthrough: facts are registered by type (for example policy), which creates the database tables` | kitt-catch-up.html |
| b3 point 3: reads from a replica, writes to the primary | `reads come from a replica, writes go to the primary` | kitt-catch-up.html |
| b3 point 4: At commit time ... package | `at commit time, the Fact Store runs each capability's small` | kitt-catch-up.html |
| b3 point 4: package is a capability's small piece of code (wording mine) | `is a capability's small piece of code that the Fact Store runs (wording mine).` | kitt-catch-up.html |
| b3 point 4: writes notifications to an "outbox" table that a "relay" publishes to an event stream | `writes notifications to an` | kitt-catch-up.html |
| b3 point 4: gloss outbox, relay, event stream | `outbox and relay: a waiting list of messages and the worker that sends them on; an event stream is the feed they are sent to; wording mine` | kitt-catch-up.html |
| b3 point 4: Status PROPOSED, ten open questions all owner TBD | `Status PROPOSED, ten open questions all owner` | kitt-catch-up.html |
| b2/b3 terms: ADR-0030 title | `Capture enrichment at the commit` | 5-docs.md |
| b2/b3 terms: Nebula plan title | `Nebula Execution Plan: Support the Skeleton Initiative - Insights` | 5-docs.md |
| b3/b4 context: checks information against customer-defined policies | `evaluates information against customer-defined policies` | kitt-catch-up.html |
| b3/b4 context: shape of a policy, results, stages | `One generic policy shape (ID, name, type, owner, status, version, scope, target object, trigger, condition, threshold, severity, response).` | kitt-catch-up.html |
| b3/b4 context: stages of life | `Policy life cycle.` | kitt-catch-up.html |
| b3/b4 context: team member said repeatable | `it has to be repeatable, deterministic every time.` | kitt-catch-up.html |
| b3 point 1: evaluates information against customer-defined policies | `evaluates information against customer-defined policies` | kitt-catch-up.html |
| b3 point 1 quote | `When something happens or reaches a condition, then take an approved response.` | kitt-catch-up.html |
| b4 point 2: policy shape list | `One generic policy shape (ID, name, type, owner, status, version, scope, target object, trigger, condition, threshold, severity, response).` | kitt-catch-up.html |
| b4 point 2: results | `Results (the possible outcomes of a policy check; wording mine): Pass, Warn, Noncompliant, Conditional, Unknown` | kitt-catch-up.html |
| b4 point 2 quote | `The system should not report a false pass when required data is missing or stale.` | kitt-catch-up.html |
| b4 point 3: life cycle | `Draft, In review, Active, Paused, Retired; each change makes a new version.` | kitt-catch-up.html |
| b4 point 3: naming rule | `Naming rule on that page: use` | kitt-catch-up.html |
| b4 point 4 quote (Shawn Lacroix, 2026-10-21 transcript) | `we can't use an LLM here because it has to be repeatable, deterministic every time.` | kitt-catch-up.html |
| b4 point 4: attribution and design walkthrough | `Shawn Lacroix` | kitt-catch-up.html |
| b4 point 4: meeting named a design walkthrough | `Teams transcript 2026-10-21 design walkthrough` | kitt-catch-up.html |
| b3/b4 terms: PI = Portfolio Intelligence | `Policy Engine for Portfolio Intelligence (PI)` | 5-docs.md |
| b3/b4 terms: Policy Engine = if-then checks on portfolio data with an explained result | `Policy Engine: if-then checks on portfolio data with an explained result.` | 5-docs.md |
| b3/b4 terms: Governance in PI title | `Governance in PI: Definition, Policy Engine, and MVP Scope` | 5-docs.md |
| b3/b4 terms: LLM and deterministic | `LLM = an AI language model; deterministic = same answer every time; wording mine` | kitt-catch-up.html |
| b3/b4 terms: results | `the possible outcomes of a policy check; wording mine` | kitt-catch-up.html |
| b5 context: Slice 1 is the first build | `Slice 1 (first build)` | 5-docs.md |
| b5 context: demo on 2026-10-22 | `Slice 1 in the 2026-10-22 demo:` | kitt-catch-up.html |
| b5 point 1: The first build | `The first build.` | kitt-catch-up.html |
| b5 point 1: Confluence defines one policy, the Outcome Alignment Policy | `Confluence defines one policy, the Outcome Alignment Policy` | kitt-catch-up.html |
| b5 point 1: Pass/Fail only, warn-only; 15 story pages (B3-1 to B3-6 policy object; C2-1 to C2-9 evaluation) | `Pass/Fail only, warn-only; 15 story pages (B3-1 to B3-6 policy object; C2-1 to C2-9 evaluation).` | kitt-catch-up.html |
| b5 point 1 quote | `Every in-scope initiative should have one or more valid linked outcomes.` | kitt-catch-up.html |
| b5 terms: initiative / outcome | `Initiative / Outcome: work item and the result it should serve; many-to-many link.` | 5-docs.md |
| b5 terms: Confluence = the company wiki (wording mine) | `Confluence (the company wiki; wording mine)` | kitt-catch-up.html |
| b5 terms: warn-only | `should warn and recommend. It should not automatically block work` | 5-docs.md |
| b5 point 2: one predefined outcome alignment policy, every 24 hours or on demand, version tab and filters | `one predefined` | kitt-catch-up.html |
| b5 point 2: evaluated every 24 hours or on demand, with a version tab and filters | `evaluated every 24 hours or on demand, with a version tab and filters.` | kitt-catch-up.html |
| b5 point 2 quote (Bhavin Patel, 2026-10-22) | `policy reads only data and it doesn't change anything in the source system.` | kitt-catch-up.html |
| b5 point 3: New versions, notify-when-complete and create-policy are past Slice 1 | `New versions, notify-when-complete and create-policy are past Slice 1.` | kitt-catch-up.html |
| b5 point 3 quote (Bhavin Patel, 2026-10-21) | `as soon as the evaluation result displays, slice one stop` | kitt-catch-up.html |
| b5 point 3: attribution | `Bhavin Patel` | kitt-catch-up.html |
| b1 point 2 plain: it is not where calculations are kept | `It is not the calculation store.` | kitt-catch-up.html |
| b1 point 3 plain: rule engines and authorization (the page's "governance") sit on top | `Governance (rule engines, authorization) runs on top of it.` | 5-docs.md |
| b1 terms: governance = rule engines and authorization | `Governance (rule engines, authorization) runs on top of it.` | 5-docs.md |
| b1 terms: ADR-0021 status PROPOSED | `ADR-0021 status is PROPOSED.` | 5-docs.md |
| b1 terms: ADR = a written design decision | `ADR = a written design decision; wording mine` | kitt-catch-up.html |
| b2 point 3 plain: later result, scheduled by separate decisions | `a downstream consequence, sequenced by separate decisions` | kitt-catch-up.html |
| b2 point 1 plain: reads from a copy, never the main database | `Reads are never served from the writing (primary) node` | kitt-catch-up.html |
| b3 point 3 plain: it checks information against policies that customers define | `checks information against customer-defined policies` | kitt-catch-up.html |
| b3 point 3: its plain meaning in the page's words | `Plain meaning:` | kitt-catch-up.html |
| b4 point 1 plain: if needed information is missing or out of date, the check must not say pass | `The system should not report a false pass when required data is missing or stale.` | kitt-catch-up.html |
| b4 point 2 (life cycle, restored): stages and new-version rule | `Draft, In review, Active, Paused, Retired; each change makes a new version.` | kitt-catch-up.html |
| b4 point 2 (life cycle, restored): naming rule | `Naming rule on that page: use` | kitt-catch-up.html |
| b4 point 3 plain: AI language model cannot do the checks; same answer every time | `we can't use an LLM here because it has to be repeatable, deterministic every time.` | kitt-catch-up.html |
| b5 point 1 plain: initiative = work item, outcome = the result it should serve | `Initiative / Outcome: work item and the result it should serve; many-to-many link.` | 5-docs.md |
| b5 point 1 link: Governance in PI page (source of warn-only wording) | `should warn and recommend. It should not automatically block work` | 5-docs.md |
| b5 point 2 plain: policy only reads information | `policy reads only data and it doesn't change anything in the source system.` | kitt-catch-up.html |
| b5 point 3 plain: screens end once the result is shown | `as soon as the evaluation result displays, slice one stop` | kitt-catch-up.html |
