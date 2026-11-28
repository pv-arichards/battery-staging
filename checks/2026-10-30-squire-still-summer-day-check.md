# Check: Squire still, summer day, v1 (and the new night copy, v2)

Checked on 2026-10-30 by an independent checker agent. Images under test: B, `design/scene/still-summer-day-v1.webp`, and C, `design/scene/still-summer-night-v2.webp`, both against A, the approved `design/scene/still-summer-night-v1.webp`. All three are 2000 x 1116. Positions are given as parts of the frame and as pixels (x from the left, y from the top) in the 2000-wide image.

## Inputs opened

- `design/scene/SPEC.md` (whole file, 139 lines; read in parts)
- `design/scene/prompt-2.md`, the "draft v3" block at the top (the prompt Andre ran), plus the v2 block and notes below it
- `jackson-richards/checks/2026-10-30-squire-still-summer-night-check.md` (format and image 1 findings)
- Sizes with `sips`: A, B and C are each 2000 x 1116. File fingerprints differ for all three.
- Full views of A, B and C, and these crops from each (in the session scratchpad folder `day-crops/`): sky/roof, centre window, lower right window, desk and pet, left third, floor, left bookshelves, clock, trees (close-up), the dog's spot, moon, owl.
- Only a 2000-wide copy of B exists (no full-size .png of B), so very small detail could not be checked.

## Day verdict table

### A. Prompt 2's asks (prompt-2.md, v3 block)

| Ask | Verdict | Evidence |
|---|---|---|
| Only the time of day and the animal change | FAIL | Many other things changed: sun glare, light beams, a rainbow streak, the lamp's colour, lit shelves, the right wall pushed right. See Drift list. |
| Bright summer day | PASS | Strong daylight, bright blue and white sky, sunbeams on the floor (full view). |
| Cloudless deep-blue sky | FAIL | Big white clouds fill the roof opening and every window pane (sky crop; centre window crop). Only small patches of blue show, mainly top left and top right of the roof. A rainbow-coloured band runs across the roof clouds (sky crop, middle). |
| Small live shiba inu, red-gold with a cream chest | PASS | A small red-gold dog with a cream chest and muzzle, painted like the room (dog crop). |
| Sitting in the owl's spot on the desk | FAIL | The dog sits on the floor at the bottom middle (about x 910 to 1050, y 960 to 1110), left of the potted plant. The desk top where the owl sat (about x 1530 to 1655) is empty (desk crop). |
| Same painting style | PARTIAL | Same overall look, but B is harsher: stepped, blocky edges on the dog, roof frame and clouds; a mosaic texture in the clouds (sky crop); glittering dots over the shelves (shelves crop). |
| Everything else exactly the same | FAIL | See Drift list. |
| Keep the trees in the lower right window | PASS | Trees still show behind the lamp arm (trees crop), now lit green with white-tipped leaves, same place. |

### B. SPEC success criteria and sections

| Item | Verdict | Evidence |
|---|---|---|
| 16:9 | PARTIAL | 2000 / 1116 = 1.792. True 16:9 is 1.778, which needs 1125 tall at this width. Same small error as A. |
| Window and roof unobstructed, sky only | FAIL | Clouds cover almost all of the openings; a sun glare blob sits on the upper centre-right window (about x 1400, y 450). Railing, telescope, stairs, lamp and trees still cross the lower window, as in A. |
| No lettering | PASS (with a limit) | Clock face shows tick marks and hands only (clock crop). Book spines show lines and bands, no readable letters (shelves crop). CAN'T TELL for tiny fake glyphs: only a 2000-wide copy exists; the full-size download would settle it. |
| No people | PASS | None in any crop. |
| Sky is the focal point | FAIL | The brightest, busiest area is the clouds with the rainbow band, which reads as an artefact, not a summer sky. Deep blue is a minor part. |
| Desk on the right | PASS | Desk still spans lower right (desk crop). |
| Calm left third | FAIL | The left third now has bright diagonal sunbeams, a rainbow lens streak (about x 320 to 420, y 970 to 1090) and newly lit, glittering shelves (left crop). A was dark and quiet there. |
| Summer signs | PASS | Ivy on the desk, potted plants, bright day. |
| Not cheap or generic-looking AI | FAIL | Rainbow band across the roof clouds; rainbow lens streak lower left; sun glare blob; blocky stepped edges and mosaic clouds; sparkle grain over the shelves. |

## Drift list (B against A)

- Sky: night sky, Milky Way, moon and shooting stars replaced by heavy clouds and a rainbow band (expected to change, but not to clouds).
- Owl: gone from the desk (expected). Dog: appeared on the floor, bottom middle, not on the desk.
- Desk lamp: shade changed from polished brass to pale cream; it is unlit; shade and arm sit about 25 to 30 px further right.
- Wall clock and its cabinet: about 30 px further right (A face centre near x 1925; B near x 1955).
- Right wall lantern (top right): about 30 px further right.
- Left wall lantern: about 25 px further left (A near x 170; B near x 145).
- Left bookshelves: now brightly lit with many red spines and glittering dots; in A they were near black. CAN'T TELL whether shelves were added or only lit; a brightened copy of A would settle it.
- Under the balcony, right of the main stair (about x 800 to 1010, y 880 to 1050): lit shelves of books now show; in A this was a dark wall. CAN'T TELL whether new or only lit.
- Desk front: lower left drawer panel is now red (about x 1150 to 1300, y 1050 to 1116); in A it was brown wood.
- Fireflies: gone; replaced by sparkle dots.
- New light effects: sunbeams across the left and the floor, sun glare upper centre-right, rainbow streak lower left.
- Trees in the lower right window: kept, same place, recoloured for day.
- Unchanged as far as I can see: main stair, both spiral stairs, curved balconies, roof and window frames, telescope and tripod, balcony railing and its potted plant, desk shape, desk plants and ivy, book stack at the right end of the desk.

## Night C vs A

C is the same picture as A in layout: same stairs, telescope, railing, desk, lamp, clock, owl pose and moon. It is not a clean copy:
- Edges are stepped and blocky (owl outline, moon rim, lamp base, desk edge) where A is smooth (owl, moon and desk crops).
- Colours are darker and more saturated; the Milky Way is a little dimmer and bluer (sky crops).
- The owl is a touch larger (owl crops); the moon sits a few pixels further right.
- Fine stars and fireflies look harder and grainier.
C should not replace A. It reads as a degraded copy, probably passed through another compression or edit step (cause unchecked).

## Biggest failure and smallest fix

**Biggest failure:** the sky is not cloudless deep blue. Clouds fill the roof and every window, with a rainbow band across them. This breaks Andre's choice "Deep blue, cloudless", the sky-focal rule and the sky-only openings rule.

**Smallest fix (Google edit template), run on B:**
"Using the provided image, change only the sky seen through the glass roof and windows: make it a clear, cloudless deep-blue summer sky with no clouds, no rainbow and no sun glare. Keep everything else exactly the same."

The dog's position (floor, not desk) is the second failure; fix it as its own edit afterwards: "Using the provided image, move only the shiba inu dog from the floor onto the desk top, sitting between the potted plant and the lamp, at the same small size. Fill the floor where it sat with the same sunlit floor. Keep everything else exactly the same." Not checked: whether repeated edits add more blocky edges, as C suggests they might.

## Overall

**B: FAILS.** It is the same room with the right dog, but the cloudy rainbow sky, the dog on the floor, the rainbow and glare artefacts, and the drift in the lamp, clock and left side break prompt 2 and the spec. C is a lower-quality copy of A; keep A.
