# Check: Squire home layout options 1 to 5, measured

Date: 2026-10-30. Checker: independent agent. Nothing was redesigned; only this receipt was written.

## Inputs
- Page: `scratchpad/preview/layouts.html` (169 lines, last changed 18:08). Options 1 to 4 at lines 59-135, option 5 at lines 137-158, idle switch at line 161.
- Supplied screenshots: `scratchpad/preview/layout-<1..5>-<night|day>.png`, `layout-5-<night|day>-idle.png`, each 2056 x 1329 (checked with `sips`).
- Paintings: `night.webp`, `day.webp`, each 2000 x 1116.
- Decision 48 (`DECISIONS.md` line 88 onward): six home modules (morning brief across the top, priorities largest, Flags, what changed, front-end and back-end lanes, coming up); the brief is "three or four plain sentences".
- Spec (`design/scene/SPEC.md`, "Layout over the painting" and "Scene rules"): one slim left column about 340 px wide; "The dashboard never hides any of it."

`scratchpad` means `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards-pv-arichards-battery-harness-pv-engineering-squire-dashboard/9eb10f24-0800-4a2e-91df-6be56f74bc34/scratchpad`.

## Method
1. Copied the page to `scratchpad/check-layouts/m.html` and added a measuring script (`measure.js`). Ran headless Chrome with a 2056 x 1329 page area and pixel ratio 1 (confirmed by the script: width 2056, height 1329, ratio 1, web fonts loaded) for all 12 views.
2. Screen covered: every visible glass box (`.g`) plus the text boxes of bare headings and the logo, painted into a 1-pixel grid; the share of set pixels is the cover.
3. Scene areas (as given by the coordinator, not checked against the paintings by me except the dog, see Flags): sky = 20-80% across, top 45%; centre window = 35-65% across, 30-70% down; desk = bottom-right quarter; day dog = 45-55% across, bottom 15%.
4. Contrast: rendered a second copy with all text made see-through (text shadows kept, icons hidden), so the screenshot shows exactly the pixels behind each text block. For every second pixel inside each text box, mixed the text colour (including its own see-through amount and any parent fade) over that pixel and computed the WCAG ratio. Reported: p5 = the ratio at the 5% worst pixel (the lightest background). Limit 4.5:1, or 3:1 for large text (24 px or more).
5. Cross-check: my fresh screenshots match the supplied ones. Share of sample points differing by more than 24 of 255: 0.00-0.01% for 11 views. An earlier run of 1-day (before option 5 was added) showed 2.59% in the lower-left bento, from the blur; the final run shows 0.0%.
6. Click targets: size of every `.icon`, `.pill`, `.chip`, `.tile` shown.

Scripts and outputs: `scratchpad/check-layouts/` (`measure.js`, `analyse.py`, `png.py`, `results.json`, `m-*.json`, `s-*.png`, `bg-*.png`).

## Results per option

| View | Screen covered | Sky | Centre | Desk quarter | Day dog | Modules missing | Contrast under limit (p5) | Targets under 44 px |
|---|---|---|---|---|---|---|---|---|
| 1 night | 11.01% | 2.62% (search bar) | 0 | 0 | 0 | none; priorities not largest (brief tile 81,302 px² vs priorities 63,904) | none | 5 rail icons 40x40 |
| 1 day | 11.01% | same | 0 | 0 | 0 | same | search 2.69; brief text 3.08 | same |
| 2 night | 6.50% | 3.17% (search, brief edge) | 0 | 7% | 82.43% | none in name; priorities is only a chip, not largest | none (greeting p5 17.19) | 5 dock chips 38 high |
| 2 day | 6.63% | same | 0 | 7% | 82.43% | same | search 3.27; "Slack" 4.34 | same |
| 3 night | 12.76% | 10.59% (header bar, greeting) | 0 | 0 | 0 | morning brief (only an "Open brief" button) | none (greeting p5 16.67) | 5 header tabs 36 high |
| 3 day | 12.98% | 11.38% | 0 | 0 | 0 | same | tabs Home 3.74, Flags 3.16, Team 2.81, Meetings 2.49, Map 2.44; "since last look" 4.45; "FE 62% · BE 40%" 3.15; "[14:00 · next meeting]" 4.15 | same |
| 4 night | 7.35% | 0 | 0 | 0 | 0 | none; priorities only just largest (43,230 vs lanes 42,570) | none | 7 rail icons 40x40 |
| 4 day | 7.35% | 0 | 0 | 0 | 0 | same | none (lowest 6.47) | same |
| 5 night (working) | 9.80% | 2.62% (search bar) | 0 | 0 | 0 | none; priorities largest (61,580 vs brief 54,319) | none | none |
| 5 day (working) | 9.80% | same | 0 | 0 | 0 | none | search 2.69; large "3" 3.60 passes the 3:1 large-text limit | none |
| 5 night idle | 2.07% | 2.62% (faded search) | 0 | 0 | 0 | morning brief, lanes | faded search 1.82 | 4 chips 38 high |
| 5 day idle | 2.07% | same | 0 | 0 | 0 | morning brief, lanes | faded search 1.32 | same |

Overlap detail for option 2 (both modes): the dock covers 362 x 56 px of the desk quarter and 205 x 56 px of the dog area; the open Needs-you card covers 210 x 131 px of the desk quarter and 205 x 107 px of the dog area. In the day render a golden shape shows just below that card, at about the given dog spot (my view of `bg-2-day.png`).

## Flags
1. Day mode search bar fails in options 1 and 5 (2.69:1) and 2 (3.27:1). It is soft text (74% opacity) over the bright sky. In option 5 idle the 55% fade drops it to 1.82 (night) and 1.32 (day).
2. Option 3 day: the header tab words fail (2.44 to 3.74), and three tile lines fail.
3. Option 1 day: the brief text drops to 3.08 at its lightest spot.
4. The big bare greetings (options 2 and 3) pass at the 5% mark thanks to their text shadow, but a few pixels go below 3:1: option 2 day 0.9%, option 3 day 1.5% of the text box (worst ratio 1.01 to 1.08). Low risk, not zero.
5. Option 2 covers the day dog (82% of its area) and part of the desk; this breaks the spec line "The dashboard never hides any of it."
6. Option 3 puts a bar and the greeting into the sky area (10.6-11.4%).
7. Modules: option 3 has no brief on the page; option 5 idle has no brief or lanes; option 2 shows priorities only as a chip; option 1's brief tile is larger than priorities, against "priorities (largest)".
8. Every option labels the brief "two plain sentences" (lines 69, 87, 128, 146); decision 48 says three or four. Every option names the Flags module "Needs you", not "Flags".
9. Targets under 44 px: rail icons 40 px (options 1, 4; `.rail .icon` at line 33), dock chips 38 px (options 2, 5 idle), header tabs 36 px (option 3, line 106).
10. Width: only option 4's column (330 px, line 127) matches the spec's "about 340 px" side column. The others use a corner block (options 1, 5: up to 560 or 540 px wide) or a bottom dock.

## Overall
- Least scene cover and no contrast failures in either mode: option 4 (7.35%, nothing in the four scene areas). Its only fault is 40 px rail icons.
- Option 5 working view comes next: 9.8%, only the search bar in the sky, all six modules, priorities largest, no small targets. It fails the day search bar contrast, and its idle view drops two modules and fades the search bar to 1.3-1.8:1.
- Option 2 hides the day dog and desk. Option 3 has the most day contrast failures and no brief.
- Not checked: whether the sky, centre and desk boxes match the paintings (taken from the coordinator); hover and focus states; the mouse drift (none in this mock).
