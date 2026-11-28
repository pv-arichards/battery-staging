# 04 - Local skill inventory for building battery-harness

Date: 2026-10-22. Target: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness` (not edited).
Labels: **[Sourced]** = file opened this session (path given). **[Inference]** = reasoning from named files. **[Unverified]** = not checked.

## 1. Scope and method

- **[Sourced]** Indexed frontmatter of 355 `SKILL.md` files: 29 in `~/.claude/skills/*` and the project `.claude/skills/*`, 326 in `.../rpm/plugin_*/skills/*`. Read full body of every skill marked helpful below, except where a line says partial.
- **[Sourced]** Extra locations outside the three given, because the named candidates live there: `skill-creator` at `~/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-.../71a9b085-.../skills/skill-creator/SKILL.md`; `plugin-dev` at `~/.claude/plugins/marketplaces/claude-plugins-official/plugins/plugin-dev/skills/*`; `harness-architect` ships as command files (no SKILL.md) at `.../rpm/plugin_01G9RFEVcNQHmzNTYJeZqW1H/commands/*.md`.
- **[Sourced]** `workflow-authoring` and `plugin-authoring` are built-in (no file); read by invoking them.
- Short paths below: `RPM` = `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm`. Plugin ids: supermatt = `plugin_01G4ifaXWC3YNckQTe4sJrv4`, agentic-harness = `plugin_018DCdzpWweqco8fTWRyvPXK`, superpowers = `plugin_01JETPTMWTgidsotmEhVkQTG`, harness-designing = `plugin_01EyDrBvkaxuUXaz7iQFeMX1`, harnesskit = `plugin_01MgtkD7EUHGzX19mqJxqNKw`, harness (Korean) = `plugin_01R4HxHYZJ49j4pHMTVafKjN`, harness-init = `plugin_01Nuq7r6zmD4CMiyvVyma4pi`, loop-and-gate = `plugin_01M4rkrY6qj9T2XAwJGoEjKr`, mindpowers = `plugin_01HAsru1cn2mMDFDhfVYVNK3`.
- **Broken links [Sourced]**: in `~/.claude/skills/`, `broker`, `eval-audit`, `eval-driven-dev`, `llm-obs-trace-rca`, `phoenix-evals`, `post-mortems-retrospectives`, `postmortem-writing`, `research-synthesize`, `self-improving-agent` are symlinks into `.../agentic/wlu/rubrix/...`, and `caveman-compress` into `../../.agents/skills/`. `ls` of `.../agentic/rubrix/skills` returns no such directory, and `find` (depth 6) found no `eval-audit`/`eval-driven-dev`. So these cannot be read. The eval ones would have mattered for verification; their content is **[Unverified]**. `~/.agents/skills/` holds other skills (`coding-standard`, `research`, `stopped-opus-run`, and more) that were outside the given locations and not examined.
- **Not read in body [Unverified]**: supermatt `code-review`, `orchestrate`, `implement-spec`, `improve-architecture`, `jury` peer-CLI details, `two-axis-review`, `coding-standard-review`, `loopify`, `writing-quality:*`, `reviewing-docs`. Frontmatter only. Re-read before relying on them.

## 2. Helpful skills, grouped by harness-building job

### A. Writing the instruction files themselves (CLAUDE.md, AGENTS.md, skills)

| Skill | Path | Why it helps battery |
|---|---|---|
| **writing-for-agents** (supermatt) | `RPM/plugin_01G4if.../skills/writing-for-agents/SKILL.md` (+ `SKILL-MECHANICS.md`) | Best fit. Covers exactly `AGENTS.md`/`CLAUDE.md`/skills: context pointers, context load vs cognitive load, pruning, no-ops, negation. Battery's one-line `CLAUDE.md` (`@AGENTS.md`) is a pointer-style design this skill speaks to. |
| **writing-great-skills** | `~/.claude/skills/writing-great-skills/SKILL.md` | Same vocabulary (predictability, leading words, sprawl, sediment) in a shorter form; `disable-model-invocation: true`, so user-invoked only. |
| **writing-skills** (superpowers) | `RPM/plugin_01JET.../skills/writing-skills/SKILL.md` | TDD-for-skills: baseline without skill, then write, then close loopholes. Includes "Match the Form to the Failure" (prohibition vs recipe). Heavy; best for discipline skills. |
| **skill-creator** (anthropic-skills) | `.../skills-plugin/.../skills/skill-creator/SKILL.md` | Eval loop for a skill: with-skill vs baseline runs, grading, benchmark, description-trigger optimization. Needs `claude -p` and scripts in its folder. |
| **skill-creation-guide** (glean) | `RPM/plugin_011rJ.../skills/skill-creation-guide/SKILL.md` | Short "is this worth a skill" test (recurrence, automation, value, duplication). Secondary; Glean-flavoured. |

Evidence quotes (verbatim):

- writing-for-agents: "Reference for writing any document an agent consumes: a skill, an `AGENTS.md` / `CLAUDE.md`, a doc reached by a pointer."
- writing-great-skills: "A skill exists to wrangle determinism out of a stochastic system."
- writing-skills: "**Writing skills IS Test-Driven Development applied to process documentation.**"
- skill-creator: "Create new skills, modify and improve existing skills, and measure skill performance."
- skill-creation-guide: "Not every idea makes a good skill. Evaluate before creating:"

**[Inference]** Overlap: writing-for-agents and writing-great-skills share the same source lineage (supermatt), so use one as primary (writing-for-agents) and the other only for its glossary. writing-skills and skill-creator disagree on cost: writing-skills says "NO SKILL WITHOUT A FAILING TEST FIRST"; skill-creator lets the user opt out ("I don't need to run a bunch of evaluations"). Jackson needs to pick a rigor level (see section 4).

### B. Whole-harness design, audit, and evolution

| Skill | Path | Why it helps / caveat |
|---|---|---|
| **harness-setup + harness-review** (agentic-harness) | `RPM/plugin_018DC.../skills/harness-setup/SKILL.md`, `.../harness-review/SKILL.md` | The closest English match to "build a Claude Code harness". Writer/reader split; change manifest approved before any write; CLAUDE.md pointer plus change-history table; read-only review with used/unused/bypassed/drifted classes. Relies on `${CLAUDE_PLUGIN_ROOT}/shared/*` files not read here. Writes `.claude/agents` and an orchestrator skill, which may not match battery's 10x-team flow. |
| **hd:setup / hd:review / hd:maintain / hd:learn** (harness-designing) | `RPM/plugin_01EyD.../skills/hd-*/SKILL.md` | Five-layer frame (Context, Skills, Orchestration, Rubrics, Knowledge), additive-only guardrail around existing harnesses, dated review report, lessons to rule promotion with hash-checked apply. Built for design teams; the frame transfers, the artifacts (design systems) do not. Reads many `references/` files not opened here. |
| **harness / harness:evolve** (Korean) | `RPM/plugin_01R4H.../skills/harness/SKILL.md`, `.../evolve/SKILL.md` | Uses the `Workflow` tool, agents-as-files, model choice by task, delta capture. Body is Korean; usable by Claude, readable by Andre only with translation. Names models "fable/opus/sonnet" **[Unverified]** against this machine's models. |
| **harness-architect** (commands, no SKILL.md) | `RPM/plugin_01G9R.../commands/harness-setup.md`, `audit.md`, `harness-audit.md` | 9-phase builder with a red-team advisor and Agent/Playbook split. Korean. Partly read (setup head, 6 KB of 31 KB). Heavy; scope gates are the interesting idea. |
| **harnesskit** architect/insights/apply | `RPM/plugin_01Mgt.../skills/{architect,insights,apply}/SKILL.md` | Data-driven proposals from session logs with cooldowns and approval diffs. Needs `.harnesskit/` state and hooks; assumes a Beginner/Intermediate/Advanced preset model. |
| **harness-init** | `RPM/plugin_01Nuq.../skills/harness-init/SKILL.md` | "Map not encyclopedia", mechanical enforcement, ratchet. Aimed at application repos (layers, boundary tests), so only the principles fit. |
| **agent-harness-construction** | `~/.claude/skills/agent-harness-construction/SKILL.md` | One-page checklist on action space, observations, recovery, context budget. Useful only if battery adds custom tools. |
| **retro** (supermatt) | `RPM/plugin_01G4if.../skills/retro/SKILL.md` | Maintenance loop for the environment: reads session transcripts, finds navigation, check, drift, duplication, no-op problems, keeps only grounded candidates. Uses `scripts/session-evidence.mjs`. |

Evidence quotes (verbatim):

- harness-setup: "This skill builds and maintains a project-local **agentic harness**: a team of agent"
- harness-review: "Make no edits — not to `.claude/agents/`, not to `.claude/skills/`, not to `CLAUDE.md`, not"
- hd:setup: "Walk the five-layer harness in order. At each layer, detect existing material (other-tool harnesses, external tooling, MCP configs, prior hd-* content) and offer four choices:"
- hd:review: "Review harness health — either in full (every layer + cross-layer + budgets) or targeted (one layer, one file, or one rubric)."
- harness (Korean): "# Harness v2 — 에이전트 팀과 스킬 설계"
- evolve: "하네스는 고정물이 아니라 진화하는 시스템이다."
- harness-architect `harness-setup.md`: "5. **Playbook 직접 실행 금지** — 방법론은 반드시 Agent 도구로 서브에이전트(opus)를 소환해 실행."
- harnesskit insights: "Analyze accumulated session data and propose concrete improvements to the harness and toolkit."
- harness-init: "1. **Give agents a map, not an encyclopedia** — AGENTS.md ~100 lines, progressive disclosure"
- agent-harness-construction: "Agent output quality is constrained by:"
- retro: "You are suggesting improvements to the coding agent's **environment** to improve future runs."

**[Inference]** Three of these (harness-setup, hd:setup, harness-architect) each claim to be the whole-harness builder and carry their own file layout. Running more than one on battery would write competing structures. Pick at most one as a reference, not an installer. Note the user rule in the project `CLAUDE.md`: anything saved or built on gets an independent check with a receipt, and hooks follow `hooks-build/research/source/`. All of these installers write without that receipt, so treat their output as unchecked.

### C. Hooks, plugins, workflows (the mechanical layer)

| Skill | Path | Why it helps / caveat |
|---|---|---|
| **hook-development** (plugin-dev) | `~/.claude/plugins/marketplaces/claude-plugins-official/plugins/plugin-dev/skills/hook-development/SKILL.md` | Events, matchers, exit codes, `hooks.json` vs settings format, debug flow. Secondary source: project rule says hooks follow `hooks-build/research/source/`. Treat as [Unverified] against official docs. Read in full. |
| **plugin-structure** (plugin-dev) | same dir `.../plugin-structure/SKILL.md` | Plugin layout and `${CLAUDE_PLUGIN_ROOT}`; matters if battery is distributed as a plugin. Read in full. |
| **agent-development, skill-development** (plugin-dev) | same dir | Agent frontmatter and skill authoring for plugins. agent-development partly read; skill-development not read in body **[Unverified]**. |
| **workflow-authoring** (built-in) | no file | The `Workflow` script API: pipeline, parallel, adversarial verify, resume. Needed if battery's flow is encoded as scripts rather than prose. |
| **plugin-authoring** (built-in) | no file | Makes desktop "mods" (`on(event, matcher, hook)` for tool.call, prompt.submit, panes). **[Inference]** This is a different mechanism from standard plugin `hooks.json`; useful only for UI panels or desktop-side enforcement. |
| **hookify writing-rules** | `RPM/plugin_01ASf.../skills/writing-rules/SKILL.md` | Regex warn/block rules in `.claude/hookify.*.local.md`. Cheap guardrails; local and regex-only, so no stateful checks. |
| **claude-automation-recommender** | `RPM/plugin_0154N.../skills/claude-automation-recommender/SKILL.md` | Read-only survey of hooks, subagents, skills, MCP fits for a codebase. A checklist, not an authority. |

Evidence quotes (verbatim):

- hook-development: "Hooks are event-driven automation scripts that execute in response to Claude Code events."
- plugin-structure: "1. **Manifest location**: The `plugin.json` manifest MUST be in `.claude-plugin/` directory"
- agent-development: "- Agents are FOR autonomous work, commands are FOR user-initiated actions"
- workflow-authoring: "Use this tool for multi-step orchestration where control flow should be deterministic (loops, conditionals, fan-out) rather than model-driven."
- plugin-authoring: "`on(event, matcher?, hook)` adds a hook, and every hook is `($, e, next)`"
- hookify writing-rules: "Hookify rules are markdown files with YAML frontmatter that define patterns to watch for and messages to show when those patterns match."
- claude-automation-recommender: "**This skill is read-only.** It analyzes the codebase and outputs recommendations."

### D. Verification and auditing (matches Andre's receipts rule)

| Skill | Path | Why it helps |
|---|---|---|
| **claims-verification** | `/Users/andre.richardson/Documents/jackson-richards/.claude/skills/claims-verification/SKILL.md` | Already encodes the receipt pattern. Scoped to jackson-richards, not to battery. A battery-side check skill could copy its shape. |
| **verify** (loop-and-gate) | `RPM/plugin_01M4r.../skills/verify/SKILL.md` | Fresh-context refuter, one claim per verifier, "uncertain means drop", three-line return. Cleanest spec of an independent checker. |
| **verification-before-completion** | `RPM/plugin_01JET.../skills/verification-before-completion/SKILL.md` | Gate function for "done" claims. Discipline text, not an audit procedure. |
| **fact-checking** (mindpowers) | `RPM/plugin_01HAs.../skills/fact-checking/SKILL.md` | Claim IDs, verbatim-quote rule, needs-you list. Written for documents, but the ledger format fits research notes. |
| **jury** | `RPM/plugin_01G4if.../skills/jury/SKILL.md` | Blind votes by separate subagents for decisions with several valid options. User-invoked only. Peer-CLI sections not relevant here. |
| **loop** (loop-and-gate) | `RPM/plugin_01M4r.../skills/loop/SKILL.md` | Orchestrator never does the work; one fresh subagent per iteration; verify before commit. Pattern reference. Depends on that plugin's vault. |
| **claude-md-improver** | `~/.claude/skills/claude-md-improver/SKILL.md` | Report-then-approve audit of CLAUDE.md files; scoring rubric is generic (commands, architecture, conciseness). Weakly matched to battery's one-line file. |

Evidence quotes (verbatim):

- claims-verification: "Every check leaves a **receipt**: a file Andre can open. No receipt means no check."
- verify: "A checker that read the worker's session isn't checking, it's agreeing."
- verification-before-completion: "NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE"
- fact-checking: "**no verdict without quoting the verbatim source line that settles it.**"
- jury: "One model asked once gives one line of reasoning, and asking it to debate itself mostly makes it agree with itself."
- loop: "You (the main session) NEVER do the work yourself — you orchestrate,"
- claude-md-improver: "After outputting the quality report, ask user for confirmation before updating."

### E. Requirements, grilling, research, planning

| Skill | Path | Why it helps |
|---|---|---|
| **grilling** (local, Jackson-edited) | `~/.claude/skills/grilling/SKILL.md` | Carries Jackson's own refinement (2026-09-10): present every option at equal depth, then hybrids, then a short recommendation. Direct fit for "ask what Jackson wants". |
| **grilling** (supermatt) | `RPM/plugin_01G4if.../skills/grilling/SKILL.md` | Design-tree rounds, up to four frontier questions, "smallest option" rule, recommended answer first. **[Inference]** Conflicts mildly with the local one-question-at-a-time rule; Jackson's local edit should win. |
| **research** (supermatt) | `RPM/plugin_01G4if.../skills/research/SKILL.md` | Primary-sources-only research to a Markdown file with cited claims. |
| **wayfinder, to-spec, to-tickets, domain-modeling, setup-supermatt-skills** | `RPM/plugin_01G4if.../skills/<name>/SKILL.md` | Chart a large effort as decision tickets, then collapse to spec and tickets; glossary and ADR discipline; per-repo tracker/label/domain-doc setup. Battery's `AGENTS.md` already points at the outputs of `setup-supermatt-skills` (issue-tracker, triage labels, domain docs), so these are the upstream of what exists. |

Evidence quotes (verbatim):

- grilling (local): "Never develop one option fully and dismiss the rest in a sentence: that reads as bias and as steering."
- grilling (supermatt): "Every choice question includes the smallest option: do nothing, reuse what exists, or defer."
- research: "Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo."
- wayfinder: "Wayfinding is about finding that way, not charging at the destination."
- setup-supermatt-skills: "Scaffold the per-repo configuration that the engineering skills assume:"

## 3. Considered and not listed as helpful

- **prompt-optimizer** (`~/.claude/skills/prompt-optimizer/SKILL.md`, read in full): every recommendation maps to ECC components (`/plan`, `/tdd`, `blueprint`, `configure-ecc`) that are not installed here; advisory only. Poor fit.
- **context-compactor**: generic context hygiene; marginal for building a harness.
- **spec-advisor, tracker-advisor**: battery already chose GitHub issues and has glossary/ADR docs, so their detect-and-recommend flow has nothing to decide.
- **harness-feedback**: files a public GitHub issue upstream on a third-party repo; not for building battery.
- **calibrating, reviewing-docs, drafting, writing-quality:*, writing-skills:* voices**: prose/document skills, not harness mechanics.
- **10x-Team role skills, supermatt implement/ship-pr**: already copied into battery; not tools for building it.
- **code-review (plugins), two-axis-review, coding-standard-review**: code review, not instruction-file auditing. Body not read.

## 4. Gaps (no installed skill covers these)

1. **Context-budget measurement and always-loaded cost accounting for a Claude Code harness.** Needed to know what battery's always-on files cost. Closest: hd:review `budget-check.sh` (design-harness specific, **[Unverified]** it runs on battery), harness-init "~100 lines" guidance.
2. **Deterministic enforcement of instruction rules (rule to hook compiler).** Turning a "never/always" line into a tested hook. Closest: hook-development plus hookify. Neither tests that a hook changes behavior in real use (project rule: "Tests must prove behavior in real use").
3. **Behavioral test of a harness end to end (does the flow route and obey?).** Closest: skill-creator evals (per skill) and harness-review's trigger should/should-not tests. No whole-flow acceptance test. The `eval-*` skills that might have covered it are broken symlinks.
4. **Independent audit specifically of CLAUDE.md/AGENTS.md/skills with a receipt in `checks/`.** claims-verification audits factual claims, claude-md-improver scores generic quality; none audits instruction files against Andre's receipt rule.
5. **Migration from a deprecated harness (rubrix to battery).** Inventory of what rubrix enforces, decide keep/drop/port, prove parity. Closest: harness-setup "Sync", hd:setup additive mode, hd:maintain rule promotion. None does a source-to-target port with a keep/drop ledger. Rubrix skills are unreadable (broken links) and `rubrix/` lives at a different path now.
6. **Requirements capture for the harness's own goals and done conditions.** grilling and wayfinder fit, but no skill defines what "done" means for a harness (measurable outcomes, regression set). Needs a question list from Jackson (below).
7. **Model/effort right-sizing guidance for subagents on current models.** Andre's memory notes ask for right-sized agents. The Korean `harness` skill has a model table naming "fable/opus/sonnet" and harness-setup says pin "claude-opus-4-8"; neither is verified against this machine. Closest: those two.
8. **Hook and settings change safety (backup, diff, rollback, test in a scratch session).** Closest: harnesskit init (backs up CLAUDE.md, validates hook paths), update-config (built-in, not read).
9. **Subagent output verification harness (audit every claim before returning).** verify and jury cover single claims and decisions; no skill packages "partition work, right-size, audit all claims, return" as a reusable workflow. Closest: workflow-authoring patterns plus verify.
10. **Official-docs grounding for Claude Code features (hooks, skills, plugins, settings).** plugin-dev is a secondary source; `hooks-build/research/source/` is the project's named source and was not opened here. Closest: supermatt research plus context7 MCP.

## 5. What to ask Jackson (battery goals and done conditions are unknown; none are assumed here)

1. What is battery for: which team, which repos, which work types (coding, review, tickets, mentoring, research)?
2. What did rubrix fail at, so battery must not repeat it? What in rubrix must carry over (brocard standards, broker failure capture, council)?
3. Who runs it: Jackson alone, or a team through a plugin install? That decides repo-local `.claude/` vs distributed plugin.
4. What is "done" for battery v1: which concrete behaviors, and how will they be tested (scripted scenario runs, receipts)?
5. Which enforcement must be mechanical (hooks) vs written guidance? Which never/always rules exist today?
6. Context budget: maximum always-loaded size he will accept?
7. Rigor level for each new skill: baseline-then-write (writing-skills), eval benchmark (skill-creator), or light review?
8. May battery use the `Workflow` tool for the 7-phase 10x-team flow, or must it stay prose-driven?
9. Which models/effort for which roles (right-sizing)?
10. Language: any Korean-source skills acceptable as references if translated?
11. Should battery keep the "edited copies" approach for upstream skills, and how are upstream updates reconciled?
12. Sync with the vault and `session-memory` rules in his global `CLAUDE.md`: in scope for battery or left behind?

## 6. Suggested shortlist (judgment, not decided)

**[Judgment]** If Jackson confirms the work is writing and auditing instruction files first: `writing-for-agents`, `retro`, `verify`, `claims-verification` (as the receipt pattern), the local `grilling`, `research`. Use `harness-setup`/`harness-review` and `hd:*` as read-only references for structure ideas, not installers. Add `hook-development` plus `workflow-authoring` only once goals call for mechanical enforcement, and ground hooks in `hooks-build/research/source/` first.
