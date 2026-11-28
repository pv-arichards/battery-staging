---
name: inventory-relevant-installed-skills
kind: subagent-task
subagent_folder: subagents/02-inventory-relevant-installed-skills
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a94d4327f81f19e6c
agent_type: general-purpose
model: sonnet
background: false
launched_at: 2026-10-07T22:27:25-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a94d4327f81f19e6c.jsonl
parent_transcript_line: 224
---

# Task

The brief the parent gave, verbatim:

````text
Read-only inventory task. Do not write or edit any file. Do not run anything that changes state.

Goal: from the installed Claude Code skills/plugins, identify the ones that matter for building an Obsidian-based, agent-traversable knowledge vault (daily briefs, meeting-note analysis, learning tracker, wins/lessons log, cache of researched sources and troubleshooting, orphan-note detection, self-improvement logging). Overlap among skills is likely; flag it.

Where to look (read the actual SKILL.md or plugin manifest in full before judging; do not judge from the one-line description):
- /Users/andre.richardson/.claude/skills/
- /Users/andre.richardson/.claude/plugins/ (find skills with: find /Users/andre.richardson/.claude/plugins -name SKILL.md)
- /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/ (find -name SKILL.md under the plugin_* dirs)
Start with these candidates, then add any others you find that fit: obsidian-notes, obsidian-vault (desktop-commander and shazam variants), vault-anything (vault, vault-update), mind-plus-plus (knowledge-search, daily-brief, process-meeting-emails, capture-idea, weekly-review), reef, alexandria (librarian, recall, teach), scaffold (context-save, sync-context, consolidate, session-end), cognee-memory, learning-planner, supermatt (teach, research, domain-modeling, to-spec, triage, wayfinder), memory-agent, harness-designing (hd-maintain), mindmap.

Output, under 600 words: a table with columns skill | what it actually does (from the file) | fits which need | overlap with | verdict (adopt / maybe / skip) | file path read. Then 5 lines: the smallest set to adopt so the user is not overloaded, and the conflicts to resolve between them. Label anything you did not fully read as [Unverified].
````

# Definition of done
Returned its findings to the parent in chat. No output file was required.

# Outputs
- none
