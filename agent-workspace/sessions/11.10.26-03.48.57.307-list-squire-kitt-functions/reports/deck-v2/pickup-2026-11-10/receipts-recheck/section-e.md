Blocking: 0 still there, 1 gone, 0 changed but not fixed, 0 cannot tell. Non-blocking: 3 still there, 8 gone, 1 changed but not fixed, 1 cannot tell. New: 3.

# Recheck of receipt check-kitt-deck-v2-section-e-r3-2026-11-10.md against the deck today

Receipt: /Users/andre.richardson/Documents/jackson-richards/checks/check-kitt-deck-v2-section-e-r3-2026-11-10.md (read in full).
Deck: .../reports/deck-v2/kitt-catch-up-slides.html (read by pulling the text of each section block).
Source page: .../reports/kitt-catch-up.html. Extra source files opened (the receipt names them): .../reports/sections/1-squire.md, 5-docs.md. Trace: .../reports/deck-v2/parts/section_e-trace.md.
Pictures opened (2056x1329): 33-s2-3, 34-s2-4, 35-s2-5, 36-s2-6, 37-s2-7, 38-s2-8.

## Where section e is now (this changes the receipt's slide names)
The receipt calls the slides e1 to e6 and describes e4 as "27 and 28 October" with two rows. The deck was regrouped after the receipt. Today:
- e1 = s2-3 "Which pages were dated in July and early October, and what state were they in?" (3 rows)
- e2 = s2-4 "What happened on 16 and 21 October?" (2 rows)
- e3 = s2-5 "What did the team show and plan on 22 and 26 October?" (2 rows)
- e4 = s2-6 "What was opened, argued about and updated from 27 October to 1 November?" (now 3 rows; the 2026-11-01 ADR-0030 row moved here)
- e5 = s2-7 "What was written, discussed and merged from 3 to 6 November?" (3 rows: 11-03, 11-04, 11-05/06)
- e6 = s2-8 "What was planned and shown from 6 to 10 November?" (3 rows: 11-06, 11-09, 11-10)
Hidden "thin-reason" notes now exist only on s2-4 and s2-5 (checked by search: 2 hits, nothing on s2-6).
One more thing seen: the deck page is built from the parts file AND a shared word list (glossary), so some terms on the page differ from section_e.py (example: Topaz, see NEW 1). I always quote the deck page, not section_e.py.

## BLOCKING

### B1. "NOT TRUE as written (blocking)": e4 thin reason, "Only two points fall on these dates; with a quote and speaker each, a third row would not fit above the footer." (slide e4, now s2-6)
- Receipt's finding: the next dated row, ADR-0030 (11-01), fits on e4 ("-38px at 2056x1329"), so the reason was false. Fix (a): move ADR-0030 to e4 and tighten e5.
- Deck today, s2-6: three rows, "2026-10-27 First policy pull request", "2026-10-28 Which Slice 1 checks?", "2026-11-01 ADR-0030, enrichment at commit" with "The page was last updated on 2026-11-01. Its status is PROPOSED. (summary)". Context: "Three dated rows: the first policy pull request (2026-10-27), the dispute over Slice 1 checks (2026-10-28) and a page update (2026-11-01). Not stated in the sources: how they connect. (summary)". No thin-reason on s2-6.
- Fit, from the pictures: s2-6 timeline ends at about y=860 of 1293 (footer text at about 1135): fits with room. s2-7 (the slide the receipt said would overflow by +14px at 2056x1329 if it took {11-03, 11-04, 11-05/06}) shows the third row ending at about y=895 and the words panel ending at about 1085: nothing runs past the footer, no cut-off text.
- VERDICT: GONE.

## NON-BLOCKING (in the order of the receipt's "Result" line, then the other items it lists)

### 1. Roles: "e3 ... and e5 ... carry no term for these names" (names: Shawn Lacroix, Josh Bush, Ryan Niemeyer, Ryan Baumgardner; slides e3 = s2-5, e5 = s2-7, and e4 = s2-6)
- Deck today: s2-5 terms line "branches, Shawn Lacroix, Josh Bush, Ryan Niemeyer, back-end, database, gRPC, API" = "Not stated in the sources". s2-6: "UI, API, Shawn Lacroix, Josh Bush, Ryan Niemeyer, Ryan Baumgardner, policy checks" = "Not stated in the sources". s2-7: "fact contracts, snapshot id, policy run columns, eventing, Josh Bush, Shawn Lacroix, Ryan Niemeyer, merged, primary keys, hardcoded policy" = "Not stated in the sources".
- Source words that settle it (kitt-catch-up.html): "Ryan Niemeyer Yes Member Ryan Baumgardner Yes Member Shawn Lacroix Yes Member (written Shawn LaCroix )" (the table of the org page's KITT column) and "Ryan Baumgardner ( Ryan B ) is front end; Ryan Niemeyer ( Ryan N ) is back end (Jackson, 2026-10-29)". For Josh Bush the page says "Josh Bush Yes Not in the column (appears as Votes For on ADR-0021)", so no role is given: "Not stated" is right for him only. The deck itself says it on s1-11 ("Ryan Niemeyer ... In the org page's KITT column: Member.") and s1-13 ("Ryan Baumgardner ("Ryan B") is front end; Ryan Niemeyer ("Ryan N") is back end").
- VERDICT: CHANGED BUT NOT FIXED. The names now sit in a terms line, but the line says "Not stated in the sources" for Shawn Lacroix, Ryan Niemeyer and Ryan Baumgardner, and the source page does state something about each (Member on the org page; front end / back end for the two Ryans). Still wrong on s2-5, s2-6, s2-7. Fix: give each name its stated role (Org Structure page: Member; Ryan Baumgardner front end; Ryan Niemeyer back end, Jackson 2026-10-29) and keep "Not stated" for Josh Bush only.

### 2a. "N2 e7 term 'merged' not explained ... PARTLY (acceptable)" (now "merged" is on s2-7 and s2-8)
- Deck today: s2-7 "...merged, primary keys, hardcoded policy" = "Not stated in the sources"; s2-8 "merged, cards, KITT event contract" = "Not stated in the sources".
- Source: kitt-catch-up.html only uses the word ("were both merged on 2026-11-06") and never explains it.
- VERDICT: STILL THERE, in the same accepted state as in the receipt (an honest "Not stated" line sits on both slides that use the word). Nothing worse than the receipt described.

### 2b. "Check 3: e4 'Forecast Cost Variance', 'Critical Resource Over-allocation', 'policy checks' have no term (fix: add them to the 'Not stated in the sources' line)" (slide e4 = s2-6)
- Deck today: s2-6 has "Forecast Cost Variance: check 3 of the four policy checks listed; a stretch goal after checks 1 and 2 (research note, section 1 (Squire))" and the same for "Critical Resource Over-allocation" (check 4); "stretch: extra items done after the first ones; here, policy checks 3 and 4 come after checks 1 and 2 (research note, section 1 (Squire))"; "policy checks" is in the "Not stated in the sources" line.
- Source (sections/1-squire.md): "10-28 meeting: PM listed four checks; checks 3 (forecast cost variance) and 4 (critical resource over-allocation) are stretch goals after 1 and 2." Supports the two definitions. ("extra items done after the first ones" is the writer's wording; the source says "stretch goals after 1 and 2" (inferred, minor).)
- VERDICT: GONE (terms now exist and are backed by a source; "policy checks" is on the Not stated line).

### 3. "e5 'ADR' and role names ... 'ADR' is explained only on e1. Fix: add ('ADR', ...) to e5" (slide e5)
- Deck today: s2-7 no longer uses "ADR" in its text or labels (ADR-0030 moved to s2-6). s2-6 has "ADR: A written design decision (the catch-up page's wording)". Source: "ADR-0021 (ADR = a written design decision; wording mine)".
- VERDICT: GONE (role-name part is item 1).

### 4. "e3 ... the slide calls the same four names 'branches' in the text and 'code folders' in the term" (slide e3 = s2-5)
- Deck today: text "Ryan Niemeyer posted four branches (Framework, Capabilities, policy-playground, Runtime) that hold the work." Term: "Framework, Capabilities, policy-playground, Runtime" = "Four names that also appear as repos (code folders) in Squire's list; Framework and Capabilities are back-end (a guess)"; "repo" = "A shared code folder (the catch-up page's own wording)"; "branches" is on the "Not stated in the sources" line.
- Source: kitt-catch-up.html "Ryan Niemeyer posted four branches (Framework, Capabilities, policy-playground, Runtime) holding the work." and "Framework and Capabilities are back-end code ... (Squire's repo list; the lane labels are marked guesses in that list); a repo is a shared code folder (wording mine)". 1-squire.md: "KITT's five repos (Jackson, 2026-11-04): ps-p0/Planview.Framework (feat/storage, back end), ps-p0/Planview.Capabilities (... back end), ps-p0/policy-playground (... front end), ps-p0/Planview.Runtime".
- VERDICT: GONE. The term now links the two words ("also appear as repos") and keeps the "(a guess)". Small difference from the receipt's suggested wording: it does not say "Squire's list of KITT's five repos". Not a defect.

### 5. "e2 title 'decided' ... a finished design is not a decision. Fix: 'What happened on 16 and 21 October?'" (slide e2 = s2-4)
- Deck today: title is exactly "What happened on 16 and 21 October?".
- Still on the slide: context "Not stated in the sources: how the 2026-10-21 decision relates to the design finished on 2026-10-16." and the row label "Bhavin's decision on Slice 1". Source: "2026-10-21: Bhavin's decision: 2 Hardcoded policies for the slice 1", so these words are the source's own.
- VERDICT: GONE.

### 5b. Part C e2 context NOTE: ""Slack posts" undersells it" (slide e2)
- Deck today: context is "Two dated rows. Not stated in the sources: how the 2026-10-21 decision relates to the design finished on 2026-10-16. (summary)". The words "Slack posts" are gone (search of the deck: no hit).
- VERDICT: GONE.

### 6. "e4 'The Squire notes give it no quote beyond its title.' ... Fix: 'The Squire notes carry no quote for it.'" (slide e4 = s2-6)
- Deck today: "Ryan Baumgardner opened the first policy pull request ("initial API and UI for policies"). The Squire notes carry no quote for it. (summary)". Source: "(no quote in the notes)".
- VERDICT: GONE.

### 7. "Trace point numbers ... wrong labels: e5 (P4): ADR-0030, e6 (P5): Nebula plan, e6 (P6): Org Structure"
- Trace file today: "e4 (P10): ADR-0030 last updated 2026-11-01, PROPOSED.", "e6 (P14): Nebula plan: ...", "e6 (P16): Org Structure page last updated 2026-11-10." P4/P5/P6 now label only the 10-16, 10-21, 10-22 rows. The other row labels (P11, P12, P13 for the 11-03, 11-04, 11-05/06 rows; P15 for 11-09) match the header's numbering.
- VERDICT: GONE.

### 8. "Trace inventory numbers stale: e2 ... (checker measured +89px) ... e4 ... (checker measured +97px)"
- Trace file today, section "Thin slides: reasons": "e2 (2 points): each row carries a quote and who said it; a third row (10-22) would not fit above the footer (checker measured +115px at 2056x1329)." "e3 (2 points): same reason; a third row (10-27) measured +147px." "e1, e4, e5 and e6 have 3 points each." The e4 "+97px" line is gone.
- VERDICT: GONE.

### 9. "Optional: Org Structure link in e5 sources for the 'Arrow' term ... NOT FIXED (optional)" (slide e5 = s2-7)
- Deck today: term "Arrow" = "A team named on the org page"; the s2-7 Sources list has five links (Slack #team-kitt 11-03, Teams transcript Fact Reader meeting 11-04, Slack #2030-policy-engine-pm 11-04, Framework change #104, Capabilities change #64). No Org Structure link.
- Source: "Other teams named on the org page: Catapult, Keystone, Matrix, Aurora, Arrow, Cerebro, Apollo, Design System."
- VERDICT: STILL THERE (the receipt marked it optional).

### 10. Check 3: "e3 'wrapper', 'policy APIs' (API is in the 'Not stated' line)" (slide e3 = s2-5)
- Deck today: text "policy APIs as a thin gateway wrapper"; "API" is in the "Not stated in the sources" line; "gateway" has a term ("Sits in front of KITT reads (Org Structure page)"); "wrapper" has no term anywhere on s2-5.
- Source: "policy APIs as a thin gateway wrapper" (no definition of "wrapper").
- VERDICT: STILL THERE. Fix: add "wrapper" to the Not stated line.

### 11. Part B: e2 and e3 thin reasons "Each row carries a quote and who said it; a third row would not fit above the footer." (slides e2 = s2-4, e3 = s2-5). The receipt called both "Honest".
- Deck today (hidden note, same words on both). "Quote and who said it" half: true on s2-4 ("all set with the proposed design for policy management" / "Bhavin Patel, 2026-10-16"; "2 Hardcoded policies for the slice 1" / "Bhavin Patel, 2026-10-21") and on s2-5 ("also, we're calling it the fact store" / "Josh Bush, 2026-10-22"; "make the reader hit db directly and not grpc" / "Shawn Lacroix, 2026-10-26").
- "Would not fit" half, from the pictures: s2-5 timeline ends at about y=870, the next row (about 250 tall) would end near 1150, past the words-panel bottom (about 1085) and close to the footer text (about 1135): consistent with "+147px". s2-4 timeline ends at about y=810; adding about 250 would end near 1090, close to the limit. That is tighter than the receipt's "+115px" suggests (inferred from the picture; I did not re-measure and was told not to build).
- VERDICT: CANNOT TELL for s2-4 (a re-measure with the deck's own build and fit check is the only way; picture alone cannot settle a margin of about 25px). For s2-5 the picture agrees with the receipt.

## Receipt items already marked FIXED in Part A: still fixed?
- e2 10-21 "Other pages disagree" links: s2-4 Sources include "Teams transcript of the weekly PM & KITT meeting, 2026-10-21" and "S1 - Policies page". Still fixed.
- e7 removed: yes; section ends at s2-8, which has "Three dated rows". Still fixed.
- e1 label: s2-3 "ADR-0021 (Fact Store)". Still fixed.
- S1-C, C2: s2-3 now defines "C2" ("the Slice 1 story pages numbered C2-1 to C2-9, which cover evaluation (catch-up page)"; source: "15 story pages (B3-1 to B3-6 policy object; C2-1 to C2-9 evaluation)") and keeps "Votes For, story pages, S1-C" as "Not stated in the sources". Fine.
- e5 thin: s2-7 has 3 rows. Fine.
- Squire term on s2-6 changed since the receipt (see Not done).

## NEW (found while checking these slides)

### NEW 1. s2-3, term "Topaz": a word the sources do not say
- Deck today (s2-3): "Topaz: a product named in ADR-0008 ("Topaz as policy engine"), marked Rejected 2026-07-20 in a search summary (research note, section 5 (Confluence))".
- Source words (sections/5-docs.md, the only place Topaz appears besides the catch-up page): "ADR-0008 (Topaz as policy engine) marked "Rejected — 2026-07-20" in search summary". Nothing says Topaz is a "product". The receipt's version of this slide had Topaz on the "Not stated in the sources" line; section_e.py still has it there, but the built page uses a glossary entry (parts/glossary.py) that adds "a product".
- Fix: say "a name used in the title of ADR-0008 ("Topaz as policy engine")", or put Topaz back on the Not stated line.

### NEW 2. s2-7: a quote the receipt counted is gone from the 11-04 row
- Receipt (Part C, e5): "'Same day: the first Fact Store demo to another team'; quote by Elijah ... SAME". Deck today, s2-7, row 2026-11-04: text "The same day Elijah Manor posted that this was the first time the Fact Store had been shown to another team; a summary names Arrow and Enrichment, but the Slack message does not. (summary)" and no quote or speaker line under it (the picture shows none).
- Source: "this is the first time we have shown the fact store to any other team" (Elijah). This is not an error (the sentence is still true and the "a summary names Arrow and Enrichment" hedge is kept). It matters only if the deck rule is that every row carries a quote where one exists. Fix: add the quote back if the room allows (s2-7 has about 190px free under the last row in the picture, inferred).

### NEW 3. s2-3, s2-5, s2-6: the words panel is cut off at the bottom with a scroll hint
- Pictures: s2-3 panel ends mid-sentence at "the Slice 1 story pages numbered C2-1 to C2-9, which cover evaluation (catch-up" then "Scroll for more words and sources ↓". s2-5 ends at "branches, Shawn Lacroix, Josh Bush, Ryan Niemeyer, back-end, database," and s2-6 at "check 3 of the four policy checks listed; a stretch goal after checks 1 and 2 (research". On these three slides the Sources list is not visible without scrolling the panel.
- This looks like the deck's designed scrolling panel (inferred); not text running past the bottom of the page. Listed so you can decide whether Sources should be visible without scrolling.

## Not done
- Did not re-measure fit (no build or fit script was run, as instructed). Fit statements come from the 2056x1329 pictures only; I did not open the 3440x1440 pictures.
- Did not check the hidden-note numbers (+115, +147) by test; item 11 (s2-4) is therefore CANNOT TELL.
- Did not open live Confluence, Slack, Teams or GitHub (no web). Source checks use kitt-catch-up.html, sections/1-squire.md, sections/5-docs.md and the trace file only.
- Did not check the wording of terms added to the deck after the receipt that come from the shared word list (parts/glossary.py, build.py) and name files I was not given: s2-6 "Squire: a notes tool meant to be "One local page" so you miss nothing in your job (its REQUIREMENTS.md)" and "PROPOSED: a proposal, which "is not a decision that has passed" (draft)" (s2-3, s2-6). The catch-up page does not contain either quote; they cite a draft/requirements file I did not open. Fix: open those two files and compare, or have a checker do it.
- Did not recheck the 16-point "nothing dropped" count or every sentence in Part C beyond the ones the receipt flagged; I read each slide's text today and found no change that conflicts with the receipt's SAME rows, except the e4 regrouping and the items above.
