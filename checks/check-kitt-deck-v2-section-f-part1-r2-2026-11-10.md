# Check (round 2, first half): KITT deck v2, section f, slides f1a, f1b, f2, f3a, f3b, f4a, f4b, 2026-11-10

Checker: fresh Sonnet checker (medium effort), read-only. Round 1 receipt: `checks/check-kitt-deck-v2-section-f-part1-2026-11-10.md` (FAIL, 3 blocking). Source section: "6. Last 30 days: 2026-10-11 to 2026-11-10" (47 points) in `kitt-catch-up.html`, plus `reports/sections/` 2-slack.md, 2-slack-gaps.md, 3-teams.md, 3-teams-gaps.md, 5-docs.md, 1-squire.md. Slides read as built (`parts/section_f.py`, after its SPLITS step, file dated 07:14), trace `parts/section_f-trace.md`.
Part 2 of section f (f5a to f8b) is another checker's job, except check 2, which covers the whole section.

Result: FAIL. 1 blocking item (it covers 5 quotes), 13 non-blocking. Round 1's 3 blocking findings: 2 fixed, 1 partly fixed (that one is the blocking item below).

## Check 5: script output (run this session)

`python3 .../parts/check_part.py f` last line: `SUMMARY section f: 14 slides, 280 trace rows, 0 problems`

My own extra scripts: (a) all 236+ quoted source phrases in the f1a to f4b trace rows were found word for word in the file each row names: 0 missing. (b) every slide point of my 7 slides ends "(summary)"; every opening line ends "(summary)". (c) for each of my 7 slides, every link used by a point is in `sources`, and no extra link: yes. (d) all 39 distinct links of source section 6 appear among slide links: 0 missing.

## Part A: round 1 items, one by one

Round 1 blocking items:

| # | Round 1 item | Status | Exact quote now | Why | Fix |
|---|---|---|---|---|---|
| B1 | f4b: cadence line given to Josh | FIXED | `The notes also record that policies are only evaluated on a 24-hour cadence (speaker not named).` | Josh's quote and the cadence line are now separate; 3-teams.md: `Josh Bush: "I don't think..." Policy evaluation runs on a schedule now: "policies are only being evaluated on a 24-hour cadence".` gives no speaker for the second. | None |
| B2 | Terms dropped by the split (PI demo, #team-kitt, Last synced, notify-when-complete...) | FIXED | f3b terms: `PI Weekly Demo, PI demo: short for "Portfolio Intelligence (2030) Weekly Demo"`; `UI, policy ID, Last synced, notify-when-complete, create-policy, prefixed text, versions, policy example, Kit Dev team: Not stated in the sources`; f1b terms: `#team-kitt: the team's private Slack chat channel` | All named terms are now on the slide that uses them. "short for" is backed by 3-teams.md, which titles the 10-29 meeting `Portfolio Intelligence (2030) Weekly Demo` where the page says `PI Weekly Demo`. | None |
| B3 | 7 quotes with technical words have no `plain` line | PARTLY FIXED | Added plain lines: f3a Kaitlin, f3b "Kit Dev team", f4a Sudheera. Still none: f2 card 3 `In Slice 1 we have following Policies checks:`; f3b pt 1 `No, this is not in the slice one.`; f4a pt 1 `we have a very clear dependency on Fact Store.`; f4b pt 1 `I don't think that we need enrichment from you at the moment.` (and new this round: f1b pt 3 `estate id is a no go from architecture`) | These five are now quoted inside the point text, with no `plain` line. The spec rule: `Any quote that holds a technical term gets a <p class="plain"> line under it in everyday words, marked "(summary)".` Four of the five have the meaning retold in the sentence before the quote; f4b does not (nothing retells Josh's position). | Add one "In everyday words: ... (summary)" line to each of the 5 points (for enrichment say what the notes say: "the Enrichment team, whose meaning is not stated in the sources"). **Blocking** |

Round 1 non-blocking items:

| # | Round 1 item | Status | Exact quote now | Fix |
|---|---|---|---|---|
| 1 | f1a title "first backend work" | FIXED | `What did the team's own chat say about the name and the backend work?` | None |
| 2 | f1b dropped "(tenant) in the fact identity" | FIXED | `the page says architecture reportedly rejected the estate id in the fact identity`; term `estate id: Not stated in the sources; the page puts "tenant" beside it` | None |
| 3 | f2 plain "fixed in advance" | FIXED | `In everyday words: Bhavin's reason was that both objects must be checked the other way round, so there are two policies for two objects. (summary)` (matches the gaps quote) | None |
| 4 | f2 trace lacks the 1-squire.md row for checks 3 and 4 | FIXED | trace: `f2: checks 3 and 4 are Forecast Cost Variance and Critical Resource Over-allocation (numbers) \| checks 3 (forecast cost variance) and 4 (critical resource over-allocation) \| 1-squire.md` | None |
| 5 | f2 silent "stretch" correction missing from trace | FIXED | trace Corrections list: `Stretch goals (f2): the page and 2-slack.md say Bhavin called checks 3 and 4 stretch; 2-slack-gaps.md shows Elijah asked if they were stretch goals` | None |
| 6 | f3a opening line "all concern the design of the policy screens" / 10-22 date | FIXED | `These three items are dated 2026-10-19 to 2026-10-21; one also uses a 2026-10-22 message. Links between them are not stated in the sources. (summary)` | None |
| 7 | f3a plain "fixed in advance" (same as f2) | FIXED | `(what hard-coded means is not stated in the sources)` | None |
| 8 | f3b title "decided after the walkthrough" | FIXED | `What was decided at the walkthrough and the weekly meeting, and what was shown at the weekly demo?` | None |
| 9 | f3b "next morning's demo = 10-22 demo" was date arithmetic | FIXED | `By the dates, that is the 2026-10-22 Weekly Demo` | None |
| 10 | f4a title "first asked about or saw" | FIXED | `Which other teams asked about or saw the Fact Store in October and early November?` | None |
| 11 | f4b opening line: Matrix demo link not stated | FIXED | `How the Matrix demo connects is not stated in the sources.` | None |
| 12 | f4b "Daniel" unexplained | FIXED | term `Daniel: an architect, per the Teams notes` (3-teams.md: `talk to Daniel (architect)`) | None |
| 13 | f4b plain gave "Matrix team" to Priyanka | FIXED | `explained why "we" began with the first of two routes (who "we" is is not stated in the sources)` | None |
| 14 | f1a term: policy-playground/Runtime "Not stated" was wrong | FIXED | `named as KITT repos on Squire's list; policy-playground is labelled front end, a marked guess` | None |
| 15 | f8b: only PR #10443 was linked | FIXED (Part 2 slide, seen for check 2) | f8b links: #10443, #10499, #10513, #10533, #10535 | None |
| 16 | Style: dated rows use numbered-process, not vertical-timeline | NOT FIXED (open choice) | styles: f1a/f1b/f3a/f3b/f4b `numbered-process`, f4a `four-column-process`, f2 `comparison` | Round 1 marked it a question for the spec, not a content error. Left as is. Non-blocking |

## Check 1: every sentence (new findings only; every other sentence verified SAME, listed in "What I checked")

Verdict key: SAME = same meaning; ADDED = added meaning; NOSRC = no source.

| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| f2 opening: "The sources do not settle it, and this deck does not either." | ADDED (mild) | 2-slack-gaps.md: Bhavin `You are right 3 and 4 was not in slice 1` and `But first comes 1&2 !`; page: `Disagreements (both shown, none picked)` | The page says "none picked", not "the sources do not settle it". Bhavin's own reply partly settles the four-versus-two point (card 3 reports it), so the axis `one, two or four` and "do not settle" overreach by a little. | "The sources give different counts; this deck does not pick one." Non-blocking |
| f2 term: UI walkthrough = "the 2026-10-21 meeting titled ..." | ADDED (mild) | page: `Bhavin: stretch, added after the UI walkthrough`; 3-teams.md title `Policy Mgmt. – UI Walkthrough with Design Team` | No source says Bhavin's "UI walkthrough" in the 10-28 chat is that 10-21 meeting. | Term: "Not stated which meeting; a Teams meeting on 2026-10-21 has this title". Non-blocking |
| f3b opening line | ADDED (mild, structure) | n/a | Two sentences about the weekly meeting and the demo; the walkthrough item (point 1) is not connected or marked "not stated". | Add "How the walkthrough decisions connect to these is not stated in the sources." Non-blocking |
| f4a pt 1: `asked when it could read and write: "we have a very clear dependency on Fact Store."` | ADDED (mild) | 2-slack.md: `says it depends on the fact store and asked when it could read and write. Quote: "we have a very clear dependency on Fact Store."` | The colon makes the quote read as the "asked when" words; the quote only supports "depends on". | Replace the colon with a full stop and "The message says:". Non-blocking |
| f4b pt 2: "The plan described is a REST module per capability that the gateway loads." | dropped speaker | 3-teams.md: `Shawn described the plan that each capability exposes a REST module that the gateway loads` | Passive voice hides that Shawn Lacroix described it (the page keeps "the plan is"). | "Shawn Lacroix described the plan: ..." Non-blocking |
| f4b opening line: "the 2026-11-04 Factreader contract discussion is that meeting" | SAME, but only one source | 3-teams.md: `That meeting is the 2026-11-04 Factreader contract discussion below.` | The page itself does not state it; 3-teams.md states it with no source label. 3-teams-gaps.md only flags a different link (Slack "share with another team") as inference. | Add "(per the Teams notes)". Non-blocking |
| f1a term Gateway: "the Gateway sits in front of KITT reads (Matrix team, org page)" | ADDED (mild) | 2-slack.md: `policy APIs as a thin Gateway wrapper` ; page: `Matrix ... the Gateway sits in front of KITT reads` | No source says Shawn's "Gateway wrapper" is the Matrix Gateway. | Term: "Not stated what Shawn meant; the org page lists a Gateway under the Matrix team". Non-blocking |
| f1a term DynamoDB: "a candidate storage service for the metadata store" | SAME but mismatched | page: `its technology is not chosen yet (DynamoDB, S3, ElastiCache named as candidates ...)` ; slide text: `DynamoDB for the store` | The term is about the metadata store; the to-do says "the store". | "(the design page names it as a candidate for the metadata store; Shawn's to-do says only 'the store')". Non-blocking |
| f3a pt 1 plain: "...shared before the meeting rather than at it" | ADDED (mild) | `would it be possible to share the figma comps in advance` | "rather than at it" is not in the source. | Drop "rather than at it". Non-blocking |

## What I checked and found SAME (no finding)

Each of these sentences was matched to the exact source words (all quotes in the trace rows verified by script, then read by me): f1a name sentence, quote and date; branches sentence and plain; to-dos sentence, quote and plain; f1b Policy Engine sentence ("Also, creating schedules for running them."), Ryan's notes sentence and plain, estate id sentence (struck-through "tentant", "reportedly", correction from Ryan's 11-03 notes); f2 cards 1 to 3 (counts, Erik Peterson action item, Elijah dispute, Bhavin reply, stretch question), card quotes and speakers; f3a all three points; f3b decision, action items, open point (not settled), "show what exists now", speaker-not-named thanks quote; f4a Aurora (Viktor Gustafsson, pasted by Elijah, PI Weekly Demo sync), Enrichment (KITT not a presenter), KITT intro, first demo (Arrow/Enrichment unverified); f4b walk-through, Josh's quote, Dhiraj Kumar, Josh "unsettled", action items, Matrix demo, attendee hedge. Dates checked: all match their sources.

## Check 2: nothing dropped (whole section f, 47 points)

| Item | Verdict | Quote | Why | Fix |
|---|---|---|---|---|
| All 47 source points have a slide point | PASS | n/a | Slide points: f1a 3, f1b 3, f2 3, f3a 3, f3b 3, f4a 4, f4b 3, f5a 3, f5b 4, f6a 4, f6b 4, f7 3, f8a 3, f8b 4 = 47. Source: 9 #team-kitt, 1 arch, 6 pm, 2 ux, 1 cat-key, 5 p1-pd-pm-all, 1 scotty, 15 Teams rows (incl. calendar), 7 GitHub = 47. Each mapped by hand. | None |
| All 39 distinct links of source section 6 are on slides | PASS | n/a | Script: 0 missing. PR #10499, #10513, #10533, #10535 now have their own links built by the page's "same pattern" note. | None |
| Quote `Is this a user or system determined field?` (page, Eric Totte, #2030-policy-engine-pm) | NOT AS A QUOTE | page: `Is this a user or system determined field?` | f5b keeps the meaning in text (`whether it is a user or system determined field`) but not as a quote. Part 2 slide. | Optional: add the quote. Non-blocking |
| Page's `Bhavin: stretch` | Replaced by gaps wording (documented in trace) | see round 1 item 5 | Not a drop. | None |

No missing items found.

## Check 3: words a new hire would have to look up

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| f1a: "the reader", "policy evaluation", "policy APIs" | UNEXPLAINED on f1a | `moving policy evaluation to the new repo`, `the reader hitting the database directly` | "Fact Reader" and "Policy Engine" terms are on f1b/f4 but not f1a, where the words are used. | Add T_FACT_READER (or "reader: Not stated what Shawn means") and "policy evaluation: Not stated" to f1a. Non-blocking |
| f1b: "fact identity", "policy run columns" | UNEXPLAINED | `estate id in the fact identity`, `policy run columns` | Not termed. | Add "Not stated in the sources". Non-blocking |
| f3a: "evaluations and states" | UNEXPLAINED | `notes on main screens, evaluations and states` | Not termed. | Add "Not stated in the sources". Non-blocking |
| f1a/f1b/f2/f3b/f4: "Slack", "Teams", "action item", "API", "database", "demo" | UNEXPLAINED (everyday-ish) | e.g. `Teams transcript` | Slack is explained once by "private Slack chat channel" on f1a/f1b only. | Optional: one line "Teams: Not stated in the sources". Non-blocking |
| f4b: "API" alone in "create, read, update and delete API" | UNEXPLAINED | `a generic create, read, update and delete API` | Term list has "REST API", not "API". | Add "API" to the Not-stated group. Non-blocking |

Everything else a new hire would meet on these 7 slides (Slice 1, fact store, Gateway, Enrichment, Aurora, Arrow, Matrix, PI Weekly Demo, PM, KITT, snapshot id, estate id, tenant, path 1/path 2, Daniel, 24-hour cadence, Last synced, future vision) has a term on the slide that uses it.

## Check 4: structure per content slide

| Slide | Question title | Opening line 1-3 sentences, ends "(summary)" | 3+ points | Every point link in `sources` | Verdict |
|---|---|---|---|---|---|
| f1a | yes | 2, yes | 3 | yes | OK |
| f1b | yes | 2, yes | 3 | yes | OK |
| f2 | yes | 2, yes | 3 | yes (4 links) | OK |
| f3a | yes | 2, yes | 3 | yes (5 links) | OK |
| f3b | yes | 2, yes | 3 | yes | OK |
| f4a | yes | 2, yes | 4 | yes | OK |
| f4b | yes | 2, yes | 3 | yes | OK |

Other rule checks: plain-line rule for quotes (see B3 above, blocking); quotes "after the explanation": the five inline quotes sit inside the sentence, not after it (same fix as B3).

Trace hygiene (non-blocking): trace rows for lines that are no longer on the slides remain: f1b `plain, Josh reported that it sounds as if architecture has said no to the estate id` and `quote "estate id is a no go..."` (the slide has neither field); f3b row `Bhavin said "No, this is not in the slice one." and plain` (no plain on the slide); f4a row `plain rows for Aurora and Enrichment quotes` (only Enrichment has one). Fix: either add the plain lines (see B3, which makes the rows true) or delete the rows.

## What I tried to break

- Read the round 1 receipt line by line and re-tested each of its 3 blocking and 14 non-blocking items against the rebuilt slides (imported `section_f.py` and printed the built SLIDES, not just the source dict).
- Ran a script that looks up every backticked trace phrase for f1a to f4b in the file the row names: 0 missing. That cannot catch a wrong reading, so I read each source sentence beside the slide sentence.
- Re-checked every speaker: found the f4b cadence line fixed, and a new dropped speaker (Shawn, f4b pt 2).
- Looked for inferred links presented as facts: found the Gateway term, the UI walkthrough term, and the "do not settle" claim; the "next morning's demo = 10-22" link and the 10-29 to 11-04 meeting link are now marked ("By the dates"; one source only).
- Compared the 47 source items to slide points by hand, and all 39 links by script; also the page's `<q>` quotes against slide text (found one that survives only as a paraphrase, on f5b).
- Rebuilt split slides and diffed term lists: the dropped-term bug from round 1 is gone for f1b, f3b and f4b; I found no term used on a slide and missing from it except the unexplained words in check 3.
- Checked every hedge: "reportedly", "unverified", "not settled", "(speaker not named)", "(attendee list not checked)", "proposed", "(what hard-coded means is not stated ...)" all survive.
- Checked dates against the sources: 2026-10-19, 10-21, 10-22, 10-26, 10-27, 10-28, 10-29, 10-30, 11-03, 11-04, 11-05: all match.
- Checked layout fields: ran `check_part.py f` (0 problems). I did not render slides.

## Not done

- I did not open any live Slack, Teams or Confluence page; checks are against the saved section files and the page text, which are only as good as their authors' reads.
- I did not check slides f5a to f8b sentence by sentence (the other half of round 2), only their points and links for check 2.
- I did not render the slides to check fit; I relied on `check_part.py`.
- I did not verify the 5-docs.md term meanings against the live Confluence pages.
