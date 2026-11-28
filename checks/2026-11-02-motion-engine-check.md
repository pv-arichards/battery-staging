# Motion engine check, 2026-11-02
Reviewer: fresh Sonnet reviewer. Read-only static read; nothing was run in a browser.
File: sq-private/canvas/design-canvas/project/Main.dc.html (line numbers refer to it)

BLOCKING
- L382 toggleSpeed: when the menu is already open, the CSS animation name stays sq-grow (L383), so the band does not replay, but JS resets menuT0 so cards snap left to 504 then slide out again. Also closeTimer (L404) is not cleared, so a toggle during a close hides the menu. Fix: clearTimeout(self.closeTimer); restart the CSS animation (add a replay counter into the animation name or key) in the same setState.
- Zen off (L51/L93): menu group remounts and CSS replays sq-grow, but menuT0 is old, so cards sit at final positions while the band grows. Fix: in toggleZen, when leaving zen with menu open, set menuT0 = performance.now(), menuDir = 'open'.

MINOR
- L218-L239: cards write left/width (layout) every frame, then drawSky reads clientWidth/offsetLeft (L239,L241) -> forced layout each frame; backdrop-filter blur repaints. Contradicts record Q36/Q37/Q40 (transform/opacity only). Fix: cache canvas size via ResizeObserver; call drawSky before placeCard; later move cards to fixed width plus transform.
- L240: canvas uses fixed 2x, not devicePixelRatio, and ignores Play-view scale. Fix: scale = (devicePixelRatio||1) * (getBoundingClientRect().width / clientWidth).
- L262: every pair computed twice with Math.hypot, plus per-star array and sort. Fix: loop j>i, compare squared distance first (d2 < 9025), keep top 3 by insertion.
- L202: three arrays rebuilt every frame; hoist to constants.
- L383: dead code `+ (s.fast ? '' : '')`.
- L404: timer equals CSS duration but CSS starts after render, so the timer can fire a few ms early and pop the last frame. Fix: add 50 ms, or use onAnimationEnd.
- L401: closing mid-open starts fold from scale 1 (jump), against record Q63 (retarget keeps velocity). Fix: negative animation-delay or start both from the current scale.
- L314: ripple uses the full radius even mid-animation; multiply by menuScale(now).
- L198: frame still computes points/stars with menu closed or zen; skip when refs are null.

VERIFIED OK
- Curves match: JS bez(0.05,0.7,0.1,1) open and (0.3,0,0.8,0.15) close at 0.75x (L184-188) equal CSS (L383). Cards only touch the band when scale > 0.845 (tail of curves), so start-time lag is not visible.
- Template styles for arms, labels and cards hold no left/width/transform (L113, L308-312, L353), so the 1 s forceUpdate does not clobber loop styles; ref callbacks re-apply after each render (L306-307, L352).
- Mouse mapping (L379) and canvas offsets (L241) are correct; offsetParent is the 32,96 container.
- Research: open/close curves, close at 75%, and rAF timestamps match Q20, Q21, Q4, Q12, Q41. The 1.6 s duration has no source (record search log says so); labeled as mine.
