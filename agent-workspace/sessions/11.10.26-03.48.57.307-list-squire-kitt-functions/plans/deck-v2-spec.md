# Spec: KITT catch-up deck v2

Status: APPROVED by Jackson 2026-11-10 ("Approve; fix the 13 in the plan (Recommended)"). The 13 small items in check-kitt-deck-v2-spec-final-2026-11-10.md (N1-N13) are fixed during the plan revision and are lines in the plan's review checklist. The plan (`tasks/plan.md`, `tasks/todo.md`) is revised next, and comes to Jackson for approval before any build.

## Assumptions (Assumption 3 confirmed by Jackson 2026-11-10, "Nothing dropped (Recommended)"; the others rest on his words, open question 7)
1. The deck is for Jackson alone, read on his Mac in a browser; no presenting to others.
2. Content comes only from the existing catch-up page (`reports/kitt-catch-up.html`) and its five section files plus their five gap files (`reports/sections/*-gaps.md`, which hold the gaps filled after the first pull; including them is mine, put to Jackson at plan approval); no new research.
3. "Combined" means several related points share one slide; nothing is dropped.
4. A "context" line may only state a link that a source itself states; otherwise the slide says "Not stated in the sources".
5. Pictures 3-4 give the layout only; pictures 1-2 give every colour.
6. One HTML file is the deliverable (his pick "Run it, HTML deck (Recommended)"); no PowerPoint file.

## Objective
A paged, grouped, sectioned slide deck that lets Jackson, as a new team member, understand what KITT is building, who is who, where the work stands, what happened in the last 30 days, and what is still unknown, with every fact traceable to its source.
His words: "create it as a paged organized grouped sectioned structured slide presentation using playwright to ensure it looks and functions as it should. im looking for simple design that focuses more on the content presentation and the ability for me to und it as a new team member"; "some of these slides could have been combined to not waste page space. much of this is just quotes but nothing connects anything or explains their context. can you not do that without fabrication?"

## Content rules
- Every slide answers one question a new team member has (for example "What is the Fact Store for?"), shown as its title.
- Every content slide opens with a plain context line (1-3 sentences, mine) marked "(summary)", built only from a link a source states, with that source in the footer; or "Not stated in the sources".
- Quotes support the explanation: short, after the context line, never the whole slide.
- Disagreements between sources are shown side by side, never resolved by the agent.
- Gaps are shown as gaps.
- Plain words for an onboarding person (his words: "this is not nontechnical laymans for an onboarding person", about "Plain meaning: one place where every platform write goes through; a system of record is the place treated as the true copy."). Rule: every sentence must read cleanly to someone new to the company with no engineering background. Technical words ("write", "platform", "system of record", "tenant", "replica", "SDK", "REST route", "schema", "PR") are replaced with everyday words, or, if the slide needs the term because the team uses it, the term comes after an everyday explanation ("idea first, word second"). Everyday comparisons are allowed and marked "(comparison, mine)"; they never add facts.
  Example of the fix (mine; each phrase traced in the "Traced to" note below): "In Project 2030 (the rebuild of PlanviewOne), the Fact Store is the one place where information is saved and kept. It is treated as the true copy; that is what 'system of record' means. Information goes in and out through two doors that other teams' plans name as KITT's (your team's): the Fact Writer (in) and the Fact Reader (out). (summary)"
  Traced to `reports/sections/5-docs.md`: "the one write-and-record system for platform data" (Fact Store definition); "System of record (SoR): the place treated as the true copy"; "KITT's Fact Reader and Fact Writer are the read and write doors to the Fact Store" (5-docs.md takes this from the Nebula plan page, so a slide with this sentence links both the Fact Store page and the Nebula plan page in its footer); "for Project 2030 (the PlanviewOne rebuild)"; and `reports/sections/1-squire.md`: "his team (KITT, inside Portfolio Intelligence". The doors are known only from other teams' plans ("named on other teams' dependency rows"); that limit goes in the Part's "What is still unknown" card. "your team" = "his team": the deck is read by Jackson alone (Assumption 1). The "(summary)" label is explained in the footer of every content slide: "(summary) = our plain retelling of the sources" (mine, open question 9), so it is explained on the same slide. Allowed: the same meaning in everyday words. Not allowed: any meaning the source does not state.
  Check (mine): a fresh Sonnet checker (medium effort) reads every sentence as a non-technical new hire and lists each word or phrase they would need to look up; any listed word that is not explained in everyday words on the same slide fails.
- Teaching order on each content slide (deep-learn skill's lesson shape, fitted to slides; mine): the question, the plain context line, the facts as cards, then the supporting quote. Each Part ends with a "What is still unknown" card.

## Layout (my reading of pictures 3 and 4; approved by Jackson 2026-11-10 with two fixes, open question 1)
Pictures saved in the workspace: `research-notes/reference-pictures/` (layout: picture-3-layout-lecture-deck.webp, picture-4-layout-minimal-process.png; colour: picture-1-colour-ocean-slate.png, picture-2-colour-grey-blues.webp).
Typography in both layout pictures: serif headings, sans-serif body text.
From picture 3:
- Title slide: large title on the left, a small rounded label above it, a short meta block on the right (date, source line). Picture 3 has a wide photo band; the sources hold no photos, so none is used (mine).
- Roadmap slide: a thin horizontal line with dots and exactly three numbered steps (01, 02, 03), each with a note of 2-3 lines. Use (mine): the agenda, the sections grouped into three parts.
- Recap slide: title on the left with a bridge line under it ("Today, we pick up here: ..."), 3 outlined cards on the right. Use (mine): "Where to start".
- Opening question slide: one large question in quotation marks, a small note under it. Use (mine): each Part opens with the question a new team member would ask.
- Primary source slide: a centred quote of 2-5 lines with its source and a one-line caption, then two small "what to notice" cards. Use (mine): key quotes, such as the policy-to-fact-reader quote.
- Discussion prompt slide: a heading and one focused question. Use (mine): not used; the deck is read alone.
- Background: picture 3 has a soft gradient; built only from the listed colours (mine).
- Part divider: a small "Part N" label with a short rule under it, then a large section title and one line saying what the section covers.
- Recap / summary slide: title and subtitle on the left; a stack of 3 outlined, rounded cards on the right, each a short label plus a one-line note.
- Key concept slide: a stack of wide outlined cards, each split into a label on the left (italic) and its explanation on the right.
- Comparison slide ("Comparing Perspectives" in picture 3): 2-3 equal outlined cards side by side, then a full-width strip under them labelled "The axis of disagreement" (picture 3's words). Use (mine): the team list and the other disagreements.
- Sectioning (paged, grouped, sectioned): every section starts with a Part divider; the roadmap lists the parts; a Sections index jumps to any part (the index is mine, not in the pictures; it is a control like Back and Next, not a slide, so it has no pattern class).
- Two-card case slide: two outlined cards side by side. Left: the case. Picture 3 shows a title, a photo and a caption; the sources hold no photos, so this card holds the title and the facts instead (mine). Right: a bulleted card that links the case to the ideas, as picture 3's "Reading the case through today's concepts" card does; its title comes from the source's own words, or the card says "Not stated in the sources" (mine).
- Small footer text bottom left (section), page number bottom right.
From picture 4:
- A thin full-width rule near the top with a short note at each end (here: section name left, date range right).
- Numbered process: large numerals (1, 2, 3) overlapping the tops of equal tinted columns, each with a bold heading and short text. Use (mine): Slice 1 ("first build", the sources' words) and progress over time.
- Four-column process: four tinted columns in a row, shading light to darker, with an arrow at the top right, each with a heading and bullets. Use (mine): the last 30 days, one column per source plus one for what changed.
- Main block plus side cards: title and a short paragraph on the left or middle; 2-3 stacked tinted cards on the right with bold headings.
- Donut chart with a vertical timeline beside it: the sources give no shares or percentages, so no chart is drawn (mine); the vertical timeline alone is used for dated progress (mine).
- Generous white space; small page number bottom right.
Not shown in either picture (mine): slide navigation controls (Back, Next, Sections), and the source links in the footer.

## Colours (only pictures 1 and 2)
Picture 1: #0B1620 #183346 #2A5367 #537B8E #9AB7C1 #E3EDF0. Picture 2: #C5C7CC #B0B2B8 #293B47 #142834 #45505C #686D77 #8D8F97.
Roles (approved by Jackson 2026-11-10, "Darker outlines, rest as written (Recommended)", open question 3): light background #E3EDF0; text #0B1620; secondary text #45505C; dark slides (title, Part dividers) #183346 with text #E3EDF0; card fills #C5C7CC and #B0B2B8 with text #142834; secondary text #45505C and accent #2A5367 only on #E3EDF0 or #C5C7CC (4.86:1 and 4.90:1 on #C5C7CC; 3.88:1 and 3.91:1 on #B0B2B8, which fail; measured this session ˢʳᶜ); rules and outlines #9AB7C1 on dark, #686D77 on light (4.36:1 on #E3EDF0); accent #2A5367.
Measured contrast (script output in `plans/contrast.txt`): #0B1620 on #E3EDF0 15.34:1; #E3EDF0 on #183346 11.02:1; #142834 on #C5C7CC 8.98:1; #142834 on #B0B2B8 7.16:1; #45505C on #E3EDF0 6.90:1; #2A5367 on #E3EDF0 6.97:1. #537B8E as text fails 4.5:1 (3.84:1 on #E3EDF0), so it is used only for lines and shapes. Outlines (measured this session, same formula): #8D8F97 on #E3EDF0 2.71:1; #9AB7C1 on #183346 6.20:1; WCAG 2.2 SC 1.4.11 asks 3:1 only for "Parts of graphics required to understand the content" (research record 2026-11-10-wcag-2-2-sc-1-4-11-non-text-contrast-req, check PASS); #686D77 (4.36:1) is used for outlines on light slides so they pass 3:1 either way (Jackson's pick, open question 3). The 4.5:1 floor ˢʳᶜ: W3C WCAG 2.2, Success Criterion 1.4.3 Contrast (Minimum), Level AA: "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1, except for the following"; large text "Large-scale text and images of large-scale text have a contrast ratio of at least 3:1" (https://www.w3.org/TR/WCAG22/, saved and checked: battery-harness workspace/research/2026-11-10-what-are-the-wcag-2-minimum-contrast-rat, research.py check PASS). Using this floor for the deck: Jackson's pick, 2026-11-10 (open question 5).
Light content slides and dark Title/Part slides: Jackson's pick, 2026-11-10, "Dark title and Parts, light rest (Recommended)" (open question 2).

## Tech stack
One HTML file with inline CSS and JavaScript (no framework, no libraries), built by a Python 3 script; tested with Python Playwright and its installed Chromium: Python 3.14.4, Playwright 1.60.0, Chromium build 1248 (`python3 --version`, `python3 -m pip show playwright`, `ls ~/Library/Caches/ms-playwright/`, run this session ˢʳᶜ). Playwright is a tool that opens the deck in a real browser and clicks through it automatically.

## Commands
- Build: `python3 reports/deck-v2/build.py` (writes `reports/deck-v2/kitt-catch-up-slides.html`).
- Test: `python3 reports/deck-v2/tests/test_slides.py` (Python Playwright, Chromium headless; his pick "then use this").
- Coverage and quote checks: `python3 reports/deck-v2/tests/check_sources.py`.

## Project structure
- `reports/deck-v2/` (to be created) new deck, its builder and tests; `reports/deck-v2/screens/` screenshots; `reports/deck-v2/snapshots/` a copy after each passing slice.
- `reports/kitt-catch-up-slides-v1.html` the 105-slide version, kept unchanged.
- `plans/` this spec; the layout spec and the content inventory (both to be written, T1 and T2; T1, T2 and the later task numbers are the steps in `tasks/todo.md`, and "Checkpoint A" is the first point where Jackson reviews their output); `tasks/` plan and task list; `checks/` (jackson-richards/checks/) receipts.

## Code style
One self-contained HTML file, inline CSS and JS, no remote resources, CSS colour values only from the list above, each slide a `<section id="sN-M">` with a footer listing its sources. The shape of one content slide (an outline only; every bracket is filled from the content inventory, T2; the filled-in wording model is the traced example under Content rules):
```html
<section id="s[Part]-[slide]" class="slide [pattern class]" data-part="[Part name]">
  <h2>[the question this slide answers]</h2>
  <p class="context">[1-3 sentence plain context line, built from source phrases] (summary)</p>
  <div class="cards">
    <div class="card"><h3>[heading]</h3><p>[fact in everyday words] (summary)</p></div>
    <div class="card"><h3>[heading]</h3><p>[fact in everyday words] (summary)</p></div>
  </div>
  <blockquote>"[short quote, word for word]"</blockquote>
  <p class="plain">In everyday words: [the quote's meaning] (summary)</p>
  <footer class="src">Sources: <a href="[link]">[page name in everyday words]</a> [one link for every source any line on this slide rests on] · (summary) = our plain retelling of the sources</footer>
</section>
```
Rules the outline shows (mine, open question 9; approved):
- Every line on the slide that rests on a source has that source's link in the footer.
- Any quote that holds a technical term gets a `<p class="plain">` line under it in everyday words, marked "(summary)".
- Link text names the page in everyday words, taken from the source's own name for the page.
- The everyday meaning of a team term or product name (for example "ADR" or "PlanviewOne") is used only once a source states it (N5); the inventory records that source, otherwise the slide says "Not stated in the sources".
- Pattern classes, one per layout pattern above: `title`, `roadmap`, `recap` (the "Recap slide" and "Recap / summary slide" above are one pattern), `opening-question`, `primary-source`, `part-divider`, `key-concept`, `comparison`, `two-card-case`, `numbered-process`, `four-column-process`, `main-side-cards`, `vertical-timeline`. The Success criterion 5 script accepts only these.

## Testing strategy
Python Playwright, per slice and for the whole deck:
- moving between slides works: arrow keys, the Back and Next buttons, the Sections index, and each slide's own web address (its "hash", the part after # in the address) all land on the right slide;
- no overflow and no overlap with the footer at 3440x1440 and 2056x1329 only (Jackson's two screen sizes, open question 6);
- the browser reports no errors while the deck runs ("console errors"), and the file loads nothing from the internet ("no remote resources");
- every CSS colour is in the allowed list; every text/background pair measured at 4.5:1 or more;
- every content slide has a context line or "Not stated in the sources";
- all 53 source links from the source page are present;
- screenshots of every slide at each test size (the earlier "light and dark" is removed: no dark mode was asked for, mine);
- each test above is first shown failing on a known-bad sample page, with the output saved, before any slide is built (from review receipt check-kitt-deck-v2-plan-2026-11-10.md, item 8).
Not testable by script, checked another way: "simple, content first" and "matches pictures 3-4" (main agent compares screenshots to the pictures side by side and writes what matches; Jackson reviews); "understand as a new team member" (Jackson's review).

## Boundaries
- Always: after each slice passes its checks, copy the deck and builder to `reports/deck-v2/snapshots/after-<task>.html` (Jackson's pick, open question 10); facts only from the source page and its section files; quotes word for word; every slide's sources in its footer; check each slice before the next.
- Ask first: any layout not in pictures 3-4; any colour not in pictures 1-2; dropping any source point; any install.
- Never: publish or upload; git writes ("no git right now"); new research; opinion in the deck.

## Success criteria (each tied to a check)
1. All source points and all 53 source links (counted by script in `reports/kitt-catch-up.html`; recounted by review receipt check-kitt-deck-v2-spec-r2-2026-11-10.md ˢʳᶜ) appear (script: every link and every point id from the inventory is found in the deck).
2. Merged: every content slide carries at least 3 points (a point = one card, column, bullet or quote), unless the inventory gives a reason; total slide count fewer than the 105 of v1 (counted by script: 105 `<section` slides in `reports/kitt-catch-up-slides-v1.html` ˢʳᶜ); the exact target count is set in the content inventory (T2) with each merge's reason, and Jackson approves it at Checkpoint A (mine, open question 4). Check: script counts points per slide and fails below 3 without a recorded reason; inventory lists every merge and its reason.
3. Connected: every content slide opens with a context line. A fresh Sonnet checker (medium effort) reads each context line next to its source quote and records holds / does not hold; any "does not hold" fails. The count of "Not stated in the sources" lines is reported, with each one's reason; if any Part has more "Not stated" lines than sourced ones, the build stops and Jackson is told (mine, open question 4). Script check: every context line names a source that exists in the inventory.
4. Paged, grouped, sectioned: title, roadmap, a Part divider before each section, Sections index reaches every part (script).
5. Layout: every slide uses one of the patterns above (script: each slide carries a pattern class from the list); the main agent compares screenshots with pictures 3-4 side by side and writes what matches and what does not (file); Jackson approves the reference slides.
6. Simple, content first: body text at least 20px at each test size (Jackson's pick, open question 8; no source was searched for a minimum) (script); no element is only decoration (main agent's screenshot review); Jackson's review of the reference slides.
7. Colours: only the listed hexes (script parses every CSS colour); every text/background pair at or above the contrast floor (script).
8. Works: Playwright tests pass at all sizes, re-run by the main agent.
9. Plain words: the fresh checker's look-up list (Content rules, "Plain words for an onboarding person") is empty for every slide, or each listed word is explained in everyday words on that slide.
10. Understand as a new team member: each content slide's title is a question a new member would ask, and the slide answers it (fresh Sonnet checker, medium effort, records answered / not answered per slide); Jackson's final review.

## Open questions (each has my proposed answer, marked mine; nothing below is his until he says so)
1. Is my reading of pictures 3 and 4 above right? ANSWERED (Jackson, 2026-11-10): "Right, fix the two misreads (Recommended)". (note) Applied: roadmap notes 2-3 lines; the case slide's right card as in picture 3.
2. Dark Title/Part slides with light content slides: ANSWERED (Jackson, 2026-11-10): "Dark title and Parts, light rest (Recommended)".
3. Are the colour roles right? ANSWERED (Jackson, 2026-11-10): "Darker outlines, rest as written (Recommended)". (note) Outlines on light slides #686D77.
4. Merge threshold: at least 3 points per content slide; target count in the content map; stop rule for "Not stated" lines: ANSWERED (Jackson, 2026-11-10): "Keep all three as written (Recommended)".
5. Contrast floor 4.5:1 for text: ANSWERED (Jackson, 2026-11-10): "4.5:1, as the standard says (Recommended)". (note) Normal text at least 4.5:1, large text at least 3:1; #45505C and #2A5367 are never text on the #B0B2B8 card (3.88:1 and 3.91:1).
6. Test sizes: ANSWERED (Jackson, 2026-11-10): "3440x1440 and 2056x1329 are my two sizes", then "Only my two sizes". (note) The three sizes first proposed are dropped.
7. Any assumption above wrong? ANSWERED (Jackson, 2026-11-10): "Nothing dropped (Recommended)" for Assumption 3. (note) Assumptions 1, 2, 4, 5 and 6 rest on his quoted words; near-repeats may share one card with both quotes shown.
8. Smallest body text: ANSWERED (Jackson, 2026-11-10): "At least 20px (Recommended)" at each of his two screen sizes.
9. The traced example sentence's wording (including "(your team's)" for the source's "his team") and the outline's rules (a link for every source a line rests on; a plain line under any quote with a technical term; link text in everyday words; a team term's meaning only from a source; the pattern class list; the "(summary)" footer line on every content slide; context line 1-3 sentences; the fresh-checker look-up test) (all mine): right? ANSWERED (Jackson, 2026-11-10): "Rules and model as written (Recommended)". (note) The content map looks for a source that explains PlanviewOne, else "Not stated in the sources".
10. Save point after each passing slice, since there is no git: a copy at `reports/deck-v2/snapshots/after-Tn.html` ANSWERED (Jackson, 2026-11-10): "A copy after each section (Recommended)".
