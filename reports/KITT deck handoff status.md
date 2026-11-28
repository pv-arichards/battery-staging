# The KITT deck is built, tested, and never cleared by a checker

**Summary**
- The 78-slide deck exists and its own 11 tests pass. The last action (07:57:37) was cut off by a spend limit. [last_messages_and_actions.md, "Did the session end cleanly"]
- The last independent verdict on the deck is FAIL. Nothing was checked by a separate reviewer after 07:43. [build_state.md, Key question 10]
- Jackson has not seen the newest layout (right-hand panel). His last message (07:50:40) is what the agent was answering. No reply was sent back to him. [last_messages_and_actions.md, questions 1 and 3]
- The task list, plan and handoff are older than the real work. Do not use their unticked boxes as a status board. [plans_tasks_handoff.md, top paragraph "Most important finding"]
- A new agent must: recheck the files, get the fresh visual check done, fix what the failing checks named, add the missing tests, report to Jackson, then refresh the plan files and write a new handoff. Steps are in section 5.

**Sources.** Three notes in `/Users/andre.richardson/Documents/jackson-richards/research_notes/KITT deck handoff status/`, cited by file name and heading. No other files were opened for this report.
- `build_state.md` = what is built and what the checks said.
- `last_messages_and_actions.md` = Jackson's last messages and the agent's last actions.
- `plans_tasks_handoff.md` = what the spec, plan, task list, handoff and ledger say.
- "(inferred)" = reasoned by me or by the note writer, not read in a file.
- Local times (UTC minus 5). "Receipt" = a saved check file in `/Users/andre.richardson/Documents/jackson-richards/checks/`. S = the session folder `/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions`.

---

## 1. Where the previous agent stopped

- Jackson's last message, 07:50:40: "probably proof of concept." (answering the POC question). Then: "the web pages with words beneath the main content are jumbled and overriding each other and unreadable." Also: "If anything, you could have just put them in a sidebar." Also: "You're not bothering to use any front-end skills." [last_messages_and_actions.md, question 1]
- 07:51 to 07:57: the agent made every slide a fixed 1920x1080 page scaled to the window, moved word meanings and sources into a right-hand panel, fixed tests to match, viewed 13 contact sheets, made 4 content fixes. [last_messages_and_actions.md, question 2; build_state.md, Key question 6]
- Last Bash command, 07:56:59: reran section self-checks, rebuilt the 13 sheets, copied the deck to `S/reports/deck-v2/snapshots/final-sidebar-2026-11-10.html`. [last_messages_and_actions.md, question 2]
- Last action, 07:57:36: started a fresh Sonnet helper (id `ab0046e13b32ee3a0`) to check all slides and write `checks/check-kitt-deck-v2-visual-2026-11-10.md`. At 07:57:37 it failed: "You've hit your individual spend limit · ask your admin for a higher limit". That receipt file does not exist. [last_messages_and_actions.md, questions 2 and 5]
- The agent's own 6-step plan: steps 1-4 done, step 5 ("Look at every slide myself, then a fresh checker") half done, step 6 ("Show you the result") not started. [last_messages_and_actions.md, question 5]
- The agent's last whole reply to Jackson was the walkthrough at 07:46:30. After 07:50:40 it wrote only short progress lines. [last_messages_and_actions.md, question 3]
- The live deck and `final-sidebar-2026-11-10.html` are byte for byte the same (266,677 bytes). [build_state.md, Key question 6]

## 2. What is finished

- **Deck file.** `S/reports/deck-v2/kitt-catch-up-slides.html`: 78 slides (v1 had 105), 70 content slides, 3 Parts plus an opening, all 70 content titles end with "?". [build_state.md, Key questions 1 and 4]
- **Own tests pass.** `S/reports/deck-v2/tests/run-full.txt` (07:56:46): "SUMMARY: 11 passed, 0 failed", after the last file change (07:56:43). [build_state.md, Key question 8]
  - Covers: colours only from Jackson's pictures; 2916 text items at 4.5:1 or better; all 53 source links present; opening line on all 70 content slides; navigation; no browser errors and nothing from the internet; fits at 5 window sizes.
  - I did not run these. Neither did the note writers. [build_state.md, Key question 8, Gaps]
- **Section self-checks.** Sections b to i each report "0 problems" at 07:57:24. [last_messages_and_actions.md, question 2]
- **Content built.** Every section file has its slides in the deck. Frame slides (title, roadmap, Part dividers, opening questions, "What is still unknown") exist. Disagreements are side by side on 10 slides. [build_state.md, Key question 5, tables]
- **Jackson's picks followed.** Glossary draft used and labelled. POC entry changed at 07:55:56 to show the draft's "proof of life" and Jackson's "probably proof of concept". HTML deck, not PowerPoint. [last_messages_and_actions.md, question 6; plans_tasks_handoff.md, question 1]
- **Section receipts that passed.** b r2, c r3, d r3, h r2, i r2. [build_state.md, Key question 10] These pass dates are earlier than the 07:53-07:55 edits to sections e, f, i. (inferred)
- **Spec approved.** Jackson: "Approve; fix the 13 in the plan (Recommended)". All 10 spec questions and all 3 plan questions answered. [plans_tasks_handoff.md, questions 2 and 5]
- **Walkthrough.** Done at 07:46:30, but it describes the OLD layout, so it is out of date. [last_messages_and_actions.md, question 6]

## 3. What is unfinished or unchecked

**A. Checks by a separate reviewer**
- Whole-deck verdict is FAIL. `check-kitt-deck-v2-final-r2-2026-11-10.md` (07:43:10): items 1, 2, 4 fixed, item 3 (the rename shown as settled) "not fully fixed" on s2-5 and s2-9. [build_state.md, Key question 10; plans_tasks_handoff.md, question 7]
  - The current deck no longer has those phrases (grep gave 0 hits each). No receipt confirms it. [build_state.md, Key question 4]
- Other last verdicts are FAIL. [build_state.md, Key question 10]
  - Section g round 3: 2 blocking.
  - Section f part 2 round 3: 2 blocking (f5a says "is checked" where the source says it is a plan; f6a does not fit by 29px).
  - Section f part 1 round 3: 1 blocking (fit).
  - Section e round 3: 1 blocking (e4's thin reason untrue).
  - Frame round 2: 2 groups.
  - Glossary: 6 blocking entries.
  - Some later fixes may exist (inferred), but no receipt shows it.
- Nobody outside the builder has reviewed the right-hand panel layout or the text of sections e, f, g, i after 07:43. [build_state.md, Key question 10, Inferences]
- The fresh visual check was never written. The 13 sheets rebuilt at 07:57:17 were not viewed by the agent after the rebuild. [last_messages_and_actions.md, question 2, Inferences]
- The "Scroll for more" fix: no written verdict. `S/reports/deck-v2/screens/cue-check.png` was read twice but not judged. [last_messages_and_actions.md, question 6]
- Six receipt verdict lines were not found by the note writer: d-r1, e-r1, e-r2, f-part1-r1, f-part1-r2, h-r1. [build_state.md, Key question 10, Gaps]
- Fresh whole-deck check against the spec's criteria (T7) has no receipt. [plans_tasks_handoff.md, question 7]

**B. Spec success criteria not proven** [build_state.md, Key question 5, table]
- Criterion 1 ("every point appears"): links are scripted (53). There is no point-by-point script.
- Criterion 3 (context line holds): the per-Part count of "Not stated" lines against sourced lines, and the stop rule result, were not found.
- Criterion 5 (layout): 3 of the 13 patterns are unused (`recap`, `primary-source`, `two-card-case`). The written comparison to Jackson's pictures 3-4 exists only for slice 1 (`visual-check-slice1.md`). Approval of reference slides is not recorded.
- Criterion 6 (text 20px or more): measured on the 1920x1080 canvas. In a window smaller than that, shown text is under 20px (inferred from the scaling formula).
- Criterion 9 (plain words): not proven. "Not stated in the sources" appears 127 times in the deck. 110 word-list entries are still "Not stated". No receipt after 07:43 re-tests plain words.
- Criterion 10 ("the slide answers its title question"): titles done; no receipt records "answered".

**C. Visible faults** (from pictures the note writer opened; not all pictures were opened) [build_state.md, Key question 7]
- Panel text is cut off on many slides. The reader must scroll the panel. The agent chose this and added a cue.
- A thin strip of stray text under the cue bar in `canvas-s2-3.png` (07:52), possibly fixed by the 07:56 rebuild (inferred).
- Large empty areas on slides 2, 5, 73, 74, 76 (s0-2, s1-2, s3-13, s3-14, s3-16).
- Not opened by the note writer: sheets 03, 04, 06, 07, 09, 10, 11, 12, the `walkthrough/` pictures and the `screens/s*` pictures.

**D. Tests missing** [build_state.md, Key question 8]
- Every source point present; each Part link in the Sections list (the test clicks only the last slide's link); text size at small windows; a failing-first run for `test_sidebar_readable` (no saved failing run).

**E. Planned files that were never made** (the deck was built by another route) [build_state.md, Key question 3; plans_tasks_handoff.md, question 6]
- The content map folder, `tests/check_map.py`, `tests/test_slides.py`, `tests/check_sources.py`, `tests/good-sample.html`, `plans/deck-v2-layout-spec.md`. Present instead: `parts/section_*.py`, `parts/check_part.py`, `tests/test_slice.py`.
- Section a has no `section_a.py`; it lives in `content.py`. [build_state.md, Key question 1]

**F. Approvals not recorded** [build_state.md, Key questions 3 and 5; plans_tasks_handoff.md, question 5]
- Checkpoints A, B, C.
- The plan was never approved through the question box (only the agent's own note "start building now").
- The parts/ route replacing the content map.
- The right-hand panel, and moving source links from the footer (spec text) to the panel.
- The agent wrote the Part 2 and 3 frame wording itself. `build.py` comment: "Frame wording for Parts 2 and 3 is mine, from the section headings (Jackson approved 3 Parts)."

**G. Other open items**
- About 17 small wording notes from the final check were not worked on, e.g. "Jackson" and "you" mixed for the same event; some cards leave empty space. [last_messages_and_actions.md, question 3]
- `S/tasks/plan.md`, `S/tasks/todo.md` and `S/plans/skipped-ledger.md` are stale (written 05:12 to 06:27). The handoff `S/handoff/HANDOVER-2026-11-10-0532.md` is stale. No new handoff since 07:57. [plans_tasks_handoff.md, questions 3, 4, 6, 8]
- Skipped-ledger items still open or unrefreshed: B1-B7 (source gaps, including B7: the "sensitivity pass" never run), C3, C6, D3, D4. [plans_tasks_handoff.md, question 8]
- Remaining source blockers: Confluence page 9012248583 (404), Slice_1_Questions and slice-1-what-we-need.html, PI Weekly Demo chat past the 50-item cap, port 49423 (the note says "likely unchanged", inferred). [plans_tasks_handoff.md, question 8]
- The Stop hook and gate: Jackson said "leave it to do after you finish this slide deck and just do the right thing post compact". Not started. [last_messages_and_actions.md, question 4]
- I did not compare every one of the 173 source points to the deck; the note writer did not either. [build_state.md, Key question 4, Gaps]
- The build was not re-run, so a fresh build reproducing the file is unconfirmed. [build_state.md, Key question 2, Gaps]
- The note writer could not say what was edited in sections e, f, i at 07:53-07:55 (no before-copies). [build_state.md, Key question 6, Gaps]

## 4. Records that are out of date (do not trust)

- `S/tasks/plan.md` and `todo.md`: every box unticked, plan marked "draft for Jackson's approval". Yet 78 slides, 11 tests and many receipts exist. [plans_tasks_handoff.md, questions 3 and 4]
- Handoff says the spec is "not yet re-checked or approved". It was approved. [plans_tasks_handoff.md, question 6]
- Handoff and compact prompt point at `S/reports/tests/test_slides.py` ("expect 35 passed"). That is the v1 test. The v2 test is `S/reports/deck-v2/tests/test_slice.py`. [plans_tasks_handoff.md, question 6]
- `S/verification-receipts/`, `S/subagents/`, `S/user-prompts/` are empty. Real receipts are in `checks/`. [plans_tasks_handoff.md, question 6; build_state.md, Key question 3]
- `S/memory/his-words-all.md` stops at 05:43. Jackson's later words are in the session transcript (`/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/dbd0ca46-348c-4d76-a2c3-ba182046e7f4.jsonl`) and in the answers record `/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/memory/jackson-answers-record.md`. [last_messages_and_actions.md, header]
- `S/reports/` also holds the source page `kitt-catch-up.html` (not a deck), v1 `kitt-catch-up-slides-v1.html` (kept unchanged), a copy of v1, and an early partial v2. The current deck is only the one in `deck-v2/`. [build_state.md, Key question 9]

## 5. What a new agent does, in order

This order is my reading of the three notes (inferred). It is not a recorded decision by Jackson. The notes' own "Recommended first moves" are the note writer's suggestions. [plans_tasks_handoff.md, last section]

1. **Recheck the state first.** Confirm the spend limit is lifted (a tiny call before launching helpers). Recheck file times in `S/reports/deck-v2/`. The handoff says to recheck before acting. [last_messages_and_actions.md, question 5, Inferences; plans_tasks_handoff.md, question 6]
2. **Read the newest records, not the old boxes:** `S/reports/deck-v2/parts/README.md`, `tests/run-full.txt`, `checks/check-kitt-deck-v2-final-r2-2026-11-10.md`. Then the newest receipt per section. [plans_tasks_handoff.md, last section]
3. **Put the open decisions (section 7) to Jackson** before building anything. His standing rule is to ask before building, one question per message. [plans_tasks_handoff.md, handoff cautions; last_messages_and_actions.md, "Plain summary", point 4]
4. **Confirm the tests and build.** Run `test_slice.py --full` (only if running is allowed), and confirm a fresh build matches the file. [build_state.md, Key questions 2 and 8, Gaps]
5. **Look at the unviewed pictures.** Open `screens/cue-check.png`, all 13 sheets, and the deck in the browser. Judge the "Scroll for more" bar and the stray strip. [last_messages_and_actions.md, question 6, Gaps]
6. **Fix what the failing receipts name** (section g, f, e, frame, glossary items) and the visible faults, according to Jackson's answers. Plain words and "Not stated" counts belong here. [build_state.md, Key questions 5 and 10]
7. **Add the missing tests**, each shown failing first on a bad page: every point present, each Part link, text size in small windows, `test_sidebar_readable`. [build_state.md, Key question 8]
8. **Run one fresh independent check of the whole current deck** with a receipt in `checks/` (the visual receipt name the last agent intended: `checks/check-kitt-deck-v2-visual-2026-11-10.md`). Helpers on Sonnet or Haiku only, model and effort named, each ending with a "Not done" list that is sent back or put to Jackson. [last_messages_and_actions.md, question 2 and "Plain summary" point 4; plans_tasks_handoff.md, todo standing rule]
9. **Redo the walkthrough** for the new layout and **report to Jackson.** Begin the report with the checks run this turn and their results. End with "Questions for you". [last_messages_and_actions.md, question 6; plans_tasks_handoff.md, handoff cautions]
10. **Refresh the records:** update `S/tasks/plan.md`, `todo.md` and the skipped ledger to what exists, and write a new handoff with `/jx-handoff`. [plans_tasks_handoff.md, questions 6 and 8]
11. **Only after the deck is finished:** the Stop hook and gate Jackson asked for. [last_messages_and_actions.md, question 4]

## 6. Rules the new agent works under (from the notes)

- Jackson's anger is about skipped steps and slowness. His words: "Stop taking shortcuts. Do your job." and "unskip all that you skipped so far". [last_messages_and_actions.md, question 1; plans_tasks_handoff.md, question 1]
- His stops: "if you arent following the plan in place then stop". [plans_tasks_handoff.md, question 1]
- He wants parallel helpers. His words: "Why can you not do this in parallel with other agents? There's literally sub-agent driven development." [last_messages_and_actions.md, question 1]
- Allowed: read-only Slack, Teams, GitHub, Confluence, Glean for this work; helpers on Sonnet or Haiku with model and effort named; Python Playwright. [plans_tasks_handoff.md, question 1]
- Not allowed without his yes: git writes ("no git right now"), installs or npx, publishing or uploading, reading channels outside his 7. [plans_tasks_handoff.md, question 1]
- Every slide sentence in everyday words for a non-technical new hire; every claim sourced; measure every number yourself before reporting it. [plans_tasks_handoff.md, question 6 cautions]

## 7. Open decisions only Jackson can make

No answer is recommended here.

1. Does he accept the right-hand panel (with scrolling and the cue) and source links moving from the footer into the panel? Options noted: accept scrolling, shorten the word lists, or widen the panel. [build_state.md, Key question 7, Gaps; Key question 5]
2. Does he accept the `parts/` route (section files plus checks) in place of the planned content map? [build_state.md, Key question 3, Inferences]
3. Does he approve the reference slides and layout (Checkpoint B), including the 3 unused patterns (`recap`, `primary-source`, `two-card-case`)? No approval is recorded. [build_state.md, Key question 5]
4. Does he approve the agent-written Part 2 and Part 3 frame wording? [build_state.md, Key question 2]
5. Does he want a second opinion from a different AI model? He rejected the question box; it was never re-asked. [last_messages_and_actions.md, question 4]
6. Who sent the "10-22" message (called "the principal")? No answer found in the answers record; the note writer says "recheck R" first. [plans_tasks_handoff.md, question 5]
7. Is his "Not done" list acceptable as is, i.e. the 110 "Not stated in the sources" word entries and the ~17 open wording notes? Or should they be worked down first? [build_state.md, Key question 5; last_messages_and_actions.md, question 3]
8. How far does he want the next step to go (re-check only, or fix, or both)? Not stated in the notes. (inferred from the absence of an instruction)

Items the previous agent marked "(mine)" are the agent's own placeholders, not Jackson's decisions. Examples: helpers at medium effort, the content-map split. [plans_tasks_handoff.md, question 3, "Decisions"]

## 8. Gaps in the notes

- Whether Jackson saw the later progress lines, and his reaction to the sidebar layout: not recorded. [last_messages_and_actions.md, question 3, Gaps; plans_tasks_handoff.md, question 6, point 10]
- The transcript's file clock (15:26) is later than its last message line (07:57 local). What, if anything, was appended was not opened. [last_messages_and_actions.md, question 5, Gaps]
- Messages Jackson typed into other sessions of this project folder were not searched. [last_messages_and_actions.md, question 1, Gaps]
- The note writers did not open: section, spec-r3 to r8, slice1 and glossary receipts in full (the first note read the glossary receipt's ending and the final receipts in full). [plans_tasks_handoff.md, question 7, Gaps; build_state.md, Key question 10]
- Small time mismatch between notes: the last full test run is given as 07:56:46 in `build_state.md` and "07:56:47" in `last_messages_and_actions.md`. Both are after the last file change at 07:56:43.
