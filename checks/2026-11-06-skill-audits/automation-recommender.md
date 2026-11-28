# Audit: claude-automation-recommender (anthropics/claude-plugins-official)

Date 2026-11-06. Auditor: helper (Sonnet). Not installed by this audit. Raw files saved in `automation-recommender/` (SKILL.md, references/*.md, plugin.json, plugin-README.md, tree.json, commits.json). Fetched from raw.githubusercontent.com and the GitHub API; SKILL.md is byte-identical to the local copy (diff exit 0) ˢʳᶜ.

## 0. Already on this Mac?
- Yes, as files. It ships inside the plugin `claude-code-setup` (path `plugins/claude-code-setup/skills/claude-automation-recommender/` in the repo) ˢʳᶜ (tree.json).
- Found at `/Users/andre.richardson/.claude/plugins/marketplaces/claude-plugins-official/plugins/claude-code-setup/skills/claude-automation-recommender/` and in `~/.claude/plugins/synced/...` copies ˢʳᶜ (find).
- `~/.claude/plugins/installed_plugins.json` line 140 lists `claude-code-setup@claude-plugins-official` v1.0.0, scope user, installed 2026-04-28 ˢʳᶜ.
- It is NOT in `enabledPlugins` in `~/.claude/settings.json` (lines 147-150 list only frontend-design, figma, reasoning-services) ˢʳᶜ, and it is not in this session's skill list ˢʳᶜ. So it is installed on disk but appears inactive. Whether "installed but not in enabledPlugins" means disabled is ⁱⁿᶠ. Fix: check `/plugin` in Claude Code.

## 1. What it does, step by step (SKILL.md)
- Front matter: `tools: Read, Glob, Grep, Bash` ˢʳᶜ.
- Says: "**This skill is read-only.** It analyzes the codebase and outputs recommendations. It does NOT create or modify any files." ˢʳᶜ
- Phase 1, codebase analysis: runs `ls` and `cat package.json | head -50` / grep for known libraries, `ls -la .claude/ CLAUDE.md`, `ls src/ app/ lib/ tests/ ...`. It looks for stack signals (React, Prisma, Jest, GitHub Actions, Linear...).
- Phase 2, generate recommendations from signal tables across five types: MCP servers, skills, hooks, subagents, plugins. Hook table: Prettier -> "PostToolUse: auto-format", `.env` -> "PreToolUse: block `.env` edits", lock files -> "block lock file edits", "Security-sensitive code | PreToolUse: require confirmation".
- Phase 3, prints a markdown report, "Only include 1-2 recommendations per category", ending "Want help implementing any of these? Just ask".
- Also says "use web search to find recommendations specific to the codebase's tools" (SKILL.md line 17).
- References: hooks-patterns.md (formatters, type-check, block .env / lock files, test runners, Notification hooks, "Hooks go in `.claude/settings.json`"), mcp-servers.md, plugins-reference.md, skills-reference.md, subagent-templates.md ˢʳᶜ.

## 2. What it would install or change
- Nothing by itself. Output is a text report. The only write instructions are in the report text: "Create: `.claude/skills/[name]/SKILL.md`", "Where: `.claude/settings.json`", "`claude mcp add context7`" ˢʳᶜ. The user or Claude does those in a later step.
- Note: its own `tools:` line includes Bash, so "read-only" is a promise in prose, not a tool limit. Nothing in the files tells it to write ˢʳᶜ (read of all 6 files).

## 3. Safety
- Network calls: none in the files; the only network use is optional "web search" for ideas (SKILL.md:17; each reference has a "Use web search" note) ˢʳᶜ. grep for curl/http found no download commands ˢʳᶜ.
- Writes: none instructed. Auto-runs: none; no hooks, no scripts shipped. The plugin ships only SKILL.md, 5 reference files, plugin.json, README, one PNG ˢʳᶜ (tree.json).
- Risk: the report may suggest adding MCP servers and `permissions.allow` entries such as `Bash(git commit:*)` (SKILL.md:286). Those are advice that would widen permissions, and they conflict with AGENTS.md "Git writes wait for Jackson's yes" if copied blindly ˢʳᶜ. Fix: treat output as a proposal only.

## 4. Fit for "rules are only words; nothing enforces them"
Anthropic: CLAUDE.md is "context, not enforced configuration" (memory.md:24) and "If something has to happen every time, make it a hook, a deny rule, or a managed setting" (best-practices.md:294) ˢʳᶜ.
- What it can do: its hook table is built from tool config files (Prettier, ESLint, .env, lock files). It does recommend PreToolUse blocking. It never reads AGENTS.md or CLAUDE.md rules to convert them; it only does `ls .claude/ CLAUDE.md` to see they exist ˢʳᶜ. No file mentions deny rules, managed settings, exit code 2, or converting written rules to enforcement ˢʳᶜ (grep "deny|managed|exit 2|enforce|AGENTS" found nothing relevant in the five references).
- Against AGENTS.md (115 lines, read in full): its rules are behavior and process rules ("Verify before presenting", "Ask before you build", "Plain words only", "Questions for you" section, three-draft limit, "never the client"). The tool detects code-tooling signals, not these. Could it turn them into hook/deny proposals? Only if the user prompts it with them; the skill has no step for it. Which of the 20+ rules are even hook-checkable is ⁱⁿᶠ. Likely candidates by my reading: "Git writes wait for Jackson's yes" (deny/ask rule on `git commit/add/push...`), "Helpers run on Sonnet or Haiku" (PreToolUse on Agent tool with model check), "End every message with Questions for you" (Stop hook). That mapping is mine, not the skill's. Fix: build it in Battery from the hook docs in `hooks-build/research/source/`, not from this skill.
- Verdict on fit: partial at best. It is a generic "what could I add" lister, not a rule-to-enforcement converter.

## 5. Overlap with installed skills (descriptions read)
- `update-config` (in session skill list): "Automated behaviors ('from now on when X'...) require hooks configured in settings.json ... Also use for: permissions, env vars, hook troubleshooting" ˢʳᶜ. This one actually writes hooks and permissions; the recommender never does. Strong overlap on the hook part, and update-config is the one that acts.
- `plugin-authoring` (session skill list): "Make a mod ... slash command, or hook on tool calls. Use to make, change or debug a mod or its hooks module" ˢʳᶜ. Overlaps on creating hooks.
- `harness-designing` (hd:setup): "Walks the five-layer design harness layer by layer. Detects existing harnesses + tools, offers per-layer scaffold / review / create / skip" ˢʳᶜ (hd-setup/SKILL.md). Overlaps on detect-and-recommend.
- `harness-architect` (plugin by leee880619-commits; harness-setup command): "Build a complete Claude Code harness ... 9-phase ... (scan, ... hooks/MCP, validation)"; harness-audit: "permission safety" ˢʳᶜ. Heavy overlap and goes further (writes hooks/MCP, audits permissions).
- `agentic-harness` (harness-setup / harness-review): "Build, extend, and maintain a project's agentic harness ... This skill writes files" / harness-review "read-only ... review, audit, or assess a harness" ˢʳᶜ. harness-review is the closest read-only twin.
- Could not find an `agentic-harness` or `harness-designing` plugin directory by name; descriptions came from skill files found by grep (paths under `~/.claude/plugins/synced/3d8c2b82-.../`). Which of these are enabled for Jackson is ⁱⁿᶠ.

## 6. Reputation
- Repo `anthropics/claude-plugins-official`: owner anthropics, 46,249 stars, Apache-2.0, last push 2026-11-06T07:27:34Z ˢʳᶜ (GitHub API).
- Plugin plugin.json: author "Anthropic", support@anthropic.com, v1.0.0 ˢʳᶜ.
- Last commit touching `plugins/claude-code-setup`: fc49e681, 2026-05-28, "recommender: add Convex to database/backend MCP coverage (#1981)"; before it, 2026-02-20 Apache LICENSE added ˢʳᶜ (commits.json).
- Official Anthropic-published, so it follows the "Anthropic is the tie-breaker" memory. skills.sh page returned only "Redirecting..." so install counts there were not read.

## 7. Verdict: REJECT as a root-cause fix; do not adopt as-is. (Optionally ADAPT one idea.)
Reasons, all sourced above:
1. It only prints suggestions; it has no step that reads rules and turns them into enforcement (section 4).
2. The root cause needs hooks/deny rules that actually run. `update-config` and `harness-review`/`harness-architect:audit` already cover writing hooks and auditing (section 5).
3. Its hook knowledge is formatter/.env/lock-file level; AGENTS.md rules are behavior rules it does not detect.
4. Safe to look at (read-only, no network code, official, Apache-2.0), and already on disk, so there is nothing to install and nothing gained by installing.
5. If anything is taken: copy its per-signal "detection -> recommended hook" table format into a Battery rule-to-hook map (ADAPT INTO BATTERY, a design idea only), and base the hook content on Anthropic's hooks guide in `hooks-build/research/source/`.

## Questions for you
1. Do you want me to check whether claude-code-setup is actually enabled (via /plugin)? Choices: yes / no. Default: yes.
2. Should a rule-to-hook map for AGENTS.md be a next task? Choices: yes / later / no. Default: later.
