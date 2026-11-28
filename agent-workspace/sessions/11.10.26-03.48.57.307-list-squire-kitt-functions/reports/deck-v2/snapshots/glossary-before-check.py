# Shared word list for the deck (client approved: "Use the draft, labelled (Recommended)").
# Every meaning is taken from one source; "quote" is word for word in "file".
S = "/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/"
CU = S + "kitt-catch-up.html"
GL = "/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/2026-11-04-glossary-and-scope-draft.md"
L_CU = "KITT catch-up page"
L_CUW = "the catch-up page's wording"
L_GL = "Squire's glossary draft (not yet final)"
L_N1 = "research note, section 1 (Squire)"
L_N2 = "research note, section 2 (Slack)"
L_N3 = "research note, section 3 (Teams)"
L_N5 = "research note, section 5 (Confluence)"
N1, N2, N3, N5 = (S + "sections/1-squire.md", S + "sections/2-slack.md", S + "sections/3-teams.md", S + "sections/5-docs.md")


def _w(meaning, label, file, quote):
    return {"meaning": meaning, "label": label, "file": file, "quote": quote}


_pol = _w("one of the possible results of a policy check (the page lists Pass, Warn, Noncompliant, Conditional, Unknown)",
          L_CUW, CU, "the possible outcomes of a policy check; wording mine")
_ps = _w("Product Strategy Phase 0: the name for this initiative and team", L_GL, GL,
         "Product Strategy Phase 0. G2: the name for this initiative and team.")
_init = _w("a work item; an outcome is the result it should serve", L_CU, CU,
           "a work item and the result it should serve; many-to-many link")
_peval = _w("Policy Governance's Policy Eval part turns policy facts into checks that can be run, and runs them",
            L_GL, GL, "compiles policy facts into evaluable checks and runs them")
_hard = _w("fixed in the system ahead of time, so a user cannot make a new one",
           L_N3, N3, "because it's hard-coded, there's no way to create a new one")
_stretch = _w("extra items done after the first ones; here, policy checks 3 and 4 come after checks 1 and 2",
              L_N1, N1, "are stretch goals after 1 and 2")
_regtype = _w("each kind of fact (for example, policy) is registered by its type, and registering it creates the database tables",
              L_N3, N3, "facts are registered by type (for example policy), which creates the database tables")
_walk = _w("a Teams meeting (2026-10-21) where the design team showed the policy screens for the first slice",
           L_N3, N3, "Design showed the policy screens for the first slice")
_pmdev = _w("a weekly 30-minute call that Bhavin Patel asked for, \"on ongoing work and Q&A\"", L_N2, N2,
            "30min weekly call PM-Dev on ongoing work and Q&A")
_oap = _w("the one policy Slice 1 defines: every in-scope initiative should have one or more valid linked outcomes (pass or fail only, warn-only)",
          L_N5, N5, "Every in-scope initiative should have one or more valid linked outcomes.")
_found = _w("the name for the ten teams in Project 2030 that KITT is one of", L_N5, N5,
            "KITT is one of ten \"foundation capabilities\" teams.")
_apd = _w("a written design decision; for example ADR-0021 is the Fact Store's design page", L_CUW, CU,
          "ADR = a written design decision; wording mine")

WORDS = {
    "adr": _apd,
    "adr-0021": _w("the Fact Store's design page; it calls the Fact Store the \"authoritative fact system of record and single write substrate\" and is still marked PROPOSED",
                   L_CU, CU, "authoritative fact system of record and single write substrate"),
    "adr-0030": _w("a design page marked PROPOSED, with ten open questions all owned by \"TBD\"; a related proposal, not stated as KITT's",
                   L_CU, CU, "Status PROPOSED, ten open questions all owner"),
    "architect": _w("a person outside the KITT team who answers the team's questions (the page names Daniel and Aaron)",
                    L_CU, CU, "Architects outside the team who answer questions"),
    "arrow flight": _w("the planned way (\"target transport\") to pass data to the platform's Data Stream Server; the first slice may bring data in another way",
                       L_GL, GL, "Arrow Flight is the target transport"),
    "bre": _w("Business Rule Engine: it checks rules and returns approve or reject; the same engine runs different rule sets",
              L_GL, GL, "Evaluates rules, returns approve or reject. Same engine, different rule sets"),
    "wre": _w("Workflow Rule Engine (proposed): it handles workflow state and triggers, such as schedules, approvals and follow-on actions",
              L_GL, GL, "Workflow state machine and triggers: schedules, approvals, follow-on actions"),
    "c2": _w("the Slice 1 story pages numbered C2-1 to C2-9, which cover evaluation", L_CU, CU, "C2-1 to C2-9 evaluation"),
    "capability": _w("a part of the platform that needs its own read model or has to scale separately from the Gateway (a simpler part that only reads or writes facts is called a component)",
                     L_GL, GL, "If it needs its own read model or has to scale separately from the Gateway, it is a capability."),
    "channel": _w("a Slack chat space; the page calls #p1-pd-pm-all \"a private Slack chat channel\"", L_CUW, CU,
                  "a private Slack chat channel; wording mine"),
    "confluence": _w("the company wiki (a shared set of pages)", L_CUW, CU, "the company wiki; wording mine"),
    "create-policy": _w("a screen for creating a new policy; the design showed it, but it is past Slice 1", L_N3, N3,
                        "and a create-policy screen"),
    "depends on": _w("needs something from another team before it can do its own work; for example the Aurora team says it depends on the fact store and asked when it could read and write",
                     L_N2, N2, "we have a very clear dependency on Fact Store"),
    "derived data": _w("data a capability works out for itself and keeps itself; the Fact Store \"is not the calculation store\"",
                       L_N5, N5, "It is not the calculation store.\" Each capability keeps its own derived data."),
    "decision": _w("the only writer: a signed, scoped, atomic changeset", L_GL, GL,
                   "The only writer. A signed, scoped, atomic changeset."),
    "dovetail": _w("a way to put applications written in React with TypeScript inside other Planview applications (front end)",
                   L_GL, GL, "A front end component integration infrastructure."),
    "enrichment": _w("a Gateway part that plans and runs reads across the places a customer's data lives and stitches the results together",
                     L_GL, GL, "plans and runs reads across estates and stitches results"),
    "event stream": _w("the feed that messages from the outbox are sent to", L_CUW, CU,
                       "an event stream is the feed they are sent to; wording mine"),
    "package": _w("a capability's small piece of code that the Fact Store runs", L_CUW, CU,
                  "small piece of code that the Fact Store runs (wording mine)"),
    "host": _w("in the ADR-0030 proposal, the Fact Store acts as the \"host\": it runs each capability's small package at commit",
               L_N5, N5, "The Fact Store acts as \"host\": it runs each capability's small \"package\" at commit"),
    "identity translation": _w("a service that maps a PVRN (Planview Resource Name, a unique name for an entity) to the service fabric identity (proposed, not yet built)",
                               L_GL, GL, "an identity translation service maps it to the service fabric identity"),
    "ingestion": _w("parsers and the Onetology Builder that turn unstructured data into proposed facts and onetology extensions (uses an AI language model)",
                    L_GL, GL, "unstructured data into proposed facts and onetology extensions (LLM)"),
    "initiative": _init,
    "linked outcome": _w("the outcome (the result an initiative should serve) that an initiative is linked to", L_CU, CU,
                         "a work item and the result it should serve; many-to-many link"),
    "insight engine": _w("the part that \"turns violations into suggestions\"", L_GL, GL,
                         "The Insight Engine turns violations into suggestions"),
    "kafka": _w("Apache Kafka, a streaming platform", L_GL, GL, "Apache Kafka: streaming platform"),
    "lumen": _w("a team on the Org Structure page whose listed area is Unit Of Work Tracker (lead Oren Tamam)", L_N5, N5,
                "Lumen team: area \"Unit Of Work Tracker\" (lead Oren Tamam)"),
    "master store": _w("an earlier name for the fact store", L_N2, N2, "(earlier \"mutation store\" / \"master store\")"),
    "mutation store": _w("the earlier name for the Fact Store (\"now called fact store\")", L_GL, GL,
                         "mutation store (now called \"fact store\")"),
    "mutation": _w("the saved records of data, in the team's wording (\"the fact (mutation) store\")", L_CU, CU,
                   "a saved record of data (<q>the mutations</q>)"),
    "mvp": _w("the first product a customer could use: the first slice useful enough that a Lighthouse customer would want to test and run it in their own environment with their own data",
              L_GL, GL, "First customer-viable product. The first slice useful enough that a Lighthouse customer would want to test and run it in their own environment with their own data."),
    "poc": _w("\"proof of life\": a working test of the whole design through a single workflow; it proves the structure is sound and buildable, not that it serves a customer",
              L_GL, GL, "\"Proof of life.\" A functional test of the end-to-end architecture through a single workflow"),
    "noncompliant": _pol, "conditional": _pol, "unknown": _pol,
    "ontology router": _w("a Gateway part that decides which estate (where a customer's data lives) to talk to and in which model",
                          L_GL, GL, "decides which estate to talk to and in which model"),
    "onetology": _w("Service Fabric's one unified ontology for the whole platform; \"one entity model\" (proposed, not yet built)",
                    L_GL, GL, "'Onetology' means one entity model."),
    "outcome alignment policy": _oap, "outcome-alignment policy": _oap,
    "pi": _w("Portfolio Intelligence", L_N5, N5, "Policy Engine for Portfolio Intelligence (PI)"),
    "planviewone": _w("the rebuild that Project 2030 is", L_CU, CU, "Project 2030 (the PlanviewOne rebuild)"),
    "foundation capabilities": _found,
    "pm-dev": _pmdev, "pm-dev call": _pmdev,
    "policy governance": _w("the part that \"evaluates policies and writes violations\"", L_GL, GL,
                            "Evaluates policies and writes violations."),
    "policy evaluation": _peval, "evaluation": _peval,
    "portfolio intelligence / 2030": _w("\"2030 Strategy\": Planview's longer-range product strategy work, which Portfolio Intelligence feeds into",
                                        L_GL, GL, "Planview's longer-range product strategy work that Portfolio Intelligence (G1) / PS-P0 (G2) feeds into."),
    "portfoliointelligence": _w("a Confluence space; it holds the company \"Glossary\" page owned by Erik Peterson", L_GL, GL,
                                "Confluence \"Glossary\", space PortfolioIntelligence, owner Erik Peterson"),
    "erik peterson": _w("owner of the company \"Glossary\" page in the PortfolioIntelligence Confluence space", L_GL, GL,
                        "Confluence \"Glossary\", space PortfolioIntelligence, owner Erik Peterson"),
    "ps-p0": _ps, "psp0": _ps,
    "proposed": _w("a proposal, which \"is not a decision that has passed\"", L_GL, GL,
                   "A proposal is not a decision that has passed"),
    "pvds": _w("Planview Design System: Planview's forward-looking design system, shared across products", L_GL, GL,
               "PVDS is Planview's forward-looking design system, shared across products."),
    "rest module": _w("a module each capability exposes that the gateway loads", L_N3, N3,
                      "each capability exposes a REST module that the gateway loads"),
    "search excerpt": _w("a piece of text shown only in search results, not the full page opened (the draft calls it \"search text\")",
                         L_GL, GL, "the passage was shown to me only as Glean search text, not as a full page open"),
    "service fabric": _w("the part of the architecture holding \"the capabilities that govern and use facts\"", L_GL, GL,
                         "the capabilities that govern and use facts"),
    "stretch": _stretch, "stretch goals": _stretch,
    "forecast cost variance": _w("check 3 of the four policy checks listed; a stretch goal after checks 1 and 2", L_N1, N1,
                                 "checks 3 (forecast cost variance) and 4 (critical resource over-allocation) are stretch goals after 1 and 2"),
    "critical resource over-allocation": _w("check 4 of the four policy checks listed; a stretch goal after checks 1 and 2", L_N1, N1,
                                            "checks 3 (forecast cost variance) and 4 (critical resource over-allocation) are stretch goals after 1 and 2"),
    "team activity digest": _w("an AI-generated summary that Glean returned; the research notes treat it as unverified and do not use it as fact",
                               L_N5, N5, "AI-generated, unverified, not used as fact"),
    "topaz": _w("a product named in ADR-0008 (\"Topaz as policy engine\"), marked Rejected 2026-07-20 in a search summary", L_N5, N5,
                "ADR-0008 (Topaz as policy engine)"),
    "unit of work tracker": _w("per the slide notes, on whichever Gateway instance consumes the event, it \"flips the unit's status in the cache to committed or aborted\"",
                               L_GL, GL, "flips the unit's status in the cache to committed or aborted"),
    "versions": _w("a new version is made when a policy's condition changes, not its name",
                   L_N3, N3, "A version is made when the condition changes, not the name."),
    "write path": _w("the part that puts units of work in order and commits them (\"Serializes units of work\")", L_GL, GL,
                     "Serializes units of work"),
    "governance in pi": _w("a Confluence page that defines the Policy Engine and its MVP scope", L_GL, GL,
                           "Governance in PI: Definition, Policy Engine, and MVP Scope"),
    "governance quick sync": _w("a meeting organized by Elijah Manor, \"intended for when we didn't have stuff to do\"; the 10-14, 10-21 and 10-28 ones were cancelled",
                                L_N3, N3, "This was intended for when we didn't have stuff to do :)"),
    "hardcoded": _hard, "hard-coded": _hard,
    "registered by type": _regtype, "database tables": _regtype,
    "walkthrough": _walk, "design walkthrough": _walk,
    "demo": _w("the weekly Portfolio Intelligence (2030) Demo meeting for the whole PI group, where Bhavin presented the KITT policy work", L_N3, N3,
               "\"Portfolio Intelligence (2030) Weekly Demo\" (whole PI group; Bhavin presented the KITT policy work"),
}
WORDS["search excerpts"] = WORDS["search excerpt"]
