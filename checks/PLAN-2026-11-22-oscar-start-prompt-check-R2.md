# Plan: round-2 check of Oscar start prompt

1. Read the start prompt whole, the round-1 receipt, and SUCCESSOR-PROMPT-MUST-HOLD.md.
2. Script: extract every absolute path from the prompt and test it opens (test -e).
3. Script: extract every sha256 12-char mark, compare to shasum -a 256 now.
4. Check each named heading exists in exact words in its source (grep -F).
5. Check each quote said to be Jackson's or the record's is whole and exact in its source (grep -F).
6. Confirm each of round 1's 7 faults is cured.
7. Check the 12 must-hold points one by one.
8. Look for leftover faults; label any new kind "new in round 2".
9. Write receipt (claims word for word, verdict, evidence, output, date -u) to checks/2026-11-22-oscar-start-prompt-claims-R2.md. No other file edits. No git.
