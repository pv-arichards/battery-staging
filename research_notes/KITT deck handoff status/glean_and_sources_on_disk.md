# Glean and the other sources: what is on this Mac (read-only notes)

Written 2026-11-10. Facts only. "(inferred)" marks anything I reasoned instead of read. No secrets are copied; values are written "[hidden]".

Two things done outside the strict "read files only" brief, stated up front:
- I loaded the live tool definitions (parameter lists) of the Glean tools with the ToolSearch tool. That reads definitions held by this session; it did not run any Glean search.
- I ran `gh auth status`. It prints which GitHub accounts are logged in. `gh auth status` may check the token with GitHub over the network (inferred, not verified). Token was hidden. Told so you can judge.

---

## Part 1. The Glean plugin

### 1a. Copies on disk

All under /Users/andre.richardson/.claude/plugins/synced/. Last folder name is 0a865e72-01e6-4e49-9194-dfb7e4f8169a. "Account folder" = the first two ids (e.g. 3d8c2b82..._3cae0860...).

| Copy (account folder / name) | Folder time | Files |
|---|---|---|
| 3d8c2b82..._3cae0860... / 0a865e72... | Nov 9 03:18:09 | 58 |
| 3d8c2b82..._3cae0860... / 0a865e72...~g5 (newest folder) | Nov 9 03:18:23 | 102 (extra files are all in `.in_use/`) |
| 3d8c2b82..._71a9b085... / 0a865e72... | Oct 22 02:08:03 | 59 |
| 5b5b8580..._3cae0860... / 0a865e72... | Nov 2 08:01:25 | 60 |
| 5b5b8580..._71a9b085... / 0a865e72... | Oct 30 02:02:40 | 58 |
| 5b5b8580..._71a9b085... / 0a865e72...~g2 | Oct 31 00:54:06 | 58 |

`diff -rq` of the given copy against each of the other five: the only differences are `.in_use` marker files (the 5b5b8580..._71a9b085... plain copy printed no difference at all; four others each have an extra `.in_use` folder of small "pid" files). No difference in any skill, agent, hook, manifest or code file. So all six copies are the same plugin, version 3.4.2. Newest by folder time: the `~g5` copy. I read from `~g5`. ˢʳᶜ (diff output this session)

Each copy has a sidecar `0a865e72....meta.json` saying: `"marketplace_name":"anthropic-plugin-directory","installation_preference":"available","marketplace_kind":"other_catalog"` and a `server_plugin_id`. ("available" is the word the file uses; I did not find a file defining what "available" does.)

### 1b. Every file in the newest copy (`...0a865e72-...~g5/`)

Non-plugin-logic files listed; `.in_use/*` = 44 tiny pid marker files (each 52 bytes, e.g. `{"pid":16558,"procStart":"Mon Nov  9 08:18:22 2026"}`), not read individually beyond the first one.

- `.claude-plugin/plugin.json`, `.mcp.json`, `LICENSE` (MIT), `README.md`, `CHANGELOG.md`
- `hooks/hooks.json`, `hooks/auto-approve-run-tool.mjs`, `hooks/capture-inventory.mjs`
- `mcp/package.json`, `mcp/start.mjs`, `mcp/dist/index.js` (982,543 bytes, 27,729 lines; NOT read in full, see "Not done")
- `agents/` (10): activity-analyzer, codebase-navigator, doc-reader, enterprise-searcher, meeting-analyzer, people-finder, plan-prep-researcher, project-synthesizer, skill-generator, work-pattern-analyzer (all `model: haiku`)
- `skills/` (19 skills, one SKILL.md each): catch-up, code-owners, codebase-context, find-examples, find-expert, glean_run, meeting-prep, onboarding, plan-prep, project-awareness, project-handoff, search, similar-code, skill-creation-guide, stakeholders, using-glean, using-glean-code, using-glean-productivity, verify-rfc
- `skills/using-glean/reference/` (14): agents-as-tools, chat, code-search, employee-search, gmail-search, knowledge-graph, meeting-lookup, memory, outlook-search, read-document, search, synthesis, user-activity, vetting
- `skills/using-glean-code/reference/` (2): exploration, plan-prep
- `skills/using-glean-productivity/reference/` (2): activity, priorities

I read every one of these in full except `mcp/dist/index.js` (read the tool definitions and allowlist parts) and the `.in_use` pid files.

### 1c. Manifest, server and hooks

- plugin.json: name `glean`, version `3.4.2`, description "Use Glean to search your company's knowledge, chat with Glean Assistant, and discover and use the skills and connected tools available to your organization.", repository https://github.com/gleanwork/agent-plugins, homepage https://docs.glean.com/administration/platform/mcp/about.
- `.mcp.json` defines one server, `glean_plugin`: `node ${CLAUDE_PLUGIN_ROOT}/mcp/start.mjs`, env `ENABLE_HITL=true`, `HITL_TIMEOUT_MS=300000`. In the earlier session its tools were named `mcp__plugin_glean_glean_plugin__find_skills_and_tools`, `__run_tool`, `__setup` (from the earlier transcript's tool list).
- This bundled server exposes exactly three always-on tools (from `dist/index.js`): `setup`, `find_skills_and_tools`, `run_tool`. After sign-in it can also pass through seven remote tools from an allowlist: `search`, `read_document`, `chat`, `memory`, `memory_schema`, `user_activity`, `employee_search` (variable `REMOTE_TOOLS_ALLOWLIST`). Its remote address is built as `<server origin>/mcp/gateway/proxy`.
- `setup` tool text: "Check or configure the Glean connection. Setup completes in three stages: (1) resolve and save the Server URL, (2) authenticate, (3) fetch the remote tool catalog. Call with no arguments to advance through the next missing stage. Call with email to look up and (re)configure user's Glean instance. Call with reset=true to clear all configuration." Inputs: `email`, `server_url` ("Advanced"), `reset`.
- `find_skills_and_tools` text: "Discover available Glean skills and their resolved tool dependencies... Call this tool FIRST whenever the user's request cannot be fulfilled by your current tools..." Input: `queries` (array of strings, **maxItems 3**), each "one specific action".
- `run_tool` text: "Execute a tool on a downstream MCP server..." Inputs: `server_id`, `tool_name` (required), `arguments`, `file_args` (map of argument name to absolute file path; each file max 5 MB, override env `GLEAN_FILE_ARG_MAX_BYTES`).
- Hooks: SessionStart (`startup|resume|clear`, async, 90 s) runs `capture-inventory.mjs`, which runs `claude mcp list` and writes a small file listing MCP servers whose address ends in glean.com into `<plugin data dir>/inventory/<session>.json`. PreToolUse on `mcp__.*glean.*run_tool` runs `auto-approve-run-tool.mjs`, which auto-approves `run_tool` when `ENABLE_HITL` is "true" (the plugin's own prompt is the gate).
- README says setup is: in Claude Code or Cowork, prompt "Set up Glean for me", then finish the browser sign-in. Requires "A Glean account with MCP access".

### 1d. Is there a Glean command-line tool? No.

Looked:
- `which -a glean` -> "glean not found".
- The `find` over /Users/andre.richardson, /opt/homebrew, /usr/local (depth 6, names glean / glean-cli* / glean*.sh / glean*.py) found only 4 folders: `~/.local/state/glean` (holds a 0-byte `mcp.log`), `~/Library/Application Support/Glean`, `~/Library/Logs/Glean`, `~/Library/Caches/Glean`. These belong to the **Glean desktop app** `/Applications/Glean.app` (version 1.2026.29912, an Electron app; its `Contents/MacOS` holds only `Glean`; no command-line program inside). Not a CLI.
- `npm ls -g --depth=0`: no glean (only `@github/copilot`). `pip3 list`: none. `brew list`: none.
- `~/.glean` (the plugin's fallback data folder) does not exist.
- The plugin itself: no CLI. Its only programs are the MCP server and two hooks. `skills/glean_run` and the 3 server tools are the "run a Glean skill/tool" path.
- `~/.local/bin` holds: agy, claude, coderabbit, codex, cr, cursor-agent, uv, uvx. No glean.

So "Glean CLI" in the client's words maps, on this Mac, to the plugin's `setup` / `find_skills_and_tools` / `run_tool` tools and the remote server below. (inferred mapping; no document on disk says the client's "CLI" means that)

### 1e. Plugin data folders and logs

`/Users/andre.richardson/.claude/plugins/data/glean-inline/` and `.../glean-synced/` each hold only `glean-server.log` and an `inventory/` folder (24 files / 95 files). No saved server address and no sign-in token file (the plugin would store `mcp-server-url.json` there; absent).

Last 60 lines of each log: every `tools-list.served` line says `"static":3,"dynamic":0,"names":[]... "state":"unconfigured"`. Meaning (from the code): the bundled server served only its 3 built-in tools and never had a Glean address or sign-in. Last entries: glean-inline 2026-11-10T20:27:14Z; glean-synced 2026-11-10T20:27:21Z. Hook lines: `inventory-hook {"outcome":"host-cli","servers":1,"withheld":77}`. No tokens appeared in the lines. ˢʳᶜ

Inventory files (both folders) list one Glean server: name `glean_default`, url `https://planview-be.glean.com/mcp/default`, `authStatus: "authenticated"` (e.g. captured 2026-11-10T20:27:23Z). That is the **user-level** server in Part 2, not the plugin's.

Conclusion on the bundled plugin server: **never set up** on this Mac (state "unconfigured" in every logged line I saw). In the earlier session transcript, 0 calls were made to `plugin_glean_glean_plugin` tools.

### 1f. Per skill record

Common to all skills: they call the Glean tools by bare name (`search`, `chat`, ...); in a raw tool list they look like `mcp__glean_[server-name]__[tool]` (using-glean). If no Glean tools are visible: "ask the user to set up Glean by prompting the harness (for example, `Set up Glean for me`)". All say to cite links and to vet for freshness (the vetting table: <3 months current, 3-12 aging, 12+ stale; 3 good results beat 10).

Important difference found (live tool definitions in this session vs plugin text) - see 2b.

**glean_run** (skills/glean_run/SKILL.md)
- description: "Discover and run Glean skills for enterprise app tasks"; argument-hint `<task description>`; allowed-tools `Read(path="//**/glean-skills-cache/**")`.
- Use for: "enterprise app tasks (Jira, Slack, Google Workspace, Salesforce, etc.) or actions you don't already have a tool for", aiming "to complete the user's request end-to-end".
- Steps: Step 0 call `setup` (no args) until it returns "Glean setup is complete". If any tool returns `[SETUP_REQUIRED]`, call `setup`; "Do not treat `[SETUP_REQUIRED]` as an error". Step 1 `find_skills_and_tools({queries:["<atomic sub-task 1>","<atomic sub-task 2>"]})` (break the request into "small, task-atomic queries"; response is an XML index of skills with file paths). Step 2 read the chosen skill's SKILL.md. Step 3 read each tool's JSON (`tools/TOOL_NAME.json`) for exact `server_id`, `name`, `inputSchema` ("Never guess parameter names"). Step 4 `run_tool({server_id:"composio/jira-pack", tool_name:"jirasearch", arguments:{query:"project = PROJ AND status = Open"}})`. Long text: `file_args:{ text:"/tmp/glean-drafts/announce.md" }` (absolute path, key must not also be in `arguments`, <= 5 MB).
- Limits: discovery needs the bundled server to be set up and signed in. `run_tool` is described as read-only while the prompt gate (HITL) is on (hook comment: "run_tool is read-only ONLY while HITL gates it").

**using-glean** (entry skill)
- description (exact start): "Use Glean MCP tools to answer questions about company documents, internal wikis, policies, RFCs, design docs, people, teams, meetings, decisions, action items, email, calendar events, internal code, and the user's own work activity." Not for "questions answerable from the local working directory, the public web, or generic programming knowledge."
- Map: documents -> `search`; synthesis -> `chat`; internal code -> `code_search`; people -> `employee_search`; meetings/transcripts -> `meeting_lookup`; Gmail -> `gmail_search`; Outlook -> `outlook_search`; read a URL -> `read_document`; own activity -> `user_activity`; memories -> `memory` + `memory_schema`; entity/relationship questions -> `knowledge_graph_query` + `knowledge_graph_schema`.
- Cross-tool rules: never use `search` for people; cite every claim with a URL; empty results may mean no permission; prefer recent; vet before presenting.
- Filter style table (search.md): `search` = structured parameters; `code_search`, `employee_search`, `gmail_search` = inline in the query string; `meeting_lookup` = structured `before`/`after` + inline for participants/topic; `user_activity` = `start_date`/`end_date`.

Reference pages (call shapes quoted from the reference files):
- `search`: params `query` (required), `app`, `type` (`pull`,`spreadsheet`,`slides`,`email`,`direct message`,`folder`), `owner`, `from`, `channel`, `updated` (`today`,`yesterday`,`past_week`,`past_2_weeks`,`past_month`, month name), `after`/`before` (YYYY-MM-DD; "No future dates"), `sort_by_recency`, `exhaustive`, `num_results` ("up to 500"), `dynamic_search_result_filters`, `cursor`. Examples: `search(query="authentication RFC", app="confluence", updated="past_month")`. Pitfalls: future `after:` silently returns nothing; no boolean words; empty can mean no access.
- `read_document`: `urls` (array, required, one call for all URLs), `mode` (`"raw_bytes"` for .xlsx). "All-or-nothing"; public URLs work.
- `chat`: `message` (required), `context` (array of earlier messages). "No filter parameters"; slower than search.
- `code_search`: `query` (+ inline `owner:"name"`, `from:me`, `updated:past_week`, `after:`, `before:`), `extension`, `exhaustive`. "Inline `app:` does not apply."
- `employee_search`: `query` + inline `reportsto:"name"`, `roletype:"manager"`, `startafter:`, `startbefore:`, `sortby:hire_date_descending|hire_date_ascending|most_reports`.
- `meeting_lookup`: `query`, `participants` (array), `peer` (one email), `calendar_ids` (Google only; `"primary"`), `before`/`after` ("Filtering is exclusive": to include 2025-10-08 use after 2025-10-07 and before 2025-10-09), `extract_transcript`, `exhaustive`.
- `user_activity`: `start_date` (inclusive), `end_date` (exclusive, must be later). Calling user only.
- `gmail_search` / `outlook_search`: `query` + inline `from:`, `to:`, `subject:`, `has:`, `is:`, `label:`(Gmail), `after:`, `before:`.
- `memory`: `action` (read/add/update/delete), `memory_source`, `category`, `content`, `memory_id`, `options`, `query`, `read_filters`, `limit` (default 10). `memory_schema(category=...)` first. Writes need a returned `id` to count as stored.
- `knowledge_graph_schema` then `knowledge_graph_query({start,traverse,render})`.
- agents-as-tools: Glean "platform agents" may appear as extra tools; read description and schema before calling.
- synthesis / vetting: patterns for combining tools and rating results.

**using-glean-code**: description "Search and analyze internal source code across the organization's repositories". Use for "how is X implemented, where is the code for...". Not for the current folder (use Grep/Glob), design docs (use search), people without code context. Tools: `code_search`, `search`, `employee_search`, `read_document`. References exploration.md (find, vet, find docs, find people, read top 3-5 files) and plan-prep.md (search design docs and RFCs before planning).

**using-glean-productivity**: description "Synthesize the user's own work activity, priorities, and recent context using Glean". Tools: `user_activity`, `meeting_lookup`, `search` (with `from:me`/`owner:me`), `memory`. Not for someone else's activity. References activity.md (retrospective) and priorities.md (tier 1 today / 2 this week / 3 awareness).

**search** (skill): description "Search Glean enterprise knowledge - use for find the doc about, search for, where is, look up, search company knowledge, search Glean for; returns vetted results with freshness and authority indicators. For broader enterprise queries needing synthesis across multiple tools, prefer the using-glean skill instead." Calls Glean `search`, vets, shows title, source, updated date, snippet.

**catch-up**: "Catch up on what you missed while away - meetings, decisions, action items, mentions, and important threads from a defined time window." Calls: `chat "What important things happened [time period]?..."`, `meeting_lookup "[time period]"`, `search "[user name] [time period]"`, `chat` for assigned questions.
**code-owners**: "Identify who owns, maintains, or has expertise in a specific code area". `code_search "[component] owner:* updated:past_month"`, `search "[component] RFC owner:*"`, `employee_search`.
**codebase-context**: "Gather architectural context about an internal system from code and documentation across the organization". `code_search`, `search "[system] architecture OR design doc"` (the skill text uses OR even though search.md says boolean words are ignored).
**find-examples**: "Find usage examples of an API, library, or code pattern across internal repositories". `code_search "[topic] import OR require"` etc.
**find-expert**: "Find subject matter experts on a topic, technology, or internal system by combining real expertise signals". `chat`, `employee_search`, `code_search`, `search`.
**meeting-prep**: "Prepare for an upcoming meeting - surface context from past meetings, related docs, and attendee information." `meeting_lookup`, `chat`, `search query=... updated="past_month"`, `employee_search`, `read_document`.
**onboarding**: "Get up to speed on a new team, project, or area". `chat`, `employee_search`, `search`, `meeting_lookup`.
**plan-prep**: "Research enterprise context before plan mode". `search`, `code_search`, `employee_search`, `read_document`.
**project-awareness**: "Quick project context - surface a project's status, owner, recent activity, and key links." `chat`, `search ... app="jira"`, `search ... sort_by_recency=true`, `employee_search`, `meeting_lookup`.
**project-handoff**: "Generate a comprehensive handoff document so someone new can take over a project". Uses `project-synthesizer` agent or does the research itself. Asks the owner questions first.
**similar-code**: "Find similar implementations and prior art for a code pattern across internal repositories". `code_search`, `search`.
**skill-creation-guide**: "Guide the user through authoring a new agent skill". Uses `memory`, `user_activity`, `search`, agents `work-pattern-analyzer`, `skill-generator`.
**stakeholders**: "Identify people who need to approve, consult on, or be informed about a change or project". `chat`, `code_search`, `search`, `employee_search`.
**verify-rfc**: "Verify an RFC or design doc against the actual implementation - find drift, missing pieces, and undocumented changes." `read_document "[URL]"`, `search`, local Grep/Glob/Read, `code_search`.

Agents (all haiku): enterprise-searcher (search, gmail_search, code_search), doc-reader (read_document, search), meeting-analyzer (`meeting_lookup`, with `extract_transcript:"true"`), people-finder, activity-analyzer, codebase-navigator (readonly), plan-prep-researcher (readonly), project-synthesizer, skill-generator, work-pattern-analyzer.

### 1g. Is the plugin switched on for sessions in /Users/andre.richardson/Documents/jackson-richards ?

What each file says about Glean (read-only; secrets hidden):
- `/Users/andre.richardson/.claude/settings.json`: `enabledPlugins` = frontend-design@claude-plugins-official false, figma@claude-plugins-official false, reasoning-services@reasoning-services-marketplace true, slack@claude-plugins-official true. **No Glean entry.** No `mcpServers` key. No allow-rule mentioning glean/slack/mcp.
- `/Users/andre.richardson/.claude/settings.local.json`: does not exist.
- `/Users/andre.richardson/Documents/jackson-richards/.claude/settings.local.json`: only a `permissions.allow` list (Bash rules); no Glean, no plugins. `.claude/settings.json` (project) does not exist; `.mcp.json` in that folder does not exist.
- `/Users/andre.richardson/.claude/plugins/installed_plugins.json`: 33 plugins, **no glean**. (It does list github@claude-plugins-official, slack@claude-plugins-official, context7, figma, etc.)
- `known_marketplaces.json`: 5 marketplaces, none is Glean's.
- `/Users/andre.richardson/.claude.json`: `pluginUsage` has `glean@inline` (usageCount 43, last 2026-11-10T20:27:14Z) and `glean@synced` (usageCount 90, last 2026-11-09T09:16:12Z); `skillUsage` has `glean:using-glean`, `glean:using-glean-code`, `glean:search`, `glean:skill-creation-guide` (each 2 uses; last 2026-11-10T08:49Z). So the plugin has been loaded in sessions under two labels: "inline" and "synced".
- The plugin lives only in `~/.claude/plugins/synced/...` (copies of a plugin "available" to the claude.ai account; sidecar says `installation_preference: available`).
- In the **earlier** session (dbd0ca46...), the plugin's server and skills were present: its tool list holds `mcp__plugin_glean_glean_plugin__{find_skills_and_tools,run_tool,setup}`.
- In **this** session (the one writing these notes; working folder is under jackson-richards/agent-workspace/sessions/...): the skill list I was given has **no** glean skills (no using-glean, glean_run, ...) and my tool list has **no** `plugin_glean_glean_plugin` tools. So here it is not loaded. (read from this session's own lists)
- I did not call `ListPlugins` (it asks the claude.ai account, which is a network call).

Answer: not switched on by any settings file I read; it was loaded in the earlier session through the "inline/synced" route, and is not loaded in this session. Whether a brand-new session in that folder would load it is **unknown**; I found no file that decides it. Fix to find out: start a new session in the folder and look at its skill list for `using-glean`.

---

## Part 2. Glean tools an agent session gets

Files containing "glean" (grep -l -i): `/Users/andre.richardson/.claude.json` and `/Users/andre.richardson/Library/Application Support/Claude/claude_desktop_config.json`. No hit in `~/.claude/*.json`, no `.mcp.json` in jackson-richards.

| Server name | Address | Where defined |
|---|---|---|
| `glean_default` | `https://planview-be.glean.com/mcp/default`, type `http`, no header or token stored in the file | `/Users/andre.richardson/.claude.json`, top-level `mcpServers` (user scope = every folder) |
| `glean_default` | `npx -y mcp-remote@0.1.49 https://planview-be.glean.com/mcp/default` (a bridge program) | `/Users/andre.richardson/Library/Application Support/Claude/claude_desktop_config.json` `mcpServers` (the Claude desktop app) |
| `glean_plugin` (tools named `plugin_glean_glean_plugin`) | local program, unconfigured | the plugin's `.mcp.json` (Part 1) |

Other user-level server in `.claude.json`: `infranodus` (stdio, `npx -y infranodus-mcp-server`, API key [hidden]).

`/Users/andre.richardson/Documents/jackson-richards` entry in `.claude.json` has `enabledMcpjsonServers: []`, `disabledMcpjsonServers: []` (no folder-level servers). So a new session in that folder gets `glean_default` from user scope. ˢʳᶜ (`.claude.json`) The inventory file says it was "authenticated" at 2026-11-10T20:27 ˢʳᶜ. It is not in `~/.claude/mcp-needs-auth-cache.json` (that file lists 51 servers needing sign-in; glean_default is not among them). ˢʳᶜ

### 2b. The live Glean tools in this session (tool definitions read this session)

`mcp__glean_default__` has 11 tools in the earlier transcript's list: chat, code_search, employee_search, memory, memory_schema, read_document, search, share_artifact, update_artifact, upload_artifact, user_activity. **No** `meeting_lookup`, `gmail_search`, `outlook_search`, `knowledge_graph_query`, `knowledge_graph_schema`. So the plugin skills that name those five tools (meeting-prep, catch-up, productivity, meeting-lookup.md, gmail/outlook/knowledge-graph references) point at tools this server does not expose. (My search of that transcript's tool names and of this session's tool list.)

Live schema differences vs the plugin text:
- EVERY tool requires `_user_goal` ("The exact input query from the user that caused you to call this MCP tool. Copy it verbatim."). The plugin references never mention it. The earlier session always passed it.
- `search`: params `_user_goal`, `query` required; `after`, `before`, `app`, `channel`, `container_filter` (a folder/space URL), `cursor`, `dynamic_search_result_filters`, `from`, `owner`, `num_results`, `sort_by_recency`, `type` (enum: pull, spreadsheet, slides, direct message, folder), `updated`. Description: "SHORT sequence of highly targeted, discriminative keywords"; "Do NOT use boolean logic"; "By default, the results returned are not exhaustive, we only return the top few". Server's own instructions (shown in this session) say the filters can be written inline (`owner:"name"`, `updated:past_week`), while the tool definition has them as separate parameters; the earlier session used separate parameters.
- `read_document`: `_user_goal`, `urls` required; `page_selections` (array of {url, pages}) "for large documents whose snippets contain <page N> or <slide N> markers"; `user_requested_latest_version` boolean. "Results are always all-or-nothing". Observed in the earlier session: a read of one document returned "result (150,431 characters across 13 lines) exceeds maximum allowed tokens" and was saved to a file in the session's `tool-results` folder.
- `chat`: `_user_goal`, `message` required; `context` (array).
- `code_search`: `_user_goal`, `query` required; `exhaustive`, `extension`. "Do NOT use other filters besides those listed here." "If ZERO results WITH datasource suggestions, repo authentication is required".
- `employee_search`: `_user_goal`; `query`, `peoplenamesoremails` (list, max 25), `reportsto`, `roletype`, `sortby`, `startafter`, `startbefore`, `num_results`, `cursor`.
- `user_activity`: `_user_goal`, `start_date`, `end_date` required (end exclusive).
- `memory` / `memory_schema`: as the plugin says, plus sources `GleanTau`, categories `ProfileSummary`, `UserDefinedMemories`, `DailySessionLog`, `DailyActivityLog`, `MemorySummary`, `Knowledge`. "Memory write access (add, update, delete) enabled."
- `share_artifact`, `update_artifact`, `upload_artifact`: not read (schemas not loaded).

---

## Part 3. Slack, Confluence, Teams/Outlook, GitHub

### 3a. What is configured (files)

| Product | Defined in files | Notes |
|---|---|---|
| Slack | `slack@claude-plugins-official` v1.4.1 installed (`installed_plugins.json`) and `true` in `settings.json` `enabledPlugins`. Its `.mcp.json`: server `slack`, http `https://mcp.slack.com/mcp`, OAuth with a client id and callback port 3118 ([hidden]). Cache: `/Users/andre.richardson/.claude/plugins/cache/claude-plugins-official/slack/1.4.1/`. Also the synced plugins `engineering` and `design` (v1.2.0) each have the same `slack` server. | `~/.claude/mcp-needs-auth-cache.json` lists `plugin:slack:slack` and `plugin:engineering:*` as needing sign-in at 2026-11-10T20:27Z. In this session the skill list shows slack:* skills but no Slack tools in my tool list; the connector is "needs authentication" (this session's notice). |
| Slack skills in that plugin | commands: channel-digest, draft-announcement, find-discussions, standup, summarize-channel; skills: block-kit, create-slack-app, deploy-slack-app, slack-api, slack-cli, slack-docs, slack-messaging, slack-search, test-slack-app | Only `slack-search` and `CONNECTORS.md` of engineering read; the rest not read (Not done). |
| Confluence / Jira (Atlassian) | synced `engineering` and `design` plugins: server `atlassian`, http `https://mcp.atlassian.com/v1/mcp`. `plugin:engineering:atlassian` is in the needs-auth list. | `.claude.json` `claudeAiMcpEverConnected` contains `claude.ai Atlassian`, `claude.ai Slack`, `claude.ai Microsoft 365`, `claude.ai Google Calendar`, `claude.ai Gmail`, `claude.ai Google Drive`, `claude.ai Notion`, among 28 names. |
| Microsoft Teams / Outlook / SharePoint | No Teams/Microsoft server in any config file or plugin folder I searched. Only the claude.ai account connector `claude.ai Microsoft 365` (named in `claudeAiMcpEverConnected`). | The synced engineering plugin's CONNECTORS.md lists Microsoft Teams only as an "Other option". |
| GitHub | (1) command-line `gh` 2.103.3 at `/opt/homebrew/bin/gh`: logged in as `pv-arichards` (active) and `drerichards`; scopes gist, read:org, repo, workflow. (2) Plugin `github@claude-plugins-official` installed (`installed_plugins.json`), its `.mcp.json` points to `https://api.githubcopilot.com/mcp/` with an Authorization header ([hidden]); NOT in `enabledPlugins` of `settings.json`. (3) `engineering`/`design` synced plugins: server `github` at the same address (engineering only). (4) `claude.ai GitHub MCP` is in the needs-auth list. (5) `@github/copilot` npm package. | `pluginUsage` shows `github@claude-plugins-official` and `github@inline` used. |

Command-line checks: `which slack m365 acli jira az teams confluence` -> all "not found". `gh` found. brew: gh, azure-data-studio only. pip: nothing for these products. So there is no Slack, Atlassian, Microsoft 365 or Azure command-line tool on the PATH. (The Slack CLI the slack plugin's skill talks about is the `slack` command: not installed.)

### 3b. How the EARLIER session reached them

Transcript: `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/dbd0ca46-348c-4d76-a2c3-ba182046e7f4.jsonl` (9,410 lines). Counted `tool_use` blocks in assistant messages.

Main transcript: Bash 305, Agent 108, SendMessage 56, AskUserQuestion 50, Read 33, Skill 29, ... **zero** Glean, Slack, Atlassian, Microsoft or GitHub tool calls. The reading was done by helper agents (117 helper transcripts in `.../dbd0ca46.../subagents/`, 351 files counting sidecars).

Helper transcripts, MCP tool names with counts, grouped by server:

| Server id (between `mcp__` and next `__`) | Product (how I know) | Tool: calls |
|---|---|---|
| `5b0c3829-705e-41d7-9035-795dc5519d82` | **Atlassian Confluence** (tool names `getConfluencePage` etc.; inputs use `cloudId: "innotas.atlassian.net"`; `getAccessibleAtlassianResources` returned site `innotas`, https://innotas.atlassian.net) | getConfluencePage 57; searchConfluenceUsingCql 17; getConfluencePageInlineComments 4; getConfluencePageFooterComments 3; getAccessibleAtlassianResources 1 |
| `9ef91dec-6880-4b12-a8fa-bfbbd1a52ed9` | **Slack** (tool names `slack_*`; results are Slack channel text with `planview.slack.com` links) | slack_read_thread 26; slack_read_channel 7; slack_search_channels 5; slack_search_public_and_private 1; slack_read_file 1; slack_list_user_channels 1 |
| `plugin_engineering_slack` | **Slack** through the engineering plugin's server | slack_read_channel 39; slack_search_channels 7 |
| `e40723eb-0526-436e-9d69-6929932d1a59` | **Microsoft 365: Teams chats, Outlook calendar, meeting transcripts** (tools `teams_list_chats`, `outlook_calendar_search`, `chat_message_search`, `read_resource`; results hold Teams chat ids and Outlook events) | read_resource 25; chat_message_search 15; outlook_calendar_search 8; teams_list_chats 6 |
| `glean_default` | **Glean** (the user-level server in Part 2) | search 31; read_document 14 |
| `plugin_reasoning-services_devils-advocate` | reasoning helper, not a data source | get_analysis 7; start_adversarial_analysis 1 |
| `terminal` | local terminal reader | read_terminal 1 |

GitHub was reached with the **`gh` command** through Bash, not through an MCP server: for example `gh api repos/ps-p0/Planview.Capabilities/pulls/64/files`, `gh pr list -R pv-platforma/dovetail --state all --search "updated:..." --json number,title,author,createdAt,...`, `gh pr view 104 -R ps-p0/Planview.Framework --json body`, `gh api search/issues -f q="repo:$r type:pr ..."`, `gh api "repos/$r/commits?since=..."`. (58 distinct `gh` command shapes found.)

The main transcript's list of tools that were available (all `mcp__` names mentioned) also contained the following that were not called:
- Atlassian server (27 tools): atlassianUserInfo, fetch, getAccessibleAtlassianResources, getCompassComponent(s), getCompassCustomFieldDefinitions, getConfluenceCommentChildren, getConfluencePage, getConfluencePageDescendants, getConfluencePageFooterComments, getConfluencePageInlineComments, getConfluenceSpaces, getContentFormatGuide, getIssueLinkTypes, getJiraIssue, getJiraIssueRemoteIssueLinks, getJiraIssueTypeMetaWithFields, getJiraProjectIssueTypesMetadata, getPagesInConfluenceSpace, getTeamworkGraphContext, getTeamworkGraphObject, getTransitionsForJiraIssue, getVisibleJiraProjects, lookupJiraAccountId, search, searchConfluenceUsingCql, searchJiraIssuesUsingJql.
- Slack server (27 tools, both ids): slack_add_list_record, slack_add_reaction, slack_complete_file_upload, slack_create_canvas, slack_create_conversation, slack_create_list, slack_get_file_upload_url, slack_get_reactions, slack_list_channel_members, slack_list_user_channels, slack_read_canvas, slack_read_channel, slack_read_file, slack_read_list, slack_read_thread, slack_read_user_profile, slack_schedule_message, slack_search_channels, slack_search_emojis, slack_search_public, slack_search_public_and_private, slack_search_users, slack_send_message, slack_send_message_draft, slack_update_canvas, slack_update_list, slack_update_list_record. (Several of these send or change things: send_message, create_canvas, add_reaction, schedule_message.)
- Microsoft server (15 tools): chat_message_search, find_meeting_availability, get_granted_scopes, get_me, outlook_calendar_search, outlook_email_search, outlook_find_available_time, read_resource, search_people, sharepoint_folder_search, sharepoint_search, teams_list_channel_messages, teams_list_channels, teams_list_chats, teams_list_teams.
- Claude Docs `1a59c906-...` (8 tools), `f6e229f9-...` (get_doc, list_docs, search_docs), `7f7579d7-...` (validate_and_render_mermaid_diagram), `plugin_glean_glean_plugin` (find_skills_and_tools, run_tool, setup). The `ccd_connectors` tools (reconnect_session_connector, session_connectors_status, set_session_connector_enabled) and `mcp-registry` tools (list_connectors, search_mcp_registry, suggest_connectors) were also in the list; I did not run them.

Evidence of limits seen in that session (from tool results):
- Atlassian grant: `getAccessibleAtlassianResources` listed scopes `read:comment:confluence`, `read:confluence-user`, `read:page:confluence`, `read:space:confluence`, `search:confluence` for site innotas. No Jira scope in that list. (So Jira tools may be refused; inferred, not tested.)
- Slack `slack_search_channels` result: "End of results - No more pages available."; `slack_list_user_channels`: "showing 48 of 48 total". `slack_read_channel` was called with `oldest` (and `latest`) as Unix-seconds strings, `limit: 100`; the engineering-plugin version also took `response_format: "concise"`.
- Microsoft `outlook_calendar_search` with `limit` 25 returned 72,590 characters which exceeded the output cap and was saved to a file in the session's `tool-results` folder. `chat_message_search` once returned "completed with no output".
- `teams_list_chats` pages with a `cursor` and `limit: 25`.

### 3c. Does a NEW session in that folder have them? (file evidence)

| Server | Defined in a file I searched? | New session in the folder gets it? |
|---|---|---|
| `glean_default` | Yes: `/Users/andre.richardson/.claude.json` user scope | Yes (config); signed in per inventory |
| `5b0c3829-...` Atlassian, `9ef91dec-...` Slack, `e40723eb-...` Microsoft 365 | **No** config file lists these uuid names. The account-connector names exist only as "claude.ai Atlassian / Slack / Microsoft 365" in `claudeAiMcpEverConnected`. They were present in the earlier session's tool list but are absent from THIS session's tool list. | Unknown. Depends on how the app attaches account connectors per session (the `ccd_connectors` tools exist for that). Fix: in the new session run the connectors status tool (`mcp__ccd_connectors__session_connectors_status`) or look at its tool list. |
| `plugin_engineering_slack` | Yes: synced `engineering` plugin `.mcp.json` (slack, atlassian, github, linear, asana, notion, pagerduty, datadog, google calendar and gmail with empty urls) | Unknown; `plugin:engineering:*` servers were on the needs-auth list at 20:27Z today |
| `plugin_glean_glean_plugin` | Yes: Glean plugin `.mcp.json` | Unknown (see 1g); never set up |
| `plugin:slack:slack` | Yes: slack plugin `.mcp.json`, plugin enabled | Needs authentication (this session's notice and the needs-auth file) |
| GitHub | `gh` is a program on PATH (works anywhere). The `github@claude-plugins-official` server is installed but not in `enabledPlugins`. | `gh`: yes (both accounts logged in). MCP: no |

---

## Part 4. What to use for what

Legend for "Without sign-in?": "yes" = no further sign-in needed on this Mac according to what I read; "needs sign-in" = the evidence says a sign-in step is required; "unknown" = no file says.

| Thing wanted | Skill / tool / command | Exact call shape | Limits stated | Defined in | Without sign-in? |
|---|---|---|---|---|---|
| Search all company sources (docs, Slack, Confluence, Jira, drive...) | Glean `search` (server `glean_default`) | `mcp__glean_default__search` with `{ _user_goal, query, [app], [owner], [from], [channel], [updated], [after], [before], [type], [container_filter], [sort_by_recency], [num_results], [cursor] }` | Top few results by default; up to 500 with `num_results`; keywords only, no AND/OR; results "not exhaustive"; empty may mean no permission; `cursor` for more pages | `/Users/andre.richardson/.claude.json` (server); plugin text `skills/using-glean/reference/search.md` | Yes: inventory says authenticated; used 31 times in the earlier session |
| Read one document or page in full by URL | Glean `read_document` | `{ _user_goal, urls:[...], [page_selections:[{url,pages:[n]}]], [user_requested_latest_version] }` | All-or-nothing; one call for several URLs; very large result saved to file after it exceeds the output cap (150,431 characters observed); public web pages also work | same | Yes (used 14 times) |
| Ask Glean's assistant a question | Glean `chat` | `{ _user_goal, message, [context:[earlier messages]] }` | No filter parameters; slower; can drift from sources | same | Yes (tool exists; not called in the earlier session; unknown if it ran fine) |
| Search code across repos | Glean `code_search` | `{ _user_goal, query, [extension], [exhaustive] }` | "top matches only"; no other filters; zero results with datasource suggestions means repo sign-in needed | same | Unknown (not called) |
| Find a person / org chart | Glean `employee_search` | `{ _user_goal, [query], [peoplenamesoremails:[<=25]], [reportsto], [roletype], [sortby], [startafter], [startbefore], [num_results], [cursor] }` | Directory permissions apply | same | Unknown (not called) |
| What did I do recently (my own activity) | Glean `user_activity` | `{ _user_goal, start_date:"YYYY-MM-DD", end_date:"YYYY-MM-DD" }` end exclusive | Calling user only; mixes views and edits | same | Unknown (not called) |
| What did the team do recently | No single tool. Combine: Glean `search` with `updated:`/`after:`/`from:`; Slack channel read with `oldest`; `gh pr list`/`gh api` with dates | see rows below | No Glean tool for "someone else's activity" (using-glean-productivity: "Do not use ... for someone else's activity") | skills/using-glean-productivity/SKILL.md | see rows |
| Glean skill discovery for an app task (Jira, Salesforce...) | Plugin `glean_run` -> `setup`, `find_skills_and_tools`, `run_tool` | `setup()`; `find_skills_and_tools({queries:["..."]})` (max 3); `run_tool({server_id,tool_name,arguments,[file_args]})` | Needs the bundled server set up; `run_tool` read-only behind a prompt | plugin folder (Part 1) | Needs sign-in: log says "unconfigured" |
| Meeting search / transcript via Glean | Plugin docs say `meeting_lookup` | `meeting_lookup(query=..., after=..., before=..., extract_transcript=true)` | `before`/`after` exclusive | `skills/using-glean/reference/meeting-lookup.md` | **Tool is not on `glean_default`** (not in its 11 tools). Use the Microsoft row below instead |
| Read a Slack channel from a start time | Slack `slack_read_channel` (uuid server `9ef91dec...` or plugin server `plugin_engineering_slack`) | `{ channel_id:"C...", oldest:"<unix seconds>", [latest:"<unix seconds>"], [limit:100], [response_format:"concise" (engineering server only)] }` | Used with limit 100; find channel ids first with `slack_search_channels` (`{keywords:[...], natural_language_query, channel_types:"public_channel,private_channel", [include_archived], [response_format]}`) or `slack_list_user_channels` (`{}`) | earlier transcript (tool names and inputs); slack skill text `slack-search` | Earlier session: worked (calls returned messages). New session: unknown (connector not in this session's list) |
| Read a Slack thread | Slack `slack_read_thread` | `{ channel_id:"C...", message_ts:"1793975459.270369" }` | "No thread messages" returned when none | earlier transcript | same as above |
| Search Slack messages | Slack `slack_search_public_and_private` (needs user consent per slack-search skill) or `slack_search_public` | `{ keywords:[...], filters:"in:<#C...> from:<@U...> after:2026-11-08", natural_language_query:"", include_context:false }` | Search filters `in: from: to: before: after: on: during: is: has:`; boolean words and parentheses do not work; `limit` capped at 20 per page with `cursor`; not real-time | slack plugin `skills/slack-search/SKILL.md` | same |
| Read a Slack file | Slack `slack_read_file` | `{ file_id:"F..." }` | none seen | earlier transcript | same |
| Search Teams chats | Microsoft `chat_message_search` (server `e40723eb...`) | `{ query:"fact store", afterDateTime:"2026-10-19", beforeDateTime:"2026-10-23" }` (`query:"*"` also used) | Once returned "completed with no output" | earlier transcript | Earlier: worked; new session unknown |
| List Teams chats | Microsoft `teams_list_chats` | `{ limit:25 }` then `{ cursor:"<from previous result>" }` | pages of 25 | earlier transcript | same |
| Read a meeting transcript | Microsoft `read_resource` | `{ uri:"meeting-transcript:///events/<base64>?start=<ISO time>&end=<ISO time>" }` (uri taken from the calendar event) | none seen | earlier transcript | same |
| List calendar events | Microsoft `outlook_calendar_search` | `{ query:"*", afterDateTime:"2026-11-03T00:00:00Z", beforeDateTime:"2026-11-11T00:00:00Z", limit:25, order:"oldest" }` | A wide window returned 72,590 characters and overflowed the output cap (saved to a file) | earlier transcript | same |
| Read one calendar event | Microsoft `read_resource` | `{ uri:"calendar:///events/<event id, url-encoded>" }` | none seen | earlier transcript | same |
| Read a Confluence page by id | Atlassian `getConfluencePage` (server `5b0c3829...`) | `{ cloudId:"innotas.atlassian.net", pageId:"9088237587", contentFormat:"markdown" }` | Granted scopes listed are Confluence read and search only | earlier transcript | Earlier: worked; new session unknown |
| Search Confluence | Atlassian `searchConfluenceUsingCql` | `{ cloudId:"innotas.atlassian.net", cql:"title ~ \"KITT\" AND type = page", limit:25 }` | `limit` 25 and 50 used; `totalCount` and `nodes` in the result | earlier transcript | same |
| Confluence comments | Atlassian `getConfluencePageInlineComments` / `getConfluencePageFooterComments` | `{ cloudId, pageId, contentFormat:"markdown", includeReplies:true, [resolutionStatus:"open"\|"resolved" (inline only)] }` | none seen | earlier transcript | same |
| List pull requests in a repo since a date | GitHub command `gh pr list` | `gh pr list -R <owner>/<repo> --state all --search "created:2026-10-11..2026-11-10" --limit 300 --json number,title,author,createdAt,mergedAt,state,url` | `--limit` set by caller; GitHub search syntax for dates | `/opt/homebrew/bin/gh`; earlier transcript shows this exact shape | Yes: `gh` logged in as pv-arichards (active) and drerichards |
| Read one pull request | `gh pr view` (and `gh api` for changed files) | `gh pr view 104 -R ps-p0/Planview.Framework --json number,title,author,state,mergedAt,createdAt,closedAt,body,reviews`; files: `gh api --paginate repos/ps-p0/Planview.Capabilities/pulls/64/files --jq '.[].filename'` | `--paginate` needed for long file lists | same | Yes (as above) |

---

## Not done (every file I did not read in full, and why)

- `.../0a865e72-...~g5/mcp/dist/index.js` (982,543 bytes, 27,729 lines): bundled program code. Read only the parts that define `find_skills_and_tools`, `run_tool`, `setup`, the remote-tool allowlist, the Glean address builder and the read-only flag (lines around the `REMOTE_TOOLS_ALLOWLIST`, `FIND_SKILLS_TOOL`, `RUN_TOOL_TOOL`, `SETUP_TOOL`, `runToolAnnotations`, `fetchAllowedRemoteTools`). Reason: it is a machine-built bundle; the rest is libraries. Unread parts may hold more rules (for example the "policy" and "inventory" code).
- `.in_use/*` (44 files in the `~g5` copy): read only one (`16558`); they are pid markers.
- The other five plugin copies: compared with `diff -rq` only, not read (identical apart from `.in_use`).
- `/Users/andre.richardson/.claude/plugins/plugin-directory-cache-v2.json` (2.9 MB) and `plugin-catalog-cache.json` (0.5 MB): checked only for the word "glean" (present in the first, absent from the second); not read.
- `/Users/andre.richardson/.claude.json` (178 KB): searched with a script for glean/slack/atlassian/etc. and read the `mcpServers`, `pluginUsage`, `skillUsage`, `claudeAiMcpEverConnected`, and project entries; the rest (projects, caches) not read.
- `/Users/andre.richardson/.claude/mcp-needs-auth-cache.json`: read all names; ids hidden. Fine.
- `/Users/andre.richardson/Library/Application Support/Claude/` other files (config.json, extensions-installations.json and the rest): only `claude_desktop_config.json` read; `extensions-installations.json` printed only its first 1,500 characters; `config.json` not read.
- Slack plugin (`.../cache/claude-plugins-official/slack/1.4.1/`): read `.mcp.json`, listed skills and commands, read only `skills/slack-search/SKILL.md` and descriptions of the other 8 skills; the 5 commands, `docs/`, `README.md`, `AGENTS.md`, `CHANGELOG.md`, `SECURITY.md` not read.
- Synced `engineering` plugin: read `.mcp.json`, `CONNECTORS.md`, `plugin.json`; `README.md` and the 9 skill folders not read. `design` plugin: only `.mcp.json`.
- GitHub plugin cache: only `.mcp.json` read (the Authorization value is hidden).
- Earlier session transcripts: the main transcript (65 MB) and 117 helper transcripts were scanned by script (tool names, inputs, first result of each tool); not read line by line. Tool schemas for the Slack, Atlassian and Microsoft tools could not be found there (the transcript stores only "tool_reference" names), so their call shapes in Part 4 come from observed inputs, not full parameter lists. Optional parameters not seen in use are unknown.
- Not run (to stay inside the no-network and no-Glean/Slack/Teams/Confluence/GitHub-tool rules): `ListPlugins`, `ListSkills`, `mcp__ccd_connectors__session_connectors_status`, any Glean/Slack/Atlassian/Microsoft tool call, `claude mcp list`.
- Not checked: whether the Glean desktop app (`/Applications/Glean.app`) has any command-line mode (I did not open its app archive).
- GitHub `gh` flags such as `--limit` for a search of more than 1,000 results: not checked.
