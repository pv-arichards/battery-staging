# Earlier work for the skill router: facts only (2026-11-06)

Read-only gather. Every item cites file:line. "NOT ESTABLISHED" = the files do not say. Path shorthand:
- TH = /Users/andre.richardson/.claude/plans/think-of-all-the-tranquil-hamming.md (246 lines)
- VN = /Users/andre.richardson/.claude/plans/velvet-nibbling-dragonfly.md (510 lines)
- VE = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-02-verify-every-turn/
- SMR = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/
- RN = /Users/andre.richardson/Documents/jackson-richards/research_notes/Automatic skill router hooks/ (files: earlier_attempts.md EA, prompt_time_hook.md PT, skill_matching.md SM, tool_gate_hook.md TG, testing_hooks.md TH2, skill_reuse_and_proof.md SR)
- REP = /Users/andre.richardson/Documents/jackson-richards/reports/Automatic skill router hooks.md

Not re-checked here: any hooks.md/skills.md line number cited inside RN or REP (carried from those notes; the saved docs were fetched 2026-11-02 per PT:3).

## Headline conflict to put to Jackson first
- 2026-11-02 ask: "if neither of thise things are true, you are blocked from proceeding." (TH:207)
- Same day he chose "Gate only flags" (VN:166; VN:63 "gate only flags"). ADR 0003: "The skill gate still only flags." (EA:133)
- 2026-11-03: "I don't really see the point of it right now, so it shouldn't block." (EA:59). 2026-11-04: "I do not want you to block because you can't find a skill. ... You can't do that if you block yourself." (EA:60)
- 2026-11-05 box answer Q1 "Both" = "tell on the prompt, then refuse every tool call until that skill is called" (EA:70, 238; REP:3, 83).
- Whether "refuse every tool call" conflicts with "never block" has not been put to him (EA:70). REP clash 1-3 (REP:83-85), question 1 (REP:131). The "never block ... only for no-fit/not-found" reading is the note-taker's, not his words (EA:241; REP:84).

---
## 1. TH lines 190-246 (gate draft). Read 170-246 in full; the file ends at 246.
- Lines 190-199 are NOT the gate: they are the tail of "Part 0" (Squire uncommitted work, download fails, "Not in this plan" list). Gate material starts at 201-202 ("# Next: carry-over from jackson-richards/CLAUDE.md, and a skill-routing gate").
- 207: his original ask, verbatim: "what abt a skill map that triggers whenever you receive a prompt that evals it for key words that routes to skills you must invoke and actually use. if neither of thise things are true, you are blocked from proceeding. find a senior+ way of pulling that off so i never have to question you trying to poison my code"
- 208: "research started ... No build until he approves a reviewed plan."
- 212-220 research findings (helper; 5 doc citations spot-checked, rest unchecked per VN:157):
  - 213 "Hooks are the only enforcement. Hooks can block; prompt text cannot force a tool call (best-practices.md:43, features-overview.md:217 ...)"
  - 214 "Nudging falls short. Injecting text only got skills used 84% of the time (Scott Spence, 50 runs, Haiku 4.5, synthetic calls)" (third-party; SR:120 says source not opened)
  - 216 "PreToolUse can match the `Skill` tool, and can deny other tools while a required skill hasn't been used (hooks.md:1557, 1961-1962; tools-reference.md:52)."
  - 217 "Hooks fire inside helpers too (hooks.md:255)."  218 "A typed `/skill` goes through UserPromptExpansion instead (hooks.md:1557)."
  - 219 "The Stop block has a ceiling. It is capped at 8 blocks in a row, and the count resets on any tool call (hooks.md:2746)."
  - 220 "What a hook can't see. It can prove a skill was invoked, not that its guidance shaped the work."
- 221-229 DESIGN DRAFT (reusable skeleton; "not reviewed yet"): one `skill-map.json`; `check_named_skills.py` grows into `skill_gate.py` on UserPromptSubmit writing a per-prompt record of required skills; PreToolUse on `Skill` records each use; PreToolUse on everything else denies Edit/Write/Bash until the required skills are used; a Stop check as backstop; two tiers: gate (blocks) and nudge (adds context only); an escape phrase; replay over past sessions before going live to measure false hits and misses.
- 230 "His decision needed ...: what goes in the map. Candidate seed: the 12 task-to-skill rules already in Squire AGENTS.md 'Before you start'."
- 232-239 his replies (verbatim in file): "mitigation for this?" (proves skill opened, not that it shaped work); "8 is highly wasteful. mitigation? what abt in conjunc with the other LC hooks"; "yes also flag it fail closed so a filter can be added to catch these edge cases" (unmatched requests); "is this the best place to house that since this file can only be but so long?" (map in AGENTS.md); "yes. pick the best skills or make new ones." Action line 239: gate task handed to session "Engineering identity and values" (local_f6fcbf77-0e85-453f-bd48-9d5313a187ef).
- 241-246: his rebuke for rewording his quote (AGENTS.md rule "Quote Jackson exactly and never shorten a quote", 245). Applies to any router doc: quote him exactly.
Decided / rejected (per RUL and EA, not in TH itself):
- Rulings R32 "Gate only flags", R33 definition, R34 crash "No, flag me", R35, R36 unmatched "flag it fail closed" (EA:61, SM:216).
- R38 escape phrase: "no ruling by Jackson ('appears only in the research helper's design draft')" (EA:128). R39: "8 is highly wasteful" now applies only to end-of-reply checks (EA:128; VN:166). R40 proof skill shaped work: asked, no ruling (EA:128). R41 map home: "go with official best recs", not chosen (EA:128; SM:219).
- Draft never reviewed or built (EA:126). Reusable: the 7-piece skeleton above, the nudge/gate tiers, the replay-before-live requirement (no replay beyond "6 of 124" was ever run, EA:201).

## 2. VE (2026-11-02-verify-every-turn)
Files: review-checklist.md (3,730 bytes), round-1-findings.md (8,616), stage-map-draft-3.md (8,350, 49 lines). Draft 4 NOT FOUND (EA:142). Test results: none (EA:122).
stage-map-draft-3.md read in full. Stages and event (lines 21-28):
1. Prompt arrives: `UserPromptSubmit`, `onFailure: "block"` (22). Runs C6 skill-name check, adds context listing skills named, saves prompt to per-prompt folder by `prompt_id`. Notes typed `/skill` is run by Claude Code; UserPromptExpansion not needed (GAP G8).
2. Before Write/Edit to files Jackson reads: `PreToolUse`, `onFailure: "block"` (23). Scoped to reply draft file and Jackson-facing folders; runs C1-C5; denial via `permissionDecision` deny (hooks.md:1161, 1962).
3. After each tool: `PostToolUse` and `PostToolUseFailure` (24). Silent; per-`tool_use_id` files.
4. Helper finishes: `SubagentStop`, matched to agent type (25). Block "Prevents the subagent from stopping" (hooks.md:996).
5. Reply ends: `Stop` (26-28), reads `last_assistant_message`; passes if it matches a stage-2 draft, else runs C1-C5.
Checks (18): C1 shell commands run as given and in order (built check_commands_run.py); C2 no Claude Code command in shell block (built); C3 no undo unless asked (built); C4 paths exist; C5 quote of Jackson matches; C6 named skills found (built check_named_skills.py).
Block mechanics reusable for the reply-end check: Stop/SubagentStop block by one JSON `decision:"block"` + `reason`, exit 0, not exit 2 (13; hooks.md:798, 806, 2808-2812); fallback `python3 -I <script> || printf '{"decision":"block","reason":"verify script did not run"}'` (14); UserPromptSubmit/PreToolUse use `onFailure:"block"` (15). Loop limit (34): Claude Code overrides a Stop hook after 8 blocks, count resets on tool call; "Mine: the Stop script counts its own blocks per `prompt_id`".
Gaps listed in the draft (36-44) G1-G8: reply on screen before Stop (G1); `last_assistant_message` contents (G2); `|| printf` fallback honored? (G3); Stop not run on interrupt (G4); hook-to-hook state is files (G5); MessageDisplay not a gate (G6); transcript lag (G7); Stop cap vs SubagentStop (G8).
Round-1 review (round-1-findings.md, via EA:110-120): 60 findings, B1-B16 blocking; relevant: B2 UserPromptSubmit also fires for scheduled tasks/helper reports/other sessions, 6 of 124 user-role entries wrongly blocked (EA:111); B6 exit 2 on Stop with empty output is "a non-blocking error" (EA:113); B7 timed-out hook "renders no decision", `|| printf` cannot fire on a killed hook (EA:114); B12 text between tool calls is on screen before any gate (EA:117); M13 broken stage-2 script would block every Write/Edit, scope with `if` (EA:120).
review-checklist.md:1 title; line 3 goal quote: "find all the mistakes exhaustively so that #4 will be the last draft"; Parts A-F (event semantics, failure modes, coverage of every path, efficiency/false blocks, built scripts vs map, provenance) per EA:121 (I read lines 1-12 only; the rest via EA).

## 3. Station map (SMR/prep/spike/)
FORMAT.md (14 lines): shape `{"version","stations":[{name, does, skills[], owner, exit_check, loop_back, why[{source,quote}]}]}` (3-11). Check fails (exit 1) on: bad shape, no stations, repeated name, empty/TBD field, skill not in installed list, loop_back naming no station, missing source file/line, quote not on its line, unreadable input (fail closed) (13). Command (14): `python3 -I check_station_map.py <map.json> [--installed <path>]`. Other spike files present: check_station_map.py, test_check_station_map.py, session-run-1.md, blind-agreement.txt, blind-placements.tsv, tests-md5-before.txt, fixtures/.
station-map.json (173 lines, version "v0"). The 7 stations (name; skills; owner; loop_back; lines):
1. Take the request; grilling, jx-prompt-refining; main agent; loop_back itself; 4-32
2. Research; jx-research, source-driven-development; helper on Sonnet; loop_back Take the request; 33-57
3. Write the plan; spec-driven-development, planning-and-task-breakdown, karpathy-guidelines; main agent; loop_back Research; 58-83
4. Challenge the plan; doubt-driven-development, jx-logic-red-teaming-ideas, jx-logic-reasoning-chain; helper on Sonnet; loop_back Write the plan; 84-109
5. Build; incremental-implementation, karpathy-guidelines; main agent; loop_back Write the plan; 110-130
6. Independent check; code-review, jx-logic-red-teaming-ideas; helper on Sonnet; loop_back Build; 131-151
7. Hand back; jx-handoff; main agent; loop_back Independent check; 152-171
Test result (via SM:236, session-run-1.md:123-131): 99 of 100 steps placed; jumps back 37, forward 38, same 23; "The order is not a line" (session-run-1.md:150-152); blind second reader agrees 79/100 (blind-agreement.txt:1-3). Labelled "not your station list" (SM:234). Final skill list "Not decided" (RUL:241-243, 416 via SM:251). Reusable lesson: key routing to the job in hand, not a sequence position (SM:257). Caution: skill names must be re-checked against the current installed list (FORMAT.md:13); SM:259 notes `jx-query` now replaces `grilling` in this session's skill list (unverified file).

## 4. SMR/spike-charter.md (51 lines) format: precedent for a spike charter
- L1 title "# Spike charter, draft 2: <question> (date)"; L2 "Reviewed by: none yet. Nothing is built until Jackson answers the questions at the bottom. Marks: ˢʳᶜ = opened this session; ⁱⁿᶠ = not checked."; L3 plain-words definition of "charter" and "spike"; L4 "Skills used (each loaded this session): ..."
- Sections (## headings): Question (6); Evidence in hand (9); Success criteria (22; each can fail, FAIL = PROCEED/PIVOT/STOP; "PROCEED = 1 to 4 all pass", 27); Helpers (29; model and effort per helper, "nothing larger than Sonnet", 30); What could fail, and the guard (32); Timebox, quarantine, non-goals (40); Red team of this draft (45); Questions for you (48; four multiple-choice items each with default and reason, 49-52).
- Features to copy: criteria that can fail; tests-first with md5 unchanged and N broken copies each failing a test (23); different helpers for tests/check/reviewer (30, 37); fresh reviewer receipt in checks/ "No receipt = unchecked" (26); spike code quarantined in one folder, never copied to production (42); outputs hold counts/labels only, no session text (34).

## 5. VN grep (gate / Gate only flags / UserPromptSubmit / PreToolUse / skill hook)
VN has 510 lines. 52 lines match. "Gate only flags" (exact phrase, case-insensitive) hits at 63 and 166. Key text:
- 166: "HIS RULING (2026-11-02), replying to the quote "you are blocked from proceeding.": "go with this". Block wins over warn. REPLACED the same day: asked whether the skill gate (required skills not used) blocks my edits or only flags, he chose "Gate only flags". So neither the name check nor the gate blocks; both flag to him for immediate addressing"
- 159: Q2 options: PostToolUse/PostToolBatch reminders, "deny the next edit at PreToolUse when the last edit has no check", lower the cap via `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` "(exists, hooks.md:2746; that it can be LOWERED is the helper's reading ... not checked)", "Whether PreToolUse denies have a cap: UNKNOWN."
- 160: Q3 unmatched prompts: `systemMessage` "(documented as 'shown to the user', hooks.md:1067 ... where it shows in the desktop app is UNKNOWN until a live test)"
- 417: "The desktop Code tab is mostly undocumented for the channels the plan relies on: whether `systemMessage` ... displays for Stop, UserPromptSubmit and PreToolUse ..."; 421 (checked): `systemMessage` documented for PreToolUse, still undocumented for Stop, UserPromptSubmit; 423 change (b): "a test in his real desktop app comes before relying on any warning channel".
- 415: "A PreToolUse timeout 'doesn't block the tool call.'"; 409: events that can block incl. PreToolUse, UserPromptSubmit, Stop (line 421 corrects: PermissionRequest and PostToolUse can also decide).
- 316 "this one PreToolUse rule" git guard; 314 permission rules match command text only so a PreToolUse hook is needed; 322 "prefer blocks before an action (PreToolUse) and warnings over Stop blocks".
Every hit follows (line number, previous line start, match snippet, next line start; generated by script from the file):
- VN:20 | prev: "|---|---|---|---|" | HIT: "...| T1 | Gate Q1: check a skill shaped the work (options 1-5) | asked, awaiting Jackson | him |..." | next: "| T2 | Gate Q2: send-back limit for end-of-reply checks | researched, not asked | me, afte"
- VN:21 | prev: "| T1 | Gate Q1: check a skill shaped the work (options 1-5) | asked, awaiting Jackson | hi" | HIT: "...| T2 | Gate Q2: send-back limit for end-of-reply checks | researched, not asked | me, after T1 |..." | next: "| T3 | Gate Q3: flag for unmatched prompts; should the checker's own crash still block? | "
- VN:22 | prev: "| T2 | Gate Q2: send-back limit for end-of-reply checks | researched, not asked | me, afte" | HIT: "...| T3 | Gate Q3: flag for unmatched prompts; should the checker's own crash still block? | CRASH PART ANSWERED 2026-11-03,..." | next: "| T4 | Gate Q4: where the map lives | researched, not asked | me, after T3 |"
- VN:23 | prev: "| T3 | Gate Q3: flag for unmatched prompts; should the checker's own crash still block? | " | HIT: "...| T4 | Gate Q4: where the map lives | researched, not asked | me, after T3 |..." | next: "| T5 | Gate Q5: which skills go in the map | facts gathered | him, after T4 |"
- VN:24 | prev: "| T4 | Gate Q4: where the map lives | researched, not asked | me, after T3 |" | HIT: "...| T5 | Gate Q5: which skills go in the map | facts gathered | him, after T4 |..." | next: "| T6 | Independent check of the gate research (5 of its citations spot-checked; rest unche"
- VN:25 | prev: "| T5 | Gate Q5: which skills go in the map | facts gathered | him, after T4 |" | HIT: "...| T6 | Independent check of the gate research (5 of its citations spot-checked; rest unchecked) | not started | helper, before T1-T5 are final |..." | next: "| T7 | Root Step 1: rival root not defeated | blocked on T8 | me |"
- VN:42 | prev: "| T21 | DROPPED, found by this audit: "Do you want health-inspection kept or cut?" asked, " | HIT: "...| T22 | My unapproved choices: the "no mechanism before root" Gate; demoting the 25 adoptions | mine, unapproved | him |..." | next: "| T23 | Tool problems: reasoning-services `decision-matrix` and `free-will` need sign-in v"
- VN:53 | prev: "| T32 | MISSING: his rule (record 8552) "If whatever you say comes to me looking as if you" | HIT: "...| T33 | MISSING: session-guards spec layers 3-5 (check artifacts were really opened; spec gate before audit loops; a length rule "which is your decision", record 3506) | open | him |..." | next: "| T34 | MISSING: hand-off 9.8 deferred items: `/jx-handoff` forms (a)/(b) with findings F2"
- VN:59 | prev: "| T38 | PARTIAL: unanswered boxes: run devil's-advocate on the plan (5546); switch on deep" | HIT: "...| T39 | PARTIAL: Rubrix retirement beyond the one Stop hook: each remaining gate, the log-only style gates, the unwired `[VV]`/`[NV]` hooks | open | me, then him |..." | next: "| T40 | PARTIAL: to-dos from standing rules: search files I wrote for "optional" used abou"
- VN:63 | prev: "" | HIT: "...ed by breaks; clash list; scope "Copy that"; name check flags, never blocks, with his fail-closed definition; gate only flags; identity work moved to its own session...." | next: ""
- VN:78 | prev: "| Output style (22, 41, 60) | role, tone, format for every response; the trigger is "You k" | HIT: "...ndreds from add-ons | overlaps (3 handoff skills, 3 grilling skills); no map that routes his tasks to skills (gate T1-T5) | |..." | next: "| Code intelligence (24, 46) | language-server navigation and type errors | not checked ye"
- VN:106 | prev: "- Proof: before, the sample blocks (done above); after, the settings file no longer names " | HIT: "...- Out of scope: the other Rubrix Stop hooks (`speak-style-gate.sh`, `speak-style-len-backstop.sh`) are T39...." | next: ""
- VN:114 | prev: "" | HIT: "...**Piece 3: count his use of four add-ons (harnesskit, claude-review-loop, loop-and-gate-foundation, agent-protocols).** DONE by a helper (Sonnet, read-only, 753 Claude Code + 142 Cowork transcripts..." | next: "- agent-protocols: used: 17 skill calls, 15 typed names, 2026-10-29 to 11-02; 29 hook fail"
- VN:118 | prev: "- claude-review-loop: no use; 1,534 failure notices." | HIT: "...- loop-and-gate-foundation: no use; 96 failure notices...." | next: "- Cause for all: the plugin path contains "Application Support" and the hook command does "
- VN:132 | prev: "" | HIT: "...nce for what changes).** Skill `sapient-boundary-root-analysis` (Downloads/sapient-skills, lines 31-34) has a Gate: "Ask no question about file, seam, command, module, wiring or placement until Step 1 closes." Plans v1 and v..." | next: ""
- VN:151 | prev: "- Ownership (lines 5-12): this session owns ALL harness work: hooks, `settings.json`, skil" | HIT: "...ook-without-looking, no way to view; a 2-send-back limit; logic-solver and devil's-advocate results); 3 skill gate; 4 quote check; 5 ten verified Battery rule conflicts (#2 is where questions go: Battery "every question ther..." | next: "- Nothing in it is approved or built (its own words)."
- VN:155 | prev: "- Attachments (`handoff-from-squire-2026-11-02-attachments/`, 2 helper transcripts, 2.1 MB" | HIT: "...datory." So research I suggest is done, not offered as a yes/no. My two "research now?" boxes broke this; the gate research was started the same turn...." | next: "- Message 4 (2026-11-02), process refinement for the Battery rule "Plans pass review in th"
- VN:157 | prev: "- Message 4 (2026-11-02), process refinement for the Battery rule "Plans pass review in th" | HIT: "...- GATE RESEARCH RESULT (helper on Sonnet, read-only, 2026-11-02; I spot-checked 5 of its doc citations, hooks.md lin..." | next: "  - Q1 "mitigation for this?": (1) a checklist in the skill, checked by a script against a"
- VN:159 | prev: "  - Q1 "mitigation for this?": (1) a checklist in the skill, checked by a script against a" | HIT: "...(PostToolUse/PostToolBatch reminders after edits; only the "done" check stays at Stop); deny the next edit at PreToolUse when the last edit has no check; lower the cap via `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` (exists, hooks.md:2746; ..." | next: "  - Q3 unmatched prompts: `systemMessage` (documented as "shown to the user", hooks.md:106"
- VN:160 | prev: "  - Q2 "8 is highly wasteful": move each rule to the earliest event that can see it (PostT" | HIT: "...  - Q3 unmatched prompts: `systemMessage` (documented as "shown to the user", hooks.md:1067; UserPromptSubmit allows all JSON fields, 1513; where it shows in the desktop app is UNKNOWN until a live test) plus context te..." | next: "  - Q4 map location: a JSON file only the hook reads costs no context; one pointer line in"
- VN:164 | prev: "- SCOPE CONFIRMED by him, "Copy that" (2026-11-02), to: "I own all harness work, every ite" | HIT: "...- Message 1: design and build a skill-routing gate (his words quoted by that session: "what abt a skill map that triggers whenever you receive a prompt..."); dr..." | next: "- Read in full this turn: that file, lines 202-245 (the gate section). His open questions "
- VN:165 | prev: "- Message 1: design and build a skill-routing gate (his words quoted by that session: "wha" | HIT: "...- Read in full this turn: that file, lines 202-245 (the gate section). His open questions there, verbatim: "mitigation for this?" (proves the skill was opened, not that i..." | next: "- Clash to show him: his earlier ruling on `check_named_skills.py` here, "Never refuse, on"
- VN:166 | prev: "- Read in full this turn: that file, lines 202-245 (the gate section). His open questions " | HIT: "...amed_skills.py` here, "Never refuse, only warn but bring to my attn as a fail close" (unknown /words), vs the gate's "you are blocked from proceeding" (required skills not used), both in the same file. They may fit together ..." | next: "- Standing rule found there, verbatim, now applied in this session: "if you didnt research"
- VN:170 | prev: "- Read in full this turn: that file's lines 21-201 (his answers A1-A11, the Part 0 command" | HIT: "...- The "no mechanism before the Root closes" Gate on this plan's front page is MY proposal; he never approved it. It cannot be used to put off his direct asks ..." | next: "- Message 2: add an enforced end-of-reply check that any text attributed to Jackson appear"
- VN:177 | prev: "- What it means [Inference]: this is the accepted Root in another form. Laban's "premature" | HIT: "... "(mine)" before asking; set the "within a quarter" threshold; drafted the picking-rule details; declared the Gate this plan's rule; demoted the 25 adoptions; ran a `cd` that moved the session's folder without saying; answer..." | next: "- Candidate fixes (NOT decided; each needs his choice after the Root work, per the Gate): "
- VN:178 | prev: "- This session's record (visible part) of me deciding for him: read three skills beyond hi" | HIT: "...- Candidate fixes (NOT decided; each needs his choice after the Root work, per the Gate): (1) a junction list before any plan or action: "what is unclear, and what is not mine to decide"; each line..." | next: ""
- VN:230 | prev: "- Access: I may edit this project's files and Battery's files directly, with a dated backu" | HIT: "...idate, not something to rebuild, and "Is Battery the home" is answered. The ticket "Retire or keep the Rubrix gates" becomes: for each Rubrix gate, what (if anything) Battery replaces it with...." | next: "- Skill-name check (his words): "Never refuse, only warn but bring to my attn as a fail cl"
- VN:231 | prev: "- His words, 2026-11-02: "rubrix is to be shuttered. Battery is the ew system harness" (ty" | HIT: "...ouldn't block. It should just flag to me that there is something wrong with the skill that needs to be investigated. So it's not fail closed in the hook. It's fail closed where if it's discovered, you need to bring it to my ..." | next: "  - So: the name check never blocks; every unknown name reaches him at once. Build must pr"
- VN:233 | prev: "  - So: the name check never blocks; every unknown name reaches him at once. Build must pr" | HIT: "...(`hooks-build/research/source/hooks.md`): `systemMessage` is "Warning message shown to the user" (line 1067); UserPromptSubmit accepts all JSON output fields (line ~1507); `"onFailure": "block"` blocks on a crash while the script exits ..." | next: "- Failing add-ons (Q4): count his use of skills from harnesskit, claude-review-loop, loop-"
- VN:234 | prev: "  - Clash to fix (I own the file now; change needs his yes): `jackson-richards/CLAUDE.md` " | HIT: "...- Failing add-ons (Q4): count his use of skills from harnesskit, claude-review-loop, loop-and-gate-foundation and agent-protocols in his chat records first (read-only), then show him the unused ones to turn o..." | next: "- Phase A, fix 1: remove the `stop-verify.sh` entry from the user-level Stop hooks (his ch"
- VN:302 | prev: "1. **One source of truth.** Every rule he stated is a registry row with his exact quote. N" | HIT: "...2. **Every row has a check or is a declared human gate.** Machine check (hook script), checker-agent check (separate agent plus receipt), or human gate (he approves..." | next: "3. **Every check has test cases taken from his own words** (a message that must fail, one "
- VN:306 | prev: "5. **The loop closes.** Log → report → baseline → fix → measure. The count of rule-breaks " | HIT: "...6. **Builder, checker and doer are three different parties**, and he holds the approval gate. I never grade my own work...." | next: "7. **Rules survive a long session and compaction.** Rules live on disk and are re-injected"
- VN:314 | prev: "Take ONE rule and run it through the loop before adding any second rule. Independent red-t" | HIT: "...- Why: it is checked BEFORE the act (PreToolUse, which can block, hooks.md:991); the docs already show a permission rule that asks first (`"ask": ["Bash(git ..." | next: "- Limit: a hook sees git only inside the text of a Bash command."
- VN:316 | prev: "- Limit: a hook sees git only inside the text of a Bash command." | HIT: "...- Smallest closed loop (cut from eight boxes to four first): an append-only recorder, this one PreToolUse rule, one log file, and a count from the harvest tool. Add the registry once there are three rules, and the l..." | next: ""
- VN:322 | prev: "### Limits (stated plainly)" | HIT: "...t be unsent, so a Stop block forces a rewrite (up to 8 times, hooks.md:2746): prefer blocks before an action (PreToolUse) and warnings over Stop blocks, and use a Stop block only for claims. Some rules cannot be machine-checked an..." | next: ""
- VN:324 | prev: "" | HIT: "...ystemMessage` (3293, 3315); `disableAllHooks` is all-or-nothing (712). So: add a heartbeat file that the next UserPromptSubmit checks and reports in a visible warning; fix the plugin-hook noise first (the self-check banner would be buri..." | next: ""
- VN:326 | prev: "" | HIT: "... skills mid-message; first-word-only reopens the original miss; (b) reuse the built deep-learn-guard's health gate, `hook-events.jsonl` and acceptance grader and Battery's stage map instead of re-inventing; (c) the registry ..." | next: ""
- VN:342 | prev: "- USE: `reasoning-guide` (routes to the right reasoning tool for option comparisons; use a" | HIT: "...- PARTIAL: `agentic-harness:spec-advisor` (advises which external spec system fits and delegates setup to its installer; Battery already has `docs/specs/`, so likely redundant); `agent-harness-construction..." | next: "- NO: `harnesskit:setup` (backs up and rewrites CLAUDE.md and edits `.claude/settings.json"
- VN:351 | prev: "1. **One durable state file for this effort** (long-task-coordinator, rules 1 and 3). Chat" | HIT: "...2. **Gated phases with his review at each gate** (spec-driven-development): Specify, Plan, Tasks, Implement; no phase s..." | next: "3. **His rules in three tiers** (spec-driven "Boundaries"): each rule row in the registry "
- VN:373 | prev: "16. **`verify-rfc`**: "Verify an RFC or design doc against the actual implementation — fin" | HIT: "...17. **`skill-review`**, **`prompt-design`**, **`testing-strategy`**, **`sdlc-qa-gate`**: periodic staleness review of skills (feeds the weekly scan); designing and testing rule text; test layers..." | next: "18. **`adversarial-review`** (several independent model seats attack one plan, then it ask"
- VN:385 | prev: "20. **Determinism ladder** ([verification-asymmetry § model-and-claims], read): determinis" | HIT: "...ffect-discipline § model-and-claims], read): discard, retry, compensate, or irreversible. Irreversible gets a gate BEFORE the act ("confirm before"); reversible can be caught late and retried. Mark each enforcer "blocks" or ..." | next: "22. **Block messages name the broken rule in plain words and leave the repair to the assis"
- VN:408 | prev: "What it supports:" | HIT: "...hem as context, not enforced configuration." and "To block an action regardless of what Claude decides, use a PreToolUse hook instead."..." | next: "- **Which events can block** (hooks): PreToolUse, UserPromptSubmit, Stop, SubagentStop, Pr"
- VN:409 | prev: "- **`CLAUDE.md` is advice, hooks enforce** (memory): "Claude treats them as context, not e" | HIT: "...- **Which events can block** (hooks): PreToolUse, UserPromptSubmit, Stop, SubagentStop, PreCompact, PostToolBatch can; PostToolUse, SessionStart, PermissionRe..." | next: "- **The path-with-a-space failure is a documented troubleshooting case** (plugins/troubles"
- VN:415 | prev: "What limits this harness (the docs' own words):" | HIT: "...imes in a row with no tool call from Claude in between." The hooks guide also says a mod can approve a call a PreToolUse hook blocked when there are no managed settings and no Team or Enterprise `/login`. A PreToolUse timeout "doe..." | next: "2. **Permission rules match command text, not programs:** a deny or ask rule "isn't a secu"
- VN:416 | prev: "1. **Hook enforcement has holes:** "Claude Code overrides a Stop hook after it blocks eigh" | HIT: "...s:** a deny or ask rule "isn't a security boundary around the program" (permissions). So the git rule needs a PreToolUse hook that normalizes the command, with permission rules only as a backstop...." | next: "3. **The desktop Code tab is mostly undocumented for the channels the plan relies on:** wh"
- VN:417 | prev: "2. **Permission rules match command text, not programs:** a deny or ask rule "isn't a secu" | HIT: "... for the channels the plan relies on:** whether `systemMessage` (the user-visible warning) displays for Stop, UserPromptSubmit and PreToolUse, whether SessionStart output or the status line shows, and whether `/mcp` OAuth works there. D..." | next: "4. **Transcripts are internal:** "The entry format is internal to Claude Code and changes "
- VN:421 | prev: "" | HIT: "...top_hook_active` is documented on Stop AND SubagentStop, not Stop only. (5) `systemMessage` is documented for PreToolUse: the docs say to print it as JSON on stdout "to still show the warning on `PreToolUse`" (so the git guard's w..." | next: ""
- VN:423 | prev: "" | HIT: "...Changes to the plan from this check: (a) the first guard for git writes is a PreToolUse hook with permission rules behind it; (b) a test in his real desktop app comes before relying on any warning ..." | next: ""
- VN:432 | prev: "   - **Counts first, no AI (my choice [mine], supported by the keyword-detector result bel" | HIT: "... With only about 400 to 1,250 short messages (median 180 characters) a full read is affordable, so no keyword gate...." | next: "   - **Coding method (audited research):** two phases: open-code a sample so categories ca"
- VN:458 | prev: "     5. **Output, saved only inside `sq-private/`** (git-ignored; tracked files get aliase" | HIT: "...   - **Decision gate (his):** he reads the ranked clusters and picks what gets built first. The first guard becomes the top cluste..." | next: "   - **Privacy:** all processing is local; the reasoning-services tools never receive cata"
- VN:476 | prev: "3. Change `check_named_skills.py` to check only the first word of a prompt: it blocks ordi" | HIT: "...4. Retire or fix the log-only style gates (they write where Claude never sees output)...." | next: ""
- VN:497 | prev: "| Move web-lightning-ui rules out of the global CLAUDE.md, with a dry run in that repo | g" | HIT: "...| Retire or keep the Rubrix gates, one by one | grilling (HITL) | none |..." | next: "| deep-learn-guard: install in Claude Code, replace, or drop | grilling (HITL) | the fold "

## 6. RN notes: every unknown / needs-live-test / not-documented item, per file (file:line)
### earlier_attempts.md (EA)
- 74 What the removed hook displayed to Jackson on 2026-11-04: not found (transcript not read)
- 75 Whether the 2026-11-03T01:42 block came from check_named_skills.py: inferred from identical wording only
- 76 Whether AGENTS.md:75 continues past the cut: read only part
- 99, 144 Five 2026-09-24 conformance/fail-open review receipts not read in full
- 70 Whether refusing tool calls conflicts with "never block": not put to him
- 142 Draft 4 of stage map: not found; 143 results of G1-G8 tests: not found; 145 hooks-build/research/source not read
- 182 Whether any enabled plugin outside settings.json registers a UserPromptSubmit/PreToolUse hook that affects skills: not checked; 183 per-plugin hooks.json not re-read
- 193, 207 side-session-notes folder is empty (0 files)
- 201 No recorded replay of past sessions for false hits/misses (only "6 of 124")
- 208 Transcripts 04d85907, 6af7699a, a4a25b51 not opened
- 265 escape phrase: no ruling; 266 refusal as block/flag/both: no ruling beyond "Both"; 267 proof skill shaped the work: no ruling; 268 replay result: not found
- 198 Skill-loading proof: one run, Haiku only, six non-blocking items; 199 timeouts not tested, desktop tag untested
### prompt_time_hook.md (PT)
- 45 Whether agent_id/agent_type/effort appear on UserPromptSubmit input (fix: log stdin); 46 max prompt size not in docs
- 110 Whether Claude follows the tell: model behaviour; 111 exact system-reminder wrapper text
- 139 Behaviour when two UserPromptSubmit hooks disagree (block vs context)
- 166 settings.md precedence page not saved; 167 plugin hook reload without restart; 168 dedupe when only paths differ
- 188 Whether UserPromptSubmit fires on a Task-tool subagent's prompt; 189 what `prompt` holds on /loop, scheduled, background-report, cross-session turns
- 209 `systemMessage` not guaranteed on UserPromptSubmit (event section silent); 212 where it renders
- 138 whether a timed-out hook's partial stdout is used (docs say discarded)
- 215-221 summary of the above
### skill_matching.md (SM)
- 65 How the model matches a request to a description: no algorithm documented; 66 1,024 vs 1,536 char limit reconciliation; 67 exact size of 1% budget here and which descriptions were dropped; 68 whether plugin skill descriptions drop under the same rule
- 62 overflow likely here (578 rows): check `/context` or `--debug`
- 115 exact `plugin:skill` form in Skill call/permission rule; 116 colon in personal/project skill name
- 160 on-disk layout under ~/.claude/plugins/ (loading.md not saved); 161 multi-line YAML description truncation; 162 whether UserPromptSubmit input includes the skill list (not in fields shown)
- 202 no Anthropic reliability rate for skill triggering; 203 no Anthropic "skill map" pattern
- 262 skill-per-station scoring never run; 263 files not opened (pieces.md, merge-check-spec.md, prep/train-2, addon-review batches, etc.); 264 whether Jackson accepted v0 map / spike-charter questions: not found
- 270-273 summary incl. 273: PreToolUse matcher syntax for Skill not read
### tool_gate_hook.md (TG)
- 33 prompt_id on UserPromptSubmit input; 60 Skill `tool_input` key for the skill name; 61 PostToolUse fires for Skill
- 99 whether the user (not just Claude) sees a JSON deny reason
- 126 matcher negation not documented; 127 no documented safe-to-exempt tool list
- 160 no documented hook-to-hook state channel; 161 PreToolUse prompt_id equals UserPromptSubmit's; 162 ordering of parallel hooks reading/writing a state file
- 189 PreToolUse inside Workflow-spawned agents; 190 agent_id absent or empty in main conversation
- 226 no documented deny-loop cap; 227 onFailure for plugin/skill-frontmatter hooks
- 96, 153 inference: loop and parallel-batch race risk
- 229-238 summary
### testing_hooks.md (TH2)
- 56 exact `--settings` argument forms; 57 headless page not saved; 58 whether `--bare` honours hooks passed by --settings; 59 whether `-p` writes a transcript under ~/.claude/projects/
- 52 combined test-isolation recipe (CLAUDE_CONFIG_DIR + --setting-sources user + --settings): not proven
- 102 transcript row schema undocumented (observed in build 2.1.309 only); 103 hook_started/hook_response events for non-Setup hooks, --include-hook-events; 104 whether `--debug` in -p writes the same file
- 147 no schema for tool_use/tool_result/attachment rows or folder naming; 148 Skill tool_input names only observed; 149 refused-call row for a UserPromptSubmit block not shown
- 178 no documented hook test framework; 179 Skill tool_input exact; 180 hook working directory vs input `cwd`
- 211 restart needs in -p mode (inference); 212 PreToolUse deny-loop cap; 213 text/stop condition when Claude keeps retrying a denied tool in -p; 214 no replay-a-recorded-payload tool
- 218-223 summary
### skill_reuse_and_proof.md (SR)
- 129 /clear effect on an invoked skill; 130 size of the "short note" on identical re-call; 131 post-compaction 5,000/25,000 behaviour with >5 skills; 132 whether numbers apply to manual /compact; 133 how a hook detects compaction; 134 Skill call row field names; 135 typed /skill trace vs model Skill call; 136 Anthropic method to prove skill shaped output (none found); 137 prompt-cache treatment; 138 fork inheriting skill message
- 39, 63, 79 inferences (cost of extra copy; /clear; compaction detection) unverified; 120 84% figure source not opened; 142 source-check list of unopened files

### Deduplicated numbered list: live-test-only unknowns (cannot be settled by reading the saved docs)
Sources in parentheses; "REP" line = REP:103-123 where repeated.
1. Key name for the skill in the `Skill` tool's PreToolUse `tool_input` (seen only as `skill`,`args` in a transcript). (TG:60; TH2:148,179; REP:103)
2. Whether PostToolUse fires for `Skill`. (TG:61; REP:104)
3. Whether `prompt_id` is present in UserPromptSubmit input and equals the one PreToolUse sees. (TG:33,161; PT:45; REP:105)
4. Whether `agent_id` is absent or empty in the main conversation; whether `agent_id`/`agent_type`/`effort` appear on UserPromptSubmit. (TG:190; PT:45; REP:106)
5. Whether UserPromptSubmit fires for a subagent's own prompt. (PT:188; REP:107)
6. What `prompt` holds on /loop, scheduled-task, background-helper-report and cross-session turns, and whether anything tells them apart. (PT:189; EA:111)
7. Whether PreToolUse fires for agents spawned by a `Workflow` script. (TG:189; REP:108)
8. Whether the user (not only Claude) sees a PreToolUse deny reason. (TG:99; REP:109)
9. Whether `systemMessage` shows on UserPromptSubmit, where (before/after prompt), and whether it shows in the desktop app for UserPromptSubmit, PreToolUse and Stop. (PT:209,212; VN:160,417,423; REP:111)
10. Whether repeated PreToolUse denials have a cap, and what Claude does when it keeps retrying a denied tool (use `--max-turns`). (TG:96,226; TH2:196,212,213; VN:159; REP:110)
11. Whether a regex lookahead matcher (e.g. `^(?!Skill$|ToolSearch$).*`) works as an exemption. (TG:126,237; REP:112)
12. How a UserPromptSubmit hook that blocks and one that adds context combine. (PT:139; REP:113)
13. Whether a state file written by UserPromptSubmit/Skill hooks is read correctly by PreToolUse, including the race when `Skill` and another tool are called in one parallel batch (atomic write needed). (TG:153,160,162; REP:114)
14. Whether plugin/skill-frontmatter hooks honour `onFailure` and reload without restart (fix proposed: define hooks in settings.json). (PT:167; TG:227; REP:115)
15. Whether the same handler in user and project settings dedupes when only paths differ. (PT:168)
16. Whether Claude follows the injected tell and calls the named skill first, and how often (compare router pick to first `Skill` call). (PT:110; SM:202; REP:116)
17. Exact system-reminder wrapper text and maximum `prompt` size. (PT:46,111)
18. How much of the skill listing is dropped on this machine, which descriptions, and whether plugin skills drop under the same rule (`/context`, `/doctor`, `--debug`). (SM:62,67,68; REP:117)
19. Exact form of a plugin skill name in a Skill call and permission rule; colon in a personal skill name. (SM:115,116; REP:118)
20. Whether UserPromptSubmit input includes the skill list (fields shown do not). (SM:162)
21. Whether `-p` writes a transcript under ~/.claude/projects/; whether `--bare` honours hooks passed via `--settings`; whether `--debug` in -p writes the same file as `--debug-file`. (TH2:58,59,104; REP:120)
22. Whether the combined isolation recipe (fresh CLAUDE_CONFIG_DIR + `--setting-sources user` + `--settings <router-only file>`) leaves only router hooks. (TH2:52)
23. Whether hook_started/hook_response events exist for PreToolUse/UserPromptSubmit in stream-json. (TH2:103,223)
24. Transcript row shapes (tool_use, tool_result is_error, attachment hook_*) and refused-call row for a UserPromptSubmit block; observed in one build only (2.1.309). (TH2:102,147,149; REP:121)
25. Hook process working directory vs input `cwd`. (TH2:180)
26. Whether each -p run reads current hook settings without restart (inference). (TH2:211)
27. Whether stray stdout from the shell profile breaks the JSON in a real run (not reproduced by a terminal pipe test). (TH2:166,175)
28. What `/clear` does to an invoked skill. (SR:129)
29. Size of the "already loaded" note on an identical re-call. (SR:130)
30. Post-compaction re-attach (5,000 tokens per skill, 25,000 total, newest first) with more than five skills, and whether it applies to manual `/compact`. (SR:131,132)
31. How a hook detects compaction. (SR:133,79)
32. Whether a typed `/skill` leaves the same transcript trace as a model `Skill` call. (SR:135; also typed `/skill` bypasses PreToolUse per PT:180, TG:57)
33. Prompt-cache treatment of the skill message after a miss/compaction. (SR:137)
34. Whether a fork inherits a parent-invoked skill message. (SR:138)
35. Reply-end check unknowns from stage map G1-G8: is the reply on screen before Stop (G1, also whether Stop `systemMessage` reaches him); does `last_assistant_message` include text before earlier tool calls (G2); is the `|| printf` fallback honoured after a failed command (G3); Stop not run on interrupt (G4); does the Stop block cap apply to SubagentStop (G8). (VE/stage-map-draft-3.md:37,38,39,40,44)
36. Whether `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` can be lowered (helper's reading unchecked). (VN:159)
37. Whether any enabled plugin outside settings.json registers a UserPromptSubmit/PreToolUse hook affecting skills. (EA:182,183)
38. What the removed check_named_skills hook displayed on 2026-11-04 and whether the 2026-11-03 block came from it (transcripts unread). (EA:74,75)
39. Proof that a skill "shaped the work": no Anthropic method beyond evals/observation; Jackson has not ruled (R40; his answer BS:22 "sections and quotes and examples ... present and factual" is the closest). (SR:136,95-96; EA:128)
40. How the model matches a request to descriptions; measurable only via `claude plugin eval` with a `tool_used: Skill` grader or skill-creator hit-rate. (SM:65,202)

### Doc-fetch-only (settled by saving a page, then reading; not live tests)
headless + CLI-flags pages (TH2:57); claude-directory page (TH2:147; TH2:220); plugin loading page (SM:160); plugin-evals page (SM:202, SR:136); settings.md (PT:166); how-claude-works/context-window pages (SR:142). Hooks docs themselves were fetched 2026-11-02 and the README says refetch before relying on details (PT:3).

### Not live tests, decisions only Jackson can make (REP:131-145, clashes REP:83-95)
Refuse vs flag (Q5); which tools exempt; gate-failure behaviour; deny cap; helpers' duty; no-map-match behaviour; which prompts get a skill demanded; typed `/skill`; how he is told the pick; map home; map contents; order of work; first scope; flag-vs-block on missing skill; account scope.

## 7. REP (151 lines) headings and traps
Headings: L1 "# Router hooks can tell, but cannot yet gate"; L3 "Bottom line"; L5 "How to read this report"; L7 citation key; L9 "## 1. The "tell" half works through one documented channel, with limits"; L21 "## 2. The "refuse" half is documented, but its trigger is not"; L40 "## 3. What earlier attempts found, and how to test"; L54 "## 4. Jackson's requirements mapped to the facts, and every clash between his answers" (clashes list from L81: 13 items, L83-95); L97 "## 5. What is established, and what only a live test can settle"; L127 "## 6. Open questions for Jackson" (15 questions, L131-145); L147 "## Conclusion".
Traps list = the bullets under "Where a gate fails or traps itself" (L27-36):
1. Deadlock on `Skill`: matcher `*` + `onFailure:"block"` + crashing script refuses the Skill call itself; guard: exclude `Skill`, `ToolSearch`, `SubagentHandback` (L29)
2. Typed `/skill` never reaches PreToolUse (L30)
3. Repeated denial has no documented cap (L31; Stop cap 8, SubagentHandback 3)
4. Parallel calls: Skill and Read together, record race (L32)
5. Helpers: hooks fire inside subagents with `agent_id`; helpers start without parent's skill call; Workflow unknown (L33)
6. Unreachable calls: `@`-referenced files and `EndConversation` never pass PreToolUse (L34)
7. Timeout: timed-out PreToolUse does not block, default 600 s; use `onFailure:"block"` + short explicit timeout (L35)
8. Reaching Jackson: ExitPlanMode, AskUserQuestion, Workflow results, SendUserFile, Artifact, PushNotification have no gate coverage / exemption decision (L36)
Related traps stated elsewhere in REP: a skill with `disable-model-invocation:true` cannot be called via Skill tool so a gate demanding it deadlocks (L38); fail-open default means a crashed hook is silent (L17; plugin hooks exited 127 for days, PLAN:102-104); `additionalContext` at top level is silently ignored (L13); notes' fail-closed inference (exit 2 / onFailure block) contradicts his "flag, not block" rulings (L125).

## Summary: reusable pieces
See the final message.
