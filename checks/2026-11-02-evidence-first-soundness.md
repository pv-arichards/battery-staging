# Soundness check: evidence-first turn design (draft 1)
Reviewer: fresh Sonnet helper, 2026-11-02. Read-only. Design: scratchpad/evidence-first-design.md
Docs fetched: https://code.claude.com/docs/en/hooks.md (4244 lines), env-vars.md (605 lines), saved in scratchpad as hooks.md, env-vars.md.

## Verdict: NOT SOUND (draft 1). Sources mostly true; mechanism has 3 blocking gaps.

## Sources bullets
1. "all five hook types" list includes UserPromptSubmit, PostToolUse, PreToolUse, Stop: TRUE (hooks.md L3873-3887).
2. Prompt hook default model = background-functionality model; `model` overrides: TRUE (L583, L3950). Docs show no Haiku default; the string "haiku" appears only in an unrelated example (L1922).
3. Stop block / reason / last_assistant_message: TRUE (L2744-2748, L2814). Note `impossible: true` on a prompt hook lets the turn END (L3930).
4. 8-cap and reset on each tool call: TRUE (L2746). Env var CLAUDE_CODE_STOP_HOOK_BLOCK_CAP: TRUE, default 8, 0 disables (env-vars.md L397).
5. PostToolUse additionalContext + decision block: TRUE (L2224-2229).
6. UserPromptSubmit 30 s default: TRUE (L414, L1480). Timeout discards output and the prompt proceeds unless onFailure "block" (L1482).

## Stage capability
- UserPromptSubmit inject context: YES, stdout or hookSpecificOutput.additionalContext, as a system reminder; capped 10,000 chars (L1050, L1518-1520). Input has `prompt`, `session_id`.
- PostToolUse sees result: YES, `tool_input`, `tool_response` (schema varies per tool), `tool_use_id`, `duration_ms` (L2188-2205). Does NOT fire on failed tools (needs PostToolUseFailure) or rejected/denied calls (L2290-2296). Design omits both: a silent gap.
- last_assistant_message: docs say "text content of Claude's final response" (L2748). Whether it includes text written before earlier tool calls in the same turn: NOT answered by the docs. Stays unverified until a test hook logs it.
- Prompt hook reading a file: NO. It is one LLM call over the hook input + prompt only (L3917-3919). An agent hook has Read/Grep/Glob, up to 50 turns, default timeout 60 s, experimental (L3985-3995, WARNING L3980).
- Stop knowing what changed since a draft: not by itself. Input has no diff. A command hook can diff last_assistant_message against the stored clean draft file.

## Findings
BLOCKING
B1. Stage 4 "prompt hook compares claims to the evidence log": a prompt hook cannot open the log. Fix: a command hook builds the input (claims + matching log entries) and runs the judge; or use an agent hook (experimental).
B2. Prompt hook `ok:false` with `impossible:true` ends the turn silently (L3930); judge errors/timeouts are non-blocking (L784) so Stop fails OPEN. Violates "fail closed". Fix: onFailure "block" on command hooks (needs v2.1.295+); never let the judge emit impossible; treat a missing verdict as a failure.
B3. last_assistant_message coverage unproven (Open fact 1). Claims in mid-turn text may escape the Stop check. Fix: also read transcript_path (may lag, L734), or test first.
NON-BLOCKING
N1. "Stop only re-checks what changed" cannot be done by the docs' fields; build the diff in the command hook.
N2. Test counts wrong: check_named_skills has 12 tests (not 14); check_commands_run has 9; 23 is the whole tools folder total (verified by running unittest).
N3. tools/check_reply.py does not exist yet (design says "run"); label as to-build.
N4. Stop does not run on user interrupt (L2734) and API errors fire StopFailure: state these as accepted gaps.
N5. UserPromptSubmit timeout drops context silently; set onFailure "block".
N6. Pre-mortem loop guard (3 blocks on the same sentence) is sound: cap resets on tool calls (L2746). Use stop_hook_active plus a counter file.
N7. A prompt hook on PostToolUse/UserPromptSubmit ends the turn on ok:false (L3938-3941); do not use there.

## Open facts settled
- Whole-reply coverage of last_assistant_message: docs silent; test it.
- Local docs copy claiming Haiku default: live docs no longer say it; always set `model` explicitly.
