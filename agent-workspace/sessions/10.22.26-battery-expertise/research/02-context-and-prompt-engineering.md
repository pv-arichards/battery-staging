# Context engineering and prompt engineering for agents: findings for battery-harness

Date: 2026-10-22. Scope: research only; nothing in battery-harness was edited.

Method note: each page was opened this session (WebFetch for the first pass; raw page text then pulled with curl and read with Bash/Read to copy exact quotes). Every quote below was machine-checked as a substring of the opened page text (markdown backticks/asterisks and curly quotes normalized) and is under 40 words. Pages used: https://arxiv.org/abs/2307.03172, https://code.claude.com/docs/en/best-practices, https://code.claude.com/docs/en/context-window, https://code.claude.com/docs/en/memory, https://code.claude.com/docs/en/skills, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents, https://www.anthropic.com/engineering/multi-agent-research-system. Opened but not quoted: code.claude.com/docs/en/costs, prompt-caching, sub-agents; anthropic.com building-effective-agents, writing-tools-for-agents; research.trychroma.com/context-rot.

Battery facts observed locally (Read/ls, not from the web): AGENTS.md is 17 lines; CLAUDE.md is the single line `@AGENTS.md`; docs/agents/*.md are 17-58 lines; 15 skills under .claude/skills: 12 role skills (150-200 lines, descriptions begin 'You MUST use this'), 10x-team (525 lines), implement (40), ship-pr (26).

## Context window as a budget

### 1. Definition: context vs prompt engineering

- Source (official): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "Context engineering refers to the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference"
- Principle: The unit of design is the whole token set at each inference step (system prompt, tools, history, retrieved data), not only the prompt wording.
- Implication for battery: Battery's design surface is everything that lands in a session: AGENTS.md, 15 skill descriptions, skill bodies, tool output, subagent returns. Plan the harness as a context budget, not a pile of prompts.

### 2. Context is a finite budget

- Source (official): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
- Principle: More tokens is not free; each added token competes for attention.
- Implication for battery: Every always-loaded battery file (AGENTS.md, skill descriptions) needs a justification per line. Default to not adding.

### 3. Smallest high-signal set

- Source (official): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "good context engineering means finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome."
- Principle: The guiding rule: minimal, high-signal, not maximal.
- Implication for battery: Use as the acceptance test for any new battery instruction: does this token raise the chance of the desired behavior? Rubrix-style long contracts fail this test by construction; carry over only what earns its place.

### 4. Models lose focus in long and mid-positioned context

- Source (spec-or-research): https://arxiv.org/abs/2307.03172
- Quote: "performance is often highest when relevant information occurs at the beginning or end of the input context, and significantly degrades when models must access relevant information in the middle of long contexts"
- Principle: Position matters; middle of long context is weakest (TACL 2023 study, older models).
- Implication for battery: Put critical battery rules at the start of AGENTS.md and the task at the end of a spawn prompt. The study predates current models; treat as direction, not a measured size for Sonnet 5.5.

## Writing instructions that models follow

### 5. Right altitude for instructions

- Source (official): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "specific enough to guide behavior effectively, yet flexible enough to provide the model with strong heuristics to guide behavior."
- Principle: Avoid both brittle if-else logic and vague guidance that assumes shared context.
- Implication for battery: The 10x-Team role skills (about 150-200 lines each, 'structured analysis' templates) should be audited for brittle step lists vs real heuristics. Rules like 'TL authority' need a stated why and boundary, not just a mandate.

### 6. Start minimal, add from observed failures

- Source (official): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "It’s best to start by testing a minimal prompt with the best model available to see how it performs on your task, and then add clear instructions and examples"
- Principle: Add instructions in response to failures seen in testing, not in anticipation.
- Implication for battery: Supports building battery in vetted partitions: ship a thin AGENTS.md, run real tasks, add a rule only when a logged failure justifies it. Pairs with Andre's 'logged mistakes with approved corrections' standard.

### 7. Few canonical examples, not edge-case lists

- Source (official): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "curate a set of diverse, canonical examples that effectively portray the expected behavior of the agent."
- Principle: A handful of diverse examples beat a laundry list of rules.
- Implication for battery: Where a skill currently lists many rules about output shape (spec, PR, triage comment), replace some rules with 2-3 real exemplars (one good spec file, one good PR description) kept in a referenced file.

### 8. Be explicit; test the prompt on a context-poor reader

- Source (official): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "Show your prompt to a colleague with minimal context on the task and ask them to follow it. If they'd be confused, Claude will be too."
- Principle: Clarity test: could a new colleague follow it?
- Implication for battery: Use as a review check for each battery skill and AGENTS.md section. Several AGENTS.md lines are terse pointers ('Use these, not the plugin originals'); verify a cold session understands what they mean.

### 9. Give the reason behind the rule

- Source (official): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "Providing context or motivation behind your instructions, such as explaining to Claude why such behavior is important, can give Claude more information about your goals and help it deliver more targeted responses."
- Principle: Instructions with a why generalize better than bare commands.
- Implication for battery: Rewrite bare prohibitions in battery (e.g. use edited copies, not plugin originals) as rule plus one-sentence reason. Needs Jackson to supply the real reasons.

### 10. Frame instructions positively

- Source (official): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "Tell Claude what to do instead of what not to do"
- Principle: State the desired behavior rather than only the forbidden one.
- Implication for battery: Audit battery text for negative-only rules ('do not', 'never') and pair each with the preferred action.

### 11. Dial down shouting; models are now instruction-sensitive

- Source (official): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "Where you might have said "CRITICAL: You MUST use this tool when...," you can use more normal prompting such as "Use this tool when..." instead."
- Principle: Aggressive emphasis written for older models now causes overtriggering.
- Implication for battery: Directly relevant: all 12 role skills have descriptions beginning 'You MUST use this...'. That is exactly the pattern the docs say to soften. Test softened descriptions for triggering.

### 12. Keep anti-laziness prompts out

- Source (official): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "If your prompts previously encouraged the model to be more thorough or use tools more aggressively, reduce that guidance."
- Principle: Current models are proactive; legacy 'be thorough' prompts overshoot.
- Implication for battery: The 10x-Team skills were written for older models. Review them for thoroughness pressure ('comprehensive', 'always') and expect scope creep on current models.

### 13. Constrain overengineering explicitly

- Source (official): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "Don't add features, refactor code, or make "improvements" beyond what was asked."
- Principle: A short scope-limiting block curbs extra files, abstractions, and refactors.
- Implication for battery: Fits Jackson's smallest-fitting-change habit; battery's implement skill (40 lines) is the natural home for a scope clause. Choose wording after Jackson confirms his scope preferences.

## Current-model behavior (Sonnet 5.5)

### 14. Sonnet 5.5: effort and check-ins

- Source (official): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5
- Quote: "At `low` and `medium`, on long agentic tasks, it's more likely to stop and check in with the user before it completes its work."
- Principle: Effort level changes whether the model finishes or pauses; a prompt clause can offset it.
- Implication for battery: Since the relayed instruction here is to run agents on Sonnet, test battery flows at the chosen effort and add the documented 'keep working until done, stop only before risky steps' clause only if check-ins appear.

### 15. Sonnet 5.5: stop-and-report scope clause

- Source (official): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5
- Quote: "When the work the user asked for is done and checked, stop and report. Don't add features, tests, files, docs or refactors that weren't asked for."
- Principle: A two-sentence completion contract limits unrequested additions.
- Implication for battery: Candidate sentence for battery's implement and ship-pr skills. Copy the exact wording from the source rather than paraphrasing.

### 16. Sonnet 5.5: reviewer subagents multiply cost

- Source (official): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5
- Quote: "Don't start extra rounds of review or hardening on your own, and don't launch reviewer sub-agents unless the user asked for a review."
- Principle: At high effort the model self-starts reviews and subagents; the docs report this cut cost about a third at max effort.
- Implication for battery: Battery's 7-phase flow includes review phases; make review a named phase with an explicit trigger so the model neither skips it nor self-starts extra rounds.

## Memory files, skills, and what loads when

### 17. Just-in-time retrieval via lightweight identifiers

- Source (official): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "agents built with the “just in time” approach maintain lightweight identifiers (file paths, stored queries, web links, etc.) and use these references to dynamically load data into context at runtime using tools."
- Principle: Keep pointers in context, load content when needed.
- Implication for battery: AGENTS.md already works this way (pointers to docs/agents/*.md). Keep that shape: root file = index of pointers with one-line triggers; detail lives in files read on demand.

### 18. Hybrid: CLAUDE.md up front, exploration on demand

- Source (official): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "CLAUDE.md files are naively dropped into context up front, while primitives like glob and grep allow it to navigate its environment and retrieve files just-in-time"
- Principle: Claude Code itself is hybrid: a small always-on layer plus agentic exploration.
- Implication for battery: Decide explicitly what in battery is always-on (small) vs discoverable (skills, docs, specs). Anything state-like (issue status, plans) should be discoverable files or GitHub issues, not pasted into instructions.

### 19. Instructions are context, hooks are enforcement

- Source (official): https://code.claude.com/docs/en/memory
- Quote: "Claude treats CLAUDE.md files as context, not enforced configuration, so how you write instructions affects how reliably Claude follows them."
- Principle: Do not rely on prose for must-happen behavior.
- Implication for battery: Anything battery must guarantee (checks before PR, no edits to plugin originals) belongs in hooks/tests. Jackson's hook rules and 'fail closed' standard point the same way; the prose layer only steers.

### 20. CLAUDE.md size and adherence

- Source (official): https://code.claude.com/docs/en/memory
- Quote: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."
- Principle: Short root instructions are followed better.
- Implication for battery: battery AGENTS.md is 17 lines: well inside. Keep a size budget as growth rule so it does not become rubrix's long contracts.

### 21. Imports do not reduce context cost

- Source (official): https://code.claude.com/docs/en/memory
- Quote: "help you organize a long file but don't reduce its context cost, because imported files also load at launch"
- Principle: @imports organize but eagerly load.
- Implication for battery: battery's CLAUDE.md is one line '@AGENTS.md'. Do not chain more @imports into it; use plain-path pointers or path-scoped rules for on-demand material.

### 22. Contradictions are resolved arbitrarily

- Source (official): https://code.claude.com/docs/en/memory
- Quote: "if two instructions contradict each other, Claude may pick one arbitrarily."
- Principle: Conflicting rules degrade behavior unpredictably.
- Implication for battery: Contradictions between AGENTS.md, 12 role skills ('You MUST use this'), and user-level global CLAUDE.md are likely. Run a periodic audit; the docs name /doctor prompt-audit for this.

### 23. What survives compaction

- Source (official): https://code.claude.com/docs/en/context-window
- Quote: "If a rule must persist across compaction, drop the `paths:` frontmatter or move it to the project-root CLAUDE.md."
- Principle: Root CLAUDE.md is re-injected after compaction; path-scoped rules and nested files are not guaranteed.
- Implication for battery: Put battery's must-keep invariants in the root AGENTS.md, not in path-scoped rules or deep docs.

### 24. Prune CLAUDE.md line by line

- Source (official): https://code.claude.com/docs/en/best-practices
- Quote: "Would removing this cause Claude to make mistakes?"
- Principle: Per-line necessity test; bloat causes instructions to be ignored.
- Implication for battery: Apply to every line of AGENTS.md and each skill. This is the operational form of 'rubrix is being deprecated': migrate only lines that pass.

### 25. Skill size and description budget

- Source (official): https://code.claude.com/docs/en/skills
- Quote: "Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files."
- Principle: Skill bodies should be lean; reference material split out.
- Implication for battery: battery's 10x-team SKILL.md is 525 lines, over this line; the other skills are 150-200. Candidate to split into SKILL.md plus per-phase reference files read when entering a phase.

## Compaction, notes, and long-running work

### 26. Compaction can drop subtle critical context

- Source (official): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "overly aggressive compaction can result in the loss of subtle but critical context whose importance only becomes apparent later."
- Principle: Summaries are lossy; do not rely on them for things that must survive.
- Implication for battery: Anything battery needs after a compaction (phase of the 10x flow, current issue, acceptance criteria) must be written to files or the issue, not left in conversation.

### 27. Structured note-taking outside the window

- Source (official): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "Structured note-taking, or agentic memory, is a technique where the agent regularly writes notes persisted to memory outside of the context window."
- Principle: Persist progress and decisions to files that are re-read later.
- Implication for battery: The 7-phase 10x-team flow has natural checkpoints (spec in docs/specs/, ADRs in docs/adr/, GitHub issues). Make each phase end by writing its artifact and make the next phase start by reading it.

### 28. Fresh window can beat compaction

- Source (official): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "consider starting with a brand new context window rather than using compaction."
- Principle: If state is on disk, a clean window plus a prescribed startup routine often works better than a summary.
- Implication for battery: A prescribed startup routine for battery sessions (read progress note, git log, open issue, run a check) is a design option. Needs Jackson's decision on whether sessions are long-running or per-issue.

### 29. Verification gives Claude a signal

- Source (official): https://code.claude.com/docs/en/best-practices
- Quote: "Without a check it can run, "looks done" is the only signal available, and you become the verification loop"
- Principle: Give an executable pass/fail check in the task.
- Implication for battery: Define for battery what check each phase/skill ends with (test run, build, lint, spec checklist). Jackson's separate-agent receipts rule is the second-opinion form the docs describe.

### 30. Compaction alone is not enough for long work

- Source (official): https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Quote: "This happens even with compaction, which doesn’t always pass perfectly clear instructions to the next agent."
- Principle: Long-running work needs explicit artifacts (progress file, feature list, git history) as the handoff.
- Implication for battery: If battery will run multi-session work, plan the artifact set (progress note, task list, git log) up front. Whether it will is an open question for Jackson.

## Sub-agent context isolation and delegation

### 31. Subagents return condensed summaries

- Source (official): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "returns only a condensed, distilled summary of its work (often 1,000-2,000 tokens)."
- Principle: Isolate exploration in sub-agent windows; the lead receives a distilled result.
- Implication for battery: Specify a return contract (length, fields, evidence) in every battery subagent or skill that is meant to fan out. Lack of one lets raw output flood the lead context.

### 32. Control subagent spawning

- Source (official): https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "Use subagents when tasks can run in parallel, require isolated context, or involve independent workstreams that don't need to share state."
- Principle: Models delegate readily; state when delegation is and isn't warranted.
- Implication for battery: If battery orchestrates 12 role skills as subagents, add explicit delegate/don't-delegate criteria; otherwise expect over-spawning and the token multiplier.

### 33. Forked-skill / subagent instructions must stand alone

- Source (official): https://code.claude.com/docs/en/skills
- Quote: "The subagent doesn't see your conversation history, so the skill's instructions have to stand on their own."
- Principle: Isolated contexts need self-contained task text.
- Implication for battery: If battery phases will run as forked subagents, each phase prompt must name inputs (issue number, spec path) explicitly.

### 34. Teach the orchestrator how to delegate

- Source (official): https://www.anthropic.com/engineering/multi-agent-research-system
- Quote: "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries."
- Principle: Delegation briefs need four fields or work is duplicated or missed.
- Implication for battery: Template for battery delegation: objective, output format, tools/sources, boundaries. Use for every role-skill handoff.

### 35. Heuristics over rigid rules

- Source (official): https://www.anthropic.com/engineering/multi-agent-research-system
- Quote: "Our prompting strategy focuses on instilling good heuristics rather than rigid rules."
- Principle: Encode how an expert reasons, plus guardrails against runaway behavior.
- Implication for battery: Fits the 'idea first, word second' preference; write role skills as how a good engineer decides, with a few hard guardrails, instead of procedure scripts.

## Open questions for Jackson (not invented; needed before building)

- What is battery for: which work (feature delivery on pv-arichards/battery, learning, both) and who runs it (Jackson alone, Andre, a team)?  Why it matters: Decides whether always-on context is a coding standard, a workflow router, or both; and the size budget.
- What are the done conditions: merged PR, passing check, an approved spec, a receipt from a separate agent?  Why it matters: Determines the verification layer (hooks, Stop gates, subagent checks) versus prose instructions.
- Single long sessions or per-issue fresh sessions with handoff files?  Why it matters: Decides compaction strategy vs fresh-window startup routine vs progress-file artifacts.
- Which model and effort level will battery run at, and will role skills run as subagents or inline?  Why it matters: Sonnet 5.5 effort calibration and subagent cost multipliers change the prompt clauses and delegation criteria needed.
- Which rubrix rules does Jackson want migrated, and which were pain points?  Why it matters: Migration should be per-line necessity, but only Jackson can say which lines mattered and why.
- Are the 10x-Team 'You MUST use this' descriptions intentional (forced triggering) or inherited defaults?  Why it matters: Docs say softening reduces overtriggering; changing them alters when role skills fire.
- Should the 7 phases be forced in order (gated) or advisory?  Why it matters: Gated phases need hooks or explicit phase-entry artifacts; advisory phases need only prose.
- What size budget does Jackson want for always-on context (lines, tokens)?  Why it matters: A hard budget makes growth rules testable; official guidance is under 200 lines per CLAUDE.md.

## Pages that failed to open

- None. Note: the Claude Code skills/memory/sub-agents pages are large; quotes were taken from the full fetched text, not from summaries.
