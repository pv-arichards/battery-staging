# Squire greeting check, 2026-10-30

Method: re-rendered preview/dock.html (2056x1329) with the greeting and brief text made transparent, sampled the real pixels under each text line, contrast against text colour #f6f3ec. Script: scratchpad/m_greet.py. Text shadow and glass left on.

| Item | Night | Day | Needed |
|---|---|---|---|
| Greeting (58px, large) worst 5% | 17.3:1 | 6.3:1 | 3:1 |
| Greeting worst pixel | 2.6:1 | 1.4:1 | |
| Greeting pixels under 3:1 (of 30,080 sampled) | 25 | 225 (0.7%) | |
| Brief box worst 5% | 17.5:1 | 13.1:1 | 4.5:1 |
| Brief box worst pixel | 17.4:1 | 12.3:1 | |

Greeting passes at the worst-5% measure; a few pixels (light shaft and a bright dot near "afternoon, Andre" in day) dip below 3:1. Not measured: glyph-only pixels (line boxes were sampled).

Painting coverage (visual, from screenshots): greeting and brief sit over the dark top-left bookshelf and stair area. They do not cover the sky focal area, window, desk, owl or dog. Top-left lantern and stair rail are only partly near the edge.

Duplication (greet-4-night/day): one brief, under the greeting. Bento shows Priorities, Needs you, Changed, Lanes, Coming up; no brief tile. The dock icon row still has a sun/brief icon (a button, not a second brief). Placeholder text only.
