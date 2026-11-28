# Check: KITT deck v2, slice 1 (6 slides), 2026-11-10

Checker: fresh Sonnet, medium effort, read-only. D = `agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions`.
Opened this session: both layout pictures; all 12 screenshots (2056 and 3440 sizes); content.py; deck-v2-spec.md; test_slice.py, run-deck.txt, first-run-broken.txt, broken-sample.html; the section 1 text of kitt-catch-up.html; the generated deck HTML; visual-check-slice1.md (after my own read).
Section files: I did NOT read all of `sections/*.md` line by line (about 240 KB). I searched all 11 of them (`1-squire`, `1-squire-gaps`, `2-slack`, `2-slack-gaps`, `3-teams`, `3-teams-gaps`, `4-github`, `4-github-gaps`, `5-docs`, `5-docs-gaps`, `6-fact-store-arch`) for every phrase the slides use and read the matched lines. Anything those searches would not surface is unread: marked ⁱⁿᶠ. Fix: a full read of `5-docs-gaps.md` and `1-squire-gaps.md` before Checkpoint A.

## Part 1. Pictures

My own read first (pictures 3 and 4 against the 2056 shots; I also looked at the 3440 shots of s0-2, s1-3, s1-4).

| Slide | Matches the pictures | Does not match |
|---|---|---|
| s0-1 title (pic 3 title) | Rounded label top left; large serif title left; short meta block right; dark gradient | Title and meta sit mid-slide with about 40 percent empty above and below; pic 3 puts title and meta in one header band. No photo (spec says none). A dark nav strip top and bottom is not in the pictures (spec allows controls). |
| s0-2 roadmap (pic 3 "Today's Roadmap") | Thin rule across; 01/02/03 in serif; text per column | Dots sit BELOW the rule; pic 3 puts the dots ON the rule. Pic 3 has number then note only; here a heading is added. Spec says notes of 2-3 lines; the 03 note is 1 line at 3440x1440. Lower half of the slide is empty. |
| s1-1 part divider (pic 3 "Part 1") | Small "Part 1" with short rule; large serif title; one line under it | None found. |
| s1-2 opening question (pic 3) | One large quoted question; small note | Pic 3 also has a small "Opening Question" label top left; here none. Light slide (Jackson's pick). About 60 percent empty. |
| s1-3 key concept (pic 3 "Key Concept") | Stack of wide outlined cards; italic label left, text right | No photo (none exists). Label column is wide, leaving a large gap; label and text sit on different baselines (label y=494, text y=511 in the 2000px view). The context paragraph and the top rule with date range are extra (rule is picture 4). Quote text is small italic serif. |
| s1-4 four-column (pic 4 "Process", 4 columns) | Four tinted columns, light to darker; arrow top right; top rule with a note each end; heading then text | Pic 4 columns are equal height with bullets; here unequal heights, prose, no bullets. Column 3 is a blue (#9AB7C1) among greys and column 4 is #8D8F97; the approved roles name only #C5C7CC and #B0B2B8 as card fills. Footer wraps to two lines. |
| All, 3440x1440 | n/a | The slide is a 16:9 box about 71 percent of the width with dark bars at both sides, so text reads small on the big screen. Every size test still passes. |

Where I disagree with `visual-check-slice1.md` (read after my own read):

| # | Author's line | My read |
|---|---|---|
| 1 | Roadmap "matches: a dot per step" | The dots are below the rule, not on it as in pic 3. |
| 2 | Roadmap "a heading and 2-line note each" listed as a match | Pic 3 has no heading; and at 3440 the 03 note is 1 line (spec: 2-3 lines). |
| 3 | Title "matches" | Matches in parts only; header-band layout differs and the slide is mostly empty. |
| 4 | Key concepts: only "no photo" listed as a difference | Also: label/text baseline gap, wide label column, extra context paragraph, small quote text. |
| 5 | Four columns: only "heights differ" listed | Also: no bullets; column 3 is blue and column 4 is #8D8F97, which are not the approved card fills. |
| 6 | "Open: slides 2 and 4 hold little text" | Slides 1, 2, 3 and 4 are all mostly empty (not just 2 and 4); 3440 box and side bars not mentioned at all. |
| 7 | Agree: dark only for title and Parts; footer rule with notes at each end | Agree. |

## Part 2. Wording (every sentence)

Sources: `kitt-catch-up.html` section 1 (S1 bullets 1-7); `sections/5-docs.md`; `sections/4-github.md`.

| Slide, sentence | Source phrase (exact) | Verdict |
|---|---|---|
| s0-1 "Your team, KITT" | none (title) | no source, allowed as a title |
| s0-1 "Built 2026-11-10" | "Built 2026-11-10 from Squire notes, Slack, Teams transcripts, GitHub and Confluence/Glean" | same meaning |
| s0-1 "Covers 2026-10-11 to 2026-11-10" | section 6 heading "Last 30 days: 2026-10-11 to 2026-11-10" | added meaning: the date range belongs to section 6 only; the ADR page is undated, so the whole deck does not "cover" it |
| s0-1 "From Squire notes, Slack, Teams, GitHub and Confluence" | as above | same (drops "transcripts", "Glean") |
| s0-2 "How this deck is laid out" | none | no source, navigation title |
| s0-2 Part 1 line | section titles 2, 3, 4 | same |
| s0-2 Part 2 line | section titles 5, 6, 7 | same |
| s0-2 Part 3 line | section titles 8, 9 | same |
| s0-2 "Every point links to its source in the slide's footer." | none | no source; overclaim: the title, roadmap, divider and question slides have no source links |
| s0-2 "(summary) = our plain retelling of the sources." | S1 header "(summary) marks an agent-written summary" | same (spec model wording) |
| s1-1 Part 1 title and line | as s0-2 | same |
| s1-2 question | none (spec: question is mine) | no source, allowed |
| s1-2 "answer this from the team's own pages and messages" | S1 header "from Squire notes, Slack, Teams transcripts, GitHub and Confluence" | added meaning: the ADR and Governance pages and the GitHub changes are not shown to be "the team's own" |
| s1-3 "KITT (your team) is one of ten "foundation capabilities" teams" | "KITT is one of ten "foundation capabilities" teams" (5-docs.md line 6) | same |
| s1-3 "(the org page's name for this group)" | 5-docs.md line 86 "Org Structure - Foundation Capabilities" | same |
| s1-3 "in Project 2030, the rebuild of PlanviewOne" | "teams in Project 2030 (the PlanviewOne rebuild)" | same |
| s1-3 "In its own words, it is building the Fact Store and the policy features." | "building the fact (mutation) store and policy functionality." | same |
| s1-3 card 1 "lists its areas as Governance, Rules & Policy, and Mutation Store. Lead: Elijah Manor. Product manager: Bhavin Patel." | "areas are listed as Governance, "Rules & Policy", "Mutation Store". Lead: Elijah Manor. Product manager: Bhavin Patel." | same |
| s1-3 card 2 quote | "Our team (KITT) is building the fact (mutation) store and policy functionality." Ryan Niemeyer, 2026-10-30 | same, word for word |
| s1-3 card 2 "which the team also calls the mutation store" | "fact (mutation) store" | same |
| s1-3 card 3 "the Fact Store is the one place where information is saved and kept" | "meant to be the authoritative fact system of record and single write substrate"; "one place where every platform write goes through" | added meaning: source says "meant to be"; slide says "is". Also drops "every write goes through". |
| s1-3 card 3 "treated as the true copy; that is what "system of record" means" | "a system of record is the place treated as the true copy" | same |
| s1-3 card 3 "design page is still marked "PROPOSED"" | "is still marked PROPOSED" | same |
| s1-4 context "The first build, called Slice 1, is a policy check that finds initiatives with no linked outcome." | "Slice 1 (the first build) is a policy check that finds initiatives with no linked outcome." | same |
| s1-4 context "Code ... was accepted in early November" | "merged on 2026-11-06"; 4-github.md lines 9, 18, 26 | same meaning; "accepted" replaces the source word "merged" (source also says "Approved by"); "early" is the slide's own word |
| s1-4 context "no page read says the Fact Store is built or running yet" | "nothing in the Confluence pages read says the Fact Store is built or running" (5-docs.md line 82) | added meaning: "Confluence" dropped, so it says no page at all; GitHub #104 ("Add the storage engine for the fact store") was read. "yet" is added. |
| s1-4 card 1 "checks information against policies that customers define" | "checks information against customer-defined policies" | same |
| s1-4 card 1 "first version only warns: it should not block work on its own" | "should warn and recommend. It should not automatically block work" (5-docs.md line 15) | same |
| s1-4 card 2 "A policy check that finds initiatives with no linked outcome." | as context line | same, but a word-for-word repeat of the context line's first sentence |
| s1-4 card 2 "Pages disagree on whether it has one policy or two (see Part 3)" | "(Pages disagree on one policy or two; see section 9.)" | same; the footer links only the S1 page, which says one policy (5-docs.md line 35); the "two" side is in 1-squire-gaps.md line 85 and has no link |
| s1-4 card 3 "On 2026-11-06, two proposed code changes were accepted: ... (Framework #104) ... (Capabilities #64)" | "both merged on 2026-11-06" | same |
| s1-4 card 3 "first policy screen (dovetail #10444) was accepted on 2026-11-09" | "the first policy screen in the dovetail repo (#10444) merged 2026-11-09" | same |
| s1-4 card 4 "Nothing in the Confluence pages read says the Fact Store is built or running." | 5-docs.md line 82 | same |
| s1-4 card 4 "Which team takes the "Unit of Work" ... is not settled." | "which team takes Unit of Work is not settled" | same |
| s1-4 card 4 "(a set of changes saved all together or not at all)" | "They all commit or none do, per Squire's glossary draft" | same meaning, but the glossary draft is not named or linked on the slide |
| s1-4 card 4 quote | "A team is coming over to take the Unit of Work" (Elijah, 2026-10-21) | same, word for word |

Words a non-technical new hire would have to look up, and the slide does not explain:

| Word | Where | Fix |
|---|---|---|
| Squire | s0-1 meta, s0-2 Part 2 | Add "Squire (the notes tool this deck was built from)": only if a source states that; else "Not stated in the sources". `1-squire.md` line 1 calls it "Squire projects (read-only research)". |
| Confluence | s0-1, s1-4 context and card 4 | S1 states "Confluence (the company wiki; wording mine)". Put that on s1-4. |
| PlanviewOne | s1-3 context | Spec open question 9 says the slide must say "Not stated in the sources" if no source explains it. Add that line or the explanation. |
| foundation capabilities, Mutation Store | s1-3 | Add "(the org page's group name; the sources do not say more)". |
| policy, initiative, linked outcome | s1-3, s1-4 | Policy is partly explained; "initiative" and "linked outcome" are not. Use 5-docs.md line 35: "Every in-scope initiative should have one or more valid linked outcomes", and add "(an initiative is ... )" only if a source defines it. |
| Framework, Capabilities, dovetail, "#104" | s1-4 card 3 | S1 says "a repo is a shared code folder (wording mine)" and "back-end/front-end". Restore. |
| PROPOSED | s1-3 card 3 | Add "(not yet approved)" only if the ADR page says so. ⁱⁿᶠ |
| Slack #p1-pd-pm-all | footer s1-3 | S1: "a private Slack chat channel; wording mine". Restore. |

## Part 3. Rules

| Rule | Result | Evidence |
|---|---|---|
| Each content slide has 3+ points | PASS | s1-3 has 3, s1-4 has 4 (run-deck.txt, content.py) |
| Opening line 1-3 sentences, ends "(summary)" | PASS | s1-3 has 2 sentences, s1-4 has 2; both end "(summary)" (counted by me from content.py) |
| Every source a line uses is linked in that slide's footer | PARTIAL | s1-4 card 2 "Pages disagree" rests on the "two policies" pages (1-squire-gaps.md line 85) that are not linked; card 4's Unit of Work gloss rests on Squire's glossary draft (no link). Both come from S1's own wording. Non-blocking. |
| All 9 links of section 1 present | PASS | Counted: s1-3 footer has 3 (Org, Slack p1-pd-pm-all, ADR); s1-4 footer has 7 (Governance, S1, #104, #64, #10444, Org, Slack team-kitt); union is 9, all distinct |
| Nothing from section 1 dropped | FAIL | Dropped: "Framework and Capabilities are back-end code, dovetail is front-end code (Squire's repo list; the lane labels are marked guesses)"; "a repo is a shared code folder"; "Confluence (the company wiki)"; "a private Slack chat channel"; "ADR-0021" and "ADR = a written design decision"; quotes "authoritative fact system of record and single write substrate", "should not automatically block work" and "They all commit or none do" (paraphrased). Spec Boundaries: "Ask first: dropping any source point". |

## Part 4. Tests

Command run by me this turn: `python3 reports/deck-v2/tests/test_slice.py reports/deck-v2/kitt-catch-up-slides.html`
Summary line: `SUMMARY: 10 passed, 0 failed`

I changed copies of the deck (in the scratchpad, `m1`-`m11.html`) and re-ran the tests. Results:

| Test | Docstring names | Could it pass while broken? | Evidence |
|---|---|---|---|
| test_colours_only_from_pictures | "Every colour in the CSS and on screen is one of the 13" | YES. Only color, background-color and border-TOP colour are read, and only 6-digit hex in the CSS source. A red bottom border, a red box-shadow and a `red` gradient on the title were not flagged. | m10: tests that failed were only the dark-background test. |
| test_text_contrast | every text colour on its background | Mostly fine (85 items). Ignores opacity and text on gradients (reads the base colour only). | read of code |
| test_dark_title_and_parts | dark title and Parts, light rest | No gap found; it did catch the m10 red gradient. | m10 |
| test_layout_style_labels | one of the 13 labels per slide | Checks only the class name, not the layout. OK for what it names. | |
| test_sections_shown | every slide shows its section; Part 1 opens with a divider | Passes if the `.where` text is wrong (only checks non-empty). | code |
| test_opening_lines_and_footers | opening line and footer on every content slide | Only slides with class `content`; a content slide without the class is skipped. Footer needs 1 link, not all used sources. m3 (5 sentences) was caught; m2 (links removed) was caught. | m2, m3 |
| test_slice_points_and_links | "Nothing dropped"; 3+ points | YES for "nothing dropped": it only counts `.point` elements and finds each of 9 URLs anywhere on the page. An empty point passes; links moved to another slide pass. m4 (quote word deleted) and m5 (the slide's meaning changed) both passed. m6 (a point removed) was caught. | m4, m5, m6 |
| test_navigation | keys, Next, Back, Sections, addresses | YES. It clicks Next and Back and never checks the slide changed; it only checks the Sections button exists. With Next and Sections handlers emptied, it passed. | m9 |
| test_fits_at_his_sizes | no overflow, text 20px+, at both sizes, over all slides | YES. The JS sets `location.hash` inside one synchronous loop; hidden slides measure 0 wide and are skipped, so only the one slide shown is measured. s1-4 text set to 9px passed (m7). | m7. I measured every slide properly with my own script: all 6 slides at both sizes have min text 20px and no overflow, so the DECK is fine now; the TEST is not. |
| test_no_errors_no_internet | no errors, nothing remote | Reasonable; measures only page load. | |

First-run proof: `first-run-broken.txt` shows 0 passed, 10 failed on `broken-sample.html`. That proves each test can fail, but the sample has one slide, so it cannot show the multi-slide miss in test_fits, and its navigation failure is "fewer than 2 slides", not a broken button.

## Findings

### Blocking (6)

| # | Finding | Exact fix |
|---|---|---|
| B1 | s1-4 context says "no page read says the Fact Store is built or running yet". Source: "nothing in the **Confluence** pages read" (5-docs.md line 82). The slide's own sources include GitHub #104, "Add the storage engine for the fact store". | Change to "but no Confluence page read says the Fact Store is built or running." Drop "yet". |
| B2 | A section 1 point is dropped: back-end/front-end labels for the three code folders, "a repo is a shared code folder", plus Confluence and Slack channel explanations. Jackson said "Nothing dropped". | On s1-4 card 3, add: "Framework and Capabilities are back-end code, dovetail is front-end code (from Squire's repo list; its labels are marked guesses there). A code folder is called a repo (wording mine)." Add the same Squire source note to the footer text. |
| B3 | test_fits_at_his_sizes tests only the slide on screen. 9px text on s1-4 passes. | In FIT_JS, show each slide (add class `on`, or call a real navigation) before measuring. Add a mutation sample (9px text on a non-first slide) to `broken-sample.html` and save the failing output. |
| B4 | test_navigation does not check that Next, Back or Sections do anything. | After each click, assert the shown slide id; for Sections, assert `#index` is visible and that each link opens its slide. Add a broken sample with dead buttons. |
| B5 | test_colours misses border sides other than top, shadows, named colours and gradients. | Check all four border colours, outline, box-shadow, and `background-image` colour stops, and flag any `red`-style named colour or rgb()/hsl() in the CSS text. Add a red bottom border to the broken sample. |
| B6 | Unexplained words on the slides (see Part 2 table): Squire, Confluence, PlanviewOne, foundation capabilities, Mutation Store, initiative / linked outcome, Framework / Capabilities / dovetail, PROPOSED, Slack channel name. Spec success criterion 9 needs this list empty or each word explained on the slide. | Apply the per-word fixes in the table; where no source explains a word, add "Not stated in the sources" per spec Assumption 4. |

### Non-blocking (14)

| # | Finding | Exact fix |
|---|---|---|
| N1 | Roadmap dots are below the rule; pic 3 has them on it. The 03 note is 1 line at 3440; the spec wants 2-3. | Move the dots onto the rule; lengthen the Part 3 note to 2 lines or accept and note it. |
| N2 | `visual-check-slice1.md` lists matches that are partial (see Part 1 table). | Add rows 1-6 of the disagreement table to the file. |
| N3 | s0-2 says "Every point links to its source in the slide's footer". Title, divider and question slides carry no links. | "Every fact on a content slide links to its source in the footer." |
| N4 | s1-2 says "the team's own pages and messages". | "from company pages, chat messages and code changes." |
| N5 | s1-3 card 3 says the Fact Store "is" the one place; S1 says "meant to be". | "is meant to be the one place where information is saved and kept." |
| N6 | s1-4 card 2 repeats the context sentence word for word. Waste. | Replace card 2's text with the "one policy or two" disagreement only. "(see Part 3)" points at a slide that is not built yet; keep it only once Part 3 exists. |
| N7 | Unit of Work gloss comes from Squire's glossary draft (private file), not named. | Add "(Squire's glossary draft)" after the gloss; add it to the footer as an unlinked source. |
| N8 | The top-rule date range "2026-10-11 to 2026-11-10" implies every fact is from that window. | Show it only on 30-day slides, or label it "deck window". |
| N9 | "accepted" replaces the source's "merged" and could be confused with "Approved by". | "merged (added to the main code)", the parenthesis only if a source states it; else keep "accepted" and add "(source word: merged)". |
| N10 | Link text "the Fact Store design page" loses the page's name ADR-0021. | "the Fact Store design page (ADR-0021)". |
| N11 | s1-3 label and text sit on different baselines; label column is very wide. | Align `align-items:baseline`; narrow label column to about 10em. |
| N12 | s1-4 columns 3 and 4 use #9AB7C1 and #8D8F97; approved card fills are #C5C7CC and #B0B2B8. | Put to Jackson: approve the extra two fills, or use two more tints of the approved pair. |
| N13 | At 3440x1440 the slide is a box about 71 percent wide with dark side bars. Body text is 20px on a box that large. | Put to Jackson with a screenshot; option: scale the slide to the screen height ratio. |
| N14 | Tests: test_sections_shown and test_slice_points accept wrong or empty content; test_opening_lines skips slides without class `content`. Wording checks (m4, m5 passed) exist only as the planned fresh-checker step. | Record in the plan that wording is covered by the checker, not by a script; make `content` class a required test of its own. |

## What I tried to break

- Deleted a quote word (m4) and changed the meaning of the s1-4 context line (m5): both tests passed (expected: no test reads meaning).
- Removed one point (m6): caught. Removed footer links (m2) and wrote a 5-sentence context line (m3): caught.
- Emptied the Next and Sections handlers (m9): passed. Set 9px text on s1-4 (m7) and made s1-3's cards 1500px tall (m8): both passed.
- Red bottom border, red shadow, red gradient (m10): the colour test passed; only the dark-background test fired.
- Renamed a footer link to "Wrong page" (m11): passed.
- Checked each of the 9 URLs against the section 1 HTML and the slide footers.
- Grepped all 11 section files for every claim on s1-3 and s1-4, including the merge dates (4-github.md lines 9, 18, 26) and "built or running" (5-docs.md line 82).
- My own per-slide measuring script, shown over all slides at both sizes: min text 20px, no spill. The deck is fine; the test was the weak part.

## Not done

- I did not read every line of `sections/*.md` and the gap files; I searched all 11 for each phrase the slides use. Unread lines could hold a conflict (for example another "built" statement). Fix: a full read by another checker.
- I did not click the Sections index open or read its list in a screenshot.
- I did not check the 3-Part grouping against Jackson's quoted words beyond the spec note "3 Parts, 9 sections inside".
- Whether the Fact Store design page says "PROPOSED" means "not approved": not checked (ⁱⁿᶠ).
- No git, installs or publishing were done. Files written: this receipt; scratch files in the scratchpad (`m1`-`m11.html`, `real.py`).

Counts: blocking 6, non-blocking 14.

**FAIL**
