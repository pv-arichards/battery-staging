# Claim boundary check: root-fix plan version 3 (diagnose only)

Draft: `/Users/andre.richardson/Documents/jackson-richards/drafts/root-fix-plan-2026-11-04.md` (sha256 5be29136a1d9f0af0df6e6409e7a965bd094d1fcbeec5f57fdc857ecab4cf6f6). Ledger: `/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-04-root-fix-plan-v3-claims.json`.

Evidence set: only files the plan cites, opened at the cited lines this session (hooks.md, hooks-guide.md, research and audit records, drafts-fail, mods, asks, speech, AGENTS.md, HANDOFF.md, project CLAUDE.md, spec1, check3, mod source, predraft_check.py, the data folder, and the session logs named in B2a). No draft text was rewritten.

## Counts

- supported: 68
- uncertain: 8
- unsupported: 2
- non-factual: 0
- total: 78

## Unsupported and partly supported claims

- C08, plan line 27, uncertain, remedy qualify: The only Claude Code test found two things moved together, not that one causes the other; nothing was tested as a cure; no source gives a cutoff. Evidence: research:117 and :129 give the 5.6 percent-per-function odds drop and say only one study tests Claude Code. Association-versus-cause, 'nothing tested to cure' and 'no cutoff' are not stated at those lines (absence claims).
- C12, plan line 43, uncertain, remedy qualify: A launch check cannot see the model of a copy of the session. Evidence: Plan's own probe Pr5 (B3) says what the launch input holds for a copy is unknown; hooks:1909-1912 lists model only as optional. Part A marks it source-read.
- C16, plan line 55, unsupported, remedy qualify: Most of the sixteen uncovered complaints are about how Jackson is spoken to. Evidence: B6 rows: only rows 10,17,18,23,29,30 (6 of 16) say speech rules / own plan; the table contradicts 'most'.
- C25, plan line 209, uncertain, remedy qualify: Every quote in B2 is the whole message he sent. Evidence: Logs: rows 1,2,3,6 are whole messages; row 5's log message also holds a prior question and row 4 is one reply inside a composite message (data/quotes-whole-output.txt itself says 'whole sentence').
- C55, plan line 342, uncertain, remedy qualify: Standard error on an exit-two refusal goes to the assistant, not to him. Evidence: hooks:1968 says Claude sees stderr as the denial reason; nothing opened says he does not also see it.
- C57, plan line 348, uncertain, remedy qualify: When even the shell cannot start his only view is the hook-error notice; no other fix exists in the docs. Evidence: hooks:784 says the notice appears on events such as PreToolUse; 'only view' and 'no other fix in the docs' are absence claims not searched across the docs.
- C59, plan line 369, unsupported, remedy source: A settings hook could answer an ask prompt for him. Evidence: No source at the cited lines or elsewhere in the cited set; the clause is not marked inferred (only the preceding sentence is).
- C60, plan line 370, uncertain, remedy qualify: A shell command can rewrite the register or a table file without the Write/Edit hook seeing it (hooks:434). Evidence: hooks:434 says only that the Bash 'if' filter is best-effort; it says nothing about shell writes bypassing a Write/Edit hook.
- C61, plan line 445, uncertain, remedy qualify: A mod can override a blocked call only with no managed settings and no Team or Enterprise login. Evidence: guide:976-978 states a sufficient condition and a plan-mode limit; it does not state the condition is the only one.
- C69, plan line 578, uncertain, remedy verify: Plan's own work files: v2 copy is byte-identical to the file reviewed; reading-depth list of what was read in full (marked inferred by the plan). Evidence: hashes.txt holds only the copy's hash, no hash of the file as reviewed (v2.md is 509 lines, matching the review's count, which is not byte identity); reading depth is a process claim no file in the set shows.

## Limits

- Statements about what planned gates will do are design, not tested fact; only cited doc and file facts were checked.
- Not every claim in the 717-line plan is ledgered: roughly 80 material claims were extracted, mostly those carrying a citation or count. B1 row-by-row mapping was spot-checked and counted, not matched for all 92 rows.
- v1 receipts behind the 71-id closure were not reopened; the figure rests on data/count-output.txt.
- The plan itself fails its own draft script (R1) per data/predraft-check-output.txt; not a claim, noted as observed.
- Absence of contradiction was not treated as support.
