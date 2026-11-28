# 03 — Skill engineering and workflow/playbook engineering

Research date: 2026-10-22. Scope: how Agent Skills work, how to author and evaluate them, and how Claude Code combines skills, subagents, hooks, plugins, output styles, CLAUDE.md, rules and workflows into repeatable playbooks. The target is `battery-harness`, which was read only and not edited.

Method: every quote below was copied from a page opened this session. Pages were opened with WebFetch, or downloaded with curl as raw markdown or HTML and then grepped. Labels follow the project rule: **[Sourced]** means a quote from an opened page, **[Inference]** means reasoning from named sources, and **[Judgment]** means opinion.

## Battery facts these findings are measured against (read this session, local files)

- `CLAUDE.md` contains only `@AGENTS.md`. `AGENTS.md` (635 bytes) points to `docs/agents/{issue-tracker,triage-labels,domain}.md` and tells Claude to use the edited copies in `.claude/skills/`, not the plugin originals.
- There are 15 skills under `.claude/skills/`. `10x-team/SKILL.md` is **525 lines and 4,384 words**. The 12 role skills run 150–200 lines each. `implement` is 40 lines and `ship-pr` is 26.
- All 13 10x-Team descriptions start with **"You MUST use this…"**, which is second person. They are copied word for word from the `10x-Team` plugin, and that plugin's skills (`10x-Team:cto` and the rest) are also listed in this machine's skill listing.
- `implement` and `ship-pr` set `disable-model-invocation: true`. `implement` still calls the plugin skills `supermatt:tdd`, `supermatt:qa` and `supermatt:code-review`, so it depends on the supermatt plugin being installed.
- Missing from the repo: bundled `scripts/`, `references/`, evals, hooks, a committed `settings.json`, rules and subagent definitions. `.claude/settings.local.json` is gitignored and holds only `claudeMdExcludes`.
- No battery skill name collides with `~/.claude/skills/`. Checked with `ls` this session.

---

## A. Skill anatomy and progressive disclosure

**A1. Metadata is the only always-on cost** — official
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Quote: "This lightweight approach means you can install many Skills without context penalty: until a Skill is triggered, only its name and description occupy context."
- Implication: Battery can hold many skills cheaply, but only if each one's name and description earn their place in the listing. See B3 and B4.

**A2. Scripts run without their code entering context** — official
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Quote: "When instructions mention executable scripts, Claude runs them through bash and receives only the output (the script code itself never enters context)."
- Implication: Battery has zero bundled scripts. Mechanical steps in `implement` and `ship-pr`, such as the target-branch check, the frontier-ticket query and the credential scan, are candidates for `scripts/` **[Inference]**.

**A3. Frontmatter constraints in the spec** — spec
- URL: https://agentskills.io/specification
- Quote: "Must not contain consecutive hyphens (`--`)" / "Must match the parent directory name"
- Implication: All 15 battery names match their directories (checked by `ls`). Validate them with `skills-ref validate` or `claude plugin validate .claude/skills` (see D5).

**A4. SKILL.md size target** — spec
- URL: https://agentskills.io/specification
- Quote: "Keep your main `SKILL.md` under 500 lines. Move detailed reference material to separate files."
- Implication: `10x-team/SKILL.md` is 525 lines, over the limit. Phase sections 0–6 split naturally into `references/phase-N.md`.

**A5. References one level deep** — official
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "Keep references one level deep from `SKILL.md`. All reference files should link directly from `SKILL.md` to ensure Claude reads complete files when needed."
- Implication: If 10x-team is split, every phase file has to link straight from SKILL.md, with no chains such as phase → role → checklist.

**A6. Progressive disclosure is the core design principle** — official (engineering post)
- URL: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Quote: "Progressive disclosure is the core design principle that makes Agent Skills flexible and scalable."
- Implication: Battery's design should be judged by what loads when. Today the whole 7-phase flow loads at once.

**A7. Say whether a script is to run or to read** — official (engineering post)
- URL: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Quote: "code can serve as both executable tools and as documentation. It should be clear whether Claude should run scripts directly or read them into context as reference."
- Implication: Any script battery adds needs an explicit "Run X" or "See X" in SKILL.md.

## B. Descriptions and triggering

**B1. Third-person descriptions** — official
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "Always write in third person. The description is injected into the system prompt, and inconsistent point-of-view can cause discovery problems."
- Implication: All 13 battery 10x descriptions use "You MUST use this…". That breaks this rule.

**B2. Conflict: the spec site recommends imperative phrasing** — spec
- URL: https://agentskills.io/skill-creation/optimizing-descriptions
- Quote: "Use imperative phrasing. Frame the description as an instruction to the agent: \"Use this skill when...\" rather than \"This skill does...\""
- Implication: Two official sources disagree. A pattern like "Plans X. Use when Y." satisfies both **[Judgment]**. Settle it with trigger evals (B5), not by preference.

**B3. The description carries the whole triggering burden** — spec
- URL: https://agentskills.io/skill-creation/optimizing-descriptions
- Quote: "This means the description carries the entire burden of triggering."
- Implication: The battery role descriptions list topics but give no near-miss boundaries. For example, nothing separates `sde` from `senior-engineer`.

**B4. Overlapping descriptions cause wrong loads** — official
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "If descriptions are vague or overlap, Claude may load the wrong skill or miss one that would help."
- Implication: The battery copies and the 10x-Team plugin originals carry identical descriptions and are both listed on this machine. That is guaranteed overlap. AGENTS.md says to prefer the copies, but that is advisory only. The deterministic fix is to disable the plugin for this repo or to use skill overrides (see E3) **[Inference]**.

**B5. Listing budget and truncation** — official
- URL: https://code.claude.com/docs/en/skills
- Quote: "The budget scales at 1% of the model's context window. When the listing overflows, Claude Code drops descriptions starting with the skills you invoke least"
- Implication: This machine lists hundreds of skills. Battery's descriptions can be silently dropped, and the combined `description` + `when_to_use` is capped at 1,536 characters. Put the key use case first. Run `/doctor` to see the listing cost.

**B6. Trigger eval set design** — spec
- URL: https://agentskills.io/skill-creation/optimizing-descriptions
- Quote: "Aim for about 20 queries: 8-10 that should trigger and 8-10 that shouldn't."
- Implication: Battery needs a per-skill `eval_queries.json`. The most useful negatives are near-misses, such as a coding request that should trigger `sde` and not `senior-engineer`.

**B7. Measure trigger rate because the model is nondeterministic** — spec
- URL: https://agentskills.io/skill-creation/optimizing-descriptions
- Quote: "Run each query multiple times (3 is a reasonable starting point) and compute a trigger rate"
- Implication: One manual check cannot show that a skill works. A pass/fail check here needs a scripted rate threshold (the page suggests 0.5).

**B8. Avoid overfitting descriptions** — spec
- URL: https://agentskills.io/skill-creation/optimizing-descriptions
- Quote: "Avoid adding specific keywords from failed queries — that's overfitting."
- Implication: Use a train/validation split (60/40 on the page) and pick the iteration with the best validation score, not the most recent one.

## C. Authoring the body

**C1. Add only what Claude lacks** — official
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "Only add context Claude doesn't already have."
- Implication: The 12 role skills (about 150–200 lines each) are largely generic role advice **[Inference from reading headings]**. Battery-specific content such as branch rules, labels and the glossary is what earns tokens.

**C2. Match freedom to fragility** — official
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "Match the level of specificity to the task's fragility and variability."
- Implication: `ship-pr` (numbered, exact commands, "do not merge past a failure") is correctly low-freedom. The role skills should stay high-freedom and short.

**C3. Gotchas are the highest-value content** — spec
- URL: https://agentskills.io/skill-creation/best-practices
- Quote: "The highest-value content in many skills is a list of gotchas — environment-specific facts that defy reasonable assumptions."
- Implication: Battery's real gotchas are things like "default branch means feature branch" and "close issue only on merge". They belong in a top-of-file `## Gotchas`, because compaction keeps only the start of a skill (E2).

**C4. Scope skills as coherent units** — spec
- URL: https://agentskills.io/skill-creation/best-practices
- Quote: "Skills scoped too narrowly force multiple skills to load for a single task, risking overhead and conflicting instructions."
- Implication: The 7-phase flow switches through 12 role skills. Whether 12 separate roles beat one flow skill with role references is an open design question for Jackson.

**C5. Plan-validate-execute** — official
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "The \"plan-validate-execute\" pattern catches errors early by having Claude first create a plan in a structured format, then validate that plan with a script before executing it."
- Implication: Battery's phase gates, such as "Verification complete before merge to main", could be a machine-checked file (`docs/progress/<slug>.md`) validated by a script instead of read by judgment.

**C6. Scripts must be non-interactive** — spec
- URL: https://agentskills.io/skill-creation/using-scripts
- Quote: "Agents operate in non-interactive shells — they cannot respond to TTY prompts, password dialogs, or confirmation menus."
- Implication: Any `gh` or `git` wrapper battery bundles needs flags that never prompt, plus `--help` and structured (JSON) output.

**C7. Test across models** — official
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "What works perfectly for Opus might need more detail for Haiku."
- Implication: If battery subagents run on cheaper models, skills must be evaluated on those models too.

## D. Evaluating skills

**D1. Evals before docs** — official
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "Create evaluations BEFORE writing extensive documentation. This ensures your Skill solves real problems rather than documenting imagined ones."
- Implication: Battery's 15 skills were copied and edited with no evals. Run a no-skill baseline before investing more edits.

**D2. Triggering is not the same as working** — official
- URL: https://code.claude.com/docs/en/skills
- Quote: "Seeing a skill trigger tells you Claude found it, not that it did what you intended."
- Implication: Battery needs two separate measurements: trigger rate (B7) and output quality (D3).

**D3. Fresh-session baseline** — official
- URL: https://code.claude.com/docs/en/skills
- Quote: "A fresh session matters because leftover context from authoring the skill will mask gaps in the written instructions."
- Implication: Battery evals must run in subagents or with `claude -p`, never in the session that edited the skill. This matches CLAUDE.md's separate-agent check rule.

**D4. Use scripts for mechanical grading** — spec
- URL: https://agentskills.io/skill-creation/evaluating-skills
- Quote: "use a verification script — scripts are more reliable than LLM judgment for mechanical checks and reusable across iterations."
- Implication: Checks such as "the PR targets the feature branch" or "the issue stays open until merge" can be graded by script. Fuzzy quality goes to human review.

**D5. CI-gateable plugin evals** — official
- URL: https://code.claude.com/docs/en/skills
- Quote: "exits non-zero below a threshold so you can gate CI on it."
- Implication: This is `claude plugin eval`. It only works if battery ships as a plugin. Project skills use the skill-creator `evals/evals.json` loop instead, and the docs say the two formats "aren't interchangeable".

**D6. The Claude A / Claude B loop** — official
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Quote: "Work with one instance of Claude (\"Claude A\") to create a Skill that is used by other instances (\"Claude B\")."
- Implication: This maps onto Andre's rule to orchestrate and have subagents verify. The authoring agent and the testing agent must be different.

## E. Skill lifecycle inside Claude Code

**E1. Skill content is read once and not re-read** — official
- URL: https://code.claude.com/docs/en/skills
- Quote: "Claude Code does not re-read the skill file on later turns, so write guidance that should apply throughout a task as standing instructions rather than one-time steps."
- Implication: The long 10x-team flow spans many turns. Phase rules worded as one-time steps can decay.

**E2. Compaction keeps only the first 5k tokens per skill** — official
- URL: https://code.claude.com/docs/en/skills
- Quote: "keeping the first 5,000 tokens of each. Re-attached skills share a combined budget of 25,000 tokens."
- Implication: At 4,384 words, 10x-team very likely exceeds 5,000 tokens **[Inference]**. Its later phases (Verification, Delivery) are the parts lost after compaction. Move critical gates to the top or into hooks.

**E3. Side-effect skills should be user-invoked only** — official
- URL: https://code.claude.com/docs/en/skills
- Quote: "Use this for workflows with side effects or that you want to control timing, like `/commit`, `/deploy`, or `/send-slack-message`."
- Implication: Battery already does this for `implement` and `ship-pr`. Per the docs, `skillOverrides` ("off" or "name-only") can hide the duplicate plugin originals without editing their files. Plugin skills are excluded from `skillOverrides`, though, so that needs `/plugin` disable.

**E4. `context: fork` needs self-contained instructions** — official
- URL: https://code.claude.com/docs/en/skills
- Quote: "The subagent doesn't see your conversation history, so the skill's instructions have to stand on their own."
- Implication: Battery's QA and review steps already spawn fresh subagents by instruction. `context: fork` plus `agent:` would make that structural.

**E5. A failed `!command` aborts the whole skill** — official
- URL: https://code.claude.com/docs/en/skills
- Quote: "A failed command aborts the entire skill invocation, not just its own placeholder."
- Implication: Dynamic injection (for example ``!`gh issue view` ``) gives fail-closed preloading. That matches the CLAUDE.md "fail closed" rule.

**E6. Rules that must always hold go into skill hooks** — official
- URL: https://code.claude.com/docs/en/skills
- Quote: "Claude skipped a rule that must hold every time: move the rule into a hook."
- Implication: Candidates in battery are "never commit onto the default branch" and the requirement of a target-branch line. They can be `hooks:` in the skill's frontmatter, active from invocation until the session ends.

## F. Composing features into playbooks: determinism vs advice

**F1. Instructions are requests; hooks are enforcement** — official
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "An instruction like \"never edit `.env`\" in CLAUDE.md or a skill is a request, not a guarantee."
- Implication: Every MUST or NEVER in battery's AGENTS.md and skills is advisory today. The repo has no hooks.

**F2. Hooks give deterministic control** — official
- URL: https://code.claude.com/docs/en/hooks-guide
- Quote: "which gives you deterministic control: certain actions always happen rather than relying on the LLM to choose to run them."
- Implication: Use exit 2 on `PreToolUse` to block, and a `SessionStart` hook with the `compact` matcher to re-inject battery state after compaction.

**F3. Prompt and agent hooks trigger deterministically but decide by judgment** — official (Claude blog)
- URL: https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more
- Quote: "All hooks are deterministically triggered. The first three execute deterministically while the latter two, prompt and agent, use Claude’s judgment rather than a set of rules"
- Implication: For battery gates, command hooks are the enforcement layer. Prompt and agent hooks are judgment that happens to be triggered reliably.

**F4. Agent hooks are experimental** — official
- URL: https://code.claude.com/docs/en/hooks-guide
- Quote: "Agent hooks are experimental. Behavior and configuration may change in future releases."
- Implication: Don't build battery's core gates on `type: "agent"` hooks.

**F5. Stop-hook loop guard** — official
- URL: https://code.claude.com/docs/en/hooks-guide
- Quote: "Claude Code overrides a Stop hook after it blocks eight times in a row with no tool call from Claude in between."
- Implication: Any battery "not done yet" Stop gate must check `stop_hook_active`. A gate that blocks forever is not a gate.

**F6. CLAUDE.md is context, not configuration** — official
- URL: https://code.claude.com/docs/en/memory
- Quote: "Claude treats them as context, not enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead."
- Implication: This is the same rule as F1, stated in the memory docs. Battery's `@AGENTS.md` import works, because a CLAUDE.md that imports AGENTS.md is read with AGENTS.md included, but it stays advisory.

**F7. CLAUDE.md size and adherence** — official
- URL: https://code.claude.com/docs/en/memory
- Quote: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."
- Implication: Battery's AGENTS.md is tiny, which is good. Path-scoped `.claude/rules/` is the place for directory-specific rules as the repo grows.

**F8. When to add each feature** — official
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "A repeated mistake or a recurring review comment is a CLAUDE.md edit, not a one-off correction in chat."
- Implication: The trigger table works as a growth policy: second mistake → CLAUDE.md, third pasted playbook → skill, must happen every time → hook, second repo → plugin.

**F9. Workflows move the plan into code** — official
- URL: https://code.claude.com/docs/en/workflows
- Quote: "With subagents, skills, and agent teams, Claude is the orchestrator: it decides turn by turn what to spawn or assign next, and every result goes into a context window."
- Implication: The 10x-team 7-phase flow is currently a skill, so Claude holds the plan. Saving phases as workflow scripts makes the orchestration repeatable and resumable, and lets it be cross-checked.

**F10. Workflows enable adversarial cross-checks** — official
- URL: https://code.claude.com/docs/en/workflows
- Quote: "it can have independent agents adversarially review each other's findings before they're reported"
- Implication: This fits battery's Verification phase and the "separate agent checks" rule.

**F11. Subagents start blind** — official
- URL: https://code.claude.com/docs/en/sub-agents
- Quote: "It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read."
- Implication: Battery hand-offs to QA and review subagents must carry the spec path and fixed commit explicitly. `implement` already does this.

**F12. Subagents cannot preload user-only skills** — official
- URL: https://code.claude.com/docs/en/sub-agents
- Quote: "You can't preload skills that set `disable-model-invocation: true`"
- Implication: A battery subagent definition can't list `implement` or `ship-pr` in `skills:`. Those stay main-thread or slash commands.

**F13. Plugins cost context in every session** — official
- URL: https://code.claude.com/docs/en/plugins
- Quote: "An enabled plugin is part of every session, not only the sessions where you use it."
- Implication: Packaging battery as a plugin makes it reusable and enables `claude plugin eval`. It also adds its listing to every session, and plugin skills are namespaced (`/battery:x`).

**F14. Name precedence and hook merging** — official
- URL: https://code.claude.com/docs/en/features-overview
- Quote: "Hooks merge: all registered hooks fire for their matching events regardless of source."
- Implication: Hooks inherited from user or plugin scope also fire inside battery. The user-level rubrix hooks (for example `rubrix-stop-verify.sh`, named in `~/.claude/CLAUDE.md`) would still run during the deprecation unless they are removed.

**F15. Output styles do not enforce anything** — official
- URL: https://code.claude.com/docs/en/output-styles
- Quote: "An output style gives Claude instructions to follow. It doesn't guarantee that something always happens or never happens."
- Implication: Andre's voice rules (terse, cited) fit an output style. Citation enforcement would need a hook.

**F16. Skill supply-chain risk** — official
- URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Quote: "a malicious Skill can direct Claude to call tools or run code in ways that don't match the Skill's stated purpose."
- Implication: Battery's copies come from third-party plugins, and each skill also has an `agents/openai.yaml`. Audit them once and pin the copy so upstream changes cannot drift in.

---

## Skills on this machine that help (from the session skill list and `ls ~/.claude/skills`)

- `anthropic-skills:skill-creator`: the eval, benchmark and description-tuning loop the Claude Code docs point to (D5).
- `superpowers:writing-skills` and `~/.claude/skills/writing-great-skills`: authoring guidance. **[Unverified]**: contents not read this session.
- `~/.claude/skills/eval-driven-dev`, `eval-audit`, `phoenix-evals`: possible eval tooling. **[Unverified]**: not read.
- `hookify:*`, `update-config`: for writing hooks into settings.
- `workflow-authoring`: for saving phase workflows as scripts.

Gaps: nothing installed was confirmed to run trigger-rate evals against project skills. The agentskills.io bash loop (B7) would have to be built.

## Open questions for Jackson

1. What does "done" mean for battery: a personal harness, a team plugin, or both? This decides between project skills and a plugin, and so between the skill-creator evals and `claude plugin eval` CI gates.
2. Which rules must be enforced and which are advisory? Each enforced one becomes a hook.
3. Should the 10x-Team and supermatt plugins stay enabled alongside the edited copies? Overlap (B4) and the `supermatt:*` calls inside `implement` depend on this.
4. Keep 12 role skills, or collapse them into one flow skill with role references? This trades trigger precision (C4) against listing cost (B5).
5. Which models will run battery skills and subagents? This sets the eval matrix (C7).
6. What from rubrix carries over: the stop-verify hooks, receipts, the never/always capture? And do the user-level rubrix hooks need to be removed so they don't merge into battery sessions (F14)?
7. Should the phases become saved workflows (F9), or stay one skill driven turn by turn?

## Pages that failed to open

None. Every page was opened. The anthropic.com engineering post was fetched by WebFetch, whose output was a summary, so its quotes were re-checked against the raw HTML downloaded with curl.
