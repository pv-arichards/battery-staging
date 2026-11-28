# Check: Squire background prompt, misread critic

Date: 2026-10-29. Checker: hostile-critic subagent (separate from the prompt writer). No Higgsfield credits used, no images generated.

Target: `pv-arichards/battery-harness/pv-engineering/squire-dashboard/design/background-prompt-draft.md` (read in full).
Context read: top of `design/higgsfield-prompts.md` (prompting rules, rejected Prompt 2 "celestial orrery"); the brief's account of the later "flat gold chart over a photographic sky" result ("looks like math": evenly spaced concentric circles around one star).
References opened whole: `scratchpad/refs/dark-1019995015638970044.jpeg`, `pin-D.jpg`, `pin-H.jpg`.

## Verdict: FAILS as written. Testable once the six MUST fixes below are applied.

Reason in one line: the prompt never tells the model what each attached image is for, never says "sacred geometry" or "intricate", and describes its rings with words ("polar chart", "nest of rings") that point at the plain concentric look the client already rejected. Most other risks are medium and have one-phrase fixes.

## Sources opened this session

| # | Source | What it says that matters here |
|---|---|---|
| S1 | https://ai.google.dev/gemini-api/docs/image-generation | Pro takes up to 6 object images and up to 3 style references; "Provide an image and describe your change. The model will match the original image's style, lighting, and perspective."; "Be specific about the visual detail (bold lines, colors, etc.)"; text rendering is aimed at quoted text. No guidance on prompt length. |
| S2 | https://blog.google/products/gemini/prompting-tips-nano-banana-pro/ | Assign each reference a role ("Use Image A for the character's pose, Image B for the art style..."); "Rendering small text, fine details, and producing accurate spellings may not work perfectly." No length guidance. |
| S3 | https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana | With references: "[Reference images] + [Relationship instruction] + [New scenario]"; start with a strong verb; "Use positive framing ... 'empty street' instead of 'no cars'". No length guidance, no guidance on flat graphics. |
| S4 | https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-nano-banana | Pro takes up to 14 references on Higgsfield; "describe the role of each reference in the prompt"; be specific about quantities and layout ("exactly 3 bottles on the left side of the frame" over "a few bottles"); change the prompt or the reference, not both at once. |
| S5 | https://higgsfield.ai/blog/Nano-Banana-Pro-is-Here-Full-Review-and-Guide | Promotional; "Upload an image as a reference and adjust the prompt around it"; suits "structured prompts with clear constraints". Nothing on reference weighting. |

The Higgsfield Pro-specific help page (`.../how-do-i-use-nano-banana-pro`) returned 404 when fetched. Its claims are not used here.

## What the references show (opened, my reading)

- d1019: oblique view with depth falloff (top of frame soft), pole in frame at mid-left, foil on pebble card, a few gold rings much heavier than the rest. It also carries fake words in its bands (readable as "Bieer", "Tex"). Pin-H is not the only text leak.
- pin-D: flat digital illustration, not foil. Two charts on the opposite diagonal from the draft (top-right and bottom-left). Gold glowing sunburst centres on each chart and on small stars.
- pin-H: violet and brown watercolour ground, every ring band filled with fake script and degree numerals, hexagram and star polygons, zodiac roundels, one heavy ring band. This is the best "sacred geometry" reference and the worst text reference.
- All three are portrait (about 9:16). The output is 16:9.

## Failure points, phrase by phrase

Likelihood scale: high = the documented behaviour or the reference itself points at the failure; med = plausible, with one supporting signal; low = possible, little pull.

### MUST fix (high)

| # | Phrase or setting | Likely misread | Likelihood and why | Smallest fix |
|---|---|---|---|---|
| M1 | Three references attached, prompt names no role for any of them | Model blends all three whole: pin-H's violet wash and script, pin-D's flat glowing sunbursts, d1019's oblique soft-focus angle | High. S2, S3 and S4 all say to state each reference's role. S1: the model "will match the original image's style, lighting, and perspective". | Open the prompt with a role sentence: "Use image 1 only for the foil on pebble-grain navy card and the raking light. Use image 2 only for the layout of large charts running off the frame and the silver-and-gold line split. Use image 3 only for its star polygons and glyph roundels, redrawn in navy and gold." |
| M2 | Intent words missing: the prompt never says "sacred geometry", "intricate" or "complex" | Model reads "celestial chart" plus "polar chart" as a technical diagram, the "looks like math" result again | High. The client's own words are the target, and none of them are in the prompt. S1: "Be specific about the visual detail". [Inference] the model leans on the most named genre, and here that genre is "chart". | First line: "Create an intricate sacred-geometry star atlas, hot-foil-stamped on navy pebble-grain card." |
| M3 | "A second, smaller polar chart"; "each a nest of hairline rings" | "Polar chart" is the common name for a polar-coordinate plot: even concentric circles plus even spokes. "Nest" means concentric. A dozen small bullseyes is still plain concentric, just repeated. | High. This is exactly the rejected look, and nothing in the sentence breaks the even spacing. [Inference] | "A second, smaller planisphere"; "each a small system of off-centre orbit rings of different sizes that overlap and intersect, spaced unevenly". |
| M4 | No sacred-geometry construction besides star polygons | Rings never interlock, so the result is circles plus stars rather than geometry | High. Andre asked for sacred geometry by name. Prompt 2 failed on thick 3D rings, not on its flower-of-life lattice. [Inference] | After the polygons sentence, add: "Overlapping circles form vesica and flower-of-life lattices, drawn flat in gold hairline." |
| M5 | "The chart carries symbols only and is otherwise unlettered" plus pin-H and d1019 attached | Fake script and numerals in every band. "Unlettered" is a negation the model may not honour, and both references show lettered bands. | High. S3: use positive framing. pin-H's bands are solid fake text, and d1019 has fake words. | Positive wording: "The ring bands hold only fine tick marks and small glyph roundels, with bare foil between them." Plus the M1 role limit on image 3. Keep the draft's fallback (rerun without pin-H). Also watch for words leaking from d1019. |
| M6 | "photographed as a full-bleed sheet" with "Shot from overhead, near-flat with a slight tilt" | A product photo of a card, with visible edges, a perspective-tilted rectangle and maybe a desk. "Full-bleed" is print jargon for ink running to the trim, not a framing instruction. "Slight tilt" plus d1019's oblique angle gives foreshortened rings and soft distant edges. | High. Camera words push photoreal objects (S3 camera section), and S1 says the reference perspective is copied. | Replace with: "Shot straight down, perpendicular to the card, cropped inside the sheet so textured paper reaches all four edges of the frame." Drop "slight tilt". |

### SHOULD fix (medium)

| # | Phrase | Likely misread | Likelihood and why | Smallest fix |
|---|---|---|---|---|
| S-a | "hot-foil-stamped ... embossed foil ... pressed into the paper" | "Embossed" means raised and "pressed into" means debossed, so they contradict. With "low glancing light rakes", the model is likely to model relief: lines with bevels and cast shadows that read thick. | Med. The words conflict, and raking light exists to show relief. [Inference] | Delete "embossed". Use "foil lines lie flush with the paper" and "light rakes across the foil". |
| S-b | "with just one or two bolder gold rings" | Foil plus raking light plus "bolder" gives a thick cartoon band, the failure from Prompt 2 | Med. pin-H's heavy band is attached as a reference. [Inference] | "one or two gold rings about three times hairline width, still fine". |
| S-c | "Its main pole sits near the upper left ... stopping short of a dark, star-dusted core at the pole" | The pole lands in frame as a focal centre. With pin-D's glowing sunbursts it becomes a bright lone centre star. | Med. The client explicitly forbids a lone centre star, and pin-D has three sunburst centres. | "Its pole sits just beyond the top-left corner, so only the fan of spokes enters the frame." |
| S-d | "near the upper left" / "low at the right" | Layout pulled toward pin-D's opposite diagonal (top-right and bottom-left) | Med. S4 supports explicit layout words, but pin-D shows the mirror layout. | Use corner words ("top-left corner", "cut by the bottom-right corner") and give pin-D's role as "layout idea only" (M1). |
| S-e | "Rings gather in tight bundles of three or four" | Even triplets of rings at regular steps, which is still regular | Med. A bundle with no irregularity cue repeats. [Inference] | Add "at irregular radii". |
| S-f | Unicode list "♈ ♋ ♌ ♏ ♑ ☉ ☽ ♀ ♂ ♃ ♄" | Glyphs drawn garbled at small size, or the list switches on text-rendering behaviour around them | Med. No source says whether Unicode symbols are drawn as glyphs. S2: small text and fine detail "may not work perfectly". S1, S3 and S4 frame text rendering around quoted words. [Unverified] for any specific behaviour. | Replace with words: "each roundel holds one simple zodiac or planet glyph". This is cheaper to test, and the glyph list adds little if the glyphs come out garbled anyway. |
| S-g | Length about 300 words | Late, subordinate details get dropped: counts, the second chart, the sky grid, the ink-wash bloom, the flakes | Med. None of S1 to S5 give a length limit or say what drops first. [Inference] prompt order sets priority, and the draft puts its sacred-geometry content in the middle. | Apply the dead-weight cuts below, and move the intent line (M2) and role line (M1) to the very top. |
| S-h | "shimmering fan" | Glow or bloom on the spokes, against the flat foil look | Med-low. pin-D glows. | "a fine fan". |

### Low

| # | Phrase | Note | Fix |
|---|---|---|---|
| L1 | "more than a hundred", "thousands", "hundreds" | Big counts read as "dense" and are not counted. Harmless. S4 favours exact numbers only for small counts. | None. |
| L2 | "a dozen small star diagrams" | May come out as 4 to 8. Low impact. | Optional: "twelve". |
| L3 | "Eight- and twelve-pointed star polygons" | Point counts may come out wrong (fine detail, S2). Low impact. | None. |
| L4 | Portrait references, 16:9 output | May cramp or crop compositions copied from the references. [Inference] | The setting already fixes 16:9. Check the test output. |
| L5 | "a few light-catching flakes of gold leaf" | Flakes may grow into discs (already logged in the draft). | Keep the draft's fallback ("tiny flecks"). |

## Dead weight (likely ignored, cut to save attention)

- "Detail fills the whole 16:9 frame": the aspect ratio is a setting. "Detail fills the frame" duplicates "every edge as long arcs".
- "Colour grade: ink navy, antique gold, silver-cream": repeats the "Two inks" paragraph word for word in effect.
- "sharp edge to edge": f/11 already says it.
- "on a 100mm lens": low value once the shot is straight down. Keep f/11 only if you want a camera cue. Optional cut.
- "Two inks.": print jargon. The next two sentences already define both inks.

## Answers to the brief's questions (short)

- Unicode glyphs drawn vs garbled: no source answers this [Unverified]. Expect rough glyphs at small size (S2 fine-detail limit). Use words instead (S-f).
- "Unlettered" honoured: unlikely with lettered references attached. Use positive framing (S3) and reference roles (M1, M5).
- Length dilution: no source gives a limit [Unverified]. Front-load the priorities (S-g).
- "Photographed / overhead / 100mm f/11" vs flat linework: pulls toward a product shot of a card, especially with "slight tilt" and d1019's angle (M6).
- "Full-bleed": not reliable as framing. Say "cropped inside the sheet ... paper reaches all four edges" (M6).
- Foil, emboss, pressed: the contradiction plus raking light risks relief (S-a).
- "Polar chart / nest / bundles": these words invite plain concentric rings (M3, S-e).
- Bolder rings: medium risk of thick bands (S-b).
- Numbers: big counts are fine as "dense". Small exact counts are only approximate (L1 to L3).
- Composition words: supported by S4, but pin-D pulls the mirror layout (S-d).
- pin-H leak: high, for violet and fake script. d1019 also carries fake words (M1, M5).

## Pre-mortem on these fixes

- Fails if "flower-of-life" brings back Prompt 2's glowing 3D lattice → guarded by "drawn flat in gold hairline" and by the foil-on-card framing, with no space scene.
- Fails if the role sentence is ignored and pin-H still leaks → precommitted fallback: rerun with d1019 and pin-D only (S4: change one variable at a time).
- Fails if adding M2 and M4 pushes length past 300 → offset by the dead-weight cuts (about 30 words).

---

## v2 re-check (2026-10-29)

Target: version 2 at the top of `squire-dashboard/design/background-prompt-draft.md`, lines 1 to 148 (Variant A at line 13, Variant B at line 26). Version 1 was not re-judged. References now: image 1 `dark-1019…jpeg`, image 2 `dark-12244230231577014.jpeg` (new, opened whole this session), image 3 `pin-D.jpg`. pin-H was dropped. Sources S1 to S5 are as listed above. No new web sources were needed. No credits used, no images generated.

### Verdicts

- **Variant A: HOLDS WITH FIXES.** Fix R1 is required. Fixes R2 to R5 are advised. A also keeps its own medium risk (A1).
- **Variant B: HOLDS WITH FIXES.** Fix R1 is required. Fixes R2 to R5 are advised.

### Which of my v1 fixes landed

| v1 fix | Status in v2 | Note |
|---|---|---|
| M1 reference roles | Landed | Opening role sentence (lines 13 and 26). |
| M2 intent words | Landed | "intricate sacred-geometry star atlas of complex star systems". |
| M3 drop "polar chart" / "nest" | Landed in substance | "Planisphere" was rejected with a valid reason (it is also concentric). "Off-centre, overlapping and unevenly spaced" states the fix directly. Accepted. |
| M4 interlocking geometry | Changed, accepted | Flower of life was rejected (not in the teardown). The vesica, inscribed polygons and chords do the interlocking job. |
| M5 positive band wording | Landed | "bare foil between". pin-H dropped. |
| M6 camera and edges | B landed in full. A partial. | A keeps "slightly tilted" (Andre's wording) but adds "paper running past every edge", which handles the card-edge risk. |
| S-a foil / emboss | B landed ("flush"). A kept "embossed" with a guard. | See A1. |
| S-b, S-c, S-d, S-e, S-f, S-h | Landed | Ring "three times hairline width, still fine"; pole past the top-left corner; corner words; "unevenly spaced"; symbols named in words; "fine fan". |
| Dead weight | Landed | |

### New or remaining risks

| # | Phrase or setting | Variant | Likely misread | Likelihood and why | Smallest fix |
|---|---|---|---|---|---|
| R1 | Image 2 = `dark-12244230231577014.jpeg` | A and B | This image's main shape is the rejected one. Opened this session, it shows evenly spaced concentric circles and straight spokes around one bright star in the dead centre, on a near-black ground, with dozens of fake handwritten labels. "Use image 2 only for its constellations and crossing lines" names a part of the image. It cannot stop the model copying the whole layout. | **High.** S1: the model "will match the original image's style, lighting, and perspective." The image is mostly one centred concentric chart, plus labels the role sentence does not exclude. | Drop image 2 and change the role sentence to: "Use image 1 only for its foil, light and constellations, and image 2 only for its off-frame charts, ring bundles and filament sunbursts." (pin-D becomes image 2.) Or, if Andre wants d1224 kept (decision 51), attach a crop of one corner of it with no centre and the fewest labels, not the whole image. That is his call. |
| R2 | "a pointed-oval lens where circles overlap" | A and B | "Lens" may come out as a glass or optical lens. The camera paragraph also says "long lens", which primes that reading. | Med. The same word is used twice with two meanings. [Inference] | "a pointed oval where two circles overlap". |
| R3 | "constellation stick figures … stride across the sheet" | A and B | "Stride" may draw walking figures: old-atlas figure drawings, people or animals, instead of dot-and-line stick figures. | Med-low. A walking verb next to "figures". [Inference] | "run across the sheet". |
| R4 | "one tethered to a ring" | A and B | A rope, chain or a ball on a string: an object, not a small star system sitting on an orbit. | Med-low. [Inference] | "one sitting on a ring". |
| R5 | "Every patch holds grid, rings, stars and links" | A and B | "Patch" may come out as sewn badges or fabric patches. "Links" may come out as chain links. | Low-med. [Inference] | "Every area of the sheet holds grid lines, rings, stars and constellation lines." |
| A1 | "slightly tilted" plus "embossed only a hair, lines fine and shadowless" plus "low glancing light" | A only | The tilt plus image 1's oblique angle gives perspective falloff. "Embossed" with raking light suggests ridges with shadows, and "shadowless" is a negation the model may skip (S3: positive framing). | Med. The words pull against each other, and image 1 is oblique. This is Andre's wording, so keep it and compare against B. | Optional: "foil only a hair above the paper, every line a thin flat stroke". |
| R6 | The figures list (hexagrams, triangles, squares, pentagram, twelve-sided band, oval, chords), about 315 words in all | A and B | Shapes come out as a catalogue of separate icons floating apart, not drawn into the rings. Later sentences get weaker (grid, flecks). | Med. No source sets a length limit [Unverified]. A seven-item list invites one of each. [Inference] | Already in the draft's own pre-mortem: add "drawn across the rings" after the list, and cut "Eight- and twelve-pointed star polygons repeat at many sizes, drawn flat" if Andre agrees. |
| R7 | "a filament sunburst" plus pin-D attached | A and B | pin-D's sunbursts glow, which goes against flat foil. A sunburst can also read as a lone bright star. | Low-med. It is one small item among six. | "a fine-rayed sunburst in flat gold line". |
| R8 | Counts: "Two dozen", "four to nine stars", "over a hundred", "Six" | A and B | Taken as rough amounts. Little harm. | Low. S4 favours exact numbers only for small counts. | None. |
| R9 | B: "mirror sheen" | B only | Bright reflection blobs on the foil. | Low. | None, unless it shows up in the test. |
