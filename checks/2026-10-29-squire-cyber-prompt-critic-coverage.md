# Check: squire cyber background prompt v1 (coverage critic)

- Target: `pv-arichards/battery-harness/pv-engineering/squire-dashboard/design/background-prompt-cyber-v1.md` (read whole, 102 lines: prompt, settings, trace table, coverage table, pre-mortem).
- Brief:
  - `DECISIONS.md` decision 59, lines 134–151, every sub-bullet. Later bullets override earlier ones: gold is dropped at line 143; the palette is confirmed at line 145.
  - `GLOSSARY.md` (read whole).
- Images: `/Users/andre.richardson/Documents/squire-inspo/`. `find -newermt "2026-10-29 22:55"` returns 37 files.
  - Opened whole with Read: the four attached (`(8) Instagram.jpeg`, `Luxury Cosmic Backgrounds Pack … (33 Im_.jpeg`, `Digital Art 033.jpeg`, `1.jpeg`).
  - Also opened: `Instagram.jpeg`, `Inside Kakao — Brenden.jpeg`, `766034217881292249.jpeg`, `_ (2).jpeg`, `Intersecciones en fractales.jpeg`, `Futuristic Energy Pathway.jpeg`, `318981586079737891.jpeg`.
  - Teardown: `design/inspo-batch2-teardown-2026-10-29.md` (read whole).
- Checker: independent critic subagent. Did not write the prompt. Did not edit it. No credits used, no images generated.
- Date: 2026-10-29

## Verdict: HOLDS WITH FIXES

The scene paragraph covers every point in decision 59, uses the glossary terms, and drops gold, zodiac and glow. The big problem is a reference pick:

- Image 2, `Luxury Cosmic …`, is visually the same picture as the old star-chart reference `pin-D.jpg`. Both are 736×1313, and I viewed both. The bytes differ (`cmp`), so it is a re-save, not the same file.
- It is an astrology and tarot asset. It shows gold filament sunbursts, a blue nebula wash, two chart discs built from measuring grids, and no tunnel.
- So it pulls toward the exact look decision 59 replaces. It also models measuring rings leading, which inverts the "system rings lead" bullet at line 146.

Lesser problems:

- The panels risk reading as dashboard cards behind the glass.
- Glitch sits in one panel only, instead of breaking the rings themselves.
- The structure is drawn only in hairlines, which frosted glass will blur away.
- The heading "虚空観測" is the writer's own text.

## Point table

Status key: COVERED, WEAK (present but under-weighted or ambiguous), MISSING, INVENTED (writer's own pick), RISK (covered in words, but a reference or phrase works against it).

| # | Decision-59 point | Status | Evidence | Minimal fix |
|---|---|---|---|---|
| 1 | Giant cut-off system leads, near layer, read first (line 144) | COVERED in words; RISK from image 2 | Prompt sentence 2 ("one giant star system ... frame edges cut through it"). But image 2 shows **two** equal cut-off discs (full view), which invites two giants instead of one. | Swap image 2 (see "Reference picks"). In words, add "the largest thing in the frame, filling about half of it". |
| 2 | Its rings recede into a tunnel toward an off-centre far point, never mid-frame (line 144) | COVERED; the side is INVENTED | "recede like a tunnel toward a far vanishing point in the upper-right third". The giant on the left and the point at the upper right are [Judgment], labelled in the trace table. Decision 59 says only "off-centre, never mid-frame". | Keep, but list both placements in "Questions for you" as the writer's picks, not Andre's. |
| 3 | Linked smaller systems fill the space between (line 144) | COVERED | "dozens of smaller star systems ... linked by thin, subtle constellation lines" | none |
| 4 | System rings lead (brighter silver-white, on top); measuring rings quieter steel underneath (line 146) | COVERED in words; RISK from image 2 | Text: "crisp silver-white" against "quieter steel-gray ... beneath". Image 2's discs are polar grids with straight grid lines (full view), which is measuring-ring structure presented as the lead layer. | Swap image 2. Add "the system rings sit on top and are clearly brighter". |
| 5 | Fractal both ways (line 139) | COVERED | Nesting sentence plus "lace-fine and repeating at every scale"; glossary definition of "Fractal" | none |
| 6 | Instrument marks in the ring bands (line 138; glossary) | COVERED; one glossary item missing | "range scales, degree ticks, crosshairs and tiny rectangular readout blocks of numerals". The glossary also lists "index marks". | Optional: add "index marks". |
| 7 | Shapes: nested squares with right-angle circuit paths; polygons on rings as construction lines; no circle lattice or spiral (line 150) | COVERED | Construction-geometry sentence matches the glossary term word for word. No lattice, spiral, mandala or sacred-geometry words appear in the scene paragraph. | none |
| 8 | Flat hairlines at depth: near sharp, far fainter and smaller; no thickness, metal or 3D (line 147) | COVERED in words; RISK from image 1 | "flat, matte 2D hairline ... sharp and brighter up close, finer and fainter with distance". Image 1 is a shallow-focus render with blurred dots and motion-streaked particles (full view). | Add "in focus edge to edge" to the scene paragraph. Its "ignore" list already names the streaks, but not the blur. |
| 9 | Panels: three to five large slices or blocks, each filled differently, all four fillings (lines 142, 148) | COVERED; the count of four is INVENTED but within range | One panel per filling: patterns with seals; a ring slice; water, rock and mist photo; Japanese text | none for coverage. See rows 10–12. |
| 10 | Panels "glitch and combine with other shapes" (line 134); glitch as "fragmented, offset slices" | WEAK | Only one panel combines with the rings ("a displaced slice of the rings"). The rings themselves never glitch. In the batch, glitch shows up as broken, dashed rings (`Instagram.jpeg`, full view) and pixel columns (`Digital Art 033`, full view). | Add "where a panel crosses a ring, the ring breaks and jumps sideways; some rings run as broken, dashed arcs". |
| 11 | Panels must not read as dashboard parts (glossary: "Fragmented panel ... avoid card, tile (those are dashboard parts)") | RISK | Four rectangular "blocks" behind rectangular frosted panes will read as misaligned UI cards. | Change "Four bold Japanese fragmented panels" to "four bold fragmented slices: long thin strips and stepped, jagged-edged blocks, cut on a slight slant, never card-shaped". |
| 12 | The giant system reads first, not the panels | WEAK in weighting | The panels take about 75 of the 296 scene words, the longest single sentence, and one holds a full photograph, which is the highest-contrast content in the frame. | Add "the slices together cover about a fifth of the frame and stay quieter than the giant system". |
| 13 | Heading "虚空観測" | INVENTED | Trace table row: "[Judgment], not Andre's words". Decision 59 asks for "Japanese text blocks", not a heading. A legible heading in the background also competes with the dashboard's real headings. [Inference] The phrase reads as "void observation" (虚空 = empty sky, 観測 = observation); I did not look it up in a dictionary this session. | Ask Andre. Until he answers, write "a vertical column of small Japanese text" with no quoted heading. |
| 14 | Cold palette: near-black, navy only in the deepest shadows, steel and silver-white, one pale icy-blue accent, not neon cyan (lines 143, 145) | COVERED in words; RISK from images 2 and 3 | Palette sentence is correct. Image 2 has heavy gold sunbursts and dots (full view). Image 3 is about 40% cream paper plus a red sun (full view, eyeballed). | Swap image 2. For image 3, add "the slices are dark, with no paper, cream or red". |
| 15 | No gold (line 143) | COVERED in the scene paragraph; RISK | The scene paragraph has no gold. The reference paragraph names gold ("not its gold"), and the coverage table's claim that "gold" is absent holds only for the scene paragraph. | The image 2 swap removes most of the gold source. |
| 16 | No glow; flicker only (line 140) | COVERED in words; RISK | "Matte, unlit". Image 2's gold stars glow softly; image 1's central burst is luminous haze (full views). | Covered by the swap and the image 1 ignore list. Optional: "no bright spots". |
| 17 | Void: near-black, faint cold-gray haze, sparse dust (line 149) | COVERED in words; RISK of too much haze | Image 1's haze is a large bright gray plume over about half the frame (full view), not "faint". | Reword image 1's role to "its darkness, dust and readout blocks; keep the haze much fainter than in image 1". |
| 18 | Star-map metaphor carried over (line 135) | COVERED | Star systems and constellation lines | none |
| 19 | Reads as cyberpunk + void, not a star chart | WEAK | The scene words that point to a star chart: "star systems", "constellation lines", "concentric", "degree ticks". The cyber words are circuit squares, readouts and panels. Image 2 tips the balance back to a star chart. The writer avoided "chart" and "zodiac" (good). | Swap image 2. Add the ring-glitch phrase from row 10. Add "like a technical scan of deep space" next to "precise technical drawing". |
| 20 | Readable from afar behind frosted glass | WEAK | Every structure is a hairline. Frost blurs hairlines first, so the giant system and tunnel survive only if they also have tonal mass (areas of light and dark). | Add "the near rings are brightest and crowd closer together as they recede, so the tunnel reads as a bright-to-dark funnel even when blurred". |
| 21 | Settings: 1k | Note | 1k will be upscaled at 1440 wide and soften the hairlines. That is fine for a test only. The final needs at least 2880 wide (earlier critique; pixels per tier [Unverified]). | Add "final at 4k". |
| 22 | Reference limit [Unverified] | Already sourced elsewhere | `design/background-prompt-draft.md` line 225 cites the Higgsfield help page, fetched in an earlier session: "up to 14" references for Pro. | Cite that line instead of [Unverified]. |
| 23 | Out of scope (whole look, UI half of the panels, rail, bento, flicker) | Correctly left out | Coverage table rows; decision 59 lines 136, 140, 151 | none |

## Reference picks

| # | Attached | Fits? | Recommendation |
|---|---|---|---|
| 1 | `(8) Instagram.jpeg` | Yes, with risks: the darkness, dust and two small readout grids fit. The haze is heavy and the render is shallow-focus. | Keep. Narrow its role (rows 8 and 17). |
| 2 | `Luxury Cosmic … (33 Im_.jpeg` | **No.** It is the old pin-D picture: astrology and tarot, gold sunbursts, nebula, two equal chart discs led by measuring grids, flat, no tunnel. | **Replace with `Instagram.jpeg`.** Broken, dashed concentric rings around a dark void, vertical drop lines, cold black with scratches and haze (full view). It carries the system-rings-around-a-void look, recession, and ring glitch in one image. Its role: "its broken rings around a dark centre and its drop lines; not its gold dust stream". The writer rejected it for that dust stream while attaching image 2, which carries far more gold, so that reasoning is inconsistent. |
| 3 | `Digital Art 033.jpeg` | Yes, and it is the only one of its kind: the teardown counts 1 of 37 Japanese glitch-panel images. High risk of cream and red leaking. | Keep. Add the "dark slices, no paper, cream or red" guard. The writer's fallback (drop it and use words only) is right. |
| 4 | `1.jpeg` | Yes: nested squares, right-angle circuit lines, gray-white on black. | Keep. |
| — | `Inside Kakao — Brenden.jpeg` | The writer's rejection is justified: a square grid tunnel would fight the ring tunnel. | Not attached. |
| — | `318981586079737891.jpeg` | Best structure in the batch (a giant cut-off system with smaller systems inside and beside it, lace-fine), but on a white ground and in many colours. | Not attached: the colour-leak risk is too high. |
| — | `766034217881292249.jpeg` | The writer's rejection is justified: zodiac glyphs, plus a planet in the middle. | Not attached. |

## Questions for you (for the orchestrator to relay to Andre)

1. Keep the writer's heading "虚空観測" ("void observation"), or have the panel carry unheaded Japanese text? Suggested: unheaded.
2. Giant system on the left with its far point in the upper-right third (the writer's pick)? Suggested: keep, since it leaves the right side calmer behind the panes.
3. Swap reference image 2 from `Luxury Cosmic` (the old star-chart look) to `Instagram.jpeg` (broken rings around a void)? Suggested: yes.
