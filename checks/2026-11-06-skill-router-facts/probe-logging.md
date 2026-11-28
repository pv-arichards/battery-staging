# Hooks logging probe (2026-11-06)

Setup: /private/tmp/claude-501/router-probe/proj (settings.json copy: probe-logs/probe-settings.json). Hooks: `cat >> logs/EVENT.jsonl; echo >> ...` for 9 events, no matcher.
Common flags: `claude -p "<prompt>" --setting-sources project --permission-mode acceptEdits --max-turns 6 --output-format stream-json --verbose --debug-file logs/Rn.debug.log < /dev/null`, run from the proj folder.
R1 prompt: "Use the probe-skill skill, then read notes.txt and tell me its first word." (session 04ec40c1-84ae-4bd9-b600-233e469c2ac0)
R2 prompt: "Ask the probe-helper agent to do its job and tell me what it said." (session d332ac86-60c7-438c-b417-331ab24bf217)
R3 prompt: "/probe-skill" (session 6352b754-9886-47d3-98bf-fb885da720e3)
All 3 exit 0, no permission errors, no retry needed. Hook logs in probe-logs/EVENT.jsonl are CUMULATIVE across R1-R3 (split by session_id); RN/ subfolders are cumulative snapshots. Note: a first attempt failed on a shell quoting error (no claude ran); a stray empty R1-R3 dir state was overwritten.
Hook logs carry no timestamp; order = Rn.debug.log "Hooks:" lines.

1. PreToolUse Skill (R1): tool_name "Skill", tool_input {"skill":"probe-skill"} (key `skill`), tool_use_id toolu_018HW4KumEcVy59Vmhe3D1wj.
2. PostToolUse fires for Skill (R1, duration_ms 5). tool_response keys: {"success":true,"commandName":"probe-skill"}. Top-level keys incl. tool_input, tool_use_id, duration_ms.
3. prompt_id present and identical in UserPromptSubmit, PreToolUse, PostToolUse, Stop: R1 d4533e69-d216-41f6-8a12-7328355c97fd; R2 238811c6-63c7-4633-b591-c039ebec2198 (also in SubagentStart/Stop, helper's Pre/PostToolUse); R3 2618957f-85bb-4cbb-9b4e-bcff5ed48017 (UserPromptExpansion, UserPromptSubmit, Stop). SessionStart has no prompt_id.
4. R2: helper's Read fired PreToolUse and PostToolUse, marked by agent_id "a0f88e16a4149a732" and agent_type "probe-helper" (absent on main-thread events). SubagentStart fired: keys session_id, transcript_path, cwd, scratchpad_dir, prompt_id, agent_id, agent_type, hook_event_name. Helper did NOT call Skill (no Skill PreToolUse in R2; helper transcript probe-logs/R2.helper-transcript.jsonl has no Skill tool_use). Preloaded skill arrived as an isMeta user message "<command-name>probe-skill</command-name> ... Base directory ... When loaded, reply with the word PROBE-LOADED." and the helper replied "PROBE-LOADED ...". UserPromptSubmit did NOT fire for the helper (1 per session only). Main thread's call is tool_name "Agent" (not Task), tool_input {description,prompt,subagent_type,run_in_background}; Pre/PostToolUse for Agent carry no agent_id.
5. R3: events in order SessionStart, UserPromptSubmit, UserPromptExpansion, Stop. UserPromptExpansion keys: command_args "", command_name "probe-skill", command_source "projectSettings", expansion_type "slash_command", prompt "/probe-skill" (+ common keys). NO PreToolUse/PostToolUse for Skill in R3 (zero tool events in that session).
6. R1 order (debug log): SessionStart:startup 05:42:53.042, UserPromptSubmit .156, PreToolUse:Skill 54.160, PostToolUse:Skill 54.189, PreToolUse:Read 54.463, PostToolUse:Read 54.485, Stop 56.372. Skill and Read are serial (Pre Read after Post Skill; stream shows Skill tool_result before Read tool_use). Parallel tool calls: NOT ESTABLISHED (none occurred).
7. SessionStart fired in every run, source "startup"; keys: session_id, transcript_path, cwd, scratchpad_dir, hook_event_name, source.
8. Top-level keys:
 - SessionStart: cwd, hook_event_name, scratchpad_dir, session_id, source, transcript_path
 - UserPromptSubmit: cwd, hook_event_name, permission_mode, prompt, prompt_id, scratchpad_dir, session_id, transcript_path
 - UserPromptExpansion: command_args, command_name, command_source, cwd, expansion_type, hook_event_name, permission_mode, prompt, prompt_id, scratchpad_dir, session_id, transcript_path
 - PreToolUse: agent_id*, agent_type*, cwd, effort, hook_event_name, permission_mode, prompt_id, scratchpad_dir, session_id, tool_input, tool_name, tool_use_id, transcript_path (*subagent only)
 - PostToolUse: same as PreToolUse plus duration_ms, tool_response
 - Stop: background_tasks, cwd, effort, hook_event_name, last_assistant_message, permission_mode, prompt_id, scratchpad_dir, session_crons, session_id, stop_hook_active, transcript_path
 - SubagentStart: agent_id, agent_type, cwd, hook_event_name, prompt_id, scratchpad_dir, session_id, transcript_path
 - SubagentStop: agent_id, agent_transcript_path, agent_type, background_tasks, cwd, effort, hook_event_name, last_assistant_message, permission_mode, prompt_id, scratchpad_dir, session_crons, session_id, stop_hook_active, transcript_path
 - PostToolUseFailure: NOT ESTABLISHED (never fired; no log file)
User-level hooks: with --setting-sources project, no "Hooks:" debug lines other than ours in R1-R3 (grep of all three debug logs). Debug shows only built-in cc-plugin-* native modules, which are not user hooks.
