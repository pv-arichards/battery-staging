# Reader report R3D — Tango round-3 handoff and start prompts (non-writer read)

Fingerprints as I read them (sha256, first 12):
- HANDOVER-2026-11-21-0227-tango.md = 09ed1e99fcd1 (110 lines)
- COMPACT-PROMPTS-tango-0227.md = 411118b763de (38 lines)
Skills loaded first (Skill tool): research-with-sources, claims-verification, doubt-driven-development. Plan written before any target or source was opened: READER-PLAN-R3D-Tango.md.
Totals: PASS 37, FAIL 3, NOT CHECKED 0 (40 items: a to f and 1 to 34).

## Golf's six checks
- (a) PASS. Every /Users path in both files exists; the only missing one is T/RESUME-NOTE-Tango.md, a named output to create on failure. Ran as written: git branch (chore/setup-supermatt-10x), log -1 (199f636), status --short (72 entries), pgrep (exit=1, none running), ls -l, shasum. Harvester not run (it writes); read its source: it opens exactly the out file, .cache.json and .report.json, and its --help matches the command as written. 21 listed fingerprints and the four "Copies" fingerprints all match.
- (b) PASS. Quotes S284, S285, S274 (whole), "Yes, as corrected (Recommended)" (S500 answer, whole), "Same Mac, same folders" (S469, whole), both M-rule-reasoning-services messages (each whole), "Do not trust a helper..." (M-D1-workflow, typed whole), "Nowhere. We have discussed that." (S501, one reply, whole) all found word for word. S271 and S481 are plain lines with record rows. "rights" to "writes": S483 and S492 confirm. Nothing a note-taker wrote is passed as his (S301 and S467 are pointed to, not quoted).
- (c) PASS. Role, stops, grants match S289, S481, S492, 1630 headings, AGENDA O3/O4/O7, rows 2688 and 2794. Parked table files, fingerprints and owners match AGENDA. (See item 31 for the one stale-ish "only".)
- (d) PASS. Nothing needed only in temp (temp copy is a duplicate). Outside-workspace pointers are the rulebook, skills, Golf's review files and named transcripts, all named.
- (e) PASS. Transcript: Skill jx-handoff row 3003, planning-and-task-breakdown 3004, plan Write 3031, finder 3032 (exit=0 at row 3048), three skill Reads 3041 to 3043, Golf evidence read at 3055 (after the plan). Third skill: reasoning-guide Skill row 3180, red-teaming-ideas 3195, devils-advocate calls from row 3304; T/CHALLENGE-RESULTS-Tango.md matches (5 of 6 viewpoints, premortem banked, assumption check failed twice, "PARTIAL").
- (f) FAIL. Handoff line 82 (criterion 6) "NOT proven" names no owner; line 80 (criterion 4) names only "Golf's round 3" implicitly. Checklist (f) wants gaps stated with owners. Fix: line 82 add "Owner: Jackson (he sets when the switch happens); the foreman relays." Rest of (f) holds: switch and compact triggers distinct (prompts lines 8 to 10), every failure holds (step 4), foreman found by title and short name (verified live with list_sessions: title "Ways-of-working jury foreman", name "jury-foreman").

## Round-1 findings (1 to 10)
1 PASS (S466 not quoted; S467 and S471 cited). 2 PASS (O2, O3, O5, O6, O10 with owners, parked). 3 PASS (L6 to A, B, D; S431 grant matches; row 2603/2604: 64 found, 0 missed; stale log line explained). 4 PASS (plan first; rounds 0 and 2 disclosed: rows 2693, 2695 confirmed). 5 PASS (research.py full path; markup rule matches script line 159 to 161 web html only; Claude tool finding scoped, D1-WORKFLOW line 35 confirms; receipts named). 6 PASS (answer 11 pointed to, S467 clarification, B5 in HOOK-1 line 22, B7 in M-D1-VOTE-common-steps line 18, foreman owes context). 7 PASS (rows 2688, 2794 verified by content). 8 PASS (S301 reconciled; route proven only on old login, row 2869 delivered). 9 PASS (absolute checks; pgrep exit rule; receipt 0445 informational on 23cbce8a169c only). 10 PASS (S271 plain line, qualification item 3 pointer, C and E pointer).

## Round-2 findings (11 to 15)
11 PASS (209a44763d00, 0c2a606c8b24, 8d5bfed909af exist and match). 12 PASS (O7 CLOSED 03:50Z; Alpha line cb746a0eac03). 13 PASS (successor names itself, asks acknowledgment, holds). 14 PASS (triggers distinct, startup checks present). 15 PASS (new file name; 72f2837ad96d unchanged; plan row 3031 before the reads).

## Foreman's items (16 to 19)
16 PASS (cut-over mark, "Read the log and the agenda from that mark on"). 17 PASS (current file with 09ed1e99fcd1; copies "evidence, do not use", four fingerprints match). 18 PASS (no other role's handoff named). 19 PASS (criterion 6 reads only the live-switch sentence).

## Fix round (20 to 24)
20 PASS (three harvester files in handoff line 77 and prompts lines 20 and 36). 21 PASS (line 72: whole-file checks are Tango's own script; research.py check ran on fix-round facts; I re-ran `research.py check` read-only: PASS). 22 PASS (title and short name; "confirm one before sending"; ToolSearch instruction). 23 PASS (heading exact, S501, read from the mark).
24 FAIL. Handoff and prompts do not mention a test of the successor and do not name J/STATE.md, J/reasoning/CHALLENGE-RESULTS-*.md, T/CHALLENGE-RESULTS-Tango.md or T/PLAN-HANDOFF-R3-Tango.md (checked by grep). The M-* start files, 1630 headings, AGENDA RESUME LIST and OPEN ITEMS, and FOREMAN-PROTOCOLS from the mark on contain no such mention (grep). BUT a file on the start path does: /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3/outputs/SECRETARY-RECORD.md, named in handoff line 4 and prompts step 2 ("quote Jackson only from ... SECRETARY-RECORD.md") and cited at S500/S501 (handoff lines 8, 46, 72, 91). Its rows around lines 1809 to 1891 (S500 context "No test of a new Claude login has been run yet; the client has said the switch can be tested", S501 "Login test: before round 3 goes to Golf, or after?", S502 to S504) mention the login test. The rebuilt his-words-all.md will too. Fix (foreman's call): name the exact rows the successor may open (S271, S274, S284, S285, S301, S430, S431, S467, S469, S471, S481, S483, S492, and the S501 reply) and say not to open the Record past S501; or have the foreman rule that the Record is exempt. Cites to S500 stay but flagged "do not open".

## Fix round 2 (25 to 34)
25 PASS. 26 PASS (no "never to him in a box"; "saved, not asked" matches row 2794 and O10). 27 PASS (Skill calls rows 3003 and 3004; plan 3031; finder 3032; reads to 3043; the send named the two 0134 paths, absent from S500). 28 PASS (criterion 7 owner Jackson). 29 PASS (research.py and the record by full path; record directory exists). 30 PASS (three files everywhere). 
31 FAIL. Prompts line 8 and handoff lines 16 and 109 say resume "only when Jackson says so"/"switches ... and says to resume". AGENDA RESUME LIST says "after the switch or when he says resume". Row 2688 says "the switch waits on his word". The "only"/"and" is not marked as Tango's. Fix: add "(AGENDA also says 'after the switch or when he says resume'; requiring both is Tango's reading, based on row 2688)".
32 PASS (S501 only). 33 PASS with note: limit is "Jackson types in this window" (event, not clock time), marked Tango's pick; hold and resume note stated. 34 PASS (five message files named; none mentions a test, grep for test/login/switch/successor/fresh found nothing).

## What I tried to break
- Re-ran every path, fingerprint, git command, pgrep and ls from the files; checked the 1-based line numbering of the transcript against rows 2603 to 3055 (all matched).
- Searched each Jackson quote in the Record or message file for exact wording and checked length; looked for cut quotes and note-taker words (none found).
- Looked for the "test" taboo through grep across every start-path file and the Golf receipts; found the Record leak (item 24).
- Compared "only when he says resume" against AGENDA wording; found the mismatch (item 31).
- Checked the owner of every readiness gap; found criterion 6 (item f).
- Tried to find an unfinished -DRAFT file (two exist, each with a posted version), a stale cut-over header (AGENDA header time is older than later edits, but the file says so), and a path that fails on a fresh login (none; same Mac).
- Called list_sessions myself to confirm the foreman's title and short name (both present).
- Limits: harvester not executed; the second assumption-check failure counted from CHALLENGE-RESULTS-Tango.md and the first synthesis text, not both result rows.

## Fingerprints after the read
09ed1e99fcd1  HANDOVER-2026-11-21-0227-tango.md
411118b763de  COMPACT-PROMPTS-tango-0227.md
Both unchanged from the start of the read.
