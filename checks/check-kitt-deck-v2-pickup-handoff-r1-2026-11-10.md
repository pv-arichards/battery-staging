# Check, round 1: resume test of the KITT deck pickup handoff and compact prompts

Checker: fresh Sonnet helper (high effort), read-only, did not write the handoff. Date: 2026-11-10 (run about 18:05 to 18:15 local).
Opened only the "After" prompt first, then every file it names, in its order.
Short names: S = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions ; H = S/handoff ; D = S/reports/deck-v2 ; P = D/pickup-2026-11-10 ; NOTES = /Users/andre.richardson/Documents/jackson-richards/research_notes/KITT deck handoff status ; JR = /Users/andre.richardson/Documents/jackson-richards.
Files checked: H/COMPACT-PROMPTS-2026-11-10-pickup.md (two prompts), H/HANDOVER-2026-11-10-pickup.md (handoff), H/STATE-BRIEF-2026-11-10-pickup.md (brief).
Not done by me: the "git" write commands, build.py, web requests, Glean/Slack/Teams/Confluence tools. I ran the harvest command with its output sent to my scratchpad instead of the project (see item 2), so the project's his-words file was not overwritten.

Marks: ˢʳᶜ = I opened it or ran it this turn. ⁱⁿᶠ = not checked; the reason and a fix follow it.

## Verdict: FAIL

A future agent could not resume with nothing lost and nothing guessed. Eleven blocking items (list below). The numbers, quotes and most paths are right; the failures are a wrong statement about a helper (now stale, the note exists), missing pointers to the approved spec and the recorded mistakes, a recheck step with no working command, a Before prompt that cannot stand alone, an unnamed "7 channels" stop, a clash with JR/CLAUDE.md, and unwritten plan changes and answers.

## 1. Paths (ls)

| Path | Result |
|---|---|
| All of D (kitt-catch-up-slides.html, parts/glossary.py, parts/section_e.py, tests/test_slice.py, snapshots/, build.py) | exist |
| P/ (pictures, look-here.html, receipts-recheck, what-is-still-wrong.md, fix1-red-r2.txt, fix1-green-r2.txt, fix1-before-after.html, how-sources-were-read.md, README.md, pictures-after-fix1, take_pictures.py, run-full.txt) | exist |
| P/fix1-red.txt, P/fix1-green.txt (named in README only) | exist |
| 4 files in D/snapshots with "before-pickup-fix1" in the name | exist (count 4) |
| JR/reports/KITT deck handoff status.md; NOTES and its files (skills_inventory, recorded_mistakes, anthropic_long_task_guidance, plans_tasks_handoff, last_messages_and_actions, build_state, sources/, glean_and_sources_on_disk.md) | exist |
| NOTES/existing_refresh_machinery.md | MISSING when I first looked (about 18:06; `find` over JR found no file of that name), as the handoff says. At a re-check about 18:13 it EXISTS (73,890 bytes, written 18:08, ends with "# NOT DONE (files I did not read in full, and why)") ˢʳᶜ. So the handoff's "run it again" is now wrong: a rerun would overwrite a finished note. |
| JR/checks/check-kitt-deck-v2-finish-plan-r1-2026-11-10.md, ...-pickup-fix1-2026-11-10.md, ...-pickup-fix1-r2-2026-11-10.md | exist |
| S/memory/his-words-all.md, S/tasks/plan.md, S/tasks/todo.md, S/plans/skipped-ledger.md, S/plans/deck-v2-finish-plan.md, its .before-r1fix copy | exist |
| H/HANDOVER-2026-11-10-0532.md, H/COMPACT-PROMPTS.md | exist |
| B/AGENTS.md, JR/CLAUDE.md, B/tools/harvest_his_words.py, B/tools/check_named_skills.py, B/pv-engineering/squire-dashboard/backend (B = JR/pv-arichards/battery-harness) | exist |
| JR/workspace/research/2026-11-10-what-does-anthropic-official-guidance-sa/record.md | exists |
| the answers record R (jackson-answers-record.md) | exists; the entry starting `On "Who decides a piece of the deck is done?"` begins with the words `- On "Who decides a piece of the deck is done?"` ˢʳᶜ |
| /var/folders/5n/ljx_sq2j0rz6pk1kjk_5rnnw0000gn/T/HANDOVER-2026-11-10-pickup.md | exists; `diff` against H copy prints nothing (same) |
| JR/TASTE.md, JR/PROFILE.md, JR/HANDOFF.md | exist (see blocking item 7 for HANDOFF.md) |

## 2. Commands (every output below was run by me this turn, ˢʳᶜ, unless it says otherwise)

| Command (as the prompt gives it) | Result |
|---|---|
| `python3 -I .../harvest_his_words.py "S/memory/his-words-all.md"` | NOT run as written, because it overwrites a project file and I am read-only. Ran it with the output path changed to my scratchpad: first line `2830 messages; read 4006 of 4006 logs (the rest unchanged)`, report says 0 damaged lines, 0 skipped logs. The handoff says 2825 messages; the difference of 5 is probably new messages since 18:01 ⁱⁿᶠ (I did not list them; fix: compare the newest headers of the two files). |
| `cd D && python3 tests/test_slice.py kitt-catch-up-slides.html --full \| tail -1` | `SUMMARY: 12 passed, 0 failed` (matches the handoff) |
| `shasum` of the deck | `c8e5f8424a9f24f42943b02bc644e0a8f96559a8` (matches; the first 16 characters match the brief) |
| `git -C B branch --show-current` | `chore/setup-supermatt-10x` (matches) |
| `git -C B log -1 --oneline` | `199f636 fix(skills): push feature branch, route tickets through implement and ship-pr, gate merge on verification, add licences` (matches) |
| `git -C B status --short` | `M AGENTS.md`, `M README.md`, `M docs/agents/issue-tracker.md` plus 70 untracked lines (matches). Note: the prompt writes this as the shorthand "branch --show-current, log -1 --oneline and status --short", not three full commands. |
| `pgrep -fl server.py` | prints the claude-observer.py line, because "server.py" also matches inside "observer.py" (the pattern's dot matches any character); exit 0. The prompt expects this ("only an unrelated claude-observer.py ran"), so it is a true match but a confusing command. |
| `pgrep -fl vite` | no output, exit 1 (matches) |
| "open pull requests" | NO COMMAND GIVEN. I tried `gh pr list -R pv-arichards/solemn --state open` (the Battery repo's own remote): `GraphQL: Could not resolve to a Repository with the name 'pv-arichards/solemn'`. `gh pr list -R ps-p0/Planview.Capabilities --state open --limit 3` works and shows PR 93 updated 2026-11-10T22:16:37Z. |
| `gh auth status` | last lines: `Logged in to github.com account drerichards (keyring) ... Active account: false` (pv-arichards active: matches) |
| `which -a glean` | `glean not found` (matches) |
| `python3 tools/check_named_skills.py --help` | prints a JSON "block" line, `JSONDecodeError` (matches the handoff: --help errors) |
| `python3 tools/check_named_skills.py --text "/handoff /supermatt:handoff"` | `found /handoff: ...` and `found /supermatt:handoff: ...` (matches) |

## 3. Quotes of Jackson (grep -F, word for word, run by me ˢʳᶜ)

All quotes in the handoff, brief and prompts were found exactly. None shortened with "..." or changed. Where found (PLAN = deck-v2-finish-plan.md, R = answers record, W = S/memory/his-words-all.md, A = B/AGENTS.md):

| Quote (start) | Found in |
|---|---|
| "you need to be outsourcing menial work ... report to me." | W, A (rule "The main agent plans, delegates, reviews and reports"). NOT in PLAN or R (the handoff says this correctly). |
| "then loop iteratively over your update of your state ..." | W only (same message as above). |
| "You may start, but also realize ..." (full) | PLAN, R, W |
| "Interface with the Glean CLI. ..." (full) | PLAN, R, W |
| "These will be repeat processes ..." (full) | PLAN, R, W |
| "idu. say what you need to say in as few words as possible" | PLAN, R, W |
| "Say what you need to say in as few words as possible." | R, W, A |
| "Stop using line numbers when information can change at any moment" | R, W, A |
| "leave it to do after you finish this slide deck and just do the right thing post compact" | PLAN, R, W |
| "dont access teams channels, just grab meetings notes and transcripts to keep me always in the know" | W only (the handoff says "not in PLAN or R": correct). It is an older message (about Squire's dashboard), not about this deck. |
| "You, by looking", "Keep it", "Scrolling is fine", "Yes, make them", "Who decides a piece of the deck is done?" | PLAN, R, W |

Flag: the Before prompt calls the objective "Jackson's objective ... word for word", but the objective text is the writer's paraphrase, not his words (see 4a).

## 4. The resume test

| Q | Answer | Where / the words |
|---|---|---|
| a. Overall goal in his words | ANSWERED BUT NOT IN HIS WORDS | Handoff "Objective": "Finish the KITT catch-up slide deck ... without repeating recorded mistakes ..." marked ⁱⁿᶠ (from the state brief), a paraphrase. His own words are in PLAN section 1 ("What skills do I have on this system that's going to allow you to properly finish this ...") and PLAN top lines; the Before prompt says "word for word" over a paraphrase. |
| b. What is finished, with proof paths | ANSWERED | Handoff "What Was Done": pickup report, notes, piece 1 (P/pictures, P/look-here.html, P/run-full.txt), rechecks (P/receipts-recheck, P/what-is-still-wrong.md), fix 1 (P/fix1-red-r2.txt, P/fix1-green-r2.txt, JR/checks/...fix1-r2...md). I confirmed each path exists. Fix 1 is "NOT done until he says so" (said clearly). |
| c. What waits on him, order, form | PARTLY ANSWERED | Five open questions in "Open Questions"; order stated only for 1 then 2 ("Next Steps" item 5). Order of 3, 4, 5 is not stated. Form: handoff says "one per message, multiple choice, in the question box (jx-query form)"; the brief adds "recommended option last"; number of options (2 to 4), the five field words (How it works / Pros / Cons / Fixes / Source) and "no Decide later" are only in the jx-query skill (not on the After prompt's read list). In R, two of his answers came through the question box ("You, by looking" and the Glean reply) and three through the next-step box ("Keep it", "Scrolling is fine", "You may start..."); the handoff does not say which box fits which question. |
| d. May do / must not; one-time permissions | PARTLY ANSWERED | "Stops Jackson gave" and "What he has already allowed" list the stops. One-time scope is stated only for the red-team "yes" ("one run on the plan only") and in PLAN ("Yes, make them": "piece 1 steps 1 and 2 only"). The handoff lists "Yes, make them" without that scope and writes "Fix work may start" as a standing permission although he was asked about one fix ("Start fixing, first the wrong "Not stated" labels in Part 2?"). The "7 channels" are never named (blocking item 6). |
| e. Next action, and the one after | PARTLY ANSWERED | "One concrete next action": run the missing helper, then read the Glean note. Not startable with no thought: the exact brief is not saved anywhere but the old helper's own transcript; "his repeatable-routine skills" are not named; and the helper it names had already finished or was about to (blocking items 1, 2). The Glean note is already on the After prompt's read list (step 1(g)), so step 5 "read ... in full" repeats it. After that: "Next Steps" 3 (a helper writes the Glean map, "where every session can find it" is not said). |
| f. Helpers running, brief, how to tell | NOT ANSWERABLE | Handoff says the refresh helper "did not finish". It was in fact still running at 18:05 to 18:09 (its transcript grew from 2,505,295 to 2,693,150 bytes between my looks; last change 18:09:27) and then finished: its meta file now says `"finished":true` and its note was written at 18:08 ˢʳᶜ (blocking item 1). No agent id, no transcript folder, no way to tell "finished" is given; the brief to re-run is not saved. The Glean helper finished and its note exists (right). |
| g. How to fix the deck safely | PARTLY ANSWERED | Given: "D/build.py rewrites the deck file: copy it to D/snapshots/ first"; tests command; receipts go to JR/checks; done = his look; "test first, fresh check, then his look". Missing from the handoff: the build command (`python3 build.py`, only in build.py's first line), which file holds which slide's words (only glossary.py and section_e.py are named; parts/section_b..i.py, content.py and parts/README.md are not), the pictures command (`python3 take_pictures.py <html> <out-folder>`, only in that script), the snapshot name pattern to copy. what-is-still-wrong.md does say "Whether a fresh build makes the same file" is not checked, but nothing says to test that before building. |
| h. Slack, Teams, Confluence, GitHub, Glean reach; his words on Glean and routine | ANSWERED | Handoff "Blockers" and glean_and_sources_on_disk.md Parts 3 and 4: gh works; glean_default works with `_user_goal`; Slack/Teams/Confluence/calendar not reachable from this session; no `glean` command; his two quotes are in "Key Decisions". Gap: how to check the session's connectors (`mcp__ccd_connectors__session_connectors_status`) is only in the brief and the Glean note, not in the handoff's steps. |
| i. His standing rules; last working rule | ANSWERED | Handoff "Stops Jackson gave" plus AGENTS.md (read via step 1(a)). Last rule: "you need to be outsourcing menial work ..." (handoff "Working rule he gave last"). |
| j. Out-of-date files | PARTLY ANSWERED | Handoff names: the old HANDOVER-2026-11-10-0532.md, old COMPACT-PROMPTS.md, S/tasks/plan.md, S/tasks/todo.md, and the README line. Not named: the PLAN's own status line and section 3 M1 text (see section 5), P/README.md's mention of fix1-red.txt/fix1-green.txt (round 1 files; r2 files are the proof), skipped-ledger.md (only item 7 says to update it), and JR/HANDOFF.md (Sep 24, see blocking item 7). |
| k. Tried and failed | ANSWERED | Handoff "Failed attempts and how they ended" (5 items). Gap: the 25 recorded mistake kinds (NOTES/recorded_mistakes.md) are not pointed to (blocking item 3). |
| l. What the future agent does NOT know | see list in section 4b | |

### 4b. Everything the future agent would have to guess or stop and ask about

1. Whether the "Map existing refresh machinery" helper is still running or done (it was running at 18:05, finished by 18:13 and wrote its note: see blocking 1).
2. The exact brief to give it if it must be re-run; which "repeatable-routine skills" it should read.
3. Where the approved spec is and what its 10 success criteria are (S/plans/deck-v2-spec.md is not named).
4. Where the 25 recorded mistake kinds are (NOTES/recorded_mistakes.md).
5. Which repos to check for open pull requests, and with which command; Battery's remote does not resolve.
6. Which Slack channels are "his 7" (names in P/how-sources-were-read.md: #team-kitt, #2030-policy-engine-arch, #2030-policy-engine-pm, #2030-policy-engine-ux, #p1-kitt-cat-key, #p1-pd-pm-all, #scotty-ai-orchestration), and that the earlier session already read one thread and a file from #temp-p1-get-app-running (outside those 7) at 05:27, which bears on open question 2.
7. Whether to read JR/HANDOFF.md, which JR/CLAUDE.md says to read "in full before doing any work" (the After prompt is silent).
8. "Search it for anything about the work" (After step 2): no search words given for a 3.9 MB file of 2830 messages.
9. The order in which to ask open questions 3, 4, 5.
10. The build command, the pictures command, and which parts file holds which Part's words.
11. Where the Glean map is to be saved ("where every session can find it").
12. Whether Teams chats may be read: his old rule "dont access teams channels, just grab meetings notes and transcripts" against his newest "interfacing with Slack, Confluence, Microsoft Teams, and GitHub" and the older "read-only ... Teams ... allowed". The handoff lists all three and flags no conflict.
13. PLAN section 7 item 6 (accept the section-file route or not) is an open decision that the handoff and brief leave out (section 5).
14. What "coordinator", "next-step box", "question box", "Stop hook and gate", "receipt", "review train", "fingerprint" mean (jargon, see section 7).
15. Whether the Glean desktop app has a command-line mode: the handoff says "not checked" and gives no fix.
16. Which of the 8 fix-1 slides to show him, and in which tool: only "P/fix1-before-after.html" (named in Important Files; fine).

## 5. Disagreements (both sides quoted)

| # | Side A | Side B |
|---|---|---|
| 1 | Handoff "Blockers": "That helper did not finish; run it again". After prompt 1(g) and Before prompt: "its helper must be rerun". | Brief "State at handoff": "Two helpers were still running when this was written". Record: the helper "Map existing refresh machinery" (agent a9f66491525c8a415, model sonnet, effort high) had no `"finished":true` in its meta file at 18:08 and its transcript grew (2,505,295 to 2,693,150 bytes, last change 18:09:27); by 18:13 the meta says `"finished":true` and NOTES/existing_refresh_machinery.md exists (73,890 bytes, 18:08) ˢʳᶜ. So the handoff was wrong when written, and the note now exists. |
| 2 | README in P: "`fix1-before-after.html`: the 7 changed slides". | The page itself: "Fix 1: wrong "Not stated" labels, Part 2 (8 slides)"; PLAN and handoff: "8 slides changed". Confirmed: the README says 7. The handoff tells the next agent to fix the README line; it is not fixed yet. |
| 3 | README also names `fix1-red.txt` and `fix1-green.txt`. | PLAN, handoff and brief cite `fix1-red-r2.txt` ("11 passed, 1 failed") and `fix1-green-r2.txt` ("12 passed, 0 failed") as the proof. Round 1 files exist but are superseded. |
| 4 | PLAN section 7 lists open decisions 2, 4, 5, 6, 7 (6 = "The section-file route the last agent took in place of the planned content map: accept or not."). | Handoff "Open Questions" item 5 and the brief item 4 list only where the plan lives, how work is reviewed, the checker clash and the spend limit (2, 4, 5, 7). Decision 6 is dropped. |
| 5 | PLAN status line: "Status: DRAFT. Not approved. Nothing in it has started." and "Fixed so far: B1, B2, B3 ... Still open: B4 to B11". | Handoff: piece 1 and fix 1 are done; "B4, B5, B6, B8, B9, B10 edited but not re-read by a fresh checker" (PLAN section 9 agrees with the handoff). PLAN section 3 M1 ("A piece is 'done' only when two things exist as files ...") against his answer "You, by looking" (PLAN top line: "Effect: M1 changes"). PLAN section 5 step 1 still says the test command "has not [been] run". |
| 6 | Handoff "What he has already allowed": "Read-only reading of Slack, Teams, GitHub, Confluence and Glean for this work". | Handoff "Stops": "dont access teams channels, just grab meetings notes and transcripts". Glean note: the earlier session ran `teams_list_chats` and `chat_message_search`. Unflagged. |
| 7 | Handoff says "His words rebuilt: ... 2825 messages". | My run now: 2830. Not a conflict, newer. The After prompt reruns it, which is right. |
| 8 | After prompt step 1(a): read JR/CLAUDE.md "in full". | JR/CLAUDE.md first line: "Read `HANDOFF.md` in full before doing any work" (a Sep 24 Cowork handoff, unrelated). The After prompt neither says read nor skip it. |
| 9 | Handoff "Key Decisions": "Fixes may start". | The question he answered was only about fix 1 (PLAN top: "Start fixing, first the wrong "Not stated" labels in Part 2?"). |

## 6. Battery's ten "ready to compact" checks

| # | Check | Verdict | Evidence |
|---|---|---|---|
| 1 | His-words file rebuilt by harvest_his_words.py | holds at writing, stale by 5 messages now | S/memory/his-words-all.md.report.json: `"messages": 2825 ... "complete": true` ˢʳᶜ; my run gives 2830 ˢʳᶜ. The After prompt reruns it. |
| 2 | Everything he said about the work is in its spec or plan, or recorded as later/dropped | does not hold | His newest message (working rule and "then loop iteratively ...") is in neither PLAN nor R (grep count 0 in each). It is in AGENTS.md (rule part) and W. The "dont access teams channels" quote is only in W. |
| 3 | Every project check reports zero problems | cannot tell | The handoff states no run of any source/quote/private-word/reference check script. Only the deck test (12 passed) is shown. Fix: run and list them. |
| 4 | Newest changes read by a fresh reviewer, nothing blocking | does not hold | Handoff: "Not run, so incomplete: ... check 4". PLAN edits B4 to B10 are unchecked. |
| 5 | Nothing waits on him but approval; no unflagged conflict | does not hold | He must sign in to Slack through /mcp (an action, not approval); the Teams conflict (section 5, #6) is unflagged. |
| 6 | A fresh agent could resume from the handoff alone, checked by a separate reviewer | does not hold | This receipt is that check and it fails. |
| 7 | His rules, taste, lessons in files every session reads | holds in part | AGENTS.md has "Fewest words", "The main agent plans, delegates, reviews and reports". The "recommended option last" rule is in the jx-query skill only; the Teams-notes-only rule is in no always-read file (grep "teams" in AGENTS.md: no hit). |
| 8 | Nothing needed lives only in a temporary folder | does not hold | The fix-1 round-2 receipt names its evidence (altered test copies m1_ to m11_ .html) only in the scratchpad `/private/tmp/claude-501/.../scratchpad/` ˢʳᶜ. (The handoff copy in /var/folders is a duplicate; fine.) Separate point, rule "Everything lives in the workspace": the refresh helper's brief lives only in its transcript under ~/.claude/projects (see blocking 2). |
| 9 | No helper still editing files | holds now, was not true at writing | At 18:05 to 18:09 the refresh helper was still running (it writes only its own notes file, allowed for this check); at 18:13 its meta says `"finished":true` ˢʳᶜ. The handoff is wrong about it (blocking 1). My own helper writes only this receipt. |
| 10 | Active plan records every answer and every finished step | does not hold | PLAN lacks his newest message; PLAN status line stale; the Glean helper's finish and note are not in PLAN. |

## 7. Rule breaks inside the handoff and prompts

- Jargon not explained in the same sentence: "fingerprint" / `shasum`, "Playwright", "receipt(s)", "Stop hook and gate", "review train", "effort", "Sonnet/Haiku", "helper", "question box", "next-step box", "coordinator" (this session's main agent; clashes with jx-query's "Coordinator" level), "/mcp" and "connector", "red-team tool" (partly explained), "glean_default server". PLAN defines some of these; the handoff, which must stand alone, does not.
- Pointers by position: "the plan, whose top lines hold his answers word for word" (After 1(d)); "top lines = his answers" (handoff Important Files). They name a place that moves when lines are added. Better: "the paragraphs that start `Answers from Jackson:` through `Written 2026-11-10 by the agent picking up`". No line numbers found.
- Statements with no mark: all "Key Decisions" bullets (the header sentence covers them; I verified them), "Open Questions" 1 and 3, "Next Steps", the Before prompt's facts ("the deck has 12 passing tests", "existing_refresh_machinery.md is missing"), the After prompt's "he is never wrong about what he asked for" (found nowhere in AGENTS.md, CLAUDE.md, the memory notes or his-words-all.md; an invented sentence).
- Writer's own choices not marked "(mine)": "Sonnet, high effort" for the re-run; the order "ask question 1, then 2"; "(Squire's refresh code first)"; "Fix work may start" (a wider reading of "You may start").
- Passwords, keys, tokens: none found (token digits are shown as `gho_****` only in my own gh output, not in the handoff). Personal data: the handoff and brief name two GitHub accounts (pv-arichards, drerichards) and the company Glean address `planview-be.glean.com`; no secret, but Battery's handoff rule says "no ... personal data". Fix: say "two GitHub accounts, the first active" and point to the Glean note for the address.
- Doubts with no fix: "whether it has a command-line mode was not checked" (Glean app); "Open pull requests: not checked".

## 8. Each prompt alone

- Before prompt (pasted alone as the /compact instruction): tells a summarizer what to keep and what to drop (good). Breaks: "Keep the handoff path above and the order to read files (After prompt)": the handoff path is not inside the pasted text (it sits in lines above the "Before" heading) and the After prompt is not included. It calls a paraphrase "word for word". It says the helper "must be rerun" (wrong, blocking 1). It does not keep: the 7 channel names, the Teams stop, the "recommended option last" form, the approved-spec path, the helper's agent id. The "Questions for you" ending rule is not carried.
- After prompt (pasted alone): full absolute paths throughout; no "see above". Breaks: the open-pull-request recheck has no command and no repo; the Battery git recheck is written as shorthand, not three runnable commands; `pgrep -fl server.py` matches "observer.py" so it prints a line (the prompt explains it, but the command is wrong as written); step 5 repeats the Glean-note read from 1(g); no word about JR/HANDOFF.md.

## BLOCKING list (each with its fix)

1. Wrong and now stale statement about the refresh helper. Files: handoff ("Blockers", "Next Steps" item 2, "Important Files" row for existing_refresh_machinery.md, "One concrete next action"), After prompt 1(g) and 5, Before prompt ("its helper must be rerun"). Fact ˢʳᶜ: when written (18:05) that helper (`a9f66491525c8a415`, "Map existing refresh machinery", Sonnet, high) was still running, not failed; by 18:08 it had written NOTES/existing_refresh_machinery.md (ends with "# NOT DONE") and its meta file says `"finished":true`. Fix: replace "did not finish; run it again" in all those places with: "Check NOTES/existing_refresh_machinery.md. If it exists and ends with a '# NOT DONE' list, read it in full and send back any item on that list; do NOT rerun. If it is missing, look at /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/f8bf541e-d670-4ac4-bffa-9bcd9ee20a16/subagents/agent-a9f66491525c8a415.meta.json: `"finished":true` with no note means rerun; no `finished` means still running, wait. Never run two at once: both write the same file." Also change "One concrete next action" (it should now start with reading that note, then the Glean note).
2. Helper briefs are not saved, so no helper can be re-run exactly (for example if its "Not done" list needs a second pass). File: handoff "Next Steps" item 2. Fix: save the helper's exact brief (the first message in the transcript file named above) as H/helper-brief-existing-refresh-machinery.md and name that path in the handoff and After prompt; name the "repeatable-routine skills" it must read; do the same for the Glean helper (probably agent a283b41f2b78e7a3e, description "Read Glean plugin in full", finished; ⁱⁿᶠ, I did not confirm it wrote glean_and_sources_on_disk.md) so it can be re-run.
3. The approved spec and the recorded mistakes are not pointed to. Files: handoff "Important Files", After prompt step 1. Fix: add S/plans/deck-v2-spec.md ("Status: APPROVED by Jackson 2026-11-10"; it holds the sizes, 20px text and the "Success criteria" section the deck is judged by) and NOTES/recorded_mistakes.md (25 kinds; the objective is "without repeating recorded mistakes") with one line each saying why to read it and in what order.
4. The recheck step "open pull requests" has no command and the obvious repo fails. Files: After prompt step 3, handoff "Repository state". Fix: write the exact command(s) and repos, for example `gh pr list -R ps-p0/Planview.Capabilities --state open --limit 20` (works today), and state which other repos count; remove or correct any mention of Battery's own remote (`pv-arichards/solemn` does not resolve). Write the three git commands in full, each with `git -C <path>`, and use `pgrep -fl "observer|vite"` or say the observer line is expected, instead of `server.py`.
5. Before prompt cannot stand alone. File: H/COMPACT-PROMPTS-2026-11-10-pickup.md, "Before" section. Fix: inside the Before text, write the full handoff path, the full path of the After-prompt file, and the full state-brief path; replace "Jackson's objective ... word for word" with his actual words from PLAN section 1 plus the label "(summary, not his words)" for the paraphrase; add: the 7 channel names, the Teams stop, "recommended option last, 2 to 4 options", the approved-spec path, the helper agent id and its running state.
6. "His 7 channels" are never named, and open question 2 hides a fact. Files: handoff "Stops Jackson gave" and "Open Questions" item 2. Fix: list the 7 (#team-kitt, #2030-policy-engine-arch, #2030-policy-engine-pm, #2030-policy-engine-ux, #p1-kitt-cat-key, #p1-pd-pm-all, #scotty-ai-orchestration; source P/how-sources-were-read.md, "1. Places read") and add that the earlier session already read one thread and the file "Using facts.html" from #temp-p1-get-app-running at 05:27 (same source), so he is asked about reading more, not first-time reading.
7. JR/CLAUDE.md clash. File: After prompt step 1(a). JR/CLAUDE.md says "Read `HANDOFF.md` in full before doing any work" (a Sep 24 Cowork handoff, unrelated). Fix: add one sentence to the After prompt naming JR/HANDOFF.md and saying read it or skip it; the writer must settle that with a source or put it to Jackson.
8. His newest message is in neither PLAN nor R, so Battery checks 2 and 10 fail. File: S/plans/deck-v2-finish-plan.md (top paragraphs that start "Answers from Jackson:"). Fix: add his message "you need to be outsourcing menial work ... report to me." and "then loop iteratively over your update of your state ..." word for word, dated 2026-11-10, session f8bf541e; same for R (the answers record).
9. PLAN is stale in three places. File: deck-v2-finish-plan.md. Fix: change "Status: DRAFT. Not approved. Nothing in it has started." to state that piece 1 and fix 1 are made; mark section 3 M1 as replaced by his answer "You, by looking"; change section 5 step 1 (it says the test command has not been run) to the command and its output.
10. PLAN decision 6 is missing from the open questions. Files: handoff "Open Questions" item 5 and the brief. Fix: add "6. The section-file route the last agent took in place of the planned content map: accept or not." (PLAN section 7), and say that PLAN decisions 2, 4, 5, 6, 7 are open.
11. Order and conflict for open questions are not stated. File: handoff "Open Questions". Fix: give the order for questions 1 to 5 and say which box each uses; put to Jackson, as a question and not a reading, that his old "dont access teams channels, just grab meetings notes and transcripts to keep me always in the know" meets his newest "interfacing with Slack, Confluence, Microsoft Teams, and GitHub" and the older "read-only ... Teams ... allowed".

## Non-blocking list

1. Fix P/README.md: "the 7 changed slides" to 8; name fix1-red-r2.txt and fix1-green-r2.txt.
2. Move the m1_ to m11_ .html test copies from the scratchpad to P/ (or S) so the round-2 receipt's evidence is not only in a temp folder; or write in the receipt that they are disposable.
3. Replace "top lines" pointers with the opening words of the paragraphs.
4. Add search words for After step 2 (for example "Glean", "refresh", "routine", "deck", "KITT") so the search of his words is repeatable.
5. Add the build, pictures and snapshot commands, and a line "test that a fresh build makes the same file before changing anything" (it is listed as not checked in what-is-still-wrong.md).
6. Explain the jargon in section 7 in the same sentence where it first appears.
7. Mark the writer's own choices "(mine)" or cite the source: "Sonnet, high effort", the question order, "Squire's refresh code first", "he is never wrong about what he asked for" (remove).
8. Give a fix for "Glean desktop app command-line mode not checked": open /Applications/Glean.app/Contents/MacOS listing and its help output, or ask him.
9. After step 5 repeats reading the Glean note already read in step 1(g): remove the repeat.
10. Replace account and address details with pointers (section 7).
11. State which box (question box or next-step box) each open question should use, and note the five field words from jx-query.
12. The state brief shortens three of his quotes with "..." ("You may start, ...", "Interface with the Glean CLI. ...", "These will be repeat processes ..."); the rule is never to shorten a quote. Write them in full (they are in the PLAN top paragraphs).
13. Before step 6 of Battery's rule, run the project's check scripts and list their output (check 3).

## What I did not do (Not done)

- Did not run the harvest command into the project file (read-only); ran it into my scratchpad only. Did not run build.py, any git write, any Glean/Slack/Teams/Confluence tool, any web request.
- Did not read in full the 183 KB skills_inventory.md, 106 KB recorded_mistakes.md, 50 KB anthropic_long_task_guidance.md or the 3.9 MB his-words-all.md; the After prompt does not require them. Read in full: the three handoff files, the PLAN, what-is-still-wrong.md, the Glean note, the old 0532 handover and old compact prompts, the answers record from the named entry to the end, B/AGENTS.md headings and the rules I cite, the P/README.
- Did not open the pictures or the deck's slides; did not check the correctness of what-is-still-wrong.md's findings or the Glean note's claims beyond: tests, fingerprint, `which glean`, gh login, PR list, the 109/538 and 78-slide counts (deck has 78 slides and 126 occurrences of "Not stated in the sources"; the note's 109 of 538 refers to word-panel entries, not rechecked).
- Matched the refresh helper by its meta file description ("Map existing refresh machinery") and its note; I did not read its full transcript.
- Did not check open pull requests across all repos the work touches (no list of repos exists in the handoff).
