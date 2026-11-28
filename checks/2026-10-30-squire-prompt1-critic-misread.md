# Check: squire prompt 1, misread critic

Date: 2026-10-30
Checker: separate agent (hostile critic, misread pass). No image was generated.
Target: `pv-arichards/battery-harness/pv-engineering/squire-dashboard/design/scene/prompt-1.md` (read in full, 92 lines). Prompt text is line 8.
References opened with Read this session: `ref-night-open-ceiling.jpg` (736x1308), `ref-night-arch-window.jpg` (736x1308), `ref-clock-library.webp` (1080x1920). Sizes from `sips`. All three are tall upright (about 9:16).

## Verdict: HOLDS WITH FIXES

No single phrase sinks it, but three phrases fight each other inside the prompt (lanterns "throughout" vs calm left third; "whole room" vs "run past every frame edge"; "nearly level camera" vs a roof full of sky), and the lettering guard is worded so it invites text. Fix those before a credit is spent.

## Sources opened this session

- **H1** Higgsfield `higgsfield-generate/references/prompt-engineering.md` (raw GitHub): "Keep it under ~200 tokens. Models distort with very long prompts." Positive phrasing: "Most models don't expose a `negative_prompt`. Phrase positively", example "no blur" -> "tack sharp". Safety list includes "Trademarks / branded characters". Image-to-image: "the prompt should describe what changes, not redescribe the input."
- **H2** Higgsfield `higgsfield-generate/SKILL.md`: "The id `nano_banana_2` is an alias for Nano Banana Pro, not Nano Banana 2"; "Each model declares its own media roles or `*_references` params." No length or negation guidance in this file.
- **G1** blog.google prompting tips for Nano Banana Pro: "When using uploaded images, clearly define the role of each" (example "Use Image A for ... Image B for ..."); "Rendering small text, fine details, and producing accurate spellings may not work perfectly"; canvas examples "A cinematic 21:9 wide shot".
- **G2** Google Cloud ultimate prompting guide: "Use positive framing: Describe what you want, not what you don't want (e.g. 'empty street' instead of 'no cars')"; "If you need to show a vast scale, ask for a 'wide-angle lens'"; "Nano Banana 2 and Nano Banana Pro excel at rendering sharp, legible text"; supports 16:9. Does not say whether output follows reference aspect.

Side finding: prompt-1.md section Sources says its S1/S2 quotes were "not re-opened". I re-opened them; the quotes it relies on ("~200 tokens", positive phrasing, trademarks, "clearly define the role of each", "may not work perfectly") are confirmed above. Its "S1 MODELS.md lists 4K" was not checked here.

## Phrase-by-phrase misread prediction

Likelihood labels are [Judgment] based on the cited guidance and what is in the reference images; none is tested.

| # | Phrase | Likely misread | Likelihood + reason | Smallest fix wording |
|---|---|---|---|---|
| 1 | "every surface free of lettering" | Model reads "lettering" as a topic and adds it; the phrase is a negation in disguise | **High.** G2 says describe what you want ("empty street" not "no cars"); H1 same. G2 also says the model "excel[s] at rendering ... legible text", so it is eager to put text in. | Replace with concrete positives: "Book spines plain leather." (screens and keyboard handled in rows 2-3) |
| 2 | "two slim monitors" | Screens filled with fake UI, code or charts with garbled small text | **High.** Nothing tells the screen what to show; a blank prompt slot on a screen is filled with content. G1: small text "may not work perfectly". | "two slim monitors with dark blank screens" |
| 3 | "keyboard" | Keycaps with letters (small garbled text) | **Med.** Keys are tiny at 16:9 wide scale, but legends are a common default. | "a blank-key keyboard" |
| 4 | "brass wall clock with plain tick marks" + "image 3 brass clockwork" | Roman numerals copied from ref 3; or ref 3's giant clock-face window copied into the back-wall window, its spokes blocking the sky | **Med-High.** Ref 3's biggest object is a round clock window with large Roman numerals (XII clearly visible); "clockwork" points straight at it. | Change image 3 role to "Image 3: brass detail." and keep "plain tick marks" |
| 5 | Ref 3 lower-left round profile badge (watermark) | Badge-like circle leaks into a corner | **Low-Med.** Role words point at brass, not the corner, but words cannot reliably un-see a pixel. | Crop the badge out of the file before upload (no prompt words needed) |
| 6 | Figures in refs 2 and 3 + "The study is empty" | Seated girl at the desk copied (both refs show a figure seated at a desk, the very motif the prompt asks for); "empty" may also be read as sparse room or bare shelves | **Med.** Two of three refs pair "desk" with a seated person from behind. | "the chair is unoccupied"; and crop the figures out of refs 2 and 3 |
| 7 | Tall refs + "Wide view" | 16:9 is honoured by the control, but the picture copies ref 1's steep look-up and narrow central slice, with side areas stretched or filled | **Med.** All three refs are about 9:16 with steep upward views; G2 does not say output follows ref aspect, so the canvas holds but composition can still be borrowed. H1: an attached image tends to be treated as the base. | Image 1 role "room shape only"; add Google's term "Wide-angle" (G2) |
| 8 | "nearly level camera" + "whole room, wood floor to ... roof" + "glass roof show open sky" | Geometric conflict: a level camera in a tall room sees little roof. Model resolves by either a fisheye bend or shrinking the room into a far-off box framed inside the picture | **High.** The three demands cannot all hold at 16:9 in a tall room. | "Camera at mid-height, tilted gently up, wood floor to ribbed brass-and-glass roof" |
| 9 | "shows the whole room" vs "run past every frame edge" | "Whole room" wins: room is framed inside the picture with edges visible, breaking SPEC Overflow | **Med-High.** "Whole room" is concrete; "run past every frame edge" is abstract. | Drop "the whole room"; say "bookcases, balconies, arches and beams are cut off by all four frame edges" |
| 10 | "show open sky only ... openings clear" | Clouds and a tree (ref 1 window), city spires (ref 2), glowing orbs/shooting stars (ref 1), hanging lanterns in the arch (ref 2), roof ribs crossing the sky | **Med-High.** Ref 1's role is "room shape", and its window contains the tree and clouds; ref 2 hangs lanterns inside the arch. "Openings clear" is vague. | "show only deep indigo sky, a Milky Way band with blue nebula and scattered stars." plus "Lanterns hang along the center and right walls, away from the glass." |
| 11 | "The left third stays calm" + "Warm amber lanterns throughout" | Direct contradiction; "throughout" plus ref 2 (lanterns down its whole left side) wins, left third gets lanterns and clutter | **High.** Two instructions conflict; the reference sides with "throughout". | Replace "Warm amber lanterns throughout" with "Lanterns hang along the center and right walls"; keep "The left third is dim shelves in shadow." |
| 12 | "soft glow" + lanterns throughout + blue nebula + ref 3 | Bloom overload: haze, light rays, sparkle confetti, plastic sheen ("cheap AI", `.impeccable.md` anti-reference per prompt-1.md trace) | **Med.** Ref 3 is full of god-rays and flecks; "soft glow" is open-ended. | "small contained glows" (in place of "soft glow"); drop "crisp orderly detail" (vague) |
| 13 | "Magnus" | Name rendered as a nameplate or label | **Low.** Proper name with no text cue. Not a trademark (H1 list). | Optional: drop the name; the owl is described in plain words |
| 14 | "Image 1 guides ..., image 2 ..., image 3 ..." | Numbers do not match upload order on the site; or ref 1 is treated as an edit base (H1: prompt "should describe what changes, not redescribe the input") | **Med.** Upload order on Higgsfield web is unchecked (prompt-1.md line 28). | Keep roles, but shorten: "Image 1: room shape only. Image 2: night mood. Image 3: brass detail." Confirm order on the site before spending |
| 15 | Length: 150 words, 902 chars | Over ~200 tokens, model drops later clauses (the lettering and role lines sit last) | **Med.** H1 "~200 tokens". Token count unmeasured; rule-of-thumb estimates 195-225 [Unverified]. Critical guards are placed at the end, where drop-off hurts most. | Measure with a Gemini token counter, or move the lettering positives earlier; cut "crisp orderly detail" |
| 16 | "steampunk" | Gear-and-pipe clutter, goggles, copper overload | **Low.** Refs anchor a library; acceptable. | None |

## Suggested full rewrite (applies fixes 1-4, 6-12, 14)

155 words, 916 characters (`wc -w -c`). Token count unmeasured; same over-limit risk as the original (row 15).

```
Wide-angle view of a vast steampunk clock-tower library observatory on a clear summer night, hand-painted anime background art: thin ink outlines, flat cel color, small contained glows. Camera at mid-height, tilted gently up, wood floor to ribbed brass-and-glass roof; bookcases, balconies, arches and beams are cut off by all four frame edges. A huge arched back-wall window and the roof glass show only deep indigo sky, a Milky Way band with blue nebula and scattered stars. Lanterns hang along the center and right walls, away from the glass. On the right, a modern brass, walnut and glass desk: two slim monitors with dark blank screens, a blank-key keyboard, a lamp; a white snowy owl perches on the lamp; the chair is unoccupied. A brass wall clock with plain tick marks. The left third is dim shelves in shadow. Book spines plain leather. Image 1: room shape only. Image 2: night mood. Image 3: brass detail.
```

The rewrite drops the name "Magnus" (row 13, optional; restore it if Andre wants the name in). File fixes outside the prompt: crop the badge (row 5) and the seated figures (row 6) out of refs 2 and 3 before upload.

## Not checked

- Actual model behaviour: no image generated, so every likelihood is a prediction.
- Token count of either version.
- Whether Higgsfield web keeps upload order, and whether it offers 4K.

## v2 re-check (2026-10-30)

Target: the v2 prompt at the top of `prompt-1.md`, 158 words and 956 characters (`wc -w -c` on the extracted block). I opened the new reference `ref-crop-night-arch-window.jpg` with Read; it measures 736x620 (`sips`). Image 1 is still `ref-night-open-ceiling.jpg`, not cropped. No image was generated, so every likelihood is a [Judgment].

### Verdict: HOLDS WITH FIXES

Most v1 fixes landed. v2 adds four new risks: one high, three med-high. All four are fixed with wording only, and the fixed text stays at about the same length.

### v1 fixes: landed or not

| v1 row | Status |
|---|---|
| 1 lettering negation | Landed ("book spines plain leather") |
| 2 monitors | Landed ("dark blank screens") |
| 3 keyboard | Landed ("blank-key keyboard") |
| 4 ref 3 Roman numerals and clock window | Landed (ref 3 dropped) |
| 5 watermark | Landed (ref 3 dropped) |
| 6 figures | Landed (the crop removes the seated person and skyline; checked with Read). "The study is empty of people" is fine |
| 7, 8 camera and tall refs | Landed ("wide-angle", "mid-height, tilted gently up"). Ref 2 is now about 1.19:1, so it pulls less toward a tall picture |
| 9 frame overflow | Landed |
| 10 sky openings | Partly. "show only deep indigo summer sky" landed. But "away from the glass" was dropped, and new objects were added near the openings (rows N1-N4) |
| 11 lantern vs left third | Landed ("center and right walls") |
| 12 glow | Not landed. "small contained glows" was not used, and "cozy" plus fireflies plus lanterns adds more glow |
| 13 name | Landed (Magnus dropped) |
| 14 image roles | Landed |
| 15 length | Worse: 158 words versus 150 |

### New risks in v2

| # | Phrase | Likely misread | Likelihood + reason | Smallest fix |
|---|---|---|---|---|
| N1 | "every object clearly readable" | "Readable" points the model toward legible text: labels, signs, writing on spines. It is also vague | **High.** G2 says the model "excel[s] at rendering sharp, legible text", so a word about reading invites it | Replace with "small contained glows" (it also fixes v1 row 12) |
| N2 | "a telescope platform" | A telescope is a long tube aimed at the sky, so it is likely drawn crossing the window or the roof glass | **Med-High.** The object's purpose is to point at the very openings that must stay clear | "a low telescope platform" plus "away from the glass" on the lantern line. If it still crosses, fix it with an edit pass |
| N3 | "fireflies on the right" | Fireflies drift as glowing dots into the window. Ref 2's sky is dense gold speckles, so stars and fireflies merge and there is no clean sky layer | **Med-High.** Ref 2's yellow star speckles look like fireflies already | "fireflies around the desk" |
| N4 | "curtains stir beside the window" | Curtains drawn partly across the glass, the usual way curtains are drawn | **Med.** "Beside" is weak, and the arch has no wall shown next to it | "curtains stir on the wall beside the window" |
| N5 | "Lanterns line the center and right walls" | The center wall is the window wall, and ref 2 hangs lanterns over the arch edges (visible in the crop), so lanterns end up in front of the glass | **Med-High** | Add ", away from the glass" (restores v1 fix) |
| N6 | Ref 2's Y-shaped stone mullion (the post down the middle of the window) | The large central window gets a thick center post and tracery that split the sky | **Med.** It is the biggest shape in the crop. It is not a sky blocker if it counts as room structure, but it does cut the "main window view" | Optional: "a single clear arched pane". Not applied, to save words; ask Andre |
| N7 | Image 1 tree and clouds (not cropped) | Tree and clouds copied into the window | **Med.** "room shape only" and "show only deep indigo sky" are the only guards; v1 failure fix 2 (edit pass) remains the fallback | No extra words; keep the edit-pass fallback |
| N8 | "nostalgic, cozy" | "Cozy" shrinks the room (small and snug) against "vast"; "nostalgic" adds sepia haze and warm grading | **Med.** Both are mood words that push toward small, hazy pictures | Cut both |
| N9 | "a white snowy owl perched on the lamp" | The lamp is never introduced (v2 removed it from the desk list), so the owl may be tiny or sit on a hanging lantern | **Low-Med** | "perched on a desk lamp" |
| N10 | "Right wall: brass gears" | Gear clutter; low now that ref 3 is gone | **Low** | Cut "brass gears," (saves words) |
| N11 | "dark blank screens" | Fine. Remaining risk is a reflection or glow on the screens | **Low** | None |

### Length (H1: "Keep it under ~200 tokens")

158 words and 956 characters gives a rough estimate of 205 to 240 tokens [Unverified, no Gemini token counter run]. That is over the limit, so cuts are needed. Exact cuts, applied in the text below: "nostalgic, cozy"; "every object clearly readable" (replaced with "small contained glows"); "widescreen,"; "warm" (night); "summer" (sky); "Ivy,"; "brass gears,"; "of people". Added: "away from the glass", "low", "a desk" (lamp), "around the desk", "on the wall". Net: 156 words, 927 characters (`wc -w -c`). That is still at the rough limit. If the token count measures over 200, the next cuts are "fantasy" (1), "deep" (1), and "Potted plants and" -> "Fireflies around the desk" (2).

### Minimal replacement prompt (v2 with fixes)

```
16:9 wide-angle view of a vast steampunk fantasy clock-tower library observatory on a summer night; cel-shaded anime painting with ink outlines, small contained glows. Camera mid-height, tilted gently up; shelves, balconies and arches cut off by all four frame edges. The huge centered arched window and clear glass roof show only deep indigo sky, Milky Way and stars. Lanterns line the center and right walls, away from the glass. A floor path links a balcony stair, a low telescope platform and a desk nook on the right: brass, walnut and glass desk, two monitors with dark blank screens, blank-key keyboard, a white snowy owl perched on a desk lamp. Potted plants and fireflies around the desk; curtains stir on the wall beside the window. Right wall: a clock with plain tick marks. Left third: dim shelves in shadow. The study is unoccupied; book spines plain leather. Image 1: room shape only. Image 2: lantern mood only.
```

This keeps the coordinator's rulings: lanterns on the center and right, 16:9 in the words, two refs, no name. Open item: N6 (mullion), Andre's call.
