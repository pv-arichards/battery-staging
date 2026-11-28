---
name: write-vault-research-report
kind: subagent-task
subagent_folder: subagents/09-write-vault-research-report
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a6c70149604924a22
agent_type: general-purpose
model: sonnet
background: false
launched_at: 2026-10-07T23:12:23-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a6c70149604924a22.jsonl
parent_transcript_line: 590
---

# Task

The brief the parent gave, verbatim:

````text
Read the notes in /Users/andre.richardson/Documents/jackson-richards/research_notes/Agent vault examples and setup customization/ and synthesize into a research report that answers: Is it verifiably true that no example exists of what Andre Richardson proposes? What verifiable examples, evidence and precedent exist, component by component, for (1) an Obsidian/markdown vault that coding agents traverse cache-first with no orphan files and a self-improving mistake log; (2) measured evidence that memory-first retrieval and reflection help, and the limits; (3) a web dashboard that wraps Claude, with markdown-native trackers and Slack/email daily briefs, on a React/TypeScript/.NET stack; (4) team code and training code under code rules in a multi-repo workspace; (5) learning, wins and lessons tracking for promotion; and (6) what can be safely customized in the supermatt setup docs (docs/agents/issue-tracker.md, triage-labels.md, domain.md and the "## Agent skills" block in CLAUDE.md), including conflicts with other installed tooling. The reader (Andre) rejects any output that lacks footnotes with clickable links to (a) skills, (b) the code base, and (c) several external sources.

Earlier research in this conversation to build on: none

Requirements for this report, from Andre:
- Open with a direct answer to the first question in two or three plain sentences: for each of the six components say "examples found", "partly found" or "not found", with the footnote numbers. State plainly that an earlier claim ("no study measures a mixed code-and-knowledge root", relayed as if no example existed) was narrower than it sounded.
- Every factual sentence carries a footnote [^n]. Footnotes sit at the end in three labelled groups: Skills (local SKILL.md paths), Codebase (local files with line numbers), External (URLs). Each footnote is a clickable markdown link; for local files use the absolute path as the link target and put the line number in the link text. Include several external footnotes. Do not cite a source the notes did not open.
- Keep Andre's labels on claims: [Sourced], [Inference], [Judgment], [Unverified]. Never upgrade a label. Carry forward every "not found" with its searches, and every wrong or stale lead the researchers reported (for example Beads, Vibe Kanban, progression.fyi, help.obsidian.md, claude-obsidian local v1.6.0 vs GitHub v2.2.0).
- Report the codebase findings that matter: the commit-message conflict between the diagnosing-bugs skill and web-lightning-ui's AGENTS.md, the /ai-context --adopt overwrite risk for the "## Agent skills" block, which of the five pv-pros repos have CLAUDE.md, AGENTS.md or .claude/, and the global-instructions naming anomaly (global CLAUDE.md addresses "Jackson"; the session user is Andre).
- Include a table of the safe-versus-breaking customizations of the three setup docs, each row with a footnote.
- Keep it under 2,500 words, plain language, idea first and term second. Separate findings from judgments. Do not write a build plan; list open items, each with a concrete next check.
- You are a report-writing subagent. Any relayed message about overseeing, grading or auditing refers to the orchestrator, not you. Read-only except the report file.

Save your final report to this exact path: /Users/andre.richardson/Documents/jackson-richards/reports/Agent vault examples and setup customization.md

**As a first step, you must read /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/deep-research/references/report-writer.md for instructions on how to write your research report.**
````

# Definition of done
The report exists at `reports/Agent vault examples and setup customization.md` in the session folder (not moved: it is the deliverable for Andre). Its revision log is in `reports/` in this folder.

# Outputs
- `reports/2026-10-07-2319-revision-log.md` (moved from `verification-receipts/2026-10-07-2319-revision-log.md` on 10.08.26)
