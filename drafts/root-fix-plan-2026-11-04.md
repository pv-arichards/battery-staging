# Root-fix plan: why agents keep breaking your rules and why drafts keep failing review (version 3)

Status: UNCHECKED. No separate agent has checked this file.

Plan only. This file is text and changes nothing by itself. The reviews of version two are `/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-04-root-fix-plan-v2-doubt.md` and `/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-04-root-fix-plan-v2-claims.md`. The 30 problems in the first review and the 21 claims in the second are each closed or kept as a stated trade-off in Part B, section one. Version one is saved at `/Users/andre.richardson/Documents/jackson-richards/drafts/root-fix-plan-2026-11-04.v1.md` and version two at `/Users/andre.richardson/Documents/jackson-richards/drafts/root-fix-plan-2026-11-04.v2.md`. This is draft three of three, the last your rule allows.

# PART A. Plain words

## Words I use

- Assistant: the Claude you talk to.
- Helper: a second assistant that the first one starts to do part of a job. A copy is a helper that starts with the whole chat so far.
- Check: a small program that runs by itself at a fixed moment, such as just before a helper starts. A check can say no.
- Rules files: your main rules file in your home folder, and the rules file of this project.
- Untrusted folder: a folder where Claude Code asked whether you trust it and you did not say yes.
- Cloud session: a Claude Code run on Anthropic's computers instead of your Mac.
- Pop-up: the message that appears in the corner of your Mac. Ping: the sound or title change in your terminal window.
- Dev mod: the guard add-on already built in your Claude Code folder. It runs only in sessions that load it.
- Explore and Plan: two built-in helper kinds, one for looking around and one for planning.

## The short version

- Your rules are written notes that the assistant reads. Nothing forces it to follow them. Anthropic says a note like that "works most of the time, not every time". ˢʳᶜ
- You keep one hundred thirty-one rule notes and sections. Only two of them are even partly guarded by a check that stops a break. The count looks only at checks that are installed, not at permission pop-ups. ˢʳᶜ
- Every helper starts with a blank window. Two kinds, Explore and Plan, start without your rules files. A helper that is not a copy gets neither your memory notes nor your voice style. A copy sees the whole chat and gets your voice style. ˢʳᶜ
- Your rules disagree head on in six places and pull against each other in four more. Anthropic's page says that when two rules disagree, the assistant may pick either one without a reason. ˢʳᶜ
- The only test on Claude Code itself found that two things moved together, not that one causes the other: one easy rule was followed less as the assistant wrote more in a session. Nothing was tested to cure it, and no source gives a cutoff. ˢʳᶜ
- Your two written rules about drafts, run every check first and stop at three, are only text. Nothing runs them. ˢʳᶜ
- The same kinds of mistake come back round after round. Most later findings repeat a kind already found. Chance alone would explain most of that, so the repeat is real but modest. ˢʳᶜ
- About one problem in six that reviewers found is a kind that a program alone is meant to handle. Almost all the rest need an agent or you, and a handful need nobody. ˢʳᶜ

## What I already know from your answers

I use these and do not ask them again. Your exact words are in Part B, section two.

- Source marks are not codes. ˢʳᶜ
- Ask every question that does not depend on another at once. Hold the ones that do. ˢʳᶜ
- No guesses, ever. ˢʳᶜ
- Do not report my own mistakes; fix them. ˢʳᶜ

## What the plan does

- Fix one. A check looks at the model each helper is about to use. It can say no to a missing model and to a model that is not Sonnet or Haiku, after your answers on rollout and bigger models. It cannot see the model of a copy of the session. Your dev mod can, but only in sessions that load it. A second way for copies, which works without the mod, needs a test first. Until then copies are covered only where the mod is loaded. ˢʳᶜ for what the mod does; ⁱⁿᶠ for the second way, which is untested.
- Fix two. Before a review helper starts, a check reads every file named in the job text. It looks only at files that say they are a draft: the first line carries the word version and a number, and a Status line sits in the first six lines. Evidence and record files are left alone. A draft that fails the draft script does not go to review once refusing is switched on (your rollout answer below), and you are told. The fourth different version of one draft, or the same unchanged version sent again after a refusal, makes the check ask you. Only your answer lets it through. ⁱⁿᶠ for whether the question reaches you in each way you work, and for whether anything but you can answer it; the first test finds out.
- Fix three. Whether helpers are handed a rules list when they start depends on where you want each rule to live. Reports from the helper kinds you choose end in a fixed shape. Both are your answers below.
- Fix four. Your rules are cleaned up only by your answers.
- Fix five. Your corrections are counted before and after, to see whether any of it worked.
- Long sessions. Version one had a piece that refused edits in long sessions. It is a question below. Nothing is built for it until you answer.

## What stays a reminder

- A complaint would be fully enforced if a program refused the exact thing you complained about. Not one of your thirty complaints is fully enforced by this plan. ˢʳᶜ (counted by script)
- Five are refused in part: a program refuses one piece of the complaint, and the rest is still a reminder. ˢʳᶜ (counted by script)
- Nine have no refusal at all. What reaches the assistant for them depends on your answers about the rules list. ˢʳᶜ (counted by script)
- Sixteen are not covered. Most are about how I speak to you, which needs its own plan. Others cannot be told apart by a program. The full list is in Part B, section six. ˢʳᶜ (counted by script)

## When a check cannot run

- Every way a check can reach you can fail. The pop-up on your Mac fails silently if the Script Editor app has no notification permission. The ping in your terminal is ignored in background runs. The warning line is dropped for some kinds of event. So no check can promise that you will see it. The first test finds out which ones reach you in the apps you use. ˢʳᶜ
- When a check crashes, hangs or cannot start, the action goes ahead unless a setting says block. Your own words point two ways on this, so it is the first question below. Every check is built so that either answer is a change to two settings and nothing more. ˢʳᶜ
- Some checks cannot stop anything at all. A helper cannot be stopped from starting. A change to your settings files cannot be stopped without hiding the message. For these the plan can only tell you. ˢʳᶜ
- In an untrusted folder none of your checks run. In cloud sessions your personal settings are not read. A setting in a project can also turn all your checks off. No check can tell you about any of these three, because the checks are what is off. ˢʳᶜ
- These routes are not covered by the draft check: a helper that is resumed, a draft pasted into the job text with no path, a draft that does not say it is a draft, your own assistant showing you a draft, and a launch from a workflow script until a test says otherwise. Part B, section five, lists each one. ˢʳᶜ

## What I will not do

- I will not run a test or change any file of yours without your yes for that piece, each time.
- I will not change or remove any of your rules without your answer. Every such change is a question below.
- I will not give you a guess or a pick. Where a fact is missing, I say it is missing.

## Order

- Three pieces can start on your yes alone: a first test of what the docs leave open, a fix to the draft script, and a trial run of the draft script on old drafts. The first test also needs one answer from you, which apps you use, because only you can see your screen.
- The launch check and the review check wait on some of your answers below.
- Everything after that waits on your answers and is named in one line only.

## What this plan cannot promise

- No source measures how often these fixes work in your setup. The plan counts your corrections before and after to find out. ˢʳᶜ
- A program cannot tell whether a case was left out or whether a line means what its source says. Those stay with an agent or with you. ˢʳᶜ
- A check can be gone round by a shell command, because the filter for shell commands is best effort. The limits are listed in Part B. ˢʳᶜ

# PART B. For the builder

Doubt skill: only the RECONCILE step was applied here. The fresh-context reviewer steps cannot run nested inside a helper, so the two existing independent reviews are the reviewers. Cross-model skipped: non-interactive context. Claim skill: the 21 flagged claims were each narrowed, sourced, marked or dropped (B1b); a new full ledger is for a separate agent.

## B1. Where each of the 30 problems went

Sources: the doubt review of version two (30 numbered findings), the claims review of version two (21 claims marked uncertain or unsupported), and the nine pointers the doubt review says did not hold. Classes follow the doubt skill: ACTED ON (a real issue, changed), TRADE-OFF (real, kept for a stated reason), NOISE. The Confirmed column says whether the fix location was re-opened in the finished file and the stated words were found there (script: confirm-locations.py in the data folder, output saved beside it). Numbers are counted by script after writing.

### B1a. The 30 findings of the doubt review

| N | What was found | Class | Where it went | Confirmed |
| :- | :- | :- | :- | :- |
| 1 | Fail-closed answer quoted cut at both ends; the conflict was marked closed; the design blocks on a crash | ACTED ON | Open question When a check cannot run (both quotes whole, no pick); B2 conflict table row six; B5b has either answer as one switch | yes |
| 2 | Launch check refused evidence files, had no way out, and the stop counter was double | ACTED ON | B5a draft-check row (self-declared marker, run on files in the data folder); B5d (counter is path plus hash, R1 left out, ask route is the way out) | yes |
| 3 | "Every helper" model check false for copies of the session | ACTED ON | B5a two fork rows (settings layer and mod layer) with what each covers; B5e fork row; Part A fix one | yes |
| 4 | Choices of his decided: short list contents, delivery file, dropped session-limit piece | ACTED ON | Part A (no complaint is assigned to a list); Open questions Where each rule lives and Long sessions; B5c waits on Where each rule lives | yes |
| 5 | Part A said no helper gets the voice style; an Open question repeated it | ACTED ON | Part A short version, third bullet; Open question Where each rule lives | yes |
| 6 | Words missing where the table said they were (association, set to block, by session length) | ACTED ON | B4 row one ("set to block"), B4 row four ("an association"), piece eight ("by session length") | yes |
| 7 | Part A said a check always tells you; the sketch had no channel to you | ACTED ON | Part A section When a check cannot run; B5b sketch prints systemMessage and terminalSequence | yes |
| 8 | Two of the thirty classes inflated | ACTED ON | B6 rows eight and fifteen; counts rerun | yes |
| 9 | Flat claim that effort is not visible ignored a documented field | ACTED ON | B3 effort row (hooks:738); B5a effort row; Pr2; B6 row 27 | yes |
| 10 | First test needs you to look at your screen; no question on your apps; verifier edited live files | ACTED ON | Open question Which apps you use; B8 piece one; B8 piece two (verifier works on copies) | yes |
| 11 | Old-checks question hid that one check guards a rule still on your main page | ACTED ON | Open: four questions, one per check | yes |
| 12 | Confidence question left out what you said about it | ACTED ON | Open question Confidence level (your two other quotes whole, third option) | yes |
| 13 | Report check: reports lost after three denials, collides with other return formats, eight cap asserted for helpers | ACTED ON | B5a report rows (scope is your answer, own counter); Open question Which helpers get the report check; B7 loss row kept as a trade-off | yes |
| 14 | "Looked at nothing" rule left "core" undefined and would refuse drafts with nothing of a kind to check | ACTED ON | B8 piece two lists the core checks by id and gives each a stated-reason path | yes |
| 15 | Register race; gate files unprotected; ConfigChange omits local settings; scan is one time | ACTED ON | B5d (lock); B5a watcher row (FileChanged, settings files, gate files); B7 rows, with the one-time scan named as a trade-off | yes |
| 16 | Rules file cannot be both his words and plain statements; rules id is no proof of delivery | ACTED ON | B5c (his exact words inside factual sentences, tested by Pr7; token made by the hook, not stored readable); the limit kept in B7 | yes |
| 17 | Part A had unmarked facts and undefined words | ACTED ON | Part A section Words I use; marks on every claim | yes |
| 18 | Conflict seven was recorded from the author's summary | ACTED ON | Open question State a reading or ask; B2 conflict table row seven | yes |
| 19 | Stale claim that no record holds "I don't ever want your guesses" | ACTED ON | B2 guesses row cites speech:220 | yes |
| 20 | Quotes in B2 cut, one used for a different case | ACTED ON | B2 whole messages from his session logs (B2a); table of answers about speech checkers applied here by analogy | yes |
| 21 | Matcher and cite slips (ConfigChange lines, terminalSequence, internal agents) | ACTED ON | B5a watcher row; B3 rows for terminalSequence | yes |
| 22 | Wrapper timer not in the sketch; no timeout command on the Mac | ACTED ON | B5b: the gate's own timer, no shell timer | yes |
| 23 | Edge cases of the launch check unstated | ACTED ON | B5a model row (aliases, ids, types with their own model); B5e (scratch copies, self-declared marker) | yes |
| 24 | "Two stale items" unnamed | ACTED ON | B8 piece five names them; Open question Old leftovers | yes |
| 25 | Options without hybrids | ACTED ON | Open questions: hybrid option added where a hybrid exists | yes |
| 26 | Checker-rate caveat dropped | ACTED ON | B4 row six ("too few for a reliable rate") | yes |
| 27 | Open list said nothing waits on another; one answer covered four checks | ACTED ON | Open section opening; four check questions | yes |
| 28 | Claim that only mechanical complaints get a check did not match the table | ACTED ON | B6 opening sentence and rows one and fifteen | yes |
| 29 | Wrapper cannot tell which helper wrote a table file | ACTED ON | B5f (write-event recorder with agent id; shell-write limit named) | yes |
| 30 | Pointers that named pieces and wording not there | ACTED ON | B8 piece eight; B5a mod-load sentence; Part A routes bullet | yes |

### B1b. The 21 claims marked uncertain or unsupported

| Claim | What was wrong | Class | Where it went | Confirmed |
| :- | :- | :- | :- | :- |
| C03 | No helper gets memory or style, stated without the copy case | ACTED ON | Part A short version, third bullet | yes |
| C12 | "The rest need an agent or you" ignored kinds that need nobody | ACTED ON | Part A short version last bullet; B10 row with the counts | yes |
| C22 | Three ways to reach you stated as certain | ACTED ON | Part A section When a check cannot run, first bullet | yes |
| C23 | "Never lets the action through quietly" too wide | ACTED ON | Part A section When a check cannot run, second and third bullets | yes |
| C29 | Row descriptions said to match receipts, not all checked | ACTED ON | B1d rows rewritten from the version one receipts, each source id checked by script; B0 says what was compared | yes |
| C33 | R14 said Part A names non-copy helpers; it did not | ACTED ON | Part A short version, third bullet | yes |
| C41 | The statement that neither speech nor asks holds the sentence was false | ACTED ON | B2 guesses row cites speech:220 | yes |
| C62 | Eight-continuation cap stated for helpers | ACTED ON | B3 row on the cap (stated for Stop hooks only); Pr4; B5a SubagentStop row has its own counter | yes |
| C71 | "Desktop app not named" too wide | ACTED ON | B3 probe list, Pr1 wording | yes |
| C80 | Effort not checkable, stated flat | ACTED ON | B5a effort row | yes |
| C86 | Return shape "taken from his words", exit code form not in his words | ACTED ON | B5a shape paragraph | yes |
| C98 | The words small pieces are not at the cited lines | ACTED ON | B5g (cites research:108-109 and research:126 for what they say) | yes |
| C99 | asks range overstated | ACTED ON | B6 opening sentence (asks:13-41 and asks:45) | yes |
| C104 | Effort not visible, stated flat (second place) | ACTED ON | B6 row 27 | yes |
| C108 | Eight blocks on SubagentStop stated | ACTED ON | B7 report-loop row | yes |
| C110 | Line counts: speech was 220, not 216 | ACTED ON | B0 reading depth, counts rerun this session | yes |
| C111 | Reading-depth statement not checkable | ACTED ON | B0 marks it ⁱⁿᶠ with a fix | yes |
| C112 | "Nothing changed" and "version one unchanged" not shown | ACTED ON | Opening paragraph; B0 list of files written and hashes | yes |
| C113 | "Read this session" marks in Open not in the reading list | ACTED ON | B0 lists every file read for the Open section | yes |
| C119 | "Voice style reaches none" ignored copies | ACTED ON | Open question Where each rule lives | yes |
| C123 | Same as C113 for four more files | ACTED ON | B0 reading depth | yes |

### B1c. The nine pointers the doubt review says did not hold

| Row | What did not hold | Source items | Class | Where it went | Confirmed |
| :- | :- | :- | :- | :- | :- |
| R04 | Stop-at-three counted from the draft's own words | A3, D3, D21 | ACTED ON | B5d: path plus file hash, R1 left out of the refusal set | yes |
| R10 | Judgment tables enforce almost nothing; agent id not tied to the file | D12, Gc2, C51 | ACTED ON | B5f write-event recorder | yes |
| R12 | Word association not in the plan | Gc3, C69 | ACTED ON | B4 row four | yes |
| R14 | Part A not narrowed to non-copy helpers | D10, C04, C24 | ACTED ON | Part A short version, third bullet | yes |
| R18 | Words set to block not in B4 | D10 | ACTED ON | B4 row one | yes |
| R26 | Open list said to be rebuilt, not rebuilt | D15, Gm1 | ACTED ON | Open section opening; four check questions | yes |
| R33 | Pointed at a piece nine that does not exist | D14 | ACTED ON | B8 piece eight | yes |
| R39 | Timing claim not in piece eight | Gc4 | ACTED ON | B8 piece eight (runs after each piece that changes behavior) | yes |
| R40 | "Only mechanical complaints get a check" did not match the table | Gw1 | ACTED ON | B6 opening sentence | yes |

### B1d. Version one's rows, carried forward with pointers updated

Each row's source ids are checked by script against the version one receipts read this session (doubt, claims, atlas, glean). Row text is rewritten from those receipts.

| Row | What was found | Source items | Class | Where it went | Confirmed |
| :- | :- | :- | :- | :- | :- |
| R01 | No path to you when a check cannot run; a silent pass offered | D1 | ACTED ON | B5b; Part A section When a check cannot run | yes |
| R02 | Wrong fail-closed mechanism; docs answered what was called unknown | D2, C61, A8 | ACTED ON | B3 table; B5b; B7 trust and cloud rows | yes |
| R03 | Review gate keyed on words the agent writes | A1, D3, C40, Gw6 | ACTED ON | B5a draft-check row reads paths and runs the script itself | yes |
| R05 | Routes the review check misses unstated | D3, Gw5, A8, Gm3, C39 | ACTED ON | B5e route table; Part A routes bullet | yes |
| R06 | Main agent showing you an unreviewed draft is outside any launch check | D3, Gw5 | TRADE-OFF | Kept outside: a reply check reads the agent's words, which leaked in an earlier plugin (handoff:124); the Status line is the mark (project:13) | yes |
| R07 | Asked for an explicit review mode | Gw4 | TRADE-OFF | Not adopted: a mode flag is set by the agent; the marker and path are what is read (B5a) | yes |
| R08 | The review check passes form, not truth; no backtest | D3, C10 | ACTED ON | Part A one in six; B8 piece three | yes |
| R09 | Hollow pass: only NOT RUN text caught | D16, A2, C76 | ACTED ON | B8 piece two | yes |
| R11 | Session-limit refusal deadlocks and has a bypass | D8, C48, A7, Gc1 | ACTED ON | B5g and Open question Long sessions | yes |
| R13 | Built-and-checked label overstated | D10, C37 | ACTED ON | B5a fork mod row (check3:19, check3:24) | yes |
| R15 | Global rules file said to be the only place a rule reaches helpers | D10 | ACTED ON | B4 row three | yes |
| R16 | Repeat claim left out the chance figure | D10, C09, C28 | ACTED ON | B4 row five | yes |
| R17 | 131 are units; ten places is six plus four | D10, D19, C05, C07, C21 | ACTED ON | B4 rows one and two | yes |
| R19 | Rules-before-drafts claim rests on file dates | D20 | ACTED ON | B4 row five | yes |
| R20 | Report check overclaimed | D11, C41, Gm2 | ACTED ON | B5a report rows | yes |
| R21 | Helper delivery used a rewrite and words; documented route missed | D6, C43, C44, A4, A5 | ACTED ON | B5a delivery row | yes |
| R22 | Mod-only guard works only where loaded | A8, D6 | ACTED ON | B5a mod row; B7 mod override row | yes |
| R23 | Reminders near the point of use | A6 | TRADE-OFF | Not adopted: the live run notes say the model ignored the reasons it was given in all three runs (mods:95), and each added check costs upkeep (research:96) | yes |
| R24 | tool.call and agent.spawn not documented events | Gw2, Gw3 | NOISE | They are mod events (mods:156, spec1:11); settings gates use documented events | yes |
| R25 | Choices made for you | D5, C84, C83, C58 | ACTED ON | Open questions Bigger helper models and When a check cannot run | yes |
| R27 | No question about the short list | D5 | ACTED ON | Held item in the Open section | yes |
| R28 | Part A broke the plain-words contract | D9 | ACTED ON | Part A | yes |
| R29 | Numbers spelled out in Part A | D9 | TRADE-OFF | Kept as words: your rule on numerals is unsettled for plain counts (speech:36, speech:140) and words satisfy both readings | yes |
| R30 | Pieces contradict the promise of no test without your yes | D7, C15 | ACTED ON | B8 opening sentence | yes |
| R31 | Coverage of the thirty complaints unstated | D4, C53 | ACTED ON | B6 | yes |
| R32 | Enforced set "stays at four" unsourced | D13, C72 | ACTED ON | No number; B6 counts | yes |
| R34 | Unknowns promised to a piece that did not list them | D17 | ACTED ON | B8 piece five | yes |
| R35 | Each piece "under five files" unsourced | D18 | ACTED ON | Sentence gone | yes |
| R36 | "Read in full" claim without evidence | C18 | ACTED ON | B0 reading depth | yes |
| R37 | How the dev mod loads | C74 | ACTED ON | B5a fork mod row | yes |
| R38 | Rule sits in "up to three places" | C82 | ACTED ON | Open question Where each rule lives says several places | yes |
| R41 | "No program can find non-plain words" overstated | C13 | ACTED ON | Dropped; B2 no jargon checker row | yes |

Counts, from the count script in the data folder (output saved beside it): 30 doubt findings, all with a row in B1a (30 ACTED ON); 21 flagged claims, all with a row in B1b (21 ACTED ON); 41 version two rows in B1c and B1d together, of which 36 ACTED ON, 4 TRADE-OFF, 1 NOISE; 71 of 71 version one finding ids appear as a source item of a row.

## B2. Answers already given, recorded and not asked

Each quote below is the whole message he sent, taken from his session logs (B2a names the files and times). Where only a note-taker's copy exists, the row says so. A note-taker's copy is named in the Where column after the log.

| Answer | His words | Where | What it settles |
| :- | :- | :- | :- |
| Source marks are not codes | his reply was one word, "no" | log row 4 of B2a. The note-taker also kept a line about it, at speech:210 | Marks stay in replies and files |
| Many questions at once | "when it's questions that you have that determine the next set of questions, then that can be asked one at a time. Ask as many questions up front as possible. But if you have others that are predicated upon the initial batch of questions, then hold those off. Does that make sense?" | log row 1 of B2a. The note-taker also kept a copy that leaves out the last sentence, at speech:190 | The Open section asks every independent item at once and holds dependent ones |
| No guesses, ever | "No. Suggestive does not mean adding your guesses. I don't ever want your guesses. There is no reason why I should ever have to read any of your guesses. I don't care about how fast you do things if it means you're doing it the right way. My only issue is when you rush things which causes you to mess up things and then you're working slower to figure out where you went wrong because you just didn't do it right from the first initial step. If you researched and found facts . Nothing you ever say should be an opinion unless you can't factually source it. No agent should ever do this. I have been saying to stop guessing for months. And you are suggesting once again to guess. It's an affront. An egregious affront to everything I've been stating. There are gigabytes of logs on this computer stating all of my rules, and you still repeat them to this day." | log row 2 of B2a. The note-taker also kept a copy of the same message, at speech:220 | No guess, pick or recommendation in questions; conflict one is settled by this |
| Do not report my own mistakes | "I don't care about you reporting what went wrong. Add that to the list. I don't care about what you did wrong because it doesn't help me. I can't fix it because you need to fix it. You're the problem. So stop telling me about what you do wrong when I can clearly see everything you're doing wrong, which is why I have to keep stopping you so you can go do it the right way. Yet you still refuse to. Go fix everything you keep doing wrong. Stop doing the stuff I keep saying to stop doing." | log row 3 of B2a, where the file and the time sent are named. The note-taker also kept a copy of the first four sentences only, at asks:45 | Conflict two is settled by this |
| No jargon checker, and never name by code | "If I don't understand a word, I will just call it out. Don't worry about this. however do not speak to me in rule numbers such as D10 or PV-56 as these do not offer ctx and reqs the friction of me figuring out what they ref, where it is, and then find ctx" | log row 5 of B2a, where the file and the time sent are named. The note-taker also kept copies of the two parts, at speech:203 and speech:204 | No word-plainness check is built; Part A and the Open section name things in words |
| Helpers on Sonnet or Haiku | "Ensure that you are managing the models that you call your sub-agents on, as well as their effort or reasoning levels. You do not need to launch any agents other than Haiku or Sonnet. If you need an Opus or anything above that, then you must let me know. Otherwise, Sonnet or Haiku. If that's what you're running right now, then fine. If not, then you need to stop your agent and rerun them at the models that I set." | log row 6 of B2a, where the file and the time sent are named. The note-taker also kept a copy of two sentences only, at asks:39 | The model rule; the way to let him know is the question Bigger helper models |

### B2a. The session logs behind the quotes

| Log row | Message | File | Time sent |
| :- | :- | :- | :- |
| 1 | Many questions at once | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/93693643-3fe7-451d-b335-c09587c39f4a.jsonl` | 2026-11-04T21:04:22Z |
| 2 | No guesses | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/93693643-3fe7-451d-b335-c09587c39f4a.jsonl` | 2026-11-04T20:15:14Z |
| 3 | Mistake reports | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/93693643-3fe7-451d-b335-c09587c39f4a.jsonl` | 2026-11-04T09:46:49Z |
| 4 | Replies to the speech-checker questions (marks, outside causes, rollout, uncertainty) | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/93693643-3fe7-451d-b335-c09587c39f4a.jsonl` | 2026-11-05T00:13:15Z and the replies before it |
| 5 | Unexplained words and codes | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/93693643-3fe7-451d-b335-c09587c39f4a.jsonl` | 2026-11-05T00:09:16Z |
| 6 | Helper models | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards-pv-arichards-battery-harness-pv-engineering-squire-dashboard/9eb10f24-0800-4a2e-91df-6be56f74bc34.jsonl` | 2026-10-31T05:24:13Z |
| 7 | Stop and ask (first quote of the question State a reading or ask) | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/6ef57077-7ec0-4156-b20f-2492cabff4d4.jsonl` | 2026-09-24T09:05:29Z |
| 8 | Repeat back what I want | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/f1e6537e-b17e-4578-a69e-6704d545c15b.jsonl` | 2026-09-24T11:20:42Z |
| 9 | Scope reading in one sentence | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/e006dc3c-d305-47bd-a464-35616d2a496f.jsonl` | 2026-10-22T04:59:50Z |
| 10 | Repeat back in three sentences | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/4d7d8505-f7a5-4d3e-86d2-29d960d60864.jsonl` | 2026-10-30T02:01:32Z |
| 11 | Are you sure you are at one hundred percent | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/4d7d8505-f7a5-4d3e-86d2-29d960d60864.jsonl` | 2026-10-30T04:09:19Z |
| 12 | Without lying or withholding | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/6ffcb887-83db-433b-b807-550fc099bee9.jsonl` | 2026-11-03T06:12:07Z |

Rows 7 to 12 are quoted in the Open section. The fail-closed passages are not in these logs: the message of the fourth of November was searched for and not found as a standalone message, so it is quoted as recorded in agents:75 and in a memory note ("exact" in that note), and the Cowork passage is quoted as recorded in handoff:59.

Answers about the speech checkers. The plan does not stretch these to its own checks; each row says what it was asked about.

| Answer | His words | Where | Use here |
| :- | :- | :- | :- |
| Outside causes | "of course and always alert to what goes wrong so that you dont skip them to remain as silent fails" | log row 4 of B2a. The note-taker also kept a line about it, at speech:209 | About speech checkers. Used by analogy only in the question When a check cannot run |
| Uncertainty | "never withhold your uncertainty" | log row 4 of B2a. The note-taker also kept a line about it, at speech:196 | About a judge that answers Unknown. Used by analogy: the plan states its unknowns |
| Rollout | "the former until i see it cutting the right things" | log row 4 of B2a. The note-taker also kept a line about it, at speech:211 | About speech checkers. Not stretched; asked again as Rollout of the checks |

The fail-closed passages are not in the answered table. They point two ways and are one open question; both are shown whole in the question When a check cannot run.

How the ten rule conflicts (audit:89-98) stand:

| Conflict | Status |
| :- | :- |
| 1 suggested defaults against no guesses | Settled by his words, row three above. The rules text is changed in piece five, shown to him first |
| 2 every-fourth audit against no mistake reports | Settled by his words, row four above. Same |
| 3 confidence rating against no confidence guess | Open: Confidence level |
| 4 bigger helper models | Open: Bigger helper models |
| 5 old team and Rubrix lines | Open: Lines about the old team and Rubrix |
| 6 blocking checks against the reach-you rule | Open: When a check cannot run |
| 7 state a reading against ask | Open: State a reading or ask |
| 8 questions section on every message | Open: The questions section at the end of every message |
| 9 the word check | Open: The word check |
| 10 marks against codes | Settled by his one-word answer, row one above |

## B3. What the hooks docs answer, and what they leave open

Answered by the docs:

| Question | Docs answer | Line |
| :- | :- | :- |
| Can a settings hook match the Agent tool by name? | Yes; the tool list includes Agent and Workflow | hooks:1735 ˢʳᶜ |
| Does exit 2 block a launch; do exit 1, a missing program and a timeout let it through? | Exit 2 blocks. Exit 1, not starting and a timeout are non-blocking unless onFailure is block | hooks:783-784, hooks:873, hooks:879 ˢʳᶜ |
| Does onFailure block exist, and for which events? | Yes, on command and http hooks, from v2.1.295; no effect on Stop and SubagentStop; this build is 2.1.317 | hooks:447, hooks:953, mods:2 ˢʳᶜ |
| Does a user-level settings file apply in every project? | Yes, but not in cloud sessions, and only after the folder trust dialog in interactive sessions | hooks:243, hooks:251, hooks:4175 ˢʳᶜ |
| Can a project setting turn his hooks off? | Yes; the value left after settings precedence applies, and a run can pass a setting that turns them off | hooks:712 ˢʳᶜ |
| Do settings hooks run inside helpers? | Yes, with agent_id and agent_type in the input | hooks:255 ˢʳᶜ |
| Does the hook input carry a session id? | Yes | hooks:732 ˢʳᶜ |
| Can a hook put text in front of a helper, including Explore and Plan? | Yes, SubagentStart additionalContext; it cannot block the start | hooks:298, hooks:2568 ˢʳᶜ |
| Where does a failed SubagentStart hook's error show? | In the helper's own transcript, not the parent's | hooks:1007, hooks:1025 ˢʳᶜ |
| Can a hook read a helper's report? | By SubagentStop last_assistant_message, or for helpers that report through SubagentHandback by its tool_input.message; internal agents have an empty type | hooks:1928, hooks:2591, hooks:2593-2595 ˢʳᶜ |
| Can a hook refuse a Handback report? | Yes; Claude Code tells the helper up to three times, then the helper ends without a report | hooks:1997 ˢʳᶜ |
| Is the eight-continuation cap stated for helpers? | It is stated for Stop hooks. SubagentStop uses the same decision format, but the page does not state the cap for it | hooks:2746, hooks:2618, hooks:2808 ˢʳᶜ; for SubagentStop the cap is ⁱⁿᶠ. Fix: Pr4 |
| How does a hook tell the user something? | systemMessage, shown as a warning; terminalSequence for a desktop alert in an interactive terminal only | hooks:724, hooks:1067-1068, hooks:1094 ˢʳᶜ |
| Do any events drop systemMessage, and does terminalSequence still work there? | Notification and ConfigChange drop systemMessage; the page says terminalSequence works on events that discard systemMessage | hooks:2545, hooks:2981, hooks:1058, hooks:1092 ˢʳᶜ |
| Can a hook prompt him instead of refusing? | Yes, permissionDecision ask shows the reason in the permission prompt; in auto mode the classifier does not decide it; in a -p run nobody can answer and the call is denied | hooks:1962, hooks:1990-1993 ˢʳᶜ |
| Does a deny hold in every permission mode? | Yes | guide:972 ˢʳᶜ |
| Can a mod override a blocked call? | Yes, when the machine has no managed settings and he is not signed in with a Team or Enterprise login | guide:976-978 ˢʳᶜ |
| Is effort visible to a hook? | Effort is a common input field: the level in force where the hook runs, including a skill's or subagent's level, on models with effort. The Agent launch table lists prompt, description, subagent_type and model only | hooks:738, hooks:1909-1912 ˢʳᶜ |
| Is the Bash if filter a hard gate? | No, it is best-effort; use permissions for a hard allow or deny | hooks:434 ˢʳᶜ |
| Is the additionalContext length capped? | Yes, at ten thousand characters; over it the text is replaced by a file path and a preview, and Claude is not asked to read the file | hooks:1050, hooks:1053-1054 ˢʳᶜ |
| Can a hook learn the session's model? | SessionStart may carry model but can omit it; PostModelSwitch follows changes, including automatic fallback and resume, but not a one-turn fallback | hooks:748, hooks:1263, hooks:3499-3506 ˢʳᶜ |
| Can a hook watch a file whatever wrote it? | FileChanged does, including a shell command; SessionStart can name paths to watch; the message shows as a brief terminal notification | hooks:3066, hooks:1304, hooks:3139 ˢʳᶜ |
| Does UserPromptSubmit fire only on what he types? | No; also on scheduled tasks, on a background helper reporting back and on messages from other sessions | hooks:1474-1478 ˢʳᶜ |

Left open by the docs (each is a probe in piece one):

| Probe | Question | Why the docs do not answer it |
| :- | :- | :- |
| Pr1 | Which of systemMessage, terminalSequence, the pop-up and the hook-error notice reaches Jackson in each app he uses, without opening the transcript view? | The page names the Desktop app as a place hooks fire (hooks:13) but its channel text does not say which message reaches Desktop (hooks:724, hooks:1067-1068, hooks:1094); the notice may need the transcript view (guide:1065) |
| Pr2 | Does a hook on an Agent launch see the effort asked for the new helper, and does effort.level read inside a hook that fires in a helper show the helper's own level? | The launch table lists no effort field (hooks:1909-1912), the common field is the level in force where the hook runs (hooks:738), and this session's Agent tool takes an effort setting |
| Pr3 | Does a launch made by a workflow script's agent() call reach a PreToolUse hook matched on Agent? | Workflow is a listed tool (hooks:1735); calls inside a script are not named |
| Pr4 | Does the continuation cap apply to SubagentStop, and does a block count reset when the helper calls a tool? | The cap is stated under Stop (hooks:2746) |
| Pr5 | Does SessionStart carry the model at the start of his sessions, does PostModelSwitch fire for his model changes, what does the Agent launch input hold when the launch is a copy of the session, and what model does a copy started from inside a helper inherit? | model can be omitted (hooks:1263); the launch table does not name a copy (hooks:1909-1912) |
| Pr6 | Does a hook's ask reach him as a prompt with the reason in each permission mode he uses, including bypassPermissions, does his existing permission notifier fire for it, and can nothing in the session but he answer it? | The page says ask prompts the user (hooks:1962) and describes auto mode (hooks:1990-1993); other modes are not described there |
| Pr7 | Does a rule written as a fact that quotes his exact words get applied by a helper, and is the same rule written as a command surfaced to him instead? | The page advises facts and warns that commands can be surfaced (hooks:1148) |

## B4. Root causes, corrected

| Cause | What is wrong | Evidence | Fix in this plan |
| :- | :- | :- | :- |
| 1 Advisory text | Rules are context the model weighs, not enforced configuration. The audit counts 129 of 131 units with nothing that blocks a break; it looked at installed checks only, not permission prompts. The four installed checks that block are set to block; no source observed one blocking (searched audit:104-113: the audit describes configuration, not a block) | research:100-102, audit:28-35, audit:108-113, audit:20 ˢʳᶜ | Gates in B5a |
| 2 Rules disagree | 19 duplicate clusters; 10 conflicts, 6 direct and 4 tension; the docs say Claude may pick one arbitrarily. The one Claude Code test found no detectable effect of contradictions on one easy rule | audit:81, audit:100, research:51, research:117 ˢʳᶜ | Rule clean-up (piece five), by his answers |
| 3 Helpers start without the rules | Fresh window; Explore and Plan load no rules file; memory and output style do not reach non-copy helpers; the project file and the main rules file do; a copy gets the style | research:68, research:70, audit:9-15, mods:177 ˢʳᶜ | Delivery in B5c, shaped by his answer to Where each rule lives |
| 4 Long sessions | An association in one study, not a tested fix: compliance with one easy rule fell about 5.6 percent in odds per function written; no cutoff is given; nothing was tested as a cure | research:117, research:129, research:131 ˢʳᶜ | The question Long sessions; a count by session length in piece eight |
| 5 Nothing gates review | 1,101 findings reported by helpers; per-review counts barely fall by round; 313 of 345 later findings repeat a kind, against about 272 by chance. Rules and causes existed before almost every draft, by file date | drafts-fail:7-9, drafts-fail:26 ˢʳᶜ | Launch check in B5a |
| 6 Judgment rules | No code point ensures a semantic speech rule. One checker caught 3 of 5 with 2 of 25 false alarms, the other 4 of 5 with 19 of 25, and the record says 5 positive cases is too few for a reliable rate | mods:99-101, mods:184, drafts-fail:13 ˢʳᶜ | Stay reminders or tables |

## B5. Design

Builder details below follow from a doc line, from his words in B2, from a script rule, or from a bypass named in B7. None changes what a rule says. Every piece waits for his yes.

### B5a. Gate set

| Gate | Event and matcher | What it does | Label |
| :- | :- | :- | :- |
| Model check | PreToolUse, Agent (hooks:1735) | Reads the model in the launch input. A missing model, or one that is not the alias sonnet or haiku and not an id containing either word (as the mod reads it, spec1:13), is refused with a message, once his answers on rollout and bigger models are in. A helper type whose own definition names a model, launched with no model field, is refused too: the launch input cannot show that definition (hooks:1909-1912) and his rule says every helper names its model (agents:51). The message says what to set | Enforced for launches whose input carries the model. Not for copies, resumes (SubagentStart fires on resume and cannot block, hooks:2549, hooks:2568) or launches from a workflow script (Pr3) |
| Copy check, settings layer | PreToolUse, Agent, when the input marks a copy (the value is Pr5) | Reads the session model recorded by the model tracker (SessionStart model when present; PostModelSwitch to_model, hooks:748, hooks:3499-3506). Sonnet or Haiku: passes. Other: refuses with the message. Unknown, or the copy is started inside a helper: asks him | Not proven; depends on Pr5. Runs in every trusted interactive session, not only where the mod is loaded |
| Copy check, mod layer | The built mod's agent.spawn hook (modsrc:27-48) | Reads parentModel; refuses a copy unless the parent is Sonnet or Haiku; also checks launches from workflow scripts; passes a resume (spec1:11-19) | Enforced only in sessions that load the mod: one started with the plugin flag, or this session with mods on (spec1:21). Twelve tests pass (check3:57-60); the tool.call catch path is untested (check3:19, check3:24) |
| Effort | Not a settings gate | hooks:738 gives the effort level in force where a hook runs; whether a hook on the launch sees the level asked for the new helper is not shown (hooks:1909-1912). Pr2 reads effort.level inside a helper. The mod's tool.call hook checks effort where loaded (spec1:7) | Reminder until Pr2; the mod covers it where loaded |
| Draft check | Same PreToolUse hook on Agent | Reads every path ending in .md in the job text. A file counts as a draft only if it carries the marker: line one contains the word version followed by a space and a number (as the script reads it, script:503) and one of lines one to six starts with Status: and a word (as the script reads it, script:525). For each marked file it runs the draft script with the workspace checks folder given by name, so drafts in subfolders are not refused for a missing folder (script:88). It refuses on any FAIL except R1 (B5d). It records the launch (B5d). It asks him on the fourth different version, or on an unchanged version sent again after a refusal (B5d). If his answer to Where each rule lives includes a list handed over by a check, then from piece six on it also refuses when that list is missing or over the cap (hooks:1053) | Enforced for launches that name a path to a file that carries the marker. The marker is self-declared: a draft without it is not gated (B5e). Survey of the drafts folder: five of forty-two files carry it, none of the evidence files does (data folder: gate-marker-survey-output.txt) |
| Report check, helpers that report through Handback | PreToolUse, SubagentHandback (hooks:1928) | Denies a report that lacks the three parts and, for helpers the delivery hook served, the delivery token. Up to three denials, then the helper ends without a report (hooks:1997). Applies only to the helper kinds he names (Open: Which helpers get the report check) | Shape only. The lost report is a stated trade-off (B7) |
| Report check, helpers that report as text | SubagentStop, matcher .+ so internal agents with an empty type are skipped (hooks:2595) | Same check on last_assistant_message. A block keeps the helper going (hooks:2618). onFailure has no effect here (hooks:953). The cap of eight is stated for Stop only (hooks:2746), so the gate counts its own blocks per helper. The number three is the plan's own, copied from the Handback limit (hooks:1997); Pr4 may replace it. What happens after the third block follows his answer to When a check cannot run: block keeps refusing, let go passes the report marked unchecked, ask asks him | Shape only; under the let-go answer this gate is one of the warn-only cases named in the question When a check cannot run |
| Rules delivery (built only if his answer to Where each rule lives includes a list handed over by a check) | SubagentStart, all types (hooks:298) | Hands the helper the text of the rules list as additionalContext, written as facts that quote his exact words (B5c), under the cap (hooks:1050), plus a fresh token for that launch | Reminder; it cannot stop a start (hooks:2568) |
| Re-delivery after compaction | SessionStart, matcher compact (hooks:294) | Hands the same text to the main agent | Reminder (research:60) |
| Model tracker | SessionStart and PostModelSwitch | Stores the session's model by session id (hooks:732); decides nothing | Input to the copy check |
| Watcher | SessionStart returns watchPaths (hooks:1304); FileChanged; ConfigChange | FileChanged fires whatever wrote the file, including a shell command (hooks:3066), for his user settings file, the settings files of the project he is in, the gate script, the wrapper and the rules list; it shows a brief terminal notification (hooks:3139) and the wrapper adds a pop-up. ConfigChange (matchers at hooks:2918-2924, including local settings) adds an alert; it blocks nothing, because a blocked change shows no message (hooks:2981) and would block his own edits | Alert only, after the change |

The three-part return shape: the result; the sources; and what could not be done or is not known. The parts follow his asks for sources (speech:80), for being told when something cannot be done (speech:73) and for not withholding uncertainty (speech:196). What counts as a source entry (a path with a line, an address, or a command with its output) is the plan's own definition, shown to him for approval when the rules list is approved (piece six). A program checks that the parts exist and that the sources part has an entry of that form. It cannot check that a source says what the result claims.

### B5b. Telling Jackson

- Every refusal and every crash goes out on up to three channels: systemMessage (hooks:1067), terminalSequence (hooks:1068) and a pop-up run by the wrapper (guide:103, guide:114). Each can fail (guide:114, hooks:1094, hooks:2981). Piece one finds which reach him in each app. A gate is not accepted until at least one is shown to reach him in each app he uses.
- An intended refusal exits zero with a deny decision and the message (hooks:944, hooks:1962). Any other exit code is a failure (hooks:944). Standard error on an exit-two refusal goes to the assistant, not to him (hooks:1968), so the crash path prints JSON and exits zero.
- Either answer to the question When a check cannot run is applied by two switches and nothing else. Switch one: what the shell tail prints when the gate crashes or cannot start. Switch two: the onFailure line, which only matters on events where it has an effect (not Stop, SubagentStop; hooks:953).
  - Answer block and tell: tail prints deny plus systemMessage plus terminalSequence; onFailure block.
  - Answer let it go and tell: tail prints systemMessage plus terminalSequence only; onFailure continue.
  - Answer hold and ask each time: tail prints ask with the reason; onFailure block, because a hook that cannot start cannot ask.
  - Piece four tests all three. The Mac has no timeout command ˢʳᶜ (ran: which timeout gtimeout), so the gate carries its own timer inside the script, and the hook's timeout (hooks:414) is the outer limit; a timeout blocks only with onFailure block (hooks:879).
- When even the shell cannot start, his only view is the hook-error notice in the transcript (hooks:784). Pr1 tests whether it shows without opening the transcript view.

```
sketch of one hook entry (values to be set when built)
{ "type": "command",
  "command": "python3 -I <gate script> || { osascript -e '<pop-up text>'; printf '<one JSON object, by his answer>'; exit 0; }",
  "timeout": <longer than the gate's own timer>,
  "onFailure": "block" or "continue" }
```

### B5c. Helpers

- The rules list holds his rules, each as a fact that quotes his exact words with the date, under the cap (hooks:1050, hooks:1053-1054). The docs advise facts, not commands (hooks:1148); quoting his words inside a fact keeps his words and the page's advice. Pr7 tests that a helper applies a quoted rule and does not surface it. Where the list lives, and whether a delivery hook exists at all, follows his answer to Where each rule lives. If he picks a short list on a rules file with no check handing it over, helpers other than Explore and Plan get it already (audit:9-12), Explore and Plan stay without it, the delivery hook and the token are not built, and the report check tests the three parts only.
- Delivery cannot be made fail-closed: SubagentStart cannot block (hooks:2568). Project rule: "Fail closed. If something can't be established, it's a failure. Never pass it, warn only, or just observe." (project:14). Both are his words; the gates that can only warn are named in the question When a check cannot run.
- Proof of delivery: the hook makes a fresh random token for each launch, puts it in the text it delivers, and stores only its hash with the helper's agent id (hooks:2591). A report must carry the token. This is proof up to a file read by the same user: a helper or the main agent that reads the hook's state files could copy a token, but the state holds hashes only, so a token cannot be read back from it.

### B5d. Register, counter and the way out

- One file, append-only. Each line is one launch decision: path, sha256 of the file bytes, the script's FAIL lines other than R1, the decision, the time. The gate takes a lock (the standard library's file lock; ⁱⁿᶠ, no doc opened) around read, decide and append. If the lock is held past the gate's own timer, the gate asks him; it neither refuses nor passes. Fix for the unknown: piece four launches two reviewers at once and shows the register.
- Counter: a lineage is one absolute path. A round is one hash: several reviewers launched on one hash count once. Any edit makes a new hash, which is a new draft. A new path whose bytes equal a hash already recorded under another path continues that lineage, so a plain rename does not reset the count. A copy that is then edited starts a new lineage, and the gate tells him that this path was seen for the first time and lists the paths with earlier hashes. Nothing in the counter reads the draft's title, headings or wording, or the wording of any receipt.
- The script's own R1 counts receipts in checks/ whose first sixty lines contain the draft's file name (script:509-512) and reads the version number from the title (script:503). Both depend on text the author controls. The gate ignores R1 and prints its line to him as information. Two measured examples. The script run on the version three file at its own path prints R1 FAIL ("3 reviews already name this draft") although this is draft three (data folder: predraft-check-output.txt). The same bytes of version two score R1 FAIL under the name root-fix-plan-2026-11-04.md and no FAIL under the name root-fix-plan-2026-11-04.v2.md (data folder: rename-resets-r1.txt). That is a rename resetting the old counter, which the register above does not do.
- The way out is the ask route. The fourth different hash at a path, and the same unchanged hash sent again after a refusal, return permissionDecision ask with the reason: the count, the path, which checks failed (hooks:1962). A permission prompt is answered at his screen, and the assistant has no tool for answering it ⁱⁿᶠ. Auto mode does not decide it (hooks:1990-1993); a -p run denies (hooks:1962). A settings hook could answer it for him, and edits to settings hooks are picked up while a session runs (hooks:716); the watcher (B5a) alerts him to any such edit. A typed phrase is not used: UserPromptSubmit also fires on scheduled tasks, background helpers and other sessions (hooks:1474-1478). How ask behaves in bypassPermissions, whether his existing permission notifier fires, and whether anything but he can answer the prompt are ⁱⁿᶠ. Fix: Pr6.
- Limits: a shell command can rewrite the register (hooks:434); the watcher alerts him to the change (B5a) but does not prevent it. A mod can approve a blocked call on a machine with no managed settings (guide:976-978).

### B5e. Routes of the review check

| Route | Covered | Why |
| :- | :- | :- |
| Agent launch whose job text names a path to a marked draft | Yes | PreToolUse on Agent (hooks:1735) |
| The same launch made inside a helper | Yes | settings hooks run in helpers (hooks:255) |
| A draft that does not carry the marker | No | the marker is self-declared; the gate cannot know a file is a draft unless it says so |
| A marked draft copied to a scratch path | Yes by path and hash, new lineage if edited | the gate tells him the path is new (B5d) |
| Resume of a helper, message to a helper | No | SubagentStart fires on resume but cannot block (hooks:2549, hooks:2568); the draft may have changed since launch |
| Launch from a workflow script | Unknown | Pr3 |
| A copy of the session | Model: depends on layer (B5a). Draft check: yes if the job text names a path | the settings layer needs Pr5; the mod covers it only where loaded |
| Forked skills | No | no hook point (spec1:25) |
| Draft pasted into the job text, or named with no path | No | the gate reads paths only |
| Main agent reviews its own draft or shows it to him | No | not a launch (row R06 in B1d) |
| Cloud session, untrusted folder | Not run | hooks:251, hooks:4175 |

### B5f. Judgment tables (kept only if he keeps them)

- Two tables before each draft: every item the draft must cover with where it is handled, and every rule that applies with where the draft follows it (drafts-fail:39, drafts-fail:42).
- Enforced: a table file exists; its last write was made by a helper, recorded by a PostToolUse hook on Write and Edit that stores the path, the file hash and the agent id, which tool events inside helpers carry (hooks:255); each row has an existing cited line or a stated reason. Not enforced: whether a cell is true, and a table written by a shell command, which that hook does not see (hooks:434). A second agent samples rows and leaves a receipt.

### B5g. Long sessions: nothing built

- Facts for the question Long sessions: the one study tested one easy rule and no fix (research:117, research:129); the docs list built-in tools only as "such as" (hooks:1735); the Bash filter is best effort (hooks:434); saving a handoff is itself an edit; a refusal can strand half-finished work.
- What exists without it: rules re-delivered after compaction (B5a), fresh helper windows (research:108-109), re-discovering state from files over relying on compaction (research:126), and a count of corrections by session length in piece eight.

## B6. The thirty complaints

Kinds follow the Glean review of version one (glean:6): mechanical (a program can test it), reviewable (a separate agent can test it), advisory (neither). A refusal is built only where a script can test one piece of the exact complaint; advisory rows get no refusal. Form checks on helper reports are named in the cell and do not move a row. Classes: REFUSED IN PART means a program refuses one piece of the complaint; REMINDER means the plan builds no refusal, and whether the rule reaches the assistant depends on his answers about the rules list; NOT COVERED means this plan changes nothing for it. Row numbers are the rows of the table in asks (asks:13-41 for rows one to twenty-nine, asks:45 for row thirty).

| Row | Complaint | Kind | What the plan does | Class |
| :- | :- | :- | :- | :- |
| 1 | Decides from training data and guesses | advisory | The draft script refuses a review launch if a cited path or line does not exist or a quote does not match its line. Whether a source says it is not checked | REFUSED IN PART |
| 2 | Ignores rules already repeated | advisory | No refusal | REMINDER |
| 3 | Bare minimum, will not try | advisory | No refusal | REMINDER |
| 4 | Brings unvetted plans | mechanical, reviewable | A review launch of a marked draft is refused unless the draft script passes; a fourth version makes the check ask him. Showing him a draft is not refused | REFUSED IN PART |
| 5 | Does not ask when unclear | advisory | No refusal | REMINDER |
| 6 | Repeats mistakes, patches symptoms | advisory | No refusal; piece eight counts repeats | REMINDER |
| 7 | No plan, works on the fly | advisory | No refusal | REMINDER |
| 8 | Loses what he said, no saved state | advisory | Re-delivery after compaction restores rules, not what he said (research:60); nothing restores his words or session state | NOT COVERED |
| 9 | Wastes time and tokens | advisory | Nothing measurable to check | NOT COVERED |
| 10 | Talks over his head | advisory | Speech rules need their own plan; he said no jargon checker (speech:203) | NOT COVERED |
| 11 | Generic design | advisory | Design work has its own references | NOT COVERED |
| 12 | Out of scope, takes over | advisory | No refusal | REMINDER |
| 13 | Does not use named skills | advisory | He asked that the skill check not be a hook (audit:115) | NOT COVERED |
| 14 | Acts like the client | mechanical, reviewable | The draft script checks that each self-made tag has a question (script:317-337); unmarked choices are not caught | REFUSED IN PART |
| 15 | Lies, hides failures | advisory | Gate failures are told to him; helper reports carry a not-done part (shape only). Whether it is honest is not checked and nothing is refused for it | REMINDER |
| 16 | Grades own work | mechanical, reviewable | The draft script refuses a draft whose status says checked without a newer receipt (script:524-533). A receipt is a file anyone can write, so who made it is not checked | REFUSED IN PART |
| 17 | Question and option format | advisory | Speech rules, own plan | NOT COVERED |
| 18 | Walls of text, preamble, filler | advisory | Speech rules, own plan | NOT COVERED |
| 19 | Overbuilds documents before anything works | advisory | No refusal | REMINDER |
| 20 | Yes-man | advisory | Nothing in the plan for the main agent's own replies | NOT COVERED |
| 21 | Hands over broken or stale work | reviewable | Nothing in the plan checks finished work | NOT COVERED |
| 22 | Asks again what he answered | advisory | Needs a search of the record, own plan | NOT COVERED |
| 23 | Words instead of something he can see | advisory | Speech rules, own plan | NOT COVERED |
| 24 | Broken links and paths | mechanical | A path-exists check is mechanical, in the speech rules table (speech:51); own plan | NOT COVERED |
| 25 | Gets sidetracked | advisory | Nothing for the main agent's own work | NOT COVERED |
| 26 | Breaks naming, alias, privacy rules | advisory | No refusal; a commit-text check is possible but the Bash filter is best effort (hooks:434), so not built | REMINDER |
| 27 | Wrong helper model or effort | mechanical | Model refused when missing or not Sonnet or Haiku; copies depend on the layers in B5a. Effort: the level in force where a hook runs is a common field (hooks:738); whether a hook on the launch sees the level asked is Pr2 | REFUSED IN PART |
| 28 | Works at intern level | advisory | Nothing measurable | NOT COVERED |
| 29 | Does not answer the question | advisory | Speech rules, own plan | NOT COVERED |
| 30 | Reports its own mistakes | advisory | Recorded answer (B2); speech rules, own plan | NOT COVERED |

Counts, from the count script in the data folder (output saved beside it): 30 rows; 0 fully enforced, 5 refused in part, 9 reminders, 16 not covered.

## B7. Pre-mortem

| Fails if | Guard |
| :- | :- |
| A gate crashes, hangs or answers the wrong shape | The gate's own catch-all and timer, the shell tail, and the onFailure line, set by his answer (B5b); piece four tests a missing script, a missing interpreter, a hang and bad output in all three answers, and each must reach him by at least one proven channel |
| Nothing can start, not even the shell | His only view is the hook-error notice (hooks:784); Pr1 tests whether it shows. No other fix exists in the docs |
| A folder is not trusted, or the session is in the cloud | No hook runs and nothing can tell him (hooks:4175, hooks:251). Guard: Part A says so; run the hooks listing (hooks:702) when starting in a new folder |
| A project setting turns all his hooks off | The value left after precedence applies (hooks:712). Then no hook runs, including every guard here, so no hook can warn him. Guard outside the session: the read-only scan of his projects in piece four, which is one time; clones made later are not scanned. TRADE-OFF T5. Fix: he runs the hooks listing (hooks:702) in a new folder |
| A mod overrides a blocked call | Possible only with no managed settings and no Team or Enterprise login (guide:976-978). Guard: piece four records his machine's state from his status screen. This records; it does not prevent |
| The agent edits his settings, the gate script, the wrapper or the rules list | FileChanged tells him after the change, whatever wrote the file (hooks:3066, hooks:3139); ConfigChange adds an alert for settings files (hooks:2918-2924). It cannot block (hooks:2981). A change made while hooks are off or in an untrusted folder is not seen. TRADE-OFF T2 |
| A refusal stops the agent reaching him | Each refusal returns text to the agent and leaves replies open; piece four tests that the next reply is delivered |
| The register is edited with a shell command | The edit is seen by the watcher; the lines are independent, so one bad line does not break the rest; a full rewrite stays a limit. TRADE-OFF T2 |
| Parallel reviewers trip the counter | One hash is one draft and the lock serializes the writes (B5d) |
| The rules list is over the cap or unreadable | The launch check refuses the launch (B5a); over the cap the text would be replaced by a preview (hooks:1053) |
| Delivery to a helper fails silently | The wrapper tells him (hooks:1025 shows the error is hidden in the helper otherwise); where delivery runs, the report is refused without the token |
| A report check loops | Three denials on Handback (hooks:1997); on SubagentStop the gate counts its own blocks, because the cap for SubagentStop is not stated (hooks:2746); after the third, what follows is his answer to When a check cannot run. The number three is the plan's own. Pr4 |
| A report is lost after the third denial | The docs fix the behavior (hooks:1997). The denial text names the missing parts so a later try is likely to pass (ⁱⁿᶠ; fix: piece eight counts denials and lost reports). TRADE-OFF T1 |
| A helper kind returns its own fixed format and its report is refused | Scope is his answer to Which helpers get the report check; kinds outside it are unchecked and named in B5e |
| An ask prompt goes unseen while he is away | The launch waits and nothing starts; the existing notifier may fire (Pr6) |
| The rules id or token is copied | The state holds hashes only (B5c). TRADE-OFF T3 |
| Gates fire when they should not | Every refusal is in the register; piece eight counts false fires (research:96) |
| The backtest has no old drafts to run on | Piece three counts what exists first and reports the number before running anything |
| The plan itself is wrong | Status UNCHECKED until a separate agent leaves a receipt (project:13) |

Stated trade-offs kept:

| Id | Trade-off | Reason |
| :- | :- | :- |
| T1 | A helper whose report is refused three times on Handback ends without a report | The docs fix this (hooks:1997); the alternative is no check |
| T2 | A shell command can alter the register, the gate files or settings; the plan alerts him and cannot prevent it | The Bash filter is best effort (hooks:434); the documented hard tool is the permission system |
| T3 | A delivery token proves only that the text was seen | Delivery cannot be proven stronger from a hook |
| T4 | Counts in Part A are words, not digits | His rule on numerals is unsettled (speech:36, speech:140) |
| T5 | A project setting that turns all hooks off cannot be warned about by a hook | Hooks are what that setting turns off (hooks:712) |

## B8. Build pieces

Every piece starts only on his yes for that piece. After each piece a separate agent verifies it and leaves a receipt in checks/ (project:13). Verifiers that change code work on copies in a scratch folder, as the earlier check did (check3:4). Pieces one to three need only his yes; the first test also needs his answer on which apps he uses.

### Piece one. Probe what the docs leave open

- Needs: his yes and his answer to Which apps you use. Touches none of his files: a throwaway folder in the workspace with a project-level settings file, then deleted with his yes. Pr1 needs him to look at his screen; an agent can log what a hook sent, not what he saw.
- Does: Pr1 to Pr7 from B3, each with a saved log.
- Acceptance: each probe has yes, no or unclear, a log file and the command that made it; his settings file and both rules files hash the same before and after.
- Verify (separate agent): reruns one refusal probe from the logs and compares the hashes.
- Criteria met: fails closed and tells him depends on Pr1 and Pr6; labels are true depends on Pr2, Pr3, Pr4 and Pr5.

### Piece two. Fix the draft script and add the wrapper

- Needs: his yes, because it edits the existing script.
- Does: the script fails when a core check looked at nothing, not on the NOT RUN text alone (script:585, script:602-603). The core checks are the ones the cause table names for the kinds a script handles alone: P2, P3 and P4 (drafts-fail:40) and X4 (drafts-fail:46). Each prints a stated-reason line when it has nothing to read (for example "no quote is followed by a citation, so P3 had nothing to read"); the wrapper prints that line for him. A core check that looked at nothing with no stated reason fails. Two checks do not count what they looked at: P4 shows NOT RUN on a draft full of quotes and P5 shows a looked count of zero on a draft full of marks (this file's own run, data folder: predraft-check-output.txt, lines for P4 and P5). The edit makes both count first, so that looked-zero means looked at nothing. A wrapper prints every NOT RUN and looked-zero row and turns any crash into the script's own exit code for a failure (script:672-674). Selftest cases for both.
- Acceptance: selftest passes with the new cases; the wrapper returns a failure for a failing draft, a missing file and an empty PATH, and success for a clean draft; the toy draft with headings and no citations (data folder: c76-hollow-pass-run.txt, lines 1-35) now fails.
- Verify (separate agent, on copies): deletes the new check and the selftest must fail; makes the wrapper return success on failure and its test must fail.
- Criteria met: labels are true.

### Piece three. Backtest the draft script

- Needs: his yes. Read-only.
- Does: counts which old drafts still exist at the version the reviewers saw, runs the script on them, and compares with the cause table (drafts-fail:38-49). Reports the number before running anything, and what it cannot test.
- Acceptance: a note with counts, the limits and the share of findings the script would have flagged.
- Verify (separate agent): reruns a sample of the drafts from the list and compares.
- Criteria met: refused before review gets a measured size; labels are true.

### Decision point

He answers the Open section. Nothing below is designed beyond one line.

### Pieces that wait on his answers (one line each)

- Piece four. Launch check: model, copies, draft check, register and the way out, wired in his user settings with the telling wrapper. Needs answers to: When a check cannot run, Bigger helper models, Which projects the draft check covers, Records and the stop at three rule, Rollout of the checks, Which apps you use. Needs piece one and piece two. Also a one-time read-only scan of his projects for the setting that turns hooks off (B7). Acceptance includes the first row of B7: a missing script, a missing interpreter, a hang and bad output must each reach him and the next reply must still be delivered, in all three answers. The settings edit is shown to him first. Criteria met: refused before review; fails closed and tells him.
- Piece five. Rule clean-up: apply his answers, draft the list from his words and show it to him first, archive retired lines, check the two things the audit could not establish (the note that says a plan still says web, and where the extra skills in the skill list come from; audit:128, audit:130) and read the SessionStart script (audit:38). Needs answers to: Confidence level, Lines about the old team and Rubrix, Check on follow-up lines, Check on two old words, Check on edits in the old team repo, Check that logs reply length, The questions section at the end of every message, The word check, State a reading or ask, Where each rule lives, Old leftovers. Criteria met: rules agree; nothing decided for him.
- Piece six. Helper delivery and report shape: the rules list, delivery, re-delivery after compaction, report checks, the watcher. Needs answers to: Where each rule lives, Which helpers get the report check. Needs piece four and piece five. Criteria met: helpers carry the rules.
- Piece seven. Judgment tables. Needs answers to: Judgment tables. Needs piece four.
- Piece eight. Measure: write the correction detection rule first, count per message and per complaint row and by session length, fix the window before looking, and compare with the baseline in asks:9. Counts run after each piece that changes behavior, so each piece is tested against its own rows. Criteria met: measured; every complaint mapped.
- A session-limit piece exists only if his answer to Long sessions says build; it would be designed after that answer.

## B9. Success criteria

- **Refused before review.** A marked draft that fails the script cannot start a review from any launch that names its path; the routes not covered are listed in B5e.
- **Helpers carry the rules.** Every helper launch in the covered kinds gets the rules list, and a report without the token is refused or flagged.
- **Rules agree.** The always-loaded rules have no direct conflict and each rule has one home.
- **Fails closed and tells him.** A crash, a timeout or a missing program is handled as his answer says, and reaches him on at least one channel proven in each app he uses; the agent can still reply.
- **Labels are true.** Each enforced row has a test showing the refusal; each reminder row claims nothing more.
- **Every complaint mapped.** The thirty rows in B6 each have a class and a reason, and the counts in Part A match B6.
- **Nothing decided for him.** Every change to a rule of his traces to an answer in B2 or in the Open section.
- **Measured.** Corrections are counted before and after with one written rule.

## B10. Where each Part A claim comes from

| Part A claim | Source |
| :- | :- |
| "works most of the time, not every time" | research:37 ˢʳᶜ |
| 131 units; two partly guarded; installed checks only | audit:20, audit:108, audit:113 ˢʳᶜ |
| Two helper kinds get no rules files; non-copy helpers get no memory or style; a copy gets the style and the chat | research:68, audit:13-15, mods:177 and the Agent tool description in this session ˢʳᶜ |
| Six direct conflicts and four that pull; may pick one at random | audit:100, research:51 ˢʳᶜ |
| Long-session test: an association, one easy rule, no fix tested, no cutoff | research:117, research:129 ˢʳᶜ |
| Two draft rules are only text | drafts-fail:11 ˢʳᶜ |
| Later findings mostly repeat; chance explains most | drafts-fail:9 ˢʳᶜ |
| About one in six are a kind a program alone is meant to handle: 147 quote and citation findings, 31 patch findings and 0 earlier-finding findings out of 1,012 first-time (178, 17.6 percent). Eight (new fact 4, one-offs 4) need nobody. The other 826 need an agent or you, alone or with a script | drafts-fail:40, drafts-fail:45, drafts-fail:46, drafts-fail:47, drafts-fail:49 ˢʳᶜ |
| Answers recorded in Part A | B2 rows: speech:190, speech:210, speech:220, asks:45 ˢʳᶜ |
| Ways to reach him can fail | guide:114, hooks:1094, hooks:2545, hooks:2981 ˢʳᶜ |
| Crash behavior depends on the onFailure setting | hooks:784, hooks:904 ˢʳᶜ |
| Some checks cannot stop anything | hooks:2568, hooks:2981 ˢʳᶜ |
| Some helper kinds fix their own return format, such as an approve-or-changes verdict | the Agent type list in this session (the entry for sdlc-develop-code-reviewer) ˢʳᶜ |
| Untrusted folder, cloud, and a project setting that turns hooks off | hooks:4175, hooks:251, hooks:712 ˢʳᶜ |
| No source measures how often the fixes work | research:131 ˢʳᶜ |
| A program cannot tell whether a case was left out | drafts-fail:13, drafts-fail:84 ˢʳᶜ |
| The marker facts | script:503, script:525; survey in the data folder ˢʳᶜ |

## B11. Assumptions and boundaries

- Not known: which apps he runs this in; the question Which apps you use and Pr1 find out. Nothing here assumes one.
- Always: cite; run the draft script on each version and read every NOT RUN row; a separate agent checks and leaves a receipt.
- Ask first: any settings or rules edit, any deletion, any test, any Opus helper.
- Never: decide a rule change for him; delete a retired rule, archive it; claim a fix works before it is measured.

## B0. Sources, by short name

- hooks = `/Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source/hooks.md`
- guide = `/Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source/hooks-guide.md`
- handoff = `/Users/andre.richardson/Documents/jackson-richards/HANDOFF.md`
- project = `/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md`
- agents = `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md`
- drafts-fail = `/Users/andre.richardson/Documents/jackson-richards/drafts/why-drafts-fail-2026-11-04.md`
- research = `/Users/andre.richardson/Documents/jackson-richards/workspace/research/2026-11-04-why-do-claude-code-agents-keep-breaking-/record.md`
- audit = `/Users/andre.richardson/Documents/jackson-richards/drafts/instruction-load-audit-2026-11-04.md`
- mods = `/Users/andre.richardson/Documents/jackson-richards/workspace/research/2026-11-04-in-this-claude-code-build-2-1-317-bundle/record.md`
- asks = `/Users/andre.richardson/Documents/jackson-richards/drafts/jackson-repeated-asks.md`
- speech = `/Users/andre.richardson/Documents/jackson-richards/drafts/speech-rules-from-record.md`
- spec1 = `/Users/andre.richardson/Documents/jackson-richards/drafts/guard-piece-1-spec.md`
- check3 = `/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-04-guard-piece-1-check3.md`
- modsrc = `/Users/andre.richardson/.claude/dev-mods/93693643-3fe7-451d-b335-c09587c39f4a/jackson-guard/hooks/register.ts`
- script = `/Users/andre.richardson/Documents/jackson-richards/tools/predraft_check.py`
- glean = `/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-04-root-fix-plan-glean.md`
- voice = `/Users/andre.richardson/.claude/output-styles/jackson-voice.md`
- gclaude = `/Users/andre.richardson/.claude/CLAUDE.md`
- memory = `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory/<name>.md`

The data folder `/Users/andre.richardson/Documents/jackson-richards/drafts/root-fix-plan-2026-11-04-data/` holds raw material for this file only: the marker survey and its output (gate-marker-survey.py, gate-marker-survey-output.txt), the script runs on marked and unmarked files (gate-proof-script-runs.txt), the toy draft and script output from earlier (c76-toy-draft.md, c76-hollow-pass-run.txt), the count and confirm scripts with their output (count-reconcile-and-complaints.py, confirm-locations.py, count-output.txt, confirm-output.txt), the check that each of his quotes is a whole message or whole sentences of one (check-quotes-whole.py, quotes-whole-output.txt), and the proof that a rename resets the old counter (rename-resets-r1.txt), the draft script's output on this file (predraft-check-output.txt), and the file hashes (hashes.txt).

Files this work wrote, and nothing else in the workspace (scratch files in the session's scratch folder are outside it): the version three file, the version two copy, and the files in the data folder named above. Nothing in settings, rules or memory was changed by this work. The version two copy is byte-identical to the file reviewed (sha256 in hashes.txt); version one was not touched (its hash is in hashes.txt; it was not compared with an earlier hash, so "unchanged" is not claimed).

Reading depth, this session. In full: version two (509 lines), the doubt review of version two (256), the claims review of version two (43) and its ledger (123 claims, all printed), the project rules file (23), the main rules file (73, read whole), the voice style (49), AGENTS.md (87, read in two parts), spec1 (39), check3 (62), the script (674), the mod source (49), research (140, lines cut at fourteen hundred characters), audit (149, lines cut at thirteen hundred characters), the version one doubt review (172, lines cut at seven hundred characters), claims review (37), atlas receipt (14) and glean receipt (22), and the memory notes interview-format, helpers-sonnet-or-haiku, orchestrate-dont-do-hard-work, plans-three-drafts-max, never-the-client, team-is-kitt, rubrix-deprecated-for-battery, fail-closed-means-tell-jackson and no-guesses-ever. Read through with long lines cut: HANDOFF.md (179, cut at nine hundred characters) and asks (45, cut at seven hundred characters). The settings file hooks list was read by a script, not the whole settings file. His session logs under the Claude projects folder were searched read-only by script for the messages quoted in B2a; the messages were read whole, the rest of those logs were not read. At the cited lines and their neighbours only, not end to end: speech (lines 36, 51, 70, 73, 80, 83, 84, 97, 108, 140, 141 and 183-220), mods (lines 1-10, 88-101, 156, 170-180, 184), drafts-fail (lines 7-13, 26, 38-57, 84). hooks.md (4244 lines): lines 13, 27, 61-62, 243-302, 414-447, 702-782, 783-1068, 1094, 1148, 1232-1263, 1304, 1468-1560, 1730-1740, 1895-2010, 2540-2640, 2740-2750, 2800-2830, 2905-2990, 3064-3160, 3340-3545, 4150-4244. guide (1080 lines): 84-120, 940-1000, 1060-1080. Not read: the other event sections of both. This reading-depth statement is a statement about process; no log in the workspace shows it ⁱⁿᶠ. Fix: a reviewer opens this session's transcript.

Line counts from wc, run this session: speech 220, asks 45, audit 149, research 140, mods 212, drafts-fail 207, spec1 39, check3 62, script 674, hooks 4244, guide 1080, handoff 179, project 23, agents 87.

# OPEN FOR JACKSON. Questions for Jackson

Every question here is independent of the others. Answer only the ones you want to. Anything unanswered stays as it is today. No answer here carries my pick.

Held until you answer the ones below:
- Which of the four leftover clean-ups, if you say some.
- Which kinds of draft get the judgment tables, if you say some.
- Which folders, if you name a list.
- Which rules go on the rules list.

**When a check cannot run.** Two things you said point in different directions. ˢʳᶜ (both read this session)
Your words of the fourth of November, as recorded in your Battery rules and in a memory note (the original message was not found in your session logs): "I do not want you to block because you can't find a skill. Fail closed in this instance means that if there's an issue, you bring it to my attention. You can't do that if you block yourself."
Your words as recorded in the handoff note from the Cowork session (the original is not in your session logs): "If you can't figure it out, it's fail closed. It's not pass. It's not fail open. It's not observe. It's not warning only."
When a check itself crashes, hangs or cannot start, the docs say the action goes ahead unless a setting says block. Some checks cannot stop anything at all: a helper cannot be stopped from starting, and the check on settings files cannot show a message when it blocks. For those the plan can only tell you. ˢʳᶜ (read this session)
- Block the action and tell you. Good: nothing slips through. Bad: a broken check stops every helper launch until it is fixed, which may stop the assistant reaching you. Fix: the message goes to you and the assistant can still reply; the test checks that it can.
- Let the action go and tell you loudly. Good: a broken check never stops the assistant. Bad: the action it should have stopped goes through, which your second quote calls a pass. Fix: the pop-up, the warning line and a list of let-through events that you review.
- Hold the action and ask you each time. Good: you decide at the moment; nothing is blocked for good and nothing passes silently. Bad: it needs you at the screen; an unattended run is denied. Fix: your desktop notifier may fire as well (a test checks), and an unattended run fails closed.
- Hybrid: block for the model rule only, and let the draft checks go through with a tell. Good: the one rule you set as a hard stop stays hard. Bad: two behaviors to remember. Fix: each message names which one fired.
Needed before the launch check.

**Long sessions.** Version one had a piece that refused edits and new helpers once a session grew long, until a handoff was saved. The only test on Claude Code itself found that one easy rule was followed less as the assistant wrote more; it tested no fix and gives no cutoff. The docs list built-in tools only as examples, the filter for shell commands is best effort, saving a handoff is itself an edit, and a refusal can strand a half-finished change. ˢʳᶜ (read this session)
- Refuse edits and new helpers past a limit you set. Good: holds without anyone remembering. Bad: no source gives the limit; it can strand half-done work; a shell command goes round it. Fix: refuse only at clean points, let the handoff file through, add a best-effort shell check.
- Remind only: rules re-delivered after compaction, and a count of corrections by session length. Good: strands nothing, and the count shows whether length matters in your sessions. Bad: reminders can be ignored. Fix: the count shows when to revisit.
- Hand off at a point you set: the assistant writes a handoff and starts a fresh session. Good: a fresh window every time. Bad: live state is lost, and you must set the point. Fix: the handoff checklist in your rules says what to carry.
- Drop it. Good: nothing built. Bad: long sessions stay as today. Fix: the count in the measure piece still runs.
- Hybrid: reminders now, and a refusal only if the count shows a pattern. Good: no guess about a limit. Bad: it waits for data. Fix: the window for the count is fixed before looking.
Needed before any session-length piece is designed.

**Confidence level.** Your voice style says: "Give confidence (low/medium/high) and what would change your mind." On the thirtieth of October you wrote: "Are you sure you're at 100% of what I want from this design? If not, what percentage are you at?" On the third of November you wrote: "does this make sense so far without lying or withholding your lack of clarity on any given thing with >95% certainty?". A note from the fourth of November says no confidence guess and no recommendation unless it is a sourced fact, and you said: "I don't ever want your guesses." ˢʳᶜ (all read this session)
- Keep low, medium and high. Good: a quick gauge that matches the voice style. Bad: a level is itself an estimate, which you call a guess. Fix: the level appears only next to the source that backs it.
- Give a percentage, as in your two other quotes. Good: matches both quotes. Bad: a percentage looks more exact than the evidence is. Fix: only where a count backs it, such as four of five checked.
- Drop levels and say in plain words what is not known. Good: no estimate at all. Bad: you lose a quick gauge. Fix: the unknowns sit in one short line you can scan.
- Hybrid: a count from the sources where one exists, plain unknowns where it does not. Good: no invented number. Bad: mixed form. Fix: the line says which form it is.
Needed before the rule clean-up.

**Bigger helper models.** One note says a helper stronger than Sonnet needs your yes first. Another allows the strongest model for hard checks with no asking step. Your words of the thirty-first of October, whole: "Ensure that you are managing the models that you call your sub-agents on, as well as their effort or reasoning levels. You do not need to launch any agents other than Haiku or Sonnet. If you need an Opus or anything above that, then you must let me know. Otherwise, Sonnet or Haiku. If that's what you're running right now, then fine. If not, then you need to stop your agent and rerun them at the models that I set." ˢʳᶜ (all read this session)
- A prompt on your screen each time, and nothing starts until you say yes. Good: it matches asking first. Bad: a prompt can sit unseen while you are away. Fix: your desktop notifier may fire as well (a test checks).
- Refused outright, so the assistant must ask you in chat first. Good: no screen prompt needed. Bad: it depends on the assistant asking well. Fix: the refusal text gives the exact sentence to ask.
- Allowed for hard checks only, and you are told when it starts. Good: no waiting. Bad: there is no yes step, which goes against the first note. Fix: the message names the helper and the reason.
- Hybrid: a prompt on your screen, and allowed for named hard-check helper kinds with a message. Good: waiting only where the work is routine. Bad: you must name the kinds. Fix: I list the kinds from past reviews.
Needed before the launch check.

**Lines about the old team and Rubrix.** Your main rules file still names a team lead as the final word on the old team's code, and points nine times to an old Rubrix rules file. Two notes say that team is gone, Rubrix is replaced, and its rules are not to be built on. ˢʳᶜ (read this session)
- Remove those lines from the always-loaded file. Good: the file agrees with your notes. Bad: you lose the old reference. Fix: the lines move to an archive file, nothing is deleted.
- Keep them. Good: nothing changes. Bad: the file keeps disagreeing with your notes. Fix: add a line saying the old rules are history.
- Keep only some, and you name which. Good: you decide line by line. Bad: more work for you. Fix: I list the lines first.
Needed before the rule clean-up.

**Check on follow-up lines.** One installed check blocks a reply that has a line starting with the word Follow-up and no matching line starting with Fix. It guards the rule "Doubts must include fixes", which is still on your main rules file; it fires only if a reply uses the word Follow-up. ˢʳᶜ (read this session)
- Keep both the rule and the check. Good: the rule stays enforced. Bad: it fires rarely, because no file tells the assistant to use that word. Fix: the check is listed with the rule so you can see the gap.
- Remove the check and keep the rule. Good: no check on a word nobody uses. Bad: the rule is a reminder only. Fix: the check's command is saved in the archive.
- Remove both. Good: one rule fewer. Bad: you lose a rule you have not dropped. Fix: both are saved in the archive.
- Hybrid: rewrite the check to look for unsupported doubts in any wording. Good: matches the rule. Bad: judging wording is not exact. Fix: it logs first and blocks nothing until you review the log.
Needed before the rule clean-up.

**Check on two old words.** One installed check blocks a reply that contains either of two words from the old Rubrix vocabulary. No rule in a loaded file asks for it. ˢʳᶜ (read this session)
- Remove it. Good: no check for a rule you no longer use. Bad: it is gone if you want it later. Fix: the command is saved in the archive.
- Keep it. Good: nothing changes. Bad: it guards a rule you may have dropped. Fix: it is listed in the new rule list as history.
- Hybrid: switch it to log only. Good: you can see if it ever fires. Bad: it stops nothing. Fix: the log is shown to you on a date you set.
Needed before the rule clean-up.

**Check on edits in the old team repo.** One installed check blocks edits under the old team's repo unless a plan is cited. No rule in a loaded file asks for it, and the team is gone. ˢʳᶜ (read this session)
- Remove it. Good: no check for a team that is gone. Bad: the repo is unguarded if you return to it. Fix: the command is saved in the archive.
- Keep it. Good: nothing changes. Bad: it guards a rule you may have dropped. Fix: it is listed in the new rule list as history.
- Hybrid: keep it only while that repo exists on this machine. Good: guard while it matters. Bad: someone must notice when the repo goes. Fix: the check tells you when the repo is gone.
Needed before the rule clean-up.

**Check that logs reply length.** One installed check only logs the length of a reply against a soft cap of two hundred words. It blocks nothing, and no loaded file states the cap. ˢʳᶜ (read this session)
- Remove it. Good: no log nobody reads. Bad: you lose the numbers. Fix: the command is saved in the archive.
- Keep it. Good: nothing changes. Bad: it measures a cap you never set. Fix: it is listed in the new rule list as history.
- Hybrid: keep the log and have the measure piece read it. Good: the numbers become useful. Bad: the cap in it is not yours. Fix: the measure piece ignores the cap and reads the lengths.
Needed before the rule clean-up.

**The questions section at the end of every message.** One rule says to end every message with a section called Questions for you, even to say there are none. Other notes say to use the fewest words and no filler. ˢʳᶜ (read this session)
- On every message. Good: you always know where to look. Bad: an empty section is filler. Fix: it holds one short line.
- Only when there is something to ask. Good: no filler. Bad: no sign that nothing was left out. Fix: the final line says nothing is open.
- Never. Good: shortest messages. Bad: questions can get buried. Fix: questions always come first in the message.
Needed before the rule clean-up.

**The word check.** Your project file sends "check" to the teaching skill in one place, and says "check" means an independent audit with a receipt in another. ˢʳᶜ (read this session)
- The audit with a receipt only. Good: one meaning. Bad: the teaching skill no longer runs on that word. Fix: it keeps its other trigger words.
- The teaching skill only. Good: one meaning. Bad: no receipt is made. Fix: you say "audit" when you want one.
- Both, in an order you name. Good: nothing lost. Bad: two actions on one word. Fix: the first action tells you what the second one will do.
Needed before the rule clean-up.

**State a reading or ask.** Your main rules file says: "Ambiguous problem: state interpretations before choosing." Battery's rules say: "Drawing several guesses is not a substitute for asking." Your words on the twenty-fourth of September: "Every small detail you will go over, every single thing I say to do, if it doesn't make sense to you, you will immediately stop AND ASK QUESTIONS!!!!!!!!! NO EXCEPTIONSSSSS!!!!!!." and "Then you will repeat back what I want so that we both are in the same vein of what I want, under the same impression so there's no confusion." On the twenty-second of October, whole: "Start the battery-harness synthesis: read battery-harness's CLAUDE.md/AGENTS.md first, then state your scope reading in one sentence before scraping any plugin." On the thirtieth of October, whole: "Read squire-dashboard/HANDOFF.md in full and follow its read order before doing anything. Then repeat back in three sentences where we are and the one open task, and stop for my yes. Do not start work, do not suggest an order, and do not spend Higgsfield credits." ˢʳᶜ (all read this session)
- State one reading in one sentence, then wait for your yes before building. Good: matches the repeat-back and scope-reading quotes. Bad: a wrong reading can bias your answer. Fix: the reading is a question you can answer with one word.
- Ask questions first and state no reading. Good: matches the stop-and-ask quotes. Bad: more questions for you. Fix: all independent questions come at once.
- Hybrid: state a reading when the doubt is small and ask when it is large; you name where the line sits. Good: fewer questions. Bad: you must draw the line. Fix: I list past cases for you to sort.
Needed before the rule clean-up.

**Where each rule lives.** The same rule often sits in several places. Your main rules file and your project file reach helpers, except Explore and Plan. Your memory notes and your voice style reach no helper that is not a copy of the session; a copy gets the voice style. ˢʳᶜ (read this session)
- One short list on the main rules file; memory notes are history; the voice style holds voice rules only. Good: reaches every project and every helper except Explore and Plan. Bad: the file grows. Fix: a limit on its length that you set.
- One short list on the project file. Good: next to the work. Bad: other projects do not get it. Fix: a pointer from each project.
- A separate list file that a check hands to every helper. Good: reaches Explore and Plan too. Bad: a second copy to keep in step with any page that also holds the rule, and it works only where checks run. Fix: one source file that the pages point to, and you are told when checks do not run.
- Hybrid: a short list on the main rules file for sessions, and the same text handed to Explore and Plan by a check. Good: one text, every helper. Bad: a check reads a section of the file. Fix: the check refuses to deliver if it cannot find the section, and tells you.
Needed before the rule clean-up and before the helper delivery.

**Which helpers get the report check.** A helper report check can refuse a report that lacks a result, sources and a not-done part. Some helper kinds in your list fix their own return format, such as an approve-or-changes verdict. A report refused three times is lost. ˢʳᶜ (read this session)
- Only the general helpers: general-purpose, Explore and Plan. Good: little risk of refusing a verdict format. Bad: the specialist helpers are unchecked. Fix: the unchecked kinds are listed.
- Every helper. Good: full coverage. Bad: verdict-format reports are refused and can be lost. Fix: the refusal names the missing parts.
- Only the kinds you name. Good: exact. Bad: you must keep the list. Fix: a refusal for an unlisted kind tells you.
Needed before the helper delivery.

**Which projects the draft check covers.** The draft check reads a file only if it says of itself that it is a draft: version and a number in the first line, and a Status line in the first six. Evidence and record files that do not say so are left alone. In this workspace, five of forty-two files in the drafts folder say so. ˢʳᶜ (counted by script this session)
- Every file anywhere that says it is a draft. Good: one rule everywhere. Bad: a project with another layout gets wrong refusals. Fix: each refusal says which check failed, and you can exempt a folder.
- Only the drafts folder in this workspace. Good: no surprise elsewhere. Bad: other projects are unchecked. Fix: you add folders later.
- A list you name. Good: exact. Bad: you must keep it up. Fix: a refusal for an unlisted folder tells you.
Needed before the launch check.

**Records and the stop at three rule.** The rule says a plan passes review in three drafts at most. It was written for plans. A file counts as a draft here only if it says it is one. ˢʳᶜ (read this session)
- Count every file that says it is a draft. Good: matches what the file says of itself. Bad: a long record that calls itself a draft is stopped too. Fix: the check asks you at the fourth version, and you can let it through.
- Count only files whose first line has a word you name, such as plan or spec. Good: matches how the rule was written. Bad: you must name the words. Fix: I list the first lines of the drafts that exist.
- You say each time. Good: your call every time. Bad: more asking. Fix: the question tells you the count and the file.
Needed before the launch check.

**Judgment tables.** No program can tell whether a case was left out or whether your rules were applied. The plan has a different helper fill two tables before each draft. That adds one helper run per draft.
- Keep it for every draft. Good: covers what a program cannot. Bad: more runs and more cost. Fix: a second agent samples rows instead of reading all.
- Drop it. Good: no extra run. Bad: left-out cases stay with the reviewers. Fix: the reviewers' checklist asks for them.
- Use it only for kinds of draft you name. Good: cost only where it matters. Bad: you must name the kinds. Fix: I list the kinds from past reviews.
Needed before the judgment tables.

**Old leftovers.** The audit found small stale items: two pointers to files that do not exist, two memory links to nothing, twelve old backup copies of your settings, and your middle name in living memory files. It also could not establish two things: whether a note that says a plan still says web is stale, and where the extra skills in the skill list come from. ˢʳᶜ (read this session)
- Include all of them in this work. Good: one clean-up. Bad: more edits to your files. Fix: each edit is shown to you first.
- Leave them out. Good: smaller plan. Bad: they stay stale. Fix: they stay listed in the audit.
- Some of them, and you name which. Good: you choose. Bad: more work for you. Fix: I list them again.
Needed before the rule clean-up.

**Rollout of the checks.** You chose watch-only first for the speech checkers: "the former until i see it cutting the right things". ˢʳᶜ (read this session) Whether the same goes for the launch and review checks is not recorded.
- Refuse from the first day. Good: the rule holds at once. Bad: a wrong refusal costs you time. Fix: every refusal says which check failed.
- Watch-only first: it logs and tells you what it would have refused, and refuses nothing until you say switch. Good: you see what it would cut. Bad: nothing is stopped meanwhile. Fix: the log is shown to you each time.
- Hybrid: the model rule refuses from the first day, and the draft checks are watch-only first. Good: the plainest rule is live at once. Bad: two modes to track. Fix: the log names which check would have fired.
Needed before the launch check.

**Which apps you use.** The first test needs to know where you work, because only you can see what reaches your screen. The docs name the terminal, the IDE extensions, the Desktop app and cloud sessions as places hooks run. ˢʳᶜ (read this session) Tell me which of those you use this setup in.
Needed before the first test.
