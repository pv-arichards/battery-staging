# Research record
QUESTION: Jackson still signs in to Claude on this Mac with a second account. What does that mean for the broken handoff-doc hook copy, and which documented routes fix it?
SUCCESS: Each route's effect on the broken copy, sourced from Anthropic pages or files on this Mac; what is undocumented marked UNKNOWN; what needs Jackson listed
STARTED: 2026-11-04T18:20:52
MODE: Thorough, run in the main agent (no jx-researcher helper approved; armoury-reviewer does not exist, a fresh Sonnet reviewer replaces it). Red team by hand: the devils-advocate service is outside this Mac and needs Jackson's yes per use.

## Plan
- Decision it informs: which route Jackson picks for the broken copy (handoff section 5, routes a-e).
- Sub 1: which surface uses the broken copy (Cowork or Claude Code)? Evidence: Anthropic pages on synced plugins; the folder the copy sits in.
- Sub 2: does that surface run plugin hooks? Evidence: Anthropic component table.
- Sub 3: have the broken hooks ever run or failed on this Mac? Evidence: the second sign-in's session logs (test 1).
- Sub 4: what each route changes for the second sign-in. Evidence: loading.md, install.md.
- Rival answer: "the broken copy is harmless leftover" vs "it breaks Cowork sessions of the second account". Test 1 separates them for past sessions only.
- Cap: one round plus one follow-up; stop at a dry round.

## Search log
- save code.claude.com plugins/loading.md, plugins/install.md, desktop.md | 2026-11-04 | opened | - | -
- save claude.com/docs/plugins/platform-support | 2026-11-04 | opened | - | -
- local: second sign-in's app folder manifest (S6), session logs scan (test 1, S5), signed-in copy hooks.json (S7) | 2026-11-04 | opened | - | -
- counter-search: looked for a source saying Cowork skips hooks; the component table says Cowork loads hooks (Q18) | 2026-11-04 | opened | - | stopped, dry
- test 2 (after review): where the second sign-in's sessions loaded handoff-doc from; script saved as test-2.sh (S10). Test 1's script was not saved; test 2 repeats its date and SessionStart counts | 2026-11-04 | opened | - | -

## Quotes
Q1 S1 "Synced plugins load in Cowork sessions and in terminal sessions where you sign in with your claude.ai account"
Q2 S1 "Claude Code downloads them into the session's own environment when the session starts"
Q3 S1 "In your terminal, plugins sync only in sessions where you sign in with your claude.ai account."
Q4 S4 "Chat and Cowork read plugins from your claude.ai account, and Claude Code reads them from the machine it runs on."
Q5 S1 "In terminal sessions, a synced plugin's skills, agents, hooks, MCP servers, and LSP servers all load"
Q6 S1 "both save `"<name>@synced": false` in your user-level"
Q7 S2 line 296 "turn the plugin off on claude.ai"
Q8 S1 "a plugin that your organization marks as required on claude.ai loads even if you disabled it earlier"
Q9 S1 "Claude Code stops downloading, and the next time you start it, it moves the plugins it already synced to"
Q10 S6 line 328 ""displayName": "handoff-doc","
Q11 S6 line 331 ""installedBy": "user","
Q12 S5 line 13 "Error lines naming the broken path (Cannot find module '/Users/andre.richardson/Library/Application'): 0"
Q13 S5 line 2 "Session logs found: 9"
Q14 S5 line 3 "Newest session log date: 2026-10-11"
Q15 S5 line 14 "Sessions whose log lists the handoff-doc:handoff skill: 3"
Q16 S5 line 7 "'PreToolUse': 39, 'PostToolUse': 38} | handoff-doc hook runs: 0"
Q17 S7 line 10 ""command": "node ${CLAUDE_PLUGIN_ROOT}/scripts/inject-context.js","

Q18 S4 "Hooks (hooks/hooks.json) Ignored Loads Loads"
Q19 S3 line 574 "sources its skills, plugins, and connectors from this Customize configuration, which syncs through your claude.ai account"
Q20 S8 line 451 "Set `args` whenever the hook references a [path placeholder](#reference-scripts-by-path), since each element is passed as one argument with no quoting."
Q21 S9 line 75 "path in 849a58f8: …/T/claude-hostloop-plugins/1fe6cbe0cca62a05/plugin_01EeW65bKBVrTxXeePEi5xbA"
Q22 S9 line 76 "path in 86650c40: …/T/claude-hostloop-plugins/1fe6cbe0cca62a05/plugin_01EeW65bKBVrTxXeePEi5xbA"
Q23 S9 line 77 "path in c0ef14fc: …/T/claude-hostloop-plugins/1fe6cbe0cca62a05/plugin_01EeW65bKBVrTxXeePEi5xbA"
Q24 S9 line 25 "Broken copy hooks.json mtime: 2026-10-07 21:28:46"
Q25 S9 line 45 "log 849a58f8 date 2026-10-11 SessionStart-records 7"
Q26 S9 line 7 "cowork-clientdata-cache.json"

## Claims
C1 FACT [Q1, Q2, Q4, Q19]: Synced plugins reach two surfaces: Cowork, which downloads them into each session's own environment from the claude.ai account, and terminal Claude Code sessions signed in with that account.
C2 INFERENCE [Q26]: The broken copy sits in the app's local folder for the second sign-in, beside files named cowork-*, so it is most likely that account's Cowork store; Anthropic does not name this folder.
C3 FACT [Q11]: The second sign-in's app record lists handoff-doc with installedBy user.
C4 UNKNOWN []: Whether the second account's organization requires handoff-doc (every plugin in that record shows the same installedBy value, so the field does not answer it); Jackson can see it on claude.ai signed in as that account.
C5 FACT [Q21, Q22, Q23, Q10]: In the three second-sign-in sessions that list handoff-doc, its plugin id appears under a temporary folder (T/claude-hostloop-plugins/...), not under the spaced store; the part of that path shown has no space.
C6 FACT [Q12, Q15, Q24, Q25]: In those three sessions (last written 2026-10-07 to 2026-10-11; one began about 16 minutes before the hook file's 2026-10-07 21:28 timestamp), no hook record names a handoff-doc script and no error names the spaced path.
C7 INFERENCE [Q20, Q21]: The space bug can only bite where the spaced folder itself is the plugin root; the sessions on record used a temporary copy, so the bug most likely never triggers for the second account.
C8 UNKNOWN []: Why no hook record names a handoff-doc script in those sessions although Anthropic's table says Cowork loads plugin hooks; one candidate is the record's installationPreference of available, unexamined.
C9 FACT [Q18]: Anthropic's component table marks hooks as loading in Cowork and Claude Code and ignored in chat.
C10 FACT [Q6]: Route (a), claude plugin disable handoff-doc@synced, writes one user-level setting on this Mac.
C11 INFERENCE [Q4, Q6, Q19]: Route (a) would not reach the second account's Cowork copy, because Cowork reads plugins from the claude.ai account, not from this Mac's settings file; it would turn off the working copy for terminal sessions.
C12 FACT [Q7, Q4]: Route (b), turning handoff-doc off on claude.ai, is Anthropic's documented removal for a synced plugin.
C13 INFERENCE [Q4]: For the second account, route (b) has to be done while signed in to claude.ai as that account.
C14 FACT [Q9]: Route (c), syncClaudeAiPlugins false, makes Claude Code stop downloading synced plugins and move the ones it already synced to the trash folder.
C15 INFERENCE [Q9, Q26]: Route (c) would turn off every synced plugin Claude Code downloads on this Mac; whether it reaches the Cowork store is unknown.
C16 FACT [Q17, Q20]: The signed-in account's copy runs the same unquoted command that Anthropic says should use args when a path placeholder is involved.
C17 INFERENCE [Q17]: That copy avoids the split only because its folder path has no space; its hooks were not run in this research.
C18 UNKNOWN []: Whether Cowork keeps a local edit to the spaced store (route e) or replaces it on the next sync.
C19 NEEDS_JACKSON []: Whether he wants handoff-doc in his second account at all; if not, route (b) as that account removes it; if yes, the choice is between leaving it as is and editing it (route e, unknown whether an edit lasts).

## Red team (by hand, degraded)
- Attack: the sample is three sessions (2026-10-07 to 2026-10-11); later sessions could behave differently. Kept as a limit.
- Attack: Cowork in the cloud may load plugins differently from these local sessions; Anthropic separates the two. Not tested; limit kept.
- Rivals considered: the spaced copy is only a store (C7, likely); hooks not run because of a preference (C8, unknown); leave it (C19).
