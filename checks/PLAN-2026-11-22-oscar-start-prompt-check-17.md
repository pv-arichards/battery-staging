# Plan: Oscar start prompt check (17 points)

Scope: verify START-PROMPT-oscar-successor.md against SUCCESSOR-PROMPT-MUST-HOLD.md (17 points).
Proof: each point graded met/partly/not met from opened text; every path, heading, quote, sha256 mark checked by command.

Steps
1. shasum -a 256 both files; compare marks (678e1820e4e8, add6398c8479).
2. Read prompt whole; read must-hold list whole.
3. Extract full paths from prompt; test with ls. Extract headings; grep exact in sources.
4. Extract quotes; grep exact in FOREMAN-PROTOCOLS.md / SECRETARY-RECORD.md.
5. Extract sha256 marks; compare to shasum now. Diff copied record in memory/oscar-session-records/ against source.
6. Check for orders beyond Jackson's; check Foreman's-reading marks; check fresh-agent followability.
7. Write receipt (claims word for word, verdict, evidence, output, date -u) to checks/2026-11-22-oscar-start-prompt-claims-17.md. Edit no other file. No git.
8. Return PASS/FAIL, grades, faults with fixes.
