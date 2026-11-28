# Squire layout red team, 2026-10-30

Read: `design/scene/SPEC.md`, `DECISIONS.md` 48-59, `layouts.html` ("mock"), all eight screenshots.

## Layout 1: corner bento
- **Fatal:** none.
- **Costly:** when the rail widens (decision 54, line 123), it covers the brief tile. Rail at left 16 px, tiles at 80 px (mock 32, 68).
- **Costly:** Priorities has a gold edge and glow (mock 26, 70). Bright gold is only for "the single item that needs him" (56), and panes "do not glow" (55).
- **Annoying:** by day, Priorities sits on the rainbow streak (SPEC 58). "Morning brief · 08:02" under "Good evening" reads as a wrong clock (49: "no clock").

## Layout 2: chip dock
- **Fatal:** Priorities, the "largest" module (48, line 91), becomes a chip. One widget at a time breaks "at-a-glance, single-screen view" (NN/g).
- **Costly:** there is no rail (54). The open widget covers the stairs and telescope, in the middle the spec keeps clear (SPEC 52).
- **Costly:** the 56 px greeting has only a shadow behind it (mock 86) and crosses the sun by day. Apple: it "needs a dimming layer".
- **Annoying:** Zen mode already gives pure art (SPEC 99), so this only adds clicks (my judgment).

## Layout 3: Eleva top bar
- **Fatal:** the brief hides behind a button (48: "across the top"). A full-width glass bar covers the sky, "the focal" point (SPEC 42). Microsoft: "Don't put desktop acrylic on large background surfaces".
- **Costly:** the band is `40vw` wide (mock 113), about 1,376 px on the ultrawide: the "monolithic" block Andre ruled out. Tabs replace the rail (54). Two golds compete (56).
- **Annoying:** pre-mortem: a 72 px greeting every morning starts to feel like a marketing page (my judgment).

## Layout 4: slim column
- **Fatal:** none. It is the closest match to SPEC 51.
- **Costly:** "not married to the left column", and 58 calls the look "dated". A sidebar is the most familiar shape here (my judgment). The top tile covers the upper-left sky by day.
- **Annoying:** the rail and column don't line up, and the widening rail covers the column (54).

## All four (accessibility)
- No contrast was measured. The tint is 0.42 or 0.48, and the 12 px secondary text is at 74% (mock 9-13, 23). WCAG needs 4.5:1, and 53 requires a check "against the real scene". Fix: measure the real pixels.
- Nav and chips are plain text, not buttons, so the keyboard can't reach them (mock 89-95, 106). There is no "solid panes" switch (53).
- 59 (line 135) leaves 52, 54 and 56 "not yet answered". Every option leans on them.

## Verdict
**Layout 1 holds up best:** the sky, window, desk and owl stay clear. It keeps a real bento (58) and search first (SPEC 105), and nothing about it is fatal.

**One change:** put the rail on the bento's top-left edge so it widens into empty floor, not over the tiles.

**A mix that beats all four:** layout 1 while you work; it shrinks to layout 2's chip dock when idle (SPEC 100). This gives NN/g's "at-a-glance" while working and Momentum's "hide your dashboard" view at rest.
- Fails if the shrinking tires him. Guard: shrink only after his idle time (SPEC 101), with no motion when reduced motion is on.

## Questions for you
1. Should mockups wait until 52, 54 and 56 are confirmed? (yes / no; default: yes)
2. Measure contrast on the real pixels before choosing? (yes / no; default: yes)
