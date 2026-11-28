"""Part 2, source section 7: "What Squire was supposed to tell you about KITT" (14 points).
The section has no web links, so each point links to its local Squire file, as a path relative to S
(S = agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions). SQ = /Users/andre.richardson/squire;
SD = .../pv-arichards/battery-harness/pv-engineering/squire-dashboard.
"""

SQ = "file:../../../../../squire/"
SD = "file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/"

L_REQ = (SQ + "REQUIREMENTS.md", "Squire's requirements file (REQUIREMENTS.md)")
L_PROMPT = (SQ + "PROMPT.md", "Squire's instructions file (PROMPT.md)")
L_ASKS = (SQ + "ASKS-VERBATIM.md", "Squire's file of your asks (ASKS-VERBATIM.md)")
L_ADR26 = (SD + "docs/adr/0026-he-wants-one-place-to-see-the.md", "Squire design note 0026, 'he wants one place to see the...'")
L_SPEC = (SD + "docs/reference/SPEC.md", "Squire's main spec (SPEC.md)")
L_WIDGET = (SD + "workspace/scratch/widget-expectations.md", "Squire's widget notes (widget-expectations.md)")
L_REPOS = (SD + "sq-private/kitt-repos.json", "Squire's list of KITT code folders (kitt-repos.json)")
L_FROM_J = (SD + "sq-private/notes/sources-from-jackson.md", "Squire's note of sources you supplied (sources-from-jackson.md)")
L_LEANKIT = (SD + "sq-private/leankit.json", "Squire's LeanKit note (leankit.json)")
L_SRCMAP = (SD + "sq-private/research/source-map-2026-10-29.md", "Squire's source map, 2026-10-29 (source-map-2026-10-29.md)")
L_SLACK_PM = ("https://planview.slack.com/archives/C0C5TTCDJJX/p1793367542011789", "Slack #p1-pd-pm-all, 2026-10-30")
L_ADR21 = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850", "Fact Store page (ADR-0021)")
L_CONFIG = (SD + "sq-private/config.local.json", "Squire's settings file (config.local.json)")
L_DRAFT = (SD + "sq-private/notes/2026-11-04-glossary-and-scope-draft.md", "Squire's glossary and scope draft")

WHERE = "Part 2 · 7. What Squire was supposed to tell you about KITT"

SLIDES = [
    {"id": "g1", "style": "key-concept", "content": True, "where": WHERE,
     "title": "What did you ask Squire to tell you about your team?",
     "context": ("Squire's goal was one page so you never miss your job. These points give that goal and two requests "
                 "quoted word for word. (summary)"),
     "points": [
         {"label": "The goal",
          "text": "One page so you never miss your job. Most of all, what your team (KITT) is doing and planning. (summary)",
          "quote": "especially what his team (KITT, inside Portfolio Intelligence / \"2030\") is doing and planning.",
          "by": "REQUIREMENTS.md",
          "link": L_REQ},
         {"label": "Your first message",
          "text": "You wanted to refresh and get updated information on your job so you miss nothing, especially the goings on of your team. (summary)",
          "quote": "constantly able to refresh and get update[d] information on what's happening with my job so that I'm not missing anything.",
          "by": "You, first message (M01), in PROMPT.md",
          "link": L_PROMPT},
         {"label": "A summary over time",
          "text": "A request for a summary over time of the work and of your team's plans. (summary)",
          "quote": "An over time summary of what is happening and state of the work and what my team is working on/planning so I'm as up to date as possible.",
          "by": "Message M06.3, in ASKS-VERBATIM.md",
          "link": L_ASKS},
     ],
     "terms": [
         ("Squire", "The projects these notes come from (\"Squire projects (read-only research)\"); goal: one page so you never miss your job."),
         ("KITT", "Your team: the quoted line says \"his team (KITT, inside Portfolio Intelligence / \"2030\")\"."),
         ("Portfolio Intelligence / 2030", "Not stated in the sources"),
         ("refresh", "Not stated in the sources"),
         ("M01, M06.3", "Message numbers; the sources say no more."),
     ],
     "sources": [L_REQ, L_PROMPT, L_ASKS]},

    {"id": "g2", "style": "key-concept", "content": True, "where": WHERE,
     "title": "What else was the Squire page meant to hold?",
     "context": ("These points list what else the page was to hold: meeting results, a set of reference items, and a "
                 "section of questions you could ask. Not stated in the sources: how these items connect to one "
                 "another. (summary)"),
     "points": [
         {"label": "Meetings",
          "text": "What came out of meetings: the decisions and the action items, with transcript notes as the source. (summary)",
          "quote": "decisions and action items from meetings",
          "by": "Squire's instructions file (PROMPT.md)",
          "link": L_PROMPT},
         {"label": "Also wanted",
          "text": "Who is who; a glossary; \"a wiki of everything team KITT and Platform Foundations own\"; meeting history; "
                  "links and docs; to-dos from your manager or senior; \"the team's GitHub repositories, and what each one "
                  "is for\"; and \"the overall flow of the system architecture\". (summary)",
          "plain": "In everyday words: you wanted a wiki of everything KITT and Platform Foundations own, the "
                   "team's code folders (repositories) with what each one is for, and the overall flow of the system "
                   "architecture. (summary)",
          "link": L_ADR26},
         {"label": "Questions you could ask",
          "text": "A section called \"Questions you could ask\": questions that fit a meeting and add views that "
                  "backend-heavy engineers may miss, for example UX mocks using custom components not in PVDS. (summary)",
          "links": [L_ASKS, L_REQ]},
     ],
     "terms": [
         ("decisions, action items, transcript notes, glossary, wiki, Platform Foundations, GitHub, system architecture, backend-heavy engineers, UX mocks, custom components", "Not stated in the sources"),
         ("repository (repo)", "A shared code folder (the catch-up page's wording, marked \"wording mine\")."),
         ("PVDS", "Squire's glossary draft (not yet final): \"Planview Design System: \"PVDS is Planview's forward-looking design system, shared across products.\"\""),
     ],
     "sources": [L_PROMPT, L_ADR26, L_ASKS, L_REQ, L_DRAFT]},

    {"id": "g3", "style": "main-side-cards", "content": True, "where": WHERE,
     "title": "How was the Squire page meant to be laid out and named?",
     "context": ("The notes give the page order, then a later naming of six widgets. Not stated in the sources: how "
                 "the two fit together. (summary)"),
     "points": [
         {"label": "Page order",
          "text": "A short \"Needs you\" strip, then team topics with new-since-last-visit markers, then a \"what changed\" feed. (summary)",
          "link": L_REQ},
         {"label": "Later naming: six widgets",
          "text": "Later naming: six home-page widgets (Advisory, Primacy, Focals, Flux, KITT, Itinerary); \"Team lanes → KITT\". (summary)",
          "links": [L_WIDGET, L_SPEC]},
         {"label": "The KITT widget",
          "text": "Your items first, the team's second, both visible. Open: which items are yours and which the team's. (summary)",
          "quote": "mine primary, team secondary. both visible.",
          "by": "Squire's widget notes (widget-expectations.md)",
          "links": [L_WIDGET, L_SPEC]},
         {"label": "What it showed on 2026-11-03",
          "text": "After the 2026-11-03 refresh, the KITT widget showed 7 lanes (counts 50, 0, 0, 0, 0, 12, 0): 2 shown plus \"+5 more\". (summary)",
          "link": L_WIDGET},
     ],
     "terms": [
         ("widget", "Not stated in the sources"),
         ("Advisory, Primacy, Focals, Flux, Itinerary", "Not stated in the sources"),
         ("strip, feed", "Not stated in the sources"),
         ("lane", "Squire's notes use the word for the widget (\"Team lanes → KITT\"; a data note says \"lanes = channels (mine)\") and for the front end or back end label on a code folder, which is \"a guess\". The sources say no more."),
         ("refresh", "Not stated in the sources"),
     ],
     "sources": [L_REQ, L_WIDGET, L_SPEC]},

    {"id": "g4", "style": "key-concept", "content": True, "where": WHERE,
     "title": "Where does Squire look for news about your team?",
     "context": ("These points are Squire's sources for KITT: how it confirms the team, its Slack channels and a board. "
                 "Not stated in the sources: how these three connect. (summary)"),
     "points": [
         {"label": "Confirming the team",
          "text": "Squire is to confirm the team \"via the context discussed in the channels\", never by name alone. (summary)",
          "link": L_PROMPT},
         {"label": "Slack sources",
          "text": "Squire's Slack sources for KITT are #team-kitt, #2030-policy-engine-arch, #2030-policy-engine-pm and "
                  "#2030-policy-engine-ux, with #pv-arichards-dash as the hub. (summary)",
          "link": L_REQ},
         {"label": "A LeanKit board",
          "text": "Still pending: the LeanKit board https://planview.leankit.com/board/2537253766 feeds Primacy. (summary)",
          "link": L_LEANKIT},
     ],
     "terms": [
         ("Slack, channel, hub", "Not stated in the sources"),
         ("LeanKit, board, Primacy", "Not stated in the sources"),
     ],
     "sources": [L_PROMPT, L_REQ, L_LEANKIT]},

    {"id": "g5", "style": "key-concept", "content": True, "where": WHERE,
     "title": "Which code folders does Squire watch for KITT?",
     "context": ("The five folders supplied by you, their labels, and one note that conflicts with the list. (summary)"),
     "points": [
         {"label": "Five code folders",
          "text": "Squire's team-change watch covers five KITT code folders (repositories), supplied by you on 2026-11-04: ps-p0/Planview.Framework (back end), "
                  "ps-p0/Planview.Capabilities (back end), ps-p0/policy-playground (front end), ps-p0/Planview.Runtime (no label shown), "
                  "pv-platforma/dovetail projects/PI (front end). (summary)",
          "links": [L_REPOS, L_FROM_J]},
         {"label": "The labels are guesses",
          "text": "The back end and front end labels are marked guesses. (summary)",
          "link": L_REPOS},
         {"label": "A conflicting message",
          "text": "One note says the team is doing little in ps-p0 right now. It disagrees with the list, and the files do not settle it. (summary)",
          "quote": "not really doing much in ps-p0 at the moment",
          "by": "Ryan Baumgardner, direct message, 2026-10-27, as recorded in Squire's source map",
          "link": L_SRCMAP},
     ],
     "terms": [
         ("repository (repo)", "A shared code folder (the catch-up page's wording, marked \"wording mine\")."),
         ("team-change watch", "Squire's watch on changes in KITT's code folders (\"KITT's change watch\"). Not stated in the sources: more than that."),
         ("back end, front end, ps-p0, pv-platforma, projects/PI", "Not stated in the sources"),
         ("dovetail", "Squire's glossary draft (not yet final): \"A front end component integration infrastructure. It allows applications, written in React using Typescript, to be quickly and easily embedded into other Planview applications.\""),
     ],
     "sources": [L_REPOS, L_FROM_J, L_SRCMAP, L_DRAFT]},

    {"id": "g6", "style": "key-concept", "content": True, "where": WHERE,
     "title": "What do Squire's notes record as the description of KITT's work?",
     "context": ("Squire's notes record descriptions of KITT's work; two have a stated limit. "
                 "Not stated in the sources: how the three connect. (summary)"),
     "points": [
         {"label": "Ryan Niemeyer's own words",
          "text": "His Slack message about KITT. (summary)",
          "quote": "Our team (KITT) is building the fact (mutation) store and policy functionality.",
          "by": "Ryan Niemeyer, 2026-10-30",
          "links": [L_DRAFT, L_SLACK_PM]},
         {"label": "Squire's draft sentence",
          "text": "Squire's draft has a longer sentence citing that message. The notes say it is pending your sign-off; the draft says a check is open before it goes to you as final; one line says \"Approved short description\". (summary)",
          "quote": "the fact (mutation) store and policy functionality, pushing for something end to end (UI to API to backend) that can unblock a path for others.",
          "by": "Squire's draft, citing Ryan Niemeyer",
          "plain": "In everyday words: building the Fact Store and policy features, pushing for something end to end that can clear a path for others. (summary)",
          "link": L_DRAFT},
         {"label": "A description you approved",
          "text": "A 10-29 description you approved is in config.local.json; its text is not quoted. (summary)",
          "link": L_CONFIG},
     ],
     "terms": [
         ("Fact Store", "Renamed from \"mutation store\"; \"the one write-and-record system for platform data\" (ADR-0021)."),
         ("policy, Decision", "Policy: \"The rulebook a Decision is checked against: applies_to, predicate, effect (warn, block, escalate)\". Decision: \"The only writer. A signed, scoped, atomic changeset.\" (Squire's glossary draft, not yet final)"),
         ("sign-off, applies_to, predicate, effect, atomic, UI, API, backend", "Not stated in the sources"),
     ],
     "sources": [L_DRAFT, L_SLACK_PM, L_ADR21, L_CONFIG]},

    {"id": "g7", "style": "key-concept", "content": True, "where": WHERE,
     "title": "What roadmap items do Squire's notes list for KITT?",
     "context": ("Squire's notes list roadmap items for KITT, read from a cut-off search excerpt. Squire's glossary draft "
                 "(not yet final) says the roadmap's name \"Facts Mutation Store\" has \"not caught up\" with the team's newer "
                 "name, \"Fact Store\"; another research file says only that Fact Store \"appears to be\" the newer name. (summary)"),
     "points": [
         {"label": "The items",
          "text": "Facts Mutation Store, Workflow Rule Engine, Business Rule Engine, Business Rules / Workflow Rules / Policy, and Write Back - Policy. (summary)",
          "link": L_DRAFT},
         {"label": "Where they were read",
          "text": "They were read from a cut-off search excerpt. (summary)",
          "link": L_DRAFT},
         {"label": "What may be missing",
          "text": "Because the excerpt was cut off, there may be more items. (summary)",
          "link": L_DRAFT},
     ],
     "terms": [
         ("Facts Mutation Store", "Squire's glossary draft (not yet final): \"The Org page (2026-11-04) and the TechnicalRoadmap (2026-11-03) say \"Mutation Store\" / \"Facts Mutation Store\"\" and \"the Org page and roadmap have not caught up\" with \"Fact Store\". Another research file says Fact Store \"appears to be its newer name\" and that \"the Confluence pages I read do not state the rename\"."),
         ("roadmap", "Squire's glossary draft (not yet final): \"The durable sequence: the intended progression of capabilities that carries the POC and MVP toward the longer-term vision.\""),
         ("Business Rule Engine", "Squire's glossary draft (not yet final): \"Evaluates rules, returns approve or reject. Same engine, different rule sets\": mutation rules in the Governed Mutator, customer policies in Policy Governance."),
         ("Workflow Rule Engine", "Squire's glossary draft (not yet final): ADR-0020 title: \"Adopt a Workflow Rule Engine for PlanviewOne, Riding Over ADR-0019's Business Rule Engine.\""),
         ("Write Back - Policy, search excerpt", "Not stated in the sources"),
     ],
     "sources": [L_DRAFT]},
]
