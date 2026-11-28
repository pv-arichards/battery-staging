"""Section c: source heading "3. Who's who" (Part 1). 26 source points (16 list items, 10 table rows).
Every sentence is built from phrases in reports/kitt-catch-up.html section 3 (and the gap files named in
section_c-trace.md), retold in everyday words. "(summary)" marks a retelling."""

SQ = "file:../../../../../squire/"  # /Users/andre.richardson/squire, relative to S
SD = "file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/"  # relative to S

L_ORG = ("https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698", "Org Structure page")
L_ADR = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850", "the Fact Store design page (ADR-0021)")
L_NEBULA = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543", "Nebula plan page")
L_LIVE = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9096331265", "Live doc 2026-11-06 (draft diagram)")
L_LEDGER = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9031942157", "Ledger HLD page")
L_S1G = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8864235521", "S1-G page")
L_SLACK_AURORA = ("https://planview.slack.com/archives/C0BLM0R93QW/p1792677374913019", "Slack #team-kitt, 2026-10-22")
L_SLACK_PM = ("https://planview.slack.com/archives/C0C7Y8S25J8/p1791906718807919", "Slack #2030-policy-engine-pm, 2026-10-13")
L_SLACK_ARROW = ("https://planview.slack.com/archives/C0C7Y8S25J8/p1793804934091849", "Slack #2030-policy-engine-pm, 2026-11-04")
L_SLACK_DESIGN = ("https://planview.slack.com/archives/C0C7Y8S25J8/p1792161409966769", "Slack #2030-policy-engine-pm, 2026-10-16")
L_SLACK_UOW = ("https://planview.slack.com/archives/C0BLM0R93QW/p1792588010345789", "Slack #team-kitt, 2026-10-21")
L_BRIEF = ("file:reports/sections/1-squire.md", "Squire notes file, section 1 (quotes Jackson's task brief)")
L_GAPS1 = ("file:reports/sections/1-squire-gaps.md", "Squire notes file, section 1 gaps")
L_CONFIG = (SD + "sq-private/config.local.json", "Squire settings file (config.local.json)")
L_PEOPLE = (SD + "sq-private/people.json", "Squire people file (people.json)")
L_SRCMAP = (SD + "sq-private/research/source-map-2026-10-29.md", "Squire source map, 2026-10-29")
L_TEAMKITT = (SQ + "research/week-2026-10-15/team-kitt.md", "Squire research note on #team-kitt, week of 2026-10-15")
L_ASKS = (SQ + "ASKS-VERBATIM.md", "Squire file of Jackson's own words (ASKS-VERBATIM.md)")
L_GAPS5 = ("file:reports/sections/5-docs-gaps.md", "Research file on the company pages, gaps (5-docs-gaps.md)")
L_GLOSS = (SD + "sq-private/notes/2026-11-04-glossary-and-scope-draft.md", "Squire glossary and scope draft (not yet signed off)")
L_ENRICH = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9054224386", "Arrow's Enrichment design page (draft v0.4)")

T_CONF = ("Confluence", "the company wiki")
T_ORG = ("Org Structure", "a page on Confluence")
T_KITT = ("KITT", "one of ten \"foundation capabilities\" teams in Project 2030 (the PlanviewOne rebuild)")
T_ADR = ("ADR", "a written design decision")
T_FS = ("Fact Store", "meant to be the one place where every platform write goes through, treated as the true copy (a system of record); its design page is still marked PROPOSED")
T_NS = lambda w: (w, "Not stated in the sources")

SLIDES = [
    {"id": "c1", "style": "comparison", "content": True, "where": "Part 1 · Who's who",
     "title": "Who is on the KITT team, according to the sources?",
     "context": ("Two lists of KITT's people are shown side by side and are not reconciled: Jackson's own list, and the "
                 "KITT column on the Confluence Org Structure page. A third list comes from the settings file where Squire keeps its own team group. (summary)"),
     "axis": "Which people count as part of KITT",
     "points": [
         {"label": "Jackson's list",
          "text": "It is his answer in the task brief, and it is not in the Squire files. (summary)",
          "quote": "Josh Bush, Darren Martin, Ryan Niemeyer, Ryan Baumgardner, Shawn Lacroix, Eric Totte, Elijah Manor (reviewer)",
          "by": "Jackson's task brief, quoted in the Squire notes file",
          "link": L_BRIEF},
         {"label": "Org Structure page, KITT column",
          "text": "The right-hand column is the Confluence org page. It names Elijah Manor as Lead and Bhavin Patel as PM "
                  "(product manager), and Ryan Baumgardner, Stuart Will, Shawn LaCroix, Eric Totte, Andre Richardson and "
                  "Ryan Niemeyer as members. (summary)",
          "link": L_ORG},
         {"label": "Squire's own team group",
          "text": "It groups eight people as \"team KITT\": Darren Martin, Elijah Manor, Eric Totte, Josh Bush, Ryan Baumgardner, "
                  "Ryan Niemeyer, Shawn Lacroix and Stuart Will. This counts Josh Bush and Darren Martin as KITT, unlike the "
                  "org page column. (summary)",
          "link": L_CONFIG},
     ],
     "terms": [T_KITT, ("Project 2030", "the PlanviewOne rebuild"), T_CONF, T_ORG, ("Squire", "its goal was \"one page so he never misses his job\""), ("PlanviewOne, task brief, settings file, reviewer", "Not stated in the sources")],
     "sources": [L_BRIEF, L_ORG, L_CONFIG]},

    {"id": "c2", "style": "key-concept", "content": True, "where": "Part 1 · Who's who",
     "title": "Which people are on both lists, and what role does the org page give them?",
     "context": ("Five people are on Jackson's list and also in the KITT column of the org page. The page gives each one a role. (summary)"),
     "points": [
         {"label": "Elijah Manor", "text": "On Jackson's list: yes (reviewer). In the org page's KITT column: Lead. (summary)", "link": L_ORG},
         {"label": "Ryan Niemeyer", "text": "On Jackson's list: yes. In the org page's KITT column: Member. (summary)", "link": L_ORG},
         {"label": "Ryan Baumgardner", "text": "On Jackson's list: yes. In the org page's KITT column: Member. (summary)", "link": L_ORG},
         {"label": "Shawn Lacroix", "text": "On Jackson's list: yes. In the org page's KITT column: Member, with the name written differently. (summary)",
          "quote": "Shawn LaCroix", "by": "Org Structure page", "link": L_ORG},
         {"label": "Eric Totte", "text": "On Jackson's list: yes. In the org page's KITT column: Member. (summary)", "link": L_ORG},
     ],
     "terms": [T_KITT, T_ORG, T_CONF, ("reviewer", "Not stated in the sources")],
     "sources": [L_ORG]},

    {"id": "c3", "style": "key-concept", "content": True, "where": "Part 1 · Who's who",
     "title": "Which people are listed differently in the two lists?",
     "context": ("Four groups of people are not shown the same way in Jackson's list and the org page's KITT column. (summary)"),
     "points": [
         {"label": "Josh Bush and Darren Martin",
          "text": "Both are on Jackson's list. Neither is in the org page's KITT column; both appear as \"Votes For\" on ADR-0021, the Fact Store design page. (summary)",
          "quote": "Votes For", "by": "Org Structure table",
          "plain": "In everyday words: their names are listed under \"Votes For\" on that design page; what the vote was about is not stated in the sources. (summary)",
          "links": [L_ORG, L_ADR]},
         {"label": "Stuart Will",
          "text": "Jackson's answer: out. In the org page's KITT column: Member. Squire's notes ask if he is on the team. (summary)",
          "links": [L_ORG, L_BRIEF]},
         {"label": "Bhavin Patel", "text": "Not on the list Jackson gave. In the org page's KITT column: PM (product manager). (summary)", "link": L_ORG},
         {"label": "Andre Richardson", "text": "Not on the list Jackson gave. In the org page's KITT column: Member. (summary)", "link": L_ORG},
     ],
     "terms": [T_KITT, T_ORG, T_ADR, ("Fact Store", "meant to be the one place where every platform write goes through; its design page is still marked PROPOSED"), ("Votes For", "Not stated in the sources"), ("Squire", "its goal was \"one page so he never misses his job\"")],
     "sources": [L_ORG, L_ADR, L_BRIEF]},

    {"id": "c4", "style": "key-concept", "content": True, "where": "Part 1 · Who's who",
     "title": "What is each person's role on the team?",
     "context": ("Not stated in the sources how these roles fit together; each point below is recorded on its own. (summary)"),
     "points": [
         {"label": "Lead",
          "text": "Elijah Manor, also described as Jackson's manager, runs the team meetings and grants transcript access. (summary)",
          "links": [L_ORG, L_PEOPLE]},
         {"label": "PM (product manager)",
          "text": "Bhavin Patel organizes the \"Weekly - PM & KITT Dev Team\" meeting and asked for a weekly 30-minute PM-Dev call. (summary)",
          "quote": "30min weekly call PM-Dev on ongoing work and Q&A", "by": "Bhavin Patel, 2026-10-13",
          "plain": "In everyday words: a weekly 30-minute call about ongoing work, plus questions and answers. (summary)",
          "links": [L_ORG, L_SLACK_PM]},
         {"label": "Front end and back end",
          "text": "Ryan Baumgardner (\"Ryan B\") is front end; Ryan Niemeyer (\"Ryan N\") is back end (Jackson, 2026-10-29). Ryan B is also called \"my senior\" by Jackson. (summary)",
          "links": [L_SRCMAP, L_PEOPLE]},
         {"label": "Architects outside the team",
          "text": "Daniel (Daniel Rubinstein, author of ADR-0021) and Aaron (Aaron Luther) answer questions. (summary)",
          "links": [L_ADR, L_GLOSS]},
     ],
     "terms": [T_KITT, T_ADR, ("PM-Dev, transcript, front end, back end, architect", "Not stated in the sources")],
     "sources": [L_ORG, L_PEOPLE, L_SLACK_PM, L_SRCMAP, L_ADR, L_GLOSS]},

    {"id": "c5", "style": "key-concept", "content": True, "where": "Part 1 · Who's who",
     "title": "Who has done what, as recorded?",
     "context": ("This comes from a research note, and the three files it names were not opened. Only a failed attempt to open the Confluence page is on this Mac, "
                 "and slice-1-what-we-need.html is not on this Mac. (summary)"),
     "points": [
         {"label": "Eric Totte",
          "text": "Wrote the Confluence page \"Fact Store - what is settled, and ten open questions\" and slice-1-what-we-need.html. (summary)",
          "link": L_TEAMKITT},
         {"label": "Josh Bush", "text": "Shared \"Slice_1_Questions\". (summary)", "link": L_TEAMKITT},
         {"label": "Darren Martin", "text": "Worked on the master store (branch factstore-master-store). (summary)", "link": L_TEAMKITT},
         {"label": "Shawn Lacroix", "text": "Worked on branch fact-writer-and-unit-of-work. (summary)", "link": L_TEAMKITT},
     ],
     "terms": [T_CONF, ("Slice 1", "the first build, a policy check that finds initiatives with no linked outcome"), ("branch, master store, research note", "Not stated in the sources")],
     "sources": [L_TEAMKITT]},

    {"id": "c6", "style": "key-concept", "content": True, "where": "Part 1 · Who's who",
     "title": "Which teams use what KITT stores?",
     "context": ("These teams are named in different sources; each point shows the link its own source states between that team and KITT. (summary)"),
     "points": [
         {"label": "Aurora",
          "text": "Aurora (Ontology, Outcome Management; lead Viktor Gustafsson) depends on KITT. (summary)",
          "quote": "we have a very clear dependency on Fact Store.", "by": "Viktor Gustafsson, relayed by Elijah, 2026-10-22",
          "plain": "In everyday words: Aurora says it clearly needs the Fact Store. (summary)",
          "links": [L_ORG, L_SLACK_AURORA]},
         {"label": "Nebula",
          "text": "Nebula (Insight Engine, Ontology Mapping) depends on KITT for Opportunities in the Fact Store, policy-violation events from \"KITT: Policy Governance\", and \"Fact Reader and Fact Writer, Fact Store\"; several are marked \"(inferred)\". The plan says to confirm with KITT before starting, so Nebula does not build on something that keeps changing. (summary)",
          "link": L_NEBULA},
         {"label": "Catapult", "text": "Catapult (Decision Queue UI) uses Opportunities. (summary)", "links": [L_ORG, L_NEBULA]},
     ],
     "terms": [("KITT", "one of ten \"foundation capabilities\" teams in Project 2030"), ("Fact Store", "meant to be the one place where every platform write goes through"), ("Fact Reader and Fact Writer", "the read and write doors to the Fact Store"), ("Ontology, Outcome Management, Insight Engine, Ontology Mapping, Opportunities, Policy Governance, depends on, Decision Queue UI, inferred, policy-violation events", "Not stated in the sources")],
     "sources": [L_ORG, L_SLACK_AURORA, L_NEBULA]},

    {"id": "c7", "style": "key-concept", "content": True, "where": "Part 1 · Who's who",
     "title": "Which teams connect to KITT's reads and policy results?",
     "context": ("These teams are named in different sources; each point shows the link its own source states. (summary)"),
     "points": [
         {"label": "Matrix",
          "text": "Matrix (Gateway, REST API & MCP; lead Chaitanya N): the Gateway sits in front of KITT reads. The Live doc's read flow is a draft diagram. (summary)",
          "links": [L_ORG, L_LIVE]},
         {"label": "Arrow",
          "text": "Two notes differ. The Live doc puts enrichment beside the Fact Reader. A research note, drawing on Arrow's Enrichment page (draft v0.4) and a 2026-11-04 transcript, says Enrichment is hosted in the Gateway and Policy Governance hosts. In that transcript KITT said \"we have not had any discussions about the fact reader consuming enrichment directly\"; Arrow's team understood the Fact Reader would use it. Elijah's 2026-11-04 Slack message, which does not name Arrow, says this was the first time the Fact Store was shown to any other team. (summary)",
"links": [L_LIVE, L_SLACK_ARROW, L_ENRICH, L_GAPS5]},
         {"label": "Cerebro",
          "text": "Cerebro owns the Ledger (\"Owner Cerebro Team\"), a record of every governed decision that can only be added to, never changed; policy results can be sent to it. Only the S1-G page's title and summary were read; two research files disagree on whether the Ledger HLD page was read later. (summary)",
          "links": [L_LEDGER, L_S1G]},
     ],
     "terms": [("KITT", "one of ten \"foundation capabilities\" teams in Project 2030"), ("Fact Store", "meant to be the one place where every platform write goes through"), ("Live doc", "a Confluence page"), ("S1-G", "a page titled \"Record the Platform Ledger\""), ("Gateway", "sits in front of KITT reads"), ("Fact Reader", "a read door to the Fact Store (named on other teams' dependency rows)"),
               ("Ledger", "the \"immutable, append-only record of every governed decision\""), ("read flow, hosted in, hosts, Policy Governance, REST API, MCP, Ingestion, Arrow Flight, Enrichment, governed decision", "Not stated in the sources")],
     "sources": [L_ORG, L_LIVE, L_SLACK_ARROW, L_ENRICH, L_GAPS5, L_LEDGER, L_S1G]},

    {"id": "c8", "style": "key-concept", "content": True, "where": "Part 1 · Who's who",
     "title": "Which other teams are named near KITT?",
     "context": ("These teams are named in different sources; each point shows only the link its own source states. (summary)"),
     "points": [
         {"label": "Keystone and Nima",
          "text": "Keystone (Authentication / Authorization; lead John Mathis) and Nima (the authorization system) are named together: KITT's store enforces Nima's permissions. The page read does not say Keystone owns Nima. (summary)",
          "quote": "Nima is the authority", "by": "ADR-0021",
          "plain": "In everyday words: the Fact Store follows the permissions Nima decides. (summary)",
          "links": [L_ORG, L_ADR]},
         {"label": "Design / UI team",
          "text": "Finished the proposed policy-management design. (summary)",
          "quote": "all set with the proposed design for policy management", "by": "Bhavin, 2026-10-16",
          "link": L_SLACK_DESIGN},
         {"label": "Other teams named on the org page",
          "text": "Catapult, Keystone, Matrix, Aurora, Arrow, Cerebro, Apollo, Design System. The list comes from a draft that is not yet signed off. (summary)",
          "links": [L_GLOSS, L_ORG]},
     ],
     "terms": [T_KITT, T_ORG, ("Nima", "the authorization system whose permissions KITT's store enforces"),
               ("Catapult", "Decision Queue UI"), ("Matrix", "Gateway, REST API & MCP"), ("Aurora", "Ontology, Outcome Management"),
               ("Arrow", "Ingestion, Arrow Flight; Enrichment"), ("Cerebro", "owns the Ledger"), ("Authentication / Authorization, Apollo, Design System", "Not stated in the sources")],
     "sources": [L_ORG, L_ADR, L_SLACK_DESIGN, L_GLOSS]},

    {"id": "c9", "style": "comparison", "content": True, "where": "Part 1 · Who's who",
     "title": "Which team owns Unit of Work?",
     "context": ("The org page and Squire's notes show it in different places. Elijah said a team is coming to take it; Jackson said he does not know which team. "
                 "The sources do not settle it. (summary)"),
     "axis": "Who owns Unit of Work",
     "points": [
         {"label": "Org Structure page", "text": "\"Unit Of Work Tracker\" is a Lumen area (lead Oren Tamam). (summary)", "link": L_ORG},
         {"label": "Squire's notes", "text": "It sits in the \"TBD column\" of the org page, with Oren Tamam as lead. (summary)", "link": L_GLOSS},
         {"label": "People's words",
          "text": "Elijah said a team is coming to take it. On 2026-10-22 Jackson said he does not know which team that is. (summary)",
          "quote": "A team is coming over to take the Unit of Work", "by": "Elijah, 2026-10-21",
          "plain": "In everyday words: a team is coming to take the Unit of Work. Jackson's own words: \"I don't know which team is taking Unit of Work.\" (summary)",
          "links": [L_SLACK_UOW, L_ASKS]},
     ],
     "terms": [("Unit of Work", "Squire's glossary draft says \"They all commit or none do\" (the draft is not yet signed off)"),
               T_ORG, ("Squire", "its goal was \"one page so he never misses his job\""), ("Unit Of Work Tracker, Lumen, TBD", "Not stated in the sources")],
     "sources": [L_ORG, L_GLOSS, L_SLACK_UOW, L_ASKS]},
]
