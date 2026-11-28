"""Part 1, section 2 "What KITT is building, explained": 15 source points on 5 slides.
Every sentence is built from phrases in reports/kitt-catch-up.html section 2 (and the section files
named in section_b-trace.md), retold in everyday words. "(summary)" marks a retelling."""

L_ADR = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850", "the Fact Store design page (ADR-0021)")
L_NEBULA = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543", "the Nebula plan page")
L_T1104 = ("https://graph.microsoft.com/v1.0/users/eace516d-c955-44df-92d3-72127b9f02fb/onlineMeetings/MSplYWNlNTE2ZC1jOTU1LTQ0ZGYtOTJkMy03MjEyN2I5ZjAyZmIqMCoqMTk6bWVldGluZ19aakEwTnpreU5tUXRNekU0WlMwME1EZzRMVGhoT0RBdFpEVTJaREUyTVdJME5tTXpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWmpBME56a3lObVF0TXpFNFpTMDBNRGc0TFRoaE9EQXRaRFUyWkRFMk1XSTBObU16QHRocmVhZC52MqEw2TxjMTcxZDliYi1kYzJhLTRjMWMtYWE4NS02YzBlNzViOWU1NDctMTc5MzgwNDYyNy1UcmFuc2NyaXB0VjLA/content", "Teams meeting transcript, 2026-11-04")
L_ADR30 = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9053306899", "the design page for a related proposal (ADR-0030)")
L_GOV = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737", "Governance in PI page")
L_T1021 = ("https://graph.microsoft.com/v1.0/users/ab8fe3e0-011d-42fb-8e82-d6a8f09bcac1/onlineMeetings/MSphYjhmZTNlMC0wMTFkLTQyZmItOGU4Mi1kNmE4ZjA5YmNhYzEqMCoqMTk6bWVldGluZ19ZV0V3TmpOaE16VXRPVGN6T0MwMFpEQXdMV0UwWmpVdFl6bGtZMlZtTkRsbE16bGhAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWVdFd05qTmhNelV0T1Rjek9DMDBaREF3TFdFMFpqVXRZemxrWTJWbU5EbGxNemxoQHRocmVhZC52MqEw2TxmNWM0M2U1NS03YjlmLTQxZjYtOTVkYy1hNjM1NzdhNjMwZjMtMTc5MjU5MzIwNC1UcmFuc2NyaXB0VjLA/content", "Teams meeting transcript, 2026-10-21 (design walkthrough)")
L_S1 = ("https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802", "S1 - Policies page")
L_T1022 = ("https://graph.microsoft.com/v1.0/users/21050fda-537f-431e-b8af-4b6d68025ca9/onlineMeetings/MSoyMTA1MGZkYS01MzdmLTQzMWUtYjhhZi00YjZkNjgwMjVjYTkqMCoqMTk6bWVldGluZ19Oak16TmpRMFl6Z3ROMk13WVMwMFpqVTRMV0l5TlRRdE1UZGtZekV5WlRFNE56RTVAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfTmpNek5qUTBZemd0TjJNd1lTMDBaalU0TFdJeU5UUXRNVGRrWXpFeVpURTROekU1QHRocmVhZC52MqEw2TxmNGY5NmM0Zi0zMzViLTRlMjItOTMyNy01OTMwOWJkNGE4ZWItMTc5MjY3NzY5OC1UcmFuc2NyaXB0VjLA/content", "Teams meeting transcript, 2026-10-22 (demo)")

WHERE = "Part 1 · What KITT is building, explained"

SLIDES = [
    {"id": "b1", "style": "key-concept", "content": True, "where": WHERE,
     "title": "What is the Fact Store, and what does it hold?",
     "context": ("The Fact Store's design page (ADR-0021) describes one place where every change the platform "
                 "makes goes through, in order. The same page says it holds facts only. (summary)"),
     "points": [
         {"label": "What it is",
          "text": "One place where every platform change goes through, in order, for each customer environment "
                  "(a \"tenant\"). The page's words: \"the single write pass\" and \"each tenant is standalone\". "
                  "In everyday words: every change is saved in one ordered step, and each customer environment "
                  "stands on its own. (summary)", "link": L_ADR},
         {"label": "What it stores",
          "text": "Facts only. Each capability keeps its own derived data. The page's words: \"It is not the "
                  "calculation store.\" In everyday words: it is not where calculations are kept. (summary)",
          "link": L_ADR},
         {"label": "What it is not",
          "text": "It is the route changes take to be saved. Rule engines and authorization run on top of it. "
                  "The page's words: \"It\u2019s the write path, not the governance path.\" In everyday words: "
                  "it saves changes; rule engines and authorization (the page's \"governance\") sit on top. (summary)",
          "link": L_ADR},
     ],
     "terms": [
         ("ADR-0021", "ADR = a written design decision (the catch-up page's wording); this one's status is PROPOSED"),
         ("fact", "a saved record of data (\"the mutations\")"),
         ("Fact Store", "the one write-and-record system for platform data"),
         ("tenant", "one customer in one environment"),
         ("write pass", "the single ordered step every write goes through"),
         ("governance", "rule engines and authorization (from the Confluence notes)"),
         ("authorization", "the page names Nima as \"the authorization system whose permissions the store enforces\""),
         ("platform, capability, derived data, rule engines", "Not stated in the sources"),
     ],
     "sources": [L_ADR]},

    {"id": "b2", "style": "main-side-cards", "content": True, "where": WHERE,
     "title": "What is the Fact Store meant to replace, and how does it save and keep data?",
     "context": ("The Fact Store is meant to replace today's systems of record, but that is later. The design "
                 "page also gives four steps for saving each change and says where the data is kept. (summary)"),
     "points": [
         {"label": "How a change is saved (four steps)",
          "text": "(1) Work out which customer environment (tenant) the change belongs to. (2) One ordered save "
                  "step. (3) Copy it to at most two read replicas. (4) \"Emit an absolute-value fact event\". "
                  "Reads come only from replicas: \"Reads are never served from the writing (primary) node\". "
                  "In everyday words: anyone reading gets information from a copy, never from the main database "
                  "that takes the changes. (summary)", "link": L_ADR},
         {"label": "Where the data lives",
          "text": "Customer data is split across ordinary databases by customer: a \"metadata store plus many "
                  "tenant-sharded relational data stores\". The data stores are PostgreSQL, with about 200 groups "
                  "per store. The metadata store tracks which tenant lives in which data store; its technology "
                  "is not chosen yet, and DynamoDB, S3 and ElastiCache are named as candidates. (summary)",
          "link": L_ADR},
         {"label": "Meant to replace today's systems, later",
          "text": "Over time it is meant to replace today's systems of record (AdaptiveWork on Oracle, "
                  "Portfolios on SQL Server), but that is later: \"a downstream consequence, sequenced by "
                  "separate decisions\". In everyday words: replacing them is a later result, to be scheduled "
                  "by separate decisions. (summary)", "link": L_ADR},
     ],
     "terms": [
         ("system of record", "the place treated as the true copy"),
         ("AdaptiveWork on Oracle, Portfolios on SQL Server", "named on the page as today's systems of record; the sources do not explain the product names"),
         ("tenant", "one customer in one environment"),
         ("replica", "read-only copy of the database (the catch-up page's wording)"),
         ("absolute-value fact event", "a message announcing a fact's new value (the catch-up page's wording)"),
         ("metadata store", "tracks which tenant lives in which data store"),
         ("tenant-sharded relational data stores", "customer data split across ordinary databases by customer (the catch-up page's wording)"),
         ("PostgreSQL", "a database product (the catch-up page's wording)"),
         ("group", "a set of tenants; a group sits in exactly one store"),
         ("DynamoDB, S3, ElastiCache", "storage services (the catch-up page's wording)"),
     ],
     "sources": [L_ADR]},

    {"id": "b3", "style": "key-concept", "content": True, "where": WHERE,
     "title": "How do other teams reach the Fact Store, and what is the Policy Engine?",
     "context": ("Other teams' pages name two doors into the Fact Store, and a related proposal describes extra "
                 "work at save time. The Policy Engine has its own page. How these "
                 "connect is not stated in the sources. (summary)"),
     "points": [
         {"label": "The two doors: Fact Reader and Fact Writer",
          "text": "They are the read door and write door to the Fact Store, named on other teams' dependency rows. "
                  "In the 2026-11-04 walkthrough: facts are registered by type (for example policy), which creates "
                  "the database tables; reads come from a replica, writes go to the primary. (summary)",
          "date": "2026-11-04", "links": [L_NEBULA, L_T1104]},
         {"label": "A related proposal, not stated as KITT's",
          "text": "At commit time, the Fact Store runs each capability's small \"package\", and writes "
                  "notifications to an \"outbox\" table that a \"relay\" publishes to an event stream. "
                  "Status PROPOSED, with ten open questions, all with owner \"TBD\". (summary)",
          "link": L_ADR30},
         {"label": "The Policy Engine: what it is",
          "text": "It \"evaluates information against customer-defined policies\". In everyday "
                  "words: it checks information against policies that customers define. Its plain meaning, in "
                  "the page's words: \"When something happens or reaches a condition, then take an approved "
                  "response.\" (summary)", "link": L_GOV},
     ],
     "terms": [
         ("Fact Reader, Fact Writer", "the read door and write door to the Fact Store"),
         ("replica", "read-only copy of the database (the catch-up page's wording)"),
         ("package", "a capability's small piece of code that the Fact Store runs (the catch-up page's wording)"),
         ("outbox, relay, event stream", "a waiting list of messages, the worker that sends them on, and the feed they are sent to (the catch-up page's wording)"),
         ("ADR-0030", "a related proposal page, \"Capture enrichment at the commit\"; its status is PROPOSED"),
         ("Nebula plan", "a page titled \"Nebula Execution Plan: Support the Skeleton Initiative - Insights\" that names KITT dependencies"),
         ("Policy Engine", "if-then checks on portfolio data with an explained result"),
         ("Governance in PI", "a page titled \"Governance in PI: Definition, Policy Engine, and MVP Scope\"; PI = Portfolio Intelligence"),
         ("dependency rows, registered by type, database tables, walkthrough, commit, capability, TBD, enrichment, Teams transcript", "Not stated in the sources"),
     ],
     "sources": [L_NEBULA, L_T1104, L_ADR30, L_GOV]},

    {"id": "b4", "style": "key-concept", "content": True, "where": WHERE,
     "title": "How is a policy built, and how must its checks behave?",
     "context": ("The Governance in PI page lists the shape of a policy, the possible results and the stages of "
                 "a policy's life. A team member also said these checks must be repeatable. (summary)"),
     "points": [
         {"label": "Shape and results",
          "text": "One generic policy shape: ID, name, type, owner, status, version, scope, target object, "
                  "trigger, condition, threshold, severity, response. The possible results are Pass, Warn, "
                  "Noncompliant, Conditional and Unknown, and \"The system should not report a false pass when "
                  "required data is missing or stale.\" In everyday words: if needed information is missing or "
                  "out of date, the check must not say \"pass\". (summary)", "link": L_GOV},
         {"label": "Policy life cycle",
          "text": "A policy goes through Draft, In review, Active, Paused and Retired; each change makes a new "
                  "version. The page's naming rule: use \"Policy Engine\"; avoid \"Rule Engine\". (summary)",
          "link": L_GOV},
         {"label": "Checks stay repeatable",
          "text": "Shawn Lacroix, 2026-10-21, in the design walkthrough: \"we can't use an LLM here because it has "
                  "to be repeatable, deterministic every time.\" In everyday words: an AI language model can't "
                  "do these checks, because they have to give the same answer every time. (summary)",
          "link": L_T1021},
     ],
     "terms": [
         ("Policy Engine", "if-then checks on portfolio data with an explained result"),
         ("stale", "out of date (our retelling, from the plain line)"),
         ("results", "the possible outcomes of a policy check (the catch-up page's wording)"),
         ("LLM", "an AI language model (the catch-up page's wording)"),
         ("deterministic", "same answer every time (the catch-up page's wording)"),
         ("Governance in PI", "a page titled \"Governance in PI: Definition, Policy Engine, and MVP Scope\""),
         ("scope, target object, trigger, condition, threshold, severity, Noncompliant, Conditional, Unknown, Rule Engine, design walkthrough", "Not stated in the sources"),
     ],
     "sources": [L_GOV, L_T1021]},

    {"id": "b5", "style": "main-side-cards", "content": True, "where": WHERE,
     "title": "What is Slice 1, and where does it stop?",
     "context": ("Slice 1 is the first build. Its Confluence page, a 2026-10-22 demo and a 2026-10-21 design "
                 "walkthrough each describe part of it. (summary)"),
     "points": [
         {"label": "Slice 1: what it is",
          "text": "The first build. Confluence defines one policy, the Outcome Alignment Policy: \"Every in-scope "
                  "initiative should have one or more valid linked outcomes.\" In everyday words: every "
                  "initiative (a work item) in scope should link to at least one valid outcome (the result it "
                  "should serve). It is Pass/Fail only and warn-only, with 15 story pages (B3-1 to B3-6 for the "
                  "policy object; C2-1 to C2-9 for evaluation). (summary)", "links": [L_S1, L_GOV]},
         {"label": "Slice 1 in the 2026-10-22 demo",
          "text": "One predefined \"outcome alignment\" policy, evaluated every 24 hours or on demand, with a "
                  "version tab and filters. Bhavin Patel: \"policy reads only data and it doesn't change anything "
                  "in the source system.\" In everyday words: the policy only reads information; it changes "
                  "nothing in the system it reads from. (summary)", "link": L_T1022},
         {"label": "Where Slice 1 stops (the screens)",
          "text": "New versions, notify-when-complete and create-policy are past Slice 1. Bhavin Patel, "
                  "2026-10-21: \"as soon as the evaluation result displays, slice one stop\". In everyday words: "
                  "Slice 1's screens end once the result of the check is shown. (summary)", "link": L_T1021},
     ],
     "terms": [
         ("Slice 1", "the first build"),
         ("source system", "the system the policy reads from (our retelling, from the plain line)"),
         ("Confluence", "the company wiki (the catch-up page's wording)"),
         ("S1 - Policies", "the Confluence page that defines Slice 1's policy"),
         ("initiative, outcome", "a work item, and the result it should serve; many-to-many link"),
         ("Pass/Fail, warn-only", "the first version should \"warn and recommend. It should not automatically block work\""),
         ("in-scope, story pages, policy object, evaluation, predefined, version tab, filters, demo, design walkthrough, screens (UI)", "Not stated in the sources"),
     ],
     "sources": [L_S1, L_GOV, L_T1022, L_T1021]},
]
