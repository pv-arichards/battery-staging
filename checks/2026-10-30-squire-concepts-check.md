# Squire concepts check, 2026-10-30

Method: reopened concepts.html at 2056x1329, listed every text run, drew the page with the text made see-through, then measured WCAG contrast of the real text colour against the pixels behind each run (worst 5% and median). Done twice: with the dark halo kept (text-shadow) and with it removed. Script: scratchpad/cc/m.py. Needed: 4.5 normal, 3 large (24px+, or 18.66px+ bold 700).

## Fails (worst 5% of pixels, halo kept)
- Day, concept 1: Search 2.34; Priorities 2.28; Flags 1.63; 3 1.24; Changed 1.41; 7 1.03; Team 1.04; Meetings 2.78; 14:00 2.0; Map 4.35; Docs 2.69; card title 2.05; "3 need you" 1.97; card lines 3.07 / 3.88 / 2.2; left arrow 3.75. Home passes (8.92). Greeting passes (5.3+). Median is also under 4.5 for most star labels.
- Day, concept 2: Search 2.34; arrows 4.14 / 3.8. Card text passes (10+). Deck titles Priorities and Changed measure 1.7 because the front card covers them (not readable at all).
- Night: only concept 4 "7" (4.04, over a railing) and the covered deck titles in concept 2.
- Greeting passes everywhere. Halo helps only a little by day (e.g. Priorities 2.03 -> 2.28), so it is not rescuing day labels placed over bright sky.
- Concepts 3-6 were not rendered by day (no day screenshots), so day for those is unmeasured.

## Overlaps
- Concept 1 day: arrow buttons sit on the dog's body (about x 980-1076, y 1257-1301; dog about x 918-1094, y 1153-1322). Night: no owl overlap.
- Concept 2: rear cards cover each other's titles (Priorities, Changed hidden; Team half visible).
- Concept 3: all four chains cross the greeting; two cross the Priorities and Needs you cards.
- Concept 4: dial ring runs through the "7" of "Changed 7".
- Concept 6: "Home" label sits on the left lantern.
- All: caption bar covers the desk front (owl/dog clear).

## Broken-looking, one line each
1. Day labels vanish into the white sky; stars and labels sit apart.
2. Rear cards unreadable; large empty card body.
3. Chains strike through greeting and cards.
4. Works; ring cuts one label.
5. Fine; spines are small, no text cut off.
6. Fine; rim labels float, Home on lantern.
Nothing off-screen in any concept (checked by box).
