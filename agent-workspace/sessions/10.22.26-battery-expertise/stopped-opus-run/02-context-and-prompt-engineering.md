# 02: Context engineering and prompt engineering for the Battery harness

Date: 2026-10-22. Scope: how to manage what goes into an agent's context window, and how to write instructions current Claude models follow. Every finding below comes from a page opened this session, with its URL and a verbatim quote under 40 words. Nothing in `battery-harness/` was edited. I only read it to tie findings to it.

**Quote-fidelity note.** Two quote sources were used:
- **Raw page text:** the full page markdown was saved locally and grepped. This covers platform.claude.com prompting best practices, code.claude.com memory, context-window, costs, best-practices, and the Opus 5.5 prompting page.
- **Fetch-tool extraction:** the fetch tool's model returned the quote, and the raw page was not saved. This covers the anthropic.com engineering posts, the skills and sub-agents pages, arXiv, Chroma, and the context-editing page. These are labeled "(extracted)".

To raise every "(extracted)" quote to raw-verified, re-fetch those pages and grep for the exact quote. The independent-check step can do this.

**Battery facts used below (read this session):**
- `CLAUDE.md` contains one line, `@AGENTS.md`.
- `AGENTS.md` is 19 lines.
- 15 skills live in `.claude/skills/`.
- 13 of the skill descriptions open with "You MUST use this".
- `10x-team/SKILL.md` is 525 lines and 30,357 bytes.
- `implement` and `ship-pr` set `disable-model-invocation: true`.
- Battery sits under `/Users/andre.richardson/Documents/jackson-richards/`, which has its own `CLAUDE.md`. Battery is its own git repo.
- The plugin originals (`10x-Team:*`) are also installed in this environment, with the same "You MUST" descriptions.

---

## 1. Context is a finite budget

**F1. Context engineering, defined.** [official]
- URL: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote (extracted): "refers to the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference"
- Implication: Battery's real product is a policy for what tokens each session and each sub-agent sees. It is not a pile of skills.

**F2. Diminishing returns.** [official]
- URL: same.
- Quote (extracted): "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
- Implication: every always-loaded line in battery needs to earn its place.

**F3. Attention budget.** [official]
- URL: same.
- Quote (extracted): "Every new token introduced depletes this budget by some amount"
- Implication: ancestor and user-level CLAUDE.md files spend this budget in every battery session (see F14).

**F4. Context rot is measured, not folklore.** [spec-or-research]
- URL: https://www.trychroma.com/research/context-rot
- Quote (extracted): "Across all experiments, model performance consistently degrades with increasing input length."
- Implication: long sessions and big skill bodies lower quality. Battery should favor fresh sessions and fresh sub-agents.

**F5. Lost in the middle.** [spec-or-research]
- URL: https://arxiv.org/abs/2307.03172
- Quote (extracted): "performance is often highest when relevant information occurs at the beginning or end of the input context"
- Implication: put load-bearing rules at the top of each skill file, not in the middle of a 525-line file.

**F6. The primary constraint in Claude Code.** [official]
- URL: https://code.claude.com/docs/en/best-practices
- Quote: "The context window is the most important resource to manage."
- Implication: battery's done-conditions should include context-cost checks, for example `/context` output at session start.

## 2. What loads, when, and what survives compaction

**F7. What loads before the user types.** [official]
- URL: https://code.claude.com/docs/en/context-window
- Quote: "CLAUDE.md, auto memory, MCP tool names, and skill descriptions all load into context."
- Implication: battery's 15 skill descriptions are always-on cost. The bodies are not.

**F8. Skill bodies load only when used.** [official]
- URL: https://code.claude.com/docs/en/skills
- Quote (extracted): "Unlike CLAUDE.md content, a skill's body loads only when it's used, so long reference material costs almost nothing until you need it."
- Implication: this is the right home for the 10x role playbooks. The description is the real tax.

**F9. Description truncation.** [official]
- URL: same.
- Quote (extracted): "the combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing to reduce context usage."
- Implication: put the trigger condition first in every battery description.

**F10. Compaction caps for skill bodies.** [official]
- URL: https://code.claude.com/docs/en/context-window
- Quote: "Invoked skill bodies | Re-injected, capped at 5,000 tokens per skill and 25,000 tokens total; oldest dropped first"
- Implication:
  - At roughly 4 characters per token [Inference], `10x-team/SKILL.md` (30KB) is about 7,500 tokens, so it gets truncated after compaction.
  - Several role skills (about 10KB each) invoked together exceed the 25k total.

**F11. Truncation keeps the top of the file.** [official]
- URL: same.
- Quote: "Truncation keeps the start of the file, so put the most important instructions near the top of `SKILL.md`."
- Implication: restructure the 10x-team flow so phase gates and done-conditions come first, with the detail in supporting files.

**F12. Path-scoped rules don't persist through compaction.** [official]
- URL: same.
- Quote: "If a rule must persist across compaction, drop the `paths:` frontmatter or move it to the project-root CLAUDE.md."
- Implication: battery's invariants belong in the root CLAUDE.md/AGENTS.md. Scoped rules are only for optional detail.

**F13. Root CLAUDE.md survives `/compact`.** [official]
- URL: https://code.claude.com/docs/en/memory
- Quote: "Project-root CLAUDE.md survives compaction: after `/compact`, Claude re-reads it from disk and re-injects it into the session."
- Implication: battery's `CLAUDE.md` → `@AGENTS.md` is the durable channel. Keep it lean but complete.

## 3. CLAUDE.md / AGENTS.md: memory files

**F14. Ancestor files load too.** [official]
- URL: https://code.claude.com/docs/en/memory
- Quote: "CLAUDE.md and CLAUDE.local.md files in the directory hierarchy above the working directory are loaded at launch."
- Implication: in a battery session, Andre's learning-workspace `CLAUDE.md` (one level above `pv-arichards`) and the WLU-scoped `~/.claude/CLAUDE.md` both load. Battery can't be judged in isolation unless it is run outside that tree or uses `claudeMdExcludes`. [Inference]

**F15. Imports cost the same as inline text.** [official]
- URL: same.
- Quote: "Imports help you organize a long file but don't reduce its context cost, because imported files also load at launch."
- Implication: `@AGENTS.md` costs the same as inlining it. It is fine as a cross-tool pattern, but it gives no savings.

**F16. CLAUDE.md is advisory.** [official]
- URL: same.
- Quote: "Claude treats them as context, not enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead."
- Implication: any battery rule that must never fail (fail-closed, receipts) needs a hook, not prose.

**F17. Delivered as a user message.** [official]
- URL: same.
- Quote: "CLAUDE.md content is delivered as a user message after the system prompt, not as part of the system prompt itself."
- Implication: don't rely on CLAUDE.md for system-prompt-level authority.

**F18. Size and conflicts.** [official]
- URL: same.
- Quote: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."
- Quote: "if two instructions contradict each other, Claude may pick one arbitrarily."
- Implication:
  - Battery's AGENTS.md is fine on size.
  - The stacked contracts are a risk: user-level WLU/rubrix rules, the workspace CLAUDE.md, and battery itself. For example, "always read rubrix files" conflicts with deprecating rubrix.
  - Fix: `/doctor prompt-audit` plus a scope decision.

**F19. The pruning test.** [official]
- URL: https://code.claude.com/docs/en/best-practices
- Quote: "For each line, ask: *"Would removing this cause Claude to make mistakes?"* If not, cut it. Bloated CLAUDE.md files cause Claude to ignore your actual instructions!"
- Implication: use this test as a lint rule for every battery canon file.

**F20. Free maintainer notes.** [official]
- URL: https://code.claude.com/docs/en/memory
- Quote: "Block-level HTML comments (`<!-- maintainer notes -->`) in CLAUDE.md files are stripped before the content is injected into Claude's context."
- Implication: battery can carry provenance and rationale notes at zero token cost.

**F21. Move workflows out of CLAUDE.md.** [official]
- URL: https://code.claude.com/docs/en/costs
- Quote: "Skills load on-demand only when invoked, so moving specialized instructions into skills keeps your base context smaller. Aim to keep CLAUDE.md under 200 lines by including only essentials."
- Implication: this confirms battery's current split, where AGENTS.md points to docs and skills hold the workflows.

## 4. Just-in-time retrieval, compaction, notes, sub-agents

**F22. Just-in-time retrieval.** [official]
- URL: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote (extracted): "maintain lightweight identifiers (file paths, stored queries, web links, etc.)"
- Implication: AGENTS.md already does this ("See `docs/agents/…`"). Keep using pointers, not prose.

**F23. Structured note-taking.** [official]
- URL: same.
- Quote (extracted): "the agent regularly writes notes persisted to memory outside of the context window."
- Implication: battery needs a defined progress/state file. Rubrix's `active-card.md` is the precedent to keep or replace.

**F24. State files across sessions.** [official]
- URL: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Quote (extracted): "We prompt coding agents to edit this file only by changing the status of a passes field."
- Quote (extracted): "However, compaction isn't sufficient."
- Implication: track the 10x-team phase state in JSON with pass/fail fields, not in prose handoffs.

**F25. Fresh window versus compaction.** [official]
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "When a context window is cleared, consider starting with a brand new context window rather than using compaction. Claude's latest models are extremely effective at discovering state from the local filesystem."
- Implication: battery can choose a clear-and-rehydrate session start (git log, progress file, tests) over long compacted sessions.

**F26. Git as state.** [official]
- URL: same.
- Quote: "Git provides a log of what's been done and checkpoints that can be restored."
- Implication: battery already uses GitHub issues. Commits and issues can be the memory instead of vault prose.

**F27. Sub-agents return condensed summaries.** [official]
- URL: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote (extracted): "returns only a condensed, distilled summary of its work (often 1,000-2,000 tokens)."
- Implication: set a return budget for each battery role sub-agent.

**F28. What a sub-agent receives.** [official]
- URL: https://code.claude.com/docs/en/sub-agents
- Quote (extracted): "Subagents receive only this system prompt plus basic environment details like the working directory, not the Claude Code system prompt."
- Quote (extracted): "set `omitClaudeMd` in a custom subagent's definition to start it without the user, project, and local CLAUDE.md files."
- Implication: battery can give verifier sub-agents a clean context with no WLU/rubrix contracts.

**F29. A delegation brief needs four parts.** [official]
- URL: https://www.anthropic.com/engineering/multi-agent-research-system
- Quote (extracted): "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries."
- Implication: this is the template for the 10x-team flow's hand-offs to role skills.

**F30. Pass references, not payloads.** [official]
- URL: same.
- Quote (extracted): "Subagents call tools to store their work in external systems, then pass lightweight references back to the coordinator."
- Implication: role agents should write artifacts to `docs/specs/` and `docs/adr/` and return file paths.

**F31. Watch for sub-agent overuse.** [official]
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "Use subagents when tasks can run in parallel, require isolated context, or involve independent workstreams that don't need to share state."
- Implication: Andre's "orchestrate, don't do hard work" rule needs a stated threshold, or current Opus models will over-spawn sub-agents.

**F32. Clear tool results.** [official]
- URL: https://platform.claude.com/docs/en/build-with-claude/context-editing
- Quote (extracted): "the API automatically clears the oldest tool results in chronological order. Context editing can be combined with the memory tool."
- Implication: this is API-level. It matters only if battery grows an SDK runner. [Inference]

**F33. Preprocess with hooks.** [official]
- URL: https://code.claude.com/docs/en/costs
- Quote: "Instead of Claude reading a 10,000-line log file to find errors, a hook can grep for `ERROR` and return only matching lines"
- Implication: battery's CI and test output should be filtered before it reaches context.

## 5. Writing instructions that current models follow

**F34. The colleague test.** [official]
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "Show your prompt to a colleague with minimal context on the task and ask them to follow it. If they'd be confused, Claude will be too."
- Implication: this is a review gate for every edited skill.

**F35. Give the reason behind a rule.** [official]
- URL: same.
- Quote: "Providing context or motivation behind your instructions, such as explaining to Claude why such behavior is important, can give Claude more information about your goals"
- Implication: each battery rule should carry a one-line reason.

**F36. Examples and XML tags.** [official]
- URL: same.
- Quote: "Wrap examples in `<example>` tags (multiple examples in `<examples>` tags) so Claude can distinguish them from instructions."
- Quote: "Include 3–5 examples for best results."
- Implication: role skills should show worked examples in tags.

**F37. Say what to do, not what to avoid.** [official]
- URL: same.
- Quote: "Tell Claude what to do instead of what not to do"
- Implication: rewrite "never/don't" rules as target behaviors where possible.

**F38. Soften aggressive language.** [official]
- URL: same.
- Quote: "The fix is to soften any aggressive language. Where you might have said "CRITICAL: You MUST use this tool when...," you can use more normal prompting such as "Use this tool when..."
- Implication:
  - 13 battery skill descriptions start "You MUST use this", and the 10x-team body has 10 MUST/CRITICAL/NEVER/ALWAYS hits.
  - The plugin originals with identical descriptions are also installed.
  - Expect overtriggering and collisions between the repo copy and the plugin original. [Inference]

**F39. Use emphasis on one line, not many.** [official]
- URL: https://code.claude.com/docs/en/best-practices
- Quote: "If Claude keeps skipping one instruction, add emphasis such as "IMPORTANT" to that line alone. If you emphasize many lines, none of them stands out."
- Implication: this conflicts with the rubrix style of all-caps "ALWAYS/NEVER" on every rule. Battery should drop that style.

**F40. Hooks for zero-exception rules.** [official]
- URL: same.
- Quote: "Unlike CLAUDE.md instructions which are advisory, hooks are deterministic and guarantee the action happens."
- Implication: the "never/always → automate" canon maps directly to hooks.

**F41. Verification loops.** [official]
- URL: same.
- Quote: "Claude stops when the work looks done. Without a check it can run, "looks done" is the only signal available, and you become the verification loop"
- Implication: every 10x phase needs a runnable check: tests, a Stop hook, or `/goal`.

**F42. Reviewers report gaps even when the work is sound.** [official]
- URL: same.
- Quote: "A reviewer prompted to find gaps will usually report some, even when the work is sound, because that is what it was asked to do."
- Implication: battery's "separate agent checks everything" rule must limit findings to correctness and the stated requirements.

**F43. Over-verification on newer models.** [official]
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "verification instructions carried over from prompts tuned for earlier models can cause over-verification"
- Implication: re-test the stacked verify rules carried over from rubrix on the current model.

**F44. Effort beats prompting for thinking depth.** [official]
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5
- Quote: "Lowering effort reduces thinking, and with it cost and latency, more reliably than prompt instructions do."
- Implication: right-size sub-agents through effort and model settings, not "be brief" prose.

**F45. A text-only end of turn is not proof of done.** [official]
- URL: same.
- Quote: "Treat a text-only end of turn as a report rather than as proof the task is done. Keep the task's parts in a checklist the model updates"
- Implication: this applies to unattended battery runs such as ship-pr waiting on CI.

**F46. Tell the model about compaction.** [official]
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "If you are using Claude in an agent harness that compacts context or allows saving context to external files (as in Claude Code), consider adding this information to your prompt"
- Implication: battery's AGENTS.md could state the compaction and state-file policy.

**F47. Long documents go at the top.** [official]
- URL: same.
- Quote: "Place your long documents and inputs near the top of your prompt, above your query, instructions, and examples."
- Implication: this applies when skills inject specs or issue bodies into sub-agent prompts.

**F48. Tool descriptions are prompts.** [official]
- URL: https://www.anthropic.com/engineering/writing-tools-for-agents
- Quote (extracted): "Even small refinements to tool descriptions can yield dramatic improvements."
- Implication: skill descriptions are the battery equivalent. Tune them with evals.

---

## Open questions for Jackson

1. **What are battery's done-conditions?** I need the measurable outcomes: which tasks it must run end to end, and how pass/fail is judged. Context-budget targets and verification gates depend on this.
2. **Should battery sessions inherit `~/.claude/CLAUDE.md` (WLU/rubrix) and the jackson-richards workspace `CLAUDE.md`?** If not, battery needs `claudeMdExcludes`, `omitClaudeMd` sub-agents, or a different launch location.
3. **Which skills should Claude invoke automatically, and which only when called by name?** This decides the description rewrite (F38) and `disable-model-invocation` flags.
4. **What should happen to the installed plugin originals (`10x-Team:*`, `supermatt:*`)?** Uninstall them, disable them, or keep both? Duplicate descriptions waste context and invite the wrong skill.
5. **What is the state and memory model?** Options: a JSON progress file, GitHub issues, auto memory, or a rubrix-style `active-card`. Compaction and session-start rehydration design depend on the choice.
6. **Which rubrix rules carry over, and do they become hooks or prose?** This decides how much always-loaded text battery carries.
7. **Which model and effort level should each role sub-agent use, and what token budget should each return?** This sets cost and quality per role.
8. **Will battery be used interactively, unattended (headless/CI), or both?** The end-of-turn handling (F45), the compaction prompt (F46) and the hooks differ.
9. **Should `10x-team/SKILL.md` (525 lines) be split into SKILL.md plus supporting files?** It exceeds the 500-line guidance and the 5,000-token re-inject cap. Splitting it changes the "edited copy" relationship to upstream.

## Pages not fully read

- https://code.claude.com/docs/en/skills: only the first 100,000 of 111,505 characters were read.
- https://code.claude.com/docs/en/sub-agents: only the first 100,000 of 110,778 characters were read.
- https://platform.claude.com/docs/en/build-with-claude/context-editing: only the first 100,000 of 103,380 characters were read.
- https://arxiv.org/abs/2307.03172: the fetch tool returned only one abstract excerpt, not the full abstract.
- https://research.trychroma.com/context-rot: redirected (301) and was opened at https://www.trychroma.com/research/context-rot.
