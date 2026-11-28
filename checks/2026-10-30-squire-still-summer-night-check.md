# Check: Squire still, summer night, v1 (composite.png)

Checked on 2026-10-30 by an independent checker agent. Image under test: `pv-engineering/squire-dashboard/design/scene/layers-summer-night-v1/cropped/composite.png` (5504 x 3072). Positions below are given as parts of the frame (for example "lower right"). Crop positions are in full-size pixels (x from the left, y from the top).

## Inputs opened

- `design/scene/SPEC.md` (whole file, lines 1 to 137)
- `design/scene/prompt-1.md` (FINAL v5 block at the top, plus the older blocks below it that showed in the same read)
- `squire-dashboard/.impeccable.md` (whole file, lines 1 to 41)
- `composite.png` size checked with `sips` (5504 x 3072)
- Preview: `scratchpad/composite-2400.jpg`
- All seven `ref-*` files in `design/scene/` (the task says six, but seven are listed and exist): ref-night-open-ceiling.jpg, ref-crop-night-arch-window.jpg, ref-night-arch-window.jpg, ref-airship-city.jpg, ref-clock-library.webp, ref-day-gothic-window.jpg, ref-gilded-starry-dome.jpg
- Crops from the full PNG, in `scratchpad/check-crops/`:
  - `clock.png`: x 5050, y 1350, 454 x 700. The wall clock, right edge.
  - `desk.png`: x 3000, y 2250, 2504 x 822. The desk, owl, lamp base, books.
  - `left-third.png`: x 1, y 1, 1840 x 3070. The left third.
  - `left-shelves.png`: x 250, y 1500, 600 x 1000. The left lantern and book spines.
  - `window-bottom.png`: x 2150, y 1790, 2400 x 610. The lower window band, telescope, railing.
  - `floor.png`: x 1200, y 2300, 2000 x 772. The central stair and floor.
  - `sky.png`: x 1600, y 1, 2800 x 1100. The roof opening and sky.
  - `right-window.png`: x 4200, y 1000, 1000 x 1500. The right window, lamp, right lantern.
  - (A first `left.png` came out centred instead of at the left, because `sips` ignored an offset of 0 0. It was deleted and redone as `left-third.png` with offset 1 1.)

## Verdict table

### A. Success criteria (SPEC lines 79 to 88)

| Item | Verdict | Evidence |
|---|---|---|
| 16:9 | PARTIAL | 5504 x 3072 = 1.7917; true 16:9 is 1.7778 (coordinator's `sips` reading, which I repeated). About 43 px too wide at this height. Trimming to 5461 x 3072 would fix it. |
| Window and roof unobstructed | PARTIAL | The roof opening (`sky.png`) is clear sky edge to edge. The lower window band is crossed by the balcony railing, the telescope and its tripod, a potted plant on the balcony (`window-bottom.png`), both spiral stairs (`left-third.png`, right side) and the desk lamp head (`right-window.png`, lower middle). |
| No lettering | PASS | Clock face shows plain tick marks only, no numerals (`clock.png`). Book spines plain, no marks (`left-shelves.png`; book stack at right of desk in `desk.png`). No monitors, so no screen text. |
| Wide view, whole room | PASS | Floor, stairs, balconies, window wall and roof all in one frame (preview). |
| Steampunk-styled modern desk setup | FAIL | Desk holds only a potted plant, the owl, a brass lamp and a book stack (`desk.png`). No monitors, no laptop, no keyboard anywhere. SPEC line 19 needs "monitors or a laptop and keyboard". |
| Pet matches mode (white snowy owl at night) | PASS | White owl with light grey barring sits on the desk, centre right (`desk.png`). It sits on the desk, not on the lamp as the prompt asked; the spec does not require the lamp. |
| Night openings show only sky | FAIL | Dark tree tops show through the lower right window, behind the lamp arm (`right-window.png`, bottom middle). Moon, comets and shooting stars are sky, so they are fine. |
| Image 2 keeps architecture | N/A | Not made yet. |
| Andre approves | N/A | His call. |

### B. Other spec sections

| Item | Verdict | Evidence |
|---|---|---|
| Sky is the focal point (Milky Way, cosmos) | PASS | A pale Milky Way band runs diagonally across the top middle, with a galaxy smudge, comets, shooting stars and a crescent moon (`sky.png`). It is the brightest open area of the frame. Lower window panes carry faint nebula too (`window-bottom.png`, right). |
| Framing C | PARTIAL | Roof and sky run past the top edge (`sky.png`); room is cut at left and right. Floor is in view (`floor.png`), but the desk's lower drawers run off the bottom edge (`desk.png`), so the desk is only partly "inside the screen". |
| Overflow (room cut by the frame) | PASS | Left wall and shelves cut by the left edge (`left-third.png`); clock cabinet and right lantern cut by the right edge (preview); roof frame runs off both top corners (`sky.png`). |
| Interior, large window, glass or open roof | PASS | Glasshouse wall of tall arched panes plus an open roof (preview). |
| Sky-only openings (nothing crossing them) | FAIL | Trees in lower right window (`right-window.png`). Railing, telescope, balcony plant, both spiral stairs and lamp head all sit in front of glass (see A). These will make cutting the sky out as its own layer fiddly, though the roof opening alone would cut cleanly. |
| No lettering incl. spines and clock | PASS | Same evidence as A. |
| No people | PASS | None seen in any crop or the preview. |
| Desk on the right | PASS | Desk spans the lower right, from about 55% across to the right edge (preview). |
| Calm left third behind a ~340 px column | PASS | A 340 px column on a 1920 px screen covers about the left 18% (x 0 to about 975 in the full image). That strip holds a dark wall, dim shelves and one lit lantern (`left-shelves.png`); nothing key. The spiral stair starts further right (about x 1150). Note: the prompt asked for "dim, unlit shelves" and one lantern is lit there; minor. |
| Summer signs | PARTIAL | Ivy trails across the desk top and front, potted plants by the desk (`desk.png`), faint orange specks that read as fireflies around the desk (`desk.png`, middle). No curtains anywhere, so no "curtains stirring". |
| Explorable room | PASS | Central stair up to a balcony, two spiral stairs to upper galleries, telescope on the balcony platform, desk nook right, floor between them (`floor.png`, `left-third.png`). |
| Every object readable, no mush | PARTIAL | Owl, lamp, telescope, clock, stairs read clearly. The floor and lower left shelves sink into near-black with little detail (`floor.png` bottom, `left-third.png` bottom). |
| Warm amber lanterns against indigo sky | PASS | Two lit lanterns on the right wall, one on the left, one small one on the left pillar, plus the lamp glow, all against deep blue (preview, `right-window.png`). |
| Not cheap or generic AI | PARTIAL | No fake text, no warped books seen. But the sky carries heavy grain (`window-bottom.png`, every pane), the floor is muddy, and the look is a soft semi-realistic render, not the "crisp cel-shaded anime painting" the prompt asked for. Steampunk brass and clockwork are thin: only the lamp, telescope and clock. |

## Reference comparison

- **ref-night-open-ceiling.jpg (attached image 1).** Shared: the big open roof onto a starry sky taking the upper frame, tall book walls, a straight stair rising toward the window. Departs: the reference is clean-lined flat anime; this is a soft painted render. The reference has a single arched window; this has a whole glass wall. The reference's tree and clouds in the window were mostly kept out, but trees still show at the lower right. The book walls here are far darker and fewer.
- **ref-crop-night-arch-window.jpg (attached image 2).** Shared: spiral stairs, curved balconies, warm lanterns against a navy star field. Departs: the reference is crowded with dozens of glowing candles and lit book spines; here there are only four or five light points, so the warm mood is thinner. No Y-shaped window post; the window is a grid of gothic arches instead.
- **Others.** ref-day-gothic-window: the gothic tracery and the desk plants echo it. ref-gilded-starry-dome: curved galleries echo it. ref-clock-library: only a small wall clock here, no big clock motif. ref-airship-city: its dense brass machinery is mostly absent; this room reads more as a Victorian glasshouse library than steampunk. ref-night-arch-window: same family as the crop; its person and skyline are rightly absent here.

## Biggest failure and smallest fix

**Biggest failure:** there is no modern desk setup. No monitors, laptop or keyboard (`desk.png`). This breaks success criterion "A steampunk-styled modern desk setup is visible" (SPEC line 83) and the Desk rule (SPEC line 19), and it is the thing that makes the room a work-from-home study.

**Smallest fix (Google edit template):**
"Using the provided image, change only the desk top: add two brass-framed monitors with dark blank screens standing on the walnut desk between the potted plant and the white owl, with a brass-and-walnut keyboard with blank keys in front of them. Keep everything else exactly the same, including the owl, the lamp, the plants, the window, the sky and the lighting."

Second, separate fix if Andre wants it (serves SPEC line 87, "only sky through the openings"): "Using the provided image, change only the dark tree shapes seen through the lower right window behind the desk lamp: replace them with the same starry indigo night sky. Keep everything else exactly the same."

Not checked: whether one edit can do both without the room drifting. Doing them as two edits is safer.

## Overall

**PASSES WITH FIXES.** The sky, the room, the framing, the owl, the clock and the no-lettering rules hold. It needs the desk setup added (a FAIL) and the trees removed from the right window (a FAIL), plus a trim to exact 16:9. Curtains, the grain, the dark floor and the thin steampunk detail are smaller gaps for Andre to weigh.
