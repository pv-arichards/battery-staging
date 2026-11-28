# Receipt: interaction-design review of the home-screen spec and canvas (2026-11-02)

Status: review done by one reviewer. It is not yet checked by a separate agent, so under Squire's rule it is UNCHECKED until a second reviewer leaves a receipt.

## What was checked, against what

- Checks: P1 to P19 (P20 is a pointer) in `workspace/research/interaction-design.md`. Interaction design only; intuitive design is a separate review.
- Spec: `docs/specs/2026-10-31-home-screen-proof/spec.md`. Read in full: the "How to read" and "Words used" sections (lines 1-186) and all of Acceptance (lines 435-878). Not read: the Clarifications rows (lines 187-434). B codes are taken as the spec quotes them; the build plan file itself was not opened.
- Canvas: `.../scratchpad/design-canvas/project/Main.dc.html` (version 4), read as markup and logic only. It was not run in a browser: the folder holds no `support.js` and no painting files, so nothing was timed with a stopwatch. Every timing below is read from the code.
- Rules applied: the spec governs; spec-set slow motion is reported as set; Jackson's own decisions (B codes) are reported as his choice, never a defect; no accessibility checks; no real data (the canvas shows none).
- Verdict words: PASS, CONCERN, NOT TESTABLE YET (needs the build). Where a canvas detail differs from the spec I say "canvas differs"; version 4 is a sample he called "good enough, but we'll add more changes later" (B451), so that is an observation, not a spec defect.
- Every option is my suggestion (mine) for Jackson to accept or replace. None is his decision.

## Result

| Result | Checks |
|---|---|
| PASS (10) | P2, P3, P5, P6, P7, P8, P10, P12, P17, P19 (P2, P5 and P12 each have a part that needs the build) |
| CONCERN (6) | P1, P4, P9, P13, P16, P18 |
| NOT TESTABLE YET (3) | P11, P14, P15 |

## Canvas facts used (Main.dc.html line numbers)

- No hover, pressed or disabled styling on any button; the only rule is `a:hover` (line 15). No key handling at all (no Esc, no arrows).
- Fade-in on mount: `sq-in`, 0.5 s ease-out (lines 21-22), used by header name, greeting, widgets and the menu overlay. Hiding anything is an instant unmount.
- Widgets slide when the menu opens or closes: `transition: left 0.5s ease, width 0.5s ease` (line 224).
- Ripple: 1.2 s ease-out loop, two rings, removed after 2.4 s (lines 18-20, 163). Toast: no animation, removed after 2.2 s (line 162), `role="status"`, bottom centre (line 127).
- Page point click: sets current and previous page at once (line 191); the points are placed straight onto the hands each render with no movement between places (lines 183-185).
- Refresh: sets "refreshing" for 1400 ms, then done or failed; every third press ends in failed (lines 258-263, 231). The button is never disabled or restyled while refreshing (lines 75-76).
- Zen: a full-screen invisible button leaves Zen on any click (lines 27-29); `toggleZen` also sets the menu closed (line 253); the Zen button looks the same in and out of Zen (line 57).
- Arrange mode: the arrange button turns gold-tinted and each widget gets a dashed gold border plus a small label "arrange mode: drag not built in this sample" (lines 79-81, 224, 232). No drag is built.
- Settings, music bar buttons and "Settings" all only show the toast "Not built yet" (lines 47-49, 60, 257). No notifications button, no idle fade.

## Checks, one by one

**P1. Always show what the system is doing: CONCERN**
- PASS parts. Refresh shows words for refreshing, done, failed (A83, A85-A87; canvas line 231). Dashboard and arrange buttons show on or off by a gold tint (canvas lines 54-55, 232). Arrange mode also shows on the widgets (dashed border). The current page in the open menu is the larger point, the thicker ring and the full-strength name (A211, A218; canvas line 188-190).
- CONCERN 1 (spec gap). With the menu collapsed, the spec shows the centre button, the time and the arrows (A180) and nothing says which page is current. Pressing a cycle arrow gives only a toast for 2.2 s (canvas line 233). Option A (mine): show the current page name in small text beside the arrows while collapsed. Option B (mine): leave it, since the pages are not built and the current page changes nothing on screen yet.
- CONCERN 2 (canvas differs). The "done" text uses the live clock (canvas line 231 uses `clock`, line 175), so "last refreshed 3:45" changes every minute after the refresh. A88 asks for stand-in start, run and finish times, so the build should store the time when the refresh finishes. The canvas shows only one time and a reason.
- CONCERN 3 (canvas differs). The day/night button always draws a sun (canvas line 59); A53 asks for the mode now. The page menu stays closed after leaving Zen (line 253); A326 and B328 say it comes back as it was.
- After a drag, a menu pick, Zen on or off: Zen is shown by the faint Zen button and the music bar (A331, A332); a drag shows by the widget landing. NOT TESTABLE YET for the build.

**P2. Answer inside the time limits: PASS (by reading the code; drag part NOT TESTABLE YET)**
- Every canvas control (dashboard, arrange, Zen, day/night, menu, page pick, Refresh) updates state in the same click handler, so the reaction is immediate by code reading (lines 251-263). Refresh shows "refreshing" at once (line 261).
- Not timed: no stopwatch was possible (see top). Drag-follow in about 0.1 s (A127) needs the build. Frame rate A387 needs the build; note the widget slide animates `left` and `width` (line 224), which re-lays out text on every frame, so measure it.

**P3. Weight of the feedback matches the news: PASS**
- Every message is quiet. Refresh states are inline text; "not built yet" is a small bottom toast that dismisses itself (canvas 126-128; A125, A45). Failures go to the Advisory line (A79) or the notifications list (A91, A315), not a blocking pop-up. Nothing in the spec asks for a modal.
- Canvas differs: the search box's note is its placeholder, which vanishes once he types, so A45 ("say search is not built yet when he types") is not met by it. Build: show the note while text is in the box.

**P4. Each control has its states: CONCERN**
- Spec gap: only some hover and state effects are specified (A202 and A203 page names, A284 haze, A340 Zen button 35% to 50%, A412 names on hover). No Acceptance line asks for hover, pressed, loading or disabled on Refresh, the cycle arrows, the header buttons or the page points. The canvas has none either (see facts).
- Concrete fault in the canvas: Refresh is not locked while refreshing. Two quick presses start two timers and count as two presses, so the cycle "refreshing, done, failed" (A83) skips a step (press 1 and 2 both end "done", press 3 may never land on failed in the order he expects). Option A (mine): while refreshing, the button ignores presses and looks busy (dimmer, words "Refreshing"). Option B (mine): let every press count, as the canvas does, and accept the skipped step in the pretend cycle.
- Option for the other buttons (mine): add one Acceptance line giving all buttons one hover change and one pressed change, shown within about 150 ms, the exact look judged by eye at the checkpoint (B216), same pattern as B366.
- Keyboard focus not checked (B341, B226).

**P5. Do not depend on hover: PASS (flicker part NOT TESTABLE YET)**
- Page names are on screen at rest, dimmed, and undim on pointing (A202, A203), so they do not need hover. The only hover-only item is the header icon names (A412), which is Jackson's own choice ("hover shows button name in text", chat 2026-10-31T19:48); the icons themselves are visible at rest. The haze brightening on hover (A284) and the Zen button's rise to 50% (A340) only strengthen things that are already visible.
- Canvas differs: page names sit at 55% (line 190) and never change on hover; hover is not drawn at all. Whether the hover change flickers when the pointer sweeps the orbit needs the build. Option (mine): a short hover delay of about 150 ms before names undim, if flicker shows.

**P6. Progress for slow actions: PASS**
- Pretend Refresh is 1.4 s in the canvas, shown as words only, no spinner (canvas 262, 231). That sits between "nothing under 1 s" and "spinner at 2 s or more", so words only is consistent. The spec sets no duration (A83, A85). Done and failed stay on screen until the next press. If the build picks 2 s or longer, add a spinner (mine). Re-time in the build.

**P7. Motion has a reason: PASS**
- Fade-in of the interface, menu and dashboard: settles the interface in over the painting (A33, A34, B215) and marks what appeared. Widgets sliding when the menu opens: shows where they went (A102). Ripple: confirms a click (A124, A201, A377). Toast: no motion.
- Spec-set, reported as set: day/night fade about 1 s (A19), idle dim (A344), page-point drift (A265-A269), motion timings as settings (A271), ripple repeating pulse about 1 s (A377, A381). Canvas differs: ripple lasts 2.4 s (line 163), A381 starts at about 1 s, judged by eye; there is no day/night fade, no loading mark (A18, A21) and no ripple on the centre button (A382) in the canvas.

**P8. Short and eased: PASS (at the ceiling)**
- Durations in the canvas: fade 0.5 s ease-out, slide 0.5 s ease, ripple loop 1.2 s ease-out (spec-set); toggles and presses are instant. Nothing linear. The spec sets no duration for the menu grow and fade (A179), widget slide (A102), dashboard show or hide (A109, by eye), or Zen (A317).
- Observation: 0.5 s is the top of the 100-500 ms range; NN/g suggests 200-300 ms for big screen changes, and says to experiment. Option (mine): start the menu, slide and Zen at about 300 ms and judge by eye (B366 style), or keep 0.5 s.

**P9. Motion follows what the user did: CONCERN**
- Zen: entering is an instant cut (unmount, canvas 27-31); leaving fades the interface in over 0.5 s (line 22). It is not a reverse. Dashboard and menu are the same: fade in, vanish at once. Spec silence: A317 and A324 to A327 say nothing about motion.
- Page click: the clicked point, the old current page's point and the old previous page's point all jump to new places with no movement (canvas 183-185, 191). A200, A258 and A259 define the places but not the move. His snap-back style (S124 "sweep and snap back") shows he accepts jumps for the hands, so this is a judgment call.
- Options (mine). A: add a short fade-out for the interface when entering Zen, mirrored on exit, about 300 ms, judged by eye. B: glide a clicked point along its ring to its new place in about 300 ms so the eye can follow it. C: leave both as instant (the spec as written).

**P10. Do not make people wait for animation: PASS**
- No canvas animation blocks input: nothing disables pointer events during the fade-in or the slide, and the hides are instant. Spec-set slow fades and drift (A19, A344, A265-A269, A271) are reported as set. Menu grow and fade (A179) and Zen (A317): confirm in the build that controls answer during the transition.

**P11. Direct manipulation: NOT TESTABLE YET**
- The canvas has no drag; each widget says "arrange mode: drag not built in this sample" (line 80). Needs the build: the widget follows the pointer in about 0.1 s with no lag (A127), others shift per A132.

**P12. Draggability noticeable: PASS (state signal); grab cursor and first-viewer test NOT TESTABLE YET**
- The arrange button is a four-way-arrow icon and turns gold when on (canvas 55, 232); every widget gets a dashed gold border (line 224). A viewer can see that a mode is on. With arrange off, nothing moves when dragged (A128); the spec asks for no cue, so that is reported, not a defect.
- Needs the build and a person: grab cursor or handle in arrange mode; whether a first-time viewer finds arrange mode and tries to drag. The arrange button's name is a tooltip only (A412).

**P13. Feedback during a drag: CONCERN (spec gap; behaviour NOT TESTABLE YET)**
- The spec has no line for a grabbed look, for a cue over a valid, invalid or empty spot, or for a failed drop. It has A131 (stays inside), A133 (stays in a gap), A134-A135 (whole, aligned) and A139 (a widget dropped over the open menu moves to the nearest free spot, with no movement described, so the widget would jump).
- Options (mine). A: add lines for a raised look while dragging and an outline on the target slot. B: add a line that the move to the nearest free spot slides rather than jumps. C: leave all to the checkpoint, judged by eye (B216).

**P14. Show where things land before release: NOT TESTABLE YET (spec governs)**
- A132 (Jackson's decision, B405 "like ios") says the others shift when the widget is dropped. The build is reported as what it does: shift on drop meets the spec; if the build shifts during the drag, that is reported too, not a defect. If Jackson wants shift-while-dragging, he changes A132.

**P15. Help imprecise drops, offer a second way: NOT TESTABLE YET**
- Aligned to the grid on drop is specified (A135) and untested. The spec gives no second way to move a widget (menu or keys); that is Jackson's design, not a defect. Observation: with the menu open, rows start at different left edges (A100: 504, 519, 568 at 1440x900) and widths differ, so "the grid" a drop snaps to is not defined for stepped rows (A136, A142 say places are saved as rows and columns). Option (mine): ask Jackson, before the build, what the snap grid is while the menu is open.

**P16. Gestures: CONCERN**
- Gestures in the spec: drag in arrange mode (A127); drag a widget edge to resize (A118); drag or arrow keys, plus a slight zoom, for free look in Zen (A339); scroll when widgets no longer fit (A144).
- Concern 1 (spec gap). A118 does not say resize needs arrange mode, while A128 says widgets must not move when dragged with it off. Edge-resize and move-drag share one widget, and no Acceptance line shows where the resize edge is. A visible button alternative for resize exists (the size setting, A115), which is good. Option (mine): resize only while arrange mode is on, with visible edge handles.
- Concern 2 (spec gap). The slight zoom in free look (S183 note, A339) has no stated gesture (wheel, pinch or key).
- Concern 3 (canvas differs). Clicking anywhere in Zen leaves it (canvas 27-29), and the canvas has no Esc. A341 and A342 allow only Esc or the faint button. If kept, that click would end every look-around drag. Build: leave Zen only by Esc or the Zen button, per the spec.
- In arrange mode a click without a drag still ripples and says "not built yet" (canvas 68; matches A124, "outside a drag in arrange mode"). Option (mine): ignore plain clicks on widgets while arranging, to avoid opening a page by accident.
- Arrow keys pan only in Zen (A339, A291) and are idle elsewhere: consistent. With arrange off, A128 asks for no cue: reported as his choice. Refresh busy: the canvas shows "refreshing…" next to the button (PASS).

**P17. Undo: PASS (as the spec asks)**
- The spec has a reset to the starting layout (A137) and no undo; reported as his choice. A mis-drop takes one more drag to fix, since a widget stays where dropped (A129, A133). After a reset the restored layout is NOT TESTABLE YET; no line says it slides or flashes into place. See P18 for the reset risk.

**P18. Confirmation only for what cannot be undone: CONCERN**
- Refresh: the canvas asks for no confirmation, correct for the pretend refresh (B435, B164, B458, A83). Revisit only when a real refresh exists.
- Reset layout (A137): the spec says nothing on confirmation, and there is no undo (see P17). A reset therefore throws away a hand-arranged layout with no way back. NN/g prefers undo to a confirmation dialog. Options (mine): A: a short "Undo reset" notice in the quiet toast style for about 5 s. B: an "Are you sure?" step. C: leave as is, since reset is a settings action and the layout is cheap to redo. No control removes a widget (A110).

**P19. Errors next to their cause, and say why: PASS**
- The spec puts the failure line in the Advisory, above the other lines, four lines in all (A79-A81); the three old lines stay, so the old content stays visible. The failure sits beside Refresh, its cause. The warning colour is used only for problems (A369; canvas 247).
- Canvas differs: the failure is a small amber line beside the button, not a fourth line above the three, and the reason is a stand-in ("source did not answer", line 231). Option (mine): add "try Refresh again" after the reason; A79 only asks for a line saying so.

**P20.** Moved to `workspace/research/intuitive-design.md`; not applied here.

## Differences between canvas v4 and the spec (for the build, not spec defects)

Dashboard and menu start open at once (A182 says collapsed first). No grow in the menu open, only a fade; the page points and arrows are outside the faded group (lines 88-111, so they pop in). Digital time stays on the centre button while expanded (A277). Zen button not faint (A340). No Esc (A293, A341). Page names at 55%, not 25% (A203). No hover anywhere (A202, A284, A340). No settings, idle fade, notifications button, day/night fade or centre-button ripple. Ripple 2.4 s, not about 1 s (A381).

## Limits of this review

- The canvas was read, not run or timed. [Unverified: the live artifact at the Claude Design link was not opened.]
- The Clarifications rows (spec lines 187-434) and the build plan file were not opened; B code wording comes from the spec's quotes.
- No second reviewer yet.

## Questions for you

1. Zen enter and leave: add a mirrored fade of about 300 ms, or keep an instant cut in and a fade out? Options: mirrored fade / leave as is. Suggested default: mirrored fade.
2. Page click: glide the clicked point to its hand over about 300 ms, or snap it? Options: glide / snap. Suggested default: snap, as your hands do (S124).
3. Reset layout: add an "Undo reset" notice, a confirm step, or nothing? Options: undo notice / confirm / nothing. Suggested default: undo notice.
4. Refresh while running: ignore presses and look busy, or count every press? Options: ignore / count. Suggested default: ignore.
5. Resize edge: only in arrange mode, with visible edge handles? Options: yes / no. Suggested default: yes.
6. Collapsed menu: show the current page name beside the arrows? Options: yes / no. Suggested default: no, until pages exist.
7. While the menu is open, what is the snap grid for dropped widgets? Options: tell me / decide at the checkpoint. Suggested default: decide at the checkpoint.
