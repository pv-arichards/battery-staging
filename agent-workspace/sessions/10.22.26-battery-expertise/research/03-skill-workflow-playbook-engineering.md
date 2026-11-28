# Skill engineering and workflow/playbook engineering: research for battery-harness

Run date: 2026-10-22. Model: Sonnet (relaunched per user request). Every quote below was returned by WebFetch this session from the URL shown. Caveat: WebFetch runs the page through a small summarizer model, so quotes are as returned, with Markdown formatting stripped. Where a page was long, I read the first ~100,000 characters and, for hooks-guide, memory and plugin-evals, grepped the saved full text. The last ~10,700 characters of the sub-agents page were not read.

Tiers: official = Anthropic docs/engineering; spec-or-research = agentskills.io open spec and its guides. No practitioner or community sources were used.

Pages opened: platform.claude.com Skills overview and best practices; agentskills.io specification, best-practices, evaluating-skills, optimizing-descriptions; anthropic.com engineering (Equipping agents..., Building effective agents); code.claude.com skills, sub-agents, hooks-guide, features-overview, plugins overview, workflows, memory, plugin-evals; claude.com blog (steering Claude Code). Failed to open: none.

## A. How skills work

### A1. Three-level progressive disclosure
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Quote: "until a Skill is triggered, only its name and description occupy context."
- Tier: official
- Implication: Descriptions are the always-on cost, the body loads on trigger, bundled files load only when read. Battery's 15 skills each pay the description cost every turn.

### A2. Budget numbers from the open spec
- URL: https://agentskills.io/specification
- Quote: "Instructions (< 5000 tokens recommended): The full SKILL.md body is loaded when the skill is activated"
- Tier: spec-or-research
- Implication: The same spec says keep SKILL.md under 500 lines. Local fact (Read): `10x-team/SKILL.md` is 525 lines, over that line guideline.

### A3. Frontmatter contract
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Quote: "The `description` must include both what the Skill does and when Claude should use it."
- Tier: official
- Implication: `name` max 64 lowercase/digits/hyphens; description max 1,024 chars. The agentskills spec adds that `name` must match the parent directory. Battery's copies satisfy this by directory name.

### A4. Claude Code listing truncation
- URL: https://code.claude.com/docs/en/skills
- Quote: "Put the key use case first: the combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing to reduce context usage."
- Tier: official
- Implication: Lead each description with the trigger. Same page: the listing budget scales at 1% of the context window and drops descriptions from least-used skills first.

### A5. Skills in the listing are a per-turn tax
- URL: https://code.claude.com/docs/en/skills
- Quote: "Every skill in the skill listing adds to your context on every turn, whether or not Claude ever uses it."
- Tier: official
- Implication: Prune role skills that never fire. `/skill-doctor` and `/doctor` measure cost and use.

### A6. Invoked skill content lifecycle
- URL: https://code.claude.com/docs/en/skills
- Quote: "Claude Code does not re-read the skill file on later turns, so write guidance that should apply throughout a task as standing instructions rather than one-time steps."
- Tier: official
- Implication: Write phase skills as standing rules, not "step 1 only" prose. After compaction only the first 5,000 tokens of each invoked skill are kept, so put critical rules at the top.

### A7. Security
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Quote: "Treat like installing software"
- Tier: official
- Implication: Battery copies skills from two third-party sources (10x-Team, supermatt). Audit their bundled files once and record the audit.

## B. Authoring principles

### B1. Concision
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "The context window is a public good."
- Tier: official
- Implication: Test each paragraph with "does Claude get this wrong without it?" Same page: default assumption is that Claude is already very smart.

### B2. Degrees of freedom
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "Match the level of specificity to the task's fragility and variability."
- Tier: official
- Implication: Fragile steps (merge, label changes, ship) get exact scripts; judgment steps (design review) get heuristics. This is the decision rule for what becomes a script or hook versus prose.

### B3. Descriptions: third person versus imperative (tension)
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "The description is injected into the system prompt, and inconsistent point-of-view can cause discovery problems."
- Tier: official
- Implication: Platform doc says third person. agentskills.io says (B4) to frame as an instruction. Pick one convention for the whole library and eval it. The copied role skills use "You MUST use this for ..." (second person, forceful), matching neither guide exactly.

### B4. Imperative, intent-focused, pushy descriptions
- URL: https://agentskills.io/skill-creation/optimizing-descriptions
- Quote: "Frame the description as an instruction to the agent: \"Use this skill when...\" rather than \"This skill does...\""
- Tier: spec-or-research
- Implication: Also says list contexts where the user does not name the domain. Descriptions carry the whole triggering burden.

### B5. Overlapping descriptions misroute
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "If descriptions are vague or overlap, Claude may load the wrong skill or miss one that would help."
- Tier: official
- Implication: Local fact: `sde`, `senior-engineer`, `staff-engineer` descriptions all cover coding, review and debugging. Expect routing collisions; test with near-miss queries.

### B6. One level deep, and say when to load
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "Keep references one level deep from `SKILL.md`."
- Tier: official
- Implication: Companion rule from agentskills.io best-practices: "Read `references/api-errors.md` if the API returns a non-200 status code" beats a generic "see references/". Name the trigger for each reference file.

### B7. Scripts for determinism and cost
- URL: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Quote: "Claude can run this script without loading either the script or the PDF into context."
- Tier: official
- Implication: Same post: "because code is deterministic, this workflow is consistent and repeatable." Repeated generated helper code across runs is the signal to bundle a script (agentskills best-practices).

### B8. Gotchas sections
- URL: https://agentskills.io/skill-creation/best-practices
- Quote: "The highest-value content in many skills is a list of gotchas"
- Tier: spec-or-research
- Implication: Every correction Jackson makes to an agent becomes one line in the owning skill's Gotchas. Keep them in SKILL.md, not a reference file.

### B9. Explain the why
- URL: https://agentskills.io/skill-creation/evaluating-skills
- Quote: "Models follow instructions more reliably when they understand the purpose."
- Tier: spec-or-research
- Implication: Page contrasts reasoning-based instructions with rigid ALWAYS/NEVER. Applies to the "You MUST" style in the inherited skills. Hard rules that must hold belong in hooks, not louder prose (see D3).

### B10. Coherent units
- URL: https://agentskills.io/skill-creation/best-practices
- Quote: "Skills scoped too narrowly force multiple skills to load for a single task, risking overhead and conflicting instructions."
- Tier: spec-or-research
- Implication: Twelve role skills plus an orchestrator is a granularity question to evaluate, not assume.

### B11. Ground skills in real expertise
- URL: https://agentskills.io/skill-creation/best-practices
- Quote: "Effective skills are grounded in real expertise."
- Tier: spec-or-research
- Implication: Mine battery's own artifacts (past PR review comments, incident notes, rubrix failure catalog) rather than generating generic skills. Anthropic's post says the same: capture successful approaches and common mistakes from real runs.

### B12. Test across models
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "What works perfectly for Opus might need more detail for Haiku."
- Tier: official
- Implication: Battery runs agents at Sonnet; evaluate skills at the model each phase actually uses.

## C. Evaluating skills

### C1. Evals before documentation
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "Create evaluations BEFORE writing extensive documentation."
- Tier: official
- Implication: Five steps: find gaps without the skill, build three scenarios, baseline, write minimal instructions, iterate. Checklist asks for at least three evals.

### C2. With-skill versus without-skill baseline
- URL: https://agentskills.io/skill-creation/evaluating-skills
- Quote: "The core pattern is to run each test case twice: once with the skill and once without it (or with a previous version)."
- Tier: spec-or-research
- Implication: Use the pre-edit copy as baseline for the edited 10x-Team skills. Drop assertions that pass in both arms; they measure nothing.

### C3. Description trigger evals
- URL: https://agentskills.io/skill-creation/optimizing-descriptions
- Quote: "Aim for about 20 queries: 8-10 that should trigger and 8-10 that shouldn't."
- Tier: spec-or-research
- Implication: Run each query about 3 times, split ~60/40 train/validation to avoid overfitting, favor near-miss negatives. This is the test for the overlap risk in B5.

### C4. Tooling in Claude Code
- URL: https://code.claude.com/docs/en/plugin-evals
- Quote: "A grader is a pass/fail check on what Claude produced, such as a regex over the reply, whether a particular tool was called, or a rubric that a second model judges the reply against."
- Tier: official
- Implication: `claude plugin eval` is for plugins; `tool_used: Skill` grader measures trigger rate. If battery stays a repo (not a plugin) the skill-creator plugin or a hand-rolled `claude -p` loop is the path. Evals cost real model calls.

### C5. Iterate with Claude A and Claude B
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "Claude A identifies agent needs, you provide domain expertise, Claude B reveals gaps through real usage"
- Tier: official
- Implication: Author in one session, test in a fresh session with the skill loaded, bring observed failures back. Read execution traces, not just outputs.

## D. Composing features into playbooks

### D1. Which feature for which job
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "You paste the same playbook or multi-step procedure into chat for the third time"
- Tier: official
- Implication: The documented trigger for "capture it as a skill". Same table: repeated convention mistake -> CLAUDE.md; same data from a blocked source -> MCP; side-task output flood -> subagent; must happen every time -> hook; second repo needs it -> plugin. Use this table as battery's decision rule.

### D2. Advisory versus deterministic
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "An instruction like \"never edit `.env`\" in CLAUDE.md or a skill is a request, not a guarantee."
- Tier: official
- Implication: Gates that must hold (tests green before ship, no secrets, label state) go in PreToolUse/Stop hooks or scripts. Blog (https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more) agrees: "A real guardrail needs to be deterministic".

### D3. Rule skipped by a skill: move to a hook, or scope hook to skill
- URL: https://code.claude.com/docs/en/skills
- Quote: "move the rule into a hook."
- Tier: official
- Implication: Page text: "Claude skipped a rule that must hold every time: move the rule into a hook." A hook can live in the skill's `hooks` frontmatter and applies from invocation to session end.

### D4. Hooks: exit codes and layering
- URL: https://code.claude.com/docs/en/hooks-guide
- Quote: "Exit 2: write a reason to stderr."
- Tier: official
- Implication: Exit 2 on PreToolUse blocks and feeds the reason back; exit 0 does not approve. Hooks merge across sources (all fire); multiple PreToolUse results resolve most-restrictive-wins (deny, defer, ask, allow). Some events cannot be blocked, so check the per-event table before relying on one.

### D5. CLAUDE.md is context, not config
- URL: https://code.claude.com/docs/en/memory
- Quote: "Claude treats them as context, not enforced configuration."
- Tier: official
- Implication: Target under 200 lines; contradictory instructions get picked arbitrarily; path-scoped rules via `.claude/rules/`. `/doctor prompt-audit` audits instruction files and skills.

### D6. CLAUDE.md importing AGENTS.md is a documented pattern
- URL: https://code.claude.com/docs/en/memory
- Quote: "Your `CLAUDE.md`, with `AGENTS.md` included through the import"
- Tier: official
- Implication: Battery's one-line `CLAUDE.md` (`@AGENTS.md`) matches this. Page notes imports do not reduce context cost; imported files load at launch.

### D7. Skill vs subagent, and combining
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "A subagent can preload specific skills (`skills:` field). A skill can run in isolated context using `context: fork`."
- Tier: official
- Implication: Role skills (cto, dba, qa) could be subagents with preloaded skills when isolation is wanted, or stay skills when their output must stay visible. Subagents get a fresh context and return a summary.

### D8. Side-effect skills should be user-only
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "Use `disable-model-invocation: true` for skills with side effects. This saves context and ensures they run only when you name them."
- Tier: official
- Implication: Local fact: battery's `implement` and `ship-pr` already set this. The 12 role skills do not, so all 12 descriptions load every turn.

### D9. Same names layer and override
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "Plugin skills are namespaced"
- Tier: official
- Implication: Page: skills override by name (managed > user > project); plugin skills are namespaced (`/plugin:skill`), so both repo copies and enabled plugin originals can be listed at once. Inference: AGENTS.md's "use the edited copies" is advice only; if the plugins stay enabled their descriptions still load.

### D10. Dynamic workflows move the plan into code
- URL: https://code.claude.com/docs/en/workflows
- Quote: "A workflow moves the plan into code."
- Tier: official
- Implication: Subagents and skills: Claude decides turn by turn, results in context. Workflow: script decides, intermediate results in script variables, only the final answer returns. Use for fan-out, audits, cross-checked research. The 7-phase 10x-team flow is skill prose today.

### D11. Workflow limits that shape playbook design
- URL: https://code.claude.com/docs/en/workflows
- Quote: "For sign-off between stages, run each stage as its own workflow"
- Tier: official
- Implication: No mid-run user input, so human approval gates must sit between workflow runs. Up to 1,000 agents per run, 16 concurrent by default. Saved workflows live in `.claude/workflows/` (project, shared) and run as `/name`; `/workflow-authoring` is the script reference.

### D12. When a plugin is warranted
- URL: https://code.claude.com/docs/en/plugins
- Quote: "Use a plugin when you want several skills, subagents, hooks, or MCP servers packaged as one unit."
- Tier: official
- Implication: Also: an enabled plugin's skill descriptions load every turn even when unused. Battery as a repo needs no plugin until a second repo or a team needs it.

### D13. Simplest solution first; gates
- URL: https://www.anthropic.com/engineering/building-effective-agents
- Quote: "we recommend finding the simplest solution possible, and only increasing complexity when needed."
- Tier: official
- Implication: Same post defines workflows as "predefined code paths" and prompt chaining with programmatic "gate" checks between steps. Matches a phase pipeline with machine-checked exits.

### D14. Build the setup over time
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "A repeated mistake or a recurring review comment is a CLAUDE.md edit, not a one-off correction in chat."
- Tier: official
- Implication: Feature-per-trigger growth, not a big up-front design. Fits Andre's build-in-vetted-partitions rule.

## Local observations (Read, no edits)
- `battery-harness/CLAUDE.md` is `@AGENTS.md`; AGENTS.md is short (issue tracker, labels, domain docs, edited-skills note).
- `.claude/skills/`: 15 skills. 12 role skills (descriptions "You MUST use this for ...", no `disable-model-invocation`), `10x-team` (525 lines), `implement` and `ship-pr` (user-only, 40 and 26 lines).
- No hooks, evals, workflows, scripts, or `.claude/rules/` observed in the harness yet.

## Open questions for Jackson
1. What are battery's goals and done conditions? None are known; nothing here assumes them.
2. Which 5-10 jobs repeat enough to be playbooks (D1 trigger: pasted a third time)?
3. For each, who invokes: Jackson by slash command, or model auto-trigger?
4. Which rules must hold every time (tests green, label state, no secrets, PR merge conditions) and so need hooks or scripts rather than prose?
5. Do the 12 role skills stay auto-triggering, become user-only, or become subagents?
6. Do the original plugins (10x-Team, supermatt) stay enabled alongside the repo copies?
7. Are dynamic workflows available on Jackson's plan, and is the 7-phase flow meant to become a script?
8. Which rubrix behaviors (hooks, failure catalog, rules) carry over to battery, and which are retired?
9. Eval budget: which models, and how many cases per skill? Does Jackson want trigger evals?
10. Single repo only, or will battery be distributed to a team as a plugin?
