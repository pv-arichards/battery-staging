# UserPromptSubmit hook as the "tell" half of an automatic skill router

All citations are file:line in `/Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source/`. Short names: H = `hooks.md`, G = `hooks-guide.md`, S = `sub-agents.md`, D = `debug-your-config.md`, R = `README.md`. Docs fetched 2026-11-02 (R:3). R:24 says to refetch before relying on any detail, because the docs change. Quotes are exact from the saved copies.

## 1. Exact JSON input a UserPromptSubmit hook receives (every field)

### Takeaway
The hook gets one JSON object on stdin (command hooks) or as the POST body (HTTP hooks). It holds the common fields plus `prompt`, and `session_title` only when the session has a custom title. The fields `agent_id` and `agent_type` are common fields. The docs do not say whether UserPromptSubmit sends them.

### Cited Findings
- Command hooks get the JSON on stdin; HTTP hooks get it as the POST body: "For command hooks, this JSON arrives via stdin. For HTTP hooks, it arrives as the POST request body." — H:728
- The event's own addition is `prompt`: "In addition to the common input fields, UserPromptSubmit hooks receive the `prompt` field containing the submitted text." — H:1494
- Pasted text arrives expanded in place: "Pasted content that collapsed to a `[Pasted text #N]` placeholder arrives expanded in place." In sessions that mark pasted text, it sits between `<pasted_content id="…">` and `</pasted_content id="…">` lines, "so account for those lines if your hook parses the prompt." — H:1494
- Extra field: "UserPromptSubmit hooks also receive `session_title` when the session has a custom title" — H:1496. Meaning per H:1265: present when a custom title is set (`--name`, `/rename`, a hook's `sessionTitle`, or SDK `renameSession()`). A generated title is not a custom title and does not appear (H:1267).
- Official example (the full shape the docs show for this event) — H:1498-1507:
  ```json
  {
    "session_id": "abc123",
    "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
    "cwd": "/Users/...",
    "permission_mode": "default",
    "hook_event_name": "UserPromptSubmit",
    "prompt": "Write a function to calculate the factorial of a number"
  }
  ```
- Common input fields table (H:730-739), each with the doc's description:
  - `session_id`: "Current session identifier"
  - `prompt_id`: "UUID identifying the user prompt currently being processed... Absent until the first user input"
  - `transcript_path`: "Path to conversation JSON." It is written asynchronously and "may not yet include the current turn's most recent messages when a hook fires."
  - `cwd`: "Current working directory when the hook is invoked"
  - `scratchpad_dir`: path to the session scratchpad. "Absent when the session has no scratchpad or the temp directory is unavailable. Requires Claude Code v2.1.257 or later"
  - `permission_mode`: `"default"`, `"plan"`, `"acceptEdits"`, `"auto"`, `"dontAsk"`, or `"bypassPermissions"`. "Not all events receive this field. Check the JSON example in each hook event section." The UserPromptSubmit example (H:1503) includes it.
  - `effort`: object with `level`. "Present for `PreToolUse`, `PostToolUse`, `Stop`, `SubagentStop`, and other events with a tool-use context, on models with effort." UserPromptSubmit is not named — H:738
  - `hook_event_name`: "Name of the event that fired"
- `agent_id` and `agent_type` (H:741-746): "tell your script which agent a hook fired in, such as a subagent, an in-process teammate, or the agent you chose with `--agent`." `agent_type` is "Present when the session uses `--agent` or the hook fires inside a subagent."
- `model` is not sent: "Only SessionStart hooks can receive a `model` field" (H:748). "There is no `$CLAUDE_MODEL` environment variable" (H:750).
- Slash commands arrive as typed: "When the prompt is a skill or custom command you typed, such as `/deploy staging`, the hook receives that line as you typed it rather than the expanded skill content." (H:1509). To match on the command's name or arguments use UserPromptExpansion, which adds `expansion_type`, `command_name`, `command_args`, `command_source` and the original `prompt` (H:1563; example H:1566-1577).
- The hook receives no list of skills, so a router must keep its own skill index. This is an inference from the field list above, not a quote.

### Inferences
- The router sees the raw prompt text only. Since `transcript_path` may lag the current turn (H:734), the hook should not depend on it for the current prompt. It has `prompt` for that.
- Skill invocation by hand (`/name`) is already explicit, so the router can skip lines starting with `/`. Whether to skip is a design choice; the docs only say the hook sees the raw line.

### Gaps
- Docs do not say whether `agent_id` / `agent_type` / `effort` appear on UserPromptSubmit input. The only UserPromptSubmit example omits them (H:1498-1507). Fix: log stdin from a real run before relying on them.
- Maximum prompt size passed in `prompt`: not in the saved docs.

## 2. Every output it can return

### Takeaway
Two ways to add context on exit 0: plain-text stdout, or JSON `hookSpecificOutput.additionalContext`. Both are injected as a system reminder next to the prompt. Block with exit 2, or with exit 0 plus JSON `decision: "block"`. Each context string is capped at 10,000 characters. Over the cap, Claude gets a file path plus a 2,000-character preview.

### Cited Findings
**Ways to add context (exit 0)**
- "There are two ways to add context to the conversation on exit code 0: **Plain text stdout**: Claude Code adds stdout it treats as plain text to Claude's context. **JSON with `additionalContext`**: use the JSON format below for more control." — H:1515-1518
- How Claude sees it: "Neither channel produces a visible transcript entry. Plain stdout and the `additionalContext` value are each injected as a system reminder that starts with the hook's name; Claude reads both. To confirm delivery, check the debug log." — H:1520
- Generic mechanics: "Claude Code wraps the string in a system reminder and inserts it into the conversation at the point where the hook fired. Claude reads the reminder on the next model request, but it doesn't appear as a chat message in the interface." — H:1113. For this event: "alongside the submitted prompt" — H:1129.
- Plain stdout is context for this event only because it is on the exception list: "The exceptions are `UserPromptSubmit`, `UserPromptExpansion`, `SessionStart`, and `PostModelSwitch`, where Claude Code adds plain-text stdout as context that Claude can see and act on. On those events, Claude Code doesn't add stdout it failed to parse." — H:814. Same in G:599.
- Placement is strict. JSON shape (H:1534-1545): `additionalContext` goes inside `hookSpecificOutput` with `"hookEventName": "UserPromptSubmit"`. G:643 says: "Nest `additionalContext` inside `hookSpecificOutput`; if you place it at the top level of the JSON, Claude Code silently ignores it." G:1061: ignored with no error. Debug-log string to search: `Hook JSON output had unrecognized keys` (G:1061).
- Doc inconsistency: the H:1528 field table lists `additionalContext` in the same table as top-level `decision`/`reason`, but the JSON example (H:1538-1540) and G:643 nest it. Follow the nested form.
- Multiple hooks: "When several hooks return `additionalContext` for the same event, Claude receives all of the values." — H:1134. Hooks for one event "run in parallel" (H:398), so order between them is not defined in the docs.
- Tag handling: "If your string contains a `<system-reminder>` or `</system-reminder>` tag, Claude receives the string with that tag's `<` replaced by `&lt;`." — H:1136

**Size limits**
- "A hook's `additionalContext`, `systemMessage`, and `initialUserMessage` strings, and its plain stdout, are capped at 10,000 characters" — H:1050. Each JSON string is measured on its own; plain stdout is measured whole (H:1052).
- Over the limit: "Claude Code saves the output to a file in the session directory and replaces it with the file path and a preview of up to the first 2,000 characters." "Claude Code doesn't ask Claude to read the file, so keep anything Claude must always see within the cap." "this cap has no setting or environment variable to raise it." — H:1053-1054; also H:1138.

**Phrasing guidance from the docs (matters for a router)**
- "Write the text as factual statements rather than imperative system instructions. Phrasing such as 'The deployment target is production' or 'This repo uses `bun test`' reads as project information. Text framed as out-of-band system commands can trigger Claude's prompt-injection defenses, which causes Claude to surface the text to you instead of treating it as context." — H:1148
- Persistence: "Claude Code saves the injected text in the session transcript. For mid-session events like `PostToolUse` or `UserPromptSubmit`, when you resume with `--continue` or `--resume`, Claude Code replays the saved text rather than re-running the hook for past turns" — H:1150.
- Static rules belong elsewhere: "For instructions that never change, prefer CLAUDE.md." — H:1146

**Block**
- Exit 2 blocks the prompt: table row "`UserPromptSubmit` | Yes | Blocks the prompt, so it never reaches Claude" — H:993. Message is stderr: "A hook that blocks by exiting 2 routes the same way as `reason`: the block message shows the stderr text to the user, and it isn't added to context." — H:1532
- JSON block fields (H:1524-1530):
  - `decision`: `"block"` stops the prompt before it reaches Claude. "Omit to allow the prompt to proceed". `"block"` is the only value (H:1185).
  - `reason`: "Shown to the user when `decision` is `"block"`. Not added to context"
  - `additionalContext`: "String added to Claude's context alongside the submitted prompt."
  - `sessionTitle`: "Sets the session title. Use to name sessions automatically based on the prompt content"
  - `suppressOriginalPrompt`: "If `true` when the hook blocks the prompt, leaves the prompt text out of the block message." Nested in `hookSpecificOutput` (H:1542, H:1549). Works "whether the hook blocks with `decision: "block"` or by exiting 2" (H:1549).
- A blocked prompt's text still lands on disk: "By default the block message shown to the user ends with `Original prompt:` followed by the submitted text, and Claude Code writes that message to the session's transcript file on disk." — H:1549. "a blocking hook isn't a way to keep a secret off disk" — H:1551.
- Cannot rewrite the prompt: "`UserPromptSubmit`: can't replace the prompt; it only injects `additionalContext` alongside it" — H:1177.
- Universal JSON fields (H:1062-1068): `continue` (default `true`; "If `false`, Claude stops processing entirely after the hook runs. Takes precedence over any event-specific decision fields"), `stopReason`, `suppressOutput` ("Has no effect"), `systemMessage`, `terminalSequence`. H:3977 (prompt hooks, UserPromptSubmit named): block ends the turn "regardless of `continue`".
- Allowed handler types on this event: all five (`command`, `http`, `mcp_tool`, `prompt`, `agent`) — H:3873-3886. A `prompt` hook's `ok: false` on UserPromptSubmit "the turn ends and the reason appears as a warning line" (H:3977). A prompt hook returns only ok/reason/impossible (H:3956-3970), so it can block but cannot add context. Use a command hook for the router tell.
- No matcher: "`UserPromptSubmit`... no matcher support | always fires on every occurrence" — H:311. A matcher cannot filter by prompt text. The filtering has to be in the script.
- `if` never runs here: "Only evaluated on tool events... On other events, a hook with `if` set never runs" — H:413. Do not put `if` on a UserPromptSubmit hook.

**Exit codes**
- Exit 0 = success; JSON fields apply (H:782). Exit 2 = blocking (H:783). Any other exit = non-blocking error; the action goes ahead (H:784), unless `onFailure: "block"` is set.
- Table H:788-792, stdout vs exit code:
  - JSON that passes validation: exit 0 = fields apply; exit 2 = block, fields cannot override the block; other = "Claude Code ignores the exit code, and the fields alone decide."
  - JSON that fails parse or validation: exit 0 = non-blocking error; exit 2 = blocking error with stderr as the reason; other = non-blocking error.
  - Plain text or nothing: exit 0 = success; exit 2 = blocking error with stderr as reason; other = non-blocking error, notice shows first line of stderr.
- Exit 2 also blocks "even when your hook prints JSON" (H:824-827).
- Plugin special case: "a plugin's `UserPromptSubmit` hook: when your hook exits 2 with nothing on stdout and its stderr says a file is missing, such as `No such file or directory`, Claude Code treats the run as a non-blocking error." — H:798. This is the doc's safety valve for a broken plugin path.
- Choose one approach: "either use exit codes alone for signaling, or exit 0 and print JSON for structured control" — H:1046.

**stdout vs stderr**
- stdout on exit 0: plain text becomes context (H:814); JSON is parsed. "Claude never sees stderr from a hook that exits 0." — H:816.
- stderr on exit 2: shown to the user as the block message, not added to context (H:1532).
- JSON detection rules (H:808-812): stdout counts as JSON only when it is one JSON object, one line or several, with nothing else but whitespace. Output not starting with `{` is plain text. A JSON array or quoted string is plain text. "Anything else that starts with `{` and ends with `}` but isn't valid JSON: a parse failure." On this event, an unparseable object is not added as context (H:814).
- "Print nothing but the JSON object to stdout... other text there, such as a line your shell profile echoes at startup, keeps Claude Code from reading the object as JSON" — H:1048. Debug-log string: `Hook output does not start with {` (G:1048). Fix: guard profile `echo` with `[[ $- == *i* ]]` (G:1050-1055).

### Inferences
- A router that tells (and does not gate) should exit 0 and print one JSON object with only `hookSpecificOutput.additionalContext`. Reasons: exit 0 + JSON is the documented structured path (H:806), and the nested field is required (G:643). Plain stdout would also work but gives less control and is more fragile against stray stdout lines.
- Keep the tell short and phrased as fact (e.g. "Skills that match this prompt: X, Y") given H:1148 and the 10,000-character cap (H:1050).
- For a router that never blocks, do not use exit 2. A bug that exits 2 would reject the user's prompt (H:993).

### Gaps
- Whether Claude actually follows the tell is model behavior, not specified in the docs. Fix: test with real prompts and read the transcript or debug log (H:1520).
- Exact system-reminder text wrapper is not shown beyond "starts with the hook's name" (H:1520).

## 3. Errors, timeouts, bad JSON: does the prompt still go through? Default timeout

### Takeaway
Yes. By default every failure (crash, other exit code, bad JSON, timeout, cannot start) lets the prompt through, without the hook's context. Only exit 2, JSON `decision: "block"`, or `onFailure: "block"` stops it. The default timeout on UserPromptSubmit is 30 seconds for command/http/mcp_tool hooks.

### Cited Findings
- Default timeout: "Claude Code lowers the `command`, `http`, and `mcp_tool` default to 30 on `UserPromptSubmit`, `PreModelSwitch`, and `PostModelSwitch`" — H:414. Base defaults: "600 for `command`, `http`, and `mcp_tool`; 30 for `prompt`; 60 for `agent`" (H:414). Event section: H:1480. G:951 repeats it.
- Why it matters: "Because this hook runs before every prompt and blocks model processing until it completes, a stuck hook stalls the session. If your hook needs more time, set the `timeout` field in the hook entry." — H:1480. `timeout` is in seconds ("Seconds before canceling", H:414).
- Timeout behavior: "a `UserPromptSubmit` command, HTTP, or MCP tool hook that reaches its timeout is canceled and its output, including any `additionalContext`, is discarded. The prompt still reaches Claude without that context." Also: "The transcript shows a notice naming the hook, the timeout that fired, and that the output was discarded." — H:1482. Exception: command hook with `async: true` (timeout not enforced, H:414, H:4082).
- Fail closed option: "To block the prompt instead, set `onFailure: "block"` on a command or HTTP hook." — H:1482. Requires Claude Code v2.1.295 or later (H:447, H:904). It applies to command and http hooks (H:904). H:949: "a `UserPromptSubmit` failure blocks the prompt."
- What counts as a failure (H:941-947): cannot start (script missing); exit code other than 0 or 2 ("even if it printed JSON that allows the action"); HTTP error; timeout; invalid output ("the JSON output can't be parsed or fails schema validation"). "Plain-text stdout from a command hook isn't a failure."
- Bad JSON: "Non-blocking error. The notice carries the parse or validation message" (H:791). "When your hook exits 0 but prints JSON that can't be parsed or fails schema validation, the action goes ahead unless the hook is one whose failure blocks the action." — H:806. Notice format is `<hook name> hook error` (H:784).
- Exit 1 trap: "Exit code 1 without valid JSON output is a non-blocking error unless the hook is one whose failure blocks the action, even though 1 is the conventional Unix failure code." — H:873. Notice text: `Failed with non-blocking status code:` + first line of stderr (H:853-859).
- Hook script path missing: "a mistyped path in `settings.json` means the hook never runs"; the notice carries the shell's `No such file or directory` (H:861-869).
- Esc: "If you press `Esc` or interrupt the session while hooks are still checking a prompt, the check stops and the prompt doesn't reach Claude. Text you typed at the terminal returns to the prompt input, and the hooks check it again when you resend it." — H:1488. If a hook blocks at the same moment, the prompt stays blocked (H:1490).
- Agent SDK callback hooks differ: a timeout there "blocks the prompt with a message naming the hook and the timeout" (H:1484). This does not apply to settings-file command hooks.
- Background-process trap: the hook must print its output before starting any background process and redirect that process's stdout/stderr (H:883-885, written for PreToolUse; the doc says "a hook that isn't async").
- Debug: `claude --debug-file /tmp/claude.log`, or `/debug` mid-session (G:1074). From v2.1.296 each command hook on UserPromptSubmit leaves a line like `Hooks: ... finished with status 0 (31ms)`, or `timed out after <N>ms`, `cancelled`, `moved to the background`, `failed to start` (H:4240).
- Workspace trust: in an interactive session, hooks from every settings file, including `~/.claude/settings.json`, are held back until you accept the trust dialog for the folder (H:4175). In `-p` or SDK sessions the folder is treated as trusted (H:4176).

### Inferences
- A skill router is advisory, so fail-open (the default) is the right behavior: a broken router should not stop prompts. Keep `onFailure` unset. The docs warn that fail-open means a broken hook is silent apart from the transcript notice (H:869), so check the notice on first run.
- Keep the script fast. 30 seconds is the hard ceiling; a keyword/index lookup should finish in milliseconds. An LLM call inside the hook would add latency to every prompt (H:1480).

### Gaps
- Whether a timed-out hook's partial stdout is used: the docs say output is "discarded" (H:1482), so treat it as not used.
- Behavior when two UserPromptSubmit hooks disagree (one blocks, one adds context): not specified for this event in the saved docs. Fix: test, or keep one hook per concern.

## 4. Exec form vs shell form; where hooks are configured; which wins; restart needed?

### Takeaway
Exec form (`command` + `args`) spawns the program directly with no shell. Shell form (no `args`) goes through `sh -c`. Hooks live in user, project, local, managed, plugin, skill and subagent locations, and entries merge rather than override, so all matching hooks run. Edits are normally picked up without a restart.

### Cited Findings
- Exec form: "A command hook runs as exec form when `args` is set, and shell form when `args` is omitted." — H:451. "Claude Code resolves `command` as an executable on `PATH` and spawns it directly with `args` as the argument vector. There is no shell, so each `args` element is one argument exactly as written... No shell tokenization happens on any platform." — H:453. Placeholders like `${CLAUDE_PLUGIN_ROOT}` are substituted into `command` and each `args` element (H:453).
- Shell form: "The `command` string is passed to a shell: `sh -c` on macOS and Linux, Git Bash on Windows, or PowerShell when Git Bash isn't installed." — H:455. Use it for pipes, `&&`, redirects, globs.
- Docs recommendation: "Set `args` whenever the hook references a path placeholder" (H:451); "Prefer exec form for any hook that references a path placeholder. In shell form, wrap each placeholder in double quotes." (H:602).
- `shell` field "Ignored when `args` is set" (H:446).
- Example exec form: `{"type": "command", "command": "node", "args": ["${CLAUDE_PLUGIN_ROOT}/scripts/format.js", "--fix"]}` — H:463-468. Project example with `"args": []` — H:608-625 (empty `args` switches to exec form; G:998).
- Windows exec form needs a real executable (not `.cmd`/`.bat`) — H:459.
- Path variables: `${CLAUDE_PROJECT_DIR}`, `${CLAUDE_PLUGIN_ROOT}`, `${CLAUDE_PLUGIN_DATA}` — H:589-591. `cwd` in the input follows Claude into worktrees; `${CLAUDE_PROJECT_DIR}` stays at the session start root (H:595-598).
- Locations table (H:241-249): `~/.claude/settings.json` (all projects, not shareable); `.claude/settings.json` (single project, committable); `.claude/settings.local.json` (single project, gitignored); managed policy settings (org-wide); plugin `hooks/hooks.json` ("When plugin is enabled"); skill frontmatter; subagent frontmatter.
- Which wins: "Hook entries merge across settings levels rather than replacing each other: user, project, and local settings add their own hooks without removing managed ones" — H:266. Matching hooks "run in parallel" (H:398). Same handler defined in more than one settings file "runs once. A plugin's or skill's copy of the same handler stays separate." — H:400. When a plugin is enabled, "its hooks merge with your user and project hooks" (H:629).
- Only precedence rule stated is for the off switch: `disableAllHooks` is read "after settings precedence applies, so a `"disableAllHooks": false` in a project's `.claude/settings.json` overrides a `true` in your user settings"; managed hooks can only be disabled from managed settings (H:712-714). `allowManagedHooksOnly` blocks "Your user, project, local, and plugin hooks" (H:259). `/hooks` menu is read-only and labels each hook's source (H:702).
- Restart: "Direct edits to hooks in settings files are normally picked up automatically by the file watcher." (H:716, G:835). Fallback: "If they haven't appeared after a few seconds, the file watcher may have missed the change: restart your session to force a reload." (G:1010). D:71: settings edits take effect "after a brief file-stability delay... You don't need to restart."
- Plugin hooks and plugin subagents: plugin subagents ignore `hooks` frontmatter (S:234), but a plugin's own `hooks/hooks.json` hooks apply whenever the plugin is enabled (S:236).
- Cloud sessions "don't read your local `~/.claude/settings.json`." — H:251.

### Inferences
- User-level `~/.claude/settings.json` is the fit for a router that should apply in every project. A project's `.claude/settings.json` can still add its own UserPromptSubmit hooks, and both run. Risk of two routers telling Claude twice; guard by having one router only.
- Use exec form with an absolute or `${CLAUDE_PROJECT_DIR}` path so that paths with spaces (Jackson's home path has none, but plugin dirs do) are not shell-parsed.

### Gaps
- `settings.md` (settings precedence page) is not saved, so conflict resolution for non-hook settings is not available here. Fix: fetch `https://code.claude.com/docs/en/settings.md` before relying on it.
- Plugin hooks reload behavior without restart: not stated in the saved docs. Fix: test, or restart.
- Whether the same handler in user and project settings counts as "the same" (dedupe, H:400) when only paths differ: not specified.

## 5. Does it fire on prompts Claude Code starts on its own, and inside subagents?

### Takeaway
Yes for self-started turns: scheduled tasks and `/loop` iterations, background subagents reporting back, and messages from other sessions all fire it. For a subagent's own work, the docs say settings/plugin hooks run inside subagents and tool events fire there, but they never say UserPromptSubmit fires for a subagent's prompt.

### Cited Findings
- "`UserPromptSubmit` hooks don't fire only on prompts you type. Claude Code also runs them on: A session-scoped scheduled task firing, including a `/loop` iteration; A background subagent reporting back to the session that started it; A message another session sends to your main conversation" — H:1474-1478. Table row: "Also fires on turns Claude Code starts on its own" — H:35.
- Subagents in general: "Hooks from settings files, managed policy settings, and plugins also run inside subagents. When a subagent calls a tool, tool events such as `PreToolUse` and `PostToolUse` fire the same configured hooks as in the main conversation, and the input carries the `agent_id` and `agent_type` common input fields that identify the subagent." — H:255. Same in S:751-753 (names `PreToolUse`, `PostToolUse`, `SubagentStart`, `SubagentStop`; does not name UserPromptSubmit).
- Subagent start context: SubagentStart `additionalContext` goes "at the start of the conversation, before the first prompt" (H:1128). That event is where to inject context for a subagent.
- Per-turn cadence: UserPromptSubmit is listed as "per turn" (H:24).
- Slash commands: UserPromptSubmit receives the typed line, not the expanded skill (H:1509). If the hook blocks, the command "doesn't run" (H:1509).
- Self-started turns carry whatever prompt text Claude Code supplies; the docs do not describe its content (see Gaps). A router that pattern-matches prompt text will see these as prompts too.

### Inferences
- The router will run on `/loop` iterations and background-subagent report-backs too. A skill suggestion on a "subagent finished" message is probably noise. Guard: check the prompt shape, or cache by `session_id` and `prompt_id` (`prompt_id` is "UUID identifying the user prompt currently being processed", H:733).
- Whether a Task-tool subagent's initial prompt triggers UserPromptSubmit is not documented. Do not design for a skill tell inside subagents using this event. SubagentStart is the documented injection point (H:1128).

### Gaps
- No quote says UserPromptSubmit does or does not fire for a subagent's initial prompt. Fix: log `agent_id` / `hook_event_name` from a hook while spawning a subagent in a test session.
- Text content of self-started prompts (what `prompt` holds for a `/loop` tick or cross-session message): not in the saved docs. Fix: log stdin during a `/loop` run.

## 6. Can output reach the user as well as Claude? `systemMessage`

### Takeaway
Yes. `systemMessage` is a universal JSON field, "Warning message shown to the user." Context for Claude goes in `hookSpecificOutput.additionalContext`, which is not shown in the transcript. The docs do not say UserPromptSubmit discards `systemMessage`, unlike several other events that say so.

### Cited Findings
- Exact field: `systemMessage` | default none | "Warning message shown to the user. In Agent SDK and `--output-format stream-json` output, it can arrive as an `SDKInformationalMessage`" — H:1067.
- Purpose statement: "To surface a message to the user on any platform, return `systemMessage` in JSON output. Some events discard it or deliver it elsewhere, and each event's section says so." — H:724. Also H:1058: "Every event accepts them, but some events discard them or deliver `systemMessage` somewhere other than the transcript. Each event's section says so."
- The UserPromptSubmit section (H:1468-1551) contains no sentence saying it discards `systemMessage` or delivers it elsewhere. Events that do say so: Setup (H:1427), InstructionsLoaded (H:1466), MessageDisplay (H:1655), Notification (H:2545), ConfigChange (H:2981), PreCompact (H:3295), PostCompact (H:3314), SessionEnd (H:3578), Elicitation (H:3680). DirectoryAdded with `slash_command` delivers `systemMessage` to Claude as context instead (H:3061, a different event; do not apply it to UserPromptSubmit).
- A successful hook's stdout never reaches the transcript: `suppressOutput` "has no effect... A successful hook's stdout is never shown in the transcript and is recorded in the debug log" — H:1066. G:1067: on success "you see nothing, unless the hook's JSON surfaces something, such as `systemMessage`".
- `additionalContext` is invisible to the user: "doesn't appear as a chat message in the interface" (H:1113); "Neither channel produces a visible transcript entry" (H:1520). Verify by `Ctrl+O` transcript or debug log (G:1065, G:1074).
- `systemMessage` also counts against the 10,000-character cap (H:1050).
- Async hooks: "Unlike a synchronous hook's `systemMessage`, neither field is shown to you" (H:4093). A UserPromptSubmit command hook with `async: true` also delivers context only on the next turn (H:4159), so a router must not be async if it must tell before the agent acts.
- Block messages reach the user: `reason` or exit-2 stderr "Shown to the user" (H:1527, H:1532). `continue: false` with `stopReason`: "Message shown to the user... Claude sees it if the conversation continues" (H:1065), but stops processing (H:1064).
- `terminalSequence` for desktop notification/bell/title, interactive sessions only, ignored in `-p` and Agent SDK (H:1068, H:1094).

### Inferences
- A router can show the user "Routed to skill X" through `systemMessage` while telling Claude through `additionalContext`, in one JSON object. The docs state each field's purpose separately; showing both in one object is a combination, untested here.
- `systemMessage` is not guaranteed on UserPromptSubmit because the event section is silent. Fix: run the hook once with both fields and check the transcript.

### Gaps
- Where exactly `systemMessage` renders for UserPromptSubmit (before the prompt, after): not specified.

## Not in the saved docs
- Settings precedence page (`settings.md`): not saved; only `disableAllHooks` precedence is quoted (H:712). Fix: fetch it.
- Whether UserPromptSubmit fires on a Task-tool subagent's own prompt, and whether its input then carries `agent_id` / `agent_type` (see section 5).
- `effort` presence on UserPromptSubmit input (see section 1).
- What `prompt` contains on `/loop`, scheduled task, background-subagent report-back, and cross-session turns (see section 5).
- Ordering and conflict rules when several UserPromptSubmit hooks (one blocks, one adds context) run in parallel (see section 3).
- Plugin hook reload without restart (see section 4).
- Claude's behavioral response to the injected reminder (model behavior, not documented).
- README note: `../01-hooks-reference.md`, `../02-plugin-packaging.md`, `../03-phrasing-guidance.md` were written from the older 2026-09-24 copies and "have not been rechecked against these" (R:22). Not used here. The older `2026-09-24/` copies are marked out of date (R:20) and were not used.
- The remaining source files (best-practices, goal, features-overview, costs, tools-reference, permission-modes, memory, output-styles) were searched for `UserPromptSubmit`; none mentioned it (grep returned no matches outside hooks.md, hooks-guide.md and the two files cited). `plugins-mods-events.md` and `plugins-mods-reference.md` describe the mods system and `classic.<Event>` handlers (PMR:196); they were searched for UserPromptSubmit and gave no extra facts.

## Verification
All facts above were read this session with line numbers checked in the saved files. The quotes were copied from the file output. H:1520, H:1482, H:1050, H:414, H:255 and H:1474-1478 are the load-bearing ones for the router design. One doc inconsistency is flagged in section 2 (H:1528 vs H:1538 / G:643).
