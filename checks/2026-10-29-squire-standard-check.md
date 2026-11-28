# Check receipt: Squire design standard v0.1 and round-2 fixes

Checked 2026-10-29 by an independent checker. I did not write these files and I edited none of them. This receipt is the only file I wrote.

Files checked:
- Check 1: `pv-arichards/battery-harness/pv-engineering/squire-dashboard/design/SQUIRE-DESIGN-STANDARD.md` (266 lines, read in full).
- Sources opened in full: `DECISIONS.md` and all seven files in `design/research/` (awards, craft, glass, layout, navigation, aesthetics, skills audit).
- Check 2: the "Fixes applied" section of `checks/2026-10-29-squire-research-round2-check.md`, compared with the research files and the receipt's tables.

Verdict words:
- MATCHES = the rule says only what its cited source says (a direct application of it is fine).
- OVERSTATES = the rule adds a number, an "only/never/no", a wider scope, or a claim that sits only in the researcher's "for Squire" line. The standard's own header says such rules must carry [Inference]. Most do not.
- NO SOURCE = nothing cited supports it. WRONG SOURCE = cited item does not contain it. (None found.)

Rule I used so that every "applied to Squire" line is not flagged: a rule is MATCHES if it is a plain application of the source. It is OVERSTATES only if it adds something the source does not say and does not mark it [Inference].

"Andre conflict" in a note means the rule contradicts or stretches an Andre decision and the standard does not say so.

## Check 1: rule-by-rule

Rows are numbered by section.rule. Where a rule bullet holds several cited claims, it is split (a, b, c).

### Header and section 1 (purpose and the bar)

| ID | Rule | Source cited | Verdict | Note |
|---|---|---|---|---|
| 0.1 | Andre's decisions outrank research and skills | skills audit notes; D45 | MATCHES | The audit notes say "Andre's decisions win". D45 only lets Andre's own words outrank the checklist's style limits; it does not state the general rule. Audit notes carry it. |
| 1.1 | First thing he opens, open all day | D48 | MATCHES | |
| 1.2 | Showcase; "stop in your tracks" bar | D51 | MATCHES | |
| 1.3a | Awwwards weights Look 40, ease of use 30, new ideas 20, content 10; "so effort goes there first" | AW 1 | OVERSTATES | Page says Design / Usability / Creativity / Content. "New ideas" is a rename of Creativity. "Effort goes there first" is the researcher's for-Squire line, not tagged [Inference]. |
| 1.3b | Developer score grades accessibility and speed | AW 2 | MATCHES | Accessibility and WPO are listed scores. |
| 1.3c | "Winners score evenly across their axes, not as a spike" | AW 7 | OVERSTATES | AW 7 rests on one CSSDA Website of the Day (8.18 / 8.15 / 8.02). One site cannot support "winners". |
| 1.3d | Apple traits: Interaction, Visuals and Graphics, Tide Guide, powerful features in minimal screen | AW 8, 9, 10, 14 | MATCHES | Quotes and the Tide Guide wording match the Apple awards page (I opened it). |
| 1.4 | Site of the Year rewards spectacle on marketing sites; do not model Squire on it | AW 16 | OVERSTATES | One checked winner (Lando Norris, a brand site). The other 2025 winner (Messenger) was not opened. "Rewards spectacle" is the researcher's reading. |
| 1.5 | Design engineer owns the problem end to end | CR F24 | MATCHES | The quote only says "blend aesthetic sensibility with technical skills". I opened the Vercel page: its "Independent ownership" section supports the ownership claim. |
| 1.6 | Craft is the floor; choosing where to polish reads as senior | CR F29, F31 | MATCHES | |
| 1.7 | "Senior work sets a written quality bar and holds each build to it. This file is that bar" | CR F32 | OVERSTATES | Quote: "Set quality standards for your area". It does not say "written" or "holds each build to it". Those are the researcher's for-Squire line. |

### Section 2 (composition)

| ID | Rule | Source cited | Verdict | Note |
|---|---|---|---|---|
| 2.1 | Scene is background, panes are foreground; "only these two layers decide depth" | GL 1; D50 | OVERSTATES | GL 1 quote says materials create depth between foreground and background. "Nothing else decides depth" is the researcher's for-Squire line. D50 "art and content blend into one page" is quoted correctly. |
| 2.2a | Art is real imagery, not drawn in code | D51 | MATCHES | |
| 2.2b | Never raw Pinterest pin photos; commissioned, made by Andre, licensed or generated | SA C item 7 | MATCHES | Word for word the auditor's checklist. It is the auditor's view, not an Andre decision. Section 14 item 8 still lists the art source as open, so the rule reads firmer than the status. |
| 2.3 | Art themes cosmos, library, observatory. No nature, no green, no red, no purple | D49, D50 | OVERSTATES | D50: art behind charts stays cosmos/library/observatory, not nature. "No green, no red" is D50. D49 says "Frosted glass, purple and emoji from one pick are not used": purple is dropped from one pick, not banned everywhere. Andre conflict (purple scope), not flagged. |
| 2.4 | Inspect AI art for errors | AW 30 | MATCHES | |
| 2.5 | "Text never sits directly on the scene. Every text area has a solid or near-solid fill" | AE F18; GL 22 | OVERSTATES | AE F18 is about patterns (not behind paragraphs); the "solid fill" wording is the researcher's. GL 22 says measure contrast against what the text sits on; it does not forbid text on the scene. Also pulls against D50 "art and content blend into one page" and against section 3's translucent panes. |
| 2.6 | Home is six modules of different sizes | D48 | MATCHES | Brief, priorities, Flags, what changed, lanes, coming up = six. |
| 2.7 | Most important module is biggest; priorities largest | LH 6; D48 | MATCHES | |
| 2.8 | One focal point per screen | AW 32; LH 12; SA row 20 | MATCHES | SA row 20 ("pick ONE focal point") carries "one". The two NN/g quotes say only "not everything emphasized". |
| 2.9 | Order modules by importance | LH 7 | MATCHES | |
| 2.10 | Nine or fewer tiles | AW 23 | MATCHES | Fixed wording matches the freeCodeCamp page ("recommended", plus the hierarchy warning). |
| 2.11 | Larger tile shows more layers; tile neither empty nor packed | LH 10, 11 | MATCHES | "More layers" is an application of Apple's "avoid expanding smaller content to fill". |
| 2.12 | Home shows only what matters now | LH 1, 8, 9 | MATCHES | |
| 2.13 | At most two disclosure levels past home; home as level zero is [Inference] | LH 3; D48 | MATCHES | Inference is labeled and sent to Andre. |
| 2.14 | No oversized greeting or decorative disc in the top third | SA row 4, SA B item 8 | MATCHES | Auditor's finding. |
| 2.15 | No cards inside cards; Flags rows plain | SA row 21 | MATCHES | |
| 2.16 | "Posture: dense, quiet and keyboard-first" | SA row 4 | OVERSTATES | SA row 4 says the interaction-design skill's "sovereign" posture is "dense, muted, keyboard-first", applied by the auditor. Section 14 item 10 still lists density as undecided (LH conflicts 2 and 5: Few dense vs Apple glanceable). D45 asks for a "bold, one-of-a-kind look". Andre conflict (quiet vs bold), not flagged. |

### Section 3 (glass and surfaces)

| ID | Rule | Source cited | Verdict | Note |
|---|---|---|---|---|
| 3.1 | Solid pane first; see-through only inside `@supports` | GL 14 | MATCHES | |
| 3.2 | "Solid panes" switch because reduce-transparency is not in every browser | GL 15, 16 | MATCHES | Fact is MDN's; switch is the researcher's recommendation, fairly applied. |
| 3.3 | Glass only on control/navigation layer, never content | AW 17, 18; GL 2 | MATCHES | Note: the side panel (rule 8.5) holds who's who and the glossary, which is content. See problem 11. |
| 3.4 | Glass on one to three panes | AW 19; GL 3 | MATCHES | Count flagged as researcher's reading. AW 19 says "one or two", GL 3 says "2 to 3"; the standard merges them. |
| 3.5 | No glass tile inside a glass pane | GL 3 | OVERSTATES | The nesting ban appears only in GL 3's for-Squire line. The Apple quote says "limit these effects to the most important elements". |
| 3.6 | Text-heavy panes more opaque; clear glass only for small icon-only controls | GL 4, 6 | OVERSTATES | First half is Apple's quote. "Clear glass only for icon-only" is the researcher's line. (AW 20 says clear glass is for components over rich imagery.) |
| 3.7 | Dim bright scenes about 35%, test on real image | AW 20; GL 5 | MATCHES | |
| 3.8 | Two or three thickness tokens; small body text only on regular or thick | GL 6 | OVERSTATES | Quote: thicker is more opaque and better for fine text. Token set and "only" are the researcher's line. |
| 3.9 | One blur layer behind a group of tiles | GL 11 | MATCHES | Inference labeled. |
| 3.10 | Pick materials by meaning, not color | AW 21 | MATCHES | |
| 3.11 | "Depth comes from one stacked shadow token" | GL 18 | OVERSTATES | Quote is only the z-order of multiple shadows. "Depth comes from" and the three layers are the researcher's line. |
| 3.12 | Grain: tiny SVG noise at 3 to 6% opacity | GL 20 | OVERSTATES | Quote only says feTurbulence makes a Perlin image. 3 to 6% is the researcher's number with no source. |
| 3.13 | Blend modes only on small accents, never text | GL 21 | OVERSTATES | Quote is only the definition. The restriction is the researcher's, and the page says blend cost was not covered. |
| 3.14 | Ornate gold frames on home modules only | D50 | MATCHES | |
| 3.15 | Patterns around text containers, very low contrast, one pattern family per screen | AE F10, F18, risk 5 | OVERSTATES | "One family per screen" is marked [Inference] in the research (risk 5); the standard drops the label. D50 asks for lattices, Japanese waves and star-chart line work together. Andre conflict, only partly covered by 14.11. |

### Section 4 (typography)

| ID | Rule | Source cited | Verdict | Note |
|---|---|---|---|---|
| 4.1 | Headings follow Rome poster: tall, thin, condensed, navy/gold/parchment | D51 | MATCHES | |
| 4.2 | Thin weights only at large sizes | LH 17 | MATCHES | |
| 4.3 | Display faces about 24 px and up | AE F22, F24; AE recommendation | MATCHES | 24 px is the researcher's [Judgment] in the Recommendation, cited as such. |
| 4.4 | All-caps inscription faces for short labels only | AE F23, risk 10 | MATCHES | Tension with 13.2 and 12.1, see problem 11. |
| 4.5 | Fonts self-hosted | D47; AE F21; SA row 27 | MATCHES | |
| 4.6 | Two or three families, about five rem sizes, body 16 px+ | SA row 27, 6 | MATCHES | |
| 4.7 | Hierarchy by weight and color as well as size | LH 16 | MATCHES | |
| 4.8 | Prefer a variable font | AW 27 | MATCHES | AW 27 also says "one variable font for headings and UI", which sits oddly with 4.3 (display face plus UI face). |
| 4.9 | `font-display` and fallback stack | SA row 27; AE risk 7 | MATCHES | Inference labeled. |
| 4.10 | "Inter is not used: the skill bans it, and the research's first-pick pairing is struck" | SA row 14 | OVERSTATES | `aesthetics-2026-10-29.md` pairings 1 and 5 still list Inter; pairing 1 is still marked "first pick". Nothing is struck. SA row 14 also says to ask Andre whether that skill's build path fits D47. |

### Section 5 (color)

| ID | Rule | Source cited | Verdict | Note |
|---|---|---|---|---|
| 5.1 | Navy base, steel blue second, gold only accent | D49 | MATCHES | |
| 5.2 | "No green, red or purple anywhere, including status colors" | D49, D50 | OVERSTATES | D50 says no green, no red. Purple: see 2.3. "Including status colors" is in neither decision. Andre conflict, not flagged. |
| 5.3 | Dark default; light = old chart paper with navy; both from start | D47, D49 | MATCHES | |
| 5.4 | "Follow the OS theme by default, with a user switch" | AW 29 | OVERSTATES | AW 29 quote: "allow users to switch to dark mode". It does not say follow the OS. It contradicts D49 (dark default) and rule 5.3 in the same section. The note and 14.4 disclose the conflict, so the contradiction is not hidden, but the rule is still listed as a rule. |
| 5.5 | Dark mode is not inverted; base and raised surface tokens | AW 28 | MATCHES | |
| 5.6 | Fix a short palette up front | LH 18 | MATCHES | |
| 5.7 | "Gold is rationed: the accent means 'look here' and nowhere else" | LH 12, 13 | OVERSTATES | LH 13's quote is about finding the one flagged item. D49/D50/D51 use gold for frames, lattices, star-chart line work and heading lettering, "used on purpose: this is the bold part". The rule forbids what Andre asked for. Andre conflict, not flagged (14.11 covers ornament level, not gold). |
| 5.8 | Navy and off-white, not pure black/white; gold desaturated on dark | AE F20; risk 6 | MATCHES | |
| 5.9 | Soft glow only; glow cheapened a draft | D49; D51 | MATCHES | Conflict disclosed. |
| 5.10 | Color never the only cue; solid vs dashed + label | NM 14, 15; D48 | MATCHES | |
| 5.11 | Three token layers, W3C format, both themes | D47; SA row 11 | MATCHES | |

### Sections 6 and 7 (spacing, motion)

| ID | Rule | Source cited | Verdict | Note |
|---|---|---|---|---|
| 6.1 | One spacing scale, no raw px | SA rows 6, 13 | MATCHES | |
| 6.2 | One fixed tile gap | LH 15 | MATCHES | |
| 6.3 | Inner gaps smaller than outer | LH 14 | MATCHES | |
| 6.4 | Empty space on purpose | AE F1, F3 | MATCHES | |
| 6.5 | Nudge by 1 px | CR F13 | MATCHES | |
| 6.6 | Alignment pass on rail and tab bar | CR F18 | MATCHES | Squire has a rail (D50) but no tab bar is defined anywhere. |
| 6.7 | Works at 320, 768, 1024, 1440 | SA row 13 | MATCHES | |
| 7.1 | Every animation has a written purpose | CR F4; AW 26; NM 22 | MATCHES | |
| 7.2 | One signature motion: telescope zoom, in going down, out going up | SA rows 12, 24; NM 23; D48 | MATCHES | |
| 7.3 | About 100 ms feedback, 200 to 300 ms page/zoom, under 300 ms UI | NM 24; CR F2 | MATCHES | |
| 7.4 | "Ease-out for entrances. No linear or ease-in on entrances" | CR F1 | OVERSTATES | Quote: "Most frequently, you'll want to use an ease-out". The ban is the researcher's. |
| 7.5 | Nothing started from the keyboard animates | CR F3 | MATCHES | Tension with the telescope zoom if it is opened by keyboard (problem 11). |
| 7.6 | Every motion interruptible | CR F5 | MATCHES | |
| 7.7 | Popovers and toasts start about scale(0.95) plus fade, never scale(0), grow from the opener | CR F6, F7 | OVERSTATES | Quote: scale(0) "can make an animation feel off". 0.95 is the researcher's number. F7 covers popovers only, not toasts. |
| 7.8 | Press feedback about 0.97 | CR F8 | OVERSTATES | Quote gives "~0.96, ~0.9, or so". 0.97 is the researcher's number. |
| 7.9 | "Animate only `transform` and `opacity`. Never animate blur radius or CSS variables" | GL 10, 30 | OVERSTATES | GL 30: transforms are hardware accelerated; animating a CSS variable triggers paint. GL 10: avoid blur transitions when Reduce Motion is on (Apple, reduced motion only). No source says "only transform and opacity" or "never blur" outside reduced motion. |
| 7.10 | View transitions optional with fallback | GL 25; AW 25 | MATCHES | |
| 7.11 | Scroll effects in CSS inside `@supports` | GL 26, 27; AW 24 | MATCHES | |
| 7.12 | Map laid out once; anything self-moving over 5 s needs pause | NM 20 | MATCHES | |
| 7.13 | Optimistic updates with rollback | CR F16 | MATCHES | |
| 7.14 | Arrow-key lists | CR F12 | MATCHES | |

### Sections 8 and 9 (navigation, states)

| ID | Rule | Source cited | Verdict | Note |
|---|---|---|---|---|
| 8.1 | Icon rail opens a second menu with words; filter chips | D50 | MATCHES | |
| 8.2 | Rail icons need visible labels (conflict disclosed) | NM 1; LH 24 | MATCHES | |
| 8.3 | Do not hide the rail; two levels | LH 25; NM 3 | MATCHES | |
| 8.4 | Disclosure groups are buttons with `aria-expanded` | NM 4 | MATCHES | |
| 8.5 | Side panel opens from any page, non-blocking | D48; NM 7 | MATCHES | |
| 8.6 | Focus in on open, Escape closes, focus returns | NM 8, 9, 10 | MATCHES | Inference labeled. |
| 8.7 | Panel never fully covers focused element | NM 6 | MATCHES | |
| 8.8 | Hover content dismissible, hoverable, persistent | NM 11 | MATCHES | |
| 8.9 | One search box on every page | NM 12; D48 | MATCHES | |
| 8.10 | Skill map shows a limited set by default | NM 13 | MATCHES | |
| 8.11 | Map buttons and keyboard; outline list | NM 18, 19 | MATCHES | Inference labeled. |
| 9.1 | Written state list per module | SA rows 4, 13 | MATCHES | |
| 9.2 | Own-layout skeletons; under 10 s | CR F14, F15 | MATCHES | |
| 9.3 | Spinner delay and minimum time | CR F17 | MATCHES | |
| 9.4 | Empty state wording | SA row 7 | MATCHES | |
| 9.5 | Age label; dim after one workday | D48 | MATCHES | |
| 9.6 | Failed state wording; brief first sentence; "Refresh failed" area | SA row 7; D48; D43 | MATCHES | |
| 9.7 | "Now: <step> (since <time>)" | D44 | MATCHES | |
| 9.8 | Guesses labeled | D48 | MATCHES | |

### Sections 10, 11, 12 (accessibility, performance, copy)

| ID | Rule | Source cited | Verdict | Note |
|---|---|---|---|---|
| 10.0 | "Target: WCAG 2.2 AA" | none | NO SOURCE | No bracket. No decision or finding sets AA. (A passing phrase "while Squire targets AA" in the navigation research has no origin either.) |
| 10.1 | Text contrast 4.5:1, large 3:1, worst patch | AW 34; GL 22; AE F19 | MATCHES | |
| 10.2 | Shade background until it passes | GL 23 | MATCHES | |
| 10.3 | 3:1 for edges, outlines, focus rings, icons, map lines | GL 24; NM 16; AE risk 4 | MATCHES | |
| 10.4 | Check light and dark separately; `check_contrast.py` | GL 9; D47 | MATCHES | |
| 10.5 | `:focus-visible` ring that follows corners | CR F10, F11 | MATCHES | |
| 10.6 | Sticky parts never hide focus | AW 34; NM 6 | MATCHES | WCAG 2.4.11 confirmed as AA on the W3C page. |
| 10.7 | Targets 24 by 24 px | AW 34; NM 17 | MATCHES | |
| 10.8 | Drag also works by click | NM 18 | MATCHES | |
| 10.9 | Reduced motion: fades, zero parallax, "skip view transitions" | GL 10, 28, 29; CR F9; NM 21 | OVERSTATES | GL 25 says "the pages I fetched did not give reduced-motion advice for this API, so that rule is mine". The cited findings do not carry "skip view transitions". |
| 10.10 | Reduced transparency and switch set panes opaque | GL 15, 16 | MATCHES | |
| 10.11 | Increased contrast and forced colors behavior | GL 17 | MATCHES | |
| 10.12 | Test in three states | GL 8 | MATCHES | |
| 11.1 | LCP 2.5 s, INP 200 ms, CLS 0.1 at 75th percentile | AW 35; GL 31 | MATCHES | |
| 11.2 | Scene is an `<img>` with high priority, not lazy, not script-injected | GL 31, 32, 33 | MATCHES | |
| 11.3 | High priority on one or two images | GL 32 | MATCHES | |
| 11.4 | AVIF plus JPEG, 2 or 3 widths; size budget unsourced | GL 34 | MATCHES | Gap disclosed. |
| 11.5 | Measure blur on a mid-range phone | AW 35; GL 13 | MATCHES | GL 13 is a blog; the standard does not repeat that caveat. |
| 11.6 | Subset fonts to Latin | AE risk 7 | MATCHES | Inference labeled. |
| 12.1 | Sentence case, short labels | D47 | MATCHES | |
| 12.2 | Buttons say what they open | SA row 7 | MATCHES | |
| 12.3 | Plain counts, not "FIVE" or stroke numerals | SA row 25 | MATCHES | |
| 12.4 | Brief is three or four sentences with source links; no clock/date/weather | D48, D49 | MATCHES | |
| 12.5 | "Priorities and to-dos show who gave each one and the quote" | D48 | OVERSTATES | D48: priorities each "with its source"; to-dos from manager or senior each "with who gave it and the quote". Priorities do not require the speaker and quote. |
| 12.6 | Who's who: name and role; uncertain labeled | D41 | MATCHES | |
| 12.7 | Glossary sourced; Squire's explanations labeled | D48 | MATCHES | |
| 12.8 | Fake data, kept on this Mac | D47 | MATCHES | |
| 12.9 | Demo framing: story with "Andre has 4 tools open" | CR F26 | MATCHES | Story framing is F26. "4 tools" is the researcher's invented example, not a fact (D13 says non-facts have no place in the folder). Label it as a sample. |

### Section 13 (template tells)

| ID | Rule | Source cited | Verdict | Note |
|---|---|---|---|---|
| 13.0 | "Each one is banned unless Andre asked for it by name" | SA rows 2, 18, 20, 21; SA C 12 | OVERSTATES | The audit lists these as signs of generated work. "Banned unless named" is the standard's own policy. D45: gradients and decoration are "allowed tastefully" because Andre "didnt ban" them. Andre conflict (gradient text 13.9, glow 13.10), not flagged. |
| 13.1 | One accented word in a headline | SA row 2 | MATCHES | |
| 13.2 | Tracked all-caps labels over content | SA row 2 | MATCHES | |
| 13.3 | Numbered markers on non-sequences | SA row 2 | MATCHES | D49 allows a numbered path for real sequences; the rule says "not a sequence". |
| 13.4 | Middle-dot meta strings | SA row 2 | MATCHES | |
| 13.5 | "→" on links | SA row 2 | MATCHES | |
| 13.6 | Cards inside cards | SA row 21 | MATCHES | |
| 13.7 | Big-number small-label stat tiles | SA row 21 | MATCHES | |
| 13.8 | Identical card grids | SA row 21 | MATCHES | |
| 13.9 | Gradient text on big headings | SA row 18 | MATCHES | Source fidelity fine; see 13.0 for the D45 conflict. |
| 13.10 | Neon-like glow as stand-in for delight | SA rows 10, 20 | MATCHES | |
| 13.11 | Boldness spread over many elements | SA rows 2, 20 | MATCHES | |
| 13.12 | "LABEL // YEAR" labels, made-up numbers | SA row 18 | MATCHES | |
| 13.13 | Charts that encode nothing defined | SA row 28 | MATCHES | |
| 13.14 | Polish before structure and states | SA row 23 | MATCHES | |
| 13.15 | Effects noticed for their own sake; motion for show; scroll hijacking | AW 5, 26, fads table | OVERSTATES | AW 5's quote is "Good functionality makes the experience center stage and the technology invisible" (Webbys), which does not ban effects. "Scroll hijacking" has no finding, only a fads-table verdict. The NN/g line in the table ("Motion for motion's sake is not usability") is on the NN/g page (I opened it) but not in finding #22's quote. D45/D49/D51 want a bold, noticed look; the telescope zoom is itself a noticed effect. |
| 13.16 | Copying award sites' weak accessibility | AW 3 | MATCHES | I re-opened the three Awwwards pages: A24 accessibility 6.80 and Lando Norris 7.00 are each the lowest of six scores; Cartier 8.00 is not. |

### Section 14 (open questions) and section 15 (checklist)

Section 14 has 14 questions, not rules. Every reference in them resolves: 14.3 (SA row 20), 14.5 (NM 1), 14.6 (LH 3), 14.10 (LH conflicts 2 and 5), 14.11 (LH 19 to 22), 14.12 (taste-design vs D51), 14.14 (SA row 10). They are not counted in the totals.

| ID | Check (short) | Source cited | Verdict | Note |
|---|---|---|---|---|
| 15.1 | Design brief with Andre's yes, "calm" removed | SA C 1; D45 | MATCHES | |
| 15.2 | Success as side-by-side test | SA C 3; D51 | MATCHES | |
| 15.3 | Journey map | SA C 4 | MATCHES | |
| 15.4 | 5 rivals, 3 works torn down | SA C 5 | MATCHES | |
| 15.5 | 3+ different layout sketches | SA C 6 | MATCHES | |
| 15.6 | Art source recorded | SA C 7 | MATCHES | |
| 15.7 | Four token files | D47; SA row 11 | MATCHES | File names are in SA row 11. |
| 15.8 | Type limits | SA row 27 | MATCHES | |
| 15.9 | Fonts local | D47 | MATCHES | |
| 15.10 | No raw px spacing | SA row 6 | MATCHES | |
| 15.11 | Six modules, priorities largest | D48; LH 6 | MATCHES | |
| 15.12 | Navy, steel blue, gold and neutrals; no green, red, purple | D49, D50 | OVERSTATES | Inherits 5.2 (purple, status colors). "Neutrals" is in no decision. |
| 15.13 | Text contrast over worst patch | AW 34; GL 22 | MATCHES | |
| 15.14 | Non-text 3:1 | GL 24; NM 16 | MATCHES | |
| 15.15 | Keyboard run | CR F10; NM 6, 8 to 10 | MATCHES | |
| 15.16 | 24 by 24 targets | AW 34; NM 17 | MATCHES | |
| 15.17 | Reduced-motion run | GL 28, 29 | MATCHES | |
| 15.18 | Solid-panes and contrast states | GL 8, 15, 16 | MATCHES | Applies only if glass is allowed (problem 7). |
| 15.19 | Only transform and opacity animate | CR F4; GL 30 | OVERSTATES | Inherits 7.9. |
| 15.20 | Durations 100 to 300 ms; ease-out | NM 24; CR F1, F2 | MATCHES | |
| 15.21 | Zoom with reduced-motion version | SA C 10 | MATCHES | |
| 15.22 | Five states per module | Section 9; SA row 13 | MATCHES | |
| 15.23 | Stale label and dimming | D48 | MATCHES | |
| 15.24 | Four widths, no sideways scroll | SA row 13 | MATCHES | |
| 15.25 | LCP, INP, CLS | AW 35; GL 31 | MATCHES | |
| 15.26 | Scene image tag, AVIF + JPEG | GL 32, 34 | MATCHES | |
| 15.27 | Tell scan | SA C 12 | MATCHES | |
| 15.28 | One focal point; squint and five-second tests | SA C 13 | MATCHES | |
| 15.29 | Chart job and palette check | SA row 28 | MATCHES | |
| 15.30 | Copy checks | SA rows 7, 25; D49 | MATCHES | |
| 15.31 | React and TypeScript | D47 | MATCHES | |
| 15.32 | Separate-agent critique with receipt | SA C 15 | MATCHES | |
| 15.33 | Process log | CR F19, F20 | MATCHES | |

### Check 1 totals

Counts come from the table rows above (counted with grep after writing, see below).

| Section | Rows | MATCHES | OVERSTATES | NO SOURCE | WRONG SOURCE |
|---|---|---|---|---|---|
| Header + 1 | 11 | 7 | 4 | 0 | 0 |
| 2 | 17 | 13 | 4 | 0 | 0 |
| 3 | 15 | 8 | 7 | 0 | 0 |
| 4 | 10 | 9 | 1 | 0 | 0 |
| 5 | 11 | 8 | 3 | 0 | 0 |
| 6 | 7 | 7 | 0 | 0 | 0 |
| 7 | 14 | 10 | 4 | 0 | 0 |
| 8 | 11 | 11 | 0 | 0 | 0 |
| 9 | 8 | 8 | 0 | 0 | 0 |
| 10 | 13 | 11 | 1 | 1 | 0 |
| 11 | 6 | 6 | 0 | 0 | 0 |
| 12 | 9 | 8 | 1 | 0 | 0 |
| 13 | 17 | 15 | 2 | 0 | 0 |
| 15 | 33 | 31 | 2 | 0 | 0 |
| Total | 182 | 152 | 29 | 1 | 0 |

No citation points at a missing or wrong item: every finding id, SA row, SA C item, and decision number cited exists and says something related. The 29 OVERSTATES are about what the rule adds, not about where it points.

## Check 1: problems and fixes

Material first (these change what gets built), then minor.

1. **Gold rationing contradicts Andre (5.7).** Andre made gold the one accent and asked for gold frames, lattices, line work and heading lettering (D49, D50, D51). The rule says gold means "look here" and nowhere else. Fix: replace with "Gold is the only accent (D49). Ration the loudest gold (full-strength fills, glow) for what needs attention [LH 12, LH 13, Inference]; frames, line work and lettering stay quiet." Add a question to section 14: where does decorative gold end and signal gold begin?
2. **Color ban goes past the decisions (2.3, 5.2, 15.12).** D50 bans green and red. D49 drops "frosted glass, purple and emoji from one pick". "Purple everywhere" and "including status colors" are in no decision. Fix: write "No green or red (D50). Purple from the one pick is not used (D49)". Move "purple elsewhere" and "status colors" into section 14 as questions. Drop "and neutrals" from 15.12 or mark it [Inference].
3. **Two contradicting theme rules (5.3 vs 5.4).** Fix: delete 5.4 from the rules and keep it only as 14.4. Reword 5.3 to "Dark is the default (D49), with a user switch (AW 29)".
4. **Blanket ban overrides D45 (13.0, 13.9, 13.10).** Andre said gradients and decoration are "allowed tastefully". Fix: change the intro to "Banned by default. Allowed where Andre has allowed them (D45: gradients, decoration, glow) with a written reason per use", and add a section 14 question on gradient text and glow.
5. **Motion rule has no source for "only transform and opacity" (7.9, 15.19).** Fix: "Prefer `transform` and `opacity`. Do not animate CSS variables [GL 30]. Under reduced motion, no blur transitions [GL 10]. Any other animated property needs a measurement." Change checklist 15.19 to match.
6. **The Inter claim is false as written (4.10).** The research still lists Inter as first pick. Fix: "Inter is not chosen: the web-artifacts-builder skill advises against it [SA row 14]. Whether that skill's build path applies is Andre's call." Also strike or annotate Inter in `aesthetics-2026-10-29.md` pairings 1 and 5, or drop "is struck".
7. **Glass pending status is incomplete (section 3 intro).** The intro says rules 3 to 9 wait on Andre and 1, 2, 10 to 13 apply either way. But rules 1 and 2 only matter if there is see-through glass, and 14 and 15 are not classified. Sections 10.10 to 10.12, 11.5 and checklist 15.18 also assume glass. The intro also quotes D49 with an ellipsis that removes "purple and emoji". Fix: list every glass-dependent rule (3.1 to 3.9, 10.10, 10.12, 11.5, 15.18) as pending, say 3.10 to 3.15 apply either way, and quote D49 in full.
8. **Posture and density (2.16).** Fix: "Posture: keyboard-first, built to stay open all day (D48). Density is undecided (14.10)". Drop "dense, quiet" or tag it [Inference from SA row 4] and note D45's "bold".
9. **Text on scene (2.5).** Fix: "Text sits on panes whose fill passes contrast over the worst scene patch [GL 22, GL 23]. Patterns stay off paragraphs [AE F18]". Drop "never directly on the scene" unless Andre confirms, since D50 says art and content blend.
10. **Pattern cap (3.15).** Fix: tag "one pattern family per screen" as [Inference, AE risk 5] and add it to the 14.11 ornament question, because D50 asks for lattices, waves and line work together.
11. **Internal tensions the standard does not name.** (a) 7.5 says nothing started from the keyboard animates, but the telescope zoom (7.2) and map keyboard control (8.11) are keyboard-reachable: fix by saying which wins. (b) 4.4 allows Cinzel all-caps labels but 13.2 bans tracked all-caps labels and 12.1 says sentence case: fix by saying Cinzel labels are the one allowed exception, or ban them. (c) 4.3 asks for a display face plus a UI face, AW 27 says one variable font for both: fix by choosing. (d) 3.3 puts glass on the side panel, but 8.5 says it holds who's who and the glossary, which is text content: fix by making the panel opaque or saying glass is only on its frame.
12. **One source for "winners" and "spectacle" (1.3c, 1.4).** Fix: "The CSSDA site of the day scored almost level on three axes [AW 7, one site]" and "The 2025 Site of the Year Lando Norris is a brand site [AW 16]; the other winner was not opened." Mark as [Inference] before using them as rules.
13. **No source for the AA target (10.0).** Fix: add "[AW 34 names WCAG 2.2; AA level is Judgment, Andre to confirm]" or move it to section 14.
14. **Missing [Inference] tags (1.3a, 1.7, 2.1, 3.5, 3.6, 3.8, 3.11, 3.12, 3.13, 7.4, 7.7, 7.8, 10.9, 12.5, 13.15).** Fix per rule: add [Inference] where the number or "only/never" is the researcher's line, and correct 1.3a to the page's words (Design, Usability, Creativity, Content). Specifics: 7.8 use "about 0.96" (the quote's number) or tag 0.97 as a choice; 7.7 drop "toasts" or tag it; 10.9 move "skip view transitions" to [Inference, GL 25 says "that rule is mine"]; 12.5 split into "priorities: source; to-dos: giver and quote"; 13.15 drop "scroll hijacking" or add a finding for it.
15. **Open art-source status (2.2b).** Fix: add "(auditor's rule, pending 14.8)". Same for other auditor-only rules (2.14, 2.16).
16. **Invented example (12.9).** "Andre has 4 tools open" is a made-up count. Fix: "Monday 9am, Andre has several tools open (sample wording; replace with the real count after the journey map)".
17. **Material 3 gap not disclosed.** D50 names Material 3 layout guidance as a source to research. Every M3 page failed to load (LH, NM, GL all say so), and the standard never says it has no M3 backing. Fix: add one line in "How to read this".
18. **Header promise vs practice.** The header says rules built on for-Squire lines carry [Inference]. Only eight or so do (2.13, 3.4, 3.9, 4.9, 8.6, 8.11, 11.6). Fix: apply problem 14, or soften the header to "most".

## Check 2: "Fixes applied" in the round-2 receipt

Method: the receipt's fixes were applied to the research files at 18:59. There is no copy of the files from before the fixes, so I could not diff old against new. I compared instead (a) the quote counts per finding against the receipt's tables, (b) every quote and score value against its live page (curl, plain fetch), and (c) each reworded claim against its quote and page. One page (Webby) refused my plain fetch (HTTP 403); I did not retry with a browser disguise.

| Fix listed | What the file now says | Quote count vs receipt table | Quote on live page | Claims only what the quote says | Verdict |
|---|---|---|---|---|---|
| Awards #3 | "Two of the three... (A24 6.80, Lando Norris 7.00) had accessibility as their lowest dev score; Cartier did not (8.00)" | table: no count; 4 score values | A24: six scores, accessibility 6.80 is lowest. Lando: 7.00 is lowest. Cartier: 8.00 is not (7.40 is). All values and the 8.00 / 8.60 comparisons are on the pages. | Yes | OK. Its for-Squire line still says "their weak accessibility" (a trend from two sites). Minor. |
| Awards #4 | "seven criteria" with seven listed | 1 = 1 | Not re-fetched (403 to my plain fetch). Receipt says it found seven. | The file lists exactly seven, matching the receipt's list | OK on the receipt's word; I did not independently confirm. |
| Awards #6 | Marker "[quote not verbatim-checked: page is JavaScript-rendered]"; fads row says "not verbatim-checked" | n/a | Not re-fetched (JS page) | The marker covers the quote only. The 2025 and 2026 winner names and years (rule text) are still stated as fact. The receipt's fix said to mark both the quote and the winners [Unverified]. | PARTIAL. Fix: change the marker to "[Unverified: quote and the 2025/2026 winners; page is JavaScript-rendered]", and put the same on the fads-table row. |
| Awards #8 | "Apple defines each of the six categories separately and frames the awards as recognizing 'innovation, ingenuity, and technical achievement'" | 1 = 1 | Both quoted phrases are on the Apple page; six category names found | Yes | OK |
| Awards #10 | "Tide Guide... 2026 Visuals and Graphics winner... also listed in the Interaction category... clear full-screen charts" | 1 = 1 | Quote on page. Apple page lists Tide Guide under Apps Winner in Visuals and Graphics. | Yes. Liquid Glass and time-of-day claims removed from this rule; time-of-day is kept in #11, which has its own quote ("designed to match the color of the sky throughout the day", on the page). | OK |
| Awards #21 | "Apple says glass adapts when people turn on reduce-transparency or increase-contrast, and to pick materials by meaning" plus note that the settings half is outside the quote | 1 = 1 | Quote on page. The sentence about accessibility settings that "reduce transparency or increase contrast" is on the same page. | Yes, and the note says so | OK |
| Awards #23 | "recommends nine or fewer boxes... warns uniform grids can lose visual hierarchy" | 1 = 1 | Quote on page; the page lists "Limited Visual Hierarchy" from uniform structure | Yes | OK |
| Awards #30 | Reworded to the receipt's fix; adds the stock-photo scope, [Inference] for scene art, and says the quote covers only the error check | 1 = 1 | Quote on page. NN/g page: no evidence AI images reduced trust (77 participants, stock-style photos). | Yes | OK |
| Awards #31 | "up to 4x faster... warns that breaking basic interaction paradigms hurts usability" | 1 = 1 | Quote on page. Page says "up to four times faster". | Yes | OK |
| Awards #34 | "4.5:1 and 24x24... New in 2.2: focus not obscured (AA) and focus appearance (AAA)"; "visible focus" dropped | 2 = 2 | Both quotes on pages. W3C new-in-2.2 lists 2.4.11 AA, 2.4.12 AAA, 2.4.13 AAA, and "24 by 24 CSS pixels". | Yes | OK |
| Craft F26 | "Stories are more persuasive and more likely to generate buy-in." | 1 = 1 | Quote on page | Yes | OK |
| Formatting notes: awards #1, #2, #3, #10 | Present in the file | n/a | #1 confirmed: Awwwards prints "Design : 40% points". #2 and #3: values are table cells, so the note is accurate. #10: confirmed earlier. | Notes are accurate | OK |
| Formatting notes: glass #11, #14, #29, #30 | Present in the file | n/a | #14 confirmed: the "only shows through transparent..." sentence is on the openreplay page, not on MDN. #29: page prints "true / false". #11: the Apple page shows a link where the word GlassEffectContainer would be (my text strip found no such word). #30 not separately re-opened. | Notes are accurate as far as checked | OK |

URLs: every URL I opened for these findings is the one named in the file and returned HTTP 200, except the Webby page (403 to my fetch). I could not compare against a before-fix copy, so "no URL changed" is confirmed only in the sense that each current URL is live, is the one the receipt named, and holds the quote. Quote counts match the receipt tables in every case checked.

Check 2 totals: 11 reworded findings (10 awards, 1 craft): 9 OK, 1 OK on the receipt's word only (awards #4), 1 PARTIAL (awards #6). Both formatting-note groups (awards, glass) are accurate. No quote or URL was found altered. The "Not done" list in the fixes section is honest: the browser-version numbers and second quotes for awards #19, #26, #28, #29 and craft #24 are still unverified, and I did not check them either.

Check 2 problems and fixes:
- Awards #6: marker covers the quote but not the winner names. Fix as in the table.
- Awards #4: no independent confirmation from me. Fix: have a checker with a real browser re-open the Webby page.
- Awards #3 for-Squire line still generalizes ("their weak accessibility") from two sites. Fix: "two of the three sites I opened."

## Receipt status

This receipt is itself unchecked until a separate agent re-reads it. Everything above was opened in this session; the one thing I did not verify is the Webby page (403).

## Revision 0.2 applied

Applied 2026-10-29 by the agent that wrote v0.1 (not this checker). One revision; no new rules added. Rule numbers kept, so the IDs above still point to the same rules (5.4 is now a "Removed" note). Copy of v0.1 kept in the session scratchpad as `standard-v0.1.md`. Revision 0.2 itself is UNCHECKED.

SQUIRE-DESIGN-STANDARD.md:
- Header: version 0.2; status line points to this receipt. Added: decision wins over conflicting research, and the research view goes to section 14. Added: no Material 3 guidance backs the standard, because every M3 page failed to load (problem 17).
- 1.3a: page's own words (Design, Usability, Creativity, Content); "effort goes there first" tagged [Inference from AW 1].
- 1.3c: now "one CSSDA Website of the Day scored almost level", [AW 7, one site]; generalization tagged [Inference].
- 1.4: now names Lando Norris as a brand site, says the other winner was not opened; "not the model" tagged [Inference].
- 1.7: quote's words used; "written, held to each build" tagged [Inference from CR F32].
- 2.1: "only these two layers decide depth" tagged [Inference from GL 1].
- 2.2b: marked "auditor's rule, pending question 14.8" (problem 15).
- 2.3: now "No green or red [D50]. Purple from the one pick is not used [D49]"; purple everywhere moved to 14.16.
- 2.5: replaced with the receipt's fix (pane fill passes contrast over the worst patch [GL 22, GL 23]; patterns off paragraphs [AE F18]); D50 named as winning; text on the scene moved to 14.19.
- 2.14: marked auditor's finding.
- 2.16: "dense, quiet" removed; now "keyboard-first, built to stay open all day"; D45 "bold" named as winning; density and quiet vs bold moved to 14.10.
- Section 3 intro: D49 quoted in full. Glass-dependent list completed: 3.1 to 3.9, 10.10, 10.12, 11.5, checklist 18. Rules 3.10 to 3.15 apply either way (problem 7).
- 3.5, 3.6 (second half), 3.8, 3.11, 3.12 (3 to 6%), 3.13: tagged [Inference] with the reason; source claim cut to what the quote says.
- 3.15: one-family cap tagged [Inference, AE risk 5]; D50 named as winning; cap moved into 14.11.
- 4.10: "bans" changed to "advises against"; Inter pairings now marked struck in the research; build-path question pointed at 14.7.
- 5.2: replaced per problem 2; purple elsewhere and status colors moved to 14.16 and 14.17.
- 5.3: now "dark default [D49], with a user switch [AW 29]".
- 5.4: removed as a rule; replaced by a note that D49 wins and the OS-theme view is 14.4.
- 5.7: now "gold is the only accent and is used for frames, line work and lettering [D49, D50, D51]"; decision named as winning; "look here only" view moved to new 14.15.
- 7.4: ban on linear and ease-in tagged [Inference].
- 7.7: claim cut to the quotes (no scale(0), grow from opener); 0.95 and toasts tagged [Inference].
- 7.8: 0.97 changed to the quote's "about 0.96".
- 7.9: replaced with the receipt's fix (prefer transform and opacity; no CSS-variable animation [GL 30]; no blur transitions under reduced motion [GL 10]; other properties need a measurement).
- 10.0: AA target given a source note: tagged [Judgment], with the WCAG 2.2 understanding pages already cited (contrast minimum, non-text contrast, focus not obscured, target size, dragging movements); level moved to 14.18 for Andre.
- 10.9: "skip view transitions" tagged [Inference], quoting GL 25 "so that rule is mine".
- 10.10, 10.12, 11.5: marked "Pending glass, question 14.1". 11.5 also notes GL 13 is a blog.
- 12.5: split: priorities show source; to-dos show giver and quote.
- 12.9: "4 tools" replaced with "several tools", marked sample wording (problem 16).
- 13.0: "banned unless asked by name" replaced: banned by default; D45 and D49 allowances win for items 9 and 10, with a written reason per use; pointed at 14.2.
- 13.15: rewritten to the Webby quote's words; "scroll hijacking" dropped; ban on noticed effects tagged [Inference], conflict with D45, D49, D51 and the zoom named.
- Checklist 12: "neutrals" tagged [Inference] and sent to 14.17; purple limited to the one pick.
- Checklist 18: marked pending glass.
- Checklist 19: matches the new 7.9.
- Section 14: items 2, 4, 10 and 11 widened (gradients and glow vs D45; OS theme vs D49; quiet vs bold; one pattern family vs D50). New items 15 to 23: decorative vs signal gold, purple, status colors and neutrals, AA level, text on the scene, keyboard vs zoom (problem 11a), Cinzel labels vs the all-caps tell (11b), one font vs two (11c), side panel glass vs content (11d).
- Problem 18 (header promise): handled by tagging every OVERSTATES rule above, so the header's [Inference] promise now holds for them.

Research files (Check 2 fixes and the Inter note):
- `aesthetics-2026-10-29.md`: font pairings 1 and 5 and the Recommendation line now carry a note that Inter is struck per the skills audit row 14.
- `awards-trends-2026.md` #6: marker changed to "[Unverified: quote and the 2025/2026 winners; page is JavaScript-rendered]"; the fads-table row now carries the same.
- `awards-trends-2026.md` #3 for-Squire line: now "the weak accessibility seen on two of the three sites I opened".
- Not done: the awards #4 re-check in a real browser (the Webby page needs a browser this agent did not use).

## Re-check of 0.2

Re-checked 2026-10-29 by the same independent checker, after the coordinator said the standard is now 0.2. I did not edit the standard or the research files. Scope: only the items in "Revision 0.2 applied" above. I read the full 0.2 text of each changed rule and the changed research lines, and compared each against the same sources as in Check 1 (research findings, DECISIONS.md). I did not re-fetch pages: no new quote or URL was added, and the wording of each cited quote was already confirmed in Check 1 and Check 2. Same verdict words as before. I read the research edits in place; there is still no pre-edit copy to diff.

Question asked of every row: does the rule now say only what its source says, and does it override an Andre decision without saying so.

| ID | Changed to | Source | Verdict | Note |
|---|---|---|---|---|
| H1 | Decision wins over conflicting research; research view goes to section 14 | skills audit notes | MATCHES | Audit notes say "Andre's decisions win". D45 no longer cited for it. Followed in 2.3, 2.5, 3.15, 5.3, 5.7, 13.0. |
| H2 | No Material 3 guidance backs the standard | D50; LH, NM, GL "Could not fetch" | MATCHES | All three research files list M3 pages that failed. D50 does name M3. True and disclosed. |
| 1.3a | Design / Usability / Creativity / Content; "effort goes there first" [Inference from AW 1] | AW 1 | MATCHES | Page words used. |
| 1.3c | One CSSDA site scored almost level (8.18, 8.15, 8.02) [AW 7, one site]; generalization [Inference] | AW 7 | MATCHES | |
| 1.4 | Lando Norris is a 3D brand site; other winner not opened; "not the model" [Inference] | AW 16 | MATCHES | |
| 1.7 | Quote's words; "written, held to each build" [Inference from CR F32] | CR F32 | MATCHES | |
| 2.1 | "Only two layers decide depth" tagged [Inference from GL 1] | GL 1; D50 | MATCHES | |
| 2.2b | Marked "auditor's rule, pending question 14.8" | SA C item 7 | MATCHES | |
| 2.3 | No green or red [D50]; purple from the one pick [D49]; purple elsewhere is 14.16 | D49, D50 | MATCHES | Minor: D50's "not nature" is stated for art behind charts; the rule applies it to all scene art. D50 also asks for "celestial art" on the page, so no conflict with a decision. |
| 2.5 | Pane fill passes contrast over worst patch; patterns off paragraphs; D50 wins; direct-on-scene is 14.19 | GL 22, GL 23, AE F18, D50 | MATCHES | |
| 2.14 | Marked auditor's finding | SA row 4, B item 8 | MATCHES | |
| 2.16 | Keyboard-first, open all day; "dense, muted" not adopted; D45 wins; density is 14.10 | D48; SA row 4; D45 | MATCHES | "Keyboard-first" comes from SA row 4, not D48; it is cited to SA row 4. No decision contradicts it. |
| 3.0 | Section 3 intro: D49 quoted in full; pending list 3.1 to 3.9, 10.10, 10.12, 11.5, checklist 18; 3.10 to 3.15 apply either way | D49 | MATCHES | Quote now complete including "purple and emoji". List matches the glass-dependent rules. |
| 3.5 | Tagged [Inference: GL 3 for-Squire line] | GL 3 | MATCHES | |
| 3.6 | Second half tagged [Inference] | GL 4, GL 6 | MATCHES | |
| 3.8 | Source claim cut to "thicker gives better contrast"; tokens and "only" tagged [Inference] | GL 6 | MATCHES | |
| 3.11 | "Several shadows can be stacked, first on top"; three-layer token tagged [Inference] | GL 18 | MATCHES | |
| 3.12 | SVG noise filter; 3 to 6% tagged [Inference, researcher's number] | GL 20 | MATCHES | "Not a large image" is the finding's own headline. |
| 3.13 | Whole restriction tagged [Inference] with the reason | GL 21 | MATCHES | |
| 3.15 | One-family cap tagged [Inference, AE risk 5]; D50 wins; cap is in 14.11 | AE F10, F18, risk 5; D50 | MATCHES | |
| 4.10 | "Advises against"; Inter pairings marked struck; build path is 14.7 | SA row 14 | MATCHES | Verified in the research: pairing 1 and pairing 5 rows and the Recommendation line carry the strike notes. The v0.1 false statement is fixed. |
| 5.2 | No green or red [D50]; purple from the one pick [D49]; status colors and purple elsewhere are 14.16, 14.17 | D49, D50 | MATCHES | |
| 5.3 | Dark default [D49] with a user switch [AW 29]; light = chart paper | D47, D49, AW 29 | MATCHES | The v0.1 contradiction with D49 is gone. "User switch" is an application of AW 29's "allow users to switch". |
| 5.4 | Removed; note says D49 wins, research view is 14.4 | D49 | MATCHES | Override of research is stated, not hidden. |
| 5.7 | Gold is the only accent, used for frames, line work, lettering; D49/D50/D51 win; "look here" view is 14.15 | D49, D50, D51 | MATCHES | "This is the bold part" is D49's wording. The v0.1 conflict is resolved in Andre's favor and named. |
| 7.4 | Ban on linear and ease-in tagged [Inference] | CR F1 | MATCHES | |
| 7.7 | Cut to "not from scale(0)" and "grow from opener"; 0.95 and toasts tagged [Inference] | CR F6, F7 | MATCHES | |
| 7.8 | "About 0.96" | CR F8 | MATCHES | Matches the quote's "~0.96". |
| 7.9 | Prefer transform and opacity; no CSS-variable animation; no blur transitions under reduced motion; other properties need a measurement | GL 30, GL 10 | MATCHES | "Needs a measurement" is a process rule, not a claim about the sources. |
| 10.0 | AA target tagged [Judgment]; criteria pages listed; level is 14.18 | W3C pages in GL 22, GL 24, NM 6, 17, 18 | MATCHES | Closes the v0.1 NO SOURCE by labeling it a judgment and asking Andre. Minor: reduced motion (10.9, NM 21) is AAA, above the stated AA, and the listed criteria are all AA. |
| 10.9 | "Skipping view transitions" tagged [Inference], quoting GL 25 "so that rule is mine" | GL 25 | MATCHES | |
| 10.10 | Marked pending glass | GL 15, 16 | MATCHES | |
| 10.12 | Marked pending glass | GL 8 | MATCHES | |
| 11.5 | Marked pending glass; GL 13 noted as a blog | AW 35; GL 13 | MATCHES | |
| 12.5 | Priorities show source; to-dos show giver and quote | D48 | MATCHES | Now matches D48 line for line. |
| 12.9 | "Several tools", marked sample wording | CR F26 | MATCHES | |
| 13.0 | Banned by default; D45 "tastefully" and D49 soft glow win for items 9 and 10, with a written reason per use; 14.2 | SA rows 2, 18, 20, 21; D45; D49 | MATCHES | D45 conflict is now named. The "written reason per use" is the standard's own condition, not Andre's; it is shown as a condition, and 14.2 asks him. |
| 13.15 | Webby "technology invisible" quote; "motion for its own sake" [AW 26]; ban on noticed effects tagged [Inference]; conflict with D45, D49, D51 and the zoom named | AW 5, AW 26 | MATCHES | "Scroll hijacking" is gone. |
| 15.12 | Neutrals tagged [Inference], 14.17; purple limited to the one pick | D49, D50 | MATCHES | |
| 15.18 | Marked pending glass | GL 8, 15, 16 | MATCHES | |
| 15.19 | No animated CSS variables; other properties need a measurement | CR F4; GL 30 | MATCHES | Same as 7.9. |
| 14.x-a | Items 2, 4, 10, 11 widened (gradients and glow vs D45; OS theme vs D49; quiet vs bold; pattern cap vs D50) | D45, D49, D50, AW 29, SA row 4, AE risk 5 | MATCHES | Every reference resolves; D45's "tastefully" is quoted correctly. |
| 14.x-b | New items 15 to 23 (gold, purple, status colors and neutrals, AA, text on scene, keyboard vs zoom, Cinzel vs tell, one font vs two, side panel material) | LH 12, 13; D49 to 51; CR F3; AW 27; 3.3 | MATCHES | All cross-references (7.2, 8.11, 4 rule 4, 13 item 2, 12.1, 3.3) point at rules that exist and say what the question says. |
| R1 | aesthetics: Inter strike notes on pairings 1, 5 and Recommendation | SA row 14 | MATCHES | Present in the file. No quote or URL on those lines changed. |
| R2 | awards #6 marker and fads-table row now "[Unverified: quote and the 2025/2026 winners...]" | n/a | MATCHES | Closes the PARTIAL from Check 2. Quote and URL unchanged. |
| R3 | awards #3 for-Squire line: "the weak accessibility seen on two of the three sites I opened" | AW 3 | MATCHES | Closes the Check 2 minor. |

### Totals for 0.2

Rows: 46. MATCHES 46. OVERSTATES 0. NO SOURCE 0. WRONG SOURCE 0.

Of the 18 problems in my Check 1 list, all 18 are addressed in 0.2 (problem 18, the header promise, by tagging each OVERSTATES rule). The 29 v0.1 OVERSTATES and 1 NO SOURCE are each resolved by a tag, a cut, or a question in section 14.

### Do any 0.2 changes override an Andre decision without saying so?

No. Every place where 0.2 and an Andre decision meet, the decision wins and the text says so: 2.3, 2.5, 2.16, 3.15, 5.3, 5.4, 5.7 and 13.0, each with a question in section 14. The research and auditor views that lost are kept as questions (14.2, 14.4, 14.10, 14.11, 14.15, 14.16, 14.19).

### Residual notes (not defects in the 0.2 changes)

- Section 13 item 11 ("boldness spread over many elements") was not in the change list. It sits close to D49's "star-chart line work, rings and sacred geometry... this is the bold part". Question 14.11 covers ornament level but does not name this item. Fix: add "and does item 11 apply to ornament?" to 14.11.
- Awards #4 (Webby seven criteria) is still unconfirmed by me (403 to a plain fetch). Revision notes also say it was not done. Fix: re-open with a real browser.
- The browser-version numbers and second quotes listed as "Not done" in the round-2 receipt are still unverified.
- 0.2 itself needs a final read by a separate agent before Andre sees it. This re-check is that read for the listed changes only.
