# Spec final read (fresh reviewer, Sonnet, read-only except this receipt)

Date: 2026-11-02. No git writes. Nothing private copied; his chat words are cited by time only.
SP = pv-arichards/battery-harness/pv-engineering/squire-dashboard/docs/specs/2026-10-31-home-screen-proof (spec.md 1076 lines, A1 to A475; spec-later.md 85 lines)
Plan = squire-dashboard/workspace/scratch/home-build-plan-2026-10-31.md (read lines 425 to 623)
His words = squire-dashboard/sq-private/notes/his-words-all.md (read the 2026-11-02 entries in full; searched earlier entries for arrow, motion, undo, confirm, pause)

Read in full: spec.md, spec-later.md, plan lines 425 to 623. Not rerun: the script checks (reported 0 by the caller).

## Verdict: READY FOR APPROVAL (no blocking findings; 7 minor)

## 1. Changes after independent-read-2

- B472, B474, B478, B480 quotes in spec.md (lines 96, 697, 795, 961 to 964): exact against his words (04:10, 04:13, 04:18, 04:19 entries).
- B478 arrows (A316, A472, A473; lines 257, 381): the placement "back above, forward right" is declared mine and is reasoned from B395 (his own pick: "the arrows go beside it where they fit", asked because there is no room on the left, 6 px from the edge). Correct against the plan, with the caveat in M1.
- B480 slow motion (A226, A474, A475): his words are quoted exactly; the numbers (2.2 s, 1.6 s, slight turn) are marked mine. The closing line (A475) is marked mine and gives its reason ("motions" is plural). Correct against B481/B483/B484.

## 2. Contradictions

None blocking. See M2, M3.

## 3. "(mine)" vs his words; unmarked decisions

No "(mine)" decision is answered by his words. One unmarked pick: A472 (arrows also show while the menu is open). It is in the mine-index (line 1046) but A472 itself has no mark (M4).

## 4. Missing asks (plan 455 to end)

None missing. B455 to B467, B472, B474, B478, B480 all map to A-lines or to spec-later (B467 compiled standards). Plan lines 482 to 623 are handoff, hook and style work, not home-screen asks.

## 5. Testability

See M5.

## Minor findings

M1. A316 (line 795): "either side" in B478 is read as above and right. Evidence: B395 (his pick, "where they fit") and B478 (newer, "either side") point different ways; the spec's reading satisfies neither literally. Fix: say in A316 it is shown to him at the checkpoint (judged by eye, B216), and name B478 against B395 in the approval message.

M2. B480 "motions" is plural. A226/A227/A474/A475 slow the point glide and menu open and close. Not addressed: hand spring-back about 1 s (A285, A286, B254), seconds marker, haze pulse, and the ripple (B472 says it is overlong, so it stays short, A466). Fix: one line stating which motions B480 covers and which it leaves, so a reader does not guess.

M3. Menu now takes 1.6 s (A474, A475) but the dashboard rows slide with no time (A111, line 576), and A160 forbids overlap with the menu at its expanded size. Fix: add "over the same time as the menu" (mine) to A111. Also the cycle-arrow glide (A228) has no duration; add "over the same time as A226".

M4. A472 (line 961) holds an unmarked pick. Fix: add "(showing while the menu is open is mine, common sense)".

M5. Hard to test as written: A316 ("just above", "just to its right": no distance), A474/A475 ("slight turn": no angle; "slow start and slow settle": no curve), A464/A465 ("brighter": no baseline), A415 ("repeats like radar" inside a 1 s ripple: no count), A463 (text "not white": no colour; A461 gives a darker fill). Fix: state a checkable measure for each (a bounding-box order, a degree limit, a contrast ratio or "brighter than canvas v6", a pulse count) and mark it mine, or mark the line judged by eye.

M6. Line 146 and line 423: slower motions are credited to version 12 / B484. The plan puts them in version 11 (B481), and B484 is the fold-back. Fix: cite "version 11, B481; version 12 adds the fold-back, B484".

M7. Unchecked notes at lines 123, 1067, 1068 name only F1 to F13. A316, A472 to A475, line 96 and line 146 also came after independent-read-2. Fix: name them as unchecked until this receipt is read. Line 96 cites "Acceptance 226 and 474" for B480; add 475.

Also noted, not a finding: A248 (three gold rules) departs from his word "two" (B292; S130 "double gold ring"). It is marked mine and listed in the mine-index, so he sees it at approval.
