# Check receipt: Squire linework prompt evidence

- Checked file: `pv-arichards/battery-harness/pv-engineering/squire-dashboard/design/research/linework-prompt-evidence-2026-10-29.md` (not edited)
- Date: 2026-10-29. Checker: independent agent, separate from the author.
- Method: fetched every URL with curl (no sign-in), pulled the page text, and downloaded and viewed each published image the file says was viewed. No images generated.

## Verdict: FAIL until corrected

All 10 examples have the right prompt and the right model on their pages, and 8 of the 8 images were viewed and match the descriptions. The failures are in the Distillation section. Three [Sourced] word claims point at prompts that do not contain those words, and one [Inference] uses a word the source prompt does not have. Under the fail-closed rule these are errors, so the file cannot pass as written.

## Examples table

| # | Prompt on page | Model on page | Image matches | Mark | Note |
|---|---|---|---|---|---|
| E1 | Yes | Nano Banana, nano-banana-pro | Yes | CONFIRMED | Small fix: the title renders "SAR VARTH SIDDHI YOG" with a gap inside "SARVARTH". The letters are right but the spacing is off, so "renders cleanly" is too strong. The Gemini glyph repeat is real. |
| E2 | Yes (Fig. 1–3, front, side and exploded views) | Nano Banana Pro | Yes | CONFIRMED | Hatching, three figures, clean headings and garbled handwriting are all visible. |
| E3 | Yes ("embossed in rose gold foil", "Thin rose gold lines", "Material: … metallic foil details") | Nano Banana, nano-banana-pro | Yes | CONFIRMED | |
| E4 | Yes | "Nano Banana" (no version) | Yes (image 1 of 2) | CONFIRMED | Missing context: the prompt itself asks for "Glowing star effects and celestial glow" and a "gold gradient". That explains the glossy medallion and should be stated. Image 2 on the page is an unrelated samurai logo. |
| E5 | Yes | Nano Banana Pro | Image 404 (checked) | CONFIRMED | Credit to FiacR and r/GeminiAI is correct. |
| E6 | Yes | Nano Banana Pro | Image 404 (checked) | CONFIRMED | |
| E7 | Yes | "GPT 이미지 2" (GPT Image 2) | Yes | CONFIRMED | |
| E8 | Yes | Midjourney 5.2 | Yes | CONFIRMED | |
| E9 | Yes | Midjourney 5.2 | Yes | CONFIRMED with one fix | "The text the user added in post" is not shown anywhere. The prompt has no text in it, which suggests post-editing, but the page does not say so. Label it [Inference]. |
| E10 | Yes | Midjourney 7 | Yes | CONFIRMED | |

## Wording-only and official sources

| Source | Mark | Note |
|---|---|---|
| Morphic star map | CONFIRMED | Quote and "Keep the sky dark and the lines fine gold" are on the page. Only model names on the page are in the site menu, so "no model named" for the example is right. |
| Morphic constellation chart | CONFIRMED | Missed but useful: the page also offers a "Multi-figure sheet" layout, with several figures arranged across one sheet. That is directly on target for (b). |
| Morphic sacred geometry | CONFIRMED | "perfect symmetry" and "clean and centred" are on the page. |
| Krea feed item | CONFIRMED | "Nano Banana" appears only in the menu and pricing, not on the item. |
| Google Cloud guide | CONFIRMED | Narrative not keywords, "empty street", quotes plus font, "etched with silver leaf patterns". No gold line art: the only "gold" is "golden hour". |
| blog.google tips | CONFIRMED | The "may not work perfectly" limitation is on the page. |
| DeepMind page | CONFIRMED (text only) | The prompts for black vector logos on white, flat-lay infographic, numbered labels and sketch-to-product are on the page. I did not view the images. |
| dev.to DevRel guide | CONFIRMED | "Matte finish" and "technical diagram" are on the page. |
| Higgsfield guide | CONFIRMED | No gold or line art. Its only engraving item is "engraved metal" armor, a 3D photo. |

## Distillation: errors to correct

1. **(a) bullet 3 is WRONG.** It says "Fine" on its own gave medium weight in E9. The E9 prompt has no "fine" in it. It says "vintage line art style with gold outlines". Fix: say "'line art … gold outlines' gave medium weight (E9)". The "thin" and "subtle" claim rests on 2 examples (E3, E7), not 3.
2. **(a) bullet 1 cites E5 for a flat result,** but the E5 image was never viewed. Fix: drop E5 from this bullet, or mark it [Unverified].
3. **(b) bullet 2: "emblem" and "single-mandala framing" are not in the E1 or E4 prompts.** E4 says "Logo" and E1 says "Astrology chart". Fix: limit the list to "chart" (E1) and "logo" (E4). Also, a cause drawn from two images is [Inference], not [Sourced].
4. **(d) "engraved contour" is in no source that was opened,** and E2's prompt does not say "cross-hatch" or "engraved": the hatching appears only in E2's image. Fix: credit "cross-hatch" and "engraved" to the Morphic constellation page, and cite E2 for the visible result only.
5. **(a) bullet 2 needs a caveat.** E1 was framed as a "chart", a flat sheet, and still came out thick and glowing. So a flat-sheet framing does not hold up when glow words are present. E3 is also a card mockup lit as an object, not a flat sheet. Fix: add "only when glow and lighting words are left out".
6. **(c) bullet 1:** soften the E1 title claim as in the E1 row.

## Inferences that follow from confirmed sources

- (b) bullet 3 (no multi-scale orbital example seen; borrow E2's figure structure): follows.
- (c) guard: follows from E1, E2, E3 and the Google guides.
- (d) tension (lighting words drive glow): follows from E1, E3 and E8.
- Failure-word lists: every quoted word is in its prompt.

## Not checkable here

- Reddit, Lexica, Civitai, the Midjourney docs 403 and Krea explore were reported as failures, and the file gives no URLs, so I could not test them. They are recorded as gaps, which is correct.

## Second pass (2026-10-29)

- Checker: independent agent, separate from the author and the first checker. Evidence file read in full, not edited.
- Method: re-fetched with curl the pages behind each correction: imgaiart 553 (E4), Morphic constellation-chart, star-map and sacred-geometry, PromptHero E9, YouMind E2. Grepped the page text for each quoted word.

### Verdict: PASS WITH FIXES

All six corrections and the E4 and E9 notes are now right. Two small new problems, both wording, neither changes a conclusion.

### Corrections from the first pass

| # | Fix asked for | Now in file | Mark | Evidence |
|---|---|---|---|---|
| 1 | (a) bullet 3: E9 has no "fine"; thin/subtle rests on 2 | Line 52: "line art … gold outlines" gave medium weight (E9); thin from E3, E7, "[Inference, n=2]" | FIXED | E9 page: "vintage line art style with gold outlines on dark background" |
| 2 | Drop E5 or mark [Unverified] | Line 50: E5 split out as [Unverified] | FIXED | |
| 3 | (b) bullet 2: only "chart" (E1), "logo" (E4); mark [Inference] | Line 56: "chart" and "logo", "[Inference from two images]" | FIXED | |
| 4 | (d) credit "engraved"/"cross-hatch" to Morphic; E2 image only | Line 68: credited to Morphic constellation page; E2 cited for its image only; "engraved contour" removed | FIXED | Morphic page: "engraved in fine cross-hatch". YouMind E2 page text: zero hits for engrav, hatch |
| 5 | (a) bullet 2 caveat on glow and lighting words | Line 51: caveat added, cites E1 and E3 | FIXED | |
| 6 | (c) soften E1 title | Line 61 and E1 row: "right letters but a stray gap" | FIXED | |
| E4 | State the glow and gradient wording | E4 row quotes "Glowing star effects and celestial glow" and "shining gold gradient" | FIXED | imgaiart 553: "Deep midnight blue and shining gold gradient", "Glowing star effects and celestial glow" |
| E9 | Post-edit text is [Inference] | E9 row labels it [Inference] | FIXED | |

### New items checked

- Line 37 "Multi-figure sheet … several engraved figures": CONFIRMED. Page: "Several engraved constellation figures arranged across one navy sheet".
- Line 56 Morphic symmetry claim: CONFIRMED. Page: asking for precise symmetry "is what keeps the geometry clean and centred".

### Fixes still needed (small)

1. **Line 50 lists E9 under "flat, fine results"**, but line 32 and line 52 say E9's lines are medium weight, not fine. The file contradicts itself. Fix: change the heading to "flat results" or move E9 out with a note "flat but medium weight".
2. **Line 68 "ornamental antique-plate frame"** blends two pages. The constellation page says "ornamental frame around the plate"; "antique" appears only on the star-map page ("engraved antique border"). Fix: write "ornamental frame around the plate" and, if wanted, add "antique border (Morphic star-map page)".

### Not checked again

- E1, E3, E7, E8, E10 images and the Google pages: not re-opened; no corrections touched them, and the first pass confirmed them.
