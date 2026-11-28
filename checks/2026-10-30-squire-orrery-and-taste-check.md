# Check: Squire orrery drafts and TASTE.md (2026-10-30)

Independent check. Nothing edited except this receipt. Measuring script: `scratchpad/cc/orr.py` (renders `preview/orrery.html` at 2056x1329 with the text made see-through, then reads the real pixels behind each word; contrast is the usual 4.5 to 1 rule for small text).

## Part 1: the three orrery drafts

### (a) Contrast, measured on real pixels (10th-percentile = the worst tenth of the word's pixels, with the dark text outline on)
- Card text (14 px): worst 5.2 to 5.7, middle 9.4. Passes. With the outline off it still passes (worst 4.9).
- "3 need you" (gold): worst 5.7. Passes.
- Greeting, Squire logo, search: pass (worst tenth 10.7 or higher).
- Planet labels: worst tenth 4.8 (Changed) to 17. Passes. Single worst pixels (1.1 to 2.5) are where a ring line crosses the letters.
- Hour labels (13 px): 10am, 12pm, 2pm, 4pm pass (worst tenth 7.9 to 12.7). FAIL: "6pm", worst tenth 3.56, one pixel at 1.18. It sits over the bright desk edge and leaves.
- FAIL, wisp draft only: the gold "Flags" label (21 px) has a middle of 5.2 but a worst tenth of 3.04 (outline on) and middle 4.0 / worst tenth 2.7 with the outline off. Cloud patches land behind it. Halo draft: worst tenth 5.7. Dust draft: 12.9.
- Dust draft: the speck field sits behind "Home"; the worst tenth is fine (16.9) but single specks hit 2.2 to 2.9.

### (b) What covers the scene
- Milky Way band (top centre, about x 1000 to 1200, y 250 to 400 in the 2000-wide view): nothing over it. The bezel arc and the white "now" pointer pass to its left (crop checked).
- Owl and desk: untouched by the orbit art. The preview caption bar (x about 520 to 1480, y 1225 to 1280) covers the left part of the desk front. It is a preview caption, not UI.
- PROBLEM: the Flags card covers the telescope. In a bare render the telescope runs about y 830 to 925 and x 835 to 980; the card is x 720 to 1080, y 860 to 1000. Only the top of the barrel shows. It also hides a spiral stair. SPEC (`design/scene/SPEC.md` lines 11, 51 to 52) says the dashboard sits in a slim left column and nothing covers the room.
- The orbit rings and bezel reach across the middle of the picture (to x about 1160, through the window arches), not just the left column. The wisp haze also sits over the left lantern and shelves. Scale is much bigger than the 340 px column in SPEC line 51.

### (c) Filigree or thick strokes (rejected: `design/inspo-2026-10-29.md` line 51; `HANDOFF.md` "thick cartoonish 3D metal rings")
- Thickest line in the code is 2.2 px (amber meeting arcs); bezel 1.4 px; everything else 0.8 to 1.2 px. No scrollwork, no vines, no domes. Corners are an L bracket plus a 5 px diamond. So: no filigree, no thick rings.
- Borderline: the bezel is a ring band with double rules, beads, 121 ticks and star roundels. `inspo-2026-10-29.md` line 51 also lists "gold engraved ring object" among the rejected pins I to P. Whether Andre sees the bezel as that is his call.

### (d) Are the three glows different?
- Yes. Average pixel difference over the lower-left region (0 to 700 x, 700 to 1329 y), scale 0 to 255: halo vs wisp 11.3, halo vs dust 17.5, wisp vs dust 19.3. Screenshots: smooth blob, smoky torn cloud, fine specks. Dust is the faintest and may read as "dirty" rather than a glow.

### (e) Purple
- None in the code: colours are gold (`#f0d49a`, `#e9c27a`), blues (`#7fa6d9`, `#6f9bd6`, `#5f86c9`, `#1d2f5c`) and navy. Pixel test (hue 259 to 306 degrees, strong colour, lower-left region): scene alone 15 px, wisp 15, dust 15, halo 120 (about 0.1% of the region). Negligible, but the halo is the only one that adds any. The scene's own Milky Way is violet-ish; that is the painting, not the drafts.

## Part 2: TASTE.md, line by line against its sources

Sources opened this session: `DECISIONS.md` 45 to 60, `design/scene/SPEC.md`, `HANDOFF.md`, `.impeccable.md`, `design/inspo-2026-10-29.md`, memory `inventive-layouts-not-generic`, `taste-baseline`, `interview-format`, `battery-harness/AGENTS.md` lines 33 to 35. Not opened line by line: `design/reference-visual-teardown.md` (284 lines; its cite is for "layered systems at many scales" only, unchecked).

### Wrong source, or overstated
1. Line 7, "the most generic idea possible": the cited SPEC "Concept round verdict" (SPEC line 119) says "I don't like generic", not this. The words are in memory `inventive-layouts-not-generic.md`, and Andre asked them as a question ("or do you always go with the most generic idea possible?") after being offered sidebar, corner bento, dock and tab-panel layouts. TASTE names "bento grid" and "top nav" as the things called generic; the memory's list of offers does not include top nav. It also clashes with DECISIONS 58 ("bento tiles do not match his bento pins and must") and SPEC line 109 (dock approved).
2. Line 33, "Purple, emoji, neon": DECISIONS 49 says "Frosted glass, purple and emoji from one pick are not used" (one pick, and frosted glass was reversed in 53). "Never neon" is true. "Never purple" is Andre's standing word per the brief, but 49 does not say it generally.
3. Lines 14 and 16 (gold, old-world): DECISIONS 59 says "Gold is dropped" and "Glitch flicker instead" of nebula haze. SPEC line 120 revives only the nebula glow. Nothing sourced re-confirms gold after 59. TASTE does not mention 59 at all.
4. Line 36, "From pictures, side by side with his references, not from descriptions": the cited memory `interview-format` is about question layout. `HANDOFF.md` only says to check work side by side with references; DECISIONS 57 says he cannot judge motion from a description. Partly supported.
5. Line 13 "from the scene's own world": paraphrase; the memory says "start from the subject's own world", the SPEC does not.

### No source found in any file I could open
- Line 19: "tint cut 75% after seeing a dark slab", Eleva "I like the look", "not so large or monolithic". SPEC "UI reference" (line 134) only says "this is the ui design i want". `checks/2026-10-30-squire-layout-redteam.md` line 19 does call the 40vw band the "monolithic" block Andre ruled out, which supports only that word. No 75% anywhere.
- Line 32, "Option 3 bar, the dark deck slab": the redteam receipt has "Layout 3: Eleva top bar" but no "dark deck slab".
- Line 28, "templated" as his word: not in HANDOFF or DECISIONS 58. ("cheap", "dated", "low-budget", "1998 junior work" are there.)
- Line 38, "Rough draft first, then a real version only on his yes": nothing in SPEC or memory.
- Line 42, the "if you don't know what a nebula glow is" quote: no file holds it; it may be only in the chat. Unchecked.
- Line 47, "asked 2026-10-30, unanswered": no source.
- Line 34, "(study spaces with plants are fine)": my inference; SPEC line 31 and 56 show summer plants and "Keep the trees" were approved, but TASTE cites only DECISIONS 50.

### Confirmed against the source
Lines 8 (45), 13 clock face quote (SPEC 119), 15 orbits quote (SPEC 119), 16 Rome poster and black-and-gold set (inspo 15, 33), ornate frames home only (50), 17 never neon, nebula haze (49, 55), 18 (SPEC 11 to 14), 20 motion and no reduced motion (`.impeccable.md` 25, 41), 21 dock (SPEC 108 to 109), 22 (SPEC 6, 35), 23 (51, 58), 28 to 31 (HANDOFF), 34 (50), 39 (AGENTS.md 33 to 35).

## Questions for you
- Gold: keep it as part of his taste, or note that decision 59 dropped it? Default: note 59 in TASTE and ask him.
- The Flags card hides the telescope: move the card, or accept it in a rough draft? Default: move it.
