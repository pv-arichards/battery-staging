# Check: Squire cyber background prompt v1, misread critic

Date: 2026-10-29. Checker: hostile-critic subagent, separate from the prompt writer. No Higgsfield credits used, no images generated.

## What was read

- Target: `pv-arichards/battery-harness/pv-engineering/squire-dashboard/design/background-prompt-cyber-v1.md`, read in full: prompt, references, trace table, coverage, pre-mortem.
- Also read in full: `squire-dashboard/GLOSSARY.md` and `squire-dashboard/design/research/linework-prompt-evidence-2026-10-29.md` (cited below as EV). From `squire-dashboard/DECISIONS.md`: decision 59 and its sub-bullets (line 134 on).
- Four references, opened whole:
  1. `~/Documents/squire-inspo/(8) Instagram.jpeg`
  2. `.../Luxury Cosmic Backgrounds Pack ... (33 Im_.jpeg`
  3. `.../Digital Art 033.jpeg`
  4. `.../1.jpeg`

## Sources

These were fetched earlier this session for the first critique, in `checks/2026-10-29-squire-background-prompt-critic-misread.md`.

| # | Source | Used for |
|---|---|---|
| S1 | https://ai.google.dev/gemini-api/docs/image-generation | Pro takes up to 6 object images plus up to 3 style references. "Provide an image and describe your change. The model will match the original image's style, lighting, and perspective." |
| S2 | https://blog.google/products/gemini/prompting-tips-nano-banana-pro/ | Give each reference a role. "Rendering small text, fine details, and producing accurate spellings may not work perfectly". "Multilingual text may contain grammar errors". |
| S3 | https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana | With references, the order is "[Reference images] + [Relationship instruction] + [New scenario]". Use positive framing ("empty street", not "no cars"). Put wanted text in quotes. |
| S4 | https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-nano-banana | "Nano Banana Pro, Nano Banana 2, and Nano Banana 2 Lite allow 'up to 14'" references. "describe the role of each reference in the prompt". Iterate at 1K, then scale to 2K or 4K. |
| S5 | https://higgsfield.ai/blog/Nano-Banana-Pro-is-Here-Full-Review-and-Guide | Claims "Better letter structure for Latin characters"; says nothing for other scripts. |

**Reference count is confirmed [Sourced].** S4 says Pro accepts up to 14 references on Higgsfield, and S1 says the Pro model takes up to 6 object images. Four is within both limits.

Caveat: a search result said Higgsfield's Pro-only help page shows "up to 8". That page returned 404 when fetched, so it could not be checked. Four is under 8 either way. The draft's `[Unverified]` note on the reference count can be closed.

## What the references actually show (my viewing)

- **Image 1, (8) Instagram:** a soft-focus 3D render. Hundreds of streaks burst outward from a glowing particle sphere near the centre, through grey volumetric cloud (fog with visible depth), with bokeh dots (blurred out-of-focus light spots). Two tiny numeral grids and two hairline arcs. It is centred, and it shows motion, blur and glow.
- **Image 2, Luxury Cosmic pack:** the same image as `pin-D` from the earlier gold job. Two large hairline ring charts cut by the frame (top-right and bottom-left), gold filament sunbursts and gold dots, a blue-grey nebula wash, gold constellation lines.
- **Image 3, Digital Art 033:** a cream poster. A large red sun, red seigaiha waves, navy and black blocks, seal stamps, asanoha pattern, and a real Japanese line ("文化は、コードである。"). The blocks make up the whole layout, so the poster is all panel and has no scene behind it.
- **Image 4, 1.jpeg:** grey hairline squares with right-angle paths, filled white squares, diagonal grey light shafts and a soft glow at the centre.
- All four are portrait.

## Verdict: HOLDS WITH FIXES

The prompt's wording follows GLOSSARY and decision 59 closely and avoids every known failure word. The danger is mainly in what the references bring and in two perspective words. Five fixes are required before spending a credit (R1 to R5). The rest are advised.

## Risks, phrase by phrase

Likelihood: high means a reference or a documented behaviour points straight at the failure; med means one supporting signal; low means little pull.

### Required fixes (high)

**R1. "recede like a tunnel toward a far vanishing point in the upper-right third", together with image 1**

- **Likely misread:** a centred, 3D hyperspace tunnel. Image 1 is a radial streak burst into a near-centre glow, and "tunnel" plus "vanishing point" are perspective-render words. The vanishing point becomes the focal hub, and the model may slide it toward the middle to match image 1. Lines may also gain depth shading or blur.
- **Likelihood: high.** S1 says the model matches a reference's perspective, and image 1's perspective is a central burst. EV (a): flat results came only when render and lighting words were left out.
- **Smallest fix:** describe the recession in flat terms and drop "vanishing point". Replace with: "Its concentric rings are not centred on one point: each smaller ring's centre sits a little further toward the upper right, so the rings crowd together on that side and the system seems to fall away into depth, like a flat drawing of a tunnel."

**R2. Image 1's role: "Image 1 sets the palette, haze and readout blocks"**

- **Likely misread:** "haze" taken from this image means its volumetric cloud, streaks, bokeh and glowing sphere. That is glow, blur and 3D, all banned by decision 59.
- **Likelihood: high.** Same reason as R1. The haze in this image is the render.
- **Smallest fix:** "Image 1 sets only the grey-black palette and the small numeral readout grids." Let the scene paragraph carry the haze ("faint cold-gray haze") in words.

**R3. Image 3 with "take its layout and patterns, not its red or cream", and "Four bold Japanese fragmented panels"**

- **Likely misread, part one:** red and cream leak in, or the red sun appears. "Not its red or cream" is a negation, and S3 advises positive framing. Naming "red" may even prime it.
- **Likely misread, part two:** "bold" plus a reference that is all panels turns the frame into a poster collage, with the void squeezed out.
- **Likelihood: high.** Red is the strongest colour in the image, and the layout is 100% panels.
- **Smallest fix:** "Image 3 sets only the offset block shapes and the seigaiha and asanoha patterns, redrawn in steel gray and silver-white on near-black." In the scene paragraph: "Four Japanese fragmented panels, together covering about a quarter of the frame, cut across the scene…". Drop "bold". Keep the draft's pre-mortem fallback (drop image 3).

**R4. "a vertical column of Japanese text headed "虚空観測""**

- **Likely misread, part one:** the column body under the heading is not quoted, so it will be pseudo-kanji: shapes that look like Japanese characters but are not real ones.
- **Likely misread, part two:** the heading itself has dense characters (観, 測). At 1k and small size they are likely to garble.
- **Likelihood: high for the body, medium for the heading.** EV (c): non-Latin text with no exact string given comes out as pseudo-characters, while short quoted strings come out cleaner. S2 names small text and multilingual text as weak spots. S5 claims better letters only for Latin.
- **Smallest fix:** "one a vertical column holding only the four large characters "虚空観測" in a clean Japanese gothic typeface, top to bottom." There is no body text to garble, and "large" fights the small-text weakness. If garbled text still appears, image 3's real Japanese line is the likely source. The next change is the draft's fallback (drop image 3).

**R5. "dozens of smaller star systems" plus haze, measuring rings, instrument marks, construction geometry and four panels, at the 1k setting**

- **Likely misread:** at 1k the hairlines merge into grey noise. Haze plus "lace-fine" gives grey mush, and small numerals become specks.
- **Likelihood: high at 1k, medium at 2k.** S2 says fine details "may not work perfectly". The 1k pixel size is not published in the catalog (the earlier draft noted this as unverified). [Inference] At about 1k wide, a 1-pixel hairline at "fainter with distance" falls below what can be seen.
- **Smallest fix:** run the test at 2k, not 1k. S4 suggests iterating at 1K, but a 1k test cannot answer whether hairlines survive, so it wastes the credit for this question. Also change "dozens of smaller star systems" to "about fifteen smaller star systems". Optional: add "most of the frame is open dark void" from the draft's pre-mortem fix 3.

### Advised fixes (medium)

**M1. "Its concentric system rings … step inward" and "each a small centre with its own fine rings"**

- **Likely misread:** evenly spaced bullseyes, the "looks like math" result again. Nothing in the scene paragraph breaks the even spacing.
- **Likelihood: med.** "Concentric" is required by decision 59, but even spacing is the default reading. [Inference]
- **Smallest fix:** add after "hairlines": "unevenly spaced, some broken into arcs and dashed segments". This is the draft's own pre-mortem fix 2; it costs about 10 words and applies it now rather than after a failed run.

**M2. Image 2 with "take its structure, not its gold"**

- **Likely misread:** gold sunbursts and dots come through. They are bright, many and warm, and the blue-grey nebula wash may come with them.
- **Likelihood: med.** The negation is weak (S3), but the scene paragraph's palette line does push against it.
- **Smallest fix:** "Image 2 sets only the giant cropped ring systems and linked constellation lines, all redrawn in silver-white."

**M3. "like a broken signal"**

- **Likely misread:** stock glitch styling with red and cyan colour fringes (chromatic aberration, where the colour channels split apart) and scanlines. That brings red and neon cyan back.
- **Likelihood: med.** This is the stock look for "glitch". [Inference]
- **Smallest fix:** "like a broken signal in monochrome, each block offset sideways from the next".

**M4. "seen straight-on" vs "tunnel"**

- **Likely misread:** these do not truly conflict. Looking straight into a tunnel is how a tunnel is seen. The real risk is that "tunnel" makes the whole frame a down-the-tube view (see R1).
- **Likelihood: med, solved by R1.** Keep "seen straight-on". It helps flatness (EV (a): flat framing kept lines flat).
- **Smallest fix:** none beyond R1.

**M5. Reference paragraph placed after the scene**

- **Likely misread:** weaker role binding.
- **Likelihood: med-low.** S3's order puts references first.
- **Smallest fix:** move the reference paragraph to the top, as the gold v2 did.

**M6. Four portrait references, 16:9 output**

- **Likely misread:** the 16:9 frame itself should hold, because aspect ratio is a setting (S1 lists aspect ratio as a request setting). No source says reference shape overrides it [Unverified]. The risk is composition: panels stacked as a tall column, or a vertical poster layout centred inside a wide frame.
- **Likelihood: med-low.** [Inference]
- **Smallest fix:** add "panels spread across the full width" to the panel sentence.

### Low

| # | Phrase | Note | Fix |
|---|---|---|---|
| L1 | "right-angle circuit paths" | Could pull in a green circuit-board look. The palette line guards it. | None |
| L2 | "crosshairs" | One centred targeting reticle may land on the giant system. Minor. | None |
| L3 | Image 4 | Diagonal light shafts and the centre glow may come through. The role is narrow. | "Image 4 sets only the hairline nested squares and right-angle paths." |
| L4 | "a cold photograph of dark water, rock and mist" | Fine. It may be the one realistic patch, which is intended. | None |
| L5 | Length, about 360 words in all | No source gives a limit [Unverified]. Late items (palette sentence, ice-blue accent) are the most likely to be dropped. [Inference] | Fixes R2 and M2 shorten the reference roles. |

## Pre-mortem on these fixes

- **Fails if** the off-centre-ring wording (R1) comes out as scattered unrelated circles. **Guard:** "like a flat drawing of a tunnel" keeps the idea of depth. **Next change:** add the draft's fallback reference, `Inside Kakao — Brenden.jpeg`, instead of image 1.
- **Fails if** limiting the panels to about a quarter of the frame (R3) makes them too timid for Andre's "bold cuts". **Guard:** it is a single number, easy to raise to a third on the next run.
- **Fails if** 2k costs more credits than the budget allows. **Next change:** check the credit number on the button. If 2k is not allowed, run at 1k but read the result for layout and colour only, not hairline quality.

---

## v2 re-check (2026-10-30)

Target: the v2 sections at the top of `squire-dashboard/design/background-prompt-cyber-v1.md` (lines 1 to 72). The prompt is on lines 11 and 13. The v1 sections were not re-judged.

New reference opened whole this session: `~/Documents/squire-inspo/Instagram.jpeg` (now image 2). It shows one centred ring system around a black hole with a tiny bright dot in it, broken and dashed hairline rings, a warm gold-cream glowing dust stream wrapped through the ring, vertical drop lines, a scratched grey texture, and rounded phone-screenshot corners.

Word counts by `wc -w` this session:
- Reference paragraph: 70 words.
- Scene: 422 words.
- Total: 492 words. The draft says "roughly 480".

No credits used, no images generated.

### Verdict: HOLDS WITH FIXES

One new high risk (N1, a black-hole reading driven by image 2 and the funnel words). Two fix words, and both are in the table below.

### Did my fixes land

| Fix | Status in v2 |
|---|---|
| R1 tunnel/vanishing point | Landed. "Vanishing point" is gone, and the shifted-centre wording is used. |
| R2 image 1 role | Landed. Haze moved out of the role and into words ("very faint"). |
| R3 image 3 role, "bold", panel share | Landed. Positive recolour wording, "bold" dropped, a fifth of the frame (the coordinator chose a fifth over my quarter, which is fine). |
| R4 Japanese column | Landed, word for word. |
| R5 fewer systems, 2k | "About fifteen" landed. Settings now say "2k (or 1k if Andre chooses)". The resolution is still Andre's call, and 2k is still recommended. |
| M1 uneven, broken rings | Landed. |
| M2 image 2 recolour | Moot: that reference was removed. The new image 2 also has "redrawn in silver-white". |
| M3 monochrome glitch | Landed. |
| M5 references first | Landed. |
| M6 full width | Landed. |
| L3 image 4 role | Landed. |

### New risks from the v2 changes

**N1. Image 2 role "rings around a dark centre", plus "fall away into depth", plus "bright-to-dark funnel" — HIGH**

- **Likely misread:** a black hole or wormhole. A dark centre ringed by a bright glowing band, drawn as a 3D funnel with glow, which brings back the 3D, glow and lone-centre failures. Image 2 shows exactly that: a black disc with a dot, a centred ring, and a warm glowing band. "Funnel" is a 3D shape word.
- **Why high:** S1 says the model copies a reference's style and perspective, and every one of these words points to the same well-known subject.
- **Smallest fix, part one:** in the image 2 role, replace "its broken, dashed concentric rings around a dark centre" with "its broken, dashed hairline rings".
- **Smallest fix, part two:** replace the funnel sentence with "The near rings are brightest and darken as they crowd inward."
- **Fallback if a black hole still appears:** drop image 2 and keep the rings in words only.

**N2. "even when blurred" — MED**

- **Likely misread:** naming blur invites blur, which fights "in focus edge to edge".
- **Smallest fix:** removed by the N1 fix, part two.

**N3. Gold leak from image 2's dust stream — MED**

- **Likely misread:** warm gold or cream specks and a glowing band.
- **Why medium:** the role says "only … redrawn in silver-white", and gold is named nowhere. But the stream is the brightest part of the image.
- **Smallest fix:** none beyond the role. If gold appears, drop image 2.

**N4. Rounded corners and scratched texture in image 2 — LOW-MED**

- **Likely misread:** a rounded black border or a phone-frame edge, plus a scratched grey ground.
- **Smallest fix:** none in the prompt. Check the result's corners.

**N5. "long slanted strips and stepped, jagged-edged blocks" — LOW-MED**

- **Likely misread:** "jagged-edged" may read as torn paper, a physical object.
- **Smallest fix:** "slanted strips and stepped blocks".

**N6. "like a technical scan of deep space" — LOW**

- **Likely misread:** it duplicates "like a precise technical drawing", and "scan" can pull in scanlines or medical-scan imagery.
- **Smallest fix:** cut it.

**N7. Length, 492 words — MED, not high**

- No source gives a limit [Unverified]. [Inference] Late items carry the most risk: the slice contents, the quoted characters and the palette line.
- **Smallest fix:** the trimmed text below.

### Trim to near 350 without losing a decision-59 point

Changes, in order:

1. **Shorten the reference paragraph.** 70 to 58 words, with "Use image N only for…" phrasing and the N1 fix applied.
2. **Void sentence.** Cut "in a wide 16:9 frame" (the 16:9 is a setting) and "like a technical scan of deep space" (N6).
3. **Palette line.** Move it up after the void sentence as "One pale, desaturated ice-blue accent touches a few marks." The palette colours are already named in the void, ring and measuring-ring sentences.
4. **Giant sentence.** Becomes "one giant star system off to the left fills about half the frame, cut by the frame edges". This cuts "the largest thing in the frame", which "fills about half" already says.
5. **Shifted-centre sentence.** Cut "They are not centred on one point:". The next clause already says it.
6. **Funnel sentence.** Cut to 11 words (N1).
7. **Cut "The system rings sit on top and are clearly brighter."** The ring-layer point of decision 59 stays covered by "crisp silver-white" against "quieter steel-gray measuring rings beneath".
8. **Smaller trims.** Shorten the nesting clause, the instrument-marks lead-in, "drawn as faint construction lines" → "in faint lines", the slice-shape sentence (drop "quieter than the giant system", since the fifth-versus-half sizes carry it), and the "top to bottom" tail.

Result: **395 words** by `wc -w` (draft saved at `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/4d7d8505-f7a5-4d3e-86d2-29d960d60864/scratchpad/cyber-trim.txt`). Every decision-59 point in the draft's v1 coverage table is still present: void, palette and accent, giant cut-off near layer, tunnel to an off-centre far point, linked field, both kinds of fractal, ring layers, instrument marks, construction geometry, flat hairlines at depth, four slices each filled differently, rings glitching, nothing glowing.

Getting below about 380 means cutting real content. The next cut is image 4 and its role (12 words), since the squares are already in words. That is a reference change and Andre's call.

Trimmed text (paste as is if accepted):

> Use image 1 only for the gray-black palette, sparse dust and small numeral grids; image 2 only for its broken, dashed hairline rings and vertical drop lines, in silver-white; image 3 only for its offset block shapes and seigaiha and asanoha patterns, in steel gray and silver-white on near-black; image 4 only for its hairline nested squares and right-angle paths.
>
> A cold, deep, desolate void seen straight-on: near-black space with a very faint cold-gray haze and sparse fine dust, navy only in the deepest shadows, in focus edge to edge. One pale, desaturated ice-blue accent touches a few marks. In the near layer, one giant star system off to the left fills about half the frame, cut by the frame edges. Its concentric system rings are crisp silver-white hairlines, unevenly spaced, some broken into arcs and dashed segments. Each smaller ring's centre sits a little further toward the upper right, so the rings crowd together there and fall away toward a far point in the upper-right third, like a flat drawing of a tunnel. The near rings are brightest and darken as they crowd inward. Between them, about fifteen smaller star systems at many scales, each a small centre with fine, uneven rings, are linked by thin constellation lines; smaller systems nest inside larger ones, again and again. Beneath and through everything run quieter steel-gray measuring rings, their bands filled with range scales, degree ticks, index marks, crosshairs and tiny readout blocks of numerals. Construction geometry joins the rings: nested squares linked by right-angle circuit paths, and hexagons, triangles and star polygons with points on a ring, in faint lines. Every line is a flat, matte 2D hairline, like a precise technical drawing: sharp and brighter up close, finer and fainter with distance, lace-fine and repeating at every scale. Four Japanese fragmented slices cut across like a broken signal in monochrome: slanted strips and stepped blocks, each offset sideways, spread across the full width, covering about a fifth of the frame. Where a slice crosses a ring, the ring breaks and jumps sideways. One holds seigaiha wave and asanoha hemp-leaf patterns with small square seal marks; one a displaced slice of the rings; one a cold photograph of dark water, rock and mist; one a vertical column of only the four large characters "虚空観測" in a clean Japanese gothic typeface. Matte, unlit, still and cold.
