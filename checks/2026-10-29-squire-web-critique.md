# Squire web home screen: design critique receipt

- Date: 2026-10-29
- Critic: independent reviewer agent, did not build it, did not edit the app.
- Looked at: `web/screens/` (desktop-dark, desktop-light, desktop-dark-constellation, desktop-dark-system, desktop-dark-ripple-mid, phone-dark, settle-0-scene-only, desktop-dark-rail, desktop-dark-hover); pins 01, 02, 07, 08, 09, 11, 16, 18 in `scratchpad/pins19/`; `inspo-03.jpg`; `DECISIONS.md` lines 121 to 133 (decisions 52 to 58); `.impeccable.md`; `design/reference-teardown.md`.
- Measured: the live app at http://127.0.0.1:5177, 1440 × 900, with Playwright (`getBoundingClientRect`, `getComputedStyle`). Script: `scratchpad/crit/measure.mjs`. Code read: `web/src/styles/glass.css`, `tokens.css` lines 77 to 109, `scene.css` lines 16 to 67.
- Labels: **[Measured]** = from the live page this session. **[Seen]** = read off a screenshot by eye. **[Judgment]** = critic's opinion.

## 1. Five-second verdict (how he will say it)

"It's a dark admin dashboard on a star-map wallpaper. Six boxes of text. That's not my bento, there's no wow, and it still looks cheap."

Why he will say it [Judgment]: the first thing the eye reads is paragraphs, underlines and buttons, not a picture. His pins lead with a picture and one big number per tile. This leads with sentences.

## 2. Side by side against his bento pins

| What | His pins (01, 02, 08, 09, 16, 18, inspo-03) | Squire build | Gap |
|---|---|---|---|
| Scene vs panes | Pin 01: about 22% open scene above the panel, plus objects in front of it. Pin 02: the city shows THROUGH one big sheet; it is mostly scene. Pin 07: bottom 25% left open. | [Measured] Tiles cover 871,740 px² = **67%** of the screen. Top bar + rail add 10%. Tiles and chrome = **78%**. The open sky band is y 56 to 184 = **128 px, 14%** of the screen. The teardown spec asked for 180 px (y 56 to 236). | Scene is a strip, not a share. Fails "the scene keeps a large share" (decision 52). |
| Tile count and sizes | Pin 16: 8 tiles in 3 sizes (4 small stat tiles, 2 medium charts, 2 wide). Pin 09: 12 to 13 tiles. Pin 08: 1 hero + 6 small + 2 wide. inspo-03: 12 equal tiles. | [Measured] **6 tiles**, all medium or large: brief 879×112, priorities 542×568, flags 317×284, what changed 317×264, team 429×264, coming up 429×416. Smallest tile is 317×264. | No small tiles, so no rhythm. It reads as six panels, not a bento. |
| Text per tile | [Seen] Pin 01 and 16 tiles carry about 3 to 20 words: one label, one number, a line or two. | [Measured] Word counts: brief 44, priorities **114**, flags 28, what changed 41, team 42, coming up 66. Home total **362 words**. Each priority row stacks 5 parts: title, quote, meta line, "Open quote" link, "Mark done" button. | 3 to 6 times the text of a pin tile. This is the main reason it reads as a dated dashboard. |
| One hero visual per tile | Every pin tile has one: a big number (06:45, 25:00, 28°C, 1,248, 78%), a ring, a chart or a photo. | [Seen] Coming up has one (the 10:00 numeral). Team has a thin lane line. Priorities has a small star sketch tucked at the bottom. Brief, flags and what changed have none: they are text and links. | 1.5 of 6 tiles pass. |
| Pane see-through | Pin 18 dark: about 50% ink, but light frost and edge make it read as glass. Pin 02: about 20 to 35% frost; the scene is plainly visible through it. | [Measured] Dark: navy at **56%** with 22 px blur (`tokens.css` line 79 to 81). Light: **84%** (line 109). [Seen] Dark tiles read as flat navy cards; the stars behind are barely there. Light tiles read as solid paper cards. | Technically glass, perceptually not. No inner light, no frost brightness. |
| Spacing and radius | One gutter, one radius per screen. | [Measured] Gutter 20 px everywhere (e.g. 296 to 316, 630 to 650). Radius 18 px on every tile. | Pass. Keep. |
| Frame break | Pin 01: mug, notebook and plant stand in front of the panel. Pin 02: Big Ben rises through the sheet. Pin 16: the character overlaps the hero tile. | [Measured] `.scene-fore` sits at x 1138, y 702, 432×378, but its mask centre is off-screen (`scene.css` line 63, centre at 78% 85% of a box that runs past the viewport edge). [Seen] Nothing visible overlaps any tile. | The one move that makes pins feel premium is missing. |
| Type | Pin 16 and 18: sentence case, one big number per tile, small labels. | [Measured] Two families only: Source Sans 3 and Big Shoulders Display. [Seen] Tile titles in thin condensed gold at about 28 px; body is 13 to 16 px; the brief is a fully underlined paragraph. | Sans-only passes. But the big Big Shoulders moments are spent on titles ("Your priorities") instead of numbers. |

Polish defects seen (each one alone says "low budget" to a front-end engineer):
- [Seen + Measured] A dark seam down the right edge: the sky image ends at x 1411 (`scene-sky` box x -29, width 1440), leaving a 29 px strip (visible in desktop-dark, settle-0-scene-only, constellation).
- [Seen] The "Squire" wordmark touches the left edge at x 3, clipped.
- [Seen] The open rail (desktop-dark-rail) is a dark slab that chops tile text mid-word with a hard edge; two pills are lit at once (Home and Team).
- [Seen] Placeholder data in brackets everywhere: "[rules service]", "[policy]", "[N]", "[PR 412]". It reads as an unfinished template.
- [Seen] "Data 2 h old" and an "Open …" link repeated in all six footers: template repetition.
- [Seen] "Solid panes" switch with its label sits in the top bar: a settings control in the main chrome.
- [Seen] Hover (desktop-dark-hover vs desktop-dark) is near-invisible at screenshot scale; my zoomed crop shows only a faint edge brightening.
- [Seen] The telescope view (desktop-dark-system) is a plain list card centred on the same sky. It does not look like a star system.

## 3. Decisions 52 to 58: pass or fail

| # | Decision | Result | Evidence |
|---|---|---|---|
| 52 | Wonder first; scene keeps a large share after panes settle | **Fail** | [Measured] tiles + chrome 78%, open sky 14%, below the builder's own 20% spec. Scene-only phase exists (settle-0) but the settled screen is command-first. |
| 53 | Glass everywhere, readable | **Partial** | [Measured] rail, top bar and tiles all use `backdrop-filter`; solid switch and reduced-transparency rule present (`glass.css`). [Seen] at 56% / 84% fill the panes read as solid cards; the "see-through" look is lost. |
| 54 | Slim icon rail widens on hover/focus | **Pass, with defects** | [Seen] 64 px rail widens to 212 px with words (rail screenshot; measured rail box 212 wide when open). Defects: hard-edged slab over tiles, two items lit. |
| 55 | Light from the scene, edges catch light, one haze, no glow on text | **Pass, weak** | [Seen] no text glow; haze behind "Needs you" present; hover edge exists but too faint to notice. |
| 56 | Two golds; bright gold only for needs-you, primary button, selected | **Fail** | [Seen] bright gold appears on two filled buttons (Refresh and Answer reviewer, which compete as two focal points), the three "What changed" dots, the team lane stars and the priorities star sketch. [Not measured: computed colors of the dots; checked by eye only.] |
| 57 | Ripple into constellation, telescope into a star | **Pass on mechanics, fail on craft** | [Seen] ripple-mid shows gold rings from the click point and the constellation opening; constellation view has engraved ring and ticks. System view is a flat list card, no sense of zoom. |
| 58 | Option D; sans only; real bento like his pins; Higgsfield art; modern CSS; whole home in React + TS | **Mixed** | Sans only: **pass** [Measured: 2 families]. React + TS whole home: **pass** (`web/src/*.tsx`). Modern CSS: **pass** (oklch, `color-mix`, `@property`, scroll timelines in `scene.css` line 88). Real bento: **fail** (section 2). Higgsfield art: **fail**: the teardown (section C) says the scene is his pin images as placeholders. Website of the year: **fail** (section 1). |

## 4. The 10 changes that would most raise it, ranked

1. **Cut the words by about 70%.** Each tile: one small label, one hero (number or picture), at most 3 rows of at most 6 words. Move quotes, "said by your senior, standup, Oct 28", "Open quote" and "Mark done" into the constellation view, where going deeper is the point. Replace six "Data 2 h old" footers with one freshness line in the top bar. Target: under 120 words on the whole home screen.
2. **Give the scene back.** Open sky band at least 260 px (about 29%) at 1440 × 900, and pull the bento in so tiles cover at most 50 to 55% of the screen; let the scene show down one side as in pin 07. Measure it: tiles' total area ÷ viewport ≤ 0.55.
3. **Make it a real bento with three tile sizes.** About 9 tiles: one hero (priorities, about 2 × 2), four small stat tiles about 200 × 160 ("1 needs you", "4 changed", "3 today", "5 in flight", each a 64 to 96 px Big Shoulders numeral and a 13 px label), and three to four medium tiles. Copy pin 16's row of four small stat tiles directly.
4. **One hero visual per tile, drawn for this metaphor.** Priorities: the actual constellation, large, with a slow twinkle. Coming up: a ring clock with three arcs for the three meetings. Team: two orbits (front end, back end) with stars as items. What changed: a count plus a small starburst. Flags: one bright star with the haze. No tile without a picture or a big number.
5. **Glass that reads as glass.** Dark fill down to about 32 to 38% with 32 to 40 px blur, a top-to-bottom inner light (white 6% to 0), a stronger top hairline, and the dark tint placed only behind text blocks to keep 4.5:1. Light theme fill from 84% to about 55%. Re-run `tools/contrast.mjs` against the real scene after.
6. **A real frame break with commissioned art.** Get the Higgsfield scene (decision 58) and one cut-out foreground object with a see-through background, e.g. a brass telescope or armillary sphere, placed in front of the bento's bottom-right corner and overlapping a tile by at least 80 px; let the moon rise behind the top edge of the bento. Drop the pin placeholders.
7. **Fix the polish bugs before anything else ships.** Right-edge seam (make `.scene-sky` cover the full width), wordmark clipped at x 3 (add left padding), rail overlay as blurred glass with a soft edge instead of a slab, only one rail pill lit, move "Solid panes" into Settings.
8. **One bright gold thing.** "Answer reviewer" is the only filled bright-gold control. Refresh becomes a quiet icon button with an antique-gold outline. What-changed dots and team stars go antique gold. Then the eye lands on the one item that needs him within a second.
9. **Kill anything that looks like a template.** Replace every bracketed placeholder ("[rules service]", "[N]") in `src/data/fake.ts` with believable names. Remove the underlined paragraph in the brief: make it one sentence in Big Shoulders at about 40 px, no links, with the needs-you phrase in bright gold.
10. **Motion that feels expensive.** The telescope view must look like zooming into a star system: a planet with rings and its items in orbit, not a list card. Add a light sweep across a tile's edge on hover that you can see at normal viewing distance, a slow star twinkle on the sky, and keep the reduced-motion fallbacks already built.

## 5. What is genuinely good and must be kept

- The palette: navy, antique gold, parchment, steel. Coherent, his, and not purple or neon.
- The 10:00 / 2:30 / 4:00 numerals in Big Shoulders. The best moment on the screen; this is the pattern every tile should use.
- The constellation view: engraved ring with degree ticks, a gold centre ring, star nodes. Closest thing to his vision; build the home's hero tile from it.
- The ripple-to-constellation sequence (decision 57/58 mechanics work).
- One gutter (20 px) and one radius (18 px), measured consistent.
- Sans only, two families, as decided.
- The craft floor: tokens in oklch, `@property` edge animation, solid-panes switch, reduced-transparency and reduced-motion handling, first-open-only settle, scroll-driven depth on phone.
- The light theme's chart-paper scene is atmospheric; keep it, just thin the panes.
- Data freshness is honest; keep the idea, compress it to one place.
