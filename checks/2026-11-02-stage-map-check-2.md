# Check: stage-map.md (draft 2), 2026-11-02. Reviewer: Sonnet, high effort, read-only. Verdict: NOT SOUND (fixable)

Citations opened: 33. Correct: all except two ranges. Wrong: (a) map G6 cites hooks.md:1603-1610 for "cannot block and fails open"; those lines are the intro. Right lines: 1613 (fails open) and 1655 (no decision control). (b) G3 cites hooks.md:953-954; 953 is Stop/SubagentStop, 954 is background hooks.

Draft-1 findings: #2 mostly fixed (checks marked mine; stage 2's tool scope Write/Edit/Agent still unmarked). #3, #4, #5 (except UserPromptExpansion, hooks.md:1555, not listed), #6 (number check dropped), #7, #9 fixed. #1 only partly fixed: stage 4 checks nothing, and mid-turn chat text before the last tool call is still unchecked until Stop (G2 only half says so).

New findings
1. G3 is wrong. hooks.md:798: on Stop, SubagentStop, TaskCompleted, exit 2 with empty stdout and stderr saying a file is missing ("No such file or directory") is a NON-blocking error. So (a) the built wiring `python3 -I ... || exit 2` fails open when python or the script is missing; (b) a C4 failure message ("file X does not exist") may fail open. Fix: add to G3; test the exact stderr text; word C4 messages so they avoid "missing file" phrasing, or print JSON `decision: block` on stdout (hooks.md:2808).
2. Stage 4 is redundant. PreToolUse deny reason is "shown to Claude" (hooks.md:1962), so re-injecting it each batch spends tokens for nothing; "a check failure is still open" has no source (stage 3 is silent). Fix: drop stage 4, or say what only it can carry.
3. Stage 2 scope: C1-C3 on every Write/Edit/Agent text will block code, docs and helper prompts that contain shell commands (C1 "was run"). Built check_commands_run.py is a Stop script reading a reply, not a Write. Fix: scope stage 2 to draft/Jackson-facing files only, mark scope (mine).
4. Transcript lag, hooks.md:734: transcript may not include the current turn's latest messages. Built scripts read the transcript (C1 order, C5, undo-asked). Not a gap in the map. Fix: add as G7; C5 for the current prompt should use the UserPromptSubmit `prompt` field.
5. Stage 1 says context only when a skill is hidden/missing; built check_named_skills.py adds context for every named skill (lines 202-209). Fix: align.
6. SubagentStop also fires for internal agents (hooks.md:2593); helper evidence needs agent_id (hooks.md:255) or C1 reads the wrong agent's commands. Add to stage 5/G5.
7. Stage 5 has no loop limit; the book states the 8-block cap and stop_hook_active for Stop (hooks.md:2746) and says SubagentStop uses the same decision control (2618); whether the cap applies to SubagentStop is not stated. Add as a GAP.
8. Q1 doubles every reply's output tokens; against "no wasted tokens" it needs Jackson's explicit yes (already asked).
