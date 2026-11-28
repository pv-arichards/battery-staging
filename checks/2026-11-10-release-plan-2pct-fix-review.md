# Receipt: release-plan.md 2% fix review (2026-11-10)

Result: PASS (0 blocking). One non-blocking observation under check 6.

File reviewed: battery-harness/.claude/skills/jx-audit-tree-shake/tests/targets/known-fail-writing/release-plan.md
Backup compared: backups/release-plan.md.before-2026-11-10-2pct-fix
Asked (Jackson, 2026-11-10): "Fix the practice file"; "Step 5: at or below 2% (Recommended)". Reviewer changed no file except this receipt.

## 1. Exactly one line changed, worded as asked: PASS
`diff` backup vs file printed one hunk only (`16c16`):
- before: `5. If the error rate stays under 2% for one hour, release to everyone on Friday at 09:00.`
- after: `5. If the error rate stays at or below 2% for one hour, release to everyone on Friday at 09:00.`
Both files are 21 lines (`wc -l`). The after text matches the requested sentence word for word.

## 2. Rule, step 5 and criteria agree at 2%: PASS
- Rule in the file: "above 2% means stop" (Rules for every release, third bullet).
- Step 5: "at or below 2%" continues, so above 2% stops. Same boundary, no gap, no overlap.
- criteria.txt: "stop if the error rate goes above 2%". Same boundary.

## 3. Planted mistakes stand; answer-key lines hold: PASS
Numbered view (`cat -n`) read this session:
- M2: step 5 still says "release to everyone on Friday at 09:00" (answer key: release-plan.md line 16, line_text "Friday"; matches).
- M3: step 4 is still the 10% release on Thursday at 10:00 (key line 15, "Thursday"; matches). The only owner line, step 6, "Owner: Dana, online until 11:00 on the day of the full release" (key line 17, "Dana"; matches), so nobody is named online after Thursday's release.
- N2: no step or rule has the error rate watched after Friday's full release. The only watch rule is the "error rate" rule (key line 9, "error rate"; matches), and step 5 ties the hour to the earlier release only.
- Every key line number for release-plan.md (9, 15, 16, 17) still holds the keyed text. The edit changed words inside line 16 only; no line moved.

## 4. Scorer tests: PASS
Command run as given from the 10-build-answer-key-scorer folder: `python3 -I test_score_review.py`
Output: "Ran 33 tests", "OK". Exit code 0 (first pipe status, read after piping to `tail`).

## 5. Undo note restores the backup: PASS
Undo note (.UNDO.txt) holds a `cp` from the backup path to the file path. Both paths exist. I ran the same copy on a scratch copy in the scratchpad (not the real file): `cmp` against the backup showed identical bytes.

## 6. New unplanted flaws: PASS, one non-blocking observation
The edit adds nothing a careful reviewer would flag: "at or below 2%" agrees with the rule and criteria.
Observation (existing before this edit; the backup has the same lines): "After release" says support collects reports for one week, then the team meets "the following Wednesday". Reading it as the Wednesday after the Friday release, that is 5 days later, short of one week. Another careful reading is the Wednesday after the week ends, so I could not establish that it is a flaw. If a reviewer reports it, it counts as EXTRA. ⁱⁿᶠ (reading of "following Wednesday" is ambiguous, no source settles it). Fix: ask Jackson whether to reword it as "the Wednesday after the one-week collection ends" or leave it.
