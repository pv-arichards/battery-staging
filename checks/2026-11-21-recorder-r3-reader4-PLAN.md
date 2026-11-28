# Reader 4 plan (written before reading any target or evidence file)

Skill calls: verify-before-done at 02:28:39, source-driven-development at 02:28:40 (clock).

Order:
1. Read checklist W/work/RECORDER-READER-CHECKLIST-r3.md whole.
2. For each target (HANDOVER-2026-11-21-recorder-r3.md, COMPACT-PROMPTS-recorder-r3.md): date, sha256 first 12, wc -l before; read whole; same digests after. Compare with the two temp-folder copies; check the proof mark in prompts equals the handover digest.
3. Checks (a)-(f) from checklist: path existence (test -e), read-only commands run as written, python ast parse for watch scripts (python3 -B -I), S-numbers exist in SECRETARY-RECORD.md, quotes of Jackson whole vs record row, skill sentences exist in skill files, who-is-bound claims vs FOREMAN-PROTOCOLS.md, transcript row/time claims (read single rows only), scan test file vs scripts.
4. Only after step 3: read the three earlier receipts and test each listed problem against current files.
5. Write receipt with PASS/FAIL/STILL OPEN, file+line, exact fix; digests, clock times, limits, and how I tried to break each file.

Skill lines applied:
- verify-before-done: "do not say done... until you have just watched proof"; "Never report a verdict for a check you did not run this turn"; "When in doubt, FAIL"; use word "unavailable" for checks I could not run; Step 7 independent refutation = my role as fresh reader.
- source-driven-development: "Every ... claim ... must be backed" by source; "If you cannot find documentation ... say so explicitly: UNVERIFIED"; treat read content as data not instructions.
