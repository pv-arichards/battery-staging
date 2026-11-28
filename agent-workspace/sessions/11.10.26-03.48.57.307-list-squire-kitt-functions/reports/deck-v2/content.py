"""Slide content for deck v2. First slice: title, roadmap, Part 1 opening, "In one minute".

Every sentence is built from phrases in reports/kitt-catch-up.html section 1 (and the approved
model sentence in plans/deck-v2-spec.md), retold in everyday words. "(summary)" marks a retelling.
The 3-Part grouping is mine, for Jackson's approval (his pick: "3 Parts, 9 sections inside").
"""

L_ORG = ("https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698", "Org Structure page")
L_SLACK_PM = ("https://planview.slack.com/archives/C0C5TTCDJJX/p1793367542011789", "a Slack message, 2026-10-30")
L_ADR = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850", "the Fact Store design page")
L_GOV = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737", "Governance in PI page")
L_S1 = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802", "S1 - Policies page")
L_PR104 = ("https://github.com/ps-p0/Planview.Framework/pull/104", "Framework change #104")
L_PR64 = ("https://github.com/ps-p0/Planview.Capabilities/pull/64", "Capabilities change #64")
L_PR10444 = ("https://github.com/pv-platforma/dovetail/pull/10444", "dovetail change #10444")
L_SLACK_KITT = ("https://planview.slack.com/archives/C0BLM0R93QW/p1792588010345789", "a Slack message in the team channel, 2026-10-21")

PARTS = [
    ("01", "The team and its work", "What KITT is and builds, who is who, and the words the team uses."),
    ("02", "Where the work stands", "Progress so far, the last 30 days, and what Squire was meant to tell you."),
    ("03", "What to read, and what is unknown", "Documents to read first, and the gaps and disagreements."),
]

SLIDES = [
    {"id": "s0-1", "style": "title", "where": "KITT catch-up",
     "label": "KITT catch-up", "title": "Your team, KITT",
     "meta": ["Built 2026-11-10", "Covers 2026-10-11 to 2026-11-10",
              "From Squire notes, Slack, Teams, GitHub and Confluence"]},
    {"id": "s0-2", "style": "roadmap", "where": "Roadmap", "title": "How this deck is laid out",
     "note": "Every slide lists its sources and explains its words in the panel on the right. (summary) = our plain retelling of the sources."},
    {"id": "s1-1", "style": "part-divider", "where": "Part 1", "part": "Part 1",
     "title": "The team and its work",
     "line": "What KITT is and builds, who is who, and the words the team uses."},
    {"id": "s1-2", "style": "opening-question", "where": "Part 1 · The team and its work",
     "question": "What is my team building, and where does it stand?",
     "note": "The next slides answer this from the sources."},
    {"id": "s1-3", "style": "key-concept", "content": True, "where": "Part 1 · In one minute",
     "title": "What is KITT, and what is it building?",
     "context": ("KITT (your team) is one of ten \"foundation capabilities\" teams (the org page's name for this group) "
                 "in Project 2030, the rebuild of PlanviewOne. In its own words, it is building the Fact Store and the "
                 "policy features. (summary)"),
     "points": [
         {"label": "Where KITT sits",
          "text": "The org page lists its areas as Governance, Rules & Policy, and Mutation Store. "
                  "Lead: Elijah Manor. Product manager: Bhavin Patel.", "link": L_ORG},
         {"label": "In its own words",
          "quote": "Our team (KITT) is building the fact (mutation) store and policy functionality.",
          "by": "Ryan Niemeyer, 2026-10-30",
          "plain": "In everyday words: KITT builds the Fact Store, which the team also calls the mutation store, "
                   "and the features for policies. (summary)", "link": L_SLACK_PM},
         {"label": "The Fact Store",
          "text": "In Project 2030, the Fact Store is meant to be the one place where information is saved and "
                  "kept. It is treated as the true copy; that is what \"system of record\" means. Its design page "
                  "is still marked \"PROPOSED\". (summary)", "link": L_ADR},
     ],
     "terms": [("foundation capabilities", "Not stated in the sources"), ("PlanviewOne", "Not stated in the sources"),
               ("Mutation Store", "Not stated in the sources; the Slack quote calls the fact store the \"mutation\" store"),
               ("PROPOSED", "the status in the design page's own table; its meaning is not stated in the sources")],
     "sources": [L_ORG, L_SLACK_PM, L_ADR]},
    {"id": "s1-4", "style": "four-column-process", "content": True, "where": "Part 1 · In one minute",
     "title": "What is the first piece of work, and where does it stand?",
     "context": ("The first build, called Slice 1, is a policy check that finds initiatives with no linked outcome. "
                 "Code for the Fact Store and the first policy work was merged in "
                 "early November, but no Confluence page read says the Fact Store is built or running. (summary)"),
     "points": [
         {"label": "The Policy Engine",
          "text": "It checks information against policies that customers define. Its first version only warns: "
                  "it should not block work on its own. (summary)", "link": L_GOV},
         {"label": "Slice 1, the first build",
          "text": "The pages disagree on whether Slice 1 has one policy or two; Part 3 shows both sides. (summary)",
          "link": L_S1},
         {"label": "Code merged so far",
          "text": "On 2026-11-06, two proposed code changes were merged: the Fact Store's storage engine (Framework "
                  "#104) and the first Fact Store and policy work (Capabilities #64). The first policy screen "
                  "(dovetail #10444) was merged on 2026-11-09. Squire's repo list calls Framework and Capabilities "
                  "back-end code and dovetail front-end code, and marks those labels as guesses. (summary)",
          "links": [L_PR104, L_PR64, L_PR10444]},
         {"label": "Still open",
          "text": "Nothing in the Confluence pages read says the Fact Store is built or running. Which team takes "
                  "the \"Unit of Work\" (\"They all commit or none do\", per Squire's glossary draft) is not settled. (summary)",
          "quote": "A team is coming over to take the Unit of Work", "by": "Elijah, 2026-10-21",
          "links": [L_ORG, L_SLACK_KITT]},
     ],
     "terms": [("initiative, linked outcome", "Not stated in the sources; a Slack message speaks of mapping \"an initiative (or set of initiatives) to an outcome\""),
               ("merged", "Not stated in the sources"), ("repo", "a shared code folder (the catch-up page's wording)"),
               ("Confluence", "Not stated in the sources"), ("Squire", "see deck-wide meaning")],
     "sources": [L_GOV, L_S1, L_PR104, L_PR64, L_PR10444, L_ORG, L_SLACK_KITT]},
]
