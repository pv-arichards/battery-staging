# 2b. Slack gaps closed: team KITT, 2026-10-11 to 2026-11-10

Source: Slack read tools (read_thread, read_channel, search), run this session. Every message below was fetched by channel ID + timestamp. Times are US Eastern. Base link: https://planview.slack.com/archives/<channel>/p<ts without the dot>. Anything marked "unverified" was not fetched back.

## Confirmed / corrected links

Method: read_thread on each parent message returns the parent text, so a returned parent with matching text = confirmed.

### #team-kitt (C0BLM0R93QW)
- confirmed: p1792682502387729 (jbush 10-22 11:21, "also, we're calling it the fact store")
- confirmed: p1792686555214239 (rniemeyer 10-22 12:29, "Branches from our current state:")
- confirmed: p1792677374913019 (elijah 10-22 09:56; the "very clear dependency on Fact Store" quote is Viktor Gustafsson's Slack text, pasted by Elijah)
- confirmed: p1793024455647619 (slacroix 10-26 10:20, "make the reader hit db directly and not grpc")
- confirmed: p1793137548967119 (jbush 10-27 17:45, "creating rules and making sure that we have local copies of the data")
- confirmed: p1793724577500209 (rniemeyer 11-03 11:49, "policy evaluation - just run 24 hours instead of eventing initiating schedule")
- confirmed with note: p1793897038170679 (jbush 11-05 11:43). Real text: "Sounds like ~tentant~ estate id is a no go from architecture". The word "tentant" is struck through. The earlier "type was a maybe" claim is NOT in this message; it comes from Ryan's 11-03 notes ("estate, type in the identity (wait on architecture meeting on Tuesday)").
- confirmed with correction: p1794249968407869 (etotte 11-09 13:46). Real text: "Think I've drilled down the `Initiative.InScope` mystery into PM's disagreeing and need to talk to each other." Quote in 2-slack.md is accurate but trimmed. Thread now resolves this, see below.
- confirmed with correction: p1794251765871769 (slacroix 11-09 14:16). The author is Shawn Lacroix (slacroix), not Elijah. The "Seems to be doing what the policy engine's job is?" line is his. The "Aurora is the other team" idea is a different message by Elijah: https://planview.slack.com/archives/C0BLM0R93QW/p1794251121069569 (11-09 14:05).

### #2030-policy-engine-pm (C0C7Y8S25J8)
- confirmed: p1791906718807919 (Bhavin 10-13 11:51; real text "30min weekly call PM-Dev on ongoing work and Q&A ..", Wednesdays proposed; 4 thumbs up)
- confirmed: p1792161409966769 (Bhavin 10-16 10:36, "all set with the proposed design for policy management")
- confirmed: p1792601770379909 (Bhavin 10-21 12:56, "2 Hardcoded policies for the slice 1", POL1 Initiative with no outcome, POL2 Outcome with no initiatives)
- confirmed: p1793202062471419 (Bhavin 10-28 11:41, "In Slice 1 we have following Policies checks:")
- confirmed with correction: p1793804934091849 (elijah 11-04 10:08). Real text: "yes, this is the first time we have shown the fact store to any other team". The "(Arrow, Enrichment)" detail in 2-slack.md is NOT in this message and has no thread. Unverified; drop it or find its source.
- confirmed: p1793809954928479 (elijah 11-04 11:32, "we've been tasked (starting today) to help knowledge transfer agileplace information to the tean in the CIC who is taking over")
- confirmed: p1794239941709539 (etotte 11-09 10:59, "Is this a user or system determined field?"; thread 6 replies, read below)

### #2030-policy-engine-ux (C0C78QDKFL4)
- confirmed: p1792611228614039 (Kaitlin Noonan 10-21 15:33, "I've created the focused section for slice 1")

### #p1-pd-pm-all (C0C5TTCDJJX)
- confirmed: p1793367542011789 (rniemeyer 10-30 09:39; real text "Our team (KITT) is building the fact (mutation) store and policy functionality.")
- confirmed: p1793376996179159 (chris.hennig 10-30 12:16, "only show someone an insight if they have access to all the entities that are tagged on it")
- confirmed: p1793730271396049 (Chris Mobley 11-03 13:24, "skeleton" application, Nov 4-13)
- confirmed: p1794233664251289 (chris.hennig 11-09 09:14, "comparing embeddings of the outcomes and initiatives"; video is by Nikita)
- confirmed: p1794235512303379 (Daniel Rubinstein 11-09 09:45, "I think the intent was to use Enrichment instead of Fact Reader")

### #scotty-ai-orchestration (C0C48SC94Q1)
- confirmed: p1792684761448089 (slackbot 10-22 11:59, "made this channel *public*")

### Not found / mismatch
- No link was "not found". No link had a mismatch in the message ID or channel.
- Two attribution/detail corrections are listed above (Shawn vs Elijah on 11-09; "Arrow, Enrichment" not in the 11-04 message).
- Also found: 2-slack.md says the 10-28 dispute (Elijah says 3 and 4 were never Slice 1, Bhavin says stretch) belongs with the 10-28 post. It is in the channel, not the thread. Messages: https://planview.slack.com/archives/C0C7Y8S25J8/p1793212077650439 (elijah 14:27 "when did Slice 1 extend past the first 2 policies listed above? I don't remember 3 or 4 being part of the story"), https://planview.slack.com/archives/C0C7Y8S25J8/p1793213160720289 (elijah 14:46 "Are 3 & 4 more stretch goals, if we have bandwidth and that data is available?"), https://planview.slack.com/archives/C0C7Y8S25J8/p1793213506432399 (Bhavin 14:51 "You are right 3 and 4 was not in slice 1 / I have added them after UI walkthrough meeting / To have the policy evaluation table generic regardless of policy types"), https://planview.slack.com/archives/C0C7Y8S25J8/p1793213808658059 (Bhavin 14:56 "But first comes 1&2 !").
- Also found: in the same Slice 1 post, the JSON for policy 3 reuses the id "POL-002" (same as policy 2), and policy 4 is "POL-003". Quoted from p1793202062471419.

## Thread additions

### #team-kitt
- #fact store naming (p1792682502387729): no replies. Nothing added.
- Branches (p1792686555214239): no replies. Reactions only (great, celebrate). The post also links RUNNING.md ("instructions here that would help Claude get it up and running") in repo policy-playground branch factstore-sdk. https://github.com/ps-p0/policy-playground/blob/factstore-sdk/RUNNING.md
- Aurora dependency (p1792677374913019): no replies. Elijah adds: "Maybe some of us can sync after the PI Weekly Demo to discuss that".
- Backend to-dos (p1793024455647619): no replies. Also lists: "switching to more EF like writer?", extra metadata (createdOn, createdBy, updatedOn?, updatedBy?), "what do we actually need on slice 1 entities", and "maybe we can get eric/darrren etc a piece or some commits so they have their name on some".
- Policy Engine duties (p1793137548967119): no replies. Josh Bush adds: "Also, creating schedules for running them." 1 thumbs up.
- Ryan's notes (p1793724577500209): no replies. Notes also say: "estate, type in the identity (wait on architecture meeting on Tuesday)"; "remove listasync, historyasync, minVersion vs. snapshotId"; "outbox implementation - try to match closer to new ADR?".
- Estate id (p1793897038170679): no replies. Josh: "On a call with Mobs, be right there." 1 thumbs up.
- InScope / policy schema (p1794249968407869, etotte 11-09). 5 replies, all about policy retention, not InScope:
  - jbush 15:21: "On this, any idea what our retention period of policies should be?" https://planview.slack.com/archives/C0BLM0R93QW/p1794255709658249
  - etotte 15:27: "Nothing found in ADR/Crystalline/Code around retention period. TBD!" https://planview.slack.com/archives/C0BLM0R93QW/p1794256042941709
  - jbush 15:28: "Maybe first pass we just get it going and then circle back with a delete worker" https://planview.slack.com/archives/C0BLM0R93QW/p1794256085458829
  - jbush 15:28: "Retention could be a customer value, something config'd" https://planview.slack.com/archives/C0BLM0R93QW/p1794256110308789
  - Also in the parent: Eric will leave the InScope question with Erik Peterson and, if still open at the PM meeting, "relay that ontology mapping hasnt heard of it". 4 thumbs up.
- Insight Engine demo question (p1794251765871769, slacroix 11-09 14:16). 6 replies:
  - rniemeyer 14:20: "I do believe that they know the policy engine will be involved in the real version." (Insight team wanted events when policy violations are written.) https://planview.slack.com/archives/C0BLM0R93QW/p1794252007881419
  - slacroix 14:20: "it is all fake data for now but that does sound like we wont be going to Chris's team for our data?" https://planview.slack.com/archives/C0BLM0R93QW/p1794252028210969
  - rniemeyer: "I do like their header saying it is fake data" https://planview.slack.com/archives/C0BLM0R93QW/p1794252047804689
- New: Aurora/Initiative-outcome data (elijah 11-09 14:05, p1794251121069569). 3 replies:
  - Elijah: "I'm wondering if the other team is Aurora (Viktor in Sweden) who took over Outcome management ... He has been open to using our Fact Store" https://planview.slack.com/archives/C0BLM0R93QW/p1794251121069569
  - etotte 14:09: found the HLD Enrichment and Data Stream Server 2030 Architecture page. https://planview.slack.com/archives/C0BLM0R93QW/p1794251374692979
  - slacroix 14:09: "To get both rules it feels like we need initiatives, the links, and outcomes" https://planview.slack.com/archives/C0BLM0R93QW/p1794251399595029
  - etotte 14:11: "my link says 'Resolving Outcome -> Initiative links (the caller supplies initiative ids, or a filter).' is a Non-goal." https://planview.slack.com/archives/C0BLM0R93QW/p1794251472935489
- Scotty token budget (etotte 10-27 18:42, now found): https://planview.slack.com/archives/C0BLM0R93QW/p1793140963617239 . Text: "fyi - Scotty does factor into our monthly token budget." 3 replies: Elijah thought Scotty would get its own account and be hosted (10-28 08:54); Eric: "its just a repo. spin up a docker container with all the Archon wizardry" (09:03); Elijah: "it's all local right now? I guess I could ping that channel and ask" (09:06). Links: https://planview.slack.com/archives/C0BLM0R93QW/p1793192096890679 , .../p1793192591931019 , .../p1793192761629999

### #2030-policy-engine-pm
- Weekly call (p1791906718807919): no replies; 4 thumbs up. Bhavin: thumbs up for OK, thumbs down for not OK.
- Policy management design (p1792161409966769): no replies. Bhavin: he or Wendy will send an invite for next week to walk through the flow.
- Slice 1 hardcoded policies (p1792601770379909): no replies. Bhavin: "We have to check both objects other way round, so two policies for two objects."
- Slice 1 four checks (p1793202062471419): no thread replies. Discussion is in channel (see Confirmed section, 10-28). Decision: policies 3 and 4 were added after the UI walkthrough "To have the policy evaluation table generic regardless of policy types"; Bhavin: "first comes 1&2".
- First fact store demo (p1793804934091849): no replies.
- AgilePlace transfer (p1793809954928479): no replies.
- InScope thread (p1794239941709539, etotte 11-09). 6 replies, decision reached:
  - Bhavin 11:22: policy checks only initiatives marked "In Scope"; says "In Scope" is defined at initiative level. Links Confluence page S1-C Evaluate Initiative vs Policy. https://planview.slack.com/archives/C0C7Y8S25J8/p1794241342090499
  - Bhavin 12:31: "this 'in scope' flag or field is managed at initiative level in estate level products and it is managed there." https://planview.slack.com/archives/C0C7Y8S25J8/p1794245460114759
  - etotte 13:03: in scope will be a mapping from the estate product; Nebula (ontology-mapping) will map it and give us the value to filter on. https://planview.slack.com/archives/C0C7Y8S25J8/p1794247413989739
  - Bhavin 13:26: "Correct!" https://planview.slack.com/archives/C0C7Y8S25J8/p1794248779143449

### #2030-policy-engine-ux
- Slice 1 Figma (p1792611228614039): 2 replies, thanks only (rbaumgardner 15:41 https://planview.slack.com/archives/C0C78QDKFL4/p1792611688113119 ; elijah 16:42 https://planview.slack.com/archives/C0C78QDKFL4/p1792615361944599). No decisions.

### #p1-pd-pm-all
- KITT intro (p1793367542011789): 4 replies, logistics only (tbarnes asked for the link, Ryan posted a Teams link). Parent adds: "We ran a spike in our own repo and now have branches in the Planview.* repos. We're pushing hard to get something end to end (UI -> API -> backend)".
- Nebula auth demo (p1793376996179159): 15 replies. Key points:
  - chris.hennig 10-30 12:17: asks Enrichment-side leads to join a call; asks for Data Fabric help. https://planview.slack.com/archives/C0C5TTCDJJX/p1793377045265519
  - Daniel Rubinstein 11-03 06:23: asks how the demo fits "the direction to manage platform entities, including insights, through the Fact Store" and wants platform ACLs materialized into Data Fabric via Nima. https://planview.slack.com/archives/C0C5TTCDJJX/p1793705008893579
  - chris.hennig 11-03 11:50: plan for insights: "Insights will be stored in the fact store. Each insight will contain a list of the entities that were used to generate the insight"; ontology layer router provides the query; the enrichment component runs it and filters by access using Data Fabric (maybe through Nima). https://planview.slack.com/archives/C0C5TTCDJJX/p1793724657715679
  - Daniel 11-03 11:59: "Nima designed to operate over Big data, so it can actually answer batch query of 10K checks in about 35ms" https://planview.slack.com/archives/C0C5TTCDJJX/p1793725156348729
  - Call set for 11-04 (Chris: "I just sent an invite for us to connect tomorrow"). No final decision recorded in the thread.
- Skeleton app (p1793730271396049): 8 replies. Decision content is in the parent: 1-2 people per team Nov 4-13; goals include "Surface API contracts and inter-capability dependencies" and each team running the app locally. Replies:
  - dneiner 11-03 14:21: UI "set to auto-deploy to dev on merge". https://planview.slack.com/archives/C0C5TTCDJJX/p1793733712373009
  - dneiner 11-04 10:03: deploy was broken 10-27 "right when you guys merged your first PR", fixed that day. https://planview.slack.com/archives/C0C5TTCDJJX/p1793804636198869
  - tbarnes 11-04 10:20: "Could we add the capability on the document that each team is responsible for?" https://planview.slack.com/archives/C0C5TTCDJJX/p1793805609332289
- Insight Engine demo (p1794233664251289): 7 replies.
  - Paul J 09:47 asked whether to suggest a new Outcome or look for an existing one first. https://planview.slack.com/archives/C0C5TTCDJJX/p1794235638467929
  - chris.hennig 10:06: "we've been focusing on the case where the outcomes are already defined and we're just trying to map an initiative (or set of initiatives) to an outcome." https://planview.slack.com/archives/C0C5TTCDJJX/p1794236776420969
  - erikp (Erik Peterson) 13:13: slice list of insight types: Candidate initiative, Candidate outcome, Missing outcome, Missing outcomes (link several initiatives), Candidates in bulk. https://planview.slack.com/archives/C0C5TTCDJJX/p1794248022013059
  - Paul J 13:19: "that all makes sense and works for me." https://planview.slack.com/archives/C0C5TTCDJJX/p1794248369699989
- Enrichment vs Fact Reader (p1794235512303379): 2 replies.
  - chris.hennig 11-09 10:00: "the insight engine will be using enrichment to fetch the initiatives (indirectly through the ontology router), and the fact writer/reader to write/read the insights themselves" https://planview.slack.com/archives/C0C5TTCDJJX/p1794236435414859
  - Chaitanya 11-10 01:27: asks whether initiatives and suggested outcomes will be written to the fact store and read via /v1/entities/initiatives. Unanswered in the window. https://planview.slack.com/archives/C0C5TTCDJJX/p1794292044434399

### #scotty-ai-orchestration
- Public notice (p1792684761448089): no replies.
- New: Jordi (jordi.boehme) posted a video "Scotty 01-HD 1080p.mov" 10-27 06:50, no text, with reactions (+1 x4, yeah, star-trek, clap, rocket). https://planview.slack.com/archives/C0C48SC94Q1/p1793098216283859 . The channel has no other discussion in the window; the rest are join notices (andre.richardson joined 10-22 12:04; elijah 12:03; rniemeyer 12:23; etotte 10-27 15:02; slacroix 10-26).

### #2030-policy-engine-arch
- Read again with oldest 2026-10-11 and latest 2026-11-10: empty, no error.

## Message-level links for the 3 channel-only bullets
- #2030-policy-engine-ux, Elijah 10-19 09:28 "would it be possible to share the figma comps in advance": https://planview.slack.com/archives/C0C78QDKFL4/p1792416511009979 . Related: Wendy Willard 09:38 gave the Policy Mgmt page https://planview.slack.com/archives/C0C78QDKFL4/p1792417132293629 ; Elijah 10-22 10:08 "this POC is from before our meeting yesterday. we will update it baesd on our conversations yesterday" https://planview.slack.com/archives/C0C78QDKFL4/p1792678112012259 (note: 2-slack.md said Wednesday meeting and update after it; the real message says the meeting was "yesterday", 10-21).
- #p1-kitt-cat-key, andre.richardson 10-14 09:03 "Half day for flight to Chicago. Returning 10/21": https://planview.slack.com/archives/C0BUDV9H4R5/p1791982989863049
- #team-kitt, etotte 10-27 18:42 Scotty token budget: https://planview.slack.com/archives/C0BLM0R93QW/p1793140963617239

## Still not reachable
- Nothing failed with an error. Gaps that remain:
  - "(Arrow, Enrichment)" label on the 11-04 first-demo bullet: not in the message or thread I fetched. Source unknown.
  - Whether the 4-policy Slice 1 id clash (POL-002 used twice) was corrected later: not checked.
  - Not opened: the Teams meeting link, the Figma files, the Confluence pages, the Claude artifacts, the Insight Engine and Nebula videos (Slack returns file metadata only).
  - Not checked: Slack messages by Josh Bush or Darren Martin in other channels, DMs, Glean.
