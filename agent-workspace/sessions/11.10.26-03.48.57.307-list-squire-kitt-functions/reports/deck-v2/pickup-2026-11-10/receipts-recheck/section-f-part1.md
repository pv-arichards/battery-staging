Blocking: 0 still there, 1 gone, 0 changed but not fixed, 0 cannot tell. Non-blocking: 9 still there, 8 gone, 0 changed but not fixed, 0 cannot tell. New: 4.

# Recheck of receipt: check-kitt-deck-v2-section-f-part1-r3-2026-11-10.md

Receipt read in full (143 lines). Deck read: `kitt-catch-up-slides.html` (file time Nov 10 07:56). Read-only; nothing run except reading and searching.

## How the receipt's section names map to today's slide ids

Matched by exact slide title (the slide title in `parts/section_f.py` SPLITS, then found in the deck file):

| Receipt name | Slide id today | Title on the slide today |
|---|---|---|
| f1a | s2-9 | What did the team's own chat say about the name and the backend work? |
| f1b | s2-10 | What did the team's own chat say about the Policy Engine, next-week notes and the estate id? |
| f2 | s2-11 | How many policies is the first build, Slice 1, meant to have? |
| f3a | s2-12 | What happened with the Figma designs and the walkthrough of the policy screens? |
| f3b | s2-13 | What was decided at the walkthrough and the weekly meeting, and what was shown at the weekly demo? |
| f4a | s2-14 | Which other teams asked about, saw or were told about the Fact Store? |
| f4b | s2-15 | What came out of the Factreader contract discussion and the Matrix demo? |
| f5b (Part 2 slide) | s2-17 | What was said on 2026-11-09 about initiatives, the Insight Engine and InScope? |
| f6a (Part 2 slide) | s2-18 | What did the 10-13 to 10-28 chats and requests say? |
| f6b (Part 2 slide) | s2-19 | What do the Slack task, the 11-09 chat and the calendar show? |

Pictures opened (all 2056x1329): 39-s2-9, 40-s2-10, 41-s2-11, 42-s2-12, 43-s2-13, 44-s2-14, 45-s2-15, 47-s2-17, 48-s2-18, 49-s2-19.

How the slides are built today (seen in the pictures): a fixed slide with cards on the left and a "Words on this slide" panel on the right. The panel scrolls and shows "Scroll for more words and sources" at the bottom.

## BLOCKING (1 item)

### B1. Fit: f1a, f1b, f2, f4b "do not fit above the footer at 2056x1329"
- Receipt, exactly: "f1a, f1b, f2, f4b do not fit above the footer at 2056x1329" (quote of the checker output: "FAIL f4b: too much for one slide at 2056x1329: 53px past the footer" (f2 8px, f1a 2px, f1b 1px)).
- Slides: s2-9, s2-10, s2-11, s2-15.
- Words today: nothing to quote, this is about layout. From the pictures:
  - s2-9: the three cards end well above the footer line ("Part 2 · Last 30 days..." row). Nothing cut off in the main area.
  - s2-10: cards end above the footer, all text of all three cards visible, including the long estate-id text.
  - s2-11: the three cards and the "The axis of disagreement:" box all end above the footer.
  - s2-15 (the worst one in the receipt, 53px): the three cards end just above the footer row; all card text visible, including the last line "(who "we" is is not stated in the sources). (summary)". Tight but inside.
  - Right-hand panel on these slides is cut at the bottom on purpose and scrolls (see NEW 2).
- Verdict: GONE. The words that used to overflow now sit inside cards that fit, and the extra words moved into the scrolling panel. (Limit: I judged from the 2056x1329 pictures only. I did not re-run `check_part.py`, as told.)

## NON-BLOCKING (17 rows; the receipt's own tally says 14, see the note at the end)

### Part A rows the receipt marked not fixed

**NB1. Receipt item 10: f5b page quote kept only as meaning** (slide s2-17)
- Receipt, exactly: "f5b: page quote `Is this a user or system determined field?` kept only as meaning" (table says Status NOT FIXED; Fix: "Optional: add the quote. Non-blocking").
- Words today (s2-17): "Eric Totte asked how InScope is defined for initiatives, and whether it is a user or system determined field."
- Source: `kitt-catch-up.html`: "Is this a user or system determined field?" (Eric Totte asked how InScope is defined for Initiatives).
- Verdict: STILL THERE. The exact words are not on the slide as a quote.

**NB2. Receipt item 15: "Slack", "Teams", "action item", "demo" have no explanation** (slides s2-11 to s2-15)
- Receipt, exactly: "f2, f3a, f3b, f4a, f4b say `Teams`/`Teams transcript` with no term" (Fix: "Optional: one line "Teams: Not stated in the sources". Non-blocking").
- Words today: s2-11 "Bhavin Patel, Teams, 2026-10-21"; s2-12 sources "Teams transcript: Policy Mgmt UI Walkthrough, 2026-10-21". No panel entry named "Teams" on s2-11 to s2-15 (I searched the text of all five panels).
- Verdict: STILL THERE.

**NB3. Receipt item 16: trace hygiene, stale rows** (same issue as "Trace T" below, NB12)
- Receipt, exactly: "Trace hygiene: rows for lines no longer on slides" (status PARTLY FIXED; "Stale rows remain").
- Checked `parts/section_f-trace.md` for the six stale rows named under "Trace T" (see NB12). Verdict: GONE (see NB12).

**NB4. Receipt item 17: dated rows use numbered-process** (open choice, never an error)
- Receipt, exactly: "styles: f1a/f1b/f3a/f3b/f4b `numbered-process`, f4a `four-column-process`, f2 `comparison`" (Fix: "Left to the client").
- Today: s2-9, s2-10, s2-12, s2-13, s2-15 are "numbered-process"; s2-14 is "four-column-process"; s2-11 is "comparison" (class names in the deck file).
- Verdict: STILL THERE (unchanged; the receipt itself says it is a choice for the client, not an error).

### Check 1 rows (every-sentence check)

**NB5. f1a pt 3 plain line contradicts the f1a "the reader" term** (s2-9)
- Receipt, exactly: "f1a pt 3 plain: "the part that reads facts should get them straight from the database"" (ADDED, mild).
- Words today: "In everyday words: the reader (what that is is not stated in the sources) should get data straight from the database and not through gRPC. (summary)". Panel: "backend, API, wrapper, the reader, policy APIs, branch, gRPC" / "Not stated in the sources".
- Source: `reports/sections/2-slack.md`: "make the reader hit db directly and not grpc".
- Verdict: GONE. The slide now uses the receipt's own suggested fix and the two places agree.

**NB6. f2 term Slice 1 dropped the page's hedge** (s2-11; the receipt says same on f3a/f3b = s2-12, s2-13)
- Receipt, exactly: "f2 term Slice 1: "a policy check that finds initiatives with no linked outcome"" (ADDED, dropped hedge).
- Words today, s2-11 panel: "Slice 1" / "the first build: a policy check that finds initiatives with no linked outcome (the pages disagree on how many policies it has)". Same words in the s2-12 and s2-13 panels.
- Source: `kitt-catch-up.html`: "Slice 1 (the first build) is a policy check that finds initiatives with no linked outcome. (Pages disagree on one policy or two; see section 9.)"
- Verdict: GONE.

**NB7. f4a title overreach** (s2-14)
- Receipt, exactly: "f4a title: "Which other teams asked about or saw the Fact Store ..."" (ADDED, mild).
- Words today: "Which other teams asked about, saw or were told about the Fact Store?"
- Source: `2-slack.md`: "Ryan Niemeyer introduced KITT to other devs".
- Verdict: GONE. "were told about" covers the introduce-KITT point.

**NB8. f4b opening: "promised" is stronger than the source** (s2-15)
- Receipt, exactly: "f4b opening: "The 2026-10-29 demo promised a meeting"" (ADDED, mild).
- Words today: "At the 2026-10-29 demo, Sudheera Ravichettu said the Enrichment team would meet KITT about the fact reader; the 2026-11-04 Factreader contract discussion is that meeting (per the Teams notes)."
- Source: `3-teams.md`: "Sudheera Ravichettu said the enrichment team will meet KITT about the fact reader and policy governance."
- Verdict: GONE.

**NB9. f4b pt 3 dropped "(in memory for now)"** (s2-15)
- Receipt, exactly: "f4b pt 3: dropped hedge "(in memory for now)"" (DROPPED HEDGE, mild).
- Words today: "the Matrix team showed a generic create, read, update and delete API that calls the fact reader and writer (in memory for now, per the Teams notes)."
- Source: `3-teams.md`: "Matrix gateway demo of a generic create/read/update/delete API that calls the fact reader and writer (in memory for now)." The page itself (`kitt-catch-up.html`) does not carry "in memory", so "per the Teams notes" is right.
- Verdict: GONE.

**NB10. f1b pt 1: "it also creates schedules for running the rules"** (s2-10)
- Receipt, exactly: "f1b pt 1: "it also creates schedules for running the rules"" (SAME, one reading; "Optional: ... Non-blocking").
- Words today: "Josh Bush described what the Policy Engine is responsible for, and added that it also creates schedules for running the rules. (summary)"
- Source: `2-slack-gaps.md`: Josh Bush adds: "Also, creating schedules for running them." ("them" is not defined in the source.)
- Verdict: STILL THERE (unchanged; the receipt itself calls it SAME and optional).

**NB11. f4a pt 3 plain: "which the team also calls the mutation store"** (s2-14)
- Receipt, exactly: "f4a pt 3 plain: "which the team also calls the mutation store"" (SAME (mild); Fix: "None needed").
- Words today: "In everyday words: Ryan told other developers that KITT is building the Fact Store, which the team also calls the mutation store, and the features for policies. (summary)". Panel: "mutation store" / "KITT's area name on the org page; Slack: "calling it the fact store"; Confluence does not state a rename".
- Source quote on the slide: "Our team (KITT) is building the fact (mutation) store and policy functionality."
- Verdict: STILL THERE (unchanged; the receipt says none needed).

**NB12. Trace T: stale rows for text no longer on the slides**
- Receipt, exactly: "Trace T: stale rows for text no longer on the slides" (six rows named: "f1a: context, six or three messages from #team-kitt ..."; "f2: plain, one for each direction of the link"; "f2: context, the sources do not settle it (page lists both sides, none picked)"; "f3a: plain, because the policy is fixed in advance there is no way to create a new one"; "f4b: Josh's position was that KITT does not need enrichment from them at the moment, and that policies run on a 24-hour cadence."; "f4b: plain, Priyanka explained why the Matrix team began with the first of two routes").
- Checked `parts/section_f-trace.md` (file time Nov 10 07:31) by searching for each of the six texts and by listing all rows starting "f1a: context", "f2: plain", "f2: context", "f3a: plain", "f4b: Josh", "f4b: plain", "f4b: context". None of the six old wordings is in the file. The matching current rows exist, for example "f2: plain, both objects checked the other way round" and "f4b: plain, Priyanka Ghosh explained why "we" began with path 1".
- Verdict: GONE. (Note: the trace file is older than `section_f.py` (07:53) and the deck (07:56); see NEW 3.)

### Check 2 row

**NB13. Page quotes retold, not quoted, on Part 2 slides** (s2-17, s2-18, s2-19)
- Receipt, exactly: "7 retold, not quoted" for these page quotes: "`30min weekly call PM-Dev on ongoing work and Q&A`; `help knowledge transfer agileplace information`; `Is this a user or system determined field?`; `I will hold off on setting up the weekly grooming meeting for now, but let's keep the weekly team meeting on the schedule.`; `would it be helpful for me to make another meeting with Daniel this week?`; `Weekly - PM & KITT Dev Team` (twice, titles)" (Fix: "Optional: restore as quotes ... Non-blocking").
- I searched the text of every slide in the deck for each quote:
  - "30min weekly call PM-Dev..." and "Weekly - PM & KITT Dev Team" appear word for word only on s1-13 (a Part 1 slide), not on s2-17, s2-18 or s2-19. s2-18 says "Bhavin Patel asked for a weekly 30-minute PM-Dev call (Wednesdays) on ongoing work and Q&A." and its source label reads "Teams chat: Weekly PM and KITT Dev Team, 2026-10-28".
  - "help knowledge transfer agileplace information": not on any slide. s2-19 says: "to help with knowledge transfer of AgilePlace information to the team in the CIC who is taking over."
  - "Is this a user or system determined field?": not on any slide (see NB1).
  - "I will hold off on setting up the weekly grooming meeting...": not on any slide. s2-18 says: "Bhavin held off on setting up a weekly grooming meeting for now and said let's keep the weekly team meeting on the schedule."
  - "would it be helpful for me to make another meeting with Daniel this week?": not on any slide. s2-19 says: "Elijah offered to make another meeting with Daniel this week."
- Source: `kitt-catch-up.html` holds all of these as quoted text.
- Verdict: STILL THERE on the Part 2 slides the receipt named (optional, as the receipt says).

### Check 3 rows (words a new hire would have to look up)

**NB14. f1b "tenant" unexplained** (s2-10)
- Receipt, exactly: "f1b: "tenant"" UNEXPLAINED; exact quote `Not stated in the sources; the page puts "tenant" beside it`; Fix: "Add term `tenant: one customer in one environment (page, ADR-0021)`".
- Words today (s2-10 panel): "estate id" / "Not stated in the sources; the page puts "tenant" beside it". No panel entry for "tenant" on s2-10. (`parts/section_f.py` does define a tenant term, T_TENANT = ("tenant", "one customer in one environment"), but it does not show on the slide. Why it is dropped: (inferred) the panel only lists terms whose word appears in the card text, and "tenant" appears only inside another term.)
- Source: `kitt-catch-up.html` (Nebula plan, ADR-0021): "Tenant: one customer in one environment."
- Verdict: STILL THERE.

**NB15. f4a Aurora and Arrow terms carry unexplained words** (s2-14)
- Receipt, exactly: "f4a: Aurora and Arrow terms": `a team: Ontology, Outcome Management; lead Viktor Gustafsson`; `a team: Ingestion, Arrow Flight; Enrichment` ("Ontology", "Ingestion", "Arrow Flight" copied from the org page without meaning).
- Words today (s2-14 panel): "Aurora" / "team: Ontology, Outcome Management; lead Viktor Gustafsson"; "Arrow" / "a team: Ingestion, Arrow Flight; Enrichment". The panel's last words entry is "Enrichment" / "Not stated in the sources (where it fits is open)". "Ontology", "Ingestion", "Arrow Flight" have no entry.
- Source: `kitt-catch-up.html`: "Aurora (Ontology, Outcome Management; lead Viktor Gustafsson)" and "Arrow (Ingestion, Arrow Flight; Enrichment)".
- Verdict: STILL THERE.

**NB16. "Teams" and "Teams transcript" unexplained** (s2-11 to s2-15)
- Receipt, exactly: "f2, f3a, f3b, f4a, f4b: "Teams" and "Teams transcript"" UNEXPLAINED (same as round 2 item 15).
- Verdict: STILL THERE (same finding as NB2).

**NB17. "Project 2030" unexplained** (f2, f3b, f4a, f4b)
- Receipt, exactly: "f2 / f3b / f4a / f4b: "Project 2030"" UNEXPLAINED; `one of ten "foundation capabilities" teams in Project 2030`; "The page adds `(the PlanviewOne rebuild)`; the slide term drops it."
- Words today: the KITT term on s2-11 and s2-13 reads: "one of ten "foundation capabilities" teams". The words "Project 2030" are no longer in the panels or text of s2-11, s2-13, s2-14 or s2-15 (searched; the only "2030" text is "Portfolio Intelligence (2030) Weekly Demo", which is explained in the PI Weekly Demo term).
- Source: `kitt-catch-up.html`: "teams in Project 2030 (the PlanviewOne rebuild)".
- Verdict: GONE (the unexplained word was removed, not explained). Side effect: the term no longer says what the ten teams belong to.

### Note on counts
The receipt's own count says "14 non-blocking". I counted 17 rows that carry a problem, because the receipt lists the "Teams" problem twice (NB2 and NB16) and the stale-trace problem twice (NB3 and NB12), and lists the f5b quote and the retold quotes on Part 2 slides as separate rows. Counted as distinct problems it is 15. Rows I did not list because the receipt marks them FIXED or "SAME" with nothing to do: round 2 items 1 to 9 and 11 to 14 (re-checked, see the next section), f1a name/branches/to-dos sentences.

## Quick re-check that the receipt's "FIXED" rows are still fixed (exact words searched in each slide's text)
All of these were found word for word today:
- s2-11 card 3: "In everyday words: Bhavin introduced a list of four policy checks as Slice 1, the first build. (summary)"
- s2-13 pt 1: "In everyday words: Bhavin said that this is not part of the first build, Slice 1. (summary)"
- s2-14 pt 1: "In everyday words: the message says Aurora relies on the Fact Store. (summary)"
- s2-15 pt 1: "In everyday words: Josh said he does not think KITT needs enrichment from the Enrichment team right now (what enrichment is is not stated in the sources). (summary)"
- s2-10 pt 3: "In everyday words: Josh reported that it sounds as if architecture has said no to the estate id. (summary)"
- s2-11 opening: "The sources give different counts; this deck does not pick one."
- s2-11 term: "Not stated which meeting; a Teams meeting on 2026-10-21 is titled "Policy Mgmt. - UI Walkthrough with Design Team""
- s2-13 opening: "How the walkthrough decisions connect to these is not stated in the sources."
- s2-14 pt 1: "Aurora asked when it could read and write. Its message says: "we have a very clear dependency on Fact Store.""
- s2-15 pt 2: "Shawn Lacroix described the plan that each capability exposes a REST module that the gateway loads."
- s2-15 opening: "the 2026-11-04 Factreader contract discussion is that meeting (per the Teams notes)"
- s2-9 term: "Not stated what Shawn meant; the Matrix team's Gateway sits in front of KITT reads"
- s2-9 term: "named on the design page as a candidate for the metadata store; Shawn's to-do says only "the store""
- s2-12 pt 1: "In everyday words: Elijah asked for the Figma comps to be shared before the meeting. (summary)"
- Term groups: s2-9 "backend, API, wrapper, the reader, policy APIs, branch, gRPC"; s2-10 "fact contracts, eventing, fact identity, policy run columns"; s2-12 "Figma, comps, evaluations, states, UI, hard-coded"; s2-15 "24-hour cadence, REST API, API, MCP tool".

Also from the receipt's script output: "FAIL f6a: ... 29px past the footer" (Part 2 slide, s2-18). Picture 48-s2-18: all four cards end well above the footer. GONE.

## NEW problems found while checking

**NEW 1. s2-12 (f3a): the POC term quotes "your answer" with no source I could find.**
- Words today (s2-12 panel): "POC" / "Squire's glossary draft says "proof of life" (draft); your answer: "probably proof of concept"".
- The "proof of life" part is sourced: `sq-private/notes/2026-11-04-glossary-and-scope-draft.md`: ""Proof of life." A functional test of the end-to-end architecture through a single workflow".
- The words "probably proof of concept" appear only in `reports/deck-v2/build.py` (the build file) and the built deck; they are not in the glossary draft, the section files or `kitt-catch-up.html` (I searched all three). Whose answer it is and where it was written: CANNOT TELL from the files I was given. Fix: point to the message or file where the client said it, or remove the "your answer" part.

**NEW 2. The right-hand panel hides words and sources until scrolled; some entries are cut mid-line in the picture.**
- s2-11: last visible entry is cut: "Critical Resource Over-allocation" / "check 4 of the four policy checks listed; a ..." (cut off), and the entries after it (Erik Peterson, PM, hardcoded, UI walkthrough) and all Sources are below the fold.
- s2-15: "Enrichment" / "Not stated in the sources (where it fits is open)" is cut at the bottom; "24-hour cadence, REST API, API, MCP tool" and Sources are below the fold.
- s2-9: the panel ends at "master store"; "policy evaluation", "Gateway", the "backend, API, ..." group and the Sources are below the fold. Similar on s2-10, s2-13, s2-14, s2-17, s2-19.
- Not a fit failure (a "Scroll for more words and sources" bar says so), but a reader looking at a printed picture or not scrolling will not see these words. Fix: keep as is if scrolling is the intended design; otherwise move the Sources or shorten entries.

**NEW 3. Trace file is older than the last edits, and keeps a duplicate old row.**
- `parts/section_f-trace.md` is dated Nov 10 07:31; `parts/section_f.py` is 07:53 and the deck is 07:56 (file times from `ls -la`). Whether any wording changed after 07:31 that the trace does not cover: (inferred) possible; I did not diff them.
- Row seen in the trace: "f1a: plain, reads straight from the database and not through gRPC" (older wording) sits beside "f1a: plain, the reader (what that is is not stated in the sources) should get data straight from the database". The first is a leftover of the old wording. Fix: delete the older row, then re-check the trace against the slides.

**NEW 4. Empty areas under cards (looks unfinished, not an error).**
- s2-18 (picture 48): the first card ends about a third of the way down; large empty space under cards 1, 2 and 4 on the left and right of card 3. Same pattern on s2-14 (cards 1 and 2) and s2-19 (cards 1 and 3). The staggered heights look intentional (the four-column-process style), so this is a look-and-feel remark only. Fix: none needed unless the client dislikes the blank space.

## Not done
- I did not re-run `check_part.py` or any test or build (told not to). Fit is judged only from the 2056x1329 pictures; the other picture sizes were not opened.
- I did not open the live Slack, Teams or Confluence pages. Source words come from `kitt-catch-up.html` and `reports/sections/*.md`.
- I did not scroll the right-hand panel in a browser, so I read its hidden entries from the text in the deck file, not from a picture.
- I did not re-check slides f5a, f6a, f6b, f7, f8a, f8b sentence by sentence (the receipt's other half); only the f5b quote, the f6a fit problem and the retold quotes the receipt named.
- I did not diff the trace file against the slides line by line (NEW 3 is a spot check).
- I could not trace the "your answer" words in NEW 1 to a source.
