# Research record
QUESTION: Why do Claude Code agents keep breaking standing instructions (mid-session, between sessions/helpers, repeated across drafts) even when rules are in CLAUDE.md, memory, output styles; what do primary sources say makes rule-following reliable?
SUCCESS: Per-finding: which of (a) mid-session ignored, (b) lost between sessions/helpers, (c) repeated review findings across drafts it explains, plus the fix each primary source supports; Anthropic docs saved as .md, papers saved from arXiv; counter-source included
STARTED: 2026-11-04T20:26:11

## Summary in plain words (read this first)

- Anthropic says it outright: CLAUDE.md, auto-memory and output styles are text the model reads and weighs. Nothing makes the model obey. A line "works most of the time, not every time". This is the root answer to all three of your symptoms. (C1, C2, C3)
- Mid-session (a): the docs say a long file can bury a line, and that adding IMPORTANT does not help. Older-model papers show models follow fewer rules as the rule count rises and drift over long chats. BUT the only study run on Claude Code itself (1,650 sessions, one trivial rule) found file length, position and contradictions made no detectable difference; what mattered was how far into the session the agent was (compliance fell about 5.6 percent in odds per generated function). So "shorten the file" is Anthropic's advice but is NOT backed by the one direct Claude Code test. (C4 to C8, C17, C18)
- Between sessions and helpers (b): every session and every helper starts with a blank window. Helpers get CLAUDE.md files (except the built-in Explore and Plan helpers) but NOT your auto-memory, NOT your output style, NOT your conversation, NOT skills you already loaded. Anything said only in chat, or only in a helper-less place, is gone. Auto-memory only loads its first 200 lines or 25KB. (C9 to C14)
- Repeated review findings (c): no source tests this exact thing. What the sources do say: a reviewer told to find problems "will always find something"; a model fixing its own work with no outside check does not reliably improve and can get worse; a fresh reviewer helps because it has not seen your reasoning. The link to your repeated-findings problem is my inference, not a quoted fact. (C15, C16, C19, C20, C21)
- What the sources say fixes it: (1) anything with zero exceptions goes in a hook or deny rule, which the program runs itself; (2) keep CLAUDE.md short, specific, non-contradictory; (3) restate needed rules in the prompt you hand to a helper; (4) put rules that must survive compaction in the project-root CLAUDE.md or a compaction-time hook; (5) give the agent an outside check (tests, Stop hook, fresh reviewer with a scoped brief). (C22 to C26)
- Limits: most papers used older non-Claude models and tasks unlike rule-following. The Claude Code study used a trivial one-line annotation rule. No source tells which cause hits Jackson's setup or measures the fixes there. A Stop hook can read the final answer text and block it, but judging prose style needs a model, and the docs say model hooks are not deterministic. Hooks also cost upkeep. (C18, C23, C29, C30, C31, C32)

## Plan (Thorough)
- Decision informed: how Jackson restructures where rules live. No recommendation is made here beyond what sources state.
- Subquestions: SQ1 how CLAUDE.md/memory/output style are delivered and what the docs say about reliability; SQ2 what helpers inherit; SQ3 what survives compaction/new session; SQ4 hooks vs advisory; SQ5 skills loading; SQ6 papers on rule count, position, drift, self-correction; SQ7 counter-sources; SQ8 repeated review findings.
- Rival answer: "the rules are fine; the model degrades with session length, not file length" (tested by S20).
- Cost cap: about 40 tool calls. Stop on a dry round.
- Thorough mode ran in the main agent: no jx-researcher helper was approved, no armoury-reviewer was run (not available to this run; the caller should have the record independently checked).

## Search log
(one line per search: query | date | opened | blocked | stopped)
- Claude Code docs best-practices, memory, hooks-guide, skills, sub-agents, output-styles (.md addresses) | 2026-11-04 | S1, S2, S3, S4, S5, S6 | none | no
- Anthropic prompting best practices (claude-prompting-best-practices.md) and long-context-tips.md | 2026-11-04 | S7 (S8 is the same page: long-context-tips redirected to it, byte-identical) | none | no
- context-window.md (what survives compaction) | 2026-11-04 | S15 | none | no
- Anthropic engineering post effective-context-engineering-for-ai-agents | 2026-11-04 | S16 | none | no
- arXiv API id 2310.01798, title "How Many Instructions Can LLMs Follow at Once", "Lost in the Middle" | 2026-11-04 | S9, S10, S14 (identify papers); abstract pages S11, S12, S13 | none | no
- Web search "Claude Code CLAUDE.md long file instructions still followed adherence does not degrade" (counter-source search) | 2026-11-04 | lead only; led to arXiv 2605.10039 saved as S20 | none | no
- arXiv abstract pages for instruction drift 2402.10962, multi-turn 2505.06120, Self-Refine 2303.17651 | 2026-11-04 | S17, S18, S19 | none | no
- Only abstract pages of the papers were read (not full text). Numbers below are from abstracts only. Full PDFs not opened.

## Quotes

Q1 S1 "but there's no *guarantee* that it'll follow your instructions. It can still decide not to do things, or do other things."
Q2 S1 "If something has to happen every time, make it a hook, a deny rule, or a managed setting. `CLAUDE.md` is for guidelines, and Claude is allowed to decide a guideline doesn't apply."
Q3 S1 "A line like `Always typecheck before you finish` in this file works most of the time, not every time."
Q4 S1 "If you keep adding emphasis to a `CLAUDE.md` line and Claude still misses it, that's a sign the line belongs in a hook."
Q5 S1 "Either the file has grown long enough that the line gets lost, or the line is a rule that can't have exceptions"
Q6 S1 "Older models sometimes needed the emphasis. Current ones follow a plainly worded line, and piling on emphasis mostly makes Claude over-apply the rule."
Q7 S1 "If the line is getting lost in a long file, the file needs to be shorter."
Q8 S1 "It's still a model reading the transcript, and the sentence can get lost when the conversation compacts, so anything that matters belongs in a deny rule."
Q9 S1 "A reviewer that's asked to find problems will always find *something*. If you fix every finding, you end up with extra abstraction layers and tests for cases that can't happen."
Q10 S1 "A fresh reviewer does help, because it hasn't seen your reasoning, which is a different thing from delegating."
Q11 S1 "A `prompt` or `agent` hook asks *another model* to decide, so it isn't deterministic either."
Q12 S1 "Anything you've had to correct twice already"
Q13 S1 "a hook is for a rule with *zero* exceptions, and `Prefer named exports` has plenty, so that one stays in `CLAUDE.md`."
Q14 S1 "Handing the same task to a subagent doesn't make the answer any better."
Q15 S2 "Both are loaded at the start of every conversation. Claude treats them as context, not enforced configuration."
Q16 S2 "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."
Q17 S2 "if two instructions contradict each other, Claude may pick one arbitrarily."
Q18 S2 "CLAUDE.md content is delivered as a user message after the system prompt, not as part of the system prompt itself."
Q19 S2 "Each Claude Code session begins with a fresh context window."
Q20 S2 "The main conversation's auto memory isn't loaded into"
Q21 S2 "The first 200 lines of `MEMORY.md`, or the first 25KB, whichever comes first, are loaded at the start of every conversation. Content beyond that threshold is not loaded at session start."
Q22 S2 "If an instruction disappeared after compaction, it was given only in conversation, lives in a nested CLAUDE.md that hasn't reloaded yet, or is a path-scoped rule that hasn't matched a file since."
Q23 S2 "Hooks execute as shell commands at fixed lifecycle events and apply regardless of what Claude decides to do."
Q24 S2 "The more specific and concise your instructions, the more consistently Claude follows them."
Q25 S3 "which gives you deterministic control: certain actions always happen rather than relying on the LLM to choose to run them."
Q26 S3 "This can lose important details. Use a `SessionStart` hook with a `compact` matcher to re-inject critical context after every compaction."
Q27 S3 "Depending on the event, Claude receives it as feedback so it can adjust"
Q28 S4 "Claude Code does not re-read the skill file on later turns, so write guidance that should apply throughout a task as standing instructions rather than one-time steps."
Q29 S4 "In a regular session, skill descriptions are loaded into context so Claude knows what's available, but full skill content only loads when invoked."
Q30 S4 "but if you have many skills, Claude Code drops some descriptions to fit the listing's character budget, which removes the keywords Claude needs to match your request."
Q31 S15 "Path-scoped rules and nested CLAUDE.md files load into message history when Claude reads, writes, or edits their trigger file, so compaction summarizes them away with everything else."
Q32 S15 "Truncation keeps the start of the file, so put the most important instructions near the top of `SKILL.md`."
Q33 S5 "Each subagent starts with a fresh, isolated context window. It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read."
Q34 S5 "Explore and Plan start without your CLAUDE.md files and the git status snapshot to keep research fast and inexpensive."
Q35 S5 "load both, unless you set"
Q36 S5 "The main conversation still has your full CLAUDE.md when it reads these subagents' results, so most rules don't need to reach the subagent itself."
Q37 S5 "restate it in the prompt you give Claude when delegating."
Q38 S5 "The full skill content is injected, not only the description."
Q39 S6 "An output style gives Claude instructions to follow. It doesn't guarantee that something always happens or never happens."
Q40 S6 "so styles don't change how they respond."
Q41 S6 "It's an instruction Claude follows, so nothing enforces it."
Q42 S7 "Each step is a separate API call so you can log, evaluate, or branch at any point."
Q43 S7 "When a context window is cleared, consider starting with a brand new context window rather than using compaction."
Q44 S7 "The fix is to soften any aggressive language."
Q45 S16 "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
Q46 S11 "even the best frontier models only achieve 68% accuracy at the max density of 500 instructions."
Q47 S11 "Our analysis reveals model size and reasoning capability to correlate with 3 distinct performance degradation patterns, bias towards earlier instructions, and distinct categories of instruction-following errors."
Q48 S12 "performance is often highest when relevant information occurs at the beginning or end of the input context, and significantly degrades when models must access relevant information in the middle of long contexts, even for explicitly long-context models."
Q49 S13 "LLMs struggle to self-correct their responses without external feedback, and at times, their performance even degrades after self-correction."
Q50 S17 "we reveal a significant instruction drift within eight rounds of conversations."
Q51 S18 "all the top open- and closed-weight LLMs we test exhibit significantly lower performance in multi-turn conversations than single-turn, with an average drop of 39% across six generation tasks."
Q52 S18 "when LLMs take a wrong turn in a conversation, they get lost and do not recover"
Q53 S19 "improving by ~20% absolute on average in task performance."
Q54 S20 "None of the four structural variables or three two-way interactions produces a detectable contrast after multiple-testing correction."
Q55 S20 "each additional function the agent generates is associated with approximately 5.6% lower odds of compliance per step"
Q56 S20 "measuring compliance with a trivial target annotation across 1,650 Claude Code CLI sessions"
Q57 S20 "position and architecture nulls are failures to reject without Bayes-factor support."
Q58 S3 "For decisions that require judgment rather than deterministic rules, use `type: "prompt"` hooks. Instead of running a shell command, Claude Code sends your prompt and the hook's input data to a Claude model to make the decision."

Q59 S21 "The `last_assistant_message` field contains the text content of Claude's final response, so hooks can access it without parsing the transcript file."
Q60 S1 "Exit code 2 is what blocks the stop."
Q61 S1 "Every hook and deny rule will occasionally fire when it shouldn't, and someone has to maintain each one."

## Claims

C1 FACT [Q1, Q15, Q18]: Anthropic's docs state CLAUDE.md and auto memory are context the model reads, not enforced configuration, and that there is no guarantee the model follows them. (explains a, b, c at root: the rules are advisory.)
C2 FACT [Q3, Q2]: Anthropic says a CLAUDE.md line like "always typecheck" works most of the time, not every time, and that CLAUDE.md holds guidelines Claude may decide do not apply. (a)
C3 FACT [Q39, Q41]: Anthropic says an output style is an instruction Claude follows, nothing enforces it, and it does not guarantee something always or never happens. (a)
C4 FACT [Q5, Q7]: Anthropic's best-practices page gives two causes for a CLAUDE.md line being ignored: the file grew long enough that the line gets lost, or it is a no-exceptions rule; and says a lost line means the file needs to be shorter. (a; supported fix: shorten file, or hook)
C5 FACT [Q16, Q17, Q24]: Anthropic's memory page says files over 200 lines reduce adherence, contradictory instructions may be resolved arbitrarily, and specific concise instructions are followed more consistently. (a; fix: under 200 lines, no contradictions, specific wording)
C6 FACT [Q4, Q6, Q44]: Anthropic says piling emphasis onto a line does not fix a missed rule and mostly makes Claude over-apply it; repeated misses are a sign the line belongs in a hook. (a; fix: hook, not emphasis)
C7 FACT [Q46, Q47]: IFScale (arXiv 2507.11538, abstract): even the best frontier models reached only 68 percent accuracy at 500 instructions; models show a bias toward earlier instructions. (a; as rule count grows compliance falls; tested on a keyword-inclusion task, not Claude Code)
C8 FACT [Q48, Q45]: "Lost in the Middle" (abstract) finds models use information best at the start or end of a long input and worst in the middle; Anthropic's context-engineering post says context is a finite resource with diminishing returns. (a; fix supported: put what matters at start or end, keep context small; tested on question answering and retrieval, not rule-following)
C9 FACT [Q19, Q21]: Each Claude Code session begins with a fresh context window; auto memory loads only the first 200 lines or 25KB of MEMORY.md, and content past that is not loaded at session start. (b)
C10 FACT [Q33, Q34, Q35]: A subagent starts with a fresh isolated window and does not see the conversation or skills already invoked; built-in Explore and Plan start without CLAUDE.md files, other built-in and custom subagents load them. (b)
C11 FACT [Q20, Q40]: The main conversation's auto memory is not loaded into subagents, and output styles do not change how non-fork subagents respond. (b)
C12 FACT [Q22, Q31]: Instructions given only in conversation, in a nested CLAUDE.md not yet reloaded, or in a path-scoped rule not yet matched can disappear after compaction; project-root CLAUDE.md is re-read. (a and b)
C13 FACT [Q28, Q29, Q32]: Skill bodies load only when invoked, are not re-read on later turns, and after compaction only the start of a long skill is kept. (a and b; fix: put key instructions at top of the skill)
C14 FACT [Q30]: Skill descriptions can be dropped from the listing when there are many skills, which removes the keywords Claude needs to match a request, so a skill may never load. (b)
C15 FACT [Q9, Q10]: Anthropic says a reviewer asked to find problems will always find something, and that a fresh reviewer helps because it has not seen your reasoning. (c)
C16 FACT [Q49]: Huang et al. (arXiv 2310.01798, abstract) find that LLMs struggle to self-correct reasoning without external feedback and sometimes get worse. (c; scope is reasoning tasks)
C17 FACT [Q50, Q51]: Instruction drift appears within eight rounds of chat (arXiv 2402.10962, older models), and models score lower in multi-turn than single-turn on average by 39 percent (arXiv 2505.06120). (a)
C18 FACT [Q54, Q55, Q56]: A factorial study of 1,650 Claude Code CLI sessions (arXiv 2605.10039, abstract) found no detectable effect of file size, position, architecture or contradictions on compliance with a trivial annotation rule, and found compliance fell about 5.6 percent in odds for each additional function generated within a session. (a; COUNTER-SOURCE to C4/C5/C7/C8 file-length explanations)
C19 FACT [Q52]: The multi-turn paper says when a model takes a wrong turn in a conversation it gets lost and does not recover. (c, a; the abstract's setting is generation tasks, not review loops)
C20 FACT [Q53]: Self-Refine (arXiv 2303.17651, abstract) reports about 20 percent absolute gains from the same model giving itself feedback and refining, across 7 tasks. (c; COUNTER-SOURCE to C16: self-feedback can help on some tasks; the two papers use different tasks and settings)
C21 INFERENCE [Q9, Q49, Q52, Q10]: No source I opened tests why the same review findings come back across drafts. What the sources support is a pattern: a reviewer always finds something (Q9), a model correcting itself without outside feedback is unreliable (Q49), and an earlier wrong turn is hard to recover from (Q52); a fresh reviewer is the documented counter (Q10). Link to Jackson's repeated findings is my reasoning, not a quoted fact. (c)
C22 FACT [Q2, Q23, Q25]: Anthropic and its hooks docs say rules that must hold every time belong in a hook, deny rule or managed setting because Claude Code runs them itself, independent of what the model decides. (a, b, c if the finding can be expressed as a check)
C23 FACT [Q11, Q58]: Hooks that call a model (prompt or agent type) are not deterministic; only command or http hooks are the deterministic kind. (limit on fix 22: a rule that needs judgment, such as prose style, cannot be fully enforced by a hook)
C24 FACT [Q13]: Anthropic says a hook is for a rule with zero exceptions; rules with exceptions stay in CLAUDE.md. (limit on fix 22)
C25 FACT [Q26, Q27]: A SessionStart hook with the compact matcher can re-inject critical context after every compaction, and a blocking hook sends its reason back to Claude as feedback. (a, b; fix: hook re-injection)
C26 FACT [Q36, Q37]: Anthropic says the main conversation still has CLAUDE.md when it reads subagent results, so most rules need not reach the subagent, but a rule that must reach it should be restated in the delegation prompt. (b)
C27 FACT [Q12, Q43]: Anthropic lists "anything you've had to correct twice already" as content for CLAUDE.md, and the prompting guide advises starting a fresh window and re-discovering state from files over relying on compaction. (b; fix: repeated corrections go in CLAUDE.md; state in files)
C28 FACT [Q38]: Skills listed in a subagent's skills field have their full content injected at startup, so a rule written as a preloaded skill reaches that helper. (b; fix for helpers)
C29 FACT [Q59, Q60, Q27]: A Stop hook receives the text of Claude's final response and exit code 2 blocks the stop and sends the hook's stderr back to Claude. So a command hook can run a script check on the final answer text and send the model back to fix it. The docs do not say what such a script can judge: a mechanical check (a banned phrase, a missing label) is possible; a judgment check needs a model hook, which C23 says is not deterministic. (a; the sources do not name speech-style rules as a use case, that application is mine)
C30 UNKNOWN []: Whether the papers' effects (older non-Claude models, retrieval and keyword tasks) hold for current Claude models following CLAUDE.md. Only S20 tests Claude Code directly, and only for one trivial annotation rule on Sonnet 4.6 and Opus 4.6. Next step: a small real test in a throwaway folder if Jackson wants it.
C31 FACT [Q61]: Anthropic warns every hook and deny rule will sometimes fire when it should not and needs maintenance, so the enforced set should stay small. (cost of fix 22, raised by the red team)
C32 UNKNOWN []: Which cause applies to Jackson's setup. No source gives a baseline rate for rule-breaking in a setup like his, and no source I opened measures hooks against CLAUDE.md lines for the same rule. The causes above are documented mechanisms, not diagnosed for his sessions. Next step: a small real test in a throwaway folder, run the same rule as a CLAUDE.md line and as a hook across a long session, counting misses (needs Jackson's yes).

## Red-team (jx-logic-red-teaming-ideas, devils-advocate session 1317464f-f688-40bd-acc6-f53336896bee; skeptic, auditor, contrarian; 3 of 3 completed)
Findings that changed the record:
- Evidence order: the only study run on Claude Code itself (S20) found no effect of file size, position, architecture or contradictions; the docs' size warnings (S1, S2) are guidance, and the docs show no experiment behind them. The summary now says so. The older-model papers (S11, S12, S13, S17, S18) are analogies, not tests of Claude Code. See C18, C30.
- No baseline and untested fixes: added C32. The fixes listed come from the docs; the sources do not show measured effect in Jackson's setup.
- Cost of enforcement: added C31 (hooks need upkeep, keep the set small).
- Reviewer false positives: kept C15 and C21 as the only source-backed view; the sources do not say whether Jackson's repeated findings are real violations or the reviewer "always finding something".
Findings set aside: the auditor's SOC2 control-design point does not apply to this research; the contrarian's idea that the 5.6 percent decay is "adaptation" has no source and S20 calls it lower compliance with a target annotation.
Not run: the armoury-reviewer independent check named in thorough.md was not available to this run.
