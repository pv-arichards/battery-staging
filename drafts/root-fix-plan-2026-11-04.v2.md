# Root-fix plan: why agents keep breaking your rules and why drafts keep failing review (version 2)

Status: UNCHECKED. No separate agent has checked this file.

Plan only. Nothing in your settings, rules or memory has been changed by this file. Version 1 is saved unchanged at `/Users/andre.richardson/Documents/jackson-richards/drafts/root-fix-plan-2026-11-04.v1.md`. This is draft two of three.

# PART A. Plain words

## The short version

- Your rules are written notes that the assistant reads. Nothing forces it to follow them. Anthropic says a rule like that "works most of the time, not every time". ˢʳᶜ
- You keep one hundred thirty-one rule notes and sections. A program refuses a break of only two of them, and only in part. The count looks at your installed checks only. ˢʳᶜ
- Helpers start fresh. Two kinds are handed no rules pages. No helper gets your memory notes or your voice style. A helper that is a copy of the session also sees the chat. ˢʳᶜ
- Your rules disagree in six places head on, and pull against each other in four more. Anthropic's page says that when two rules disagree, the assistant may pick either one without a reason. ˢʳᶜ
- In the only test on Claude Code itself, the assistant followed a rule less the longer the session ran. That test used one easy rule, so it may not match yours. ˢʳᶜ
- Your two written rules about drafts, run every check first and stop at three, are only text. Nothing runs them. ˢʳᶜ
- The same kinds of mistake come back round after round. Most later findings repeat a kind already found. Chance alone would explain most of that, so the repeat is real but modest. ˢʳᶜ
- Only about one in six of the problems the reviewers found are a kind that a program alone is meant to handle. The rest need an agent or you. ˢʳᶜ

## What I already know from your answers

I use these and do not ask them again.

- Source marks are not codes. ˢʳᶜ
- Ask every question that does not depend on another at once. Hold the ones that do. ˢʳᶜ
- No guesses, ever. ˢʳᶜ
- Do not report my own mistakes. ˢʳᶜ
- Always alert you to a problem from outside so nothing fails silently. ˢʳᶜ
- Never withhold uncertainty. ˢʳᶜ

## What the plan does

- Fix one. A program checks the model of every helper before it starts. A wrong or missing model is refused, and you are told.
- Fix two. A program checks a draft before a review helper starts. If the check fails, the review does not start, and you are told. A fourth draft of the same plan is refused too.
- Fix three. Every helper is handed your short rule list when it starts. Its report must end in a fixed shape that a program checks, including proof that it got the list.
- Fix four. Your rules shrink to one short list that agrees with itself. Only your answers change a rule.
- Fix five. Your corrections are counted before and after, to see whether any of it worked.
- Dropped. Version one wanted to refuse all edits once a session got long. I dropped it. The docs cannot show that such a refusal has no way around it, and it could strand half-finished work. Long sessions get reminders only.

## What stays a reminder

- A complaint would be fully enforced if a program refused the exact thing you complained about. None of your thirty complaints is fully enforced by this plan.
- Six are refused in part. A program refuses one piece of the complaint. The rest is still a reminder.
- Nine stay reminders. They go into the short list that helpers are handed, and nothing refuses a break.
- Fifteen are not covered. Most are about how I speak to you, which needs its own plan. Others cannot be told apart by a program. The full list is in Part B.

## When a check cannot run

- Every check that stops something also tells you, in three ways: a message on screen, a terminal alert and a desktop notification. ˢʳᶜ
- If a check cannot start, crashes or runs too long, it stops the action and tells you. It never lets the action through quietly. ˢʳᶜ
- Some things no check can tell you about. In a folder you have not trusted, none of your checks run. In cloud sessions, your personal settings are not read. ˢʳᶜ
- A helper can start without your rules even when the delivery fails, because no check is allowed to stop a helper from starting. You are told, and the helper's report is refused if it lacks proof of the list. ˢʳᶜ
- Which of the three messages reaches your screen in the app you use is not yet shown. The first test finds out.

## What I will not do

- I will not run a test or change any file of yours without your yes for that piece, each time.
- I will not change or remove any of your rules without your answer. Every such change is a question below.
- I will not give you a guess or a pick. Where a fact is missing, I say it is missing.

## Order

- Three pieces need no answer from you, only your yes: a first test of what the docs leave open, a fix to the draft checker, and a trial run of the draft checker on old drafts.
- The launch and review check waits on some of your answers below.
- Everything after that waits on your answers and is named in one line only.

## What this plan cannot promise

- No source measures how often these fixes work in your setup. The plan counts your corrections before and after to find out. ˢʳᶜ
- A program cannot tell whether a case was left out or whether a line means what its source says. Those stay with an agent or with you. ˢʳᶜ
- A program can be wrong, and a check can be bypassed by wording. The limits are listed in Part B.

# PART B. For the builder

## B1. RECONCILE: every finding from the four reviews

Sources: doubt (21 numbered findings), claims (the 29 claims that are not "supported"; the 56 supported and the 1 non-factual claim are not findings), atlas (8), glean (13). Total 71 findings. Source ids: D1 to D21 are the doubt numbers; C04 and the rest are claim ids; A1 to A8 are atlas numbers; Gw, Gc and Gm are Glean's would-change, costly and minor lists. Classes follow the doubt skill: valid and acted on, valid trade-off, noise. Numbers are counted by a script after writing (B1 end).

| Row | What was found | Source items | Class | Where it went, or why kept |
| :- | :- | :- | :- | :- |
| R01 | No path to Jackson when a check cannot run; a silent pass was offered as a choice; Part A said a checker can be skipped | D1 | VALID: ACTED ON | Telling channels in B5b; Part A section on checks that cannot run; that choice is gone because of his words in B2 |
| R02 | Fail-closed used the wrong mechanism; the docs answer what v1 called unknown; trust, cloud and project override were missing | D2, C61, A8 (event names) | VALID: ACTED ON | B3 table of doc answers; onFailure block on every gate (hooks:904); B7 rows for trust, cloud and override |
| R03 | Review gate keyed on words the agent writes (a DRAFT line, the words review, check, audit) | A1, D3 (trigger), C40, Gw6 | VALID: ACTED ON | B5a: the launch check reads every path in the brief itself and runs the draft script itself; no word trigger and no block-in-brief test |
| R04 | Stop-at-three counted from the draft's own title; it resets on rename or receipt wording | A3, D3 (counter), D21 | VALID: ACTED ON | B5d: register outside the draft; one draft is one file hash; a new lineage is announced to him |
| R05 | Routes the review check misses (resume, forks, workflow launches, pasted drafts) were unstated | D3 (routes), Gw5, A8 (resume), Gm3, C39 | VALID: ACTED ON | B5e route table with covered and not covered; label narrowed; Part A states the limit |
| R06 | The main agent showing Jackson an unreviewed draft sits outside any launch check | D3 (routes), Gw5 | VALID: TRADE-OFF | Kept outside: a reply check would read the agent's words, which leaked in v0.5 (handoff:124). The UNCHECKED status line is the mark (project:13) |
| R07 | Asked for an explicit review mode | Gw4 | VALID: TRADE-OFF | Not adopted: a mode flag is again set by the agent (A1). The path in the brief is what is read; the limits are in B5e |
| R08 | The review check passes form, not truth; no backtest; how many problems a program finds was never measured | D3 (form), C10 | VALID: ACTED ON | Part A says about one in six are a kind a program alone is meant to handle (B10); piece three runs the backtest and reports what it cannot test |
| R09 | Hollow pass: only the NOT RUN text is caught; the wrapper would hide NOT RUN rows; a draft with headings and no citations exits zero | D16, A2, C76 | VALID: ACTED ON | Piece two triggers on looked-zero and prints every NOT RUN row. I ran a draft with all headings and no citations: exit zero, ten checks NOT RUN (c76run:6, c76run:34-35) |
| R10 | Judgment tables enforce almost nothing; n/a fills a cell; a different agent cannot be verified | D12, Gc2, C51 | VALID: ACTED ON | B5f: the wrapper records the helper's agent id and the file hash; every row needs an existing line or a stated reason; a second agent samples. Keep or drop stays his (Judgment tables) |
| R11 | Session-limit refusal: saving the handoff is an edit (deadlock); Bash goes round an edit matcher; session id called unknown; can strand half-finished work | D8, C48, A7, Gc1 | VALID: ACTED ON | Piece dropped, B5g. The docs list tools non-exhaustively (hooks:1735) and call the Bash filter best-effort (hooks:434), so the absence of any way round cannot be shown. The session id is documented (hooks:732). The question and its probe are removed |
| R12 | The study gives no cutoff; association is not an intervention | Gc3, C69 | VALID: ACTED ON | No number is written; wording says association (research:117); piece eight counts corrections by session length in his own data |
| R13 | The label built and checked is overstated: one mutation survives, gaps stay open | D10 (a), C37 | VALID: ACTED ON | B5a labels the model check built with one untested catch path (check3:19, check3:24) |
| R14 | Helper facts: a copy-of-session helper sees the chat; memory and style claims | D10 (b), C04, C24 | VALID: ACTED ON | Part A and B4 say non-fork helpers (audit:15, mods:177) |
| R15 | The claim that the global rules file is the only place a rule reaches helpers is false | D10 (c) | VALID: ACTED ON | B4 row 3: the project page also reaches helpers (audit:9-12) |
| R16 | Repeat claim left out the chance figure; the word because was a reading; the 1,101 are helper reports | D10 (d), C09, C28 | VALID: ACTED ON | B4 row 5 gives both numbers (drafts-fail:9); Part A says nothing runs them |
| R17 | 131 are units, not rules; permission prompts were not inspected; ten places is six plus four; impossible to obey is overstated | D10 (e), D19, C05, C07, C21 | VALID: ACTED ON | B4 rows 1 and 2; Part A uses may pick either one without a reason (research:51) |
| R18 | audit:35 shows what a check is set to do, not an observed block | D10 (f) | VALID: ACTED ON | B4 wording "set to block" |
| R19 | The claim that the rules existed before the drafts rests on file dates | D20 | VALID: ACTED ON | B4 row 5 says by file date (drafts-fail:26) |
| R20 | Report check overclaimed: Handback only, an eight-step cap, word lists evade | D11, C41, Gm2 | VALID: ACTED ON | B5a: shape check on both routes with caps named; word lists dropped (handoff:124) |
| R21 | Helper delivery used a brief rewrite and words in the brief; the documented route was missed; HANDOFF and the hooks docs were not in the sources | D6, C43, C44, A4, A5 | VALID: ACTED ON | B5a: SubagentStart delivery (hooks:2568), a standing file, a shape check with a rules id; both added to B0 |
| R22 | Mod-only guard works only where loaded; a mod can override a block | A8, D6 (mod route) | VALID: ACTED ON | Gates are settings hooks; the mod stays only for effort where loaded (spec1:21); B7 override row (guide:976) |
| R23 | Reminders near the point of use | A6 | VALID: TRADE-OFF | Not adopted: a reminder in a tool result was ignored in all three runs (mods:95), and every added check costs upkeep (research:96). Revisit after piece eight |
| R24 | tool.call and agent.spawn are not documented events; Explore and Plan loading no rules page needs a version test | Gw2, Gw3 | NOISE | Glean saw a summary only (glean:3). Those are mod events (mods:156, spec1:11) and v2 gates use documented settings hooks. That Explore and Plan load no rules page is sourced (research:68) |
| R25 | Choices made for him: Opus built in strict; the wrapper built before his answer; an unsourced claim that this request asked for them all | D5, C84, C83, C58 | VALID: ACTED ON | The Opus path is now Bigger helper models; telling is settled by his words (B2); batching is quoted from speech:190 |
| R26 | Nineteen questions, not independent; the blocking question could void the fixes; bundled questions | D15, Gm1 | VALID: ACTED ON | Open list rebuilt: answered items recorded in B2, conflicts his words settle removed, bundles split, dependents held |
| R27 | No question about which rules go on the short list | D5 (short list) | VALID: ACTED ON | Held item in the Open section; the list is drafted from his own words and shown first (piece five) |
| R28 | Part A broke the plain-words contract (file names, labels, tags, guesses) | D9 | VALID: ACTED ON | Part A rewritten with no file names, no tags and no guesses |
| R29 | Numbers spelled out in Part A dodge the numeral check | D9 (numerals) | VALID: TRADE-OFF | Kept as words: his rule on numerals is unresolved for plain counts (speech:36, speech:140) and words satisfy both readings. Digits if he says so |
| R30 | Pieces one and two contradict the promise of no test without your yes; user-level probes need user-level writes | D7, C15 | VALID: ACTED ON | Every piece waits for his yes (B8); probes run at project level in a throwaway folder |
| R31 | Coverage of the thirty complaints unstated; two mappings unsupported | D4, C53 | VALID: ACTED ON | B6 thirty-row table; Part A gives the counts |
| R32 | The claim that the enforced set stays at four is unsourced and false | D13, C72 | VALID: ACTED ON | No number; counts come from B6 |
| R33 | The measurement cannot show that anything worked | D14 | VALID: ACTED ON | Piece nine: write the detection rule first, count per message and per complaint, fix the window before looking |
| R34 | Unknowns promised to a piece that did not list them | D17 | VALID: ACTED ON | Piece five lists the two stale items and the SessionStart script read (audit:38, audit:128, audit:130) |
| R35 | The claim that each piece is under five files had no source | D18 | VALID: ACTED ON | Sentence dropped |
| R36 | "Read in full" claim had no evidence | C18 | VALID: ACTED ON | B0 lists what was opened and how far |
| R37 | Wording on how the dev mod loads | C74 | VALID: ACTED ON | B5a: loads with the plugin flag, or in a session with mods turned on (spec1:21) |
| R38 | The claim that a rule sits in up to three places | C82 | VALID: ACTED ON | Wording is now several places (audit:59-77) |
| R39 | Too many interventions at once | Gc4 | VALID: ACTED ON | Pieces one at a time, each needs his yes; the count in piece eight runs after the launch check and again after helper delivery |
| R40 | Rank rules as mechanical, reviewable or advisory | Gw1 | VALID: ACTED ON | B6 labels each complaint with one of the three; only mechanical ones get a check |
| R41 | The claim that no program can find words that are not plain is overstated | C13 | VALID: ACTED ON | Dropped; his answer is no jargon checker (speech:203) |

Counts, from the script in the data folder (output saved beside it): 71 source findings, all 71 present in a row above; 41 rows; 36 valid and acted on, 4 valid trade-offs, 1 noise.

## B2. Answers already given, recorded and not asked

| Answer | His words | Where | What it settles |
| :- | :- | :- | :- |
| Source marks are not codes | "ˢʳᶜ/ⁱⁿᶠ are not codes" | speech:210 | Marks stay in replies and files; contradiction ten is closed |
| Many questions at once | "Ask as many questions up front as possible" and "predicated upon the initial batch of questions, then hold those off" | speech:190 | Open section asks all independent items at once and holds dependent ones |
| No guesses, ever | "I don't ever want your guesses" | memory `no-guesses-ever`:8. Neither speech nor asks holds this sentence; the nearest line in speech is "I still don't want you to guess or think about anything" at speech:84 | No recommendation or confidence guess in questions; contradiction one is closed |
| Do not report my own mistakes | "I don't care about you reporting what went wrong" | asks:45, speech:70 | The every-fourth-reply violation report is dropped; contradiction two is closed |
| Alert him to outside problems | "always alert to what goes wrong so that you dont skip them to remain as silent fails" | speech:209 | Every gate tells him; a silent pass is never offered |
| Never withhold uncertainty | "never withhold your uncertainty" | speech:196 | Unknowns are stated in plain words, never held back |
| Fail closed means he is told | "Fail closed in this instance means that if there's an issue, you bring it to my attention" | memory `fail-closed-means-tell-jackson`:8, with project:14 | A refusal always carries a message to him and leaves the agent able to reply (tested in piece four); contradiction six is closed |
| No jargon checker | "If I don't understand a word, I will just call it out" | speech:203 | No word-plainness check is built |
| Never name by code | "do not speak to me in rule numbers" | speech:204 | Part A and the Open section name things in words |
| Rollout was for speech checkers | "the former until i see it cutting the right things" | speech:211 | Not stretched to these gates; asked as Rollout of the checks |

How the ten rule conflicts (audit:89-98) stand:

| Conflict | Status |
| :- | :- |
| 1 suggested defaults against no guesses | Recorded: his words, row three above |
| 2 every-fourth audit against no mistake reports | Recorded: row four above |
| 3 confidence rating against no confidence guess | Open: Confidence level |
| 4 bigger helper models | Open: Bigger helper models |
| 5 old team and Rubrix lines | Open: Lines about the old team and Rubrix |
| 6 blocking checks against the reach-you rule | Recorded: row seven above |
| 7 state a reading against ask | Recorded from his words: ask and wait for his yes, never choose and go ("ask questions until u have none" at speech:97; "repeat back what I want" at speech:108) |
| 8 questions section on every message | Open: The questions section at the end of every message |
| 9 the word check | Open: The word check |
| 10 marks against codes | Recorded: row one above |

## B3. What the hooks docs answer, and what they leave open

Answered by the docs (v1 listed these as unknown, B10 of v1):

| Question | Docs answer | Line |
| :- | :- | :- |
| Can a settings hook match the Agent tool by name? | Yes; the tool list includes Agent and Workflow | hooks:1735 ˢʳᶜ |
| Does exit 2 block a launch; do exit 1, a missing program and a timeout let it through? | Exit 2 blocks. Exit 1, not starting and a timeout are non-blocking unless onFailure is block | hooks:783-784, hooks:873, hooks:879 ˢʳᶜ |
| Does onFailure block exist, and for which events? | Yes, on command and http hooks, from v2.1.295; no effect on Stop and SubagentStop; this build is 2.1.317 | hooks:447, hooks:953, mods:2 ˢʳᶜ |
| Does a user-level settings file apply in every project? | Yes, but not in cloud sessions, and only after the folder trust dialog in interactive sessions | hooks:243, hooks:251, hooks:4175 ˢʳᶜ |
| Can a project setting turn his hooks off? | Yes; the value left after settings precedence applies | hooks:712 ˢʳᶜ |
| Do settings hooks run inside helpers? | Yes, with agent_id and agent_type in the input | hooks:255 ˢʳᶜ |
| Does the hook input carry a session id? | Yes | hooks:732 ˢʳᶜ |
| Can a hook put text in front of a helper, including Explore and Plan? | Yes, SubagentStart additionalContext; it cannot block the start | hooks:298, hooks:2568, hooks:2572 ˢʳᶜ |
| Where does a failed SubagentStart hook's error show? | In the helper's own transcript, not the parent's | hooks:1007, hooks:1025 ˢʳᶜ |
| Can a hook read a helper's report? | By SubagentStop last_assistant_message, or for helpers that report through SubagentHandback by its tool_input.message; internal agents have an empty type | hooks:1928, hooks:2591, hooks:2593-2595 ˢʳᶜ |
| Can a hook refuse a Handback report? | Yes; Claude Code tells the helper up to three times, then the helper ends without a report | hooks:1997 ˢʳᶜ |
| How long can a stop hook keep a helper or the agent going? | Eight consecutive continuations, then the turn ends | hooks:2746, hooks:2825 ˢʳᶜ |
| How does a hook tell the user something? | systemMessage, shown as a warning; terminalSequence for a desktop alert in an interactive terminal | hooks:724, hooks:1067-1068, hooks:1094 ˢʳᶜ |
| Do any events drop systemMessage? | Yes, among them Notification and ConfigChange; terminalSequence still works on Notification | hooks:2545, hooks:2981 ˢʳᶜ |
| Can a hook prompt him instead of refusing? | Yes, permissionDecision ask | hooks:1961 ˢʳᶜ |
| Does a deny hold in every permission mode? | Yes | guide:972 ˢʳᶜ |
| Can a mod override a blocked call? | Yes, when the machine has no managed settings and he is not signed in with a Team or Enterprise login | guide:976-978 ˢʳᶜ |
| Does the Agent tool input list an effort field? | It lists prompt, description, subagent_type and model only | hooks:1909-1912 ˢʳᶜ |
| Is the Bash if filter a hard gate? | No, it is best-effort; use permissions for a hard allow or deny | hooks:434 ˢʳᶜ |
| Is the additionalContext length capped? | Yes; over the cap it is replaced by a file path and a preview | hooks:1050 ˢʳᶜ |

Left open by the docs (each is a probe in piece one):

| Probe | Question | Why the docs do not answer it |
| :- | :- | :- |
| Pr1 | Which of systemMessage, terminalSequence, the desktop notification and the hook-error notice reaches Jackson in each app he uses, without opening the transcript view? | systemMessage is "shown to the user" (hooks:1067); terminalSequence needs an interactive terminal (hooks:1094); the desktop app is not named; the notice may need the transcript view (guide:1065) |
| Pr2 | Does the Agent tool input reach a settings hook with an effort field? | The docs table lists none (hooks:1909-1912), but this session's Agent tool takes one |
| Pr3 | Does a launch made by a workflow script's agent() call reach a PreToolUse hook matched on Agent? | Workflow is a listed tool (hooks:1735); calls inside a script are not named |

## B4. Root causes, corrected

| Cause | What is wrong | Evidence | Fix in this plan |
| :- | :- | :- | :- |
| 1 Advisory text | Rules are context the model weighs, not enforced configuration. The audit counts 129 of 131 units with nothing that blocks a break; it looked at installed checks only, not permission prompts. Two installed blocking checks guard old rules | research:100-102, audit:108-113, audit:20 ˢʳᶜ | Gates in B5a |
| 2 Rules disagree | 19 duplicate clusters; 10 conflicts, 6 direct and 4 tension; the docs say Claude may pick one arbitrarily. The one Claude Code test found no effect of contradictions on one easy rule | audit:81, audit:100, research:51, research:117 ˢʳᶜ | Rule clean-up (piece five), by his answers |
| 3 Helpers start without the rules | Fresh window; Explore and Plan load no rules page; memory and output style do not reach non-fork helpers; the project page and the main rules page do | research:68, research:70, audit:9-15, mods:177 ˢʳᶜ | Delivery in B5a |
| 4 Long sessions | One test: compliance fell about 5.6 percent in odds per function written. One easy rule; nothing was tested as a fix | research:117, research:129, research:131 ˢʳᶜ | Reminders only; counted in piece eight |
| 5 Nothing gates review | 1,101 findings reported by helpers; per-review counts barely fall by round; 313 of 345 later findings repeat a kind, against about 272 by chance. Rules and causes existed before almost every draft, by file date | drafts-fail:7-9, drafts-fail:26 ˢʳᶜ | Launch check in B5a |
| 6 Judgment rules | No code point ensures a semantic speech rule; one checker caught 3 of 5 with 2 of 25 false alarms, the other 4 of 5 with 19 of 25 | mods:99-101, mods:184, drafts-fail:13 ˢʳᶜ | Stay reminders or tables |

## B5. Design

Builder details below follow from a doc line, from his words in B2, or from a bypass named in B7. None changes what a rule says. Every piece waits for his yes.

### B5a. Gate set

| Gate | Event and matcher | What it does | Label |
| :- | :- | :- | :- |
| Launch check | PreToolUse, Agent (hooks:1735) | Refuses a launch with no explicit model, or a model that is not sonnet or haiku; the Opus path follows his answer to Bigger helper models (ask prompt, hooks:1961). Finds every .md path in the brief that resolves into a drafts folder, runs the draft script itself, writes the register line (B5d), refuses on any failing check, and refuses a fourth distinct draft of one lineage. From piece six on, also refuses if the standing-tier file is missing or over the cap (hooks:1050) | Model: enforced. Effort: not checkable from a settings hook (hooks:1909-1912), so it stays a reminder unless Pr2 finds the field; the built mod covers it only where loaded (spec1:7, spec1:21), and its tool.call catch path is untested (check3:19, check3:24). Review: enforced for launches that name a path |
| Report check, auto-mode helpers | PreToolUse, SubagentHandback (hooks:1928) | Denies a report lacking the three parts or the rules id; up to three denials, then the helper ends and a note is returned (hooks:1997) | Shape only |
| Report check, text helpers | SubagentStop, matcher .+ so internal agents with an empty type are skipped (hooks:2595) | Same check on last_assistant_message; a block keeps the helper going (hooks:2618) up to eight times (hooks:2746); onFailure has no effect here (hooks:953) | Shape only |
| Rules delivery | SubagentStart, all types (hooks:298) | Hands the standing-tier file to the helper as additionalContext, written as plain statements (hooks:1148) | Reminder; proof of delivery is the rules id in the report |
| Re-delivery after compaction | SessionStart, matcher compact (hooks:294) | Hands the same text to the main agent | Reminder (research:60) |
| Settings-change alert | ConfigChange, user and project settings (hooks:2965) | Alerts him with terminalSequence or the desktop notification; it does not block, because a blocked change shows no message to anyone (hooks:2981) and would also block his own edits | Alert only |

The return shape is three parts, taken from his words: the result; the sources, each a path with a line, an address or a command with its exit code (speech:80); and what could not be done or is not known (speech:73, speech:196). A program checks that the parts exist and that the sources part has at least one entry of that form. It cannot check that a source says what the result claims. The headings are fixed when he approves the standing-tier file (piece six).

The rules id is a short string on the first line of the standing-tier file. A helper that never received the file cannot copy it. The register line is the receipt: the gate acts on the exit code it has just recorded for the hash it has just computed, not on anything the agent says.

### B5b. Telling Jackson

- Every refusal and every crash goes out on up to three channels: systemMessage (hooks:1067), terminalSequence (hooks:1068), and a desktop notification run by the wrapper (guide:103, guide:114). Piece one finds which of them reach him in each app. A gate is not accepted until at least one is shown to reach him in each app he uses.
- An intended refusal exits zero with a deny decision and the message (hooks:969, hooks:1961). Any other exit code is a failure (hooks:944).
- The hook command is a shell wrapper: it runs the Python gate, and on any nonzero exit runs the notification and exits 2 with a message on stderr. The wrapper also carries onFailure block, so a start failure or a timeout blocks (hooks:904). The wrapper's own timer is set shorter than the hook's timeout (hooks:414).
- When even the wrapper cannot start, his only view is the hook-error notice in the transcript (hooks:784, hooks:932-937). Pr1 tests whether that notice shows without opening the transcript view.

```
sketch of one hook entry (values to be set when built)
{ "type": "command",
  "command": "python3 -I <gate script> || { osascript -e '<notification text>'; echo '<gate> could not run' >&2; exit 2; }",
  "timeout": <longer than the wrapper's own timer>,
  "onFailure": "block" }
```

### B5c. Helpers

- The standing-tier file holds his rules in his words, one rule per line with its source, under the cap (hooks:1050). Its content waits on his answers and his approval (piece five).
- Delivery cannot be made fail-closed: SubagentStart cannot block (hooks:2568). The wrapper tells him if delivery fails; a report with a missing rules id is refused.

### B5d. Register and counter

- One file, `checks/gate-register.jsonl`, append-only. Each line: draft path, sha256 of the file bytes, script exit code, lineage id, time, previous-line hash. Receipts for reviewers stay as .md files in checks/; the script counts only .md (script:509).
- The gate does not trust the register for the check. It recomputes the hash of the live file and runs the script itself at launch. The register is the record and the counter.
- A lineage is found by the same path, or by the first heading with the version number stripped. A path or heading not seen before mints a new lineage and tells him a new lineage was minted; if it continues earlier work he can see the count restart.
- A round is one hash. Several reviewers launched on one hash, in parallel, count once. Any edit makes a new hash, which is a new draft. The fourth distinct hash in a lineage is refused and he is told what is open (the rule is the plans-three-drafts-max note, quoted at drafts-fail:57).
- The previous-line hash makes a register edited outside the wrapper detectable, unless the whole file is rewritten consistently. A deliberate rewrite and a rename-and-reword both reset the count. Both are limits, not fixes; each lineage mint and each broken chain is told to him.

### B5e. Routes of the review check

| Route | Covered | Why |
| :- | :- | :- |
| Agent launch whose brief names a draft path | Yes | PreToolUse on Agent (hooks:1735) |
| The same launch made inside a helper | Yes | settings hooks run in helpers (hooks:255) |
| Resume of a helper, message to a helper | No | SubagentStart fires on resume but cannot block (hooks:2549, hooks:2568); the draft may have changed since the first launch |
| Launch from a workflow script | Unknown | Pr3 |
| Forked skills | No | no hook point (spec1:25) |
| Draft pasted into the brief, or named with no path | No | the gate reads paths only |
| Main agent reviews its own draft or shows it to him | No | not a launch (row R06 in B1) |
| Cloud session, untrusted folder | Not run | hooks:251, hooks:4175 |

### B5f. Judgment tables (kept only if he keeps them)

- Two tables before each draft: every item the draft must cover with where it is handled, and every rule that applies with where the draft follows it (drafts-fail:39, drafts-fail:42).
- Enforced: a table file exists; it was written by a helper (the wrapper records the agent id from SubagentStop, hooks:2591) and the file hash; each row has an existing cited line or a stated reason. Not enforced: whether a cell is true. A second agent samples rows and leaves a receipt.

### B5g. Session length: piece dropped

- Not built: refusing edits and launches past a limit. Reasons: a list of tools to allow cannot be completed from the docs, which name built-in tools "such as" a list (hooks:1735); the Bash filter is best-effort (hooks:434); a refusal can strand half-finished work; the one study tested one easy rule and no fix (research:117, research:129).
- What remains: rules re-delivered after compaction (B5a), small pieces and fresh helper windows (research:108-109), and a count of corrections by session length in piece eight.

## B6. The thirty complaints

Kinds follow Gw1: mechanical (a program can test it), reviewable (a separate agent can test it), advisory (neither). Classes: IN PART means a program refuses one piece; REMINDER means the rule goes into the standing-tier file that helpers are handed and re-delivered after compaction, and the failure can occur in a helper or after compaction (audit:9-15); NOT COVERED means this plan changes nothing for it. Row numbers are the rows of the table in asks (asks:13-43, asks:45).

| Row | Complaint | Kind | What the plan does | Class |
| :- | :- | :- | :- | :- |
| 1 | Decides from training data and guesses | advisory | Helper reports must carry a sources part (shape only); the draft script checks cited lines exist. Whether a source says it is not checked | IN PART |
| 2 | Ignores rules already repeated | advisory | Standing-tier file delivered to helpers and after compaction | REMINDER |
| 3 | Bare minimum, will not try | advisory | Standing-tier file carries his words | REMINDER |
| 4 | Brings unvetted plans | mechanical, reviewable | A review launch is refused unless the draft script passes; a fourth draft is refused. Showing him a draft is not refused | IN PART |
| 5 | Does not ask when unclear | advisory | Standing-tier file; re-delivered after compaction | REMINDER |
| 6 | Repeats mistakes, patches symptoms | advisory | Standing-tier file; piece eight counts repeats | REMINDER |
| 7 | No plan, works on the fly | advisory | Standing-tier file | REMINDER |
| 8 | Loses what he said, no saved state | advisory | Re-delivery after compaction (research:60) | REMINDER |
| 9 | Wastes time and tokens | advisory | Nothing measurable to check | NOT COVERED |
| 10 | Talks over his head | advisory | Speech rules need their own plan; he said no jargon checker (speech:203) | NOT COVERED |
| 11 | Generic design | advisory | Design work has its own references | NOT COVERED |
| 12 | Out of scope, takes over | advisory | Standing-tier file reaches helpers | REMINDER |
| 13 | Does not use named skills | advisory | He asked that the skill check not be a hook (audit:115) | NOT COVERED |
| 14 | Acts like the client | mechanical, reviewable | The draft script checks that each self-made tag has a question (script:317-337); unmarked choices are not caught | IN PART |
| 15 | Lies, hides failures | advisory | Every gate failure is told to him; helper reports must carry a not-done part. Whether it is honest is not checked | IN PART |
| 16 | Grades its own work | mechanical, reviewable | The draft script refuses a draft whose status says checked without a newer receipt (script:524-533). Whether a separate agent made the receipt is not checked | IN PART |
| 17 | Question and option format | advisory | Speech rules, own plan | NOT COVERED |
| 18 | Walls of text, preamble, filler | advisory | Speech rules, own plan | NOT COVERED |
| 19 | Overbuilds documents before anything works | advisory | Standing-tier file reaches helpers | REMINDER |
| 20 | Yes-man | advisory | Nothing in the plan for the main agent's own replies | NOT COVERED |
| 21 | Hands over broken or stale work | reviewable | Nothing in the plan checks finished work | NOT COVERED |
| 22 | Asks again what he answered | advisory | Needs a search of the record, own plan | NOT COVERED |
| 23 | Words instead of something he can see | advisory | Speech rules, own plan | NOT COVERED |
| 24 | Broken links and paths | mechanical | A path-exists check is mechanical, in the speech rules table (speech:51); own plan | NOT COVERED |
| 25 | Gets sidetracked | advisory | Nothing for the main agent's own work | NOT COVERED |
| 26 | Breaks naming, alias, privacy rules | advisory | Standing-tier file; a commit-text check is possible but the Bash filter is best-effort (hooks:434), so not built | REMINDER |
| 27 | Wrong helper model or effort | mechanical | Model refused when missing or not sonnet or haiku; effort not visible to a settings hook (hooks:1909-1912), so pending Pr2 | IN PART |
| 28 | Works at intern level | advisory | Nothing measurable | NOT COVERED |
| 29 | Does not answer the question | advisory | Speech rules, own plan | NOT COVERED |
| 30 | Reports its own mistakes | advisory | Recorded answer (B2); speech rules, own plan | NOT COVERED |

Counts, from the same script: 30 rows; 0 fully enforced, 6 in part, 9 reminders, 15 not covered.

## B7. Pre-mortem

| Fails if | Guard |
| :- | :- |
| A gate crashes, hangs or answers the wrong shape | Shell wrapper plus onFailure block plus notification (B5b); piece four tests a missing script, a missing interpreter, a hang and bad output, and each must refuse and tell him |
| Nothing can start, not even the wrapper | His only view is the hook-error notice (hooks:784); Pr1 tests whether it shows. No other fix exists in the docs |
| A folder is not trusted, or the session is in the cloud | No hook runs and nothing can tell him (hooks:4175, hooks:251). Guard: Part A says so; run the hooks listing (hooks:702) when starting in a new folder |
| A project setting turns his hooks off | The value left after precedence applies (hooks:712). Guard: the settings-change alert (B5a) and a read-only scan of his projects for that setting in piece four |
| A mod overrides a blocked call | Possible only with no managed settings and no Team or Enterprise login (guide:976-978). Guard: piece four records his machine's state from his status screen |
| The agent edits his settings to remove a gate | The alert tells him at the next change event (hooks:2965). It cannot block (hooks:2981). A change made while hooks are off is not seen |
| A refusal stops the agent reaching him | Each refusal returns text to the agent and leaves replies open; piece four tests that the next reply is delivered |
| The register is edited with Bash | Chain hash, live-file hash recomputed at each launch (B5d); a full rewrite stays a limit |
| Parallel reviewers trip the counter | One hash is one draft (B5d) |
| The standing-tier file is over the cap or unreadable | The launch check refuses the launch (B5a) |
| Delivery to a helper fails silently | The wrapper tells him (hooks:1025 shows the error is hidden in the helper otherwise); the report is refused without the rules id |
| A report check loops | Three denials on Handback, eight blocks on SubagentStop (hooks:1997, hooks:2746); after that the report is flagged unchecked and he is told |
| An Opus prompt goes unseen while he is away | The existing notifier hooks fire (audit:28-37) |
| Gates fire when they should not | Every refusal is in the register; piece eight counts false fires (research:96) |
| The backtest has no old drafts to run on | Piece three counts what exists first and reports the number before running anything |
| The plan itself is wrong | Status UNCHECKED until a separate agent leaves a receipt (project:13) |

## B8. Build pieces

Every piece starts only on his yes for that piece. After each piece a separate agent verifies it and leaves a receipt in checks/ (project:13). Pieces one to three need no answer from him.

### Piece one. Probe what the docs leave open

- Needs: his yes. Touches none of his files: a throwaway folder in the workspace with a project-level settings file, then deleted with his yes.
- Does: Pr1, Pr2 and Pr3 from B3, each with a saved log.
- Acceptance: each probe has yes, no or unclear, a log file and the command that made it; his settings file and both rules pages hash the same before and after.
- Verify (separate agent): reruns one refusal probe from the logs and compares the hashes.
- Criteria met: fails closed and tells him depends on Pr1; labels are true depends on Pr2 and Pr3.

### Piece two. Fix the draft script and add the wrapper

- Needs: his yes, because it edits the existing script.
- Does: the script fails when a core check looked at nothing (script:585, script:602-603), not on the NOT RUN text alone; a wrapper prints every NOT RUN and looked-zero row and turns any crash into exit 2 (script:672-674); selftest cases for both.
- Acceptance: selftest passes with the new cases; the wrapper returns 2 for a failing draft, a missing file and an empty PATH, and 0 for a clean draft; the draft in c76run now fails.
- Verify (separate agent): deletes the new check and the selftest must fail; makes the wrapper return 1 and its test must fail.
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

- Piece four. Launch check, model and review, wired in his user settings with the telling wrapper and the register. Needs answers to: Bigger helper models, Which folders hold drafts, Records and the stop at three rule, Rollout of the checks. Needs piece one and piece two. Acceptance includes the first row of B7: a missing script, a missing interpreter, a hang and bad output must each refuse and tell him, and the next reply must still be delivered. The settings edit is shown to him first. Criteria met: refused before review; fails closed and tells him.
- Piece five. Rule clean-up: apply his answers, draft the short list from his words and show it to him first, archive retired lines, check the two stale items and the SessionStart script. Needs answers to: Confidence level, Lines about the old team and Rubrix, Checks that guard the old rules, The questions section at the end of every message, The word check, Where each rule lives, Old leftovers. Criteria met: rules agree; nothing decided for him.
- Piece six. Helper delivery and report shape: standing-tier file, delivery, re-delivery after compaction, report checks, settings-change alert. Needs piece four and piece five. Criteria met: helpers carry the rules.
- Piece seven. Judgment tables. Needs answers to: Judgment tables. Needs piece four.
- Piece eight. Measure: write the correction detection rule first, count per message and per complaint row, fix the window before looking, and compare with the baseline in asks:9. Criteria met: measured; every complaint mapped.

## B9. Success criteria

- **Refused before review.** A draft that fails the script cannot start a review from any launch that names its path, in the folders he chooses; the routes not covered are listed in B5e.
- **Helpers carry the rules.** Every helper launch gets the standing-tier file, and a report without the rules id is refused or flagged.
- **Rules agree.** The always-loaded rules have no direct conflict and each rule has one home.
- **Fails closed and tells him.** A crash, a timeout or a missing program stops the action and reaches him on at least one channel proven in each app he uses; the agent can still reply.
- **Labels are true.** Each enforced row has a test showing the refusal; each reminder row claims nothing more.
- **Every complaint mapped.** The thirty rows in B6 each have a class and a reason, and the counts in Part A match B6.
- **Nothing decided for him.** Every change to a rule of his traces to an answer in B2 or in the Open section.
- **Measured.** Corrections are counted before and after with one written rule.

## B10. Where each Part A claim comes from

| Part A claim | Source |
| :- | :- |
| "works most of the time, not every time" | research:37 ˢʳᶜ |
| 131 units; a program refuses two, in part; installed checks only | audit:20, audit:108, audit:113 ˢʳᶜ |
| Two helper kinds get no rules pages; no memory or style; a copy-of-session helper sees the chat | research:68, audit:13-15, mods:177 and the Agent tool description in this session ˢʳᶜ |
| Six direct conflicts and four that pull; may pick one at random | audit:100, research:51 ˢʳᶜ |
| Long-session test: one easy rule | research:117, research:129 ˢʳᶜ |
| Two draft rules are only text | drafts-fail:11 ˢʳᶜ |
| Later findings mostly repeat; chance explains most | drafts-fail:9 ˢʳᶜ |
| About one in six are a kind a program alone is meant to handle: 147 quote and citation findings plus 31 patch findings out of 1,012 first-time, the two kinds the cause table marks as script only, counted from the table | drafts-fail:40, drafts-fail:45, drafts-fail:51 ˢʳᶜ |
| Answers recorded in Part A | B2 rows, speech:210, speech:190, asks:45, speech:209, speech:196 ˢʳᶜ |
| Three message channels; stop and tell | hooks:1067, hooks:1068, hooks:904, guide:114 ˢʳᶜ |
| Untrusted folder and cloud | hooks:4175, hooks:251 ˢʳᶜ |
| No check may stop a helper from starting | hooks:2568 ˢʳᶜ |
| No source measures how often the fixes work | research:131 ˢʳᶜ |
| A program cannot tell whether a case was left out | drafts-fail:13, drafts-fail:84 ˢʳᶜ |

## B11. Assumptions and boundaries

- Not known: which app he runs this in; Pr1 finds out. Nothing here assumes one.
- Always: cite; run the draft script on each version and read every NOT RUN row; a separate agent checks and leaves a receipt.
- Ask first: any settings or rules edit, any deletion, any test, any Opus helper.
- Never: decide a rule change for him; delete a retired rule, archive it; claim a fix works before it is measured.

## B0. Sources, by short name

- hooks = `/Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source/hooks.md`
- guide = `/Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source/hooks-guide.md`
- handoff = `/Users/andre.richardson/Documents/jackson-richards/HANDOFF.md`
- project = `/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md`
- drafts-fail = `/Users/andre.richardson/Documents/jackson-richards/drafts/why-drafts-fail-2026-11-04.md`
- research = `/Users/andre.richardson/Documents/jackson-richards/workspace/research/2026-11-04-why-do-claude-code-agents-keep-breaking-/record.md`
- audit = `/Users/andre.richardson/Documents/jackson-richards/drafts/instruction-load-audit-2026-11-04.md`
- mods = `/Users/andre.richardson/Documents/jackson-richards/workspace/research/2026-11-04-in-this-claude-code-build-2-1-317-bundle/record.md`
- asks = `/Users/andre.richardson/Documents/jackson-richards/drafts/jackson-repeated-asks.md`
- speech = `/Users/andre.richardson/Documents/jackson-richards/drafts/speech-rules-from-record.md`
- spec1 = `/Users/andre.richardson/Documents/jackson-richards/drafts/guard-piece-1-spec.md`
- check3 = `/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-04-guard-piece-1-check3.md`
- script = `/Users/andre.richardson/Documents/jackson-richards/tools/predraft_check.py`
- glean = `/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-04-root-fix-plan-glean.md`
- c76run = `/Users/andre.richardson/Documents/jackson-richards/drafts/root-fix-plan-2026-11-04-data/c76-hollow-pass-run.txt`
- memory = `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory/<name>.md`

The data folder `/Users/andre.richardson/Documents/jackson-richards/drafts/root-fix-plan-2026-11-04-data/` holds raw material for this file only: the toy draft and the script output behind row R09, and the count scripts' output behind B1 and B6.

Reading depth, this session (line counts from wc, ran this session). In full: the version 1 plan (357), the doubt receipt (172), the claims receipt (37), the atlas receipt (14), the glean receipt (22), speech (216), asks (45), handoff (179), project (23), audit (149), research (140), mods (212), drafts-fail (207), spec1 (39), check3 (62), script (674), and six memory notes (no-guesses-ever, fail-closed-means-tell-jackson, team-is-kitt, helpers-sonnet-or-haiku, orchestrate-dont-do-hard-work, and the plans-three-drafts-max note). hooks (4244 lines): read the lifecycle and matcher sections (lines 1-440), input and output through JSON output (718-1227), SessionStart (1232-1336), UserPromptSubmit (1468-1557), PreToolUse (1733-2080), Notification, SubagentStart and SubagentStop (2454-2620), Stop and StopFailure (2732-2870), ConfigChange (2912-2983), PreCompact and PostCompact (3280-3338), security and debug (4155-4244). Not read: the other event sections. guide (1080 lines): read 473-662, 817-836 and 943-1080; the rest by heading list and search. The claims JSON (692 lines): read as a printed list of ids, statuses and remedies; the free text of the 56 supported claims was not read.

# OPEN FOR JACKSON. Questions for Jackson

All of these can be answered in any order. Nothing waits on another. Answer only the ones you want to. Anything unanswered stays as it is today. No answer here carries my pick.

Held until you answer the ones below:
- Which of the four leftover clean-ups, if you say some.
- Which kinds of draft get the judgment tables, if you say some.
- Which folders, if you name a list.
- Which rules go on the short list. I draft it from your own words and show it to you first.

**Confidence level.** Your voice style says to give a confidence level (low, medium or high) and what would change my mind. A note from the fourth of November says no confidence guess and no recommendation unless it is a sourced fact. You also said never to withhold uncertainty. ˢʳᶜ (all three read this session)
- Keep the level. Good: shows how sure an answer is. Bad: a level is itself an estimate, which you have called a guess. Fix: the level appears only next to the source that backs it.
- Drop the level and say in plain words what is not known. Good: no estimate at all. Bad: you lose a quick gauge. Fix: the unknowns sit in one short line you can scan.
Needed before the rule clean-up.

**Bigger helper models.** One note says a helper stronger than Sonnet needs your yes first. Another allows the strongest model for hard checks with no asking step. Your words: "If you need an Opus or anything above that, then you must let me know." ˢʳᶜ (all three read this session)
- A prompt on your screen each time, and nothing starts until you say yes. Good: it matches asking first. Bad: a prompt can sit unseen while you are away. Fix: your desktop notifier fires as well.
- Refused outright, so the assistant must ask you in chat first. Good: no screen prompt needed. Bad: it depends on the assistant asking well. Fix: the refusal text gives the exact sentence to ask.
- Allowed for hard checks only, and you are told when it starts. Good: no waiting. Bad: there is no yes step, which goes against the first note. Fix: the message names the helper and the reason.
Needed before the launch check.

**Lines about the old team and Rubrix.** Your main rules page still names a team lead as the final word on the old team's code, and points nine times to an old Rubrix rules file. Two notes say that team is gone, Rubrix is replaced, and its rules are not to be built on. ˢʳᶜ (read this session)
- Remove those lines from the always-loaded page. Good: the page agrees with your notes. Bad: you lose the old reference. Fix: the lines move to an archive file, nothing is deleted.
- Keep them. Good: nothing changes. Bad: the page keeps disagreeing with your notes. Fix: add a line saying the old rules are history.
- Keep only some, and you name which. Good: you decide line by line. Bad: more work for you. Fix: I list the lines first.
Needed before the rule clean-up.

**Checks that guard the old rules.** Four installed checks belong to Rubrix. One blocks replies that contain two old vocabulary words. One blocks a reply that has a follow-up line with no fix. One only logs the length of a reply. One blocks edits in the old team's repo without a plan. ˢʳᶜ (read this session)
- For each check: remove it. Good: no rule you no longer use. Bad: it is gone if you want it later. Fix: the command is saved in the archive.
- For each check: keep it. Good: nothing changes. Bad: it guards rules you may have dropped. Fix: it is listed in the new rule list as history.
- For each check: leave it until the new rule list exists. Good: you decide with the list in front of you. Bad: the checks stay for now. Fix: a date for the decision.
Needed before the rule clean-up.

**The questions section at the end of every message.** One rule says to end every message with a section called Questions for you, even to say there are none. Other notes say to use the fewest words and no filler. ˢʳᶜ (read this session)
- On every message. Good: you always know where to look. Bad: an empty section is filler. Fix: it holds one short line.
- Only when there is something to ask. Good: no filler. Bad: no sign that nothing was left out. Fix: the final line says nothing is open.
- Never. Good: shortest messages. Bad: questions can get buried. Fix: questions always come first in the message.
Needed before the rule clean-up.

**The word check.** Your project page sends "check" to the teaching skill in one place, and says "check" means an independent audit with a receipt in another. ˢʳᶜ (read this session)
- The audit with a receipt only. Good: one meaning. Bad: the teaching skill no longer runs on that word. Fix: it keeps its other trigger words.
- The teaching skill only. Good: one meaning. Bad: no receipt is made. Fix: you say "audit" when you want one.
- Both, in an order you name. Good: nothing lost. Bad: two actions on one word. Fix: the first action tells you what the second one will do.
Needed before the rule clean-up.

**Where each rule lives.** The same rule often sits in several places. Your main rules page and your project page reach helpers, except two kinds. Your memory notes and your voice style reach none. ˢʳᶜ (read this session)
- One short list on the main rules page; memory notes are history; the voice style holds voice rules only. Good: reaches every project. Bad: the page grows. Fix: a limit on its length that you set.
- One short list on the project page. Good: next to the work. Bad: other projects do not get it. Fix: a pointer from each project.
- A separate list file that a program hands to every helper. Good: reaches the two kinds that get no rules page. Bad: it works only where the checks run. Fix: you are told when they do not.
Needed before the rule clean-up.

**Which folders hold drafts.** The launch check needs to know which files are drafts.
- Every drafts folder in every project. Good: one rule everywhere. Bad: a project with another layout gets wrong refusals. Fix: each refusal says which check failed, and you can exempt a folder.
- Only the drafts folder in this workspace. Good: no surprise elsewhere. Bad: other projects are unchecked. Fix: you add folders later.
- A list you name. Good: exact. Bad: you must keep it up. Fix: a refusal for an unlisted folder tells you.
Needed before the launch check.

**Records and the stop at three rule.** The rule says a plan passes review in three drafts at most. It was written for plans. The ledger is a record. ˢʳᶜ (read this session)
- Plans only. Good: matches how the rule was written. Bad: a record can loop without a stop. Fix: the register shows the count for any file.
- Plans and records. Good: no loop anywhere. Bad: a long record is stopped too. Fix: you can lift the stop for a file.
- You say each time. Good: your call every time. Bad: more asking. Fix: the refusal tells you the count and the file.
Needed before the launch check.

**Judgment tables.** No program can tell whether a case was left out or whether your rules were applied. The plan has a different helper fill two tables before each draft. That adds one helper run per draft.
- Keep it for every draft. Good: covers what a program cannot. Bad: more runs and more cost. Fix: a second agent samples rows instead of reading all.
- Drop it. Good: no extra run. Bad: left-out cases stay with the reviewers. Fix: the reviewers' checklist asks for them.
- Use it only for kinds of draft you name. Good: cost only where it matters. Bad: you must name the kinds. Fix: I list the kinds from past reviews.
Needed before the judgment tables.

**Old leftovers.** The audit found four small stale items: two pointers to files that do not exist, two memory links to nothing, twelve old backup copies of your settings, and your middle name in living memory files. ˢʳᶜ (read this session)
- Include all four in this work. Good: one clean-up. Bad: more edits to your files. Fix: each edit is shown to you first.
- Leave them out. Good: smaller plan. Bad: they stay stale. Fix: they stay listed in the audit.
- Some of them, and you name which. Good: you choose. Bad: more work for you. Fix: I list the four again.
Needed before the rule clean-up.

**Rollout of the checks.** You chose watch-only first for the speech checkers: "the former until i see it cutting the right things". ˢʳᶜ (read this session) Whether the same goes for the launch and review checks is not recorded.
- Refuse from the first day. Good: the rule holds at once. Bad: a wrong refusal costs you time. Fix: every refusal says which check failed.
- Watch-only first: it logs and tells you what it would have refused, and refuses nothing until you say switch. Good: you see what it would cut. Bad: nothing is stopped meanwhile. Fix: the log is shown to you each time.
Needed before the launch check.
