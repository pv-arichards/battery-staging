# Check: squire background prompt, draft 1 (coverage critic)

- Target: `pv-arichards/battery-harness/pv-engineering/squire-dashboard/design/background-prompt-draft.md` (read whole, 110 lines, including its trace table and coverage list)
- Sources opened this session: all 12 images in `scratchpad/refs/` (each opened whole with Read); crops `d1019-a`, `pD-b`; `design/reference-visual-teardown.md` (whole); `checks/2026-10-29-squire-reference-teardown-check.md` (whole); `design/inspo-2026-10-29.md` lines 53–57 (Andre's background choices); `DECISIONS.md` lines 100–125 (decisions 49–56).
- Checker: independent critic subagent. Did not write the draft. Did not edit it. No images generated, no Higgsfield credits used.
- Date: 2026-10-29

## Verdict: HOLDS WITH FIXES

The draft covers every shared trait and all seven missed traits in some form, keeps to "symbols only", and has a real pre-mortem. It does not fail outright. But six problems would push the result away from the references or the rules:

1. **Constellations are under-weighted.** Andre names them first. The prompt puts them in the last sentence of the first paragraph, gives no count, and its grammar ("thousands of tiny star dots ... linked into gold constellation stick figures") asks for every dot to be linked. That is pin-A's net of links, not the separate stick figures seen in d1019 (about 8–12), pin-D (5–6) and d1224 (dozens).
2. **Sacred geometry rests on one device.** The only sacred-geometry phrase is "eight- and twelve-pointed star polygons ... drawn flat", which are free-floating. The references draw their polygons *inside* the rings: H's large hexagram has its points on a ring and long chords run across the disc; F has triangles inside circles; G and H have inscribed squares; D has a 12-sided band with concentric hatching; E has a vesica (pointed-oval lens) and a pentagram inside a wheel. None of these are named. Note: the teardown does **not** name a "flower of life"; the nearest it gets is A's overlapping offset circles and E's vesica. Adding a flower of life would be an invented trait.
3. **The silver layer can take over, and gold dust goes missing.** The prompt gives silver "the spokes, grid and dust" and names silver first in the colour paragraph. Measured by area, that hands silver most of the bright pixels. Crop d1019-a shows the dust in d1019 is gold flecks; only the spokes are silver. In pin-D the dust is white and gold mixed. Silver-cream is also outside the palette (decision 49: navy, steel blue, gold), and steel blue is missing from the colour grade line.
4. **There is a colour-drift risk toward green and purple.** "Other arcs stay dull" with antique gold on navy is exactly how d1019's arcs turn "dull olive" (teardown d1019 Light). A "steel-blue wash" can drift to pin-A's teal. pin-H is attached, and its ground is violet. Decision 50 bans green; decision 49 bans purple.
5. **The middle of the frame risks the open look of pin-B.** pin-D's layout (two discs, one in each corner) leaves "a diagonal open band" of star field only (teardown pin-D Camera). With the pole at the upper left and the second chart at the lower right, a 16:9 frame puts that band across the centre. The prompt sets no density floor beyond "detail fills the whole frame". The densest references are 18–23% ink cover; pin-B is 4.7%.
6. **The reference picks contradict the draft's own reasons.** It drops d1224 for its fake labels but keeps pin-H, which carries far more script plus numbers *and* a violet ground. That is two binding rules broken, against one for d1224.

Smaller issues: "embossed" (raised) next to "pressed into the paper" (sunken) conflict, and raking light on raised foil draws edge shadows, which is the volume the references never show. "Every line is ... even in width" can be read as every line the same weight, which fights the heavy accent ring. Dotted rings are missing. The "dozen small star diagrams, each a nest of hairline rings" risks twelve small bullseyes, which is the plain-concentric failure repeated. "Near the upper left" is too vague for a crop made with object-fit: cover (the browser setting that scales the image to fill the screen and crops the overflow).

## Trait table

Status key: COVERED, WEAK (present but under-weighted or ambiguous), MISSING, INVENTED (not in the references), CONFLICT (fights a rule or another phrase).

| # | Trait | Status | Evidence image | Minimal fix |
|---|---|---|---|---|
| 1 | Dark ground | COVERED | all 12 | none |
| 2 | Hairline-thin lines | COVERED | d1019, d1224, D | none |
| 3 | Gold as the main line colour / gold as hero | WEAK | d1019, d1224, F, H | In paragraph 2 name gold first: "Muted antique gold foil leads: rings, symbols, polygons, constellations and most star dust. A fainter, quieter second ink of pale silver-blue carries only the spokes and grid." |
| 4 | Two-tone hairlines (missed trait 1) | COVERED, but silver is given too much | d1019-a (silver spokes, gold dust), pD-b | Move "dust" out of silver. Dust becomes "gold flecks, with a few silver ones". |
| 5 | Extreme weight contrast (missed trait 2) | COVERED; one phrase conflicts | d1019 (heavy ring 1/105), H (1/75) | Replace "Every line is flat, even in width" with "every line keeps one width along its whole length" so the accent rings stay legal. |
| 6 | 100+ converging spokes, dark dusty core (missed trait 3) | COVERED | d1019 full and d1019-a | none |
| 7 | Crossing systems (missed trait 4) | COVERED | d1224, A, D, E | Add "constellation links and long straight chords cut across the rings" so it is more than arcs crossing arcs. |
| 8 | Uneven ring bundles (missed trait 5) | COVERED | D (pD-b), H | none |
| 9 | Chart bigger than the frame (missed trait 6) | COVERED | d1019, D, H | none |
| 10 | No volume (missed trait 7) | CONFLICT with "embossed" plus "low glancing light" | all 11 line images; d1019 shows glints with no edge shadows | Change "embossed foil" to "foil stamped flush into the card, with no visible ridges or shadows; the raking light catches only the foil's mirror sheen". Keep Andre's word "embossed" only if he confirms (see Questions). |
| 11 | Constellation stick figures | WEAK (placed last, no count, grammar asks for a net) | d1019 (8–12), D (5–6), d1224 (dozens) | Move constellations to sentence 3 as their own sentence: "Two dozen gold constellation stick figures, each of four to nine stars joined by straight hairlines, with a brighter star at each joint, stride across the rings and the gaps between charts." Keep dust as a separate sentence. |
| 12 | Star field in 3+ sizes, starbursts | COVERED | d1019, d1224, D | Add "in three sizes, a few with eight fine rays" (d1224 starbursts). |
| 13 | Inscribed polygons and sacred geometry | WEAK (only free-floating star polygons) | H (hexagram, square, chords), F (triangles in circles), G (square), D (12-sided band), E (vesica, pentagram wheel) | Replace the polygon sentence with: "Inside the rings sit sacred-geometry figures in gold line: hexagrams and triangles with their points on a ring, inscribed squares, long straight chords, a twelve-sided band with fine concentric hatching, and a pointed-oval lens where two circles overlap. Eight- and twelve-pointed star polygons repeat at many sizes." |
| 14 | Ring bands with ticks and symbol roundels | COVERED | H (roundels, ticks), E (tick ring) | none for the symbols. Density is handled in row 15. |
| 15 | Band density standing in for the dropped text | WEAK | H (text-packed bands), G (glyph bands) | Add "the bands are packed: fine ticks every degree, longer every fifth, dotted rows and hatched strips", so the bands do not go bare once the words are gone. |
| 16 | Dotted and stippled rings | MISSING | d1019 (dotted rows along arcs, d1019-b), E (dotted rings and spokes), d4756 (dashed band) | Add "dotted rings run alongside the solid ones". |
| 17 | Several centres at several scales | COVERED, but the "dozen ring nests" risks the bullseye look | D (free filament sunbursts), E (tethered satellites), H (12 roundels) | Change to "six to eight smaller star systems at three sizes, each different: a filament sunburst, one with an inscribed hexagram, one tethered by a straight line to a ring". |
| 18 | Filament sunburst hubs | MISSING | D (pD-a, pD-d: silver-cream wavy filaments, gold core) | Covered by the row 17 fix ("filament sunburst"). |
| 19 | Engraved sky grid (odd pick: blue atlas) | COVERED | d4756 | none. Draw it in steel blue (row 24). |
| 20 | Star shapes at many sizes, flat gold line (odd pick: mosque ceiling) | COVERED | d6979 | none |
| 21 | Gold leaf catching light on a soft wash (odd pick: gold-leaf painting) | COVERED; the existing guard is right | d3584 (big leaf discs) | Use the draft's own fallback now: "a few tiny flecks of gold leaf". d3584's discs are the largest gold areas in the set and would become focal points. |
| 22 | Foil reacting to light | COVERED | d1019 | none |
| 23 | Glow or bloom | Correctly left out | A, E, G | none (matches Andre's camera choice and decision 55) |
| 24 | Colour rules: navy, steel blue, gold | CONFLICT (silver-cream is a fourth colour; steel blue is missing from the grade) | decision 49; d1019 and D show the silver | Make the hairlines "pale silver-blue" and the grid "steel-blue hairline". Grade line: "ink navy, steel blue, muted antique gold; pale silver-blue hairlines only". |
| 25 | No green | RISK | d1019's "dull olive" arcs | Add "the unlit foil reads as dark bronze, never olive". |
| 26 | No purple | RISK from pin-H as a reference | pin-H ground #291920 plum | Drop pin-H from the references (row 31). |
| 27 | Symbols only, no words or numbers | COVERED in text; RISK from the references | H (degree numbers, script), d1019 (fake labels) | Keep the wording. Fewer text-heavy references (row 31). |
| 28 | Camera: near-flat, sharp edge to edge | COVERED; RISK from d1019 as a reference | d1019 is oblique with bokeh at its top left | Keep "f/11, sharp edge to edge". If the test shows blur, say "no blur anywhere". |
| 29 | Overall complexity (F, G, H, d1224 level) | WEAK | F 18%, G 22.5%, H 19%, d1224 10.8% ink; B 4.7% | Replace "Detail fills the whole 16:9 frame" with "No patch of plain navy anywhere; every part of the frame holds at least four layers (grid, rings, stars, constellations), including the space between the two charts." This follows E's "every region has 5 or more distinct elements". |
| 30 | Invented traits | Minor: "100mm lens" and the exact 8/12-point counts are not from the references; both are harmless | — | none needed. Do not add a flower of life, which the teardown does not name. |
| 31 | Reference set | Weak pick | see below | Attach d1019 + d1224 + pin-D. Hold pin-H in reserve. |
| 32 | 16:9 behind glass, object-fit: cover | WEAK placement | — | Say "the pole sits about one-fifth in from the left and one-quarter down; nothing important within the outer twentieth of any edge". |

## Reference set recommendation

Attach **dark-1019995015638970044**, **dark-12244230231577014** and **pin-D**.

- **d1019** (keep): the material, the silver spokes against the gold rings, the dusty core and the one heavy ring. Risk: it is oblique with bokeh. The prompt's "f/11, sharp edge to edge" is the guard.
- **d1224** (add, replacing pin-H): Andre's own dark-mode target (decision 51). It is the best example in the set of the constellations-and-complexity he names first: dozens of stick figures, arcs from off-frame centres crossing a polar grid, the 100+ hairline burst, and starbursts in 2–3 sizes. Gold and white on black, so it breaks no colour rule. Risk: scattered fake labels. That is one broken rule, against pin-H's two.
- **pin-D** (keep): two charts mostly off-frame, ring bundles, filament sunbursts, a 12-sided band and constellations in the gap. Risk: silver leads and the ground is slate. The re-weighted colour paragraph (rows 3 and 24) is the guard.
- **pin-H** (hold in reserve): the best example of inscribed polygons and symbol roundels, but violet plus packed script and degree numbers. Use it only if a test run comes back with weak geometry and no purple or text problems, and then with "no violet" kept in the words.
- Not recommended: F (equations, numerals and gears risk the "looks like math" rejection); E and G (glow, brown and amber); A (glow, teal); B (too sparse); the three odd picks (Andre chose one trait each, carried in words).

## Composition for use as a background

- At 1440×900 with object-fit: cover, a 16:9 image is scaled to 1600 wide and loses about 80 px on each side. Taller or wider windows crop the top and bottom instead. The pole and the second chart need a stated position away from the edges (row 32).
- The upper-left fan is the brightest, busiest part of the image, and it sits behind the icon rail and the first panes (decisions 50, 54). This is not a reason to cut detail. Decision 53 already covers text readability with a tint or heavier frost per pane. The dark core at the pole is a natural quiet spot. Placing it behind the brand or rail is an option to raise later; do not trade complexity for it now.
- "Photographed as a full-bleed sheet" with a tilt can bring in a card edge, a desk or vignetting. Add "the card runs past every edge; no table, no card edge, no vignette".
- Output size: for 1440 on a high-density screen, the final needs to be at least 2880 wide. The draft already flags this as [Unverified] per tier. That is correct.

## Questions for you (for the orchestrator to relay to Andre)

1. "Embossed" means raised foil, which under raking light can draw edge shadows (the volume the references avoid). Keep "embossed", or switch to "flush-stamped foil"? Default: flush-stamped.
2. Silver-blue hairlines are not in the navy, steel blue and gold palette, but d1019 and pin-D use them. Allow them as a quiet second ink? Default: yes, as pale silver-blue, below gold.
3. Swap pin-H for d1224 in the reference images? Default: yes.

---

## v2 re-check (2026-10-29)

- Target: `design/background-prompt-draft.md` lines 1–148 (version 2: Variants A and B, settings, trace table, coverage list, section 5 "Critic claims checked", pre-mortem). Read whole.
- I compared it again with all 12 images, which were opened whole earlier this session, plus crops d1019-a and pD-b. Measurements are from the teardown (d1019 lines 26–27, pin-H line 171) and the check (rows 1–2).
- No credits used, no images generated.

### Verdict: HOLDS WITH FIXES

Most fixes landed and nothing is newly invented. Two phrases now work against the references ("bare foil between" and the off-frame pole), and one ratio is set too low.

### Fixes from the first pass: landed or not

| First-pass row | Fix | v2 status |
|---|---|---|
| 11 Constellations | Own early sentence, with a count | LANDED ("Two dozen ... four to nine stars each", sentence 2 of the body) |
| 13 Sacred geometry inside the rings | Inscribed figures, vesica, chords | LANDED ("Inside and on the rings ... hexagrams, triangles and squares with points on a ring, a pentagram in a wheel, a twelve-sided band, a pointed-oval lens ..., long chords"). Each item traces to H, F, G, E or D. No flower of life. |
| 3, 4 Gold leads; dust mostly gold | Re-weight the inks | LANDED ("Muted antique gold leads: ... most star dust"), matching crop d1019-a |
| 24 Palette | Second ink inside the palette | LANDED ("pale steel blue ... spokes and grid"; colour line "ink navy, grey steel blue, antique gold") |
| 25 No olive | Dark bronze | LANDED |
| Issue 4 No teal | "grey steel blue" | LANDED |
| 16 Dotted rings | "some dotted" | LANDED |
| 17, 18 Varied systems, filament sunburst | Six varied systems | PARTLY. Only 2 of the 6 are described ("a filament sunburst, one tethered to a ring"). The other 4 default to whatever the model draws, which risks plain bullseyes. |
| 29 Density floor | No plain navy anywhere | LANDED ("Every patch holds grid, rings, stars and links") |
| 5 One width along the stroke | Reword | LANDED ("Lines keep one width") |
| 10 Volume from "embossed" | Flush foil, or guards | LANDED as two variants. A: "embossed only a hair, lines fine and shadowless". B: "flush ... only ... mirror sheen". |
| 21 Gold-leaf size | "tiny flecks" | LANDED |
| 31 Reference set | d1019 + d1224 + pin-D | LANDED, with pin-H held back |
| Composition: no card edge | "paper running past every edge" / "cropped inside the sheet" | LANDED |
| 15 Packed bands | Dense ticks | NOT LANDED, and now reversed (see fix 1) |
| 12 Three star sizes | "in three sizes" | NOT LANDED (cut for length) |
| 32 Pole position | Inset from the corner | REJECTED for "just past the top-left corner" (see fix 2) |

### The writer's rejections

| Rejection | Justified? | Why |
|---|---|---|
| Flower of life (critic 1 M4) | Yes | Not in the teardown or the images. |
| "Planisphere" (critic 1 M3) | Yes | Its fix is stated directly instead. |
| Hexagram-holding system (row 17) | Yes | It would repeat the figures sentence. |
| "Nothing important within the outer twentieth" (row 32) | Yes, partly | My wording was too broad: it could be read as banning lines near the edges, which fights missed trait 6. The point that still stands is focal points, not lines; it is folded into fix 2. |
| Pole "just past the top-left corner" instead of inset (row 32) | No, as written | It breaks missed trait 3. In d1019 the pole is inside the frame (teardown: about x=120, y=370 of 736×1308). Its 2 gold rings show, and the spokes bunch into the fan and stop short of a visible dark, dusty core (crop d1019-a). With the pole off-frame, the bunching and the core are off-frame too. Yet the prompt still asks for "ending short of a dark, star-dusted core", which contradicts itself: the model must either drop the core or move the pole back in. |
| "Longer every fifth" (row 15) | The cut is fine; the replacement is not | "bare foil between" literally asks for empty space between ticks and roundels. pin-H's bands are packed edge to edge (full image, crop pH-b). The intent ("no words") can be kept in positive terms without asking for emptiness. |
| "Three sizes" (row 12) | Weak | Three words. d1019 (five-point stars in about 3 sizes), d1224 (starbursts in 2–3 sizes) and pin-D (dots in 3 sizes) all vary star size. The writer's own fallback admits the risk. |
| "Three times hairline width" (missed trait 2 softened) | No, too low | Measured ratios: d1019's heavy ring 7 px against 2 px rings (about 3.5x) and 1 px spokes (7x); pin-H 21 px against 3–4 px thin lines (5–7x). "Three times" is at or below the lowest measured ratio. At 2k it may show no contrast at all, which is the writer's own pre-mortem item. |

### Newly invented

None found. "Pentagram in a wheel" is pin-E; "squares with points on a ring" is G and H; "two dozen" fits d1224's dozens of figures; "tiny gold-leaf flecks" is Andre's d3584 pick, scaled down.

### Attached set and role sentence, checked against the images

- **Image 1 d1019, "foil and light":** fits. The image shows foil glints and dull arcs on pebble-grain card. One gap: "only for its foil and light" also tells the model to ignore d1019's spoke fan, dusty core and heavy ring, which the prompt then asks for in words. Minor fix: "for its foil, light and spoke fan".
- **Image 2 d1224, "constellations and crossing lines":** fits. The full image shows dozens of gold stick figures with disc nodes, and long arcs from off-frame centres crossing a polar grid. The label risk is correctly logged, with a one-change fallback.
- **Image 3 pin-D, "off-frame charts, ring bundles and filament sunbursts":** fits. The full image and crop pD-b show two discs about two-thirds off-frame, bundles of 3–4 tight rings, and silver-cream filament hubs. The note that its corners mirror the prompt's layout is correct.

### Minimal fixes (both variants unless noted)

1. Replace "each with one simple zodiac or planet symbol, bare foil between" with "each with one simple zodiac or planet symbol, the ticks packed tight, with no letters or numbers". This keeps "no words" without asking for empty bands.
2. Pole: "its pole sits just inside the top-left corner, so the fan of over a hundred hairline spokes bunches and stops short of a dark, star-dusted core, partly in frame". If the coordinator keeps the off-frame pole, delete "ending short of a dark, star-dusted core" so the prompt stops contradicting itself. Either way it is the coordinator's call; flagged, not overridden.
3. "three times hairline width" becomes "five times hairline width, still fine" (measured 5–7x; the writer's own fallback).
4. Add "in three sizes" after "most star dust" (3 words). Pay for it by cutting "drawn flat" from the star-polygon sentence; "flat" is already carried by "Lines keep one width" and the foil wording.
5. Variant B: add "sharp throughout" after "f/11". Variant A has it, B does not, and reference image 1 has a soft, out-of-focus top left.
6. Optional: "Six smaller star systems, each different, ..." (2 words) to keep the 4 undescribed systems from defaulting to bullseyes.
7. Optional: image 1 role becomes "for its foil, light and spoke fan".

Net length change for fixes 1–5: about +12 words. The writer's named cut candidate, which is Andre's call, still stands.

### Questions for you (for the orchestrator to relay)

1. Pole just inside the corner, so the dark core and the bunched fan show, or keep it off-frame and drop the core phrase? Suggested: just inside.
2. Heavy rings at five times the hairline width, which is the measured ratio, instead of three? Suggested: five.
