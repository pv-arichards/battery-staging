# Trace for section h (source heading "8. Documents to read first", 11 points), Part 3

Quotes and plain lines on h1 and the transcript cards were folded into the point text to fit the screens (same source words, no point dropped). Corrections used from gaps files: the last point (Not opened, now slide h4) is extended with `1-squire-gaps.md` (slice-1-what-we-need.html is not on this Mac; only index lines exist locally; Eric Totte's page fetch failed) and the Eric page link from `5-docs-gaps.md`. The "one policy or two" pointer is from section 1 of `kitt-catch-up.html`; the sources disagree and the deck shows the two sides in Part 3, not here.

## Slide h1

| Sentence | Source words | File |
|---|---|---|
| h1: Org Structure - Foundation Capabilities (label, point 1) | `Org Structure - Foundation Capabilities` | kitt-catch-up.html |
| h1: Who is on KITT and which teams own what. | `who is on KITT and which teams own what` | kitt-catch-up.html |
| h1: A Confluence page in PlanviewOne, updated 2026-11-10. | `Confluence, PlanviewOne, updated 2026-11-10` | kitt-catch-up.html |
| h1: ADR-0021 Fact Store (label, point 2) | `ADR-0021 Fact Store` | kitt-catch-up.html |
| h1: The design of the Fact Store, which is meant to be the one place that holds the true copy of the facts. Status PROPOSED; updated 2026-10-23. | `the design of the Fact Store (Confluence, status PROPOSED, updated 2026-10-23)` | kitt-catch-up.html |
| h1: (same sentence, "meant to be ... true copy of the facts") | `authoritative fact system of record and single write substrate` | 5-docs.md |
| h1: (same sentence, "true copy") | `the place treated as the true copy` | kitt-catch-up.html |
| h1: Governance in PI: Definition, Policy Engine, and MVP Scope (label, point 3) | `Governance in PI: Definition, Policy Engine, and MVP Scope` | kitt-catch-up.html |
| h1: What the Policy Engine is and its first version, which should give warnings and advice and should not stop work by itself. Updated 2026-10-16. | `what the Policy Engine is and its first version (updated 2026-10-16)` | kitt-catch-up.html |
| h1: (same sentence, warnings and advice, should not stop work) | `should warn and recommend. It should not automatically block work` | 5-docs.md |
| h1: S1 - Policies (label, point 4) | `S1 - Policies` | kitt-catch-up.html |
| h1: The Slice 1 policy and its 15 story pages. Updated 2026-10-06. | `the Slice 1 policy and its 15 story pages (updated 2026-10-06)` | kitt-catch-up.html |
| h1: Pages disagree on one policy or two; see section 9 (Part 3). | `Pages disagree on one policy or two; see section 9.` | kitt-catch-up.html |
| h1 context: These four Confluence pages are listed to read first: who is on KITT, the design of the Fact Store, what the Policy Engine is, and the Slice 1 policy. | `who is on KITT and which teams own what` | kitt-catch-up.html |
| h1 context: (same sentence, Fact Store design) | `the design of the Fact Store` | kitt-catch-up.html |
| h1 context: (same sentence, Slice 1 policy) | `the Slice 1 policy and its 15 story pages` | kitt-catch-up.html |
| h1 term: Confluence, the company wiki (page's own note: wording the author's) | `a page on Confluence (the company wiki; wording mine)` | kitt-catch-up.html |
| h1 term: KITT, lead and product manager | `Lead: Elijah Manor. Product manager: Bhavin Patel.` | kitt-catch-up.html |
| h1 term: Fact Store | `the one write-and-record system for platform data` | kitt-catch-up.html |
| h1 term: PlanviewOne, what Project 2030 rebuilds | `Project 2030 (the PlanviewOne rebuild)` | kitt-catch-up.html |
| h1 term: Policy Engine | `if-then checks on portfolio data with an explained result` | kitt-catch-up.html |
| h1 term: PI = Portfolio Intelligence | `Policy Engine for Portfolio Intelligence (PI)` | 5-docs.md |
| h1 term: Slice 1 = the first build | `the first build` | kitt-catch-up.html |

Not stated in the sources (no source words exist; each is marked that way on the slide): h1 terms platform, PROPOSED (meaning), MVP, story pages, in scope; and the sentence "How the four pages connect to one another: Not stated in the sources."

## Slide h2

| Sentence | Source words | File |
|---|---|---|
| h2: Nebula Execution Plan (label, point 5) | `Nebula Execution Plan` | kitt-catch-up.html |
| h2: What another team needs from KITT. Updated 2026-11-06. | `what another team needs from KITT (updated 2026-11-06)` | kitt-catch-up.html |
| h2: KITT's Fact Reader and Fact Writer are the read door and write door to the Fact Store; they are named in other teams' lists of what they depend on. | `KITT's Fact Reader and Fact Writer are the read and write doors to the Fact Store (named on other teams' dependency rows)` | 5-docs.md |
| h2: quote on the Nebula plan | `Confirm with KITT before starting so we do not build against a moving shape.` | 5-docs.md |
| h2: In everyday words: the plan says to check with KITT before starting, so that nobody builds against something that is still changing. | `Confirm with KITT before starting so we do not build against a moving shape.` | 5-docs.md |
| h2: The plan marks several KITT dependencies "(inferred)". | `The Nebula plan marks several KITT dependencies "(inferred)"` | 5-docs.md |
| h2: ADR-0030 Capture enrichment at the commit (label, point 6) | `ADR-0030 Capture enrichment at the commit` | kitt-catch-up.html |
| h2: A related proposal, updated 2026-11-01. | `a related proposal (updated 2026-11-01)` | kitt-catch-up.html |
| h2: Its author is Moshe Torban, who is not stated to be on KITT. | `Related proposal (author Moshe Torban, not stated as KITT)` | 5-docs.md |
| h2: Its status is PROPOSED. | `Status PROPOSED.` | 5-docs.md |
| h2: It describes the Fact Store acting as "host": it runs each capability's small "package" at commit. | `The Fact Store acts as "host": it runs each capability's small "package" at commit` | 5-docs.md |
| h2: Live doc 2026-11-06 (label, point 7) | `Live doc 2026-11-06` | kitt-catch-up.html |
| h2: Draft sequence diagrams of the read flow (Fact Reader, gateway, enrichment). | `draft sequence diagrams of the read flow (Fact Reader, gateway, enrichment)` | kitt-catch-up.html |
| h2: In the read flow, the gateway sits in front of KITT reads | `Gateway sits in front of KITT reads` | 5-docs.md |
| h2: and enrichment sits beside the Fact Reader. | `in the read flow, enrichment sits beside the Fact Reader` | 5-docs.md |
| h2: In the draft diagram of reading initiatives, "KITT - Fact Reader" and "KITT - Fact Store" give saved facts to Nebula's mapping step. | `Read-initiatives flow (draft diagram): "KITT - Fact Reader" and "KITT - Fact Store" give saved facts to Nebula's mapping step.` | 5-docs.md |
| h2 context: Three more Confluence pages are listed: one says what another team needs from KITT, one is a related proposal, and one holds draft diagrams of the read flow. | `what another team needs from KITT` | kitt-catch-up.html |
| h2 context: (same sentence, proposal) | `a related proposal` | kitt-catch-up.html |
| h2 context: (same sentence, diagrams) | `draft sequence diagrams of the read flow` | kitt-catch-up.html |
| h2 term: Nebula | `Nebula (Insight Engine, Ontology Mapping) depends on KITT` | 5-docs.md |
| h2 term: Fact Reader / Fact Writer | `the read door and write door to the Fact Store` | kitt-catch-up.html |
| h2 term: Fact Store | `the one write-and-record system for platform data` | kitt-catch-up.html |
| h2 term: host, package (defined in a table on ADR-0030) | `defined in a table on the ADR-0030 page` | kitt-catch-up.html |
| h2 term (and h1 term): ADR, a written design decision (the catch-up page's wording) | `ADR = a written design decision; wording mine` | kitt-catch-up.html |
| h2 term: gateway, Manpreet Kaur's description | `Manpreet Kaur calls it "the front door, orchestrator and identity translator" (glossary line, paraphrase)` | 1-squire-gaps.md |

Not stated in the sources (marked that way on the slide): h2 terms PROPOSED (meaning), enrichment, commit, capability, sequence diagrams, read flow, mapping step, and what Nebula is beyond depending on KITT; and the sentence "How the proposal and the diagrams relate to KITT's own work: Not stated in the sources."

## Slide h3

| Sentence | Source words | File |
|---|---|---|
| h3: Fact Store code (label, point 8) | `merged fact store code` | kitt-catch-up.html |
| h3: Two code changes that were merged (accepted into the shared code): Framework change #104 and Capabilities change #64. | `merged fact store code (PR #64 is described as first work, far from complete)` | kitt-catch-up.html |
| h3: Both were merged on 2026-11-06. (#104) | `MERGED 2026-11-06` | 4-github.md |
| h3: #104 is the storage engine behind the Fact Store. | `the storage engine behind the fact store` | 4-github.md |
| h3: #64 is described as first work on the Fact Store and policy, and the source says it is far from complete. | `first work on the fact store and policy; the PR says it is far from complete` | 4-github.md |
| h3: Factreader contract discussion, 2026-11-04 (label, point 9) | `Teams transcript: Factreader contract discussion, 2026-11-04` | kitt-catch-up.html |
| h3: A spoken walkthrough of the fact reader by Josh and Shawn. | `a spoken walkthrough of the fact reader by Josh and Shawn` | kitt-catch-up.html |
| h3: They walked the enrichment team through it. | `Josh and Shawn walked the enrichment team through the Fact Store "fact reader"` | 3-teams.md |
| h3: Josh Bush described the fact reader as "just the interface for getting the data from the database that we have internally". | `is like just the interface for getting the data from the database that we have internally.` | 3-teams.md |
| h3: Policy Mgmt UI Walkthrough, 2026-10-21 (label, point 10) | `Policy Mgmt UI Walkthrough, 2026-10-21` | kitt-catch-up.html |
| h3: What Slice 1 does and does not include. | `what Slice 1 does and does not include` | kitt-catch-up.html |
| h3: The design team showed the policy screens for the first slice, | `Design showed the policy screens for the first slice` | 3-teams.md |
| h3: and said most of it is beyond the first slice. | `Design said most of it is beyond the first slice.` | 3-teams.md |
| h3: Bhavin Patel said the first build ends as soon as the evaluation result displays. | `as soon as the evaluation result displays, slice one stop` | 3-teams.md |
| h3 context: The source page also lists merged code for the Fact Store and two Teams meeting transcripts. | `merged fact store code` | kitt-catch-up.html |
| h3 context: (same, transcripts) | `Teams transcript: Policy Mgmt UI Walkthrough, 2026-10-21` | kitt-catch-up.html |
| h3 term: Fact Store | `the one write-and-record system for platform data` | kitt-catch-up.html |
| h3 term: Slice 1 = the first build | `the first build` | kitt-catch-up.html |
| h3 term: fact reader = the read door to the Fact Store | `the read door and write door to the Fact Store` | kitt-catch-up.html |
| h3 term: code change (PR), pull request, a proposed code change (the catch-up page's wording) | `PR (pull request, a proposed code change; wording mine)` | kitt-catch-up.html |
| h3 term: Framework / Capabilities, back-end code; labels are guesses | `Framework and Capabilities are back-end code` | kitt-catch-up.html |
| h3 term: (same, guess) | `the lane labels are marked guesses in that list` | kitt-catch-up.html |

Not stated in the sources (marked that way on the slide): h3 terms Teams transcript, merged (meaning), storage engine, enrichment / interface / database, UI / Mgmt / evaluation result; and the sentence "How the code and the meetings relate to each other: Not stated in the sources."

## Slide h4

| Sentence | Source words | File |
|---|---|---|
| h4: Eric Totte's Confluence page (label, point 11 part 1) | `Eric Totte's Confluence page` | kitt-catch-up.html |
| h4: "Fact Store - what is settled, and ten open questions" was not opened. | `Fact Store - what is settled, and ten open questions` | kitt-catch-up.html |
| h4: (same, not opened) | `Not opened in this research (listed in Squire's notes)` | kitt-catch-up.html |
| h4: Squire's research notes record a failed fetch with a "not found" error; | `FETCH FAILED (2 attempts): 404 NOT_FOUND on getConfluencePage` | 1-squire-gaps.md |
| h4: the likely cause, a restricted page, is unconfirmed. | `Likely personal-space page restricted from the connector account (unconfirmed).` | 1-squire-gaps.md |
| h4: Josh Bush's "Slice_1_Questions" (label, point 11 part 2) | `Josh Bush's` | kitt-catch-up.html |
| h4: (same, doc name) | `Slice_1_Questions` | kitt-catch-up.html |
| h4: Not opened. Squire's research notes record that only an index line for it exists. | `only index lines exist locally` | 1-squire-gaps.md |
| h4: slice-1-what-we-need.html (label, point 11 part 3) | `slice-1-what-we-need.html` | kitt-catch-up.html |
| h4: Not opened. Squire's research notes record that the file is not on the research machine. | `the file itself is NOT on this Mac` | 1-squire-gaps.md |
| h4 context: The source page ends with three items that were listed in Squire's notes but not opened in this research. | `Not opened in this research (listed in Squire's notes)` | kitt-catch-up.html |
| h4 term: Squire (source page lists "Squire notes") | `Squire notes` | kitt-catch-up.html |
| h4 term: Confluence, the company wiki | `a page on Confluence (the company wiki; wording mine)` | kitt-catch-up.html |

Not stated in the sources (marked that way on the slide): h4 terms index line, which Mac (the source says "this Mac"), Squire (meaning); and the sentence "How they relate to the other documents on the list: Not stated in the sources."

## Coverage of the 11 source points

1 Org Structure: h1. 2 ADR-0021: h1. 3 Governance in PI: h1. 4 S1 - Policies: h1. 5 Nebula Execution Plan: h2. 6 ADR-0030: h2. 7 Live doc 2026-11-06: h2. 8 Framework PR #104 and Capabilities PR #64: h3. 9 Teams transcript Factreader contract discussion: h3. 10 Teams transcript Policy Mgmt UI Walkthrough: h3. 11 Not opened: h4 (three cards).
