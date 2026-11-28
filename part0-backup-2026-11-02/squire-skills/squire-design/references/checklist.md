# Anti-overwhelm review checklist (23 items)

Score every item pass or fail, with the evidence you saw. A fail on a blocker item (marked BLOCKER) stops release.
Items 1, 2, 3, 11, 12 and 13 are blockers in the research file.

Source key:
- PVDS: Planview Design System docs, https://design.planview.com, cited by doc path.
- NNg: Nielsen Norman Group articles, cited by URL.
- WCAG: W3C WCAG 2.2 Understanding pages, https://www.w3.org/WAI/WCAG22/Understanding/<slug>.html
- LOCAL: a locally installed skill, secondary authority only.
- [opinion]: no authoritative source gives this exact number or rule. It needs Andre's approval (see SKILL.md, section "Needs Andre's approval").

How to use it: open the page at 1280 by 800, then at 320 wide, then with keyboard only. Run the scripts first
(`scripts/check_contrast.py`, `scripts/check_copy.py`), then work down the list. Do not mark an item pass from memory
of the design. Say what you measured.

Scoring template to paste into the review:

    | # | Item | Result | Evidence |
    |---|------|--------|----------|

## 1. Five-second test (BLOCKER)
- Pass: after 5 seconds a person can say what the page is, what needs them, and where to click first.
- Test: show the first screen for 5 seconds, then ask the three questions. In a solo review, cover the page, uncover it, and write the three answers from the first screen only.
- Source: LOCAL design-critique "First Impression Scan" (S); NNg how users read, https://www.nngroup.com/articles/how-users-read-on-the-web/

## 2. First screen holds only the header, Needs you, and topic headers (BLOCKER)
- Pass: at 1280 by 800, the first screen shows no content beyond the header, the Needs you strip, and topic headers.
- Test: load at 1280 by 800 with no scrolling. List every block you can see.
- Source: [opinion]. NNg dashboards say a dashboard is read "at a glance, on a single screen", https://www.nngroup.com/articles/dashboards-preattentive/
- Known tension with item 4: an open topic shows its items. Record which rule wins in the review.

## 3. Needs you has at most 5 visible rows, each with a named action (BLOCKER)
- Pass: no more than 5 rows visible. More items sit behind one "Show N more" control. Each row names a verb for Andre and links to its source.
- Test: count visible rows with the strip collapsed. Read each row title for a verb and a named owner or counterpart.
- Source: NNg chunking, https://www.nngroup.com/articles/chunking/ gives a range of about 3 to 6 and warns against arbitrary caps. The cap of 5 is [opinion] (open decision O2).

## 4. Topics are collapsed by default except those with new items, and every collapsed header carries a one-line state
- Pass: topics with no new items start collapsed. Every topic header shows a one-line current state.
- Test: load with sample data that has a mix of new and old topics. Read the headers collapsed.
- Source: NNg accordions, https://www.nngroup.com/articles/accordions-on-desktop/ (headings must describe the panel content); PVDS `/components/section/section`. The "open if new" default is [opinion].

## 5. No more than 2 disclosure levels deep
- Pass: from the page, no content needs more than two reveals (for example topic, then item).
- Test: for each block, count the clicks to the deepest content. Check no collapse sits inside a collapse inside a collapse.
- Source: NNg progressive disclosure, https://www.nngroup.com/articles/progressive-disclosure/ ("beyond two levels typically have low usability").

## 6. At most 1 badge per row, counters 1 to 99 plus, no red unless genuinely overdue
- Pass: no row has two badges. Counters are digits, 1 to 99, then "99+". The critical (red) counter appears only for overdue items.
- Test: query rows for badge count. Check counter text.
- Source: PVDS `/components/data-display/badge`, `/components/data-display/counter`; NNg indicators, https://www.nngroup.com/articles/indicators-validations-notifications/

## 7. No more than 3 type sizes visible at once, one H1
- Pass: at most 3 distinct font sizes in rendered text, and one H1.
- Test: collect computed font sizes of all visible text. Count distinct values.
- Source: NNg visual hierarchy, https://www.nngroup.com/articles/visual-hierarchy-ux-definition/
- Known conflict: the PVDS scale has four styles in use here (H1 18, Title 12, Regular 13, Small 11). Following PVDS exactly fails this item. A fail here is a source conflict, not a coding error. Andre decides which source wins.

## 8. Body measure is 50 to 75 characters, never more than 80
- Pass: paragraph lines hold 50 to 75 characters.
- Test: render a long paragraph in the reading container and count characters on each line. Do not trust the CSS `ch` unit: a "0" is wider than an average letter, so 70ch held 92 characters in a test.
- Source: NNg chunking (50 to 75); WCAG 1.4.8 (80 maximum, AAA), https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html

## 9. Every line starts with an information-carrying word
- Pass: titles and bullets open with the subject or the verb, not "There is", "Update:", or "Note that".
- Test: read the first two words of every row and heading.
- Source: NNg F-pattern, https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content-discovered/; NNg inverted pyramid, https://www.nngroup.com/articles/inverted-pyramid/

## 10. One accent color, and status colors appear only with text labels and only for status
- Pass: one accent (primary500). Risk and work status always carry a text label. No other decorative color.
- Test: list the distinct non-neutral colors in use. Check each status color has a word beside it.
- Source: NNg visual hierarchy (about 2 primary and 2 secondary colors); PVDS `/foundation/colors/color-system`; WCAG 1.4.1, https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html

## 11. Text contrast at least 4.5:1 and UI and graphics at least 3:1, in light and in dark (BLOCKER)
- Pass: `scripts/check_contrast.py` exits 0 for every theme present, and no color is used on screen that the script does not cover.
- Test: run the script. Then search the page CSS for any color not defined as a token.
- Source: WCAG 1.4.3, https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html; WCAG 1.4.11, https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html. Do not round.
- Note: the hex values are placeholders because PVDS publishes none. Rerun when real values replace them.

## 12. Visible keyboard focus on every interactive element, and targets at least 24px (BLOCKER)
- Pass: Tab reaches every control in a sensible order, each shows a focus ring, collapsed content is not reachable, and every visible control is at least 24 by 24 CSS pixels.
- Test: tab through the whole page. Measure bounding boxes of visible links and buttons.
- Source: WCAG 2.4.7, https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html; WCAG 2.5.8, https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html; PVDS `/foundation/utilities/states` (2px inside border).

## 13. Works at 320px width and with WCAG text-spacing overrides (BLOCKER)
- Pass: at 320 CSS pixels wide there is no horizontal page scroll. With line height 1.5, paragraph spacing 2x, letter spacing 0.12 and word spacing 0.16 (times font size), no text is clipped.
- Test: resize to 320. Compare scrollWidth to clientWidth. Inject the spacing overrides and look for clipped overflow.
- Source: WCAG 1.4.10, https://www.w3.org/WAI/WCAG22/Understanding/reflow.html; WCAG 1.4.12, https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html

## 14. Motion is limited to 150 to 300 ms expand and fade, and is off for reduced motion
- Pass: only expand, collapse, chevron rotate (150 ms) and fade (300 ms) animate. A `prefers-reduced-motion: reduce` rule disables them. No entrance animation on load.
- Test: read the CSS transitions and animations. Emulate reduced motion and confirm nothing moves.
- Source: PVDS `/foundation/utilities/motion`; WCAG 2.3.3, https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html (AAA; PVDS has no reduced-motion rule).

## 15. No decoration
- Pass: no icon that does not clarify, no gradient, no all-caps outside the section Title style, no numbered markers unless the content is a sequence.
- Test: list every icon, gradient, and uppercase string. Justify each or fail.
- Source: PVDS `/components/list/list-item` (icons "should not be used as simple decorations"); LOCAL frontend-design (S).

## 16. Squint test shows exactly one primary region and calm grouping
- Pass: blurred, the Needs you strip is the only strong region and the groups are visible.
- Test: apply a blur filter of about 6 px, or squint, and describe what stands out.
- Source: NNg visual hierarchy, https://www.nngroup.com/articles/visual-hierarchy-ux-definition/

## 17. Every truncated string has a full-text route
- Pass: any ellipsis or clipped text has a tooltip or a details view. Preferably nothing truncates.
- Test: search for `text-overflow`, `line-clamp`, and fixed `max-width` on text.
- Source: PVDS `/foundation/utilities/overflow`.

## 18. Loading, empty and error states exist for each block and use direct, short copy
- Pass: each block has a loading skeleton, an empty state, and an error state with a Refresh button. Error copy states what happened, the cause, and the fix.
- Test: load each state view. Read the copy.
- Source: PVDS `/components/widgets/widget` ("Include different states"), `/components/feedback/empty-state`, `/content/writing-guidelines/user-feedback`.

## 19. Copy follows PVDS voice
- Pass: sentence case, active voice, simple tense, no exclamation points, no "successfully", no em dashes, dates as "Jan 1, 2024".
- Test: run `scripts/check_copy.py` on the data and on the rendered text, then read the copy for sentence case and active voice, which a script cannot judge.
- Source: PVDS `/content/writing-guidelines/grammar-and-mechanics`, `/content/writing-guidelines/date-conventions`, `/content/writing-guidelines/user-feedback`, `/content/writing-guidelines/terminology`.

## 20. Reference areas are reachable but absent from the first screen, and each tab shows at most one screenful before "Show more"
- Pass: reference tabs sit below the feed. Each tab shows a limited first set of rows, then a "Show more" control.
- Test: scroll to the tabs. Count rows on first view for each tab.
- Source: NNg progressive disclosure; PVDS `/components/navigation/horizontal-tab-group`. "One screenful" and the row count are [opinion].

## 21. Questions to ask: at most 3 per meeting, each one sentence with a "why now" line
- Pass: no meeting lists more than 3 questions. Each is one sentence, front-loaded with the topic, and carries a why-now line and a source.
- Test: count per meeting. Read each.
- Source: NNg chunking (range) and front-loading guidance. The cap of 3 is [opinion] (open decision O2). The rule that a question must add a missing viewpoint has no design source (gap 8).

## 22. Heading-only read tells the story of the day
- Pass: reading only the headings and topic header states top to bottom conveys what needs Andre and what is moving.
- Test: extract headings and sub labels. Read them in order without the body.
- Source: LOCAL information-architecture (S).

## 23. Duplication check: each fact has one home
- Pass: a fact appears in full in one place. Elsewhere it is a short teaser that links to it.
- Test: pick three facts from Needs you and confirm each appears in full only once.
- Source: LOCAL information-architecture (S).
