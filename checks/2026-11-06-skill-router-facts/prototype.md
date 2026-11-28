# Router before-tool gate: throwaway prototype (2026-11-06)

Throwaway. Lives in /private/tmp/claude-501/router-proto/. Fixtures: probe-logs/*.jsonl (real hook inputs). No live claude run, no git, no settings change.

## Files (all in /private/tmp/claude-501/router-proto/)
- common.py: record dir (env ROUTER_RECORD_DIR, default router-proto/records), session_id validation, record reader.
- record.py: PostToolUse(Skill) appends {session_id, agent_id|"main", skill}; SessionStart deletes the session's record; SubagentStart credits the helper file's `skills:` frontmatter (cwd/.claude/agents/<type>.md, then ~/.claude/agents/<type>.md, read only). Missing/unparseable helper file: prints {"fail_closed": true, ...}, exit 0.
- gate.py: `--required a,b,c`. Allows Skill, AskUserQuestion, ExitPlanMode, ToolSearch, SubagentHandback always; otherwise denies (documented deny JSON, names missing skills) unless all required are recorded for session_id + (agent_id or "main"). Any error (bad JSON, missing keys, bad session_id, corrupt record, bad args) = deny.
- test_proto.py: 10 unittest tests on real fixture lines.
- test_output.txt: saved run output.

## Test command
cd /private/tmp/claude-501/router-proto && python3 -I test_proto.py

## Result (full)
Ran 10 tests in 1.261s
OK
(all 10 ok: allow-list with nothing recorded, corrupt record denied, garbage stdin denied, helper allowed only after preload credit (and main thread of the same session stays denied), Read after Skill recorded allowed, Read before denied, record fail-closed x2, SessionStart clears, Skill call allowed.) A harmless ResourceWarning from the test's own unclosed file appears in test_output.txt.

## Weaknesses (each: what breaks / suggested fix)
1. Race, parallel tool calls: Pre of call B can run before Post of Skill call A is written; B denied or (worse) a Skill+Read batch always denies the Read. Parallel calls NOT ESTABLISHED in probe (probe-logging.md item 6). Fix: probe a parallel batch first; otherwise accept deny-then-retry.
2. Concurrent appends: two PostToolUse hooks writing one file. Small O_APPEND writes are usually atomic but not proven here; no lock. Fix: one file per (session, agent), or flock.
3. Record tampering: the record is a plain file; the agent has Bash/Write and can append a fake line or delete it. Gate is advisory against a determined agent. Fix: gate Bash/Write to the record dir (but that gate is itself bypassable via other tools), or keep the record outside agent-writable paths / use a signed record.
4. Pre-load without Post: if Skill is denied/fails, PostToolUse(Skill) may still not fire or may fire with success:false. record.py does NOT check tool_response.success, so a failed load could count. PostToolUseFailure never observed. Fix: require tool_response.success == true.
5. Slash command path: /probe-skill (R3) fires NO Pre/PostToolUse for Skill, only UserPromptExpansion. A user-typed slash skill is never recorded, so the gate would deny everything after it. Fix: record on UserPromptExpansion (command_name) too.
6. Name mismatch: PostToolUse gives `skill` as the caller typed it (bare "probe-skill"); plugin skills appear as "plugin:skill" and some have alias forms (e.g. "ckm:design"). --required "probe-skill" will not match "plugin:probe-skill". Fix: normalize both sides, or match on canonical name table; unverified which form the hook reports for plugin skills.
7. Helper "required" is ill-defined: helper preloads arrive via frontmatter `skills:`, not Skill calls (probe item 4), so required-for-helper must be the preload list; a helper with no `skills:` key and a non-empty --required is permanently denied (and cannot call Skill unless it has the tool; probe-helper has tools: Read only, though Skill is allow-listed). One --required list is applied to main and every helper alike; no per-agent_type requirement.
8. agent_type collisions: lookup is by name, cwd first then ~. Project and user (and plugin) agents with the same name: first hit wins, may not be the file Claude Code actually used. Plugin agents (plugin:agent) and built-in agents are not found at all -> fail_closed, no credit -> helper denied. Fix: confirm precedence from docs; add plugin dirs.
9. SubagentStart fail_closed is only a printed message: record.py exits 0 and nothing blocks the helper at start; the real refusal happens only later when gate denies. If gate.py is not wired for that agent, a failed credit is silent. Fix: make the failure visible (stderr/exit code per hook docs) after checking what SubagentStart output does.
10. Frontmatter parser is hand-rolled: only `skills: [a, b]` and `- a` block lists; quoted/multiline/anchors/CRLF/`skills:` indented or with comments fail or mis-parse. Misparse of a bad list could credit wrong names silently. Fix: document supported forms, test more, or reject anything unrecognized (already raises on unknown form).
11. Preload names vs frontmatter: frontmatter may name skills a helper does not actually receive (skill not found/disabled); credit is given from the file, not from what was loaded. Fix: cross-check against the helper transcript's isMeta command-name message (not available at SubagentStart).
12. SessionStart clears the record, but sources other than "startup" (resume, clear, compact) were not probed; a resumed session would lose credit and compaction may drop skill text while the record stays. Also the main session's subagent entries are not cleared per-agent; agent_id reuse unknown.
13. Stale/orphan records: no cleanup when sessions end; /private/tmp record dir grows; session_id charset check rejects ids outside [A-Za-z0-9._-].
14. Allow-list holes: allowing Agent (not listed) means helpers can only be spawned after the skill is loaded in main; the gate blocks Task/Agent and anything MCP too. Allow-listing Skill lets the agent load skills freely (intended) but also means "required" is only "was ever loaded", not "was followed". SubagentHandback is allowed for a helper that never loaded anything, so a helper can finish without work.
15. Required is global, not per-turn: once recorded, skill credit lasts the whole session; no prompt_id scoping, so a skill loaded for turn 1 satisfies turn 5.
16. Hook invocation: `python3 -I` ignores PYTHON* env but ROUTER_RECORD_DIR is read by os.environ in code; if the hook runs with a different cwd/HOME the default record path or ~ lookup may differ. Timeout/crash of the gate process itself (killed, not an in-script error) may be treated by Claude Code as non-blocking = allow: UNVERIFIED, depends on hook exit-code docs (exit 1 vs 2). Fix: verify in hooks docs under hooks-build/research/source/.
17. Test limits: fixture has only 1 helper type and 1 skill; no parallel, no plugin-name, no failed-Skill, no resume fixtures. Tests prove the script logic on real input shapes, not Claude Code's actual hook behavior (deny JSON acceptance, SubagentStart output semantics).
