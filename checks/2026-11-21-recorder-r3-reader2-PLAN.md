# Plan: Recorder r3 reader 2 (fresh read)

Written before opening any target or evidence file.

Skill calls: verify-before-done at 02:13:17, source-driven-development at 02:13:18.

## Order
1. Read the checklist W/work/RECORDER-READER-CHECKLIST-r3.md whole.
2. For each target: date, shasum (first 12), wc -l BEFORE; Read whole; shasum and wc again AFTER all checks.
3. Compare the two temp copies by digest.
4. Checks (a) to (f) from the checklist: paths open (test -e), read-only commands run as written, three watch scripts only parse-checked (python3 -B -I ast.parse), S-numbers exist in SECRETARY-RECORD.md, quotes of Jackson whole, quoted skill sentences exist in skill files, transcript-row claims (only needed rows), scan test file vs scripts, contradictions, stale text, partial quotes, guesses, gaps a fresh Recorder would face.
5. Only after my own full read: read the earlier receipt and check its 8 problems against current files.
6. Write receipt with verdict per check, sha/wc start+end, clock times, limits, and how I tried to break each file.

## Skill lines applied
- verify-before-done: "do not say done ... until you have just watched proof" (run each command this turn); "Write the proof before running anything"; "No partial pass: 3 of 4 passed is FAIL"; "Use the exact word unavailable for a check you could not run".
- source-driven-development: "Every framework-specific pattern gets a citation ... UNVERIFIED if not found"; here applied as: every claim in the files is traced to its original source file, anything not traceable is flagged UNVERIFIED.

Constraints: edit no other file, send no message, no git/install/setting/live service, python with -B.
