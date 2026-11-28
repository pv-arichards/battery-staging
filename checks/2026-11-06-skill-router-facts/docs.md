# Doc facts for the skill-router plan (read-only check, 2026-11-06)

D = /Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source/
S = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/sources/
Line numbers are from `cat -n` of the saved files. `cmp` shows S/hooks.md is byte-identical to D/hooks.md.
Nothing here comes from live docs. Everything is from the saved copies.

## 1. When were the docs fetched?
- D/README.md:3: "hooks.md and hooks-guide.md at 2026-11-02T06:56:06Z; best-practices through plugins-mods-reference at 2026-11-02T07:01:26Z; tools-reference, sub-agents and permission-modes at 2026-11-02T07:17:27Z".
- D/README.md:20: "`2026-09-24/` holds the earlier copies (saved 2026-09-24, no record of their source). They are out of date". The folder holds only hooks.md and hooks-guide.md.
- D/README.md:24: "Refetch before relying on any detail: the docs change."
- S/ has no date line. File mtimes: hooks.md and skills.md Nov 3 04:00. The fetch date is NOT IN DOCS (grepped S/skills.md head and README-style lines). S/hooks.md is identical to D/hooks.md, so it carries the 2026-11-02 fetch.
- D/skills.md does not exist. Skills facts come from S/skills.md.

## 2. UserPromptSubmit
- Input: common fields (D/hooks.md:726-739: session_id, prompt_id, transcript_path, cwd, permission_mode, hook_event_name, ...) plus `prompt`, plus `session_title` when set. hooks.md:1494-1496, example 1498-1507.
- Output, exit 0: plain stdout, or JSON `additionalContext`, added as context (hooks.md:1515-1518). Neither makes a visible transcript entry; each is injected as a system reminder starting with the hook name (1520).
- JSON fields (1524-1530): `decision: "block"`, `reason` ("Shown to the user... Not added to context"), `additionalContext`, `sessionTitle`, `suppressOriginalPrompt` (all inside hookSpecificOutput in the example at 1534-1544). `additionalContext` must be inside `hookSpecificOutput` (hooks-guide.md:1061).
- `systemMessage`: universal field, "Warning message shown to the user" (hooks.md:1067). For this event specifically: NOT IN DOCS beyond the universal row. Grepped "systemMessage".
- Cap: "A hook's `additionalContext`, `systemMessage`, and `initialUserMessage` strings, and its plain stdout, are capped at 10,000 characters" (1050). Over the cap: saved to a file, Claude gets the path plus a preview of up to 2,000 characters (1053). No setting raises it. Each string is measured separately (1052).
- Fires for more than typed prompts (1474-1478): a session-scoped scheduled task firing including a `/loop` iteration, a background subagent reporting back to the session that started it, and a message another session sends to the main conversation. Also in the table at 35: "Also fires on turns Claude Code starts on its own".
- Can block: yes (993: exit 2 "Blocks the prompt, so it never reaches Claude"). Also `decision:"block"` (1522-1526). Exit 2 stderr is shown to the user, not added to context (1532).
- Matcher: none. "no matcher support: always fires on every occurrence" (311). A matcher given anyway is "silently ignored" (337).
- Default timeout 30 s for command/http/mcp_tool (1480; also 414). On timeout the output is discarded and the prompt still reaches Claude without the context (1482). `onFailure:"block"` makes it block the prompt instead (1482, 949).
- Typed `/skill`: the hook gets the line as typed, not the expanded skill (1509).

## 3. PreToolUse
- Input: common fields plus `tool_name`, `tool_input`, `tool_use_id` (hooks.md:1754). Example at 754-774. MCP tools also get `mcp_server` {name, source} (v2.1.274+) (1756).
- Common fields include `agent_id` and `agent_type` for hooks that fire inside a subagent or under `--agent` (741-746).
- Deny, JSON: `hookSpecificOutput.permissionDecision: "deny"` plus `permissionDecisionReason`, "For "deny", shown to Claude" (1961-1962; example 1198-1205).
- Deny, exit code: exit 2 blocks the tool call (991). Claude receives stderr as the tool error, e.g. "PreToolUse:Bash hook error: [...]: Blocked: rm commands are not allowed" (845-848). "A hook that blocks by exiting 2 routes the same way as "deny"" (1968).
- Exit 2 wins over JSON: "Even a `permissionDecision` of "allow" doesn't let the action through" (826).
- Deny in every mode: hooks-guide.md:972 "a hook that returns `permissionDecision: "deny"` blocks the tool even in `bypassPermissions` mode or with `--dangerously-skip-permissions`. `PreToolUse` hooks fire before any permission-mode check, in every permission mode... including `dontAsk`". Exit-2 behaviour in bypass mode: not separately stated. Line 991 says exit 2 blocks, with no mode carve-out.
- Multiple hooks: precedence "deny > defer > ask > allow" (1966). Parallel hooks, one deny: "The deny takes precedence" (hooks-guide.md:550).
- Matcher syntax (hooks.md:277-283):
  - `*`, `""` or omitted: match all.
  - Only letters, digits, `_`, `-`, spaces, `,` and `|`: exact string, or exact list separated by `|` or `,`. "`Edit|Write` and `Edit, Write` each match either tool exactly".
  - Any other character: JavaScript regex, unanchored (`RegExp.prototype.test`). "`Edit.*` matches both `Edit` and `NotebookEdit`; wrap the pattern in `^` and `$`" (283).
  - MCP: `mcp__memory__.*`; "a matcher like `mcp__memory` ... matches no tool" (351).
  - Matchers are case-sensitive (hooks-guide.md:986).
- Can a matcher EXCLUDE tools? NOT IN DOCS. Grepped: exclude, negat, lookahead, "(?!" in hooks.md and hooks-guide.md. Only unrelated hits. The regex path is JavaScript `RegExp`, so a negative lookahead would be syntactically legal. The docs never say so. That is an ⁱⁿᶠ-level inference. Fix: test it live before relying on it.
- `if` field (418): exactly one permission rule, e.g. `"Bash(git *)"`. It is evaluated only on tool events, and "On other events, a hook with `if` set never runs" (413). "the `if` filter is best-effort... use the permission system... to enforce a hard allow or deny" (434).
- Default timeout: 600 s for command/http/mcp_tool, 30 for prompt, 60 for agent (414).
- Timeout on PreToolUse: "a timed-out `command`, `http`, or `mcp_tool` hook doesn't block the tool call, except for hooks whose failure blocks the action. The call continues through the normal permission flow, so don't count on a stalled hook to act as a gate" (879).
- Crash / non-0-non-2 exit: non-blocking error, action goes ahead (784, 853). "Exit code 1 without valid JSON output is a non-blocking error... If your hook is meant to enforce a policy, use `exit 2`" (873).
- Bad JSON on exit 0: non-blocking error, action goes ahead unless onFailure is "block" (806). With exit 2, bad JSON still blocks and stderr is the reason (827).
- Output not starting with `{` is read as plain text and the JSON is ignored (810). It can be caused by a profile echo (hooks-guide.md:1039-1048).
- Hook can't start (missing script): non-blocking, action goes ahead (867-869).
- `onFailure`: values `"continue"` or `"block"`; only on `command` and `http` hooks; "Requires Claude Code v2.1.295 or later" (447, 904). With "block", a failure does what exit 2 does on that event (949). Failures counted (941-947): can't start; exit code other than 0 or 2; HTTP non-2xx or connection failure; timeout; invalid output. Plain-text stdout is not a failure (947). No effect on Stop, SubagentStop, TaskCompleted, TeammateIdle, or async hooks (951-954). Test message: `failed; blocking because onFailure is "block"` (932).
- Does not fire for `EndConversation` (25, 1735, 1741). Does not fire for `@`-referenced files (1741).
- Several hooks returning `updatedInput` for the same tool: "doesn't merge the rewrites or guarantee which rewrite the tool runs with" (hooks-guide.md:958).

## 4. Hooks inside subagents
- Settings, plugin and managed hooks run inside subagents: hooks.md:255 "Hooks from settings files, managed policy settings, and plugins also run inside subagents. When a subagent calls a tool, tool events such as `PreToolUse` and `PostToolUse` fire the same configured hooks as in the main conversation, and the input carries the `agent_id` and `agent_type`". Same in sub-agents.md:751-753.
- Marker fields: `agent_id` ("Unique identifier for the subagent or in-process teammate the hook fires in") and `agent_type` ("Agent name... Present when the session uses `--agent` or the hook fires inside a subagent. For subagents, the subagent's type takes precedence over the session's `--agent` value") (745-746). Caution: `agent_type` is also present for a main session started with `--agent`, so `agent_id` is the cleaner subagent marker. Whether `agent_id` is absent in the main session: implied by "the subagent or in-process teammate the hook fires in". Not stated outright.
- UserPromptSubmit inside subagents: NOT IN DOCS. Grepped "UserPromptSubmit" in sub-agents.md and hooks.md. The only related text is that a background subagent reporting back fires UserPromptSubmit in the parent session (1477). Fix: test live.
- Stop inside subagents: Stop "Runs when the main Claude Code agent has finished responding" (2734). A `Stop` hook in subagent frontmatter "is converted to `SubagentStop`" (660, sub-agents.md:795, 771). Settings-level `Stop` firing for a subagent is not stated. SubagentStop is the event for subagent completion.
- SubagentStart input: common fields plus `agent_id` and `agent_type` (2555). Example 2557-2565. Matcher on agent type (2549). Plugin agents use scoped names `plugin:name` and need `^...$` (2551). Output: cannot block creation; may return `hookSpecificOutput.additionalContext`, which is "added to the subagent's context at the start of its conversation, before its first prompt" (2568-2572). Exit 2 shows stderr to the user only (1007, 1025).
- SubagentStop input: common fields plus `stop_hook_active`, `agent_id`, `agent_type`, `agent_transcript_path`, `last_assistant_message`, plus `background_tasks` and `session_crons` (parent-scoped) (2591, 2599). Example 2601-2615. Output: same as Stop; `decision:"block"` plus `reason` keeps the subagent running and "delivers `reason` to the subagent as its next instruction". Exit 2 does the same (2618). It also fires for Claude Code's internal agents such as prompt suggestions and `/btw`, with an empty `agent_type` (2593-2595).
- Subagent frontmatter `hooks:` run only while that subagent is active (660; sub-agents.md:757). Ignored for plugin subagents (sub-agents.md:234, 308).

## 5. Skill tool and typed /skill
- Tool exists: D/tools-reference.md:52 "| `Skill` | Executes a skill within the main conversation | Yes |" (the last column is "Permission required", 17-19). tools-reference.md:13: skills run "through the existing `Skill` tool rather than adding a new tool entry".
- Input fields of the Skill tool: NOT IN DOCS. Grepped tools-reference.md, hooks.md, S/skills.md for "tool_input", `"skill"`, "skill_name". hooks.md:1779-1955 lists tool_input per tool (Bash, PowerShell, Write, Edit, Read, Glob, Grep, WebFetch, WebSearch, Agent, AskUserQuestion, ExitPlanMode) and has no Skill section. Only hint: S/skills.md:893 shows a permission "parameter form" `Skill(skill:deploy)`, which suggests a parameter named `skill`. The syntax `Skill(name)` and `Skill(name *)` is at S/skills.md:883. The hint is ⁱⁿᶠ. Fix: capture a live PreToolUse payload for the Skill tool before coding against it.
- Typed `/skill` does NOT fire PreToolUse: hooks.md:1557 "a `PreToolUse` hook matching the `Skill` tool fires only when Claude calls the tool, but typing `/skillname` directly bypasses `PreToolUse`. `UserPromptExpansion` fires on that direct path."
- UserPromptExpansion input: common fields plus `expansion_type` (`slash_command` for skill and custom commands, `mcp_prompt` for MCP prompts), `command_name`, `command_args`, `command_source`, `prompt` (1563). Example 1565-1577. Matcher on `command_name` (1559, 308). Output: `decision:"block"` plus `reason`, and `additionalContext` (1584-1588). Exit 2 blocks the expansion (994). Supports all five hook types (3885).
- UserPromptSubmit sees the raw typed line, e.g. `/deploy staging` (1509).
- Stacked skills: "Claude Code expands the first skill plus up to five more stacked after it" (S/skills.md:701). Whether UserPromptExpansion fires per skill: NOT IN DOCS.

## 6. PostToolUse
- Fires after any tool that succeeds: "To run a hook after any tool completes successfully, omit the `matcher` or set it to `"*"`" (hooks.md:2188). Exceptions: `EndConversation` skips both Pre and Post (25). Failed tools go to PostToolUseFailure (2188, 41). It does not fire for file changes made by Bash or outside processes (2189).
- Input: common fields plus `tool_name`, `tool_input`, `tool_response`, `tool_use_id`, optional `duration_ms` (2193-2218). MCP tools also get `mcp_server` (2193).
- Output: `decision:"block"` plus `reason` (adds the reason next to the result), `additionalContext`, `classifierContext` (v2.1.236+), `updatedToolOutput`, `updatedMCPToolOutput` (2224-2231). Exit 2 shows stderr to Claude; the tool already ran (1002).
- Parallel tool calls: "`PostToolUse` fires once per tool, which means it fires concurrently when Claude makes parallel tool calls. `PostToolBatch` fires exactly once with the full batch" (2351).

## 7. SessionStart
- Matchers (the `source`) (1240-1246): `startup`, `resume`, `clear`, `compact`, `fork`.
- Input: `source`, optional `model`, `agent_type` (with `--agent`), `session_title` (1258-1265). With resume or fork: `seconds_since_last_response`, `context_tokens`, `prompt_cache_likely_expired`, `estimated_cache_write_usd` (v2.1.251+) (1269-1276).
- Output (1297-1305): `additionalContext`; `initialUserMessage` (only with `-p`); `sessionTitle`; `watchPaths`; `reloadSkills`. Plain stdout is also added to Claude's context (1319; 814). Persist env via `CLAUDE_ENV_FILE` (1342).
- Can block: no. "No blocking or decision control" (1169). Exit 2 "Shows stderr to user only" (1008, 1025).
- Types: only `command` and `mcp_tool` (1236, 3911).
- Timing: hooks run in the background, but "Claude's first response still waits for the hooks to finish" (1248). Runs again on resume with `source` "resume" or "fork" (1150).
- Skills a hook installs: need `reloadSkills:true`, because "Skill discovery normally runs before SessionStart hooks finish" (1325).

## 8. Stop
- Input: common fields plus `stop_hook_active`, `last_assistant_message`, `background_tasks`, `session_crons` (hooks.md:2744-2750; example 2778-2803). `stop_hook_active` is true "when Claude Code is already continuing as a result of a stop hook" (2744).
- Does not fire on user interrupts; API errors fire StopFailure instead (2734-2736; hooks-guide.md:957). "Stop hooks fire whenever Claude finishes responding, not only at task completion" (hooks-guide.md:957).
- Decision (2812-2814): `decision:"block"` plus `reason` ("Required when `decision` is "block". Tells Claude why it should continue"). Also `hookSpecificOutput.additionalContext` for non-error feedback that keeps the conversation going, labelled "Stop hook feedback" with no error notice (2814, 2825). Exit 2 sends stderr to Claude as the reason to continue (2816, 995). `continue:false` stops Claude entirely (1064, 1159). It "Takes precedence over any event-specific decision fields" (1064).
- Cap: "Claude Code applies an 8-consecutive-continuation cap: after stop hooks have continued the turn eight times in a row, Claude Code overrides the next block and ends the turn. The count of consecutive continuations resets each time Claude calls a tool. To raise the cap, set `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`" (2746). Same: hooks-guide.md:1019, 1030. The env var's default and value format are NOT IN DOCS here (env-vars.md is not in D/).
- Does the blocked reply text already show to the user before the hook runs? NOT IN DOCS. Grepped hooks.md and hooks-guide.md for: "already shown", "already displayed", "streamed", "before the hook", "already visible", "reply text", "stop hook". Nothing states the order. Related facts:
  - MessageDisplay runs "while an assistant message streams to the screen", in batches of completed lines, and "Claude Code holds each batch until your hook returns" (1605-1612). This suggests the reply text streams before Stop runs. The docs don't say that about Stop. ⁱⁿᶠ.
  - MessageDisplay is display-only: the transcript and what Claude sees keep the original (1614).
  - `onFailure` has no effect on Stop (951).
  - Fix: test live, e.g. a Stop hook that sleeps and blocks, and watch whether the reply is already on screen.
- Prompt-type Stop hook: `ok:false` feeds the reason back to Claude as its next instruction, unless `impossible:true`, in which case the stop is allowed (3974).

## 9. Hook types
- Five types (hooks.md:390-396, 412): `command`, `http`, `mcp_tool`, `prompt`, `agent`.
- Events that support all five (3873-3886): PermissionDenied, PostToolBatch, PostToolUse, PostToolUseFailure, PreToolUse, Stop, SubagentStop, TaskCompleted, TaskCreated, TeammateIdle, UserPromptExpansion, UserPromptSubmit.
- PermissionRequest: command, http, mcp_tool and prompt, but an agent hook is skipped (3888).
- Command, http and mcp_tool only: ConfigChange, CwdChanged, DirectoryAdded, Elicitation, ElicitationResult, FileChanged, InstructionsLoaded, MessageDisplay, Notification, PostCompact, PostModelSwitch, PreCompact, PreModelSwitch, SessionEnd, StopFailure, SubagentStart, WorktreeCreate, WorktreeRemove (3890-3909).
- SessionStart and Setup: command and mcp_tool only (3911).
- Prompt hook: field `model`, "Defaults to the model Claude Code uses for background functionality" (583, 3950). Timeout default 30. Has `continueOnBlock` (3951-3952). Response `{ok, reason, impossible}` (3958-3970). `$ARGUMENTS` placeholder, and if absent the input JSON is appended (3949).
- Agent hook: "Agent hooks are experimental. Behavior and configuration may change in future releases. For production workflows, prefer command hooks" (4010-4012). It spawns a subagent that "can use tools like Read, Grep, and Glob" (4021). "up to 50 turns" (4022). Default timeout 60. Same fields as prompt hooks except no `continueOnBlock` (4029). Same `model` field (583). Returns `{ok:true/false}`. `ok:false` is handled like a prompt hook with `continueOnBlock:true` (4023, 4031).
- Which exact tools an agent hook gets beyond that list: NOT IN DOCS. Grepped "agent hook" in hooks.md and hooks-guide.md. hooks-guide.md:879 repeats the 50 turns and 60 s.
- mcp_tool hook fields: hooks.md:530-575.
- Staleness: the 2026-09-24 copy said a prompt hook uses "Haiku by default"; the live one says background-functionality model (D/README.md:20).

## 10. Parallel hooks and locking
- Multiple matching hooks run in parallel: hooks.md:398 "When an event fires, its matching hooks run in parallel. If more than 12 of them are prompt or agent hooks, 12 of those run at once and the rest start as running ones finish. Each waiting hook's `timeout` starts counting when that hook starts." Also hooks-guide.md:475, 550.
- Same handler in more than one settings file runs once. A plugin's or skill's copy stays separate (400).
- Parallel tool calls: PostToolUse "fires concurrently when Claude makes parallel tool calls" (2351). The docs do not say it in so many words for PreToolUse. By extension it is likely concurrent. ⁱⁿᶠ. Fix: assume concurrent and test live.
- Locking, shared-state or race guidance for hooks: NOT IN DOCS. Grepped hooks.md, hooks-guide.md, tools-reference.md, best-practices.md for: parallel, concurren, lock, race. Only unrelated hits ("race-free" for terminalSequence at 1080; package-lock). Fix: add atomic writes or a lock inside the router's own scripts.
- Related: background-process hooks must redirect stdout and stderr, or the tool call is blocked with "refusing to honor the suspect capture" (885).

## 11. Where hook config lives, and mid-session edits
- Locations (hooks.md:241-249): `~/.claude/settings.json` (all projects); `.claude/settings.json` (project, shareable); `.claude/settings.local.json` (project, not shared); managed policy settings; plugin `hooks/hooks.json`; skill frontmatter (rest of the session once invoked); subagent frontmatter (while it runs).
- Hook entries merge across levels and don't replace each other (266). `allowManagedHooksOnly` restricts it (257-264). `disableAllHooks` is at 712.
- Mid-session edits: hooks.md:716 "Direct edits to hooks in settings files are normally picked up automatically by the file watcher." hooks-guide.md:835 says the same. hooks-guide.md:1010: "If they haven't appeared after a few seconds, the file watcher may have missed the change: restart your session to force a reload."
- `/hooks`: "a read-only browser for your configured hooks", labelled by source (hooks.md:700-706). It does not list skill-frontmatter hooks until the skill is invoked (hooks-guide.md:985).
- Interactive sessions hold back hooks from every settings file, including `~/.claude/settings.json`, until the workspace trust dialog is accepted (hooks.md:4175). `-p` and SDK sessions treat the folder as trusted (4176).
- Does a new plugin hook take effect without a restart: NOT IN DOCS in D/. Fix: test live or restart.

## 12. Exec form `args` and paths with spaces
- hooks.md:449-455. Exec form runs when `args` is set. `command` is "resolved as an executable on `PATH` and spawned directly with `args` as the argument vector. There is no shell, so each `args` element is one argument exactly as written, and path placeholders like `${CLAUDE_PLUGIN_ROOT}` are substituted into `command` and into each `args` element as plain strings. Special characters such as apostrophes, `$`, and backticks pass through verbatim". Quote: "Set `args` whenever the hook references a path placeholder, since each element is passed as one argument with no quoting" (451). Spaces in a path are safe in exec form: one array element is one argument.
- Shell form (no `args`): passed to `sh -c`, which tokenizes. "In shell form, wrap each placeholder in double quotes" (602). hooks-guide.md:998 says "add `"args": []` to switch to exec form... without a shell".
- `args: []` with an empty array still means exec form ("`"args": []`" examples at 85-86, 618-619). A script path used as `command` needs the executable bit (hooks-guide.md:1004).
- `shell` is ignored when `args` is set (446). `async` is only for command hooks (4059).
- Example with node: `"command": "node", "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/check-command.js"]` (921-922).
- Windows caveat: exec form needs a real executable, not `.cmd` or `.bat` (459).

## 13. Skills persistence (S/skills.md, plus D/sub-agents.md)
- Stays loaded across turns: skills.md:607 "the rendered `SKILL.md` content enters the conversation as a single message and stays there across later turns. This persistence applies to the skill's instructions, not its permissions: an `allowed-tools` grant clears when you send your next message. Claude Code does not re-read the skill file on later turns". Also 374: "Once a skill loads, its content stays in context across turns, so every line is a recurring token cost."
- Repeat call: skills.md:609 "When Claude re-invokes a skill whose rendered content is identical to the copy already in context, Claude Code adds a short note that the skill is already loaded rather than a second copy of the content. When the rendered content differs, because the arguments changed or a dynamic context command produced new output, Claude Code appends the full content again."
- Compaction: skills.md:611 "re-attaches the most recent invocation of each skill after the summary, keeping the first 5,000 tokens of each. Re-attached skills share a combined budget of 25,000 tokens. Claude Code fills this budget starting from the most recently invoked skill, so older skills can be dropped entirely after compaction if you have invoked many in one session."
- Re-invoke restores: S/skills.md:1219 (under "Claude stops following a skill", 1214): "**The conversation was compacted**: invoke the skill again to restore its full content. After compaction, Claude Code can keep only the start of an invoked skill". Also skills.md:617 for `allowed-tools`: "invoking the skill again re-applies it for that turn". Same section 1217: for "a rule that must hold every time", docs say "move the rule into a hook".
- Subagents don't see the parent's skills: sub-agents.md:1095 "Each subagent starts with a fresh, isolated context window. It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read." Exception: a fork inherits the parent conversation (1095). Skills.md:793-799: a skill with `context: fork` runs in a new subagent with no conversation history.
- `skills:` preload field: sub-agents.md:306 "Skills to preload into the subagent's context at startup. The full skill content is injected, not only the description. Subagents can still invoke unlisted project, user, and plugin skills through the Skill tool". Line 623: "up to the first 32 distinct names in the list"; "This field controls which skills are preloaded, not which skills the subagent can access"; to block invocation entirely, omit `Skill` from `tools`. Line 625: skills with `disable-model-invocation: true` can't be preloaded. Line 1103: "Built-in agents don't preload skills."
- "Seeing a skill trigger tells you Claude found it": S/skills.md:953 "Seeing a skill trigger tells you Claude found it, not that it did what you intended. To know a skill is working, measure separately whether Claude invokes it on the prompts it should, and whether the output matches what you expect when it does."
- Skill-hook lifetime (hooks.md:661): skill frontmatter hooks register on invoke and "keep running them for the rest of the session". `once:true` is honored only in skill frontmatter (416).
- Descriptions vs content: "skill descriptions are loaded into context so Claude knows what's available, but full skill content only loads when invoked" (skills.md:592).

## One-line answers
1. Docs fetched 2026-11-02 (06:56Z to 07:17Z) per D/README.md:3. The older copies are dated 2026-09-24 (README:20). S has no date line, but S/hooks.md is identical to D/hooks.md.
2. UserPromptSubmit: input is `prompt` plus common fields. Output: `additionalContext`, `systemMessage` (universal), `decision:"block"` plus `reason`. Cap is 10,000 characters per string. It fires on scheduled, background-subagent and cross-session turns too. It can block. No matcher. Default timeout 30 s.
3. PreToolUse: input is tool_name, tool_input, tool_use_id, plus agent_id and agent_type in subagents. Deny is `hookSpecificOutput.permissionDecision:"deny"` or exit 2, and the deny holds even in bypassPermissions. The matcher is an exact list with `|` or `,`, else an unanchored JS regex; excluding tools is NOT IN DOCS. Default timeout 600 s. A crash, timeout or bad JSON lets the call go ahead unless `onFailure:"block"` (command and http hooks only, v2.1.295+).
4. Yes: settings, plugin and managed hooks fire inside subagents for tool events, carrying `agent_id` and `agent_type`. UserPromptSubmit in subagents is NOT IN DOCS, and Stop becomes SubagentStop. SubagentStart gives agent_id and agent_type and can return `additionalContext`. SubagentStop adds stop_hook_active, agent_transcript_path and last_assistant_message, and can block.
5. The Skill tool is listed, but its input fields are NOT IN DOCS (`Skill(skill:name)` hints at `skill`). A typed /skill bypasses PreToolUse and fires UserPromptExpansion, whose input has expansion_type, command_name, command_args, command_source and prompt.
6. PostToolUse fires after every successful tool (not EndConversation) and fires concurrently for parallel calls. Input adds tool_response, tool_use_id and duration_ms.
7. SessionStart: matchers startup, resume, clear, compact and fork. Output can include additionalContext, initialUserMessage, sessionTitle, watchPaths and reloadSkills. It can't block. Command and mcp_tool only.
8. Stop: input is stop_hook_active, last_assistant_message, background_tasks and session_crons. `decision:"block"` plus `reason`, or exit 2, continues the turn. The cap is 8 consecutive continuations, raised by `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`. Whether the reply text is already shown is NOT IN DOCS.
9. Five hook types. prompt and agent work on the 12 events listed at hooks.md:3873-3886, and PermissionRequest takes prompt only. The `model` field defaults to the background-functionality model. Agent hooks are marked experimental, with up to 50 turns and Read, Grep and Glob.
10. Matching hooks run in parallel (12 prompt or agent hooks at once). PostToolUse is documented as concurrent for parallel calls. Locking guidance is NOT IN DOCS.
11. Config lives in the user, project and local settings files, managed policy, plugin hooks.json, and skill or subagent frontmatter. Edits are "normally picked up automatically by the file watcher", and a restart is the fallback.
12. With `args` set, the hook runs in exec form: no shell, each array element is one argument, so paths with spaces are safe. In shell form, double-quote each placeholder.
13. Skill content stays across turns. An identical re-invoke only adds a note. Compaction keeps the first 5,000 tokens per skill within 25,000 total, newest first. Subagents don't see the parent's invoked skills. The `skills:` field preloads full content (up to 32 names). "Seeing a skill trigger tells you Claude found it" is at S/skills.md:953. Re-invoking restores full content after compaction (S/skills.md:1219).
