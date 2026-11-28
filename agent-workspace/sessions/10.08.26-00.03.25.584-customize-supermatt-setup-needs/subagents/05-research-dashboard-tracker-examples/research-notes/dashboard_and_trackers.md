# Claude-wrapping dashboards, markdown-native trackers, daily-brief connectors, and React/TS + .NET feasibility

Research date: 2026-10-07. Labels: [Sourced] = opened this session; [Inference]; [Judgment]; [Unverified] = not opened or remembered. Source IDs (P3-n) are defined in the Source registry at the end of the last section. "Last push" below is the GitHub API `pushed_at` field (last push to any branch, not strictly last commit on the default branch). Several API timestamps read 2026-10-08 UTC, which is after the stated local date 2026-10-07; this is a timezone offset, not a data error [Inference].

## Q1. Candidate tools: do they exist, what they do, how tasks are stored, maintenance, Claude wrapping

### Takeaway
All eight leads exist and are active except Vibe Kanban (sunsetting, community-maintained) and claude-task-master (last push April 2026). Only Backlog.md (and Anthropic's own productivity plugin, see Q3/Q6) store tasks as one-markdown-file-with-YAML-frontmatter that a dashboard can read directly. Two clear precedents exist for Claude-wrapping UIs: opcode (desktop, Tauri) and claudecodeui (web, React).

### Cited Findings

**Backlog.md** (MrLesk/Backlog.md)
- Exists; "Markdown-native task manager and Kanban visualizer for Git repositories, designed for collaboration between humans and AI agents"; MIT; ~7.0k stars; 1,397 commits — [P3-3](https://github.com/MrLesk/Backlog.md), [P3-5](https://api.github.com/repos/MrLesk/Backlog.md)
- Last push 2026-10-07T14:40Z; not archived; default branch `main` — [P3-5](https://api.github.com/repos/MrLesk/Backlog.md)
- Each task is a plain `.md` file in `backlog/` or `.backlog/` (or a custom path via `backlog.config.yml`); IDs use a configurable prefix, default `TASK-1` style — [P3-4](https://raw.githubusercontent.com/MrLesk/Backlog.md/main/README.md)
- Real task file (opened from the repo): YAML frontmatter with keys `id`, `title`, `status`, `assignee` (list), `created_date`, `labels` (list), `dependencies` (list), `priority`; then body sections `## Description` and `## Acceptance Criteria` with `- [ ]` checkbox lines. Filename pattern `back-208 - Add-paste-as-markdown-support-in-Web-UI.md` — [P3-6](https://raw.githubusercontent.com/MrLesk/Backlog.md/main/backlog/tasks/back-208%20-%20Add-paste-as-markdown-support-in-Web-UI.md), listing at [P3-5b](https://api.github.com/repos/MrLesk/Backlog.md/contents/backlog/tasks)
- Has a local web Kanban (`backlog browser`, listens on 127.0.0.1) and an MCP server: `claude mcp add backlog --scope user -- backlog mcp start`; the CLI lists Claude Code as a supported agent. It does not itself wrap/spawn Claude Code; it is a tracker that agents write to — [P3-3](https://github.com/MrLesk/Backlog.md)
- The CLI instructions doc mentions a `project:` frontmatter field and a `path` field in JSON task output, but does not document the full task format — [P3-7](https://raw.githubusercontent.com/MrLesk/Backlog.md/main/CLI-INSTRUCTIONS.md)

**Vibe Kanban** (BloopAI/vibe-kanban)
- Exists; "Get 10X more out of Claude Code, Codex or any coding agent"; kanban issues plus per-issue workspaces (branch, terminal, dev server), diff review, PR merge; supports 10+ agents including Claude Code; Apache-2.0; ~28.3k stars — [P3-8](https://github.com/BloopAI/vibe-kanban), [P3-9](https://api.github.com/repos/BloopAI/vibe-kanban)
- README header: "Vibe Kanban is sunsetting." Blog: remote services stay 30 days then move to fully local; repo continues open source, community-maintained; remote kanban issues/comments/projects removed after the 30-day window — [P3-10](https://www.vibekanban.com/blog/shutdown)
- Last push 2026-09-19 — [P3-9](https://api.github.com/repos/BloopAI/vibe-kanban)
- Task storage: README does not say; mentions a SQLite-style seeded database folder for dev only — [P3-8](https://github.com/BloopAI/vibe-kanban). Wrapping mechanism not documented on the README page.

**claude-task-master / Taskmaster** (eyaltoledano/claude-task-master, npm `task-master-ai`)
- Exists; ~28.2k stars; README license text "MIT with Commons Clause" (cannot sell Task Master itself, offer it hosted, or build a competing product); GitHub API reports `NOASSERTION` — [P3-11](https://github.com/eyaltoledano/claude-task-master), [P3-12](https://api.github.com/repos/eyaltoledano/claude-task-master)
- Last push 2026-04-28 (about 5 months before today, the stalest of the eight) — [P3-12](https://api.github.com/repos/eyaltoledano/claude-task-master)
- Runs as an MCP server (`claude mcp add taskmaster-ai -- npx -y task-master-ai`); can use `claude-code/opus` and `claude-code/sonnet` models via the installed CLI with no API key; uses a `.taskmaster` directory, PRD at `.taskmaster/docs/prd.txt`, tags, dependencies, subtasks — [P3-11](https://github.com/eyaltoledano/claude-task-master)
- Task file format: README does not state it (I did not open `tasks.json` docs) — [Unverified] that it is `tasks.json`.

**Beads** (lead said steveyegge/beads; page now reads `gastownhall/beads`)
- Exists; "Distributed graph issue tracker for AI agents, powered by Dolt"; MIT; ~27.7k stars; 11,189 commits — [P3-13](https://github.com/steveyegge/beads), [P3-14](https://api.github.com/repos/gastownhall/beads)
- Storage is Dolt (version-controlled SQL database) in `.beads/embeddeddolt/` (or `.beads/dolt/` in server mode). `.beads/issues.jsonl` is an export "for viewers and interchange", not the source of truth. Fields mentioned: hash-based IDs (`bd-a1b2`), hierarchical IDs, priority `-p`, type `-t`, assignee, status, dependency links (blocks, related, parent-child; relates-to, duplicates, supersedes, replies-to) — [P3-13](https://github.com/steveyegge/beads), [P3-15](https://raw.githubusercontent.com/gastownhall/beads/main/README.md)
- Claude Code integration: `bd setup claude` installs hooks/settings; `bd prime` prints workflow context; repo has `.claude-plugin` — [P3-13](https://github.com/steveyegge/beads)
- Last push 2026-10-08T02:51Z — [P3-14](https://api.github.com/repos/gastownhall/beads)
- Full schema not documented on the pages I opened — [Unverified]; README points to https://beads.gascity.com/ (not opened).

**claudecodeui** (siteboon/claudecodeui; README now calls it "CloudCLI UI")
- Exists; AGPL-3.0; ~14.0k stars; last push 2026-10-07T18:25Z — [P3-17](https://api.github.com/repos/siteboon/claudecodeui)
- "A desktop and mobile UI for Claude Code, Cursor CLI, and Codex": chat, integrated terminal, file explorer, git tools, session management; React + Vite + Tailwind + CodeMirror; Node.js v22+. "Auto-discovers every session from your `~/.claude` folder" and reads/writes the same `~/.claude` config Claude Code uses — [P3-16](https://github.com/siteboon/claudecodeui)
- Optional TaskMaster AI integration; kanban only via a "GitHub Issues Board" plugin with TaskMaster sync; a "Task Queue" plugin — [P3-16](https://github.com/siteboon/claudecodeui)
- Whether it spawns the CLI or uses the Agent SDK: README does not say — [Unverified].

**opcode** (winfunc/opcode)
- Exists; "A GUI app and toolkit for Claude Code"; AGPL-3.0; ~22.4k stars; last push 2026-09-18 — [P3-19](https://api.github.com/repos/winfunc/opcode)
- Tauri 2, Rust backend, React 18 + TypeScript + Vite 6, Tailwind v4 + shadcn/ui, SQLite via rusqlite, Bun. Browses `~/.claude/projects/`; custom agents run in separate processes; troubleshooting says `claude` must be on PATH (implies it calls the CLI). Features: usage analytics, MCP server management, timeline checkpoints, CLAUDE.md editing. States it is not affiliated with Anthropic — [P3-18](https://github.com/winfunc/opcode)
- The README does not mention the rename from "claudia" — lead "formerly claudia" is [Unverified].

**GitHub Spec Kit** (github/spec-kit)
- Exists; "Toolkit to help you get started with SDD or any other process!"; MIT; ~140.6k stars; last push 2026-10-07 — [P3-21](https://api.github.com/repos/github/spec-kit), [P3-20](https://github.com/github/spec-kit)
- Tasks template line format: `[ID] [P?] [Story] Description` (IDs T001..., `[P]` = parallel, `[US1]` story); the template appears to have a `description` YAML key (the page extraction hid the `---` delimiters) — [P3-22](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
- README (as extracted) does not name Claude Code among supported agents and does not describe the specs folder layout — [Unverified] for both.

**OpenSpec** (Fission-AI/OpenSpec)
- Exists; "Spec-driven development (SDD) for AI coding assistants"; MIT; ~71.3k stars; last push 2026-10-07 — [P3-24](https://api.github.com/repos/Fission-AI/OpenSpec), [P3-23](https://github.com/Fission-AI/OpenSpec)
- Layout: `openspec/specs/` (live specs), `openspec/changes/<name>/` with `proposal.md`, `design.md`, `tasks.md` ("implementation checklist"), spec deltas using `## ADDED Requirements` / `### Requirement:` / `#### Scenario:` headings; archive to `openspec/changes/archive/<date>-<name>/`. Page says "Plain Markdown", works with "30+ AI assistants via slash commands" — [P3-23](https://github.com/Fission-AI/OpenSpec)
- Frontmatter use and Claude Code support are not stated on the page — [Unverified].

**Others found**
- Anthropic's own `knowledge-work-plugins` repo, `productivity` plugin: TASKS.md plus a local `dashboard.html`. Detailed in Q6 — [P3-41](https://github.com/anthropics/knowledge-work-plugins), [P3-42](https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/productivity/README.md)
- Not opened, only surfaced in search summaries: other community Claude Code UIs — [Unverified].

### Inferences
- Of the three "agent task" formats, only Backlog.md's (one file per task, YAML frontmatter + checkbox body) is directly readable by both a React dashboard and Obsidian Bases without custom parsing [Inference from P3-6 + P3-33/34].
- Beads and Vibe Kanban keep authoritative state in a database (Dolt / app DB), so a dashboard would need their CLI or API, not file reads [Inference from P3-13, P3-8].
- Taskmaster's last push (April 2026) versus the other tools (Sept/Oct 2026) makes it the weakest dependency choice on maintenance alone [Inference].
- Vibe Kanban is a poor model to copy for a dependency; its operator concluded there was no viable business, but the code remains open [Inference from P3-10].

### Gaps
- Exact last-commit dates on default branches (only `pushed_at` obtained); Taskmaster task schema; Beads schema; Spec Kit supported-agent list; OpenSpec frontmatter; claudecodeui and Vibe Kanban Claude invocation mechanism; opcode rename history. Fix: open each repo's docs and source (`src/`) before citing.

## Q2. Official docs: Agent SDK, Claude Code headless mode, official SDK list, C#/.NET status

### Takeaway
The Agent SDK is Python and TypeScript only. Anthropic's own docs say that for any other language you run the CLI as a subprocess with `-p --output-format json`. There is an official C# SDK, but it is the Messages API client (NuGet `Anthropic`, v10+), not the Agent SDK.

### Cited Findings
- Agent SDK: "programmable in Python and TypeScript"; it is "a library that runs the Claude Code binary"; capabilities: built-in tools, hooks, subagents, MCP, permissions, sessions (resume/fork), skills/commands/memory loaded from `.claude/` and `~/.claude/`, plugins — [P3-25](https://code.claude.com/docs/en/agent-sdk/overview)
- Same page: "To drive the same agent loop from a language other than Python or TypeScript, run the CLI as a subprocess with the `-p` flag and `--output-format json`" — [P3-25](https://code.claude.com/docs/en/agent-sdk/overview)
- Same page: Anthropic does not allow third-party developers to offer claude.ai login or rate limits in their products "unless previously approved"; use API-key auth instead. Branding: do not call a product "Claude Code" or "Claude Code Agent"; allowed forms include "Claude Agent" or "{YourAgentName} Powered by Claude" — [P3-25](https://code.claude.com/docs/en/agent-sdk/overview)
- Agent SDK repos: TypeScript `anthropics/claude-agent-sdk-typescript` last push 2026-10-07, ~1.8k stars, `license: null` in the API; Python `anthropics/claude-agent-sdk-python` last push 2026-10-07, MIT, ~8.2k stars — [P3-46](https://api.github.com/repos/anthropics/claude-agent-sdk-typescript), [P3-47](https://api.github.com/repos/anthropics/claude-agent-sdk-python). Overview page says use is governed by Anthropic's Commercial Terms — [P3-25](https://code.claude.com/docs/en/agent-sdk/overview)
- Headless: `claude -p "..."` non-interactive; exit code 0 on success; `--output-format` is `text` (default), `json` (result, session ID, metadata; includes `total_cost_usd`), or `stream-json` (newline-delimited JSON events; use `--verbose --include-partial-messages` for token deltas; last line is a `result` message) — [P3-26](https://code.claude.com/docs/en/headless)
- Sessions: `--continue` for most recent; `--resume <session_id>` (session ID from the JSON output's `session_id`), or `--resume <path-to-.jsonl>`; sessions are found by ID across projects on the machine (v2.1.223+) — [P3-26](https://code.claude.com/docs/en/headless)
- Other headless flags documented: `--allowedTools`, `--permission-mode` (auto, dontAsk, acceptEdits), `--permission-prompts none` (v2.1.259+) for unattended runs, `--json-schema` (result in `structured_output`), `--append-system-prompt`, `--mcp-config`, `--bare` ("recommended mode for scripted and SDK calls", will become the default for `-p`; bare mode needs `ANTHROPIC_API_KEY` and never reads OAuth/keychain) — [P3-26](https://code.claude.com/docs/en/headless)
- Stream events: `system/init` (model, tools, `mcp_servers`, `plugins`), `system/api_retry`, `parent_tool_use_id` for subagent messages — [P3-26](https://code.claude.com/docs/en/headless)
- Official SDK list: "Client SDKs: General-purpose Messages API clients for Python, TypeScript, C#, Go, Java, PHP, and Ruby", plus the `ant` CLI; Claude Code, Agent SDK and Managed Agents are separate, higher-level products — [P3-28](https://platform.claude.com/docs/en/cli-sdks-libraries/overview)
- C# SDK: NuGet `Anthropic`, ".NET Standard 2.0 or later"; "As of version 10+, the `Anthropic` package is now the official Anthropic SDK for C#" (versions 3.x and below were the community tryAGI SDK, now `tryAGI.Anthropic`); supports streaming via `IAsyncEnumerable`, `IChatClient` (Microsoft.Extensions.AI) integration, retries, platform packages (Bedrock, Vertex, Foundry, AWS). Page shows no beta label for the core package — [P3-29](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp). Repo `anthropics/anthropic-sdk-csharp`: MIT, ~329 stars, last push 2026-10-08T03:08Z — [P3-48](https://api.github.com/repos/anthropics/anthropic-sdk-csharp)
- The C# page's example uses model constant `Model.ClaudeOpus5_5` — [P3-29](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp)
- Scheduling in Claude Code: cloud Routines (no machine needed, min interval 1 hour), Desktop scheduled tasks (machine on, local files, min 1 minute), session-scoped `/loop` (recurring tasks expire after 7 days) — [P3-44](https://code.claude.com/docs/en/scheduled-tasks)

### Inferences
- A .NET back end has two official-ish paths: (a) the `Anthropic` NuGet package for Messages API calls (you write the tool loop, or use `IChatClient` function invocation), and (b) a subprocess call to `claude -p --output-format stream-json`. There is no official .NET Agent SDK [Inference from P3-25, P3-28, P3-29].
- Because the Agent SDK is TypeScript, a Node sidecar (or the React app's own Node server) could use the real SDK while .NET handles everything else [Inference; no source documents this exact split].
- A personal dashboard that logs in via claude.ai subscription is the case the "claude.ai login" note restricts; API-key auth is the documented route [Inference from P3-25; whether a purely local personal tool counts as "offering" it is [Unverified]].

### Gaps
- Whether the C# package is GA versus beta: page shows no beta marker for core `Anthropic`, but I did not open the NuGet page. Fix: open nuget.org/packages/Anthropic.
- TypeScript SDK license: API returns null; I did not open its LICENSE file.
- stream-json input format (`--input-format stream-json`) not confirmed in the pages opened. Fix: open CLI reference.

## Q3. MCP connectors in Claude Code; Slack and Microsoft 365 servers

### Takeaway
Claude Code adds MCP servers with `claude mcp add` (http recommended) at local/project/user scope, with OAuth via `/mcp`. Slack publishes an official remote MCP server (`https://mcp.slack.com/mcp`) that supports Claude Code but requires a registered directory-published or internal Slack app. Microsoft 365 connectors from Anthropic cannot do local OAuth in Claude Code and must be connected at claude.ai; Microsoft's own Work IQ MCP servers (preview) need a Microsoft 365 Copilot license and an Entra app registration.

### Cited Findings
- `claude mcp add --transport http <name> <url>`; SSE deprecated; stdio via `-- npx ...`; `claude mcp add-json`; `claude mcp list|get|remove`; `/mcp` shows status — [P3-27](https://code.claude.com/docs/en/mcp)
- Scopes: local (default, `~/.claude.json`, current project only), project (`.mcp.json` in repo root, shared via VCS), user (`~/.claude.json`, all projects). Precedence: local, project, user, plugin servers, claude.ai connectors — [P3-27](https://code.claude.com/docs/en/mcp)
- OAuth: run `/mcp` and complete browser login; tokens stored and refreshed; also `claude mcp login <name>`; pre-registered clients via `--client-id`, `--client-secret`, `--callback-port`; `oauth.scopes` can pin scopes — [P3-27](https://code.claude.com/docs/en/mcp)
- Managed settings: `managedMcpServers`, `allowedMcpServers`, `deniedMcpServers`, `disableClaudeAiConnectors`. The page excerpt I read was truncated after 100,000 characters, so details after that are unread — [P3-27](https://code.claude.com/docs/en/mcp)
- Microsoft 365 in Claude Code: "Anthropic-hosted connectors such as Microsoft 365, Gmail, and Google Calendar don't support local OAuth from Claude Code"; `/mcp` sends you to claude.ai/customize/connectors; once connected there, the connector appears in Claude Code automatically — [P3-27](https://code.claude.com/docs/en/mcp) (summarized by the fetch tool, not quoted verbatim)
- Slack MCP server: endpoint `https://mcp.slack.com/mcp`, Streamable HTTP JSON-RPC 2.0; no SSE and no Dynamic Client Registration; confidential OAuth with a registered app's client ID and secret; clients without coding include Claude.ai, Claude Code, Perplexity, Cursor; tools: search (messages, files, users, channels), read channel history and threads, send/schedule/draft messages, reactions, canvases, lists, file upload; scopes like `search:read.public`, `chat:write`, `channels:history`; "Only directory-published apps or internal apps may use MCP"; workspace admins approve via app approval — [P3-30](https://docs.slack.dev/ai/mcp-server/)
- Microsoft Work IQ MCP servers (preview, page dated 2026-08-10, updated 2026-09-30): Work IQ Mail, Calendar, Teams, SharePoint, OneDrive, User, Word, Copilot, Dataverse, and more. "You must have a Microsoft 365 Copilot license to use Work IQ MCP servers." For Claude Code: register an Entra enterprise app (redirect `http://localhost:8080/callback`), add API permissions (for example WorkIQ-MailServer), then `.mcp.json` entry with `"type": "http"`, URL `https://agent365.svc.cloud.microsoft/agents/tenants/{tenantId}/servers/mcp_MailTools`, `oauth.clientId`, `callbackPort: 8080`, then `/mcp` to authenticate. Admins can allow or block servers in the Microsoft 365 admin center — [P3-31](https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview)
- Microsoft page flags the whole feature set as preview ("Preview features aren't meant for production use") — [P3-31](https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview)
- On this machine's session, an Outlook/Teams-style Microsoft connector is already present (tool names `outlook_email_search`, `outlook_calendar_search`, `teams_list_channel_messages`, `sharepoint_search`) — [Sourced: this session's deferred-tool list]; its vendor and licensing were not checked — [Unverified].

### Inferences
- Andre's work Planview tenant admin decides which route is available: claude.ai Microsoft 365 connector (needs claude.ai org enablement), Work IQ (needs Copilot license + Entra app), or neither. The Slack route needs the Slack workspace admin to approve an app [Inference from P3-27, P3-30, P3-31].
- A .NET/React dashboard cannot reuse the claude.ai-hosted M365 connector directly; it would run `claude -p` (inherits connectors from the CLI environment) or call Microsoft Graph / Work IQ itself [Inference from P3-27, P3-26].

### Gaps
- Whether claude.ai connectors are available inside `claude -p --bare` (bare mode skips MCP discovery; only `--mcp-config` servers connect per P3-26). Fix: test `claude -p` with and without `--bare` on this machine.
- Third-party Graph MCP servers (softeria and others) were named by a search summary, not opened — [Unverified]. Fix: open their repos before listing.
- Planview's actual licensing and admin policy: unknown. Fix: ask IT.

## Q4. Published examples of daily briefs on Claude, plus local mind-plus-plus and morning skills

### Takeaway
Two local skills exist and differ in kind: `daily-brief` (mind-plus-plus) reads task checkbox lines from vault markdown plus the calendar; `morning` renders an HTML artifact from calendar, email, and chat connectors. Anthropic's productivity plugin offers a `/update --comprehensive` morning-sync pattern but not a dedicated daily-brief skill. External how-to articles surfaced by search were not opened.

### Cited Findings
- Local skill `daily-brief` (mind-plus-plus): description at line 3 says it "Scans all task files in the vault, cross-references the day's calendar" — [P3-2](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_015Ecz4Hu8CtXC9qxRi9Yv36/skills/daily-brief/SKILL.md:3)
- It discovers tasks in `clients/*/Tasks *.md`, `products/*/Tasks *.md`, `operational/tasks/Operational Tasks.md` (lines 28-31); extracts `- [ ]` items with `due` <= today and items under `## Waiting on others` with a follow-up date <= today (lines 34-35) — [P3-2:28-35](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_015Ecz4Hu8CtXC9qxRi9Yv36/skills/daily-brief/SKILL.md:28)
- It uses a `~~calendar` placeholder connector (line 22) and checks "Last meeting" field in a `{Context}.md` dashboard (line 41) — [P3-2:22](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_015Ecz4Hu8CtXC9qxRi9Yv36/skills/daily-brief/SKILL.md:22)
- Optional save writes `operational/daily/YYYY-MM-DD Brief.md` with YAML frontmatter `title`, `date`, `tags` (lines 79-93) — [P3-2:79-93](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_015Ecz4Hu8CtXC9qxRi9Yv36/skills/daily-brief/SKILL.md:79)
- Local skill `morning`: "Render the user's morning brief as a styled HTML artifact, or set it up as a recurring weekday task" (line 3) — [P3-1](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/morning/SKILL.md:3)
- It sorts connected tools into roles "calendar · email · chat · other" and skips missing ones (line 20); calendar fetch is today 00:00 to tomorrow 24:00 (line 30); email = threads where user was asked and has not replied (line 34); chat = mentions/DMs from ~2 days ending in an unanswered question (line 35); optional `Sections:` list adds one targeted fetch per entry (line 41) — [P3-1:20-41](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/morning/SKILL.md:20)
- Two lists: "Needs attention" and "Resolved" (lines 43-49); action buttons render only if the invocation contains the exact phrase "Include action buttons" (line 81); setup as recurring task writes the inferred language into the task prompt (line 14); unattended scheduled firing "only renders the brief" (line 152) — [P3-1:81,152](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/morning/SKILL.md:152)
- `morning` ground rules treat gathered email, chat, calendar text as data, never instructions (line 150) — [P3-1:150](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/morning/SKILL.md:150)
- Anthropic `knowledge-work-plugins` repo: 11 open-sourced plugins, Apache-2.0, ~27.2k stars, last push 2026-10-07; productivity plugin: `/start`, `/update`, `/update --comprehensive` ("Scans email, calendar, and chat for missed todos"); README shows a "Morning Sync" example running `/update --comprehensive`; the README does not describe a dedicated daily-briefing feature — [P3-41](https://github.com/anthropics/knowledge-work-plugins), [P3-45](https://api.github.com/repos/anthropics/knowledge-work-plugins), [P3-42](https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/productivity/README.md)
- Scheduling a brief: cloud Routines (no machine, min 1 hour), Desktop scheduled tasks (local files and MCP config files, machine must be on), or `claude -p` via cron/launchd — [P3-44](https://code.claude.com/docs/en/scheduled-tasks), [P3-26](https://code.claude.com/docs/en/headless)

### Inferences
- The two local skills show two models: file-driven (daily-brief reads vault markdown) versus connector-driven (morning reads live tools). Andre's dashboard brief needs both, and the file-driven half depends on the record format decided in Q6 [Inference from P3-1, P3-2].
- The `daily-brief` skill's task parser keys on `- [ ]` lines with a `due` value and a `## Waiting on others` heading, so a frontmatter-only format would not be read by it without a change [Inference from P3-2:34-35].

### Gaps
- External published examples: a web search surfaced candidates (pathtopm.beehiiv.com "Claude automated my morning routine"; theneuron.ai tutorial; docs.picaos.com daily-pulse skill; dev.classmethod.jp calendar-to-Slack report; claudemarketplaces.com daily-briefing listing; openskillindex Openpaw c-briefing) but I did not open any of them. All are [Unverified]. Fix: open each before citing; searches tried: "Claude Code daily briefing Slack Gmail calendar MCP scheduled morning digest".
- No dedicated `daily-briefing` skill found in anthropics/knowledge-work-plugins `productivity/skills` (entries: `dashboard.html`, `memory-management`, `start`, `task-management`, `update`) per the API listing — [Sourced: https://api.github.com/repos/anthropics/knowledge-work-plugins/contents/productivity/skills]. Other plugin folders were not listed, so "not found" is limited to `productivity/`.

## Q5. What Obsidian Bases, Dataview and Tasks read from notes

### Takeaway
Obsidian Properties are YAML frontmatter; Bases read note properties (frontmatter) and file properties; Dataview reads frontmatter plus `Key:: Value` inline fields; Tasks reads checkbox list lines in note bodies. None of the sources list a plain `Status:` single-colon line as readable metadata.

### Cited Findings
- "Properties are stored in YAML format at the top of the file"; types: Text, List, Number, Checkbox, Date, Date & time, Tags; a property name has one type vault-wide; defaults `tags`, `aliases`, `cssclasses`; nested properties are not supported in the Properties UI (source mode shows them) — [P3-32](https://obsidian.md/help/properties)
- Bases: "All the data in Obsidian Bases is stored in your local Markdown files and their properties"; view layouts Table, List, Cards, Kanban, Map; plugins can add layouts — [P3-33](https://obsidian.md/help/bases)
- `.base` files "must be valid YAML"; note properties are referenced as `note.author` (or shorthand `author`); file properties like `file.name`, `file.mtime`; formulas under `formula.`; documented view types include `table` and `kanban` with `groupBy: property: note.status` — [P3-34](https://obsidian.md/help/bases/syntax)
- Dataview: five metadata routes: YAML frontmatter ("All YAML Frontmatter fields will be automatically available as Dataview fields"); `Key:: Value` on its own line; `[key:: value]`; `(key:: value)`; implicit file fields such as `file.cday`, `file.outlinks`, `file.tasks`. Bracketed inline fields are the only inline option for individual list items and tasks, for example `- [ ] Send an mail to David about the deadline [due:: 2022-04-05].` — [P3-35](https://blacksmithgu.github.io/obsidian-dataview/annotation/add-metadata/)
- Tasks plugin: a task is "a list item that starts with spaced brackets" such as `- [ ] take out the trash`; only `.md` files — [P3-38](https://publish.obsidian.md/tasks/Getting+Started/Getting+Started)
- Tasks has two field formats: default emoji (`📅 2023-04-07`, `⏳`, `🛫`, `✅`, `⏫`, `🔁`) and Dataview (`[due:: 2023-04-07]`, `[scheduled:: ...]`, `[priority:: high]`), only one read at a time — [P3-37](https://publish.obsidian.md/tasks/Reference/Task+Formats/About+Task+Formats)

### Inferences
- A record file with YAML frontmatter (`status`, `due`, `owner`, `type`) is simultaneously readable by Obsidian Properties, Bases (table/kanban), Dataview, and any dashboard YAML parser [Inference from P3-32, P3-34, P3-35].
- A `Status: open` line in the body is not one of the five Dataview routes (those use `::`), so it would not be indexed by Dataview or Bases; a dashboard would need a custom parser [Inference from P3-35; absence of any `Status:` support in Bases docs is based on the pages I read, not an exhaustive check].
- To get Tasks-plugin support too, put actionable items as `- [ ]` lines with `[due:: date]` (Dataview format) or emoji fields in the body, and keep record-level state in frontmatter [Inference from P3-37, P3-38].

### Gaps
- Whether Bases reads Dataview inline fields (`key:: value`): not stated on the pages opened. Fix: open Obsidian Bases docs on properties and test in a vault.
- Whether Tasks reads frontmatter: not stated on pages opened (Getting Started says checklist items only). Fix: open Tasks "Reference" pages.

## Q6. Patterns for a .NET backend driving Claude, and the decision: record format and precedent

### Takeaway
Recommendation: one markdown file per record with YAML frontmatter as the canonical state, plus `- [ ]` checklist lines in the body for sub-tasks. Backlog.md uses exactly this, Obsidian's Bases/Dataview read it natively, and Anthropic's productivity plugin shows a Claude-plus-dashboard-on-markdown pattern. Wrapping Claude in a dashboard has multiple precedents (opcode, claudecodeui, Vibe Kanban, Anthropic's own `dashboard.html`). Unofficial .NET wrappers of the CLI exist.

### Cited Findings
- Precedent for Claude-wrapping UIs: opcode (Tauri desktop app, reads `~/.claude/projects/`, runs agents as processes) — [P3-18](https://github.com/winfunc/opcode); claudecodeui (React web UI, discovers sessions from `~/.claude`) — [P3-16](https://github.com/siteboon/claudecodeui); Vibe Kanban (kanban that launches coding agents including Claude Code; sunsetting) — [P3-8](https://github.com/BloopAI/vibe-kanban), [P3-10](https://www.vibekanban.com/blog/shutdown)
- Precedent for markdown file + dashboard sync, from Anthropic: productivity plugin keeps tasks in `TASKS.md`; `dashboard.html` "reads and writes the same TASKS.md file" and "Watches for external changes (syncs when you edit via CLI)"; template headings `# Tasks`, `## Active`, `## Waiting On`, `## Someday`, `## Done`; task line `- [ ] **Task title** - context, for whom, due date`; completed `- [x] ~~Task~~ (date)` — [P3-43](https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/productivity/skills/task-management/SKILL.md), [P3-42](https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/productivity/README.md)
- Frontmatter-per-task precedent: Backlog.md task files, keys `id, title, status, assignee, created_date, labels, dependencies, priority` — [P3-6](https://raw.githubusercontent.com/MrLesk/Backlog.md/main/backlog/tasks/back-208%20-%20Add-paste-as-markdown-support-in-Web-UI.md)
- Checkbox-list precedent: Spec Kit `tasks` template uses `T001 [P] [US1] ...` lines; OpenSpec `tasks.md` is an "implementation checklist" — [P3-22](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md), [P3-23](https://github.com/Fission-AI/OpenSpec)
- Database-backed precedent (not file-readable): Beads (Dolt) — [P3-13](https://github.com/steveyegge/beads)
- .NET driving the CLI (third-party, unofficial): `ClaudeCodeSdk` NuGet v10.4.2, last updated 2026-09-28, ~96.1K downloads, targets .NET 10, "Direct subprocess communication with Claude Code CLI", needs CLI on PATH and `ANTHROPIC_AUTH_TOKEN`; owner is an individual (zxyao), page does not label it official or unofficial — [P3-39](https://www.nuget.org/packages/ClaudeCodeSdk/)
- `ManagedCode.ClaudeCodeSharpSDK` v2.1.292.5, updated 2026-10-07, MIT, ~1.7K downloads, wraps `claude -p --output-format json` and `claude -p --output-format stream-json --verbose`, parsing stream-json into typed models — [P3-40](https://www.nuget.org/packages/ManagedCode.ClaudeCodeSharpSDK)
- Official .NET route: `Anthropic` NuGet package, Messages API with streaming and `IChatClient`; `IChatClient` can use tools from the MCP C# SDK (`ModelContextProtocol`) library — [P3-29](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp)
- Official statement that non-Python/TypeScript languages drive the agent loop via CLI subprocess — [P3-25](https://code.claude.com/docs/en/agent-sdk/overview)

### Inferences
- Decision for the tracker format: YAML frontmatter, not "Status:" lines. Reasons: (1) every file-based tracker with a real dashboard in this set that stores per-record state uses frontmatter (Backlog.md) or checkbox lines (TASKS.md, Spec Kit, OpenSpec); (2) Obsidian Properties/Bases/Dataview read frontmatter and do not list `Status:` lines; (3) frontmatter parses with off-the-shelf YAML libraries in both React/TS and .NET, whereas `Status:` lines need a custom parser [Judgment, built on P3-6, P3-32 to P3-35, P3-42].
- "Hybrid" per Andre's "box" signal: frontmatter for record-level fields (`type`, `status`, `due`, `owner`, `updated`) plus `- [ ]` body lines for sub-tasks, which keeps the Tasks plugin and the existing `daily-brief` skill (reads `- [ ]` + `due`) working [Inference from P3-2:34-35, P3-37, P3-38].
- Keep property values flat (no nested YAML) because Obsidian's Properties UI does not support nested properties [Inference from P3-32].
- A Claude-wrapping dashboard has precedent; Andre's design (React/TS + .NET) differs from all examples in that none of the opened examples uses .NET [Inference; "not found" for .NET-backed Claude dashboards among opened sources; searches tried: "C# .NET SDK for Claude Code CLI wrapper subprocess NuGet" (found only SDK wrappers, no dashboard apps)].
- Practical architecture options for the .NET back end [Judgment]: (a) spawn `claude -p --output-format stream-json --verbose --bare` with `--mcp-config` and stream lines to React via SSE/SignalR; (b) call the Messages API via the `Anthropic` NuGet package with `IChatClient` + MCP C# SDK, which bypasses Claude Code's skills and plugins; (c) Node sidecar using the TypeScript Agent SDK. Option (a) reuses existing skills/connectors; the CLI wire protocol is not fully documented per a package listing [Unverified: from search summary of Universal.Anthropic.ClaudeAgentSdk, not opened].
- Terms risk: the Agent SDK page says third-party products may not offer claude.ai login unless approved, and may not use the "Claude Code" name [Inference from P3-25].

### Gaps
- No opened source documents a .NET backend driving Claude Code in a dashboard product; only SDK wrappers (P3-39, P3-40). Fix: search GitHub for ASP.NET + `claude -p` projects and open READMEs.
- Several NuGet wrapper packages appeared only in a search summary (Universal.Anthropic.ClaudeAgentSdk, ClaudeCodeAgentSDK, AJGit.Claude.AgentSdk) — [Unverified].
- Real-world reliability, Windows/macOS process handling, and cost for `claude -p` under a service account: untested. Fix: prototype a one-file .NET console app.
- Whether Andre's Planview environment permits API-key auth versus subscription login: unknown. Fix: ask IT/manager.

### Source registry

Skills (local, absolute paths):
- P3-1 `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/morning/SKILL.md`
- P3-2 `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_015Ecz4Hu8CtXC9qxRi9Yv36/skills/daily-brief/SKILL.md`

Codebase (local): none opened beyond the two skills. Also read `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/deep-research/references/researcher.md` (instructions only).

External (all opened this session; fetch tool summarizes page text, so quotes are tool-extracted):
- P3-3 https://github.com/MrLesk/Backlog.md
- P3-4 https://raw.githubusercontent.com/MrLesk/Backlog.md/main/README.md
- P3-5 https://api.github.com/repos/MrLesk/Backlog.md ; P3-5b https://api.github.com/repos/MrLesk/Backlog.md/contents/backlog/tasks
- P3-6 https://raw.githubusercontent.com/MrLesk/Backlog.md/main/backlog/tasks/back-208%20-%20Add-paste-as-markdown-support-in-Web-UI.md
- P3-7 https://raw.githubusercontent.com/MrLesk/Backlog.md/main/CLI-INSTRUCTIONS.md
- P3-8 https://github.com/BloopAI/vibe-kanban ; P3-9 https://api.github.com/repos/BloopAI/vibe-kanban ; P3-10 https://www.vibekanban.com/blog/shutdown
- P3-11 https://github.com/eyaltoledano/claude-task-master ; P3-12 https://api.github.com/repos/eyaltoledano/claude-task-master
- P3-13 https://github.com/steveyegge/beads ; P3-14 https://api.github.com/repos/gastownhall/beads ; P3-15 https://raw.githubusercontent.com/gastownhall/beads/main/README.md
- P3-16 https://github.com/siteboon/claudecodeui ; P3-17 https://api.github.com/repos/siteboon/claudecodeui
- P3-18 https://github.com/winfunc/opcode ; P3-19 https://api.github.com/repos/winfunc/opcode
- P3-20 https://github.com/github/spec-kit ; P3-21 https://api.github.com/repos/github/spec-kit ; P3-22 https://github.com/github/spec-kit/blob/main/templates/tasks-template.md
- P3-23 https://github.com/Fission-AI/OpenSpec ; P3-24 https://api.github.com/repos/Fission-AI/OpenSpec
- P3-25 https://code.claude.com/docs/en/agent-sdk/overview ; P3-26 https://code.claude.com/docs/en/headless ; P3-27 https://code.claude.com/docs/en/mcp
- P3-28 https://platform.claude.com/docs/en/cli-sdks-libraries/overview ; P3-29 https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp
- P3-30 https://docs.slack.dev/ai/mcp-server/
- P3-31 https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview
- P3-32 https://obsidian.md/help/properties ; P3-33 https://obsidian.md/help/bases ; P3-34 https://obsidian.md/help/bases/syntax
- P3-35 https://blacksmithgu.github.io/obsidian-dataview/annotation/add-metadata/
- P3-36 https://publish.obsidian.md/tasks/Introduction ; P3-37 https://publish.obsidian.md/tasks/Reference/Task+Formats/About+Task+Formats ; P3-38 https://publish.obsidian.md/tasks/Getting+Started/Getting+Started
- P3-39 https://www.nuget.org/packages/ClaudeCodeSdk/ ; P3-40 https://www.nuget.org/packages/ManagedCode.ClaudeCodeSharpSDK
- P3-41 https://github.com/anthropics/knowledge-work-plugins ; P3-42 https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/productivity/README.md ; P3-43 https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/productivity/skills/task-management/SKILL.md
- P3-44 https://code.claude.com/docs/en/scheduled-tasks ; P3-45 https://api.github.com/repos/anthropics/knowledge-work-plugins
- P3-46 https://api.github.com/repos/anthropics/claude-agent-sdk-typescript ; P3-47 https://api.github.com/repos/anthropics/claude-agent-sdk-python ; P3-48 https://api.github.com/repos/anthropics/anthropic-sdk-csharp

Corrections to the brief's leads: Beads now lives at gastownhall/beads and stores in Dolt (JSONL is only an export); claudecodeui's README names it "CloudCLI UI" (AGPL-3.0); Vibe Kanban is sunsetting; claude-task-master's license is MIT with Commons Clause; "opcode formerly claudia" not confirmed by the README; the official C# SDK is the Messages API client, not an Agent SDK.

Not found (exact searches/sources): a .NET-backed Claude dashboard product (WebSearch "C# .NET SDK for Claude Code CLI wrapper subprocess NuGet"; only SDK wrappers returned); a dedicated daily-briefing skill in `anthropics/knowledge-work-plugins/productivity/skills`; the verbatim Taskmaster task schema; Beads schema.
