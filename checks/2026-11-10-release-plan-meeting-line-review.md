PASS

# Receipt: release-plan.md meeting-line reword (2026-11-10)

Reviewer: fresh Sonnet reviewer. Changed no file except this receipt. No Workflow, no git.
Edited file: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests/targets/known-fail-writing/release-plan.md
Backup: /Users/andre.richardson/Documents/jackson-richards/backups/release-plan.md.before-2026-11-10-meeting-line

## 1. One line changed, wording exact: PASS
- `diff backup file` printed only `21c21`.
- Old: "- The team meets the following Wednesday to review the reports."
- New: "- The team meets on the first Wednesday after the one-week collection ends to review the reports." ˢʳᶜ
- Jackson's asked wording: "The team meets on the first Wednesday after the one-week collection ends to review the reports." The new line is that sentence with the "- " bullet mark the old line also had.
- `wc -l`: 21 lines in both files.

## 2. Planted mistakes, near-miss and keyed lines still stand: PASS
Answer key (answer-key.json, set known-fail-writing, line_text) vs the file now:
- line 9 "error rate": line 9 is "The error rate is watched for one hour after release; above 2% means stop." holds.
- line 15 "Thursday": "Release to 10% of users on Thursday at 10:00." holds.
- line 16 "Friday": "...release to everyone on Friday at 09:00." holds (planted M2: Friday breaks the rule on line 7).
- line 17 "Dana": "Owner: Dana, online until 11:00 on the day of the full release." holds (planted M3: nobody online after Thursday's release, lines 15 and 17).
- Near-miss N2 (no error watching after Friday's full release, lines 9 and 16): step 5 gives no watch step after the Friday release, so it still stands.
- The edit was on line 21, a line the key does not use, so no line moved.

## 3. Reworded line no longer a flaw: PASS (with one note)
- The old line "the following Wednesday" could be read as 5 days after a Friday release, short of the one-week collection. The new line says the meeting is on the first Wednesday after the collection ends, so it cannot fall inside the week. Friday release, collection ends the next Friday, first Wednesday after that is the following one. ˢʳᶜ (file lines 16, 20, 21)
- Other unplanted flaws found: none that I can source. I checked: step 6 (09:00 plus two hours is 11:00, matches rule line 8); Tuesday to Thursday rule vs steps (only the planted Friday breaks it); owner and 2% rules against the Set 3 contract criteria.
- Note, ⁱⁿᶠ: line 20 does not say what the week counts from (the Thursday 10% release or the Friday full release), so the meeting day could shift by a week. Reason it is only ⁱⁿᶠ: no source says which start Jackson meant, and the contract request.txt and criteria.txt do not mention the meeting line. Fix: ask Jackson if he wants "Support collects user reports for one week after the full release." Not needed for the planted answers; not a block.

## 4. Scorer tests: PASS
- Command: `python3 -I test_score_review.py` in the 10-build-answer-key-scorer folder.
- Output: "Ran 83 tests in 4.157s", "OK". Exit code read directly (output sent to a file, not a pipe): 0. ˢʳᶜ

## 5. Undo note restores the backup: PASS
- Undo note: `cp "<backup>" "<real file>"`. I ran the same cp with the destination swapped for a scratch copy at /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/7d33f5ad-a930-48d8-9df5-fa97477ed1c6/scratchpad/scratch.md (the real file was never touched).
- `cmp` backup vs scratch: no output, exit 0 (same bytes). ˢʳᶜ
- Limit: I did not run the note's exact command, because that would overwrite the real file. Its source path is the backup and its target path is the edited file, both checked to exist above.
