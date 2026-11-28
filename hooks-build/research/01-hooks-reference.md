# Claude Code Hooks: Build Spec (from official docs only)

**Sources (read in full, no outside knowledge used):**
- **[REF]** Hooks reference: https://code.claude.com/docs/en/hooks.md (3,853 lines, fetched 2026-09-24)
- **[GUIDE]** Hooks guide: https://code.claude.com/docs/en/hooks-guide.md (1,064 lines, fetched 2026-09-24)

**How to read the citations:** `REF L1002` means line 1002 of the reference markdown. `#anchor` is the section slug on the web page (for example https://code.claude.com/docs/en/hooks#add-context-for-claude). Quotes are kept short and verbatim. Where a passage is long, the spec paraphrases it and gives the line numbers so you can check the exact wording.

---

## 0. Mental model in one paragraph

An **event** is a moment in a session (for example "a tool is about to run"). A **matcher group** narrows which occurrences of that event you care about (for example "only Bash"). A **handler** is the thing that runs: a shell command, an HTTP POST, an MCP tool call, a one-shot LLM prompt, or a subagent. Claude Code sends the handler a JSON description of the event. The handler answers with an exit code and/or JSON, and that answer can block the action, add context for Claude, or do nothing.
- "three levels of nesting" — REF L237-241, #configuration
- "Hooks are user-defined shell commands, HTTP endpoints, MCP tool calls, LLM prompts, or subagents" — REF L13

---

## 1. Configuration shape

### 1.1 JSON skeleton
```json
{
  "hooks": {
    "<EventName>": [
      {
        "matcher": "<pattern, optional>",
        "hooks": [
          { "type": "command", "command": "...", "args": [], "timeout": 600 }
        ]
      }
    ]
  }
}
```
- The skeleton is shown in the walkthrough at REF L79-97 (#how-a-hook-resolves).
- Several events go side by side under one `hooks` object: "add `Notification` as a sibling of the existing event keys" — GUIDE L45.
- Terminology: "**hook event** for the lifecycle point, **matcher group** for the filter, and **hook handler**" — REF L246.

### 1.2 Where hooks live (scope)
| Location | Scope | Cite |
|---|---|---|
| `~/.claude/settings.json` | all your projects | REF L255 |
| `.claude/settings.json` | one project, can be committed | REF L256 |
| `.claude/settings.local.json` | one project, gitignored | REF L257 |
| Managed policy settings | whole organization | REF L258 |
| Plugin `hooks/hooks.json` | while the plugin is enabled | REF L259 |
| Skill frontmatter | "The rest of the session once the skill is invoked" | REF L260 |
| Subagent frontmatter | "While that subagent is running" | REF L261 |

- **Merging:** "Hook entries merge across settings levels rather than replacing each other" — REF L278.
- **Dedup:** "If you define the same handler in more than one settings file, it runs once. A plugin's or skill's copy of the same handler stays separate." — REF L416.
- **Parallel:** "All matching hooks run in parallel." — REF L416. Every hook runs to completion even if another one denies: "One hook returning `deny` doesn't stop sibling hooks from executing." — GUIDE L527.
- **Subagents:** hooks from settings, managed policy, and plugins "also run inside subagents". The input then carries `agent_id` and `agent_type` — REF L267.
- **Cloud sessions** don't read `~/.claude/settings.json`. They use the repo's `.claude/settings.json`, synced plugins, and server-managed settings — REF L263.
- **`allowManagedHooksOnly`** (enterprise setting): "Your user, project, local, and plugin hooks are blocked" — REF L269-276.
- **HTTP allowlists:** `allowedHttpHookUrls` and `httpHookAllowedEnvVars` — REF L280-283.
- **Hot reload:** "Direct edits to hooks in settings files are normally picked up automatically by the file watcher." — REF L738.

### 1.3 Matcher rules (`#matcher-patterns`, REF L285-331)
| Matcher value | Treated as | Cite |
|---|---|---|
| `"*"`, `""`, or omitted | match everything | REF L291 |
| Only letters, digits, `_`, `-`, spaces, `,`, `\|` | exact string, or a list split on `\|` or `,` | REF L292 |
| Contains any other character | "JavaScript regular expression, unanchored" | REF L293 |

- Regexes are unanchored: "`Edit.*` matches both `Edit` and `NotebookEdit`". Use `^Edit$` for an exact match — REF L295.
- Version notes: comma separators need v2.1.191 or later (REF L297). Hyphens in the exact-match set need v2.1.195 or later (REF L299).
- `FileChanged` and `StopFailure` use a narrower exact-match set: letters, digits, `_`, and `|` only (REF L301).
- "If you add a `matcher` field to an event without matcher support, it is silently ignored." — REF L353.
- Matchers are case-sensitive: "Matchers are case-sensitive" — GUIDE L976.
- **MCP tools** are named `mcp__<server>__<tool>`. To match a whole server you must add `.*`: "a matcher like `mcp__memory` ... matches no tool" — REF L367. Plugin-bundled servers use `mcp__plugin_<plugin-name>_<server-name>__<tool>` — REF L375.

### 1.4 Handler fields

**Common to all types** (REF L422-432, #common-fields):
| Field | Req | Meaning | Cite |
|---|---|---|---|
| `type` | yes | `"command"`, `"http"`, `"mcp_tool"`, `"prompt"`, or `"agent"` | L428 |
| `if` | no | Permission-rule filter such as `"Bash(git *)"`. "Only evaluated on tool events". "On other events, a hook with `if` set never runs." | L429 |
| `timeout` | no | Seconds. Defaults: "600 for `command`, `http`, and `mcp_tool`; 30 for `prompt`; 60 for `agent`". Lowered to 30 on UserPromptSubmit, PreModelSwitch, and PostModelSwitch, and to 10 on MessageDisplay. SessionEnd gets a 1.5 s shared budget. | L430 |
| `statusMessage` | no | "Custom spinner message displayed while the hook runs" | L431 |
| `once` | no | Removes the hook "after its first successful run". "Only honored for hooks declared in skill frontmatter" | L432 |

- `if` holds exactly one rule: "There is no `&&`, `||`, or list syntax" — REF L434.
- `if` is best effort: "use the permission system rather than a hook to enforce a hard allow or deny" — REF L450.
- The Bash `if` matching table (subcommands, `$()`, backticks, `$VAR`) is at REF L438-448.

**Command hooks** (REF L452-462):
| Field | Meaning |
|---|---|
| `command` (req) | A shell string. When `args` is set, it is the executable to spawn instead. |
| `args` | "When present, `command` is resolved as an executable and spawned directly ... with no shell involved" (L459) |
| `async` | "runs in the background without blocking" (L460) |
| `asyncRewake` | "runs in the background and wakes Claude on exit code 2" (L461) |
| `shell` | `"bash"` or `"powershell"`. "Ignored when `args` is set" (L462) |

- **Exec form vs shell form** (REF L466-505):
  - Exec form (`args` present) has no shell tokenization. Placeholders are substituted as plain strings.
  - Shell form uses `sh -c` on macOS/Linux, Git Bash on Windows, or PowerShell when Git Bash is missing (L472).
  - Advice: "Set `args` whenever the hook references a path placeholder" (L468).

**HTTP hooks** (REF L507-519):
- `url` (required).
- `headers`: values can interpolate `$VAR` / `${VAR}`, but "Only variables listed in `allowedEnvVars` are resolved" (L514).
- `allowedEnvVars`.
- The request is a POST with `Content-Type: application/json` (L517).

**MCP tool hooks** (REF L546-606):
- `server` (required). For plugin servers use `plugin:<plugin>:<server>`.
- `tool` (required).
- `input`: string values support `${path}` substitution from the hook input, for example `"${tool_input.file_path}"` (L554).
- "The server must already be connected" (L552).
- **Gotcha:** "`SessionStart` fires before the servers are available". So `mcp_tool` hooks are skipped at launch but run after `/clear` or compaction (L580-606). On `Setup` they are always skipped (L584).

**Prompt / agent hooks** (REF L608-615, L3540-3569, L3644-3648):
- `prompt` (required). "Use `$ARGUMENTS` as a placeholder for the hook input JSON" (L614). If the placeholder is missing, the input JSON is appended (L3566).
- `model`: "Defaults to a fast model" (L615). Prompt hooks use "Haiku by default" (L3536).
- `continueOnBlock` (prompt hooks only, default `false`) (L3569).
- Agent hooks: "experimental" (L414). "up to 50 turns" (L3639). No `continueOnBlock`, and no `impossible` field (L3646-3648).

### 1.5 Which events support which handler types (REF L3488-3530, #prompt-based-hooks)
| Handler types allowed | Events (from the 16 in scope) |
|---|---|
| All five (command, http, mcp_tool, prompt, agent) | PreToolUse, PostToolUse, PostToolBatch, Stop, SubagentStop, TaskCreated, TaskCompleted, UserPromptSubmit, UserPromptExpansion (also PostToolUseFailure, PermissionDenied, TeammateIdle) — L3492-3505 |
| command, http, mcp_tool only | SubagentStart, PreCompact, PostCompact, StopFailure, InstructionsLoaded, SessionEnd (and others) — L3509-3528 |
| command and mcp_tool only | **SessionStart** (and Setup). "They don't support `http`, `prompt`, or `agent` hooks." — L3530; also L1128 |
| command, http, mcp_tool, prompt (no agent) | PermissionRequest — L3507 |

---

## 2. Per-event spec (the 16 in scope)

The common input fields (§3) are always present and are not repeated below. "AC" means `hookSpecificOutput.additionalContext`.

### 2.1 SessionStart — REF L1124-1263, #sessionstart
- **Fires:** "when Claude Code starts a new session or resumes an existing session" (L1126). Keep these hooks fast (L1128).
- **Matcher:** `startup` | `resume` (`--resume`, `--continue`, `/resume`) | `clear` | `compact` | `fork` (L1132-1138). Before v2.1.214, forks reported `"resume"` (L1140).
- **Handler types:** command and mcp_tool only (L1128).
- **Timing:**
  - At launch the hooks run in the background, and "Claude's first response still waits for the hooks to finish" (L1142).
  - A `/resume` switch inside a session waits for them (L1144).
  - If you `/clear` while they are still running, "nothing they return applies" (L1144).
- **Input fields:**
  - `source`.
  - Optional `model`: "can be omitted ... so check for the field" (L1157).
  - `agent_type`, present with `--agent`.
  - `session_title`.
  - On resume or fork (v2.1.251+): `seconds_since_last_response`, `context_tokens`, `prompt_cache_likely_expired`, `estimated_cache_write_usd` (L1161-1168).
- **Example input:** L1172-1185.
- **Output:**
  - Plain-text stdout on exit 0 becomes context: "Claude Code adds stdout it treats as plain text to Claude's context" (L1189).
  - JSON fields: `additionalContext`, `initialUserMessage` (`-p` only), `sessionTitle` (startup, resume, or fork only), `watchPaths`, `reloadSkills` (L1191-1197).
  - Example: L1199-1207.
- **AC:** yes. It lands "at the start of the conversation, before the first prompt" (L1193, L1019).
- **Exit 2:** "Shows stderr to user only" (L899). It appears as a hook error notice, and "Claude doesn't see it" (L916).
- **Blocking:** none. Listed as "Context only" (L1059).
- **Env:** `CLAUDE_ENV_FILE` is available (L1226). Append `export` lines with `>>` (L1228-1240).
- **Timeout default:** 600 s (L430).

### 2.2 UserPromptSubmit — REF L1341-1401, #userpromptsubmit
- **Fires:** "when the user submits a prompt, before Claude processes it" (L1343).
- **Matcher:** none. It always fires (L327).
- **Timeout:** "default timeout of 30 seconds for `command`, `http`, and `mcp_tool`" (L1347). On timeout the output, "including any `additionalContext`, is discarded", but the prompt still goes through (L1349).
- **Input:** `prompt`. Pasted text arrives expanded, possibly wrapped in `<pasted_content id="…">` lines (L1355). Example: L1357-1366.
- **Output:**
  - Plain stdout, or AC. Each "injected as a system reminder that starts with the hook's name" (L1377).
  - "Neither channel produces a visible transcript entry" (L1377).
  - Fields: `decision: "block"`, `reason` ("Shown to the user ... Not added to context"), `additionalContext`, `sessionTitle`, `suppressOriginalPrompt` (L1381-1387).
  - Example: L1391-1401.
- **Placement matters:** "if you place it at the top level of the JSON, Claude Code silently ignores it" (GUIDE L647).
- **The hook cannot rewrite the prompt.** "can't replace the prompt; it only injects `additionalContext`" (REF L1067).
- **Exit 2:** "Blocks prompt processing and erases the prompt" (L884). The stderr goes to the user, not to context (L1389).
- **Prompt/agent `ok:false`:** the turn ends with a warning line (L3594).

### 2.3 UserPromptExpansion — REF L1403-1451, #userpromptexpansion
- **Fires:** "when a user-typed command expands into a prompt before reaching Claude" (L1405). Typing `/skillname` directly skips PreToolUse, so this event covers that path (L1407).
- **Matcher:** `command_name`. Leave it empty to match all commands (L1409).
- **Input:** `expansion_type` (`slash_command` or `mcp_prompt`), `command_name`, `command_args`, `command_source`, `prompt` (L1413). Example: L1415-1428.
- **Output:** `decision: "block"`, `reason` (shown to the user), `additionalContext` (added "alongside the expanded prompt") (L1434-1438).
  - Plain stdout on exit 0 is also added as context (L810).
- **Exit 2:** "Blocks the expansion" (L885). Stderr goes to the user (L1440).
- **Timeout:** 600 s default (L430 names no reduction for this event).

### 2.4 PreToolUse — REF L1585-1889, #pretooluse
- **Fires:** "after Claude creates tool parameters and before processing the tool call" (L1587).
  - It does not fire for `@`-referenced files (L1592) or for `EndConversation` (L1594).
- **Matcher:** tool name: `Bash`, `PowerShell`, `Edit`, `Write`, `Read`, `Glob`, `Grep`, `Agent`, `Workflow`, `WebFetch`, `WebSearch`, `AskUserQuestion`, `ExitPlanMode`, MCP names (L1587).
  - On Windows, match `Bash|PowerShell` (L1677-1681).
- **Input:** `tool_name`, `tool_input`, `tool_use_id`. MCP tools also get `mcp_server` {`name`, `source`} (v2.1.274+) (L1603-1605).
  - File tool paths "always absolute", with native separators (backslashes on Windows) (L1607-1612).
  - `tool_input` schemas per tool: L1632-1806.
- **Output** (inside `hookSpecificOutput`, L1812-1817):
  - `permissionDecision`: `allow` | `deny` | `ask` | `defer`.
  - `permissionDecisionReason`: for deny it is shown to Claude. For allow or ask it is shown to the user only.
  - `updatedInput`: "Replaces the entire input object".
  - `additionalContext`.
  - Example: L1827-1839.
- **Precedence:** "`deny` > `defer` > `ask` > `allow`" (L1819).
- **Allow limits:** `allow` does not override deny or ask rules (L1814). "Hooks can tighten restrictions but not loosen them" (GUIDE L969).
- **Deny is strong:** a deny works even in bypassPermissions mode (GUIDE L967).
- **`defer`:** `-p` only, and only with a single tool call in the turn (L1853, L1881).
- **Old fields:** top-level `decision`/`reason` are deprecated for this event (L1848).
- **AC:** yes. It lands "next to the tool result" (L1021). Ignored on `defer` (L1817).
- **Exit 2:** "Blocks the tool call". Stderr becomes the denial reason Claude sees (L882, L1821).
- **Timeout:** a timed-out command, http, or mcp_tool hook "doesn't block the tool call" (L873).

### 2.5 PostToolUse — REF L1991-2096, #posttooluse
- **Fires:** "immediately after a tool completes successfully" (L1993).
- **Matcher:** tool name (L1995).
- **Input:** `tool_input`, `tool_response` (the tool's structured output), `tool_use_id`, optional `duration_ms`, and `mcp_server` for MCP tools (L2004-2029).
  - Agent tool responses carry subagent telemetry (L1765-1783). Bash may carry `tool_response.bashEditDiff` (L1645).
- **Output:**
  - `decision: "block"` + `reason`. This "adds the `reason` next to the tool result"; Claude still sees the original output.
  - `additionalContext`, `classifierContext`, `updatedToolOutput`, `updatedMCPToolOutput` (L2035-2042).
  - Example: L2046-2059.
- **AC:** yes, next to the tool result (L1021, L2039).
- **Exit 2:** "Shows stderr to Claude; the tool already ran" (L893). This is how to warn Claude about something: exit-0 stderr is never shown (L822).
- **Prompt hook `ok:false`:** by default ends the turn. `continueOnBlock: true` feeds the reason back instead (L3593).
- **Coverage gap:** an `Edit|Write` matcher misses edits made through Bash (L2000). For every-file coverage, see GUIDE L684.

### 2.6 PostToolBatch — REF L2160-2215, #posttoolbatch
- **Fires:** "once after every tool call in a batch has resolved, before Claude Code sends the next request to the model" (L2162).
- **Matcher:** none (L2162).
- **Input:** `tool_calls[]`, each with `tool_name`, `tool_input`, `tool_use_id`, `tool_response` (L2166-2190).
  - `tool_response` here is the serialized text the model sees, not PostToolUse's structured object (L2192-2196).
- **Output:** AC is "injected once before the next model call" (L2204). Example: L2206-2213.
- **Blocking:** `decision: "block"` or `continue: false` "stops the agentic loop before the next model call" (L2215).
- **Exit 2:** "Stops the agentic loop before the next model call" (L895).
- **Best use:** context that depends on the whole set of tools that ran, instead of per-tool PostToolUse (L2162).

### 2.7 SubagentStart — REF L2359-2395, #subagentstart
- **Fires:** when Claude spawns a subagent with the Agent tool, resumes a subagent, or an in-process teammate handles a new message (L2361).
- **Matcher:** agent type, for example `general-purpose`, `Explore`, `Plan`, the frontmatter `name`. Plugin agents need `^my-plugin:reviewer$` (L2361-2363).
- **Input:** `agent_id`, `agent_type` (L2367-2378).
- **Output:** AC only. "String added to the subagent's context at the start of its conversation" (L2384). Example: L2386-2393.
  - On a re-run, AC is re-injected only if the earlier copy is gone, for example after auto-compaction (L2395).
- **Blocking:** "can't block subagent creation" (L2380).
- **Exit 2:** "Shows stderr to user only", in the subagent's own transcript (L898, L916).
- **Handler types:** command, http, mcp_tool (L3526).

### 2.8 SubagentStop — REF L2397-2430, #subagentstop
- **Fires:** "when a Claude Code subagent has finished responding" (L2399). It also fires for internal agents (prompt suggestions, `/btw`), which have an empty or session `agent_type` (L2405-2407).
- **Matcher:** agent type. A named matcher "doesn't match an empty `agent_type`" (L2407).
- **Input:** `stop_hook_active`, `agent_id`, `agent_type`, `agent_transcript_path` (nested `subagents/` folder), `last_assistant_message`, `background_tasks`, `session_crons` (L2403-2428).
  - Handback caveat: with the `SubagentHandback` tool, `last_assistant_message` "is not the delivered report" (L2409).
- **Output:** same as Stop. `decision:"block"` + `reason` "delivers `reason` to the subagent as its next instruction". AC works as non-error feedback (L2430).
- **Parent context:** to inject context into the parent session, use PostToolUse on `Agent` (L2430).
- **Exit 2:** "Prevents the subagent from stopping" (L887).

### 2.9 TaskCreated — REF L2432-2484, #taskcreated
- **Fires:** "when a task is being created via the `TaskCreate` tool". It doesn't fire in sessions without Task tools (L2434).
- **Matcher:** none (L2436).
- **Input:** `task_id`, `task_subject`, optional `task_description`, `teammate_name`, `team_name` (deprecated) (L2440-2462).
- **Output:** exit 2 or `{"decision":"block","reason":...}`. "Claude Code deletes the task and returns your message to Claude as the tool's error" (L2466-2469).
  - `continue: false` is ignored (L2466).
- **AC:** not documented for this event.
- **Example script:** a ticket-prefix check at L2473-2484.

### 2.10 TaskCompleted — REF L2486-2540, #taskcompleted
- **Fires:** when an agent marks a task complete through TaskUpdate, or when a teammate finishes its turn with in-progress tasks (L2488).
- **Matcher:** none (L2490).
- **Input:** same fields as TaskCreated (L2494-2517).
- **Exit 2:** "the task is not marked as completed and the stderr message is fed back to the model" (L2523).
- **`continue:false`:** stops a teammate, but it is ignored when TaskUpdate triggered the event (L2524).
- **AC:** not documented.
- **Example:** blocks completion if `npm test` fails (L2528-2540). This is a documented "verify before done" pattern.

### 2.11 PreCompact — REF L3058-3088, #precompact
- **Fires:** "before Claude Code is about to run a compact operation" (L3060).
- **Matcher:** `manual` (`/compact`) | `auto` (L3064-3067).
- **Input:** `trigger`, `custom_instructions` (null for auto, or when nothing was passed) (L3077-3088).
- **Blocking:** exit 2 or `decision:"block"` (L3069).
  - Blocking an auto compaction that is recovering from a context-limit error makes "the current request fails" (L3071).
- **Discarded fields:** "Claude Code discards a PreCompact hook's `systemMessage` and `continue` fields" (L3073).
- **AC:** not documented.

### 2.12 PostCompact — REF L3090-3116, #postcompact
- **Fires:** "after Claude Code completes a compact operation" (L3092).
- **Matcher:** `manual` | `auto` (L3096-3099).
- **Input:** `trigger`, `compact_summary` (L3103-3114).
- **Output:** "no decision control". `systemMessage` and `continue` are discarded (L3092, L3116). AC is not documented.
- **To put context back after compaction,** the guide uses **SessionStart with matcher `compact`**, not PostCompact (GUIDE L313-337).
- **Exit 2:** "Shows stderr to user only" (L906).

### 2.13 Stop — REF L2542-2642, #stop
- **Fires:** "when the main Claude Code agent has finished responding". "Does not run if the stoppage occurred due to a user interrupt". API errors fire StopFailure instead (L2544-2546).
  - It fires every time Claude finishes a response, "not only at task completion" (GUIDE L962).
- **Matcher:** none (L327).
- **Input:** `stop_hook_active`, `last_assistant_message`, `background_tasks[]`, `session_crons[]` (L2554-2612). Field tables: L2562-2581.
- **Output** (L2618-2622):
  - `decision:"block"` + `reason` ("Required when `decision` is `"block"`").
  - Or AC. AC is non-error feedback that continues the conversation and is labeled `Stop hook feedback` (L2633).
  - Examples: L2626-2642.
- **AC:** yes. It lands "at the end of the turn. The conversation continues" (L1022).
- **Exit 2:** "Prevents Claude from stopping". Stderr becomes the reason (L886, L2624).
- **Loop protection:** see §6.
- **Built-in shortcut:** `/goal` is "a built-in shortcut for a session-scoped prompt-based Stop hook" (L2549).
- **Prompt hook `ok:false`:** the reason is fed back unless `impossible: true`, in which case the turn ends (L3591).

### 2.14 StopFailure — REF L2644-2670, #stopfailure
- **Fires:** "instead of Stop when the turn ends due to an API error" (L2646).
- **Matcher:** `error`, one of `rate_limit`, `overloaded`, `authentication_failed`, `oauth_org_not_allowed`, `account_on_hold`, `billing_error`, `invalid_request`, `model_not_found`, `server_error`, `max_output_tokens`, `cloud_credential_error`, `unknown` (L322, L2654). Uses the narrow exact-match set (L301).
- **Input:** `error`, `error_details`, `last_assistant_message` (the API error string here) (L2650-2668).
- **Output:** "ignores the hook's output and exit code, apart from `terminalSequence`" (L2646). No AC.

### 2.15 InstructionsLoaded — REF L1304-1339, #instructionsloaded
- **Fires:** "when a `CLAUDE.md` or `.claude/rules/*.md` file is loaded into context", both at start and on lazy loads. "It runs asynchronously for observability purposes." (L1306)
  - It does not fire for direct `AGENTS.md` reads (L1308).
- **Matcher:** `load_reason`: `session_start` | `nested_traversal` | `path_glob_match` | `include` | `compact` (L1310, L323).
- **Input:** `file_path`, `memory_type` (User/Project/Local/Managed), `load_reason`, `globs`, `trigger_file_path`, `parent_file_path` (L1316-1335).
- **Output:** "Claude Code discards their JSON output fields" (L1339). "Exit code is ignored" (L913). No AC.

### 2.16 SessionEnd — REF L3326-3369, #sessionend
- **Fires:** "when a Claude Code session ends" (L3328).
- **Matcher / `reason`:** `clear` | `resume` | `logout` | `prompt_input_exit` | `other`. `bypass_permissions_disabled` was removed in v2.1.234 (L3333-3340).
- **Input:** `reason` (L3344-3354).
- **Output:** "discards their JSON output fields" (L3356).
- **Exit 2:** "Shows stderr to user only" (L901).
- **Timeout:** "default timeout of 1.5 seconds" (L3358).
  - The budget rises to the highest per-hook `timeout`, up to 60 s. Plugin timeouts don't count toward this (L3360).
  - Alternatively set `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS` (L3361-3367).

### 2.17 Summary matrix
| Event | Matcher field | Can block? (exit 2) | AC honored | Plain stdout → context | Default cmd timeout |
|---|---|---|---|---|---|
| SessionStart | source | No | Yes (conv start) | **Yes** | 600 |
| UserPromptSubmit | — | Yes (erases prompt) | Yes (with prompt) | **Yes** | **30** |
| UserPromptExpansion | command_name | Yes | Yes | **Yes** | 600 |
| PreToolUse | tool_name | Yes | Yes (next to result) | No | 600 |
| PostToolUse | tool_name | No (stderr→Claude) | Yes | No | 600 |
| PostToolBatch | — | Yes (stops loop) | Yes (once) | No | 600 |
| SubagentStart | agent_type | No | Yes (subagent start) | No | 600 |
| SubagentStop | agent_type | Yes | Yes (feedback) | No | 600 |
| TaskCreated | — | Yes (rollback) | undocumented | No | 600 |
| TaskCompleted | — | Yes | undocumented | No | 600 |
| PreCompact | trigger | Yes | undocumented | No | 600 |
| PostCompact | trigger | No | undocumented | No | 600 |
| Stop | — | Yes (continues) | Yes (feedback) | No | 600 |
| StopFailure | error | No (all ignored) | No | No | 600 |
| InstructionsLoaded | load_reason | No (ignored) | No | No | 600 |
| SessionEnd | reason | No | No | No | **1.5 budget** |

Sources:
- "Can block": REF L880-914.
- AC column: REF L1017-1023 plus the per-event sections.
- Plain-stdout column: REF L810.
- Timeouts: REF L430.

---

## 3. Common input fields — REF L748-798, #common-input-fields
| Field | Notes |
|---|---|
| `session_id` | "Current session identifier" |
| `prompt_id` | UUID of the current prompt. "Absent until the first user input". v2.1.196+ |
| `transcript_path` | "Path to conversation JSON". It is "written asynchronously and may lag". Use `last_assistant_message` on Stop and SubagentStop instead (L756) |
| `cwd` | Working directory when the hook fires. It follows `cd` and worktrees, while `CLAUDE_PROJECT_DIR` does not (L629) |
| `scratchpad_dir` | v2.1.257+. May be absent |
| `permission_mode` | `default`/`plan`/`acceptEdits`/`auto`/`dontAsk`/`bypassPermissions`. "Not all events receive this field" (L759) |
| `effort` | `{level}`. Present on tool-context events such as PreToolUse, PostToolUse, Stop, SubagentStop. Also `$CLAUDE_EFFORT` (L760) |
| `hook_event_name` | Name of the event |
| `agent_id`, `agent_type` | Inside a subagent or with `--agent` (L763-768) |

- Only SessionStart can get `model`. "There is no `$CLAUDE_MODEL` environment variable." (L770-772)
- Example stdin: L778-796.

**Transcript format:**
- The docs give only the path. The example ends in `.jsonl` (L782), and subagent transcripts sit under `subagents/agent-<id>.jsonl` (L2423).
- **The docs do not describe the line schema.** For the last assistant message, the docs say to use `last_assistant_message`: "use this field rather than reading `transcript_path`" (L2556).

---

## 4. Exit codes and the JSON protocol — REF L800-1000

### 4.1 Exit codes
- **Exit 0** = success, "the intended exit code when you print JSON" (L808).
  - Stdout goes to the debug log, except on UserPromptSubmit, UserPromptExpansion, SessionStart, and PostModelSwitch, where plain stdout becomes context (L810).
  - Exit-0 stderr goes "to the debug log only ... Claude never sees it" (L822).
- **Exit 2** = blocking error on events that can block. It blocks "whether or not you print JSON", and even an `"allow"` can't override it (L826).
  - The block message is the JSON reason if there is one, otherwise stderr (L828).
  - Invalid JSON with exit 2 still blocks (v2.1.214+) (L830).
- **Exit 1 / other codes:** "Without valid JSON on stdout, Claude Code treats exit code 1 as a non-blocking error and proceeds" (L864). **Use exit 2 for policy.**
  - With valid JSON, any exit code other than 2 lets the JSON decide (L852-853).
  - Plain or empty stdout on these codes gives a `<hook name> hook error` notice followed by the first line of stderr (L857).

### 4.2 Is JSON read only on exit 0?
**No.** "Claude Code reads JSON output fields from stdout on every exit code, not just 0" (L802). The recommendation is still to pick one approach per hook (L935-937).

### 4.3 How stdout is parsed (L812-820)
- It must start with `{` and end with `}` (ignoring surrounding whitespace) to be parsed as JSON. Otherwise it is plain text.
- Several JSON lines where one line sets a field counts as a parse failure.
- If the output looks like JSON but fails to parse, it is a non-blocking error, and on context events the text is **not** added (v2.1.248+) (L820).
- "Your hook's stdout must contain only the JSON object." (L939)

### 4.4 Universal fields (L953-959)
| Field | Default | Behavior |
|---|---|---|
| `continue` | true | `false` means "Claude stops processing entirely". Takes precedence over decision fields |
| `stopReason` | — | Shown to the user when `continue:false`. It stays in the conversation, so Claude sees it later |
| `suppressOutput` | false | "Has no effect: Claude Code accepts the field but doesn't act on it" |
| `systemMessage` | — | "Warning message shown to the user". Several events discard it (see each section) |
| `terminalSequence` | — | Allowlisted OSC 0/1/2/9/99/777 and BEL, used for notifications (L969-1000) |

- Other placements: top-level `decision`/`reason` for some events, and `hookSpecificOutput` (which requires `hookEventName`) for others (L950-951).
- Misplaced fields are silently ignored. Look for `Hook JSON output had unrecognized keys` in the debug log (GUIDE L1045).

### 4.5 Output cap (L941-945)
- `additionalContext`, `systemMessage`, `initialUserMessage`, and plain stdout are "capped at 10,000 characters", each measured separately.
- Output over the cap is saved to a file, and Claude gets the path plus a 2,000-character preview. "this cap has no setting or environment variable to raise it."
- "Claude Code doesn't ask Claude to read the file, so keep anything Claude must always see within the cap."

### 4.6 HTTP response mapping (L918-929)
- 2xx with an empty body is success.
- 2xx with a JSON object is parsed like command output.
- Plain text, non-2xx, and connection failures are non-blocking errors.
- "HTTP hooks can't signal a blocking error through status codes alone."

---

## 5. additionalContext — REF L1002-1039, #add-context-for-claude

**How it is delivered:**
- "Claude Code wraps the string in a system reminder and inserts it into the conversation at the point where the hook fired" (L1004).
- Claude reads it on the next model request. It "doesn't appear as a chat message" (L1004).
- It must go inside `hookSpecificOutput` with `hookEventName` (L1006-1015).
- Where it lands for each event: L1017-1023 (see §2.17).
- When several hooks return AC, "Claude receives all of the values" (L1025).

**Cap:** 10,000 characters. Over the cap it goes to a file with a 2,000-character preview (L1027, L941-945).

**What to put in it** (L1029-1035):
- **Environment state:** "the current branch, deployment target, or active feature flags".
- **Conditional project rules:** for example "which test command applies to the file just edited".
- **External data:** open issues, CI results, fetched content.
- For static instructions, "prefer CLAUDE.md" (L1035).

**How to phrase it (prompt-injection warning, REF L1037).** The full passage is at L1037. In short:
- "Write the text as factual statements rather than imperative system instructions."
- Good examples from the docs: "The deployment target is production" and "This repo uses `bun test`".
- The risk: text framed as out-of-band system commands "can trigger Claude's prompt-injection defenses". Claude then surfaces the text to the user instead of using it as context.

**Resume and compaction** (L1039):
- "Claude Code saves the injected text in the session transcript."
- On `--continue`/`--resume`, AC from mid-session events such as PostToolUse and UserPromptSubmit is replayed, not re-run, "so values like timestamps or commit SHAs become stale".
- SessionStart hooks run again on resume (`source` `"resume"` or `"fork"`), so they can refresh their context.
- After compaction, SessionStart fires again with `compact` (L1137), which is the documented way to re-inject context (GUIDE L313-337).
- For SubagentStart AC after compaction, see L2395.

**Guide note:** AC "is injected as a system reminder that Claude reads as plain text" (GUIDE L952).

---

## 6. Loop protection (Stop / SubagentStop)
- `stop_hook_active` is `true` "when Claude Code is already continuing as a result of a stop hook" — REF L2554.
- **Cap:** "Claude Code overrides the hook and ends the turn after 8 consecutive blocks." — REF L2554.
  - The guide words it as "after it blocks eight times in a row without progress" — GUIDE L1007.
- AC continuations go "through the same loop protections as `decision: "block"`" (REF L2633). So AC counts toward the cap.
- **Recommended pattern:** exit 0 early when `stop_hook_active` is true (GUIDE L1009-1016):
  ```bash
  INPUT=$(cat)
  if [ "$(echo "$INPUT" | jq -r '.stop_hook_active')" = "true" ]; then exit 0; fi
  ```
- **Raise the cap:** "raise the cap with `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`" — GUIDE L1018.
- **Prompt hooks:** `impossible: true` lets the stop go through when the condition can never be met — REF L3587, L3591.
- **Other loop guards:** FileChanged needs an idempotent guard, or "A looser guard loops forever" — REF L2900.

---

## 7. Environment variables available to hooks
| Variable | Where / meaning | Cite |
|---|---|---|
| `CLAUDE_PROJECT_DIR` | Project root where the session started. It does not follow worktrees or `cd` | REF L621, L626-629, L497 |
| `CLAUDE_PLUGIN_ROOT` | Plugin install dir | REF L622, L497 |
| `CLAUDE_PLUGIN_DATA` | Plugin persistent data dir | REF L623, L497 |
| `CLAUDE_PLUGIN_OPTION_<KEY>` | Plugin user_config values, for shell-form hooks | REF L501 |
| `CLAUDE_ENV_FILE` | **SessionStart, Setup, CwdChanged, FileChanged only**. "Other hook types don't have access" | REF L1262 |
| `CLAUDE_EFFORT` | Effort level | REF L760 |
| `CLAUDE_CODE_REMOTE` | `"true"` in remote web environments | REF L420 |
| `CLAUDE_CODE_BRIDGE_SESSION_ID` | Remote Control session ID (v2.1.199+) | REF L420 |
| `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS` | SessionEnd budget | REF L3361 |
| `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` | Stop block cap | GUIDE L1018 |
| `CLAUDE_CODE_DEBUG_LOG_LEVEL=verbose` | More matcher logging | REF L3851 |
| `CLAUDE_CODE_DISABLE_PERMISSION_PROMPT_NOTIFY_HOOKS` | Turns off permission_prompt in SDK hosts | REF L2308 |
| `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1` | Strips variables from the hook environment | REF L774 |
| *(none)* `CLAUDE_MODEL` | "There is no `$CLAUDE_MODEL` environment variable." | REF L772 |

- **Inheritance:** a hook "inherits the parent environment", minus the `OTEL_*` exporter variables (REF L774).
- **No TTY:** hooks can't open `/dev/tty` (REF L744).
- **Env-file behavior:** Claude Code runs `CLAUDE_ENV_FILE` "as a script preamble before each Bash command" (GUIDE L371).
  - CwdChanged and FileChanged variables are cleared at the next CwdChanged (REF L2794, L2914).

---

## 8. Plugin hooks
- **File:** plugin `hooks/hooks.json` (REF L259). Format: optional top-level `description` plus the same `hooks` object (REF L659-682).
- **Merging:** "When a plugin is enabled, its hooks merge with your user and project hooks." (REF L659)
- **Paths:** reference scripts with `${CLAUDE_PLUGIN_ROOT}`. Prefer exec form (`args`) so paths need no quoting (REF L478-497, L632).
- **Plugin options:**
  - `${user_config.*}` is substituted in **exec form only**. A shell-form hook that uses it "fails with an error" (REF L499-501).
  - For shell form, use `$CLAUDE_PLUGIN_OPTION_<KEY>`.
- **Dedup:** the plugin's copy of a handler "stays separate" from a settings copy (REF L416).
- **`/hooks` label:** `Plugin Hooks` (REF L725). For an `"ask"`, the prompt label is `[plugin:<name>]` (REF L1823).
- **Plugin MCP servers** use scoped names in matchers (`mcp__plugin_<p>_<s>__.*`) and in `mcp_tool.server` (`plugin:<p>:<s>`) (REF L375, L552).
- **Plugin SessionEnd timeouts** don't raise the budget (REF L3360).
- **Dependencies:** Setup doesn't fire on every launch, so check and install dependencies on first use (REF L1282).
- **More detail:** the plugins reference (`/docs/en/plugins-reference#hooks`) is linked from REF L684 but was not in scope for this read.

---

## 9. Skill and agent frontmatter hooks; `once`
- The format is YAML frontmatter `hooks:`, the same shape as settings (REF L690, example L697-708).
- **Skill hooks:** registered "when you or Claude invoke the skill and keeps running them for the rest of the session" (REF L693).
- **`once: true`:** removes the hook after its first *successful* run. "A run that fails, blocks with exit code 2, or times out leaves the hook in place" (REF L432).
  - "Only honored for hooks declared in skill frontmatter; ignored in settings files and agent frontmatter" (REF L432).
- **Subagent hooks:** run only while that subagent runs. "Claude Code converts a `Stop` hook here to `SubagentStop`" (REF L692).
- **Trust:**
  - Project skill frontmatter hooks follow the settings trust rule, and they register even in untrusted `-p` runs (REF L712).
  - Project subagent frontmatter hooks need workspace trust, and "A `-p` session doesn't count" (REF L714).
- **`"ask"` label:** `[skill]` for skill hooks, `[settings]` for agent frontmatter (REF L1823).

---

## 10. Debugging
- **Debug log:** `claude --debug-file <path>`, or `claude --debug`, which writes to `~/.claude/debug/<session-id>.txt`. "The `--debug` flag doesn't print to the terminal." (REF L3842)
  - `/debug` turns logging on mid-session (GUIDE L1058).
  - Sample log lines: REF L3846-3849.
- **Verbose matching:** `CLAUDE_CODE_DEBUG_LOG_LEVEL=verbose` (REF L3851).
- **`/hooks` menu:** "read-only browser". It shows counts, matchers, type, and source (User, Project, Local, Plugin, or Session Hooks) (REF L716-728, GUIDE L69-70).
- **Transcript view:** `Ctrl+O`. A successful run shows nothing. You see a block's feedback, or a `<hook name> hook error` notice for non-blocking errors (GUIDE L1049-1054).
  - Async completion notices appear only in verbose mode (REF L3714).
- **Manual test:** `echo '{"tool_name":"Bash",...}' | ./my-hook.sh; echo $?` (GUIDE L983-987).

**Failure modes the docs list:**
1. **Silent policy disable because of a wrong path:** "a mistyped path in `settings.json` leaves the gate silently disabled" (REF L861). The shell exits 127, which is non-blocking.
2. **Exit 1 used for policy:** it is non-blocking, so the action proceeds (REF L864).
3. **Shell profile echo breaks the JSON:** output like `Shell ready on arm64` printed before `{` means the output "no longer starts with `{`". "On exit 0 nothing is reported in the transcript" (GUIDE L1024-1043). Fix: wrap echoes in `if [[ $- == *i* ]]`.
4. **Field at the wrong level** (for example top-level `permissionDecision` or `additionalContext`): ignored with no error (GUIDE L1025, L1045; L647).
5. **Invalid JSON built by string concatenation:** "build the payload with a JSON encoder such as `jq`" (GUIDE L992).
6. **Script not executable, or command not found:** use `chmod +x`, absolute paths or `${CLAUDE_PROJECT_DIR}`, or `"args": []` (GUIDE L988, L993).
7. **Case-sensitive matchers, or the wrong event** (GUIDE L975-977).
8. **Settings JSON invalid** (trailing commas or comments), or the file watcher missed the change, in which case restart (GUIDE L999-1001).
9. **Matcher on an event with no matcher support:** silently ignored (REF L353). **`if` on a non-tool event:** the hook never runs (REF L429, GUIDE L821).
10. **`mcp_tool` on SessionStart at launch:** skipped (REF L582).
11. **Timeouts:** a UserPromptSubmit timeout drops the AC (REF L1349). A PreToolUse timeout does not block (REF L873).
12. **Windows path separators:** a comparison with forward slashes like `/src/` never matches (REF L1611).
13. **Bare `$CLAUDE_PROJECT_DIR` in PowerShell** resolves to `$null` (REF L3828).
14. **Several hooks setting `updatedInput`:** the last to finish wins, and the order is non-deterministic (GUIDE L963).

---

## 11. Security considerations — REF L3774-3799, #security-considerations
- "Command hooks execute shell commands with your full user permissions." (L3779)
- **Workspace trust:**
  - Interactive sessions hold back settings-file hooks (even the user's own) until the trust dialog is accepted.
  - "**`-p` or SDK session**: Claude Code never shows the dialog and treats the folder as trusted" (L3784-3787).
  - Before running `-p` on a repo you didn't write, review `.claude/`, use `--bare`, or pass `--settings '{"disableAllHooks": true}'` (L3789).
- **Best practices** (L3795-3799):
  - validate and sanitize inputs
  - always quote shell variables
  - block `..` path traversal
  - use absolute paths
  - skip `.env`, `.git/`, and keys
- **Related cautions:**
  - `if` is best effort, so don't use it for hard enforcement (L450).
  - `updatedToolOutput` only changes what Claude sees (L2062).
  - Don't copy untrusted text into `classifierContext` (L2095).
  - Keep PermissionRequest matchers narrow (GUIDE L476).
- **Disable switches:**
  - `disableAllHooks`: settings precedence applies, and managed hooks survive unless it is set at the managed level (REF L734-736).
  - "There is no way to disable an individual hook while keeping it in the configuration." (L734)

---

## 12. Documented examples relevant to our build

**A. Reminders at session start**
- `SessionStart` JSON with AC and `sessionTitle`: REF L1199-1207.
- Plain `echo` to stdout also works: REF L1209.
- **After compaction:** `SessionStart` matcher `compact` with `echo 'Reminder: use Bun, not npm...'` — GUIDE L313-337.
- Persisting env vars: REF L1230-1259, GUIDE L371-398.
- Re-syncing skills with `reloadSkills`: REF L1213-1222.

**B. Reminders on every prompt**
- `UserPromptSubmit` AC example: "Current branch: release-42. Deploy freeze until Friday." — GUIDE L649-656. It must be nested in `hookSpecificOutput`.
- Full shape including block: REF L1391-1401.
- Per-skill checklist injection with `UserPromptExpansion` AC: REF L1405, L1442-1451.

**C. Context after tool use**
- PostToolUse AC ("This file is generated. Edit src/schema.ts ...") — REF L1008-1015.
- PostToolBatch AC ("Run pytest before marking the task complete.") — REF L2206-2213.
- Async test run reporting back through AC after Write/Edit — REF L3716-3765.
- Formatting after edits — GUIDE L211-237. Protected-file block — GUIDE L245-311.

**D. Verifying completion at Stop**
- Prompt Stop hook: REF L3544-3561, GUIDE L856-873.
- Multi-condition prompt Stop hook: REF L3603-3623.
- Agent Stop hook that runs the tests (`timeout: 120`): REF L3650-3668, GUIDE L887-905.
- Stop AC feedback "Please run the test suite before finishing": REF L2635-2642.
- TaskCompleted blocking on `npm test`: REF L2526-2540.
- Loop guard: GUIDE L1009-1016.
- Every-file coverage by scanning the working tree once per turn in a Stop hook: GUIDE L684.
- `/goal` as a built-in alternative: REF L2549.

---

## 13. Ambiguous or undocumented (flag before building)

1. **Transcript JSONL schema:** not documented in either page. Only the path and the `.jsonl` extension are given (REF L756, L782). Rely on `last_assistant_message`, not transcript parsing.
2. **Wording of the 8-block cap:** REF says "8 consecutive blocks" (L2554). GUIDE says "eight times in a row without progress" (L1007). What counts as "progress" is undefined. The default and effect of `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` are only linked to the env-vars page.
3. **AC on TaskCreated, TaskCompleted, PreCompact, PostCompact:** not listed in the delivery list (REF L1017-1023) or in those events' output sections. Treat it as unsupported.
4. **UserPromptSubmit field placement:** the decision-control table lists `additionalContext` and `sessionTitle` next to top-level `decision` (REF L1381-1387). The example and the guide put them inside `hookSpecificOutput`, and the guide says top-level AC "silently ignores" (GUIDE L647). Use `hookSpecificOutput`.
5. **Whether `systemMessage` reaches Claude on SessionStart and UserPromptSubmit** is not stated per event. It is described as "shown to the user" (L958), and the stated exceptions are async hooks (to Claude, L3710) and DirectoryAdded (to Claude, L2868).
6. **The exact wrapper text** of the system reminder for AC and stdout is not documented. We only know it "starts with the hook's name" (L1377).
7. **Skill-frontmatter `Stop` hooks:** the docs say subagent frontmatter converts `Stop` to `SubagentStop` (L692). They don't say what a skill-frontmatter `Stop` does. The natural reading is that it stays a main-session Stop, but that is unconfirmed.
8. **Can skill frontmatter use `${CLAUDE_PLUGIN_ROOT}` when the skill ships in a plugin?** The PowerShell section implies placeholders are rewritten in skill hooks (L3824). Otherwise it is not explicit.
9. **"Session Hooks"** as a `/hooks` source ("registered in memory", L726): the page doesn't say how to create them, apart from `/goal`.
10. **Timeout for InstructionsLoaded and other async-by-nature events:** it is said to run "asynchronously" (L1306). No special timeout is given, so assume the 600 s default.
11. **Concurrency of SessionStart hooks vs skill discovery:** covered only by `reloadSkills` (L1211).
12. **`statusMessage` visibility** for hooks that run in the background (SessionStart at launch, async hooks) is not specified.
13. **Behavior when AC is combined with `decision:"block"` on Stop:** not specified.
14. **Guide vs reference matcher table:** the guide lists `CwdChanged` under "no matcher support" (GUIDE L708), and the reference lists it separately with the same meaning (L319). They are consistent. The guide's SubagentStart row omits the plugin-scoped name note (GUIDE L696 vs REF L314).
