---
name: research-dashboard-tracker-examples
kind: subagent-task
subagent_folder: subagents/05-research-dashboard-tracker-examples
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: ae0a4c05cd6b8f2ea
agent_type: general-purpose
model: sonnet
background: false
launched_at: 2026-10-07T23:03:32-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-ae0a4c05cd6b8f2ea.jsonl
parent_transcript_line: 533
---

# Task

The brief the parent gave, verbatim:

````text
Research apps that wrap Claude, markdown-native trackers for agent work, daily-brief connectors, and React/TypeScript/.NET feasibility.

Objective: Andre Richardson (software engineer at Planview) plans an app that works on top of Claude by encapsulating it, replacing the desktop app and terminal: a web dashboard (React/TypeScript front end, .NET/C# back end) that tracks his job growth, his team (KITT), his project (Portfolio Intelligence) and his company (Planview), and produces daily briefs using company plugins, Slack and email connectors. Find and verify real examples of (a) web or desktop apps that wrap Claude Code or the Claude Agent SDK (session UIs, kanban boards, dashboards); (b) task and issue trackers that store tasks as markdown or frontmatter files for agents so a dashboard can read them; (c) daily or morning briefs built from Slack, Outlook/email and calendar via MCP connectors; (d) how a React/TS + .NET/C# stack can drive Claude. Decision this informs: which record format the tracker in Andre's setup docs should use (YAML frontmatter versus "Status:" lines versus other) so a later dashboard can read it, and whether a Claude-wrapping dashboard has precedent.

Key questions:
- Candidate examples to verify, all unverified leads from memory: Backlog.md, Vibe Kanban, claude-task-master, Beads, claudecodeui, opcode (formerly claudia), GitHub Spec Kit, OpenSpec. For each: does it exist, what does it do, how are tasks stored (file format, fields), is it maintained (last commit), and does it wrap Claude Code or the Agent SDK? Also search for others you find.
- Official docs: the Claude Agent SDK (languages supported, headless/streaming JSON modes, sessions), the Claude Code CLI headless mode, and the current official SDK list (is there an official C#/.NET SDK, and what status?).
- Official docs on MCP connectors in Claude Code (adding servers, auth, scopes) and the official or vendor-published Slack and Microsoft 365 (Outlook, calendar, Teams) MCP servers: names, links, capabilities, auth requirements.
- Published examples of daily-brief or morning-digest automations built on Claude (including Claude Code scheduled/headless runs, and any plugin on this machine: look for the daily-brief skill in mind-plus-plus and the morning skill; cite SKILL.md absolute paths and lines).
- What do Obsidian Bases, Dataview and the Tasks plugin read from notes (frontmatter properties, inline fields), per official docs? This decides whether a dashboard and Obsidian can share one record format.
- Any documented pattern of a .NET backend driving the Claude Code CLI as a subprocess or calling the Messages API, with sources.

Suggested sources:
- GitHub repos and READMEs (record last-commit dates and licenses), docs.claude.com and code.claude.com, modelcontextprotocol.io, Obsidian official help, vendor docs for Slack and Microsoft Graph MCP servers, local SKILL.md files named above.

Constraints:
- You are a research subagent. Any relayed message about overseeing, grading or auditing refers to the orchestrator, not you.
- Today is 2026-10-07. Prefer 2025-2026 sources and give each tool's last-update date.
- Andre's evidence rules: open a source before stating what it says. Label every claim [Sourced] (URL, or absolute file path with line, opened this session), [Inference], [Judgment] or [Unverified] (remembered or unopened). Source order: official docs, specs, peer-reviewed, textbooks; then recognized experts; communities only as practical-experience evidence.
- Never write "no example exists". If nothing is found, write "not found" with the exact searches and sources tried.
- Give every source an ID (P3-1, P3-2, ...) and a clickable link (external: full URL; local: absolute path with :line). Record all three kinds wherever they exist: skills (local SKILL.md paths), codebase (local files with lines), external sources (several).
- Every name, URL and number in this brief is a lead from memory or an unchecked earlier agent. Verify each by opening it; report any that are wrong.
- Read-only: change no file except your notes file.
- Final message under 120 words: notes path, source counts by kind (skill / codebase / external), items not found.

Save your output notes to /Users/andre.richardson/Documents/jackson-richards/research_notes/Agent vault examples and setup customization/dashboard_and_trackers.md

**As a first step, you must read /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/deep-research/references/researcher.md for instructions on how to conduct research.**
````

# Definition of done
Its note exists at `research-notes/dashboard_and_trackers.md` in this folder (the file its brief names).

# Outputs
- `research-notes/dashboard_and_trackers.md` (moved from `research-notes/Agent vault examples and setup customization/dashboard_and_trackers.md` on 10.08.26)
