# KITT deck v2: Jackson's asks, word for word

The rules every helper works from are now the approved spec `plans/deck-v2-spec.md` and `tasks/todo.md`. Keep this file for his asks only. The "Done when" list below (D1-D7) is the old one, kept as a record; where it differs from the spec (for example the old test sizes), the spec wins (Jackson's answers, 2026-11-10).

## Jackson's asks, exact (answers record, session dbd0ca46)
1. "create it as a paged organized grouped sectioned structured slide presentation using playwright to ensure it looks and functions as it should. im looking for simple design that focuses more on the content presentation and the ability for me to und it as a new team member"
2. "some of these slides could have been combined to not waste page space."
3. "much of this is just quotes but nothing connects anything or explains their context. can you not do that without fabrication?"
4. "i have sent two images to show what i want for the color scheme and two for the slide layout" / "the layout pics i didnt send for their color. i sent 2 for the color 1 and 2"
5. "Python Playwright" -> "then use this". Earlier: "Yes; reads allowed (Recommended)" (nothing published or uploaded).

## Done when (OLD, replaced by the spec's Success criteria 1-10; kept as a record)
- [ ] D1 Slides merged: no slide holds a single short point; related points share a slide in cards or columns. Check: fact checker reads every slide; slide count reported.
- [ ] D2 Every content slide opens with a 1-2 sentence "what this means / how it connects" line, marked "(summary)", built only from a link a source states; or says "Not stated in the sources". Check: test (line present) + fact checker (each line traced to its source quote).
- [ ] D3 No fact, link or quote outside reports/kitt-catch-up.html and reports/sections/*.md. Check: fact checker; link-coverage test (all 53 source links kept).
- [ ] D4 Layout uses only patterns from pictures 3 and 4: title + meta, 01-02-03 roadmap, "Part N" dividers, label|explanation cards, side-by-side comparison cards with a disagreement strip, numbered process columns, main block + side cards. Check: screenshots looked at by the main agent.
- [ ] D5 Colours only from pictures 1 and 2 (#0B1620 #183346 #2A5367 #537B8E #9AB7C1 #E3EDF0 #C5C7CC #B0B2B8 #293B47 #142834 #45505C #686D77 #8D8F97). Check: test parses every CSS colour; contrast >= 4.5:1 measured.
- [ ] D6 Works: navigation, hash per slide, no overflow or footer overlap at 1280x800 and 390x844, no console errors, no remote resources. Check: Python Playwright test; the main agent re-runs it.
- [ ] D7 Local file only; nothing published; no git; no installs. Check: main agent.

## Not in scope
New research; .pptx; publishing; changes to the source page or section files.

## Drift check (OLD, not used)
Replaced: every task is checked against the spec's Success criteria 1-10 and the acceptance criteria in `tasks/todo.md`.
