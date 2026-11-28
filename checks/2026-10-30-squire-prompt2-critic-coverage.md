# Check: Squire prompt 2 (summer day edit of image 1), coverage critic

- Date: 2026-10-30
- Checked: `pv-engineering/squire-dashboard/design/scene/prompt-2.md` (38 lines, read in full). The prompt text (line 11) is 106 words (`wc -w`), under the spec's ~200 token limit (SPEC line 65).
- Role: coverage critic. I did not edit the prompt or any project file. The prompt's own trace table was not trusted; each rule was checked against the prompt text.
- Anything not backed by a quoted source below is marked "my judgment".

## Sources opened (with quotes)

- `design/scene/SPEC.md`, read in full (139 lines). Key lines:
  - Line 57: image 2 is "an edit of image 1. Change only the time of day to a summer day, with Tsugi in place of Magnus. Keep everything else exactly the same".
  - Line 56: image 1 approved with "two known departures: no screens on the desk ... and dark trees through the lower right window, behind the lamp."
  - Line 20: desk exception is for "The summer-night desk"; "Whether later scenes keep this or return to the modern setup is open."
  - Line 89: modern desk criterion "waived for image 1"; line 91: "The night image shows only sky through the openings"; line 92: "Image 2 keeps image 1's architecture."
  - Line 18: "The window and roof openings must be unobstructed so the sky can be cut out later".
  - Lines 31 to 34: summer shows as ivy and plants, "Warm air: fireflies, and curtains moving slightly", "Summer only in the sky".
  - Lines 41 to 43: Andre: "the background and sky are the focals"; "The Milky Way band and other cosmic detail ... are the main subject."
  - Line 112 (run-book check list): "sky only in the openings: no clouds, trees, skyline or objects across them".
  - Lines 21, 24, 28, 51 to 52: wide view; Tsugi "a golden shiba inu" in plain words, no franchise names; no lettering; desk right, left third behind the column.
- `.impeccable.md`, read in full (41 lines). Line 14: "grand, warm, alive". Line 36: "Vast space, warm light, small living details."
- Image 1 check receipt `checks/2026-10-30-squire-still-summer-night-check.md` (78 lines). Line 36: "Dark tree tops show through the lower right window". Line 32: clock "plain tick marks only, no numerals", book spines plain. Line 52: left strip is "a dark wall, dim shelves and one lit lantern". Line 53: fireflies are "faint orange specks", "No curtains anywhere".
- Earlier coverage receipt `checks/2026-10-30-squire-prompt1-critic-coverage.md` (structure only, for format).
- The image being edited, `scratchpad/composite-2400.jpg`, looked at directly: night sky with Milky Way, crescent moon and comets through the roof; gothic window wall; two spiral stairs and a central stair at left and centre; telescope on the balcony; desk lower right with plant, ivy, white owl, brass lamp, books; wall clock and lanterns far right; dark tree shapes in the lower right window behind the lamp.
- Day reference `design/scene/ref-day-gothic-window.jpg`, looked at directly: tall gothic window, bright sky with white clouds, a wall of green trees filling the lower window, warm sunlit floor, many plants, lit book spines.
- Google, https://ai.google.dev/gemini-api/docs/image-generation (fetched today). Inpainting template: "Using the provided image, change only the [specific element] to [new element/description]." and "Keep everything else in the image exactly the same, preserving the original style, lighting, and composition." Also: "The model will match the original image's style, lighting, and perspective."
- OpenAI, https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide (fetched today). "For edits, use “change only X” + “keep everything else the same,”" and "repeat the preserve list on each iteration to reduce drift." It also advises refining "with small, single-change follow-ups" and re-specifying details "if they start to drift."

## Coverage table

| Rule (source) | Status | Phrase in prompt | Note |
|---|---|---|---|
| Edit of image 1, Google template (SPEC 57; Google) | Covered | "Using the provided image, change only ... Keep everything else exactly the same" | Matches Google's wording. Google's template also says "preserving the original style, lighting, and composition"; the prompt rightly drops "lighting" (lighting is what changes) and keeps "camera framing" and "same painting style". |
| Time of day: summer day (SPEC 57) | Covered | "a bright, clear summer afternoon" | "afternoon" is the writer's pick (flagged). |
| Tsugi, golden shiba inu, plain words, no name (SPEC 24 to 25) | Covered | "a golden shiba inu sitting calmly in the same spot" | No name, no franchise. Good. |
| No people (SPEC 22) | Covered only by "keep everything else" | none | Image 1 has no people, and the edit keeps everything else. My judgment: low risk; no fix needed. |
| Summer signs by day: ivy and plants (SPEC 32) | Partly covered | "plants" in the keep-list | Ivy is not named. The ivy trailing over the desk is the main summer sign in image 1 (check line 53). Add "ivy" to the keep-list. |
| Summer signs: warm air, fireflies, curtains (SPEC 33) | Missing | none | Fireflies are left out on purpose (prompt line 30); image 1 has no curtains (check line 53). A day image may then show no "warm air" at all. Decision for Andre. |
| Summer only in the sky (SPEC 31, 34) | Weak | "cloudless pale-blue sky" | Spec line 34 only says the sky is "a summer night" for image 1. A pale blue sky reads as any clear day, not clearly summer (my judgment). Decision for Andre on sky look. |
| Sky only in the openings (SPEC 18; run-book 112) | Covered for clouds; conflicts on trees | "cloudless pale-blue sky through the glass roof and every window" | "every window" asks to remove the trees Andre kept in image 1 (SPEC 56), while "Keep everything else exactly the same" asks to keep them. The two parts of the prompt pull against each other. By day the trees will show much more plainly than at night (my judgment, from the day reference, where trees fill the lower window). Decision for Andre; then make the prompt say one thing. |
| Openings unobstructed (SPEC 18) | At risk | "soft sunlight streaming in" | "streaming" may paint visible light beams in the air in front of the glass, which would cross the sky (my judgment). |
| No lettering (SPEC 28) | Covered only by "keep" | "clock ... books" in the keep-list | Image 1 has plain clock ticks and plain spines (check line 32). Daylight will light dark book spines that were near-black; the model may add detail, including fake titles (my judgment). Not stated in the prompt. |
| Desk on the right (SPEC 51) | Covered | "desk ... in the same places" | |
| Calm left third (SPEC 52) | Not addressed | "sunlight ... falling across the floor, stairs" | Image 1's left strip is calm because it is dark (check line 52). Sunlight on the floor and stairs will light the left third. Calm is still possible if it stays plain; the prompt does not say so (my judgment). |
| Sky is the focal point (SPEC 41 to 43) | Weak | "cloudless pale-blue sky" | See "Can the sky be the focal point by day" below. |
| Warm (.impeccable 14, 36) | Partly covered | "soft sunlight" | The prompt turns the lanterns and lamp off, removing the warm amber points. Sunlight can carry warmth; "soft" does not say warm (my judgment). |
| Alive, small living details (.impeccable 14, 36) | Weak | "golden shiba inu" only | With fireflies dropped, the dog is the only living detail besides plants. |
| Image 2 keeps image 1's architecture (SPEC 77, 92; OpenAI) | Covered | "the camera framing, the room, the glass roof and window frames, the spiral stairs, balconies, telescope, railing, desk, plants, books, clock and lamp, in the same places and the same painting style" | Names the main objects, as OpenAI advises. The central straight stair and the lanterns are not named; "spiral stairs" alone may let the central stair drift. |
| Desk exception (SPEC 20, 56, 89) | Covered in practice, open in the spec | "desk ... books ... lamp" kept; no screens added | The prompt keeps the desk without screens, which follows "keep everything else" (SPEC 57). But the spec waives the modern desk only "for image 1" (line 89) and says later scenes are "open" (line 20). So the spec contradicts itself for image 2. Decision for Andre. |
| One change per edit (OpenAI) | Departs | "change only the time of day and the animal" | OpenAI advises "small, single-change follow-ups". The prompt makes two changes in one go, though SPEC 57 asks for both. The prompt's failure fixes (lines 33 to 35) already plan single-change follow-ups. Acceptable (my judgment). |

## Can the sky be the focal point in a daytime image?

- Andre's words were about night: "the milky way band and other cosmos details" (SPEC 42). By day the Milky Way, moon and comets cannot show, so that kind of focal point is gone.
- His second phrase still holds: "the background and sky are the focals". A day sky can be the focal point by being the brightest, largest open area, with the room darker around it (my judgment; image 1's check line 44 says the sky won there by being "the brightest open area of the frame").
- How the prompt handles it: it does not say the sky is the focal point. "cloudless pale-blue" makes it a bright but empty field. Then "sunlight ... falling across the floor, stairs and desk" moves light onto the room, which pulls the eye down and away from the sky.
- Options for Andre: (a) keep the sky plain, but make it the brightest and richest colour, for example "a deep summer-blue sky glowing brightest at the roof", and keep the room in softer light; (b) allow a few small high summer clouds as sky detail (clouds are sky, not objects; but run-book line 112 lists "no clouds" for the night check, so this needs his yes); (c) a pale daytime moon as a small sky detail.

## Extras not in the spec

1. "afternoon" (writer's pick; spec says only "summer day").
2. "lanterns and the desk lamp switched off" (writer's pick; affects "warm").
3. "soft sunlight streaming in and falling across the floor, stairs and desk" (writer's wording; not asked by the spec; risks light beams across the openings and a brighter left third).
4. "cloudless" and "pale-blue" (not in the spec for day; "cloudless" is backed by run-book line 112 for the night check only).
5. "every window" (goes further than "keep everything else", and removes the trees Andre kept).
6. "sitting calmly", on the desk (spec gives no place for Tsugi).

## Decisions for Andre

1. Trees in the lower right window by day: remove them (sky only), or keep them as in image 1?
2. Day sky look: plain deep blue, a few small summer clouds, or pale blue as written?
3. Lanterns and desk lamp by day: off as written, or left softly lit for warmth?
4. Time: afternoon as written, or another time of day?
5. Fireflies by day: leave out as written, or keep a few motes of light?
6. Tsugi's spot: on the desk where the owl sat as written, or somewhere else?
7. Desk in image 2: keep image 1's desk with no screens (matches "keep everything else"), or add the modern setup (SPEC line 89 waives it only for image 1)?

## Must-fix list

1. Remove the clash between "every window" and "Keep everything else exactly the same": once Andre answers decision 1, either name the trees in the keep-list or say "replace the trees in the lower right window with the same clear sky".
2. Make the sky the focal point in words, for example "the sky is the brightest part of the picture", and keep the room's light softer than the sky.
3. Change "sunlight streaming in" so it cannot paint beams across the glass, for example "soft warm daylight filling the room", and add "the left side stays plain and quiet".
4. Add "ivy" and "the central staircase" to the keep-list.
5. Add the no-lettering guard to the keep-list: "plain book spines and the clock's plain tick marks".
6. Get Andre's answer to decision 7 and write it into SPEC lines 20 and 89 so the spec no longer contradicts itself for image 2 (a spec fix, not a prompt fix; the writer makes it, not this critic).

## Overall

**PASSES WITH FIXES.** The template wording, Tsugi, the time of day, desk placement and the keep-list are right and sourced. It needs the six must-fixes above, and Andre's answers to the seven decisions, before a credit is spent.

## v3 re-check

Checked: the code block under "# Prompt 2, draft v3" in `squire-dashboard/design/scene/prompt-2.md`, `SPEC.md` lines 54-58 and 84-93, image 1, and Google's template as quoted above (Sources).

| Need | Source | Covered? | Prompt words |
|---|---|---|---|
| Edit of image 1, Google template opening | SPEC 57; Google "Using the provided image, change only the [specific element]..." | Yes | "Using the provided image, change only the time of day and the animal." |
| Google template keep clause | Google "Keep everything else in the image exactly the same, preserving the original style..." | Yes | "Keep the same painting style and everything else exactly the same as it is." Lighting is rightly not kept, since it is what changes. |
| Summer day | SPEC 57 | Yes | "a bright summer day" |
| Tsugi in place of Magnus, in the owl's spot | SPEC 57, 90; Andre's answer | Yes | "Replace the white owl with a small live shiba inu dog ... sitting in the same spot". The name "Tsugi" is rightly left out, so it cannot be painted as words. |
| Sky deep blue and cloudless | Andre's answer (prompt-2.md line 3) | Yes | "a cloudless deep-blue sky" |
| Trees kept | Andre's answer (prompt-2.md line 3; SPEC 56) | Yes, by "everything else exactly the same" | Small risk from "through the ... windows" (misread receipt v3 row B). Optional: "windows, above the trees". |
| Nothing else in the room changes | Andre "image is fine as is" (SPEC 56) | Yes | No additions, no lighting picks, no keep-list. |
| 16:9 | SPEC 85 | Yes, in settings | "16:9" in the settings line (prompt-2.md line 5). |
| No lettering | SPEC 28, 87 | Not written; relies on the keep clause | Optional: "with plain book spines" (misread receipt v3 row F). |
| Image 2 keeps image 1's architecture | SPEC 92 | Yes | "everything else exactly the same" |
| Length under ~200 tokens | SPEC 65 (S1) | Yes | 74 words (`wc -w`). |

No must-fix: every spec rule for image 2 and every Andre answer is carried.

**Overall: PASSES.**
