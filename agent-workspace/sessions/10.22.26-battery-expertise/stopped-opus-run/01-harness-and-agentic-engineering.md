# 01 — Harness engineering and agentic AI engineering

Session: 10.22.26-battery-expertise. Research partition 01 of the battery expertise run.
Target: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness`. It was read only. Nothing in it was edited.

## How to read this report

- Every finding has the exact URL, a verbatim quote under 40 words, a source tier, and what it means for battery.
- **Extraction method** is listed per finding, because the quotes did not all come back the same way:
  - **raw**: I saw the page's raw markdown (the WebFetch tool returned it in full, or I grepped the saved full text). The quote is copied directly.
  - **extracted**: WebFetch's small summarizer model pulled the sentence out of the page. It was asked for exact sentences, but I did not see the surrounding raw text. Treat these as UNCHECKED until an independent agent re-fetches them and writes a receipt to `checks/`.
- Tiers: official (vendor docs, vendor engineering posts), spec-or-research (arXiv, research labs), practitioner (recognized individual or org guide), community.
- Battery facts quoted in the implications come from files I read this session: `CLAUDE.md`, `AGENTS.md`, `README.md`, `.claude/settings.local.json`, `docs/agents/*.md`, and the frontmatter and line counts of all 15 `SKILL.md` files.

## Battery today (what I read)

- `CLAUDE.md` is one line: `@AGENTS.md`.
- `AGENTS.md` covers four things: the issue tracker (GitHub issues in `pv-arichards/battery`, specs in `docs/specs/`), triage labels, domain docs (single context: `GLOSSARY.md` plus `docs/adr/`), and "use the edited skill copies".
- `README.md` holds one line: `# battery`.
- `.claude/settings.local.json` holds one setting: `claudeMdExcludes` for the parent `jackson-richards/CLAUDE.md`.
- `.claude/skills/` has 15 skills, 2,566 lines in all:
  - 12 role skills (cto, dba, devops-engineer, engineering-manager, principal-architect, product-manager, qa-engineer, sde, security-engineer, senior-engineer, sre, staff-engineer). Each is 150 to 200 lines.
  - `10x-team`, which is 525 lines.
  - `implement` (40 lines) and `ship-pr` (26 lines). Both set `disable-model-invocation: true`.
- Every role skill and `10x-team` has a description that starts "You MUST use this...". All of them can be invoked by the model.
- No hooks, no permission rules, no subagent definitions (`.claude/agents/`), no workflows, no progress or state file, no tests or evals.
- `docs/agents/domain.md` points to `/domain-modeling`, `/triage`, `/wayfinder` and `/improve-architecture`. None of these exist in battery's `.claude/skills/`. [Inference] Those references resolve only if plugins supply them.

---

## A. What a harness is

### A1. The harness is the layer around the model
- URL: https://code.claude.com/docs/en/how-claude-code-works
- Quote: "Claude Code is the layer around the model that provides the tools and manages the context the model sees. This surrounding layer is what the term agentic harness refers to."
- Tier: official · Method: raw
- Implication: A harness has two jobs: tools and context. Battery today is almost all context (AGENTS.md plus skills). It configures no tools, permissions, hooks or verification. So "building battery" means deciding what to add to the tools and control side, not just writing more prose.

### A2. The loop is gather, act, verify
- URL: https://code.claude.com/docs/en/how-claude-code-works
- Quote: "When you give Claude a task, it works through three phases: **gather context**, **take action**, and **verify results**."
- Tier: official · Method: raw
- Implication: Each phase of battery's 10x-team flow should name its verify step: what check produces pass or fail. If a phase has no check, it has no verify step.

### A3. The SDK is the same harness as a library
- URL: https://code.claude.com/docs/en/agent-sdk/overview
- Quote: "The Agent SDK gives you the same tools, agent loop, and context management that power Claude Code, programmable in Python and TypeScript."
- Tier: official · Method: raw
- Implication: Battery can start as Claude Code configuration (`.claude/`). If it later needs to run headless or embedded, the SDK loads the same `.claude/` skills, commands and memory. That path does not need a rewrite.

### A4. Claude can write a task-specific harness
- URL: https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code/
- Quote: "Claude can now write its own harness on the fly, custom-built for the task at hand."
- Tier: official · Method: extracted
- Implication: Battery does not have to hard-code every orchestration. It can ship templates and a quality pattern, and let Claude write the run script for each task.

## B. Workflows vs agents, and who holds the plan

### B1. The definitions
- URL: https://www.anthropic.com/engineering/building-effective-agents
- Quote: "Workflows are systems where LLMs and tools are orchestrated through predefined code paths."
- Tier: official · Method: extracted
- Implication: Battery's 7-phase 10x-team flow is described as a workflow. But it lives in a skill that Claude interprets, so it is not a predefined code path (see B3).

### B2. Start simple
- URL: https://www.anthropic.com/engineering/building-effective-agents
- Quote: "We recommend finding the simplest solution possible, and only increasing complexity when needed."
- Tier: official · Method: extracted
- Implication: [Judgment] Twelve role personas plus a 525-line orchestrator is a lot of up-front complexity. Each role should earn its place against a goal Jackson names.

### B3. Skills leave Claude holding the plan; workflows put it in code
- URL: https://code.claude.com/docs/en/workflows
- Quote: "A workflow moves the plan into code. With subagents, skills, and agent teams, Claude is the orchestrator: it decides turn by turn what to spawn or assign next"
- Tier: official · Method: raw
- Implication: Battery's phase gates are skill text, so Claude decides whether to follow them. If Jackson needs the phases enforced every time, they have to move into a saved workflow (`.claude/workflows/`) or into hooks.

### B4. Workflows cost more and suit high-value work
- URL: https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code/
- Quote: "dynamic workflows often use more tokens and are best suited for complex, high value tasks."
- Tier: official · Method: extracted
- Implication: Battery should name which tasks get a workflow and which run in the plain loop. Without that rule, every ticket pays the multi-agent token cost.

## C. Long-running and multi-session harnesses

### C1. The core problem
- URL: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Quote: "they must work in discrete sessions, and each new session begins with no memory of what came before."
- Tier: official · Method: extracted
- Implication: Battery has no state artifact that carries over between sessions. It has no progress file, no feature or status list, and no startup routine. GitHub issues could hold that state, but battery does not yet say that they do.

### C2. Keep the feature list in JSON and only change a status field
- URL: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Quote: "We prompt coding agents to edit this file only by changing the status of a passes field"
- Tier: official · Method: extracted
- Implication: If battery tracks done-ness, it should be a narrow structured field (an issue label or a JSON `passes`) that the agent can flip. It should not be prose the agent can rewrite.

### C3. A named failure mode: declaring done too early
- URL: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Quote: "Claude marks features as done prematurely."
- Tier: official · Method: extracted
- Implication: `ship-pr` closes issues once CI is green. A gate should check that the work meets the spec before an issue closes, and the agent that did the work should not be the one checking it (see F2 and F3).

### C4. The startup routine
- URL: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Quote: "Read the git logs and progress files to get up to speed on what was recently worked on."
- Tier: official · Method: extracted
- Implication: Battery needs a defined session-start step. It could be a SessionStart hook or a first skill step that reads git log, open issues and progress. Rubrix used a handoff file for this, and battery has nothing in its place yet.

### C5. The first context window sets up; later windows iterate
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "Use the first context window to set up a framework (write tests, create setup scripts), then use future context windows to iterate on a todo-list."
- Tier: official · Method: raw (grepped from saved full text)
- Implication: This suggests two entry modes: an initializer run that sets up the repo, then incremental runs. The 10x-team flow could map its early phases to the initializer.

### C6. Git as the state log
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "Git provides a log of what's been done and checkpoints that can be restored."
- Tier: official · Method: raw
- Implication: Battery already uses gh and PRs. It can lean on commits plus issues for cross-session state instead of a separate memory vault like rubrix.

## D. Context engineering (the instruction layer)

### D1. The goal
- URL: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Quote: "finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome."
- Tier: official · Method: extracted
- Implication: Battery should be judged by how much it leaves out as well as by what it covers.

### D2. Performance drops as context grows
- URL: https://www.trychroma.com/research/context-rot
- Quote: "Across all experiments, model performance consistently degrades with increasing input length."
- Tier: spec-or-research · Method: extracted
- Implication: Every always-loaded line has a cost. This backs keeping AGENTS.md and the skill descriptions short.

### D3. Information in the middle gets lost
- URL: https://arxiv.org/abs/2307.03172
- Quote: "significantly degrades when models must access relevant information in the middle of long contexts"
- Tier: spec-or-research · Method: extracted
- Implication: In long skills like the 525-line `10x-team`, rules buried mid-file are the ones most likely to be missed. Critical gates belong near the top, or in a separate file loaded when needed.

### D4. CLAUDE.md is context, not enforcement
- URL: https://code.claude.com/docs/en/memory
- Quote: "Claude treats them as context, not enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead."
- Tier: official · Method: raw (grepped from saved full text)
- Implication: This is the main lesson from rubrix. A rule that must hold has to be a hook or a permission rule, not a line in AGENTS.md.

### D5. Size target
- URL: https://code.claude.com/docs/en/memory
- Quote: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."
- Tier: official · Method: raw
- Implication: Battery's AGENTS.md is lean now. Keep it that way as goals get added.

### D6. How AGENTS.md loads
- URL: https://code.claude.com/docs/en/memory
- Quote: "By default, Claude reads `AGENTS.md` only when you have no `CLAUDE.md` in your working directory or above it."
- Tier: official · Method: raw
- Implication: Battery's `CLAUDE.md` contains `@AGENTS.md`, which is the documented import pattern, so AGENTS.md loads even though a CLAUDE.md exists. The parent `jackson-richards/CLAUDE.md` is excluded in `settings.local.json`. That file is local and not committed, so [Inference] a teammate's clone would not get the exclusion.

### D7. AGENTS.md as a map (secondary source; primary page blocked)
- URL: https://opensource.adobe.com/ai-repo-harness-guide/READING/
- Quote: "So instead of treating AGENTS.md as the encyclopedia, we treat it as the table of contents."
- Tier: practitioner · Method: extracted. Adobe's guide attributes this line to OpenAI's "Harness engineering" post. openai.com returned 403 on three URL variants, so I could not confirm it on OpenAI's page. Treat it as secondary.
- Implication: Battery's AGENTS.md already works as a table of contents (four pointers to `docs/agents/`). Keep that shape.

## E. Skill engineering

### E1. Only the description loads up front
- URL: https://code.claude.com/docs/en/skills
- Quote: "skill descriptions are loaded into context so Claude knows what's available, but full skill content only loads when invoked."
- Tier: official · Method: extracted (targeted second fetch asking for verbatim text)
- Implication: The description is the only text that decides when a skill triggers. Battery's 13 model-invocable descriptions are its routing table.

### E2. 500-line ceiling
- URL: https://code.claude.com/docs/en/skills
- Quote: "Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files."
- Tier: official · Method: extracted
- Implication: `10x-team/SKILL.md` is 525 lines, which is over the documented guideline. Each phase could move into its own supporting file.

### E3. Overlapping descriptions cause misrouting
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "If descriptions are vague or overlap, Claude may load the wrong skill or miss one that would help."
- Tier: official · Method: raw
- Implication: `sde` ("hands-on coding... fixing bugs"), `senior-engineer` ("debugging complex issues... code review") and `staff-engineer` ("code quality standards") overlap. [Inference] Routing between them will be inconsistent.

### E4. "You MUST" language overtriggers on current models
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "If your prompts were designed to reduce undertriggering on tools or skills, these models might now overtrigger. The fix is to soften any aggressive language."
- Tier: official · Method: raw
- Implication: All 13 battery descriptions start "You MUST use this...". The doc gives this exact pattern as the overtriggering case, so the descriptions should be rewritten as "Use when...".

### E5. Progressive disclosure
- URL: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Quote: "At startup, the agent pre-loads the name and description of every installed skill into its system prompt."
- Tier: official · Method: extracted
- Implication: Every model-invocable skill costs tokens in every session. Role skills that are rarely used could be user-invoked only (`disable-model-invocation: true`), the way `implement` and `ship-pr` already are.

### E6. Build skills from observed gaps
- URL: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Quote: "This process will help you discover what context Claude actually needs, instead of trying to anticipate it upfront."
- Tier: official · Method: extracted
- Implication: [Judgment] The 12 roles were copied in up front. A better order is to run battery on real tickets, see where it fails, and keep or cut roles based on that.

## F. Enforcement and verification

### F1. Guardrails belong in hooks
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "An instruction like \"never edit `.env`\" in CLAUDE.md or a skill is a request, not a guarantee. A `PreToolUse` hook that blocks the edit is enforcement."
- Tier: official · Method: raw
- Implication: Battery has no hooks. Any "never" rule Jackson carries over from rubrix needs a hook or a deny rule to become real.

### F2. Without a check, you are the verifier
- URL: https://code.claude.com/docs/en/best-practices
- Quote: "Claude stops when the work looks done. Without a check it can run, \"looks done\" is the only signal available, and you become the verification loop"
- Tier: official · Method: raw
- Implication: Every battery phase needs a runnable pass or fail signal. A Stop hook or a `/goal` condition can make the stop wait on that signal.

### F3. Separate the grader from the worker, and limit what the reviewer flags
- URL: https://code.claude.com/docs/en/best-practices
- Quote: "A reviewer prompted to find gaps will usually report some, even when the work is sound, because that is what it was asked to do."
- Tier: official · Method: raw
- Implication: Battery's review step should use a fresh-context subagent. It should only flag gaps that affect correctness or the requirements, so the team does not over-engineer.

### F4. Self-preference bias
- URL: https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code/
- Quote: "**Self-preferential bias** refers to Claude's tendency to prefer its own results or findings, especially when asked to verify or judge them against a rubric."
- Tier: official · Method: extracted
- Implication: This supports Jackson's existing rule that a separate agent checks the work and leaves a receipt. Battery should encode that rule in its own files.

### F5. The verifier has to be nearly perfect
- URL: https://www.anthropic.com/engineering/building-c-compiler
- Quote: "So it's important that the task verifier is nearly perfect, otherwise Claude will solve the wrong problem."
- Tier: official · Method: extracted
- Implication: Battery's quality depends on how good its checks are (tests, spec acceptance criteria), not on how many personas it has.

### F6. Permission rules are evaluated in a fixed order
- URL: https://code.claude.com/docs/en/permissions
- Quote: "Rules are evaluated in order: deny, then ask, then allow. The first match in that order determines the outcome, and rule specificity doesn't change the order."
- Tier: official · Method: raw (grepped)
- Implication: A committed `.claude/settings.json` with deny rules (for example `git push --force`, or writes to `.env`) is the cheapest hard guardrail battery can add.

### F7. Hook `if` filters are best-effort
- URL: https://code.claude.com/docs/en/hooks
- Quote: "Because the `if` filter is best-effort, use the permission system rather than a hook to enforce a hard allow or deny."
- Tier: official · Method: extracted. Only the first 100k of 273k characters were read, and the Stop decision-control section was cut off.
- Implication: Use permissions for hard allow or deny, and hooks for checks and feedback. Do not build a security boundary out of hook matchers alone.

### F8. Rule-based feedback beats LLM-as-judge
- URL: https://claude.com/blog/building-agents-with-the-claude-agent-sdk
- Quote: "The best form of feedback is providing clearly defined rules for an output, then explaining which rules failed and why."
- Tier: official · Method: extracted
- Implication: Battery's checks should be deterministic where they can be (lint, tests, schema checks), with model review layered on top.

## G. Multi-agent and subagents

### G1. Why multi-agent works
- URL: https://www.anthropic.com/engineering/multi-agent-research-system
- Quote: "Multi-agent systems work mainly because they help spend enough tokens to solve the problem."
- Tier: official · Method: extracted
- Implication: Roles are a way to spend more tokens. Battery should decide where that spend pays off.

### G2. Coding parallelizes less than research
- URL: https://www.anthropic.com/engineering/multi-agent-research-system
- Quote: "most coding tasks involve fewer truly parallelizable tasks than research"
- Tier: official · Method: extracted
- Implication: [Inference] For battery's coding phases, run one worker at a time and put the parallel agents on research and review.

### G3. What to put in a delegation brief
- URL: https://www.anthropic.com/engineering/multi-agent-research-system
- Quote: "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries."
- Tier: official · Method: extracted
- Implication: If battery's roles become subagents (`.claude/agents/`), each definition should carry these four parts.

### G4. Workers save artifacts and return references
- URL: https://www.anthropic.com/engineering/multi-agent-research-system
- Quote: "Subagents call tools to store their work in external systems, then pass lightweight references back to the coordinator."
- Tier: official · Method: extracted
- Implication: Specs in `docs/specs/` and ADRs in `docs/adr/` already fit this pattern. Battery's phases can pass file paths between agents instead of pasting full text.

### G5. Subagents start fresh
- URL: https://code.claude.com/docs/en/sub-agents
- Quote: "Each subagent starts with a fresh, isolated context window."
- Tier: official · Method: extracted
- Implication: Role skills run inside the main context and add to it. Subagents keep that work isolated. These are different mechanisms, and battery has to choose one per role.

### G6. When not to delegate
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Quote: "For simple tasks, sequential operations, single-file edits, or tasks where you need to maintain context across steps, work directly rather than delegating."
- Tier: official · Method: raw
- Implication: Battery's routing rule should say when to skip the team.

## H. Tools and the agent-computer interface

### H1. Tools are a contract
- URL: https://www.anthropic.com/engineering/writing-tools-for-agents
- Quote: "Tools are a new kind of software which reflects a contract between deterministic systems and non-deterministic agents."
- Tier: official · Method: extracted
- Implication: The gh command recipes in `docs/agents/issue-tracker.md` work as battery's tool contract. A script or skill could wrap the long `jq` pipelines so the agent calls them the same way each time.

### H2. Interface design changes agent performance
- URL: https://arxiv.org/abs/2405.15793
- Quote: "SWE-agent's custom agent-computer interface (ACI) significantly enhances an agent's ability to create and edit code files"
- Tier: spec-or-research · Method: extracted
- Implication: Tool and output design is a performance lever, not a side detail.

### H3. Keep tool output small and easy to grep
- URL: https://www.anthropic.com/engineering/building-c-compiler
- Quote: "The test harness should not print thousands of useless bytes."
- Tier: official · Method: extracted
- Implication: Any test or check script battery adds should print short, grep-friendly results.

## I. Evaluating the harness

### I1. Start with real failures
- URL: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Quote: "In reality, 20-50 simple tasks drawn from real failures is a great start."
- Tier: official · Method: extracted
- Implication: Rubrix's failure catalog is a ready source of eval tasks for battery.

### I2. pass^k measures consistency
- URL: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Quote: "measures the probability that all k trials succeed."
- Tier: official · Method: extracted
- Implication: A harness should be judged on whether it behaves the same way across runs (pass^k), not just whether it can succeed once (pass@k).

### I3. Prefer deterministic graders
- URL: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Quote: "choosing deterministic graders where possible, LLM graders where necessary or for additional flexibility"
- Tier: official · Method: extracted
- Implication: This fits Jackson's fail-closed rule. Code graders come first.

### I4. Write evaluators for errors you have actually seen
- URL: https://hamel.dev/blog/posts/evals-faq/
- Quote: "Write evaluators for errors you discover, not errors you imagine."
- Tier: practitioner · Method: extracted
- Implication: [Judgment] Battery should not build rules up front for failures nobody has seen yet.

---

## Pages that failed to open
- https://openai.com/index/harness-engineering/ returned HTTP 403 through WebFetch and through curl with a browser user agent.
- https://openai.com/en/index/harness-engineering/ returned HTTP 403.
- https://openai.com/blog/harness-engineering returned HTTP 403.
- https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf downloaded as binary, but no PDF text extractor is installed (`pdftotext` and `pdftoppm` are both missing). Nothing was quoted from it.
- https://code.claude.com/docs/en/hooks opened, but only the first 100k of 273k characters were read. The Stop decision-control section was not read.

## Questions for Jackson (done conditions are unknown)
1. What is battery for: WLU work, personal projects, or a general harness that teammates install? This decides whether config is committed or local, and whether it ships as a plugin.
2. Who runs it: Jackson in interactive sessions, or unattended runs (`claude -p`, CI, scheduled)? Unattended runs need hard gates (hooks, deny rules, `/goal`). Interactive runs can rely on Jackson more.
3. What does "done" mean for one battery run: issue closed, PR merged and green, or the spec's acceptance criteria verified by a separate agent? This decides the verifier design and whether `ship-pr` closes issues on its own.
4. Which rubrix never/always rules must carry over, and which must be enforced in code? This decides the hook and permission set.
5. Are the 12 roles required, or open to change? Overlap, "You MUST" descriptions and the 525-line orchestrator all argue for cutting or merging.
6. Do roles run as skills (shared context) or subagents (isolated context)? This changes context cost, tool restriction and how verification is separated.
7. Where does state live between sessions: GitHub issues only, or also a progress file or JSON feature list? This decides the startup routine and the anti-premature-done design.
8. How much token spend is acceptable per ticket? This decides when workflows and multi-agent fan-out are allowed.
9. How will battery itself be evaluated: a task set drawn from rubrix's failure catalog, with pass^k? This decides whether an eval harness is part of v1.
10. Should `/triage`, `/wayfinder`, `/domain-modeling` and `/improve-architecture`, which `docs/agents/domain.md` mentions, be part of battery? They are referenced but not present.
