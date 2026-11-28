# Check (round 3, last): KITT deck v2, section f, part 2 (slides f5a, f5b, f6a, f6b, f7, f8a, f8b)

Checker: Sonnet, medium effort, 2026-11-10. Read-only except this file. Round 3, second half.
Scope: only f5a, f5b, f6a, f6b, f7, f8a, f8b. Check 2 ("nothing dropped") skipped as told. "merged" is deliberately "Not stated in the sources" deck-wide, so it is not raised.
Read in full: CHECKER_BRIEF.md, BRIEF.md, the round 2 receipt (check-kitt-deck-v2-section-f-part2-r2-2026-11-10.md), the section 6 text of kitt-catch-up.html, 2-slack.md, 2-slack-gaps.md, 4-github.md, 4-github-gaps.md; 3-teams.md lines 45-75 and 3-teams-gaps.md lines 1-75 and the grep hits for Daniel, grooming, LearnKit, Governance Quick Sync; 5-docs.md by search for the term lines the slides use (Nebula, Enrichment, Policy Engine, Fact Store, tenant, metadata store). The slides were printed from section_f.py as built (SLIDES after the part-2 split), not read from the source text.
Scripted: all 140 trace rows for these seven slides: every backticked source phrase is found word for word in the file the row names (0 not found). Links: every point link is in that slide's `sources` and no source is unused (all seven). Titles end `?`, openings end `(summary)`, 3+ points on all seven.
Result: FAIL (2 blocking, both new this round; all round 2 blocking items are fixed).

## Round 2 items: fixed / partly / not fixed

| # | Round 2 item | Status | Exact quote now (slide) | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|---|
| R2-B1 | f7 context: "only join notices and its being made public" (blocking) | FIXED | `one held no topic discussion, only join notices, its being made public and one video post with no text` | Source 2-slack-gaps.md: `Jordi (jordi.boehme) posted a video "Scotty 01-HD 1080p.mov" 10-27 06:50, no text`. Video now in the context and in the #scotty point with its own link. | None |
| R2-N1 | f7 title stronger than the points | FIXED | `Which chat channels had no work discussion in this window?` | Matches page wording `no work topics` / `no topic discussion`. | None |
| R2-N2 | Insight Engine term cited the org page | FIXED | `one of Nebula's areas on the Nebula plan page; nothing more stated` | Source 5-docs.md: `Nebula (Insight Engine, Ontology Mapping) depends on KITT ... [Nebula plan]`. | None |
| R2-N3 | f5b first label stated the hedge flatly | PARTLY | label `Daniel Rubinstein: the intent was Enrichment instead of Fact Reader`; text keeps `"I think the intent was to use Enrichment instead of Fact Reader"` | Speaker is now named (what round 2 asked for) and the text keeps the hedge, but the label still drops "I think". | Label: "Daniel Rubinstein thinks the intent was Enrichment instead of Fact Reader". Non-blocking |
| R2-N4 | f5b "retention" unexplained | FIXED | f5b terms: `insight, entities, tagged, mapping, flag, field, retention, ontology router, estate-level products` / `Not stated in the sources` | Added. | None |
| R2-N5 | f6a grooming "kept" stated as done | FIXED | `Bhavin held off on setting up a weekly grooming meeting for now and said let's keep the weekly team meeting on the schedule.` | Source: `let's keep the weekly team meeting on the schedule`. | None |
| R2-N6 | f6b calendar range computed by writer, LearnKit dates missing | FIXED | `the calendar entries named here are dated from 2026-10-14 to 2026-11-06` and `LearnKit sessions (10-16, 10-23, 10-30, 11-06)` | Dates now on the slide; wording says "named here". | None |
| R2-N7 | f8a missing terms (fact store, Policy Engine, storage engine, primary keys, hardcoded) | FIXED | f8a terms: `('fact store', 'the one write-and-record system for platform data')`, `('Policy Engine', 'if-then checks on portfolio data with an explained result')`, `merged, storage engine, primary keys, hardcoded, approved, ...` Not stated | Meanings match 5-docs.md (`Fact Store: the one write-and-record system for platform data`; `Policy Engine: if-then checks on portfolio data with an explained result`). | None |
| R2-N8 | f6b Daniel and bandwidth unexplained | FIXED | term `('Daniel', 'an architect, per the Teams notes')`; plain `In everyday words: Elijah said that if someone has spare time ("bandwidth"), having them dig into policy work would probably make Bhavin happy.` | Source 3-teams.md: `talk to Daniel (architect)`. | None (but see N5) |
| R2-N9 | quotes with technical words and no plain line (f5b, f6a, f6b) | PARTLY | f6b plain line added; f6a weekly-call quote no longer shown; f5b `Seems to be doing what the policy engine's job is?` still has no plain line | f5b is the one left. "Policy engine" does have a term on f5b. | Add `plain`: "In everyday words: Shawn asked whether the demo is already doing the policy engine's job. (summary)". Non-blocking |
| R2-N10 | f6a "PM-Dev call" meaning of PM unverified | FIXED | f6a terms: `PM-Dev call, bandwidth, architecture, low-level designs, contracts, capability, grooming, transcript` / `Not stated in the sources` | No invented expansion. | None |
| R2-N11 | f8b "all about Outcome Tracking" | FIXED | `listed on the page under Outcome Tracking` | Page: `#10443, #10499, #10513, #10533, #10535 (Outcome Tracking).` | None |
| R1-21 | f6a "architecture" term | FIXED | in the f6a Not stated line above | Added. | None |
| R1-23 | f8a fact store / storage engine terms | FIXED | see R2-N7 | | None |
| R1-24 | "merged" invented meaning | FIXED | f8a and f8b: `merged, ...` / `Not stated in the sources` | Matches the deck-wide choice. | None |

Round 2 count: 1 blocking, fixed. 11 non-blocking items: 9 fixed, 2 partly (R2-N3, R2-N9). Round 1 leftovers (3): all fixed.

## Check 1: every sentence against its source (round 3 findings)

Every sentence on the seven slides was re-read against the page, 2-slack(+gaps), 3-teams(+gaps), 4-github(+gaps). All sentences not listed below: SAME meaning. Findings:

| Item | Verdict | Exact quote (source) | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| f5a point 1 text: "At a Nebula team demo, Chris Hennig described how access is checked before showing insights: a system token, insights tagged with the entities they came from, and an insight shown only if the user can access all of them." | ADDED MEANING, hedge dropped (BLOCKING) | `Nebula team demo on authorization checks for insights; plan is a system token, tag insights with source entities, show only if user can access all.` (2-slack.md, #p1-pd-pm-all). Gaps: `Insights will be stored in the fact store. Each insight will contain a list of the entities...` (a 11-03 reply, a plan) | The source calls it a "plan"; the slide says how access "is checked" and lists the parts as if built. The words "system token" are in the note's summary, not in Chris's quoted words. | "Chris Hennig described the plan for checking access before showing insights: a system token, insights tagged with the entities they came from, and an insight shown only if the user can access all of them." Blocking |
| f6a fit at 2056x1329 | FAILS the brief's fit rule (BLOCKING) | `FAIL f6a: too much for one slide at 2056x1329: 29px past the footer, 0px past the right edge` (check_part.py f) | Round 2 reported 0 problems for f6a; the added plain lines and terms pushed it over. The brief: "Every slide must fit above its footer with text at 20px or more... split it ... or tighten wording." | Tighten the f6a plain lines or the context, or split f6a (the Slack request on one slide, the Teams chat lines on another, 3+ points each is not possible with 1 and 3, so tighten). Blocking |
| f5a title: "What did other teams show or announce in #p1-pd-pm-all?" | ADDED (non-blocking) | `Chris Mobley announced a small cross-team group (Nov 4-13)` (2-slack.md) | The sources do not say Chris Mobley is on another team (a "cross-team" group is not "another team"). Hennig (Nebula) is. | "What was shown or announced in #p1-pd-pm-all?" Non-blocking |
| f5a style `numbered-process` for three unrelated dated items | STYLE (non-blocking) | context: `How they connect is not stated in the sources.` | Brief: "pick by the shape of the points"; numbered steps imply a sequence the sources do not state. | Use `vertical-timeline` (the points are dated). Non-blocking |
| f5b first point label (see R2-N3) | PARTLY | `I think the intent was to use Enrichment instead of Fact Reader` | See above. | See above. Non-blocking |
| f8a term DynamoDB: "a candidate storage service for the metadata store (the page's own wording)" next to point text "the DynamoDB metadata store" | Two sources side by side without saying so (non-blocking) | 5-docs.md: `Technology not chosen yet (DynamoDB, S3, ElastiCache named as candidates)`; 4-github.md: `the metadata store on DynamoDB` | The ADR says "candidate"; the code change says it is on DynamoDB. The term is correct for the ADR; the slide does not say the PR already uses it. | "named as a candidate in the design page; the change description says the metadata store is on DynamoDB". Non-blocking |
| f6b term "Daniel: an architect, per the Teams notes" | Link between facts not stated (non-blocking, ⁱⁿᶠ) | `talk to Daniel (architect)` (3-teams.md, 11-04 meeting) vs `make another meeting with Daniel` (11-09 chat) | The notes do not say it is the same Daniel. Reason it is ⁱⁿᶠ: no source ties the two. | "Daniel: an architect in the 11-04 meeting notes; the 11-09 chat does not say which Daniel". Non-blocking |
| f5a, f5b term "PM: product manager" | Unverified expansion (non-blocking, ⁱⁿᶠ) | `Its lead is Elijah Manor; its product manager is Bhavin Patel` (5-docs.md) vs `PM's disagreeing` (Eric's message) | Sources say who the product manager is; none expands the abbreviation "PM" in Eric's line. | `("PM", "Not stated in the sources; Bhavin Patel is the team's product manager")`. Non-blocking |

Sentences checked and found SAME (examples with the exact source): f5a Mobley `Chris Mobley announced a small cross-team group (Nov 4-13) to get a skeleton end-to-end application running.`; f5a embeddings `using embeddings to cut LLM calls for suggested initiative-outcome links`; f5b Chris reply `the insight engine will be using enrichment to fetch the initiatives (indirectly through the ontology router), and the fact writer/reader to write/read the insights themselves`; f5b `5 replies, all about policy retention, not InScope`; f5b `this 'in scope' flag or field is managed at initiative level in estate level products`; f6a `Looks like other teams are updating here, once we settle on any contracts, etc.`; f6a `We aren't missing just the data, we are missing the capability that provides it from the architecture.`; f6b `we've been tasked (starting today) to help knowledge transfer agileplace information to the tean in the CIC who is taking over`; f6b `Action item (proposed in chat, not agreed): Elijah offers to book another meeting with Daniel this week.`; f7 `fyi - Scotty does factor into our monthly token budget.`; f8a `0.14.2 (released 2026-11-06) is the first release with the storage engine (Planview.Framework.Storage.*, Framework #104)` and `Neither #64 nor #104 names the other PR in its body`; f8a approvers, dates and the four Copilot comments; f8b counts `43 / 83 / 4 (2 dawik, 1 pv-rbaumgardner, 1 PushkarChandPlanView)` and `60 PRs ... 65 PRs`; f8b `Which server answers that call is not stated` (4-github-gaps.md, third and fourth passes).

## Check 3: words a new hire would have to look up that the slide does not explain

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| f8b: "commits" | Missing term (non-blocking) | label `Commits on each default branch`; text `4 touching projects/PI in dovetail` | "default branch" is explained; "commits" is not on f8b or f8a. | Add `("commits", "Not stated in the sources")` to the f8b Not stated line. |
| f6a, f6b: "Teams" (as in "Teams chat") and "Slack" | Missing term (non-blocking) | point labels `(Teams chat, 2026-10-28)`, `(Slack, 2026-10-13)` | "Slack chat channels" is explained in the channel term; "Teams chat" is a tool name with no term on f6a/f6b. | Add `("Teams", "Not stated in the sources")`. |
| f5b: "Fact Writer" / "fact writer and reader" | Covered | term `Fact Reader, Fact Writer` / `the read door and write door to the Fact Store` | Source 5-docs.md. | None |
| f5a/f5b: "Nebula", "Insight Engine", "entities", "tagged", "embeddings", "system token", "skeleton application", "ontology router" | Covered | terms lines | Each has a term or Not stated. | None |
| f8a/f8b: "approved, created, open, closed, API, UI, data model, scaffolding, feat(PI)" | Covered | Not stated line | | None |

## Check 4: structure of each content slide (scripted, all seven)

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Question title | Pass | all seven titles end in `?` | | None |
| Opening line 1-3 sentences, ends "(summary)" | Pass | all seven contexts end `(summary)` | f5a to f6b contexts are two sentences; f7 and f8 two. | None |
| 3+ points | Pass | f5a 3, f5b 4, f6a 4, f6b 4, f7 3, f8a 3, f8b 4 | | None |
| Every link a point uses is in `sources`; no unused source | Pass | scripted: not-in-sources set() and extra set() on all seven | | None |
| Fits above the footer at both sizes | FAIL (f6a) | `FAIL f6a: ... 29px past the footer` | See Check 1. | See Check 1. Blocking |

## Check 5: check_part.py

Command: `python3 /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/deck-v2/parts/check_part.py f`
Last line: `SUMMARY section f: 14 slides, 301 trace rows, 5 problems`
The five problems: f1a (2px), f1b (1px), f2 (8px), f4b (53px), f6a (29px), all "too much for one slide at 2056x1329". Only f6a is in this half's scope; f1a, f1b, f2 and f4b belong to the other half and are reported here only so they are not lost.

## What I tried to break

- Went through the round 2 receipt row by row (11 new non-blocking items, 3 round 1 leftovers) and printed the slides as built, not the source file, to confirm each fix on the real slide.
- Re-compared every sentence on the seven slides to the source files for dropped hedges, changed speakers or dates, and facts joined without a source link. Found the "plan" drop on f5a, which round 2 missed.
- Searched the gaps files for corrections not applied: Shawn/Elijah attribution on 11-09 (applied), "(Arrow, Enrichment)" label (not on my slides), 60/65 PRs (applied), pv-slacroix unconfirmed (applied), port 49423 unresolved (applied), Jordi's video (now applied), 11-02 KITT Chat not re-checked (applied), "Wednesdays proposed" (slide says "asked for ... (Wednesdays)": same meaning).
- Looked for facts in the gaps files that contradict a slide: 3-teams-gaps.md also lists a 11-04 Governance Quick Sync as cancelled; the f6b slide says 10-14, 10-21 and 10-28 only, which matches the page and is not contradicted (the 11-04 one is simply not on the page).
- Scripted: 140 trace rows, 0 source phrases missing; links and sources per slide.
- Ran check_part.py and read its failures; f6a is new since round 2.
- Not tested: opening the rendered slides in a browser (I relied on the script's measurement); a full read of 3-teams.md beyond the lines that feed f6a and f6b; full read of 5-docs.md (term lines only).

## Verdict

FAIL. Blocking: 2.
1. f5a point 1 calls the Nebula access check how access "is checked" where the source says it is a plan.
2. f6a does not fit above its footer at 2056x1329 (29px past).
Round 2 items: 1 blocking fixed; 11 non-blocking: 9 fixed, 2 partly (R2-N3 label hedge, R2-N9 f5b plain line); round 1 leftovers 3 of 3 fixed.
New non-blocking: 7 (f5a title "other teams"; f5a style; f8a DynamoDB candidate vs built; f6b Daniel same-person link; PM expansion; f8b "commits" term; f6a/f6b "Teams" term).

Not done: visual check of the rendered slides (scripted fit only); check 2 (skipped by instruction); full read of 3-teams.md and 5-docs.md (only the lines feeding these slides).
