# Round 2 review, PART B (His words) + S5 + S7, file plan.md (draft 2)

Reviewer: Sonnet helper, read-only. Reviewed: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router/plan.md (all 209 lines).
Read in full: the contract; review-checklist.md; the record /Users/andre.richardson/.claude/plans/battery-skill-suite.md lines 200-329 (end), 40-109; intent file lines 30-80; spec.md lines 1-20 and grep hits; current ~/.claude/settings.json hooks; current battery-harness/AGENTS.md (115 lines).

Counts: blocking 6, minor 9.

## Round-1 check
Round-1 B-plan items (3 blocking) are not re-verified one by one here (the drafter's map was not opened). Result for this pass: every quote attributed to him in plan.md is exact (S5 below), so the shortened-quote class is fixed. The three newer facts (his "Both" on add-on helpers, rubrix removal, new AGENTS.md rules) are NOT carried, see B1 to B3.

## S5 (quotes) result: PASS
Script: every quoted string of 4+ characters in plan.md searched as a fixed string in the record. All of these match exactly, at the line the plan cites: "You will have a plan in place ... No exceptions." (R:253), "Name it + basic lock" (R:308), "Yes, catch it now" (R:309), "tools/skill_map.json" (R:310), "Both" (R:296), "Give them the tool" (R:297), "Practice folder first" (R:293), "that skill checking script is the one exception ..." and "Everything else is fail close." (R:264), "Above + tool loader" (R:262), "Missing + per task" (R:268), "Small slice, both. get the mvp working now first and then add more" (R:280), the R:301 rule (full text), "non tech lang only" (R:289). The only non-matches were code field names and plan labels (commandName, "not called", "Overall:"), none attributed to him.
Minor S5 note: see M1 (case).

## S7 (private words) result: 1 minor hit
Script: loaded the word set of squire-dashboard/sq-private/config.local.json (55 entries, via tools/check_private.py's own `_listed_words`), searched plan.md, spec.md and review-checklist.md case-insensitively. Only one listed word hits, 5 lines in plan.md (6, 9, 11, 120, 122), 16 characters long, always inside `/Users/<name>/...` absolute paths: it is the Mac user name. No email address in the file (grep of `x@y` found none). No employer or work-org name found. See M2.

## BLOCKING

**B1. H3 and the pre-mortem row re-ask a question he already answered, and option A contradicts his answer.**
- plan.md:184-187 (H3), :145 ("OPEN: H3"), :57 (Piece 5 "Waits on ... H3"). Section 1 (:19-23) never records the answer.
- Evidence: record R:315, his answer "Both": "Add-on helpers that can't call skills are refused and he is told which one got stuck; work moves to Battery and built-in helpers; the refusal names the Battery or built-in helper to use instead." Contract note says the same. H3 option A ("others run unchecked and the reply says so") is the opposite of "refused"; option B ("none found" fix) ignores the answer's fix. AGENTS.md "You are never the client": a question his words answer is recorded as answered, never asked again.
- Also dropped: nothing in Pieces 1 to 10 builds the half of the answer that "the refusal names the helper to use instead" (no task, no test). He also said (R:313) he does not understand "helpers that aren't Battery's"; the plan still uses that wording (:145, :184, :186).
- Fix: delete H3; add R:315 "Both" to section 1; make the pre-mortem row "answered, R:315"; add a task and test (Piece 5 or its own) that a refused add-on helper's message names the helper to use; say "helpers that come from add-ons" instead.

**B2. H7 and section 5 treat his rubrix checks as live; he approved removing them and it is done.**
- plan.md:128-129 (section 5 rows 1-2), :40 (fact 15), :199-202 (H7), :63 and :57 are unaffected.
- Evidence: record R:321 (approved "4 hooks from settings"), R:323 (removed, backup settings.json.before, valid JSON). Current ~/.claude/settings.json (read this pass) holds only: Stop notifier, Stop check_commands_run.py, PermissionRequest notifier, PreToolUse AskUserQuestion notifier, UserPromptSubmit notifier, SubagentStop notifier, SessionStart tap. No Write|Edit gate, no rubrix. Fact 15 ("five reply-end checks, a before-action check on Write|Edit, and five other checks") is false now; H7 options A, B, C ask to retire what is already gone, which re-asks a decided matter and breaks "Rubrix is retired" (AGENTS.md:113-115, his R:313 "I told you that rubrix is deprecated").
- Also: the file cited at plan.md:129 as `G/gauntlet-gate.sh` was moved to backups (R:327, ~/.claude/rubrix-gates/ moved); `G` is not a defined path root in plan.md (it is also used as "attack case" at :133).
- Fix: rewrite fact 15 and section 5 from the current settings (two reply-end checks, one of which, check_commands_run.py, can block a reply, so it does share the limit the plan says nothing touches); delete H7; delete the G path.

**B3. Wrong rule cited for "rubrix is retired".**
- plan.md:129 and :199 cite `B/AGENTS.md:103`. In the current AGENTS.md line 103 is the "Small pieces" rule; "Rubrix is retired" is at :113-115 (rules were added after draft 2). The same wrong cite is in spec.md:102.
- Evidence: `sed -n 103p AGENTS.md` prints "Split every task into small pieces ..."; `grep -n '^### ' AGENTS.md` shows "### Rubrix is retired" at line 113.
- Fix: cite :115 (body of the rule) or name the rule by title; re-check the other AGENTS.md cites (:51, :55, :71, :75, :95, :99 are still correct).

**B4. His one no-block exception is widened without marking it (mine) or asking.**
- plan.md:144: "A skill cannot be found, is hidden, or its call fails ... dropped from the required list and told to him ..., no lock".
- Evidence: his words R:264 allow one exception: "if the skill cannot be found, you don't block"; "Everything else is fail close." Hidden skill and failed call are not "cannot be found" (AGENTS.md:73-75 even says "A skill hidden from the skill list is still a skill: open its file and follow it"). The widening is not marked (mine) and is not in Q1 or H9.
- Also dropped: his Q5 exception includes "when no skill fits" (I:43; R:248). Nothing in plan.md (Piece 2 at :53, section 6) has a task or test for a prompt where neither the map nor the descriptions give a fit: it must tell him and not block. grep for "no fit / nothing fits" finds nothing.
- Fix: mark the hidden/failed-call handling (mine) and add it as a question (his R:264 allows only "cannot be found"); add a Piece 2/4 test for the no-fit case with I:43 as its source.

**B5. The practice folder sits in a temporary folder; his new workspace rule and AGENTS.md say not to.**
- plan.md:12 (P = /private/tmp/...), :74, :198 (H6 option C), every Files line of tasks 0.1-0.13.
- Evidence: R:313 "There should be nothing in your root folders, your private files, your temp folders, or whatever."; AGENTS.md:99 "Nothing lives only in the agent's private memory, home-folder plan files, or temporary folders." Plan :74 claims the rule is met because task 0.14 copies to E at the end, but during the 8-hour timebox (:71) every script, test, card and log lives only in /private/tmp, so a crash loses it and no successor can find it. The location is also a pick of mine that is not marked (mine) and not in Q1's list. He only said "Practice folder first" (R:293), no location.
- Fix: put P inside the workspace (for example a folder under J/checks/2026-11-06-skill-router-spike/practice) or copy after each task, and mark the location (mine) in Q1.

**B6. Questions he can answer now are held until Checkpoint A, against "ask more questions that you could have asked now".**
- plan.md:165 ("H1 to H9 are held for Checkpoint A, when Piece 0 facts are in") covers H4, H5, H6, H8, H9 (and the non-spike part of H2).
- Evidence: R:253 "Do not proceed without asking more questions that you could have asked now." Only H1 is held in the record for the spike (R:292: "what counts as a new task; what proof of every step looks like"). The plan's own text shows H4 (which skills the plan job adds, R:91-92), H5 (which files are the prep files), H6 (notebook location), H8, H9 need no Piece 0 fact. AGENTS.md "Ask before you build": ask before any draft or build, one at a time. Piece 1 and Piece 6 wait on H4 and H5.
- Fix: for each H, either state the exact Piece 0 fact it waits on (with source) or move it to the asked-now list.

## MINOR

**M1. Case of a quoted answer.** plan.md:178 writes Q11 `"every turn"`; his answer is "Every turn" (R:278, I:49). Fixed-string search is case sensitive, so it misses. Fix: capital E.

**M2. Mac user name in a tracked-style file.** plan.md:6, 9, 11, 120, 122 hold the user name (a word on the private list, per the check above); the intent file and AGENTS.md contain none of it (grep -c = 0), so tracked files avoid it. The copilot-wrapper plan has it 3 times, so there is precedent, but the private-word check lists it. Fix: use `$HOME` or the J root in commands and paths, or ask Jackson whether his Mac name counts as work data (I:76).

**M3. Tracker codes in a message to him, and two numbering clashes.** Section 7 questions are labelled Q1-Q3 and H1-H9, but Q1-Q15 already means his decisions (I:39-53; plan.md:17, :21, :166 "turn limits in Q1", U4 "Q2", U2 source "Q1"). "Q6" at :81 is his; "Q2 yes" at :81 is the plan's. Record R:109: "no tracker codes or item numbers in messages to him." `G` is both a path root (:129) and an attack-case prefix (:133); `M` (:23, :165, memory index) is never defined. Fix: name questions by short title; define M and G or drop them.

**M4. Note-taker lines presented as his wants.** plan.md:81 says "since he wanted the exemption by matcher (R:265)". R:265 is a note-taker line ("The Q6 pass-through tools stay exempt by matcher"), not his words. AGENTS.md "Work from the record": mark notes "(note)". Fix: quote R:262 for his words, mark R:265 as a note.

**M5. Unmarked picks.** Numbers and choices not marked (mine) nor in Q1's list: "20 plain runs" (task 0.12), "about 25 runs" (0.8), "3 controls" and "2 controls" (U3), the order of Pieces and the placement of Checkpoints A to C, the notebook-per-call design (U5 PIVOT), "the 25-refusal test" appears in Q1 (:166) but no task or row of section 4 contains a 25-refusal test. Fix: mark each (mine) and add to Q1, or delete the stray "25-refusal".

**M6. Test items with no trace to his ask and not labelled (mine).** U5 (sources P1, P2, C-M2), U11 (C-M7), parts of U6 (P12). AGENTS.md:45-47 requires every test to cite a decision or quote, or be labelled (mine). Fix: cite Q1 "refuse every tool call" / Q8, or label (mine).

**M7. Pros, cons and "fix" lines are unsourced opinion.** H1-H9 option lines (for example H6 A "Pro: next to the router", H7 A "Con: they guard things today") carry no source and no inference label. R:246 "I better see an SRC on everything you give me ... Nothing better be INF without a good reason." AGENTS.md:105-107 asks for a source or "no official source found, looked in X". Fix: source each fact or label it as inference with the reason.

**M8. "Never let it through" is not in plan.md.** The send-back answer (R:290) and its raised-limit follow-up are carried only in spec.md:106; plan.md:22 mentions "the reply-end clash (Later)" with no quote. The checklist lists this answer as a must-trace. Fix: one line in section 1 quoting "Never let it through" and saying it is Later.

**M9. H2 option B drops his Q8 for 7 helpers.** plan.md:182 offers "none for the other 7", whose own Con says it "drops Q8 for them". His decision (I:46) is "Each helper owes its own calls". Offering an option that cancels his decision for helpers should go through the Anthropic-or-his-word rule. Fix: remove option B or state it needs his explicit override of Q8.

## Cross-part notes (not my part, for the other reviewers)
- New AGENTS.md rules (:101-103, "Small pieces", "A review covers one file per run", "one piece is ... one small change in one file") conflict with tasks that touch 3 to 5 files (0.1, 0.2, 0.5, 0.8-0.14) and with task 0.15, which reviews a whole results folder. Part D/F should rate this.
- Piece 0 (15 tasks, ~60 runs, 8 hours, throwaway copies of Pieces 2 to 4) against his "get the skill router functional" (R:307) and "do the mvp version first and always" (R:105): Part F/D.

## Verified as holding (checked this pass, no finding)
- I:39-53 = Q1-Q15, I:61-64 = carried approvals, I:75 = per-command yes, I:69 = first slice end to end, R:89/91/92/262/264/268/280/289/292/293/296/297/301/308/309/310 all point at the lines the plan says.
- Piece 1 map path (R:310), Piece 5 (one file per task, each tested, startup naming; R:297), tamper "Both" (U9/U10; R:296), "Practice folder first" order (Piece 0, then Piece 9 and 10 with his yes per settings command; R:293), the Unlock deferral (plan.md:20 with spec.md section 7; R:307), the plan-prep catch (Piece 6; R:309) are all carried.
- H5 option A files exist: B/docs/specs/2026-11-03-skill-map-research/prep/ holds rulings.md, commands-run.txt and review-checklist.md; B/docs/specs/2026-11-05-copilot-wrapper/ holds review-checklist.md and plan.md.
- M:28 and M:38 = the "No guesses, ever" and "Questions are multiple choice" lines of MEMORY.md (by position count; M itself is undefined in plan.md, see M3).
