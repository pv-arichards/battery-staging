# Check: Squire prompt 1 (summer night), coverage critic

- Date: 2026-10-30
- Checked: `pv-arichards/battery-harness/pv-engineering/squire-dashboard/design/scene/prompt-1.md` (92 lines, read in full)
- Against: `design/scene/SPEC.md` (79 lines), `.impeccable.md` (41 lines), `design/scene/reference-teardown.md` (130 lines), all read in full. All six `design/scene/ref-*` images opened with Read and looked at directly.
- Role: hostile coverage critic. The file's own trace table (section 4) was not trusted; every rule was checked against the prompt text itself.
- Length re-measured: `wc -wc` on the exact prompt text gives 150 words, 901 characters (file says 902; difference is the trailing newline). Token count still not measured.
- No image was generated.

## Verdict: FAILS (as written)

It passes once the "must" fixes below are applied and re-checked. Reasons it fails now:
1. The "Ignore" column in section 2 never reaches the model. The prompt text only says what each image *guides*; nothing tells the model to drop the seated girl (refs #5 and #1), the city skyline (#5), the tree and clouds (#6 window), the Roman numerals and "LIX" sign (#1), daylight (#1) or the watermark (#1). Two of the three attached images have a person as their main subject. "The study is empty" is too weak to beat that.
2. "Summer" does not read in the image. Nothing visible separates this from a winter, spring or autumn night. SPEC wants 4 seasonal spaces, so the season must show.
3. "Nostalgic retro-game" (Andre's own words, `.impeccable.md` line 15) is missing entirely.
4. Two phrases work against "window and roof openings must be unobstructed" (SPEC line 18): "ribbed brass-and-glass roof" (ribs cross the sky) and "Warm amber lanterns throughout" plus ref #5, whose lanterns hang in front of the window.

## Coverage table

| Rule (source) | Status | Evidence in prompt | Fix |
|---|---|---|---|
| Background is the centerpiece (SPEC 11; .imp 19) | Covered | "Wide view of a vast ... observatory" | None |
| Whole room, floor to ceiling (SPEC 12) | Weak | "shows the whole room, wood floor to ... roof", but no placement; refs pull to a look-up slice | Add the teardown's placement (line 127): "floor along the bottom edge, roof and sky across the top third, window centered on the back wall" |
| Full-bleed 16:9 (SPEC 13; .imp 35) | Weak | Only the aspect setting; all 3 refs are portrait (teardown line 9) | Say it in words too: "a 16:9 widescreen establishing shot" |
| Overflow past every edge (SPEC 14) | Covered | "bookcases, balconies, arches and beams run past every frame edge" | None |
| Window + glass/open roof (SPEC 17) | Covered | "huge arched back-wall window and the glass roof" | Place the window: "centered" (SPEC 31 wants the main window view middle/right, not in the left third) |
| Openings unobstructed (SPEC 18) | Contradicted (partly) | "openings clear", but "ribbed ... roof" adds bars across the sky; "lanterns throughout" + ref #5 hang lanterns in front of the window | Use "open roof" or "frameless glass roof"; write "lanterns hang along the walls and desk, never in the window or roof" |
| Sky only (SPEC 34) | Weak | "open sky only", but ref #6 window shows a tree and clouds, ref #5 shows a city skyline, and the prompt never says to drop them | Add "no clouds, trees or buildings beyond the glass, only stars" phrased as "only stars beyond the glass"; or drop ref #5 |
| Summer starry night (SPEC 34) | Missing (summer) / Covered (starry night) | Summer is one word; starry night is well specified | Add one in-room summer signal that cannot block the sky: "lush green potted ferns and trailing ivy on the right-hand balconies, window sash propped open at its lower edge". Plants are seen in refs #1 and #4 (teardown line 107); this is still an author suggestion, so Andre must approve it |
| Magnus, white snowy owl (SPEC 22) | Covered, weak on size | "Magnus, a white snowy owl, perches on the lamp" | In a vast wide shot he may be tiny. Add "clearly visible" or move him to the desk edge nearer the camera |
| No franchise names (SPEC 24) | Covered | Plain words only | None |
| Modern desk, steampunk-styled (SPEC 19) | Weak | "modern brass, walnut and glass desk with two slim monitors" styles the desk, not the monitors | "two slim brass-framed monitors and a brass keyboard" |
| Desk on the RIGHT (SPEC 30) | Covered | "On the right" | None |
| Calm left third (SPEC 31) | Covered | "The left third stays calm: dim shelves in shadow" | None. Note: "dim" may read as a dead dark block, see "alive" row |
| No people (SPEC 21) | Weak | "The study is empty"; refs #5 and #1 both center a seated girl | "No people; Magnus is the only living thing in the room" (a plain negative is allowed when a reference forces it), or drop ref #1 |
| No lettering incl. clock numerals (SPEC 27; teardown 117) | Weak | "plain tick marks", "free of lettering"; but ref #1, whose job is "brass clockwork", is dominated by a Roman-numeral clock face | Drop ref #1, or say "clock faces with tick marks only, no numerals"; add "blank glowing monitor screens" |
| No painted constellations (SPEC 26, 60) | Covered | "scattered stars", Milky Way band, no lines | None |
| Grand (.imp 14) | Covered | "vast", "huge arched" | None |
| Warm (.imp 14) | Covered | "Warm amber lanterns" | Keep warmth but move lanterns off the openings (see above) |
| Alive (.imp 14, principle 3 "small living details") | Weak | Only Magnus; no small living details | The summer plants fix above also covers this |
| Anime style (SPEC 6 "steampunk anime fantasy") | Covered | "hand-painted anime background art: thin ink outlines, flat cel color" | Optional: add "fantasy" (Andre's word) |
| Nostalgic retro-game feel (.imp 15) | Missing | Nothing | Ask Andre before adding. Literal "retro game" may pull pixel art, which fights the anime-painting rule. Default suggestion: "cosy, nostalgic, like a beloved old adventure game's library", [Judgment] |
| Anti: cramped/cropped (.imp 28) | Covered | "Wide view", "whole room", level camera | None |
| Anti: cluttered (.imp 29) | Weak | Left third calm, but ref #1 is the busiest image of the six (teardown line 15, "busy") | Drop ref #1 |
| Anti: cheap generic AI (.imp 30) | Weak | "crisp orderly detail", which section 1 itself offers to cut to save tokens | Keep it; add "neat, evenly shaped book spines" (teardown line 118, warped books) |
| Under ~200 tokens (SPEC 43) | Weak | 150 words; the author estimates 195 to 225 tokens, unmeasured | Fixes above add words; pay for them by cutting the reference-role sentence if refs drop to 2, "Wide view of a" duplicates, and "thin ink outlines" |

## Trace table (section 4) errors found

- Row "Image 1 guides ..., image 3 brass clockwork": section 2 gives ref #1's job as "hanging brass lanterns, clocks, brass and teal detail". The prompt says "brass clockwork". The two do not match, and the teal is a daylight color.
- Row "openings clear": traced to SPEC line 18, but the same prompt adds roof ribs and lanterns that break it. The trace marks a rule met that the prompt partly breaks.
- Row "16:9 met by settings": true, but it is the rule most at risk (the author's own failure #1), so leaving it out of the words is a gap, not a cover.
- Sources: prompt-1's S2 names a cloud.google.com guide; SPEC's S2 names ai.google.dev. The author says quotes were "taken from the brief, not re-opened", so per the workspace rule they are [Unverified].

## Are the 3 chosen references the best of the 6?

- **#6 night-open-ceiling, room shape: right pick.** Only image with both a back-wall arched window and an open roof (seen directly). No people. Risk: portrait, steep look-up, tree and clouds in the window.
- **#5 night-arch-window, night mood: acceptable but risky.** Best warm-in / cool-out lantern mood (seen). But a girl is the subject, a city skyline fills the lower window, and lanterns hang in front of the window. Two of those break hard rules.
- **#1 clock-library, brass clockwork: wrong pick.** Daylight, a seated girl, a big Roman-numeral clock, a "LIX" sign, a watermark, confetti flecks, and the busiest frame of the six. It breaks people, lettering, numerals, night and cluttered. Its one job (brass clocks and lanterns) is easy to carry in words.
- **#3 gilded-starry-dome** is not a better swap: painted gold lines on the glass (seen) invite the forbidden painted constellations, and it is semi-realistic, not anime. Leaving it out was right.
- **Recommendation:** attach 2, not 3: #6 for room shape, #5 for lantern mood. Carry brass clockwork in words. If the result is too small or plain, test #3 later, as the author already proposes.

## The writer's own suggestions (section 5)

All are honestly labelled as suggestions. Judged one by one:

| Suggestion | Verdict |
|---|---|
| Level camera | Reasonable. Grounded in the teardown's 16:9 analysis (line 126) |
| Magnus on the desk lamp | Reasonable. Keeps him right (SPEC 31). Risk: too small to read; see fix |
| Two monitors and a lamp | Reasonable. Inside "monitors or a laptop" (SPEC 19) |
| Walnut wood | Harmless detail |
| Brass wall clock on a wall | Reasonable idea (clock tower), but the prompt never says which wall; it could land in the calm left third. Fix: "on the right wall" |
| Ribbed roof glass | Invented beyond the brief and harmful: adds bars across the sky that must be cut out (SPEC 18). Drop it |
| 3 of 6 references | Reasoning sound; choice of #1 wrong (above) |
| Summer by word only | Under-delivers the brief. The author avoided fireflies for a good reason (they block the sky), but stopped short of a signal that sits inside the room |

## Does "summer" read?

No. The only summer element is the word "summer". A clear sky with the Milky Way and blue nebula is the same in any season as far as a viewer can tell. With 4 seasonal scenes planned (SPEC line 6), summer must show visibly. Fix: in-room summer signals that do not touch the openings, such as lush green plants and ivy on the right-side balconies and a sash propped open low in the window. These are author suggestions (teardown lines 106 to 107), so Andre approves them before use.

## Must fixes before a credit is spent

1. Drop ref #1; attach #6 then #5 only, and rewrite the last sentence to two roles.
2. Turn the "Ignore" lists into prompt words: "no people; only stars beyond the glass, no skyline or trees".
3. Remove "ribbed"; keep lanterns off the window and roof.
4. Add a visible summer signal (Andre to approve which one).
5. Ask Andre how "nostalgic retro-game" should show without pulling pixel art.
6. Say "16:9 widescreen" in the words; center the window; brass-framed monitors with blank glowing screens.
7. Measure the token count after edits, or trim to about 140 words.

Status of this check: done by one critic agent; the second critic (misread) is separate.

---

## v2 re-check (2026-10-30)

- Checked: `design/scene/prompt-1.md` v2 section (lines 5 to 125, read in full); the v2 prompt is line 10.
- Against: `SPEC.md` re-read in full (90 lines; new "Season and game feel" section is lines 29 to 39, "Layout over the painting" lines 41 to 43); `.impeccable.md` (unchanged); the misread receipt `2026-10-30-squire-prompt1-critic-misread.md` (rows 8 to 13 and its suggested prompt, line 49).
- New reference `ref-crop-night-arch-window.jpg` opened with Read. Size measured with `sips -g`: 736 x 620. Seen: the person and the city skyline are gone; the window shows only stars. Still seen: one lantern hangs over the left edge of the arch and a second one over the right side.
- Length re-measured with `wc -wc` on line 10: 158 words, 956 characters (matches the file).

### Verdict: HOLDS WITH FIXES

All four of the v1 reasons for failing are fixed. The six fixes below are small word changes. Fixes 1 to 3 are must-fixes, because they touch success criteria in `SPEC.md` (lines 64 to 70).

### Did my v1 must-fixes land?

| v1 must-fix | Landed? | Evidence |
|---|---|---|
| 1. Drop ref #1; attach 2 references | Yes | Section 2 lists 2 references; ref-clock-library is dropped; brass clockwork is now in the words |
| 2. Put the "Ignore" lists into the prompt | Yes | "only deep indigo summer sky, Milky Way and stars"; "empty of people"; the crop removes the person and skyline (seen) |
| 3. Remove "ribbed"; keep lanterns off the openings | Partly | "ribbed" is gone. But "Lanterns line the center and right walls" puts lanterns on the center wall, which is the wall the window is on, and the crop still shows lanterns hanging over the arch. The misread critic's wording "away from the glass" (misread receipt line 36) was dropped |
| 4. A summer sign that shows | Yes | "Ivy, potted plants and fireflies on the right; curtains stir beside the window"; "summer sky" (SPEC lines 30 to 33, Andre's answers) |
| 5. Nostalgic retro-game feel | Yes | "nostalgic", the floor path between spots, "every object clearly readable"; "retro game" is kept out of the prompt (SPEC lines 34 to 38) |
| 6. 16:9 in the words; centered window; brass-framed blank monitors; a named wall for the clock | Mostly | "16:9 widescreen", "centered arched window", "dark blank screens", "Right wall: ... clock". Not done: the monitors are not styled ("two monitors"), so they may come out as plain modern black monitors |
| 7. Measure tokens or trim | No | 158 words, about 205 to 240 tokens by the author's estimate, still not measured; over the "~200" limit (SPEC line 54) |

### Rule-by-rule, v2

| Rule | Status | Evidence | Fix |
|---|---|---|---|
| Centerpiece, grand | Covered | "vast", "huge centered arched window" | None |
| Whole room, floor to ceiling (SPEC line 12; success criterion "shows the whole room") | **Weak, regressed** | v2 dropped "the whole room" and the floor-to-roof span. The misread critic's fix 8 (receipt line 34) kept "wood floor to ... roof" and dropped only "whole room"; v2 dropped both. The floor appears only as "a floor path" | Add "wood floor to glass roof in view" after "tilted gently up" |
| Overflow past every edge | Covered | "shelves, balconies and arches cut off by all four frame edges" | None. SPEC itself asks for both "floor to ceiling" in view and the roof "cut by the frame" (lines 12 and 14). These fit together only if the roof's edges run off the frame while the floor and the opening stay visible. Flag this for Andre; it is not a prompt fault |
| Full-bleed 16:9 | Covered | "16:9 widescreen" plus the aspect setting | None |
| Openings show sky only, nothing in front | **Weak** | "show only deep indigo summer sky" is good. New risks: the telescope (its tube may poke through the roof glass), lanterns on the "center" wall, and the crop's lanterns over the arch | "Lanterns line the right wall and the pillars beside the window, away from the glass"; "a telescope aimed upward, below the glass" |
| Summer reads | Covered | Plants, ivy, fireflies, moving curtains, summer sky; all from Andre's answers (SPEC lines 30 to 33) | None. Fireflies sit "on the right", so they stay out of the centered window |
| Explorable, readable (SPEC lines 35 to 37) | Covered, weak on placement | "A floor path links a balcony stair, a telescope platform and a desk nook on the right" does not say whether "on the right" covers only the desk or all three spots. The stair or the telescope could land in the left third | "...links a central balcony stair, a telescope platform under the roof, and a desk nook on the right" |
| Calm left third | Covered | "Left third: dim shelves in shadow"; lanterns and plants are placed center and right | Fix the placement of the stair and telescope above |
| No lettering | Covered | "dark blank screens", "blank-key keyboard", "book spines plain leather", "plain tick marks" | None |
| No people | Covered | "empty of people"; the person is cropped out of the reference | None |
| Night owl (Magnus) | Covered | "a white snowy owl perched on the lamp"; the name was dropped so it can't be painted as a label (misread receipt line 39) | None. The owl may still come out small; check it in the image |
| Modern desk, steampunk-styled, on the right | Weak (minor) | The desk is brass, walnut and glass; the monitors are not styled | "two brass-framed monitors" (2 words) |
| Anime style | Covered | "cel-shaded anime painting with ink outlines" | None |
| Warm, alive | Covered | "warm summer night", lanterns, fireflies, moving curtains | None |
| Anti: cluttered | Weak | v2 names more objects than v1: stair, telescope, desk nook, plants, fireflies, gears, clock. The author says the same (section 7, failure 3) | Accept the risk; the cut list below trims "brass gears" |
| Anti: cheap AI | Covered | "every object clearly readable"; plain spines | None |
| Under ~200 tokens | **Weak** | Estimated about 205 to 240 tokens | See the next section |

### Invented beyond Andre's answers?

Nothing harmful. Section 6 honestly labels every item that is not Andre's. One problem with the cut order (section 1):
- The cut list removes "nostalgic, cozy" first. "Nostalgic" is Andre's own feeling (SPEC line 35). "Cozy" is the coordinator's word, not Andre's (section 6 says so).
- Fix: keep "nostalgic". Cut, in this order: "cozy", "Right wall: brass gears," down to "Right wall: a clock with plain tick marks", and then "wide-angle view of", which repeats "widescreen". The two placement fixes above add about 12 words, so these cuts (about 8 words) only partly pay for them. Measure the tokens instead of estimating.

### Is the trace table now correct?

Mostly. I checked the misread-receipt rows it cites (8 to 13) and they say what the trace claims. Errors:
- **The "whole room" rule has no row.** The row "cut off by all four frame edges" says it "replaces 'the whole room'". That drops a SPEC success criterion instead of meeting it, and the misread fix it cites kept "floor to roof".
- **The "Lanterns" row cites misread row 10**, which said "away from the glass". v2 left that clause out, so the row claims more than the prompt delivers.
- **Row "Ivy, potted plants and fireflies on the right"** is correct against SPEC lines 31 to 32.
- **Section 4, the 4K line** is still unchecked, and the author says so. That is fine.

### Must fixes before a credit is spent

1. Add "wood floor to glass roof in view".
2. "Lanterns line the right wall and the pillars beside the window, away from the glass."
3. "a telescope aimed upward, below the glass"; put the stair and the telescope in the center, not the left third.
4. "two brass-framed monitors".
5. Keep "nostalgic"; cut "cozy" and "brass gears" first; measure the tokens.
6. Raise with Andre: SPEC line 12 ("floor to ceiling") against line 14 (the roof "cut by the frame"). This is a spec tension, not a prompt fault.

---

## Final check (2026-10-30, pre-spend)

- Checked: `scratchpad/p1-final.txt` (v3 with "fantasy" restored; "Milky Way and", "deep", "huge" cut; clock line shortened to "Right-wall clock: plain tick marks."). `wc -w -c`: 170 words, 1,018 characters. `grep` confirms "fantasy" present, "Milky", "deep", "huge" absent.
- Against: `SPEC.md` (read in full), both critic receipts including their v2 re-check sections, `prompt-1.md` v3. Both attached references opened with Read: `ref-night-open-ceiling.jpg` (tree and clouds in the arched window; floating glowing orbs in the roof sky; candles on books) and `ref-crop-night-arch-window.jpg` (Y-shaped center post; lanterns hanging over both arch edges; no person, no skyline).

### Verdict: PASS WITH FIXES

### 1. Critic fixes present?

| Fix | Source | Present |
|---|---|---|
| "small contained glows" replaces "readable" | misread N1 | Yes |
| Telescope low, below the glass | misread N2, coverage 3 | Yes ("low central telescope platform, aimed up below the glass") |
| Fireflies around the desk | misread N3 | Yes |
| Curtains on the wall beside the window | misread N4 | Yes |
| Lanterns away from the glass, right wall + window pillars | misread N5, coverage 2 | Yes |
| Owl on a desk lamp (lamp introduced) | misread N9 | Yes |
| "cozy", "brass gears" cut; "nostalgic" kept | misread N8/N10, coverage 5 | Yes |
| Floor-to-roof in view | coverage 1 | Yes, replaced by framing C wording (SPEC "Framing") |
| Stair and telescope central | coverage 3 | Yes |
| Brass-framed monitors | coverage 4 | Yes |
| Spec tension floor-to-ceiling vs overflow | coverage 6 | Settled by Andre's "C" |
| Measure tokens | coverage 5/7, misread 15 | **No.** Still unmeasured |
| Y-shaped center post (mullion) | misread N6 | Left as is per prompt-1.md v3 (default No). Open item, not a prompt fault |

### 2. SPEC rules covered?

| Rule | Covered by |
|---|---|
| Framing C | "wood floor and desk at the bottom; glass roof and starry sky rise past the top edge; shelves run past both side edges" |
| Sky-only openings | "centered arched window and roof glass show only indigo sky and stars" |
| Summer signs | "summer night"; ivy, potted plants, fireflies; curtains stir |
| Explorable / readable | floor path linking stair, telescope platform, desk nook; "crisp", "small contained glows" |
| Desk right, calm left third | "desk nook on the right"; "Left third: dim shelves in shadow" |
| No people | "The study is unoccupied" |
| No lettering | blank screens, blank-key keyboard, plain leather spines, plain tick marks |
| No franchise names | none used; owl in plain words |
| Owl | "a white snowy owl perches" on the desk lamp |
| Monitors blank | "dark blank screens" |

All covered.

### 3. Contradictions or known misreads

- No contradictions found between clauses.
- "fantasy" (restored, Andre's word): small risk it adds magic floating lights; ref 1 already has glowing orbs in its sky, which would sit in the openings. Guard: "only indigo sky and stars". Fallback: the sky-only edit pass in prompt-1.md v3 failure 1. [Judgment] Keep the word.
- "Images: 1 room shape only, 2 lantern mood only.": compressed form drifts from Google's "Image A for ... Image B for ..." pattern (G1); "Images: 1" can read as a count. [Judgment] Low-Med. Optional fix below.
- Ref 1 tree and clouds: guarded only by "only indigo sky and stars" now that "deep" is cut. Same as before; edit-pass fallback stands.

### 4. Length

- 170 words, 1,018 characters (`wc`). **Token count unmeasured**; no Gemini token counter was run. Rules of thumb (about 1.3 tokens a word, about 4 characters a token) give about 220 to 255 tokens [Unverified], likely over H1's "Keep it under ~200 tokens".
- Dead weight: almost none. Every remaining phrase maps to a SPEC rule or critic fix. Candidates if it must shrink: "Camera mid-height," (2 words; framing C sentence partly carries it); "on a summer night" could become "summer-night" (1 word). Do not cut the clock line: without a placed clock, "clock-tower" may put a clock face into the window.

### Fixes

1. **Required (fail closed):** measure the token count with a Gemini token counter before spending. If over 200, cut "Camera mid-height, " first, then rewrite "on a summer night;" as "summer-night" ("...observatory, summer night;" is not shorter, so use "...steampunk fantasy summer-night clock-tower..." only if needed).
2. **Optional:** replace `Images: 1 room shape only, 2 lantern mood only.` with `Image 1: room shape only. Image 2: lantern mood only.` (+2 words).

Not checked: actual model output (no image generated); Higgsfield upload order; 4K availability.

---

## v4 check (2026-10-30)

- Checked: `scratchpad/p1-v4.txt`, 186 words, 1,125 characters (`wc -w -c`). Adds Andre's approved warm amber light, brass clockwork, multi-storey balconies; drops "Camera"; "unoccupied" -> "empty".
- Against: `SPEC.md` and `.impeccable.md` (both read in full this session), both critic receipts, both attached references (seen with Read earlier in this check: the crop shows candle-lit balconies down the LEFT side and lanterns hanging over both arch edges).

### Verdict: PASS WITH FIXES

### (a) Misread risks from the additions

| # | Phrase | Likely misread | Likelihood [Judgment] | Fix |
|---|---|---|---|---|
| V1 | "multi-storey book balconies climb past both side edges" | "climb" says up, "side edges" says sideways; the model may resolve it as a tall look-up of stacked tiers and push the floor and desk out (framing C). Left balconies also copy the crop's candle rows into the left third | Med | "run past both side edges"; left-third line becomes "dim, unlit shelves in shadow" |
| V2 | "brass clockwork gears wrap the right-wall pillars" | "pillars" right after "window pillars" reads as the window's right pillar, so gears sit at the glass edge; also adds clutter on the already busy right side (desk, plants, lanterns, clock) | Med | Merge with the clock: "Right wall: a brass clockwork clock with plain tick marks." (saves 3 words) |
| V3 | "warm amber lantern light against cool indigo night, small contained glows" | Amber haze or bloom; three "night"s. The contrast is good, "small contained glows" guards the bloom | Low-Med | Move warmth onto the lantern line ("Warm amber lanterns hang ...") and the cool onto the sky ("only cool indigo sky and stars"); drop the standalone clause |
| V4 | "The study is empty" | Reintroduces misread v1 row 6: "empty" can read as a bare, sparse room, against "alive" | Med | Restore "The study is unoccupied" (same word count) |
| V5 | "Tilted gently up:" | Fragment with no subject; may not read as camera | Low-Med | "View tilted gently up:" |

### (b) Coverage (SPEC + .impeccable.md)

- Grand: "vast", multi-storey balconies, sky past the top edge. Covered.
- Warm: amber lanterns, desk lamp. Covered.
- Alive: owl, fireflies, stirring curtains, plants. Covered.
- Wonder, then at home: vast sky and roof (wonder); desk nook with owl, lamp, plants (home). Covered.
- Nostalgic: word kept. Explorable: path linking stair, balconies, telescope, desk; balconies strengthen it. Readable: "crisp", "small contained glows". Covered.
- Steampunk: brass clockwork, brass-framed monitors, brass desk. Covered.
- Framing C, sky only, desk right, calm left third, no people, no lettering, no franchise names, owl, blank monitors: all covered (as in Final check).
- Anti "cheap AI: warped books": only "book spines plain leather". Weak, accepted for length.

### (c) Length

- 186 words, 1,125 characters. Token count **unmeasured**; rules of thumb give about 240 to 280 [Unverified]. Over H1's "Keep it under ~200 tokens".
- Dead weight: "against cool indigo night" (third "night"; sky already carries indigo); "gears wrap the right-wall pillars" (duplicates the clock line). The fixes above remove both.

### Suggested v4.1 (181 words, 1,076 characters, `wc`; saved at `scratchpad/p1-v4-1-suggested.txt`)

```
16:9 wide-angle view of a vast, nostalgic steampunk fantasy clock-tower library observatory on a summer night; crisp cel-shaded anime painting, small contained glows. View tilted gently up: wood floor and desk at the bottom; multi-storey book balconies run past both side edges; glass roof and starry sky rise past the top edge. The centered arched window and roof glass show only cool indigo sky and stars. Warm amber lanterns hang on the right wall and window pillars, away from the glass. A floor path links a central balcony stair and a low central telescope platform, aimed up below the glass, to a desk nook on the right: brass, walnut and glass desk, two brass-framed monitors with dark blank screens, blank-key keyboard, a desk lamp where a white snowy owl perches. Ivy, potted plants and fireflies around the desk; curtains stir on the wall beside the window. Right wall: a brass clockwork clock with plain tick marks. Left third: dim, unlit shelves in shadow. The study is unoccupied; book spines plain leather. Image 1: room shape only. Image 2: lantern mood only.
```

### Confidence

- Content: confident v4.1 carries everything Andre asked for, with no clause fighting another. [Judgment]
- Not confident: token length (unmeasured, likely over 200) and actual output (no image generated). Required before spend: measure the token count. If over, the next cut is "and window pillars" (keeps lanterns off the arch edges, at the cost of warm light at the center).

---

## v5 (2026-10-30)

Written by this checker, as the coordinator asked, after Andre's new rule (`SPEC.md` "The sky is the focal point", line 40: "put more emphasis on the milky way band and other cosmos details. the background and sky are the focals"). Saved at `scratchpad/p1-v5.txt`. 196 words, 1,160 characters (`wc -w -c`).

```
A vivid Milky Way band arcs across an indigo summer night sky: dense layered stars and glowing blue nebula clouds split by dark dust lanes, seen through the glass roof and centered arched window of a vast, nostalgic steampunk fantasy clock-tower library observatory. 16:9 wide-angle view, tilted gently up; crisp cel-shaded anime painting, small contained glows. Wood floor and desk at the bottom; multi-storey book balconies run past both side edges; roof glass and sky rise past the top edge. The window and roof glass show only cloudless starry sky. Warm amber lanterns hang on the right wall, away from the glass. A floor path links a central balcony stair and a low central telescope platform, aimed up below the glass, to a desk nook on the right: brass, walnut and glass desk, two brass-framed monitors with dark blank screens, blank-key keyboard, a desk lamp where a white snowy owl perches. Ivy, plants and fireflies around the desk. Right wall: a brass clockwork clock with plain tick marks. Left third: dim, unlit shelves. The study is empty of people; book spines plain leather. Image 1: room shape and sky colour only. Image 2: lantern mood only.
```

### Sources

- G2 (Google Cloud "ultimate prompting guide for Nano Banana", opened this session with WebFetch): text-to-image "**Formula:** [Subject] + [Action] + [Location/context] + [Composition] + [Style]"; "describe the scene narratively". It puts the subject first in its formula. It does **not** literally say "put the main subject first", and it does not address prompt length. It also says to "start a prompt with a strong verb", which v5 does not do [Judgment: that line is about naming the operation; low cost].
- `ref-night-open-ceiling.jpg`, re-opened with Read: a diagonal Milky Way band of bright blue and cyan-blue nebula clouds, with darker gaps between them, dense fine white stars, on deep navy-indigo. Also a few warm glowing orbs and short streaks, and clouds plus a tree in the arched window.
- What comes from the reference: blue nebula clouds, the band, dense stars, indigo. **My suggestions beyond it:** "dark dust lanes" (the darker gaps are seen, but naming them as dust lanes is my wording); "arcs"; "vivid"; "layered".

### Changes from v4.1, and why

- **Sky moved first** and made the subject: band, nebula, dust lanes, stars (G2 formula; Andre's rule).
- **Cut: "curtains stir on the wall beside the window"** (8 words). This is the least important room detail: it is the spec's reading of "warm summer air", not Andre's own word, fireflies still carry warm air, and curtains are the room item most likely to cross the window, the hero of the picture now.
- **Cut: "and window pillars"** from the lantern line. It keeps lanterns off the arch edges around the hero sky. Cost: the window wall gets less warm light; the desk lamp and right wall carry the warmth.
- **Cut: "potted"** ("Ivy, plants" keeps Andre's "Green ivy and plants").
- **Merged** the warm/cool clause: "indigo" now sits on the sky, "warm amber" on the lanterns (saves about 6 words, same meaning).
- **Changed:** "show only indigo sky and stars" to "show only cloudless starry sky" (ref 1's window has clouds, which "sky" alone would allow); "The study is empty" to "empty of people" (empty study kept, bare-room misread closed); "Image 1: room shape and sky colour only" (ref 1 is now the nebula-colour source).

### Self-critique

Misread lens [Judgment, no image generated]:
- **Sky-first may shrink the room** into a thin border or turn it into a sky picture with a window frame. Med. Guard: "Wood floor and desk at the bottom" in the third sentence. Fallback: if the floor or desk drops out, move that sentence ahead of "16:9 wide-angle view".
- **"sky colour" role pulls ref 1's warm orbs and streaks** into the sky. Low-Med. They stay in the sky layer, so the cut-out still works; "fantasy" may encourage them.
- **Dust lanes read as clouds** and break "cloudless". Low. "dark dust lanes" inside "Milky Way band" is specific.
- **Balconies near the window:** the crop's balconies curve toward the arch. Med-Low. Guard: "run past both side edges".
- Lanterns, gears, owl, screens, keys, spines and clock: as in the v4 check, all guarded.

Coverage lens: framing C, sky only, sky as focal point, summer (summer night, ivy, plants, fireflies), explorable path, readable, desk right, calm left third, no people, no lettering, no franchise names, owl, blank monitors, grand / warm / alive, wonder then home, nostalgic, fantasy, brass clockwork, balconies, amber vs indigo: all present. Lost: moving curtains (spec "warm air", partly carried by fireflies). Warped books: weak, as before.

Length: 196 words, 1,160 characters. **Token count not measured.** Rules of thumb give about 255 to 290 tokens [Unverified], over "~200". Dead weight now: none I would cut without losing a rule. Next cuts if a measurement demands it: "blank-key keyboard" to "keyboard" (keys are tiny at this scale), then "Left third: dim, unlit shelves" to "Left third in shadow".

### Confidence

- Direction: confident it matches Andre's rule. The sky leads and carries the most detail. [Judgment]
- Not confident: the length (unmeasured and likely over), and whether sky-first pushes the room out of the frame. Only a generated image settles that one.

---

## v5 check (2026-10-30)

- Checked: `scratchpad/p1-v5.txt`, 193 words (`wc -w`). Change: the sky now leads the prompt, for Andre's "put more emphasis on the milky way band and other cosmos details. the background and sky are the focals" (SPEC "The sky is the focal point").
- Against: `SPEC.md`, `.impeccable.md`, this receipt (all read in full this check). Both references opened with Read this check.
- Sources opened this check: G-cloud https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana ("[Subject] + [Action] + [Location/context] + [Composition] + [Style]"; "Use positive framing"); G-blog https://blog.google/products/gemini/prompting-tips-nano-banana-pro/ ("clearly define the role of each" image; no order required); Higgsfield https://raw.githubusercontent.com/higgsfield-ai/skills/main/higgsfield-generate/references/prompt-engineering.md ("Keep it under ~200 tokens"; "Models distort with very long prompts").

### Verdict: PASS WITH FIXES

### Sky words vs the references (seen)
- Ref 1 (open ceiling): dense stars, soft cel-painted blue nebula clouds in the roof opening, darker gaps between them, a few glowing orbs and short streaks. Its arched window shows a daytime-blue sky with white clouds and a tree.
- Ref 2 (crop): dense layered white and gold stars only. No band, no nebula.
- "Milky Way band", "blue nebula", "dense layered stars": match. "dark dust lanes": only faint gaps in ref 1; slightly beyond, kept because Andre asked for more cosmos detail [Judgment].
- Beyond the references: "vivid" and "glowing ... nebula". Ref 1's nebula is soft and flat. These two words are the main "giant galaxy glow" (cheap AI) risk.
- "Image 1: ... sky colour": ref 1's window sky is daytime blue with clouds, so this can pull clouds into the window, against sky-only.

### Sky as focal, and the outdoor risk
- Sky-first follows G-cloud's subject-first formula. Room is named in the same first sentence ("seen through the glass roof and centered arched window of a vast ... library observatory"), and floor, desk, balconies follow. Outdoor-sky-only risk: Low-Med [Judgment].

### SPEC rules
- Framing C, sky-only openings, desk right, calm left third, explorable path, readable ("crisp", "small contained glows"), no people, no lettering, owl: all present.
- Summer: ivy, fireflies, summer sky present. Potted plants and stirring curtains (SPEC Season section) were dropped. Weak, still reads.

### Length
- 193 words. Token count unmeasured; rules of thumb give about 250 [Unverified], likely over "~200".

### Fixes
1. Must: replace `A vivid Milky Way band arcs across an indigo summer night sky: dense layered stars and glowing blue nebula clouds split by dark dust lanes` with `A soft, sweeping Milky Way band arcs across an indigo summer night sky: dense layered stars and soft blue nebula clouds split by faint dark dust lanes`.
2. Must: replace `Image 1: room shape and sky colour only.` with `Image 1: room shape and roof-sky nebula only.`
3. Optional: `Ivy and fireflies around the desk.` -> `Ivy, potted plants and fireflies around the desk.`
4. Required before spend: measure tokens. If over 200, cut `16:9` from the words first (the aspect setting carries it).

### Confidence
- Medium-high that v5 with fixes 1 and 2 is what Andre asked for: the sky is the subject and the densest part of the text. Not knowable without an image: whether the sky dominates the frame area. [Judgment]

### v5 addendum: re-judged on the overwritten file
- File was replaced mid-check. Re-read: 196 words, 1,160 characters (`wc -w -c`). Changes: "only cloudless starry sky"; "Ivy, plants and fireflies". Fix 3 above is now done. Fixes 1, 2, 4 still stand ("cloudless" blocks clouds but not ref 1's daytime-blue window or tree, so fix 2 stays).
- Room survival (author's doubt): replace the whole first sentence with `Inside a vast, nostalgic steampunk fantasy clock-tower library observatory, a soft, sweeping Milky Way band arcs across the indigo summer night sky beyond its glass roof and centered arched window: dense layered stars and soft blue nebula clouds split by faint dark dust lanes.` The sky stays the subject of the sentence; the room is fixed as the setting in the first 10 words. This also carries fix 1. [Judgment]
- Tokens (author's doubt): still unmeasured; ~255-290 is [Unverified]. Cuts if over 200, in order: `16:9 ` (setting carries it); `multi-storey `; `brass, walnut and glass desk` -> `brass-and-walnut desk`; `; book spines plain leather` -> `; plain leather spines`. Do not cut sky words, "cloudless", "Left third" or the lettering guards.
