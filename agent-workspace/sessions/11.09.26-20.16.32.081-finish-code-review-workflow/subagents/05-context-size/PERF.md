# Context size after compact: measurements and ledger (2026-11-10)

Asked by Jackson: "Investigate why your context is already at 22% and you just came back from compaction." Then /performance-optimization.

Measure: `python3 -I measure_context.py <session.jsonl> --after-compact` (this folder). It reads the API's own usage record per reply (input + cache write + cache read tokens).

## Baseline (session a1302aac, log lines from the compact on)
- Last reply before compact: 820,609 tokens.
- First reply after compact, before any tool call: 171,349 tokens (55,260 read from cache = the fixed part shared with before the compact; 116,087 newly written = what the compact put back plus the pasted prompt).
- After the post-compact prompt's reads, skills, review run and this investigation: 248,514 tokens.
- So 171,349 of 248,514 (69%) was there before the agent did anything; 77,165 came from the work.

## What the 116,087 new tokens hold (sizes in characters from the log; tokens not split per item by the API)
- 9 skills re-loaded by the app: 91,690 chars
- helper list from plugins: 56,472; skill list from plugins: 55,105; deferred tool lists: 68,547; MCP instructions: 10,813
- CLAUDE.md + AGENTS.md + global: 37,909
- old files re-attached (superseded handoff, repoint brief, checklist, current handoff): about 26,000
- compact summary and pasted post-compact prompt: not separated in the log

## Plugins
- User settings switch on 3 plugins; 33 are installed (installed_plugins.json). Helpers and skills from many more than 3 appear in context (mind-plus-plus, glean, zizi, scaffold...). Where those switch on is NOT found yet (not in the project settings files checked). Next: research it before any change.

## Ledger (every attempt, kept or reverted)
| Idea | Baseline -> Result | Verdict | Why |
|---|---|---|---|
| Jackson turned off a few plugins (01:00, 2026-11-10) | 52 on -> 52 on (claude plugin list, 01:04); sync list still 49, last updated 00:46 | arrived 01:04:44 | sync list refreshed at 01:04:44: 49 -> 33 synced on; 52 -> 36 on in all (claude plugin list, plugins-after-2.json). Token effect not measured yet: needs a new session's first reply vs 171,349 |
| First reply in a fresh session after 16 plugins turned off (session 686910ba, 2026-11-10 ~01:20) | 171,349 -> 98,258 (45,921 cache read + 52,335 cache write; log line 39, measure_context.py with no flag) | measured, approximate | Not like-for-like: the baseline is the first reply after a compact (it carries the compact summary and re-attached files); this is a fresh side session started from another session (it carries the task brief instead). The drop of 73,091 tokens mixes the plugin cut with that difference. Note: the newest .jsonl at run time was the parent session a1302aac, not this one; this session's own log 686910ba was measured instead. |
