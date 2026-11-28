# Section 1: Squire projects (read-only research)

Note: "glossary draft" below = SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md; "team-kitt.md" = SQ/research/week-2026-10-15/team-kitt.md; line numbers for a few Slack quotes are approximate regions (marked).

Path shorthand. SQ = /Users/andre.richardson/squire ; SD = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard (squire-dashboard)

## What Squire was supposed to tell Jackson about KITT
- Goal: one page so he never misses his job, "especially what his team (KITT, inside Portfolio Intelligence / "2030") is doing and planning." (SQ/REQUIREMENTS.md:7)
- From his first message: "constantly able to refresh and get update[d] information on what's happening with my job so that I'm not missing anything. Especially… the goings on of my team." (SQ/PROMPT.md:6, quoting M01)
- "An over time summary of what is happening and state of the work and what my team is working on/planning so I'm as up to date as possible." (SQ/ASKS-VERBATIM.md:29, M06.3)
- Meetings: wants "the decisions and action items from meetings" with transcript notes as source. (SQ/PROMPT.md:15)
- Wants "who is who" and a glossary, "a wiki of everything team KITT and Platform Foundations own", meeting history, links/docs, to-dos from manager or senior, "the team's GitHub repositories, and what each one is for", "the overall flow of the system architecture". (SD/docs/adr/0026-he-wants-one-place-to-see-the.md)
- A "Questions you could ask" section: meeting-fit questions that add views backend-heavy engineers may miss, e.g. UX mocks using custom components not in PVDS. (SQ/ASKS-VERBATIM.md:54-55; SQ/REQUIREMENTS.md:35)
- Page order: a short "Needs you" strip, then team topics with new-since-last-visit markers, then a "what changed" feed. (SQ/REQUIREMENTS.md:17)
- Later naming: the home page has six widgets (Advisory, Primacy, Focals, Flux, KITT, Itinerary); "Team lanes → KITT". (SD/docs/reference/SPEC.md:178; SD/docs/specs/2026-10-31-home-screen-proof/spec.md:208)
- KITT widget: "mine primary, team secondary. both visible." Open: which items are his vs the team's. (SD/workspace/scratch/widget-expectations.md:14)
- KITT widget showed 7 lanes (counts 50, 0, 0, 0, 0, 12, 0) after the 2026-11-03 refresh, 2 shown plus "+5 more". (SD/workspace/scratch/widget-expectations.md:46)
- Confirm the team "via the context discussed in the channels", never by name alone. (SQ/PROMPT.md:7)
- Slack sources: #team-kitt C0BLM0R93QW, #2030-policy-engine-arch C0C3YDWUS5U, #2030-policy-engine-pm C0C7Y8S25J8, #2030-policy-engine-ux C0C78QDKFL4; hub #pv-arichards-dash C0CC1QKDZ6C. (SQ/REQUIREMENTS.md:25)
- Team change watch: five KITT repos, supplied by Jackson 2026-11-04 (see Upstreams/terms). (SD/sq-private/notes/sources-from-jackson.md:2-9)
- Pending: LeanKit board https://planview.leankit.com/board/2537253766 feeds Primacy. (SD/sq-private/leankit.json:1)

## What KITT is building, as recorded in Squire's notes
- Approved short description: building "the fact (mutation) store and policy functionality, pushing for something end to end (UI to API to backend) that can unblock a path for others." Source cited: Ryan Niemeyer, #p1-pd-pm-all, 2026-10-30 https://planview.slack.com/archives/C0C5TTCDJJX/p1793367542011789 (SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md:172). Note: that draft is marked as pending Jackson's final sign-off at :177; the 10-29 description Jackson approved is in SD/sq-private/config.local.json:123-124.
- Org page: KITT areas "Governance, Rules & Policy, Mutation Store"; lead Elijah Manor; PM Bhavin Patel. https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698 (SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md:123,173)
- Roadmap items listed for KITT: Facts Mutation Store (M, 3 months), Workflow Rule Engine (L, 4), Business Rule Engine (XL, 7), Business Rules / Workflow Rules / Policy (L, 4), Write Back - Policy (L, 4). Read as a cut-off search excerpt, so there may be more. (SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md:174)
- Insights Engine team's dependency page names KITT for: policy-governance rule flow; reading/writing insights, outcomes, initiatives via Fact Store/Fact Writer; reading policy violations; PolicyViolationCreated events. It is another team's page, not a KITT statement. (SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md:175)
- Slice 1 policy checks (Bhavin, 2026-10-21 DECISION): "2 Hardcoded policies for the slice 1. POL1 - Initiative with no outcome. POL2 - Outcome with no initiatives". (SQ/research/week-2026-10-15/2030-policy-engine-pm.md:39)
- 10-28 meeting: PM listed four checks; checks 3 (forecast cost variance) and 4 (critical resource over-allocation) are stretch goals after 1 and 2. (SD/sq-private/config.local.json:128)
- 10-28 meeting: Slice 1 stores initiative IDs only plus outcomes and their link; early data from Data Fabric; a blocker is the gateway not being developed enough to connect the Dovetail UI. (SD/config.local.json, kitt_focus last item; text is cut at ~500 chars in my read, full item not read)
- Ryan Baumgardner posted the first pull request, "initial API and UI for policies", 2026-10-27 14:22. (SD/config.local.json:131)
- Shawn Lacroix 10-26 next steps: move policy into the new repo and format; policy APIs as a thin gateway layer calling reader and writer; understand scheduling; define Slice 1 needs. (SD/config.local.json, kitt_focus item 3)
- Eric Totte is exploring NRules and OPA (10-27); Josh Bush described the policy engine as creating rules, keeping local data copies, scheduling runs. (SD/config.local.json, kitt_focus item 4)
- Elijah is building a KITT AgilePlace board linked to 2030 Level 3 cards (10-26). (SD/config.local.json:158)
- Fact Store: ADR-0030 "describes a system that does not exist yet"; a shared HTML guide (10-28) describes a running one with Postgres and an outbox relay to Kafka. Build status unclear. (SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md:144)
- Policy Engine MVP "should warn and recommend. It should not automatically block work, change connected systems, or act on behalf of a user." https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737 (SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md:108)
- Oct 15-22 #team-kitt: work centred on Fact Store / Mutation Store "slice 1", Policy (rules/BRE/DSL/UI), "2030" storage repo; external architects Daniel/Aaron answer questions. (SQ/research/week-2026-10-15/team-kitt.md:5)
- Josh Bush 10-21: "We lost UoW responsibility, so we need to invent some new stuff to care about" (team-kitt.md:89). Darren Martin: "if we lose FS and Policy responsibility we can go back to doing something that adds value." (team-kitt.md:91)
- Eric Totte 10-21 on the Unit of Work move: "probably worth asking upwards what this team should focus on. i dont think so (blocking)... that team will modernize [sync], we'll build this new fact store" (team-kitt.md:73-76 region, entry 09:38)
- Open scope fact, Jackson 2026-10-22: "I don't know which team is taking Unit of Work." (SQ/ASKS-VERBATIM.md:94); recorded at SQ/REQUIREMENTS.md:33.
- No written KITT mission statement found by Glean review. (SD/sq-private/notes/2026-11-04-glean-review-facts-page-dod.md:19)

## People and roles
- Org-page members of the KITT column (2026-10-26): lead Elijah Manor, PM Bhavin Patel, members Ryan Baumgardner, Stuart Will, Shawn LaCroix, Eric Totte, Andre Richardson, Ryan Niemeyer. (SD/sq-private/research/source-map-2026-10-29.md:8; SD/sq-private/data/whos-who.json)
- Jackson's own team list (task brief; not in Squire files): Josh Bush, Darren Martin, Ryan Niemeyer, Ryan Baumgardner, Shawn Lacroix, Eric Totte, Elijah Manor (reviewer). Josh Bush and Darren Martin do NOT appear in the org-page KITT column above (source-map:8) but are active in #team-kitt (team-kitt.md:3).
- Stuart Will: listed on the org page as Member; Jackson says he is out. Squire's open question "Stu Will: teammate or not?" (SD/sq-private/notes/REQUIREMENTS.md:45); name match to "Stu Will" only (source-map:8).
- Ryan Baumgardner ("Ryan B"): front end; Ryan Niemeyer ("Ryan N"): back end (Jackson, 2026-10-29). (source-map:9). Also tagged "(TL)" in Slack summary (SQ/research/week-2026-10-15/2030-policy-engine-pm.md:37) and called "my senior" by Jackson (SD/sq-private/people.json:1).
- Elijah Manor: Jackson's manager, KITT lead (SD/people.json:1; source-map:8). Elijah also grants transcript access, runs meetings (team-kitt.md:33,39).
- Eric Totte: wrote Confluence "Fact Store - what is settled, and ten open questions" (10-19) and slice-1-what-we-need.html; also built a Claude skill for the monthly Portfolios release. (team-kitt.md:24,38,102)
- Josh Bush: shared "Slice_1_Questions" doc (10-20). Darren Martin: focused on the master store and registering entities not tied to compile time (branch factstore-master-store). Shawn Lacroix: branch fact-writer-and-unit-of-work. (team-kitt.md:12-13,56)
- Ryan Niemeyer: started the 10-20 slice 1 fact store / mutation store meeting. (team-kitt.md:60 region, entry 14:02)
- Outside KITT: Bhavin Patel (PM); Daniel and Aaron (architects, Aaron Luther per source-map; Daniel Rubinstein per glossary draft:102); Oren Tamam (lead of the TBD column holding Unit Of Work Tracker). (SQ/REQUIREMENTS.md:19; glossary draft:85,102)

## Upstreams, downstreams, terms
- KITT's five repos (Jackson, 2026-11-04): ps-p0/Planview.Framework (feat/storage, back end), ps-p0/Planview.Capabilities (feat/factstore_domain, back end), ps-p0/policy-playground (factstore-sdk, front end), ps-p0/Planview.Runtime (fix/postgres-clustering-cleanup-query), pv-platforma/dovetail (projects/PI, front end). Lanes are marked guesses. (SD/sq-private/kitt-repos.json:1-12; sources-from-jackson.md:2-9)
- Downstream: Insights Engine depends on KITT policy governance and Fact Store/Fact Writer (glossary draft:175). Aurora's Outcome domain & SDK also listed there.
- Unit of Work: moving to another team; "A team is coming over to take the Unit of Work" (Elijah, 10-21, team-kitt.md:69). Org page lists "Unit Of Work Tracker" under the TBD column (lead Oren Tamam). Not settled. (glossary draft:139)
- Elijah asked 10-21: "if another team does unit of work does that block us?" (team-kitt.md:75). Nothing 10-26 to 28 mentions the handoff. (SD/config.local.json:171)
- Cross-team gap raised by Shawn Lacroix: "I just don't feel like I understand where teams are at, what the plan is etc across the project" (team-kitt.md:56); wants contact with "outcomes team, mapping team, insights team". Elijah: "it'd be good to know what the intelligence team is expecting from the policy stuff." (team-kitt.md:54-56)
- Other teams named on the org page: Catapult, Keystone, Matrix, Aurora, Arrow, Cerebro, Apollo, Design System. (glossary draft:123) Cerebro is a Bangalore team on ledger/event store (cross-slack-uow-and-andre.md:11).
- UI/Design team finished the proposed policy-management design (Bhavin, 10-16) (2030-policy-engine-pm.md:20).
- Terms: Fact Store (renamed from "mutation store"; Josh 10-22 "also, we're calling it the fact store") (glossary draft:140); Policy ("applies_to, predicate, effect (warn, block, escalate)") (draft:70); Unit of Work ("They all commit or none do") (draft:101); Unit of Work Tracker (draft:102); Fact Writer / Fact Reader (draft:100); BRE, WRE, Policy Governance, Policy Engine, Consistency Orchestrator, Onetology, Service Fabric (draft:69-71,87,106,113,86); Slice 1; Dovetail; PVDS; Scotty.
- Correction: "fax store" in the 2026-10-28 notes means Fact Store. (SD/docs/adr/0025-fax-store-in-the-2026-10-28.md; RESUME.md:41)

## Gaps
- Not found: any written KITT mission statement. Searched: Glean review (2026-11-04-glean-review-facts-page-dod.md:19).
- Not found: which team takes Unit of Work. Searched: cross-slack-uow-and-andre.md Part A; Jackson says he does not know.
- Not found: to-dos assigned to Jackson by his senior (Ryan B). (source-map:37)
- Not found: GitHub ps-p0/pv-intel-infra team definitions (HTTP 403 SSO, source-map:20).
- Not read in full: Confluence "Fact Store - what is settled, and ten open questions", Slice_1_Questions, slice-1-what-we-need.html (team-kitt.md:148 says contents not opened). Fix: open those three files.
- Not read: SQ/data/meetings/*, channel-docs-*.jsonl, confluence/INDEX.md, SD/docs/reference/GLOSSARY.md and USER-STORIES.md (grep-matched or skipped for time). Fix: read if section 1 needs meeting-level detail.
- Not read in full: kitt_focus last item (cut), config.local.json lines 20-90 (channel and group list, 8 "team KITT" group entries, lines 46-88).
- Roadmap and org-page facts are Glean search excerpts per the draft, and the draft itself is unapproved (draft:177). Fix: open the SharePoint sheet and Org page.
