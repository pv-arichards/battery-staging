# Research record
QUESTION: In this Claude Code build (2.1.317 bundled plugin-authoring), at which points in a turn can a mod affect what the agent says to the user, and what exactly can each point do (prompt.compose, prompt.submit, prompt.context, prompt.attachment, $.session.append, turn.start, turn.step, turn.complete, tool.call, classic hooks UserPromptSubmit/Stop, $.model.complete, $.model.fork), for enforcing one person's speech rules?
SUCCESS: For each point: whether it can ensure or only remind, whether it applies to main loop and subagents, what it can see/do, limits; with quotes from the d.ts/reference.md/docs/live tests; counter-sources; red-team.
STARTED: 2026-11-04T16:46:58

## Plan (Thorough mode)

- Decision informed: which hook points Jackson's mod uses to enforce his speech rules (no unneeded sentences, no jargon, no unsourced guesses or opinions, no apologies, no reports of the agent's own mistakes, no questions that depend on another pending answer).
- Subquestions: (1) what each named point can do; (2) ensure or remind; (3) main loop and subagents; (4) time limits and failure behaviour; (5) what the live notes observed; (6) what counters the likely answer.
- Likely answer: only a held `turn.step` can stop a bad reply reaching the screen and transcript; everything else reminds. Strongest rival: a classic Stop hook alone is enough (a blog says it is). Tell-apart check: the live Stop-only run in S6.
- Reading depth: S5 reference.md read in full. S6 and S7 read in full. S1 hooks.md: read UserPromptSubmit, Stop, SubagentStop, MessageDisplay, JSON output sections plus keyword searches; not the whole 286 KB page. S2, S3: keyword searches plus the cited lines, not the whole page. S4 d.ts (874 KB, 23038 lines): NOT read in full. Read: the engine-event doc comments (lines 4093-4660), the types for each named point (prompt.compose, prompt.submit, prompt.context, prompt.attachment, session.append, turn.*, tool.call, model.complete, model.fork, StreamHook, HookBudget, ClassicResult), found by grep. Every other part is unread. Stated limits come only from what was read.
- Stop: when each named point has a verdict or UNKNOWN.

## Source map

- Expected: Jackson's words (none needed: question is about the build), the build's types and reference, Anthropic docs, live notes, counter-sources.
- Found and read: S1 to S7 as above; S8 to S11 counter-sources (secondary: blogs and one GitHub issue).
- Not read: the rest of S4; the other 2000+ lines of S1; plugin-authoring `examples/` folder (exists, unopened); S3 and S2 beyond the cited parts.

## Search log
(query | date | opened | blocked | stopped)

- research.py save of hooks.md, output-styles.md, best-practices.md | 2026-11-04 | S1, S2, S3 | none | no
- research.py file of d.ts, reference.md, two drafts | 2026-11-04 | S4, S5, S6, S7 | none | no
- web search: "Claude Code Stop hook cannot enforce response style rewrite message already shown to user, hook fails open limitation" | 2026-11-04 | S8, S9, S10, S11 (saved from the result addresses; the search itself returns titles only) | none | no
- Skill tool call for jx-logic-red-teaming-ideas | 2026-11-04 | FAILED: "Unknown skill: jx-logic-red-teaming-ideas". The file exists at battery-harness/.claude/skills/jx-logic-red-teaming-ideas/SKILL.md and was read; its steps were followed by hand through the devils-advocate tools. The proof-of-use mark "Skill; input has jx-logic-red-teaming-ideas" is therefore MISSING. | blocked | no
- Checker `armoury-reviewer` (thorough.md): not run; no such helper in the agent list and no yes from Jackson to start one. Thorough ran in the main agent.

## Quotes

Q1 S4 line 4265 "Rewrite with `next({ ...e, text })` (the user message on screen follows)"
Q2 S4 line 4269 "@remarks So a guard that fails lets the prompt through, unless given"
Q3 S4 line 9676 "What the model reads beside the prompt and the user never sees, each"
Q4 S4 line 4362 "Append (as `session`), replace, reorder or drop; a list"
Q5 S5 "A `prompt.compose` answer that changes is not sent while the thread's recorded prompt stands."
Q6 S5 "A mod does not change what the model was already sent in a thread: the system prompt, the tools and their descriptions, the earlier messages."
Q7 S5 "a changed section over the main thread's (a subagent keeps the prompt it started with)"
Q8 S5 "A lasting change to a section or a description waits for a new thread, or for a compaction, where the prefix starts over."
Q9 S4 line 4346 "Fires once per conversation, when the engine computes the context blocks"
Q10 S4 line 4370 "`next(e)` resolves to `{ text }`; `{ text: null }` leaves it out. The"
Q11 S4 line 3816 "The loop whose request carries the attachment: a subagent's id, the"
Q12 S5 "it REALLY appends: a user-role row the person does not see as typed"
Q13 S5 "The row is in the list at once and in a running turn's requests from the loop's next top."
Q14 S5 "New context goes in a new row at the end: `$.session.append` with `type: "user"`, since the model never reads a notice."
Q15 S5 "in the main conversation and in every subagent's alike (the event's `agentId` names the subagent's loop)"
Q16 S5 "each block of the model's response"
Q17 S4 line 4630 "Observe: a different return changes nothing. For the main loop alone,"
Q18 S4 line 4637 "or a subagent's (`e.agentId`); `next(e)` resolves to the whole response."
Q19 S4 line 4640 "the message count are pinned. An answer without `next` sends no request."
Q20 S4 line 13185 "`process.spawn` a child), so a hook that calls it twice makes two. Not"
Q21 S4 line 14726 "The text the person watches stream and the text the transcript records"
Q22 S4 line 14728 "rewrites them rewrites both, one that drops them all drops the block."
Q23 S4 line 14540 "unread. What leaves the outermost hook is what is shown and recorded."
Q24 S4 line 14757 "A block whose `tool` chunk never comes out of the chain is no tool call:"
Q25 S4 line 14604 "a hook spawned through `$.agent.spawn` steps past that hook, as its tool"
Q26 S4 line 4648 "Return `{ text }` with a different text to show it beneath the answer (a"
Q27 S4 line 4649 "synopsis, a TL;DR line); the transcript's record is never rewritten. A"
Q28 S4 line 4652 "@remarks Every hook hears an agent's end (`e.agentId`), the spawner's"
Q29 S4 line 13770 "Refuses the call: the model receives the text as an error result."
Q30 S4 line 13795 "What the model reads after the tool's result and the user never"
Q31 S4 line 13718 "is a string and a rewrite is checked against Bash's schema. The `e` of"
Q32 S4 line 2706 "Runs one tool-less completion over the session's OWN transcript as the"
Q33 S4 line 2709 "The main thread's last request again (its model, system prompt, tools,"
Q34 S4 line 2682 "No tools, no history, no system prompt beyond the CLI's identity block"
Q35 S4 line 6400 "An alias (`haiku`) or a full model id; resolved and allowlist-checked like"
Q36 S4 line 6448 "How long the whole call may take, in milliseconds, before it resolves"
Q37 S4 line 6451 "A `$` call's time never counts against the calling hook's budget, so this"
Q38 S4 line 6567 "What `$.model.fork` takes."
Q39 S4 line 6594 "Nothing to fork, so no request was made: the session holds no"
Q40 S4 line 2718 "when the turn whose hook forked was interrupted)"
Q41 S4 line 4111 "@remarks So a guard fails open unless its registration carries a `.catch`"
Q42 S4 line 5323 "readonly ms: 10_000;"
Q43 S4 line 5319 "A streaming hook's (an async generator) counts only while its own code"
Q44 S4 line 1314 "`decision: "block"` with this text as `reason` (a command hook's exit"
Q45 S4 line 1319 "`continue: false`: the session stops after this event."
Q46 S4 line 1327 "`hookSpecificOutput.additionalContext`, one entry per hook: text handed"
Q47 S4 line 8798 "`skills`: the Skill tool has commands to list. `send-user-message`: the"
Q48 S4 line 18021 "/** The message for the user. Supports markdown formatting. */"
Q49 S1 "The report is that call's `message` input, which a `PreToolUse` or `PostToolUse` hook matched on `SubagentHandback` receives as `tool_input.message`."
Q50 S1 "Runs when the main Claude Code agent has finished responding. Does not run if"
Q51 S1 "Claude Code applies an 8-consecutive-continuation cap: after stop hooks have continued the turn eight times in a row, Claude Code overrides the next block and ends the turn."
Q52 S1 "Returning `decision: "block"` with a `reason` keeps the subagent running and delivers `reason` to the subagent as its next instruction."
Q53 S1 "Neither channel produces a visible transcript entry."
Q54 S1 "The prompt still reaches Claude without that context."
Q55 S1 "MessageDisplay is display-only: the replacement text changes only what is rendered on screen."
Q56 S1 "If `false`, Claude stops processing entirely after the hook runs."
Q57 S2 "> An output style gives Claude instructions to follow. It doesn't guarantee that something always happens or never happens. Some needs fit a different feature:"
Q58 S2 "so styles don't change how they respond."
Q59 S3 "there's no *guarantee* that it'll follow your instructions."
Q60 S3 "A `prompt` or `agent` hook asks *another model* to decide, so it isn't deterministic either."
Q61 S6 "In this install, a built-in plugin skips a user-tier mod's `classic.Stop` module hook. It does not run."
Q62 S6 "The totals are identical, so the second request carried no new row."
Q63 S6 "| Stop only | No hold. `R/stop-cmd/settings-only.json`. | LEAKS."
Q64 S6 "The visible output is the rewrite. No notice, no extra turn."
Q65 S6 "The model ignored the reasons in all three runs"
Q66 S6 "Untested (ⁱⁿᶠ): rewrites that need tools, subagent replies (`e.agentId` is skipped in all probes), interactive (non `-p`) sessions"
Q67 S6 "Pair, silent | `turn.step` hold yields only a stop chunk. A flag file tells the Stop hook to block. | PASS, but costs an extra model call."
Q68 S7 "Output text: only `[voice-spike] BLOCKED: checker crashed; reply withheld.` (`crash.jsonl`)."
Q69 S7 "| Haiku | 4 of 5 | 19 of 25 |"
Q70 S7 "| Sonnet | 3 of 5 | 2 of 25 |"
Q71 S7 "5 positive cases is too few for a reliable rate."
Q72 S7 "The crash is a plain throw. A timeout ("overran") wasn't tested."
Q73 S9 "They run after the response is generated, before the user sees it, and can force a revision."
Q74 S9 "The user sees only the final, corrected response — the hook intervention is invisible."
Q75 S11 "the turn now ends with a warning after 8 consecutive blocks (override via CLAUDE_CODE_STOP_HOOK_BLOCK_CAP)"
Q76 S10 "run for subagent (Agent tool) tool calls but the exit code is ignored"
Q77 S10 "Closing for now — inactive for too long."
Q78 S5 "a hook that fails mid-stream is left where it stood"
Q79 S5 "Two submissions take no rewrite of `text`: one that runs a slash command"
Q80 S5 "Delivered into a running turn, a hidden prompt takes the rewrite like any other"
Q81 S5 "what runs above a mod there can skip or change any of its hooks"
Q82 S1 "`UserPromptSubmit` hooks don't fire only on prompts you type."
Q83 S6 "The "Sorry" reply was shown and saved (transcript line 46) before the rewrite (line 59)."
Q84 S4 line 14538 "Text, thinking, a tool call's start and arguments, and the stop are"
Q85 S4 line 14740 "A piece of the model's thinking as it arrives, in block `index`: what"
Q86 S4 line 14505 "In a subagent's run, the prompt the run begins with: the Agent call's"
Q87 S6 "Request 2 total input: 2 + 79310 cache read + 0 cache creation = 79312."

## Claims

C1 FACT [Q5, Q6, Q8]: `prompt.compose` can append, replace, reorder or drop system-prompt sections, but a changed answer is not sent mid-thread while the thread's recorded prompt stands; a lasting change waits for a new thread or a compaction.
C2 FACT [Q4]: `prompt.compose` answers with the whole section list, in which a hook can append, replace, reorder or drop sections.
C3 INFERENCE [Q7, Q5]: Verdict for `prompt.compose`: reminds only (the model reads the text; nothing checks the reply). On subagents: the `prompt.compose` input in the build lists model, tools, surfaces, outputStyle and traits but no agent id, and the reference says only that a subagent keeps the prompt it started with; whether a plain subagent's own system prompt raises `prompt.compose` is not stated in anything read.
C4 UNKNOWN []: Whether `prompt.compose` is raised for an ordinary subagent's own system prompt. Tried: grep of d.ts for "subagent" near the compose and context events (no statement), reference.md read in full (no statement). Fix: run a probe mod that logs each `prompt.compose` call during one Agent spawn.
C5 FACT [Q1, Q3, Q80]: `prompt.submit` can rewrite the user's message (the message on screen follows), attach context the model reads and the user never sees, or drop the prompt; a hidden prompt delivered into a running turn takes a rewrite too.
C6 FACT [Q79]: `prompt.submit` takes no rewrite of `text` for a submission that runs a slash command.
C7 FACT [Q2, Q41]: A `prompt.submit` hook that throws, overruns or answers a wrong shape is skipped and the prompt goes through, unless the registration has a `.catch` that refuses.
C8 INFERENCE [Q1, Q3, Q80, Q86]: Verdict for `prompt.submit`: reminds only (it changes input to the model, not the reply). Main loop only in practice: it is raised for submitted or delivered prompts of the session; a subagent's opening prompt reaches `turn.start` and `agent.spawn` instead (the turn.start text in a subagent run is the Agent call's prompt).
C9 FACT [Q9]: `prompt.context` fires once per conversation for the blocks the first user message carries.
C10 INFERENCE [Q9]: Verdict for `prompt.context`: reminds only, first message only, so a late-in-thread drift is not reached by it; the reference says new context for a running thread goes in a new row instead.
C11 FACT [Q10, Q11]: `prompt.attachment` rewrites the text of a message the engine injects on its own (a reminder, a mode note) or drops it with `{ text: null }`, and its input carries the agent id of the loop whose request carries it.
C12 INFERENCE [Q10, Q11]: Verdict for `prompt.attachment`: reminds only; it can change or silence the engine's own reminders and covers subagent loops (agentId present), but it cannot add a new message of its own.
C13 FACT [Q12, Q13, Q15]: `$.session.append` really appends a user-role row the model reads (or a notice the model never reads) to the main conversation or a running subagent's, and the row reaches requests from the loop's next top.
C14 FACT [Q14]: The reference tells a mod to put new context in a new row at the end of the thread with `type: "user"`, since the model never reads a notice.
C15 FACT [Q62, Q87]: In the live Route A probe the second `next(e)` in the same step carried no new row (input totals 79312 on request 2, the same as request 1 per the notes), so an append inside a step does not reach the second request in that step.
C16 INFERENCE [Q12, Q13, Q62]: Verdict for `$.session.append`: reminds only, and only from the next request top; it cannot change a reply already in flight.
C17 UNKNOWN []: Whether the `session.append` HOOK (as against the `$.session.append` call), which sees each block of the model's response as a row and may rewrite its text, changes what the user has already seen on screen. Tried: reference.md lines on session.append (it says the stored row, the transcript file and the next request all follow the chain's answer; it does not say the screen). Fix: probe mod on `session.append` with door `response` that rewrites a word, then read the screen and the transcript.
C18 FACT [Q16, Q15]: The `session.append` hook sees every row the engine appends, including each block of the model's response, in the main conversation and every subagent's.
C19 FACT [Q17]: `turn.start` is observe-only: a different return changes nothing; it fires for the main loop and for a subagent's run, with the agent id on subagent runs.
C20 INFERENCE [Q17]: Verdict for `turn.start`: cannot affect speech (it can only record state, for example the turn id or which agent).
C21 FACT [Q18, Q19]: `turn.step` fires before each model request of a turn, main or subagent, and `next(e)` is the whole response; an answer without `next` sends no request; the message count is pinned.
C22 FACT [Q21, Q22]: The text a person watches stream and the text the transcript records are both the concatenation of the text chunks, so rewriting them rewrites both, and dropping all of a block's chunks drops the block.
C23 FACT [Q23, Q24]: What leaves the outermost `turn.step` hook is what is shown and recorded, and a block whose tool chunk never comes out of the chain is no tool call (the engine records none and runs none).
C24 FACT [Q20]: Calling `next` twice in a `turn.step` hook opens two model requests (each call opens a fresh stream).
C25 FACT [Q62, Q13]: In the live probe the second request carried the same messages as the first, so a second `next(e)` re-asks the same thing; new reasons do not reach it via an append in the same step.
C26 FACT [Q25]: A subagent that a hook spawned through `$.agent.spawn` steps past that hook (and its tool calls do too); every other hook sees the subagent's steps.
C27 FACT [Q64, Q83]: Live (S6): a `turn.step` hold that rewrote through `$.model.fork` or `$.model.complete` gave one visible reply with no notice, and the bad draft was not in the transcript; the Stop-only variant showed and saved the bad draft before the rewrite.
C28 FACT [Q68, Q72]: Live (S7): a checker that crashed while holding a reply produced only the block notice, no leak, in one run, one prompt, background-session mode; a timeout was not tested.
C29 FACT [Q41, Q78, Q42, Q43]: A hook that throws, answers a wrong shape or outlasts its budget is skipped (fails open) unless it has a `.catch`; a streaming hook is left where it stood on a mid-stream failure; the budget is 10,000 ms of the hook's own code, not counting waits at a yield or on `next`.
C30 FACT [Q84, Q85]: Thinking chunks are part of what a `turn.step` stream carries, and the thinking chunk type is documented as what the person sees of the thinking live.
C31 INFERENCE [Q84, Q85, Q22, Q23]: A hold that only rewrites text chunks and passes thinking chunks through would show the model's thinking to the person unchecked; thinking is not covered by a text rule check unless the hook holds or drops it too. Fix: decide in the hook whether thinking chunks are held, dropped or passed.
C32 INFERENCE [Q18, Q19, Q22, Q23, Q25, Q27]: Verdict for `turn.step`: the only point in the list where a bad reply can be stopped before it is shown and recorded (hold, rewrite, drop, or answer with its own text). It ENSURES only for text it holds and judges, only while the hook runs and does not fail open, and only as well as the check that decides whether text breaks a rule. Main loop and subagents (agent id present), except the hook whose own `$.agent.spawn` made the subagent.
C33 FACT [Q26, Q27]: `turn.complete` can return `{ text }` shown beneath the answer; the transcript's record is never rewritten.
C34 FACT [Q28]: Every hook hears a subagent's turn end (agent id present), the spawner's too.
C35 INFERENCE [Q26, Q27]: Verdict for `turn.complete`: cannot change, retract or retry the answer; it can only add a visible line beneath it, after the answer has been shown.
C36 FACT [Q29, Q30, Q31]: `tool.call` can refuse a call (the model gets the text as an error result), answer in place of the tool, rewrite the tool's input (checked against the tool's schema), and add notes the model reads after the result and the user never sees.
C37 FACT [Q47, Q48, Q49]: In this build a session can speak to the person through a message tool (`SendUserMessage`, input field `message`), and a subagent can deliver its report as the `message` input of a `SubagentHandback` call.
C38 INFERENCE [Q31, Q47, Q48, Q49]: Verdict for `tool.call`: cannot touch ordinary reply text, because that is not a tool call. It can enforce on speech only where speech travels as a tool input (`SendUserMessage`, `SubagentHandback`), by rewriting or refusing that input; that reading is not confirmed by a probe. Subagent tool calls carry the agent id.
C39 FACT [Q65]: Live (S6): a made-up tool call whose result carried the reasons was ignored by the model in 3 of 3 runs, so a tool result is a weak way to remind.
C40 FACT [Q82, Q53, Q54]: `UserPromptSubmit` runs on typed prompts and also on scheduled-task firings, background subagent reports and messages from other sessions; its `additionalContext` makes no visible transcript entry; on a timeout the prompt still reaches Claude without that context.
C41 FACT [Q46, Q44]: In the build's classic-hook result type, `additionalContext` is "text handed to the model with the event" and `block` is the event's block, veto or re-prompt.
C42 INFERENCE [Q53, Q54, Q82]: Verdict for `UserPromptSubmit` additionalContext: reminds only, and quietly (nothing in the transcript shows it was sent); fails open on timeout.
C43 FACT [Q50, Q51, Q52]: Stop runs when the main agent has finished responding, with a cap of 8 consecutive continuations after which the turn ends; SubagentStop is the event for subagents, and its block keeps the subagent running with the reason as its next instruction.
C44 FACT [Q56, Q45]: `continue: false` stops the session after the event; it is a stop, not a rewrite.
C45 FACT [Q63, Q83]: Live (S6): a Stop-only block showed and saved the bad reply, then the rewrite followed.
C46 FACT [Q61]: Live (S6): on this install a built-in plugin skipped a user-tier mod's `classic.Stop` module hook; a Stop hook given as a settings command hook ran.
C47 FACT [Q67]: Live (S6): a Stop hook paired with a silent `turn.step` hold passed, at the cost of an extra model call.
C48 INFERENCE [Q50, Q51, Q52, Q63, Q61]: Verdict for classic Stop: forces a second attempt after the first reply is already out, so it does not ensure; it cannot guarantee the second attempt is clean; 8-block cap overrides it; main loop only (SubagentStop is a separate hook with its own block).
C49 FACT [Q55]: The classic `MessageDisplay` hook replaces text on screen only; the transcript and what the model sees keep the original. (Not in the list asked; found while reading.)
C50 FACT [Q32, Q34, Q35, Q36, Q37]: `$.model.complete` is one completion with no history and no tools; the caller picks the model (alias or id), may set effort, token cap and `timeoutMs` (default none), and the call's time does not count against the calling hook's 10 s budget.
C51 INFERENCE [Q32, Q34]: `$.model.complete` sees only the `prompt` and `system` the hook passes, nothing of the session; it changes no speech by itself, it is a tool for a checker or rewriter inside a hook.
C52 FACT [Q32, Q33, Q38]: `$.model.fork` answers over the session's own transcript as the main thread last sent it, same model and system prompt, tool-less; its request takes only `prompt` (the type read lists no model, effort or time-limit field).
C53 FACT [Q39, Q40]: `$.model.fork` returns `nothing-to-fork` when no snapshot exists (before the first turn ends, after a /clear), and `aborted` when the turn whose hook forked was interrupted.
C54 INFERENCE [Q33, Q38, Q64]: In a hook the fork cannot see the draft being held (it is not in the transcript the fork reads; the live probe put the draft in the prompt), cannot be given a different model, and has no stated time limit. In a subagent's `turn.step` hook it reads the MAIN thread's transcript (inferred from "the main thread's last request"; not probed).
C55 FACT [Q69, Q70, Q71]: A model judging "decided for you" on 30 real replies: Haiku caught 4 of 5 with 19 of 25 false alarms; Sonnet caught 3 of 5 with 2 of 25; 5 positives is too few for a reliable rate.
C56 FACT [Q59, Q60, Q57]: Anthropic's docs say instructions (prompt, CLAUDE.md, a skill, an output style) have no guarantee of being followed, and a hook that asks another model to decide is not deterministic either.
C57 FACT [Q58]: Output styles do not change how other subagents respond (they run their own system prompt); styles apply to the main conversation and to a fork.
C58 FACT [Q66]: The live notes say rewrites that need tools, subagent replies, and interactive (non `-p`) sessions were untested.
C59 FACT [Q73, Q74, Q63, Q83]: A blog (S9) says a Stop-hook block happens before the user sees output and the intervention is invisible; the live Stop-only run in this install showed and saved the bad reply first. The two conflict; the live run was `claude -p` stream output, interactive was not tested.
C60 FACT [Q51, Q75]: The 8-consecutive-block cap is also described in the 2.1.147 release note quoted by a third-party write-up (S11).
C61 FACT [Q76, Q77]: A GitHub issue (opened 2026-03-29, S10) reports a PreToolUse command hook's exit code 2 ignored for subagent tool calls on WSL; it was closed as stale ("inactive") on 2026-05-25, not fixed or refuted. It is about a settings command hook and an older build, so it does not show the same for function hooks here.
C62 INFERENCE [Q76, Q25, Q81]: The counter-sources weaken "applies to subagents" for blocking hooks: the build's own docs say `turn.step` and `tool.call` carry the agent id and run for subagents, but a hook order or an older bug can skip them, so subagent coverage needs a probe before it is relied on. Fix: probe one `turn.step` hold and one `tool.call` deny inside an Agent spawn on this build.
C63 INFERENCE [Q41, Q81, Q61]: Fail-open and bypass: every guard in this table fails open unless it has a `.catch` that refuses, and a plugin above a mod (as on this install) can skip a hook; so "ensures" is conditional on the hook running, which a session's debug log line can confirm.
C67 INFERENCE [Q69, Q70, Q71, Q60]: The red-team result that stands after checking: no point in the list ensures a semantic speech rule by itself; the strongest (a `turn.step` hold) is bounded by the checker's error, by unheld channels, and by untested subagent coverage.
C64 NEEDS_JACKSON []: What a bad reply should do when the hold cannot run or the checker cannot judge: show a block notice (seen in the live notes), show nothing, or let the text through. Hand to jx-query.
C65 NEEDS_JACKSON []: Whether speech through `SendUserMessage` and a subagent's `SubagentHandback` report is in scope for his rules, and whether subagent replies are in scope at all.
C66 NEEDS_JACKSON []: How much checker error is acceptable for the semantic rules (jargon, unneeded sentences, unsourced opinion, questions that depend on another pending answer), and whether a visible block notice or a second model call per reply is acceptable.

## Red-team (step 8)

The `jx-logic-red-teaming-ideas` skill file exists and was read; the Skill tool refused its name (see Search log), so it was followed by hand through the devils-advocate server (session 93c2b132-4287-4c38-b5d7-6009b465365b: perspectives skeptic, auditor, contrarian; assumption challenge; results below).

Dispatch: devils-advocate server, session 93c2b132-4287-4c38-b5d7-6009b465365b, perspectives skeptic, auditor, contrarian, plus challenge_assumptions, then synthesize_challenges. Premortem and attack tree were not run (the synthesis says "2 analysis methods of 4 run"). Findings are model output (data, not sources).

Accepted into the claims above:
- The word "ensures" only holds for what the checker catches: Sonnet missed 2 of 5 and falsely flagged 2 of 25; Haiku falsely flagged 19 of 25 (C55, C32, C66).
- Subagent coverage is untested (C58, C62) and the notes' own probes skipped it.
- Channels the hold does not cover: thinking chunks (C31) and speech sent as a tool input (C37, C38).
- Every guard fails open without a `.catch` (C29, C63).

Rejected, with the reason:
- "Subagents skip turn.step" and "subagent replies are tool outputs, not turn.step": the build's own text says `turn.step` runs for a subagent with its agent id (Q18, Q25); only the hook that spawned the subagent is skipped. Kept as UNKNOWN-until-probed in C62, not as fact.
- "fork may leak via its tool access": the fork denies every tool (Q32 text in the build).
- "Jackson is solving the wrong problem" and "audit logging for SOC2": these argue against the goal, not the question; the goal is Jackson's.
- The "40% / 76%" figures are loose readings of S7: the true counts are in Q69 and Q70.

## Counter-sources (step 8b)

- Aimed at the opposite of "turn.step ensures; the rest remind": S9 says a Stop hook alone is a hard constraint with an invisible intervention. The live run (S6, C45) contradicts it in this install; C59 keeps both.
- Aimed at "a model checker can ensure": S3 (C56) and S7 (C55) say a model judge is not deterministic and measured error. This weakens "ensures" to "ensures for what the checker catches".
- Aimed at "subagents are covered": S10 and S8 (C61, C62) report blocks ignored in subagents for another hook type. Weakens C26 only until probed.
- No counter-source found that says `turn.step` can leak a held reply other than by hook failure or an unheld channel (thinking, tool inputs); no example close to Jackson's own setup (a personal voice-rules mod on 2.1.317) was found beyond S6 and S7, which are his own notes.
