# Trace: section f (Part 2, "6. Last 30 days: 2026-10-11 to 2026-11-10"), 14 slides, 47 points

Corrections taken from the gaps files (used instead of the first-pass wording):
- Estate id (f1b): `2-slack-gaps.md` says "type was a maybe" is not in Josh's 11-05 message; it comes from Ryan's 11-03 notes.
- First fact store demo (f4a): `2-slack-gaps.md` says "(Arrow, Enrichment)" is not in the message; shown as unverified.
- Elijah's Figma comps (f3a): `2-slack-gaps.md` gives the real 10-22 wording ("our meeting yesterday").
- InScope threads (f5b): `2-slack-gaps.md` read the threads the first pass had not read.
- #p1-kitt-cat-key and 10-19 comps message links come from `2-slack-gaps.md`.
- Calendar (f6b): `3-teams-gaps.md` could not find the 11-02 KITT Chat again.
- Stretch goals (f2): the page and 2-slack.md say Bhavin called checks 3 and 4 stretch; `2-slack-gaps.md` shows Elijah asked if they were stretch goals and Bhavin said they were not in Slice 1. The slide uses the gaps wording.
- Daniel's and Eric's 11-09 lines (f5b) are quoted with their own hedges from `2-slack-gaps.md` ("I think the intent was", "Think I've drilled down").
- Elijah's 11-04 AgilePlace message (f6b) uses the real text from `2-slack-gaps.md`; the 10-26 chat line (f6a) is quoted whole from `3-teams-gaps.md`, with no stated link.
- GitHub (f8): `4-github-gaps.md` gives the PR count correction (60 and 65), the #64 to #104 link and the login caveat.
"Not stated in the sources" markers have no source words by nature; their rows cite the nearest source wording for the same idea (the marker "Not stated" in `4-github-gaps.md`).

| Slide: sentence | Source words | File |
|---|---|---|
| f1a: context, private Slack chat channel wording | `a private Slack chat channel; wording mine` | kitt-catch-up.html |
| f1a: context, dates 2026-10-22 to 2026-10-26 | `2026-10-26` | 2-slack.md |
| f1a: context, how they connect is not stated in the sources | `Not stated` | 4-github-gaps.md |
| f1a: The team settled on the name "fact store". Earlier names were "mutation store" and "master store". | `The team settled on the name "fact store" (earlier "mutation store" / "master store").` | 2-slack.md |
| f1a: quote "also, we're calling it the fact store" | `also, we're calling it the fact store` | 2-slack.md |
| f1a: by Josh Bush, 2026-10-22 | `Josh Bush, 2026-10-22` | kitt-catch-up.html |
| f1a: Ryan Niemeyer posted four branches, named Framework, Capabilities, policy-playground and Runtime, that hold the current fact store work. | `Ryan Niemeyer posted the four branches (Framework, Capabilities, policy-playground, Runtime) that hold the current fact store work.` | 2-slack.md |
| f1a: quote "Branches from our current state:" | `Branches from our current state:` | 2-slack.md |
| f1a: plain, Ryan was showing where the current fact store work sits, in four named branches | `that hold the current fact store work` | 2-slack.md |
| f1a: Shawn Lacroix listed backend to-dos: DynamoDB for the store, the reader hitting the database directly, policy APIs as a thin Gateway wrapper, and moving policy evaluation to the new repo. | `Shawn Lacroix listed backend to-dos: DynamoDB for the store, reader hits DB directly, policy APIs as a thin Gateway wrapper, move policy evaluation to the new repo.` | 2-slack.md |
| f1a: quote "make the reader hit db directly and not grpc" | `make the reader hit db directly and not grpc` | 2-slack.md |
| f1a: plain, reads straight from the database and not through gRPC | `make the reader hit db directly and not grpc` | 2-slack.md |
| f1a: term fact store: the one write-and-record system for platform data | `the one write-and-record system for platform data` | 5-docs.md |
| f1a: term mutation store: KITT's area name on the org page | `KITT's area name on the org page` | 5-docs.md |
| f1a: term mutation store: Confluence pages do not state the rename | `The Confluence pages read do not state that Fact Store is its new name` | kitt-catch-up.html |
| f1a: term Framework, Capabilities: back-end code, labels are guesses | `Framework and Capabilities are back-end code, dovetail is front-end code (Squire's repo list; the lane labels are marked guesses in that list)` | kitt-catch-up.html |
| f1a: term repo: a shared code folder | `a repo is a shared code folder (wording mine)` | kitt-catch-up.html |
| f1a: term DynamoDB: named as a candidate, storage services | `DynamoDB, S3, ElastiCache named as candidates` | kitt-catch-up.html |
| f1a: term DynamoDB: storage services wording | `storage services, wording mine` | kitt-catch-up.html |
| f1a: term Gateway: sits in front of KITT reads | `the Gateway sits in front of KITT reads` | kitt-catch-up.html |
| f1a: terms master store, branch, policy-playground, Runtime, gRPC: Not stated | `Not stated` | 4-github-gaps.md |
| f1b: context, three messages from #team-kitt, 2026-10-27 to 2026-11-05 | `#team-kitt (C0BLM0R93QW, private)` | 2-slack.md |
| f1b: Josh Bush described what the Policy Engine is responsible for | `Josh Bush described what the Policy Engine is responsible for.` | 2-slack.md |
| f1b: and added that it also creates schedules for running the rules | `Also, creating schedules for running them.` | 2-slack-gaps.md |
| f1b: quote "creating rules and making sure that we have local copies of the data" | `creating rules and making sure that we have local copies of the data` | 2-slack.md |
| f1b: plain, the Policy Engine makes the rules and keeps its own copies of the data | `creating rules and making sure that we have local copies of the data` | 2-slack.md |
| f1b: Ryan Niemeyer's end-of-week notes list what to do next week: review fact contracts (register, write, read, errors), reading at a snapshot id, policy run columns, whether to keep eventing, and running policy evaluation every 24 hours. | `Ryan Niemeyer's end-of-week notes for the next week: review fact contracts (register, write, read, errors), reading at a snapshot id, policy run columns, whether to keep eventing, run policy evaluation every 24 hours.` | 2-slack.md |
| f1b: quote "policy evaluation - just run 24 hours instead of eventing initiating schedule" | `policy evaluation - just run 24 hours instead of eventing initiating schedule` | 2-slack.md |
| f1b: plain, run the policy checks every 24 hours rather than have "eventing" start a schedule | `policy evaluation - just run 24 hours instead of eventing initiating schedule` | 2-slack.md |
| f1b: Josh Bush wrote that it sounds like the estate id is a no go from architecture; the word "tentant" is struck through in his message. | `Real text: "Sounds like ~tentant~ estate id is a no go from architecture". The word "tentant" is struck through.` | 2-slack-gaps.md |
| f1b: The earlier summary said the type was "a maybe", but a later check found that phrase is not in this message. | `The earlier "type was a maybe" claim is NOT in this message` | 2-slack-gaps.md |
| f1b: It comes from Ryan Niemeyer's 2026-11-03 notes, which say "estate, type in the identity (wait on architecture meeting on Tuesday)". | `it comes from Ryan's 11-03 notes ("estate, type in the identity (wait on architecture meeting on Tuesday)")` | 2-slack-gaps.md |
| f1b: quote "estate id is a no go from architecture" | `estate id is a no go from architecture` | 2-slack.md |
| f1b: plain, Josh reported that it sounds as if architecture has said no to the estate id | `estate id is a no go from architecture` | 2-slack.md |
| f1b: term Policy Engine: if-then checks on portfolio data with an explained result | `if-then checks on portfolio data with an explained result` | 5-docs.md |
| f1b: term snapshot id | `A version is a snapshot id, so it jumps (not 1, 2, 3), and facts changed together share it.` | 5-docs-gaps.md |
| f1b: term estate id, tenant beside it | `Architecture reportedly rejected estate id (tenant) in the fact identity` | 2-slack.md |
| f1b: term architecture, Ryan's note mentions an architecture meeting on Tuesday | `wait on architecture meeting on Tuesday` | 2-slack-gaps.md |
| f1b: terms fact contracts, eventing: Not stated | `Not stated` | 4-github-gaps.md |
| f2: context, two hardcoded policies (Slack 10-21) | `Slice 1 has two hardcoded policies: initiative with no outcome, outcome with no initiatives.` | 2-slack.md |
| f2: context, only one policy (Teams 10-21) | `just consider there is only one policy.` | 3-teams.md |
| f2: context, four checks (Slack 10-28) | `Bhavin posted four policy checks as Slice 1` | 2-slack.md |
| f2: Bhavin Patel wrote that Slice 1 has two hardcoded policies: an initiative with no outcome, and an outcome with no initiatives. | `Slice 1 has two hardcoded policies: initiative with no outcome, outcome with no initiatives.` | 2-slack.md |
| f2: quote "2 Hardcoded policies for the slice 1" | `2 Hardcoded policies for the slice 1` | 2-slack.md |
| f2: In the weekly PM and KITT meeting, the team agreed to treat Slice 1 as one outcome-alignment policy for now. | `The team agreed to treat slice one as one outcome-alignment policy for now.` | 3-teams.md |
| f2: Action item: Bhavin to check with Erik Peterson about the other direction. | `Action item (stated): Bhavin to check with Erik Peterson about the other direction.` | 3-teams.md |
| f2: quote "just consider there is only one policy." | `just consider there is only one policy.` | 3-teams.md |
| f2: Bhavin posted four policy checks as Slice 1; checks 3 and 4 are Forecast Cost Variance and Critical Resource Over-allocation. | `Bhavin posted four policy checks as Slice 1 (adds Forecast Cost Variance, Critical Resource Over-allocation)` | 2-slack.md |
| f2: Elijah Manor disputed that 3 and 4 were ever in Slice 1. | `Elijah disputed that 3 and 4 were ever in Slice 1` | 2-slack.md |
| f2: Bhavin replied that they were not in Slice 1 and that he added them after the UI walkthrough meeting | `You are right 3 and 4 was not in slice 1 / I have added them after UI walkthrough meeting` | 2-slack-gaps.md |
| f2: Elijah had asked whether they were stretch goals | `Are 3 & 4 more stretch goals, if we have bandwidth and that data is available?` | 2-slack-gaps.md |
| f2: quote "In Slice 1 we have following Policies checks:" | `In Slice 1 we have following Policies checks:` | 2-slack.md |
| f2: axis, one, two or four | `Pages disagree on one policy or two` | kitt-catch-up.html |
| f2: term Slice 1 | `Slice 1 (the first build) is a policy check that finds initiatives with no linked outcome.` | kitt-catch-up.html |
| f2: term initiative, outcome | `a work item and the result it should serve` | kitt-catch-up.html |
| f2: term policy / Policy Engine meaning | `if-then checks on portfolio data with an explained result` | 5-docs.md |
| f2: term stretch goals | `if we have bandwidth and that data is available` | 2-slack-gaps.md |
| f2: term UI walkthrough | `Policy Mgmt. – UI Walkthrough with Design Team` | kitt-catch-up.html |
| f2: terms hardcoded, outcome-alignment policy, Forecast Cost Variance, Erik Peterson: Not stated | `Not stated` | 4-github-gaps.md |
| f3a: context, dates 2026-10-19 to 2026-10-21, design of the policy screens | `Design showed the policy screens for the first slice` | 3-teams.md |
| f3a: context, no further link stated | `Not stated` | 4-github-gaps.md |
| f3a: Elijah Manor asked for the Figma comps ahead of the Wednesday policy-management meeting. | `Elijah asked for the Figma comps ahead of the Wednesday policy-management meeting` | 2-slack.md |
| f3a: A later check found that on 2026-10-22 he wrote that the earlier POC was from before "our meeting yesterday". | `this POC is from before our meeting yesterday` | 2-slack-gaps.md |
| f3a: quote "would it be possible to share the figma comps in advance" | `would it be possible to share the figma comps in advance` | 2-slack.md |
| f3a: plain, asked for the Figma comps to be shared before the meeting | `would it be possible to share the figma comps in advance` | 2-slack.md |
| f3a: Kaitlin Noonan published the focused Slice 1 Figma section, with notes on main screens, evaluations and states. | `Kaitlin Noonan published the focused Slice 1 section in Figma, with notes on main screens, evaluations, and states.` | 2-slack.md |
| f3a: quote "I've created the focused section for slice 1" | `I've created the focused section for slice 1` | 2-slack.md |
| f3a: Design showed the policy screens; most of it is past Slice 1. | `Design said most of it is beyond the first slice.` | 3-teams.md |
| f3a: quote "Right, because it's hard-coded, there's no way to create a new one." | `Right, because it's hard-coded, there's no way to create a new one.` | 3-teams.md |
| f3a: term Slice 1 | `Slice 1 (the first build) is a policy check that finds initiatives with no linked outcome.` | kitt-catch-up.html |
| f3a: terms Wednesday policy-management meeting, Figma, comps, POC, UI: Not stated | `Not stated` | 4-github-gaps.md |
| f3b: context, the weekly meeting planned what to show at the next morning's demo | `Demo plan for the next morning's PI weekly demo` | 3-teams.md |
| f3b: context, on 2026-10-22 Bhavin showed the policy screens at the weekly demo | `Bhavin showed the policy screens built by the KITT dev team` | 3-teams.md |
| f3b: Decision: new versions, notify-when-complete and create-policy are past Slice 1. | `Decision (stated): new versions, notify-when-complete, and create-policy are past slice one.` | 3-teams.md |
| f3b: Action items: design to build a Slice 1-only version plus a "future vision" section; Bhavin to try another policy example; the "Last synced" button to be removed. | `design to build a slice-one-only version plus a "future vision" section; Bhavin to try another policy example against a generic results grid; "Last synced" button to be removed.` | 3-teams.md |
| f3b: Open, not settled: policy IDs as prefixed text or as a number. | `Open point (stated): policy IDs shown as prefixed text.` | 3-teams.md |
| f3b: quote "No, this is not in the slice one." | `No, this is not in the slice one.` | 3-teams.md |
| f3b: In the weekly PM and KITT meeting the team decided to show what exists now at the next morning's PI demo; Bhavin records it and talks over it. | `Decision (stated): show what exists now; Bhavin records it and talks over it.` | 3-teams.md |
| f3b: quote "You show this and then you show the real thing later and then you've shown progress." | `You show this and then you show the real thing later and then you've shown progress.` | 3-teams.md |
| f3b: Bhavin showed the policy screens at the Portfolio Intelligence (2030) Weekly Demo. | `Portfolio Intelligence (2030) Weekly Demo` | 3-teams.md |
| f3b: quote "just a big thanks to Kit Dev team and the UI team to make this happen that quickly." | `just a big thanks to Kit Dev team and the UI team to make this happen that quickly.` | 3-teams.md |
| f3b: by speaker not named (the notes give no speaker) | `Quote: "just a big thanks to Kit Dev team and the UI team to make this happen that quickly."` | 3-teams.md |
| f3b: term future vision | `a "future vision" section` | 3-teams.md |
| f3b: terms UI, policy ID: Not stated | `Not stated` | 4-github-gaps.md |
| f4a: context, no further link stated | `Not stated` | 4-github-gaps.md |
| f4a: Aurora says it depends on the fact store and asked when it could read and write. | `Another 2030 team (Aurora, Outcome management) says it depends on the fact store and asked when it could read and write.` | 2-slack.md |
| f4a: The words are Viktor Gustafsson's, pasted by Elijah. | `the "very clear dependency on Fact Store" quote is Viktor Gustafsson's Slack text, pasted by Elijah` | 2-slack-gaps.md |
| f4a: quote "we have a very clear dependency on Fact Store." | `we have a very clear dependency on Fact Store.` | 2-slack.md |
| f4a: At the PI Weekly Demo, where KITT was not a presenter, the Enrichment team said it would meet KITT about the fact reader and policy governance. | `Enrichment team to meet KITT about the fact reader and policy governance.` | kitt-catch-up.html |
| f4a: 2026-10-29 KITT not a presenter | `PI Weekly Demo (KITT not a presenter)` | kitt-catch-up.html |
| f4a: quote "we will have a meeting with Elijah and team for fact reader" | `we will have a meeting with Elijah and team for fact reader` | 3-teams.md |
| f4a: by Sudheera Ravichettu | `Sudheera Ravichettu` | 3-teams.md |
| f4a: Ryan Niemeyer introduced KITT to other developers. | `Ryan Niemeyer introduced KITT to other devs` | 2-slack.md |
| f4a: quote "Our team (KITT) is building the fact (mutation) store and policy functionality." | `Our team (KITT) is building the fact (mutation) store and policy functionality.` | 2-slack.md |
| f4a: plain, KITT is building the Fact Store, also called the mutation store, and the features for policies | `Our team (KITT) is building the fact (mutation) store and policy functionality.` | 2-slack.md |
| f4a: Elijah Manor wrote that this was the first time the fact store had been shown to any other team. | `yes, this is the first time we have shown the fact store to any other team` | 2-slack-gaps.md |
| f4a: The earlier note named Arrow and Enrichment as that team, but a later check did not find that in the message, so it is unverified. | `The "(Arrow, Enrichment)" detail in 2-slack.md is NOT in this message and has no thread. Unverified` | 2-slack-gaps.md |
| f4a: quote "this is the first time we have shown the fact store to any other team" | `this is the first time we have shown the fact store to any other team` | 2-slack.md |
| f4a: term Aurora | `Ontology, Outcome Management` | kitt-catch-up.html |
| f4a: term Aurora lead and depends on KITT | `lead Viktor Gustafsson` | 5-docs.md |
| f4a: term fact store | `the one write-and-record system for platform data` | 5-docs.md |
| f4a: term Fact Reader, Fact Writer | `the read door and write door to the Fact Store` | kitt-catch-up.html |
| f4a: term Enrichment | `in the read flow, enrichment sits beside the Fact Reader` | kitt-catch-up.html |
| f4a: term PI Weekly Demo | `Portfolio Intelligence (2030) Weekly Demo` | 3-teams.md |
| f4a: term Arrow | `Ingestion, Arrow Flight` | 5-docs.md |
| f4a: term mutation store | `KITT's area name on the org page` | 5-docs.md |
| f4a: term policy governance: Not stated | `Not stated` | 4-github-gaps.md |
| f4b: Josh Bush and Shawn Lacroix walked the Enrichment team through the fact reader. | `Josh and Shawn walked the enrichment team through the fact reader.` | kitt-catch-up.html |
| f4b: quote "I don't think that we need enrichment from you at the moment." | `I don't think that we need enrichment from you at the moment.` | 3-teams.md |
| f4b: The plan described is a REST module per capability that the gateway loads. | `the plan is a REST module per capability that the gateway loads` | kitt-catch-up.html |
| f4b: Dhiraj Kumar said the Matrix team owns the REST API, MCP tool and identity translation for initiatives; Josh said it was unsettled. | `Dhiraj Kumar said Matrix owns the REST API, MCP tool and identity translation for initiatives; Josh said it was unsettled.` | kitt-catch-up.html |
| f4b: Action items: the Enrichment team to talk to Daniel "tomorrow", and another meeting once KITT knows what policy data needs enrichment. | `another meeting once KITT knows what policy data needs enrichment` | kitt-catch-up.html |
| f4b: At the PI Weekly Demo, the Matrix team showed a generic create, read, update and delete API that calls the fact reader and writer. | `Matrix gateway demo of a generic create/read/update/delete API calling the fact reader and writer` | kitt-catch-up.html |
| f4b: The notes do not say whether KITT people attended. | `PI Weekly Demo (attendee list not checked)` | kitt-catch-up.html |
| f4b: quote "So that's the reason why we wanted to go ahead with path 1 to start with." | `So that's the reason why we wanted to go ahead with path 1 to start with.` | 3-teams.md |
| f4b: term path 1, path 2 | `Path 1 is the generic route that reads and writes the fact reader/writer directly; path 2 is a registered SDK per capability.` | 3-teams.md |
| f4b: term 24-hour cadence | `evaluated every 24 hours or on demand` | 3-teams.md |
| f4b: term Matrix | `Gateway, REST API & MCP` | kitt-catch-up.html |
| f4b: term Matrix lead | `lead Chaitanya N` | kitt-catch-up.html |
| f4b: term Gateway | `the Gateway sits in front of KITT reads` | kitt-catch-up.html |
| f4b: term initiatives | `a work item and the result it should serve` | kitt-catch-up.html |
| f4b: terms REST module, REST API, MCP tool, identity translation, SDK, capability: Not stated | `Not stated` | 4-github-gaps.md |
| f4b: terms Fact Reader, Fact Writer; Enrichment; PI Weekly Demo as on f4a | `the read door and write door to the Fact Store` | kitt-catch-up.html |
| f5a: context, three items from the #p1-pd-pm-all channel, dated 2026-10-30 to 2026-11-09 | `## #p1-pd-pm-all (C0C5TTCDJJX, private)` | 2-slack.md |
| f5a: Chris Hennig demoed how the Nebula team plans to check access before showing insights: a system token, insights tagged with the entities they came from, and an insight shown only if the user can access all of them. | `Nebula team demo on authorization checks for insights; plan is a system token, tag insights with source entities, show only if user can access all.` | 2-slack.md |
| f5a: quote "only show someone an insight if they have access" | `only show someone an insight if they have access` | 2-slack.md |
| f5a: Chris Mobley announced a small cross-team group (November 4 to 13) to get a skeleton end-to-end application running. | `Chris Mobley announced a small cross-team group (Nov 4-13) to get a skeleton end-to-end application running.` | 2-slack.md |
| f5a: quote "getting a "skeleton" application up and running by the end of next week" | `getting a "skeleton" application up and running by the end of next week` | kitt-catch-up.html |
| f5a: by (as shown in the Slack note) | `(as shown in the Slack note)` | kitt-catch-up.html |
| f5a: The Insight Engine demo uses embeddings to cut the number of LLM calls for suggested links between initiatives and outcomes. | `using embeddings to cut LLM calls for suggested initiative-outcome links` | 2-slack.md |
| f5a: quote "comparing embeddings of the outcomes and initiatives" | `comparing embeddings of the outcomes and initiatives` | 2-slack.md |
| f5a: plain, compares outcomes and initiatives using embeddings so it makes fewer calls to a language model | `using embeddings to cut LLM calls for suggested initiative-outcome links` | 2-slack.md |
| f5a: term Nebula | `Insight Engine, Ontology Mapping` | 5-docs.md |
| f5a: term Insight Engine, one of Nebula's areas | `Insight Engine, Ontology Mapping` | 5-docs.md |
| f5a: term LLM | `LLM = an AI language model` | kitt-catch-up.html |
| f5a: term initiative, outcome | `a work item and the result it should serve` | kitt-catch-up.html |
| f5a: terms insight, embeddings, system token, skeleton application, end-to-end: Not stated | `Not stated` | 4-github-gaps.md |
| f5b: context, Chris Hennig replied that the Insight Engine will use Enrichment to fetch initiatives | `the insight engine will be using enrichment to fetch the initiatives (indirectly through the ontology router)` | 2-slack-gaps.md |
| f5b: context, other links not stated | `Not stated` | 4-github-gaps.md |
| f5b: Daniel Rubinstein said Enrichment, not the Fact Reader, should supply initiatives. | `Daniel Rubinstein said Enrichment, not Fact Reader, should supply initiatives.` | 2-slack.md |
| f5b: Shawn Lacroix questioned whether the Insight Engine demo overlaps the Policy Engine's job. | `Shawn Lacroix questioned whether the Insight Engine demo overlaps the policy engine's job` | 2-slack.md |
| f5b: quote "Seems to be doing what the policy engine's job is?" | `Seems to be doing what the policy engine's job is?` | 2-slack.md |
| f5b: Eric Totte found that the meaning of Initiative.InScope is disputed between PMs. | `meaning is disputed between PMs` | 2-slack.md |
| f5b: A later check found the five replies were about policy retention, not InScope. | `5 replies, all about policy retention, not InScope` | 2-slack-gaps.md |
| f5b: Eric Totte asked how InScope is defined for initiatives, and whether it is a user or system determined field. | `is defined for Initiatives (user or system field)` | 2-slack.md |
| f5b: A later read of the thread found Bhavin saying the in-scope flag is managed at initiative level in the estate-level products | `this 'in scope' flag or field is managed at initiative level in estate level products and it is managed there.` | 2-slack-gaps.md |
| f5b: Eric said it will be a mapping that Nebula supplies, and Bhavin replied "Correct!". | `in scope will be a mapping from the estate product; Nebula (ontology-mapping) will map it and give us the value to filter on.` | 2-slack-gaps.md |
| f5b: Bhavin replied "Correct!" | `Bhavin 13:26: "Correct!"` | 2-slack-gaps.md |
| f5b: term InScope, flag or field at initiative level | `"In Scope" is defined at initiative level` | 2-slack-gaps.md |
| f5b: term PM, product manager | `PM Bhavin Patel` | kitt-catch-up.html |
| f5b: terms insight, ontology router, estate-level products: Not stated | `Not stated` | 4-github-gaps.md |
| f5b: terms Nebula, Insight Engine, Enrichment, Fact Reader, Policy Engine, initiative as on earlier slides | `if-then checks on portfolio data with an explained result` | 5-docs.md |
| f6a: context, chat lines are not a record of what was decided aloud | `Chat lines are not a record of what was decided aloud.` | 3-teams.md |
| f6a: context, no transcript | `Transcripts not found for: Weekly PM & KITT Dev Team on 10-14, 10-28, 11-04; KITT Chat on 10-26, 11-02, 11-09` | 3-teams.md |
| f6a: Bhavin Patel asked for a weekly 30-minute PM-Dev call on Wednesdays. | `Bhavin Patel asked for a weekly 30-minute PM-Dev call (Wednesdays).` | 2-slack.md |
| f6a: No transcript; chat only. Eric Totte shared the Confluence folder where other teams post low-level designs, adding that the posts come "once we settle on any contracts". | `Chat only. Eric Totte shared the Confluence folder where other teams post low-level designs` | 3-teams-gaps.md |
| f6a: once we settle on any contracts | `once we settle on any contracts` | 3-teams.md |
| f6a: No transcript; meeting chat only. Darren Martin wrote that the gap is a missing capability, not just missing data. | `Darren said the data gap is a missing capability, not just missing data` | 3-teams.md |
| f6a: quote "We aren't missing just the data, we are missing the capability that provides it from the architecture." | `We aren't missing just the data, we are missing the capability that provides it from the architecture.` | 3-teams.md |
| f6a: In the same chat, Bhavin held off on a weekly grooming meeting but kept the weekly team meeting. | `Bhavin held off on a weekly grooming meeting` | 3-teams.md |
| f6a: term PM-Dev call, PM product manager | `PM Bhavin Patel` | kitt-catch-up.html |
| f6a: term Confluence, the company wiki | `Confluence (the company wiki; wording mine)` | kitt-catch-up.html |
| f6a: terms Dev, low-level designs, contracts, capability, grooming, transcript: Not stated | `Not stated` | 4-github-gaps.md |
| f6b: context, Slack task, chat lines, calendar listing, dates 2026-11-04 to 2026-11-09 | `Calendar only: Governance Quick Sync on 10-14, 10-21, 10-28 all cancelled` | kitt-catch-up.html |
| f6b: context, chat lines not a record | `Chat lines are not a record of what was decided aloud.` | 3-teams.md |
| f6b: KITT was tasked with knowledge transfer of AgilePlace information to a CIC team. | `KITT was tasked with knowledge transfer of AgilePlace info to a CIC team.` | 2-slack.md |
| f6b: No transcript; meeting chat only. Elijah Manor raised having someone dig into policy work. | `Elijah raised having someone dig into policy work` | 3-teams.md |
| f6b: quote "If we have bandwidth for someone to dig into policy stuff that would prob make Bhavin happy" | `If we have bandwidth for someone to dig into policy stuff that would prob make Bhavin happy` | 3-teams.md |
| f6b: In the same chat, Elijah offered to make another meeting with Daniel. This was proposed in the chat, not agreed. | `Action item (proposed in chat, not agreed): Elijah offers to book another meeting with Daniel this week.` | 3-teams-gaps.md |
| f6b: Governance Quick Sync on 10-14, 10-21 and 10-28 was cancelled each time. | `all three are marked cancelled in the calendar` | 3-teams.md |
| f6b: LearnKit sessions are weekly learning sessions, not project meetings. | `weekly learning time, organizer Josh Bush; not project meetings` | 3-teams.md |
| f6b: KITT Chat on 11-02 and the Weekly meetings on 10-14 and 11-04 have no transcript. | `KITT Chat 11-02 and Weekly 10-14 and 11-04 with no transcript` | kitt-catch-up.html |
| f6b: A later check did not find the 11-02 KITT Chat in its calendar listing and did not re-check it. | `The 11-02 "KITT Chat" named in 3-teams.md did not appear in this listing` | 3-teams-gaps.md |
| f6b: quote "We have stuff to do. This was intended for when we didn't have stuff to do :)" | `We have stuff to do. This was intended for when we didn't have stuff to do :)` | 3-teams.md |
| f6b: term LearnKit | `weekly learning time` | 3-teams.md |
| f6b: terms Governance Quick Sync beyond cancellations, AgilePlace, CIC, knowledge transfer, transcript: Not stated | `Not stated` | 4-github-gaps.md |
| f7: context, three Slack channels, one empty | `No messages returned for 2026-10-11 to 2026-11-10 (empty result, no error).` | 2-slack.md |
| f7: context, one held only check-in chatter | `Only check-in chatter (greetings, lunch, out-of-office) in the window; no work topics.` | 2-slack.md |
| f7: context, join notices and made public | `only join notices and the channel being made public on 2026-10-22` | 2-slack.md |
| f7: context, relation not stated | `Not stated` | 4-github-gaps.md |
| f7: #2030-policy-engine-arch: No messages returned for the window; an empty result, no error. | `No messages returned for 2026-10-11 to 2026-11-10 (empty result, no error).` | 2-slack.md |
| f7: #p1-kitt-cat-key: Only check-in chatter in the window; no work topics. | `Only check-in chatter (greetings, lunch, out-of-office) in the window; no work topics.` | 2-slack.md |
| f7: quote "Half day for flight to Chicago. Returning 10/21" | `Half day for flight to Chicago. Returning 10/21` | 2-slack.md |
| f7: #scotty-ai-orchestration: No topic discussion; the channel was made public on 2026-10-22. | `No topic discussion in the window; only join notices and the channel being made public on 2026-10-22.` | 2-slack.md |
| f7: A related message in #team-kitt on 2026-10-27 has Eric Totte saying Scotty counts against the monthly token budget. | `Related mention in #team-kitt: Eric Totte says Scotty counts against the monthly token budget` | 2-slack.md |
| f7: quote "made this channel *public*" | `made this channel *public*` | 2-slack.md |
| f7: term Slack channel | `a private Slack chat channel; wording mine` | kitt-catch-up.html |
| f7: terms Scotty, token budget, slackbot: Not stated | `Not stated` | 4-github-gaps.md |
| f8a: context, both merged on 2026-11-06 | `both merged on 2026-11-06` | kitt-catch-up.html |
| f8a: context, a file in #64 states the Framework version is the first with the storage engine from #104 | `0.14.2 (released 2026-11-06) is the first release with the storage engine (Planview.Framework.Storage.*, Framework #104) that the factstore domain builds on.` | 4-github-gaps.md |
| f8a: context, neither description names the other | `Neither #64 nor #104 names the other PR in its body.` | 4-github-gaps.md |
| f8a: "Initial factstore and early policy work", created 2026-11-05 and merged 2026-11-06; approved by dmartin-planview, pv-rniemeyer and vrimkus. | `#64 "Initial factstore and early policy work" - pv-slacroix - created 2026-11-05 - MERGED 2026-11-06` | 4-github.md |
| f8a: approved by | `Approved by dmartin-planview, pv-rniemeyer, vrimkus.` | 4-github.md |
| f8a: The description says it is far from complete: no tests, primary keys not correct, hardcoded policy. | `the PR says it is far from complete (no tests, primary keys not correct, hardcoded policy)` | 4-github.md |
| f8a: A link between the login pv-slacroix and the name Shawn Lacroix is not confirmed. | `Result: NOT CONFIRMED.` | 4-github-gaps.md |
| f8a: "Fix review findings on the fact store and policy engine (#64)", created and closed 2026-11-06, not merged | `CLOSED, not merged (closed 2026-11-06)` | 4-github.md |
| f8a: it fixes four Copilot review comments on #64 | `fixes four Copilot review comments on #64` | 4-github.md |
| f8a: "Add the storage engine for the fact store", created 2026-11-04 and merged 2026-11-06 | `#104 "Add the storage engine for the fact store" - pv-slacroix - created 2026-11-04 - MERGED 2026-11-06` | 4-github.md |
| f8a: the write path, the reader's server side, per-tenant id blocks and the DynamoDB metadata store | `the write path, the reader's server side, per-tenant id blocks and the DynamoDB metadata store` | kitt-catch-up.html |
| f8a: Approved by stp-pv, pv-rniemeyer and dmartin-planview. | `Approved by stp-pv, pv-rniemeyer, dmartin-planview.` | 4-github.md |
| f8a: term PR | `A PR (pull request, a proposed code change; wording mine)` | kitt-catch-up.html |
| f8a: term merged: Not stated (comparison, mine) | `Not stated` | 4-github-gaps.md |
| f8a: term Framework, Capabilities | `Framework and Capabilities are back-end code, dovetail is front-end code (Squire's repo list; the lane labels are marked guesses in that list)` | kitt-catch-up.html |
| f8a: term tenant | `one customer in one environment` | kitt-catch-up.html |
| f8a: term metadata store | `tracks which tenant lives in which data store` | 5-docs.md |
| f8a: term DynamoDB | `DynamoDB, S3, ElastiCache named as candidates` | kitt-catch-up.html |
| f8a: terms write path, reader's server side, per-tenant id blocks, Copilot review comments: Not stated | `Not stated` | 4-github-gaps.md |
| f8b: context, two dovetail changes are the first policy screens | `the first policy screen in the dovetail repo (#10444) merged 2026-11-09` | kitt-catch-up.html |
| f8b: context, how they connect to the Capabilities code is not stated | `Not stated in any body: that the dovetail PI screens call the Capabilities policy code` | 4-github-gaps.md |
| f8b: "feat(PI): initial policy api and ui scaffolding with policy grid", created 2026-10-27 and merged 2026-11-09 | `#10444 "feat(PI): initial policy api and ui scaffolding with policy grid" - pv-rbaumgardner (Ryan Baumgardner) - created 2026-10-27 - MERGED 2026-11-09` | 4-github.md |
| f8b: the first data model for policies, a local-only call to get all policies, and the first screen with the policy grid | `first data model for policies, a local-only call to get all policies, and the first screen with the policy grid` | 4-github.md |
| f8b: Which server answers that call is not stated in the sources. | `dovetail does not say what serves port 49423` | 4-github-gaps.md |
| f8b: "feat(PI): adds initial policy toolbar and filter", created 2026-11-09 and still open | `#10531 "feat(PI): adds initial policy toolbar and filter" - pv-rbaumgardner (Ryan Baumgardner) - created 2026-11-09 - OPEN` | 4-github.md |
| f8b: In the window: Capabilities 43 (1 by pv-slacroix), Framework 83 (1 by pv-slacroix) | `Commits on the default branch in the window: Capabilities 43 (1 by pv-slacroix), Framework 83 (1 by pv-slacroix)` | kitt-catch-up.html |
| f8b: and 4 touching projects/PI in dovetail (2 dawik, 1 pv-rbaumgardner, 1 PushkarChandPlanView) | `4 commits touch projects/PI in dovetail (2 dawik, 1 pv-rbaumgardner, 1 PushkarChandPlanView)` | kitt-catch-up.html |
| f8b: A later check found 60 pull requests created in Capabilities and 65 in Framework in the window, by many authors; the list above is only the team's. | `Capabilities: 60 PRs (numbers 12 to 77) were created in the window, not 2 as section 4 said. Section 4 counted only team-member PRs.` | 4-github-gaps.md |
| f8b: 65 in Framework | `Framework: 65 PRs (numbers 20 to 115) were created in the window, not 1.` | 4-github-gaps.md |
| f8b: Context, not named team members: #10443, #10499, #10513, #10533 and #10535, all about Outcome Tracking. | `Other authors' dovetail PRs touching projects/PI (context, not named team members): #10443, #10499, #10513, #10533, #10535 (Outcome Tracking).` | kitt-catch-up.html |
| f8b: terms PR, merged, Framework and Capabilities, as on f8a | `A PR (pull request, a proposed code change; wording mine)` | kitt-catch-up.html |
| f8b: term dovetail | `dovetail is front-end code (Squire's repo list; the lane labels are marked guesses in that list)` | kitt-catch-up.html |
| f8b: terms projects/PI, Outcome Tracking, grid, toolbar, filter, main branch: Not stated | `Not stated` | 4-github-gaps.md |
| f5a: title and "At a Nebula team demo, Chris Hennig described how access is checked before showing insights" | `Nebula team demo on authorization checks for insights` | 2-slack.md |
| f5a: term channels #p1-pd-pm-all, #team-kitt, #2030-policy-engine-pm: private Slack chat channels | `## #p1-pd-pm-all (C0C5TTCDJJX, private)` | 2-slack.md |
| f5a: terms insight, entities, tagged, mapping, flag, field: Not stated | `Not stated` | 4-github-gaps.md |
| f5b: Eric Totte wrote "Think I've drilled down the Initiative.InScope mystery into PM's disagreeing and need to talk to each other." (first half) | `Think I've drilled down the` | 2-slack-gaps.md |
| f5b: Eric Totte wrote (second half) | `mystery into PM's disagreeing and need to talk to each other.` | 2-slack-gaps.md |
| f5b: Eric said in scope will be a mapping from the estate product that Nebula supplies | `in scope will be a mapping from the estate product; Nebula (ontology-mapping) will map it and give us the value to filter on.` | 2-slack-gaps.md |
| f5b: and Bhavin replied "Correct!" | `Bhavin 13:26: "Correct!"` | 2-slack-gaps.md |
| f6a: quote and "Eric Totte shared the Confluence folder where other teams post low-level designs" | `Looks like other teams are updating here, once we settle on any contracts, etc.` | 3-teams-gaps.md |
| f6a: plain, Eric pointed out other teams are updating the folder and mentioned settling on contracts | `Looks like other teams are updating here, once we settle on any contracts, etc.` | 3-teams-gaps.md |
| f6a: plain, Darren wrote the gap is not only data but the capability from the architecture | `We aren't missing just the data, we are missing the capability that provides it from the architecture.` | 3-teams.md |
| f6a: terms KITT and the channels | `KITT is one of ten "foundation capabilities" teams` | 5-docs.md |
| f6b: context, calendar listing covers dates from 2026-10-14 to 2026-11-06 | `2026-10-16, 10-23, 10-30, 11-06 "LearnKit"` | 3-teams.md |
| f6b: Elijah Manor wrote that "we've been tasked (starting today)" to help with knowledge transfer of AgilePlace information | `we've been tasked (starting today) to help knowledge transfer agileplace information` | 2-slack-gaps.md |
| f6b: to the team in the CIC who is taking over | `who is taking over` | 2-slack-gaps.md |
| f6b: term Calendar only | `Calendar-only (no transcript, no chat read)` | 3-teams.md |
| f7: context, of the seven Slack channels checked | `No read errors on any of the 7 channels.` | 2-slack.md |
| f7: Eric Totte writing "fyi - Scotty does factor into our monthly token budget." | `fyi - Scotty does factor into our monthly token budget.` | 2-slack-gaps.md |
| f7: term Slack channel, scotty public | `## #scotty-ai-orchestration (C0C48SC94Q1, public)` | 2-slack.md |
| f7: term Slack channel, arch and cat-key private | `## #2030-policy-engine-arch (C0C3YDWUS5U, private)` | 2-slack.md |
| f8: term merged: Not stated (no source gives a meaning) | `both merged on 2026-11-06` | kitt-catch-up.html |
| f8: term logins | `Logins matched to names only where the GitHub profile name shows it` | 4-github.md |
| f8b: context, the second dovetail change adds its toolbar and filter | `adds the first toolbar and a working filter for policies.` | 4-github.md |
| f8b: label, commits on the default branch | `Commits on the default branch in the window` | kitt-catch-up.html |
| f8b: other authors' links follow the page's pattern | `(same pattern for the other numbers)` | kitt-catch-up.html |
| f1a: title, backend work | `Shawn Lacroix listed backend to-dos` | 2-slack.md |
| f1b: the page says architecture reportedly rejected the estate id in the fact identity | `Architecture reportedly rejected estate id (tenant) in the fact identity` | 2-slack.md |
| f1b: Josh Bush wrote that it sounds like "estate id is a no go from architecture" | `Sounds like ~tentant~ estate id is a no go from architecture` | 2-slack-gaps.md |
| f2: checks 3 and 4 are Forecast Cost Variance and Critical Resource Over-allocation (numbers) | `checks 3 (forecast cost variance) and 4 (critical resource over-allocation)` | 1-squire.md |
| f2: plain, both objects checked the other way round | `We have to check both objects other way round, so two policies for two objects.` | 2-slack-gaps.md |
| f2: Bhavin wrote "In Slice 1 we have following Policies checks:" and listed four | `In Slice 1 we have following Policies checks:` | 2-slack.md |
| f2: term KITT, PM | `KITT is one of ten "foundation capabilities" teams` | 5-docs.md |
| f3a: plain, hard-coded; Kaitlin plain | `Right, because it's hard-coded, there's no way to create a new one.` | 3-teams.md |
| f3b: Bhavin said "No, this is not in the slice one." and plain | `No, this is not in the slice one.` | 3-teams.md |
| f3b: context, next morning's demo, by the dates the 2026-10-22 Weekly Demo | `Demo plan for the next morning's PI weekly demo` | 3-teams.md |
| f3b: plain, the speaker thanked the "Kit Dev team" (the notes' spelling) and the UI team | `just a big thanks to Kit Dev team and the UI team to make this happen that quickly.` | 3-teams.md |
| f4a: Aurora text with inline quote | `we have a very clear dependency on Fact Store.` | 2-slack.md |
| f4a: plain rows for Aurora and Enrichment quotes | `we will have a meeting with Elijah and team for fact reader` | 3-teams.md |
| f4b: Josh Bush said "I don't think that we need enrichment from you at the moment." | `I don't think that we need enrichment from you at the moment.` | 3-teams.md |
| f4b: The notes also record policies are only evaluated on a 24-hour cadence (speaker not named) | `Policy evaluation runs on a schedule now: "policies are only being evaluated on a 24-hour cadence".` | 3-teams.md |
| f4b: plain, Priyanka Ghosh explained why "we" began with path 1 | `So that's the reason why we wanted to go ahead with path 1 to start with.` | 3-teams.md |
| f1a: term policy-playground, Runtime named as KITT repos, policy-playground front end | `ps-p0/policy-playground (front end)` | kitt-catch-up.html |
| f6a: Bhavin Patel asked for a weekly 30-minute PM-Dev call (Wednesdays) on ongoing work and Q&A. | `30min weekly call PM-Dev on ongoing work and Q&A` | 2-slack.md |
| f6a: In the same chat, Bhavin held off on setting up a weekly grooming meeting for now and said let's keep the weekly team meeting on the schedule. | `I will hold off on setting up the weekly grooming meeting for now, but let's keep the weekly team meeting on the schedule.` | 3-teams.md |
| f6b: Elijah offered to make another meeting with Daniel this week (proposed, not agreed) | `would it be helpful for me to make another meeting with Daniel this week?` | 3-teams.md |
| f6b: plain, Elijah wrote that the team was asked to help pass on AgilePlace information | `help knowledge transfer agileplace information` | 2-slack.md |
| f6b: plain, spare time ("bandwidth") for someone to dig into policy would probably make Bhavin happy | `If we have bandwidth for someone to dig into policy stuff that would prob make Bhavin happy` | 3-teams.md |
| f6b: LearnKit sessions (10-16, 10-23, 10-30, 11-06) | `2026-10-16, 10-23, 10-30, 11-06 "LearnKit"` | 3-teams.md |
| f6b: context, calendar entries dated from 2026-10-14 to 2026-11-06 | `2026-10-14, 10-21, 10-28 "Governance Quick Sync"` | 3-teams.md |
| f7: context and point, one video post with no text; Jordi posted a video on 2026-10-27, no text, with reactions | `Jordi (jordi.boehme) posted a video "Scotty 01-HD 1080p.mov" 10-27 06:50, no text, with reactions` | 2-slack-gaps.md |
| f7: context, no topic discussion, only join notices | `The channel has no other discussion in the window; the rest are join notices` | 2-slack-gaps.md |
| f7: title, no work discussion | `No topic discussion in the window; only join notices and the channel being made public on 2026-10-22.` | 2-slack.md |
| f5b: term Insight Engine, Nebula plan page | `Nebula (Insight Engine, Ontology Mapping) depends on KITT` | 5-docs.md |
| f5b: label, Daniel Rubinstein: the intent was Enrichment instead of Fact Reader | `I think the intent was to use Enrichment instead of Fact Reader` | 2-slack-gaps.md |
| f5b: plain, Shawn asked whether the demo seems to be doing the Policy Engine's job | `Seems to be doing what the policy engine's job is?` | 2-slack.md |
| f5b: term retention | `any idea what our retention period of policies should be?` | 2-slack-gaps.md |
| f8b: other authors listed under Outcome Tracking on the page | `(context, not named team members): #10443, #10499, #10513, #10533, #10535 (Outcome Tracking).` | kitt-catch-up.html |
| f1b, f2, f3b, f4a, f4b: plain lines for the five inline quotes (estate id; four checks; not in the slice one; Aurora dependency; need enrichment) | `estate id is a no go from architecture` | 2-slack.md |
| f1a: term Gateway, not stated what Shawn meant | `policy APIs as a thin Gateway wrapper` | 2-slack.md |
| f1a: term DynamoDB, Shawn's to-do says only the store | `DynamoDB for the store` | 2-slack.md |
| f2: context, the sources give different counts | `Disagreements (both shown, none picked)` | kitt-catch-up.html |
| f2: term UI walkthrough, a Teams meeting on 2026-10-21 has this title | `Policy Mgmt. – UI Walkthrough with Design Team` | 3-teams.md |
| f3b: context, how the walkthrough decisions connect is not stated | `Not stated` | 4-github-gaps.md |
| f4a: Aurora, the message says | `we have a very clear dependency on Fact Store.` | 2-slack.md |
| f4b: Shawn Lacroix described the plan that each capability exposes a REST module that the gateway loads | `Shawn described the plan that each capability exposes a REST module that the gateway loads` | 3-teams.md |
| f4b: context, per the Teams notes | `That meeting is the 2026-11-04 Factreader contract discussion below.` | 3-teams.md |
| f5a: At a Nebula team demo, Chris Hennig described the plan for checking access before showing insights | `Nebula team demo on authorization checks for insights; plan is a system token, tag insights with source entities, show only if user can access all.` | 2-slack.md |
| f5a: title, what was shown or announced in #p1-pd-pm-all | `Chris Mobley announced a small cross-team group (Nov 4-13)` | 2-slack.md |
| f5b: label, Daniel Rubinstein thinks the intent was Enrichment instead of Fact Reader | `I think the intent was to use Enrichment instead of Fact Reader` | 2-slack-gaps.md |
| f5b: Daniel Rubinstein wrote "I think the intent was to use Enrichment instead of Fact Reader". | `I think the intent was to use Enrichment instead of Fact Reader` | 2-slack-gaps.md |
| f5b: Chris Hennig replied that the Insight Engine will use Enrichment to fetch the initiatives, and the fact writer and reader to write and read the insights themselves | `the insight engine will be using enrichment to fetch the initiatives (indirectly through the ontology router), and the fact writer/reader to write/read the insights themselves` | 2-slack-gaps.md |
| f5b: context, Chris Hennig replied about how the Insight Engine will get initiatives and write insights | `the insight engine will be using enrichment to fetch the initiatives (indirectly through the ontology router), and the fact writer/reader to write/read the insights themselves` | 2-slack-gaps.md |
| f5b: plain, Shawn asked whether the demo is already doing the Policy Engine's job | `Seems to be doing what the policy engine's job is?` | 2-slack.md |
| f4a: context, four dated items about the Fact Store and teams outside KITT | `Another 2030 team (Aurora, Outcome management) says it depends on the fact store` | 2-slack.md |
| f4a: title, asked about, saw or were told about the Fact Store | `Ryan Niemeyer introduced KITT to other devs` | 2-slack.md |
| f4b: context, at the 2026-10-29 demo Sudheera Ravichettu said the Enrichment team would meet KITT about the fact reader | `Sudheera Ravichettu said the enrichment team will meet KITT about the fact reader and policy governance.` | 3-teams.md |
| f4b: context, that meeting is the 2026-11-04 discussion (per the Teams notes) | `That meeting is the 2026-11-04 Factreader contract discussion below.` | 3-teams.md |
| f4b: Matrix demo (in memory for now, per the Teams notes) | `Matrix gateway demo of a generic create/read/update/delete API that calls the fact reader and writer (in memory for now).` | 3-teams.md |
| f4b: Daniel (an architect, per the Teams notes) | `talk to Daniel (architect)` | 3-teams.md |
| f4b: initiative: a work item (inline) | `a work item and the result it should serve` | kitt-catch-up.html |
| f4b: term path 1, path 2 | `Path 1 is the generic route that reads and writes the fact reader/writer directly; path 2 is a registered SDK per capability.` | 3-teams.md |
| f6b: term Daniel, an architect in the 11-04 notes; which Daniel here is not stated | `talk to Daniel (architect)` | 3-teams.md |
| f1a: plain, the reader (what that is is not stated in the sources) should get data straight from the database | `make the reader hit db directly and not grpc` | 2-slack.md |
| f2: term Slice 1, the pages disagree on how many policies it has | `Pages disagree on one policy or two` | kitt-catch-up.html |
| f8a: term DynamoDB, named as a candidate on the design page; the change description says the metadata store is on DynamoDB | `DynamoDB, S3, ElastiCache named as candidates` | kitt-catch-up.html |
| f8a: term DynamoDB, the change description | `the metadata store on DynamoDB` | 4-github.md |
| f5a, f5b: term PM, not stated | `Not stated` | 4-github-gaps.md |
