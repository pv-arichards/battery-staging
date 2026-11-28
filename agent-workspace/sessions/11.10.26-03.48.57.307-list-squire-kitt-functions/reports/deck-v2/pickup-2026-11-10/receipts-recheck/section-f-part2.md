Blocking: 0 still there, 2 gone, 0 changed but not fixed, 0 cannot tell. Non-blocking: 3 still there, 6 gone, 0 changed but not fixed, 0 cannot tell. New: 5.

# Recheck of check-kitt-deck-v2-section-f-part2-r3-2026-11-10.md against the deck today

Checker: Sonnet, read-only. Receipt read in full (every line). Deck file: /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/deck-v2/kitt-catch-up-slides.html

## How the receipt's section names match today's slide ids
The receipt's names f5a, f5b, f6a, f6b, f7, f8a, f8b come from parts/section_f.py (the SPLITS table). I matched each to the deck by the slide title, which is word for word the same:

| Receipt name | Slide id today | Title in the deck today |
|---|---|---|
| f5a | s2-16 | What was shown or announced in #p1-pd-pm-all? |
| f5b | s2-17 | What was said on 2026-11-09 about initiatives, the Insight Engine and InScope? |
| f6a | s2-18 | What did the 10-13 to 10-28 chats and requests say? |
| f6b | s2-19 | What do the Slack task, the 11-09 chat and the calendar show? |
| f7 | s2-20 | Which chat channels had no work discussion in this window? |
| f8a | s2-21 | What proposed code changes touched the fact store? |
| f8b | s2-22 | What proposed code changes touched the policy screens, and how much else happened? |

Pictures opened (2056x1329 folder): 46-s2-16, 47-s2-17, 48-s2-18, 49-s2-19, 50-s2-20, 51-s2-21, 52-s2-22. The file pickup-2026-11-10/pictures/facts.json says only s2-17 (305 px hidden), s2-19 (89 px hidden) and s2-21 (248 px hidden) need the right-hand panel scrolled; the other four do not. The pictures show a "Scroll for more words and sources" bar on those three. That is the panel's design, not text running off the slide.

## BLOCKING items

### B1. f5a (s2-16): point 1 says access "is checked" where the source says it is a plan
- Receipt item, quoted: `f5a point 1 text: "At a Nebula team demo, Chris Hennig described how access is checked before showing insights: a system token, insights tagged with the entities they came from, and an insight shown only if the user can access all of them."` Receipt verdict: `ADDED MEANING, hedge dropped (BLOCKING)`.
- Deck words today (s2-16, point 1): "At a Nebula team demo, Chris Hennig described the plan for checking access before showing insights: a system token, insights tagged with the entities they came from, and an insight shown only if the user can access all of them. (summary)"
- Source words that settle it (reports/sections/2-slack.md, #p1-pd-pm-all): "Nebula team demo on authorization checks for insights; plan is a system token, tag insights with source entities, show only if user can access all."
- Verdict: **GONE**. The slide now says "the plan for checking access", which matches "plan is".

### B2. f6a (s2-18): does not fit above the footer
- Receipt item, quoted: `f6a fit at 2056x1329` / `FAILS the brief's fit rule (BLOCKING)` / `FAIL f6a: too much for one slide at 2056x1329: 29px past the footer, 0px past the right edge`.
- Judged from the picture 48-s2-18.png as told (layout is now a fixed slide with a right-hand panel). I see: the four cards end at about y=1080 (tallest card, "A missing capability (Teams chat, 2026-10-28)"), the right-hand panel ends at about y=1085, and the footer line ("Part 2 · Last 30 days ..." and "48 / 78") sits at about y=1135 (all in the 1293-pixel-tall display of the picture). No text runs past the bottom, no cut-off words, nothing hidden in the panel (facts.json: needs_scroll False, hidden_px 0). The right edge is clean.
- Verdict: **GONE** (by the picture; I did not run check_part.py, as told).

## NON-BLOCKING items

### N1. f5b (s2-17): first label dropped "I think" (receipt R2-N3, listed again in Check 1)
- Receipt item, quoted: `f5b first point label (see R2-N3)` / `label "Daniel Rubinstein: the intent was Enrichment instead of Fact Reader"; text keeps "I think the intent was to use Enrichment instead of Fact Reader"`. Fix asked: `Label: "Daniel Rubinstein thinks the intent was Enrichment instead of Fact Reader"`.
- Deck words today (s2-17, label): "2026-11-09 · Daniel Rubinstein thinks the intent was Enrichment instead of Fact Reader"; text: "Daniel Rubinstein wrote "I think the intent was to use Enrichment instead of Fact Reader". Chris Hennig replied that the Insight Engine will use Enrichment to fetch the initiatives, and the fact writer and reader to write and read the insights themselves. (summary)"
- Source (2-slack-gaps.md): "confirmed: p1794235512303379 (Daniel Rubinstein 11-09 09:45, "I think the intent was to use Enrichment instead of Fact Reader")".
- Verdict: **GONE** (label now has "thinks", exactly the receipt's suggested wording).

### N2. f5b (s2-17): quote with no plain line (receipt R2-N9)
- Receipt item, quoted: `f5b Seems to be doing what the policy engine's job is? still has no plain line`. Fix asked: `"In everyday words: Shawn asked whether the demo is already doing the policy engine's job. (summary)"`.
- Deck words today (s2-17): "In everyday words: Shawn asked whether the demo is already doing the Policy Engine's job. (summary)" directly after the quote "Seems to be doing what the policy engine's job is?" and "Shawn Lacroix, 2026-11-09".
- Source (2-slack-gaps.md): "The author is Shawn Lacroix (slacroix), not Elijah. The "Seems to be doing what the policy engine's job is?" line is his."
- Verdict: **GONE**.

### N3. f5a (s2-16): title says "other teams"
- Receipt item, quoted: `f5a title: "What did other teams show or announce in #p1-pd-pm-all?"` Fix: `"What was shown or announced in #p1-pd-pm-all?"`.
- Deck words today (s2-16, title): "What was shown or announced in #p1-pd-pm-all?"
- Verdict: **GONE**. (Point 2 still says "a small cross-team group"; the source note says the same words, "Chris Mobley announced a small cross-team group (Nov 4-13)", so that is not the receipt's complaint.)

### N4. f5a (s2-16): style `numbered-process` for three unrelated dated items
- Receipt item, quoted: `f5a style numbered-process for three unrelated dated items`; context `How they connect is not stated in the sources.` Fix: use `vertical-timeline`.
- Deck today: the section tag is `<section id="s2-16" class="slide numbered-process content">`; the context still reads "These three items are from the #p1-pd-pm-all channel, dated 2026-10-30 to 2026-11-09. How they connect is not stated in the sources. (summary)"; the cards are headed "1", "2", "3" (picture 46-s2-16.png). The build code (section_f.py, the style line in the split step) still picks `numbered-process` for 3 points.
- Verdict: **STILL THERE**. Fix: use a timeline style, or leave it and drop the 1-2-3 numbers (dates are already in each label).

### N5. f8a (s2-21): DynamoDB term next to the point text
- Receipt item, quoted: `f8a term DynamoDB: "a candidate storage service for the metadata store (the page's own wording)" next to point text "the DynamoDB metadata store"`. Fix: `"named as a candidate in the design page; the change description says the metadata store is on DynamoDB"`.
- Deck words today (s2-21): term "DynamoDB — named as a candidate on the design page; the change description says the metadata store is on DynamoDB"; point text "... per-tenant id blocks and the DynamoDB metadata store."
- Sources: 5-docs.md "Technology not chosen yet (DynamoDB, S3, ElastiCache named as candidates)"; 4-github.md "the metadata store on DynamoDB".
- Verdict: **GONE**.

### N6. f6b (s2-19): term "Daniel: an architect, per the Teams notes"
- Receipt item, quoted: `f6b term "Daniel: an architect, per the Teams notes"` / `Link between facts not stated`. Fix: `"Daniel: an architect in the 11-04 meeting notes; the 11-09 chat does not say which Daniel"`.
- Deck words today (s2-19): term "Daniel — an architect in the 11-04 notes; which Daniel here is not stated"; card text "In the same chat, Elijah offered to make another meeting with Daniel this week. This was proposed in the chat, not agreed. (summary)"
- Sources: 3-teams.md "enrichment team to talk to Daniel (architect)" (11-04 notes) and "would it be helpful for me to make another meeting with Daniel this week?" (11-09 chat); neither says they are the same person.
- Verdict: **GONE**.

### N7. f5a/f5b (s2-16, s2-17): term "PM: product manager" unverified
- Receipt item, quoted: `f5a, f5b term "PM: product manager"` / `Unverified expansion`. Fix: `("PM", "Not stated in the sources; Bhavin Patel is the team's product manager")`.
- Deck words today: s2-16 Not-stated line: "insight, entities, tagged, skeleton application, end-to-end, embeddings, PM, system token — Not stated in the sources". s2-17 Not-stated line: "insight, mapping, flag, field, retention, InScope, PM, estate-level products — Not stated in the sources".
- Verdict: **GONE** (no expansion is claimed any more; "PM" is listed as not stated). The receipt's extra "Bhavin Patel is the team's product manager" is not on the slides; that is an optional addition, not a wrong claim.

### N8. f8b (s2-22): "commits" has no term
- Receipt item, quoted: `f8b: "commits"` / `Missing term (non-blocking)`. Fix: `Add ("commits", "Not stated in the sources") to the f8b Not stated line.`
- Deck words today (s2-22): card label "Commits on each default branch"; text "In the window: Capabilities 43 (1 by pv-slacroix), Framework 83 (1 by pv-slacroix), and 4 touching projects/PI in dovetail ...". Not-stated line: "merged, created, open, API, UI, data model, scaffolding, feat(PI), default branch, projects/PI, Outcome Tracking, grid, toolbar, filter — Not stated in the sources". No "commits" in any term.
- Verdict: **STILL THERE**.

### N9. f6a, f6b (s2-18, s2-19): "Teams" has no term
- Receipt item, quoted: `f6a, f6b: "Teams" (as in "Teams chat") and "Slack"` / `Missing term (non-blocking)`. Fix: `Add ("Teams", "Not stated in the sources").`
- Deck words today: s2-18 card labels "KITT Chat (Teams, 2026-10-26)", "A missing capability (Teams chat, 2026-10-28)", "No weekly grooming meeting yet (Teams chat, 2026-10-28)"; its words list has KITT, #2030-policy-engine-pm ("private Slack chat channels"), Confluence, PM-Dev call, capability and "architecture, low-level designs, contracts, grooming, transcript — Not stated in the sources". s2-19 labels "Someone to dig into policy (KITT Chat, 2026-11-09)" and the text "Elijah Manor, Teams chat, 2026-11-09"; its words list has no Teams term either.
- Verdict: **STILL THERE** for "Teams" (on both slides). "Slack" is covered by the "#2030-policy-engine-pm — private Slack chat channels" term, as the receipt itself said for the channel term.

## Items the receipt marked FIXED: quick check they are still fixed (not counted above)
- R2-B1 (f7 video): s2-20 context "one held no topic discussion, only join notices, its being made public and one video post with no text" and the #scotty-ai-orchestration card "on 2026-10-27 Jordi posted a video, no text, with reactions." Still fixed.
- R2-N1 (f7 title): "Which chat channels had no work discussion in this window?" Still fixed.
- R2-N2 (Insight Engine term): wording changed from the receipt's quote; now "Nebula — Nebula is a team: Insight Engine, Ontology Mapping" (see NEW-5).
- R2-N4 (retention): in the s2-17 Not-stated line. Still fixed.
- R2-N5 (grooming): s2-18 "Bhavin held off on setting up a weekly grooming meeting for now and said let's keep the weekly team meeting on the schedule." Source (3-teams.md): "I will hold off on setting up the weekly grooming meeting for now, but let's keep the weekly team meeting on the schedule." Still fixed.
- R2-N6 (calendar dates): s2-19 "the calendar entries named here are dated from 2026-10-14 to 2026-11-06" and "LearnKit sessions (10-16, 10-23, 10-30, 11-06)". Still fixed.
- R2-N7 (f8a terms): fact store, Policy Engine terms present; "merged, primary keys, hardcoded, ..." and "storage engine" under Not stated. Still fixed.
- R2-N8 (bandwidth plain line): s2-19 "In everyday words: Elijah said that if someone has spare time ("bandwidth"), having them dig into policy work would probably make Bhavin happy. (summary)". Still fixed.
- R2-N10 (PM-Dev call): the term now reads "a weekly 30-minute call that Bhavin Patel asked for, "on ongoing work and Q&A" (research note, section 2 (Slack))"; "PM" is not expanded. Still fixed.
- R2-N11 (Outcome Tracking): s2-22 "listed on the page under Outcome Tracking." Source page: "#10443, #10499, #10513, #10533, #10535 (Outcome Tracking)." Still fixed.
- R1-21 (architecture) and R1-23/R1-24: "architecture" is in the s2-18 Not-stated line; "storage engine" and "merged" are Not stated on s2-21/s2-22. Still fixed.

## NEW problems noticed on these same slides
- NEW-1 (s2-19, s2-20, s2-22, Sources lists): three source links are file paths on this computer, for example "file:///Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/sections/3-teams.md" (labelled "Teams and calendar notes (calendar-only meetings)"), the "2-slack.md" link on s2-20 and the "4-github.md" link on s2-22. A reader on another computer cannot open these (inferred). Fix: say in the label that it is a local research note, or point to the page sections instead.
- NEW-2 (s2-17, first card, Chris Hennig's reply): the deck says "Chris Hennig replied that the Insight Engine will use Enrichment to fetch the initiatives". The source quote (2-slack-gaps.md) is "the insight engine will be using enrichment to fetch the initiatives (indirectly through the ontology router), and the fact writer/reader to write/read the insights themselves". The words "(indirectly through the ontology router)" are dropped. Small change in meaning (it is not a direct fetch); the receipt had noted this as SAME. Fix: add "(indirectly, through the ontology router)" and put "ontology router" in the Not-stated line.
- NEW-3 (picture 46-s2-16.png, s2-16): the big numbers "1", "2", "3" sit half over the top edge of each card, partly outside the card. May be intended style; I cannot tell from the pictures.
- NEW-4 (pictures 51-s2-21.png and 50-s2-20.png): empty space. On s2-21 the three cards end at about y=865 of the 1293-pixel display while the panel runs to about y=1085, so about a fifth of the slide is blank. On s2-20 the cards end near y=990. On s2-19 (49-s2-19.png) the opposite: the second card ("Someone to dig into policy") ends at about y=1108, lower than the panel (about y=1085) and only about 25 px above the footer text (about y=1135). Nothing is cut off, but it is tight.
- NEW-5 (s2-16 and s2-17, term "Nebula, Insight Engine"): the deck says "Nebula is a team: Insight Engine, Ontology Mapping". The receipt's fixed wording (R2-N2) was "one of Nebula's areas on the Nebula plan page; nothing more stated". Sources: 5-docs.md "Nebula (Insight Engine, Ontology Mapping) depends on KITT"; 2-slack.md "Nebula team demo". "Is a team" is backed by the Slack note; the colon list does not say how Insight Engine and Ontology Mapping relate to Nebula (inferred: "areas" is the most that the page supports). Fix: "Nebula is a team; the Nebula plan page lists Insight Engine and Ontology Mapping under it".

## Not done
- Did not run check_part.py, build.py or any test (told not to); fit was judged from the pictures only. Pictures are one capture; I did not re-render the deck.
- Did not open the live Slack, Teams or GitHub links (no web requests). Source quotes come from the research notes in reports/sections/ and the catch-up page kitt-catch-up.html.
- Did not re-check the sentences the receipt already marked SAME, beyond the ones quoted above; did not re-check slide trace rows or the parts/ trace files.
- Did not check whether "#p1-pd-pm-all" and the other channels are described correctly as "private Slack chat channels" beyond reading 2-slack.md headings (it lists #p1-pd-pm-all as private); the receipt did not raise it.
