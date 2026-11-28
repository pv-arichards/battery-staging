# PreToolUse tool gate for an automatic skill router (refuse every tool call until the fitting skill has been called)

Citation form: `file:line`, all files under `/Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source/`. `hooks.md` = hooks reference, `hooks-guide.md` = hooks guide, `tools-reference.md`, `sub-agents.md`, `permission-modes.md`. Every bullet under "Cited Findings" was read in those files this session (ˢʳᶜ). Anything under "Inferences" is my reasoning, not the docs (ⁱⁿᶠ). Quotes are verbatim.

## 1. Exact JSON a PreToolUse hook receives

### Takeaway
Command hooks get one JSON object on stdin: common fields (`session_id`, `prompt_id`, `transcript_path`, `cwd`, `permission_mode`, `hook_event_name`, plus `agent_id`/`agent_type` when inside an agent) plus `tool_name`, `tool_input`, `tool_use_id`. HTTP hooks get the same JSON as the POST body.

### Cited Findings
- Input arrives on stdin for command hooks and as the POST body for HTTP hooks. ˢʳᶜ — `hooks.md:19`, `hooks.md:728`
- Full example for a Bash PreToolUse (verbatim keys): `session_id`, `prompt_id`, `transcript_path`, `cwd`, `scratchpad_dir`, `permission_mode`, `hook_event_name`, `tool_name`, `tool_input` (`command`, `description`, `timeout`, `run_in_background`), `tool_use_id`. ˢʳᶜ — `hooks.md:756-774`
- "In addition to the common input fields, PreToolUse hooks receive `tool_name`, `tool_input`, and `tool_use_id`." ˢʳᶜ — `hooks.md:1754`
- `session_id` = "Current session identifier". ˢʳᶜ — `hooks.md:732`
- `prompt_id` = "UUID identifying the user prompt currently being processed ... Absent until the first user input". ˢʳᶜ — `hooks.md:733`
- `transcript_path` = "Path to conversation JSON. The transcript file is written asynchronously and may lag the in-memory conversation, so it may not yet include the current turn's most recent messages when a hook fires." ˢʳᶜ — `hooks.md:734`
- `permission_mode` values: `"default"`, `"plan"`, `"acceptEdits"`, `"auto"`, `"dontAsk"`, `"bypassPermissions"`. Manual arrives as `"default"`. "Not all events receive this field." ˢʳᶜ — `hooks.md:737`
- `effort` object (`level`) is present for PreToolUse on models with effort. ˢʳᶜ — `hooks.md:738`
- Agent fields: `agent_id` = "Unique identifier for the subagent or in-process teammate the hook fires in." `agent_type` = "Present when the session uses `--agent` or the hook fires inside a subagent." ˢʳᶜ — `hooks.md:745-746`
- Per-tool `tool_input` shapes are documented for Bash, PowerShell, Write, Edit, Read, Glob, Grep, WebFetch, WebSearch, Agent (`prompt`, `description`, `subagent_type`, `model`), AskUserQuestion, ExitPlanMode. No `Skill` section exists. ˢʳᶜ — `hooks.md:1781-1953`
- File tools: `tool_input.file_path` is always absolute; `~` and relative paths are expanded before hooks run. ˢʳᶜ — `hooks.md:1758-1760`
- MCP tools also carry `mcp_server` (object with `name` and `source`); needs Claude Code v2.1.274+. ˢʳᶜ — `hooks.md:1756`
- PreToolUse "Matches on any tool name except `EndConversation`" and does not fire for `@`-referenced files (inserted without a tool call). ˢʳᶜ — `hooks.md:1735`, `hooks.md:1741`
- EndConversation: "PreToolUse hooks don't run for it." ˢʳᶜ — `tools-reference.md:286`
- Event cadence: PreToolUse/PostToolUse run "on every tool call inside the agentic loop ... except EndConversation calls". ˢʳᶜ — `hooks.md:25`
- Tool names are the exact strings used in hook matchers. ˢʳᶜ — `tools-reference.md:9`, `tools-reference.md:95`

### Inferences
- A gate only needs `session_id`, `prompt_id`, `tool_name`, `tool_input` and `agent_id` from this JSON. ⁱⁿᶠ
- `prompt_id` is listed as a common field, but the UserPromptSubmit example at `hooks.md:1499-1506` does not show it. Check empirically that a UserPromptSubmit hook receives it before keying state on it. ⁱⁿᶠ

### Gaps
- Whether `prompt_id` really arrives in UserPromptSubmit input: not shown in that event's example. Fix: print stdin from a throwaway UserPromptSubmit hook once and look.

## 2. How a skill call appears to hooks

### Takeaway
A skill call is a call to the tool named `Skill`. PreToolUse can match it by that name. The saved docs do not give the shape of its `tool_input` (the skill-name field), and do not state PostToolUse behaviour for it in so many words, but the generic rule says it fires.

### Cited Findings
- Tools table: "`Skill` | Executes a skill within the main conversation". ˢʳᶜ — `tools-reference.md:52`
- Skills "run through the existing `Skill` tool rather than adding a new tool entry." ˢʳᶜ — `tools-reference.md:13`
- Rule syntax `Skill(deploy *)` is for permission rules ("Skill name matching"); hook matchers "use bare tool names, not the parenthesized rule format". ˢʳᶜ — `tools-reference.md:86`, `tools-reference.md:95`
- "a `PreToolUse` hook matching the `Skill` tool fires only when Claude calls the tool, but typing `/skillname` directly bypasses `PreToolUse`. `UserPromptExpansion` fires on that direct path." ˢʳᶜ — `hooks.md:1557`
- UserPromptExpansion input: `expansion_type` (`slash_command` or `mcp_prompt`), `command_name`, `command_args`, `command_source`, `prompt`; matcher is `command_name`. ˢʳᶜ — `hooks.md:1559-1578`
- For a typed `/deploy staging`, UserPromptSubmit "receives that line as you typed it rather than the expanded skill content." ˢʳᶜ — `hooks.md:1509`
- PostToolUse: "Runs immediately after a tool completes successfully. Matches on tool name, same values as PreToolUse." Omit matcher or use `"*"` to run after any tool. ˢʳᶜ — `hooks.md:2182-2188`
- PostToolUse input carries `tool_name`, `tool_input`, `tool_response`, `tool_use_id`, `duration_ms`. ˢʳᶜ — `hooks.md:2193-2218`
- PostToolUseFailure does not fire for validation rejections (unknown tool, bad input) or permission denials; "Permission denials fire `PreToolUse` but not this event". ˢʳᶜ — `hooks.md:2295`
- Skill-frontmatter hooks register when the skill is invoked and last "for the rest of the session". ˢʳᶜ — `hooks.md:661`
- Subagents "can still discover and invoke project, user, and plugin skills through the Skill tool"; a background subagent keeps `Skill` in its built-in tool list. ˢʳᶜ — `sub-agents.md:306`, `sub-agents.md:623`, `sub-agents.md:436`

### Inferences
- PostToolUse should fire for `Skill` because Skill is a normal tool in the table and PostToolUse matches any tool name; the docs never say "Skill" next to PostToolUse. Confirm by logging. ⁱⁿᶠ
- Observed in this session's own tool list (not the docs): the Skill tool takes `skill` (name) and optional `args`, and names can carry a namespace such as `agentic-council:council` or a scope prefix. Match the whole string exactly; do not guess it from the docs. ⁱⁿᶠ
- Fail-safe state recording: write "skill X called" from a PreToolUse hook on `Skill` (before the call) or PostToolUse (after success). A PreToolUse record would count a call that later errors; a PostToolUse record would not. ⁱⁿᶠ
- A user-typed `/skill` never reaches PreToolUse, so a gate that demands a Skill call would block the agent after the user already chose the skill. Record it from UserPromptExpansion (or detect a leading `/` in UserPromptSubmit `prompt`). ⁱⁿᶠ

### Gaps
- Exact `tool_input` key for the skill name: NOT in the saved docs. Fix: log stdin of a PreToolUse hook with matcher `Skill` once, then hard-code the key.
- Explicit statement that PostToolUse fires for `Skill`: NOT in the saved docs. Fix: same log test.

## 3. How to deny

### Takeaway
Two routes. Preferred: exit 0 and print JSON `hookSpecificOutput.permissionDecision: "deny"` with `permissionDecisionReason` (Claude reads the reason). Simple: exit 2 with the reason on stderr (Claude reads stderr). Exit 1 and other codes do NOT block.

### Cited Findings
- Decision values: "`"allow"` skips the permission prompt ... `"deny"` prevents the tool call. `"ask"` prompts the user to confirm. `"defer"` ends the turn so the tool can be resumed later, and requires non-interactive mode with the `-p` flag." ˢʳᶜ — `hooks.md:1961`
- `permissionDecisionReason`: "For `"deny"`, shown to Claude." For `"ask"`, shown to the user. For `"allow"` and `"defer"`, "written to the debug log only". ˢʳᶜ — `hooks.md:1962`
- Deny JSON shape (verbatim):
  `{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"Database writes are not allowed"}}` ˢʳᶜ — `hooks.md:1199-1205`
- Resolution walk-through: "Claude Code reads the JSON decision, blocks the tool call, and shows Claude the reason." ˢʳᶜ — `hooks.md:219`
- "With `"deny"`, Claude Code cancels the tool call and feeds `permissionDecisionReason` back to Claude." ˢʳᶜ — `hooks-guide.md:626`
- Exit 2: "a `PreToolUse` hook blocks the tool call"; "The message that comes with the block is your hook's stderr. If your hook also printed JSON that makes a blocking decision, Claude Code uses that decision's reason instead." ˢʳᶜ — `hooks.md:820-822`, `hooks.md:991`
- "A hook that blocks by exiting 2 routes the same way as `"deny"`: Claude sees the stderr message as the denial reason." ˢʳᶜ — `hooks.md:1968`
- What Claude sees on exit 2: `PreToolUse:Bash hook error: [<command>]: Blocked: rm commands are not allowed` (prefixed with event, tool name, hook command). ˢʳᶜ — `hooks.md:845-849`
- Exit 2 beats JSON: "Even a `permissionDecision` of `"allow"` doesn't let the action through." ˢʳᶜ — `hooks.md:826`
- "Claude never sees stderr from a hook that exits 0." ˢʳᶜ — `hooks.md:816`
- "Exit code 1 without valid JSON output is a non-blocking error ... If your hook is meant to enforce a policy, use `exit 2`." ˢʳᶜ — `hooks.md:873`
- Exit 0 with no output: "The hook can deny the call, but staying silent doesn't approve it." ˢʳᶜ — `hooks.md:215`
- Only one JSON object, nothing else on stdout: output that does not start with `{` is read as plain text. A profile `echo` can silently kill a deny. ˢʳᶜ — `hooks.md:808-812`, `hooks.md:1048`, `hooks-guide.md:1036-1048`
- `permissionDecision` must sit inside `hookSpecificOutput`; at top level it "still parses, and Claude Code ignores the misplaced fields without reporting an error". ˢʳᶜ — `hooks-guide.md:1059-1061`
- Old top-level `decision`/`reason` on PreToolUse is deprecated; `"approve"`/`"block"` map to `"allow"`/`"deny"`. ˢʳᶜ — `hooks.md:1988`
- Multiple hooks: precedence "`deny` > `defer` > `ask` > `allow`"; one hook's deny does not stop sibling hooks from running. ˢʳᶜ — `hooks.md:1966`, `hooks-guide.md:522-524`
- `additionalContext` on PreToolUse is added "next to the tool result"; ignored when decision is `defer`. ˢʳᶜ — `hooks.md:1130`, `hooks.md:1964`
- `"ask"` shows the user a prompt labeled `[settings]`, `[plugin:<name>]` or `[skill]`. ˢʳᶜ — `hooks.md:1970`
- `"defer"`: honored only with `-p`; "In interactive sessions it logs a warning and ignores the hook result"; also ignored when Claude makes several tool calls at once. ˢʳᶜ — `hooks.md:2037`, `hooks.md:2072`
- Who sees a block: in the transcript view (Ctrl+O) "on most events you see the message that came with the block". ˢʳᶜ — `hooks-guide.md:1065-1069`
- A hook-deny does not fire PermissionDenied: that event "doesn't run ... when a `PreToolUse` hook blocks a call". ˢʳᶜ — `hooks.md:2408`
- Universal `continue: false` stops Claude entirely and "Takes precedence over any event-specific decision fields" (not what a router wants). ˢʳᶜ — `hooks.md:1064`
- Subagent report tool: to stop a `SubagentHandback` call return `"deny"`; Claude Code tells the subagent "up to three times" to call again, then the subagent ends without a report. ˢʳᶜ — `hooks.md:1995-1997`

### Inferences
- Use JSON deny with a reason that names the exact skill and exact call ("Call Skill with name X first"), because the reason is the only channel by which Claude learns what to do. ⁱⁿᶠ
- The docs give retry caps for Stop (8) and SubagentHandback (3) but none for repeated PreToolUse denials. A gate whose condition can never be satisfied could loop. Add an escape (counter in the state file that opens the gate after N denials, or a no-fitting-skill state). ⁱⁿᶠ

### Gaps
- Whether the user (not only Claude) sees a JSON `permissionDecisionReason` on deny: the docs only say "shown to Claude" (`hooks.md:1962`) and describe a transcript notice for blocking errors (`hooks-guide.md:1069`). Fix: use `systemMessage` ("Warning message shown to the user", `hooks.md:1067`) if the user must see it, and test once.

## 4. Matchers: match all, exempt some

### Takeaway
Omit matcher, `""` or `"*"` matches every tool. A list of exact names with `|` or `,` matches those only. Anything with other characters is an unanchored JavaScript regex. There is no negation in the exact-name path; exemptions need a regex or a check inside the script.

### Cited Findings
- "`"*"`, `""`, or omitted | Match all | fires on every occurrence of the event". ˢʳᶜ — `hooks.md:279`, `hooks.md:195`
- "Only letters, digits, `_`, `-`, spaces, `,`, and `|` | Exact string, or list of exact strings separated by `|` or `,`". ˢʳᶜ — `hooks.md:280`
- "Contains any other character | JavaScript regular expression, unanchored"; tested with `RegExp.prototype.test`; "`Edit.*` matches both `Edit` and `NotebookEdit`; wrap the pattern in `^` and `$` ... when you need a whole-string match." ˢʳᶜ — `hooks.md:281-283`
- PreToolUse matcher filters on "tool name". ˢʳᶜ — `hooks.md:293`
- Matchers are case-sensitive; "Check that the matcher pattern matches the tool name exactly." ˢʳᶜ — `hooks-guide.md:986`
- MCP tool names: `mcp__<server>__<tool>`; `mcp__memory__.*` for a whole server; a bare `mcp__memory` "matches no tool". Plugin-bundled servers: `mcp__plugin_<plugin-name>_<server-name>__<tool>`. This session's tool list shows such names (for example `mcp__plugin_figma_figma__use_figma`). ˢʳᶜ — `hooks.md:345-357`
- `if` field: permission-rule syntax, "exactly one permission rule", "no `&&`, `||`, or list syntax"; evaluated only on tool events; "On other events, a hook with `if` set never runs". `if` is "best-effort"; "use the permission system rather than a hook to enforce a hard allow or deny". ˢʳᶜ — `hooks.md:413`, `hooks.md:418`, `hooks.md:434`
- A matcher on an event without matcher support "is silently ignored". UserPromptSubmit has no matcher support. ˢʳᶜ — `hooks.md:337`, `hooks.md:311`
- Tools never seen by PreToolUse: `EndConversation` (`tools-reference.md:286`). Tools removed from every subagent: `AskUserQuestion`, `EndConversation`, `EnterPlanMode`, `ExitPlanMode` (unless plan mode), `ScheduleWakeup`, `WaitForMcpServers`, `Workflow`. ˢʳᶜ — `sub-agents.md:425-434`
- Tools needing exemption candidates exist in the table: `Skill`, `AskUserQuestion`, `ToolSearch` ("Searches for and loads deferred tools"), `SubagentHandback`, `Read`, `Glob`, `Grep`, `EnterPlanMode`, `ExitPlanMode`. ˢʳᶜ — `tools-reference.md:23`, `tools-reference.md:30`, `tools-reference.md:32`, `tools-reference.md:34-35`, `tools-reference.md:43`, `tools-reference.md:52-53`, `tools-reference.md:61`
- `AskUserQuestion` and `ExitPlanMode` need `updatedInput` paired with `"allow"` to be approved by a hook; a plain allow is not enough. A gate that only denies is fine for them. ˢʳᶜ — `hooks.md:1961`, `hooks.md:2009`

### Inferences
- Simplest safe pattern: matcher `*`, and the script returns exit 0 immediately when `tool_name` is in an exempt set (`Skill`, `ToolSearch`, `AskUserQuestion`, `SubagentHandback`, plan-mode tools, and reads if wanted). ⁱⁿᶠ
- Because the regex path is plain JavaScript, a matcher such as `^(?!Skill$|ToolSearch$).*` should exclude names without spawning the script (lookahead is valid JS; the docs never show it). This matters for fail-closed (see section 7). Test it before trusting it. ⁱⁿᶠ
- ToolSearch must stay exempt: this session lists many tools as deferred, loadable only through ToolSearch, so gating ToolSearch could stop the agent from ever reaching a tool schema, `Skill` included if deferred. ⁱⁿᶠ
- `SubagentHandback` must stay exempt inside subagents; denying it ends the subagent with no report (`hooks.md:1995-1997`). ⁱⁿᶠ

### Gaps
- No documented negation in matchers. Fix: regex lookahead (test) or script-side exemption.
- No list in the docs of which tools are "safe to exempt"; the exempt set is a design choice for Jackson, not a documented default.

## 5. Passing state from UserPromptSubmit to PreToolUse in the same turn

### Takeaway
The docs document no direct channel. What they do give: a shared `session_id` on every event, a `prompt_id` for the current prompt, UserPromptSubmit finishing before the model runs, `additionalContext` injection into Claude's context, and a warning that the transcript lags. Env-file persistence is NOT available to these two events. Any shared state is a file you create yourself.

### Cited Findings
- UserPromptSubmit "Runs when a prompt is submitted, before Claude processes it." It "blocks model processing until it completes". ˢʳᶜ — `hooks.md:1470`, `hooks.md:1480`
- UserPromptSubmit input adds `prompt` (and `session_title` when set). ˢʳᶜ — `hooks.md:1494-1496`
- It also fires on non-typed turns: scheduled-task/`/loop` firings, a background subagent reporting back, a message from another session. ˢʳᶜ — `hooks.md:1474-1478`
- Its default timeout is 30 seconds for command, http and mcp_tool; on timeout "its output, including any `additionalContext`, is discarded. The prompt still reaches Claude without that context." Block instead with `onFailure: "block"`. ˢʳᶜ — `hooks.md:1480-1482`
- Two ways to add context on exit 0: plain stdout or JSON `hookSpecificOutput.additionalContext`; both are "injected as a system reminder that starts with the hook's name; Claude reads both." ˢʳᶜ — `hooks.md:1515-1520`
- `additionalContext` must be nested in `hookSpecificOutput` "if you place it at the top level of the JSON, Claude Code silently ignores it". ˢʳᶜ — `hooks-guide.md:643`
- Strings capped at 10,000 characters; over the cap is saved to a file and replaced by path plus 2,000-char preview. ˢʳᶜ — `hooks.md:1050-1054`
- Docs advise factual phrasing: "Text framed as out-of-band system commands can trigger Claude's prompt-injection defenses". ˢʳᶜ — `hooks.md:1148`
- UserPromptSubmit can block a prompt with `decision: "block"`, `reason` shown to user, not added to context. ˢʳᶜ — `hooks.md:1522-1527`
- Transcript lag: do not rely on `transcript_path` for the current turn; the docs steer hooks to `last_assistant_message` on Stop/SubagentStop instead. ˢʳᶜ — `hooks.md:734`, `hooks.md:2748`
- `CLAUDE_ENV_FILE` "is available for SessionStart, Setup, CwdChanged, and FileChanged hooks. Other hook events don't have access to this variable". ˢʳᶜ — `hooks.md:1390`
- Hooks for one event run in parallel; "every hook's command runs to completion before Claude Code merges the results". ˢʳᶜ — `hooks.md:398`, `hooks-guide.md:522`
- PostToolUse "fires concurrently when Claude makes parallel tool calls"; PostToolBatch fires once with the whole batch. ˢʳᶜ — `hooks.md:2351`
- `scratchpad_dir` is a common input field (v2.1.257+): the session's scratch directory, absent if none. ˢʳᶜ — `hooks.md:736`
- Hook process "inherits the parent environment" and runs in the current directory. ˢʳᶜ — `hooks.md:752`, `hooks.md:402`

### Inferences
- Working design from the sourced pieces: UserPromptSubmit writes a file such as `<some-dir>/<session_id>.json` holding `{prompt_id, required_skill, satisfied:false}`; the PreToolUse gate reads it; a PreToolUse/PostToolUse hook on `Skill` flips `satisfied`. Ordering is safe because UserPromptSubmit finishes before the model runs. ⁱⁿᶠ
- Race risk: if Claude emits `Skill` and `Read` in one parallel batch, the Read's PreToolUse may run before the Skill record is written, and the Read is denied. Guard: tell Claude in the deny reason to call the skill alone first, or allow reads in the gate. ⁱⁿᶠ
- Key the file by `session_id` and re-check `prompt_id` so a stale "satisfied" from a previous prompt does not open the gate; and handle non-typed UserPromptSubmit turns (scheduled, subagent report) so they do not demand a skill. ⁱⁿᶠ
- Subagents share `session_id` with the parent and are marked only by `agent_id`; state files need `agent_id` in the key or a rule for what a subagent owes. ⁱⁿᶠ (the `session_id`-sharing part is not stated in the docs.)
- Parsing the transcript for "was Skill called" is unreliable by the lag note above; use your own state file. ⁱⁿᶠ
- Injecting the chosen skill name via `additionalContext` tells Claude up front, so the first tool call is `Skill` and the gate rarely denies. ⁱⁿᶠ

### Gaps
- No doc statement of a supported mechanism for sharing state between hooks. Fix: the file-by-session design above, tested.
- Whether the PreToolUse hook sees `prompt_id` equal to the UserPromptSubmit one: NOT in the saved docs. Fix: log both once.
- Whether two hooks writing/reading the state file in parallel are ordered: docs say parallel, nothing more. Fix: atomic write (write temp, rename) and tolerate a missing file.

## 6. Subagents and workflows

### Takeaway
Settings, managed and plugin hooks do fire for tool calls inside subagents, and the input carries `agent_id` and `agent_type`. The saved docs are silent on whether hooks fire for agents run by the `Workflow` tool.

### Cited Findings
- "Hooks from settings files, managed policy settings, and plugins also run inside subagents. When a subagent calls a tool, tool events such as `PreToolUse` and `PostToolUse` fire the same configured hooks as in the main conversation, and the input carries the `agent_id` and `agent_type` common input fields that identify the subagent." ˢʳᶜ — `hooks.md:255`
- Same from the subagent side: "a `PreToolUse` hook in `settings.json` also runs before every tool a subagent uses". ˢʳᶜ — `sub-agents.md:751-753`
- `agent_id` covers "the subagent or in-process teammate"; `agent_type` also appears when the session uses `--agent`, and "For subagents, the subagent's type takes precedence over the session's `--agent` value." ˢʳᶜ — `hooks.md:745-746`
- No `agent_id` field shown in the main-conversation example, only inside agent events. ˢʳᶜ — `hooks.md:756-774` (absence in the example; the docs list `agent_id` as a common field for the hook's agent)
- SubagentStart cannot block spawning but can inject `additionalContext` into the subagent "before its first prompt". Matcher is agent type. ˢʳᶜ — `hooks.md:2547-2572`
- SubagentStop has `agent_id`, `agent_type`, `agent_transcript_path`; `transcript_path` stays the main session's. ˢʳᶜ — `hooks.md:2591`
- Subagent frontmatter hooks run only while that subagent runs. ˢʳᶜ — `hooks.md:660`
- `Agent` is a PreToolUse-matchable tool (fields `prompt`, `description`, `subagent_type`, `model`); `Workflow` is matchable too. ˢʳᶜ — `hooks.md:1735`, `hooks.md:1903-1912`
- Subagents never get `Workflow`, `AskUserQuestion`, `EndConversation`, `EnterPlanMode`, `ScheduleWakeup`, `WaitForMcpServers`. Background subagents keep `Skill`, `ToolSearch`, `Read`, `Bash`, `Edit`, `Write`, etc. plus `SubagentHandback`. ˢʳᶜ — `sub-agents.md:425-436`
- Workflow-agent limits: "Agents that other features run, such as workflow agents and agent team teammates, follow their own limits instead." (about spawn-depth slots only). ˢʳᶜ — `sub-agents.md:1089`
- `SubagentHandback` (v2.1.271+) is "Provided only in auto mode"; a hook matched on it sees the report as `tool_input.message`. ˢʳᶜ — `tools-reference.md:53`, `hooks.md:1928`
- A Workflow task shows up in `background_tasks` with `type` `workflow` and a `name`. ˢʳᶜ — `hooks.md:2757-2764`
- Workflow agents can get worktrees through WorktreeCreate. ˢʳᶜ — `hooks.md:3148`

### Inferences
- A global gate hits every subagent call too. Each subagent starts with no memory of the parent's skill call, so the gate needs a rule for `agent_id` present: exempt, or require its own skill, or pass the skill name in via SubagentStart `additionalContext`. ⁱⁿᶠ
- Exempt `SubagentHandback` or the subagent cannot return its report. ⁱⁿᶠ

### Gaps
- Whether PreToolUse fires for tool calls made by agents that a `Workflow` script spawns: NOT in the saved docs (only the matcher list and WorktreeCreate mention workflows). Fix: run a tiny Workflow with a logging PreToolUse hook (`hooks.md:1735` plus `sub-agents.md:1089` do not settle it).
- Whether `agent_id` is absent (not null) in the main conversation: shown only by example. Fix: test `.agent_id // empty`.

## 7. Failure behavior, timeouts, permission modes

### Takeaway
By default a PreToolUse hook that crashes, times out, exits 1, prints bad JSON or fails to start does NOT block: the tool runs. To fail closed set `onFailure: "block"` (v2.1.295+). A deny holds in every permission mode, `bypassPermissions` included.

### Cited Findings
- Non-blocking error: "your hook exits with any other code, or fails in some other way, such as not starting or printing invalid JSON. The action goes ahead". ˢʳᶜ — `hooks.md:784`
- Table: JSON that "can't be parsed or fails schema validation" on exit 0 = "Non-blocking error". On exit 2 = "Blocking error. Your stderr is the reason". ˢʳᶜ — `hooks.md:791`
- "On `PreToolUse`, a timed-out `command`, `http`, or `mcp_tool` hook doesn't block the tool call ... The call continues through the normal permission flow, so don't count on a stalled hook to act as a gate." ˢʳᶜ — `hooks.md:879`
- Timeouts: default 600 s for command, http, mcp_tool; 30 for prompt; 60 for agent; lowered to 30 on UserPromptSubmit. ˢʳᶜ — `hooks.md:414`, `hooks-guide.md:951-953`
- Fix: `"onFailure": "block"` on a `command` or `http` hook; "Requires Claude Code v2.1.295 or later." Failure counts: can't start, exit code other than 0 or 2 (even with allow JSON), HTTP error, timeout, invalid output. With block, "a `PreToolUse` failure blocks the tool call". Plain-text stdout "isn't a failure". Error text: `failed; blocking because onFailure is "block"`. ˢʳᶜ — `hooks.md:904`, `hooks.md:941-949`, `hooks.md:932-939`
- Windows without Git Bash: a failed PreToolUse command hook can block by default; set `onFailure` to choose. ˢʳᶜ — `hooks.md:908`, `hooks.md:956-972`
- "Exit code 1 ... non-blocking" (conventional failure code does not block). ˢʳᶜ — `hooks.md:873`
- Missing script path = hook never runs, non-blocking, unless `onFailure: "block"`. ˢʳᶜ — `hooks.md:861-869`
- Background-process trap: print the decision before starting a background process and redirect its output, or the call is blocked with "refusing to honor the suspect capture"; a deny printed after Claude Code stopped reading does not block. ˢʳᶜ — `hooks.md:881-899`
- Async hooks cannot block: "response fields like `decision`, `permissionDecision`, and `continue` have no effect". Never set `async: true` on the gate. ˢʳᶜ — `hooks.md:4055`
- Permission modes: "a hook that returns `permissionDecision: "deny"` blocks the tool even in `bypassPermissions` mode or with `--dangerously-skip-permissions`. `PreToolUse` hooks fire before any permission-mode check, in every permission mode, including `dontAsk`." ˢʳᶜ — `hooks-guide.md:972`
- A hook `"allow"` cannot beat deny rules or certain prompts; in `dontAsk` it only approves what allow rules and hooks cover; critical-path `rm` and network-path reads cannot be hook-approved. ˢʳᶜ — `hooks-guide.md:964-970`, `permission-modes.md:636-643`
- `permission_mode` is in the hook input, so the script can read the mode. ˢʳᶜ — `hooks.md:737`
- In auto mode, PreToolUse `"ask"` goes to the permission prompt, not the classifier; `SubagentHandback` calls take no prompt. ˢʳᶜ — `hooks.md:1990-1997`
- `-p` and SDK runs start in Manual mode (v2.1.302+); calls needing approval are denied unless approved by allow rule, hook, callback. ˢʳᶜ — `permission-modes.md:98`
- Ways the gate can be switched off: `"disableAllHooks": true` (even `false` in a project file overrides user `true`); managed hooks can only be disabled at managed level; `allowManagedHooksOnly` blocks user/project/local/plugin hooks. ˢʳᶜ — `hooks.md:712-714`, `hooks.md:257-259`
- Interactive sessions hold back all settings-file hooks until workspace trust is accepted; `-p`/SDK treat the folder as trusted. ˢʳᶜ — `hooks.md:4175-4176`
- Hook edits are normally picked up by the file watcher; restart if not. ˢʳᶜ — `hooks.md:716`, `hooks-guide.md:1010`
- Debug: `claude --debug-file <path>`; command hooks leave a `Hooks: PreToolUse:<tool> [...] finished with status N (Xms)` line (v2.1.296+); searchable strings `Hook output does not start with {`, `Hook JSON output had unrecognized keys`. ˢʳᶜ — `hooks.md:4231-4240`, `hooks-guide.md:1048`, `hooks-guide.md:1061`
- Test pipe: `echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | ./my-hook.sh; echo $?`. ˢʳᶜ — `hooks-guide.md:993-997`

### Inferences
- Fail-closed gate: `onFailure: "block"` plus a script that exits 2 or prints the deny JSON. Mind the trap: on matcher `*`, a crashing script then also blocks the `Skill` call it demands, a deadlock. Guard: exclude `Skill` (and ToolSearch, SubagentHandback) with a regex matcher, and keep the script tiny so the exemption does not depend on it running. ⁱⁿᶠ
- Set `timeout` explicitly to a few seconds: the 600 s default (`hooks.md:414`) would stall every tool call if the script hangs. ⁱⁿᶠ
- Pin a startup self-test: the first denial must show in `Ctrl+O`/debug log, else a typo in `settings.json` leaves everything open (`hooks.md:869` warns of exactly this). ⁱⁿᶠ
- The gate cannot stop what skips tool calls: `@`-file contents (`hooks.md:1741`), `EndConversation`, and `/skill` typed by the user. ⁱⁿᶠ

### Gaps
- No documented guard against a deny loop for PreToolUse (caps exist for Stop at 8, `hooks.md:2746`, and SubagentHandback at 3, `hooks.md:1997`). Fix: own counter in the state file.
- Whether `onFailure` applies when the hook is defined in plugin or skill frontmatter rather than settings: NOT in the saved docs. Fix: define the gate in `settings.json`.

## Not in the saved docs (collected, nothing guessed)
- The `Skill` tool's `tool_input` key for the skill name.
- An explicit sentence that PostToolUse fires for `Skill`.
- Whether PreToolUse fires inside `Workflow`-spawned agents.
- Whether UserPromptSubmit input actually includes `prompt_id`, and that PreToolUse's equals it.
- A supported hook-to-hook state channel (none documented; use your own file).
- Whether the user sees a JSON deny reason (only Claude is stated).
- A retry cap on repeated PreToolUse denials.
- Regex-negation matchers (not shown; JS regex path implies lookahead might work, untested).
- Whether `agent_id` is missing or empty in the main conversation (only an example without it).
