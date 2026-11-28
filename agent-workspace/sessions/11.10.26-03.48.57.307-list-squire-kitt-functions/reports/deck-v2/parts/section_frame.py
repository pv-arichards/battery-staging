"""Frame slides: Part 0 start slide, and one "What is still unknown" slide ending each Part (1, 2, 3).
Start slide: first three of section 8. Unknown slides: gaps and disagreements the sources themselves state."""

W = "https://innotas.atlassian.net/wiki/spaces/"
L_ORG = (W + "PlanviewOne/pages/8972697698", "Org Structure page")
L_ADR21 = (W + "PSP0/pages/8657993850", "ADR-0021, the Fact Store design page")
L_GOV = (W + "PSP0/pages/8823668737", "Governance in PI page")
L_S1 = (W + "PSP0/pages/8948940802", "S1 - Policies page")
L_S1C = (W + "PSP0/pages/8863744033", "S1-C page")
L_SLK_1028 = ("https://planview.slack.com/archives/C0C7Y8S25J8/p1793202062471419", "Slack message, 2026-10-28 (four checks)")
L_SLK_1021 = ("https://planview.slack.com/archives/C0C7Y8S25J8/p1792601770379909", "Slack message, 2026-10-21 (Slice 1 policies)")
L_SLK_DYNAMO = ("https://planview.slack.com/archives/C0BLM0R93QW/p1793024455647619", "Slack message, 2026-10-26 (Shawn's to-do list)")
L_PR104 = ("https://github.com/ps-p0/Planview.Framework/pull/104", "Framework PR #104")
L_PR64 = ("https://github.com/ps-p0/Planview.Capabilities/pull/64", "Capabilities PR #64")
L_PAGE = ("file:reports/kitt-catch-up.html", "The KITT catch-up page (section 9 and section 8)")
L_SL2 = ("file:reports/sections/2-slack-gaps.md", "Later research notes on Slack gaps")
L_TM2 = ("file:reports/sections/3-teams-gaps.md", "Later research notes on Teams gaps")
L_SQ2 = ("file:reports/sections/1-squire-gaps.md", "Later research notes on Squire gaps")
L_DOCS2 = ("file:reports/sections/5-docs-gaps.md", "Later research notes on Confluence and Glean gaps")

SLIDES = [
    {"id": "f1", "style": "key-concept", "content": True, "where": "Part 0 · Where to start",
     "title": "What should I read first?",
     "context": ("Section 8 of the catch-up lists 11 points to read first. These are its first three, in its own order. (summary)"),
     "points": [
         {"label": "1. Org Structure - Foundation Capabilities",
          "text": "It shows who is on KITT and which teams own what. It is a Confluence page in the PlanviewOne space, updated 2026-11-10. (summary)",
          "link": L_ORG},
         {"label": "2. ADR-0021 Fact Store",
          "text": "It is the design of the Fact Store. It is a Confluence page with the status PROPOSED, updated 2026-10-23. (summary)",
          "link": L_ADR21},
         {"label": "3. Governance in PI: Definition, Policy Engine, and MVP Scope",
          "text": "It says what the Policy Engine is and what its first version is. It was updated 2026-10-16. (summary)",
          "link": L_GOV},
     ],
     "terms": [("KITT", "the team: lead Elijah Manor, product manager Bhavin Patel; areas Governance, Rules & Policy, Mutation Store (the catch-up page, section 4)"),
               ("Confluence", "the company wiki (the catch-up page's wording)"),
               ("PlanviewOne", "what Project 2030 rebuilds (the catch-up page's wording)"),
               ("Fact Store", "the one write-and-record system for platform data (the catch-up page, section 4)"),
               ("Policy Engine", "if-then checks on portfolio data with an explained result (the catch-up page, section 4)"),
               ("PROPOSED", "the status shown on the design page; its meaning is not stated in the sources"),
               ("ADR", "a written design decision (the catch-up page's wording)"),
               ("PI", "Portfolio Intelligence (the research notes on Confluence and Glean)"),
               ("Foundation Capabilities", "KITT is one of ten foundation capabilities teams in Project 2030 (the catch-up page, section 1)"),
               ("MVP", "Not stated in the sources")],
     "sources": [L_ORG, L_ADR21, L_GOV, L_PAGE]},

    {"id": "f2", "style": "key-concept", "content": True, "where": "Part 1 · What is still unknown",
     "title": "What is still unknown about the team and its work?",
     "context": ("Each point is a gap or a disagreement stated in section 9 of the catch-up, about KITT and the Fact Store. "
                 "None is settled here. (summary)"),
     "points": [
         {"label": "No written mission",
          "text": "No written KITT mission statement was found in the Glean review notes. Fix on the catch-up page: ask Elijah Manor. (summary)",
          "link": L_PAGE},
         {"label": "Two team lists",
          "text": "Jackson's list (his task brief) has Josh Bush and Darren Martin, and Stuart Will is out; the Org Structure page lists Stuart Will, not them. Side by side in Part 3: \"Who is on the KITT team?\" (summary)",
          "links": [L_PAGE, L_ORG]},
         {"label": "Unit of Work",
          "text": "No definition on the Confluence pages read. Owner: the Org Structure page says a Lumen area; Squire's notes say the TBD column. Side by side in Part 3: \"Who owns the Unit of Work?\" (summary)",
          "links": [L_PAGE, L_ORG]},
         {"label": "Is the Fact Store built?",
          "text": "Squire's glossary draft (not yet signed off) says ADR-0030 describes a system that does not exist yet; a shared HTML guide (10-28) describes a running one. PR #104 and a 2026-11-04 walkthrough describe the fact reader and write path; PR #64 says it is far from complete. Side by side in Part 3: \"Is the Fact Store already built?\" (summary)",
          "links": [L_PAGE, L_PR104, L_PR64]},
     ],
     "terms": [("KITT", "the team: lead Elijah Manor, product manager Bhavin Patel; areas Governance, Rules & Policy, Mutation Store (section 4)"),
               ("Glean, TBD", "Not stated in the sources"),
               ("Org Structure", "the page on who is on KITT and which teams own what"),
               ("Confluence", "the company wiki (the catch-up page's wording)"),
               ("Unit of Work", "\"They all commit or none do\" (Squire's glossary draft, not yet signed off)"),
               ("Lumen", "a team on the Org Structure page (area Unit Of Work Tracker, lead Oren Tamam)"),
               ("Mutation Store", "KITT's area name on the org page"),
               ("Fact Store", "the one write-and-record system for platform data (section 4)"),
               ("Fact reader", "the read door to the Fact Store (section 4)"),
               ("ADR-0030", "a related proposal (the catch-up page, section 8)"),
               ("PR", "a pull request, a proposed code change (the catch-up page's wording)")],
     "sources": [L_PAGE, L_ORG, L_PR104, L_PR64]},

    {"id": "f3", "style": "key-concept", "content": True, "where": "Part 2 · What is still unknown",
     "title": "What is still unknown about progress and the last 30 days?",
     "context": ("Each point is a gap or a disagreement that section 9 of the catch-up states about the work so far and the records of it. "
                 "None is settled here. (summary)"),
     "points": [
         {"label": "How many Slice 1 policies",
          "text": "The S1 - Policies page and a 2026-10-21 Teams transcript say one policy; Bhavin decided on 2 hardcoded policies on 2026-10-21. On 2026-10-28 Elijah said he did not remember 3 or 4 being part of the story; Bhavin: stretch goals. Side by side in Part 3: \"How many policies does the first build (Slice 1) have?\" (summary)",
          "links": [L_PAGE, L_S1, L_SLK_1021, L_SLK_1028]},
         {"label": "Slice 1 status",
          "text": "S1 - Policies says IN PROGRESS, and its story pages show NOT STARTED in their summaries. The S1-C page summary says C2 DONE. Not reconciled. Side by side in Part 3: \"Where does Slice 1 stand: in progress, not started, or done?\" (summary)",
          "links": [L_PAGE, L_S1, L_S1C]},
         {"label": "Where the store keeps data",
          "text": "ADR-0021 says PostgreSQL data stores and that the metadata store technology is not chosen, with DynamoDB a candidate. Shawn's to-do list (a summary) includes DynamoDB for the store; PR #104 puts the metadata store on DynamoDB. Side by side in Part 3: \"Where does the Fact Store keep its data?\" (summary)",
          "links": [L_PAGE, L_ADR21, L_SLK_DYNAMO, L_PR104]},
     ],
     "terms": [("Slice 1", "the first build (the catch-up page, section 4)"),
               ("S1 - Policies", "the Slice 1 policy page; its meaning beyond that is not stated in the sources"),
               ("S1-C", "the page titled Evaluate Initiative vs Policy (the research notes)"),
               ("C2", "the policy evaluation story pages, C2-1 to C2-9 (the catch-up page, section 2)"),
               ("story pages", "Not stated in the sources"),
               ("hardcoded", "Not stated in the sources"), ("stretch goals", "Not stated in the sources"),
               ("ADR-0021", "the design of the Fact Store (the catch-up page, section 8)"),
               ("PostgreSQL", "a database product (the catch-up page's wording)"),
               ("metadata store", "tracks which tenant lives in which data store (the catch-up page, section 2)"),
               ("tenant", "one customer in one environment (the catch-up page, section 4)"),
               ("DynamoDB", "a storage service named as a candidate (the catch-up page's wording)"),
               ("PR", "a pull request, a proposed code change (the catch-up page's wording)")],
     "sources": [L_PAGE, L_S1, L_S1C, L_SLK_1021, L_SLK_1028, L_ADR21, L_SLK_DYNAMO, L_PR104]},

    {"id": "f4", "style": "key-concept", "content": True, "where": "Part 3 · What is still unknown",
     "title": "What is still unknown about the documents?",
     "context": ("The sources state these gaps in the documents. A later research note that fills one in is named. (summary)"),
     "points": [
         {"label": "Who wrote the pages",
          "text": "It is not stated whether KITT wrote ADR-0021 and Governance in PI; the authors shown are Daniel Rubinstein and Bhavin Patel. (summary)",
          "links": [L_PAGE, L_ADR21, L_GOV]},
         {"label": "No KITT home page",
          "text": "No Confluence page titled KITT and no KITT team home page were found in PSP0, PlanviewOne or PortfolioIntelligence. (summary)",
          "link": L_PAGE},
         {"label": "Three documents not opened",
          "text": "Eric Totte's page \"Fact Store - what is settled, and ten open questions\" was not opened; a later try returned 404. Josh Bush's \"Slice_1_Questions\" and slice-1-what-we-need.html were not opened; later notes: not found. (summary)",
          "links": [L_PAGE, L_DOCS2]},
         {"label": "Pages left unread",
          "text": "Unread, per the catch-up page: ADR-0019, ADR-0020, ADR-0002, ADR-0033, ADR-0034, Ledger SDK/LLD, Enrichment HLD/LLD and others. Later notes: ADR-0019, ADR-0020, ADR-0002 and the Enrichment HLD were read. Ledger Overview and HLD and Ledger Sequence Diagrams were also read; the notes do not say if those are the SDK/LLD pages. (summary)",
          "links": [L_PAGE, L_DOCS2]},
     ],
     "terms": [("ADR", "a written design decision (the catch-up page's wording)"),
               ("ADR-0021", "the design of the Fact Store (section 8)"),
               ("Governance in PI", "what the Policy Engine is and its first version (section 8)"),
               ("KITT", "the team: lead Elijah Manor, product manager Bhavin Patel; areas Governance, Rules & Policy, Mutation Store (section 4)"),
               ("Confluence", "the company wiki (the catch-up page's wording)"),
               ("PSP0, PortfolioIntelligence, Enrichment", "Not stated in the sources"), ("PlanviewOne", "what Project 2030 rebuilds (the catch-up page's wording)"),
               ("Fact Store", "the one write-and-record system for platform data (section 4)"),
               ("Ledger", "append-only record of decisions (Cerebro team; the catch-up page, section 4)"),
               ("SDK, LLD, HLD", "Not stated in the sources")],
     "sources": [L_PAGE, L_ADR21, L_GOV, L_DOCS2]},
]
