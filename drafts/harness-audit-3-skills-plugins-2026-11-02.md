# Harness audit 3 of 3: skills and plugins (2026-11-02)

Read-only audit. No file was changed except this report. No secret is copied here.

Labels: [Sourced] = read from a file or page opened this session. [Inference] = my reasoning from named sources. [Judgment] = opinion. [Unverified] = not confirmed.

Path shorthand used below (full paths, nothing else abbreviated):

- `RPM` = `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm`
- `SKP` = `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/5b5b8580-af83-41cd-8518-616b0baf2269/3cae0860-a21e-48c1-8f97-df33f58e8069/skills`
- `TRANSCRIPT` = `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/d6e835f7-5408-4d63-b45f-cfaead2808ed.jsonl`
- `scratchpad` (my scripts and extracted tables) = `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/d6e835f7-5408-4d63-b45f-cfaead2808ed/scratchpad`

## What I opened

- `/Users/andre.richardson/.claude/settings.json` (all of it), `/Users/andre.richardson/.claude/plugins/installed_plugins.json`, `known_marketplaces.json`, the `plugins/synced/*` folders and their `.meta.json` files, `plugins/cache/*` (listing, sizes, version folders), `plugins/marketplaces/*` (listing).
- The skill listing that the assistant actually received this session, extracted from `TRANSCRIPT` (three `skill_listing` attachments, 544 skills each; first one 30,051 bytes). [Sourced]
- The agent listing and the hook-result attachments of the same session (`agent_listing_delta`, `hook_non_blocking_error`, `hook_success`, `hook_additional_context`, `mcp_instructions_delta`). [Sourced]
- Every SKILL.md and command file in the 53 desktop-library plugins under `RPM`, the 97 skills in `SKP`, 41 user skills in `/Users/andre.richardson/.claude/skills/`, 4 user commands in `/Users/andre.richardson/.claude/commands/`, 2 project skills in `/Users/andre.richardson/Documents/jackson-richards/.claude/skills/`, and the figma 2.2.157 and frontend-design 1.1.1 plugins in `/Users/andre.richardson/.claude/plugins/cache/claude-plugins-official/`. I parsed frontmatter of all 581 files with Ruby's YAML parser (0 parse errors) and a custom reader (names, descriptions, sizes). I read in full: both project skills, `using-superpowers`, `jx-handoff` head, `handoff`, `broker/SKILL.md` head, all hook definitions of the 11 hook-carrying plugins, `review-mode` plugin files, `sdlc-guard.mjs` head.
- Project and memory instructions: `/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md`, `/Users/andre.richardson/.claude/CLAUDE.md`, and memory files `user-name-jackson.md`, `rubrix-deprecated-for-battery.md`.
- Official docs fetched this session: https://code.claude.com/docs/en/skills , https://code.claude.com/docs/en/plugins-reference , https://agentskills.io/specification .
- Usage evidence: a grep of every `Skill` tool call in all transcripts under `/Users/andre.richardson/.claude/projects/` (489 calls, 129 distinct skills; counts in `scratchpad/skillcalls.txt`).

Key discovery about how skills reach a session [Inference from matching files to the listing; 527 of 544 listed names match files I read, the other 17 are bundled with the app]: `settings.json` enables only 2 plugins (`/Users/andre.richardson/.claude/settings.json` lines 179-182), but the session lists skills from 53 more plugins. Those come from the desktop app's library for the active account (folder `RPM`) plus the claude.ai skills library (`SKP`, shown as `anthropic-skills:*`). Two other account folders exist with different plugin sets (finding F14).

## 36 findings (6 high, 15 med, 15 low)

Counts: HIGH 6 (F1-F6), MED 15 (F7-F21), LOW 15 (F22-F36).

## Inventory

### Totals [Sourced unless marked]

| Measure | Value |
|---|---|
| Plugins enabled in `settings.json` | 2 (figma 2.2.157, frontend-design 1.1.1) |
| Plugins actually contributing to the session | 56 = 53 desktop-library plugins + `anthropic-skills` (97 skills from claude.ai library) + figma + frontend-design |
| Plugins installed in `installed_plugins.json` but not enabled | 30 of 32 (all except figma and frontend-design; the `figma` and `frontend-design` entries are the 2 enabled) |
| Skill/command files read | 584 (498 SKILL.md + 82 library-plugin command files + 4 user commands) |
| Names in the session listing | 544 (bare 60 incl. 17 app-bundled; plugin-prefixed 484) |
| Listing lines that include a description | 26 (9,747 bytes); name-only lines 518 (19,379 bytes) |
| Total listing size | 30,051 bytes, about 7,500 tokens (bytes / 4) |
| Size if every listed skill kept its full description | 188,926 bytes, about 47,000 tokens |
| Agent listing (separate attachment) | 133 agents, 28,234 bytes of lines, about 7,000 tokens; 126 come from plugins |
| Plugin-injected SessionStart text | 2,389 characters (research-superpowers), injected at each session start (twice in this session's file) |
| Plugin-provided MCP tools in the deferred tool list | 49 of 207 lines (figma 42, agentic-atlas 5, harness-designing context7 2) |
| Hook commands declared by plugins | 21 across 11 plugins (10 with hooks.json/inline hooks + harness-scope module); 11 fail on every call (F1) |
| Skills invoked at least once via the Skill tool in any local transcript | 106 of 544 listed (438 never) |

### Per source (skills / commands / agents / has hooks / has MCP / listed / bytes of name+description if fully listed)

| source | ver | skills | cmds | agents | hooks | mcp | listed | full-desc bytes |
|---|---|---|---|---|---|---|---|---|
| anthropic-skills (claude.ai library) | | 97 | 0 | 0 | - | - | 96 | 33,582 |
| agentic-council | 1.4.0 | 66 | 9 | 38 | - | - | 74 | 25,930 |
| sdlc-kit | 0.8.0 | 11 | 0 | 0 | Y | - | 11 | 16,137 |
| user skills (~/.claude/skills) | | 41 | 0 | 0 | - | - | 37 | 11,659 |
| ux-superpowers | 1.0.0 | 8 | 0 | 0 | Y | - | 8 | 11,587 |
| ultrapowers-dev | 1.2.0 | 55 | 0 | 0 | - | - | 55 | 10,535 |
| research-superpowers | 0.41.1 | 17 | 0 | 7 | Y | - | 17 | 7,859 |
| agent-protocols | 1.0.0 | 25 | 7 | 8 | Y | - | 32 | 7,424 |
| figma | 2.2.157 | 16 | 0 | 0 | - | Y | 16 | 7,208 |
| agentic-harness | 0.9.2 | 5 | 1 | 0 | - | - | 6 | 4,373 |
| scaffold | 1.0.0 | 0 | 24 | 0 | Y | - | 24 | 4,297 |
| design-skills | 1.0.0 | 10 | 0 | 0 | - | - | 10 | 4,151 |
| learning-framework | 0.2.0 | 13 | 0 | 0 | - | - | 13 | 3,972 |
| supermatt | 0.22.0 | 39 | 0 | 0 | - | - | 14 (25 hidden) | 3,850 |
| sdlc-assist | 0.11.1 | 9 | 1 | 0 | - | - | 10 | 3,368 |
| loop-and-gate-foundation | 0.5.0 | 10 | 0 | 0 | Y | - | 10 | 2,963 |
| harnesskit | 0.4.3 | 12 | 12 | 1 | Y | - | 24 | 2,834 |
| 10x-Team | 0.4.0 | 13 | 2 | 0 | - | - | 13 | 2,710 |
| agentic-atlas | 0.8.0 | 3 | 0 | 2 | - | Y | 3 | 1,853 |
| writing-quality | 0.2.3 | 4 | 0 | 0 | - | - | 4 | 1,457 |
| harness | 2.1.0 | 2 | 0 | 0 | - | - | 2 | 1,411 |
| prompt-enhancer-pack | 2.0.0 | 4 | 0 | 0 | - | - | 4 | 1,218 |
| finecomb | 0.1.4 | 1 | 0 | 0 | - | - | 1 | 1,106 |
| render-visual-skill | 1.0.5 | 1 | 0 | 0 | - | - | 1 | 1,043 |
| obsidian-notes | 0.2.1 | 1 | 0 | 0 | - | - | 1 | 1,039 |
| research-integrity | 1.5.0 | 1 | 0 | 0 | - | - | 1 | 976 |
| loopify | 1.1.1 | 1 | 0 | 0 | - | - | 1 | 877 |
| prompt-design | 0.1.5 | 1 | 0 | 0 | - | - | 1 | 802 |
| harness-designing | 3.0.0 | 4 | 0 | 13 | - | Y | 4 | 732 |
| cowork-plugin-management | 0.2.2 | 2 | 0 | 0 | - | - | 2 | 727 |
| prompt-enhancer | 1.0.5 | 1 | 0 | 0 | - | - | 1 | 703 |
| review-mode | 0.2.0 | 1 | 3 | 0 | - | Y (fails) | 4 | 639 |
| adversarial-review | 1.1.2 | 1 | 2 | 0 | - | - | 3 | 612 |
| harness-architect | 1.0.6 | 0 | 7 | 0 | Y | - | 3 | 612 |
| ai-mentor | 1.2.0 | 1 | 0 | 0 | - | - | 1 | 607 |
| adaptive-agent | - | 2 | 0 | 0 | - | - | 2 | 582 |
| prompt-fixer | 1.3.0 | 1 | 0 | 0 | - | - | 1 | 575 |
| agentic-sdlc | 0.4.1 | 2 | 1 | 35 | Y | - | 3 | 566 |
| readit | 0.2.0 | 1 | 1 | 3 | - | - | 2 | 556 |
| project skills (jackson-richards/.claude/skills) | | 2 | 0 | 0 | - | - | 2 | 514 |
| prompt-optimizer (plugin) | 1.1.0 | 1 | 0 | 0 | - | - | 1 | 513 |
| build-harness | 2.0.0 | 1 | 0 | 0 | - | - | 1 | 508 |
| audit-project | 5.3.0 | 1 | 3 | 0 | - | - | 3 | 507 |
| claude-md-management | 1.0.0 | 1 | 1 | 0 | - | - | 2 | 471 |
| obsidian-sync | 0.1.0 | 1 | 1 | 0 | - | - | 2 | 444 |
| persona | 0.1.0 | 1 | 0 | 0 | - | - | 1 | 425 |
| prompt-tightener | 1.0.0 | 1 | 2 | 0 | - | - | 3 | 404 |
| user commands (~/.claude/commands, 4 symlinks into the rubrix vault) | | 0 | 4 | 0 | - | - | 4 | 403 |
| ag2-agent-scaffold | 1.0.0 | 2 | 0 | 0 | - | - | 2 | 396 |
| harness-init | 1.1.0 | 1 | 0 | 0 | - | - | 1 | 239 |
| frontend-design | 1.1.1 | 1 | 0 | 0 | - | - | 1 | 239 |
| session-finder | 0.1.0 | 1 | 0 | 0 | - | - | 1 | 236 |
| driftproof | 0.25.0 | 0 | 4 | 0 | - | - | 1 (3 hidden) | 215 |
| claude-review-loop | 0.1.0 | 1 | 0 | 0 | Y | - | 1 | 200 |
| agent-sdk-dev | 1.0.1 | 0 | 1 | 2 | - | - | 1 | 80 |
| ag2-agent-reviewer / ag2-agent-guide / prompt-coach (agents only) | | 0-1 | 0 | 1 / 2 / 1 | - | - | 0 | 0 |
| harness-scope (hooks module only) | 0.1.3 | 0 | 0 | 0 | Y | - | 0 | 0 |

Source data: `scratchpad/items.json`, `scratchpad/plugins.json`, `scratchpad/rows.txt`. Bundled-with-app skills (17: dataviz, artifact-design, artifact-diagramming, artifact-capabilities, update-config, keybindings-help, code-review, simplify, fewer-permission-prompts, loop, schedule, claude-api, workflow-authoring, run, plugin-authoring, init, security-review) are not on disk under these folders and are not counted in the table.

Official limits used [Sourced, https://code.claude.com/docs/en/skills]:

- "the combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing to reduce context usage."
- "The budget scales at 1% of the model's context window. When the listing overflows, Claude Code drops descriptions starting with the skills you invoke least, so the skills you use most keep their full text."
- "set the `skillListingBudgetFraction` setting (for example, `0.02` = 2%) or the `SLASH_COMMAND_TOOL_CHAR_BUDGET` environment variable"; "set low-priority entries to `"name-only"` in `skillOverrides`".
- Agent Skills spec [Sourced, https://agentskills.io/specification]: name "Max 64 characters. Lowercase letters, numbers, and hyphens only" and "Must match the parent directory name"; description "Max 1024 characters".

## HIGH findings

### F1. Eleven plugin hooks fail on every tool call because `${CLAUDE_PLUGIN_ROOT}` is unquoted and the plugin path contains a space

- Severity: HIGH
- Where: hooks.json files under `RPM`, for 6 plugins:
  - `RPM/plugin_01MgtkD7EUHGzX19mqJxqNKw/hooks/hooks.json` (harnesskit) line 9 `"command": "${CLAUDE_PLUGIN_ROOT}/hooks/session-start.sh",` ; line 21 `... /hooks/guardrails.sh` ; line 50 `... /hooks/session-end.sh` (also post-edit-lint.sh, post-edit-typecheck.sh)
  - `RPM/plugin_0132p3SxJ2FRuEPJvPDDDM4L/hooks/hooks.json` (claude-review-loop) line 9 `"command": "${CLAUDE_PLUGIN_ROOT}/hooks/stop-hook.sh"`
  - `RPM/plugin_01DpdPq66Rsq3m5tJQxkez9d/hooks/hooks.json` (agent-protocols) line 8 `"command": "bash ${CLAUDE_PLUGIN_ROOT}/hooks/session-start.sh"`
  - `RPM/plugin_01M4rkrY6qj9T2XAwJGoEjKr/hooks/hooks.json` (loop-and-gate-foundation) lines 4-5 `.../scripts/inject-operating-rules.sh` and `.../scripts/session-start-hook.sh`
  - `RPM/plugin_01F8TRKmiNbrR8ibeKEHXDaU/.claude-plugin/plugin.json` (sdlc-kit) line 31 `"command": "python \"${CLAUDE_PLUGIN_ROOT}/hooks/post-vault-write.py\""` (quoted, but fails for another reason: `python` is not on PATH)
  - `RPM/plugin_01TyARE8KFXzLS5Siy64f4Ey/hooks/hooks.json` (ux-superpowers) line 8 `"type": "prompt"` on a SessionStart event
- Evidence [Sourced, `TRANSCRIPT`, 985 `hook_non_blocking_error` attachments, 375,619 bytes, this one session]: stderr `Failed with non-blocking status code: /bin/sh: /Users/andre.richardson/Library/Application: No such file or directory`, exit code 127, on 262 PreToolUse (guardrails.sh), 260 PostToolUse (post-edit-typecheck.sh), 260 PostToolUse (post-edit-lint.sh), 89 Stop (session-end.sh), 89 Stop (stop-hook.sh), 8 SessionStart; 16 times `/bin/sh: python: command not found`; once `prompt-type hooks are not supported for SessionStart events (no conversation context is available). Use a command-type hook instead.`
- Why it causes trouble: The plugin folder is `.../Application Support/...`, so the shell splits the unquoted path at the space and the script never runs. The docs say "Shell-form hooks and monitor commands: wrap the variable in double quotes so a path with spaces stays one word" [Sourced, https://code.claude.com/docs/en/plugins-reference]. Effects: (a) every protection these plugins promise (harnesskit guardrails, lint/typecheck after edit, review-loop stop gate, agent-protocols startup, loop-and-gate operating rules) silently does nothing; (b) each tool call writes error records into the transcript (985 in one session); (c) at session start 9 hook errors appear (8 failed commands + 1 rejected prompt hook), which fits "opening the app is a headache" [Inference: I did not see the UI, only the records].
- Fix: Do not patch the files (the app re-syncs and overwrites them). Remove the six plugins from the library for this account (harnesskit, claude-review-loop, agent-protocols hook part, loop-and-gate-foundation, sdlc-kit, ux-superpowers). If any is wanted, install it with `claude plugin install` into a path with no space (the Claude Code cache under `/Users/andre.richardson/.claude/plugins/cache/` has none) and report the quoting bug to the plugin authors.

### F2. The listing gives only a name for 518 of 544 skills, including both of Jackson's own mandated skills

- Severity: HIGH
- Where: skill listing attachment in `TRANSCRIPT` (extracted to `scratchpad/L1.txt`); the budget rule is in the docs; `/Users/andre.richardson/.claude/settings.json` has no `skillListingBudgetFraction`, no `skillOverrides`, no `SLASH_COMMAND_TOOL_CHAR_BUDGET`.
- Excerpt [Sourced, `scratchpad/L1.txt` lines 38 and 39]: `- claims-verification` and `- deep-learn` (no description follows). Only 26 lines have descriptions, e.g. `- grilling: Grill the user relentlessly about a plan, decision, or idea. ...`.
- Why: The model picks a skill from the listing. `deep-learn`'s description (`/Users/andre.richardson/Documents/jackson-richards/.claude/skills/deep-learn/SKILL.md` line 3: `Use for any teach, explain, walk-me-through, quiz, cheat sheet, "help me understand", "wait" or "check" request.`) and `claims-verification`'s (line 3: `Use when he types /claims-verification, says "check", or doubts an answer.`) never reach the model. Only the one line in the project `CLAUDE.md` (line 7: `use the `deep-learn` skill`) steers it. 518 descriptions are dropped because all 544 descriptions together are 188,926 bytes and do not fit in the budget (the listing is 30,051 bytes) [Inference: budget fraction taken from docs; exact byte budget not confirmed]. Which skills keep descriptions is by recent use, so it differs between sessions (F22).
- Fix: (1) Cut the listing (F17). (2) Add to `/Users/andre.richardson/.claude/settings.json`: `"skillOverrides"` with `"off"` for zero-use skills and `"name-only"` for rarely used ones, so the budget is spent on `deep-learn`, `claims-verification`, `grilling`, `figma-*`, `frontend-design`. (3) Optionally raise `skillListingBudgetFraction` to 0.02. (4) Run `/doctor` and `/skill-doctor` (docs: "Run `/skill-doctor` to see what each of your skills costs and how often it gets used") to confirm.

### F3. Three "invoke a skill before ANY response" meta-skills contradict Jackson's "question first" rule and fire on everything

- Severity: HIGH
- Where:
  - `/Users/andre.richardson/.agents/skills/using-superpowers/SKILL.md` (linked from `/Users/andre.richardson/.claude/skills/using-superpowers`) line 3: `description: Use when starting any conversation - establishes how to find and use skills, requiring Skill tool invocation before ANY response including clarifying questions`; line 11: `If you think there is even a 1% chance a skill might apply to what you are doing, you ABSOLUTELY MUST invoke the skill.`
  - `agent-protocols:using-agent-skills` (`RPM/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/using-agent-skills/SKILL.md`): listed with the description `Discovers and invokes agent skills. Use when starting a session or when you need to discover which skill applies to the current task.`
  - `research-superpowers:using-research-powers`: `Requires Skill tool invocation before ANY response, including clarifying questions.`
- Contradiction [Sourced]: `/Users/andre.richardson/.claude/CLAUDE.md`: `The question comes before the first action.` and `Ask, never assume. Before starting ANY task ...`. Also global CLAUDE.md "Useful skills" lists `using-superpowers` by name.
- Why: With 544 skills almost anything has "a 1% chance" of a match, so the rule forces a skill call (and a body load of 4-30 KB) before the assistant may even ask a clarifying question. Three skills push the same "before any response" rule with different skill sets. `using-superpowers` is the only one that is a bare, always-visible name. [Inference on effect; the text is [Sourced].]
- Fix: Delete the link `/Users/andre.richardson/.claude/skills/using-superpowers` (and remove `using-superpowers` from the "Useful skills" line in global CLAUDE.md, which is a different auditor's file), disable `agent-protocols` and `research-superpowers` (F16, F17), or set `skillOverrides` to `"off"` for all three.

### F4. Ten of Jackson's user skills are broken symlinks, including `broker`, which global CLAUDE.md says auto-triggers in WLU

- Severity: HIGH
- Where (symlink in `/Users/andre.richardson/.claude/skills/` -> missing target):
  - `broker` -> `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/wlu/rubrix/broker`
  - `eval-audit`, `eval-driven-dev`, `llm-obs-trace-rca`, `phoenix-evals`, `post-mortems-retrospectives`, `postmortem-writing`, `research-synthesize`, `self-improving-agent` -> `.../jackson-dev/agentic/wlu/rubrix/skills/<name>`
  - `caveman-compress` -> `../../.agents/skills/caveman-compress` (target does not exist anywhere under `/Users/andre.richardson/.agents/skills`)
- Evidence [Sourced]: `ls /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/wlu` -> `No such file or directory`. The files moved: `broker/SKILL.md` is now at `.../jackson-dev/agentic/rubrix/components/broker/SKILL.md` (frontmatter `name: broker`, 14,965 bytes) and the 8 skills at `.../jackson-dev/agentic/rubrix/global/skills/<name>`. The session listing has no `broker` entry.
- Why: `/Users/andre.richardson/.claude/CLAUDE.md` line 161 says `Full testing contract → broker skill (auto-triggers in WLU)` and line 81 points TL-authority rules at the broker skill. The skill the file promises is not loaded, so WLU sessions run without it and the assistant cannot follow what the file says. Also, memory says rubrix is being retired (`/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory/rubrix-deprecated-for-battery.md`: `Rubrix will be deprecated in favor of battery`), so re-pointing needs his decision.
- Fix: Jackson decides per skill: re-point (`ln -sfn /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/broker /Users/andre.richardson/.claude/skills/broker`, and the same for the 8 under `.../agentic/rubrix/global/skills/`) or delete the dead links. Delete `caveman-compress` (no target). Update global CLAUDE.md lines that name the broker skill if it is retired (other auditor).

### F5. The two project skills tell the assistant to call him "Andre"; his memory says to use "Jackson"

- Severity: HIGH
- Where: `/Users/andre.richardson/Documents/jackson-richards/.claude/skills/deep-learn/SKILL.md` line 3 `Teach Andre any topic`, line 8 `This skill teaches Andre so that he can **use** what he learns`, 17 occurrences of "Andre"; `/Users/andre.richardson/Documents/jackson-richards/.claude/skills/claims-verification/SKILL.md` line 3 `Andre's manual trust override.`, 6 occurrences.
- Contradiction [Sourced]: `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory/user-name-jackson.md`: `Use Jackson in replies and in new or living rule files.` The repo `CLAUDE.md` also says Jackson (line 17: `/claims-verification` is Jackson's manual override).
- Why: Whenever either skill loads, its text (which the model treats as instructions) says Andre 23 times; the listing description itself says "Andre". That is a direct, repeatable source of "breaks a rule he stated". [Inference: effect on wording; text is Sourced.]
- Fix: Replace "Andre" with "Jackson" in both SKILL.md files (and in the copies in F7). Keep quotes of his past words as written (the memory file allows that).

### F6. The `review-mode` plugin's MCP server fails to start in every session

- Severity: HIGH
- Where: `RPM/plugin_01UQLjTKoAmyM5Q2atwite1W/.mcp.json`, and `RPM/plugin_01UQLjTKoAmyM5Q2atwite1W/.claude-plugin/plugin.json` line 14 `"mcpServers": "./.mcp.json"`.
- Excerpt of `.mcp.json` (lines 1-7): `{ "review-mode": { "command": "review-mode-mcp", "args": [], "type": "stdio" } }`
- Evidence: Session start message: `plugin:review-mode:review-mode (ENOENT): "Executable not found in $PATH: stdio"`. `which review-mode-mcp` -> `review-mode-mcp not found`. The plugin's `README.md` lines 11-15: it needs the VS Code extension, `uv`, and `uv tool install review-mode-mcp`; line 19: `This plugin is not currently published on the official marketplace`.
- Why: (a) the server binary was never installed; (b) the file has no `mcpServers` wrapper and is named both by the default `.mcp.json` rule and by `plugin.json`, so it is loaded twice and the error text blames `stdio` (the `type` value), which hides the real cause [Inference: the "stdio" in the message is the `type` value; I did not run the loader]. The plugin also adds 4 skills (`review-mode:review-mode` twice in the listing, `implement-review`, `update-plan`) that cannot work without the server.
- Fix: Remove the review-mode plugin from this account's library (he has no recorded use: 0 of 489 Skill calls). If wanted: `uv tool install review-mode-mcp` and install the VS Code extension.

## MED findings

### F7. Three diverging copies of `deep-learn` and two names for the check skill

- Severity: MED
- Where: (1) `/Users/andre.richardson/Documents/jackson-richards/.claude/skills/deep-learn/SKILL.md` (9,961 bytes, loaded); (2) `/Users/andre.richardson/Documents/jackson-richards/deep-learn-SKILL.md` (differs from (1) per `diff -q`); (3) `/Users/andre.richardson/.claude/skills/synced/5b5b8580-af83-41cd-8518-616b0baf2269_3cae0860-a21e-48c1-8f97-df33f58e8069/deep-learn/SKILL.md` (10,030 bytes, from claude.ai).
- Excerpts [Sourced, diff of (3) vs (1)]: (3) line 51 `use the brief in `check-claims` Step 3` vs (1) `use the brief in `claims-verification` Step 3`; (3) also has an extra `checks/` line (line 153) the project copy lacks. The synced library has `check-claims` (description: `Andre's manual trust override. Use when he types /check-claims`) while the project skill is `claims-verification` and `CLAUDE.md` line 17 names `/claims-verification`.
- Why: Docs: a local skill wins over a synced one with the same short name, and the synced one is reachable as `/anthropic-skills:<name>` ("`/<name>` runs the other command, and the synced skill runs only as `/anthropic-skills:<name>`") [Sourced, https://code.claude.com/docs/en/skills]. So `deep-learn` is safe in the repo, but outside `jackson-richards` (for example in WLU or Battery) the project skill does not load at all, while the claude.ai copy (not listed today) points at `check-claims`. Three texts will drift. [Inference]
- Fix: Keep one source of truth (the project skill). Delete `/Users/andre.richardson/Documents/jackson-richards/deep-learn-SKILL.md` or make it a pointer. Rename or remove the claude.ai `check-claims` and `deep-learn` so only one name each exists. Decide whether `deep-learn` should be user-level (`/Users/andre.richardson/.claude/skills/deep-learn`) so it loads in every folder.

### F8. "check", "teach", "explain" are claimed by several skills; none of them see his two skills' triggers

- Severity: MED
- Where: `deep-learn` description line 3 (`"wait" or "check" request`) and `claims-verification` description line 3 (`says "check"`) both claim "check". Competing skills with teach/explain/quiz/understand triggers [Sourced, descriptions]: `/Users/andre.richardson/.claude/skills/teach/SKILL.md` (`Teach the user a new skill or concept, within this workspace.`, hidden), `supermatt:teach` (hidden), `learning-framework:learn` (`Adult learning & knowledge management meta-router`), `learning-framework:feynman-technique`, `codebase-to-course`, `readit:codebase-book`, `ai-mentor:mentor`, `anthropic-skills:explain-usage`, `writing-quality:claim-boundary-checker` (fact checking), `anthropic-skills:docs` (cheat sheet).
- Why: Rule in project `CLAUDE.md` line 7 sends "teach/explain/quiz/cheat sheet/wait/check" to `deep-learn`, but line 17 sends "check" (a claims audit with receipt) to `claims-verification`. `deep-learn` also contains "check" in its trigger. Two skills claim the same word and, since both are name-only in the listing (F2), the assistant has nothing to choose with. [Inference]
- Fix: In `deep-learn` description drop `or "check"`; keep "check" only in `claims-verification`. Turn off `learning-framework`, `ai-mentor`, `codebase-to-course`, `readit` (F17) so no other teacher is in the listing.

### F9. Heavy duplication: the same job is offered by 3 to 12 skills from different sources

- Severity: MED
- Evidence: table from `scratchpad` (grouped by base name, then by description text). Groups (each member `path-or-id | description start`) [Sourced]:
  - Grilling / interview: `/Users/andre.richardson/.claude/skills/grilling` (`Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrase.`), `supermatt:grilling` (same sentence, longer trigger list), `/Users/andre.richardson/.claude/skills/grill-me` and `supermatt:grill-me` (`A relentless interview to sharpen a plan or design.`, both hidden), `supermatt:grill-with-docs`, `anthropic-skills:interview-me` (`One-question-at-a-time interview to extract what the user actually wants before any spec, plan, or code.`), `loop-and-gate-foundation:profile-interview`, `ultrapowers-dev:multi-agent-debate`. 8 skills for one need; memory `interview-format.md` already defines how he wants it.
  - Code review (12): bundled `code-review`, `simplify`, `anthropic-skills:code-review`, `supermatt:code-review` (`Review the changes since a fixed point ... along three axes`), `/Users/andre.richardson/.claude/skills/two-axis-review` (`... along two axes`), `/Users/andre.richardson/.claude/skills/coding-standard-review`, `agent-protocols:review`, `agent-protocols:code-review-and-quality`, `scaffold:review`, `audit-project:audit-project`, `claude-review-loop:review-loop`, `adversarial-review:adversarial-review`, `sdlc-kit:sdlc-review` (triggers "review PR #42"), `ux-superpowers:ux-validate` (triggers "review this PR before we ship"). `two-axis-review` and `supermatt:code-review` are the same skill at two versions.
  - Idea / plan / council: `agent-protocols:idea-refine` (`Use "idea-refine" or "ideate" to trigger.`), `supermatt:ideate`, `/Users/andre.richardson/.claude/skills/refining-iteratively`, `agentic-council:brainstorm`, `agentic-council:council`; plans: `agent-protocols:plan`, `scaffold:plan`, `/Users/andre.richardson/.claude/skills/superplan`, `sdlc-assist:planning-and-task-breakdown`, `agent-protocols:planning-and-task-breakdown`, `adversarial-review:adversarial-plan`, `anthropic-skills:planning-with-files`, `anthropic-skills:prd-planner`, `/Users/andre.richardson/.claude/commands/rubrix-plan.md`.
  - Byte-identical or near-identical pairs across sources: `karpathy-guidelines` (user, `agent-protocols:karpathy-guidelines`), `claude-md-improver` (user, `claude-md-management:claude-md-improver`), `typescript-advanced-types` (user and `anthropic-skills:typescript-advanced-types`, same 16,806 bytes), `resolving-merge-conflicts` (user, `supermatt:`), `handoff` (user, `supermatt:handoff`, `agentic-council:handover`), `sdlc-assist:{context-engineering, incremental-implementation, spec-driven-development, test-driven-development, planning-and-task-breakdown}` vs the same five in `agent-protocols`.
  - Prompt rewriters (7): `prompt-optimizer` (user), `prompt-optimizer:optimize`, `prompt-enhancer:enhance`, `prompt-enhancer-pack:enhance` (+3 variants), `prompt-fixer:prompt-fixer`, `prompt-tightener:prompt-tightener` (+2), `prompt-design:prompt-design`.
  - Frontend design (4): `frontend-design:frontend-design`, `ultrapowers-dev:frontend-design`, `agent-protocols:frontend-ui-engineering`, `design-skills:*`.
- Why: Same name or same trigger from different plugins means which one runs depends on listing order and on which kept a description (F2). Different versions produce different procedures for the same request. [Inference]
- Fix: Pick one owner per job (see Recommended set) and set the others `"off"` in `skillOverrides`.

### F10. Aggressive "You MUST use this" / "trigger IMMEDIATELY" descriptions override the model's judgment

- Severity: MED
- Where [Sourced]: `RPM/plugin_013x9zoc4N3Qk7YUn7C4gExZ/skills/cto/SKILL.md` line 3 `description: "You MUST use this for strategic technology decisions - build vs buy, architecture direction, ..."` and the same opener on all 13 `10x-Team:*` skills (cto, dba, devops-engineer, engineering-manager, principal-architect, product-manager, qa-engineer, sde, security-engineer, senior-engineer, sre, staff-engineer, and `10x-team` = `You MUST use this when building projects end-to-end. Orchestrates all 12 team roles`). `ux-superpowers:persona-builder` / `user-journey`: `trigger this skill IMMEDIATELY whenever the user ...`; `ux-superpowers:ux-validate`: `always invoke on phrases like "review this PR before we ship"`. Counts of descriptions with MUST/ALWAYS/MANDATORY/whenever: 10x-Team 13, figma 10, anthropic-skills 8, ux-superpowers 7.
- Why: `10x-team` and `sde` push "build end to end" and "hands-on coding" onto the assistant, against global CLAUDE.md `Ask, never assume` and memory `ask-before-building.md`. The `figma` ones are legitimate (figma-use is a hard prerequisite, matches memory `figma-skills-first.md`). [Judgment on 10x-Team/ux-superpowers]
- Fix: Turn off `ux-superpowers`; keep `10x-Team` only if wanted, as `"user-invocable-only"` in `skillOverrides` so it cannot fire on its own. Keep the `figma` ones.

### F11. `agentic-council:ship` is a push-and-merge pipeline that contradicts "Git writes need Jackson's yes"

- Severity: MED
- Where: `RPM/plugin_0117HttQ6dSS1rk8LYjJZcLw/commands/ship.md` line 3 `description: "Post-council pipeline: implement GitHub issues, review PRs, iterate on findings, and merge. Issues in, merged PRs out."`, line 4 `allowed-tools: Bash(git checkout:*), ... Bash(git push:*), Bash(git add:*), Bash(git commit:*), ... Bash(git merge:*), Bash(gh issue:*), Bash(gh pr:*), ...`. `RPM/plugin_0117HttQ6dSS1rk8LYjJZcLw/commands/_council-engine.md` line 1277: `Auto-commit during execution:`.
- Contradiction [Sourced]: memory `git-writes-need-jacksons-yes.md` (listed in `MEMORY.md`): "every git write command waits for his yes, per command".
- Why: `allowed-tools` pre-approves git push/merge/gh pr for the length of the command, which can bypass the per-command yes. The command is in the listing as `agentic-council:ship`. [Inference on bypass; the allowed-tools line is Sourced.]
- Fix: Disable `agentic-council` (F17), or set `agentic-council:ship` to `"off"`. Note: `sdlc-guard.mjs` in `agentic-sdlc` asks before git commit/push, but that is a different plugin and only protects when `agentic-sdlc` is active.

### F12. `10x-Team:commit` hard-codes a Claude co-author line

- Severity: MED
- Where: `RPM/plugin_013x9zoc4N3Qk7YUn7C4gExZ/commands/commit.md` line 27 `Co-Authored-By: Claude Opus 4.6 (1M context) <noreply@anthropic.com>` (also lines 56, 65, 73). The file has no frontmatter at all.
- Contradiction [Sourced]: memory `no-coauthor-lines.md`: "never add Claude/Anthropic Co-Authored-By or noreply lines to commits or PRs".
- Why: Invoked as `/10x-Team:commit` it tells the assistant to add exactly what he banned. It is not in today's listing (hidden because the file has no metadata) but is typeable. [Inference]
- Fix: Disable `10x-Team` or remove the plugin; do not edit the synced copy (it is overwritten).

### F13. The agent listing costs about 7,000 tokens and exposes documentation files as agents

- Severity: MED
- Where: `TRANSCRIPT` `agent_listing_delta`: 133 lines, 28,234 bytes; per source: agentic-council 38 (4,891 B), agentic-sdlc 35 (6,183 B), harness-architect 13 (1,922 B), harness-designing 13 (2,609 B), agent-protocols 8, research-superpowers 7, readit 3, others. Bogus entries from `RPM/plugin_01EyDrBvkaxuUXaz7iQFeMX1/agents/research/references/`: `harness-designing:research:references:README: Agent from harness-designing plugin (Tools: All tools)`, `...:article-draft-stop-chasing-design-tools`, `...:article-quote-finder-corpus`.
- Why: Every session pays for 126 plugin agents (about 26 KB). 38 council personas and 35 SDLC phase agents are not used in his recorded Skill calls (agentic-council skills: 15 calls, mostly `artisan-*` and `handover`; agentic-sdlc: 0). Three listed "agents" are reference documents that happen to sit under `agents/`; they are "All tools" agents with no real instructions. [Sourced counts; usage is from local transcripts only]
- Fix: Disabling agentic-council, agentic-sdlc, harness-architect, harness-designing, research-superpowers, readit, agentic-atlas, ag2-*, agent-sdk-dev, prompt-coach removes about 21.8 KB (about 5,400 tokens) from the agent listing (sum of the per-plugin bytes above).

### F14. Three separate plugin sets (one per organization/account) are stored and synced, with up to 84 duplicate copies

- Severity: MED
- Where: `/Users/andre.richardson/.claude/plugins/synced/` has `3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0_71a9b085-a3fe-470e-9c66-bfb486e4c918` (48 plugins), `5b5b8580-af83-41cd-8518-616b0baf2269_3cae0860-a21e-48c1-8f97-df33f58e8069` (49, the active one), `5b5b8580-af83-41cd-8518-616b0baf2269_71a9b085-a3fe-470e-9c66-bfb486e4c918` (48 plugins plus 84 `~g2` duplicate folders). Total 311 MB. Desktop equivalents live under `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/{3cae0860...,71a9b085...}/*/rpm/`. Four `anthropic-skills` variants (`skills-plugin/*/*`): 136, 97, 19, 11 skills.
- Evidence: Skill calls in old transcripts name plugins that are not in today's listing: `zizi-skills:find-skills`, `superpowers`, `engineering`, `design`, `shazam` (9+3+3+2+1 calls). Today's listing matches the 5b5b/3cae set (96 of 97 `anthropic-skills` names present; 79 of 136 for the 3d8c set).
- Why: Which account he is signed in to changes which of ~550 skills exist, so the same prompt can behave differently from one login to the next. [Inference]
- Fix: Decide the one account used for coding. Remove the plugin sets of the other organization from its claude.ai Organization library / "My Uploads" so the sync stops pulling them (the sync happens in the background; docs: "Claude Code downloads your account's skills into `~/.claude/skills/synced/` in the background"). To stop skills syncing into Claude Code at all, set `syncClaudeAiSkills` to `false` (docs).

### F15. About 12 claude.ai library skills reference files that were never uploaded

- Severity: MED
- Where (`SKP/<name>/` contains only SKILL.md; counts from `scratchpad/refs.py`): `ckmdesign` 26 missing files (e.g. `references/banner-sizes-and-styles.md`), `skill-development` 17, `ckmdesign-system` 15, `pnpm` 13 (`SKP/pnpm/SKILL.md` line 20 `[core-cli](references/core-cli.md)`), `agent-development` 6, `performance-engineer` 5, `qa-expert` 5, `api-designer` 4, `debugger` 4, `reactcomponents` 4, `test-automator` 4, `api-documenter` 3, `critique` 3, `mcp-integration` 3, `refactoring-specialist` 3, plus 8 more with 1 each. Verified: `find SKP/pnpm -type f` -> 1 file.
- Why: Each skill loads, then points at `references/*.md` and `scripts/*.py` that do not exist; the assistant either errors or invents the content. [Inference on behavior; the missing files are Sourced.]
- Fix: Disable these in the claude.ai library or `skillOverrides` -> `"off"`; the 92 `anthropic-skills` calls in his history are concentrated in the design set (animate, polish, normalize, delight, clarify, bolder, arrange, typeset, taste-design, visual-design-foundations, skill-creator, interview-me), none of which is in this broken list except `critique`.

### F16. `research-superpowers`: theology/humanities research suite with a hook that injects text at every session start

- Severity: MED
- Where: `RPM/plugin_01J7nteX74onvNV7VJhtuGhh/hooks/hooks.json` (SessionStart, `startup|clear|compact`, command `"${CLAUDE_PLUGIN_ROOT}/hooks/run-hook.cmd" session-start`); injected text visible in `TRANSCRIPT` `hook_additional_context` (2,389 characters): `You have the **research-superpowers** plugin. Below is an index of available skills ...`. Skill description of `research-superpowers:literature-review`: `Systematic literature search for theology, biblical archaeology, ancient history, and digital humanities.`
- Why: This plugin is the only one whose hook runs successfully at start (it is quoted), so it adds a skill index plus its own "before ANY response" meta-skill (F3) to every session, for a domain unrelated to WLU or his learning workspace. 17 skills + 7 agents. Many skills point at scripts that are not in the plugin (`scripts/bib-search.py`, `scripts/library.py`, `scripts/lint-wiki.py` missing in 11 skills' references; they belong to a project template). 6 Skill calls total in his history. [Sourced counts]
- Fix: Disable `research-superpowers`.

### F17. 35 plugins (104 listed skills, 14.8 KB of agent lines) have no recorded use

- Severity: MED
- Evidence [Sourced, `scratchpad/skillcalls.txt`]: of 544 listed skills, 438 were never invoked via the Skill tool in any local transcript. Plugins with zero calls: learning-framework (13), harnesskit (12), sdlc-kit (11), loop-and-gate-foundation (10), prompt-enhancer-pack (4), harness-designing (4), writing-quality (4), prompt-tightener (3), adversarial-review (3), harness-architect (3), agentic-sdlc (3), review-mode (3), agentic-atlas (3), audit-project (2), readit (2), adaptive-agent (2), cowork-plugin-management (2), ag2-agent-scaffold (2), harness (2), and 16 single-skill plugins (agent-sdk-dev, driftproof, obsidian-sync, build-harness, claude-review-loop, obsidian-notes, ai-mentor, session-finder, prompt-enhancer, finecomb, prompt-fixer, persona, harness-init, research-integrity, loopify, render-visual-skill).
- Why: Each adds a name (30-60 bytes) and takes away listing budget; 11 of them carry hooks (F1) and 3 carry MCP servers (F6). Limit of this evidence: Skill-tool calls only; commands he typed as `/name` are not counted (they appear differently in transcripts) [Unverified].
- Fix: See "Recommended minimal set".

### F18. `harnesskit` defines every command twice (a skill and a command with the same name)

- Severity: MED
- Where: `RPM/plugin_01MgtkD7EUHGzX19mqJxqNKw/skills/apply/SKILL.md` line 3 `description: Review and apply improvement proposals from /harnesskit:insights — presents diffs for approval` and `RPM/plugin_01MgtkD7EUHGzX19mqJxqNKw/commands/apply.md` line 2 (same text). Same for apply, architect, dev, init, insights, lint, prd, setup, status, test, typecheck, worktree (12 pairs). The listing therefore shows `harnesskit:apply` once but my parse finds two files each; `architect` has two different descriptions (`Design agent teams for your domain using 6 orchestration patterns ...` vs `... using orchestration patterns`).
- Why: Two sources for one name; which text wins is not defined in the files. Plus the 5 harnesskit hooks all fail (F1). [Inference]
- Fix: Disable `harnesskit`.

### F19. `scaffold` hooks depend on `$CLAUDE_TOOL_INPUT` and print a "SESSION END" banner after every reply

- Severity: MED
- Where: `RPM/plugin_01Nwf8TECo4H1mutGD57zTZA/hooks/hooks.json`: Stop hook (line 9) `echo ''; echo '=== SESSION END ==='; echo 'Before you close:'; echo '  1. Run /context-save to persist state'; echo '  2. Update status file in memory'; echo '  3. Append to session log in Obsidian'; echo 'Next session: run /preload first.'`; PreToolUse/PostToolUse hooks (lines 20, 29, 40, 49) start with `echo "$CLAUDE_TOOL_INPUT" | python3 -c ...`.
- Evidence: `TRANSCRIPT` `hook_success`: this Stop command ran 89 times (79,920 bytes of attachments) in one session, i.e. after every reply, not at session end. The four `CLAUDE_TOOL_INPUT` hooks produce no `hook_success` records and all end with `|| true`.
- Why: The banner is noise on every turn and names steps (`Update status file in memory`, `Append to session log in Obsidian`) that compete with his own memory and vault rules. Whether `$CLAUDE_TOOL_INPUT` is set at all is not confirmed [Unverified; the docs I opened describe hook input as JSON on stdin]; if it is not, the "danger", "branch guard" and "secrets guard" checks never trigger, which gives false safety.
- Fix: Disable `scaffold` (24 commands, 4 calls in his history). Keep his own gates in `settings.json` (other auditor).

### F20. Four slash commands and nine skill links still point into the rubrix vault he is retiring

- Severity: MED
- Where: `/Users/andre.richardson/.claude/commands/` -> `brocard-capture-rule.md`, `broker-worklog-status.md`, `init-card.md` (targets `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/global/commands/*.md`, exist) and `rubrix-plan.md` (target `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/commands/rubrix-plan.md`, exists). All four appear in the listing (`- rubrix-plan`, `- brocard-capture-rule`, ...). `rubrix-plan.md` line 1 description: `Produce a Rubrix-conforming plan that cites Cortex and AGENTS.md before editing WLU code.`
- Contradiction [Sourced]: memory `rubrix-deprecated-for-battery.md`: "Treat each rubrix piece as "migrate to battery or retire", decided with Jackson." (`MEMORY.md` line 8 repeats it.)
- Why: A deprecated system still has slash commands in the live listing; `rubrix-plan` says "the Gauntlet gate requires a written plan", which refers to a gate that is part of the retired system. [Inference]
- Fix: Jackson decides: migrate (Battery has `jx-*` skills at `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/`; only `jx-handoff` is linked into user scope) or retire (remove the four links). I did not change anything.

### F21. Battery's own project skills duplicate plugin and user skills when Jackson works inside Battery

- Severity: MED
- Where: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/` has 34 entries: `10x-team`, `cto`, `dba`, `devops-engineer`, `engineering-manager`, `principal-architect`, `product-manager`, `qa-engineer`, `sde`, `security-engineer`, `senior-engineer`, `sre`, `staff-engineer` (copies of the 10x-Team plugin), `implement`, `ship-pr` (copies of supermatt), and 10 `jx-logic-*` skills that duplicate `/Users/andre.richardson/.agents/skills/{reasoning-chain, reasoning-guide, red-teaming-ideas, ...}` (they differ: `diff -rq` reports differences). The `cto` copy still says `description: "You MUST use this for strategic technology decisions ...`.
- Why: Inside Battery, project skills load next to user skills and the plugin; both `cto` (project) and `10x-Team:cto` (plugin) and `reasoning-chain` + `jx-logic-reasoning-chain` are listed. [Inference]
- Fix: Decide per skill which copy is canonical. Remove the 10x-Team plugin copies if Battery's are the ones he trusts.

## LOW findings

### F22. Which skills keep descriptions changes between sessions

- Severity: LOW
- Evidence [Sourced, `scratchpad/L1.txt` vs `L2.txt`, same session file, 3 hours apart]: `agentic-council:handover` and `claude-md-management:revise-claude-md` have descriptions in L1 but not in L2; `agent-protocols:idea-refine` is the reverse. Listing size 30,051 vs 30,041 bytes.
- Why: Trigger text is not stable, so the same wording can pick different skills on different days. [Inference]
- Fix: Same as F2; once only essential skills remain, all fit with descriptions.

### F23. 120 skills have a frontmatter `name` that differs from the folder; the listing prints both names

- Severity: LOW
- Where [Sourced, `scratchpad` parse]: agentic-council 62 (folder `advocate-a11y-audit`, name `a11y-audit`); ultrapowers-dev 55 (name `Agent Loop`, `Auth & Security`, `C/C++ Best Practices`, `Next.js Patterns`); harness-designing 4 (name `hd:learn`); anthropic-skills 6 (`ckm:design`, `react:components`, `Agent Development`, `MCP Integration`, `Skill Development`).
- Excerpt: `agentic-council:advocate-a11y-audit (agentic-council:a11y-audit)`, `ultrapowers-dev:architecture (ultrapowers-dev:Architecture)` in the listing.
- Why: Against the spec: name "Must match the parent directory name" and "Lowercase letters, numbers, and hyphens only" [Sourced, https://agentskills.io/specification]. Claude Code's docs say only that a name with `<`, `>` or control characters is refused. A colon in a name (`ckm:design`) collides with the `plugin:skill` separator. Cost: every one of these lines is printed twice. [Inference on collision]
- Fix: Disable the plugin or ignore; do not edit synced files.

### F24. Eight skill descriptions exceed the 1,536-character cap; 15 exceed the 1,024-character spec limit

- Severity: LOW
- Where [Sourced, `scratchpad` parse] over 1,536: `sdlc-kit:sdlc-adr` 1,641, `sdlc-kit:sdlc-retro` 1,840, `sdlc-kit:sdlc-review` 1,947, `sdlc-kit:sdlc-spec` 1,864, `sdlc-kit:sdlc-task` 1,703, `ux-superpowers:persona-builder` 1,559, `ux-superpowers:research-intake` 1,580, `ux-superpowers:ux-validate` 1,609. Between 1,025 and 1,536: sdlc-kit (init, dash, sync), ux-superpowers (insight-synthesizer, jobs-to-be-done, telemetry-designer, user-journey).
- Excerpt (`RPM/plugin_01F8TRKmiNbrR8ibeKEHXDaU/skills/sdlc-review/SKILL.md` line 3): `description: "Use when the user wants to record, finalize, or transition a code-review\nrecord for a Pull Request ... pt-BR triggers:\n\"revisar o PR #42\", ...`
- Why: Docs: "truncated at 1,536 characters in the skill listing". Descriptions carry Portuguese triggers and literal `\n` sequences that waste characters. [Sourced for the limit]
- Fix: Disable `sdlc-kit` and `ux-superpowers`.

### F25. Four command files have no frontmatter or an empty description

- Severity: LOW
- Where: `RPM/plugin_0117HttQ6dSS1rk8LYjJZcLw/commands/_council-engine.md`, `RPM/plugin_013x9zoc4N3Qk7YUn7C4gExZ/commands/commit.md`, `.../commands/init-project.md` (no `---` block), and `RPM/plugin_0157zcvjz25siLNTNurxu1N7/commands/audit-project-github.md` (frontmatter has `codex-description` only, no `description`).
- Why: No metadata means no routing text; they are typeable but invisible to the model (they were absent from the listing). Docs: malformed or missing metadata means "Claude can't match against your `description`". [Sourced for docs]
- Fix: None needed if the plugins are disabled.

### F26. 55 scripts with a `#!` line are not executable

- Severity: LOW
- Where: e.g. `RPM/plugin_01F8TRKmiNbrR8ibeKEHXDaU/skills/sdlc-adr/scripts/adr.py` (sdlc-kit, 8 scripts), `RPM/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/sdlc/bin/*.js` (sdlc-assist, 25), `RPM/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/idea-refine/scripts/idea-refine.sh` (agent-protocols), `RPM/plugin_011HpFe7cd1Zo1DjTyBGJCLJ/skills/build-harness/templates/*.js`, `RPM/plugin_015ihPdgSXvtF5A9hozAxr19/skills/obsidian-notes/scripts/vault_lint.py`.
- Why: A skill that tells the assistant to run `scripts/x.sh` directly gets "permission denied". Whether each skill calls them directly or through `python`/`node` was not checked for all [Unverified]. `idea-refine` is one he used 11 times; I did not open its body to see how it calls the script.
- Fix: Check `idea-refine` first (`RPM/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/idea-refine/SKILL.md`); otherwise ignore.

### F27. 15 claude.ai library skills carry a `hooks:` block with custom event names

- Severity: LOW
- Where [Sourced]: `SKP/self-improving-agent/SKILL.md` lines 6-18 (`hooks:` under `metadata:` with `before_start:` / `after_complete:` / `trigger: session-logger` / `mode: auto`), and the same pattern in `api-designer, api-documenter, architecting-solutions, create-pr, debugger, long-task-coordinator, performance-engineer, planning-with-files, prd-implementation-precheck, prd-planner, qa-expert, refactoring-specialist, test-automator, workflow-orchestrator`.
- Why: These are not real hook events (`before_start`, `after_complete` are not Claude Code events), so they likely do nothing; `self-improving-agent`'s description says `Auto-triggers on skill completion/error with hooks-based self-correction`, which sets a false expectation. [Inference]
- Fix: Disable `self-improving-agent` and `auto-trigger`; ignore the rest.

### F28. 19 skills are over 500 lines; Jackson's own `superplan` is 808 lines (33 KB)

- Severity: LOW
- Where: `/Users/andre.richardson/.claude/skills/superplan/SKILL.md` (808 lines, 33,147 B), `RPM/plugin_01J7nteX74onvNV7VJhtuGhh/skills/ingest-source/SKILL.md` (542 lines), `.../render-visual-skill/...` (587), `design-skills:design-critique` (533), `10x-Team:10x-team` (569), plus 14 more.
- Why: Spec: "Keep your main `SKILL.md` under 500 lines" [Sourced, https://agentskills.io/specification]. Each load puts 8,000 to 11,000 tokens into the context in one go. `superplan` had no recorded use.
- Fix: Split `superplan` into SKILL.md plus `references/`, or retire it.

### F29. 30 of 32 installed Claude Code plugins are installed but not enabled; the cache holds 70 stale version folders and 53 leftover temp folders

- Severity: LOW
- Where [Sourced]: `/Users/andre.richardson/.claude/plugins/installed_plugins.json` lists 32 plugins; `/Users/andre.richardson/.claude/settings.json` lines 179-182 enable 2. Not in `enabledPlugins`: superpowers, vercel, context-mode, github, context7, feature-dev, skill-creator, ralph-loop, pr-review-toolkit, plugin-dev, nx (project scope for `/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui`) and 19 more. `/Users/andre.richardson/.claude/plugins/cache/claude-plugins-official/` has 70 version folders not named by any install (for example 6 SHA folders for `feature-dev`: `41f619d61b99`, `465f09344424`, `58267944f921`, `ad30d62cd52a`, `af59ee3a1051`, `1.0.1`); `/Users/andre.richardson/.claude/plugins/cache/temp_git_*` and `temp_subdir_*` = 53 folders, 291 MB. Sizes: cache 973 MB, marketplaces 213 MB, synced 311 MB (1.5 GB total).
- Why: Disk and clone/update time at each marketplace refresh; the `lastUpdated` stamps show all 32 are still being refreshed (Oct 27-31). The list in `installed_plugins.json` suggests they are active when they are not. The listing proves they are not loaded (no `superpowers:*`, `vercel:*`). [Inference for "not loaded"; Sourced for counts]
- Fix: `claude plugin uninstall` the 30 unused (list in recommendation) and delete the `temp_*` folders once no `claude` process is running. I did not run anything.

### F30. WLU's project skills are broken links, and WLU's project `settings.json` has no `hooks` wrapper

- Severity: LOW
- Where: `/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/.claude/skills/agent-harness-construction` and `prompt-optimizer` -> `../../.agents/skills/...` which resolves to `/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/.agents/skills/` (does not exist). `/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/.claude/settings.json` line 1-2: top-level keys are `PreToolUse`, `UserPromptSubmit`, `Stop`, `PermissionRequest`, `SubagentStop` (no `"hooks":` parent).
- Why: In WLU the two skills resolve only through the user-level copies; the five notifier hooks in that file are probably ignored because hooks must sit under `hooks` [Unverified: I did not run Claude Code in that repo; the same hooks are also in user settings].
- Fix: Delete the dead links or point them at `/Users/andre.richardson/.agents/skills/...`; wrap the hooks in `"hooks": {...}` or delete the file (settings is another auditor's scope).

### F31. `ux-superpowers` registers a prompt-type hook on SessionStart, which Claude Code rejects

- Severity: LOW
- Where: `RPM/plugin_01TyARE8KFXzLS5Siy64f4Ey/hooks/hooks.json` line 8 `"type": "prompt"` with text `Check if UX Superpowers plugin is installed. If it is, remember: before writing ANY code for a new project or feature, check if a UX Discovery Document exists ...`.
- Evidence: `TRANSCRIPT` `hook_non_blocking_error`: `Failed to run: prompt-type hooks are not supported for SessionStart events (no conversation context is available). Use a command-type hook instead.`
- Fix: Disable `ux-superpowers`.

### F32. `agentic-sdlc` guards every Bash and Edit call (works; low value for his work)

- Severity: LOW
- Where: `RPM/plugin_01QL5jmDwbaZ66o4so85GptW/hooks/hooks.json` -> `node "${CLAUDE_PLUGIN_ROOT}/scripts/sdlc-guard.mjs"` on Bash and Edit|Write|MultiEdit|NotebookEdit, timeout 10. It is quoted, so it runs. Header of `sdlc-guard.mjs`: `git stays human-gated: publish/history commands (git commit/tag/push, gh release, npm publish) get an "ask"`, and `Fails open by design`.
- Why: A node process starts on every Bash and edit call (no timing measured) [Unverified]; it is useful as a git gate but only when its own SDLC workflow is used; zero skill calls.
- Fix: Disable `agentic-sdlc` or keep it only if its "ask before git commit/push" is wanted (his own hooks already cover git in other files; see other audits).

### F33. `ultrapowers-dev`: 55 language/framework skills are listed in every session

- Severity: LOW
- Where: `RPM/plugin_01U8XPcKTnhbJZZ7oqZQTCQT/skills/*` (angular, django, fastapi, flask, laravel, rails, rust, go, kotlin, swift, php, c-cpp, csharp, dart, java, ruby, spring-boot, nestjs, express, supabase, ratatui ...). 10,535 bytes if fully described; 2,107 bytes as names.
- Why: He works in React/TypeScript (WLU). Only 7 calls to this plugin in his history (`ultrapowers-dev:design-patterns` 5, others 2). Most of its names could draw the model away from the `vercel-*`, `typescript-advanced-types`, `jest-rtl-composer` skills that match his stack. [Judgment]
- Fix: Disable `ultrapowers-dev`, or set all but `design-patterns`, `react-best-practices`, `typescript-best-practices`, `testing-tdd` to `"off"`.

### F34. Duplicated `~g2` generations and `.trash` content clutter the skills folder

- Severity: LOW
- Where: `/Users/andre.richardson/.claude/plugins/synced/5b5b8580-af83-41cd-8518-616b0baf2269_71a9b085-a3fe-470e-9c66-bfb486e4c918/` (84 `*~g2` folders), `/Users/andre.richardson/.claude/skills/.trash/` (81 timestamped folders from 2026-11-01 22:03, copies of the `anthropic-skills` set moved when the synced library rewrote itself), `/Users/andre.richardson/.claude/skills/synced/` (3 account folders, one with 19 skill folders including `deep-learn`, `check-claims`, `learn`, `planview-pptx`).
- Why: Docs: "If skill folders you created in `~/.claude/skills/` are gone, look in `~/.claude/skills/.trash/`". Nothing of his own was lost: all 81 are `anthropic-skills` library names (typescript-advanced-types, self-improving-agent, pnpm, ...). The risk is confusion about which copy is live. [Sourced]
- Fix: None required; informational.

### F35. Two meta-skills tell the assistant to load other skills on its own: `agentic-harness:harness-setup` and `loop-and-gate-foundation` operating rules

- Severity: LOW
- Where: `agentic-harness:harness-setup` text: `the single entry point — every prompt routes through it before any response`; `RPM/plugin_01M4rkrY6qj9T2XAwJGoEjKr/scripts/inject-operating-rules.sh` (SessionStart; fails today, F1).
- Why: Would add a second routing layer on top of F3 if the hook ever started working (after someone fixes the quoting). [Inference]
- Fix: Keep disabled (recommended set).

### F36. `claude-md-improver` and `revise-claude-md` exist twice; the second is a plugin

- Severity: LOW
- Where: `/Users/andre.richardson/.claude/skills/claude-md-improver` (link to `~/.agents/skills/claude-md-improver`) and `claude-md-management:claude-md-improver` (`RPM/plugin_*` with 1 skill + 1 command). Same description: `Audit and improve CLAUDE.md files in repositories. Use when user asks to check, audit, update, improve, or fix CLAUDE.md files.`
- Why: Duplicate; 6 calls to `claude-md-management:claude-md-improver`, none to the bare one.
- Fix: Keep the plugin or the user link, not both.

## Items he asked about

1. Skills Jackson's own files say to use [Sourced, `/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md`]:
   - `deep-learn` (line 7): present at `/Users/andre.richardson/Documents/jackson-richards/.claude/skills/deep-learn/SKILL.md`; the description does contain every trigger the CLAUDE.md names (teach, explain, quiz, cheat sheet, "help me understand", "wait", "check"); front matter valid (name matches folder; 9,961 bytes; 271 chars). But: name-only in the listing (F2), says "Andre" (F5), "check" also claimed by `claims-verification` (F8), loads only inside `jackson-richards` (F7). Not shadowed by the user skill `teach` or `supermatt:teach` (both `disable-model-invocation: true`), but `learning-framework:learn` and others compete (F8).
   - `claims-verification` (line 17): present; description matches ("Use when he types /claims-verification, says "check", or doubts an answer"); 3,579 bytes; valid frontmatter; name-only in the listing; says "Andre"; the claude.ai twin `check-claims` uses a different slash name (F7). It writes receipts to `jackson-richards/checks/` and the folder exists.
   - `/Users/andre.richardson/.claude/CLAUDE.md` skills: `broker` broken (F4); `caveman`, `karpathy-guidelines`, `typescript-advanced-types`, `vercel-composition-patterns`, `vercel-react-best-practices`, `webapp-testing`, `find-skills`, `claude-md-improver`, `using-superpowers` all present as links into `/Users/andre.richardson/.agents/skills/`; `using-superpowers` is the F3 problem; `karpathy-guidelines`, `typescript-advanced-types`, `claude-md-improver` have duplicates (F9, F36). `skill-creator` exists as `anthropic-skills:skill-creator` (8 calls).
   - Memory `figma-skills-first.md`: `figma:figma-use` and the other 15 figma skills are present and listed (figma-use with its MANDATORY description).
2. Unsafe or contradicting instructions: F3, F10, F11, F12, F19. Searched all 498 SKILL.md and command bodies for `curl|sh`, `sudo`, `rm -rf`, force push, `--no-verify`, `git reset --hard`, "ignore previous instructions", "never ask": hits are inside examples or defensive-pattern teaching (`anthropic-skills:bash-defensive-patterns`, `monorepo-management`, `agent-protocols:git-workflow-and-versioning`, `harness-architect:harness-audit` mentions sudo as a check) and `cargo package --no-verify` in `sdlc-assist:sdlc-release`; none is a standing order to do harm. [Sourced, regex hits reviewed by eye for the first 25 names; the remaining hits were not each opened: [Unverified]]

## Skills that run hooks or inject context on their own, and how big [Sourced, `TRANSCRIPT`]

| Source | Event | Works? | Size / effect |
|---|---|---|---|
| research-superpowers | SessionStart (x2) | yes | 2,389 chars of skill index per start; plus a second `drift-check` command |
| scaffold | Stop | yes | banner printed after every reply, 89 times this session (79,920 bytes of records) |
| scaffold | Pre/PostToolUse Bash, Write, Agent | runs, no output recorded | uses `$CLAUDE_TOOL_INPUT` (F19) |
| agentic-sdlc | PreToolUse Bash and edits | yes (quoted) | one `node` process per call |
| harness-architect | PostToolUse Write/Edit (`syntax-check.sh`, quoted, timeout 10) | quoted, no error recorded | per edit |
| harnesskit (5), claude-review-loop (1), agent-protocols (1), loop-and-gate-foundation (2) | SessionStart / PreToolUse / PostToolUse / Stop | NO (exit 127) | 968 of the 985 error records, about 370 KB per session |
| sdlc-kit | PostToolUse Write/Edit | NO (`python` not found) | 16 errors |
| ux-superpowers | SessionStart prompt hook | NO (rejected) | 1 error |
| harness-scope | hooks module (`register.ts`) | not checked | n/a |
| anthropic-skills (15) | frontmatter `hooks:` | not real events (F27) | none |

The user's own settings hooks (`settings.json` lines 23-155: notifier, `speak-style-gate.sh`, `speak-style-len-backstop.sh`, `stop-verify.sh`, `check_commands_run.py`, `check_named_skills.py`) are the other auditors' scope.

## Recommended minimal set (nothing was disabled by me)

Evidence column uses recorded Skill calls ("calls") from local transcripts and findings above.

Keep:

- Enabled in `settings.json`: `figma` (26 calls), `frontend-design` (14).
- His own: `deep-learn`, `claims-verification` (after F5 fixes), `grilling`, `find-skills` (12), `prompt-optimizer` (user skill, 12), `red-teaming-ideas` (7), `reasoning-guide`, `coding-standard-review`, `two-axis-review`, `prep-pull-review`, `jest-rtl-composer`, `typescript-advanced-types`, `vercel-*`, `webapp-testing`, `karpathy-guidelines`, `commit-message-generator`, `playwright-cli`, `jx-handoff` (which opens the hidden `handoff`, `supermatt:handoff`, `agentic-council:handover` itself, so those need to stay on disk but not in the listing), `caveman`.
- claude.ai library, design set he uses: `skill-creator` (8), `interview-me` (8), `animate` (8), `web-artifacts-builder` (7), `teach-impeccable` (6), `visual-design-foundations`, `typeset`, `taste-design`, `polish`, `normalize`, `delight`, `clarify`, `bolder`, `arrange` (5 each).
- Plugins: `design-skills` (43 calls), `agent-protocols` skills `idea-refine` (11) and `frontend-ui-engineering` (11) only, `supermatt` (28), `10x-Team` as user-invocable only (25), `claude-md-management` (6), `prompt-design` (2).

Disable first (no recorded use, or broken, or contradicts his rules):

| Disable | Evidence |
|---|---|
| review-mode | MCP fails (F6); 0 calls |
| harnesskit, claude-review-loop, loop-and-gate-foundation, sdlc-kit, ux-superpowers | hooks fail every call (F1, F31); 0 calls (ux-superpowers: 8) |
| scaffold | banner after every reply, unreliable hooks (F19); 4 calls |
| research-superpowers | domain mismatch + injection + missing scripts (F16); 6 calls |
| agentic-council (keep `handover` reachable through `jx-handoff`) | 74 skills + 38 agents; `ship` contradicts git rule (F11); 15 calls |
| agentic-sdlc, harness-architect, harness-designing, agentic-atlas, readit, ag2-agent-guide, ag2-agent-reviewer, ag2-agent-scaffold, agent-sdk-dev, prompt-coach | 0 calls; 14.8 KB of agent lines (F13, F17) |
| learning-framework, ai-mentor, codebase-to-course (user), sdlc-assist, sdlc-kit | compete with `deep-learn` (F8) and duplicate `agent-protocols` (F9) |
| prompt-enhancer, prompt-enhancer-pack, prompt-fixer, prompt-tightener, adversarial-review, audit-project | duplicates of `prompt-optimizer` / `code-review` (F9); 0 calls |
| using-superpowers (user link), agent-protocols:using-agent-skills | F3 |
| 10 broken symlinks in `/Users/andre.richardson/.claude/skills/` | F4 |
| ultrapowers-dev, harness, finecomb, loopify, persona, session-finder, obsidian-sync, obsidian-notes, build-harness, harness-init, driftproof, research-integrity, render-visual-skill, cowork-plugin-management, adaptive-agent, writing-quality | 0 calls (ultrapowers-dev 7) |
| the 12 library skills with missing reference files | F15 |
| the second account's plugin sets | F14 |

Expected effect [Inference]: names in the listing fall from 544 to roughly 130; the remaining descriptions fit the budget; the agent listing falls from about 28.2 KB to about 6.4 KB (-21.8 KB, about 5,400 tokens); hook error records drop from 985 to 0 per session; the session-start failed-MCP message disappears. Disabling reduces the name-only listing bytes by only about 12.6 KB (the 35 zero-use plugins alone are 3,248 bytes), so the main gain is descriptions returning for the skills that matter and the end of the hook noise, not raw listing size. Confirm with `/doctor` and `/skill-doctor` after the change.

## What I could not check

- Which account (3cae0860 vs 71a9b085) the app will use next time, and whether the terminal `claude` (process 54755) loads the same desktop-library plugins as the desktop sessions. I inferred the active set from the listing only. [Unverified]
- How the app shows the 985 hook errors to Jackson (UI), and whether the 6 start-up errors are what he calls a headache. I saw the records, not the screen.
- Whether `$CLAUDE_TOOL_INPUT` is set for hooks (finding F19), and whether the `sdlc-guard.mjs` and `syntax-check.sh` hooks slow each call (no timing taken).
- Every SKILL.md body: I parsed all frontmatter and read the headers of the suspicious ones; I did not read all 498 bodies word by word. The unsafe-instruction search is a regex scan, with the first 25 hits reviewed.
- Whether each shebang script (F26) is called directly or through an interpreter.
- Usage counts: only the `Skill` tool calls in local transcripts; slash commands he typed, other machines, and transcripts that were deleted are not counted. The `jx-*` skills and `10x-Team` figures may be higher.
- The claude.ai side (Organization library, My Uploads): I read the downloaded copies, not the web settings.
- `/doctor` and `/skill-doctor` output (slash commands that need an interactive session) and `claude plugin validate` (not run, to stay read-only).
- Plugin hooks outside the 11 I read (`harness-scope/register.ts` was not opened), and plugin agents' bodies.
- Hook, settings and CLAUDE.md content other than where it touches skills; those are audits 1 and 2.
