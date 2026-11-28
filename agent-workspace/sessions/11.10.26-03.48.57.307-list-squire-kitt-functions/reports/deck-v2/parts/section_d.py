"""Part 1 slides for source section 4 "Key terms" (18 points), letter d.

Every sentence is built from the source phrases listed in section_d-trace.md, retold in everyday words.
Gap-file corrections used (named in the trace): Unit of Work and the Consistency Orchestrator now have a
source (the PI Architecture Overview slide set, found in 5-docs-gaps.md); the old name "Mutation Store" still
appears in that slide set (5-docs-gaps.md).
"""

REL = "../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/"

L_ORG = ("https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698", "Org Structure")
L_ADR21 = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850", "the Fact Store design page (ADR-0021)")
L_SLACK = ("https://planview.slack.com/archives/C0BLM0R93QW/p1792682502387729", "Slack #team-kitt, 2026-10-22")
L_NEBULA = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543", "Nebula plan")
L_ADR30 = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9053306899", "the ADR-0030 page")
L_GOV = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737", "Governance in PI page")
L_S1 = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802", "S1 - Policies page")
L_S1G = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8864235521", "S1-G page")
L_LIVE = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9096331265", "Live doc page")
L_DECK = ("https://planview-my.sharepoint.com/:p:/p/aluther/IQAE_hwvBdEfRKXIDWxhFYWmAdEMEHbXByoD85w2v9CpDjg",
          "PI Architecture Overview")
L_GLOSS = ("file:" + REL + "sq-private/notes/2026-11-04-glossary-and-scope-draft.md",
           "Squire's glossary draft (not final)")
L_FAX = ("file:" + REL + "docs/adr/0025-fax-store-in-the-2026-10-28.md", "Squire note 0025")

T_ADR = ("ADR", "a written design decision (the catch-up page's own wording)")
T_PROPOSED = ("PROPOSED", "the status shown on the page; what it means is not stated in the sources")
T_FACT_STORE = ("Fact Store", "the one write-and-record system for platform data")
T_FACT_WRITER = ("Fact Writer", "the write door to the Fact Store")
T_FACT_READER = ("Fact Reader", "the read door to the Fact Store")
T_CONF = ("Confluence", "the company wiki (the catch-up page's own wording)")
T_SQUIRE = ("Squire", "SQ and SD: two folders the catch-up page names as its source notes; Squire is not defined")
T_SLACK = ("Slack", "Not stated in the sources")
T_PLATFORM = ("platform", "Not stated in the sources")
T_CAP = ("capability", "Not stated in the sources")

_OLD = [
    {"id": "d1", "style": "key-concept", "content": True,
     "where": "Part 1 · Key terms",
     "title": "Who is KITT, and what do Fact Store, fact and Mutation Store mean?",
     "context": ("KITT is the team, and one of its areas on the org page is called Mutation Store. A Slack message "
                 "from Josh Bush says the team is now calling it the Fact Store, but the Confluence pages read do "
                 "not state that rename. (summary)"),
     "points": [
         {"label": "KITT",
          "text": "The team. Lead: Elijah Manor. Product manager: Bhavin Patel. Its areas on the org page: "
                  "Governance, Rules & Policy, and Mutation Store. (summary)",
          "link": L_ORG},
         {"label": "Fact Store",
          "text": "The one place that both saves and records the platform's data. Its design page (ADR-0021) is "
                  "marked PROPOSED. The catch-up page says it was renamed from \"mutation store\"; the Confluence pages "
                  "read do not confirm that. (summary)",
          "quote": "also, we're calling it the fact store", "by": "Josh Bush, 2026-10-22",
          "plain": "In everyday words: Josh Bush says \"we\" are now using the name Fact Store. (summary)",
          "links": [L_ADR21, L_SLACK]},
         {"label": "Fact",
          "text": "A saved record of data. The source also calls these \"the mutations\". (summary)",
          "link": L_ADR21},
         {"label": "Mutation Store",
          "text": "KITT's area name on the org page. The Confluence pages read do not state that Fact Store is its "
                  "new name; the Slack message does. The overview slide set quoted here, updated 2026-09-28, does not "
                  "say whether Fact Store has fully replaced the old name. (summary)",
          "quote": "Fact Writer (Mutation Store)", "by": "PI Architecture Overview slides, updated 2026-09-28",
          "plain": "In everyday words: the write door's name, Fact Writer, still has Mutation Store in brackets. "
                   "(summary)",
          "links": [L_ORG, L_SLACK, L_DECK]},
         {"label": "\"fax store\"",
          "text": "The words \"fax store\" in the 2026-10-28 notes mean Fact Store. (summary)",
          "quote": "\"fax store\" in the 2026-10-28 team meeting notes means the Fact Store",
          "by": "Squire note 0025 (Andre, 2026-10-29)",
          "link": L_FAX},
     ],
     "terms": [
         ("KITT", "the team: lead Elijah Manor, PM Bhavin Patel"),
         T_FACT_STORE, T_FACT_WRITER,
         ("Mutation Store", "KITT's area name on the org page"),
         ("mutation", "Not stated in the sources"),
         ("Governance / Rules & Policy", "Not stated in the sources"),
         ("org page", "Org Structure, a page on Confluence"),
         T_CONF, T_SLACK, T_PLATFORM, T_ADR, T_PROPOSED,
         ("PI", "Portfolio Intelligence"),
         ("architecture", "Not stated in the sources"),
         T_SQUIRE,
     ],
     "sources": [L_ORG, L_ADR21, L_SLACK, L_DECK, L_FAX]},

    {"id": "d2", "style": "key-concept", "content": True,
     "where": "Part 1 · Key terms",
     "title": "How does the Fact Store save, group and read information?",
     "context": ("The Fact Store design page says every save goes through one place, in order, for each customer "
                 "environment (a \"tenant\"). The Nebula plan, another team's page, names the two doors in and out. "
                 "(summary)"),
     "points": [
         {"label": "Fact Reader and Fact Writer",
          "text": "The read door (Fact Reader) and the write door (Fact Writer) to the Fact Store. They are named "
                  "on other teams' dependency rows (the Nebula plan marks several KITT dependencies \"(inferred)\"); "
                  "no page was found for their design by name. (summary)",
          "link": L_NEBULA},
         {"label": "Tenant and group",
          "text": "A tenant is one customer in one environment; each tenant is standalone. A group is a set of tenants "
                  "stored together (a storage grouping only). (summary)",
          "quote": "each tenant is standalone", "by": "the Fact Store design page",
          "plain": "In everyday words: each customer environment stands on its own. (summary)",
          "link": L_ADR21},
         {"label": "Write pass",
          "text": "The single ordered step every save goes through, called \"the single write pass\". (summary)",
          "quote": "the single write pass", "by": "the Fact Store design page",
          "plain": "In everyday words: one step, in one order, for every save. (summary)",
          "link": L_ADR21},
         {"label": "System of record (SoR)",
          "text": "The place treated as the true copy. The page is marked PROPOSED. (summary)",
          "quote": "authoritative fact system of record and single write substrate",
          "by": "the Fact Store design page",
          "plain": "In everyday words: the page describes the Fact Store as the true copy and the one place that "
                   "saves information. (summary)",
          "link": L_ADR21},
     ],
     "terms": [
         T_FACT_STORE, T_FACT_READER, T_FACT_WRITER,
         ("Nebula", "a group that depends on KITT"),
         ("dependency row", "Not stated in the sources"),
         ("tenant", "one customer in one environment"),
         ("group", "a set of tenants stored together (a storage grouping only)"),
         ("write pass", "the single ordered step every write goes through"),
         ("system of record (SoR)", "the place treated as the true copy"),
                           T_ADR, T_PROPOSED,
     ],
     "sources": [L_NEBULA, L_ADR21]},

    {"id": "d3", "style": "key-concept", "content": True,
     "where": "Part 1 · Key terms",
     "title": "Which other words should I know: Nima, the Host words and the Ledger?",
     "context": ("These three words are: the permissions system, the steps that "
                 "run at commit, and a record of decisions. Not stated in the sources: one link that joins all "
                 "three. (summary)"),
     "points": [
         {"label": "Nima",
          "text": "The authorization (permissions) system whose permissions the store enforces. A read gives back "
                  "only what the person is allowed to see, and the permissions come from Nima. The page says "
                  "\"Nima is the authority\". (summary)",
          "quote": "Nima is the authority", "by": "the Fact Store design page",
          "plain": "In everyday words: Nima has the final say on permissions. (summary)",
          "link": L_ADR21},
         {"label": "Host, Package, Outbox, Relay, Change record, Notification",
          "text": "These six words are defined in a table on the ADR-0030 page, a related proposal (author Moshe "
                  "Torban, not stated as KITT; PROPOSED). There the Fact Store acts as the \"host\": it runs each "
                  "capability's small \"package\" at commit, reads once, and writes notifications to an \"outbox\" "
                  "table that a \"relay\" publishes to an event stream. Search snippets also show it \"emits change "
                  "records\". One research note lists this page as read in full; another lists it under \"Searched only (page not opened)\" and adds \"Already read in 5-docs.md.\" (summary)",
          "link": L_ADR30},
         {"label": "Ledger",
          "text": "A record of decisions that can only be added to (\"append-only\"). The Cerebro team owns it. "
                  "Policy results can be sent to it. The page was seen by title and summary only. (summary)",
          "link": L_S1G},
     ],
     "terms": [
         T_FACT_STORE,
         ("Nima", "the authorization system whose permissions the store enforces"),
         ("authorization", "Not stated in the sources"),
         T_ADR,
         T_PROPOSED,
         ("host", "the Fact Store runs each capability's small package at commit"),
         ("package", "each capability's small piece that the host runs at commit"),
         ("outbox", "a table the Fact Store writes notifications to"),
         ("relay", "publishes the outbox's notifications to an event stream"),
         ("change record", "Not stated in the sources"),
         ("notification", "what the Fact Store writes to the outbox table"),
         T_CAP,
         ("commit", "Not stated in the sources"),
         ("event stream", "Not stated in the sources"),
         ("Ledger", "append-only record of decisions"),
         ("Cerebro", "the team that owns the Ledger"),
         ("append-only", "Not stated in the sources"),
     ],
     "sources": [L_ADR21, L_ADR30, L_S1G]},

    {"id": "d4", "style": "key-concept", "content": True,
     "where": "Part 1 · Key terms",
     "title": "What do the policy words mean: Policy Engine, Slice 1, initiative and outcome?",
     "context": ("The Policy Engine checks information against policies, and Slice 1, the first build, is a policy "
                 "check on initiatives and the outcomes they link to. A draft note in Squire's files adds its own "
                 "meaning of \"policy\". (summary)"),
     "points": [
         {"label": "Policy Engine",
          "text": "If-then checks on portfolio data, with an explained result. (summary)",
          "quote": "evaluates information against customer-defined policies", "by": "Governance in PI page",
          "plain": "In everyday words: it checks information against policies that customers define. (summary)",
          "link": L_GOV},
         {"label": "Atomic check",
          "text": "One policy test on one item, using its current data. (summary)",
          "link": L_GOV},
         {"label": "Slice 1",
          "text": "The first build; the source page covers it under \"What KITT is building, explained\". Its policy: "
                  "\"Every in-scope initiative should have one or more valid linked outcomes.\" (summary)",
          "quote": "Every in-scope initiative should have one or more valid linked outcomes.",
          "by": "S1 - Policies page",
          "plain": "In everyday words: each initiative the check covers should link to at least one outcome that "
                   "counts. (summary)",
          "link": L_S1},
         {"label": "Initiative and outcome",
          "text": "An initiative is a work item. An outcome is the result it should serve. The link between them "
                  "is many-to-many. (summary)",
          "link": L_S1},
         {"label": "Policy (Squire's note)",
          "text": "A draft note in Squire's files (not yet signed off) calls a policy \"The rulebook a Decision is "
                  "checked against\", with three named parts. (summary)",
          "quote": "applies_to, predicate, effect (warn, block, escalate)",
          "by": "Squire's glossary draft (draft, not yet signed off)",
          "plain": "In everyday words: the note names three parts of a policy, and the last part can be warn, "
                   "block or escalate. (summary)",
          "link": L_GLOSS},
     ],
     "terms": [
         ("Policy Engine", "if-then checks on portfolio data with an explained result"),
         ("atomic check", "one policy test on one item using its current data"),
         ("Slice 1", "the first build"),
         ("S1", "Not stated in the sources"),
         ("initiative", "a work item"),
         ("outcome", "the result an initiative should serve"),
         ("many-to-many", "Not stated in the sources"),
         ("in-scope", "Not stated in the sources"),
         ("portfolio", "Not stated in the sources"),
         ("PI", "Portfolio Intelligence"),
         ("applies_to, predicate, effect, Decision", "Not stated in the sources"),
         ("warn, block, escalate", "Not stated in the sources"),
         T_SQUIRE, T_CONF,
     ],
     "sources": [L_GOV, L_S1, L_GLOSS]},

    {"id": "d5", "style": "key-concept", "content": True,
     "where": "Part 1 · Key terms",
     "title": "Which words are still not fully explained: Unit of Work, WBS and the glossary list?",
     "context": ("These words are used in the sources but are not fully defined on the Confluence pages read. "
                 "(summary)"),
     "points": [
         {"label": "Unit of Work",
          "text": "The Confluence pages read give no definition. A later search found it in an overview slide set "
                  "(updated 2026-09-28): the Fact Writer records the unit of work in the \"distributed cache\". "
                  "Squire's draft note says \"The unit of work decides what commits together.\" (summary)",
          "quote": "They all commit or none do", "by": "Squire's glossary draft (draft, not yet signed off)",
          "plain": "In everyday words: a group of items that are all saved together, or none of them is saved. "
                   "(summary)",
          "links": [L_GLOSS, L_LIVE, L_DECK]},
         {"label": "WBS",
          "text": "It appears on the live doc but is not defined there. (summary)",
          "quote": "Transform Common WBS to PI Initiatives", "by": "Live doc, 2026-11-06",
          "plain": "In everyday words: the line uses WBS without explaining it. (summary)",
          "link": L_LIVE},
         {"label": "Other terms with no definition",
          "text": "The catch-up page lists BRE, WRE, Policy Governance, Consistency Orchestrator, Onetology, "
                  "Service Fabric, Dovetail, PVDS and Scotty as having no definitions in the research notes. Gap; "
                  "fix: read GLOSSARY.md (not read). Squire's glossary draft gives meanings to eight of them: seven on the next slide, the "
                  "Consistency Orchestrator on this slide; for Scotty it found no page that defines it. (summary)",
          "link": L_GLOSS},
         {"label": "Consistency Orchestrator",
          "text": "A later search found one meaning, in the overview slide set (updated 2026-09-28): it "
                  "\"holds a query until the units of work touching those facts have settled in every capability "
                  "involved\"; a read waits until the saves touching that information have finished. (summary)",
          "quote": "holds a query until the units of work touching those facts have settled in every capability "
                   "involved",
          "by": "PI Architecture Overview slides, updated 2026-09-28",
          "plain": "In everyday words: a read waits until the saves touching that information have finished. "
                   "(summary)",
          "link": L_DECK},
     ],
     "terms": [
         ("Unit of Work", "Squire's draft note: \"They all commit or none do\""),
         ("commit", "Not stated in the sources"),
         T_FACT_WRITER,
         ("distributed cache", "Not stated in the sources"),
         ("WBS", "Not stated in the sources"),
         ("live doc", "a Confluence page (2026-11-06)"),
         ("PI", "Portfolio Intelligence"),
         ("BRE, WRE, Policy Governance, Onetology, Service Fabric, Dovetail, PVDS",
          "defined on the next slide (draft)"),
         ("Scotty", "no page found that defines it (draft)"),
         ("Consistency Orchestrator", "holds a read until the saves have settled"),
         ("GLOSSARY.md", "a Squire file; not read"),
         ("BRE", "Business Rule Engine (draft)"),
         ("WRE", "Workflow Rule Engine (draft)"),
         ("Policy Governance", "evaluates policies and writes violations (draft)"),
         ("Onetology", "one entity model (draft)"),
         ("Service Fabric", "the capabilities that govern and use facts (draft)"),
         ("Dovetail", "embeds applications into other Planview applications (draft)"),
         ("PVDS", "Planview Design System (draft)"),
         ("violations", "Not stated in the sources"),
         ("entity model", "Not stated in the sources"),
         ("embedded", "Not stated in the sources"),
         ("Insight Engine", "Not stated in the sources"),
         ("Ontology Mapping", "Not stated in the sources"),
         ("Decision", "Not stated in the sources"),
         ("glossary draft", "a draft note"),
         T_SQUIRE, T_CONF,
         ("capability", "Not stated in the sources"),
         ("fact", "a saved record of data"),
         ("architecture", "Not stated in the sources"),
     ],
     "sources": [L_GLOSS, L_LIVE, L_DECK]},
]


_NOPLAIN = set()
_NOQUOTE = {"Tenant and group", "Write pass", "System of record (SoR)", "Nima", "Slice 1",
            "Consistency Orchestrator"}


def _card(label):
    for sl in _OLD:
        for p in sl["points"]:
            if p["label"] == label:
                p = dict(p)
                if label in _NOPLAIN:
                    p.pop("plain", None)
                if label in _NOQUOTE:
                    for k in ("quote", "by", "plain"):
                        p.pop(k, None)
                return p
    raise KeyError(label)


def _terms(*names):
    seen, out = set(), []
    for sl in _OLD:
        for t in sl["terms"]:
            if t[0] in names and t[0] not in seen:
                seen.add(t[0])
                out.append(t)
    return out


def _src(points):
    seen, out = set(), []
    for p in points:
        for l in ([p["link"]] if "link" in p else []) + p.get("links", []):
            if l[0] not in seen:
                seen.add(l[0])
                out.append(l)
    return out


def _slide(sid, style, title, context, labels, terms):
    pts = [_card(x) for x in labels]
    tl = _terms(*terms)
    unk = [t[0] for t in tl if t[1] == "Not stated in the sources"]
    tl = [t for t in tl if t[1] != "Not stated in the sources"]
    if unk:
        tl.append((", ".join(unk), "Not stated in the sources"))
    return {"id": sid, "style": style, "content": True, "where": "Part 1 · Key terms", "title": title,
            "context": context, "points": pts, "terms": tl, "sources": _src(pts)}



_OLD[-1]["points"] += [
    {"label": "BRE and WRE",
     "text": "Squire's glossary draft gives BRE as \"Business Rule Engine\" and WRE as \"Workflow Rule Engine\" "
             "(the WRE name comes from the title of a proposed page, ADR-0020). The draft quotes the overview slides: the BRE \"Evaluates rules, returns approve or reject.\" (summary)",
     "plain": "In everyday words: the BRE looks at rules and answers approve or reject. (summary)",
     "link": L_GLOSS},
    {"label": "Onetology, Dovetail and PVDS",
     "text": "The draft quotes the slide notes: \"'Onetology' means one entity model.\" Dovetail lets applications "
             "be \"quickly and easily embedded into other Planview applications\". PVDS is the \"Planview "
             "Design System\". The draft saw Dovetail and PVDS only as search text. (summary)",
     "plain": "In everyday words: Onetology is one entity model for the whole platform, Dovetail places applications inside other "
              "Planview applications, and PVDS is Planview's design system. (summary)",
     "link": L_GLOSS},
    {"label": "Policy Governance and Service Fabric",
     "text": "Policy Governance \"Evaluates policies and writes violations.\" Service Fabric is \"the capabilities "
             "that govern and use facts\", in the draft's quote of the overview slides. (summary)",
     "plain": "In everyday words: Policy Governance checks policies and records violations; Service Fabric is the "
              "group of parts that govern and use facts. (summary)",
     "link": L_GLOSS},
]

_CTX = {o["id"]: o["context"] for o in _OLD}

SLIDES = [
    _slide("d1", "key-concept", "Who is KITT, and what are the Fact Store and a fact?",
           "KITT is the team. Its areas on the org page include Mutation Store, and a Slack message from Josh Bush "
           "says \"we\" now call it the Fact Store. (summary)",
           ["KITT", "Fact Store", "Fact"],
           ["KITT", "Fact Store", "mutation", "ADR", "PROPOSED", "platform", "org page", "Confluence",
            "Slack"]),
    _slide("d2", "key-concept", "What are the Mutation Store, \"fax store\" and the Fact Reader and Writer?",
           "A Slack message says \"we\" now call the Mutation Store the Fact Store. The Nebula plan names the "
           "two doors. (summary)",
           ["Mutation Store", "\"fax store\"", "Fact Reader and Fact Writer"],
           ["Fact Store", "KITT", "PI", "Squire", "Nebula", "dependency row", "Confluence", "Slack"]),
    _slide("d3", "key-concept", "How does the Fact Store group, save and keep information?",
           "The Fact Store design page says every save goes through one place, in order, for each customer "
           "environment (a \"tenant\"). (summary)",
           ["Tenant and group", "Write pass", "System of record (SoR)"],
           ["Fact Store", "tenant", "group", "write pass", "system of record (SoR)", "ADR",
            "PROPOSED"]),
    _slide("d4", "key-concept", "Which other words should I know: Nima, the Host words and the Ledger?",
           _CTX["d3"],
           ["Nima", "Host, Package, Outbox, Relay, Change record, Notification", "Ledger"],
           ["Fact Store", "Nima", "authorization", "ADR", "PROPOSED", "host", "package", "outbox", "relay", "change record",
            "notification", "capability", "commit", "event stream", "Ledger", "Cerebro", "append-only"]),
    _slide("d5", "key-concept", "What do the policy words mean: Policy Engine, atomic check, initiative and outcome?",
           "The Policy Engine checks information against policies. Initiatives and outcomes are the things the "
           "first build checks (see the next slide). (summary)",
           ["Policy Engine", "Atomic check", "Initiative and outcome"],
           ["Policy Engine", "atomic check", "initiative", "outcome", "many-to-many", "portfolio", "PI"]),
    _slide("d6", "key-concept", "What is Slice 1, and what does Squire's draft say a policy is?",
           "Slice 1, the first build, is a policy check on initiatives and the outcomes they link to. A draft note "
           "in Squire's files gives its own meaning of \"policy\". (summary)",
           ["Slice 1", "Policy (Squire's note)", "WBS"],
           ["Slice 1", "S1", "in-scope", "applies_to, predicate, effect, Decision", "warn, block, escalate", "Squire",
            "WBS", "live doc"]),
    _slide("d7", "key-concept", "Which words are still not fully explained?",
           _CTX["d5"],
           ["Unit of Work", "Other terms with no definition", "Consistency Orchestrator"],
           ["Unit of Work", "commit", "distributed cache", "Consistency Orchestrator", "GLOSSARY.md",
            "BRE, WRE, Policy Governance, Onetology, Service Fabric, Dovetail, PVDS", "Scotty",
            "Fact Writer", "Squire", "Confluence", "capability", "live doc"]),
    _slide("d8", "key-concept", "What do BRE, WRE, Onetology, Dovetail, PVDS, Policy Governance and Service Fabric mean?",
           "Squire's glossary draft (a draft for Jackson, not yet signed off) gives names or short meanings for these words. (summary)",
           ["BRE and WRE", "Onetology, Dovetail and PVDS", "Policy Governance and Service Fabric"],
           ["BRE", "WRE", "Policy Governance", "Onetology", "Service Fabric", "Dovetail", "PVDS", "capability",
            "violations", "entity model", "embedded", "ADR", "PROPOSED"]),
]
