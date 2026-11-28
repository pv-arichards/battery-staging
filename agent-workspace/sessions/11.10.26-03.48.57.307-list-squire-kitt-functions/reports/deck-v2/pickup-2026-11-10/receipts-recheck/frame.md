Blocking: 0 still there, 7 gone, 0 changed but not fixed, 0 cannot tell. Non-blocking: 3 still there, 7 gone, 3 changed but not fixed, 0 cannot tell. New: 5.

# Recheck of receipt `checks/check-kitt-deck-v2-section-frame-r2-2026-11-10.md` against the deck as it stands today

D = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/deck-v2
Deck file: D/kitt-catch-up-slides.html. Source page: .../reports/kitt-catch-up.html (I read its text with the tags stripped).
Receipt read in full. Its result line: FAIL, "Blocking: 2 groups".

## Where the receipt's four slides (f1, f2, f3, f4) are today

| Receipt name | Slide id today | Title today | Picture opened |
|---|---|---|---|
| f1 | s0-3 | What should I read first? | pictures/2056x1329/03-s0-3.png |
| f2 | s1-27 | What is still unknown about the team and its work? | .../30-s1-27.png |
| f3 | s2-30 | What is still unknown about progress and the last 30 days? | .../60-s2-30.png |
| f4 | s3-18 | What is still unknown about the documents? | .../78-s3-18.png |

All four pictures show the same words as the deck file for every sentence and every word panel entry I quote below (the word panel is cut off at the bottom of each picture with "Scroll for more words and sources"; the cut-off entries I read from the deck file).

How the deck gets its words today (read, not inferred): the slide sentences come from `parts/section_frame.py`; many word panel entries are replaced by `parts/glossary.py` or by a table in `build.py` (for example the `"fact store"` line at build.py). So the slide words below are the built words in the deck file, not always the words in section_frame.py.

## BLOCKING items (receipt "Result" section: group 1 = false "Not stated in the sources" words; group 2 = f2 p4 sentence)

How I counted "Not stated": I read every word panel row in the deck file (538 rows, 76 slides parsed) and listed each row whose meaning starts with or contains "Not stated". I also searched the raw file text near every "Not stated". Result for each named word is below.

### B-1. ADR (f1, f4)
- Receipt: `f1, f4 term "ADR: Not stated in the sources" | FALSE | section 2: ADR-0021 (ADR = a written design decision; wording mine)`
- Slide words today: s0-3 `ADR` / `a written design decision (the catch-up page's wording)`; s3-18 `ADR` / `a written design decision (the catch-up page's wording)`
- Places in the whole deck where ADR is marked "Not stated": 0 (rows named ADR: s0-3 and s3-18, both defined).
- Source words (kitt-catch-up.html, section 2): `Its design page, ADR-0021 (ADR = a written design decision; wording mine), is still marked PROPOSED.`
- Verdict: GONE.

### B-2. PI (f1)
- Receipt: `f1 term "PI: Not stated in the sources" | FALSE | 5-docs.md: the Policy Engine for Portfolio Intelligence (PI)`
- Slide today: s0-3 `PI` / `Portfolio Intelligence (the research notes on Confluence and Glean)`
- Places marked "Not stated": 0 for a row named PI. (Two other places in the deck mention "Portfolio Intelligence / 2030" as "Not stated": s2-23, a different row, outside the frame slides.)
- Source words (reports/sections/5-docs.md, "The second KITT job" line): `the Policy Engine for Portfolio Intelligence (PI)`
- Verdict: GONE.

### B-3. Lumen (f2)
- Receipt: `f2 term "Lumen: Not stated in the sources" | FALSE | 5-docs.md: Lumen team: area "Unit Of Work Tracker" (lead Oren Tamam).`
- Slide today: s1-27 `Lumen` / `a team on the Org Structure page (area Unit Of Work Tracker, lead Oren Tamam)`
- Places marked "Not stated": 0 (the word Lumen appears in only this one panel row).
- Source words: 5-docs.md `Lumen team: area "Unit Of Work Tracker" (lead Oren Tamam).`; page section 9: `Unit Of Work Tracker is a Lumen area (lead Oren Tamam).`
- Verdict: GONE.

### B-4. ADR-0030 (f2)
- Receipt: `f2 term "ADR-0030: Not stated in the sources" | FALSE | section 8: ADR-0030 Capture enrichment at the commit : a related proposal (updated 2026-11-01).`
- Slide today: s1-27 `ADR-0030` / `a related proposal (the catch-up page, section 8)`
- Places marked "Not stated": 0.
- Source words (page section 8): `ADR-0030 Capture enrichment at the commit` then `: a related proposal (updated 2026-11-01).`
- Verdict: GONE.

### B-5. ADR-0021 (f3, f4)
- Receipt: `f3, f4 term "ADR-0021: Not stated in the sources" | FALSE | section 8: ADR-0021 Fact Store : the design of the Fact Store`
- Slide today: s2-30 `ADR-0021` / `the design of the Fact Store (the catch-up page, section 8)`; s3-18 `ADR-0021` / `the design of the Fact Store (section 8)`
- Places marked "Not stated": 0 (also none on s0-3, where ADR-0021 has no panel row).
- Source words (page section 8): `ADR-0021 Fact Store` then `: the design of the Fact Store (Confluence, status PROPOSED, updated 2026-10-23).`
- Verdict: GONE.

### B-6. Governance in PI (f4)
- Receipt: `f4 term "Governance in PI: Not stated in the sources" | FALSE | section 8: what the Policy Engine is and its first version (updated 2026-10-16)`
- Slide today: s3-18 `Governance in PI` / `what the Policy Engine is and its first version (section 8)`
- Places marked "Not stated": 0 as a word panel row. (Two body sentences say "not stated whether KITT wrote ADR-0021 and Governance in PI" on s3-18 and in the deck's other part; those are about authorship and match the page's own gap line, `Whether ADR-0021 and Governance in PI were written by KITT is not stated`. Not the receipt's problem.)
- Source words (page section 8): `Governance in PI: Definition, Policy Engine, and MVP Scope` then `: what the Policy Engine is and its first version (updated 2026-10-16).`
- Verdict: GONE.

### B-7. f2 p4 sentence states an unapproved note as fact (slide f2, point "Is the Fact Store built?")
- Receipt: `f2 p4 "ADR-0030 describes a system that does not exist yet" | ADDED (hedge/speaker dropped) | ... the slide states it as plain fact; source is an unapproved Squire draft note. The other side (a shared HTML guide (10-28) describes a running one with Postgres and an outbox relay to Kafka) is also missing`  (marked **BLOCKING**)
- Slide words today (s1-27): `Squire's glossary draft (not yet signed off) says ADR-0030 describes a system that does not exist yet; a shared HTML guide (10-28) describes a running one. PR #104 and a 2026-11-04 walkthrough describe the fact reader and write path; PR #64 says it is far from complete. Side by side in Part 3: "Is the Fact Store already built?" (summary)`
- Source words (page section 9, "Is the Fact Store built?" row and gap list): `SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md: ADR-0030 describes a system that does not exist yet; a shared HTML guide (10-28) describes a running one with Postgres and an outbox relay to Kafka. Build status unclear.` and `Squire's glossary draft (SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md) is unapproved`
- The speaker (Squire's glossary draft) and its status (not yet signed off) are now on the slide, and the other side (the 10-28 HTML guide describes a running one) is now on the slide. The slide leaves out "with Postgres and an outbox relay to Kafka"; the receipt's fix did not require it.
- Verdict: GONE.

## NON-BLOCKING items

### N-1. f2 p1 "The notes suggest asking Elijah Manor" (reads as the Glean review notes)
- Receipt: `f2 p1 "The notes suggest asking Elijah Manor" | ADDED (small) | ... "The notes" reads as the Glean review notes | say "The catch-up page suggests asking Elijah Manor".`
- Slide today (s1-27): `No written KITT mission statement was found in the Glean review notes. Fix on the catch-up page: ask Elijah Manor. (summary)`
- Verdict: GONE (the fix is now named as the catch-up page's).

### N-2. f3 p1 missing same-day Teams line "just consider there is only one policy"
- Receipt: `f3 p1 first sentence | SAME | ... the same-day Teams line just consider there is only one policy (Bhavin) is missing | add it.`
- Slide today (s2-30): `The S1 - Policies page and a 2026-10-21 Teams transcript say one policy; Bhavin decided on 2 hardcoded policies on 2026-10-21.`
- Source (page section 9): `Teams 2026-10-21: just consider there is only one policy.` and `Bhavin 2026-10-21: 2 Hardcoded policies for the slice 1 (Slack).`
- Verdict: GONE. (The slide gives the Teams side as "a 2026-10-21 Teams transcript say one policy" without the speaker. The page row itself does not name the speaker in the table line I read; the receipt's "(Bhavin)" was not checked by me.)

### N-3. f4 p3 gives only the 404; Glean also failed
- Receipt: `f4 p3 three documents | SAME, with correction | ... 5-docs-gaps.md also says Glean returned UNKNOWN_ERROR_LINK for Eric's page; slide gives only the 404 | add "Glean also failed" or leave.`
- Slide today (s3-18): `Eric Totte's page "Fact Store - what is settled, and ten open questions" was not opened; a later try returned 404.`
- Check: grep of 5-docs-gaps.md for UNKNOWN_ERROR_LINK: see "Not done" (I did not re-open 5-docs-gaps.md for this line; I rely on the receipt for that file line, marked (inferred) from the receipt).
- Verdict: STILL THERE (receipt itself says "or leave").

### N-4. f4 p4 Ledger SDK/LLD vs the Ledger pages read later (receipt B3)
- Receipt: `f4 p4 pages unread, with later correction | SAME | ... add one line: "Ledger Overview and HLD and Ledger Sequence Diagrams were read later; the notes do not say if those are the SDK/LLD pages".`
- Slide today (s3-18): `Ledger Overview and HLD and Ledger Sequence Diagrams were also read; the notes do not say if those are the SDK/LLD pages.`
- Verdict: GONE.

### N-5. "Shown side by side" rows are 3-4 sentences, 45-65 words, not short
- Receipt: `f2-f4 "Shown side by side in Part 3, on the slide ..." (6 rows) | SAME | ... rows are 3-4 sentences, 45-65 words, not "short" as requested | shorten each row ...`
- Slide today: the words "Shown side by side" are gone; each point now ends `Side by side in Part 3: "<slide title>"`. Word counts of the six points today (my count of the full point text): s1-27 two team lists 38; Unit of Work 35; Is the Fact Store built? 60; s2-30 How many Slice 1 policies 57; Slice 1 status 43; Where the store keeps data 51.
- Verdict: CHANGED BUT NOT FIXED. Shorter than before for most rows, but 60 words (s1-27 "Is the Fact Store built?") and 57 words (s2-30 "How many Slice 1 policies") are still inside the receipt's 45-65 range and are still 3-4 sentences. I did not find what length Jackson asked for; the receipt's word "short" is the only source I have.

### N-6. Foundation Capabilities (f1) partly false
- Receipt: `f1 term "Foundation Capabilities: Not stated" | PARTLY FALSE | page section 1: KITT is one of ten foundation capabilities teams in Project 2030 | says what it groups, not a definition | say "one of ten teams in Project 2030, KITT among them".`
- Slide today (s0-3): `Foundation Capabilities` / `KITT is one of ten foundation capabilities teams in Project 2030 (the catch-up page, section 1)`
- Places marked "Not stated": 0.
- Source words (page section 1): `KITT is one of ten foundation capabilities teams in Project 2030 (the PlanviewOne rebuild)`
- Verdict: GONE (no longer marked "Not stated"; it now states the page's own words).

### N-7. S1-C (f3) partly false
- Receipt: `f3 term "S1-C: Not stated" | PARTLY FALSE | 5-docs.md: S1-C Evaluate Initiative vs Policy (8863744033) | use the title.`
- Slide today (s2-30): `S1-C` / `the page titled Evaluate Initiative vs Policy (the research notes)`
- Whole deck: S1-C is still marked "Not stated in the sources" on s2-3 and s3-9 (2 places, both outside the frame slides). Not on a frame slide.
- Source: reports/sections/5-docs.md `S1-C Evaluate Initiative vs Policy (8863744033)`
- Verdict: GONE on the frame slide. (NEW-5 below covers the two other places.)

### N-8. SDK, LLD, HLD (f4) "Not stated"
- Receipt: `f4 term "SDK, LLD, HLD: Not stated" | PARTLY FALSE for SDK | ... not a definition; LLD/HLD no source ... | leave or split SDK from LLD/HLD.`
- Slide today (s3-18): `SDK, LLD, HLD` / `Not stated in the sources`
- Places marked "Not stated" in the deck for these three words: 2 (s3-17 and s3-18).
- Source search: page text has `Ledger HLD` (a link title) and `Ledger SDK/LLD` in the unread list, with no definition; reports/sections/3-teams.md has `low-level designs` in a chat line, not a definition; 5-docs-gaps.md has transcript sentences that use "create SDK". None defines SDK, LLD or HLD.
- Verdict: STILL THERE (the receipt says "leave or split", so this is the receipt's own non-blocking "partly false" and no new source was added).

### N-9. "stretch goals: Not stated" is weak
- Receipt: `"stretch goals: Not stated" | WEAK | 1-squire.md: checks 3 ... and 4 ... are stretch goals after 1 and 2 | context given, no definition | OK; may add the context.`
- Slide today (s2-30): `stretch goals` / `extra items done after the first ones; here, policy checks 3 and 4 come after checks 1 and 2 (research note, section 1 (Squire))`
- Places marked "Not stated": 0.
- Verdict: GONE. (The first half, "extra items done after the first ones", is a plain-words definition that no source states; the quote in glossary.py is only `are stretch goals after 1 and 2`. See NEW-1.)

### N-10. "Glean, MVP, PROPOSED, PSP0, PortfolioIntelligence, Enrichment, story pages, hardcoded: Not stated" (receipt: honest, OK)
- Not a problem item in the receipt (it says "not found false | honest | OK"), so it is not counted. Today: PROPOSED, MVP and PortfolioIntelligence now have meanings from Squire's glossary draft (marked "(draft)") on s0-3 and s3-18; Glean, TBD, PSP0, Enrichment (`Not stated in the sources (where it fits is open)`), story pages, hardcoded, SDK/LLD/HLD are still "Not stated" on the frame slides. I searched the page for definitions of PSP0, story pages and hardcoded and found none (only uses of the words), so those stay honest.

### N-11. PlanviewOne term says what Project 2030 is, not what PlanviewOne is
- Receipt: `PlanviewOne term still defines Project 2030, not PlanviewOne itself (non-blocking)`; also `PlanviewOne: "Project 2030 is the PlanviewOne rebuild"`.
- Slide today (s0-3, s3-18): `PlanviewOne` / `the product Project 2030 rebuilds ("the PlanviewOne rebuild", catch-up page)`
- Source words (glossary.py): meaning `the product Project 2030 rebuilds`, quote `Project 2030 (the PlanviewOne rebuild)`. The page says "the PlanviewOne rebuild"; the word "product" is not in that quote and I found no source line calling PlanviewOne a product (searched the page and 5-docs.md for "PlanviewOne" lines with product/rebuild; only the rebuild phrase was found).
- Also (read in the slide): s0-3 point 1 says `a Confluence page in the PlanviewOne space`, and s3-18 says `PSP0, PlanviewOne or PortfolioIntelligence` (spaces). The panel does not say PlanviewOne is also a Confluence space.
- Verdict: CHANGED BUT NOT FIXED. It now says what PlanviewOne is, but with the unsourced word "product" (inferred: that "rebuild" means a product), and the space sense is not explained.

### N-12. Words used with no term: "PM", "tenant", "TBD column", "fact reader and write path"
- Receipt: `Words used with no term | MISSING | ... "PM" in the KITT term (f1, f2, f4); "tenant" in the metadata store term (f3); "TBD column" (f2 p3); "fact reader and write path" (f2 p4 ...) | write "product manager"; add Tenant, TBD ... , Fact Reader.`
- Slide today: KITT term on s0-3, s1-27, s3-18: `the team: lead Elijah Manor, product manager Bhavin Patel; ...` (PM gone). s2-30 has `tenant` / `one customer in one environment (the catch-up page, section 4)`. s1-27 has `Glean, TBD` / `Not stated in the sources` and `Fact reader` / `the read door to the Fact Store (catch-up page)`.
- Source: page section 3 `PM: Bhavin Patel (product manager ...`; `Tenant: one customer in one environment.`; `Fact Reader / Fact Writer: the read door and write door to the Fact Store.`
- Verdict: GONE (all four are fixed).

### N-13. Trace file gaps (receipt B5 and Part A "stale trace rows")
- Receipt: `B5 trace gaps | non-blocking | trace row f3: Bhavin decided on 2 hardcoded policies on 2026-10-21 quotes 2 Hardcoded policies for the slice 1 | quote lacks "decision" ...; no rows for the six "Shown side by side in Part 3" sentences or for most terms | add rows; drop Are 3 & 4 more stretch goals row (no slide sentence)`
- Trace today (parts/section_frame-trace.md): has a row with the quote `Bhavin's decision: ` (fixed); no row with "Are 3" (fixed, count 0); one row `f2/f3: Side by side in Part 3 ...` (one row, not six); most term rows now exist (f1 KITT, PM, Confluence, PlanviewOne, Fact Store, Policy Engine, ADR, PI, Foundation Capabilities; f2 Lumen, Unit of Work, Mutation Store, Fact Reader, ADR-0030, PR; f3 Slice 1, S1-C, C2, PostgreSQL, metadata store, DynamoDB, tenant; f4 Ledger).
- Still without a trace row (searched the trace for each): PROPOSED, MVP (0 for MVP), Org Structure term (f2), the f3 and f4 term rows for ADR-0021, the f4 term row for Governance in PI, the f4 ADR term, and the f2 TBD term. The deck now takes PROPOSED, MVP, PortfolioIntelligence, PlanviewOne, stretch goals and mutation store from glossary.py, so section_frame-trace.md no longer matches those panel words.
- Verdict: CHANGED BUT NOT FIXED (two of three parts fixed; the term rows are partly added).

### N-14. B6: Teams-transcript and Slack-thread gaps from section 9 are not on any frame slide
- Receipt: `B6 gaps not on a frame slide | note | section 9: Teams: no transcripts for Weekly PM & KITT on 10-14, 10-28, 11-04 ...; Slack: threads were not opened ... | dropped from f3 (Part 2) | allowed by "3+ points"; if wanted, add as a point`
- Slide today (s2-30): still three points (How many Slice 1 policies; Slice 1 status; Where the store keeps data). Neither gap is on it. (Page section 9 shows both; the deck has them on s3-15 "What could not be checked in GitHub, Teams and Slack?", a non-frame slide listed in my slide list; I did not open that slide's words.)
- Verdict: STILL THERE (the receipt calls it "allowed", so a note, not a defect).

## NEW findings (frame slides, found while checking; none blocking in my reading)

- NEW-1 (s2-30, s0-3, s1-27, s3-18 word panels): the Fact Store entry `"the one write-and-record system for platform data" (ADR-0021)` is in quote marks and tagged ADR-0021, but those words are the catch-up page's own wording in its section 4 (the page cites ADR-0021 and a Slack message as the entry's sources). reports/sections/5-docs.md quotes ADR-0021's own words differently: `authoritative fact system of record and single write substrate`. So the quote marks may imply ADR-0021 said it (inferred). The words come from build.py's table. Also on s2-30, `stretch goals` says `extra items done after the first ones`, which is plain words no source states (the glossary quote is only `are stretch goals after 1 and 2`).
- NEW-2 (s0-1 title slide): `From Squire notes, Slack, Teams, GitHub and Confluence`. The page line says `Built 2026-11-10 from Squire notes, Slack, Teams transcripts, GitHub and Confluence/Glean.` The slide leaves out Glean. The other title words match the page (`Built 2026-11-10`; `Covers 2026-10-11 to 2026-11-10` matches `Last 30 days: 2026-10-11 to 2026-11-10`).
- NEW-3 (s2-30): the point "How many Slice 1 policies" uses `Teams transcript`, and s1-27 uses `walkthrough` and `HTML guide`; none is in those slides' word panels. The deck marks "Teams transcript" and "walkthrough" as `Not stated in the sources` on other slides (s3-5, s3-8, s1-7), so the same word is explained on some slides and not on these (inferred: a new hire may look them up).
- NEW-4 (s0-3, s1-27 pictures): the word panel is cut off in the pictures; for s0-3 the entries `Foundation Capabilities` and `MVP`, and for s1-27 the ADR-0030 meaning, sit below a "Scroll for more words and sources" bar. They are only reachable by scrolling the panel. Seen in the pictures; not a wording error.
- NEW-5 (outside the frame slides, from my whole-deck search): "PM" is marked `Not stated in the sources` on s2-11, s2-13, s2-16 and s2-17 (4 places), while page section 3 states `PM: Bhavin Patel (product manager; organizes the` and the frame slides now say "product manager". Also S1-C is marked "Not stated" on s2-3 and s3-9 (see N-7). The receipt only covered the frame slides, so these are not receipt items.

## Notes on the receipt itself (facts)
- The receipt's Result line says `7 terms in 9 places`; its own list names 6 words (ADR, PI, Lumen, ADR-0030, ADR-0021, Governance in PI) in 8 places (ADR 2, PI 1, Lumen 1, ADR-0030 1, ADR-0021 2, Governance in PI 1). I counted the receipt's list, not the Result line, as the blocking items.
- The receipt's Part A items marked FIXED (title, order, links, f4 unread list, etc.) were not re-verified one by one; I read the four slides in full today and saw no problem with them beyond the items above.

## Not done
- I did not open 5-docs-gaps.md to re-quote the `UNKNOWN_ERROR_LINK` line (N-3), or the Ledger/ADR-0019/0020/0002/Enrichment "read" lines; the receipt quotes them, and I only checked that today's slide wording matches the receipt's suggested fix. Fix for next time: grep 5-docs-gaps.md for `UNKNOWN_ERROR_LINK` and `read in full`.
- I did not check "Bhavin" as the speaker of `just consider there is only one policy` (N-2); the page table line names only "Teams 2026-10-21".
- I did not open s3-15 or the other non-frame slides beyond reading their id, title and "Not stated" word rows.
- I did not open the title (s0-1), roadmap (s0-2), Part divider and opening-question pictures; I read their words in the deck file only.
- I did not read the full round 1 receipt (checks/check-kitt-deck-v2-section-frame-2026-11-10.md); the task named only the round 2 receipt.
- I did not open the live Confluence, Slack or GitHub pages; verdicts rest on the local page and section files.
- I did not run build.py or any test script.
