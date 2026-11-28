---
name: research-agent-vault-patterns
kind: subagent-task
subagent_folder: subagents/01-research-agent-vault-patterns
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a499acfaaae179c0f
agent_type: general-purpose
model: sonnet
background: false
launched_at: 2026-10-07T22:27:19-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a499acfaaae179c0f.jsonl
parent_transcript_line: 217
---

# Task

The brief the parent gave, verbatim:

````text
Research task. Use WebSearch and WebFetch. Cite only pages you actually opened; label every claim [Sourced] (with URL, page opened this session), [Inference], or [Unverified]. Prefer official docs, specs, peer-reviewed work, then recognized practitioners; community posts only as practical-experience evidence, never proof.

Context: A user is building an Obsidian vault that AI coding agents (Claude Code) traverse as a knowledge graph/RAG, to save tokens, avoid re-researching the same sources/troubleshooting, self-improve from logged mistakes, and avoid orphan files. The same repo also holds harness code (Claude Code plugin/hook scripts, skills, a future React/TS/.NET dashboard app). Decision to inform: should the vault root be (1) the whole repo, (2) a separate vault elsewhere, or (3) a `vault/` subfolder of the repo with harness code outside the graph?

Answer with evidence:
1. Obsidian official docs: what defines a vault, how it treats non-markdown files and dot-folders, how to exclude folders from graph/search (Excluded files), and any guidance on vault-in-repo.
2. Documented patterns for agent-navigable knowledge bases: Karpathy's "LLM wiki"-style or similar write-ups, index/MOC (map of content) notes, progressive disclosure, frontmatter conventions, how agents should check a cache before re-searching. Also Anthropic's Claude Code docs on CLAUDE.md, memory, and skills progressive disclosure as they bear on token cost.
3. Orphan/dead-note detection: how it is done (Obsidian orphans, Dataview, linters, scripts) and its limits.
4. Evidence on whether mixing code and knowledge in one root hurts agent retrieval or token use (if no evidence found, say so plainly).

Output: under 700 words, a findings list with labels and URLs, then a 3-line conclusion on options 1/2/3 stating which the evidence supports and what it does NOT settle. Do not pad.
````

# Definition of done
Returned its findings to the parent in chat. No output file was required.

# Outputs
- none
