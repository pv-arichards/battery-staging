# Testing Claude Code hooks: script tests and real-session runs (skill router: UserPromptSubmit names the skill, PreToolUse refuses tools until the skill is called)

Source key (all local files, no web). Line numbers are from `awk`/`grep -n` on the files as saved.
- HOOKS = /Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source/hooks.md (byte-identical to the copy in skill-map-research/sources/, checked with `cmp`)
- GUIDE = .../hooks-build/research/source/hooks-guide.md
- DEBUG = .../hooks-build/research/source/debug-your-config.md
- BEST = .../hooks-build/research/source/best-practices.md
- PERM = .../hooks-build/research/source/permission-modes.md
- TOOLS = .../hooks-build/research/source/tools-reference.md
- SUB = .../hooks-build/research/source/sub-agents.md
- SKILLS = .../pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/sources/skills.md
- TRANSCRIPT = one real saved session file, read only for its shape: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/97f4c101-b091-441f-b128-c0855d7c274b.jsonl (Skill call, hook rows) and 04d85907-7bfd-46ae-b525-c46a18124b24.jsonl (refused tool call). Row numbers below are 0-based row indexes in the file. No personal text copied.
- Saved-copy caveat: README.md says "Refetch before relying on any detail: the docs change" (hooks-build/research/source/README.md, last line). Page fetch time: 2026-11-02 (same README, line 3).

---

## 1. How to run Claude Code non-interactively for a test (print mode, flags, which settings and hooks load)

### Takeaway
`claude -p "prompt"` runs once and exits. The saved docs name the flags below, but the saved folder holds NO copy of the headless page or the CLI-flags page, so exact flag syntax beyond what other pages quote is not in the saved docs. To control which hooks load: `--settings '{"disableAllHooks": true}'` turns hooks off, `--bare` skips hooks, `--setting-sources user` drops project settings, `--safe-mode` drops hooks, skills and plugins. There is no saved flag that loads ONLY a chosen hook file; the nearest saved mechanism is `--settings` (passes a settings file or JSON) plus `--setting-sources`.

### Cited Findings
- "`claude -p "prompt"` runs once and exits, which is how Claude Code ends up in CI jobs, git hooks, and shell loops." — BEST:542
- `--bare` "skips hooks, skills, plugins, MCP servers, and `CLAUDE.md` files, the repo's as well as the machine's"; it "never touches your claude.ai login: auth comes from `ANTHROPIC_API_KEY`, an `apiKeyHelper` in the file you pass with `--settings`, or your cloud provider's credentials." — BEST:546
  - A router test that needs the hooks to RUN therefore cannot use `--bare` (inference from BEST:546; see Inferences).
- "`--append-system-prompt`, `--mcp-config`, and `--settings` pass in whatever the run *does* need, explicitly." — BEST:547
- "`--allowedTools` pre-approves its tools, and `--permission-mode dontAsk` refuses anything else that would have prompted." — BEST:548
- "`--output-format json` gives you a single result object to parse, and `stream-json` with `--verbose` streams events as they happen." — BEST:549
- Example loop from the docs: `claude --bare -p "Migrate $file ..." --allowedTools "Read,Edit,Bash(git add *),Bash(git commit *)" --permission-mode dontAsk --max-turns 20` — BEST:555-558
- Turn hooks off for one run: "pass `--settings '{"disableAllHooks": true}'`, which takes precedence over project and local settings." — HOOKS:712
- "`disableAllHooks` ... can't disable those managed hooks" set by an administrator; only managed-level setting can. — HOOKS:714
- Settings-file edits: hooks merge across levels: "user, project, and local settings add their own hooks without removing managed ones" — HOOKS:266
- Where hooks can live: `~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`, managed policy settings, plugin `hooks/hooks.json`, skill frontmatter, subagent frontmatter — HOOKS:243-249
- Clean-config test: "`CLAUDE_CONFIG_DIR=~/claude-clean/config claude --setting-sources user`" — "turn off project configuration such as `.claude/settings.json`, `CLAUDE.md`, and `.mcp.json`" — DEBUG:113,120
  - Docs warn: first launch shows first-run setup screens again; "Managed settings still apply" — DEBUG:132
- `claude --safe-mode` "launches a session with your customizations disabled, including: CLAUDE.md; Skills, plugins, and hooks; MCP servers ..." and "Safe mode still applies managed hooks and settings policy from your organization." — DEBUG:79-90
- Hooks in `-p` runs: "`-p` or SDK session: Claude Code never shows the dialog and treats the folder as trusted, so hooks committed in a repository's `.claude/settings.json` run in a folder you've never trusted" (interactive sessions hold hooks back until the trust dialog is accepted). — HOOKS:4173-4176
  - Docs advice before scripting `claude -p` over a repo you didn't write: review its `.claude/` settings, use `--bare`, or `--settings '{"disableAllHooks": true}'`. — HOOKS:4178
- Permission default in `-p`: "In Claude Code v2.1.302 or later, `claude -p` ... runs with no permission mode set start in Manual mode ... Calls needing approval are denied unless you approve them with an allow rule, hook, `canUseTool` callback, or `--permission-prompt-tool`." — PERM:98
  - Fixes quoted: `claude -p "Run the test suite and fix any failures" --permission-mode auto` (PERM:110); `--allowedTools "Bash(npm test)"` (PERM:102)
  - Also: `claude -p "run the test suite" --permission-mode dontAsk --allowedTools "Bash(npm test)" "Read"` — PERM:55
- A PreToolUse `deny` holds in every mode: "a hook that returns `permissionDecision: "deny"` blocks the tool even in `bypassPermissions` mode or with `--dangerously-skip-permissions`. `PreToolUse` hooks fire before any permission-mode check, in every permission mode, including `dontAsk`." — GUIDE:972
- In a `-p` run with no one to answer a prompt, a hook's deny reason reaches Claude: "When Claude Code denies the call in a `-p` run where no one can answer that prompt, Claude reads the reason in the tool result instead." (about `permissionDecisionReason`) — HOOKS:1962
- Session id and resume in `-p`: `claude -p --resume <session-id>` resumes; "When you resume with `-p`, Claude Code doesn't restore any other stored permission mode ... pass `--permission-mode` or `--dangerously-skip-permissions` again" — HOOKS:2044, 2078
- A `-p` run kills async hooks at teardown ("outcome `cancelled`"), so only synchronous hooks are safe to assert on in a test: "In non-interactive mode with the `-p` flag, Claude Code kills any async hook still running at teardown" — HOOKS:4086
- `-p` and skills: "Through the Agent SDK or `claude -p`, Claude Code loads only the first skill, with the rest of the line as its arguments." (about typed `/skill` stacking) — SKILLS:699
- Side effect of `--setting-sources` without `user`: skills.md lines 250-256 list it, with bare mode and `--safe-mode`, among sessions that do NOT sync claude.ai skills ("one you start with a `--setting-sources` list that leaves out `user`"). This is about synced skills only; it does not say personal `~/.claude/skills/` skills stop loading — SKILLS:250-256
- `-p` runs: `/plugin` "doesn't run ... Plugins you already installed do load." — .../skill-map-research/sources/install.md:149

### Inferences
- Because `--bare` skips hooks (BEST:546), a "does the hook fire" test must NOT use `--bare`; a "hooks off" control run can use `--bare` or `--settings '{"disableAllHooks": true}'`. Based on BEST:546 and HOOKS:712.
- Test-isolation recipe from saved facts: fresh `CLAUDE_CONFIG_DIR` + `--setting-sources user` (DEBUG:113) + `--settings <file-with-only-the-router-hooks>` (BEST:547) gives a run whose only hooks are the router's, except managed hooks (DEBUG:132, HOOKS:714). Not proven by any saved doc as a combined recipe; it needs a real run to confirm.
- Since `-p` starts in Manual mode and denies calls needing approval (PERM:98), a router test needs `--allowedTools` or a permission mode, or tool calls will be denied for permission reasons and look like router refusals. Fix: allow the test tools explicitly so every refusal in the transcript traces to the hook (compare the hook error string, section 3).

### Gaps
- Exact `--settings` argument forms (file path vs JSON string) other than the JSON string quoted at HOOKS:712: not in the saved docs; the CLI-flags page is linked (`https://code.claude.com/docs/en/cli-reference#cli-flags`) but not saved. Fix: save and read cli-reference.md and headless.md.
- Headless page (`/docs/en/headless`): linked from many lines, not saved. So `--output-format`, `--max-turns`, `--no-session-persistence`, `--session-id`, `--input-format` details are only available as quoted fragments above. Fix: fetch headless.md and cli-reference.md into the sources folder.
- Whether `--bare` still honors hooks passed with `--settings`: not in the saved docs.
- Whether `-p` writes a transcript file under `~/.claude/projects/` by default: not in the saved docs (the saved docs say `transcript_path` is in the hook input, HOOKS:734, but not that `-p` sessions persist). Fix: check a real `-p` run's hook input `transcript_path` and that the file exists.

---

## 2. How to see hook runs and their output (debug flags, logs, transcript entries)

### Takeaway
Three views: (a) the debug log (`--debug-file <path>`, or `--debug` which writes to `~/.claude/debug/<session-id>.txt` and does not print to the terminal), (b) `/hooks` menu for configuration, (c) transcript view `Ctrl+O` and the saved transcript file (hook rows). In a `-p` run with `--output-format stream-json --verbose` hook events can arrive as `hook_response` events (documented for Setup hooks).

### Cited Findings
- "Hook execution details are written to the debug log file. Start Claude Code with `claude --debug-file <path>` to write the log to a known location, or run `claude --debug` and read the log at `~/.claude/debug/<session-id>.txt`. The `--debug` flag doesn't print to the terminal." — HOOKS:4231
- Sample debug lines: `[DEBUG] Hook output does not start with {, treating as plain text` and `[DEBUG] "Hook PostToolUse:Write (PostToolUse) success:\nhook-ran"` — HOOKS:4236-4237
- Timing line (v2.1.296 or later): "each command hook on a tool event, `UserPromptSubmit`, `SessionStart`, `Stop`, and several other events leaves one when it finishes, whatever it printed", format `Hooks: PostToolUse:Write [.claude/hooks/log-write.sh] finished with status 0 (31ms)`; other endings: "`timed out after <N>ms`, `cancelled`, `moved to the background`, or `failed to start`" — HOOKS:4240
- Extra detail: "set `CLAUDE_CODE_DEBUG_LOG_LEVEL=verbose` to see additional log lines such as hook matcher counts and query matching." — HOOKS:4242
- Debug log searches the docs name:
  - `Hook output does not start with {` (profile output ahead of JSON) — GUIDE:1048
  - `Hook JSON output had unrecognized keys` (field at wrong level) — GUIDE:1061
  - `registers none of its hooks` (skill hook limit) — HOOKS:693
  - DEBUG:75: "Start a session with `claude --debug` and trigger the tool call. The debug log records each event, which matchers were checked, and the hook's exit code and output."
- Known-path logging: "`claude --debug-file /tmp/claude.log` ... then `tail -f /tmp/claude.log` in another terminal. If you started without that flag, run `/debug` mid-session" — GUIDE:1074
- Delivery of UserPromptSubmit context is NOT visible in the chat: "Neither channel produces a visible transcript entry. Plain stdout and the `additionalContext` value are each injected as a system reminder that starts with the hook's name; Claude reads both. To confirm delivery, check the debug log." — HOOKS:1520
- Plain-text stdout becomes context on only four events: "The exceptions are `UserPromptSubmit`, `UserPromptExpansion`, `SessionStart`, and `PostModelSwitch`, where Claude Code adds plain-text stdout as context that Claude can see and act on." — HOOKS:814
- "Claude never sees stderr from a hook that exits 0. To read it yourself on events such as `PreToolUse`, enable debug logging." — HOOKS:816
- What the user sees (interactive): `Ctrl+O` opens the transcript view; blocking error shows the block message; non-blocking error shows "`<hook name> hook error` notice with a short explanation, such as the first line of stderr after `Failed with non-blocking status code:`"; success shows nothing — GUIDE:1065-1070
- `/hooks` is "a read-only browser for your configured hooks" labeled by source; does not list skill-frontmatter hooks until the skill is invoked — HOOKS:700-706, GUIDE:985
- Stream output in `-p`: "`systemMessage` ... In Agent SDK and `--output-format stream-json` output, it can arrive as an `SDKInformationalMessage`" — HOOKS:1067. Setup hooks: "With `-p`, a Setup hook's stdout, stderr, and exit code appear in the run's output only as `hook_response` events ... when you launch with `--output-format stream-json --verbose`." — HOOKS:1427
- Confirm hooks ran with `--init-only`: "start with `claude --debug-file <path> --init-only` ... and check the log for the Setup and SessionStart hook entries." — HOOKS:1407
- `onFailure: "block"` exists for command/HTTP hooks: failed or timed-out hook blocks instead of passing. — HOOKS:869, 879, 1482 (names the setting; field table at the "Block the action when a hook fails" section, HOOKS:902)
- Real transcript hook rows (observed, TRANSCRIPT 97f4c101, plus counts across the project's saved sessions): each hook run is saved as a row with top-level `type: "attachment"` and `attachment.type` one of `hook_success`, `hook_non_blocking_error`, `hook_additional_context`, `hook_system_message`, `hook_blocking_error`. Observed fields:
  - `hook_success`: `type, hookName, toolUseID, hookEvent, content, stdout, stderr, exitCode, command, durationMs`
  - `hook_non_blocking_error`: `type, hookName, toolUseID, hookEvent, stderr, stdout, exitCode, command, durationMs` (example: `exitCode: 127`, `stderr` begins `Failed with non-blocking status code: /bin/sh: ...`)
  - `hook_additional_context`: `type, content (a list of strings), hookName, toolUseID, hookEvent`
  - `hook_system_message`: `type, content, hookName, toolUseID, hookEvent`
  - `hook_blocking_error`: `type, hookName, toolUseID, hookEvent, blockingError` (observed only for `Stop` in this project's files)
  - `hookName` pattern: bare event for `UserPromptSubmit` and `Stop` (`"UserPromptSubmit"`), event:matcher for tool events (`"PreToolUse:mcp__ccd_turn__update_plan"`, `"SessionStart:startup"`).
  - For tool events `toolUseID` equals the tool call's `toolu_...` id (seen: PreToolUse and PostToolUse rows share the id of the tool call they fired for).

### Inferences
- A test can grep the debug file for `Hooks: PreToolUse:` / `Hooks: UserPromptSubmit` lines and their status (HOOKS:4240) to prove a hook ran in a real session, independent of what the model said. Needs v2.1.296 or later (HOOKS:4240); check `version` in a transcript row (field exists, e.g. `2.1.309` seen).
- A test can also count `attachment` rows with `hookEvent` = `PreToolUse` and read `exitCode`/`stdout` straight from the file (observed shape above). Observed, not documented in the saved docs.
- Docs say UserPromptSubmit context leaves "no visible transcript entry" (HOOKS:1520) yet the saved file has `hook_additional_context` rows; both can hold: "visible" = on-screen, file = on disk. Treat the file rows as observed behavior, not a documented contract.

### Gaps
- The docs do not define the transcript row schema at all (the `claude-directory` page is linked at HOOKS:1551 but not saved). All row field names above are observed from one Claude Code build (`version` 2.1.309 on the refused-call file). Fix: save claude-directory.md; pin the Claude Code version in each test receipt.
- Whether `hook_started` / `hook_response` stream-json events exist for non-Setup hooks (PreToolUse, UserPromptSubmit): not in the saved docs (only the Setup case at HOOKS:1427). `--include-hook-events` flag: not in the saved docs. Fix: save headless.md ("read-session-metadata" section is linked at HOOKS:1427).
- Whether `--debug` in `-p` mode writes the same file: not in the saved docs. Fix: use `--debug-file <path>`, which the docs say writes to a known path (HOOKS:4231), and confirm on the first run.

---

## 3. Transcript file: location and how skill call, tool call, refused tool call and hook output look

### Takeaway
One JSON object per line in `~/.claude/projects/<working-folder-with-dashes>/<session-id>.jsonl`. A skill call is an assistant row with a `tool_use` block named `Skill` and input `{skill, args}`; its result row says `Launching skill: <name>`. A PreToolUse refusal shows as a `tool_result` row with `is_error: true` whose text starts `PreToolUse:<Tool> hook error: [<hook command>]: <the hook's stderr>`. "Skill called before any other tool" can be tested by walking `tool_use` blocks in file order. Warning: the file lags the live session.

### Cited Findings
- Location: hook input carries `"transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl"` — HOOKS:1501, also HOOKS:760 (`/home/user/.claude/projects/.../transcript.jsonl`)
- Lag warning: "The transcript file is written asynchronously and may lag the in-memory conversation, so it may not yet include the current turn's most recent messages when a hook fires." — HOOKS:734
- Subagent transcripts are separate files: "`~/.claude/projects/{project}/{sessionId}/subagents/`. Each transcript is stored as `agent-{agentId}.jsonl`." — SUB:1154; hook field `agent_transcript_path` (example `.../abc123/subagents/agent-def456.jsonl`) — HOOKS:2611
- PreToolUse hook input (to feed a hook in a script test): `session_id, prompt_id, transcript_path, cwd, scratchpad_dir, permission_mode, hook_event_name, tool_name, tool_input, tool_use_id`, example with `"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "npm test", ...}, "tool_use_id": "toolu_01ABC123..."` — HOOKS:754-773. Required-field detail: "In addition to the common input fields, PreToolUse hooks receive `tool_name`, `tool_input`, and `tool_use_id`." — HOOKS:1754
- UserPromptSubmit hook input: common fields plus `prompt`; example `{"session_id": "abc123", "transcript_path": ".../00893aaf-....jsonl", "cwd": "/Users/...", "permission_mode": "default", "hook_event_name": "UserPromptSubmit", "prompt": "Write a function to calculate the factorial of a number"}` — HOOKS:1498-1506. Also `session_title` when set — HOOKS:1496
- Typed `/skillname` path: the UserPromptSubmit hook "receives that line as you typed it rather than the expanded skill content" — HOOKS:1509. And "a `PreToolUse` hook matching the `Skill` tool fires only when Claude calls the tool, but typing `/skillname` directly bypasses `PreToolUse`. `UserPromptExpansion` fires on that direct path." — HOOKS:1557. So a router gate that waits on a `Skill` tool call needs a decision for the typed-slash case.
- Skill tool exists as a tool name: `| Skill | Executes a skill within the main conversation | Yes |` (the third column is the permission-required column) — TOOLS:52; permission pattern `Skill(deploy *)` — TOOLS:86. PreToolUse matches "any tool name except `EndConversation`" — HOOKS:1735 (the listed built-ins do not name `Skill`, but the matcher is by tool name; HOOKS:1557 confirms `Skill` can be matched).
- Matcher rules: exact name or `|` list when only letters, digits, `_`, `-`, spaces, `,`, `|`; anything else is an unanchored JavaScript regex; `Edit.*` matches `Edit` and `NotebookEdit`; "wrap the pattern in `^` and `$`" for a whole-string match; matchers are case-sensitive (GUIDE:986) — HOOKS:277-283
- Refusal outputs the docs define (what the hook must print so the refusal is real):
  - Exit 2 blocks the tool call; message is stderr — HOOKS:818-822. Example script block and resulting text `PreToolUse:Bash hook error: [${CLAUDE_PROJECT_DIR}/.claude/hooks/no-rm.sh]: Blocked: rm commands are not allowed` — HOOKS:829-849
  - JSON form: `{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "..."}}`; for `"deny"` the reason is "shown to Claude" — HOOKS:1962, 1972-1984. "A hook that blocks by exiting 2 routes the same way as "deny": Claude sees the stderr message as the denial reason." — HOOKS:1968
  - Precedence when several PreToolUse hooks answer: `deny` > `defer` > `ask` > `allow` — HOOKS:1966
  - Exit 1 is NOT a block: "Exit code 1 without valid JSON output is a non-blocking error ... If your hook is meant to enforce a policy, use `exit 2`." — HOOKS:873
  - Exit 2 beats JSON: "Even a `permissionDecision` of `"allow"` doesn't let the action through." — HOOKS:826
- Real file shapes (observed; TRANSCRIPT):
  - Every row has `type`; rows seen: `user`, `assistant`, `attachment`, `system`, `queue-operation`, `last-prompt`, `custom-title`, `agent-name`, `api-request`, `api-request-blob`, `api-request-shape`, `file-history-snapshot`, `cost-state`, `mode`, and others. Common keys on message rows: `parentUuid, isSidechain, uuid, timestamp, userType, entrypoint, cwd, sessionId, version, gitBranch` (`isSidechain` marks subagent rows).
  - User prompt row: `type: "user"`, `message: {"role": "user", "content": "<prompt text>"}` (a string for typed prompts), plus `promptId, permissionMode, promptSource, turnOrigin, turnPosition: {promptIndex, turnIndex}`.
  - Skill call row (97f4c101, row 52): `type: "assistant"`, `message.role: "assistant"`, `message.content` is a list holding the block shown below; the row also carries `requestId, wireToolInputs, effort`, etc.
    ```json
    {"type":"tool_use","id":"toolu_017dhgzQGoctfkRjx36HigxD","name":"Skill","input":{"skill":"prompt-optimizer","args":"<args text removed>"},"caller":{"type":"direct"}}
    ```
  - Skill result row (row 55): `type: "user"`, `sourceToolAssistantUUID` set, `toolUseResult: {"success": true, "commandName": "prompt-optimizer"}`, content block `{"type":"tool_result","tool_use_id":"toolu_017dhg...","content":"Launching skill: prompt-optimizer"}`. Order seen: tool_use row, then `attachment` hook rows (two, rows 53-54), then the tool_result row.
  - Ordinary tool call: assistant block `{"type":"tool_use","id":"toolu_...","name":"Bash","input":{"command":"...","description":"..."}}`.
  - Refused tool call (04d85907, row 57 then row 58): the result is `{"type":"tool_result","is_error":true,"tool_use_id":"toolu_01ATvc...","content":"PreToolUse:Bash hook error: [bash <path to hook script>]: <hook's stderr text>"}`; the row's top-level `toolUseResult` is the string `"Error: PreToolUse:Bash hook error: [bash <path>]: ..."`; `sourceToolAssistantUUID` points at the assistant row. Matches the format in HOOKS:848. In that one case no `hook_*` attachment row sat between the tool_use and the result.
  - Hook rows: see section 2 list (`attachment.type` = `hook_*`).

### Inferences
- Test for "skill called before any other tool": read the file line by line in order; keep rows with `type == "assistant"` and `isSidechain == false`; flatten `message.content` blocks with `type == "tool_use"`; the first such block must have `name == "Skill"` and `input.skill == <expected>`. Pass/fail then does not depend on model prose. Based on the observed shape above (not documented). Guard: read the file only after the `claude -p` process has exited, because of the write lag at HOOKS:734.
- Test for "tool refused until skill called": find the first `tool_result` with `is_error == true` whose `content` starts with `PreToolUse:` and contains the router's refusal text, and check no `Skill` `tool_use` came before its `tool_use_id`; then check a later non-Skill tool call succeeds (`is_error` absent or false) after a `Skill` `tool_result` with `toolUseResult.success == true`. Based on observed shapes.
- Test for the UserPromptSubmit router: read `attachment` rows with `hookEvent == "UserPromptSubmit"`; `hook_additional_context.content` (list) or `hook_success.stdout` holds the injected text naming the skill. Observed shape; the docs only promise injection as a system reminder (HOOKS:1520).
- To confirm the model actually ADOPTED the named skill, compare the router's named skill to the first `Skill` call's `input.skill` — two different facts: hook output delivered (hook row) versus model behavior (Skill row).

### Gaps
- The docs give no schema for `tool_use`/`tool_result` rows, `attachment` rows, or the project-folder naming rule (how `-Users-andre-richardson-Documents-jackson-richards` is built from the working folder). Fix: save claude-directory.md; derive the folder name from `cwd` in the first row and assert it in the test.
- `Skill` tool `tool_input` field names (`skill`, `args`) are NOT in the saved hooks docs (PreToolUse tool_input tables, HOOKS:1779-1953, do not list Skill — I grepped `Skill` in hooks.md and found no tool_input table for it). Only observed in the real file. Fix: feed a hook a real captured Skill PreToolUse payload (capture it with a logging hook, then reuse it as the fixture).
- No saved doc shows a refused-call row for a UserPromptSubmit block (the block message is "written to the session's transcript file on disk", HOOKS:1549, but the row shape is not shown).

---

## 4. Testing a hook script by itself with sample input

### Takeaway
The docs show one method: pipe sample JSON into the script on stdin, then read the exit code with `echo $?`. Output rules (stdout JSON vs stderr plus exit 2) are in the exit-code tables, so a script test can assert exit code, stdout and stderr against those tables.

### Cited Findings
- The documented test: "Your script exited with a non-zero code unexpectedly. Test it manually by piping sample JSON: `echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | ./my-hook.sh` then `echo $?  # Check the exit code`" — GUIDE:993-997
- Input arrives on stdin for command hooks: "Command hooks receive JSON data via stdin and communicate results through exit codes, stdout, and stderr." — HOOKS:720
- Example script that reads stdin and blocks with exit 2: `input=$(cat)`, `command=$(jq -r '.tool_input.command' <<<"$input")`, `echo "Blocked: ..." >&2`, `exit 2` — HOOKS:832-843
- Outcome table (which stdout+exit combinations block): JSON that passes validation + exit 0 = success, fields apply; exit 2 = blocking, stderr is the reason; plain text or nothing + exit 2 = block; any other exit code = non-blocking error (action proceeds) — HOOKS:788-792
- stdout must be one JSON object and nothing else: "Print nothing but the JSON object to stdout." — HOOKS:1048; "Output that doesn't start with `{`, or that starts with `{` and doesn't end with `}`: plain text." — HOOKS:810
- Wrong-level JSON is silently ignored: "`permissionDecision` belongs inside `hookSpecificOutput`, not at the top level" and "the JSON still parses, and Claude Code ignores the misplaced fields without reporting an error." — GUIDE:1037, 1061. So a script test must assert the JSON path `.hookSpecificOutput.permissionDecision`, not just "valid JSON".
- Script setup pitfalls named in the docs: absolute paths or `${CLAUDE_PROJECT_DIR}`; `jq` missing; `chmod +x`; exec form via `"args": []` — GUIDE:998-1004
- Profile noise: hooks run in non-interactive shells but some configs source the profile; anything printed ahead of the JSON breaks it with no error (exit 0). To check: `claude --debug` + search `Hook output does not start with {` — GUIDE:1041-1048. A script test run from an interactive terminal will NOT show this; only a real run does.
- Stop-hook loop guard (not for PreToolUse but the loop pattern the docs test for): check `stop_hook_active`; Claude Code overrides a Stop hook after eight consecutive blocks — GUIDE:1019-1030
- Docs' own disclaimer: "Command hooks execute shell commands with your full user permissions ... Review and test all hook commands before adding them to your configuration." — HOOKS:4169
- Command hooks run "in their own session without a controlling terminal ... can't open `/dev/tty`" — HOOKS:722 (a script that prompts for a tty behaves differently in a real run than in the terminal)
- Env available: `$CLAUDE_PROJECT_DIR` placeholders in commands (HOOKS:4187); `$CLAUDE_EFFORT` (HOOKS:738); `CLAUDE_ENV_FILE` only for SessionStart, Setup, CwdChanged, FileChanged (HOOKS:1390). A script test that sets none of these may pass where a real run fails (inference from those lines).

### Inferences
- Fixture set a router script test can cover from the docs alone: (1) PreToolUse payload for a non-Skill tool with no Skill yet seen, expect exit 2 + stderr (or exit 0 + `permissionDecision: "deny"` JSON); (2) PreToolUse payload for the `Skill` tool, expect exit 0 and no deny; (3) UserPromptSubmit payload, expect exit 0 and either plain stdout or `hookSpecificOutput.additionalContext`; (4) malformed/empty stdin, expect a defined behavior (fail closed means deny: exit 2 — per HOOKS:873, exit 1 would let the tool through); (5) timeout/slow path (see section 5). Built from HOOKS:754-773, 788-792, 1498-1506.
- Since the router must track "has the skill been called yet", state must live in a file keyed by `session_id` (a common input field, HOOKS:732) or be read from `transcript_path` (HOOKS:734, with lag warning). Script tests should simulate both a present and an absent state file. The docs do not say how to hold state; this is a design inference.
- Script-only tests cannot prove: the payload shape the real process sends, profile pollution, timeout behavior, merge with other hooks, or `/skillname` bypass. Those belong to real-session runs (sections 1-3).

### Gaps
- No saved doc shows a documented test harness, test framework or fixture format for hooks beyond the single pipe example (GUIDE:993-997).
- The saved docs do not give the exact `tool_input` for `Skill`; use a captured real payload as the fixture (see section 3 Gaps).
- Whether the hook's working directory in a real run equals `cwd` in the input JSON: HOOKS:735 says `cwd` is the "Current working directory when the hook is invoked"; where the process itself starts is not stated in what I read.

---

## 5. Warnings in the docs about testing hooks (loops, timeouts, restarts)

### Takeaway
Key warnings: a timed-out PreToolUse hook does NOT block (fails open) unless `onFailure: "block"` is set; exit 1 does not block; UserPromptSubmit defaults to a 30-second timeout and a stuck one stalls the session; Stop hooks can loop (8-block cap); settings edits normally reload without restart; hooks run with full user permissions; `-p` runs trust the folder automatically.

### Cited Findings
- Fails open on timeout: "On `PreToolUse`, a timed-out `command`, `http`, or `mcp_tool` hook doesn't block the tool call ... The call continues through the normal permission flow, so don't count on a stalled hook to act as a gate. To block the call when a `command` or `http` hook times out, set `onFailure: "block"`." — HOOKS:879
- Timeout defaults: `command`, `http`, `mcp_tool`: 10 minutes; "lowers this default to 30 seconds for `UserPromptSubmit`, `PreModelSwitch`, and `PostModelSwitch` hooks, and to 10 seconds for `MessageDisplay`"; `prompt`: 30 s; `agent`: 60 s; `SessionEnd`: 1.5 s budget — GUIDE:951-954
- UserPromptSubmit timeout: "Because this hook runs before every prompt and blocks model processing until it completes, a stuck hook stalls the session." Timed-out output (including `additionalContext`) is discarded and the prompt still reaches Claude; "To block the prompt instead, set `onFailure: "block"`." — HOOKS:1480-1482
- Hooks cannot be disabled one by one: "There is no way to disable an individual hook while keeping it in the configuration." — HOOKS:712
- Edits reload automatically: "Direct edits to hooks in settings files are normally picked up automatically by the file watcher." — HOOKS:716. "When you edit `settings.json`, the change takes effect in the running session after a brief file-stability delay ... You don't need to restart." — DEBUG:71. If missed: "restart your session to force a reload." — GUIDE:1010. `/hooks` may need a second run to refresh (DEBUG:73).
- Skill-frontmatter hooks only exist after the skill runs; `/hooks` does not list them before; skill hook limit 1,024 hooks and 16,384 matcher characters per source (v2.1.304+) — HOOKS:693-698, GUIDE:985
- Loop risk named for Stop: "Claude Code overrides a Stop hook after it blocks eight times in a row with no tool call from Claude in between"; raise with `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` — GUIDE:1019-1030. For a PreToolUse gate that always denies until a Skill call, the docs state no equivalent cap in what I read; a denial loop would show as repeated `is_error` rows with the hook error text.
- `SubagentHandback` deny loop: denying it makes Claude Code retry "up to three times" then the subagent ends without a report — HOOKS:1997 (relevant: a router that denies every non-Skill tool could also deny `SubagentHandback` in subagent runs; inference from HOOKS:1995-1997)
- Hooks also fire inside subagents with `agent_id` and `agent_type` in the input — HOOKS:255, 741-746. A router must decide whether subagent tool calls need the Skill first.
- `PreToolUse` does not fire for `@`-referenced files (inserted without a tool call) or `EndConversation` — HOOKS:1741
- Sticky multiple-hook rewrite warning: "When multiple `PreToolUse` hooks return `updatedInput` ... Claude Code doesn't merge the rewrites" — GUIDE:958; precedence deny > defer > ask > allow — HOOKS:1966
- Async hooks: killed at `-p` teardown; completion notices suppressed unless `--verbose` or `Ctrl+O` — HOOKS:4086, 4102
- `PermissionRequest` in `-p`: hooks still run outside `dontAsk`; "a call that no hook decides and nothing else can answer is denied" — GUIDE:956
- Config-failure visibility: "When you set up a policy hook, watch for this notice on its first run, because a mistyped path in `settings.json` means the hook never runs." — HOOKS:869. In the real project files, many hook rows are `hook_non_blocking_error` with `exitCode: 127` ("No such file or directory"), i.e. a hook that never ran while the session carried on (observed; TRANSCRIPT 97f4c101 row 4, and the same pattern for `PreToolUse` rows in e006dc3c...jsonl).
- Plain-stdout-vs-JSON and exit-code rules all assume exit code 0 for "success"; any other code except 2 only warns — HOOKS:784, 851-873

### Inferences
- A fail-closed router (matches the repo's "fail closed" rule in /Users/andre.richardson/Documents/jackson-richards/CLAUDE.md, line "Fail closed") should (a) exit 2 on every error path inside the script, (b) set `onFailure: "block"` on the PreToolUse hook (HOOKS:879) so a crash, missing path or timeout blocks instead of passing, and (c) have a real-session test that breaks the script path on purpose and checks the transcript shows a refusal, not a pass. Combined from HOOKS:873, 879 and the observed 127 rows. Pre-mortem for the plan itself: fails if the matcher is wrong (case-sensitive, GUIDE:986) so the hook never fires, guard: debug-log `Hooks: PreToolUse:<Tool>` line (HOOKS:4240); fails if the transcript is read too early (HOOKS:734), guard: read after process exit; fails if the model is denied every tool including `Skill`, guard: matcher or script allow-list for `Skill` plus a test that a Skill call succeeds.
- Since typed `/skill` bypasses PreToolUse (HOOKS:1557), a test using a typed slash command in the prompt would not exercise the gate. Fix: test prompts in plain words, and test the slash case separately with `UserPromptExpansion` if needed.

### Gaps
- Not in the saved docs: any statement about hooks needing a restart in `-p` mode (each `-p` run is a new process, so a fresh run reads current settings; that is an inference from HOOKS:716 plus "runs once and exits", BEST:542, not a doc statement).
- Not in the saved docs: a hard cap or loop-breaker for PreToolUse denials (see above).
- Not in the saved docs: exact text and stop condition if Claude keeps retrying a denied tool in `-p`; `--max-turns 20` is shown at BEST:558 as a way to bound a run, but the saved docs do not tie it to hook loops. Fix: always pass a turn limit in router tests and assert it was not hit.
- Not in the saved docs: how to run a hook "dry" with a recorded real payload (no replay tool is documented). Fix: log each real payload to a file from a test-only hook, then use those files as script-test fixtures.

---

## Not in the saved docs (summary for the report writer)
- The headless page and CLI-flags page (flags beyond those quoted above: `--output-format` details, `--max-turns` semantics, `--session-id`, `--no-session-persistence`, `--include-hook-events`, how `--settings` takes a file path).
- The `claude-directory` page (transcript JSONL schema, project-folder naming, retention beyond `cleanupPeriodDays` 30-day default for subagent transcripts, SUB:1160).
- The `Skill` tool's `tool_input` schema in hook payloads.
- Any documented hook test framework, replay tool, or CI recipe specific to hooks.
- Whether `hook_started`/`hook_response` stream events exist for PreToolUse and UserPromptSubmit.
