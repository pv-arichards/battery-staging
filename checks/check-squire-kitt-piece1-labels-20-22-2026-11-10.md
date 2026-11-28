Verdict: FAIL

Scope: lines 20, 21, 22 of piece-1-goal-sources.md (labels added in t4-line20, 21, 22).

## Checked and correct (opened this session)
- Diffs: backups t4-line20 vs t4-line21, t4-line21 vs t4-line22, t4-line22 vs t4-line23 each differ only by one appended " ˢʳᶜ (...)" on the one line. Live lines 20-22 match the "after" files.
- Line 20: answers record line 426 holds the quote "you either bring them to my attention so that we can brainstorm what to do, or we leave it as blanks". Correct.
- Line 21: record line 447 holds "Elijah is part of the team. He just is not a coder but he is a reviewer. Leave Stuart out." config.local.json: python parse of vips shows exactly 8 entries with group "team KITT": Darren Martin, Elijah Manor, Eric Totte, Josh Bush, Ryan Baumgardner, Ryan Niemeyer, Shawn Lacroix, Stuart Will (grep count 8). Eight minus Stuart Will = the seven names. Correct.
- Line 22: transcript line 576 (1-based) timestamp 2026-11-10T06:09:53.509Z; it contains the exact words "Plan view capabilities, plan view framework, and the dovetail section or slice that Ryan B is working in" and the link .../dovetail/pull/10531. The record has no copy of those words (grep count 0), so "not in the answers record" is true. Record line 449 holds "Only the three you named". sources-from-jackson.md line 3 = Planview.Framework, line 4 = Planview.Capabilities, line 5 = policy-playground, line 6 = Planview.Runtime, line 7 = dovetail with "team folder projects/PI per source-map 2026-10-29". Correct.

## Blocking
1. Line 22: the pick "Capabilities, Framework, dovetail PI (Recommended)" is not in any cited source. Cited are transcript 576, record 449, sources-from-jackson 3-7. The pick is at record line 520. Same for "stop 1 shows that match as unconfirmed" (record line 521). Fix: add "answers record lines 520-521" to the label.
2. Line 21: the seven names are not in record line 447 (it names only Elijah, Stuart, Shawn). The full list is at record line 448, which is labelled "Reading (mine)", not his words, while the line says "(his answers ...)". Fix: cite "447-448" and mark the list of seven as a reading, or reword to "his answers (447) and the config group".

## Non-blocking
1. Line 22 says the words came "as returned by the Glean chat tool". Transcript line 563 shows the tool was mcp__glean_default__read_document on a Glean chat page, and line 576 is the output of a Bash script filtering it (line 574). Fix: say "Glean chat page read with the Glean read_document tool (transcript line 563), his messages extracted at line 576".
2. Line 21 "team-list check ... expects only Stuart Will to be missing" has no cited source beyond the 8-vs-7 arithmetic (checked above, holds). Fix: no change needed beyond the "(mine)" wording already present.
