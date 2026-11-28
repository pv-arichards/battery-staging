An in-project reading by a separate AI session. It is not an outside review.

Reader: Sonnet (named by Oscar), read-only, second reader (read 1 kept as HANDOFF-READ-oscar5-r3-read1-FAIL.md). Skills loaded first: research-integrity:research-integrity, claims-verification. Date: 2026-11-21.

## Hashes (shasum -a 256), before and after my whole read (no change)
| File | Before | After | Same |
|---|---|---|---|
| HANDOVER-2026-11-21-oscar5-r3.md (155 lines) | 7cec7f1a05bd54af52077b45d862ac67ffca20c9ee110d10adec9c7331a94263 | 7cec7f1a05bd54af52077b45d862ac67ffca20c9ee110d10adec9c7331a94263 | yes; first 12 7cec7f1a05bd = expected |
| COMPACT-PROMPTS-oscar5-r3.md (22 lines) | 5f757ef0ca9600d835acbbfa6ffc5b2dc5242711284c0c655efc286900c234db | 5f757ef0ca9600d835acbbfa6ffc5b2dc5242711284c0c655efc286900c234db | yes; first 12 5f757ef0ca96 = expected |

## VERDICT: FAIL
Three items fail: (1) a startup file the handoff says to read still points the successor to the do-not-use oscar4-r3 files and carries a "CHALLENGE-RESULTS" hit (items D, G, H); (2) the handoff says RESUME LIST questions "1 and 2" are open when AGENDA lists four unanswered (items A(c), H); (3) the tool name "ListAgents" is still stated as a tool in Oscar's session with no source (item C/F3, unverified). Everything else passes. Fixes are in the table.

## Table
| Item | Result | Line and evidence | Fix |
|---|---|---|---|
| A(a) paths exist, commands as written | PASS | Every absolute path in both targets exists (grep of paths plus ls; the only "MISSING" lines were my regex gluing two paths joined by "and"; each was then checked singly: record, AGENDA, harvest_his_words.py, his-words-all.md all exist). Handoff line 121 git recheck run by me read-only: branch chore/setup-supermatt-10x; 199f636, cfa66ee, 7b8f161; 72 status lines; origin https://github.com/pv-arichards/solemn.git (matches lines 122, 124). harvest not run (ordered). | none |
| A(b) quotes exact, whole or marked partial | PASS | grep -cF in SECRETARY-RECORD.md: "Tango Oscar Golf Alpha." 4; S293 sentence 1; S436 whole paragraph 1; S489 "Just put it on pause ... Finish your foreman root file." whole 1; S303 whole 2; S284 and S285 1 each; S261 1; "Most unclear parts. Accuracy in this case is more important." 1; "Remind me what they are. ..." 1; "Nowhere. We have discussed that." 1 (S501); S492 Part 4 sentence 1; done-when answer 2; "Yes, with the product-manager role added" 1; "Yes, prepare it." 1; "Restart the check" 3. Line 41 now carries the WHOLE S346 answer including "\"Why is it yours\" section ... remove it. instead include ..." (1 hit). "Oscar is the product manager." and "Oscar is not an executor." are marked as single sentences of longer replies (line 14; compact Before line 10 says "first sentence of S481"). | none |
| A(c) role, stopping point, unfinished work, stops, yeses, open questions, one next action | FAIL (minor) | Role 12-14; stopping point 151-152; stops 49-69; yeses 71-72; open questions 88-89; next action 154-155 all present. BUT lines 75, 82 and 152 name RESUME LIST "questions 1 and 2" as the foreman's open ones; AGENDA.md RESUME LIST (heading "RESUME LIST: where we stopped...") lists FOUR unanswered questions (1 approval enough; 2 sender add-ons; 3 three rounds followed; 4 "What does this mean? ... sealed votes?"). | Line 75 and 82: say "its questions 1 to 4" (or "all four; read them in AGENDA"). |
| A(d) nothing only in temp or memory | PASS | All pointers are workspace files; plan files PLAN-HANDOFF-CHANGE-oscar5-r3.md and PLAN-HANDOFF-FIX-oscar4-r3.md and oscar-handoff-r2-evidence.md exist. | none |
| A(e) two skills, line used | PASS | Lines 143-146 re-opened by me: jx-handoff SKILL.md line 38 text matches; handoff SKILL.md line 11 matches; handover.md line 108 matches; supermatt handoff line 14 contains "Carry authorization forward without inventing new permission or asking for an approval already supplied." (grep -c 1). | none |
| A(f) what the successor must guess | FAIL | See G/H: the OSCAR2-STATE passage points to oscar4-r3; RESUME LIST questions 3-4 not named. | see H |
| B R1-1 two first actions, unrunnable command | PASS | Line 92 and 155 "Gate: Step 0 ... First action after the reply: the harvest rebuild."; line 93-95 Step 0, prerequisites "none is the first action", FIRST ACTION; commands expanded with full paths (lines 96, 121); harvest marked as WRITING three named files (line 95). Compact line 7-8 same order. | none |
| B R1-2 post-switch route | PASS | Line 12 and 99: address comes from Jackson/app agent list; line 47 "SENDING IS HELD until a current foreman address is verified"; line 99 "Do not send while verifying this handoff." Compact line 13-14. | none |
| B R1-3 cut quotes | PASS | See A(b). | none |
| B R1-4 floor language | PASS | Line 29 floor S415 plus every applicable skill, plan first, step evidence; line 69; OSCAR2-STATE SUPERSEDED note lines 77-81 (Passage 2 matches). | none |
| B R1-5 current vs parked | PASS | Lines 74-86 (CURRENT, OWED, OPEN, PARKED, OLDER); 0006 failed and held (lines 25, 45, 83); a575f83fefc5 vs e4cd4ab0fa88 (line 24). | none |
| B R1-6 standing controls | PASS | Lines 49-69 (items 15, 18, 19, 21, S111, S159, S261, S293 supersession). | none |
| B R1-7 pickup map and checks | PASS | Compact prompts named (lines 101, 115); process check marked pending (line 123); open pull requests line 125 "none; Battery is not online" with S501 words verified whole. | none |
| B R1-8 skill lines, preplan | PASS with limit | Skill lines verified (A(e)). Preplan gap stated line 147. I opened no helper log, so plan-before-reads order for this round is not proved by me (ⁱⁿᶠ). | Open the helper log, or keep wording as is. |
| B R1-9 partial-proof claims | PASS | Lines 37, 26 cite Golf's rows; line 40 marked "mine"; line 41 grep counts 1 and 1 (I re-ran the first quote: 1 in the record). | none |
| B R2 role S481/S482/S488 | PASS | Line 14; S481, S482, S488, S489 found in the record (1 or 2 hits each). | none |
| B R2 OSCAR2-STATE RC-5 and floor | PASS for RC-5 and floor; see H for a new defect in the same note | SUPERSEDED section exists (OSCAR2-STATE lines 77-81); compact Before (line 11) and After step 2 (line 17) repeat it. | see G/H |
| B R2 link to failed first foreman handoff | PASS | No such pointer in the targets. | none |
| B R2 0006 status | PASS | Lines 25, 45, 83: FAILED and HELD. | none |
| B R2 S467 excerpt to summary | PASS | Line 152 plain summary with pointer. | none |
| B R2 W vs B, origin remote | PASS | Line 124, verified by me. | none |
| B R2 open pull-request status | PASS with limit | Line 125 written as fact (none; not online). I did NOT re-run `gh repo list` (not run: I did not try it; ordered to run only read-only commands I could justify, and the handoff itself says run no `gh pr list`). The claim "listed only pv-arichards/squire" is unverified by me. | Someone with gh access re-runs `gh repo list pv-arichards`. |
| B R2 plan-first for whole redo | PASS with limit | Line 147; log not opened by me (ⁱⁿᶠ). | as B R1-8 |
| B R2 startup order mismatch | PASS | Compact "One shared order" and handoff Next Steps agree. | none |
| C-1 line 41 cut quote | FIXED | Line 41 now quotes the whole S346 answer (whole-answer grep 1). | none |
| C-2 "NOT found in record" for Part 1 and Part 4 | FIXED | Line 14 and line 131 now say record row S492 (whole answers; also in J/FOREMAN-PROTOCOLS.md). Record: "Battery OS forum" at lines 1710 and 1738; Part 4 sentence 1 hit. | none |
| C-3 / F1 stale cut-over wording | FIXED | Line 9: "up to row S501, and the foreman log ... up to its heading 'His replies on Battery online and Golf's counts'". FOREMAN-PROTOCOLS.md has that heading at line 267 and it is the LAST heading (271 lines; no newer "login test" heading now). Record rows S502 to S504 exist after the mark and are read "from that mark on". | none |
| C-4 login-test rule (item 4) | PASS (deliberately not added) | No test or login-test is mentioned in either target; only hit is the general rulebook line 56 on live mock cases (B/AGENTS.md line 79 confirmed). | none |
| C-5 / F3 "ListAgents" tool name | FAIL (ⁱⁿᶠ, minor) | Line 99 and compact line 14 still say "ListAgents (a tool in Oscar's Claude Code session; if it is not in your tool list, use the app's agent list or ask Jackson)". It is not in my tool list; no source in the workspace shows it exists in a Claude session (grep of the workspace finds the word only in handoffs, prompts and Golf's Codex review note). The fallback is given, so a successor is not stuck. | Drop "a tool in Oscar's Claude Code session", or cite where the tool is documented. |
| C-6 / F4 "last handoff" | FIXED | Line 20 "an older handoff, before oscar3 and oscar4-r3"; line 114 same. | none |
| C-7 / F5 role-quote in compact Before | FIXED | Compact line 11 "first sentence of S481". | none |
| C-8 / F6 harvest authority | FIXED | Line 95 cites the rulebook rule "Ready to hand off or compact", criterion (1), with its quoted words; compact line 8 and 20. | none |
| C-9 / A(c) name all RESUME LIST questions | NOT FIXED | See A(c). | see A(c) |
| D leak search | FAIL (one hit outside the allowed line) | Search was case-insensitive over both targets, OSCAR2-STATE-2026-11-20.md, M-QUALIFIED-his-words.md, AGENDA.md, and FOREMAN-PROTOCOLS.md from line 267 on, for "login test", "login-test", "test the new", "switch test", "being tested", "CHALLENGE-RESULTS". Hits: (1) HANDOVER-2026-11-21-oscar5-r3.md line 56 "Subject agents in live mock cases must never be told they are being tested." (allowed rulebook line). (2) OSCAR2-STATE-2026-11-20.md line 84: "...Foreman items 1, 2, 4, 5 and 6 of reasoning/CHALLENGE-RESULTS-foreman.md (9bf71458347d) go into the one change round." Not allowed; the line names the challenge-service result file. No other hits. | Remove or reword the file name in OSCAR2-STATE line 84, or have the foreman rule that the name alone is not a leak. |
| E quotes said to be Jackson's found whole or marked partial | PASS | See A(b). S462/S463 etc. cited by pointer only. | none |
| F paths and commands | PASS | Paths: A(a). Commands expanded; git recheck read-only, run, matches. Harvest expanded (WRITING, named three files; counts line "machine text left out:" present at harvest_his_words.py line 417). Compact After step 4 adds `remote -v` (read-only, run; matches). No `gh pr list` given. | none |
| G one gate, one first action | PASS | Line 92 and 155: "Gate: Step 0 ... First action after the reply: the harvest rebuild." Compact line 7. Step 0 is the gate and the harvest is the single first action; no competing "first". | none |
| G sends held until address checked | PASS | Lines 47, 99; compact 13-14. | none |
| G live message before work | PASS | Line 93; compact 8, 14. | none |
| G cut-over mark | PASS | Line 9 (S501 and the heading); heading exists at FOREMAN-PROTOCOLS.md line 267; S501 at record line 1858. | none |
| G one current file, older copies listed as evidence | FAIL | Handoff line 6-7 and compact line 2-3 are correct. BUT OSCAR2-STATE-2026-11-20.md, a file both startup paths tell the successor to read, says at its line 81 (Passage 3) "SUPERSEDED by W/memory/HANDOVER-2026-11-21-oscar4-r3.md (round-3 handoff) and W/memory/COMPACT-PROMPTS-oscar4-r3.md", and line 83 says the oscar4-r3 handoff and prompts "are held unchanged". Those are the files the oscar5-r3 handoff lists as "do not use". A fresh successor gets two answers to "which file is current". | Append one dated line to OSCAR2-STATE (Writer: Oscar): Passage 3 and the round-3 hold now point to HANDOVER-2026-11-21-oscar5-r3.md and COMPACT-PROMPTS-oscar5-r3.md; oscar4-r3 is evidence only. |
| G open change requests as fact | PASS | Line 125 "Open change requests: none; Battery is not online." with S501 and the rulebook "Current client directions". | none |
| G readiness sentence | PASS | Line 127 exactly "A fresh window resuming under the other login has not yet been proven by a live switch." | none |
| H what a fresh successor would misread | FAIL, 3 points | (1) OSCAR2-STATE line 81 and 83 point to oscar4-r3 (see G). (2) Handoff lines 75, 82, 152: "questions 1 and 2" while AGENDA has four unanswered (see A(c)). (3) Lines 99, compact 14: "ListAgents" asserted as a tool with no source. Also note: line 29 uses the plan filename "PLAN-HANDOFF-FIX-oscar4-r3.md" for the round-3 fix of this handoff and line 117 names PLAN-HANDOFF-CHANGE-oscar5-r3.md for this round; both exist and are labeled, so not a defect. | see rows above |

## Not run / limits
- I did not run the harvest (ordered). I did not run `gh` (see B R2 open pull request). I ran no process check.
- I opened no helper logs; plan-before-reads order for this round is proved by me only as far as the plan files existing (ⁱⁿᶠ).
- "Whole" was judged from the row text printed and exact-substring counts in the record; I did not read Jackson's rows outside those grepped.
