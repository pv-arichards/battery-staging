# Check (round 3, last, first half): KITT deck v2, section f, slides f1a, f1b, f2, f3a, f3b, f4a, f4b, 2026-11-10

Checker: fresh Sonnet checker (medium effort), read-only. Brief: `reports/deck-v2/parts/CHECKER_BRIEF.md`. Round 2 receipt: `checks/check-kitt-deck-v2-section-f-part1-r2-2026-11-10.md` (FAIL, 1 blocking). Source section: "6. Last 30 days: 2026-10-11 to 2026-11-10" (47 points) in `kitt-catch-up.html`, plus `reports/sections/` 2-slack.md, 2-slack-gaps.md, 3-teams.md, 3-teams-gaps.md, 1-squire.md, 5-docs-gaps.md. Slides read as built (`parts/section_f.py` and `section_f-trace.md`, both dated 07:21 today; I imported the module and printed the built SLIDES).
Note taken as given: "merged" is deliberately "Not stated in the sources" deck-wide; I did not raise it.

Result: FAIL. 1 blocking item (it covers 4 slides: f1a, f1b, f2, f4b no longer fit), 14 non-blocking. Round 2's blocking item (5 missing plain lines) is fixed. The new blocking item appeared because the added plain lines and terms made four slides too tall.

## Check 5: script output (run this session, twice, same result)

Last line of `python3 .../parts/check_part.py f`:
`SUMMARY section f: 14 slides, 301 trace rows, 5 problems`

The five problems (above the summary line):
- `FAIL f1a: too much for one slide at 2056x1329: 2px past the footer, 0px past the right edge`
- `FAIL f1b: ... 1px past the footer`
- `FAIL f2: ... 8px past the footer`
- `FAIL f4b: ... 53px past the footer`
- `FAIL f6a: ... 29px past the footer` (Part 2 slide, the other checker's)

All five are fit failures only; no trace, link or structure problem is reported.

My own extra scripts (this session):
- (a) all 159 backticked source phrases in the f1a to f4b trace rows were found word for word in the file each row names: 0 missing.
- (b) every slide quote field of my 7 slides is word for word on the page: 0 not found.
- (c) every point text and every plain line on my 7 slides ends "(summary)"; every opening line ends "(summary)" and is 2 or 3 sentences; every title ends "?".
- (d) per slide, links used by points equal `sources` (0 differences) for all 14 slides.
- (e) all 39 distinct links of source section 6 appear on section f slides: 0 missing (extra links come from the gaps files, for example message links for the 10-19 and 10-22 Figma messages).

## Part A: round 2 items, one by one

Blocking item from round 2:

| # | Round 2 item | Status | Exact quote now | Why | Fix |
|---|---|---|---|---|---|
| B1 | Five quotes with technical words and no plain line (f2 card 3, f3b pt 1, f4a pt 1, f4b pt 1, f1b pt 3) | FIXED | f2 card 3: `In everyday words: Bhavin introduced a list of four policy checks as Slice 1, the first build. (summary)`; f3b pt 1: `In everyday words: Bhavin said that this is not part of the first build, Slice 1. (summary)`; f4a pt 1: `In everyday words: the message says Aurora relies on the Fact Store. (summary)`; f4b pt 1: `In everyday words: Josh said he does not think KITT needs enrichment from the Enrichment team right now (what enrichment is is not stated in the sources). (summary)`; f1b pt 3: `In everyday words: Josh reported that it sounds as if architecture has said no to the estate id. (summary)` | All five now have a plain line in the required form, each matched to the source quote. | None |

Round 2 non-blocking items (Check 1 findings):

| # | Round 2 item | Status | Exact quote now | Fix |
|---|---|---|---|---|
| 1 | f2 opening "do not settle" overreach | FIXED | `The sources give different counts; this deck does not pick one.` | None |
| 2 | f2 term UI walkthrough = 10-21 meeting | FIXED | `Not stated which meeting; a Teams meeting on 2026-10-21 is titled "Policy Mgmt. - UI Walkthrough with Design Team"` | None |
| 3 | f3b opening: walkthrough item not connected | FIXED | `How the walkthrough decisions connect to these is not stated in the sources.` | None |
| 4 | f4a pt 1 colon made the quote read as "asked when" words | FIXED | `Aurora says it depends on the fact store and asked when it could read and write. The message says: "we have a very clear dependency on Fact Store."` | None |
| 5 | f4b pt 2 dropped speaker (Shawn) | FIXED | `Shawn Lacroix described the plan that each capability exposes a REST module that the gateway loads.` | None |
| 6 | f4b opening: meeting link from one source only | FIXED | `the 2026-11-04 Factreader contract discussion is that meeting (per the Teams notes)` | None |
| 7 | f1a Gateway term: Shawn's wrapper = Matrix Gateway | FIXED | `Not stated what Shawn meant; the Matrix team's Gateway sits in front of KITT reads` | None |
| 8 | f1a DynamoDB term mismatch | FIXED | `named on the design page as a candidate for the metadata store; Shawn's to-do says only "the store"` | None |
| 9 | f3a pt 1 plain "rather than at it" | FIXED | `In everyday words: Elijah asked for the Figma comps to be shared before the meeting. (summary)` | None |

Round 2 Check 2 and Check 3 items:

| # | Round 2 item | Status | Exact quote now | Fix |
|---|---|---|---|---|
| 10 | f5b: page quote `Is this a user or system determined field?` kept only as meaning (Part 2 slide) | NOT FIXED | f5b: `and whether it is a user or system determined field` | Optional: add the quote. Non-blocking |
| 11 | Check 3: f1a "reader", "policy evaluation", "policy APIs" unexplained | FIXED | f1a terms: `master store, backend, API, wrapper, the reader, policy evaluation, policy APIs, branch, gRPC: Not stated in the sources` | None |
| 12 | Check 3: f1b "fact identity", "policy run columns" | FIXED | f1b terms: `... fact contracts, eventing, fact identity, policy run columns: Not stated in the sources` | None |
| 13 | Check 3: f3a "evaluations and states" | FIXED | f3a terms: `Figma, comps, evaluations, states, POC, UI, hard-coded: Not stated in the sources` | None |
| 14 | Check 3: f4b "API" alone | FIXED | f4b terms: `REST module, REST API, API, MCP tool, identity translation, SDK, capability: Not stated in the sources` | None |
| 15 | Check 3: "Slack", "Teams", "action item", "demo" (everyday-ish) | NOT FIXED (optional) | f2, f3a, f3b, f4a, f4b say `Teams`/`Teams transcript` with no term | Optional: one line "Teams: Not stated in the sources". Non-blocking |
| 16 | Trace hygiene: rows for lines no longer on slides | PARTLY FIXED | The rows for plain lines are now true (the plain lines exist). Stale rows remain, see Check 1, row T below | Update or delete. Non-blocking |
| 17 | Round 1 style item: dated rows use numbered-process | NOT FIXED (open choice, never an error) | styles: f1a/f1b/f3a/f3b/f4b `numbered-process`, f4a `four-column-process`, f2 `comparison` | Left to the client. Non-blocking |

## Check 5b: fit (blocking)

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| f1a, f1b, f2, f4b do not fit above the footer at 2056x1329 | FAIL, blocking | `FAIL f4b: too much for one slide at 2056x1329: 53px past the footer` (f2 8px, f1a 2px, f1b 1px) | Round 2 had 0 problems. The brief says every slide must fit, "text at 20px or more", split or tighten "with the same meaning", never shrink text or drop a point. The added plain lines and terms pushed these four over. f4b is the worst (53px): it has 3 points, 13 term entries, and the longest opening line, so it cannot be split into two slides of 3+ points each. | f1a, f1b, f2: shorten a few words each, for example fold two Not-stated term groups into one or trim the opening line. f4b: cut about 53px, for example drop the redundant `initiative, outcome` and `Gateway` terms if not needed there, or tighten point 2's text. Keep every hedge and every quote. Re-run `check_part.py f` until 0 problems (the f6a problem is for the Part 2 checker) |

## Check 1: every sentence (findings only; everything else verified SAME)

Verdict key: SAME = same meaning; ADDED = added meaning; NOSRC = no source. Every sentence on f1a, f1b, f2, f3a, f3b, f4a, f4b (titles, opening lines, point text, plain lines, quotes, bylines, terms, axis) was matched to its source words. The rows below are the exceptions.

| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| f1a pt 3 plain: "the part that reads facts should get them straight from the database" | ADDED (mild) | 2-slack.md: `make the reader hit db directly and not grpc`; f1a term: `the reader ... Not stated in the sources` | The plain line says the reader is "the part that reads facts", while the same slide's term says what "the reader" is is not stated. The slide contradicts itself. | "In everyday words: the reader (what that is is not stated in the sources) should get data straight from the database and not through gRPC. (summary)" Non-blocking |
| f2 term Slice 1: "a policy check that finds initiatives with no linked outcome" | ADDED (mild, dropped hedge) | page s2: `Slice 1 (the first build) is a policy check that finds initiatives with no linked outcome. (Pages disagree on one policy or two; see section 9.)` | The term drops the page's own hedge, on the one slide whose whole subject is that disagreement (card 1 says two policies, card 3 says four). Same on f3a and f3b terms, where it matters less. | Add "(the pages disagree on how many policies Slice 1 has)" to the f2 term. Non-blocking |
| f4a title: "Which other teams asked about or saw the Fact Store ..." | ADDED (mild) | 2-slack.md: `Ryan Niemeyer introduced KITT to other devs` | Point 3 is KITT introducing itself, not a team asking about or seeing the Fact Store; point 2 is about the fact reader meeting. | "Which other teams were told about or met KITT about the Fact Store in October and early November?" or keep and accept. Non-blocking |
| f4b opening: "The 2026-10-29 demo promised a meeting" | ADDED (mild) | 3-teams.md: `Sudheera Ravichettu said the enrichment team will meet KITT about the fact reader`; quote `we will have a meeting with Elijah and team for fact reader` | "Promised" is stronger than "said it will meet"; also the demo itself did not promise, one speaker said it. | "At the 2026-10-29 demo, Sudheera Ravichettu said the Enrichment team would meet ..." Non-blocking |
| f4b pt 3: dropped hedge "(in memory for now)" | DROPPED HEDGE (mild) | 3-teams.md: `Matrix gateway demo of a generic create/read/update/delete API that calls the fact reader and writer (in memory for now).` | The page omits it; the Teams notes keep it. | Add "(in memory for now, per the Teams notes)". Non-blocking |
| f1b pt 1: "it also creates schedules for running the rules" | SAME, one reading | 2-slack-gaps.md: `Also, creating schedules for running them.` | "them" is not defined in the source; "the rules" is a reading. Round 2 accepted it. | Optional: "schedules for running them (what 'them' is is not stated)". Non-blocking |
| f4a pt 3 plain: "which the team also calls the mutation store" | SAME (mild) | quote `Our team (KITT) is building the fact (mutation) store` | The parenthetical is read as "also called". The f4a term for mutation store carries the page's hedge, so this is covered. | None needed |
| Trace T: stale rows for text no longer on the slides | HYGIENE | trace rows: `f1a: context, six or three messages from #team-kitt ...`; `f2: plain, one for each direction of the link`; `f2: context, the sources do not settle it (page lists both sides, none picked)`; `f3a: plain, because the policy is fixed in advance there is no way to create a new one`; `f4b: Josh's position was that KITT does not need enrichment from them at the moment, and that policies run on a 24-hour cadence.`; `f4b: plain, Priyanka explained why the Matrix team began with the first of two routes` | Each row describes wording the slide no longer has (the slide now says "three messages", "different counts", "hard-coded ... not stated", cadence "(speaker not named)", and Priyanka "we"). Later rows (lines 276 to 318 of the trace) hold the current wording, so the file contradicts itself. | Delete or rewrite those 6 rows so the trace matches the slides. Non-blocking |

Sentences verified SAME with exact source words (not listed one by one above): f1a name sentence and quote (2-slack.md `The team settled on the name "fact store" (earlier "mutation store" / "master store").`); branches (`Ryan Niemeyer posted the four branches (Framework, Capabilities, policy-playground, Runtime)`); to-dos sentence; f1b Policy Engine sentence; Ryan's notes sentence and plain; estate id sentence with struck-through "tentant", "reportedly", and the correction from Ryan's 11-03 notes (2-slack-gaps.md); f2 cards 1 to 3 (counts, Erik Peterson action item, Elijah dispute, Bhavin reply, stretch question), card quotes and speakers, axis; f3a Elijah (10-19 and 10-22), Kaitlin, walkthrough; f3b decision, action items, open (not settled) point, "show what exists now", demo and unnamed speaker; f4a Aurora (Viktor Gustafsson, pasted by Elijah, PI Weekly Demo sync), Enrichment (KITT not a presenter), KITT intro, first demo (Arrow and Enrichment unverified); f4b walk-through, Josh's quote, cadence line with no speaker, Shawn's plan, Dhiraj Kumar, Josh "unsettled", action items, Daniel an architect, attendee hedge, path 1 and 2. All dates match: 2026-10-19, 10-21, 10-22, 10-26, 10-27, 10-28, 10-29, 10-30, 11-03, 11-04, 11-05. All terms checked to page or section files (Aurora, Arrow, Matrix, Enrichment, Fact Reader and Writer, KITT, PM, Policy Engine, snapshot id from 5-docs-gaps.md, repo, mutation store, Framework/Capabilities labels marked guesses, policy-playground "front end" from 1-squire.md).

## Check 2: nothing dropped (whole section f, 47 points)

| Item | Verdict | Quote | Why | Fix |
|---|---|---|---|---|
| All 47 source points have a slide point | PASS | n/a | Source section: 25 Slack + 15 Teams + 7 GitHub = 47. Slide points: f1a 3, f1b 3, f2 3, f3a 3, f3b 3, f4a 4, f4b 3 (22 on my slides) + f5a 3, f5b 4, f6a 4, f6b 4, f7 3, f8a 3, f8b 4 (25) = 47. I matched each source line to a slide point by hand: my 22 = Slack 13 (name, branches, Aurora, to-dos, Policy Engine, notes, estate id, two hardcoded, four checks, first demo, Kaitlin, Elijah figma, KITT intro) + Teams 9 (walkthrough, decision, weekly, show-now, 10-22 demo, 10-29, 11-04 x2, 11-05); the other 25 are Part 2 slides (Slack 12, Teams 6, GitHub 7). | None |
| All 39 distinct links of source section 6 appear on slides | PASS | n/a | Script (e): 0 missing, including the dovetail PR links #10443, #10499, #10513, #10533, #10535 on f8b. | None |
| Quotes of source section 6 appear as quotes | 7 retold, not quoted | page `<q>` items not found word for word on any slide: `30min weekly call PM-Dev on ongoing work and Q&A`; `help knowledge transfer agileplace information`; `Is this a user or system determined field?`; `I will hold off on setting up the weekly grooming meeting for now, but let's keep the weekly team meeting on the schedule.`; `would it be helpful for me to make another meeting with Daniel this week?`; `Weekly - PM & KITT Dev Team` (twice, titles) | All are on Part 2 slides (f5b, f6a, f6b) and the meaning and the points are present (retold). Nothing in a point is dropped. | Optional: restore as quotes. Part 2 checker's slides. Non-blocking |

No missing item found.

## Check 3: words a new hire would have to look up

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| f1b: "tenant" | UNEXPLAINED | f1b term: `Not stated in the sources; the page puts "tenant" beside it` | "tenant" is a new word inside a term. The page defines it: `Tenant: one customer in one environment` (Nebula plan, ADR-0021). | Add term `tenant: one customer in one environment (page, ADR-0021)`. Non-blocking |
| f4a: Aurora and Arrow terms | UNEXPLAINED words inside terms | `a team: Ontology, Outcome Management; lead Viktor Gustafsson`; `a team: Ingestion, Arrow Flight; Enrichment` | "Ontology", "Ingestion", "Arrow Flight" are copied from the org page without meaning. | Add them to the Not-stated group. Non-blocking |
| f2, f3a, f3b, f4a, f4b: "Teams" and "Teams transcript" | UNEXPLAINED | `Teams transcript: Weekly PM and KITT Dev Team, 2026-10-21` | Slack is explained on f1a and f1b only. (same as round 2 item 15) | Optional. Non-blocking |
| f2 / f3b / f4a / f4b: "Project 2030" | UNEXPLAINED | `one of ten "foundation capabilities" teams in Project 2030` | The page adds `(the PlanviewOne rebuild)`; the slide term drops it. | Add the parenthesis. Non-blocking |

Everything else on the 7 slides (Slice 1, fact store, Gateway, Enrichment, Aurora, Arrow, Matrix, PI Weekly Demo, PM, KITT, snapshot id, estate id, path 1 and path 2, Daniel, 24-hour cadence, Last synced, future vision, hard-coded, fact identity, policy run columns) has a term on the slide that uses it.

## Check 4: structure per content slide

| Slide | Question title | Opening line 1-3 sentences, ends "(summary)" | 3+ points | Every point link in `sources` | Plain line for quotes with a technical word | Verdict |
|---|---|---|---|---|---|---|
| f1a | yes | 2, yes | 3 | yes | yes (quote 1 is "fact store", which has a term) | OK |
| f1b | yes | 2, yes | 3 | yes | yes | OK |
| f2 | yes | 2, yes | 3 (4 links) | yes | yes | OK |
| f3a | yes | 2, yes | 3 | yes | yes | OK |
| f3b | yes | 3, yes | 3 | yes | yes | OK |
| f4a | yes | 2, yes | 4 | yes | yes | OK |
| f4b | yes | 2, yes | 3 | yes | yes | OK |

Fit (rule in BRIEF.md "Added after the first sections came back: fit"): FAIL for f1a, f1b, f2, f4b, see "Check 5b". Minor: five points keep the quote inside the sentence instead of "after the explanation" (f1b pt 3, f2 card 3, f3b pt 1, f4a pt 1, f4b pt 1); round 2 left this as is and I agree it is acceptable.

## What I tried to break

- Read the round 2 receipt line by line and re-tested every item (1 blocking, 9 Check 1, 5 Check 3 groups, 1 Check 2, trace hygiene, style) against the rebuilt slides (imported `section_f.py` and printed the built SLIDES, not the source dict).
- Ran `check_part.py f` twice: stable result (5 problems, all fit). Compared with round 2 (0 problems): the added plain lines and terms are what overflowed f1a, f1b, f2, f4b.
- Script: every backticked phrase of the 159 f1a to f4b trace rows looked up in the file the row names (0 missing). That cannot catch a wrong reading, so I read each source sentence beside its slide sentence in `kitt-catch-up.html`, 2-slack.md, 2-slack-gaps.md, 3-teams.md, 3-teams-gaps.md, 1-squire.md and the section 1 to 5 text of the page.
- Re-checked every speaker and date: Josh (name, Policy Engine, estate id, show-now quote, enrichment quote), Ryan (branches, notes, KITT intro), Shawn (to-dos, REST plan), Bhavin (two policies, four checks, "not in slice one"), Elijah (figma, dispute, Aurora sync, first demo, hard-coded), Sudheera (10-29), Priyanka (11-05), Dhiraj Kumar. No speaker error; the cadence line is unnamed, as the notes have it.
- Looked for inferred links presented as facts: the 10-29 to 11-04 meeting link is now marked "(per the Teams notes)" (3-teams-gaps.md separately flags only the Slack "about to share" link as inference, and f4a does not make that link); "next morning's demo = 10-22" is marked "By the dates"; walkthrough-to-demo link is "not stated". I found only the mild items in Check 1.
- Checked every hedge: "reportedly", "unverified", "not settled", "(speaker not named)", "(attendee list not checked)" rephrased as "The notes do not say whether KITT people attended", "(what hard-coded means is not stated ...)", "later check" corrections: all survive. Dropped: "(in memory for now)" and the page's "Pages disagree on one policy or two" on the f2 Slice 1 term.
- Counted source points (47 = 25 + 15 + 7) and matched each to a slide point; all 39 links by script; all page `<q>` quotes against slide text (7 retold on Part 2 slides).
- Did not render the slides myself; I relied on `check_part.py` for fit.

## Not done

- I did not open any live Slack, Teams or Confluence page; checks are against the saved section files and the page text, which are only as good as their authors' reads. Fix: ask the owner of the section files to confirm against live pages if the client wants that.
- I did not check slides f5a to f8b sentence by sentence (the other checker's half), only their points, links and quotes for check 2.
- I did not render the slides to see the overflow; I used `check_part.py`'s numbers.
- I did not verify the 5-docs.md term meanings (for example snapshot id, Policy Engine) against live Confluence pages; I checked them against `5-docs-gaps.md` and the page text.

## Verdict

FAIL (1 blocking: fit on f1a, f1b, f2, f4b; 14 non-blocking). Counts: round 2 blocking item 1 of 1 fixed; round 2 non-blocking 9 of 9 Check 1 items fixed, 4 of 5 Check 3 groups fixed, 3 still open (f5b quote, "Teams" term, style choice) plus trace hygiene partly fixed. New this round: 1 blocking (fit), 8 non-blocking Check 1 or Check 3 items and 1 stale-trace item.
