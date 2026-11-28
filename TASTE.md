# Jackson's design taste: the baseline

Started 2026-10-30 at Jackson's request: "establish the baseline of what i like using squire as the illustrative example", so agents stop "reinventing the wheel". Every line cites where it came from. Jackson (first name; Andre is his middle name). Squire files are under `pv-arichards/battery-harness/pv-engineering/squire-dashboard/` (shortened to `squire/` below). Add to this file whenever he approves or rejects something; never remove a line without his word.

## The bar
- A showcase, not a tool look: "stop in your tracks", website of the year (`squire/docs/adr/` 51, 58).
- Never generic. After a round of sidebar, corner-tile and tab-panel layouts he asked: "do you always go with the most generic idea possible? Because that's what it seems that you're doing" (chat, 2026-10-30), and later "I don't like generic" (`squire/docs/reference/SPEC.md` "Concept round verdict"). Start from the subject's own world. (The movable dock, SPEC "Dock approved", and a bento that matches his pins, DECISIONS 58, are still approved.)
- Bold, one of a kind; "calm" was not his word (`squire/docs/adr/` 45). Gradients, decoration and motion are allowed "tastefully" (45).

## What he loves (with the Squire example)
| Taste | Squire example | Source |
|---|---|---|
| Instruments from the scene's own world as the interface | The clock dial ("I really, really liked the clock face"); the orbit system picked over clock and astrolabe | SPEC "Concept round verdict", "Instrument round" |
| Fine gold hairline linework: rings, tick bands, dotted rings, small planet and symbol glyphs, layered systems at many scales | Star-chart picks A, B, D, E, F, G, H | `squire/docs/history/2026-10-29/inspo-2026-10-29.md`; `squire/docs/explanation/reference-visual-teardown.md` |
| Stippled gold lines: rings, grid arcs and rays drawn as dotted, foil-like lines; stippled sun and planets | Squire orbit menu: "the menu is how i want the hairlines to look" | `squire/design/scene/ref-menu-hairlines.jpg`; chat 2026-10-30 |
| Gold-leaf sun and crescent moon with mosaic shards, small roundels and thin rings | Squire's collapse buttons: "how i want the sun and moon collapse btns to look" | `squire/design/scene/ref-sun-moon-buttons.jpg` (artist's work, style only); chat 2026-10-30 |
| Concentric orbits, "like you're looking at the orbit of a solar system" | Constellation redone as orbits | SPEC "Concept round verdict" |
| Old world, modernized: "old world modernized aesthetic", ornate gold frames on home modules only | Rome poster pick; black-and-gold framed page set | `squire/docs/adr/` 49, 50; 2026-10-30 "old world ornateness" |
| Soft nebula glow, never neon: highlights may glow "softly, like a dying star or nebula haze, never neon" | Glow on the one item that needs him | `squire/docs/adr/` 49 (line 105), 55; chat 2026-10-30 "add some old world ornateness plus that nebulae glow" |
| The painted scene is the hero, full-bleed, overflowing the screen; UI must not block it | Summer study spaces; "the background is the center piece" | `squire/docs/reference/SPEC.md` Scene rules |
| Glass UI, light: "reduce the dark tint by 75%" | Eleva shot: "i like the look of what i sent u for the ui but not so large or monolithic that it blocks the visual" | SPEC "UI reference"; chat 2026-10-30 |
| Alive, natural motion, not constant; no reduced motion for himself | Living scene, drift, ripple and telescope zoom | `squire/.impeccable.md`; DECISIONS 57, 58 |
| Things he can move and shape himself | Movable dock, icons or text, settings for opacity, idle fade, Zen mode | SPEC "UI behaviour and settings" |
| Steampunk anime fantasy; nostalgic, explorable, like a beloved game place | Clock-tower library observatory scenes | SPEC Objective, "Season and game feel" |
| Roman-style lettering as ornament, not copy: "a design aesthetic of old world mysticism" (numerals, Latin words, ring labels), engraved like `ref-sonnen-circkel.jpg`, set in Cinzel; not pixel fonts | Squire orbit menu band | chat 2026-10-30 |
| Accents stay faint: "It's not supposed to detract or distract from the main elements. It's supposed to accentuate." Twice asked fainter; settled at about 25% for lettering and ticks, 38% for rules | Squire orbit band | chat 2026-10-30 |
| Pixel art is for the background imagery and the elements that accent it, not lettering | Squire scenes and accents | chat 2026-10-30 |
| Tall, narrow sans display type for reading text; no serif there ("It's cheapening the look") | Big Shoulders Display + Source Sans 3 | DECISIONS 51, 58 |

## What he rejects
| Rejects | Example | Source |
|---|---|---|
| Generic, "cheap", "dated", "low-budget", "1998 junior work" | Every early draft | `squire/HANDOFF.md`; DECISIONS 58 |
| Code-drawn art standing in for real imagery | SVG/CSS scene art looked like clip-art | `squire/HANDOFF.md` "What failed" |
| Thick, cartoonish 3D metal rings; plain concentric circles around one lone star; "looks like math" | Rejected orrery and flat-chart images | `squire/HANDOFF.md` |
| Filigree mandalas, mosque domes, carved ornament as the complexity | Rejected pins I to P | `squire/docs/history/2026-10-29/inspo-2026-10-29.md` |
| Big monolithic panels over the art: "not so large or monolithic that it blocks the visual" | (my example: the full-width top bar in layout option 3) | chat 2026-10-30 |
| Purple and emoji (both "from one pick"), neon; glow on text | | DECISIONS 49, 55 |
| Nature/trees as the art behind charts (study spaces with plants are fine) | | DECISIONS 50 |

## What "thinking outside the box" means to him
- His clock-hands idea (2026-10-30) is the model: real things fused into the interface (a clock that tells the real time, orbits, page history on the hands), elements that move because of what he does. His words: "enhancing, collaborating, and brainstorming better ideas, winning awards, using your imagination, combining elements, playing with them, experimenting, tinkering, researching, finding other examples of people who have pulled it off" (chat 2026-10-30).

## How he judges
- From pictures, side by side with his references: "He judges from images, not descriptions" (`battery-harness/memory/HANDOVER-2026-10-30-0534.md` "Pitfalls"); "Judge side by side against his references" (`squire/HANDOFF.md`).
- Rough draft first: "i need to see what ur envisioning with a rough draft before i let u make a real version" (chat, 2026-10-30).
- He wants additions on top of his idea, labelled as mine, and every conflict raised before work starts (`battery-harness/AGENTS.md` "Never water down Jackson's request").

## How this file grows
- Ask him to refine it: "You also can ask questions to understand and refine my taste... if you don't know what a nebula glow is, then you would want to clarify with me" (2026-10-30). When a taste word is unclear, show a small visual of the possible readings and ask, one question at a time.

## Open (not yet his word)
- "Nebula glow": where it goes is now his word: "the glow around the individual points. For the different pages, not coming from the corner of the page" (chat 2026-10-30; my three drafts glowing from the corner were rejected). His answers (chat 2026-10-30): "it doesn't show anything. It just highlights the point so I can see it on these circles"; "when I hover, they grow brighter"; colour "a white gold"; texture "just a cloudy haze. Of dots. So like a sparkle, but it's more so a cluster of stars"; motion "A slow pulse"; size "no more than maybe 20-30% of a shadow"; from the live sample he picked "A, small": the haze reaches about 3 times the point's width (chat 2026-10-30).
- Ripple on click: "I want the ripple effect on click to be universal. Not everywhere, just where it's significant" (chat 2026-10-30). Which clicks count as significant is being asked.
- Significant clicks (for the ripple): "when I click to open a page or when I'm clicking through the depths" (chat 2026-10-30). "Depths" is already decided: going deeper from home to a page to one item and back (`squire/docs/adr/` 48), zooming like a telescope (49), the gold ripple opening into the constellation, then a star telescoping into its system (57, 58). Not to be re-asked.
- Gold is still the accent and the colour of the rings (chat 2026-10-30), overriding decision 59's icy blue.
- The ring of the page you're on is drawn "in the form of an astrolabe... a bit thicker and more ornate than the other thin constellation lines" (chat 2026-10-30). This is his own call, even though an engraved ring object was among pins he rejected on 2026-10-29.
- Day mode glass: "as transparent as possible and just blur the background with a slight tint so that the contrast does not cause illegibility" (chat 2026-10-30).
- Pulse: "very slow, very ease in, ease out at the same speed, but very lazily" (chat 2026-10-30).
- The orbit centre is not Home: "That isn't where I would think to click to get to home. I would just click that in order to expand and collapse. That menu." (chat 2026-10-30).
- Home: "Home can just be clicking on Squire, or if there is an icon for it or a place for it in the icon menu row, then that's fine" (chat 2026-10-30).
- How far "old world ornateness" goes before it tips into the rejected filigree, or into the rejected "gold engraved ring object" (pins I to P, `squire/docs/history/2026-10-29/inspo-2026-10-29.md`). The orrery-clock bezel is close to that object. Test in drafts, ask.

## Added 2026-11-02 (his words, from the Squire home-screen work)
Where these differ from an older line above, these are newer and win. Sources: `squire/workspace/scratch/home-build-plan-2026-10-31.md` (B<n> = line n) and his chat by time.
| Taste | Squire example | Source |
|---|---|---|
| Accents must be visible, not faint: the outer band is "embellished", not bare ticks; he could not see faint decoration. Replaces the "settled at about 25% / 38%" faintness in the row above for the band | Page-menu outer band: a filled ring with gold rules and engraved pattern | B474 "put an outer band on the page menu so that the outer band doesn't look like it just has spikes on it... I can't see the design that you put because they're barely visible." |
| Things must read on the bright day painting, and be brighter at night too | Page points and rings | B472 "Either the daytime view of the page menu needs to make the circles easier to see, or it needs to be made brighter for both the daytime and the nighttime." |
| Motion he can follow: things glide to where they go, never snap | Page points glide along their ring to a hand | B472 "they should glide there, not snap. Because then that means I lose sight of where they go as I click." |
| Slow, ancient, intentional motion for the instrument | Page menu opening and point travel | B480 "Make the page menu motions slower, more ancient and intentional." |
| Short, smooth feedback, never overlong | Click ripple about 1 second | B472 "the click with the ripples is overlong and not done smoothly." |
| Text he types must stand out from the scene | Search box fills in and goes bold while typing | B472 "It should be emboldened or fill in the search bar when I type in there." |
| A zen Japanese accent balancing calm with the bold | Whole home screen | asked 2026-11-02, "yes big time" (B465); first said chat 2026-10-29T18:40 |
| Personality and first feeling | Home screen | chat 2026-10-30T08:04: "Grand, warm, alive"; "Wonder, then at home" |
| Page-menu look: concentric gold hairline rings, dense radial lines, sacred-geometry band, scale ticks, gold planets on the rings, constellation lines, navy starfield | Page menu (read as the look; his earlier specific answers govern details) | B464 "use this as inspo for the page menu" (picture in `squire/design/source/ref-page-menu-2026-11-02.webp`, not tracked) |
| Arrows sit on either side of the button they belong to | Page-menu cycle arrows around the centre button | F126 "on either side of the circle icon"; B478 "I wanted the arrow on either side of the page menu icon." |
| The interface is built around the painting, never over it | Dashboard steps around the open menu; widgets keep off the pets and desk | chat 2026-10-29T22:34 "You don't cut down the tree, you build around the tree." |
| Accessibility is not a goal; interaction design and intuitive design are, and they are two separate things, intuitive the critical one | Whole app | chat 2026-11-02T02:34 and 02:36 |

## Pins he named (his word)
- Geometric grid embellishments: he pinned them as a look he likes, in his words "i also like the geometric grid embellishments seen here" (chat, 2026-10-29T18:39; the pin is the link in that message). Judged by eye at the checkpoint, side by side with the pin. They are separate from the star-line pattern over the page (build plan B194), which has its own Figma sample.
