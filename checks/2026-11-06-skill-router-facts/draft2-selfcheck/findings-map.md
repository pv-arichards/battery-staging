# Round-1 findings and where draft 2 fixes each (built by build_findings_map.py)

Sources: the nine receipts J/checks/2026-11-06-skill-router-review-r1-*.md and F/prototype.md. FIXED = the anchor text is at the line shown. NA = not applicable, with the reason. OPEN = listed as an open question with a fix.

| Finding | Severity | What | Status | Where (file:line) | Note |
|---|---|---|---|---|---|
| A-plan B1 | blocking | plan said the prototype is not built | FIXED | plan:44 |  |
| A-plan B2 | blocking | plugin-prefixed name treated as established | FIXED | plan:78 |  |
| A-plan B3 | blocking | typed /skill fired 'only' the typed-command event | FIXED | plan:36 |  |
| A-plan B4 | blocking | commands not run, output not saved (S3) | FIXED | plan:93 | every other command is in commands-run.txt; S3 enforces it |
| A-plan m1 | minor | 'three skills named below' | FIXED | plan:66 | skills are now named by path where used |
| A-plan m2 | minor | fact 15 left out a hook and the scope | FIXED | plan:40 | scope named as 'one repo' only (no work name, S7) |
| A-plan m3 | minor | repeat call note needs identical text | FIXED | plan:38 |  |
| A-plan m4 | minor | hidden-skill cite pointed at the wrong line | FIXED | plan:43 |  |
| A-plan m5 | minor | 600 s default cited to the wrong line | NA | plan:80 | draft 2 does not state the 600 s default; U3 uses an explicit 2-second limit |
| A-plan m6 | minor | item 8 cite covers only half the claim | FIXED | plan:74 | the two halves are cited apart |
| A-plan m7 | minor | planned paths not marked as created | FIXED | spec:17 | plan: '(created by Piece 1)' |
| A-plan m8 | minor | failed-call recording gap missing from not-established | FIXED | plan:27 |  |
| A-plan m9 | minor | helper stand-in only in a temp folder | FIXED | plan:95 | copied into F |
| A-plan m10 | minor | check_named_skills described backwards | FIXED | spec:40 |  |
| A-spec B1 | blocking | by-hand command was not the one run | FIXED | spec:40 | run and saved in commands-run.txt |
| A-spec B2 | blocking | test_check_merge form unrun and red | FIXED | spec:39 |  |
| A-spec B3 | blocking | docs said untracked; only part is | FIXED | spec:47 |  |
| A-spec M1 | minor | --max-turns 'works' not shown | FIXED | plan:73 |  |
| A-spec M2 | minor | header-assert rule over-generalised | FIXED | spec:74 |  |
| A-spec M3 | minor | cites landed on headings | FIXED | spec:81 | S4 now rejects a cite that lands on a heading or blank line |
| A-spec M4 | minor | helpers that preload not mentioned | FIXED | spec:18 |  |
| A-spec M5 | minor | 8-in-a-row doc cite missing | NA | spec:106 | reply-end check is Later (R:307, R:311) |
| B-plan 1 | blocking | questions held back that need no Piece 0 facts | FIXED | plan:188 | H-list now holds only facts-dependent or later questions; map path answered by R:310 |
| B-plan 2 | blocking | carried approvals, Q3, Q4, purpose, users missing | FIXED | spec:33 | Q4 in 'Out of scope'; purpose and users in section 1 |
| B-plan 3 | blocking | lift on call or on proof not flagged | NA | spec:23 | answered by his R:307-308: lock lifts on a confirmed call; proof is Later |
| B-plan 4 | minor | no-fit lines R:248/R:252 not cited | NA | spec:32 | 7 always-use skills apply every turn |
| B-plan 5 | minor | in-script allow list not marked mine | FIXED | plan:102 |  |
| B-plan 6 | minor | preload credit not marked mine | NA | plan:142 | his 'Give them the tool' answer replaces preload credit |
| B-plan 7 | minor | unmarked author numbers | FIXED | plan:73 | plus (mine) on timebox, 2 s, backup, Piece 5 yes |
| B-plan 8 | minor | send-back names the claim: no test | NA | spec:106 | reply-end check is Later |
| B-plan 9 | minor | Piece 0 scope vs MVP | FIXED | plan:70 | reply-end, Sonnet-checker and with/without items removed from Piece 0 |
| B-spec B1 | blocking | Q4 out of scope dropped | FIXED | spec:34 |  |
| B-spec B2 | blocking | carried approvals not carried | FIXED | spec:33 |  |
| B-spec B3 | blocking | asks with no test row (Q1 tell, Q2, Q12, Q14) | FIXED | spec:85 | tell and Q14 are row 1 |
| B-spec B4 | blocking | shortened quote of R:226 | FIXED | spec:22 | full sentences; S5 finds no ellipsis |
| B-spec M1 | minor | 'yes to the plan' gate not in his words | FIXED | spec:3 |  |
| B-spec M2 | minor | run flags not marked mine | FIXED | spec:42 |  |
| B-spec M3 | minor | template design not marked mine | FIXED | plan:92 |  |
| B-spec M4 | minor | ladder steps not marked mine | FIXED | spec:81 |  |
| B-spec M5 | minor | chosen test details not marked mine | FIXED | plan:73 |  |
| B-spec M6 | minor | no-retry row cannot fail | FIXED | spec:88 |  |
| B-spec M7 | minor | per-task row missing | FIXED | spec:97 |  |
| B-spec M8 | minor | Q10 not cited in his words | FIXED | spec:90 | proof of use is Later |
| B-spec M9 | minor | Q15 script half untested | NA | spec:106 | Later |
| B-spec M10 | minor | send-back detail untested | NA | spec:106 | Later |
| B-spec M11 | minor | Q13 success check untested | FIXED | spec:96 |  |
| B-spec M-S7 | minor | is pv-arichards a work name | OPEN | spec:7 | real repo path used by B/AGENTS.md itself; S7 skips it; flagged to Jackson in the return note |
| C-B1 | blocking | record can be forged, deleted, edited | FIXED | spec:28 | U9, U10, U12; pre-mortem row |
| C-B2 | blocking | name forms untested | FIXED | plan:78 |  |
| C-B3 | blocking | not-found/hidden/failed call can lock for ever | FIXED | plan:144 |  |
| C-B4 | blocking | helpers that are not Battery's | OPEN | plan:184 | open question with counts; options carry fixes |
| C-B5 | blocking | the tell never reaches helpers | FIXED | plan:84 |  |
| C-B6 | blocking | only two scripts get a crash test | FIXED | plan:147 |  |
| C-B7 | blocking | hand-back/question tools not offered in headless runs | FIXED | plan:148 |  |
| C-M1 | minor | how the tell hands the list to the lock | FIXED | plan:149 |  |
| C-M2 | minor | parallel: sibling retried | FIXED | plan:82 |  |
| C-M3 | minor | reply-end limit is finite | NA | spec:106 | Later |
| C-M4 | minor | shared send-back limit not simulated | NA | plan:128 | Later; explained in section 5 |
| C-M5 | minor | matcher fallback leaves tools ungated | FIXED | plan:81 |  |
| C-M6 | minor | gaps no check can close | FIXED | plan:150 |  |
| C-M7 | minor | cost and time | FIXED | plan:88 |  |
| C-M8 | minor | U1a may never see a refusal | FIXED | plan:79 |  |
| C-M9 | minor | typed /skill details | FIXED | plan:85 |  |
| C-M10 | minor | all checks together | FIXED | plan:159 | Sonnet-checker part is Later |
| C-M11 | minor | smaller prototype items with no home | FIXED | plan:154 | P9, P10, P12, P13, P16, P17 rows |
| C-M12 | minor | stale docs after install | FIXED | plan:160 |  |
| P1 | weakness | race, parallel calls | FIXED | plan:137 | U5 |
| P2 | weakness | concurrent appends | FIXED | plan:82 | U5, 50 writers |
| P3 | weakness | record tampering | FIXED | plan:138 | U9, U10, U12 |
| P4 | weakness | failed load counted | FIXED | plan:139 |  |
| P5 | weakness | slash path never recorded | FIXED | plan:140 | U8 |
| P6 | weakness | name mismatch | FIXED | plan:141 | U1 |
| P7 | weakness | helper required list ill-defined | FIXED | plan:142 | helper calls Skill itself |
| P8 | weakness | agent_type collisions | FIXED | plan:142 | router reads no helper file |
| P9 | weakness | start-up check cannot block | FIXED | plan:143 | U7 |
| P10 | weakness | hand-rolled frontmatter parser | FIXED | plan:142 |  |
| P11 | weakness | credit from file, not from what loaded | FIXED | plan:142 |  |
| P12 | weakness | session start sources, id reuse | FIXED | plan:83 |  |
| P13 | weakness | stale records, charset | FIXED | plan:154 |  |
| P14 | weakness | allow-list holes, loaded not followed | FIXED | plan:155 | proof is Later |
| P15 | weakness | required is global, not per turn | FIXED | plan:156 | H1 |
| P16 | weakness | hook cwd/HOME, killed process | FIXED | plan:157 | U3 |
| P17 | weakness | test limits | FIXED | plan:158 |  |
| D-B1 | blocking | jargon, false 'explained' claim | FIXED | spec:14 | S9 script enforces: jargon only if in a Words list |
| D-B2 | blocking | questions break the rules | FIXED | plan:164 | multiple choice, sourced, no defaults (M:28, M:38); asked in chat one at a time |
| D-B3 | blocking | 'prototype not built' false | FIXED | plan:44 |  |
| D-B4 | blocking | red team and by-script checks not run | FIXED | plan:25 | fix is the script and red-team file in F/draft2-selfcheck/ (s1_s7_check.py, mutation_tests.py, red-team.md); this row points at the facts section only |
| D-B5 | blocking | commands not run first | FIXED | spec:38 |  |
| D-B6 | blocking | 'only files under P' false | FIXED | plan:74 |  |
| D-B7 | blocking | test helpers lack model/effort | FIXED | plan:95 | practice runs: --model sonnet --effort low |
| D-B8 | blocking | NOT ESTABLISHED could pass | FIXED | plan:69 |  |
| D-m1 | minor | roadmap rows without owners | FIXED | plan:48 |  |
| D-m2 | minor | inputs only in temp; script order | FIXED | plan:105 |  |
| D-m3 | minor | lock-out found after other runs | FIXED | plan:91 |  |
| D-m4 | minor | tests do not name the decision | FIXED | plan:76 |  |
| D-m5 | minor | plan only to the next decision / split Piece 0 | NA | plan:65 | the brief requires Piece 0 whole; M1/M2 questions dropped (map path is his R:310) |
| D-m6 | minor | repeated text | FIXED | plan:20 | pointers instead of copies |
| D-m7 | minor | cites on rule headings | FIXED | spec:40 | S4 enforces |
| D-m8 | minor | small task done by me; helper briefs | FIXED | plan:72 |  |
| DE B1 | blocking | by-hand command not run | FIXED | spec:40 |  |
| DE B2 | blocking | commands stated as run were not | FIXED | spec:38 |  |
| DE B3 | blocking | Q2 and map-miss rows missing | FIXED | spec:85 |  |
| DE B4 | blocking | plain words rule broken | FIXED | spec:14 |  |
| DE M1 | minor | docs untracked claim wrong | FIXED | spec:47 |  |
| DE M2 | minor | fixtures folder cite wrong | FIXED | spec:45 | folder names no longer claimed |
| DE M3 | minor | --max-turns 'works' | FIXED | plan:73 |  |
| DE M4 | minor | check_named_skills called a hook script | FIXED | spec:40 |  |
| DE M5 | minor | one script's behaviour turned into a rule | FIXED | spec:76 |  |
| DE M6 | minor | code style thin | FIXED | spec:56 |  |
| DE M7 | minor | testing strategy lacks framework | FIXED | spec:81 |  |
| DE M8 | minor | structure omits wiring and the record | FIXED | spec:53 |  |
| DE M9 | minor | settings change scope | FIXED | spec:101 |  |
| DE M10 | minor | inside P vs copy-out | FIXED | plan:74 |  |
| DE M11 | minor | boundaries leave out Battery rules | FIXED | spec:100 | no-fit conflict: NA, cannot occur |
| DE M12 | minor | cites on headings | FIXED | spec:40 |  |
| DE M13 | minor | no-retry row has no pass/fail | FIXED | spec:88 |  |
| DE M14 | minor | raising the limit inside P | NA | spec:106 | Later |
| DE M15 | minor | names (hyphen, wildcard) | FIXED | spec:50 | skill_map.json is his path R:310 |
| DE M16 | minor | 'Piece 6' cite; prototype missing from F list | FIXED | spec:11 |  |
| F B1 | blocking | charter lacks success criteria and overall rule | FIXED | plan:69 |  |
| F B2 | blocking | tasks touch far more than 5 files | FIXED | plan:108 | each task <= 5 named paths; evidence folders counted by name |
| F B3 | blocking | judge never tested; exit codes undefined | FIXED | plan:98 |  |
| F B4 | blocking | acceptance without a command; broken copies unlisted | FIXED | plan:103 |  |
| F B5 | blocking | receipt check cannot tell fail from pass | FIXED | plan:122 |  |
| F B6 | blocking | tasks 0.5 to 0.8 not in full | FIXED | plan:107 | every run task now lists its cards, runs and pass tests |
| F m1 | minor | size labels | FIXED | plan:93 |  |
| F m2 | minor | grep output not saved | FIXED | plan:93 | dry-run forms are in commands-run.txt |
| F m3 | minor | python3 -I hides the script folder | FIXED | plan:97 |  |
| F m4 | minor | side-by-side claims | FIXED | plan:91 |  |
| F m5 | minor | horizontal slicing, risk order | FIXED | plan:91 |  |
| F m6 | minor | checkpoints sparse | FIXED | plan:106 | roadmap Checkpoints A, B, C |
| F m7 | minor | M1/M2 asked before Piece 0 | FIXED | plan:164 | only Q1-Q3 asked now |
| F m8 | minor | Piece 5 'final skill list' unowned | FIXED | plan:52 | H4 asks it |
| F m9 | minor | results.md content unchecked | FIXED | plan:120 |  |
| F m10 | minor | task list target not stated | FIXED | plan:3 |  |
| F m11 | minor | 'and' in titles, time per task | FIXED | plan:108 | titles that say 'and' run two items from one card; times per task given |
| G-1 | blocking | empty required list allows all | FIXED | plan:89 | test first (0.5), code (0.6) |
| G-2 | blocking | missing agent id treated as main | FIXED | plan:89 |  |
| G-3 | blocking | forged notebook line unlocks | FIXED | plan:86 |  |
| G-4 | minor | failed or mismatched load credited | FIXED | plan:100 |  |
| G-5 | minor | credit from the helper file | FIXED | plan:142 |  |
| G-6 | minor | killed, missing file, import error allow | FIXED | plan:80 |  |
| G-7 | minor | wiring error refuses always-allowed tools | FIXED | plan:100 |  |
| G-8 | minor | name matching, corrupt line, parser | FIXED | plan:100 |  |
| new rule | added | B/AGENTS.md:103 rubrix retired vs his Write|Edit gate and 3 reply-end checks | OPEN | plan:199 | question H7 with options |
| new rule | added | B/AGENTS.md:99 nothing needed lives only in a temporary folder | FIXED | plan:74 |  |
| red team | added | old log rows from before a reset must not count | FIXED | plan:83 |  |
| red team | added | stuck chat: way out | OPEN | plan:153 |  |
| red team | added | look-alike skill and read-only file flag | OPEN | plan:206 | moved out of his decisions into question H9 |
| brief | added | ConfigChange does not undo the file on disk | FIXED | spec:28 |  |
| brief | added | killed process for the prompt-time check | FIXED | plan:80 |  |

Totals: 151 rows; FIXED 134, NA 12, OPEN 5.
