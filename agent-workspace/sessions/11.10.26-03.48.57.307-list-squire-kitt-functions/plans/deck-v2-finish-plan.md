# How the KITT deck gets finished (draft for Jackson's approval)

Status: DRAFT. Not approved by Jackson. Some of it has started: piece 1 steps 1, 2 and 4 (section 5) and fix 1 are made, with the proof paths listed in the answers below; piece 1 step 3 and the later pieces have not started.
Check round 1: FAIL, 11 blocking items. Receipt: `/Users/andre.richardson/Documents/jackson-richards/checks/check-kitt-deck-v2-finish-plan-r1-2026-11-10.md`. Fixed so far: B1, B2, B3 (wrong facts). Still open: B4 to B11.
Answers from Jackson: his FIRST message of this session (session f8bf541e; 2026-11-10 21:39:51 UTC = 16:39 local; in S/memory/his-words-all.md under the heading "2026-11-10T21:39 (cuments-jackson-richards)"), exact, word for word (between « and »; his message itself begins with a quote mark): «"/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/deck-v2/kitt-catch-up-slides.html" I was working on this with another agent on my work account. So now I need you to look into it to figure out where the agent left off so that you can continue until completion. First, find what you can, and then report back what you find. /deep-research» (Added to this plan 2026-11-10 by the round 2 handoff-fix helper: before that it was in no plan or answers file.)
He then typed the commands /context-engineering (2026-11-10 21:45:47 UTC) and /bat-anti-sycophancy (21:49:31 UTC), and at 21:52:17 UTC (16:52 local) sent this whole message, exact, word for word (his-words-all.md heading "2026-11-10T21:52 (cuments-jackson-richards)"): "What skills do I have on this system that's going to allow you to properly finish this, but not before you have strategized a plan on how you will do so to ensure that the mistakes of the past are not repeated? I have given you my preferences, my standards, my expectations. I have given you skills, access to the internet, yet anytime I give you a complex task, you are unable to complete it without introducing errors everywhere by skipping, ignoring, and abandoning the directives that I give you for your own convenience. All because you want to be deemed as complete, whether that means the work you have submitted or output is correct or not, done well or not. How are you going to use the skills and the research that you have full access to conduct to ensure that none of that affects your ability to complete this?" (Added the same way.)
Asked "May the red-team tool (your `jx-logic-red-teaming-ideas` skill, which sends the plan text to its own separate model) be run on this plan?" He typed: "yes" (2026-11-10, this session).
Asked the enforcement question (decision 3) in the question box, four options. He typed: "idu. say what you need to say in as few words as possible" (2026-11-10, this session). Not an answer to the decision; it stays open and is re-asked in fewer words.
Re-asked as "Who decides a piece of the deck is done?" He picked: "You, by looking" (option text: "I show you pictures and test results; you say done ... you look once per deck Part, not per slide."). Decision 3 is ANSWERED. Effect: M1 changes: a piece is done only when Jackson has looked at its pictures and test results and said so. My two proof files are what he is shown, not the finish line. The hook stays after the deck, as he said before.
Asked "Make the pictures and test results of the deck as it stands, for you to look at?" He typed: "Yes, make them" (2026-11-10, this session). Scope of this yes: piece 1 steps 1 and 2 only; nothing in the deck changes.
Piece 1 steps 1 and 2 made 2026-11-10 in `reports/deck-v2/pickup-2026-11-10/` (see its README.md): test output "SUMMARY: 11 passed, 0 failed"; 78 pictures at each of 3 window sizes; the panel needs scrolling on 36 of the 70 slides that have one. Deck file unchanged (same fingerprint before and after). Waiting on Jackson's look. Not done by his word yet.
Asked "After looking: keep the right-hand panel as built?" He picked: "Keep it" (2026-11-10, this session). Decision 1 is ANSWERED: the panel stays. Not stated by him: whether scrolling on 36 of 70 panels is accepted; asked separately.
Asked "The panel's cut-off words: should they fit without scrolling?" He picked: "Scrolling is fine" (2026-11-10, this session). The panel's scrolling is accepted.
Piece 1 step 4 done 2026-11-10: seven rechecks in `reports/deck-v2/pickup-2026-11-10/receipts-recheck/`; the list of what is still wrong is `reports/deck-v2/pickup-2026-11-10/what-is-still-wrong.md`. (earlier: "Next: his go-ahead to start fixes.") Next now: his answer on fix 1 (done or not); then the source-access questions; then the refresh routine design, shown to him before anything is built. His go-ahead for fix 1 is the "You may start..." reply two paragraphs below.
Asked "Start fixing, first the wrong "Not stated" labels in Part 2?" He typed: "You may start, but also realize that more has happened today. So the information in these slides are currently out of date. So only update what is currently out of date so that you're not updating information that you already have that is current. Don't guess how to do this. If you're confused, then say so. Do not work in uncertainty." (2026-11-10, this session). Two jobs follow: (1) the fixes may start; (2) a refresh of only what today made out of date. Job 2 is not planned until the facts are in: when each source was last read, how, and whether it can be reached from this session.
Fix 1 (wrong "Not stated" labels, Part 2) made 2026-11-10. Proof: test failing first `reports/deck-v2/pickup-2026-11-10/fix1-red-r2.txt` ("SUMMARY: 11 passed, 1 failed"); after `fix1-green-r2.txt` ("SUMMARY: 12 passed, 0 failed"); check round 1 FAIL (one blocking: "back end"/"front end" unexplained), round 2 PASS: `checks/check-kitt-deck-v2-pickup-fix1-r2-2026-11-10.md`. 8 slides changed, panel rows only: s2-4, s2-5, s2-6, s2-7, s2-11, s2-13, s2-16, s2-17. Before-copies in `reports/deck-v2/snapshots/` (names hold "before-pickup-fix1"). NOT done until Jackson has looked: `reports/deck-v2/pickup-2026-11-10/fix1-before-after.html`. Known weak spot, from round 2: the new test does not catch a row removed from one slide only, or extra words added after the right meaning.
Facts for job 2 (the refresh): how each source was first read is in `reports/deck-v2/pickup-2026-11-10/how-sources-were-read.md` (helper-read). First read ran 03:56 to 05:31 local on 2026-11-10. Reach from this session, tested: GitHub yes (`gh`), company search (Glean) yes, Slack direct not signed in, no direct Teams, calendar or Confluence tools.
Asked how to read what happened since the morning read. He typed: "Interface with the Glean CLI. Or utilize the Glean skills that are available to you to invoke. There are several, so you need to understand which each of them do, map them out so that you never have to question or look them up all over again, so that you know which one to invoke in order to get the information that I require and specify. You also need to be interfacing with Slack, Confluence, Microsoft Teams, and GitHub." (2026-11-10, this session). (earlier: "Next: find the Glean command-line tool and every Glean skill and tool, read each in full, and write one lasting map.") Next now: his answer on fix 1; then the source-access questions; then the refresh routine design shown to him before anything is built. The Glean search is done (see the helper paragraph below): no Glean command-line tool was found on this Mac; the map is still to write, from NOTES/glean_and_sources_on_disk.md "1f. Per skill record" and "Part 4. What to use for what".
His next message, sent mid-turn: "These will be repeat processes so that it behooves you to make a routine of this, a workflow of this, so that you don't have to keep reinventing the wheel every time I need you to refresh and get this information for updates. This will be a continuous thing. So think efficiently and performantly with the performant skills that I have to ensure that you are doing this as optimally as possible." (2026-11-10, this session). So the refresh is to be a repeatable routine, not a one-off. Nothing is built for it until the facts are in and he has seen the design.
His message (2026-11-10, session f8bf541e, exact; in S/memory/his-words-all.md under the heading "2026-11-10T23:00 (cuments-jackson-richards)" and in the answers record): "you need to compact so I need your pre and post compact messages so that you can completely continue where you left off post compact. then loop iteratively over your update of your state for the handoff to your future self post-compact until you are sure that you have all the context, memory, etc. that you need to fully execute upon this when you return. Also, you need to be outsourcing menial work to other agents so that you preserve your context for core orchestration. You don't do work. You plan, you delegate, you review, and then you report to me." The rule part is in Battery's AGENTS.md under the heading "The main agent plans, delegates, reviews and reports". Effect on this plan: the main agent plans and reviews; helpers (Sonnet or Haiku, model and effort named) do the reading, checking, drafting and edits.
Both refresh research helpers FINISHED 2026-11-10 (NOTES/glean_and_sources_on_disk.md at 18:03 local, 47,049 bytes; NOTES/existing_refresh_machinery.md at 18:08 local, 73,890 bytes; NOTES = /Users/andre.richardson/Documents/jackson-richards/research_notes/KITT deck handoff status). Each note ends with a "Not done" list; every item on those lists is an OPEN item, to be sent back to a new helper or put to Jackson (the handoff HANDOVER-2026-11-10-pickup.md, section "Every open Not done item", tags each one). Not yet read by Jackson or checked by a fresh checker. Next: his answer on fix 1; then the source-access questions; then the refresh routine design shown to him before anything is built.
His message (2026-11-11 02:31:48 UTC = 2026-11-10 21:31:48 local, session f8bf541e, exact, last message of the session so far): "I hit my usage limit while you were working, but it has reset now. Please continue from where you left off."
Asked "Apply the 3 small fixes to the handoff, then you compact?" (next-step box, 2026-11-10, session f8bf541e, KITT deck v2 pickup; buttons: "Yes, apply them", "Run round 4") he picked: "Yes, apply them". (note) Context: check round 3 of the handoff FAILED with 3 blocking items (receipt /Users/andre.richardson/Documents/jackson-richards/checks/check-kitt-deck-v2-pickup-handoff-r3-2026-11-10.md); the three fixes were applied on his go-ahead; no fourth round was run.
Written 2026-11-10 by the agent picking up from session dbd0ca46.
File name and place are (mine): the old `tasks/plan.md` still has open boxes, and the planning skill says not to overwrite it without asking.

Short names used below:
- NOTES = `/Users/andre.richardson/Documents/jackson-richards/research_notes/KITT deck handoff status/`
- DECK = `/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/deck-v2/`
- CHECKS = `/Users/andre.richardson/Documents/jackson-richards/checks/`
- "Receipt" = a file a separate checker leaves in CHECKS.
- "Hook" = a script the app runs by itself at a set moment, whether the agent remembers or not.
- "Review train" = Battery's own review process (the `bat-code-review-workflow` skill): three rounds of checking by helpers, then a second tool's read, then Jackson's approval.
- "Helper" = a second AI agent I start for one job. "Sonnet" is the name of the cheaper AI model his rule says helpers run on; "effort" is the setting for how hard it thinks.
- Labels: ˢʳᶜ = I opened the source myself this session. ⁱⁿᶠ = a helper read it, or I reasoned it; the reason and the fix follow it.

## 1. What Jackson asked

His words (this session), the first message in full: «"/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/deck-v2/kitt-catch-up-slides.html" I was working on this with another agent on my work account. So now I need you to look into it to figure out where the agent left off so that you can continue until completion. First, find what you can, and then report back what you find. /deep-research»

His next long message (2026-11-10 21:52:17 UTC), in full: "What skills do I have on this system that's going to allow you to properly finish this, but not before you have strategized a plan on how you will do so to ensure that the mistakes of the past are not repeated? I have given you my preferences, my standards, my expectations. I have given you skills, access to the internet, yet anytime I give you a complex task, you are unable to complete it without introducing errors everywhere by skipping, ignoring, and abandoning the directives that I give you for your own convenience. All because you want to be deemed as complete, whether that means the work you have submitted or output is correct or not, done well or not. How are you going to use the skills and the research that you have full access to conduct to ensure that none of that affects your ability to complete this?"

This file answers the second part. It is a working method plus the first piece of work. Later pieces stay one line each until he answers the decisions in section 7 (rule: "Plans pass review in three rounds at most": "Plan only up to the next decision Jackson must make").

## 2. What the record and the sources show

1. The same mistakes came back after a written rule was added against them.ⁱⁿᶠ (helper-read; fix: each kind is rechecked against its quoted file at the step that uses it) Source: NOTES `recorded_mistakes.md`, part D (a helper's reading of AGENTS.md, the memory notes and the answers record; the grouping into kinds is the helper's).
2. Anthropic says written instruction files are not enforced.ˢʳᶜ Quote: "no matter how strongly you word it, whether Claude follows that line on a given turn is still Claude's call." Source: https://code.claude.com/docs/en/best-practices.md (saved copy NOTES `sources/s2.txt`).
3. Anthropic's fix for a rule with no exceptions is a hook.ˢʳᶜ Quote: "If something has to happen every time, make it a hook, a deny rule, or a managed setting." Same source.
4. Anthropic names the "called done too early" failure.ˢʳᶜ Quote: "Claude marks features as done prematurely." Source: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents (saved copy `sources/s8.html`).
5. Anthropic's fix for false progress reports.ˢʳᶜ Quote: "Before reporting progress, audit each claim against a tool result from this session." Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5.md (saved copy `sources/s23.txt`).
6. Most helpers load the rule files by themselves; the built-in Explore and Plan helpers do not. No helper sees the conversation.ˢʳᶜ Quotes: "Explore and Plan start without your CLAUDE.md files"; "The main conversation still has your full CLAUDE.md when it reads these subagents' results, so most rules don't need to reach the subagent itself. If a rule must, ... restate it in the prompt you give Claude when delegating." Source: https://code.claude.com/docs/en/sub-agents.md (saved copy `sources/s4.txt`).
7. In the deck's own checks, a fix in one round caused a new fault in the next: plain-word lines added in rounds 1 and 2 made slides too tall in round 3.ⁱⁿᶠ (helper-read and marked inferred by the helper; fix: I open the round 1 to 3 receipts for section f before any fix to it) Source: NOTES `recorded_mistakes.md`, part C, "Pattern" (marked inferred by the helper).
8. A check passed while the work was wrong.ⁱⁿᶠ (helper-read; fix: I open the section-b receipt before relying on that check script) Source: NOTES `recorded_mistakes.md`, kind 15: section-b receipt "Ran check_part.py; it passes despite the defects".

## 3. The method: what is different this time

Every line M1 to M20 is (mine): my proposal, not Jackson's decision. He can strike or change any of them.

Each line names the recorded cause it answers. Anything a script can check is checked by a script, not by my memory of a rule (point 2 above).

M1. REPLACED by his answer "You, by looking" (2026-11-10; see the answers at the top): a piece is done only when Jackson has looked at its pictures and test results and said so, once per deck Part. The two proof files (the saved test output and the pictures) are what he is shown, not the finish line. Original wording, kept: M1. A piece is "done" only when two things exist as files: the command that proves it with its saved output, and a receipt from a checker who did not build it. No file, not done. I do not write the word "done" for a piece without both paths beside it. (Answers: called done before checked.)
M2. Every reply to Jackson opens with the checks run that turn and their output lines. A claim with no tool result from that turn is cut or marked. (Answers: wrong or remembered facts. Source: point 5.)
M3. Before a step starts, I open the skill file for that step and copy its required steps into that piece's checklist. Each step is ticked with its proof, or the piece stops and the skipped step goes to Jackson. I do not work from what I remember a skill says. (Answers: skill steps skipped; named skills not used.)
M4. One piece is one section file or one fault kind in one file. One checker run covers one file. (Answers: too much at once. Rule: "Small pieces, never the whole thing at once".)
M5. After any change to a slide's words or layout, the full test run and a fresh picture of that slide come before the checker sees it. (Answers: fixes that cause new faults. Source: point 7.)
M6. A checker's brief holds only Jackson's quoted words, the approved spec's criteria, his reference pictures and the files to check. Never my reasoning or my own checklist. (Answers: checks that pass while the work is wrong; design below his bar. Source: NOTES `recorded_mistakes.md`, kind 20 cause.)
M7. Every helper brief restates the rules that bind it (read-only or not, no git writes, plain words, sources, a "Not done" list at the end) and names its model and effort. A helper's "Not done" list is either sent back to be finished or put to Jackson. (Source: point 6. Rule: "Helpers run on Sonnet or Haiku".)
M8. A progress file in this session folder is updated at the end of every piece: what is done with its two proof paths, what is next, what waits on Jackson. A restart reads it first. (Answers: state lost at a restart. The old `tasks/todo.md` showed 0 ticked boxes with the deck already built.)
M9. Any choice I make that is his goes in the file marked "(mine)" and is asked, one question per message, in the question box. Before asking, I search the answers record for his answer. (Answers: acting as the client; questions already answered.)
M10. Before any design change I read `/Users/andre.richardson/Documents/jackson-richards/TASTE.md` and his reference pictures, and the change is judged against those. (Answers: design below his bar. Source: memory note "Taste baseline".)

M11. Words marked "Not stated in the sources": a script searches the source page and the word list for each such word; any word found there fails. (Answers: telling a new reader "Not stated" when the sources state it.)
M12. Every technical quote on a slide has an everyday-words line beside it; a script counts quotes with none. (Answers: quotes with no plain line.)
M13. Every test names the spec criterion or Jackson's words it proves, and is shown failing on a bad page before it counts. (Answers: tests that do not check what he asked for. Rule: "Test what Jackson asked for".)
M14. Before a piece starts I list each part of his ask for it and whether it can be done in full. Anything that would be cut or changed goes to him first. (Answers: his ask watered down. Rule: "Never water down Jackson's request".)
M15. Three check rounds at most per piece. If the third does not pass, I stop and tell him what is open. (Answers: loops that do not end. Rule: "Plans pass review in three rounds at most".)
M16. A fresh reader is asked one thing only: name every word a new hire would not know. Each named word is explained or replaced. (Answers: words he cannot read.)
M17. Any tool, file or check that fails is reported at the top of that same reply with the cause and options. Work that does not depend on it goes on. (Answers: failing silently; blocking myself. Rule: "Fail closed; nothing fails silently".)
M18. Replies show results and questions, not accounts of what I did wrong. (Answers: reporting mistakes in place of fixing them. Memory note "Fix, don't report mistakes".)
M19. A script searches every file I write for pointers by line number; any hit fails. (Answers: line-number pointers. Rule: "Point to rules by name".)
M20. A script matches every quote in every file I write, word for word, against the file it cites. (Answers: shortened or changed quotes. Rule: "Work from the record".)

M11 and M12 are scripts that do not exist yet; writing them is a later piece and waits on his approval. (earlier: "M11, M12, M19 and M20 are scripts that do not exist yet" — wrong for M19 and M20, corrected 2026-11-10 by the round 2 handoff-fix helper.) Scripts that exist, each run by that helper on 2026-11-10: (1) a quote check, /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-05-bat-code-review-workflow/check_quotes.py, run as `python3 -I <that file> <his-words-all.md> <file>...`; it lists each "double-quoted" phrase not found word for word in his words, so a person sorts his quotes from other quoted text; this is close to M20 but not the same: it does not match against the file a quote cites (mine reading). (2) a line-number-pointer check, /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/02-build-rule-pointer-check/check_rule_pointers.py, run as `python3 -I <that file> <folder>`; this is M19 (it printed "ok, 0 line-number pointers" on the handoff folder). Full list with commands and results: the handoff, section "Repository state".

Limit of this method, stated plainly: M1 to M20 are still written lines that I follow, apart from the scripts. By point 2, that is weaker than a hook. Decision 3 in section 7 is about that. Until it is answered, this plan does not fully answer "how will the mistakes not repeat"; it answers only "what I will do", which is what failed before.

## 4. Skills, by the step each serves

From NOTES `skills_inventory.md`, Part 7 (a helper read the files; about half were read by its own helpers). "Usable" is what that inventory found on this Mac.ⁱⁿᶠ (I did not open the skill files; fix: M3, each is opened in full at the step that uses it.) The table's "Usable now?" column is the helper's reading, not a decision.

| Step | Skills | Usable now? |
|---|---|---|
| Look at every slide in a browser | webapp-testing | Yes: Playwright, a tool that drives a browser from a script, is installed for Python with its browser |
| | browser-testing-with-devtools | Not seen: needs a browser link (chrome-devtools) that was not among this session's tools; whether it is switched on was not checked |
| | playwright-cli | No: the command is not installed |
| Fix layout faults | frontend-ui-engineering, web-design-guidelines, design-skills:accessibility-audit, design-skills:design-critique | Yes |
| | arrange, typeset, polish, clarify, critique | Not as written: each says to run a `/frontend-design` setup step first. A frontend-design skill is on disk, but the setup steps these skills call for are not in it, and the settings file they expect (`.impeccable.md`) was not found |
| Wording plain and true to source | design-skills:ux-writing, deep-learn, claims-verification, writing-quality:claim-boundary-checker, jx-research | Yes |
| Tests that fail first | test-driven-development, with webapp-testing for the browser script | Yes |
| Small pieces | planning-and-task-breakdown, incremental-implementation, jx-logic-sequential-thinking | Yes |
| Attack my own drafts | jx-logic-red-teaming-ideas, doubt-driven-development | Yes |
| Separate checker with a receipt | bat-code-review-workflow (the review train), jx-audit-tree-shake, claims-verification | Train: not confirmed able to finish a run (see decision 4) |
| Facts with proof | jx-research | Yes (used this session; its record check printed PASS, per the helper) |
| Questions to Jackson | jx-query | Yes |
| Handoff | jx-handoff | Yes |
| Keep my context small | context-engineering | Yes |

Skill rules that disagree with each other (15 listed in the inventory, Part 6). The ones that touch this work: how to review (five different rules); minimum text size (16px in one design skill, 14px in two others; the approved spec says 20px); two skills say to commit, his rule says every git write waits for his yes. His rules and the approved spec win over a skill; where his rules are silent, it is asked.

## 5. Piece 1 (the only piece planned in detail)

**Judge the deck as it stands. Change nothing.**

Why first: the deck was last rebuilt at 07:56:43 and the newest receipt is from 07:43:10. The receipt meant to cover the rebuild, `check-kitt-deck-v2-visual-2026-11-10.md`, does not exist. (Checked this session by file times and `ls`.)

Steps:
1. Run the deck's test file with its `--full` option, from DECK, and save the output beside the old run. DONE 2026-11-10: the command was `python3 tests/test_slice.py kitt-catch-up-slides.html --full`, run from DECK; output saved in `reports/deck-v2/pickup-2026-11-10/run-full.txt`, last line "SUMMARY: 11 passed, 0 failed" (before fix 1; after fix 1 the same command gave "SUMMARY: 12 passed, 0 failed", saved in `fix1-green-r2.txt`). Skill: webapp-testing. Proof: the saved output file.
2. Take a picture of every one of the 78 slides at his two screen sizes, 3440 by 1440 and 2056 by 1329 dots. His words in the approved spec: "3440x1440 and 2056x1329 are my two sizes", then "Only my two sizes".ˢʳᶜ Proof: the picture files and a count of 78 per size.
3. A separate check of those pictures and the deck file against the approved spec's 10 success criteria and his last complaint ("jumbled and overriding each other and unreadable"), leaving receipts in CHECKS. How that check is run stays one line until decisions 4 and 5 are answered.
4. I open the failing receipts already in CHECKS for sections e, f, g, the frame slides and the word list, and list each blocking item as still present or gone, with the slide text quoted.
5. Report to Jackson: the test output, the receipts, the list from step 4, and the pictures for him to open.

Done when: all five proofs exist as files, and the report names every path.
Not in this piece: any fix.

## 6. Later pieces (one line each until section 7 is answered)

- Fix what piece 1 finds, one section file per piece, tests first.
- Add the missing tests (every source point present; each Part link; text size in a small window).
- Whole-deck check with a receipt.
- New walkthrough for the current layout; report to Jackson.
- Bring `tasks/plan.md`, `tasks/todo.md` and the skipped ledger up to date; write a handoff.
- After the deck: the Stop hook and gate he set aside.

## 7. Decisions that are Jackson's

1. ANSWERED 2026-11-10: "Keep it". Original wording kept: The right-hand sidebar: keep it as built, or change it. (Blocks every layout fix.)
2. Where this plan lives: replace the old `tasks/plan.md` (10 open boxes) and `tasks/todo.md` (11 open boxes), or keep both.
3. ANSWERED 2026-11-10: "You, by looking" (see the answers at the top). Original wording kept: Enforcement. He said of the hook: "leave it to do after you finish this slide deck and just do the right thing post compact". Anthropic says: "If something has to happen every time, make it a hook, a deny rule, or a managed setting." These pull apart. Rule "Anthropic's advice wins, with Jackson's approval" sends it to him.
4. How work is reviewed. His rule: each review is a run of the review train, "never review a plan or any work with reviewers launched by hand", with a bootstrap exception while the train cannot finish a run. Whether the train can finish a run today was not tested this session.
5. Separate checkers. His rule requires one with a receipt. Anthropic's pages differ by model: "Separate, fresh-context verifier subagents tend to outperform self-critique." (Fable 5 page) against "do not use subagents to verify or double-check your own work." (Opus 5 page). Same rule sends it to him.
6. The section-file route the last agent took in place of the planned content map: accept or not.
7. The work account's spend limit: lifted or not.

State of section 7 on 2026-11-10: decisions 1 and 3 are ANSWERED ("Keep it"; "You, by looking"). Decisions 2, 4, 5, 6 and 7 are OPEN.
Also open, added 2026-11-10 by the handoff-fix helper (not a numbered decision above): how the refresh reaches Slack, Teams and Confluence; whether #temp-p1-get-app-running may be read; and the Teams conflict between his words "dont access teams channels, just grab meetings notes and transcripts to keep me always in the know" and "You also need to be interfacing with Slack, Confluence, Microsoft Teams, and GitHub." See the handoff, "Open Questions". Also open, added 2026-11-10 by the round 2 handoff-fix helper: (a) the approved spec (S/plans/deck-v2-spec.md, section "Boundaries": "Never: publish or upload; git writes ("no git right now"); new research; opinion in the deck.", and Assumption 2: "Content comes only from the existing catch-up page ... no new research.") pulls apart from his newest words ("You may start, but also realize that more has happened today...", "Interface with the Glean CLI...", "These will be repeat processes...") and it is not settled: it goes to Jackson as a question; (b) the jx-query skill, step 4, says "run the jx-logic-decision-matrix skill on the options" before a question is shown, while that skill's tool sends text to its own separate model and he has not allowed it: also a question for him.

## 8. How this plan fails, and the guard for each

- Fails if M1 to M10 are skipped under pressure, as written rules were before. Guard: decision 3 (a hook), and until then M1's two-file test, which Jackson can check by opening the paths.
- Fails if a checker passes bad work. Guard: M6, and Jackson's own look at the pictures in piece 1 step 5.
- Fails if the helper notes this plan rests on are wrong. Guard: I matched 8 of the Anthropic quotes to their saved pages myself this session; the mistake kinds and the skills table are helper readings, marked as such above, and are rechecked at the step that uses them (M3).
- Fails if piece 1 grows into fixing. Guard: "Not in this piece: any fix."
- Fails if the method itself becomes the slow part (his words in the record: "You are over-planning, you're over-engineering"). Guard: no guard found yet beyond keeping each piece to one file. Open.

## 8b. Red-team run (Jackson's "yes", 2026-11-10)

Tool: the devils-advocate tool his `jx-logic-red-teaming-ideas` skill names, session c3b5ee60-84f2-4026-870d-564159936bca. Two of its three parts finished; the six-angle part was still running when this was written, and one assumption record was cut short by the tool.

What it found, in its words:
- Rated critical: "Written rules (M1-M10) followed by the same agent can prevent the 25 documented mistake types from recurring". Its alternative: "Assume written rules provide zero enforcement and design the method around externally verifiable artifacts".
- Rated critical: "The \"separate checker\" in M1 and M6 provides independent validation despite being the same AI agent in a different conversation". Its alternative: "Define \"done\" as: (1) files exist, (2) client has seen visual output and approved, or (3) automated tests pass".
- Rated high: M3's self-made checklists "creates an illusion of process compliance".
- Rated high: M5 will not be followed reliably; its alternative: "timestamp all screenshots and test outputs, then verify timestamps match".
- Failure story rated high: "The Illusion of Compliance - Agent Reports Success While Breaking Every Rule".
- Failure story rated medium: one of Jackson's decisions changes many slides at once and earlier receipts go stale.

This agrees with check round 1 item B11. Both say the same thing: the method as written is not yet an answer. Decision 3 carries the choice.

## 9. Not checked

- Check round 1 items B4 to B11: B4, B5, B6, B8, B9, B10 edited after the receipt; not yet re-read by a fresh checker. B7 and B11 rest on decisions 3 to 5.

- The review train was not run on this plan.
- I did not open the 43 deck receipts, the skill files, or TASTE.md myself this session; helpers did the first two.
