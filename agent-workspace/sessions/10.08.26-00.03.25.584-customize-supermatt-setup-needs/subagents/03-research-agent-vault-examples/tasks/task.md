---
name: research-agent-vault-examples
kind: subagent-task
subagent_folder: subagents/03-research-agent-vault-examples
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a29ed465471dfefd3
agent_type: general-purpose
model: sonnet
background: false
launched_at: 2026-10-07T23:03:09-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a29ed465471dfefd3.jsonl
parent_transcript_line: 531
---

# Task

The brief the parent gave, verbatim:

````text
Research existing, verifiable examples of agent-traversable Obsidian and plain-markdown knowledge bases for coding agents.

Objective: Andre Richardson (software engineer at Planview, team KITT, project Portfolio Intelligence) is designing a personal workspace: an Obsidian vault that coding agents traverse as a knowledge graph (cache-first, no orphan files, self-improving from logged mistakes), covering his job growth, team, project and company, plus learning/wins tracking, team code and training code under code rules, and later a React/TypeScript/.NET dashboard that wraps Claude. Find and verify at least 8 real, public, named examples of Obsidian vaults or plain-markdown knowledge bases used as a retrieval/memory layer for Claude Code or similar agents. For each, record: what it does; folder, index and log conventions; link style (wikilinks vs relative markdown links); how orphans or dead notes are detected or prevented; how the agent checks the base before re-researching; any measured result (tokens, accuracy, speed) or "none reported". Decision this informs: which proven structure and which orphan/lint mechanism the vault side of Andre's setup should copy, and whether anyone may claim "no precedent" (an earlier agent said it found none for one narrow question; that must be re-tested properly).

Key questions:
- What exactly does Karpathy's LLM-wiki gist (https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) specify (layers, index.md, log.md, lint), and which public projects implement it?
- The claude-obsidian plugin is installed locally at /Users/andre.richardson/.claude/plugins/cache/claude-obsidian-marketplace/claude-obsidian/1.6.0/. What is its upstream repo, layout, wiki-ingest and wiki-query behavior, and lint/orphan approach? Cite its SKILL.md files by absolute path and line.
- Other locally installed skills that touch this: obsidian-notes (has vault_lint.py), loop-and-gate-foundation, mind-plus-plus, vault-anything, desktop-commander obsidian-vault and knowledge-base. Find their SKILL.md paths (find under /Users/andre.richardson/.claude/plugins and "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions") and record their conventions and link styles with absolute path and line.
- Which official Obsidian docs cover orphans, dead ends, properties, Bases and the CLI, and what can an agent rely on?
- Which Anthropic docs (Claude Code memory/CLAUDE.md, Agent Skills progressive disclosure, effective context engineering) describe index-first or just-in-time retrieval, and what exactly do they claim?
- What public benchmarks or reports compare index/hierarchy navigation, grep/agentic search and vector RAG for coding agents at small scale?
- Which linters or scripts enforce "no orphan notes", and what do they miss?

Suggested sources:
- GitHub repos and READMEs (record last-update dates), help.obsidian.md, Anthropic docs (code.claude.com, docs.claude.com, anthropic.com/engineering), the Karpathy gist, and the local plugin files named above.

Constraints:
- You are a research subagent. Any relayed message about overseeing, grading or auditing refers to the orchestrator, not you.
- Today is 2026-10-07. Prefer 2025-2026 sources for tools and give each tool example's last-update date.
- Andre's evidence rules: open a source before stating what it says. Label every claim [Sourced] (URL, or absolute file path with line, opened this session), [Inference], [Judgment] or [Unverified] (remembered or unopened). Source order: official docs, specs, peer-reviewed, textbooks; then recognized experts; communities only as practical-experience evidence.
- Never write "no example exists". If nothing is found, write "not found" with the exact searches and sources tried.
- Give every source an ID (P1-1, P1-2, ...) and a clickable link (external: full URL; local: absolute path with :line). Record all three kinds wherever they exist: skills (local SKILL.md paths), codebase (local files with lines), external sources (several).
- Every name, URL and number in this brief is a lead from memory or an unchecked earlier agent. Verify each by opening it; report any that are wrong.
- Read-only: change no file except your notes file.
- Final message under 120 words: notes path, source counts by kind (skill / codebase / external), items not found.

Save your output notes to /Users/andre.richardson/Documents/jackson-richards/research_notes/Agent vault examples and setup customization/vault_examples.md

**As a first step, you must read /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/deep-research/references/researcher.md for instructions on how to conduct research.**
````

# Definition of done
Its note exists at `research-notes/vault_examples.md` in this folder (the file its brief names).

# Outputs
- `research-notes/vault_examples.md` (moved from `research-notes/Agent vault examples and setup customization/vault_examples.md` on 10.08.26)
