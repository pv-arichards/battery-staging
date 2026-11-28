# Independent read 2: home-screen proof specs and the two design-research files

Date: 2026-11-02. Fresh reviewer, read-only except this receipt. No git. No work or people names copied.
SQ = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard
SP = SQ/docs/specs/2026-10-31-home-screen-proof
R = SQ/workspace/research
Plan = SQ/workspace/scratch/home-build-plan-2026-10-31.md

Read in full: SP/spec.md (1066 lines, 467 Acceptance lines), SP/spec-later.md (85), R/intuitive-design.md (56), R/interaction-design.md (100), the prior receipt, and plan lines 455 to 476. Line numbers below are spec.md file lines unless marked; A-numbers are the bracketed Acceptance numbers.

## Commands run (results)

| Check | Result |
|---|---|
| speccheck5-docs.py on spec.md | 0 problems |
| quotecheck5-docs.py on spec.md | 0 quotes not found in cited sources |
| Own scan of every curly-quote chat quote against sq-private/notes/his-words-all.md | spec.md 100 of 100 found; spec-later.md 29 of 29 found |
| Own shape scan of all 467 Acceptance lines | numbering A1 to A467 sequential, none missing; every line starts THE ... SHALL / WHEN / WHILE / IF ... THEN / WHERE; one SHALL per line except A461 (two); every IF has a THEN; one double space (line 704, A233) |
| Every "Acceptance N" reference in spec.md (252 refs, printed with the target line text and read) | all 252 point at the intended line |
| research-anum-check.py (68 A-number citations in the two research files) | spec shows 467 lines; 0 missing numbers; I read each of the 68 spec-line texts against what the research sentence means: all 68 right (examples: Interim/Today/Upcoming A74 to A76, Primacy A122/A123, widget click A140, arrange mode A142 to A146, toggle A113 to A115, page menu A200 to A208, Zen A348/A373, Refresh A85 to A97, others shift A150, grid A153, reset A156 to A159, failure line A82 to A84) |
| B472 and B474 quotes in spec.md (16 quotes, lines 96, 699, 724, 737 to 740, 950 to 955) compared to Plan lines 472 and 474 | 16 of 16 exact |
| Plan line numbers | B472 = the canvas-v6 "minor issues" message; B474 = the outer-band message (confirmed by printing both lines) |
| his-words-all.md for B472/B474 wording | NOT FOUND: the file ends at the 2026-11-02T03:08 entry, so it predates both messages. Their only source is the plan lines (see F12) |
| Accessibility terms in both specs and both research files | only statements that it is out, his keyboard-focus "No" (B341), B349/B350 and the "focused" quote in B335 |
| Private-word check on this receipt | run after writing, result at the end |

## Result per item

### (1) Prior fixes landed: PASS

| Prior item | Result | Evidence |
|---|---|---|
| R1 research A-numbers | PASS | 68 of 68 now right (script output read line by line) |
| R2 P17/P18 undo | PASS | interaction-design.md lines 64 and 67 name A156 to A159 and say the reset has an Undo notice, absence of single-move undo is an observation |
| S1 A276 vs Zen orbit | PASS | A277 (line 754) now reads "show only while the menu is expanded or the Zen orbit shows"; A214 (685) and A223 (694) carry the Zen-orbit exception |
| S2 labels | PASS | "labels = page names ... mine, common sense" in Words line 41, Scope 138, A353, A446; user said do not re-raise |
| S3 shapes | PASS | A441 to A445 are IF ... THEN lines; A455/A456 split; A136/A137 split |
| S4 curly quotes on AGENTS.md | PASS | lines 440 and A88 use straight quotes and cite AGENTS.md line 99 (confirmed: line 99 is the refresh-costs-money line) |
| S5 | PASS | A91 only "look busy"; A67 states the 32 px left edge; line 451 says the 0 to 90 scale was removed from layer 17:29 (matches Plan line 470) |

### (2) New lines carry his words; no contradiction: FAIL (one new contradiction, two stale-looking leftovers)

- His exact words (B472, B474): PASS, 16 of 16 exact (A228, A461 to A467 and the edits to A249, A262 to A265, Decisions line 96).
- Remaining snap or glide setting: PASS. No glide-time or snap setting remains: A300 lists drift, spring back, ripple size, ripple length, dimming; A226 "not a setting, no snap option"; A228 replaces the old line. Hand springing back (A285, A286, A289) and drift springing back (A296) are scoped to those events and are his (S124, B388). One loose end: Decisions line 121 still says every motion timing is a setting without the page-click glide carve-out (F10).
- Old row numbers 519/568: PASS. Appear only once, in A109 (line 574) as "replacing 504, 519 and 568".
- Band 510 as a current value: PASS. Only line 228 (history, marked as the note-taker's mock value) and A198 (line 667, "replaces the Figma mock's 510"). Line 228 does not say it is replaced (F7, low).
- Faint-band strengths: PARTIAL. A262 to A265 replace 25% and 38% for the outer band correctly. Lines 249 and 250 still state them without saying the outer band no longer uses them (F7), and A231 compares page names to the band lettering that is no longer faint (F2).
- Contradictions found: F1, F2, F3.

### (3) Research A-numbers point at the right spec line: PASS

68 of 68, see commands. The spec still has numbering as the research files use it (A19, A74 to A76, A82 to A84, A113 to A115, A122, A123, A127, A140, A142 to A146, A150, A153, A156 to A159, A167, A200 to A208, A230 to A232, A294 to A301, A348, A360, A373, A374, A382). No missing number.

### (4) Choices marked, no accessibility, no real data, two subjects separate: PASS with notes

- No accessibility requirement anywhere in the new lines or the research files. No real-data requirement; the standing scope rule (B435) is carried and Open Questions says none.
- Intuitive design and interaction design stay separate: Words line 64, Decisions line 123, Verification lines 1057 and 1058, one research file each; the only cross-links are the agreed pointers.
- Marking gaps in the new lines: A465 and A462 hold builder choices not marked mine (F4). Everything else new is marked: A226, A227, A461 (partly), A464, A466 and A467 carry "mine, common sense"; A228, A262 to A265 rest on his words.

### (5) Acceptance shapes, one behavior per line, no contradictions, plain words: FAIL (minor)

See F1 to F4, F8, F9, F13.

## Real problems (file + line, evidence, fix)

**F1. A463 contradicts A421 (new).**
- spec.md line 952 [A463]: "WHEN Jackson clicks a page's point or a cycle arrow, THE GOLD RIPPLE SHALL last about 1 second". Line 906 [A421]: "WHEN Jackson clicks a header button or a cycle arrow, THE HOME SCREEN SHALL show no ripple", from T54 and B338 "None of these". A229 gives a ripple only for a page point; A420 for the centre button. A cycle arrow cannot both ripple and not ripple.
- Fix: change A463's trigger to "WHEN the gold ripple plays" (it already follows A419 and the clicks that A139, A229 and A420 name), or drop "or a cycle arrow".

**F2. A231's comparison to the band lettering is now false.**
- Line 702 [A231]: page names dimmed "to about 25%, as faint as the band lettering" (his pick B280 "About as faint as the band lettering (25%)"). A262 (line 737) now makes the band lettering clearly visible and says the 25% was "barely visible". Page names at "as faint as the band lettering" now has two readings: stay at 25% (barely visible, the thing he complained about) or follow the band (brighter). He did not complain about the names, so this is not his call to change, but the sentence cannot stay as is.
- Fix: keep the number and drop the comparison: "dimmed to about 25% (his pick B280; the band lettering is no longer 25%, Acceptance 262)", and put the question of whether the dimmed names need to be brighter to him at the checkpoint (B456 does not apply, because his answers do not conflict, they are only stale).

**F3. A465 can be broken by A255 (new).**
- Line 954 [A465]: the outer band "SHALL be a solid, filled ring with gold rules on both edges and no ticks sticking out ... like spikes" (unconditional). Line 730 [A255]: settings offer drafts A (plain), B (middle) and C (fancy) of the outer band as options (B259 "keep all these as custom options"). A plain draft A may be the spiky one he rejected.
- Fix: scope A465 and A466 to the draft shown first: "WHILE draft C is selected" or "in every draft", and say which. Mark the choice mine.

**F4. Shape and marking problems on four new lines.**
- Line 950 [A461]: two SHALLs and three behaviors (darker fill, gold edge, bold typed text). The gold edge is not in his words and not marked mine (the "mine" tag covers only the exact fill). Fix: split into three lines; mark the gold edge mine. His words are "emboldened or fill in", so doing both is also a builder choice: say so.
- Line 951 [A462]: points and rings are two subjects, day and night are two cases, and his sentence is either/or ("either the daytime view ... easier to see, or ... brighter for both"); the spec picks both without marking it. Fix: split points and rings; mark the pick (mine, common sense).
- Line 952 [A463]: repeats A419 (about 1 second) and A464 (smoothly); "short" has no number; and it keeps the same 1 second he already ticked (B340) although his new words say the ripple is "overlong". Fix: after F1, make A463 one line: the ripple ends within a number the builder picks and he judges by eye (mine); then check in the build whether the 1 second really was what he saw on canvas v6. [NV] (I could not read canvas v6.) Fix: ask the builder to state v6's ripple length in the plan.
- Line 954 [A465]: three behaviors (filled ring, gold rules on both edges, no spikes) and the filled ring and gold-rules design is the builder's, not his (his words: an outer band that does not look like spikes). Fix: split and mark the design mine, add it to the picks list (line 1036).

**F5. Stale canvas version and Figma ids.**
- Line 423 says the canvas "current version is 5 — B468"; spec-later.md lines 50 and 80 say "version 5 is the current one". Plan lines 470 to 476 and spec A109 (line 574) show canvas versions up to 9 (v6 menu look, v7 and v8 fixes, v9 re-stepped rows).
- The new Figma frame 19:29 (embellished band, Plan line 476) is absent from the Figma lists at lines 145 and 423, and line 451 still describes layer 17:29 as holding a sacred-geometry band that Plan line 476 says was removed.
- Fix: say "latest is version 9 (B476)" or drop the number; add 19:29 to both lists; in line 451 note that the band in 17:29 is replaced by 19:29.

**F6. Decisions line 123 names an older receipt as the latest.**
- Line 123 says the latest receipt is design-research-final.md and that no reviewer has checked the F1 to F8 fixes since. Lines 1057 and 1058 say the latest is independent-read.md (which did check F1 to F8: its item 2). 
- Fix: line 123 should name this receipt (independent-read-2.md) as the latest, say F1 to F8 and the A-number fixes were read here (68 of 68), and the research-file headers (line 3 of both files) can then drop UNCHECKED for those edits. The research files cannot be marked checked by me; the owner edits them.

**F7. Old figures not marked replaced.**
- Lines 249 and 250 (Clarifications, T26 and S153 rows) still give "about 25% for lettering and ticks and about 38% for the gold rules" with no note that A262 to A264 replace them for the outer band (B474). Line 228 still gives "outer band radius 510" with no note that A198 replaces it by 536.
- Fix: add "(replaced for the outer band: Acceptance 262 to 264, B474)" to lines 249 and 250 and "(replaced by 536, Acceptance 198)" to line 228.

**F8. Rings and rules in the spec do not match what the canvas sample now shows.**
- A218 (line 689) and A220 (691): non-current rings are "thin gold stippled hairlines" with dot spacing by his reference. Plan line 475 (canvas v7): "rings solid and brighter with a thin dark edge". A462 (brighter, easier to see) does not say how the stippled line gets brighter. If the build follows the canvas, A218 fails; if it follows A218, the rings may stay too faint.
- Plan line 475 (v8) also has "gold rules on both edges and a middle rule" (three); Words line 47, A248 and B292 "The outer band's two gold rules only" say two.
- Fix: add one line saying whether the rings stay stippled (brighter dots, thin dark edge) or may be solid (mine, common sense), and say whether the middle rule stays (mine). Either way a canvas that differs from the spec is a sample (line 438 already says so); say that here too.

**F9. Plain-words gaps in the new lines.**
- "flower-of-life" (lines 724, 955, 1036) and "sacred-geometry" (149, 451, 925) are not defined in Words used here; "outer lane" (955) is not either; A466 "a filled ring 480 to 536 px wide" reads as a width of 480 to 536 when it means from 480 to 536 px away from the centre button's middle (width 56 px).
- Fix: add to Words: "Flower-of-life: a pattern of overlapping circles of equal size, drawn with fine lines"; "Outer lane: the outermost strip of the band"; reword A466: "a filled ring running from 480 px to 536 px from the centre button's middle".

**F10. Page-click glide: start value and settings carve-out.**
- A226 (line 697) starts at about 300 ms; Plan line 475 says canvas v7 glides "about half a second". Both are judged by eye, but the number he sees in the sample is not the spec's. Decisions line 121 still says every motion timing is a setting, with no carve-out for the page-click glide (A226, A301, A228 give it).
- Fix: either set A226 to "about half a second to start" (matches what he is looking at; mine) or state why 300 ms; add the carve-out sentence to line 121.

**F11. Research file P7/P8/P10 spec-set list omits two motions.**
- interaction-design.md lines 34, 37 and 43 list the spec-set motion (A19, A382, A294 to A298, A300) for which P8 says "none above 500 ms except...". The gold ripple lasts about 1 second by his pick (A419, B340; A463) and the page-click glide is his rule (A228), so a reviewer applying P8 would report the ripple as a finding.
- Fix: add the ripple (A419, A463, A464) and the page-click glide (A226 to A228, which also fits P9 and P1: motion that shows where something went) to those three lists.

**F12. [NV] B472 and B474 cannot be checked against his own messages.**
- his-words-all.md stops at 2026-11-02T03:08 (modified Nov 1 22:44 on disk), so neither message is in it. The quotes are exact against the plan lines (16 of 16), but the plan is the note-taker's record. Fix: re-run the collector sq-private/tools/harvest-his-words.py, then re-check the 16 quotes against the new entries and add the chat timestamps beside B472 and B474 as the spec does for other chat quotes.

**F13. Small.** Line 704 (A233) has a double space ("pointed at  —").

## Questions for you

1. Should the dimmed page names (A231, 25%) stay as faint as they are, now that the band lettering is brighter? Options: keep 25% / brighten with the band / decide by eye at the checkpoint. Suggested default: decide by eye at the checkpoint.
2. Should the non-current rings stay dotted and get brighter dots, or become solid lines as in canvas v7? Options: dotted, brighter / solid / decide by eye. Suggested default: decide by eye.
3. Does the outer band keep two gold rules, or the three in canvas v8? Options: two (B292) / three. Suggested default: two.

## Verdict

Prior fixes (R1, R2, S1 to S5) all landed and the research A-numbers are now right (68 of 68). His B472 and B474 words are exact against the plan. Remaining: one real contradiction from the new lines (F1), two stale or conflicting statements (F2, F3), shape and marking problems on four new lines (F4), and smaller stale items (F5 to F13). Fix F1 to F4 first, rerun the number and shape scripts, then another read of the changed lines.

_Private-word check on this receipt: 53 words loaded, 1 hit: the account folder name inside the absolute paths (same as the earlier receipts). No work or people names._
