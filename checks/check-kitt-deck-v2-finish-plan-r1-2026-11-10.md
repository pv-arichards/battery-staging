# Check of the draft plan "How the KITT deck gets finished" (round 1)

Checker: a separate checker (did not write the plan, did not see the writer's reasoning). Read-only except this file. No git writes, no web requests, no build or test scripts run.
File checked: /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/plans/deck-v2-finish-plan.md (118 lines)
Read in full first: AGENTS.md (battery-harness), CLAUDE.md (jackson-richards), claims-verification SKILL.md, recorded_mistakes.md (Part A in full, Parts B to D read, Part E and F partly).

## VERDICT: FAIL

The plan has 11 blocking items (below). Most quotes are exact. The method is honest about its own limits, but it has wrong facts, no source labels, unexplained technical words, unmarked choices of its own, and no guard for 10 of the 25 mistake kinds.

## 1. Quotes

| # | Quote in the plan (section) | Where I looked | Result | Exact words found |
|---|---|---|---|---|
| Q1 | "What skills do I have on this system ... mistakes of the past are not repeated?" and "How are you going to use the skills ... complete this?" (1) | The request text I was given | Found exactly | Same words |
| Q2 | "no matter how strongly you word it, whether Claude follows that line on a given turn is still Claude's call." (2.2) | sources/s2.txt (best-practices.md per sources.json S2), grep -F | Found exactly | "But no matter how strongly you word it, whether Claude follows that line on a given turn is still Claude's call." |
| Q3 | "If something has to happen every time, make it a hook, a deny rule, or a managed setting." (2.3 and 7.3) | sources/s2.txt, grep -F | Found exactly | "> If something has to happen every time, make it a hook, a deny rule, or a managed setting." |
| Q4 | "Claude marks features as done prematurely." (2.4) | sources/s8.html (S8 effective-harnesses-for-long-running-agents) | Found exactly. It sits in a table of problems and fixes. | "Claude marks features as done prematurely." |
| Q5 | "Before reporting progress, audit each claim against a tool result from this session." (2.5) | sources/s23.txt (S23 prompting-claude-fable-5.md) | Found exactly | "Before reporting progress, audit each claim against a tool result from this session." |
| Q6 | "restate it in the prompt you give Claude when delegating." (2.6) | sources/s4.txt (S4 sub-agents.md) | Found exactly, but the point built on it is wrong (see B2) | "If a rule must, such as "ignore the `vendor/` directory," restate it in the prompt you give Claude when delegating." |
| Q7 | "Separate, fresh-context verifier subagents tend to outperform self-critique." (Fable 5 page) (7.5) | sources/s23.txt | Found exactly | Same words |
| Q8 | "do not use subagents to verify or double-check your own work." (Opus 5 page) (7.5) | sources/s22.txt (S22 prompting-claude-opus-5.md) | Found exactly | "...and do not use subagents to verify or double-check your own work." |
| Q9 | "leave it to do after you finish this slide deck and just do the right thing post compact" (7.3) | jackson-answers-record.md, grep -F | Found exactly (question box "Who it binds", session dbd0ca46) | Same words |
| Q10 | "never review a plan or any work with reviewers launched by hand" (7.4) | AGENTS.md rule "Plans pass review in three rounds at most" | Found exactly | Same words |
| Q11 | "Plan only up to the next decision Jackson must make" (1) | AGENTS.md, same rule | Found exactly | Same words |
| Q12 | "You are over-planning, you're over-engineering" (8, "his words in the record") | grep -F in answers record: 0 hits. Found in session memory/his-words-all.md and in recorded_mistakes.md Part F (2026-11-04T09:34Z) | Found exactly, but not in the answers record the plan names (see note N3) | "You are over-planning, you're over-engineering, and you are taking days to finish what should take a day." |
| Q13 | "jumbled and overriding each other and unreadable" (5) | answers record, his message 2026-11-10 session dbd0ca46 | Found exactly | Same words |
| Q14 | "Ran check_part.py; it passes despite the defects" (2.8) | checks/check-kitt-deck-v2-section-b-2026-11-10.md, grep -F | Found exactly | "Ran check_part.py; it passes despite the defects, so it is not enough." |
| Q15 | Rule and heading names ("Small pieces, never the whole thing at once", "Helpers run on Sonnet or Haiku", "Anthropic's advice wins, with Jackson's approval", memory note "Taste baseline") | AGENTS.md headings, MEMORY.md | Found exactly | Same headings |

## 2. Facts that are not quotes

| # | Statement | Source opened | Result | True value or exact proof |
|---|---|---|---|---|
| F1 | Deck rebuilt at 07:56:43 | stat on kitt-catch-up-slides.html and build.py | Confirmed | Both 07:56:43 |
| F2 | Newest receipt is from 07:43:10 | stat on checks/check-kitt-deck-v2-* | Confirmed | check-kitt-deck-v2-final-r2-2026-11-10.md, 07:43:10 |
| F3 | check-kitt-deck-v2-visual-2026-11-10.md does not exist | ls checks | grep visual | Confirmed | No file with "visual" in checks/ (notes also say its helper hit a 429 limit) |
| F4 | 78 slides | grep count of slide classes in the deck html | Confirmed | 78 |
| F5 | 43 deck receipts | ls checks/check-kitt-deck-v2-* | Confirmed | 43 |
| F6 | "the old tasks/plan.md (11 open boxes)" (7.2) | grep "\[ \]" in tasks/plan.md and tasks/todo.md | WRONG | tasks/plan.md has 10 open boxes; tasks/todo.md has 11. The 11 belongs to todo.md. |
| F7 | "old tasks/todo.md showed 0 ticked boxes" (M8) | grep "[x]" | Confirmed | 0 ticked in todo.md |
| F8 | Planning skill says not to overwrite plan.md without asking (header) | planning-and-task-breakdown SKILL.md | Confirmed | "Never overwrite an incomplete plan." |
| F9 | Approved spec has 10 success criteria; spec says 20px | plans/deck-v2-spec.md | Confirmed | Criteria 1 to 10; criterion 6 "body text at least 20px at each test size (Jackson's pick, open question 8 ...)" |
| F10 | Spec approved | deck-v2-spec.md header | Confirmed | "Status: APPROVED by Jackson 2026-11-10" |
| F11 | 15 skill-rule conflicts in inventory Part 6 | skills_inventory.md | Confirmed | 15 numbered items |
| F12 | "how to review (five different rules)" | Part 6 item 1 | Confirmed (list has five); the item's own heading says "three rules" | Plan matches the list, not the heading |
| F13 | 16px in one design skill, 14px in two others | Part 6 item 9 | Confirmed | typeset 16px; polish and taste-design 14px |
| F14 | Two skills say to commit | Part 6 item 5 | Confirmed | incremental-implementation and spec-driven-development (plus hidden ship-pr) |
| F15 | webapp-testing usable: Python Playwright and its browser installed | inventory "Other facts" | Confirmed | "Python playwright 1.60.0 yes; Playwright Chromium builds ... yes" |
| F16 | playwright-cli: command not installed | same | Confirmed | "`playwright-cli` no" |
| F17 | browser-testing-with-devtools: "needs a browser link (chrome-devtools) this session does not have" | inventory Part 6 item 11 | Overstated | Inventory says "not seen in this session" and lists "no check whether ~/.claude.json or a .mcp.json configures chrome-devtools" under Not done |
| F18 | arrange, typeset, polish, clarify, critique each say to run a /frontend-design setup step first | inventory "Facts shared by the first seven" | Confirmed | "Invoke /frontend-design ... if no design context exists yet, you MUST run /teach-impeccable first." |
| F19 | "that step's file was not found on disk" | same, and inventory Part 2 item 27 | WRONG as written | A frontend-design skill exists on disk (installed official version 1.1.1; also listed as ultrapowers-dev:frontend-design). What is missing is the setup protocol in it ("No 'Context Gathering Protocol' (grep count 0)") and the context file `.impeccable.md` ("not found") |
| F20 | jx-research "used this session; its record check printed PASS, per the helper" | anthropic_long_task_guidance.md line 3 | Confirmed from the notes (not rerun by me). Source says "script check PASS". Same file says the named independent checker did not run | |
| F21 | "about half" of skills read by the inventory's own helpers | inventory headings | Roughly true | 24 helper-read entries against 30 read by the main agent |
| F22 | Both quotes in decision 5 come from different model pages | sources.json S22, S23 | Confirmed | S23 = fable-5, S22 = opus-5 |
| F23 | "I matched 8 of the Anthropic quotes to their saved pages myself" (8) | counted the plan | Count does not match | The plan holds 7 different Anthropic quotes (Q2 to Q8); Q3 appears twice, so 8 appearances. All 7 exist in the saved pages |
| F24 | Jackson's last complaint was the "jumbled" message | last_messages_and_actions.md | Confirmed | "Jackson's very last message was at 07:50:40 local" |
| F25 | Recorded-mistake kind 15 for "check passed while work was wrong" (2.8) | recorded_mistakes.md Part A kind 15 | Confirmed | Row (c) |
| F26 | M6 source "kind 20 cause" | recorded_mistakes.md | Partly | The cause text "The checker scored against my brief's checklist" is in kind 15's cause cell (AUDIT row 29); kind 20 cause cites vector art and skimmed references |
| F27 | 2.7 "plain-word lines added in rounds 1 and 2 made slides too tall in round 3" | Part C "Pattern" | Confirmed, and the plan marks it inferred by the helper | "Pattern worth planning against (inferred from the receipts)" |
| F28 | Spend limit (decision 7) | last_messages_and_actions.md | Real in the notes, but the plan gives no source for it | Notes: helper "ends with the 429 rate_limit error" |
| F29 | Section 3 note: "From NOTES skills_inventory.md, Part 7" | inventory | Confirmed that Part 7 is the step-to-skill table | |
| F30 | Piece 1 step 4: failing receipts exist for sections e, f, g, frame, word list | checks/ | Confirmed | section-e-r3, section-f-part1-r3, section-f-part2-r3, section-g-r3, section-frame-r2, glossary |
| F31 | Train "not confirmed able to finish a run" (4) | inventory: the train's done-test `test_bat_train.py` "not run by me" | Confirmed as untested | |

## 3. Does the plan answer both parts of his question?

- Part 1 (which skills): answered by the table in section 4, with what is usable. One gap: the table is by step, so "what skills do I have" is answered only for the writer's chosen steps; two statements in it are wrong or overstated (F17, F19). Section 1 also says "This file answers the second part," which hides that section 4 answers the first.
- Part 2 (how the past mistakes are kept from repeating, using skills and research): answered by M1 to M10 and section 8. The plan itself says these are written lines, which by Anthropic are weaker than a hook, and it leaves the hook to a decision. The research half is thin: no line says when research is run during the work (for example, a source search before each fix). Only the jx-research row in the table mentions it.

## 4. Guard check: 25 mistake kinds (recorded_mistakes.md Part A)

| Kind | Guard in the plan | Result |
|---|---|---|
| 1 Said done before checked | M1, M2 | Guarded (by a promise) |
| 2 Wrong or remembered number or fact | M2 | Guarded (by a promise) |
| 3 Deck sentence changed meaning | M6, piece 1 steps 3 and 4 | Guarded for piece 1 only; later pieces are one line |
| 4 False "Not stated in the sources" | none | NO GUARD |
| 5 Technical quote without everyday-words line | none | NO GUARD (only spec criterion 9 via the checker, not named in any M line) |
| 6 Slides that do not fit | M5, piece 1 step 2, later "text size in a small window" | Guarded |
| 7 No test for what he asked | M1 ("the command that proves it") only | NO GUARD that ties each test to his quoted words, which AGENTS "Test what Jackson asked for" requires |
| 8 Own decisions unmarked | M9 and the "(mine)" line | Guarded on paper; the plan itself breaks it (B6) |
| 9 Skipped a step | M3 | Guarded (by a promise) |
| 10 Skill not used | M3, section 4 | Guarded (by a promise) |
| 11 Guessing | M2, M9 | Guarded (by a promise) |
| 12 Built without asking | M9, "Change nothing" in piece 1 | Guarded |
| 13 Question asked wrong or already answered | M9 | Guarded |
| 14 Client or convenience, diluted his ask | none | NO GUARD (no line checks that each part of his request can be done in full before starting) |
| 15 Self-review, weak check | M1, M6 | Guarded |
| 16 Too much at once | M4 | Guarded |
| 17 Loops, over-planning | section 8 last bullet: "no guard found yet ... Open." | NO GUARD (admitted) |
| 18 Words he cannot read | M7 mentions "plain words" for helpers only | NO GUARD for the writer's own replies and files; the plan itself breaks it (B5) |
| 19 Handoff or state lost | M8, later handoff line | Guarded |
| 20 Design below his bar | M10, M6 | Guarded |
| 21 Action without his yes | M7 (no git writes, model and effort) | Guarded |
| 22 Blocked himself or failed open | none (M3 says the piece stops and goes to Jackson, but no line says tell him at the top of the reply when a tool or skill cannot run) | NO GUARD (partial at best) |
| 23 Reported own mistakes at length instead of fixing | none | NO GUARD |
| 24 Pointed by line number | none (the plan itself uses none) | NO GUARD for the work (ledger C6 still open, only "bring ... skipped ledger up to date" in a later one-line piece) |
| 25 Shortened quotes or note-taker words as his | none; claims-verification is named only for receipt form | NO GUARD |

Kinds with no guard: 4, 5, 7, 14, 17, 18, 22, 23, 24, 25 (10 kinds).

## 5. Rule breaks

| Check | Result | Exact words |
|---|---|---|
| Jargon not explained in the same sentence | BREAK | "Python Playwright and its browser", "16px" / "14px" / "20px", "Stop hook and gate", "the review train", "Sonnet checker", "model and effort", "Rule: ..." Only "Receipt" and "Hook" are defined at the top |
| Pointer by line number | None found | Plan points by section and rule names |
| Source labels (ˢʳᶜ / ⁱⁿᶠ) | BREAK | The plan contains zero ˢʳᶜ or ⁱⁿᶠ marks. CLAUDE.md "Cite everything ... written right after it"; AGENTS "Only tested, sourced facts" |
| Own decisions not marked "(mine)" and not in section 7 | BREAK | Only "File name and place are (mine)" is marked. Unmarked picks: M1 to M10 as the method; piece 1 goes first; "One fresh Sonnet checker per Part"; the "Usable now?" ratings; which skills serve which step; "Sonnet" for the checkers |
| Numbers or claims with no source | BREAK (small) | "(11 open boxes)" wrong (F6); "8 of the Anthropic quotes" (F23); spend limit with no source (F28) |
| Planned past the next decision | BREAK | Piece 1 steps 3 and 4 launch checkers and use receipts, which depend on decisions 4 and 5 (how work is reviewed; separate checkers), still unanswered |
| A step that cannot be carried out as written | BREAK | Piece 1 step 2: "the screen sizes Jackson named in the record" are not written. They are in the approved spec ("3440x1440 and 2056x1329 are my two sizes"). Step 1: "Run the deck's test file exactly as the last agent did" names no command. |
| Guards that are only a promise | BREAK (admitted) | "Limit of this method, stated plainly: M1 to M10 are still written lines that I follow." |
| Before the first draft, check every fact and run every command | BREAK (disclosed) | Section 9: "I did not open the 43 deck receipts, the skill files, or TASTE.md myself this session" |

## 6. Would this plan stop the writer from calling work done early?

No. Strongest reason: every guard M1 to M10 is a written line that the same agent follows by choice, which is exactly the case the plan quotes Anthropic on (Q2). Nothing blocks the word "done" or a reply; the two-file test in M1 only works if Jackson opens the paths afterward. The enforcement that would make it real (a hook) is deferred to decision 3, and the draft already breaks its own rules before any work starts: it states an unchecked count as fact (F6), draws a wrong conclusion from a source (B2), has no source labels, and leans on helper notes the writer did not open. A plan that cannot follow its own method on page one cannot be trusted to follow it across 78 slides.

## BLOCKING items

- B1. Wrong fact (section 7, decision 2): "replace the old `tasks/plan.md` (11 open boxes)". True: tasks/plan.md has 10 open boxes; tasks/todo.md has 11. Fix: say "plan.md (10) and todo.md (11)".
- B2. Wrong point (section 2, point 6): "Helpers do not get the rules by themselves." The saved sub-agents page says subagents load the CLAUDE.md files and AGENTS.md by default ("every level of the CLAUDE.md hierarchy ... and any `AGENTS.md` files loaded as project instructions"); only Explore, Plan and `omitClaudeMd` agents skip them, and the quote is advice for a rule that "must" reach those. Fix: restate the point as "built-in Explore and Plan helpers skip these files, so restate rules in the brief" and keep M7.
- B3. Wrong fact (section 4, the "arrange, typeset, polish, clarify, critique" row): "that step's file was not found on disk". A frontend-design skill is on disk (official installed 1.1.1 and ultrapowers-dev:frontend-design); what is missing is its setup protocol and the `.impeccable.md` context file. Fix: say exactly that.
- B4. No source labels anywhere in the plan (zero ˢʳᶜ or ⁱⁿᶠ). Breaks CLAUDE.md "Cite everything" and AGENTS "Only tested, sourced facts". Fix: label every claim; mark the helper-note facts ⁱⁿᶠ with the reason, or open them.
- B5. Technical words not explained in the same sentence (Playwright, px sizes, "Stop hook and gate", "review train", "Sonnet checker", "model and effort"). Breaks AGENTS "Plain words only". Fix: explain each in the same sentence.
- B6. Choices of the writer not marked "(mine)": the whole method M1 to M10, piece 1 first, one checker per Part, the "Usable now?" ratings. Breaks AGENTS "You are never the client". Fix: mark each "(mine)" or move it into section 7.
- B7. Piece 1 steps 3 and 4 (hand-launched checkers and receipts) are planned although decisions 4 and 5 are open, and Jackson's rule says "never review a plan or any work with reviewers launched by hand". Fix: stop piece 1 at steps 1, 2 and 5, or put steps 3 and 4 behind decisions 4 and 5.
- B8. Piece 1 step 2 cannot be run as written: sizes not named, though the approved spec names them (3440x1440 and 2056x1329). Step 1 names no command. Fix: write the sizes and the exact command, after running the command once.
- B9. Ten mistake kinds have no guard (4, 5, 7, 14, 17, 18, 22, 23, 24, 25). His question was how these will not repeat. Fix: add a guard line for each, or state per kind "open, no guard yet" with the next action.
- B10. Section 9 admits that the writer did not open the 43 receipts, the skill files or TASTE.md, yet sections 3, 4 and 5 rest on them without any ⁱⁿᶠ mark. Breaks "Check it before you say it" and AGENTS "Plans pass review ... check every fact it states". Fix: open them, or mark each dependent claim ⁱⁿᶠ with the reason.
- B11. The method itself is only a promise (the plan says so), and the one guard that would not be a promise (a hook, decision 3) is not built; the plan therefore does not yet answer how the mistakes stop. Fix: put to Jackson, as a multiple-choice question with Anthropic's advice quoted, whether to build the hook before piece 1 (rule "Anthropic's advice wins, with Jackson's approval").

## Non-blocking notes

- N1. F17: "does not have" the chrome-devtools link is stronger than the inventory's "not seen in this session"; the config files were not checked. Fix: write "not seen".
- N2. F23: "8 Anthropic quotes" is 7 different quotes (8 with the repeat). Fix: say 7.
- N3. F12 and Q12: "his words in the record" for the over-planning quote points to the answers record, where it is not; it is in memory/his-words-all.md. Fix: name that file.
- N4. F26: M6's source should name kind 15 for the "checker scored against my brief's checklist" cause.
- N5. F20: the jx-research record says its named independent checker did not run; the plan quotes only "PASS". Fix: add the caveat.
- N6. Section 1 says the file "answers the second part", but section 4 answers part one. Fix: say both.
- N7. Piece 1 step 3 says one checker per Part, while M4 says one checker run covers one file; the deck is one file. Fix: say that each run covers one Part of the one file and state it as the writer's choice (mine).
- N8. Section 7 lists decisions but not as multiple-choice questions with options, pros, cons, fixes and sources (the jx-query form). Fix: send them through the question box one at a time.
- N9. Part 6 item 1 in the inventory has the heading "three rules" over a list of five; the plan used five. Fix: none for the plan; fix the inventory.
- N10. Research half of his question is thin: no line says when a source search runs during the work. Fix: add a step in M3 that fetches the source before each fix.

## What I tried to break

- Grepped every quote with grep -F against the saved page it names (15 of 15 found; one overextended in meaning, Q6).
- Counted open boxes with grep in both task files (found the swapped count).
- Opened the saved sub-agents page around the quote to check the plan's conclusion (it did not hold).
- Checked file times with stat (held).
- Counted slides, receipts, criteria (held).
- Looked for line-number pointers and for source labels (none of the first, none of the second).
- Checked the plan's claims about skills against the inventory text, including the frontend-design disk finding (one wrong, one overstated).
- Mapped each of 25 kinds to a plan line by reading, not by keyword.

## Not done

- I did not rerun jx-research's record check (F20); I relied on the notes line.
- I did not open the 43 deck receipts one by one; I opened only those cited in the plan's step 4 (headers) and the section-b receipt for Q14.
- I did not read Part E and F of recorded_mistakes.md past the first 60 messages shown; they are not cited by the plan except the "over-planning" quote, which I located by grep.
- I did not open TASTE.md or the skill files themselves; I checked the plan's skill claims against the inventory text and one skill file (planning-and-task-breakdown).
- I did not check whether a chrome-devtools connection is configured in ~/.claude.json (N1).
- I did not check the "about half" figure beyond counting inventory headings (F21).
