# Check: squire scene reference teardown

- Date: 2026-10-30
- Target: `pv-arichards/battery-harness/pv-engineering/squire-dashboard/design/scene/reference-teardown.md` (read in full, 127 lines). Not edited.
- Method: opened all six images with Read and compared each claim by eye. Colors and sizes re-measured independently: `sips` copied each image to BMP in the session scratchpad; a scratchpad Python script (`python3 -I`) averaged a 9x9 patch at the teardown's stated point, and a mean-luminance pass sampled every 4th pixel. No code was run inside the scene folder.

## Verdict: PASS WITH CORRECTIONS

The per-image descriptions match the images and every measured value re-checked within 1 unit per channel. The faults are in the cross-cut: one overstated shared trait, and a "what makes it match" list that mixes author suggestions with reference traits without saying which is which.

## Measured values re-checked (10 points, 6 images, all CONFIRMED)

| Image | Point | Teardown | Re-measured |
|---|---|---|---|
| clock-library | (.36,.10) lantern | `#cb8b1a` | `#cb8b1b` |
| clock-library | (.15,.08) wall | `#2c4f58` | `#2c5058` |
| airship-city | (.22,.15) sky | `#14acf8` | `#15adf9` |
| airship-city | (.40,.55) hull | `#4c3523` | `#4c3623` |
| gilded-starry-dome | (.70,.74) orb | `#c39458` | `#c49559` |
| day-gothic-window | (.30,.97) floor | `#f59458` | `#f59559` |
| night-arch-window | (.13,.74) candle | `#faee89` | `#faee8a` |
| night-arch-window | (.52,.30) sky | `#0d3f68` | `#0d3f68` |
| night-open-ceiling | (.35,.15) Milky Way | `#2171da` | `#2171db` |
| night-open-ceiling | (.48,.80) candle | `#fcedb2` | `#fceeb2` |

- Sizes: all six CONFIRMED (1080x1920, 736x1040, 676x1200, 736x1313, 736x1308, 736x1308). Ratios 0.56 to 0.71 CONFIRMED.
- Mean luminance: re-measured 100 / 110 / 76 / 80 / 43 / 51 vs teardown 102 / 111 / 76 / 79 / 42 / 49. Same order and within 2; small gaps likely from a different brightness formula. CONFIRMED.

## Per-image claims

### 1. clock-library
- Anime cel style, ink outlines, confetti flecks, busy: CONFIRMED.
- Low eye height, three-point look-up, vertical: CONFIRMED.
- Clock-face window with Roman numerals focal; arched windows left; multi-storey bookcases; hanging brass lanterns; scattered clocks: CONFIRMED.
- Spiral stair and small balcony on left: CAN'T TELL (round platforms at left, stair not clearly spiral).
- Coffered painted ceiling: CONFIRMED (paneled ceiling visible).
- Light shafts, teal shade vs gold: CONFIRMED.
- Sky and leaves through clock glass, no stars: CONFIRMED.
- Ivy/hanging plants, flowering tree, mug, open books, drifting specks: CONFIRMED. "Steaming" mug: CAN'T TELL.
- "LIX" fake lettering, melted spines, profile badge lower-left, seated girl back view: CONFIRMED.

### 2. airship-city
- Ink linework, poster/comic illustration: CONFIRMED.
- Raised view from walkway, stone arch framing sky, vertical: CONFIRMED.
- Airship with ribbed glass dome and rail; arches, bridge, domed spired city; terrace with desk and lamp posts: CONFIRMED.
- Sun from upper left: CAN'T TELL.
- Blue sky with cumulus; small figures; white birds under bridge; garbled sign on arch: CONFIRMED.

### 3. gilded-starry-dome
- Semi-realistic matte painting with bloom: CONFIRMED.
- Low, steep look-up, reflective floor: CONFIRMED.
- Star-filled round oculus, second smaller round window, barrel-vaulted hall, curved galleries, ladder right, stairs back: CONFIRMED.
- Floating glowing orb; gold dust; warm/teal split: CONFIRMED.
- Gold star-map lines on dome glass: CONFIRMED (faint lines visible).
- Pseudo-inscription around dome rim: CAN'T TELL at this resolution (carved band visible, letters not legible).
- Tiny far figure and carved chair lower right: CONFIRMED.

### 4. day-gothic-window
- Polished semi-realistic, over-sharpened: CONFIRMED.
- Level view, verticals upright, corner, pointed arch: CONFIRMED.
- Tall Gothic window with iron tracery, dark wood bookcases, rounded corner bookcase, Persian rug, wood floor, no stairs/balcony: CONFIRMED.
- Cumulus over green forest; plants, vines, flowers, open books on sofa, stacks: CONFIRMED.
- "A lamp": CAN'T TELL (a brass handle at lower right; no clear lamp).
- No people: CONFIRMED.

### 5. night-arch-window
- Lo-fi anime, ink outlines, hatched book stacks: CONFIRMED.
- Behind seated figure at desk height, looking at window: CONFIRMED.
- Huge round-topped window with central mullion forking into a round top: CONFIRMED (described as "rose opening"; it reads more as a looped tracery than a separate rose window, minor).
- Curved shelf balconies both sides, iron spiral stair right, candle sconces, lanterns: CONFIRMED.
- Dense gold/white dots on flat navy, no nebula, Gothic city skyline with lit windows: CONFIRMED.
- Candles, mug, open book, paper stacks, person: CONFIRMED. Headphones: CAN'T TELL. Candles floating without holders: CAN'T TELL.

### 6. night-open-ceiling
- Clean anime, ink outlines, sky gradients, candle bloom: CONFIRMED.
- Low eye height looking up, three-point: CONFIRMED.
- Rectangular roof opening with thin rail; arched back-wall window with stair; two book walls; ladder left; corner pilaster: CONFIRMED.
- Milky Way with blue nebula, small stars, orange glowing points; window shows lighter sky, clouds, tree silhouette: CONFIRMED.
- Candles, open books on floor; candles on books; no people/animals/plants: CONFIRMED.

## Cross-cut

- "Low or seated eye height, looking up" for all three night refs: WRONG for #5. The teardown's own #5 entry says level, "looking straight at the window", slight upward lean only. Fix: "#3 and #6 look up from low; #5 is seated and level."
- Warm-inside / cool-outside split with the cited hexes: CONFIRMED. Caveat: #3's "outside" is olive/teal (`#7d8065`), not navy or indigo; the split is weaker there.
- Interiors dark, many small warm points: CONFIRMED (luminance 43 to 76).
- Multi-storey book walls with ladders/spiral stair: CONFIRMED (#3 ladder, #5 spiral stair, #6 ladder and stair).
- Dense small stars; #6 Milky Way: CONFIRMED.
- "Plain words": picks anime cel style. Follows from #1, #5, #6 (3 of 6), but #3 and #4 are semi-realistic. Fix: label it as a choice of the anime majority, not a shared trait of all six.
- Avoid list: each item traced to a named image. CONFIRMED. "Clutter on the floor that competes with the dashboard" is a design rule, not something seen; fine as an avoid, but label as author's.
- 16:9 section: ratio math CONFIRMED (1.78 / 0.56 to 0.71 = 2.5x to 3.2x; "about 3 times" is fine). The camera, layout and light-spreading changes are author suggestions, not reference traits; the heading makes that reasonably clear.

## Author inventions presented under "What makes a summer starry-night study match them"

Not seen in any of the six images; must be labelled as suggestions:
- Open window sash: no image shows an open window.
- Fireflies or moths: none in any image.
- Magnus on a rail or lamp: no animal in any image.
- Monitors and monitor glow: no screens in any image.
- Warm desk lamps: no desk lamp seen in the night refs (#5 uses candles and lanterns); #4 lamp CAN'T TELL.
- Brass clockwork on window frame or roof ribs: #1 has a clock-face window and #2 brass machinery, but no image puts clockwork on a frame or roof rib; this is a combination the author proposes.
- "Blue-violet" nebula: #6 nebula measures and looks blue; violet not seen.
- "No clouds": #6's window shows clouds; this is a choice, not a trait.
- Ivy and potted plants: seen in #1 (day) and #4 (day), not in any night ref (#6 entry says "no plant"). Bringing them into the night scene is a suggestion; the "(from #1 and #4)" note is correct sourcing for the plant, not for the night setting.
- "Summer" itself: no image signals a season.

Fix: retitle the section "Suggestions (author's, not from the references)" or tag each bullet [suggestion] vs [seen in #N].

## Corrections required
1. Cross-cut first bullet: #5 is level, not looking up.
2. Label "What makes ... match them" bullets as suggestions; list above.
3. Label "Plain words" anime choice as a majority pick (3 of 6).
4. Optional: mark "steaming", "headphones", "lamp" (#4), "sun from upper left", "spiral stair" (#1), "pseudo-inscription" (#3) as uncertain.

Receipt status: CHECKED by independent agent. Teardown remains UNCHECKED-with-corrections until the author applies items 1 to 3.
