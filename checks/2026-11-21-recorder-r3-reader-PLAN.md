# Plan: fresh read of Recorder round 3 files
Written 02:07 before opening any target or evidence file. Skills called: verify-before-done at 02:07:06, source-driven-development at 02:07:07.

Order:
1. Read checklist W/work/RECORDER-READER-CHECKLIST-r3.md whole.
2. For each target (HANDOVER-2026-11-21-recorder-r3.md, COMPACT-PROMPTS-recorder-r3.md): date, shasum, wc before; Read whole; shasum, wc after all checks.
3. Checks: every named path exists (test -e); run each read-only command as written; the three watch scripts only ast-parse (python3 -B -I); every S-number exists as a row in W/outputs/SECRETARY-RECORD.md; Jackson quotations whole vs record row; quoted skill sentences exist in skill files; transcript rows 13834, 13902-13907, 14246-14247 in 4d5b9961 jsonl (read only those rows); scan test file vs scripts; hunt contradictions, stale statements, partial quotes, guesses as fact.
4. Receipt to checks/2026-11-21-recorder-r3-reader-RECEIPT.md with PASS/FAIL/STILL OPEN per check (a)-(f) and Golf findings, file+line, fix, hashes, clock times, limits, how I tried to break each file.

Skill lines applied:
- verify-before-done: "Never report a verdict for a check you did not run this turn." and "When in doubt, FAIL and attach the raw capture." and "No partial pass: '3 of 4 passed' is FAIL".
- source-driven-development: "Anything that could not be verified is explicitly flagged as unverified" and cite only primary sources (the record rows, transcript rows, skill files), not memory.
