# Check receipt: Squire research round 2

Checked 2026-10-29 by an independent fact checker (did not write the files, did not edit them). Method: I fetched every URL myself with curl (all returned HTTP 200), stripped the HTML, normalized quote marks, dashes and spacing, and searched for each quote as a whole string. For each rule I read the surrounding page text to see whether the one-sentence rule claims more than the quote. Status words: FOUND = quote on page. UNREADABLE = page did not give readable text to me. MATCHES = rule is within what the quote says (or the same page says it). OVERSTATES = rule says more than the quote.

## awards-trends-2026.md

| # | Quote(s) | Rule | Note |
|---|---|---|---|
| 1 | FOUND (page prints "Design : 40% points" with a space before the colon; formatting only) | MATCHES |  |
| 2 | FOUND (page shows a score table; label-value pairing rebuilt from column order, not a verbatim string) | MATCHES |  |
| 3 | FOUND (same: table values, not verbatim label strings) | OVERSTATES | Says winners "often score lowest" on accessibility from two sites; Cartier (#2, accessibility 8.00) is a counter-example in the same file. |
| 4 | FOUND (1 quote) | OVERSTATES | Page lists SEVEN criteria: content, structure and navigation, visual design, functionality, interactivity, innovation, overall experience. |
| 5 | FOUND (1 quote) | MATCHES |  |
| 6 | UNREADABLE | UNREADABLE | Winner names and year not checkable; page is a JavaScript shell. Only a summarizer (WebFetch) reported them, which is not a verbatim check. |
| 7 | FOUND (3 quotes) | MATCHES |  |
| 8 | FOUND (1 quote) | OVERSTATES | "Apple states no shared trait" is an absence claim. The page only gives a one-line intro plus one definition per category; it never says winners share nothing. |
| 9 | FOUND (1 quote) | MATCHES |  |
| 10 | FOUND (the "..." skips a hyphenated list; both halves are on the page) | OVERSTATES | Page marks Tide Guide "winner" only under Visuals and Graphics. Under Interaction it is listed without the winner label. |
| 11 | FOUND (1 quote) | MATCHES |  |
| 12 | FOUND (1 quote) | MATCHES |  |
| 13 | FOUND (1 quote) | MATCHES |  |
| 14 | FOUND (1 quote) | MATCHES |  |
| 15 | FOUND (1 quote) | MATCHES |  |
| 16 | FOUND (no quote; listing and tech tags checked on the pages) | MATCHES |  |
| 17 | FOUND (1 quote) | MATCHES |  |
| 18 | FOUND (1 quote) | MATCHES |  |
| 19 | FOUND (1 quote) | MATCHES |  |
| 20 | FOUND (1 quote) | MATCHES |  |
| 21 | FOUND (1 quote) | OVERSTATES | The quote is only about choosing a material by meaning, not color. The settings half is elsewhere on the page, and the page says the glass adapts to those settings; it does not say developers "must" make it respond. |
| 22 | FOUND (1 quote) | MATCHES |  |
| 23 | FOUND (1 quote) | OVERSTATES | Source says nine or fewer is "recommended" and lists weak hierarchy as a risk. It does not say bento works "only" with those. |
| 24 | FOUND (1 quote) | MATCHES |  |
| 25 | FOUND (1 quote) | MATCHES |  |
| 26 | FOUND (1 quote) | MATCHES |  |
| 27 | FOUND (1 quote) | MATCHES |  |
| 28 | FOUND (1 quote) | MATCHES |  |
| 29 | FOUND (1 quote) | MATCHES |  |
| 30 | FOUND (1 quote) | OVERSTATES | NN/g tested stock-style company photos (people, settings), not abstract scene art; and the quote only covers checking for errors. Trust and suspicion points are real but sit in other sentences. |
| 31 | FOUND (1 quote) | OVERSTATES | Page says "up to four times faster" and warns that breaking basic paradigms hurts usability. It does not say the speed-up happens "only when" patterns stay intact. |
| 32 | FOUND (1 quote) | MATCHES |  |
| 33 | FOUND (1 quote) | MATCHES |  |
| 34 | FOUND (2 quotes) | OVERSTATES | No fetched quote or text supports "visible focus" as a WCAG 2.2 item; the new-in-2.2 page has focus-not-obscured (AA) and focus appearance (AAA). 24x24 is on the page; 4.5:1 is quoted. |
| 35 | FOUND (1 quote) | MATCHES |  |

Totals: 34 FOUND, 0 NOT FOUND, 1 UNREADABLE; 25 MATCHES, 9 OVERSTATES (an UNREADABLE finding is not counted as MATCHES; see below).

## craft-hiring-2026.md

| # | Quote(s) | Rule | Note |
|---|---|---|---|
| F1 | FOUND (1 quote) | MATCHES |  |
| F2 | FOUND (1 quote) | MATCHES |  |
| F3 | FOUND (1 quote) | MATCHES |  |
| F4 | FOUND (1 quote) | MATCHES |  |
| F5 | FOUND (1 quote) | MATCHES |  |
| F6 | FOUND (1 quote) | MATCHES |  |
| F7 | FOUND (1 quote) | MATCHES |  |
| F8 | FOUND (1 quote) | MATCHES |  |
| F9 | FOUND (1 quote) | MATCHES |  |
| F10 | FOUND (1 quote) | MATCHES |  |
| F11 | FOUND (1 quote) | MATCHES |  |
| F12 | FOUND (1 quote) | MATCHES |  |
| F13 | FOUND (1 quote) | MATCHES |  |
| F14 | FOUND (1 quote) | MATCHES |  |
| F15 | FOUND (1 quote) | MATCHES |  |
| F16 | FOUND (1 quote) | MATCHES |  |
| F17 | FOUND (1 quote) | MATCHES |  |
| F18 | FOUND (1 quote) | MATCHES |  |
| F19 | FOUND (1 quote) | MATCHES |  |
| F20 | FOUND (1 quote) | MATCHES |  |
| F21 | FOUND (1 quote) | MATCHES |  |
| F22 | FOUND (1 quote) | MATCHES |  |
| F23 | FOUND (1 quote) | MATCHES |  |
| F24 | FOUND (1 quote) | MATCHES |  |
| F25 | FOUND (1 quote) | MATCHES |  |
| F26 | FOUND (1 quote) | OVERSTATES | Quote says stories are "more persuasive and more likely to generate buy-in", not that they "win" it. |
| F27 | FOUND (1 quote) | MATCHES |  |
| F28 | FOUND (1 quote) | MATCHES |  |
| F29 | FOUND (1 quote) | MATCHES |  |
| F30 | FOUND (1 quote) | MATCHES |  |
| F31 | FOUND (1 quote) | MATCHES |  |
| F32 | FOUND (1 quote) | MATCHES |  |
| F33 | FOUND (1 quote) | MATCHES |  |
| F34 | FOUND (2 quotes) | MATCHES |  |
| F35 | FOUND (1 quote) | MATCHES |  |

Totals: 35 FOUND, 0 NOT FOUND, 0 UNREADABLE; 34 MATCHES, 1 OVERSTATES (an UNREADABLE finding is not counted as MATCHES; see below).

## glass-scene-motion-2026.md

| # | Quote(s) | Rule | Note |
|---|---|---|---|
| 1 | FOUND (1 quote) | MATCHES |  |
| 2 | FOUND (1 quote) | MATCHES |  |
| 3 | FOUND (1 quote) | MATCHES |  |
| 4 | FOUND (1 quote) | MATCHES |  |
| 5 | FOUND (1 quote) | MATCHES |  |
| 6 | FOUND (1 quote) | MATCHES |  |
| 7 | FOUND (1 quote) | MATCHES |  |
| 8 | FOUND (1 quote) | MATCHES |  |
| 9 | FOUND (1 quote) | MATCHES |  |
| 10 | FOUND (1 quote) | MATCHES |  |
| 11 | FOUND (page shows a link where the quote has the word GlassEffectContainer) | MATCHES |  |
| 12 | FOUND (1 quote) | MATCHES |  |
| 13 | FOUND (1 quote) | MATCHES |  |
| 14 | FOUND (second quote is on the openreplay page cited in #13, not on the MDN URL) | MATCHES |  |
| 15 | FOUND (1 quote) | MATCHES |  |
| 16 | FOUND (1 quote) | MATCHES |  |
| 17 | FOUND (1 quote) | MATCHES |  |
| 18 | FOUND (1 quote) | MATCHES |  |
| 19 | FOUND (1 quote) | MATCHES |  |
| 20 | FOUND (1 quote) | MATCHES |  |
| 21 | FOUND (1 quote) | MATCHES |  |
| 22 | FOUND (1 quote) | MATCHES |  |
| 23 | FOUND (1 quote) | MATCHES |  |
| 24 | FOUND (1 quote) | MATCHES |  |
| 25 | FOUND (1 quote) | MATCHES |  |
| 26 | FOUND (1 quote) | MATCHES |  |
| 27 | FOUND (1 quote) | MATCHES |  |
| 28 | FOUND (2 quotes) | MATCHES |  |
| 29 | FOUND (page prints "true / false" with spaces) | MATCHES |  |
| 30 | FOUND (page renders the backticked word as plain text) | MATCHES |  |
| 31 | FOUND (1 quote) | MATCHES |  |
| 32 | FOUND (1 quote) | MATCHES |  |
| 33 | FOUND (1 quote) | MATCHES |  |
| 34 | FOUND (2 quotes) | MATCHES |  |

Totals: 34 FOUND, 0 NOT FOUND, 0 UNREADABLE; 34 MATCHES, 0 OVERSTATES (an UNREADABLE finding is not counted as MATCHES; see below).

## Grand totals

| File | Findings | FOUND | NOT FOUND | UNREADABLE | MATCHES | OVERSTATES |
|---|---|---|---|---|---|---|
| awards-trends-2026.md | 35 | 34 | 0 | 1 | 25 | 9 |
| craft-hiring-2026.md | 35 | 35 | 0 | 0 | 34 | 1 |
| glass-scene-motion-2026.md | 34 | 34 | 0 | 0 | 34 | 0 |

Note: awards #6 is UNREADABLE for both quote and rule, so it is counted in UNREADABLE and in neither MATCHES nor OVERSTATES.

## Problems list: every NOT FOUND / UNREADABLE / OVERSTATES

NOT FOUND: none. Every quote was located on its page (nine needed a formatting note, see table).

- **awards-trends-2026.md #3: OVERSTATES.** Says winners "often score lowest" on accessibility from two sites; Cartier (#2, accessibility 8.00) is a counter-example in the same file. Fix: "Two of the three Awwwards sites I opened (A24 6.80, Lando Norris 7.00) had accessibility as their lowest dev score; Cartier did not (8.00). Copy the motion, not the accessibility."
- **awards-trends-2026.md #4: OVERSTATES.** Page lists SEVEN criteria: content, structure and navigation, visual design, functionality, interactivity, innovation, overall experience. Fix: "judge on seven criteria".
- **awards-trends-2026.md #6: UNREADABLE.** Winner names and year not checkable; page is a JavaScript shell. Only a summarizer (WebFetch) reported them, which is not a verbatim check. Fix: re-check in a real browser, or mark both the quote and the 2025/2026 winners [Unverified] until then.
- **awards-trends-2026.md #8: OVERSTATES.** "Apple states no shared trait" is an absence claim. The page only gives a one-line intro plus one definition per category; it never says winners share nothing. Fix: "Apple defines each of the six categories separately (Interaction: ...) and frames the awards as recognizing 'innovation, ingenuity, and technical achievement'."
- **awards-trends-2026.md #10: OVERSTATES.** Page marks Tide Guide "winner" only under Visuals and Graphics. Under Interaction it is listed without the winner label. Fix: "The 2026 ADA Visuals and Graphics winner, Tide Guide (also listed in the Interaction category), is a data app."
- **awards-trends-2026.md #21: OVERSTATES.** The quote is only about choosing a material by meaning, not color. The settings half is elsewhere on the page, and the page says the glass adapts to those settings; it does not say developers "must" make it respond. Fix: "Apple says glass adapts when people turn on reduce-transparency or increase-contrast, and to pick materials by meaning, not by the color they give." Or add a second quote for the settings sentence.
- **awards-trends-2026.md #23: OVERSTATES.** Source says nine or fewer is "recommended" and lists weak hierarchy as a risk. It does not say bento works "only" with those. Fix: "A freeCodeCamp guide recommends nine or fewer boxes and warns uniform grids can lose visual hierarchy."
- **awards-trends-2026.md #30: OVERSTATES.** NN/g tested stock-style company photos (people, settings), not abstract scene art; and the quote only covers checking for errors. Trust and suspicion points are real but sit in other sentences. Fix: "NN/g found AI images did not lower trust when users did not know they were AI, but users reacted negatively when they suspected AI; check AI images for errors." Drop "scene art" or mark it [Inference].
- **awards-trends-2026.md #31: OVERSTATES.** Page says "up to four times faster" and warns that breaking basic paradigms hurts usability. It does not say the speed-up happens "only when" patterns stay intact. Fix: "Google found users spotted key elements up to 4x faster, and warns that breaking basic interaction paradigms hurts usability."
- **awards-trends-2026.md #34: OVERSTATES.** No fetched quote or text supports "visible focus" as a WCAG 2.2 item; the new-in-2.2 page has focus-not-obscured (AA) and focus appearance (AAA). 24x24 is on the page; 4.5:1 is quoted. Fix: drop "visible focus", or cite WCAG 2.4.7 from its own page.
- **craft-hiring-2026.md #F26: OVERSTATES.** Quote says stories are "more persuasive and more likely to generate buy-in", not that they "win" it. Fix: "Frame the work as a story about the user. Stories are more persuasive and more likely to generate buy-in."

## Not checked (so treat as [Unverified])

- Browser-version numbers in glass findings 12, 15, 25, 26 (Chrome/Safari/Firefox versions, MDN Baseline dates): I checked only the global-usage percentages on caniuse (97.08, 73.94, 92.9, 88.25), which match. Version numbers and "widely available since" dates were not individually matched.
- Rule sentences that say "for Squire" are recommendations; I checked only the factual parts.
- Awards #29: "light mode reads better" is on the NN/g page summary, not in the chosen quote. Awards #19, #26, #28, craft #24: the claim is supported by the same page but not by the quoted sentence. I rated these MATCHES; the researcher could add a second quote.
- Craft file notes that its quotes came through a summarizing extractor. I re-checked them against raw page text; all are present.
- Webby awards #6 and the 2025/2026 winners: a WebFetch summarizer says the quote and winners are on the page, but I could not read the page text myself (JavaScript shell; headless Chrome would not run here). Fail closed: UNREADABLE.

## Fixes applied

Applied 2026-10-29 by the fixing agent (not the checker). Quotes and URLs were not changed. Only rule sentences, one marker and formatting notes were edited. These fixes are themselves UNCHECKED until a separate agent re-reads them.

awards-trends-2026.md:
- #3: rule reworded to "Two of the three Awwwards sites I opened (A24 6.80, Lando Norris 7.00) had accessibility as their lowest dev score; Cartier did not (8.00). Copy the motion, not the accessibility."
- #4: "six criteria" changed to "seven criteria" and the seven are listed.
- #6: marked "[quote not verbatim-checked: page is JavaScript-rendered]". The fads table row that cited #6 now says the Pentagram Archive win is not verbatim-checked.
- #8: "Apple states no shared trait across winners..." replaced with "Apple defines each of the six categories separately and frames the awards as recognizing 'innovation, ingenuity, and technical achievement'."
- #10: rule now says Tide Guide is the 2026 Visuals and Graphics winner, "also listed in the Interaction category", and that Apple praises its clear full-screen charts. The Liquid Glass and time-of-day claims were removed from this rule (time-of-day color stays in #11, which has its own quote).
- #21: rule reworded to "Apple says glass adapts when people turn on reduce-transparency or increase-contrast, and to pick materials by meaning, not by the color they give." Added a note that the settings half is on the same page, outside the quote.
- #23: rule reworded to "A freeCodeCamp guide recommends nine or fewer boxes in a bento grid and warns uniform grids can lose visual hierarchy."
- #30: rule reworded to the receipt's fix; added that NN/g tested stock-style company photos, that applying it to scene art is [Inference], and that the quote covers only the error check.
- #31: "but only when familiar patterns stayed intact" replaced with "and warns that breaking basic interaction paradigms hurts usability".
- #34: "visible focus" dropped. Rule now lists 4.5:1 and 24x24, and names the new-in-2.2 items as focus not obscured (AA) and focus appearance (AAA).
- Formatting notes added: #1 (page prints "Design : 40% points"), #2 and #3 (score-table values rebuilt from column order), #10 ("…" skips a hyphenated list).

craft-hiring-2026.md:
- F26: "Stories win buy-in." replaced with "Stories are more persuasive and more likely to generate buy-in."

glass-scene-motion-2026.md (formatting notes only; no rule changes, none were needed):
- #11: page shows a link where the full sentence has the word GlassEffectContainer.
- #14: second quote is on the openreplay page cited in #13, not on the MDN URL.
- #29: page prints "true / false" with spaces.
- #30: page renders the backticked word as plain text.

Not done: the "Not checked" items above (browser version numbers; second quotes for awards #19, #26, #28, #29 and craft #24) were not acted on, because they need new fetches.
