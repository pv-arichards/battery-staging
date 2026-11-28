# Reader report R3C — Tango handoff and start prompts (non-writer read)

Fingerprints as I read them (sha256, first 12):
- HANDOVER-2026-11-21-0218-tango.md = 4643d7aa6f4f (110 lines)
- COMPACT-PROMPTS-tango-0218.md = 8ca0771ec67e (38 lines)
H = handoff, P = prompts. W = /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3, J = W/work/ways-of-working-jury, T = J/tango. Record = W/outputs/SECRETARY-RECORD.md. Transcript = Tango session 8c5b1c75 (row N = line N).
Plan written before opening any target or source: T/READER-PLAN-R3C-Tango.md. Skills loaded first: research-with-sources, claims-verification, doubt-driven-development.

Counts: PASS 24, FAIL 6, NOT CHECKED 0.

## Golf's six checks
- (a) PASS. About 55 named paths opened or listed: all exist; RESUME-NOTE-Tango.md is a named output to create (absent, expected). Ran as written: `ls -l`, `shasum` (4643d7aa6f4f), the three `git -C` reads (branch chore/setup-supermatt-10x, commit 199f636, 72 entries, none naming Tango or the jury), `pgrep -fl 'server.py|vite'` (exit=1, none). Harvester not run (it writes); its source writes exactly his-words-all.md, .cache.json and .report.json (harvest_his_words.py, open(...,"w") at the output, cache and report paths). Limit: pgrep worked here; the refusal seen by Golf on another host was not reproduced.
- (b) FAIL. H91 and P34 quote "Nowhere. We have discussed that." That is one reply inside Record S501 (message at row L8578, 12 lines, three replies). The message is over three lines, so the rule wants a plain line plus the row, not a cut piece. Fix: H91 and P34 replace the quote with a plain line, "he said Battery is not online anywhere (Record S501, first reply; J/FOREMAN-PROTOCOLS.md, 'His replies on Battery online and Golf's counts')". All other Jackson quotes are whole and word for word: S284, S285, S274 (single-paragraph messages), S469 "Same Mac, same folders", S362 helper rule, S303 and S304 (relay file matches), pick labels "Yes, as corrected (Recommended)" (S500) and "Two approvals (Recommended)" (HOOK-1 B5). S271, S430, S464, S481 are plain lines with rows. S465/S466 are not quoted. Nothing a note-taker wrote is passed off as his; the "no new window" wording rests on the foreman's order at row 2688 (verified), not on S467.
- (c) FAIL. H43 says questions go to the foreman "never to him in a box". No source says never. The foreman's own LIMITS line (J/messages/M-D1-attack.md, -trigger, -workflow, M-D2-testplan: "If you open a question box to Jackson, tell the foreman in the same turn.") permits a box. HANDOVER-2026-11-20-1630 says decisions go to Jackson "routed through the foreman". Fix: H43 "questions go to the foreman (1630 handover, 'Your role and all it entails'); if a box to Jackson is ever opened, tell the foreman the same turn (M-D1-workflow.md LIMITS)". Observation, not a fail: H16/H109/P8 say "he or the foreman says to resume"; the AGENDA RESUME LIST header says "after the switch or when he says resume"; the foreman's authority to order resume is not quoted anywhere. Fix if wanted: cite row 2794 and the RESUME LIST header, or say "his word, or the foreman's order, which Tango treats as an order". Parked items: every file path and hash in the H22-H28 table matches (21 files re-hashed); statuses match AGENDA O2-O7, O10, O14 and rows 2794.
- (d) PASS. The temp copy at /private/var/folders/5n/ljx_sq2j0rz6pk1kjk_5rnnw0000gn/T/HANDOVER-2026-11-21-0218-tango.md has hash 4643d7aa6f4f, a duplicate. Needed files outside W (battery-harness AGENTS.md and harvester, ~/.claude/skills, the checks folder, the transcript) are all named by absolute path and exist; none is temp. Fresh-login access is not proven (H states this).
- (e) FAIL. H72 says the challenge service ran "with his approved text only". The idea sent (transcript row 3304, start_adversarial_analysis) adds two file paths that are not in the approved IDEA in Record S500 ("(W/memory/HANDOVER-2026-11-21-0134-tango.md)" and "(W/memory/COMPACT-PROMPTS-tango-0134.md)"). T/CHALLENGE-RESULTS-Tango.md line 7 ("exactly the approved idea") has the same fault. Context and stakes match S500 word for word. Fix: H72 and CHALLENGE-RESULTS: "approved text plus two file paths added to the idea line". Second, smaller: H72 lists the finder run and the three handoff-skill reads under "Skills called before the plan"; the Skill calls (rows 3003, 3004, 06:32:16Z) precede the plan (row 3031, 06:32:43Z), but the finder run (3032, 3040) and the Reads (3041-3043) came after it and before any read of target or evidence. Fix: say so. Verified true: skills before plan; plan before first read of Golf's evidence (3055) and target (3072); jx-handoff line "Never overwrite a handoff" and the planning-and-task-breakdown line are exact; reasoning-guide (3180), red-teaming-ideas (3195), devils-advocate session 0a500923-94f9-4117-8e70-376cf6db7583, assumption check failed twice, synthesis PARTIAL (T/CHALLENGE-RESULTS-Tango.md); research.py check PASS at row 3819; work log in T/PLAN-HANDOFF-R3-Tango.md has clock times.
- (f) FAIL. Walked P on paper: step 0 gate, reads, startup checks, one check-in, hold on every failure, switch and compact triggers distinct (P7-P10). Readiness gaps in H79-H86: criteria 3 (foreman) and 4 (Golf) have owners; 7 says "a rulebook change is held" with no owner; 6 has none (item 19 says criterion 6 reads only the one sentence, so leave 6). Fix: add "Owner: Jackson (a rulebook change needs his yes, H52)" to criterion 7. Observation: P step 3 says "Then wait" and step 4 says "no acknowledgment comes" with no wait limit; fix needs Jackson's number, so ask him or the foreman rather than invent one.

## Round-1 findings (1-10)
1. PASS. H does not quote S466; hold and prep-only cited to S467, S471, row 2688 (S467 text checked: "Resolve after you all finish...", "We will resume once we finish the preliminary handoff").
2. PASS. H22-H28 link AGENDA O2, O3, O5, O6, O10 (and O4, O7, O14) with owners; all named files exist and hashes match.
3. PASS. L6 limited to A, B, D (JOBS-PLAN L6 names skills and hooks; H31); S431 "Good for now until we do the file restructure." (Record S431, USAGE-LOG-his-answers.md); script at row 2603 read-only; rows 2604 (64 found, 0 missed) and 2615-2620 (six times, each once) match; Golf 70 found matches; "Not checked yet" line exists at AGENT-ACTIVITY-LOG.md line 186.
4. PASS. H71-H74 disclose round 0 (rows 2693, 2695) and round 2 (plan after checks, overwrite) against Golf round 2 section (e); the round-3 plan is file T/PLAN-HANDOFF-R3-Tango.md.
5. FAIL. H72 says "its research.py check passed" and H61 names `research.py` bare. Neither gives the script path or the record. Fix: name /Users/andre.richardson/.claude/skills/research-with-sources/scripts/research.py and the record folder T/research/2026-11-21-fix-round-facts-for-tango-s-handoff-harv (PASS record_sha256=48384eec... at row 3819). Verified: the markup claim (H61) matches research.py (HTML-only tag removal); the Claude tool finding is scoped to pages saved 2026-11-20 (D1-WORKFLOW §2); receipt names exist; 0445 receipt covers 23cbce8a169c only (grep count 1).
6. PASS. Answer 11 pointed to (M-HIS-ANSWERS-open-points-2.md item 11, S464); S467 clarification; B5 label in HOOK-1 and B7 text in M-D1-VOTE-common-steps.md exact; foreman owes context.
7. PASS. Rows 2688 and 2794 match; startup condition and the hold are stated.
8. PASS. S301 text matches; H94-H97 reconcile it; route proven only on this login (row 2869 delivery confirmed).
9. PASS. Absolute commands plus pgrep fallback (P35); older receipts' scope stated (H87).
10. PASS. S271 and qualification item 3 are plain lines with pointers; C and E by pointer (H49).

## Round-2 findings (11-15)
11. PASS. 0006 write-up, Golf review, REVIEWED copy: right names and hashes (209a44763d00, 0c2a606c8b24, 8d5bfed909af); two faults parked; owner foreman (AGENDA RESUME LIST, O14).
12. PASS. AGENDA O7 CLOSED 03:50Z and SKILL-LINE-Alpha-cb746a0eac03.md (hash matches) shown at H27.
13. PASS. Successor names itself, asks acknowledgment, holds on failure (P37-P38); foreman found by title or short name; "jury-foreman" and the title are in the list_sessions result (row 3761).
14. PASS. P7-P10 distinct triggers; P23-P36 restore startup checks (branch, log, status, open change requests, processes, harvester).
15. PASS. Plan came before checks this round (skills 06:32:16Z, plan 06:32:43Z, first target read 06:33:33Z); 72f2837ad96d, 44227efd0960, 59230b5e7b33 are unchanged copies.

## Foreman's items (16-19)
16. PASS. H7-H10 cut-over mark; "Read the log and the agenda from that mark on." Observation: the heading's replies are Record S501, while the mark says Record up to S500. Fix: "Record up to S501".
17. PASS. P2 names the one file and mark 4643d7aa6f4f; P4-P5 list copies as "evidence, do not use"; hashes of the three copies match.
18. PASS. No other role's handoff or prompt file is named (grep of HANDOVER- and COMPACT-PROMPTS- names).
19. PASS. H82 reads only: "A fresh window resuming under the other login has not yet been proven by a live switch."

## Fix round (20-24)
20. FAIL. H77 and P36 name the three files and P limit 3 allows exactly them plus the resume note. But P30 says "read only, except the last, which writes one workspace file" while P36 says three. Fix: P30 "which writes three workspace files named in its line".
21. PASS. H72: the whole-file checks were Tango's own script; research-with-sources loaded in the fix round; no line says it did the final check.
22. PASS. Title and short name both given; "confirm one of them before sending"; P37 tells the reader to load the two tools with ToolSearch.
23. PASS. H8 names the heading "His replies on Battery online and Golf's counts" (the last heading of FOREMAN-PROTOCOLS.md) and Record S500.
24. PASS. Neither target mentions a test of the successor (grep). Not pointed to: J/STATE.md, J/reasoning/CHALLENGE-RESULTS-*.md, T/CHALLENGE-RESULTS-Tango.md, T/PLAN-HANDOFF-R3-Tango.md. Start-path files checked for such text: AGENDA.md (0 hits), FOREMAN-PROTOCOLS.md after the mark (no heading follows), 1630 handover's three headings (no hit), the newest messages files (no hit). Observation: P step 1 says "the newest files in .../messages/" with no count; a later message about the login test would be swept in. Fix: name the exact message files or cap the count. The D2 test plan is separate and named only as work.

## What I tried to break
- Re-hashed every file the handoff fingerprints (21) and both Golf files plus the foreman file: all matched.
- Read each Jackson quote against its Record row and measured its message: found S501 (12 lines) cut to one reply; the S481 line, S271 and S430 are plain lines.
- Opened transcript rows 2603, 2604, 2615-2620, 2688, 2693, 2695, 2794, 2869, 3003-3043, 3055, 3072, 3304, 3806-3819 and compared claims with what ran and when; found the added paths in the service payload and the finder timing.
- Looked for stale or contradicting statements across the start path (question box rule, resume authority, one-versus-three files, Record bound) and for any mention of a test of the successor.
- Ran the read-only startup commands. Not run: the harvester (writes).
- Limits: I did not read all 4095 harvested messages or the whole AGENDA queued list; fresh-login behavior is unprovable here.

## Targets unchanged
Re-hashed at the end of the read: HANDOVER-2026-11-21-0218-tango.md 4643d7aa6f4f, COMPACT-PROMPTS-tango-0218.md 8ca0771ec67e. Same as the start.
