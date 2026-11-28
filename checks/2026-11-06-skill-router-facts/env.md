# Environment facts (2026-11-06)

## 1. Version and path
- `claude --version` -> `2.1.316 (Claude Code)`
- `which claude` -> `/Users/andre.richardson/.local/bin/claude`

## 2. onFailure "block" support
- hooks.md:904: "To block the action instead, set `"onFailure": "block"` on a `command` or `http` hook. Requires Claude Code v2.1.295 or later." (also hooks.md:447 and :499 say "Requires Claude Code v2.1.295 or later")
- Installed 2.1.316 >= 2.1.295 -> supported per docs. Runtime behavior of onFailure NOT tested here.
- hooks.md:1482: a UserPromptSubmit command hook that times out has its output (incl. additionalContext) discarded; onFailure "block" blocks the prompt instead.

## 3. Hooks in /Users/andre.richardson/.claude/settings.json (read via python json; section start lines: Stop 72, PermissionRequest 103, PreToolUse 113, UserPromptSubmit 133, SubagentStop 143, SessionStart 153)
Top-level keys: permissions, model, hooks, worktree, enabledPlugins, extraKnownMarketplaces, outputStyle, effortLevel, advisorModel, voice, skipWorkflowUsageWarning, theme, voiceEnabled
Columns: event | matcher | type | command | timeout | onFailure
- Stop | none | command | node "/Users/andre.richardson/.claude/hooks/claude-notifier-on-stop.js" | none | none
- Stop | none | command | bash "/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/hooks/speak-style-gate.sh" | none | none
- Stop | none | command | bash ".../rubrix/hooks/speak-style-len-backstop.sh" | none | none
- Stop | none | command | bash ".../rubrix/hooks/stop-verify.sh" | none | none
- Stop | none | command | python3 -I /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/check_commands_run.py \|\| printf '{"decision":"block","reason":"check_commands_run.py did not run"}' | 60 | none
- PermissionRequest | none | command | node "/Users/andre.richardson/.claude/hooks/claude-notifier-on-permission.js" | none | none
- PreToolUse | AskUserQuestion | command | node ".../claude-notifier-on-question.js" | none | none
- PreToolUse | Write|Edit | command | /Users/andre.richardson/.claude/rubrix-gates/gauntlet-gate.sh | none | none
- UserPromptSubmit | none | command | node "/Users/andre.richardson/.claude/hooks/claude-notifier-on-prompt.js" | none | none
- SubagentStop | none | command | node ".../claude-notifier-on-subagent-stop.js" | none | none
- SessionStart | "" (empty) | command | "/Users/andre.richardson/.local/state/fnm_multishells/25620_1784638663808/bin/node" "/Users/andre.richardson/.claude/.claude-manager/session-start-tap.js" | none | none
- No hook has onFailure set. No extra keys on any hook.
- `env` keys: none (`env keys: []`; no "env" key at top level). CLAUDE_CODE_STOP_HOOK_BLOCK_CAP set in settings.json env: False. (Not checked in the shell environment or other settings layers.)

## 4. settings.local.json
- `ls -la /Users/andre.richardson/.claude/settings.local.json` -> `No such file or directory`. Does not exist.

## 5. Tools
- `python3 --version` -> `Python 3.14.4`
- `jq --version` -> `jq-1.7.1-apple`
- Note: `timeout` command is not available (`command not found: timeout`).

## 6. claude -p in scratch folder with project hook
- Created /private/tmp/claude-501/router-facts-env/proj/.claude/settings.json:
  `{"hooks":{"UserPromptSubmit":[{"hooks":[{"type":"command","command":"cat >> /private/tmp/claude-501/router-facts-env/ups.jsonl"}]}]}}`
- Ran from inside proj/: `claude -p "reply with the single word ok" --max-turns 1`
- Output: `Warning: no stdin data received in 3s, proceeding without it. If piping from a slow command, redirect stdin explicitly: < /dev/null to skip, or wait longer.` then `ok`; exit=0. No trust or permission prompt.
- ups.jsonl: 1 line written (so the project-level hook ran in -p mode, with the user-level hooks also configured).
- Top-level keys: session_id, transcript_path, cwd, scratchpad_dir, prompt_id, permission_mode, hook_event_name, prompt
- hook_event_name = `UserPromptSubmit`; length of prompt = 29 (matches "reply with the single word ok").
- Tip: pass `< /dev/null` to avoid the 3s stdin wait.

## 7. claude --help
Full output saved: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/claude-help.txt (313 lines). Relevant flags (help lines):
- settings override: `--settings <file-or-json>` (line 228, "Path to a settings JSON file or a JSON string to load additional settings from"); `--setting-sources <sources>` (226, user, project, local)
- debug log: `-d, --debug [filter]` (72); `--debug-file <path>` (75, "Write debug logs to a specific file path (implicitly enables debug mode)")
- output format: `--output-format <format>` (146; text|json|stream-json; only with --print)
- max turns: NOT ESTABLISHED in help: grep -i "turns" on claude-help.txt returned nothing. The flag `--max-turns 1` was accepted without error in step 6, but is not documented in --help.
- permission mode: `--permission-mode <mode>` (151; choices: acceptEdits, auto, bypassPermissions, manual, dontAsk, plan)
- model: `--model <model>` (135; aliases e.g. 'fable', 'opus', 'sonnet')
- also: `--bare` (41) "Minimal mode: skip hooks".
