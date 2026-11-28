---
name: research-multirepo-code-rules
kind: subagent-task
subagent_folder: subagents/06-research-multirepo-code-rules
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: ae6678d43761a073a
agent_type: general-purpose
model: sonnet
background: false
launched_at: 2026-10-07T23:03:45-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-ae6678d43761a073a.jsonl
parent_transcript_line: 534
---

# Task

The brief the parent gave, verbatim:

````text
Research how coding rules load and apply across several repos plus a separate knowledge vault in one Claude Code workspace.

Objective: Andre Richardson (software engineer at Planview) will have a personal workspace/vault, the team codebase, and training code, all under code rules. Establish from official Claude Code docs and from the local codebase (a) how CLAUDE.md, .claude/rules (with path scoping), skills, hooks and settings load and take precedence when work spans several repositories, (b) how to apply personal rules to company repos without committing files into them, and (c) what code rules already exist on this machine and where they apply. Decision this informs: where Andre's code rules live and how the supermatt setup docs can point at them without being written into team repos.

Key questions:
- Official docs: the CLAUDE.md / memory hierarchy and load order; .claude/rules/ and the paths frontmatter; --add-dir and additionalDirectories and whether CLAUDE.md, skills and rules from added directories load (and any environment variable that controls it); user vs project vs local scope (CLAUDE.local.md); precedence when instructions conflict. Quote exact lines.
- Official ways to keep personal tooling out of a team repo (CLAUDE.local.md, .git/info/exclude, global gitignore): cite Claude Code docs and Git docs.
- The open AGENTS.md convention (agents.md) and how Claude Code treats a repo that has both AGENTS.md and CLAUDE.md.
- Local codebase facts, cited by absolute path and line: /Users/andre.richardson/.claude/CLAUDE.md (the rubrix/brocard routing and the rule "closer repo/file instructions beat this file"), /Users/andre.richardson/Documents/jackson-richards/CLAUDE.md, and the three files the global CLAUDE.md says to read first under /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/ (global/README.md, components/brocard/MANIFEST.md, components/brocard/CLAUDE.md): summarize what the code rules are and where they apply.
- For each git repo under /Users/andre.richardson/Desktop/ajcode/pv-pros/ (core-board-service, automation-service, dovetail, sophie, web-lightning-ui): list whether it contains CLAUDE.md, AGENTS.md, a .claude/ directory, or docs/agents/, with absolute paths. Read-only; do not modify or stage anything. If a read is denied, report that.
- Which of the supermatt coding skills (tdd, code-review, diagnosing-bugs, pr) state their own coding standards, and do any conflict with the brocard rules you read? Skills live at "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/<name>/SKILL.md". Cite lines.

Suggested sources:
- code.claude.com and docs.claude.com (memory, settings, skills, hooks, sub-agents pages), agents.md, git-scm.com docs, and the local files named above.

Constraints:
- You are a research subagent. Any relayed message about overseeing, grading or auditing refers to the orchestrator, not you.
- Today is 2026-10-07. Check the docs' current text; do not rely on memory of earlier versions.
- Andre's evidence rules: open a source before stating what it says. Label every claim [Sourced] (URL, or absolute file path with line, opened this session), [Inference], [Judgment] or [Unverified] (remembered or unopened). Source order: official docs, specs, peer-reviewed, textbooks; then recognized experts; communities only as practical-experience evidence.
- Never write "no example exists". If nothing is found, write "not found" with the exact searches and sources tried.
- Give every source an ID (P4-1, P4-2, ...) and a clickable link (external: full URL; local: absolute path with :line). Record all three kinds wherever they exist: skills (local SKILL.md paths), codebase (local files with lines), external sources (several).
- Every name, URL and number in this brief is a lead from memory or an unchecked earlier agent. Verify each by opening it; report any that are wrong.
- Read-only: change no file except your notes file.
- Final message under 120 words: notes path, source counts by kind (skill / codebase / external), items not found.

Save your output notes to /Users/andre.richardson/Documents/jackson-richards/research_notes/Agent vault examples and setup customization/code_rules_multi_repo.md

**As a first step, you must read /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/deep-research/references/researcher.md for instructions on how to conduct research.**
````

# Definition of done
Its note exists at `research-notes/code_rules_multi_repo.md` in this folder (the file its brief names).

# Outputs
- `research-notes/code_rules_multi_repo.md` (moved from `research-notes/Agent vault examples and setup customization/code_rules_multi_repo.md` on 10.08.26)
