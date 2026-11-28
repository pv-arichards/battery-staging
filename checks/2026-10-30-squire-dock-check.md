# Squire dock mockups: independent check (2026-10-30)

Source checked: dock.html and the six 2056x1329 screenshots (1 css px = 1 image px; dock is 56 px tall in CSS and 38 px in the 1400 copy, so scale confirmed).

## 1. Pet / desk / sky overlap
- State 2 day: PROBLEM. The dock's right end (expand icon, x about 960-982, y 1247-1304) covers the dog's front legs and chest (dog about x 920-1060). Overlap about 60 x 55 px. Seen in a crop of dock-2-day.png.
- All other states: no overlap with the owl, the dog, or the main sky. State 5 dock edge touches the 20% sky margin by about 6 px only.
- All states: the caption chip (bottom right, about x 1720-2030, y 1270-1310) sits on the lower desk front. It is a mockup caption, not product UI, but it does cover desk.

## 2. Readability (measured from pixels; contrast = WCAG ratio of text colour against the middle and lighter backdrop)
- Dock text day: 6.5 (middle) / 5.2 (lighter parts). OK.
- Day bento tiles: 5.4 to 10.5. OK.
- Day search pill text: 3.95 (middle) / 3.6 (lighter). Below 4.5. Header is not new but it is the weakest text in the day frames.
- Gold "Squire" text: over dark wood, 14:1. OK.
- Small text: 12 px "yours · team", "3 open"; 11 px badge numbers.

## 3. Six widgets
- State 2: Brief, Priorities, Needs you (3), Changed (7), Lanes, 14:00 meeting. All six.
- State 4: Morning brief, Priorities, Needs you, Changed, Lanes, Coming up. All six.

## 4. Confusing as an explanation
- Icons in state 1 are never named; a viewer cannot tell star means priorities, triangle means changed.
- States 1 and 2 are alternatives, but read as a sequence.
- State 4 drops the expand/collapse button and swaps in an "All open" pill, so the way back is unclear. Badges (3, 7) vanish in state 4; state 5 keeps only the 3.
- State 3: open tile starts at x 300 CSS, its pill is at about 210-313 CSS; the tile is not centred over its pill and has no pointer.
- State 5 shows no drag cue (no ghost of the old spot); only the caption says it was moved. Captions are small, low on the page.

## 5. Click targets under 44 px
- Drag grip: 22 x 44 (width under 44). Source: `.grip` in dock.html.
- Everything else (pills, icon buttons, header buttons, search) is 44 px or taller.
- Not measured: real pointer behaviour; the page was only judged as static pictures.
