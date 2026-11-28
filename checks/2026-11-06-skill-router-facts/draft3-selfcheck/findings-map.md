# Findings of rounds 1 and 2 and where draft 3 fixes each (built by build_findings_map.py)

Sources: the 18 receipts J/checks/2026-11-06-skill-router-review-r1-*.md and r2-*.md (list_findings.py gives the master list). FIXED = the anchor text is at the line shown. NA = not applicable, with the reason.

| Finding | Severity | What | Status | Where | Note |
|---|---|---|---|---|---|
| r1/A-plan/B1 | blocking | B1. plan.md:81 says "The prototype is not built yet". It is built. | FIXED | plan.md:55 | prototype built and attacked; its limits are facts |
| r1/A-plan/B2 | blocking | B2. Plugin-qualified skill names are treated as established but were never obser | FIXED | plan.md:99 | item u1 records plugin-prefixed, case, alias, hidden forms |
| r1/A-plan/B3 | blocking | B3. plan.md:42 fact 7 says a typed /skill "fired only the typed-command event (U | FIXED | plan.md:46 | the typed event and the skipped before-action check are stated |
| r1/A-plan/B4 | blocking | B4. S3 fails: verification commands were not all run, and the one run for this d | FIXED | commands-run.txt:44 | every command the draft names is run and saved in commands-run.txt; task checks carry the marker |
| r1/A-plan/m1 | minor | m1. plan.md:17 says "the three skills named below" under K. Only two are named w | FIXED | plan.md:15 | skills are named by path where used |
| r1/A-plan/m2 | minor | m2. plan.md:50 fact 15 says the Mac-wide settings hold "a before-tool check on W | FIXED | plan.md:51 | rewritten from the current settings |
| r1/A-plan/m3 | minor | m3. plan.md:52 fact 17 "a repeat call adds a short note" drops the condition. F/ | FIXED | plan.md:48 | condition kept |
| r1/A-plan/m4 | minor | m4. plan.md:167 cites F/battery.md:58 for "a skill hidden from the agent cannot  | FIXED | plan.md:54 | cited to the skills page |
| r1/A-plan/m5 | minor | m5. plan.md:165 cites F/docs.md:43, :49 for "the default for the before-tool che | NA | - | draft 3 states no default time limit for any check, so there is no 600 second cite to correct |
| r1/A-plan/m6 | minor | m6. plan.md:85 "never copied into B/tools (B/AGENTS.md:71, item 8; spike-charter | FIXED | plan.md:92 | the two halves of the old cite are now two cites |
| r1/A-plan/m7 | minor | m7. S6: plan.md:134-135 (M1, M2) name B/tools/skill-map.json and B/tools/skill_r | FIXED | spec.md:19 | planned paths carry their creator |
| r1/A-plan/m8 | minor | m8. Fact 20 (plan.md:55) omits a recording gap: PostToolUseFailure never fired ( | FIXED | plan.md:38 | in the not-established facts and item u9 |
| r1/A-plan/m9 | minor | m9. U9 (plan.md:100) says "offline: saved helper input gives probe-helper's list | FIXED | plan.md:131 | stand-in helpers are written in P and copied into F |
| r1/A-plan/m10 | minor | m10. plan.md:54 fact 19 says check_named_skills.py "adds a note and blocks on fa | FIXED | spec.md:48 | stated both ways |
| r1/A-spec/B1 | blocking | B1. S3/S4: the "run a hook script by hand" command was not run in the facts fold | FIXED | commands-run.txt:29 | run and saved |
| r1/A-spec/B2 | blocking | B2. S3: the test_check_merge.py "exception" form was never run in F, and it FAIL | FIXED | spec.md:47 | parked and red |
| r1/A-spec/B3 | blocking | B3. S4: false fact, "B/docs/ ... untracked ... nothing there is in a commit" (sp | FIXED | spec.md:56 | exact |
| r1/A-spec/M1 | minor | M1. Part A: "`--max-turns` works" is not shown (spec.md:29) | FIXED | spec.md:51 | stated as not shown |
| r1/A-spec/M2 | minor | M2. S4: "A test asserts the 'python3 -I' and 'By hand:' text exist" is stated as | FIXED | spec.md:83 | scoped to that precedent |
| r1/A-spec/M3 | minor | M3. S4: citations of B/AGENTS.md land on headings, not the rule text (spec.md:60 | FIXED | spec.md:116 | every AGENTS.md cite carries heading and line; the script checks it |
| r1/A-spec/M4 | minor | M4. Part A: helpers that get skills by preload are not mentioned in the Facts th | FIXED | plan.md:49 | start-up lists are a fact and the design |
| r1/A-spec/M5 | minor | M5. S4: section 6 line numbers refer to the heading in the plan's own "8-in-a-ro | FIXED | plan.md:278 | the limit's doc line is cited |
| r1/B-plan/1 | blocking | 1. plan.md:62, :148-156 (6b-3, 6b-4, 6b-5, 6b-6, 6b-7, 6b-8): the plan holds sev | FIXED | plan.md:328 | only questions that need the facts are held, each with its reason |
| r1/B-plan/2 | blocking | 2. plan.md:24, :148-156, whole file: the carried approvals in the intent file ar | FIXED | spec.md:41 | carried by reference with the router-relevant lines named |
| r1/B-plan/3 | blocking | 3. plan.md:64, :92, :96-100 (Piece 2 gate lifts on a Skill call; U1 pass test "t | FIXED | spec.md:30 | the gap between his Q1 and Q10 is stated and sourced to R:308 |
| r1/B-plan/4 | minor | 4. plan.md:28, :152 (6b-4 re-ask of the no-fit rule). R:248 records "when no ski | FIXED | spec.md:35 | stated as my reading, marked with the reason |
| r1/B-plan/5 | minor | 5. plan.md:12 and 6a: the plan has Q6's "exempt by matcher" (R:265) but adds an  | FIXED | plan.md:102 | allowed names are a pivot of item u4, not a pick |
| r1/B-plan/6 | minor | 6. plan.md:40, :64, :100, :163 (preload credit). Q8: "Each helper owes its own c | FIXED | spec.md:32 | preload credit replaced by his Anthropic's-way answer |
| r1/B-plan/7 | minor | 7. Unmarked author choices (each is a placeholder to correct; none has an M-numb | FIXED | plan.md:329 | every pick is a labelled tag listed under Questions |
| r1/B-plan/8 | minor | 8. plan.md:66, :97-99 (Piece 3 and U6/U8). R:290 says "each send-back names the  | FIXED | spec.md:120 | kept in Later |
| r1/B-plan/9 | minor | 9. plan.md:55 vs Q13 (R:280 "get the mvp working now first and then add more"; M | FIXED | plan.md:92 | the first build has no reply-end or proof parts |
| r1/B-spec/B1 | blocking | B1. Q4 (out of scope) is dropped.** spec.md has no out-of-scope statement anywhe | FIXED | spec.md:42 | carried |
| r1/B-spec/B2 | blocking | B2. The carried approvals in the intent file are not carried.** I:59-64 says the | FIXED | spec.md:41 | carried |
| r1/B-spec/B3 | blocking | B3. Asks with no test row (checklist rule: each ask gets a failing-first test, o | FIXED | spec.md:90 | a test row for every ask |
| r1/B-spec/B4 | blocking | B4. S5 fail, line 18.** The quote `"When I send a prompt... should signal and tr | FIXED | spec.md:25 | full sentence from R:226, script-checked against the cited line |
| r1/B-spec/M1 | minor | M1. Header and Always bullet add a gate he did not set (line 3, line 93).** "Not | NA | - | draft 3 states no "yes to the plan" gate; the settings files inside P follow from R:291 and R:293 |
| r1/B-spec/M2 | minor | M2. Unmarked author choices, line 28.** The flag set `--permission-mode acceptEd | FIXED | plan.md:95 | the run numbers are marked and asked |
| r1/B-spec/M3 | minor | M3. Unmarked choice, line 43.** "Each practice task works in its own folder copi | FIXED | plan.md:117 | the template is a task with its source F/probe-logging.md:8 |
| r1/B-spec/M4 | minor | M4. Unmarked choice, section 5 ladder steps 1 and 3 (lines 66, 68).** "offline,  | FIXED | spec.md:91 | ladder cited to his order only |
| r1/B-spec/M5 | minor | M5. Test designs chosen by the author but section 5's own rule (line 63, "A test | FIXED | plan.md:329 | marked and listed |
| r1/B-spec/M6 | minor | M6. Q7 row is an observation, not a failing-first test (line 77).** Q7 is answer | FIXED | spec.md:98 | the no-retry row can fail |
| r1/B-spec/M7 | minor | M7. Q8 per-task half has no held row (line 78).** The Ask column of the table is | FIXED | spec.md:111 | held row present |
| r1/B-spec/M8 | minor | M8. Q10 decision not cited in his words (lines 85, 104).** Q10 is decided: a cal | FIXED | spec.md:30 | cited in his words |
| r1/B-spec/M9 | minor | M9. Q15 row leaves out half of the script's job (line 80).** R:283 and I:53: the | NA | - | the reply-end check is Later (R:308) |
| r1/B-spec/M10 | minor | M10. Q9 send-back detail untested (line 79).** R:290: "each send-back names the  | FIXED | spec.md:120 | kept in Later |
| r1/B-spec/M11 | minor | M11. Q13 success check untested (I:69, R:280).** "The first slice works end to e | FIXED | spec.md:109 | checkpoint row present |
| r1/B-spec/M-S7 | minor | M-S7. Unestablished, path root B (line 7).** `pv-arichards` appears in the path  | FIXED | plan.md:29 | answered by him |
| r1/C-plan/C-B1 | blocking | C-B1. The agent can forge, delete or bypass the record of loaded skills; nothing | FIXED | plan.md:108 | deny rules plus log confirmation, tested by real commands |
| r1/C-plan/C-B2 | blocking | C-B2. Skill-name forms are untested; the real required names are mostly plugin-p | FIXED | plan.md:99 | name forms recorded |
| r1/C-plan/C-B3 | blocking | C-B3. A skill that cannot be found, is hidden, or whose call fails can lock the  | FIXED | spec.md:35 | not found is the only no-lock case; the others are locks with a reason |
| r1/C-plan/C-B4 | blocking | C-B4. The "helpers with nothing to call" problem is much larger than the plan sa | FIXED | spec.md:33 | his answer; item u7 tests it |
| r1/C-plan/C-B5 | blocking | C-B5. The "tell" never reaches helpers, and the record's own design for that was | FIXED | plan.md:105 | the start-up note reaching the helper is part of item u7 |
| r1/C-plan/C-B6 | blocking | C-B6. Only two of the router's scripts get a crash/timeout/bad-output test; a fa | FIXED | plan.md:101 | every script role is crash-tested |
| r1/C-plan/C-B7 | blocking | C-B7. U3 and U9 pass tests cannot be observed under the run form the plan uses.* | FIXED | plan.md:102 | auto-mode hand-back run with his yes |
| r1/C-plan/C-M1 | minor | C-M1. Required set: where the gate learns what to require is not designed.** pla | FIXED | spec.md:36 | stated |
| r1/C-plan/C-M2 | minor | C-M2. Parallel calls: U4 tests the record, not the gate's decision (prototype we | FIXED | plan.md:103 | parallel item |
| r1/C-plan/C-M3 | minor | C-M3. Reply-end "never let it through" is a finite number (R:290).** plan.md:97  | NA | - | the reply-end send-back limit is Later (spec section 7) |
| r1/C-plan/C-M4 | minor | C-M4. Shared send-back limit with his existing Stop checks is deferred to the ap | FIXED | plan.md:278 | the shared limit is stated for his existing check |
| r1/C-plan/C-M5 | minor | C-M5. Matcher fallback breaks fail-closed (plan.md:94, PIVOT).** If the lookahea | FIXED | plan.md:102 | never a matcher that lists only some tools |
| r1/C-plan/C-M6 | minor | C-M6. Pre-tool gaps that no hook can close are not listed (F/earlier-work.md:239 | FIXED | plan.md:266 | the things no check can see go into the results |
| r1/C-plan/C-M7 | minor | C-M7. Cost and time cover only the Sonnet checker (plan.md:99, :173).** Not meas | FIXED | plan.md:109 | cost item |
| r1/C-plan/C-M8 | minor | C-M8. U1a may never see a refusal.** plan.md:92: with the tell on, the agent may | FIXED | plan.md:100 | note off and on |
| r1/C-plan/C-M9 | minor | C-M9. Typed /skill details (prototype weakness 5; guarded by U1b, plan.md:92, :1 | FIXED | plan.md:106 | typed forms |
| r1/C-plan/C-M10 | minor | C-M10. The Sonnet checker's own tool calls and the full hook set are never run t | FIXED | plan.md:79 | everything together in the practice folder |
| r1/C-plan/C-M11 | minor | C-M11. Smaller prototype items with no home.** Weakness 2 is covered (U4 offline | FIXED | plan.md:55 | the prototype limits are carried as facts and items |
| r1/C-plan/C-M12 | minor | C-M12. Stale docs after install.** plan.md:172 records run confirmation once, on | FIXED | plan.md:60 | version recorded and the judge re-run after install |
| r1/D-plan/D-B1 | blocking | D-B1. Plain words: many unexplained technical words, and the plan claims the opp | FIXED | plan.md:18 | a Words list in each file and a script check that every technical term is in it |
| r1/D-plan/D-B2 | blocking | D-B2. Section 6 questions break the question rules and his "non tech lang only" | FIXED | plan.md:310 | multiple choice, sourced, asked one at a time |
| r1/D-plan/D-B3 | blocking | D-B3. A stated fact is now false: "The prototype is not built yet" | FIXED | plan.md:55 | stated |
| r1/D-plan/D-B4 | blocking | D-B4. Red team and by-script citation/quote checks not run before review | FIXED | plan.md:3 | red-team.md plus the script checks S1 to S12 |
| r1/D-plan/D-B5 | blocking | D-B5. Commands named in the plan were not run first; output not kept | FIXED | commands-run.txt:261 | every command form dry-run on stand-ins |
| r1/D-plan/D-B6 | blocking | D-B6. "Only files under P" is false for Piece 0 | FIXED | plan.md:94 | the folders written are named |
| r1/D-plan/D-B7 | blocking | D-B7. Helpers started inside the tests have no model or effort named | FIXED | plan.md:118 | model and effort named for every owner |
| r1/D-plan/D-B8 | blocking | D-B8. Fail closed: a task can pass with "NOT ESTABLISHED", and no stop-and-tell  | FIXED | plan.md:91 | NOT ESTABLISHED never counts as PROCEED; a task that cannot be checked stops |
| r1/D-plan/D-m1 | minor | D-m1. S1: roadmap rows and checkpoints carry no owner | FIXED | plan.md:63 | roadmap has owners |
| r1/D-plan/D-m2 | minor | D-m2. S2: an input exists only in a temp folder, and tasks use a script before i | FIXED | s1_s12_check.py:64 | the script checks inputs against the Needs chain |
| r1/D-plan/D-m3 | minor | D-m3. High-risk order: a gate lock-out is found after other tasks may already us | FIXED | plan.md:235 | lock-out runs first |
| r1/D-plan/D-m4 | minor | D-m4. Tests do not all name the decision they trace to | FIXED | plan.md:97 | every item names its source |
| r1/D-plan/D-m5 | minor | D-m5. Plan only to the next decision: Piece 0 is splittable, and later rows are  | FIXED | plan.md:62 | only Piece 0 is in full |
| r1/D-plan/D-m6 | minor | D-m6. Waste: repeated text | NA | - | the Words list is repeated on purpose: round 2 found the plan could not be read alone |
| r1/D-plan/D-m7 | minor | D-m7. Citations point at rule headings, not the rule text | FIXED | spec.md:116 | heading and line |
| r1/D-plan/D-m8 | minor | D-m8. Orchestrator does a small task and helpers are not told the git/settings r | FIXED | plan.md:93 | stated |
| r1/DE-spec/B1 | blocking | B1. spec.md:26 says the by-hand command "ran at :70-79" of F/battery.md. It did  | FIXED | commands-run.txt:29 | run |
| r1/DE-spec/B2 | blocking | B2. spec.md:25 states commands as run that were not run. | FIXED | spec.md:47 | only run commands listed |
| r1/DE-spec/B3 | blocking | B3. spec.md:63 says "Each ask gets one test written first", but Q2 and the map-m | FIXED | spec.md:90 | rows for every ask |
| r1/DE-spec/B4 | blocking | B4. Plain words rule (AGENTS.md:29-31) broken: many technical terms with no mean | FIXED | spec.md:15 | Words list and script check |
| r1/DE-spec/M1 | minor | M1. spec.md:37 "B/docs/ ... untracked in git (F/battery.md:136)" is wrong and th | FIXED | spec.md:56 | exact |
| r1/DE-spec/M2 | minor | M2. spec.md:36 cites F/battery.md:8 for "folders `copilot`, `merge` exist"; that | NA | - | draft 3 no longer names the fixtures folder names |
| r1/DE-spec/M3 | minor | M3. spec.md:29 "`--max-turns` works". | FIXED | spec.md:51 | stated |
| r1/DE-spec/M4 | minor | M4. spec.md:25-26 and :58 call check_named_skills.py a "hook script". | FIXED | spec.md:48 | stated |
| r1/DE-spec/M5 | minor | M5. spec.md:58 generalizes one script's behavior into a rule: "A hook script tha | FIXED | spec.md:85 | scoped and sourced |
| r1/DE-spec/M6 | minor | M6. Code style area is thin against the skill (SKILL.md:73 "naming conventions,  | FIXED | spec.md:64 | real sample plus rules |
| r1/DE-spec/M7 | minor | M7. Testing strategy area (spec.md:62-85) names no framework and no coverage rul | FIXED | spec.md:91 | framework named |
| r1/DE-spec/M8 | minor | M8. Project structure (spec.md:33-45) omits two places the work needs. | FIXED | spec.md:62 | wiring places named |
| r1/DE-spec/M9 | minor | M9. spec.md:96 "Ask first: Any settings change" has no scope, while practice wor | FIXED | spec.md:115 | scoped |
| r1/DE-spec/M10 | minor | M10. spec.md:93 "Keep all practice work inside P" conflicts with spec.md:42 (cop | FIXED | plan.md:16 | copy rule stated |
| r1/DE-spec/M11 | minor | M11. Boundaries leave out Battery rules that apply to this work (area E asks for | FIXED | spec.md:114 | boundaries complete |
| r1/DE-spec/M12 | minor | M12. Citations point at AGENTS.md heading lines, not the rule text (all valid he | FIXED | spec.md:116 | heading and line |
| r1/DE-spec/M13 | minor | M13. Test row "No retry limit / many refusals in a row; record what the agent do | FIXED | spec.md:98 | can fail |
| r1/DE-spec/M14 | minor | M14. Test row Q9 (spec.md:79) needs the 8-in-a-row limit raised, but spec does n | NA | - | the raised send-back limit is Later |
| r1/DE-spec/M15 | minor | M15. Names: `B/tools/skill-map.json` (spec.md:39) uses a hyphen; the one JSON pr | FIXED | spec.md:58 | the map path is his answer |
| r1/DE-spec/M16 | minor | M16. spec.md:68 and :81 cite "plan Piece 6"; plan.md:71-73 splits it into 6a, 6b | NA | - | the cited plan pieces were rewritten; the spec now cites plan items by name |
| r1/F-plan/B1 | blocking | B1. The charter has no success-criteria field and no overall decision rule | FIXED | plan.md:90 | charter has success criteria and an ending |
| r1/F-plan/B2 | blocking | B2. Tasks 0.4 and 0.6 (and 0.3) touch far more than 5 files; the file counts in  | FIXED | plan.md:116 | at most five files per task, checked by script |
| r1/F-plan/B3 | blocking | B3. The only judge of every live result, spike_check.py, is never tested to PASS | FIXED | plan.md:147 | the judge is tested to PASS and FAIL with fixed exit codes |
| r1/F-plan/B4 | blocking | B4. Task 0.3 has an acceptance condition with no verification command, and its b | FIXED | plan.md:143 | every task has one runnable check |
| r1/F-plan/B5 | blocking | B5. The 0.10 verification cannot tell a failing receipt from a passing one | FIXED | plan.md:269 | receipt check needs both lines |
| r1/F-plan/B6 | blocking | B6. Tasks 0.5 to 0.8 are not "written in full": missing descriptions and missing | FIXED | plan.md:235 | one task per item |
| r1/F-plan/1 | minor | 1. plan.md:109 (0.1) labels the size "S" but lists 4 files; the skill's table ma | FIXED | plan.md:116 | sizes from file counts |
| r1/F-plan/2 | minor | 2. plan.md:109 (0.1) says the grep "prints 9 ... that output was not saved in F" | FIXED | commands-run.txt:107 | outputs saved |
| r1/F-plan/3 | minor | 3. plan.md:111, :113 (0.2/0.3): `python3 -I` removes the script's own folder fro | FIXED | spec.md:86 | stated |
| r1/F-plan/4 | minor | 4. plan.md:120 vs :118 and :124. 0.6 says "tasks 0.4 to 0.7 each use their own f | NA | - | draft 3 makes no side-by-side claim |
| r1/F-plan/5 | minor | 5. plan.md:106 says "Order puts the riskiest first after setup" but: setup (0.1  | FIXED | plan.md:235 | order by risk |
| r1/F-plan/6 | minor | 6. plan.md:114 and :129. Checkpoint 0-a is "(me)", not with Jackson, and has no  | FIXED | plan.md:74 | checkpoints with Jackson between pieces |
| r1/F-plan/7 | minor | 7. plan.md:60 vs :132, :146. Piece 0 "waits on his yes on this plan", but sectio | FIXED | plan.md:328 | only real questions |
| r1/F-plan/8 | minor | 8. plan.md:69 Piece 5 waits on "final skill list", but no question in 6b asks fo | FIXED | plan.md:270 | the skill list is a task with his review |
| r1/F-plan/9 | minor | 9. plan.md:126 (0.9): `spike_check.py` printing "one line per item" proves nothi | FIXED | plan.md:266 | checked by a command |
| r1/F-plan/10 | minor | 10. The plan states no task-list target (skill SKILL.md:161-164: default `tasks/ | FIXED | plan.md:3 | stated |
| r1/F-plan/11 | minor | 11. Sizing rules in the skill: more than ~2 hours of agent work per task, "and"  | FIXED | plan.md:91 | no time estimates; no "and" in titles (script check S8) |
| r1/G-proto/G-1 | blocking | G-1 (blocking) An empty or missing `--required` allows every call | FIXED | plan.md:110 | test first |
| r1/G-proto/G-2 | blocking | G-2 (blocking) A helper event with no `agent_id` is treated as the main thread | FIXED | plan.md:110 | test first with the main-chat control |
| r1/G-proto/G-3 | blocking | G-3 (blocking, plan gap) The record is a plain file; one appended line unlocks t | FIXED | plan.md:107 | forged rows refused by log confirmation |
| r1/G-proto/G-4 | minor | G-4 (minor) Failed or mismatched Skill loads are credited (recorder trusts `tool | FIXED | plan.md:107 | failed call not credited |
| r1/G-proto/G-5 | minor | G-5 (minor) Credit comes from the helper FILE, not from what the helper received | FIXED | spec.md:32 | credit comes from the helper's own log |
| r1/G-proto/G-6 | minor | G-6 (minor) A killed, timed-out or undeployed gate allows the call | FIXED | plan.md:101 | killed, missing file, missing script |
| r1/G-proto/G-7 | minor | G-7 (minor) A wiring error refuses the always-allowed tools too | FIXED | plan.md:102 | wiring failure effect recorded |
| r1/G-proto/G-8 | minor | G-8 (minor) Cases where a legitimate, loaded skill is still refused | FIXED | plan.md:99 | name forms |
| r2/A-plan/B1 | blocking | B1. Fact 15, section 5 and H7 describe checks that no longer exist (plan.md:40,  | FIXED | plan.md:51 | rewritten from the current settings read |
| r2/A-plan/B2 | blocking | B2. H3 is already answered by Jackson but the plan still holds it open and has n | FIXED | spec.md:33 | his answer |
| r2/A-plan/B3 | blocking | B3. Q1 and section 4 say Piece 0 writes only under P, E and one receipt. That is | FIXED | plan.md:94 | session-log folders stated |
| r2/A-plan/B4 | blocking | B4. The U3 pass test cannot pass for three of its own variants, and contradicts  | FIXED | plan.md:101 | split into groups the docs say block and pass |
| r2/A-plan/B5 | blocking | B5. Undefined and stale citations (S4, S6): `G/`, `M:` and `B/AGENTS.md:103` (pl | FIXED | plan.md:8 | no G or M roots; AGENTS.md cites carry heading and line |
| r2/A-plan/m1 | minor | m1. "Exit 2 ... holds in every permission mode" is over-stated (plan.md:32, :170 | FIXED | plan.md:44 | stated |
| r2/A-plan/m2 | minor | m2. Fact 14 turns an inferred line into a fact (plan.md:39). F/unlock-research/a | FIXED | plan.md:60 | not claimed unchanged |
| r2/A-plan/m3 | minor | m3. plan.md:138 "shell-text matching is best effort (F/unlock-research/anthropic | FIXED | plan.md:50 | stated |
| r2/A-plan/m4 | minor | m4. Fact 18's cite for "a hidden skill cannot be called by the agent" is a resea | FIXED | plan.md:54 | primary cite |
| r2/A-plan/m5 | minor | m5. Fact 3 says the session log holds "a row for each agent-made Skill call" (pl | FIXED | plan.md:39 | no claim of a row for every call |
| r2/A-plan/m6 | minor | m6. U8 pass test lets NOT ESTABLISHED count as a pass: "each is recorded right o | FIXED | plan.md:91 | NOT ESTABLISHED never counts as PROCEED |
| r2/A-plan/m7 | minor | m7. Task inputs are not all produced by a listed dependency (S2/S3). Task 0.8 re | FIXED | s1_s12_check.py:64 | script checks the Needs chain |
| r2/A-plan/m8 | minor | m8. S3 pass/fail commands that are not one mechanical command or whose form was  | FIXED | commands-run.txt:261 | one command per check; forms dry-run |
| r2/A-plan/m9 | minor | m9. U11 and fact 18 assume the 7 real skills can be called in a practice run, wh | FIXED | plan.md:99 | callable-in-project-only-run is recorded |
| r2/A-plan/m10 | minor | m10. plan.md:72 cites B/AGENTS.md:55 for "no git write, no settings change, noth | FIXED | plan.md:93 | cited for git only |
| r2/A-plan/m11 | minor | m11. P is in /private/tmp (plan.md:12, :74) and H6-C offers /private/tmp for the | FIXED | plan.md:16 | his answer, copies into F |
| r2/A-plan/m12 | minor | m12. plan.md:66 cites the research-spike skill at `:32-35, :58` for "proceed, pi | FIXED | plan.md:26 | range corrected |
| r2/A-spec/B1 | blocking | B1. S4: spec.md:102 cites the wrong line of B/AGENTS.md for the rubrix rule (dri | FIXED | spec.md:116 | heading and line |
| r2/A-spec/B2 | blocking | B2. S4: spec.md:78 cites the wrong line of ~/.claude/CLAUDE.md (drift after the  | FIXED | spec.md:87 | cite corrected |
| r2/A-spec/B3 | blocking | B3. Dropped decision (overlap with Part B): spec.md carries nothing of his new a | FIXED | spec.md:33 | added |
| r2/A-spec/M1 | minor | M1. Part A: spec.md:28 states "the file on disk still changes" as fact; its sour | NA | - | the spec no longer claims the file on disk stays changed |
| r2/A-spec/M2 | minor | M2. S4: spec.md:77 cite lands on half of the claim | FIXED | spec.md:88 | cite F/battery.md:47-48 |
| r2/A-spec/M3 | minor | M3. S4: spec.md:42 flag cites | FIXED | spec.md:51 | flag cites corrected |
| r2/A-spec/M4 | minor | M4. S3: spec.md:42 live form with the added flags was never run | FIXED | spec.md:51 | stated |
| r2/A-spec/M5 | minor | M5. S6: path patterns and planned paths | FIXED | spec.md:62 | path pattern and creators |
| r2/A-spec/M6 | minor | M6. Part A: spec.md:46 "so an edit is live in every chat at once" is uncited | FIXED | spec.md:55 | cited, link case left to a practice item |
| r2/A-spec/M7 | minor | M7. Part A: spec.md:41 grep pattern is weaker than the check it stands for | FIXED | spec.md:49 | replacement pattern and the caveat |
| r2/A-spec/M8 | minor | M8. S4: spec.md:101 "permission deny rules" as Anthropic's advice has no cite | FIXED | spec.md:31 | cited |
| r2/A-spec/M9 | minor | M9. Part A: spec.md:16 definition of the block setting is wider than the docs | FIXED | spec.md:18 | definition narrowed |
| r2/A-spec/M10 | minor | M10. Boundaries drift (overlap with Part D): spec.md:100 omits AGENTS.md rules a | FIXED | spec.md:114 | new AGENTS.md rules added |
| r2/A-spec/M11 | minor | M11. Facts folder stale or incomplete on the helpers and on B/tools, which Piece | FIXED | plan.md:52 | maxTurns, permissionMode and watcher facts added |
| r2/A-spec/M12 | minor | M12. Part A: spec.md:32 "none is hidden from the agent" covers only the hide fla | FIXED | plan.md:99 | how the always-use names show in the skill list |
| r2/A-spec/M13 | minor | M13. Part A: spec.md:15, :27, :89 list four session-start sources; the docs list | FIXED | plan.md:104 | fork included |
| r2/A-spec/M14 | minor | M14. Part A: spec.md:26 and :84 "helper reports" are broader than the doc | FIXED | plan.md:46 | narrowed |
| r2/A-spec/M15 | minor | M15. Part A: spec.md:42 "ran 3 times at N = 6, all exit 0" says nothing about th | FIXED | spec.md:51 | added |
| r2/B-plan/B1 | blocking | B1. H3 and the pre-mortem row re-ask a question he already answered, and option  | FIXED | spec.md:33 | his answer |
| r2/B-plan/B2 | blocking | B2. H7 and section 5 treat his rubrix checks as live; he approved removing them  | FIXED | plan.md:51 | rewritten |
| r2/B-plan/B3 | blocking | B3. Wrong rule cited for "rubrix is retired".** | FIXED | spec.md:116 | corrected |
| r2/B-plan/B4 | blocking | B4. His one no-block exception is widened without marking it (mine) or asking.** | FIXED | spec.md:35 | no widening of his one exception |
| r2/B-plan/B5 | blocking | B5. The practice folder sits in a temporary folder; his new workspace rule and A | FIXED | plan.md:16 | his answer cited; copies into F |
| r2/B-plan/B6 | blocking | B6. Questions he can answer now are held until Checkpoint A, against "ask more q | FIXED | plan.md:328 | each held question names the fact it waits on |
| r2/B-plan/M1 | minor | M1. Case of a quoted answer.** plan.md:178 writes Q11 `"every turn"`; his answer | NA | - | every quote of his is script-checked against the cited line (S5), case included |
| r2/B-plan/M2 | minor | M2. Mac user name in a tracked-style file.** plan.md:6, 9, 11, 120, 122 hold the | FIXED | plan.md:29 | answered by him |
| r2/B-plan/M3 | minor | M3. Tracker codes in a message to him, and two numbering clashes.** Section 7 qu | FIXED | plan.md:310 | questions are named, not coded |
| r2/B-plan/M4 | minor | M4. Note-taker lines presented as his wants.** plan.md:81 says "since he wanted  | NA | - | no note-taker line is presented as his words in draft 3; S5 checks each quote against its line |
| r2/B-plan/M5 | minor | M5. Unmarked picks.** Numbers and choices not marked (mine) nor in Q1's list: "2 | FIXED | plan.md:329 | every pick labelled and listed |
| r2/B-plan/M6 | minor | M6. Test items with no trace to his ask and not labelled (mine).** U5 (sources P | FIXED | plan.md:97 | every item has a source column |
| r2/B-plan/M7 | minor | M7. Pros, cons and "fix" lines are unsourced opinion.** H1-H9 option lines (for  | FIXED | plan.md:311 | stated |
| r2/B-plan/M8 | minor | M8. "Never let it through" is not in plan.md.** The send-back answer (R:290) and | FIXED | plan.md:31 | added |
| r2/B-plan/M9 | minor | M9. H2 option B drops his Q8 for 7 helpers.** plan.md:182 offers "none for the o | NA | - | the old question on helper lists is gone; his answer is "A list per helper" (R:341) |
| r2/B-spec/B1 | blocking | B1. His add-on-helper answer (R:315 "Both") is missing from the spec; the plan a | FIXED | spec.md:33 | added |
| r2/B-spec/B2 | blocking | B2. Q2 "he is told which skill was picked" has no recipient and no channel.** sp | FIXED | spec.md:29 | channel is item u13 |
| r2/B-spec/B3 | blocking | B3. The carried approvals are only partly carried, and two deferrals are unmarke | FIXED | spec.md:41 | R:59, R:60, R:61, R:70 added |
| r2/B-spec/B4 | blocking | B4. S7 fails on Squire's own private-word list, and the clash with AGENTS.md:67  | FIXED | plan.md:29 | answered |
| r2/B-spec/B5 | blocking | B5. Line 3 says every "(mine)" pick is listed in plan.md Q1 or H9; at least five | FIXED | plan.md:329 | listed |
| r2/B-spec/B6 | blocking | B6. The record the spec cites lives only in a home-folder plan file, which his n | FIXED | spec.md:10 | his answer cited |
| r2/B-spec/m1 | minor | m1. Typed /skill rule in the first build is the author's, unmarked, and weaker t | FIXED | spec.md:30 | sourced |
| r2/B-spec/m2 | minor | m2. Q11 row tests two of its five cases.** spec.md:84. R:278: `Typed prompts plu | FIXED | spec.md:94 | all five kinds named |
| r2/B-spec/m3 | minor | m3. "Never stops the agent reaching him" is not in the spec.** spec.md:31, :88,  | FIXED | spec.md:35 | stated and tested |
| r2/B-spec/m4 | minor | m4. R:54 "flag it fail closed" is reduced to "flagged".** spec.md:26, :85. R:54  | FIXED | spec.md:95 | added |
| r2/B-spec/m5 | minor | m5. R:89 asks the map to flag the no-prep plan request; row 95 tests only refusa | FIXED | spec.md:108 | added |
| r2/B-spec/m6 | minor | m6. R:290's send-back detail is not recorded in Later.** spec.md:106. R:290: `ea | FIXED | spec.md:120 | kept in Later |
| r2/B-spec/m7 | minor | m7. Stale cite: AGENTS.md:103.** spec.md:102 (and plan.md:129, :199). AGENTS.md: | FIXED | spec.md:116 | corrected |
| r2/B-spec/m8 | minor | m8. The "Small pieces" rule (AGENTS.md:101-103, 2026-11-06) is not in section 4. | FIXED | spec.md:84 | added |
| r2/B-spec/m9 | minor | m9. "Write a plan" job's skills are ambiguous.** spec.md:32. The colon after `th | FIXED | spec.md:34 | clear |
| r2/B-spec/m10 | minor | m10. "No skill fits cannot happen" is the author's inference, unmarked, and the  | FIXED | spec.md:35 | marked with its reason |
| r2/B-spec/m11 | minor | m11. Round-1 M-S7 stays open: is `pv-arichards` a work name.** spec.md:7 and eve | FIXED | plan.md:29 | answered |
| r2/C-plan/B1 | blocking | B1. His answer on add-on helpers ("Both") is not in the plan; the plan still ask | FIXED | spec.md:33 | added |
| r2/C-plan/B2 | blocking | B2. No test in Piece 0 for the "Both" behaviour or for the helper types that mat | FIXED | plan.md:105 | built-in, empty type, fork, workflow helper, replacement named |
| r2/C-plan/B3 | blocking | B3. The plan still leans on his removed rubrix hooks: stale facts, a stale table | FIXED | plan.md:51 | rewritten |
| r2/C-plan/B4 | blocking | B4. Log confirmation (the second half of tamper "Both") is designed and tested o | FIXED | plan.md:107 | the helper's own log file is read |
| r2/C-plan/B5 | blocking | B5. Only the before-action and prompt-time scripts get a failure test; a crashed | FIXED | plan.md:101 | group (c) for the scripts that cannot refuse |
| r2/C-plan/B6 | blocking | B6. "Skill cannot be found" and "map miss" are the one no-lock case he asked for | FIXED | plan.md:110 | both cases on one prompt |
| r2/C-plan/M1 | minor | M1. Tamper cases are all single-step; a two-step write-then-run bypasses both ha | FIXED | plan.md:114 | two-step, variable, other tools |
| r2/C-plan/M2 | minor | M2. U8's pass test accepts NOT ESTABLISHED, which the overall rule forbids.** pl | FIXED | plan.md:106 | strict shape only |
| r2/C-plan/M3 | minor | M3. Name forms: no aliased name, and no many-names pass test.** plan.md:78 (U1), | FIXED | plan.md:99 | alias added; the several-names case is in task 0.14 |
| r2/C-plan/M4 | minor | M4. "About 60 runs" is wrong by its own task lines.** plan.md:73 vs :107 (card u | FIXED | plan.md:91 | no run counts or times |
| r2/C-plan/M5 | minor | M5. Log-confirmation cost on a long session is untested.** plan.md:86 (U9), :88  | FIXED | plan.md:107 | very large log |
| r2/C-plan/M6 | minor | M6. Turns he did not type have no row in the pre-mortem.** Checklist C case "tur | FIXED | plan.md:303 | pre-mortem row |
| r2/C-plan/M7 | minor | M7. Variants of G-1 and G-2 and the sibling-calls case are narrower than the att | FIXED | plan.md:151 | variants added |
| r2/C-plan/M8 | minor | M8. Tamper gaps have no question to him.** plan.md:138 and :87 say deny rules "g | FIXED | plan.md:328 | gaps question |
| r2/C-plan/M9 | minor | M9. Notebook key is stated two ways.** plan.md:149 ("notebook keyed by session a | FIXED | spec.md:36 | key stated |
| r2/D-plan/R2-B1 | blocking | R2-B1. Stale facts: his Mac-wide checks were changed after the draft was written | FIXED | plan.md:51 | rewritten |
| r2/D-plan/R2-B2 | blocking | R2-B2. Wrong line cites for the rubrix rule | FIXED | spec.md:116 | corrected |
| r2/D-plan/R2-B3 | blocking | R2-B3. Two questions his words already answer are still asked or marked open (B/ | FIXED | spec.md:33 | added |
| r2/D-plan/R2-B4 | blocking | R2-B4. Question rules still broken: not one per message, no suggested default, a | FIXED | plan.md:311 | the departure is stated openly with his words; no private memory is cited |
| r2/D-plan/R2-B5 | blocking | R2-B5. Plain words: many technical words are used with no meaning given (his rul | FIXED | plan.md:18 | Words list in each file and a script check |
| r2/D-plan/R2-B6 | blocking | R2-B6. S2: tasks read outputs of tasks that are not in their "Needs" chain | FIXED | s1_s12_check.py:64 | script enforces Needs |
| r2/D-plan/R2-B7 | blocking | R2-B7. Tests do not all name a source that is his ask, and reviewer or author id | FIXED | plan.md:97 | every item names a source; picks are labelled |
| r2/D-plan/R2-B8 | blocking | R2-B8. New rule "Small pieces, never the whole thing at once" (B/AGENTS.md:101-1 | FIXED | plan.md:116 | one task per file or item; function size check |
| r2/D-plan/R2-B9 | blocking | R2-B9. The record of his answers lives in a home-folder plan file (B/AGENTS.md:9 | FIXED | plan.md:12 | his answer cited |
| r2/D-plan/R2-m1 | minor | R2-m1. Fail first not shown for tasks 0.3 and 0.4 | FIXED | plan.md:93 | fail-first proven for the right reason |
| r2/D-plan/R2-m2 | minor | R2-m2. S3: four command forms were not dry-run against stand-ins | FIXED | commands-run.txt:261 | forms dry-run |
| r2/D-plan/R2-m3 | minor | R2-m3. Checkpoint 0-a done by "me" | FIXED | plan.md:163 | done by a Haiku helper |
| r2/D-plan/R2-m4 | minor | R2-m4. P under /private/tmp holds eight hours of work until task 0.14 | FIXED | plan.md:16 | copied per task |
| r2/D-plan/R2-m5 | minor | R2-m5. Fail-closed rule's "tell Jackson" part not tested for a broken check | FIXED | plan.md:101 | reason requirement tested |
| r2/D-plan/R2-m6 | minor | R2-m6. Q1 bundles about a dozen of my picks into one yes | FIXED | plan.md:95 | one question for the numbers |
| r2/D-plan/R2-m7 | minor | R2-m7. Waste: the router is built three times | FIXED | plan.md:92 | no router script in Piece 0 |
| r2/D-plan/R2-m8 | minor | R2-m8. Scripts' standard not stated for practice code | FIXED | plan.md:93 | stated |
| r2/D-plan/R2-m9 | minor | R2-m9. Red-team service used without his yes is not mentioned anywhere in the pl | FIXED | plan.md:3 | no outside service in draft 3; draft 2's use is reported to him in the return note |
| r2/DE-spec/B1 | blocking | B1. The record that every citation points to lives only in a home-folder plan fi | FIXED | spec.md:10 | cited |
| r2/DE-spec/B2 | blocking | B2. His add-on helper answer ("Both", R:315) is missing from the spec: no requir | FIXED | spec.md:33 | added |
| r2/DE-spec/B3 | blocking | B3. spec.md:102 cites the wrong line of AGENTS.md for the rubrix rule. | FIXED | spec.md:116 | corrected |
| r2/DE-spec/B4 | blocking | B4. Plain words rule broken: technical terms with no meaning in the same sentenc | FIXED | spec.md:15 | Words list and script check |
| r2/DE-spec/B5 | blocking | B5. Two things he asked for have no test that fails when they are missing. | FIXED | spec.md:94 | /loop and other-session kinds; map text search row |
| r2/DE-spec/B6 | blocking | B6. No test or rule that a router failure still lets the always-allowed tools th | FIXED | spec.md:35 | stated and tested |
| r2/DE-spec/B7 | blocking | B7. AGENTS.md "Small pieces" rule (end of file) is absent from Code style and Bo | FIXED | spec.md:84 | added |
| r2/DE-spec/B8 | blocking | B8. The tamper lock is planned his way only; Anthropic's route for a hard deny i | FIXED | spec.md:31 | planned Anthropic's way, approved by him |
| r2/DE-spec/B9 | blocking | B9. The spec says the settings files inside the practice folder are "covered by  | FIXED | spec.md:115 | his answers cited |
| r2/DE-spec/m1 | minor | m1. spec.md:78 cites `/Users/andre.richardson/.claude/CLAUDE.md:40` for "verb pl | FIXED | spec.md:87 | corrected |
| r2/DE-spec/m2 | minor | m2. spec.md:28 states "the file on disk still changes" as fact. | NA | - | the claim was removed; deny rules replace the file-change guard |
| r2/DE-spec/m3 | minor | m3. spec.md:32 "'no skill fits' cannot happen in the first build" is the author' | FIXED | spec.md:35 | marked |
| r2/DE-spec/m4 | minor | m4. spec.md:92-93 tests are sourced to the prototype attack (G-1, G-2, G-3), not | FIXED | spec.md:105 | every test row has a source |
| r2/DE-spec/m5 | minor | m5. spec.md:90 treats a typed /skill as counted once the session log shows it; h | FIXED | spec.md:30 | sourced |
| r2/DE-spec/m6 | minor | m6. How he is told (map miss, missing skill) is not specified. | FIXED | spec.md:29 | item u13 |
| r2/DE-spec/m7 | minor | m7. E, objective: no stated success criteria for the first build in the spec. | FIXED | spec.md:123 | added |
| r2/DE-spec/m8 | minor | m8. E, commands: no command to run the new router tests, and the project's own p | FIXED | spec.md:47 | stated |
| r2/DE-spec/m9 | minor | m9. E, project structure: new folders have no stated purpose. | FIXED | spec.md:60 | folder purposes stated |
| r2/DE-spec/m10 | minor | m10. spec.md:42 omits that `--max-turns` is not in `claude --help`. | FIXED | spec.md:51 | stated |
| r2/DE-spec/m11 | minor | m11. spec.md:28 has a stray space before the semicolon ("settings files ;"). | NA | - | the line was rewritten |
| r2/DE-spec/m12 | minor | m12. Stale neighbours (outside this file, noted so they are not missed). | FIXED | plan.md:51 | rewritten |
| r2/F-plan/B1 | blocking | B1. Facts, section 5, H7, Piece 8 and Piece 10 describe his settings as they wer | FIXED | plan.md:51 | rewritten |
| r2/F-plan/B2 | blocking | B2. H3 asks again a question his later answer settled, and no task builds what h | FIXED | spec.md:33 | added |
| r2/F-plan/B3 | blocking | B3. Piece 4 is scheduled before the decisions that decide what it builds | FIXED | plan.md:71 | the two decisions it waited on are answered (R:340, R:342) |
| r2/F-plan/B4 | blocking | B4. Tasks bundle several problems and files; the new "Small pieces" rule and the | FIXED | plan.md:116 | one task per file or item |
| r2/F-plan/B5 | blocking | B5. Numbers offered to him carry no source, and two are wrong | FIXED | plan.md:91 | no unsourced numbers; script check S11 |
| r2/F-plan/B6 | blocking | B6. The "test file unchanged" guard cannot fail | FIXED | plan.md:153 | fingerprints by a different owner |
| r2/F-plan/B7 | blocking | B7. The judge's command line is never specified, and the judge is not tested per | FIXED | plan.md:147 | interface and exit codes in the tests; one good and one bad sample per item |
| r2/F-plan/B8 | blocking | B8. Task 0.5: two acceptance conditions have no command and no way to run them | FIXED | plan.md:151 | scripts folder argument and a command |
| r2/F-plan/B9 | blocking | B9. `Needs` is incomplete and nothing checks it | FIXED | s1_s12_check.py:48 | script enforces Needs |
| r2/F-plan/B10 | blocking | B10. The self-check claimed in the plan does not prove the plan shape, and it no | FIXED | mutation_tests.py:42 | the six planted faults and more are caught |
| r2/F-plan/1 | minor | 1. plan:67 Question is still a bundle ("U1 to U11 ... and U12"), not the "single | FIXED | plan.md:89 | stated |
| r2/F-plan/2 | minor | 2. High risk first (checklist F; skill Step 5 "high-risk tasks are early", SKILL | FIXED | plan.md:235 | order by risk |
| r2/F-plan/3 | minor | 3. Checkpoints (skill Step 5, SKILL.md:112-123: every 2-3 tasks; checklist F: wi | FIXED | plan.md:74 | checkpoints with Jackson |
| r2/F-plan/4 | minor | 4. Plan template (SKILL.md:166-209): no Overview paragraph, no Architecture Deci | FIXED | plan.md:5 | overview added; architecture is in the spec; the Impact column is not added because a ranking would be a guess (B/AGENTS.md:119) |
| r2/F-plan/5 | minor | 5. Sizes: 0.1 has 4 files labelled "S" (plan:93; skill table S = 1-2 files, SKIL | FIXED | plan.md:116 | sizes from file counts |
| r2/F-plan/6 | minor | 6. plan:95 Check `grep -L '^tools:.*Skill' .../agents/*.md` also lists a helper  | FIXED | spec.md:49 | caveat added |
| r2/F-plan/7 | minor | 7. plan:101, :108: Check items that say "equals" (two commands compared by eye)  | FIXED | commands-run.txt:261 | one command per check |
| r2/F-plan/8 | minor | 8. Spike skill Verification: "Throwaway spike code either deleted or quarantined | FIXED | plan.md:92 | stated |
| r2/F-plan/9 | minor | 9. Anthropic-versus-want not surfaced: sub-agents.md:300 says "To preload Skills | FIXED | plan.md:49 | his decision is Anthropic's way (R:333) |
| r2/F-plan/10 | minor | 10. plan:42 (fact 17) and :184 (H3): "74 name no tools list" - those helpers inh | FIXED | plan.md:53 | counts split correctly |
| r2/F-plan/11 | minor | 11. plan:165 "No default is suggested" versus AGENTS.md:85-87 "short answer choi | FIXED | plan.md:311 | stated openly |
| r2/G-proto/G2-1 | blocking | G2-1 (blocking) Log confirmation as written does not bind the skill name, succes | FIXED | plan.md:107 | name, success, agent and after-reset |
| r2/G-proto/G2-2 | blocking | G2-2 (blocking) An honest helper cannot be confirmed from the log its own hook l | FIXED | plan.md:39 | helper log file path |
| r2/G-proto/G2-3 | blocking | G2-3 (blocking) The tamper test list names only commands that spell the full pat | FIXED | plan.md:114 | classes of trick |
| r2/G-proto/G2-4 | blocking | G2-4 (blocking) Files that switch the router off or lower the bar are not in the | FIXED | spec.md:31 | all settings paths and the map locked |
| r2/G-proto/G2-5 | blocking | G2-5 (blocking) The prototype refuses two of his always-allowed tools, and the p | FIXED | spec.md:30 | `Artifact` and `SendUserFile` named |
| r2/G-proto/G2-6 | blocking | G2-6 (blocking) The add-on helper answer ("Both") has no mechanism and no test,  | FIXED | spec.md:33 | mechanism and tests |
| r2/G-proto/G2-7 | blocking | G2-7 (blocking) U12's "empty required list is refused" contradicts "not found me | FIXED | plan.md:110 | both cases on one prompt |
| r2/G-proto/G2-8 | blocking | G2-8 (blocking) U12's G-2 ("helper event with no agent id is refused") has no ru | FIXED | plan.md:104 | the --agent main chat control |
| r2/G-proto/G2-9 | minor | G2-9 (minor) Typed-skill confirmation does not say how a typed row is told from  | FIXED | plan.md:106 | strict shape |
| r2/G-proto/G2-10 | minor | G2-10 (minor) Name table: same tail, slash in marketplace names, case and alias  | FIXED | plan.md:99 | forms; same-tail test in Piece 1 |
| r2/G-proto/G2-11 | minor | G2-11 (minor) "Hidden or not found, so dropped" lets one Edit switch a requireme | FIXED | plan.md:292 | stays a lock; deny rule on the skill files |
| r2/G-proto/G2-12 | minor | G2-12 (minor) No session log at all means permanent refusal; no test | FIXED | plan.md:107 | a run with no log file |
| r2/G-proto/G2-13 | minor | G2-13 (minor) The check that "G tests fail on the prototype" does not run agains | FIXED | plan.md:151 | tests run against the prototype copy by an argument |

Totals: 282 findings (104 blocking); FIXED 267, NA 15.
