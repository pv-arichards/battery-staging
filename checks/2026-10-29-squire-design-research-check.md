# Check receipt: Squire design research (2026-10-29)

Checker: independent agent, did not write the files. Research files were not edited.
Files checked, each read in full:
1. layout-hierarchy-2026-10-29.md (25 findings)
2. aesthetics-2026-10-29.md (25 findings, F1 to F25)
3. navigation-maps-motion-2026-10-29.md (24 findings; the file has no number 5)
(All under /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/design/research/)

How I checked: I fetched every finding's URL this session and asked for the quote word for word. The fetch tool summarizes pages with a small model, so for those pages "FOUND" means that tool returned the quote as written on the page. The one exception is the Stephen Few PDF (findings 4, 13, 21 of file 1): the tool could not read it, so I unpacked the downloaded PDF bytes myself and found all three sentences. That PDF drops apostrophes ("whats"), which I allowed.
Allowed differences only: whitespace, curly vs straight quotes, dropped PDF apostrophes. Where a quote stops before the page sentence ends (a period where the page has a comma), I still count it FOUND and say so.
Not checked: quotes in the "Conflicts", "Risks" and font-table sections are not findings. I did not fetch the MAK URL in aesthetics Risk 2. Where a plain-sentence rule leans on another sentence on the same page, I note it; I treat it as MATCHES only if I saw that other sentence on the page.

## File 1: layout-hierarchy

| # | URL (short) | Quote | Claim | Note |
|---|---|---|---|---|
| 1 | nngroup progressive-disclosure | FOUND | MATCHES | |
| 2 | nngroup progressive-disclosure | FOUND | MATCHES | |
| 3 | nngroup progressive-disclosure | FOUND | MATCHES | |
| 4 | berkeley WhyMostDashboardsFail.pdf | FOUND | MATCHES | Verified from raw PDF bytes; PDF drops the apostrophe in "what's". Tool could not read the PDF. |
| 5 | nngroup complex-application-design | FOUND | MATCHES | |
| 6 | nngroup visual-hierarchy-ux-definition | FOUND | MATCHES | |
| 7 | apple layout.json | FOUND | MATCHES | |
| 8 | nngroup dashboards-preattentive | FOUND | MATCHES | |
| 9 | apple widgets.json | FOUND | MATCHES | |
| 10 | apple widgets.json | FOUND | OVERSTATES | Quote covers only sparse vs dense. "Small tiles show one thing, big tiles add layers" is not in the quote and I did not find it. |
| 11 | apple widgets.json | FOUND | MATCHES | Page uses a curly apostrophe. |
| 12 | nngroup visual-hierarchy-ux-definition | FOUND | MATCHES | |
| 13 | berkeley PDF | FOUND | MATCHES | Raw bytes; the red-icon context is on the page. |
| 14 | nngroup gestalt-proximity | FOUND | MATCHES | |
| 15 | apple layout.json | FOUND | MATCHES | Page uses curly apostrophes. |
| 16 | apple typography.json | FOUND | MATCHES | |
| 17 | apple typography.json | FOUND | OVERSTATES | Quote is part of a longer sentence and is about thin weights only. "Limit typefaces" is not in the quote. |
| 18 | refactoringui building-your-color-palette | FOUND | OVERSTATES | Quote is about limiting the palette (colors). Claim also says "sizes". |
| 19 | nngroup ten-usability-heuristics | FOUND | MATCHES | |
| 20 | nngroup complex-application-design | FOUND | MATCHES | |
| 21 | berkeley PDF | FOUND | MATCHES | Raw bytes; "doesnt" in PDF. "Elegance ... simplicity" sentence is next to it. |
| 22 | data.europa.eu chart-junk guide | FOUND | MATCHES | "Within reason" sentence also found. |
| 23 | nngroup aesthetic-usability-effect | FOUND | MATCHES | The "mask UI problems" part is a different sentence on the same page (found). |
| 24 | nngroup icon-usability | FOUND | MATCHES | "Keep words visible" comes from another sentence on the same page (found). |
| 25 | apple sidebars.json | FOUND | MATCHES | Both sentences found. |

Totals file 1: FOUND 25, NOT FOUND 0, UNREADABLE 0. MATCHES 22, OVERSTATES 3.

## File 2: aesthetics

| # | URL (short) | Quote | Claim | Note |
|---|---|---|---|---|
| F1 | japanhousela ma | FOUND | MATCHES | |
| F2 | wikipedia Ma_(negative_space) | FOUND | OVERSTATES | Quote says the emptiness is "full of possibilities". "Carries weight equal to the content" is not in it. |
| F3 | utsubo japanese-web-design-style-guide | FOUND | MATCHES | Second sentence quoted in note also found. |
| F4 | fireart japanese-minimalism | FOUND | MATCHES | |
| F5 | pen-online kanso | FOUND | MATCHES | |
| F6 | wikipedia Shibui | FOUND | MATCHES | |
| F7 | wikipedia Japanese_aesthetics | FOUND | MATCHES | Sentence is in the Yugen section. |
| F8 | columbia jaanus seigaiha | FOUND | MATCHES | |
| F9 | tokyoweekender wagara | FOUND | MATCHES | File already flags this as a lifestyle source. |
| F10 | vam O486043 | FOUND | MATCHES | |
| F11 | ngv monyo kimono | FOUND | MATCHES | Sentence is in the asanoha entry. "Six-pointed" and "growth" wording is not in the quote. |
| F12 | ngv monyo kimono | FOUND | OVERSTATES | Quote says strong structure. "Long life" is not in the quote. |
| F13 | alphabettes marikosaji | FOUND | MATCHES | "Delicate balance between creativity and legibility" also found. |
| F14 | wikipedia Sacred_geometry | FOUND | MATCHES | |
| F15 | whipplemuseum 9990 | FOUND | OVERSTATES | Quote describes one print ("Each print shows a circle divided into the zodiac signs"). Claim says eighteenth-century star atlases in general. |
| F16 | lindahall Pardies | FOUND | MATCHES | |
| F17 | accessibility.psu.edu colortexture | FOUND | MATCHES | "Almost illegible" in Risks also found. |
| F18 | docs.tabler.io background-patterns | FOUND | MATCHES | |
| F19 | w3 contrast-minimum | FOUND | MATCHES | Quote stops where the page continues ", except for the following"; the plain sentence leaves out the exceptions (large text, logos). Not a wrong claim, but incomplete. |
| F20 | uxdesigninstitute dark-mode | FOUND | MATCHES | Muted-accent advice and "overly intense and visually jarring" also found. |
| F21 | openfontlicense official text | FOUND | MATCHES | |
| F22 | github CatharsisFonts/Cormorant | FOUND | MATCHES | |
| F23 | github NDISCOVER/Cinzel | FOUND | MATCHES | Tool returned it without the final period. |
| F24 | github adobe-fonts/source-sans | FOUND | MATCHES | Quote begins mid-sentence ("Source Sans is a set of..."). |
| F25 | github productiontype/Newsreader | FOUND | MATCHES | Quote is a fragment of a longer sentence. |

Totals file 2: FOUND 25, NOT FOUND 0, UNREADABLE 0. MATCHES 22, OVERSTATES 3.

## File 3: navigation-maps-motion (findings 1-4 and 6-25; there is no finding 5)

| # | URL (short) | Quote | Claim | Note |
|---|---|---|---|---|
| 1 | nngroup icon-usability | FOUND | MATCHES | |
| 2 | nngroup vertical-nav | FOUND | MATCHES | Quote is about growth. "More entries, scans faster" is on the same page. |
| 3 | apple sidebars.json | FOUND | MATCHES | |
| 4 | w3 apg disclosure | FOUND | MATCHES | aria-expanded and Enter/Space also on page. |
| 6 | w3 focus-not-obscured-minimum | FOUND | MATCHES | |
| 7 | nngroup modal-nonmodal-dialog | FOUND | MATCHES | |
| 8 | w3 apg dialog-modal | FOUND | MATCHES | Page is for modal dialogs; the file already says the non-modal use is an inference. |
| 9 | w3 apg dialog-modal | FOUND | OVERSTATES | Page describes Escape for a modal dialog. "Must close it" for a non-modal panel is not what the page says, and finding 9 does not flag that (only the Conflicts section does). |
| 10 | w3 apg dialog-modal | FOUND | MATCHES | |
| 11 | w3 content-on-hover-or-focus | FOUND | MATCHES | Hoverable and persistent rules found. Page sentence continues after "focus". |
| 12 | nngroup search-visible-and-simple | FOUND | OVERSTATES | Quote found. But "type-in box, not a link" is only the page's advice for homepages; for interior pages the page allows a search link. Claim says every page. |
| 13 | eagereyes graphs-hairball | FOUND | MATCHES | Page says this about node-link diagrams. |
| 14 | pubmed 26357186 | FOUND | MATCHES | "As intuitive as blur" also found. |
| 15 | w3 use-of-color | FOUND | MATCHES | |
| 16 | w3 non-text-contrast | FOUND | MATCHES | |
| 17 | w3 target-size-minimum | FOUND | MATCHES | Page continues ", except when:"; spacing is one of the exceptions. |
| 18 | w3 dragging-movements | FOUND | MATCHES | Page adds "unless dragging is essential". |
| 19 | w3 apg treeview | FOUND | MATCHES | Quote belongs to the Down Arrow key. Home and End also on page. |
| 20 | w3 pause-stop-hide | FOUND | MATCHES | |
| 21 | w3 animation-from-interactions | FOUND | MATCHES | Level AAA and essential-motion exemption confirmed. |
| 22 | apple motion.json | FOUND | MATCHES | Page uses a curly apostrophe. "Make motion optional." also found. |
| 23 | nngroup animation-purpose-ux | FOUND | MATCHES | Page has "it can signal to users the direction..."; the file's quote is a part of that. |
| 24 | nngroup animation-duration | FOUND | MATCHES | Page has a comma, not a period, after "ms". 100 ms and 200-300 ms figures also found. |
| 25 | arxiv 2009.02634 | FOUND | MATCHES | Interview study of 20 practitioners and "useful depending on the context" confirmed. |

Totals file 3: FOUND 24, NOT FOUND 0, UNREADABLE 0. MATCHES 22, OVERSTATES 2.

## Overall

- Findings checked: 74 (25 + 25 + 24).
- Quote FOUND: 74. NOT FOUND: 0. PAGE UNREADABLE: 0.
- Claim MATCHES: 66. OVERSTATES: 8.

## Findings that are NOT FOUND, UNREADABLE or OVERSTATES

NOT FOUND: none. UNREADABLE: none (the Few PDF was unreadable to the fetch tool but I read it from the raw file).

OVERSTATES, with the fix for each:
1. File 1, finding 10: "small tiles show one thing, big tiles add layers" is not in the quote. Fix: cut that half, or add a quote that says it.
2. File 1, finding 17: "limit typefaces" is not in the quote. Fix: cut it, or add a quote for it.
3. File 1, finding 18: "sizes" is not in the quote (palette only). Fix: say "colors" only.
4. File 2, F2: "weight equal to the content" is not in the quote. Fix: say the empty area is part of the work.
5. File 2, F12: "long life" is not in the quote. Fix: say "strong structure" only.
6. File 2, F15: one museum print is stretched to "eighteenth-century star atlases". Fix: say "one star-atlas print shows a circle divided into zodiac signs".
7. File 3, finding 9: Escape rule comes from the modal-dialog page, stated as "must" for a non-modal panel. Fix: mark it [Inference] in finding 9 itself, and say "the pattern lists Escape".
8. File 3, finding 12: "type-in box, not a link" holds for homepages only. Fix: say every page should have search, with a type-in box on the homepage and complex pages.

Minor, not counted above: file 2 F19 leaves out the page's exceptions to 4.5:1; several quotes end where the page sentence continues.

## Fixes applied after this check (2026-10-29)
All 8 OVERSTATES findings were reworded in their files to claim only what the quote says: file 1 findings 10, 17, 18; file 2 F2, F12, F15; file 3 findings 9 (now marked [Inference]) and 12. Quotes and URLs unchanged.
