Verdict: FAIL (2 blocking, 9 non-blocking)

Checker: fresh independent, read-only, no git. Date 2026-11-10. Opened this session: the spec, both receipts, the plan (asks), SKILL.md, plans/contrast.txt, the four pictures (3 and 4 viewed as images), the WCAG research record and its saved page, reports/kitt-catch-up.html, reports/sections/, the v1 deck, session memory/his-words-all.md.
Paths in the spec such as `reports/...` and `plans/...` sit under /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/ (checked).

## Verified true
- Pictures: research-notes/reference-pictures/ holds all four files named in the spec (ls). Picture 3 is all dark navy with serif headings, a pill label, a 3-step roadmap, "Part N" dividers, Primary Source, Comparing Perspectives with "The axis of disagreement" strip, Today we pick up here bridge, photos. Picture 4 has a top rule with a date at each end, numerals over tinted columns, a 4-column tinted row with an arrow, Objective with donut, timeline and 3 stacked tinted side cards. The spec's layout notes match.
- Contrast, recomputed by my own python3 script (WCAG relative luminance): #0B1620 on #E3EDF0 15.34; #E3EDF0 on #183346 11.02; #142834 on #C5C7CC 8.98; #142834 on #B0B2B8 7.16; #45505C on #E3EDF0 6.90; #2A5367 on #E3EDF0 6.97; #537B8E on #E3EDF0 3.84. All seven equal the spec and plans/contrast.txt. Extra: #8D8F97 on #E3EDF0 2.71; #9AB7C1 on #183346 6.20; #45505C on #C5C7CC 4.86; #2A5367 on #C5C7CC 4.90.
- WCAG quotes: both quotes are in the saved page sources/s1.html (my own normalised-text match: True, True) and in record.md (Q1, Q2). I did not re-run research.py check.
- 53 distinct source links in reports/kitt-catch-up.html (grep); 105 `<section` in the v1 deck; five section files 1-squire.md to 5-docs.md (plus -gaps files).
- Client quote about plain words: his-words-all.md line 24530 contains it, matching the spec's quote.
- Playwright: `import playwright` works; chromium-1248 exists; Python 3.14.4.
- No pointer by line number in the spec (grep).

## Receipt A (plan review) findings
1. No check for "simple design / content first": PARTLY FIXED. Criterion 6: "body text at least 20px at 1280 wide (script); no element is only decoration". 20px is unmarked and unsourced (see new blocking 2).
2. No check for "understand as a new team member": FIXED. Criterion 9: "each content slide's title is a question a new member would ask, and the slide answers it (fresh checker records answered / not answered per slide)"; criterion 10: look-up list.
3. "Not stated" could fill the deck: PARTLY FIXED. Criterion 3: "The count of 'Not stated in the sources' lines is reported, with each one's reason." There is still no stop-and-ask threshold, and the checker's model and effort are not named.
4. "Paged / grouped / sectioned" only half checked: FIXED. Criterion 4: "title, roadmap, a Part divider before each section, Sections index reaches every part (script)".
5. Merging not forced: PARTLY FIXED. Criterion 2: "at least 3 points ... unless the inventory gives a reason; total slide count well under the 105 of v1 (threshold mine, open question 4)". "well under" has no number, so a script cannot test it. The reason loophole stays.
6. Pictures not on disk: FIXED (folder and four files exist; spec names them).
7. "disagreement strip" unmarked: FIXED. Spec: 'labelled "The axis of disagreement" (picture 3's words). Use (mine)'. Verified in the picture.
8. Tests never built or shown failing first: NOT FIXED in the spec. Commands name test_slides.py and check_sources.py, but nothing says they are written first and shown failing on a known-bad page. Plan-level; the spec says the plan "will be revised". Non-blocking N7 below.
9. No per-slice save point: NOT FIXED in the spec ("Never: git writes"). Plan-level, carried to N7.
10. T5/T6 shorthand: not in the spec's scope (plan-level). Not addressed.
11. Agent decisions unmarked / "Open Questions: None": FIXED for sizes (Q6), contrast floor (Q5), dark/light (Q2), threshold (Q4), roles (Q3), layout use (Q1, each "Use (mine)"). The eight-section split is gone. Remaining gaps: 20px, three-part grouping, and light/dark screenshots (N-items below).
Non-blocking A1 (quote script scope): FIXED ("Always: facts only from the source page and its section files"; check_sources.py named). A2 (links once): FIXED ("all 53 source links ... present"). A3 (helper model and effort): NOT FIXED, the spec says "fresh checker" with no model or effort (N6). A4: n/a (plan). A5: n/a (plan). A6 (approval): FIXED ("draft for Jackson's approval ... Nothing is built from it until he approves").

## Receipt B (spec review) findings
B-blocking 1 (unmarked decisions): FIXED. Sizes: "(sizes mine, open question 6)". Contrast: "Using this floor for the deck is mine (open question 5)". Slide-type mapping: each "Use (mine)". Dark/light: "(mine, open question 2)". "Slice 1" now explained: "Slice 1 (the team's first delivery, as the sources call it)".
B-blocking 2 (criteria 2, 3 no real check): PARTLY FIXED. Criterion 3 now splits "Script check: every context line names a source that exists in the inventory" from the checker's "holds / does not hold". Criterion 2 has a number (3, mine, Q4) and a script, but see criterion 5 above for "well under".
B-nb 1 (picture 3 traits): FIXED. Primary source slide, opening question, "Discussion prompt ... not used", photos "none is used (mine)", soft gradient, serif headings, bridge line "Today, we pick up here" are all present.
B-nb 2 (picture 4 traits): FIXED. Four-column process with arrow, donut "no chart is drawn (mine)", serif, numerals "overlapping the tops".
B-nb 3 (traits wrong): MOSTLY FIXED. Roadmap now "exactly three numbered steps". Cards in picture 4 correctly "tinted". Case slide still reads "two outlined cards side by side, one with the facts and one with 'how this connects'"; picture 3's case slide is a photo-and-caption card plus "Reading the case through today's concepts". Wording is marked mine only through the general "Use (mine)" lines. Low risk.
B-nb 4 (code snippet): FIXED in form (a real `<section>` snippet exists), but the content fails the plain-words rule (new blocking 1).
B-nb 5 (tech stack): PARTLY FIXED. A "Tech stack" heading exists, but only a Chromium build number (chromium-1248) is given; no Python version (3.14.4 verified) and no Playwright version.
B-nb 6 ("nothing dropped" flagged): FIXED (Assumption 3 and "Ask first: dropping any source point").

## New findings
### Blocking
1. Code Style snippet repeats the wording Jackson rejected, and builders copy snippets.
   Quote: `<p class="context">The Fact Store is meant to be the one place every platform write goes through (summary).</p>` and `<blockquote>"single write substrate"</blockquote>`.
   Why: breaks "Plain words" (the client rejected "one place where every platform write goes through"), and breaks the spec's own Content rules, which list "write" and "platform" as words to replace. The snippet also contradicts the spec's own example fix three sections earlier.
   Fix: replace the context line with the spec's own fixed sentence ("Every time anyone adds or changes information in the new product, it has to go in through this one door ... The team calls that copy the 'system of record'. (summary)"); replace the blockquote with a quote that is followed by an everyday-words gloss line, and add a Content rule: "a quote that holds a technical term gets an everyday-words line under it on the same slide". Add "ADR" to the technical words list or explain it in the footer ("ADR-0021, a written design decision").
2. Unmarked, unsourced number "body text at least 20px at 1280 wide" (criterion 6).
   Why: breaks "Every decision the author made itself must be marked (mine) and appear as an open question" and "Every fact or number carries its source".
   Fix: write "20px (mine)" and add it as Open question 8; or ask Jackson for a size.

### Non-blocking
1. "total slide count well under the 105 of v1" (criterion 2): not testable. Fix: state a number as an open question (marked mine) or ask Jackson, then the script can fail above it.
2. Criterion 3 has no stop rule if many context lines say "Not stated in the sources". Fix: add "if more than N of the lines say so, stop and ask Jackson" with N an open question.
3. "screenshots of every slide, light and dark" (Testing strategy): unclear if "dark" means dark-mode (never asked for) or the dark slides. Fix: reword to "light slides and dark slides" or drop dark-mode, and keep it in Q2.
4. Success criteria are numbered 1-8, then 10, then 9. Fix: swap so 9 comes before 10.
5. Open question 5 says "(mine, source pending)" but the spec now cites the WCAG source with a PASS. Fix: reword to "(mine; WCAG 1.4.3 source saved)".
6. Fresh checker and the text/background checks name no model and effort (AGENTS "Helpers run on Sonnet or Haiku"). Fix: write "Sonnet, effort medium (mine)" and put it in an open question.
7. Plan items from Receipt A 8 and 9 (tests written and failing first; a save point per slice) are not in the spec. Fix: add one line under Testing strategy, "each test is shown failing on a known-bad sample page before the build", and one under Boundaries asking Jackson if a per-slice copy such as snapshots/after-Tn.html is allowed.
8. Files named but not on disk: "`plans/` this spec, the layout spec, the content inventory" (ls plans has no layout spec and no inventory), and `reports/deck-v2/` does not exist yet. Fix: say "to be created in task N" and name the folder root once (the session folder above).
9. Numbers without a source mark: "all 53 source links", "105-slide", "five section files", "ˢʳᶜ" appears once and "ⁱⁿᶠ" never in the spec (grep). Project rule: every factual claim carries ˢʳᶜ or ⁱⁿᶠ. Fix: add ˢʳᶜ with the command used (grep -o 'href="http' counts 53; grep -c '<section' counts 105). Also the shade contrast of rules/outlines: "#8D8F97 on light" is 2.71:1 against #E3EDF0 and is not measured; say outlines are not text and are exempt, or use #686D77 (4.36:1) for outlines.

## What I tried to break (found nothing)
- Searched the spec for line-number pointers ("line N", ":N)"): none.
- Re-derived every contrast number independently and compared with contrast.txt: all match.
- Checked the WCAG quotes against the saved page text, not just the record: both present.
- Checked that all 13 hexes appear in the spec's role list or palette and that no colour outside the pictures is named (white and #FFFFFF are not used; the background is #E3EDF0): clean.
- Checked each of picture 3's and picture 4's listed layouts against the images for invented patterns: the 4-column row, donut, top rule, roadmap and strip all exist; nothing invented. Photos handled as "none".
- Checked that "Slice 1" is a real source term: sections/2-slack.md uses it; the explanation "the team's first delivery" is consistent.
- Checked that the assumptions list sits before the Objective and that all six skill areas are present: yes, plus Tech Stack, Success Criteria, Open Questions.
- Checked the client's two quoted asks in the Objective against the plan: exact.
- Looked for stale sections from the old spec in the new one: only "source pending" (N5).

## Not done
- I did not re-run research.py check on the WCAG record (checked the quotes by my own text match instead).
- I did not open the full answers record for every quote in the Objective; I matched the two Objective quotes against the plan file's exact copies and the plain-words quote against his-words-all.md.
- I did not read the reports/sections files in full; I only checked their names and the "Slice 1", ADR and Plain meaning lines.

overall verdict: FAIL; 2 blocking, 9 non-blocking.
