# Check (round 2): KITT deck v2, section e ("5. Progress so far (dated)", 16 points)

Checker: fresh Sonnet checker (medium), 2026-11-10. Files read: CHECKER_BRIEF.md, BRIEF.md, section_e.py (now 7 slides: e1-e7), section_e-trace.md, kitt-catch-up.html section 5, section files 1-squire, 2-slack, 2-slack-gaps, 3-teams, 4-github, 5-docs (by search and read), deck-v2-spec.md (Content rules, Success criterion 2, open question 4), content.py (PARTS), check_part.py, the round 1 receipt.
Script last line (run this turn): `SUMMARY section e: 7 slides, 97 trace rows, 0 problems`

## Part A: round 1 items, one by one

| R1 item | Status | Exact quote now | Evidence |
|---|---|---|---|
| 1. "(Arrow, Enrichment)" stated as fact | FIXED | e5: `a summary names Arrow and Enrichment, but the Slack message does not.` | Matches 2-slack-gaps.md: `The "(Arrow, Enrichment)" detail in 2-slack.md is NOT in this message`. Trace row added. |
| 2. Elijah "no way to create a new one" with no link | FIXED (clause dropped) | n/a | `grep -c "no way to create" section_e.py` = 0. The 10-21 point now carries only the two Slack links it rests on (but see new finding N1). |
| 3. 10-16 quote with empty `by` | FIXED | e2: `'by': 'Bhavin Patel, 2026-10-16'` | 2-slack-gaps.md: `Bhavin 10-16 10:36, "all set with the proposed design for policy management"` |
| 4. "design pages" / "ADR-0021, the Fact Store design" | PARTLY | e1 title now `Which pages were dated in July and early October, and what state were they in?`; label still `ADR-0021, the Fact Store design`, link name `ADR-0021, the Fact Store design page` | Title fixed. Source says only `ADR-0021 (Fact Store) dated`. Fix: label "ADR-0021 (Fact Store)". Non-blocking. |
| 5. e4 "What plans..." / "Three plans" | FIXED | e4 title: `What was opened, and what was argued about, on 27 and 28 October?` | No "plans" wording left. |
| 6. Terms "named on the org page" (Nebula, Arrow) | Nebula FIXED; Arrow: MY ROUND 1 FINDING WAS WRONG, withdrawn | e6: `Nebula is a team named on the Nebula plan page`; e5: `Arrow is a team named on the org page` | 1-squire.md line 60: `Other teams named on the org page: Catapult, Keystone, Matrix, Aurora, Arrow, ...`. So the Arrow wording has a source. (Optional: add the Org Structure link to e5 sources.) |
| 7. "see Part 3" unchecked | RESOLVED (my R1 doubt) | e2: `(see Part 3)` | content.py PARTS: `("03", "What to read, and what is unknown", "Documents to read first, and the gaps and disagreements.")`; the source says `see section 9` (Gaps and disagreements). Holds. |
| 8. "Squire's settings file" | FIXED | e4 link name: `Squire's config.local.json file, local` | Source: `SD/config.local.json (no quote in the notes)`. |
| Check 3: KITT not in terms | FIXED on e2, e3, e6 | `('KITT', 'The team: lead Elijah Manor, product manager Bhavin Patel; ...')` | e5 uses KITT only in link names (`#team-kitt`); acceptable. |
| Check 3: Fact Store not in e1 terms | FIXED | e1 terms: `('Fact Store', 'The one write-and-record system for platform data')` | |
| Check 3: Squire not explained (e5/now e4) | PARTLY | e4 terms: `('Squire, UI, API, stretch', 'Not stated in the sources')` | Now has a term line, but "Not stated" for Squire; kitt-catch-up.html says `SQ = /Users/andre.richardson/squire` (the notes folder). Fix: "Squire notes: the research notes folder (kitt-catch-up.html source note)". Non-blocking. |
| Check 3: roles of Bhavin, Elijah | PARTLY | e1, e4 terms give both roles; e2/e3/e6 via the KITT term | Shawn Lacroix, Josh Bush, Ryan Niemeyer, Ryan Baumgardner have no role on e3/e4/e5; the sources I read give none either. Fix: add `('Shawn Lacroix, Josh Bush, Ryan Niemeyer, Ryan Baumgardner', 'Not stated in the sources')`. Non-blocking. |
| Check 3: S1-C, C2 not explained | NOT FIXED | e1 text: `S1-C, says "C2 - Policy Evaluation - Bhavin Patel DONE"` | No term for S1-C or C2. Fix: add `('S1-C, C2', 'Not stated in the sources')` or the source's "Evaluate Initiative vs Policy". Non-blocking. |

Round 1 counts: 2 blocking items both fixed; of the 9 non-blocking, 5 fixed, 1 withdrawn as my error (Arrow), 1 resolved (Part 3), 2 partly, 1 not fixed (some rolled into the Check 3 rows above).

## Part B: the five thin slides (2 points each, `thin_reason` recorded)

Rule source: deck-v2-spec.md Success criterion 2: `every content slide carries at least 3 points ... unless the inventory gives a reason`; check_part.py fails below 3 only if `thin_reason` is missing. Judge: is each reason true?

Test I ran this turn (scratch script in the scratchpad, using the deck's own build.render and check_part.OVER_JS): I added a third row to each thin slide by borrowing the next dated row, then measured pixels past the footer at 2056x1329 (a positive number = does not fit). Results: e2+next row (10-22) +89px; e3+next row (10-27) +147px; e4+next row (11-03) +97px; e5+next row (11-01 ADR-0030) +17px; e7+Org Structure row (11-10) -109px (fits); e7+Nebula row (11-06) -109px (fits).

| Slide | Recorded reason (exact) | Verdict | Why |
|---|---|---|---|
| e2 | `Each row carries a quote, who said it and a plain-words line; a third row would not fit above the footer.` | Core true; one clause false | Third row overflows by 89px (tested). But the 10-16 row has a quote and `by` and no `plain` line (only 10-21 has one). Fix: "each row carries a quote and who said it". |
| e3 | `Each row carries a quote, who said it and a plain-words line; a third row would not fit above the footer.` | Core true; one clause false | Overflows by 147px (tested). The 10-22 row has no `plain` line; only 10-26 does. Same fix. |
| e4 | `Only two points fall on these dates; with a quote and speaker each, a third row would not fit above the footer.` | Honest | Overflows by 97px (tested). The first clause is a grouping fact (true). Row 1's `by` is a long attribution and has no `plain`, but the claim made (quote and speaker) holds. |
| e5 | `Each row carries a quote, who said it and a plain-words or detail line; a third row would not fit above the footer.` | Honest but marginal | Overflows by only 17px at 2056x1329 (fits at 3440x1440), so a small wording cut could make three fit. "plain-words or detail line" is vague but true (row 1 has `plain`, row 2 has the walkthrough detail). Fix: try tightening e5 wording by about 20px and merge ADR-0030 (11-01) in. Non-blocking. |
| e7 | `Only two points are code changes merged in these dates; the other rows sit on other slides.` | NOT honest as a reason | It states how the writer grouped rows, not a limit. A third dated row fits (-109px with 11-10 Org Structure or 11-06 Nebula), so the "fewer than 3" rule has no real exception here. Fix: move the 11-06 Nebula or 11-10 Org Structure row to e7 (e6 would then have 2, so re-split e5/e6/e7 as 3+3+3: for example e5 = 11-03, 11-04, 11-01; e6 = 11-06 Nebula, 11-05/06 merges, 11-09; e7... or merge e6 and e7 into 5 points across two 3-3 slides). Blocking (spec criterion 2 not met without a true reason). |

Also (non-blocking): `thin_reason` renders only as a hidden `data-thin-reason` attribute (build.py), so the client never sees it on the slide. Success criterion 2 says the inventory lists each reason. I did not find such an inventory file for section e. Fix: list the reasons in the trace file or the content inventory.

## Part C: new checks on the round 2 slides

| Item | Verdict | Exact quote | Why | Fix, blocking? |
|---|---|---|---|---|
| N1. e2 point 10-21 | no source on this slide's links | `Other pages disagree on whether Slice 1 has one policy or two (see Part 3).` | The disagreement rests on kitt-catch-up.html section 9 (`S1 - Policies: one policy, the Outcome Alignment Policy` vs `Bhavin 2026-10-21: 2 Hardcoded policies`) and the Teams 10-21 `just consider there is only one policy`. e2 `sources` has only three Slack links. Spec: `Every line on the slide that rests on a source has that source's link in the footer.` Same class as R1 blocking item 2. | Add the S1 - Policies page link and the Teams 10-21 transcript link to this point and to `sources`, or drop the sentence. Blocking |
| N2. e7 term "merged" | no explanation | `('merged', 'Not stated in the sources in everyday words; the source word is "merged"')` | Slide text uses "merged" four times; a new hire gets no meaning. Acceptable under the brief but weak. | Check 4-github.md for a plain description; otherwise leave. Non-blocking |
| N3. e5 "Same day" | same meaning | `2026-11-04: Fact reader contract walkthrough with the enrichment team; first fact store demo to another team` | Both under one dated source row; "Same day" is fair. | None |
| N4. e1, e4, e6, e7 sentences | same meaning | trace rows all match; script confirms every trace quote is word for word in its file | Hedges kept: PROPOSED, `summary only`, `may not exist yet`, `(a guess)`, `Not reconciled` equivalent (`The sources do not settle which is right`). | None |
| N5. Names | same meaning | `Josh Bush and Shawn Lacroix walked the enrichment team` | 3-teams.md heading lists `KITT: Josh Bush, Shawn Lacroix ...`; line: `Josh and Shawn walked the enrichment team through the Fact Store "fact reader"` | None |

## Check 2: nothing dropped
All 16 source points present: e1 3 (ADR-0021, ADR-0008, S1 Policies), e2 2 (10-16, 10-21), e3 2 (10-22, 10-26), e4 2 (10-27, 10-28), e5 2 (11-03, 11-04), e6 3 (11-01, 11-06, 11-10), e7 2 (11-05/06, 11-09) = 16. Every section link is used by a point (script: no `source link not used`). Extra link S1-C is a correction from 5-docs.md, allowed.

## Check 4: structure
Question titles 7 of 7 pass. Opening line 1-3 sentences ending "(summary)" 7 of 7 pass. Points: e1 3, e6 3, the other five 2 (thin reasons judged above). Every point link is in its slide's `sources` (script).

## What I tried to break
- Re-ran check_part.py e (0 problems), then re-read each R1 fix against the actual strings in section_e.py.
- Searched section_e.py for "no way to create" (0 hits) and "Elijah Manor said" (0 hits).
- Tested the thin-slide reasons empirically by merging neighbouring rows and measuring overflow at both screen sizes (numbers above), instead of trusting the claim.
- Re-checked my own R1 findings: found two of mine wrong (Arrow "org page" is sourced in 1-squire.md; "Part 3" is sourced in content.py PARTS).
- Checked who the "walked the enrichment team" speakers are (3-teams.md) and the Squire definition (none in sources).
- Checked the "other pages disagree" sentence against section 9 and found its pages are not on the slide.

## Result: FAIL

Counts: 2 blocking (N1 on e2; e7 thin reason not true), 7 non-blocking (e1 label, Squire term, roles, S1-C/C2 term, e2/e3 "plain-words line" clause, e5 margin, hidden `thin_reason`), plus N2. 16 of 16 points present; script 0 problems. Round 1: 2 of 2 blocking fixed.

Not done:
- Did not open live Confluence, Slack, Teams or GitHub pages (read-only, no web); verification is against the section files, kitt-catch-up.html, spec and content.py only.
- Did not search for a content inventory file holding the thin reasons beyond grep of plans/deck-v2-spec.md and parts/.
- The fit test used my own scratch merges, not a rewritten slide; e5 (17px over) might fit with tightened wording, which I did not try.
- Did not check the 3440x1440 result beyond the numbers printed (all merges there fit or nearly).
