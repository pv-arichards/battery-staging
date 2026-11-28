# Check: stage-map.md (draft 3), 2026-11-02. Reviewer: Sonnet, high effort, read-only. Verdict: NOT SOUND (one blocking fix)

Citations opened: all in the map (best-practices.md:43-44, 272-288, 307; features-overview.md:231; hooks.md:27, 255, 301, 724, 733, 734, 798, 806, 949, 953, 996, 1161, 1494, 1555, 1605, 1613, 1655, 1962, 2193, 2289, 2351, 2545, 2593, 2734-2748; hooks-guide.md:1015-1030). All say what the map claims. Draft-1 and draft-2 findings: fixed or carried as G-items, except the two items under non-blocking 1 and 2 below.

BLOCKING
1. Stage 4 checks the wrong text. hooks.md:2597 and 1928: for a helper that returns its report through `SubagentHandback` (auto mode, v2.1.271+), SubagentStop `last_assistant_message` is "not the delivered report"; the report is `tool_input.message` seen by a PreToolUse/PostToolUse hook matched on `SubagentHandback`. Denying there makes the helper retry up to three times (hooks.md:1997). Fix: move stage 4 to PreToolUse on `SubagentHandback` (read `tool_input.message`, deny with the reason), keep SubagentStop only for helpers that return text; add the 3-retry limit.

NON-BLOCKING
1. Fallback timeout hole: hooks.md:949 counts a timeout as a failure, but 953 says `onFailure` does nothing on Stop/SubagentStop, and `||` cannot fire when the hook is killed. Add to G3.
2. Mid-turn chat text before the last tool call is checked only at Stop (check 1 finding 1, still partly open). G2 asks the question but does not state the consequence; line 31 "caught where they are made" overstates it.
3. Line 13 "Not exit 2" is stronger than the book: best-practices.md:272-288 and hooks.md:2816 block with exit 2; 798 excludes only the missing-file stderr case. Mark it (mine).
4. Stage 2 scope includes docs/specs and sq-private/notes, which legitimately hold commands not run this turn; C1 would block them. Add a GAP.
5. Stage 5 C1 reads which files? Main reply may report commands a helper ran (files keyed by agent_id); would false-block. State it.
6. A broken script blocks eight times (hooks.md:2746) with Claude unable to fix: wasted tokens. State it in G3.

FALLBACK (question 5): consistent. hooks.md:808 table: exit 0 plus one valid JSON object = success, fields apply; `||` makes the shell exit 0 via printf. Python missing gives 127, script missing gives python exit 2; the printf fires in both. Caveats: the script must print nothing on stdout before it fails, and must exit 0 whenever it prints its own JSON, otherwise two objects reach stdout and 808 calls that a parse failure (fail-open).
