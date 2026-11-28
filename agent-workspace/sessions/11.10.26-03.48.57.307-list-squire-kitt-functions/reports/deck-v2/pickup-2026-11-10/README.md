# pickup-2026-11-10

Purpose: pictures and test results of the KITT deck exactly as the last agent left it, for Jackson to look at. Nothing here changes the deck.
Asked for by Jackson, 2026-11-10: "Yes, make them".

- `run-full.txt`: output of `python3 tests/test_slice.py kitt-catch-up-slides.html --full`, run from the deck-v2 folder.
- `take_pictures.py`: the script that took the pictures. Usage is in its first lines.
- `pictures/<size>/`: one picture per slide, 78 per size. Sizes 3440x1440 and 2056x1329 are Jackson's two screens (approved spec). 2056x1180 is (mine): his smaller screen minus a browser's bars.
- `pictures/facts.json`: per slide, whether the right-hand panel must be scrolled.
- `look-here.html`: one page showing every picture, grouped by Part.

## Fix 1 (2026-11-10): wrong "Not stated" labels in Part 2
Jackson: "You may start".
- `fix1-red-r2.txt`: the new test failing before the fix ("SUMMARY: 11 passed, 1 failed"). `fix1-green-r2.txt`: all tests after the fix ("SUMMARY: 12 passed, 0 failed"). These two are the proof files. `fix1-red.txt` and `fix1-green.txt` are earlier copies (file time 17:41, against 17:46 and 17:48 for the r2 files); the round 2 receipt cites the r2 files. Not proof.
- `pictures-after-fix1/`: every slide pictured again after the fix.
- `fix1-before-after.html`: the 8 changed slides (s2-4, s2-5, s2-6, s2-7, s2-11, s2-13, s2-16, s2-17), before and after, side by side.
- `receipts-recheck/`, `what-is-still-wrong.md`, `how-sources-were-read.md`: the rechecks of the old failing checks, the list made from them, and the record of how each source was first read.
- Before-copies of the changed files are in `../snapshots/` with "before-pickup-fix1" in their names.
