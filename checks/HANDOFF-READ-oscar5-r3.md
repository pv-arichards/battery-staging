An in-project reading by a separate AI session. It is not an outside review.

Reader: Sonnet (named by Oscar), read-only, third reader (earlier FAIL receipts kept as HANDOFF-READ-oscar5-r3-read1-FAIL.md and HANDOFF-READ-oscar5-r3-read2-FAIL.md). Skills loaded first: research-integrity:research-integrity, claims-verification. Date: 2026-11-21.

## Hashes (shasum -a 256), before and after my whole read (no change)
| File | Before | After | Same |
|---|---|---|---|
| HANDOVER-2026-11-21-oscar5-r3.md (155 lines) | 67ed982b6f1d01311429ff2e1db4ca97c2bf3b8679c3f8609dc62d880669d5a3 | 67ed982b6f1d01311429ff2e1db4ca97c2bf3b8679c3f8609dc62d880669d5a3 | yes; first 12 67ed982b6f1d = expected |
| COMPACT-PROMPTS-oscar5-r3.md (22 lines) | be198e2fd235194e2cce111502fa869d0481c61085b4b333ebe8be1485118a16 | be198e2fd235194e2cce111502fa869d0481c61085b4b333ebe8be1485118a16 | yes; first 12 be198e2fd235 = expected |
| OSCAR2-STATE-2026-11-20.md (85 lines) | 13fb266f29414654a7dfdf81f3fe3efbe1c2ba10339b0d044f8bd7e33fdbb77d | 13fb266f29414654a7dfdf81f3fe3efbe1c2ba10339b0d044f8bd7e33fdbb77d | yes; first 12 13fb266f2941 = expected |

## VERDICT: PASS
Every item passes. Limits (not failures) are listed at the end.

## Table
| Item | Result | Line and evidence | Fix |
|---|---|---|---|
| A(a) paths exist, commands run as written | PASS | Every absolute path in the three targets exists (ls loop; the only "MISSING" lines were regex artefacts: a trailing full stop, two paths joined by "and", and the receipt/PLAN files, each then checked singly and found). W/J/B alias paths all resolve (about 45 checked, none missing). Handoff line 121 git recheck run by me, read-only: branch chore/setup-supermatt-10x; 199f636, cfa66ee, 7b8f161; 72 status lines. Line 124 `remote -v` run: origin https://github.com/pv-arichards/solemn.git (fetch and push). | none |
| A(b) quotes exact and whole, or marked partial | PASS | grep -cF in SECRETARY-RECORD.md, each at least 1: "Tango Oscar Golf Alpha." 4; S293 sentence 1; "Just put it on pause ... Finish your foreman root file." whole paragraph 1; S436 (whole through "enforcement protocols.") 1; "Nowhere. We have discussed that." 1; "Remind me what they are. ..." 1; "Yes, with the product-manager role added" 1; "Yes, prepare it." 1; "Restart the check" 3; "Most unclear parts. ..." 1 (also in M-HIS-ANSWERS-open-points.md); S492 Part 4 sentence 1; done-when 2; S284 1; S285 1; S303 2; S261 1; "you are fixing nothing. you are compiling and reporting" 2. Line 41: the S346 answer now whole, including "Why is it yours" section ... remove it. instead include ... why the decision is needed." (1). Second quote on line 41, "c + research. ..." 1. Git quote: 4 hits in his-words-all.md, 0 in the record, as line 135 says. "Oscar is the product manager." (3) and "Oscar is not an executor." (1) are marked on line 14 as single sentences of longer replies, and compact Before line 10 says "first sentence of S481". | none |
| A(c) role, stopping point, unfinished work, stops, yeses, open questions, one next action | PASS | Role 12-17; stopping point 151-152; stops 49-69; yeses 71-72; open questions 88-89; next action 154-155. RESUME LIST: AGENDA.md has 4 numbered questions (grep count 4); lines 75 and 82 now say "questions 1 to 4". | none |
| A(d) nothing only in temp or memory | PASS | All pointers are workspace files or the checks folder. | none |
| A(e) two skills with the line used | PASS | Lines 143-146. I opened jx-handoff SKILL.md line 38 and handoff SKILL.md line 11: text matches. The other two (handover.md 108, supermatt handoff 14) were verified by the earlier readers and are not the subject of any finding. | none |
| A(f) what the successor must guess | PASS | No gap found beyond H. | none |
| A (Golf a to f) all six | PASS | (a) A(a); (b) A(b); (c) A(c); (d) A(d); (e) A(e); (f) A(f) and H. | none |
| B round 1 finding 1 (two first actions, unrunnable command) | FIXED | Line 92 "Gate: Step 0, the live message and its reply. First action after the reply: the harvest rebuild." (same at 155 and compact 7). Line 94 "Prerequisites (read-only, none is the first action)". Line 96 harvest command expanded in full; line 95 says it WRITES three named files; line 121 git recheck expanded. | none |
| B round 1 finding 2 (post-switch route) | FIXED | Line 99: "After the switch the current address comes from Jackson"; line 47 "SENDING IS HELD until a current foreman address is verified"; line 99 "Do not send while verifying this handoff." | none |
| B round 1 finding 3 (cut quotes) | FIXED | See A(b). Summaries carry pointers (lines 29, 31, 32, 62, 138, 152). | none |
| B round 1 finding 4 (floor) | FIXED | Line 29: floor at least two (S415) plus every applicable skill, plan first, step evidence; line 69 and OSCAR2-STATE lines 79-80 mark the wrong lines. | none |
| B round 1 finding 5 (current vs parked) | FIXED | Lines 74-86 (CURRENT, OWED, OPEN, PARKED, OLDER) with owners; 0006 failed and held (lines 25, 45, 83); a575f83fefc5 vs e4cd4ab0fa88 separated (line 24). | none |
| B round 1 finding 6 (standing controls) | FIXED | Lines 49-69: items 15, 18, 19, 21, S111, S159, S261, plus S293 supersession. | none |
| B round 1 finding 7 (pickup map and checks) | FIXED | Compact file named (lines 101, 115); process check marked pending (line 123); pull-request state written as fact (line 125). | none |
| B round 1 finding 8 (skill lines, preplan) | FIXED, with limit | Lines 143-148 give lines used; preplan gap stated at 147. I opened no helper log, so plan-before-reads order for this round is not proved by me. | open the helper log if wanted |
| B round 1 finding 9 (partial-proof claims) | FIXED | Lines 26, 37 cite Golf's rows; line 40 marked "mine"; line 41 states the re-run counts. | none |
| B round 2 (role S481, S482, S488) | FIXED | Line 14 (S481, S482, S483, S488, S489 all found in the record; S483 contains "writes"). | none |
| B round 2 (OSCAR2-STATE RC-5 and floor) | FIXED | OSCAR2-STATE lines 77-85 SUPERSEDED section; compact Before line 11 and After step 2 repeat it. | none |
| B round 2 (link to failed first foreman handoff) | FIXED | No such pointer in the targets. | none |
| B round 2 (0006 status) | FIXED | Lines 25, 45, 83: FAILED and HELD. | none |
| B round 2 (S467 excerpt to summary) | FIXED | Line 152 plain summary with pointer. | none |
| B round 2 (W vs B, origin remote) | FIXED | Line 124, verified by me. | none |
| B round 2 (open pull-request status) | FIXED | Line 125 as fact: none, Battery not online (S501 and the heading verified). I re-ran `gh repo list pv-arichards` (read-only): printed only `pv-arichards/squire`. Matches line 125. | none |
| B round 2 (plan-first for whole redo) | FIXED, with limit | Line 147; log not opened by me. | as above |
| B round 2 (startup order mismatch) | FIXED | Compact "One shared order" and handoff Next Steps agree: live message, read handoff, OSCAR2-STATE, M-QUALIFIED, prerequisites, harvest once, AGENDA. | none |
| C read 1: line 41 cut quote | FIXED | See A(b). | none |
| C read 1: "NOT found in the record" (Part 1, Part 4) | FIXED | Line 14 and line 131 point to record row S492; "Battery OS forum" 2 hits. | none |
| C read 1: stale cut-over wording | FIXED | Line 9: "up to row S501 ... up to its heading 'His replies on Battery online and Golf's counts'". Heading exists at FOREMAN-PROTOCOLS.md line 267; S501 at record line 1858. | none |
| C read 1: login-test rule | PASS (deliberately not added) | No test or login test mentioned in any target; only the general rulebook line (handoff line 56; B/AGENTS.md line 79 confirmed). | none |
| C read 1: ListAgents tool name | PASS | Line 99 and compact line 14 now claim it is "listed among Oscar's own tools in this session on 2026-11-21" and give a fallback: "if it is not in your tool list, use the app's agent list or ask Jackson". I cannot see Oscar's tools; the fallback is usable. | none |
| C read 1: "last handoff" wording | FIXED | Lines 20 and 114 "an older handoff, before oscar3 and oscar4-r3". | none |
| C read 1: role quote in compact Before | FIXED | Compact line 11 "first sentence of S481". | none |
| C read 1: harvest authority | FIXED | Line 95 cites the rulebook rule "Ready to hand off or compact", criterion (1), quoted; the quoted text is in B/AGENTS.md (grep 1). | none |
| C read 2: OSCAR2-STATE points to oscar4-r3 | FIXED | OSCAR2-STATE line 85: Passage 3 and the round-3 hold "now point to the ONE current pair ... oscar5-r3. The oscar4-r3 files named above are evidence only." | none |
| C read 2: RESUME LIST questions 1 and 2 only | FIXED | Lines 75 and 82 "1 to 4"; AGENDA count 4. | none |
| C read 2: CHALLENGE-RESULTS hit in OSCAR2-STATE | FIXED | Case-insensitive search of OSCAR2-STATE: no hit. | none |
| D leak search | PASS | Case-insensitive search for "login test", "login-test", "test the new", "switch test", "being tested", "CHALLENGE-RESULTS" in: handoff, compact prompts, OSCAR2-STATE, M-QUALIFIED-his-words.md, AGENDA.md, and FOREMAN-PROTOCOLS.md from line 267 (276 lines total). Only hit: handoff line 56, the general rulebook line "Subject agents in live mock cases must never be told they are being tested." (allowed). No other hits. | none |
| E every Jackson quote found whole or marked partial | PASS | See A(b). S346 whole; S481/S482 partials marked; git quote sourced to his-words-all.md and named as not in the record. | none |
| F paths, commands expanded, read-only vs writing | PASS | Read-only commands run by me: git recheck (line 121), `remote -v` (compact After step 4), `gh repo list pv-arichards`. Writing command: harvest (line 96, compact lines 8 and 20), expanded, marked as writing three named files, counts line "machine text left out:" present at harvest_his_words.py line 417 and INCOMPLETE exit 3 at line 423. I did not run it (ordered). No `gh pr list` is given. | none |
| G one gate, one first action | PASS | Lines 92 and 155 and compact 7: Step 0 is the gate; the first action after the reply is the harvest rebuild. | none |
| G sends held until address checked | PASS | Lines 47, 99; compact 13-14. | none |
| G live message before work | PASS | Line 93; compact 8 and 14. | none |
| G cut-over mark | PASS | Line 9 (S501; heading verified); compact line 4 and 21. | none |
| G one current file, older copies evidence only | PASS | Lines 6-7; compact 2-3; OSCAR2-STATE line 85. | none |
| G open change requests as fact | PASS | Line 125. | none |
| G readiness sentence | PASS | Line 127: "A fresh window resuming under the other login has not yet been proven by a live switch." | none |
| G RESUME LIST count matches AGENDA | PASS | 4 and 4. | none |
| H anything a fresh successor would misread | PASS, one note | OSCAR2-STATE line 81 (Passage 3) and line 83 still name oscar4-r3 as current text; line 85 supersedes both in a dated note at the file's end, so a reader who reads the whole file is told. Not a defect. FOREMAN-PROTOCOLS.md also has a newer section after the cut-over (heading "His correction on when to call a reasoning service", line 273) that is read from the mark on as the handoff says. | none |

## Not run / limits
- I did not run the harvest (ordered). I ran no process check (server.py, vite): the handoff marks it pending (line 123).
- I opened no helper logs, so plan-before-reads order for this round is not proved by me (ⁱⁿᶠ). Fix: open the helper log, or keep the wording as is.
- "Whole" was judged from exact-substring counts in the record plus row text; I did not read Jackson's rows outside those grepped.
- I cannot see Oscar's tool list, so "ListAgents is listed" is unverified by me; the fallback is usable.
