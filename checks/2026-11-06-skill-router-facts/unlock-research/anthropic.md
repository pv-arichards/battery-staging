# Anthropic-only research: unlocking an agent after a required skill

STATUS: REVISION 3, checked (receipts check-2 PASS, check-3 one cite fixed by the orchestrator, see check-3). Revision 2 passed check 2 (0 blocking, 8 minor, F1-F8; receipt /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-unlock-research-anthropic-check-2.md); F1-F8 are fixed in this revision. Revision 3 has no receipt yet. Earlier: revision 1. Revision 1 failed an independent check (receipt: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-unlock-research-anthropic-check.md, 4 blocking + 11 minor). All 15 findings are fixed below. This revision has no new receipt yet.
Written 2026-11-06. Every fact is from Anthropic's Claude Code docs only.
Labels: ˢʳᶜ = read in a saved Anthropic page this session (file:line given). ⁱⁿᶠ = my reasoning (mine). NOT ESTABLISHED = the docs I read do not say.

## 0. Read this first: corrections to the brief

1. **Skill hooks are NOT "active only while the skill is in use."** Skill hooks stay registered "for the rest of the session, on turns after the skill's own turn as well" ˢʳᶜ (H hooks.md:661; SK skills.md:411). The only way to remove one that the docs name is `once: true`, which removes it "after its first successful run" ˢʳᶜ (H hooks.md:416); that no other built-in way exists is my reading of the pages ⁱⁿᶠ. Hooks that last only while something runs are documented for *subagents*, not skills ˢʳᶜ (H hooks.md:660; H sub-agents.md:757). A "skill finished" event: NOT ESTABLISHED in the pages I read.
2. **A lock cannot live inside the skill it waits for.** Skill hooks register only "when you or Claude invoke the skill" ˢʳᶜ (H hooks.md:661), and `/hooks` "doesn't list hooks from a skill that hasn't been invoked" ˢʳᶜ (H hooks-guide.md:985). So "no writing until the skill is called" must be locked somewhere that exists before the call:
   - settings hooks (a settings change);
   - plugin `hooks/hooks.json` (needs the plugin installed and enabled, H hooks-guide.md:827);
   - a user-level agent file's frontmatter hooks, but those run only "when the agent is spawned as a subagent through the Agent tool or an @-mention, and when the agent runs as the main session via `--agent` or the `agent` setting" ˢʳᶜ (H sub-agents.md:761). So that route also needs a launch flag or a setting before the session, and it is not a pre-call lock for an ordinary session (ⁱⁿᶠ).
3. **"Only PreToolUse can fail closed" is wrong (corrected in this revision).** `onFailure: "block"` on a `command` or `http` hook "does what exit code 2 does on that event" (H hooks.md:949), so it gives a real block only on events where exit 2 blocks, minus `Stop`, `SubagentStop`, `TaskCompleted`, `TeammateIdle` and background (`async`/`asyncRewake`) hooks, where it has no effect (H hooks.md:904, 949-955). On events where exit 2 blocks nothing, such as `PostToolUse`, it gives nothing ⁱⁿᶠ (949 + 1002). Detail and table in M2.

Live pages (fetched 2026-11-06) differ from the saved 2026-11-02 copies in several small places. I diffed hooks, skills, permission-modes, tools-reference, hooks-guide and best-practices. Differences exist in: Monitor-tool matching, PreCompact output, auto-mode wording, a new `auth_storage_failure` notification type, "denies"/"blocks" wording, the EnterWorktree tool text, a `--bare` note in best-practices, and an `effort` row and an Agent SDK pointer in skills/hooks. No quote used in this file changed ⁱⁿᶠ (checked by an independent agent for the key quotes).

## 1. Sources and path shorthand

| Short | Folder |
|---|---|
| H | /Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source/ (saved 2026-11-02, see README.md there for URLs and SHA-256) |
| SK | /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/sources/ (skills.md) |
| U | /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/unlock-research/sources/ |

Pages I fetched live (read-only curl, HTTP 200, 2026-11-06 about 06:17Z) and saved in U:

| File in U | URL | Bytes | SHA-256 |
|---|---|---|---|
| permissions.md | https://code.claude.com/docs/en/permissions.md | 91654 | 70a451a0e032374fd76562607b8b5cdffd8896c2ff52b69e90c644118df42384 |
| plugin-evals.md | https://code.claude.com/docs/en/plugin-evals.md | 63948 | 4505c07df2227cb7dd608b5a3e82ec4a76c61e6904889c73326ac1a1d5bc84aa |
| live-2026-11-06-hooks.md | .../hooks.md | 288613 | b83110d73194c09b1c314098c98dd4f4a309631b7df2fcd17ddc059c0dd64ae2 |
| live-2026-11-06-skills.md | .../skills.md | 119044 | 977bb9f8d6a004c37e6731afd94bc3ad7bba1e64a2b2d7e7f22df910d4b06287 |
| live-2026-11-06-permission-modes.md | .../permission-modes.md | 119871 | 921fd90f71c6d867e89c41cd25f43a8228bb866c9851328904c432dcaaf9b1a9 |
| live-2026-11-06-tools-reference.md | .../tools-reference.md | 88830 | fa3802969f81cca7ef50e86b5104667fa69cedf0a299d384d3f209387b63d875 |
| live-2026-11-06-hooks-guide.md | .../hooks-guide.md | 66757 | a137a70720739938d89001a688a3e33f4516374dac8a1c2afbece1df61d37fb3 |
| live-2026-11-06-best-practices.md | .../best-practices.md | 52515 | fe692b7566e6d74bc4958d445bfdaa40509e190984914a90f1d0c69b1748c43a |

goal.md live SHA equals the saved copy (752950e9...). Line numbers below cite the saved copies (H, SK) unless marked U. The U folder also holds non-Anthropic files from earlier work; I did not use them. (The first revision used `mktemp` outside the allowed folder; this revision made no temp files at all.)

## 2. Mechanisms

Each entry: what it does (plain words) / quote + line / solves (before-checks, after-proof, or both) / limits (quoted) / settings change needed?

### M1. Hooks in a skill's own frontmatter
- **Plain words:** a skill can carry its own hooks. They switch on when the skill is called and stay on for the rest of the session.
- **Quote:** "Skill hooks: Claude Code registers them when you or Claude invoke the skill and keeps running them for the rest of the session, on turns after the skill's own turn as well." ˢʳᶜ H hooks.md:661. Example is a `PreToolUse` hook on `Bash` (H hooks.md:663-676).
- **Events supported in a skill:** the page says hooks in skills use "the same configuration format as settings-based hooks" ˢʳᶜ (H hooks.md:658). A per-event list for skills: NOT ESTABLISHED (subagents are told "All hook events are supported", H sub-agents.md:767; no equivalent sentence for skills).
- **Solves:** before-checks for everything *after* the skill is called; after-proof via a Stop-type hook. It cannot lock anything before the call (see 0.2).
- **Limits (quoted):**
  - "If it lists none of them, the skill may be under a plugin-only lock or past a hook limit, and runs without any of its frontmatter hooks." ˢʳᶜ H hooks.md:686
  - Cap: "The skills from one source can register at most 1,024 hooks." ˢʳᶜ H hooks.md:691
  - Bad YAML: "If the YAML between the markers doesn't parse, the skill still loads with no fields set" ˢʳᶜ SK skills.md:393. The skill works, the hooks silently do not exist (ⁱⁿᶠ: fail-open).
  - Under managed `strictPluginOnlyCustomization`, "its hooks don't run" for personal/project skills ˢʳᶜ SK skills.md:639.
  - Project skill hooks follow the workspace trust rule ˢʳᶜ H hooks.md:680.
  - `once` is "Only honored for hooks declared in skill frontmatter" ˢʳᶜ H hooks.md:416.
- **Settings change:** no (edit the skill file). Org settings can switch it off (above).
- **Anthropic's own advice:** "Claude skipped a rule that must hold every time: move the rule into a hook... define the hook in the skill's hooks frontmatter." ˢʳᶜ SK skills.md:1218

### M2. PreToolUse hooks (the lock) and the fail-closed switch (corrected)
- **Plain words:** a script runs before every tool call and can refuse it. The refusal reason is shown to the agent.
- **Quotes:**
  - "a hook that returns `permissionDecision: "deny"` blocks the tool even in `bypassPermissions` mode or with `--dangerously-skip-permissions`." ˢʳᶜ H hooks-guide.md:972
  - "`PreToolUse` hooks fire before any permission-mode check, in every permission mode, including `dontAsk`." ˢʳᶜ H hooks-guide.md:972
  - Matches "any tool name" including `Write`, `Edit`, `ExitPlanMode` ˢʳᶜ H hooks.md:1735. That a `PreToolUse` hook can match the `Skill` tool: ˢʳᶜ H hooks.md:1557 ("a `PreToolUse` hook matching the `Skill` tool fires only when Claude calls the tool").
  - Input carries `session_id`, `transcript_path`, `scratchpad_dir` ˢʳᶜ H hooks.md:732-736, and `permission_mode` ("default", "plan", "acceptEdits", "auto", "dontAsk", "bypassPermissions") ˢʳᶜ H hooks.md:737. Caveat in the same row: "Not all events receive this field. Check the JSON example in each hook event section." The PreToolUse example does include it ˢʳᶜ H hooks.md:763; the TaskCreated example does not (H hooks.md:2631-2642, no `permission_mode` line).
- **The fail-closed switch, stated correctly:**
  - "To block the action instead, set `"onFailure": "block"` on a `command` or `http` hook." ˢʳᶜ H hooks.md:904 (Claude Code v2.1.295+).
  - "With `"block"` set, a failure does what exit code 2 does on that event, except on `PermissionRequest`, where it denies the request. For example, a `PreToolUse` failure blocks the tool call and a `UserPromptSubmit` failure blocks the prompt." ˢʳᶜ H hooks.md:949
  - "The field has no effect on these hooks: `Stop`, `SubagentStop`, `TaskCompleted`, and `TeammateIdle` hooks... Background command hooks" ˢʳᶜ H hooks.md:951-955.
  - So the switch is only as strong as exit 2 on that event (H hooks.md:989-1023). Events that matter to the router:

| Event | Exit 2 does (H hooks.md:989-1023) | `onFailure: block` gives a real fail-closed? |
|---|---|---|
| PreToolUse | Blocks the tool call | Yes ˢʳᶜ (H hooks.md:949) |
| UserPromptSubmit | Blocks the prompt | Yes ˢʳᶜ (H hooks.md:949) |
| UserPromptExpansion | Blocks the expansion | Yes ⁱⁿᶠ (follows from H hooks.md:949 + 994) |
| PermissionRequest | exit 2 not honored; failure instead "denies the request" | Yes, denies ˢʳᶜ (H hooks.md:949) |
| TaskCreated | Rolls back the task creation | Yes ⁱⁿᶠ (follows from 949 + 998) |
| PostToolBatch | Stops the agentic loop before the next model call | Yes, by halting the loop ⁱⁿᶠ (949 + 1004) |
| ConfigChange | Blocks the configuration change from taking effect (not `policy_settings`) | Yes ⁱⁿᶠ (949 + 1000) |
| PostToolUse | "Shows stderr to Claude; the tool already ran" | No: nothing is blocked ⁱⁿᶠ (949 + 1002) |
| Stop, SubagentStop, TaskCompleted, TeammateIdle | Sends Claude back to work | Excluded ˢʳᶜ (H hooks.md:951-953) |
| async / asyncRewake command hooks | n/a | Excluded ˢʳᶜ (H hooks.md:954) |

  - `prompt` and `agent` hooks: the switch is documented for `command` and `http` hooks only (H hooks.md:904). Whether a failing prompt/agent hook fails closed: NOT ESTABLISHED.
- **Solves:** before-checks. PreToolUse is the hook that gates a specific tool call; UserPromptSubmit/Expansion, TaskCreated and PostToolBatch give further fail-closed points.
- **Limits (quoted):**
  - "`if` filter is best-effort, use the permission system rather than a hook to enforce a hard allow or deny." ˢʳᶜ H hooks.md:434. Fix (mine) ⁱⁿᶠ: do not pattern-match Bash commands; deny the whole Bash tool while locked.
  - Monitor gap (live page only, v2.1.314+): a `Bash` matcher also covers Monitor commands, but "a `PostToolUse` hook with one doesn't run for Monitor." ˢʳᶜ U live-2026-11-06-hooks.md:388-390.
  - @-mentioned files skip PreToolUse: "no PreToolUse hook fires for them" ˢʳᶜ H hooks.md:1741. Only reads are affected ⁱⁿᶠ (the page speaks of file contents being inserted into the prompt).
  - A mod can override a deny: "a mod can approve a call your `PreToolUse` hook blocked" when there are no managed settings and the session is not on Team/Enterprise `/login` ˢʳᶜ H hooks-guide.md:976. In plan mode a mod "can still block such a call" but cannot approve non-read-only ones ˢʳᶜ U permissions.md:660.
  - Hooks run in parallel; deny wins: "precedence is `deny` > `defer` > `ask` > `allow`" ˢʳᶜ H hooks.md:1966.
  - Skill tool input: hooks.md has no schema for it. The key name `skill` appears in an Anthropic eval example `input_match: '"skill"\s*:\s*"(?:[\w-]+:)?your-skill-name"'` ˢʳᶜ U plugin-evals.md:190, and the permission form `Skill(skill:deploy)` ˢʳᶜ SK skills.md:893. Exact PreToolUse/PostToolUse `tool_input` for Skill: NOT ESTABLISHED in hooks.md.
- **Settings change:** yes if declared in settings; no if declared in a skill, a user-level agent, or an enabled plugin (plugin must be installed).

### M3. UserPromptExpansion (the "/skill typed by the user" path)
- **Plain words:** if the user types `/skillname`, no tool call happens, so PreToolUse never sees it. This event does.
- **Quote:** "a `PreToolUse` hook matching the `Skill` tool fires only when Claude calls the tool, but typing `/skillname` directly bypasses `PreToolUse`. `UserPromptExpansion` fires on that direct path." ˢʳᶜ H hooks.md:1557. Matches `command_name`; can `decision: "block"` or add `additionalContext` (H hooks.md:1559, 1580-1590). Its input does include `permission_mode` (H hooks.md:1570).
- **Solves:** before-checks (detect which skill started, record it). A router needs BOTH hooks to learn that the skill was called.
- **Limits:** the blocking `reason` is "Shown to the user", not Claude (H hooks.md:1587).
- **Settings change:** yes (settings/plugin hook).

### M4. Plan mode, ExitPlanMode, and requiring a plan
- **Plain words:** in plan mode Claude can read but edits are blocked until a person approves a plan. The plan text is passed to hooks, so a hook can inspect it, refuse it, or record the approved version.
- **Quotes:**
  - "Claude Code blocks edits until you approve a plan" ˢʳᶜ H permission-modes.md:53; "edits stay blocked until you approve the plan" (H permission-modes.md:294).
  - ExitPlanMode hook input: "Claude Code injects the plan content and file path before passing the input to hooks" with fields `plan`, `planFilePath` ˢʳᶜ H hooks.md:1945-1950. Same paragraph: "Claude writes the plan to a file on disk before calling the tool" ˢʳᶜ H hooks.md:1945.
  - "In `PostToolUse`, `tool_response` is an object with `plan` and `filePath` fields holding the approved plan" ˢʳᶜ H hooks.md:1953.
  - A hook can approve the plan itself: a `PermissionRequest` hook on `ExitPlanMode` returning allow; optional `updatedPermissions` with `setMode` ˢʳᶜ H hooks-guide.md:425-447; `setMode` valid modes include `plan` ˢʳᶜ H hooks.md:2159.
  - A PreToolUse hook can answer ExitPlanMode with "allow" plus `updatedInput` and "that tool still runs without a prompt" ˢʳᶜ U permissions.md:658; H hooks.md:1961.
- **Can a hook require plan mode?** Partly. A hook can *read* the mode (`permission_mode`, H hooks.md:737, 763) and deny tools based on it. A hook switching the session INTO plan mode by itself: NOT ESTABLISHED. Documented ways in: Shift+Tab, `/plan`, `--permission-mode plan`, `defaultMode: plan` (H permission-modes.md:302-306, 326), the `EnterPlanMode` tool Claude can call (H tools-reference.md:30), a `PermissionRequest` allow with `setMode` (only fires when a prompt would appear, H hooks.md:2082-2085), and a subagent started with `permissionMode: plan` (M11).
- **Solves:** before-checks (native read-only phase + a gate on the plan's content). After-proof: the approved plan text is a saved record.
- **Limits (quoted):**
  - "Except in interactive terminal sessions with bypass permissions available, edits stay blocked until you approve the plan." ˢʳᶜ H permission-modes.md:294. In that case Claude Code "also doesn't enforce plan mode's blocks" ˢʳᶜ H permission-modes.md:664.
  - In `-p` runs: "In non-interactive mode with the `-p` flag, Claude Code offers them only when the run has a permission host to receive the prompt, such as an Agent SDK `canUseTool` callback." ˢʳᶜ H hooks.md:2001. What satisfies that: "A `PreToolUse` hook satisfies that requirement when it does the following... Returns `permissionDecision: "allow"` together with `updatedInput`" ˢʳᶜ H hooks.md:2003-2008. "Returning `"allow"` alone is not sufficient for these tools." ˢʳᶜ H hooks.md:2009.
  - Plan mode: "apart from `ExitPlanMode`, your `PreToolUse` hook's "allow" has no effect on a file edit or another call that isn't read-only" ˢʳᶜ U permissions.md:658. A deny from the hook still works in plan mode ⁱⁿᶠ (the quoted limit is about "allow"; H hooks-guide.md:972 says a PreToolUse deny holds in every permission mode).
  - Plan mode only proves a plan *exists*; it does not prove steps were done (ⁱⁿᶠ).
  - In plan mode, shell commands that are not read-only prompt or go to the classifier (H permission-modes.md:296-300).
- **Settings change:** none to use plan mode per session; `defaultMode` or hooks need a settings change.

### M5. TaskCreated / TaskCompleted
- **Plain words:** when the agent makes a task or marks one done, a script can refuse it. So "each skill step is a task; a step can only be closed if its evidence exists."
- **Quotes:** "A TaskCreated hook can block the creation with exit code 2... Claude Code deletes the task and returns your message to Claude" ˢʳᶜ H hooks.md:2655. TaskCompleted: "Exit code 2: the task is not marked as completed and the stderr message is fed back to the model" ˢʳᶜ H hooks.md:2713. Input has `task_id`, `task_subject`, `task_description` ˢʳᶜ H hooks.md:2628, 2683. No matchers ˢʳᶜ H hooks.md:2624, 2679. Prompt and agent hook types are allowed on both ˢʳᶜ H hooks.md:3882-3883.
- **Solves:** after-proof, one step at a time (and a before-check on the shape of the step list).
- **Limits (quoted):**
  - "In a session without the Task tools, this event doesn't fire." ˢʳᶜ H hooks.md:2622 (stated for TaskCreated; the TaskCompleted section has no matching sentence, so TaskCompleted without Task tools: NOT ESTABLISHED).
  - Task tools "are available by default only on Opus 4.7, Sonnet 4.6, Haiku 4.5, and earlier models" ˢʳᶜ H tools-reference.md:593. On other models you must opt in with `CLAUDE_CODE_ENABLE_TODO_TOOLS=1`, `--allowedTools TaskCreate` or `--tools` ˢʳᶜ H tools-reference.md:599-601. Sonnet 5.5 is not in that list, so the tools are probably not on by default for it ⁱⁿᶠ.
  - `onFailure: block` covers `TaskCreated` (exit 2 rolls back, ⁱⁿᶠ via 949 + 998) but "has no effect" on `TaskCompleted` ˢʳᶜ H hooks.md:953. A crashed TaskCompleted hook lets the task close ⁱⁿᶠ (the docs say only that "On most events, when a hook fails or times out, Claude Code still carries out the action", H hooks.md:904).
  - `continue: false` is ignored on TaskUpdate-triggered completion; only exit 2 blocks ˢʳᶜ H hooks.md:2714.
  - The agent may simply never create or close tasks (ⁱⁿᶠ).
- **Settings change:** hook = yes (or plugin). Task tools on newer models = an environment variable or launch flag.

### M6. PostToolBatch
- **Plain words:** one hook run after a group of parallel tool calls, before the model's next step. It sees every call and result in the group, can add a reminder, or stop the loop.
- **Quote:** "fires exactly once with the full batch" ˢʳᶜ H hooks.md:2351; `tool_calls` array with `tool_name`, `tool_input`, `tool_response` ˢʳᶜ H hooks.md:2355-2379. "Returning `decision: "block"` or `continue: false` stops the agentic loop before the next model call." ˢʳᶜ H hooks.md:2404. Exit 2 "Stops the agentic loop before the next model call" ˢʳᶜ H hooks.md:1004.
- **Solves:** after-proof *during* the work (a ledger writer or a mid-run check), and a nudge point (`additionalContext`, H hooks.md:2393). With a `command` hook and `onFailure: block`, a failure halts the loop (ⁱⁿᶠ via 949 + 1004), so this is a fail-closed point that is not tied to one tool call.
- **Limits (quoted):** no matcher ˢʳᶜ H hooks.md:2351. With prompt/agent type, `ok:false` "the turn ends and the reason appears as a warning line" ˢʳᶜ H hooks.md:3977 (it ends the turn, not a retry). `tool_response` for Read is "line-number-prefixed text rather than raw file contents" ˢʳᶜ H hooks.md:2381. Blocking here ends the work rather than steering it (ⁱⁿᶠ).
- **Settings change:** yes (hook), or plugin/skill frontmatter (M1).

### M7. Stop and SubagentStop hooks (verify at reply end)
- **Plain words:** a script runs when the agent tries to finish; exit 2 sends it back to work with your message.
- **Quotes:** "a `Stop` hook runs your script whenever Claude tries to end its turn, and sends Claude back to work if the script exits with code 2. This one is enforced by Claude Code (the harness)" ˢʳᶜ H best-practices.md:249. Example `pnpm tsc --noEmit 1>&2 || exit 2` ˢʳᶜ H best-practices.md:280. Input has `last_assistant_message`, `stop_hook_active`, `transcript_path` ˢʳᶜ H hooks.md:2744-2748. SubagentStop also gets `agent_transcript_path` and `last_assistant_message` ˢʳᶜ H hooks.md:2591.
- **Solves:** after-proof, as a nudge only.
- **Limits (quoted):**
  - 8-turn cap: "after stop hooks have continued the turn eight times in a row, Claude Code overrides the next block and ends the turn." ˢʳᶜ H hooks.md:2746 (raise with `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`, an env var).
  - No fail-closed switch: `onFailure` "has no effect on" `Stop`, `SubagentStop` ˢʳᶜ H hooks.md:951-953. What a crashed Stop hook does: the docs name no Stop-specific outcome; I read "On most events... Claude Code still carries out the action" (H hooks.md:904) as meaning the reply ends unchecked ⁱⁿᶠ.
  - Exit 2 with "No such file or directory" is treated as non-blocking ˢʳᶜ H hooks.md:798.
  - "`Stop` hooks fire whenever Claude finishes responding, not only at task completion. They don't fire on user interrupts." ˢʳᶜ H hooks-guide.md:957
  - Transcript lag: "The transcript file is written asynchronously and may lag the in-memory conversation" ˢʳᶜ H hooks.md:734.
- **Settings change:** yes (or skill/plugin/agent frontmatter; a skill `Stop` conversion to SubagentStop is documented for subagent hooks, H hooks.md:660).

### M8. Prompt-type and agent-type hooks as verifiers
- **Plain words:** instead of a script, a model decides. A *prompt* hook is one model call that sees only the hook's input JSON. An *agent* hook is a small helper agent that can use Read, Grep, Glob (up to 50 turns) to look at real files before answering.
- **Quotes:** prompt hooks: "Send the hook input and your prompt to a Claude model, by default the one Claude Code uses for background functionality" ˢʳᶜ H hooks.md:3917. Agent hooks: "an agent hook spawns a subagent that can read files, search code, and inspect the codebase to verify conditions" ˢʳᶜ H hooks.md:4014; "After up to 50 turns, the subagent returns a structured `{ "ok": true/false }` decision" ˢʳᶜ H hooks.md:4022. Both are allowed on PreToolUse, PostToolUse, PostToolBatch, Stop, SubagentStop, TaskCreated, TaskCompleted, UserPromptSubmit/Expansion ˢʳᶜ H hooks.md:3873-3886; NOT agent hooks on PermissionRequest ˢʳᶜ H hooks.md:3888.
- **Behavior on `ok:false`:** Stop/SubagentStop: reason fed back and turn continues ˢʳᶜ H hooks.md:3974. PreToolUse: tool denied; by default "the turn ends"; with `continueOnBlock: true` the reason goes back to Claude ˢʳᶜ H hooks.md:3975. Agent hooks are handled "the same way as a prompt hook with `continueOnBlock: true`" ˢʳᶜ H hooks.md:4023.
- **Solves:** after-proof and before-checks where the check needs judgment ("does this written list actually cover the skill's before-building checks?").
- **Limits (quoted):** "Agent hooks are experimental. Behavior and configuration may change in future releases. For production workflows, prefer command hooks." ˢʳᶜ H hooks.md:4012. Default timeouts 30s prompt / 60s agent ˢʳᶜ H hooks.md:414. `onFailure: block` is documented for `command` and `http` hooks only (H hooks.md:904), so a prompt/agent hook that errors: NOT ESTABLISHED as fail-closed. A model judge can be wrong (ⁱⁿᶠ). Fix (mine) ⁱⁿᶠ: use a command hook for yes/no facts (file exists, string present) and keep model judges for coverage only.
- **Settings change:** same as the hook that carries it.

### M9. /goal
- **Plain words:** the user types `/goal <condition>`; after every turn a small model checks the condition against the conversation, and sends Claude back to work if not met.
- **Quotes:** "`/goal` is a wrapper around a session-scoped prompt-based Stop hook." ˢʳᶜ H goal.md:120. "It doesn't run commands or read files independently" and "It does not call tools, so it can only judge what Claude has already surfaced in the conversation." ˢʳᶜ H goal.md:56, 173. Anthropic lists it between "In the prompt" and "As a Stop hook" as a check strength ˢʳᶜ H best-practices.md:247-249.
- **Solves:** after-proof, weakly: it reads what the agent *says*, so it can be fooled by a self-report (ⁱⁿᶠ).
- **Limits (quoted):** "One goal can be active per session." ˢʳᶜ H goal.md:38. Unavailable when `disableAllHooks` is true or `allowManagedHooksOnly` is set ˢʳᶜ H goal.md:181. Stops looping when "no tool use for several turns in a row" ˢʳᶜ H goal.md:126. Whether a skill or hook can start a goal on its own: NOT ESTABLISHED (docs show only the user typing it; command hooks "can't trigger `/` commands" ˢʳᶜ H hooks-guide.md:949).
- **Settings change:** none; the user types it.

### M10. Skill `allowed-tools` and `disallowed-tools`
- **Plain words:** `allowed-tools` only saves permission prompts. `disallowed-tools` really removes tools from the agent for the current turn.
- **Quotes:** `allowed-tools`: "It does not restrict which tools are available: every tool remains callable" ˢʳᶜ SK skills.md:617. `disallowed-tools`: "Tools removed from Claude's available pool while this skill is active... The restriction clears when you send your next message." ˢʳᶜ SK skills.md:405. Both clear at the next user message (SK skills.md:404, 617, 632).
- **Solves:** before-checks only as a one-turn lock (e.g. remove Write/Edit during the skill's turn). It cannot unlock conditionally mid-turn (ⁱⁿᶠ). `allowed-tools` solves neither problem.
- **Limits (quoted):** "Claude Code applies a project skill's `allowed-tools` even in a `-p` run in a folder you've never trusted." ˢʳᶜ SK skills.md:619. Ignored if `allowManagedPermissionRulesOnly` ˢʳᶜ SK skills.md:643. "A skill can grant itself broad tool access." ˢʳᶜ SK skills.md:619.
- **Settings change:** no (skill file).

### M11. Subagents: skills in a subagent, subagent hooks, `permissionMode`, SubagentHandback
- **Plain words:** a helper agent can carry hooks that exist only while it runs, can be locked read-only, and hands back one report that a hook can inspect or refuse.
- **Quotes:**
  - Skill in a subagent: "Add `context: fork` to your frontmatter when you want a skill to run in isolation... The subagent doesn't see your conversation history" ˢʳᶜ SK skills.md:795. `agent:` picks the subagent type ˢʳᶜ SK skills.md:409.
  - "These hooks only run while that specific subagent is active and are cleaned up when it finishes." ˢʳᶜ H sub-agents.md:757. "All hook events are supported." ˢʳᶜ H sub-agents.md:767.
  - **Which start paths fire an agent's frontmatter hooks:** "Frontmatter hooks fire when the agent is spawned as a subagent through the Agent tool or an @-mention, and when the agent runs as the main session via `--agent` or the `agent` setting." ˢʳᶜ H sub-agents.md:761. A skill's `context: fork` + `agent:` start is a third path that sentence does not list: whether the agent's hooks fire there is **NOT ESTABLISHED**.
  - `permissionMode: plan` is a valid subagent mode ˢʳᶜ H sub-agents.md:303; `skills:` preloads full skill text ˢʳᶜ H sub-agents.md:306.
  - Report check: hooks matched on `SubagentHandback` see `tool_input.message`; a deny makes Claude Code tell the subagent "up to three times" to retry, then it ends without a report ˢʳᶜ H hooks.md:1995-1997, 2597.
  - SubagentStop `reason` "keeps the subagent running and delivers `reason` to the subagent as its next instruction" ˢʳᶜ H hooks.md:2618.
- **Solves:** both. The lock expires with the helper; the final report is a gateable action.
- **Limits (quoted):**
  - "plugin subagents don't support the `hooks`, `mcpServers`, or `permissionMode` frontmatter fields." ˢʳᶜ H sub-agents.md:234.
  - "Frontmatter hooks in a project subagent run only after you accept the workspace trust dialog" ˢʳᶜ H hooks.md:682; user-level agents in `~/.claude/agents/` run without that step ˢʳᶜ H sub-agents.md:763.
  - `permissionMode` is ignored when the main session is bypassPermissions/acceptEdits/auto ˢʳᶜ H sub-agents.md:590.
  - `SubagentHandback` is "Provided only in auto mode, to subagents that the Agent tool runs locally other than forks" ˢʳᶜ H tools-reference.md:53. A forked-conversation subagent is a different thing from a skill's `context: fork` ("Despite the name, a skill with `context: fork` doesn't run in a fork of the current conversation", SK skills.md:799), but whether a skill-started subagent receives `SubagentHandback`: NOT ESTABLISHED. Outside auto mode the hand-back route: NOT ESTABLISHED.
  - A backgrounded fork gets "the narrower tool set that applies to background subagents"; set `background: false` ˢʳᶜ SK skills.md:812.
  - Forked skill edits made in the background fall outside checkpoints ˢʳᶜ SK skills.md:814.
- **Settings change:** none for a user-level agent file spawned by the Agent tool; `--agent` or the `agent` setting to run it as the main session (H sub-agents.md:761).

### M12. Skill `metadata` field (a place to keep the step list)
- **Plain words:** a free-form box in a skill's header that Claude Code ignores, meant for your own tooling.
- **Quote:** "Free-form YAML map for your own key-value data... read by your own tooling from `SKILL.md`. Claude Code doesn't act on its contents" ˢʳᶜ SK skills.md:414. Unknown fields are ignored without error ˢʳᶜ SK skills.md:391 (so a misspelled real field also fails silently).
- **Solves:** support for before-checks and after-proof: a gate script can read the required steps from the skill file (ⁱⁿᶠ). Not an enforcement mechanism.
- **How a hook finds the skill file (corrected):** `${CLAUDE_SKILL_DIR}` is "The directory containing the skill's `SKILL.md` file" ˢʳᶜ SK skills.md:489, and Claude Code substitutes it only "in two places: the skill's markdown content, and Bash rules in the `allowed-tools` frontmatter" ˢʳᶜ SK skills.md:494. That is NOT hook command strings and NOT `metadata`. Hook commands can use `${CLAUDE_PROJECT_DIR}` and, for plugin hooks, `${CLAUDE_PLUGIN_ROOT}` ˢʳᶜ H hooks.md:587-591. How a hook learns which skill file belongs to the call: NOT ESTABLISHED (mods can read `e.path` on `skill.prompt`, H plugins-mods-reference.md:103, but that is a mod, not a command hook). Fix (mine) ⁱⁿᶠ: for a plugin-packaged skill, have the hook script read `${CLAUDE_PLUGIN_ROOT}/skills/<name>/SKILL.md`, with `<name>` taken from the recorded skill call; or keep the step list in a router-owned file keyed by skill name.
- **Settings change:** no.

### M13. Skill evals (offline proof that a skill ran and in what order)
- **Plain words:** a test harness, not a runtime gate. It runs sample prompts and grades the recorded run.
- **Quotes:** Anthropic's section "Evaluate and iterate on a skill": "Seeing a skill trigger tells you Claude found it, not that it did what you intended." ˢʳᶜ SK skills.md:953. `claude plugin eval` "scores it with graders you define... and exits non-zero below a threshold so you can gate CI" ˢʳᶜ SK skills.md:962. Grader types include `tool_used` (count of calls whose input matches a regex, `min`/`max`) and `tool_order` ("the first matching `before` call precedes the first matching `after` call") ˢʳᶜ U plugin-evals.md:571-584. Example grader for "was the skill invoked" ˢʳᶜ U plugin-evals.md:184-194. Anthropic suggests grading a file the run wrote: "have the prompt ask Claude to run it and write the outcome to a file, grade that file, and assert the command ran with a `tool_used` grader" ˢʳᶜ U plugin-evals.md:223.
- **Solves:** after-proof for testing the router/skill design, not for live sessions.
- **Limits (quoted):** For plugin skills. a check that the skill was invoked "can never pass without the plugin, so counting it would push the without-arm toward zero", so those graders are not scored ˢʳᶜ U plugin-evals.md:235-237. "Nothing personal or project-level loads" in a run (hooks from your settings are absent) ˢʳᶜ U plugin-evals.md:483; the plugin's own hooks do load (U plugin-evals.md:461). Needs a Claude Code version where the command exists (U plugin-evals.md:619-631). Each run is a real model call that costs money (U plugin-evals.md:23).
- **Settings change:** no. (Install of the skill-creator plugin is a plugin install, SK skills.md:966-970.)

### M14. Mods (JavaScript plugin hooks): `skill.prompt`, `tool.call`, `turn.complete`
- **Plain words:** a plugin can run code inside Claude Code. One event lets it read or rewrite a skill's text when it is loaded; another sees every tool call and can refuse it.
- **Quotes:** `skill.prompt` "A skill's text is expanded for Claude" → hook can return `{ text }` ˢʳᶜ H plugins-mods-reference.md:92. It can read `e.skill`, `e.path`, `e.frontmatter` ˢʳᶜ H plugins-mods-reference.md:97-105. `tool.call` hooks "can refuse the call, change its arguments, or let it through" ˢʳᶜ H plugins-mods-events.md:98-100. `turn.complete` gives `e.answer`, the final text ˢʳᶜ H plugins-mods-events.md:292.
- **Solves:** before-checks (append the required checks to the skill text; detect the skill call) and after-proof support.
- **Limits (quoted):** "If this hook throws or times out, Claude Code skips it and the command goes on" unless you "add a `.catch` handler" ˢʳᶜ H plugins-mods-events.md:118-120. 10-second hook time limit ˢʳᶜ H plugins-mods-reference.md:372. `skill.prompt` fields need v2.1.299+ ˢʳᶜ H plugins-mods-reference.md:109. Rewriting skill text "invalidates the prompt cache" ˢʳᶜ H plugins-mods-events.md:282. Whether mods exist on the user's install, and whether installing one writes settings: NOT ESTABLISHED in the pages read.
- **Settings change:** plugin install (settings effect: NOT ESTABLISHED).

### M15. ConfigChange (guard the gate against the agent editing it)
- **Plain words:** a hook that runs when a settings file or a project skill file changes during the session and can stop the change from taking effect. Quoted: "When blocked, the new settings are not applied to the running session." ˢʳᶜ H hooks.md:2965. The file on disk is still changed, so the edit can take effect in the next session ⁱⁿᶠ (the page does not say the edit is reverted). This protects the running session's lock, not the files.
- **Quotes:** "Claude Code runs ConfigChange hooks when a settings file, a managed policy file, or a skill file changes." ˢʳᶜ H hooks.md:2916. Matcher `skills`: "A skill file in `.claude/skills/` changes" ˢʳᶜ H hooks.md:2926. "ConfigChange hooks can block configuration changes from taking effect. Use exit code 2 or a JSON `decision` to prevent the change." ˢʳᶜ H hooks.md:2965. `onFailure` is not excluded for this event ˢʳᶜ H hooks.md:951-955, and exit 2 blocks (H hooks.md:1000), so a crashed guard can fail closed ⁱⁿᶠ.
- **Solves:** before-checks, for the running session only (keeps the lock in place in this session).
- **Limits (quoted):** "`policy_settings` changes can't be blocked." ˢʳᶜ H hooks.md:2979 (managed policy is out of scope here). "A blocked change surfaces no message to you or to Claude" ˢʳᶜ H hooks.md:2981. The `skills` matcher names `.claude/skills/` only; personal skills and plugin files are not listed: coverage NOT ESTABLISHED. It covers changes to config files, not writes to the router's own state files, and it does not undo an edit on disk. Both need a PreToolUse deny on Write/Edit/Bash to those paths ⁱⁿᶠ.
- **Settings change:** yes (hook).

### What no mechanism proves (stated plainly)
Hooks see tool calls and their results (and, for Stop, the final text). They do not see reasoning. A skill step that leaves no tool call, file, or text in the reply cannot be proven by any mechanism above. Mark such steps unprovable in the router design ⁱⁿᶠ.

## 3. Where each mechanism lives (settings-change summary)

| Mechanism | Needs a settings change? |
|---|---|
| Hook in `settings.json` (M2, M3, M5-M8, M15) | Yes |
| Hook in plugin `hooks/hooks.json` | Plugin must be installed/enabled (H hooks-guide.md:827) |
| Hook in skill frontmatter (M1) | No, but cannot exist before the skill call |
| Hook in user-level agent frontmatter (M11) | No for a file in `~/.claude/agents/` spawned by the Agent tool or @-mention; `--agent` flag or `agent` setting to run it as the main session (H sub-agents.md:761) |
| Plan mode per session (M4) | No; as default, yes |
| `onFailure: block` | Field on the hook; v2.1.295+ |
| Task tools on models not in the default list (M5) | Env var or launch flag |
| Raise 8-stop cap | Env var `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` |
| /goal, skill frontmatter fields, metadata, evals | No |

## 4. Candidate unlock designs (all (mine) ⁱⁿᶠ; built from M1-M15)

The three pinned designs, scored against the sources:
- (1) check proof at reply end = M7. `Stop` is excluded from `onFailure` (H hooks.md:951-953) and stops after 8 blocks. A nudge, not proof.
- (2) writing unlocks after checks are written = M2 + a state file. Sound; "checks written down" needs a verifier (M8) or a plan gate (M4) to mean anything.
- (3) step list first, then everything unlocks, confirmed at the end = M5/M7. Needs Task tools (not default on newer models); the step-creation check can fail closed (TaskCreated) but the completion check (TaskCompleted) and the Stop check cannot.

Rule behind the designs below (mine, corrected): put the proof where a failure can block. `onFailure: block` on a `command`/`http` hook gives that on PreToolUse, UserPromptSubmit, UserPromptExpansion, PermissionRequest, TaskCreated, PostToolBatch and ConfigChange, and not on Stop, SubagentStop, TaskCompleted, TeammateIdle, PostToolUse or async hooks (table in M2). The gate on the *final action* belongs on PreToolUse, because it blocks one specific call. A hook that only records (PostToolUse) cannot fail closed, so the PreToolUse gate must treat a missing or short record as "not proven" ⁱⁿᶠ. Stop is used only to nudge.

### Design A (mine): Plan-mode gate with a receipt
1. Lock (settings or plugin hook, `onFailure: block`): PreToolUse denies every tool except an allowlist (Read, Glob, Grep, Skill, EnterPlanMode, ExitPlanMode, a few safe ones) until a "skill called" record exists for this `session_id`. Allowlist, not blocklist: Bash can write ⁱⁿᶠ. A hook with no matcher also runs on Monitor calls and can deny them (U live-2026-11-06-hooks.md:388-394), so an allowlist deny covers Monitor too ⁱⁿᶠ.
2. Record: PreToolUse on `Skill` (agent-called) and UserPromptExpansion (user-typed /skill), both `command` hooks with `onFailure: block`, write `{session_id, skill}` to a state file (path under `scratchpad_dir`, H hooks.md:736, or another path). If a recorder crashes, the call or expansion is blocked, not let through.
3. The agent works in plan mode (user presses Shift+Tab or `/plan`, or the session starts with `--permission-mode plan`). Plan mode itself blocks edits (M4).
4. PreToolUse on `ExitPlanMode` receives `plan` text (H hooks.md:1945-1950). A command hook (facts) plus a prompt/agent hook (coverage) deny with a reason until every before-building check from the skill appears in the plan. The list of checks comes from a router-owned file keyed by skill name, or from the skill's `metadata` (M12); how a hook finds the skill file is NOT ESTABLISHED.
5. PostToolUse on `ExitPlanMode` writes the approved plan from `tool_response.plan` (H hooks.md:1953) to a receipt file. (PostToolUse cannot fail closed; step 6 therefore denies when the receipt is absent.)
6. PreToolUse on Write/Edit/NotebookEdit/Bash denies until the receipt exists for this session.
7. A person approves the plan. Alternatively a hook approves it, which replaces the human approval: a `PermissionRequest` hook (H hooks-guide.md:425-447) or a PreToolUse allow with `updatedInput` (U permissions.md:658). Use the hook route only where no person is there, such as `-p` runs.
8. A `ConfigChange` hook (M15) stops an edited settings or `.claude/skills/` file from taking effect in this session (H hooks.md:2965). A PreToolUse deny on Write/Edit/Bash to the settings and skill paths keeps the edit from landing on disk for the next session ⁱⁿᶠ.
- **Sources:** M2, M3, M4, M8, M12, M15; H hooks.md:1945-1953, 1961, 737, 763; H permission-modes.md:294-318; U permissions.md:658.
- **Strongest case for:** uses a native Anthropic read-only phase; the "no writing until the plan is approved" gate is Anthropic's own; the plan text is a durable receipt; the recorders and gates are on events where `onFailure: block` really blocks, except the step 5 recorder (PostToolUse), which step 6 covers by denying when the receipt is absent.
- **Strongest case against, with the failure and its guard:**
  - Fails if the session is not in plan mode, because a hook cannot put it there (NOT ESTABLISHED) and plan-mode blocks are not enforced in interactive sessions with bypass permissions available (H permission-modes.md:664). Guard: keep steps 1 and 6 (PreToolUse denies) as the real lock and treat plan mode as the approval step; make the first deny message tell the agent to call `EnterPlanMode` (tool exists, H tools-reference.md:30).
  - Fails if step 1 also denies the plan-file write: "Claude writes the plan to a file on disk before calling the tool" (H hooks.md:1945), and whether that write passes through PreToolUse is NOT ESTABLISHED. Guard: allow Write to the plan-file folder in the allowlist (get the exact path from one live run, since `planFilePath` is only known at ExitPlanMode); test it before relying on the design.
  - Fails in `-p` runs if ExitPlanMode is never offered. Guard: "A `PreToolUse` hook satisfies that requirement when it does the following: 1. Reads the tool's input from stdin 2. Collects the answer through your own UI 3. Returns `permissionDecision: "allow"` together with `updatedInput` that holds the answer, so the tool runs without prompting" (H hooks.md:2003-2008, list items joined). So the hook must collect the approval through its own UI, and its allow replaces the human approval; use it only in `-p` runs. A PermissionRequest hook is NOT shown to fix this: it runs only when a prompt would appear (H hooks.md:2082).
  - Fails if the list of before-building checks cannot be found (NOT ESTABLISHED, M12). Guard: router-owned list keyed by skill name, or the plugin-root path route.
  - Fails if the settings or skill edit persists to the next session (ConfigChange only stops it applying now). Guard: PreToolUse deny on Write/Edit/Bash to settings and skill paths ⁱⁿᶠ.
  - Fails if the plan text is judged by a model that errs. Guard: command hook for exact strings; model judge for coverage only.

### Design B (mine): Run the skill's work in a user-level agent whose hooks live and die with it
Only the established start paths are used (H sub-agents.md:761). The skill-started variant is marked NOT ESTABLISHED.
1. A user-level agent file (`~/.claude/agents/<name>.md`) preloads the required skill with `skills:` (H sub-agents.md:306) and carries frontmatter hooks (M11): `PreToolUse` denies Write/Edit/Bash until a checks file exists whose contents cover the step list (command hook, `onFailure: block`); `permissionMode: plan` optional.
2. Start path that is documented: spawn the agent with the Agent tool or an @-mention, or run it as the main session with `--agent` / the `agent` setting. Start path NOT ESTABLISHED: a skill with `context: fork` + `agent: <that agent>` (SK skills.md:795, 409). Do not rely on that path until a live run shows `/hooks` listing the agent's hooks.
3. The agent's final report is gated by a PreToolUse hook on `SubagentHandback`: deny until a proof file lists each step with a tool-call receipt (H hooks.md:1995-1997). Where `SubagentHandback` is absent, use SubagentStop (exit 2 keeps the subagent running, H hooks.md:2618; no `onFailure`, H hooks.md:953) plus a main-session PreToolUse gate that refuses to continue until the proof file exists.
4. The hooks vanish when the subagent finishes (H sub-agents.md:757); the main session continues with the report.
5. The main session's own lock before the call still needs a settings or plugin hook (see 0.2).
- **Sources:** M2, M11, M12; SK skills.md:793-830; H sub-agents.md:234, 755-767; H hooks.md:1995-1997, 2597-2618.
- **Strongest case for:** lock and proof are scoped to exactly the lifetime of the helper's run, which is what the brief assumed skill hooks did. For the Agent-tool path, no settings change is needed for the inner lock.
- **Strongest case against, with the failure and its guard:**
  - Fails if the agent's hooks do not fire for the start path used (skill-started: NOT ESTABLISHED). Guard: use the Agent tool, @-mention or `--agent` path; verify with `/hooks` (H hooks-guide.md:985) before trusting it.
  - Fails if `SubagentHandback` is unavailable: it is "Provided only in auto mode, to subagents that the Agent tool runs locally other than forks" (H tools-reference.md:53). Guard: the SubagentStop fallback in step 3, plus the main-session gate.
  - Fails if `permissionMode` is ignored (main session in bypass/acceptEdits/auto, H sub-agents.md:590) or the agent is a plugin agent (hooks and permissionMode ignored, H sub-agents.md:234). Guard: keep the agent a user-level file, and do not rely on `permissionMode` for the lock (the PreToolUse deny is the lock).
  - Fails if the helper "doesn't see your conversation history" (SK skills.md:795). Guard: pass what it needs in the delegation prompt, and preload the skill with `skills:`.

### Design C (mine): Tool-call ledger plus a final-action gate
1. Lock + record as Design A steps 1-2 (PreToolUse on Skill and UserPromptExpansion, `onFailure: block`).
2. A PostToolUse hook (all tools) and a PostToolBatch hook append each call (`tool_name`, key `tool_input`, `tool_use_id`) to a ledger file. PostToolUse cannot fail closed (M2 table). The PostToolBatch command hook can, by halting the loop (ⁱⁿᶠ); use it only to halt if the ledger file is missing or unwritable. Monitor commands escape PostToolUse (U live-2026-11-06-hooks.md:388-390), so deny Monitor while locked.
3. The required steps are written as tool-call patterns (e.g. "Read of file X", "Grep for Y", "Write of checks file"). Source of the list: the skill's `metadata` (M12) read by a gate script, or a router-owned file keyed by skill name. How the hook finds the skill file: NOT ESTABLISHED (see M12). Plugin-packaged route (mine): script reads `${CLAUDE_PLUGIN_ROOT}/skills/<name>/SKILL.md`.
4. A PreToolUse command hook with `onFailure: "block"` on the *final action* (any Write/Edit outside the checks file, plus commit/hand-back; recognising a commit means reading Bash command text, which M2 warns is unreliable for the `if` filter ⁱⁿᶠ) compares the ledger to the step list; denies with the missing steps listed; treats a missing or short ledger as "not proven."
5. A `ConfigChange` hook (M15) stops an edited settings or skill file from taking effect in this session; a PreToolUse deny on Write/Edit/Bash to the settings, skill, ledger and state paths stops the agent editing the gate for the next session or forging the record ⁱⁿᶠ.
6. A Stop hook (nudge only) repeats the check and uses `additionalContext`/exit 2 to send the agent back (H hooks.md:2814).
7. For judgment steps, a PreToolUse prompt/agent hook (M8) on the checks-file write judges coverage (fail-closed behavior of a prompt/agent hook: NOT ESTABLISHED, so pair it with the command-hook gate in step 4).
- **Sources:** M2, M3, M6, M7, M8, M12, M15; H hooks.md:949-955, 2191-2231, 2349-2404.
- **Strongest case for:** proof is by *what the agent did* (tool calls), not what it says; the check that matters (step 4) sits on PreToolUse with the fail-closed switch, and the recorders that can fail closed do. Works on any model (no Task tools).
- **Strongest case against, with the failure and its guard:**
  - Fails for steps with no tool call (cannot be proven). Guard: require each step to produce a file or a Read/Grep so it leaves a call.
  - Fails if the ledger writer crashes silently (PostToolUse cannot fail closed). Guard: step 4 treats a missing or short ledger as "not proven"; step 2's PostToolBatch halt.
  - Fails if Bash or Monitor writes bypass the ledger. Guard: deny Bash and Monitor while locked and give the agent a narrow allowlist.
  - Fails if the hook cannot find the skill's step list (NOT ESTABLISHED). Guard: router-owned list keyed by skill name, or the plugin-root path route.
  - Fails if a commit is run through a wrapper so the command text does not look like a commit. Guard: deny Bash after the unlock except an allowlist, or gate on a git hook instead of command text ⁱⁿᶠ.
  - Fails if a settings or skill edit persists to the next session. Guard: PreToolUse deny on Write/Edit/Bash to those paths ⁱⁿᶠ.
  - Fails if a model judge errs. Guard: command hook for exact facts; model judge for coverage only.

### Design D (mine, weakest, not built only from verified mechanisms): Turn split with the native lock, then a human message unlocks
1. The required skill sets `disallowed-tools: Write Edit NotebookEdit` (M10) so for the skill's own turn the agent cannot write. It does its before-building checks and writes them in the reply.
2. A hook records the checks text from `last_assistant_message` (H hooks.md:2748) to a file. Which events a skill's frontmatter accepts, including a `Stop`-type event: NOT ESTABLISHED (the Stop-to-SubagentStop conversion is documented for subagent hooks, H hooks.md:660). Safer: a settings/plugin Stop hook does this.
3. The restriction "clears when you send your next message" (SK skills.md:405), so the user's next message is the unlock; a settings/plugin PreToolUse hook (`onFailure: block`) on Write/Edit denies until the checks file exists.
- **Sources:** M1, M10, M7; SK skills.md:405, 605-613, 632.
- **Strongest case for:** uses skill-file features for the in-turn lock; no model judge; a human is in the loop at the unlock.
- **Strongest case against, with the failure and its guard:**
  - Fails because it is a one-turn lock, not a conditional unlock (the removal clears at the next user message whether or not the checks were done). Guard: the real unlock is the PreToolUse check on the checks file (step 3); `disallowed-tools` is an extra, not the gate.
  - Fails if the recording Stop hook crashes (Stop has no `onFailure`, H hooks.md:951-953). Guard: step 3's gate treats a missing checks file as "not proven."
  - Fails if the skill-frontmatter event is unsupported. Guard: test with `/hooks` after invoking the skill (H hooks-guide.md:985), or use a settings/plugin hook.

## 5. One-line summaries of the candidate designs
- **A:** Plan-mode gate: deny writes until the approved plan (checked by hook at ExitPlanMode) is saved as a receipt, with fail-closed recorders and a ConfigChange guard.
- **B:** Run the skill's work in a user-level agent (started by the Agent tool, @-mention or `--agent`) whose own hooks, alive only during the run, gate writes and the final hand-back on a proof file.
- **C:** Ledger of tool calls plus a fail-closed PreToolUse check on the final action against a step list kept in a router-owned file or the skill's `metadata`.
- **D:** Turn split: `disallowed-tools` locks the skill's turn, a settings-level PreToolUse check on a checks file is the real unlock (weakest).

## 6. Open items (NOT ESTABLISHED)
- Which hook events a skill's frontmatter accepts (only PreToolUse is shown).
- A "skill finished" event.
- Whether a hook can switch the session into plan mode on its own.
- Whether a skill or hook can start `/goal`.
- Exact PreToolUse/PostToolUse `tool_input` shape for the Skill tool (only the `skill` key via U plugin-evals.md:190).
- Whether TaskCompleted fires without Task tools.
- Whether `onFailure: block` covers prompt/agent hooks.
- Whether `SubagentHandback` exists outside auto mode, and whether a skill-started subagent receives it.
- **Whether a user-level agent's frontmatter hooks fire when that agent is started by a skill's `context: fork` + `agent:` (H sub-agents.md:761 lists other start paths only).**
- **How a command hook finds the SKILL.md of the skill that was called (`${CLAUDE_SKILL_DIR}` is substituted only in skill text and `allowed-tools`, SK skills.md:494).**
- **Whether the plan-file write that precedes ExitPlanMode passes through PreToolUse (H hooks.md:1945).**
- Whether the `ConfigChange` `skills` matcher covers personal-skill and plugin files.
- Whether installing a mod/plugin writes settings.
- Receipt for this revision: none yet. Needs a separate check agent.
