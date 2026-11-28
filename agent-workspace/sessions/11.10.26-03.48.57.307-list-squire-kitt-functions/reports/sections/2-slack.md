# 2. Slack digest: team KITT, 2026-10-11 to 2026-11-10

Source: Slack read tools (plugin_engineering_slack), read this session. Links are built from channel ID + message timestamp (the timestamp was shown by the tool); I did not open the links themselves. Times are US Eastern.

## #team-kitt (C0BLM0R93QW, private)
- (summary) The team settled on the name "fact store" (earlier "mutation store" / "master store"). Quote: "also, we're calling it the fact store" - jbush, 2026-10-22. https://planview.slack.com/archives/C0BLM0R93QW/p1792682502387729
- (summary) Ryan Niemeyer posted the four branches (Framework, Capabilities, policy-playground, Runtime) that hold the current fact store work. Quote: "Branches from our current state:" - 2026-10-22. https://planview.slack.com/archives/C0BLM0R93QW/p1792686555214239
- (summary) Another 2030 team (Aurora, Outcome management) says it depends on the fact store and asked when it could read and write. Quote: "we have a very clear dependency on Fact Store." (Viktor Gustafsson, relayed by Elijah) - 2026-10-22. https://planview.slack.com/archives/C0BLM0R93QW/p1792677374913019
- (summary) Shawn Lacroix listed backend to-dos: DynamoDB for the store, reader hits DB directly, policy APIs as a thin Gateway wrapper, move policy evaluation to the new repo. Quote: "make the reader hit db directly and not grpc" - 2026-10-26. https://planview.slack.com/archives/C0BLM0R93QW/p1793024455647619
- (summary) Josh Bush described what the Policy Engine is responsible for. Quote: "creating rules and making sure that we have local copies of the data" - 2026-10-27. https://planview.slack.com/archives/C0BLM0R93QW/p1793137548967119
- (summary) Ryan Niemeyer's end-of-week notes for the next week: review fact contracts (register, write, read, errors), reading at a snapshot id, policy run columns, whether to keep eventing, run policy evaluation every 24 hours. Quote: "policy evaluation - just run 24 hours instead of eventing initiating schedule" - 2026-11-03. https://planview.slack.com/archives/C0BLM0R93QW/p1793724577500209
- (summary) Architecture reportedly rejected estate id (tenant) in the fact identity; type was "a maybe". Quote: "estate id is a no go from architecture" - jbush, 2026-11-05. https://planview.slack.com/archives/C0BLM0R93QW/p1793897038170679
- (summary) Eric Totte took the "create policy schema proposal" card and found that the `Initiative.InScope` meaning is disputed between PMs. Quote: "Initiative.InScope" mystery into PM's disagreeing - 2026-11-09. https://planview.slack.com/archives/C0BLM0R93QW/p1794249968407869
- (summary) Shawn Lacroix questioned whether the Insight Engine demo overlaps the policy engine's job; Elijah wondered if Aurora is the other team. Quote: "Seems to be doing what the policy engine's job is?" - 2026-11-09. https://planview.slack.com/archives/C0BLM0R93QW/p1794251765871769

## #2030-policy-engine-arch (C0C3YDWUS5U, private)
- No messages returned for 2026-10-11 to 2026-11-10 (empty result, no error).

## #2030-policy-engine-pm (C0C7Y8S25J8, private)
- (summary) Bhavin Patel asked for a weekly 30-minute PM-Dev call (Wednesdays). Quote: "30min weekly call PM-Dev on ongoing work and Q&A" - 2026-10-13. https://planview.slack.com/archives/C0C7Y8S25J8/p1791906718807919
- (summary) UI/design team finished the proposed policy management design. Quote: "all set with the proposed design for policy management" - 2026-10-16. https://planview.slack.com/archives/C0C7Y8S25J8/p1792161409966769
- (summary) Slice 1 has two hardcoded policies: initiative with no outcome, outcome with no initiatives. Quote: "2 Hardcoded policies for the slice 1" - 2026-10-21. https://planview.slack.com/archives/C0C7Y8S25J8/p1792601770379909
- (summary) Bhavin posted four policy checks as Slice 1 (adds Forecast Cost Variance, Critical Resource Over-allocation); Elijah disputed that 3 and 4 were ever in Slice 1, Bhavin said they are stretch and he added them after the UI walkthrough. Quote: "In Slice 1 we have following Policies checks:" - 2026-10-28. https://planview.slack.com/archives/C0C7Y8S25J8/p1793202062471419
- (summary) First fact store demo to another team (Arrow, Enrichment). Quote: "this is the first time we have shown the fact store to any other team" - Elijah, 2026-11-04. https://planview.slack.com/archives/C0C7Y8S25J8/p1793804934091849
- (summary) KITT was tasked with knowledge transfer of AgilePlace info to a CIC team. Quote: "help knowledge transfer agileplace information" - Elijah, 2026-11-04. https://planview.slack.com/archives/C0C7Y8S25J8/p1793809954928479
- (summary) Eric Totte asked how `InScope` is defined for Initiatives (user or system field); thread has 6 replies (not read). Quote: "Is this a user or system determined field?" - 2026-11-09. https://planview.slack.com/archives/C0C7Y8S25J8/p1794239941709539

## #2030-policy-engine-ux (C0C78QDKFL4, private)
- (summary) Kaitlin Noonan published the focused Slice 1 section in Figma, with notes on main screens, evaluations, and states. Quote: "I've created the focused section for slice 1" - 2026-10-21. https://planview.slack.com/archives/C0C78QDKFL4/p1792611228614039
- (summary) Elijah asked for the Figma comps ahead of the Wednesday policy-management meeting, and said the earlier POC would be updated after that meeting (2026-10-19, 2026-10-22). Quote: "would it be possible to share the figma comps in advance" - 2026-10-19. Permalink: not captured (timestamp not retrieved); channel link https://planview.slack.com/archives/C0C78QDKFL4

## #p1-kitt-cat-key (C0BUDV9H4R5, private)
- (summary) Only check-in chatter (greetings, lunch, out-of-office) in the window; no work topics. Quote: "Half day for flight to Chicago. Returning 10/21" - andre.richardson, 2026-10-14. Permalink: not captured; channel link https://planview.slack.com/archives/C0BUDV9H4R5

## #p1-pd-pm-all (C0C5TTCDJJX, private)
- (summary) Ryan Niemeyer introduced KITT to other devs: building the fact store and policy functionality. Quote: "Our team (KITT) is building the fact (mutation) store and policy functionality." - 2026-10-30. https://planview.slack.com/archives/C0C5TTCDJJX/p1793367542011789
- (summary) Nebula team demo on authorization checks for insights; plan is a system token, tag insights with source entities, show only if user can access all. Quote: "only show someone an insight if they have access" - Chris Hennig, 2026-10-30. https://planview.slack.com/archives/C0C5TTCDJJX/p1793376996179159
- (summary) Chris Mobley announced a small cross-team group (Nov 4-13) to get a skeleton end-to-end application running. Quote: "getting a \"skeleton\" application up and running by the end of next week" - 2026-11-03. https://planview.slack.com/archives/C0C5TTCDJJX/p1793730271396049
- (summary) Insight Engine demo: connecting to event store, fact reader/writer, gateway, UI; using embeddings to cut LLM calls for suggested initiative-outcome links. Quote: "comparing embeddings of the outcomes and initiatives" - Chris Hennig, 2026-11-09. https://planview.slack.com/archives/C0C5TTCDJJX/p1794233664251289
- (summary) Daniel Rubinstein said Enrichment, not Fact Reader, should supply initiatives. Quote: "use Enrichment instead of Fact Reader" - 2026-11-09. https://planview.slack.com/archives/C0C5TTCDJJX/p1794235512303379

## #scotty-ai-orchestration (C0C48SC94Q1, public)
- (summary) No topic discussion in the window; only join notices and the channel being made public on 2026-10-22. Quote: "made this channel *public*" - slackbot, 2026-10-22. https://planview.slack.com/archives/C0C48SC94Q1/p1792684761448089
- (summary) Related mention in #team-kitt: Eric Totte says Scotty counts against the monthly token budget (2026-10-27 18:42 EDT; permalink not captured; read in https://planview.slack.com/archives/C0BLM0R93QW).

## Gaps
- No read errors on any of the 7 channels. #2030-policy-engine-arch returned zero messages in the window.
- Threads were not opened (e.g. InScope thread, 6 replies; Insight Engine demo thread, 7 replies; skeleton-app thread, 8 replies). Fix: read with slack_read_thread if needed.
- #team-kitt has a lot of social/off-topic chat; I selected work topics only (8-bullet cap).
- Permalinks are constructed (channel ID + ts), not clicked. Three bullets lack a message-level link (noted inline).
- Not checked: Josh Bush / Darren Martin messages in other channels, DMs, or Glean.
