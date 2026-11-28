# Check: squire reference visual teardown

- Target: `pv-arichards/battery-harness/pv-engineering/squire-dashboard/design/reference-visual-teardown.md` (read whole, 266 lines)
- Images: `scratchpad/refs/` (12 files, every one opened whole with Read)
- Checker: independent subagent. Did not write the teardown. Did not edit it.
- Date: 2026-10-29

## Verdict: PASS WITH FIXES

The per-image descriptions are mostly accurate. All 12 measured background colours, gold medians and ink-cover figures reproduce with my own independently written Swift script; the largest gap is 0.3 points of ink cover. The fixes needed are:
- one row of the cross-cut counts table contradicts its own list,
- two rows have wrong membership,
- the heavy-line fractions are understated about 2x, which matters for a prompt,
- a few vocabulary and outlier lines are off,
- the teardown never states plainly the two-tone hairline system that drives the "fine gold linework" look.

## WRONG and CAN'T TELL items

| # | Where | Claim | Mark | What is actually there / correction |
|---|---|---|---|---|
| 1 | d1019 line weight | Heavy foreground ring 4–5 px (1/160) | WRONG | Column profile at x=368 crosses the ring at y≈1157–1164: 7 bright px (values 185–218, background ~28). That is ~6–7 px, ≈1/105 of width. |
| 2 | pin-H line weight | Heavy ring about 10 px (1/150) | WRONG | 4x crop at (500,1340) shows the heavy ring band ~21 px wide in original pixels, ≈1/75 of width. Thin lines are confirmed at 3–4 px. |
| 3 | Failed-outputs table, line thickness | Heaviest line about 1/150 (H) to 1/160 (d1019) | WRONG | Should be ≈1/75 (H) and ≈1/105 (d1019). Heavy accents run 10–20x the hairline width. |
| 4 | pin-B line weight | Hairlines 2–3 px (1/400–1/280) | WRONG | Row profiles: the ring crossing at y=700 is 1 px (153 against background 16), the spoke at y=542 is 2 px (142, 168). So 1–2 px, ≈1/830–1/415. Inclusion in the "hairline" row is therefore correct. |
| 5 | pin-A line weight | Spokes 2 px (1/380), arcs 3 px | CAN'T TELL / partly wrong | Mid-frame profiles (y=240, y=300, x=400) show spokes 1–2 px and an arc 2 px. Lines near the hub may be thicker. The thinnest is ~1 px (1/770), so "hairline" membership holds. As written, the per-image figure (1/380) contradicts the table's own 1/450 threshold. |
| 6 | Shared traits: glow/bloom | "4/12 strong; A, E, G strong; D and d1224 mild" | WRONG | The list names 3 strong. Correct to 3/12 strong (A, E, G) plus 2 mild (D, d1224). |
| 7 | Shared traits: star field 8/12 | includes G | WRONG | The pin-G per-image note says "none as such", and my crop at (680,560) shows text scraps and diagram line, no star dust. Correct to 7/12 (d1019, d1224, d4756, A, B, D, E). d3584 splatter stays excluded. |
| 8 | Shared traits: radial spokes 8/12 | omits F | WRONG | My 3x crop of pin-F at (290,230) shows a circle with 8 radial lines from its centre, and the gear wheels have spokes. Correct to 9/12 (add F). The d6979 skylight glazing bars are also radial, but that is architecture. |
| 9 | Shared traits: text/labels/glyphs 8/12 | omits D, B | CAN'T TELL (definition) | pin-D has planet glyphs (a circle with a dot or ring) on its chart lines. pin-B has a signature. Counting glyphs makes it 9–10/12. Fix: define whether symbols and signatures count. |
| 10 | Shared traits: several centres 7/12 vs one centre 3/12 | H in "several" | CAN'T TELL (definition) | The pin-H note itself says "one big centre, but nested systems". d1224 has arcs from off-frame centres yet sits in "one centre". Fix: split the row into "nested systems around one centre" (d1019?, d1224, H) and "separate offset centres" (d3584, A, D, E, F, G). |
| 11 | d1019 geometry | "3 tight concentric rings" around the pole | CAN'T TELL / partly wrong | My 2x pole crop shows 2 clear, widely spaced gold rings plus a faint partial arc. They are not tight. The spokes also stop short of the pole, leaving a dark dusty core. |
| 12 | d1019 linework colour | "gold linework" | Partly wrong | The radial spokes are pale silver/near-white. Only the rings, stars and constellation links are gold (pole crop, spoke crop at (150,480)). My stats agree: of the bright pixels only 8% are warm, 13% cool and 79% neutral. |
| 13 | pin-D hub | "gold sunburst of dozens of fine wavy filaments" | Partly wrong | 3x crop at (560,0): the filaments are mostly silver-cream, and only the hub core is gold. The ~12-sided band with concentric hatching is CONFIRMED. |
| 14 | pin-F | "Strict left-right mirror symmetry"; outlier "fully symmetric" | WRONG (overstated) | The geometry is near-mirror, but the equations and numerals differ left to right (left 43, 1, 9; right 24, 7, 3, 6). Say "near-mirror symmetry; text breaks it". |
| 15 | pin-G text | "about 10 rectangular blocks" of fake text | WRONG (undercount) | I count roughly 15–20 text blocks and captions in the full view. |
| 16 | pin-B material | discs are raised impasto with a one-side highlight | CAN'T TELL | A 5x crop of the centre disc shows a mottled gold blob with a brighter upper left. Raised versus printed mottle cannot be settled at this resolution. |
| 17 | d4756 seams | horizontal seams at y≈270, 500, 1030 | CONFIRMED with an omission | The y≈500 seam is confirmed (2x crop: the scale band breaks). There is also a vertical seam at x≈57 down the left strip, and one at x≈540 in the lower panel. Both are missed. |
| 18 | Gold hue line | "There is no saturated 'yellow gold'" | WRONG | The pin-F note itself records saturated yellow fills, pin-G highlights reach #FFEA96, and pin-B's median is #D2AB6C. Restate as: the medians are muted, and saturated yellow appears only as fills and highlights. |
| 19 | Failed table, text row | micro-text packed into ring bands "(H, G, d1224)" | Partly wrong | The d1224 labels are scattered across the field, not in ring bands. Only H (and G glyph bands) pack text into rings. |
| 20 | Failed table, coverage | marks run off frame edges in 10/12 | CAN'T TELL | No list is given. From the full views, only pin-G (inner border frame) clearly keeps its marks inside; pin-B's axis lines reach the edges. So it is 10–11/12. Fix: list the images. |
| 21 | Vocabulary | star-polygon terms "H, E, G"; roundels "H, E"; tick ring includes d4756 | Partly wrong | Add F (triangles) and D (12-gon) to star polygons. Add G to roundels. d4756 has a tick band, not a tick ring. |
| 22 | pin-H gold median | #BBA172 | CAN'T TELL (method) | The value reproduces, but the gold filter (luminance ≥90, R−B>40) also catches tan watercolour blooms (876k pixels qualify). The median may be partly ground, not ink. |

All other per-image claims were checked against the full views and my crops and are CONFIRMED, including:
- every image's subject, camera, light and mood,
- the d1224 centre burst, white speckle and haze,
- the d3584 roughly 10 gold discs and the near-empty right half,
- the d4756 lack of gold and its tints,
- the d6979 skylight, chandeliers and muqarnas,
- pin-A's 2 hubs and offset ellipses,
- pin-B's 3 rings, cross axis, star glints at the axis ends and dust sweep,
- pin-D's 2 off-frame discs, 3–4 free sunbursts and ~5 constellations,
- pin-E's top wheel, vesica eye, star mandala, lower pentagram wheel, spheres and arrowhead,
- pin-F's vertical circle chain, mask face, equations and numerals,
- pin-G's border frame, central disc with inscribed square, crescent sphere and vase mandala,
- pin-H's centre at x≈1435, hexagrams, ~12 glyph roundels and degree text.

Shared-traits rows CONFIRMED on recount from the images: dark ground 12/12; hairline 11/12 (on my measurements, not the teardown's per-image figures); gold main 9/12; gold accent 2/12; no gold 1/12; circles main 10/12; constellations 3/12; polygons 5/12; fake text 6/12 (7 if the pin-B signature counts); flat 9/12; oblique 2/12; physical ground 6/12; metallic light reaction 5/12. The ink-cover range (4.7–22.5%) and the outliers list are CONFIRMED except the pin-F wording.

## Spot-checked measurements (my own script, `scratchpad/checker/chk`)

| Image | Teardown | Mine |
|---|---|---|
| d1019 bg / gold / ink | #0C1824 / #D6C493 / 7.0% | #0C1824 / #D6C493 / 6.9% |
| d4756 bg / cool | #15254F / 98% | #16254F / 98% |
| pin-B bg / gold / ink | #031021 / #D2AB6C / 4.7% | identical |
| pin-E gold / warm | #9D6C41 / 94% | identical |
| pin-G bg / gold / ink | #311712 / #A27B43 / 22.5% | identical |
| all 12 | — | every bg and gold median within 1 unit per channel; ink within 0.3 pt |

Line-weight fractions checked: pin-B (wrong), pin-A (partly), d1019 heavy ring (wrong), pin-H heavy ring (wrong), d1224 hairline (CONFIRMED, 1 px, row y=900).

## Missed traits a prompt writer needs (the "unfathomably complex fine gold" look)

1. **Two-tone hairlines.** In the star-chart refs the dense fine layer is pale silver/champagne/near-white (d1019 spokes, d1224 speckle, D grid and filaments). Saturated gold is kept for rings, stars, nodes and links. A prompt asking for "gold lines" everywhere will thicken and flatten the look.
2. **Extreme weight hierarchy, few heavy strokes.** Hundreds of 1 px lines against only 1–2 heavy accent rings per image, at 10–20x the hairline width (≈1/75–1/105 of width, not 1/150). The contrast, not the thickness, sells "fine".
3. **Convergence density.** Spokes number 100+ (d1019) and converge until their spacing falls below the line width, making a moiré-like fan texture. They stop short of the pole, leaving a dark dusty core.
4. **Independent systems superimposed, crossing through each other** at different scales and centres: polar grid, off-frame arcs, constellation links, and labels that sit on top of lines. Not nesting alone. This separates the refs from "plain concentric circles".
5. **Uneven ring spacing and banding.** Rings come grouped in bundles of 3–4 or as text-filled bands of varying width (D, H), not evenly spaced.
6. **Scale larger than the frame.** The main chart is drawn so large that most rings are arcs, never complete circles. The teardown mentions off-frame cropping but not that complete circles almost never appear.
7. **Lines have no volume.** No bevel, no edge shading and no thickness change along a stroke, even in the oblique shots. The teardown implies this but should say it as a direct constraint against the "thick 3D rings" failure.

## What I did

- Read the whole teardown and opened all 12 images whole with Read.
- Wrote my own Swift tool in `scratchpad/checker/` (outside `refs/`):
  - crops with real offsets,
  - row and column luminance profiles,
  - stats recomputing the teardown's stated definitions (darkest-25% median background, gold filter, warm/cool share, ink threshold).
- Ran the stats on all 12 images.
- Made 12 of my own crops: pin-A, pin-B (×2), d1224, d1019 (×2, spokes and pole), pin-H, pin-D, pin-F, pin-G, d4756.
- Took luminance profiles across lines in pin-A, pin-B, d1019, pin-H and d1224.
- Recounted every shared-traits row from the images rather than from the per-image notes.
- Did not use the author's crops as evidence.
