# Harness audit 2 of 3: hooks, settings, MCP (2026-11-02)

Read-only audit. Labels: [Sourced] = read from a file or command output I opened this session. [Inference] = my reasoning from named sources. [Judgment] = opinion. [Unverified] = not established. "Docs" = `/Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source/hooks.md` (fetched 2026-11-02, README.md in that folder), cited as `hooks.md:LINE`.

## 0. What I opened and what I ran

Opened in full:
- `/Users/andre.richardson/.claude/settings.json` (191 lines). `settings.local.json` does not exist in `~/.claude/`.
- `/Users/andre.richardson/Documents/jackson-richards/.claude/settings.local.json`, `.../pv-arichards/battery-harness/.claude/settings.local.json`, `.../battery-harness/pv-engineering/squire-dashboard/.claude/settings.json`. No `.mcp.json` exists anywhere under the project.
- Every script a settings hook runs: the 5 notifier scripts and all 22 files in `~/.claude/hooks/_lib/`, `session-start-tap.js`, the 3 vault `rubrix/hooks/*.sh` that are wired plus the 5 that are not, both `rubrix/gates/*.sh`, `check_commands_run.py`, `check_named_skills.py`, `harvest_his_words.py`, squire `resume_note.py`, `.githooks/*`.
- `~/.claude.json` mcpServers (key names only; one value is a secret and is not copied), `claude_desktop_config.json`, `~/.claude/remote-settings.json`, `policy-limits.json`, `mcp-needs-auth-cache.json`, `plugins/installed_plugins.json`, `known_marketplaces.json`.
- The active plugin folder set: `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-.../5b5b8580-.../rpm/` (53 plugin folders; hooks.json and plugin.json of each). Read in full: `claude-review-loop/hooks/stop-hook.sh`. Read in part: `harnesskit/hooks/guardrails.sh` (first 60 lines), `agentic-sdlc/scripts/sdlc-guard.mjs` (first 90 lines), `loop-and-gate-foundation/scripts/inject-operating-rules.sh` (first 25 lines).
- Logs: `~/Library/Logs/Claude/main.log` and `mcp.log` and per-server logs; transcripts `~/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/*.jsonl` (parsed for hook attachments and `stop_hook_summary` records); `checks/hook-events.jsonl`; `rubrix/logs/events.log`.
- Docs sections: hook lifecycle, handler fields, exit codes, Stop and UserPromptSubmit decision control, timeouts, onFailure, output-styles.md.

Ran (all read-only, fake input on standard input, nothing written outside my scratch folder `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/d6e835f7-5408-4d63-b45f-cfaead2808ed/scratchpad/`):
- `check_commands_run.py` with 4 fake Stop payloads and once in `--transcript/--message-file` mode.
- `check_named_skills.py` with 2 fake prompts (`/api`, then `/handoff` + `/agentic-council:council`).
- `stop-verify.sh` with 2 fake messages, `speak-style-gate.sh` with 1, `gauntlet-gate.sh` with a non-WLU path (exits before any logging).
- `uv tool list`, `which`, `ls`, `grep`, `python3 -I` log parsers.
Did NOT run: any notifier script (they play sounds and write the signal file), `session-start-tap.js` (writes `active-sessions.json`), `gauntlet-gate.sh` on a WLU path (appends to the vault log), plugin scripts, vault `agentic/rubrix/global/hooks/*`.

## 28 findings (8 high, 12 med, 8 low)

Plain summary [Judgment]: the rules fail for three reasons. (1) The two CLAUDE.md files promise machine enforcement that is not installed. (2) The enforcement that is installed is old Rubrix: it is log-only, contradicts the CLAUDE.md, or can be passed with a stale file. (3) Every tool call, every stop and every app start runs a pile of plugin hooks that fail, which floods the transcript and hides real hook output.

## 1. Hook table

Active set = user settings + the plugin hooks in the Desktop `rpm` folder (transcript evidence: `hookInfos` in `stop_hook_summary` of session d6e835f7 shows these exact commands). "Exists/exec" = script file present and executable. "Fails" = open means the action goes ahead (hooks.md:784). Default timeout 600 s for command hooks, 30 s on UserPromptSubmit (hooks.md:414, 1480).

### 1a. User settings (`/Users/andre.richardson/.claude/settings.json`)

| # | Event | Matcher | Command (line) | Script path | Exists / exec | Timeout | What it does | Can block | Fails |
|---|---|---|---|---|---|---|---|---|---|
| U1 | Stop | none | `node ".../hooks/claude-notifier-on-stop.js"` (L78) | `/Users/andre.richardson/.claude/hooks/claude-notifier-on-stop.js` | yes / yes | 600 default | Writes `claude-signal`, sound/popup (config has taskCompleted "off") | no | open |
| U2 | Stop | none | `bash ".../rubrix/hooks/speak-style-gate.sh"` (L82) | `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/hooks/speak-style-gate.sh` | yes / yes | 600 | Logs "no Bottom line lead" to stderr; blocks only on "Follow-up:" without "Fix:" | yes (one rule) | open |
| U3 | Stop | none | `bash ".../speak-style-len-backstop.sh"` (L86) | `.../rubrix/hooks/speak-style-len-backstop.sh` | yes / yes | 600 | Counts words, prints to stderr over 200 | no (log only) | open |
| U4 | Stop | none | `bash ".../stop-verify.sh"` (L90) | `.../rubrix/hooks/stop-verify.sh` | yes / yes | 600 | Blocks any reply containing the words broker or brocard | yes | open (parse error) |
| U5 | Stop | none (2nd group) | `python3 -I .../battery-harness/tools/check_commands_run.py \|\| printf '{"decision":"block",...}'` (L98) | `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/check_commands_run.py` | yes / no (run via python3, fine) | 60 | Blocks a reply whose shell code block was not run by the agent in that form | yes | closed on crash/missing python; OPEN on timeout (hooks.md:877) |
| U6 | PermissionRequest | none | `node ".../claude-notifier-on-permission.js"` (L109) | `.../hooks/claude-notifier-on-permission.js` | yes / yes | 600 | Sound + popup | no | open |
| U7 | PreToolUse | AskUserQuestion | `node ".../claude-notifier-on-question.js"` (L120) | `.../hooks/claude-notifier-on-question.js` | yes / yes | 600 | Sound + popup | no | open |
| U8 | PreToolUse | Write\|Edit | `/Users/andre.richardson/.claude/rubrix-gates/gauntlet-gate.sh` (L129) | symlink to `.../rubrix/gates/gauntlet-gate.sh` | yes / yes | 600 | In the WLU repo, exit 2 unless `current-plan.md` contains the words Cortex and AGENTS.md | yes (WLU files only) | closed by design (exit 2); grep fallback if `jq` is missing |
| U9 | UserPromptSubmit | none | `node ".../claude-notifier-on-prompt.js"` (L139) | `.../hooks/claude-notifier-on-prompt.js` | yes / yes | 30 | Writes signal + task-start marker | no | open |
| U10 | UserPromptSubmit | none | `python3 -I .../tools/check_named_skills.py`, `onFailure: "block"` (L147-150) | `.../battery-harness/tools/check_named_skills.py` | yes / no (via python3) | 20 | Blocks a prompt naming `/x` that is not a skill; adds file list for named skills | yes | closed (onFailure block, valid since v2.1.295, hooks.md:447) |
| U11 | SubagentStop | none | `node ".../claude-notifier-on-subagent-stop.js"` (L159) | `.../hooks/claude-notifier-on-subagent-stop.js` | yes / yes | 600 | Signal only (config "off") | no | open |
| U12 | SessionStart | "" | `"/Users/andre.richardson/.local/state/fnm_multishells/25620_1784638663808/bin/node" ".../.claude-manager/session-start-tap.js"` (L170) | `/Users/andre.richardson/.claude/.claude-manager/session-start-tap.js` | yes / yes (node path exists today) | 600 | Records session id + pid in `active-sessions.json` | no | open |

### 1b. Project hooks

| # | Owner | Event | Matcher | Command | Exists | Timeout | What it does | Block | Fails |
|---|---|---|---|---|---|---|---|---|---|
| P1 | `battery-harness/pv-engineering/squire-dashboard/.claude/settings.json` L12-22 | SessionStart | startup\|resume\|clear\|compact | `python3 -I "${CLAUDE_PROJECT_DIR}/tools/resume_note.py" start` | yes | 10 | Rebuilds `sq-private/notes/RESUME.md`, tells Claude to read it | no | open |
| P2 | same, L24-34 | SessionEnd | none | `... resume_note.py end` | yes | 10 | Rebuilds then compares to itself | no | open |
| P3 | `.githooks/pre-commit`, `pre-push` (git, `core.hooksPath=.githooks`) | git | - | `tools/check_private.py` | yes / yes | - | Blocks commits/pushes carrying work data | yes (git) | closed |

No hooks in `/Users/andre.richardson/Documents/jackson-richards/.claude/settings.local.json` or `battery-harness/.claude/settings.local.json`.

### 1c. Plugin hooks that run in Claude Code inside the Desktop app (53 plugin folders, 18 hook entries in 9 plugins)

Folder prefix: `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/`. The space in "Application Support" is the root cause of most failures (finding F03).

| # | Plugin (folder) | Event | Matcher | Command as written | Script exists / exec | Timeout | Result in this session [Sourced: transcript d6e835f7] |
|---|---|---|---|---|---|---|---|
| X1 | harnesskit (plugin_01MgtkD7EUHGzX19mqJxqNKw) | SessionStart | all | `${CLAUDE_PLUGIN_ROOT}/hooks/session-start.sh` | yes / yes | 5 | exit 127 every start |
| X2 | harnesskit | PreToolUse | all (every tool) | `${CLAUDE_PLUGIN_ROOT}/hooks/guardrails.sh` | yes / yes | 3 | exit 127, 262 times |
| X3 | harnesskit | PostToolUse | all | `.../hooks/post-edit-lint.sh` | yes / yes | 10 | exit 127, 260 times |
| X4 | harnesskit | PostToolUse | all | `.../hooks/post-edit-typecheck.sh` | yes / yes | 10 | exit 127, 260 times |
| X5 | harnesskit | Stop | all | `.../hooks/session-end.sh` | yes / yes | 10 | exit 127, 89 times |
| X6 | claude-review-loop (...PDDDM4L) | Stop | all | `${CLAUDE_PLUGIN_ROOT}/hooks/stop-hook.sh` | yes / yes | default | exit 127, 89 times (if it ran: blocks stop when `.review-state.json` has needsReview) |
| X7 | loop-and-gate-foundation (...wJGoEjKr) | SessionStart | all | `.../scripts/inject-operating-rules.sh` | yes / yes | default | exit 127 |
| X8 | loop-and-gate-foundation | SessionStart | all | `.../scripts/session-start-hook.sh` | yes / yes | default | exit 127 |
| X9 | agent-protocols (...Qxkez9d) | SessionStart | all | `bash ${CLAUDE_PLUGIN_ROOT}/hooks/session-start.sh` | yes / yes | default | exit 127 |
| X10 | research-superpowers (...VJhtuGhh) | SessionStart | startup\|clear\|compact | `"${CLAUDE_PLUGIN_ROOT}/hooks/run-hook.cmd" session-start` | yes / yes | default | works; injects 2,531 chars |
| X11 | research-superpowers | SessionStart | startup | `... run-hook.cmd drift-check` | yes / yes | default | runs (no output seen) |
| X12 | sdlc-kit (...KEHXDaU) | PostToolUse | Write\|Edit\|NotebookEdit | `python "${CLAUDE_PLUGIN_ROOT}/hooks/post-vault-write.py"` | yes / no | default | exit 127 "python: command not found", 16 times |
| X13 | scaffold (...D57zTZA) | Stop | all | `echo '=== SESSION END ===' ...` | n/a | default | runs; stdout ignored on Stop |
| X14 | scaffold | PostToolUse | Bash | `echo "$CLAUDE_TOOL_INPUT" \| python3 -c ... \|\| true` | n/a | default | no-op [Inference] |
| X15 | scaffold | PostToolUse | Agent | same pattern | n/a | default | no-op [Inference] |
| X16 | scaffold | PreToolUse | Bash | same pattern (danger/secret regexes, prints only) | n/a | default | no-op [Inference] |
| X17 | scaffold | PreToolUse | Write | same pattern | n/a | default | no-op [Inference] |
| X18 | agentic-sdlc (...so85GptW) | PreToolUse | Bash; and Edit\|Write\|MultiEdit\|NotebookEdit | `node "${CLAUDE_PLUGIN_ROOT}/scripts/sdlc-guard.mjs"` | yes / no (via node) | 10 | quoted, so it runs; asks permission for git commit/tag/push, gh release, npm publish; denies edits to sdlc-metadata.yml; fails open (its own header, lines 12-14) |
| X19 | ux-superpowers (...iy64f4Ey) | SessionStart | all | prompt-type hook "Check if UX Superpowers plugin is installed..." | n/a | default 30 | exit 1 "prompt-type hooks are not supported for SessionStart" every start |

Plugins enabled in `settings.json` (`frontend-design`, `figma`, L179-182): neither ships a hooks.json [Sourced: `find` in `plugins/cache/claude-plugins-official/{frontend-design,figma}` found only plugin.json and, for figma, `.mcp.json`]. The 33 CLI-installed plugins in `installed_plugins.json` showed no hook activity in the transcripts [Inference: they are not active].

## 2. Findings

### HIGH

**F01 HIGH. Both CLAUDE.md files promise hook enforcement that is not installed.**
- File: `/Users/andre.richardson/.claude/CLAUDE.md:43`, `:55`, `:31`, `:128`; `/Users/andre.richardson/.claude/settings.json:72-175`.
- Excerpt (L43): `Enforced by Check 9.` (L55): `every never/always becomes machine-enforced so the burden leaves Jackson's shoulders.` (L31): `the braindump-validate hook blocks any missing a REQUIRED section`. (L128): `trip the rubrix Stop hook (rubrix-stop-verify.sh Check 5: code-missing-verify)`.
- Why: [Sourced] settings.json wires 12 handlers and none is `rubrix-stop-verify.sh`, `braindump-validate.sh`, `plan-delivery-gate.sh`, `vv-citation-cross-ref.sh`, `decision-persist-gate.sh`, `broker-invoke-gate.sh`, `canon-lean-gate.sh`, `ask-before-acting-gate.sh`, `current-state-sync-gate.sh`. [Sourced] The vault `agentic/rubrix/global/MANIFEST.md` section 3 still lists them with "Wired? yes". [Sourced] `settings.json.bak` (June 21) had 28 hook entries including all of them; the 2026-06-22 file (`settings.json.bak-rename-20260622-064920`) had 8 handlers; the current file has 12 and dropped the UserPromptSubmit injectors. [Sourced] `~/.claude/hooks/` holds only 3 symlinks to the new Rubrix set; the MANIFEST says the old ones must be symlinked there. [Inference] The model reads "enforced" and relaxes, and nothing catches the slip, so the rules get broken "over and over". This is the single most likely cause of the complaint.
- Fix: choose per rule. Either re-wire the specific gates Jackson still wants (edit `settings.json`, add them under `Stop` and `PreToolUse`), or delete the false sentences at CLAUDE.md L31, L43, L55, L128 and MANIFEST section 3 and say "instruction only". Do not leave "enforced" next to nothing.

**F02 HIGH. `stop-verify.sh` blocks the words the global CLAUDE.md tells the agent to use.**
- File: `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/hooks/stop-verify.sh:25-29`; wired at `/Users/andre.richardson/.claude/settings.json:88-91`.
- Excerpt: `hit=$(printf '%s\n' "$msg" | grep -ioE '\b(broker|brocard)\b' | head -1)` ... `"reason":"SENTINEL: banned dead-name leak detected ... Replace with the canonical Rubrix vocabulary (Cortex/Gauntlet/Sentinel/Senate/Archivist/Prism/Dekko/Tenet)`.
- Why: [Sourced] `~/.claude/CLAUDE.md` L13-17, L35, L161 name `brocard` and the `broker` skill as the live standard. [Sourced] I ran the hook: "The broker skill auto-triggers in WLU" and even "Use a message-broker like Kafka" both returned `decision: block`. [Sourced] It fired once in the saved sessions (`9cd506ed`, `hook_blocking_error`). [Inference] On any WLU turn the agent must either break the CLAUDE.md or trip the hook; a block forces a rewrite, so Jackson sees the first answer and then a second one. A Stop block repeats up to 8 times (hooks.md:2746).
- Fix: remove the `stop-verify.sh` entry (settings.json L88-91). If Rubrix vocabulary is truly retired (memory note "Rubrix deprecated for battery"), then fix CLAUDE.md instead; one side must change.

**F03 HIGH. Plugin hooks from the Desktop plugin store fail on every tool call and every stop.**
- File: `.../rpm/plugin_01MgtkD7EUHGzX19mqJxqNKw/hooks/hooks.json` (harnesskit; no matcher so it hits every tool), also claude-review-loop, loop-and-gate-foundation, agent-protocols (table 1c, X1-X9).
- Excerpt (transcript): `Failed with non-blocking status code: /bin/sh: /Users/andre.richardson/Library/Application: No such file or directory`, `"command": "${CLAUDE_PLUGIN_ROOT}/hooks/guardrails.sh", exitCode 127`.
- Why: [Sourced] the plugin root contains the space in "Application Support"; the commands are written unquoted, so the shell cuts the path at the space. [Sourced] The docs say shell form needs quotes for paths with spaces, or use exec form with `args` (hooks.md:451, 474-477). [Sourced] Counts from the 28 project transcripts: 11,954 non-blocking hook errors (PostToolUse 6,765; PreToolUse 3,323; Stop 1,409; UserPromptSubmit 330; SessionStart 127). Session d6e835f7 alone: 985 (262 PreToolUse, 536 PostToolUse, 178 Stop, 9 SessionStart). Hook scripts exist and are executable, so they would run if quoted. [Inference] Each failure writes a notice and a transcript record (largest transcripts are 55 and 75 MB), so a real hook error is buried in noise and sessions get heavy to resume. Failures are 11-21 ms each, so the cost is noise and bloat, not time.
- Fix: these folders are rewritten by the Desktop app sync, so editing them will be overwritten. In the Desktop app, Plugins: turn off or remove `harnesskit`, `claude-review-loop`, `loop-and-gate-foundation`, `agent-protocols`. [Unverified] Whether the app offers a per-plugin switch for these account-synced plugins; if not, remove them in the Claude web account's plugin list. Report the quoting bug to each plugin author (`"command": "${CLAUDE_PLUGIN_ROOT}/..."` must become `"command": "\"${CLAUDE_PLUGIN_ROOT}\"/hooks/x.sh"` or exec form).

**F04 HIGH. `settings.json` does not control which plugins load, and each app start loads 54 plugin folders and 28 MCP servers.**
- File: `/Users/andre.richardson/.claude/settings.json:179-182` and `~/Library/Logs/Claude/main.log` (2026-11-02 05:28:16).
- Excerpt: `enabledPlugins` has 2 entries (`frontend-design`, `figma`). Log: `mcp_count=23 ... first_assistant=20483ms ... mcp_config=stdio:0/sdk:23/http:0 plugin_dirs=54(initialize) registry_plugins=2 init_mcp=connected:25/pending:2/failed:1 ... init_plugins=60`.
- Why: [Sourced] `settings.json.bak` listed 33 plugin switches; the current file lists 2. [Sourced] `main.log` shows `fetchAccountEnabledPlugins: 53 plugins`, and all 53 live under the app's `rpm` folder, not under `enabledPlugins`. [Sourced] First reply took 8.0, 18.8, 26.2 and 33.0 s on 2026-10-29 and 8.9, 32.6 and 20.5 s on 2026-11-02 (`first_assistant` in the same log lines). [Inference] Trimming `enabledPlugins` felt like a clean-up but did nothing to the 53 account plugins, which are what inject skills, agents, hooks and MCP servers. This is the main "opening the app is a headache" load.
- Fix: manage the 53 in the Desktop app's plugin list (Settings > Plugins, or the account's plugin page), keep only what Jackson uses. Keep `enabledPlugins` for CLI use but do not treat it as the control.

**F05 HIGH. MCP server `plugin:review-mode:review-mode` cannot start and is retried at every launch.**
- File: `.../rpm/plugin_01UQLjTKoAmyM5Q2atwite1W/.mcp.json:2-6` (also copy under `~/.claude/plugins/synced/.../e90db06b-.../.mcp.json`).
- Excerpt: `"review-mode": { "command": "review-mode-mcp", "args": [], "type": "stdio" }`.
- Why: [Sourced] `which review-mode-mcp` returns not found; `uv tool list` prints `No tools installed`; the plugin README says the prerequisite is `uv tool install review-mode-mcp` (README.md of that plugin). [Sourced] Desktop log: `Using MCP server command: review-mode-mcp` then `Failed to connect ... Connection closed` (12 times on 2026-11-01); `~/.claude/mcp-needs-auth-cache.json` lists it. [Sourced] The Claude Code error text is `Executable not found in $PATH: stdio`; [Unverified] why the text names "stdio" instead of "review-mode-mcp"; the missing binary is the established cause. The same plugin also logs `Skipping legacy command "review-mode:review-mode" - name collides with skills/ entry` 91 times.
- Fix: either `uv tool install review-mode-mcp` (uv is at `/Users/andre.richardson/.local/bin/uv`; GUI apps may need that folder on their PATH) or remove the review-mode plugin from the account plugin list. Removing is simpler: the plugin is built for a VS Code extension Jackson does not use [Inference].

**F06 HIGH. `gauntlet-gate.sh` allows almost everything; its plan check is two words in a stale file.**
- File: `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/gates/gauntlet-gate.sh:54-59`; `/Users/andre.richardson/.claude/rubrix-gates/current-plan.md`.
- Excerpt: `if [ -f "$PLAN" ] && grep -q "Cortex" "$PLAN" && grep -q "AGENTS.md" "$PLAN"; then ... exit 0`.
- Why: [Sourced] `current-plan.md` was last written 2026-06-22 and plans "Parent Card Grid" work; it contains both words (6 and 3 matches). [Sourced] `rubrix/logs/events.log`: 263 ALLOW "plan-ok", 3 BLOCK, 1 TEST; last row 2026-07-23. [Inference] Any new WLU edit passes with a plan about a different task; the gate gives a false sense that planning is enforced. It also matches only `Write|Edit` (settings.json L125), so `Bash(cat > *)` (settings.json L11), `sed -i`, or NotebookEdit bypass it.
- Fix: have the gate compare the plan's mtime to the session start or require a plan path containing the current card id; add `Bash` coverage or drop `Bash(cat > *)` from the allow list. If Rubrix is being retired for Battery, remove U8 instead of keeping a gate that cannot catch anything.

**F07 HIGH. The project's own rules (`jackson-richards/CLAUDE.md`) depend on a guard that is not installed.**
- File: `/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md` ("Anything saved or built on gets checked by a separate agent, which leaves a receipt in `checks/`", "Fail closed"); `hooks-build/deep-learn-guard/hooks/hooks.json`; `checks/hook-events.jsonl`.
- Why: [Sourced] deep-learn-guard v0.5 (SessionStart, UserPromptSubmit, PostToolUse `*`, PostToolUseFailure, SubagentStart, Stop plus a prompt-type Stop judge) exists only as source. It is not in `installed_plugins.json` and not in settings. [Sourced] `checks/hook-events.jsonl` has exactly 1 line, a SubagentStart on 2026-09-24. [Inference] "Fail closed", "label every claim" and "receipt or UNCHECKED" are therefore model discipline only.
- Fix: install it as a plugin from `hooks-build/deep-learn-guard/` if Jackson wants it enforced (it uses exec form with `args`, so the space bug does not apply), or state in CLAUDE.md that the guard is not live.

**F08 HIGH. `check_commands_run.py` has no loop guard and can block the reply up to 8 times; it forces a second answer.**
- File: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/check_commands_run.py:125-137, 151-158`; wired at `settings.json:98-99`.
- Excerpt: `def hook_output(data): ... if not shell_blocks(msg): return None ... return {"decision": "block", ...}` (never reads `stop_hook_active`).
- Why: [Sourced] I fed it `stop_hook_active: true` with an unrun `ls -la` block and it still returned `decision: block`. The docs tell hook authors to check `stop_hook_active` (hooks.md:2744) and cap loops at 8 (hooks.md:2746). [Sourced] `bash_commands()` (L74-89) counts only the `Bash` tool; commands run through `mcp__terminal__run_in_terminal` or by a subagent (`isSidechain` skipped) count as "never run". [Sourced] A hook timeout discards output and lets the stop through (hooks.md:877), so "fail closed" is not true for timeouts. [Sourced] A missing `transcript_path` returns a block (tested). [Inference] Any reply that shows an example command in a ```bash fence triggers it, and the block makes Claude write the reply again, so Jackson sees two answers. It has not fired yet in the saved sessions (0 matches for its message text), and it ran in 41 of 89 Stops in this session.
- Fix: add `if data.get("stop_hook_active"): return None` at the top of `hook_output`; count `mcp__terminal__run_in_terminal` and sidechain Bash calls as runs; keep the `|| printf` wrapper.

### MED

**F09 MED. Two Stop hooks "enforce" by printing to stderr that nobody sees; they fire on every turn.**
- File: `.../rubrix/hooks/speak-style-gate.sh:47`, `speak-style-len-backstop.sh:25`; `settings.json:82-87`.
- Excerpt: `printf 'rubrix/speak-style: no "Bottom line:" lead on a %s-word reply - voice style should supply this\n' "$WORDS" >&2`.
- Why: [Sourced] Claude never sees stderr from a hook that exits 0 (hooks.md:816). [Sourced] In session d6e835f7 the gate logged on 89 of 89 Stops and the length check on 35 of 89 (338, 395, 470 words). [Inference] The gate checks for "Bottom line:", a lead Jackson Voice no longer asks for (F10), so it is a 100% false alarm; the length check measures a 200-word cap the style does not state. Their file headers still say they "enforce".
- Fix: delete U2 and U3 (settings.json L80-87), or turn them into `additionalContext` output if Jackson wants the model to see the measurement.

**F10 MED. Output style conflicts with hooks and with the CLAUDE.md files.**
- File: `/Users/andre.richardson/.claude/output-styles/jackson-voice.md:12-26, 34-36, 43`; `settings.json:71`.
- Excerpt: `Every 4th response, run an explicit audit of your recent responses` / `Give confidence (low/medium/high) and what would change your mind` / `Terse, declarative, no filler`.
- Why: [Sourced] The hooks and their comments assume Rubrix Voice (`speak-style-gate.sh:11`, `speak-style-len-backstop.sh:8`, `prism-redundancy-stop.sh:6,36`); the active style is Jackson Voice. The symlink `output-styles/rubrix-voice.md` is unused. [Sourced] The docs say an output style "doesn't guarantee that something always happens"; things that must happen belong in hooks (output-styles.md:18). [Inference] The style asks for a confidence line, a drift check each turn and an audit every 4th reply, while the same style says "terse"; global CLAUDE.md wants `[VV]/[NV]` tags and a vault receipt; project CLAUDE.md wants `[Sourced]/[Inference]` labels. These cannot all be met in one short reply, so something is always "broken".
- Fix: pick one label system and one length rule, write it once in the style, delete the other lines. Remove references to Rubrix Voice from any hook kept.

**F11 MED. `check_named_skills.py` blocks ordinary prompts that contain a slash word.**
- File: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/check_named_skills.py:43, 176-181, 235-238`; `settings.json:147-150`.
- Why: [Sourced] Test: prompt "does the /api route work and is /foo-bar needed" returned `decision: block ... these skills you named cannot be found: /api; /foo-bar`. [Sourced] With two real skills it took 2.75 s (globs every plugin cache folder). [Sourced] A block echoes the prompt into the transcript (hooks.md:1547). [Inference] Any typed "/docs", "/checks", "/health" is rejected; with `onFailure: block` a slow disk (20 s timeout) also rejects the prompt. It has not blocked in the saved sessions (0 matches).
- Fix: only block when the token is the first word of the prompt (a real slash command position); otherwise ignore. Keep the context-adding branch for found skills.

**F12 MED. Rubrix is still wired although the memory notes say it is being replaced by Battery.**
- File: `settings.json:82, 86, 90, 129`.
- Why: [Sourced] memory index: "Rubrix deprecated for battery". [Sourced] 4 of 12 user handlers are Rubrix (U2, U3, U4, U8). [Inference] Old and new systems run side by side and disagree (F02, F09, F10). The vocabulary hooks teach (Cortex, Gauntlet, Sentinel) is the vocabulary the memory says to drop.
- Fix: list each Rubrix piece as migrate or retire, then remove retired entries in one edit. [Judgment] Start with U2, U3, U4.

**F13 MED. Stop blocks produce a visible second answer; there are three block sources.**
- File: U2 pairing rule (`speak-style-gate.sh:52-56`), U4, U5.
- Why: [Sourced] A Stop block keeps the turn going and the reason becomes Claude's next instruction (hooks.md:2806-2815); the first reply stays on screen. [Sourced] `speak-style-gate.sh:3-9` itself says "a block can't un-write text, it re-prompts a whole new answer = double token spend". [Inference] Jackson sees an answer, then a changed answer, which looks like the assistant ignoring or arguing with him.
- Fix: prefer UserPromptSubmit or PreToolUse gates (before-spend); for Stop use `hookSpecificOutput.additionalContext` (hooks.md:2825) when only guidance is needed.

**F14 MED. Plugin PreToolUse/PostToolUse hooks run on every tool call, including MCP and app tools.**
- File: harnesskit hooks.json (no matcher on PreToolUse/PostToolUse); matcher rules hooks.md:277-281.
- Why: [Sourced] transcript shows them firing on `mcp__ccd_turn__update_plan` and `Read`. [Inference] Per Bash call these processes start: 3 harnesskit, 1-2 agentic-sdlc (node, 10 s limit), 2 scaffold python3 = about 6; per Write/Edit about 7 including gauntlet. They are quick (11-100 ms) but add noise.
- Fix: same as F03 (turn the plugins off).

**F15 MED. scaffold hooks do nothing; they depend on an undocumented variable.**
- File: scaffold `hooks.json` (X13-X17).
- Excerpt: `echo "$CLAUDE_TOOL_INPUT" | python3 -c "...print('[DANGER] ...')" 2>/dev/null || true`.
- Why: [Sourced] `CLAUDE_TOOL_INPUT` appears nowhere in the saved docs (0 matches); hooks get JSON on standard input (hooks.md:720). [Sourced] On PreToolUse and Stop, plain stdout goes to the debug log, not to Claude (hooks.md:814). [Inference] The "danger", "branch guard" and "secrets guard" messages never reach anyone, and `|| true` hides the failure. A safety plugin that looks active but is not is worse than none.
- Fix: remove scaffold, or rewrite its hooks to read stdin and exit 2.

**F16 MED. `ux-superpowers` registers a prompt-type hook on SessionStart, which is not supported.**
- File: `.../rpm/plugin_01...iy64f4Ey/hooks/hooks.json`.
- Why: [Sourced] hooks.md:1236 "Only `type: "command"` and `type: "mcp_tool"` hooks are supported" on SessionStart; transcript: `Failed to run: prompt-type hooks are not supported for SessionStart events`.
- Fix: turn the plugin off.

**F17 MED. `sdlc-kit` hook calls `python`, which does not exist on this Mac.**
- File: `.../rpm/plugin_01F8TRKmiNbrR8ibeKEHXDaU/.claude-plugin/plugin.json` (inline hooks).
- Excerpt: `python "${CLAUDE_PLUGIN_ROOT}/hooks/post-vault-write.py"` -> `/bin/sh: python: command not found`.
- Why: [Sourced] `which python` not found (only `/opt/homebrew/bin/python3`, `/usr/bin/python3`); 16 failures on Write in session d6e835f7. The `.py` file is also not executable.
- Fix: turn the plugin off, or ask for `python3`.

**F18 MED. Broad allow rules weaken the gates and prompts.**
- File: `settings.json:11, 30, 32, 39, 24`.
- Excerpt: `"Bash(cat > *)"`, `"Bash(git remote *)"`, `"Bash(gh auth *)"`, `"Read(//Users/andre.richardson/Desktop/ajcode/**)"`.
- Why: [Inference] `cat > *` lets a shell redirect write any file with no prompt and skips `Write|Edit` hooks (F06). `git remote *` includes `set-url`, which changes where pushes go. `gh auth *` includes `gh auth token` (prints the token) and `gh auth logout`. `Read(//.../ajcode/**)` covers all repos and the vault. There is no `deny` and no `ask` list (grep: none).
- Fix: replace with narrow forms (`Bash(git remote -v)`, `Bash(gh auth status)`), drop `cat > *`; add `deny` for secrets paths if wanted.

**F19 MED. Built but not wired: a long list of hooks.**
- Why: [Sourced] Not referenced by any settings file: (a) the 26 scripts in `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/global/hooks/` (ask-before-acting-gate, braindump-validate, brocard-capture-rule-backstop, broker-invoke-gate, canon-lean-gate, council-gate-hook, current-state-ceiling-gate, current-state-sync-gate, decision-persist-gate, gate-debt-block, hook-council-gate, plan-delivery-gate, rubrix-behavior-audit, rubrix-log, rubrix-precompact, rubrix-prompt-inject, rubrix-retry-count, rubrix-rules-engine, rubrix-stop-verify (56,682 bytes), rubrix-todo-gate, rubrix-todo-telemetry, session-memory-gate, session-start-gate, session-start-handoff, sr-completeness-gate, vv-citation-cross-ref); (b) `jackson-dev/rubrix/hooks/`: `prism-redundancy-stop.sh`, `sentinel-vv.sh`, `speak-style-inject.sh`, `speak-style-prompt.sh`, `speak-style-vv-inject.sh`; (c) `~/.claude/hooks/` symlinks `sentinel-vv.sh`, `speak-style-vv-inject.sh`, `stop-verify.sh` (settings points at the vault path, so the symlink is unused); (d) `hooks-build/deep-learn-guard` (F07); (e) `~/.claude/statusline-command.sh` (the `statusLine` key was in the June settings and is gone); (f) `RTK.md` says a hook rewrites commands, `/opt/homebrew/bin/rtk` exists, no RTK hook is in settings; (g) `battery-harness/tools/harvest_his_words.py` (manual tool, by design).
- Fix: decide keep or archive each; move archived ones into `rubrix/deprecated/` so the folder tells the truth.

**F20 MED. The only injection of Jackson's speaking rules was removed; rules now ride on files the model may not weigh.**
- Why: [Sourced] `settings.json.bak-rename-20260622` had two UserPromptSubmit scripts (`speak-style-inject.sh`, `speak-style-prompt.sh`) that put `rubrix/specs/speak-style.md` (3,065 bytes) in context each prompt; the current settings do not. [Sourced] The always-loaded stack is now CLAUDE.md 17,314 B + project CLAUDE.md 2,046 B + memory index 4,420 B + output style 3,520 B (27,300 B, about 6,800 tokens [Inference: 4 chars per token]). [Inference] Rules in a long file near the top lose weight as the session grows; a short per-prompt reminder is cheaper and stronger.
- Fix: if Jackson wants the old behavior, a UserPromptSubmit hook printing 5-8 of his hard rules (under 600 chars) is the smallest fit (plain stdout is added as context on UserPromptSubmit, hooks.md:814).

### LOW

**F21 LOW. SessionStart hook hard-codes a per-shell node path.**
- File: `settings.json:170`. Excerpt: `"/Users/andre.richardson/.local/state/fnm_multishells/25620_1784638663808/bin/node"`.
- Why: [Sourced] the folder `fnm_multishells` holds 2,296 per-shell links; the path exists today. [Inference] When fnm or a cleanup removes it, the hook exits 127 on every start (a visible "hook error"). It is a third-party "Claude Manager" tap that records session ids only.
- Fix: use `node` from PATH or delete the entry if the tool is unused.

**F22 LOW. Allow list clutter.**
- File: `settings.json:4-64`. [Sourced] 61 allow rules; 37 mention playwright-cli; 33 of them are already covered by `Bash(playwright-cli *)` (L18); 10 are one-off literal commands (card ids, element refs such as `e3173`, `f1e2589`). `Bash(python scripts/with_server.py --help)` (L8) cannot match a working command since `python` is absent. [Sourced] `playwright-cli` is not on PATH in my shell [Inference: run via npx or another PATH].
- Fix: delete the 33 covered rules, the 10 literals and L8.

**F23 LOW. Duplicate and unverifiable settings keys.**
- File: `settings.json:184-190, 176-178, 188, 70`. [Sourced] `voice.enabled` (L185) and `voiceEnabled` (L190) both exist; `theme: auto` (L189) also in `~/.claude.json`; `~/.claude/remote-settings.json` sets `"model": "claude-sonnet-5-5"` and the Sonnet default env, while L70 says `"model": "sonnet"`. [Unverified] precedence between remote and user settings (not in the saved docs); `worktree.baseRef`, `skipWorkflowUsageWarning`, `effortLevel`, `voice`, `voiceEnabled` do not appear in the saved docs (grep: 0 matches), so I cannot confirm they do anything in this version.
- Fix: keep one voice key; check each key against the settings reference page (not saved here) before trusting it.

**F24 LOW. `Bash(claude plugin *)` in project local settings.**
- File: `/Users/andre.richardson/Documents/jackson-richards/.claude/settings.local.json:6`. [Inference] Allows plugin install/remove without a prompt. One-off echo rules (L8-9, L11) are dead clutter.
- Fix: narrow to `Bash(claude plugin list)`.

**F25 LOW. Squire project hooks and deny list.**
- File: `battery-harness/pv-engineering/squire-dashboard/.claude/settings.json:3-9, 24-34`. [Sourced] The SessionEnd `end` command rewrites RESUME.md, then checks it against a rebuild of itself (`resume_note.py:119-129`), so it can only fail when `docs/adr/README.md` is missing. [Inference] The deny rules are named `mcp__claude_ai_Slack__*`; the Slack plugin installed here would appear as `mcp__plugin_slack_slack__*` (naming rule hooks.md:357), which the deny list would not match. No Slack tool is connected in this session, so no live risk now.
- Fix: add the plugin-style names to deny; make `end` run `check` without `write`.

**F26 LOW. User Stop and PreToolUse hooks have no timeout.**
- File: `settings.json:76-92, 127-130`. [Sourced] Default is 600 s (hooks.md:414). [Inference] A hung script holds the end of every turn for up to 10 minutes.
- Fix: add `"timeout": 15` to U1-U4 and U8.

**F27 LOW. Duplicate MCP servers.**
- File: see section 5. Context7 is defined twice (Desktop extension "Context7" and plugin `harness-designing`, plus an unused `context7@claude-plugins-official`); three browser-control servers (Control_Chrome, claude-in-chrome, Claude_Browser); Glean is declared in both `~/.claude.json` (http) and `claude_desktop_config.json` (npx mcp-remote@0.1.49). [Inference] Extra tool names for the model to choose between, and two paths to authenticate.
- Fix: keep one per purpose.

**F28 LOW. A secret sits in plain text in `~/.claude.json`.**
- File: `/Users/andre.richardson/.claude.json` `mcpServers.infranodus.env.INFRANODUS_API_KEY` (mode 600; the same value is probably in `.claude.json.backup`). Not copied here.
- Fix: rotate if the file ever left the Mac; move to a keychain-backed launcher if desired.

(Count check: HIGH F01-F08 = 8; MED F09-F20 = 12; LOW F21-F28 = 8; total 28.)

## 3. Load order and cost

Facts from `stop_hook_summary` and hook attachments in session d6e835f7 unless marked.

- App start / session start:
  - Desktop loads 54 plugin folders, 60 plugins, 28 MCP servers (25 connected, 2 pending, 1 failed) before the first reply; first reply 8 to 33 s over recent starts [Sourced main.log].
  - SessionStart hooks: user U12 (tiny); plugins X1, X7, X8, X9, X19 fail; X10 injects 2,531 characters (about 630 tokens [Inference]) and again after each `/clear` or compaction (matcher `startup|clear|compact`); X11 silent. Squire adds P1.
  - Static context, always: CLAUDE.md 17,314 B, project CLAUDE.md 2,046 B, memory index 4,420 B, output style 3,520 B. [Inference] Outside my scope but large: about 480 skill entries and about 120 agent types listed in the system prompt, and 7 MCP servers' instruction blocks (infranodus and figma are long) - roughly 15-20k tokens before any work.
- Per prompt: U9 (node, no output) and U10 (python; 0 bytes normally, about 300 bytes when a skill is named; 2.75 s when it scans plugin folders). No user hook injects rules. Plugins add nothing on prompt right now.
- Per tool call: user hook only for AskUserQuestion (U7) and Write|Edit (U8). Plugin: harnesskit x3 (failing), agentic-sdlc node on Bash/Edit/Write, scaffold python3 on Bash/Write/Agent, sdlc-kit on Write/Edit. Injected context: about 0 bytes from hooks (the 180-byte "now visible in the Browser pane" notes come from the app).
- At stop: 10 handlers per turn (U1-U5, X5, X6, X13, plus 2 internal callbacks). They run in parallel (hooks.md:398); wall time about 170 to 335 ms per turn (stop-verify slowest). Injected context: 0 unless a hook blocks; then the block reason becomes the next instruction.
- Sum of hook-injected context per session: about 2.5 KB at start (plus 2.5 KB per clear/compaction) and about 0.3 KB per skill-naming prompt [Sourced]; the large load is static (CLAUDE.md, memory, style, skills, MCP names).
- Hooks also run inside subagents (hooks.md:255), including this audit.

## 4. Permissions and settings (summary beyond findings)

- `permissions.allow` 61 entries, no `deny`, no `ask`, `additionalDirectories: ["/tmp"]` [Sourced settings.json:2-69]. See F18, F22.
- Rule paths checked: all `Read(//...)` targets and `~/Desktop/wlu-picker-verify/verify-picker-exclusion.sh` exist.
- `outputStyle: "Jackson Voice"` matches `jackson-voice.md` `name:` and has `keep-coding-instructions: true` (valid, output-styles.md:134-142). The conflict is with hook and CLAUDE.md expectations (F09, F10), not with syntax.
- `onFailure: "block"` on U10 is valid; session version is 2.1.309, feature needs 2.1.295 [Sourced hooks.md:447; transcript `version`].
- Duplicates between user and project files: none of the hook keys repeat; `theme`/`voice` duplicate inside user files (F23). `battery-harness/.claude/settings.local.json` excludes the jackson-richards `CLAUDE.md` via `claudeMdExcludes` (L2-4); [Unverified] whether that applies when the working folder is a subfolder; if it does, the project rules do not load there.

## 5. MCP servers

Tool counts are from this session's tool list (names deferred except where marked loaded). Total about 256 MCP tools; about 32 have full definitions in context now, the rest are names only [Inference].

| Server | Source | Starts? | Tools |
|---|---|---|---|
| plugin:review-mode:review-mode | review-mode plugin `.mcp.json` | NO: `review-mode-mcp` not installed (F05) | 0 |
| infranodus | `~/.claude.json` (npx -y infranodus-mcp-server, key in env) | yes | 40 |
| glean_default | `~/.claude.json` http + `claude_desktop_config.json` (mcp-remote) | yes (log: initialize, tools/list OK) | 11 |
| plugin_figma_figma | figma plugin (enabled, settings.json:181) http | yes | 42 |
| plugin_agentic-atlas | synced plugin http | yes | 5 |
| plugin_harness-designing_context7 | synced plugin http | yes | 2 |
| Context7 | Desktop extension (node) | yes (log OK) | 2 |
| Control_Chrome | Desktop extension | yes (log OK) | 10 |
| claude-in-chrome | Desktop | yes | 23 |
| Claude_Browser | Desktop (loaded) | yes | 19 |
| ccd_* group (connectors 3, directory 2, host 7, pr 5, session 7, session_mgmt 20, settings 2, sidebar 13, view 4, window 4, turn 2) | Desktop built-in | yes | 69 |
| terminal, scheduled-tasks, mcp-registry, visualize, Claude_Code_iOS_Simulator | Desktop | yes | 5, 6, 3, 2, 2 |
| two claude.ai connectors (Docs `1a59c906-...`, `7021a193-...`) | account connectors [Unverified which service] | yes | 8, 7 |

Other entries: no `.mcp.json` under the project; `~/.claude.json` project entries have empty `enabledMcpjsonServers`. The "Shadcn UI" server shows only in April logs (removed). Desktop `claude_desktop_config.json` has one server (glean via npx `mcp-remote@0.1.49`; worked).

## 6. Things that make the assistant seem to ignore Jackson

- Stop-hook blocks (U2 pairing rule, U4 dead-name words, U5 unrun commands) each cause a second reply after the first is already shown (F13, F02, F08). [Inference]
- A UserPromptSubmit block (U10) rejects the prompt and shows "Original prompt" in the message (hooks.md:1547), so a normal sentence with "/api" looks ignored (F11).
- Hook errors from plugins appear on nearly every tool call (F03); real hook messages are hard to see among 11,954 notices.
- The log-only hooks (F09) print where only debug logs read, so Jackson and the model both see "no problem".

## 7. What I could not check

- Whether the Desktop app lets Jackson switch off account-synced plugins one by one; the plugin UI was not opened. [Unverified]
- Why Claude Code names "stdio" in the review-mode error (F05). [Unverified]
- Precedence of `remote-settings.json` over `settings.json` and whether `voice`, `voiceEnabled`, `worktree.baseRef`, `skipWorkflowUsageWarning` do anything (settings reference not saved in the docs folder).
- The unread parts: bodies of the 26 vault `agentic/rubrix/global/hooks/*.sh` scripts and `rubrix-hooks-dump.md` (161 KB) - only their inventory and MANIFEST rows were read; the rest of `harnesskit` and `agentic-sdlc` scripts; scripts of the other 44 plugin folders (they define no hooks); `run-hook.cmd`; cognee-memory hooks (in the synced bucket, absent from `rpm`).
- Which source (user vs claude.ai account) owns the two UUID-named connectors.
- Whether the 33 CLI-installed plugins in `installed_plugins.json` are active in the terminal CLI (this audit saw only Desktop-embedded sessions, `entrypoint: claude-desktop`, version 2.1.309).
- Any notifier behavior at run time (not run, to avoid sounds and signal writes).
