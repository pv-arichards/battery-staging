# Squire rail and dock check, 2026-10-30

Folder: /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards-pv-arichards-battery-harness-pv-engineering-squire-dashboard/9eb10f24-0800-4a2e-91df-6be56f74bc34/scratchpad/preview/
Sources opened: dock.html (rail at lines 72-85, greeting 86-90, dock states below), the three screenshots, DECISIONS.md decision 54.
Screens are 2056x1329 CSS pixels at 1x (checked: rail height 296 px from the CSS matches 201 px on the 1400 px copy).

## 1. Overlaps - none found
- Rail at rest: x 16-74, y about 517-812. Greeting starts at x 88 (14 px gap), ends y about 310. Brief box ends y about 310. Clear.
- Rail widened: x 16-230 (200 px content plus padding and border). Greeting and brief are 200+ px higher, so no cover. Bento top is y about 984, dock top y about 1249, so 170+ px below the rail. Clear.
- Sky, window, desk, owl, dog: not covered in any of the 3 screenshots. The widened rail covers part of the spiral stair and bookshelf on the left; the lantern at the far left edge sits under or beside the rail.

## 2. Same icons on rail and dock - yes, two
- Flag: rail "Flags" and dock "Needs you".
- Calendar: rail "Meetings" and dock "Coming up".
(Home, Team, Map, Docs and links appear only on the rail; sun, star, triangle, lines appear only on the dock.) Visible together in rail-4-night.png.

## 3. Rail words by day (measured)
Text colour is #f6f3ec on the dark tint; sampled the pixels behind each word in rail-2-day-wide.png.
Contrast: Home 8.9 to 1 (selected row, lowest), Flags 14.8, Team 16.6, Meetings 16.7, Map 15.8, Docs and links 14.8. All above 4.5 to 1. Font 15 px.

## 4. Click targets
From CSS: rail rows, dock icons, grip, pills, header buttons and search are all 44 px high (min-height 44) and 44 px wide minimum. None under 44 px. Read from the code; not measured in a live browser.

## 5. Crowding (judgment, not measured)
Left edge now holds four things stacked: greeting, rail, dock, bento. Each has 170-200 px of space between it and the next, and the right two thirds stay open, so it did not look crowded to me. The rail at rest is light. Small point: left edges differ (rail 16, header and dock 24, greeting and bento 88).
