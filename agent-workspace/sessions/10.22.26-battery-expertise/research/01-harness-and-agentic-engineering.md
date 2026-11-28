# Harness engineering and agentic AI engineering: research for battery-harness

Date: 2026-10-22. Scope: primary-source findings feeding the battery-harness build. Nothing in battery-harness was edited.

## Method and limits

- Anthropic engineering posts and Claude Code docs were opened with WebFetch (5 pages) and re-fetched as raw page text with curl so every quote could be string-matched against the page. All 35 quotes below passed that match (whitespace and curly-quote normalized).
- **OpenAI's 'Harness engineering' post could not be opened** (HTTP 403 from WebFetch and curl, including the /blog, /en, and /da-DK mirrors). Nothing here is quoted from it directly. The one OpenAI-related finding is secondhand, from an Adobe reading list that quotes it, tier community. A web search snippet said the post is dated 2026-02-11 by Ryan Lopopolo; that was not opened and is not used as a finding.
- Tiers: official = Anthropic docs and engineering posts; spec-or-research = arXiv; practitioner = Fowler/Thoughtworks, Cognition, Cursor; community = Adobe reading list.
- Not read: Agent SDK sessions/permissions pages in full, MCP spec, LangChain, other OpenAI material. Coverage is 14 Anthropic pages, 3 practitioner pages, 2 arXiv abstracts, 1 community page.

## What battery-harness holds today (read locally)

- `AGENTS.md`: GitHub issues as tracker in `pv-arichards/battery`, specs in `docs/specs/`, seven default triage labels, single-context GLOSSARY and ADRs, and 'use the repo's edited skill copies'. `CLAUDE.md` is one line (`@AGENTS.md`). `.claude/skills/` has 15 copies (10x-Team roles, a 7-phase 10x-team flow, supermatt implement and ship-pr).
- Mapped to the findings: it is almost all guides (feedforward context) and one fixed workflow. It has no verification, state, permission, hook, or eval pieces yet.

## What a harness is

### The harness is the layer around the model that supplies tools and manages the context the model sees.
- Source: https://code.claude.com/docs/en/how-claude-code-works (tier: official)
- Quote: "Claude Code is the layer around the model that provides the tools and manages the context the model sees. This surrounding layer is what the term agentic harness refers to."
- Implication for battery: Battery is that surrounding layer. Its current files (AGENTS.md, docs/agents, skills) are all context or process supply; there are no tools, state, or verification pieces yet.

### Agent = Model + Harness; the harness is everything except the model. Users of a coding agent build an outer harness on top of the built-in one.
- Source: https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html (tier: practitioner)
- Quote: "The term harness has emerged as a shorthand to mean everything in an AI agent except the model itself"
- Implication for battery: Battery is an outer harness on top of Claude Code's built-in one. Scope it as that layer only, not a replacement for the loop.

### When you evaluate an agent you are evaluating the harness and model together, so harness changes need measurement like model changes.
- Source: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (tier: official)
- Quote: "When we evaluate “an agent,” we’re evaluating the harness and the model working together."
- Implication for battery: Any claim that battery 'works better' than rubrix needs a task set run through both, since the model is held constant and only the harness differs.

## The loop

### The core loop is gather context, take action, verify work, repeat. Verification is a loop stage, not an afterthought.
- Source: https://www.anthropic.com/engineering/building-agents-with-the-claude-agent-sdk (tier: official)
- Quote: "gather context -> take action -> verify work -> repeat"
- Implication for battery: Check each battery component against the three stages. Today it covers 'gather context' (docs, skills) and thinly covers 'verify'.

## Workflows vs agents

### Workflows follow predefined code paths; agents decide their own steps and tool use. Anthropic's later short definition of an agent: an LLM using tools in a loop.
- Source: https://www.anthropic.com/engineering/building-effective-agents (tier: official)
- Quote: "Workflows are systems where LLMs and tools are orchestrated through predefined code paths."
- Implication for battery: Battery's 7-phase 10x-team flow is a workflow (fixed phases). Decide per phase whether it should stay fixed or be left to the agent.

### Start with the simplest solution and add complexity only when it is needed.
- Source: https://www.anthropic.com/engineering/building-effective-agents (tier: official)
- Quote: "we recommend finding the simplest solution possible, and only increasing complexity when needed."
- Implication for battery: Argues against designing a large battery up front. Each added component should be justified by an observed failure.

### Agents need ground truth from the environment each step and should have stopping conditions and human checkpoints.
- Source: https://www.anthropic.com/engineering/building-effective-agents (tier: official)
- Quote: "it’s also common to include stopping conditions (such as a maximum number of iterations) to maintain control"
- Implication for battery: Battery will need explicit stop conditions and checkpoint rules. Jackson's autonomy level (supervised vs unattended) is unknown and sets how strict they are.

## Context engineering

### Context is a finite resource; aim for the smallest set of high-signal tokens that yields the desired behavior.
- Source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (tier: official)
- Quote: "good context engineering means finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome"
- Implication for battery: Audit battery's always-loaded files (AGENTS.md plus 15 skill descriptions) for token cost versus value.

### Load data just-in-time via lightweight references instead of pre-loading everything.
- Source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (tier: official)
- Quote: "maintain lightweight identifiers (file paths, stored queries, web links, etc.) and use these references to dynamically load data into context at runtime using tools"
- Implication for battery: Matches battery's AGENTS.md pointing to docs/agents/*.md. Extend the same pattern to specs and ADRs.

## Memory and state

### Agents should write notes to persistent memory outside the context window and read them back later.
- Source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (tier: official)
- Quote: "the agent regularly writes notes persisted to memory outside of the context window"
- Implication for battery: Battery has no state file yet. Where progress lives (GitHub issues, docs/specs, a progress file) is a design choice to ask Jackson about.

## Long-running agents

### Use a progress file plus git history so each fresh session can recover state quickly.
- Source: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents (tier: official)
- Quote: "a claude-progress.txt file that keeps a log of what agents have done"
- Implication for battery: Battery's tracker is GitHub issues. Decide whether issues alone carry cross-session state or a progress artifact is also needed.

### Keep the feature list as JSON with a passes flag; the model is less likely to corrupt JSON than Markdown.
- Source: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents (tier: official)
- Quote: "we landed on using JSON for this, as the model is less likely to inappropriately change or overwrite JSON files compared to Markdown files."
- Implication for battery: If battery tracks done-ness in a file, use a structured format with a narrow edit contract, not free prose.

### Work one feature at a time and leave the environment clean; the failure to prevent is declaring the whole project done early.
- Source: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents (tier: official)
- Quote: "Claude declares victory on the entire project too early"
- Implication for battery: Battery's 7-phase flow needs an exit check per phase that something other than the implementing agent evaluates.

### Context resets (fresh agent plus structured handoff) differ from compaction and address context anxiety; compaction alone can leave it.
- Source: https://www.anthropic.com/engineering/harness-design-long-running-apps (tier: official)
- Quote: "Context resets—clearing the context window entirely and starting a fresh agent, combined with a structured handoff that carries the previous agent's state and the next steps"
- Implication for battery: Which of reset or compaction battery relies on is model-dependent; the same post says a newer model removed the need for resets. Re-test per model.

## Verification

### Agents grade their own work too generously; separating the doer from the judge is a strong lever.
- Source: https://www.anthropic.com/engineering/harness-design-long-running-apps (tier: official)
- Quote: "Separating the agent doing the work from the agent judging it proves to be a strong lever"
- Implication for battery: Battery's qa-engineer and review skills should run as separate agents with fresh context, not as a role the implementer plays.

### Define 'done' as testable criteria before coding (a sprint contract between generator and evaluator).
- Source: https://www.anthropic.com/engineering/harness-design-long-running-apps (tier: official)
- Quote: "negotiated a sprint contract: agreeing on what “done” looked like for that chunk of work before any code was written"
- Implication for battery: Maps onto battery's spec files in docs/specs/: specs should carry testable acceptance criteria a reviewer can check.

### Give the agent a check it can run; 'looks done' is otherwise the only signal. Options range from a prompt to a deterministic Stop hook to a fresh-model reviewer.
- Source: https://code.claude.com/docs/en/best-practices (tier: official)
- Quote: "Claude stops when the work looks done. Without a check it can run, “looks done” is the only signal available"
- Implication for battery: Define battery's verification per task type before writing more skills. The doc lists prompt, /goal, Stop hook, and verification subagent as increasing strictness.

## Enforcement

### Hooks give deterministic control: actions always happen rather than depending on the model choosing to run them.
- Source: https://code.claude.com/docs/en/hooks-guide (tier: official)
- Quote: "which gives you deterministic control: certain actions always happen rather than relying on the LLM to choose to run them"
- Implication for battery: Anything battery must never skip belongs in a hook, not a skill or AGENTS.md line. Which rules those are is a question for Jackson.

## Skills

### Skills use progressive disclosure: name and description always loaded, body and linked files only when needed.
- Source: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (tier: official)
- Quote: "Progressive disclosure is the core design principle that makes Agent Skills flexible and scalable."
- Implication for battery: Battery's 15 skills cost context at the description level. Keep descriptions tight and detail in linked files.

## Subagents and multi-agent

### Orchestrator-worker: a lead agent coordinates and delegates to specialized subagents.
- Source: https://www.anthropic.com/engineering/multi-agent-research-system (tier: official)
- Quote: "a lead agent coordinates the process while delegating to specialized subagents"
- Implication for battery: The 10x-team role skills suggest this shape. Confirm whether roles are subagents with isolated context or personas in one session.

### Each subagent needs an objective, output format, tool guidance, and task boundaries; vague delegation caused duplicate work and gaps.
- Source: https://www.anthropic.com/engineering/multi-agent-research-system (tier: official)
- Quote: "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries."
- Implication for battery: Each battery role handoff needs those four fields written down.

### Multi-agent costs about 15x the tokens of chat, and token usage alone explains 80% of research-eval variance.
- Source: https://www.anthropic.com/engineering/multi-agent-research-system (tier: official)
- Quote: "multi-agent systems use about 15× more tokens than chats"
- Implication for battery: Multi-agent only pays on high-value tasks. Jackson's task value and budget are unknown.

### Domains with shared context or many inter-agent dependencies, such as most coding, are a poor fit for multi-agent today.
- Source: https://www.anthropic.com/engineering/multi-agent-research-system (tier: official)
- Quote: "domains that require all agents to share the same context or involve many dependencies between agents are not a good fit for multi-agent systems today"
- Implication for battery: Battery is a coding harness. Default to one agent with subagents for read-only investigation and review; justify parallel writers separately.

### Counterview: parallel writers make conflicting implicit decisions; share full traces or use a single linear thread.
- Source: https://cognition.com/blog/dont-build-multi-agents (tier: practitioner)
- Quote: "Actions carry implicit decisions, and conflicting decisions carry bad results"
- Implication for battery: Supports keeping implementation single-threaded in battery.

### Flat peer coordination failed (lock bottlenecks, risk aversion); hierarchy with separate planner and worker roles worked better.
- Source: https://cursor.com/blog/scaling-agents (tier: practitioner)
- Quote: "With no hierarchy, agents became risk-averse. They avoided difficult tasks and made small, safe changes instead."
- Implication for battery: If battery ever runs parallel agents, use a hierarchy with a planner, not a shared-state free-for-all.

## Tools

### Test harness output is read by the agent: keep it short, grep-friendly, and avoid context pollution.
- Source: https://www.anthropic.com/engineering/building-c-compiler (tier: official)
- Quote: "The test harness should not print thousands of useless bytes."
- Implication for battery: Write battery check scripts for the agent as reader: one-line pass/fail, ERROR plus reason on one line.

## Evaluation

### Grade outcomes, not the path; rigid step-sequence checks are brittle.
- Source: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (tier: official)
- Quote: "it’s often better to grade what the agent produced, not the path it took"
- Implication for battery: Battery evals should check end state (issue closed, tests pass, PR content) rather than the sequence of tool calls.

### Start with 20-50 tasks drawn from real failures; run capability evals and regression evals separately.
- Source: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (tier: official)
- Quote: "20-50 simple tasks drawn from real failures is a great start"
- Implication for battery: Needs a failure log first. Battery has none yet, so ask Jackson for rubrix's recorded failures.

## Failure modes

### Typical failures seen in practice: overspawning subagents, endless searching, unscoped investigation filling context.
- Source: https://www.anthropic.com/engineering/multi-agent-research-system (tier: official)
- Quote: "Early agents made errors like spawning 50 subagents for simple queries"
- Implication for battery: Add effort and spawn limits to battery's orchestration skills.

## Permissions and safety

### Prompts get approval fatigue (93% accepted); alternatives are sandboxing or a classifier-gated auto mode.
- Source: https://www.anthropic.com/engineering/claude-code-auto-mode (tier: official)
- Quote: "in practice users accept 93% of them anyway"
- Implication for battery: Battery's permission policy should be a deliberate choice among manual, allowlist, sandbox, and auto, set by risk of the task.

### Checkpoints undo local file edits only; remote side effects cannot be rewound and rely on permission rules.
- Source: https://code.claude.com/docs/en/how-claude-code-works (tier: official)
- Quote: "Actions that affect remote systems (databases, APIs, deployments) can't be checkpointed."
- Implication for battery: Battery uses GitHub issues and PRs, which are remote effects. Those steps need explicit permission rules, not reliance on undo.

## Harness practice

### Guides (feedforward) and sensors (feedback) both needed; feedback-only repeats mistakes, feedforward-only never learns if rules worked.
- Source: https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html (tier: practitioner)
- Quote: "Guides (feedforward controls) - anticipate the agent's behaviour and aim to steer it before it acts."
- Implication for battery: Classify each battery file as guide or sensor. Today it is almost all guides.

### Improve the harness when an issue repeats; behavior verification is the weakest area and AI-written tests are not enough.
- Source: https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html (tier: practitioner)
- Quote: "Whenever an issue happens multiple times, the feedforward and feedback controls should be improved"
- Implication for battery: Gives battery an update rule: a repeated failure triggers a control change.

## OpenAI harness engineering (secondhand)

### OpenAI primary post could not be opened. Secondhand via Adobe reading list: treat AGENTS.md as a table of contents, not an encyclopedia.
- Source: https://opensource.adobe.com/ai-repo-harness-guide/READING/ (tier: community)
- Quote: "give Codex a map, not a 1,000-page instruction manual."
- Implication for battery: Consistent with battery's short AGENTS.md. Treat as unverified against OpenAI's own text.

## Foundational research

### ReAct: interleave reasoning traces and actions so actions gather information and reasoning updates the plan.
- Source: https://arxiv.org/abs/2210.03629 (tier: spec-or-research)
- Quote: "generate both reasoning traces and task-specific actions in an interleaved manner"
- Implication for battery: Origin of the loop that harnesses wrap.

## Questions for Jackson (battery goals are unknown; none are assumed)

1. What is battery for: a personal coding harness, a team harness, or a replacement for specific rubrix functions? This sets how much to build.
2. What does done look like for battery itself (a first end-to-end ticket shipped? rubrix retired)? Evals and stopping rules need a target.
3. Supervised or unattended runs? Decides permission mode, Stop hooks, and how strong verification must be.
4. Where does cross-session state live: GitHub issues only, or also a progress artifact? 
5. Are the 10x-team roles meant to be isolated subagents or personas in one session?
6. Which rubrix rules must carry over, and which recorded failures can seed an eval set?
7. Token and cost budget, since multi-agent runs cost roughly 15x a chat?
8. Which rules are non-negotiable and belong in hooks rather than instructions?
