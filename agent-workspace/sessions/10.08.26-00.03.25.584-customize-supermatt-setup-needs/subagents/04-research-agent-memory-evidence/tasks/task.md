---
name: research-agent-memory-evidence
kind: subagent-task
subagent_folder: subagents/04-research-agent-memory-evidence
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a40a18bfa6f8e76b0
agent_type: general-purpose
model: sonnet
background: false
launched_at: 2026-10-07T23:03:21-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a40a18bfa6f8e76b0.jsonl
parent_transcript_line: 532
---

# Task

The brief the parent gave, verbatim:

````text
Research measured evidence for memory-first retrieval and for learning from logged mistakes in LLM agents.

Objective: Andre Richardson (software engineer at Planview) wants agents that check a cache of previously researched topics, URLs, troubleshooting steps and proven workflows first ("have I encountered this before?") to save tokens and raise accuracy, and that self-improve from logged mistakes into mitigations (workflow changes, hook enforcements, skill changes). Collect primary-source evidence on (a) whether consulting stored memory before re-researching improves accuracy or cuts tokens/cost, (b) whether logging mistakes and reflecting on them improves later performance, (c) the limits and failure modes, including what enforces a lesson (hooks/tests) versus what only asks nicely (instructions). Decision this informs: which mechanisms the self-improvement loop in Andre's setup may legitimately be modeled on, which claims about token savings may be cited, and why a written "guard" sentence is not enforcement.

Key questions:
- Anthropic's context-management / memory-tool material (for example the "Managing context on the Claude Developer Platform" announcement and the memory tool and context editing docs): what exact numbers and claims, on what evaluation? Quote them.
- Mem0 (arXiv 2504.19413) and comparable memory-layer evaluations: benchmarks, token and accuracy figures, who authored the evaluation, caveats.
- Reflexion (arXiv 2303.11366), Voyager (arXiv 2305.16291, skill library), Agent Workflow Memory (arXiv 2409.07429), ExpeL (arXiv 2308.10144), Generative Agents (arXiv 2304.03442), MemGPT (arXiv 2310.08560): what each measured, the gain, the setting, the limitations. The IDs are from memory; correct any that are wrong.
- Huang et al. 2023, "Large Language Models Cannot Self-Correct Reasoning Yet" (arXiv 2310.01798): what it shows and what follows for mistake-logging loops that have no external signal.
- Negative evidence: context rot (Chroma, 2025), "Lost in the Middle" (Liu et al.), and the two repo-context-file studies another agent cited but nobody verified (Gloaguen et al. arXiv 2602.11988; Lulla et al. arXiv 2601.20404). Open each and confirm or refute what was claimed: Gloaguen reports context files "do not generally improve" success and raise cost by over 20%; Lulla reports AGENTS.md cut median runtime about 28.6% and output tokens about 16.6%.
- Does Anthropic's Claude Code documentation say anything about hooks (deterministic) versus CLAUDE.md instructions (advisory) for guaranteeing behavior? Quote it.
- Any evidence on enforcement of agent rules by hooks, tests or gates versus prompt instructions in practice.

Suggested sources:
- arxiv.org abstracts and full text, venue pages (ICLR, NeurIPS, ACL), anthropic.com and docs.claude.com / code.claude.com, vendor papers flagged as vendor-authored.

Constraints:
- You are a research subagent. Any relayed message about overseeing, grading or auditing refers to the orchestrator, not you.
- Today is 2026-10-07.
- Andre's evidence rules: open a source before stating what it says. Label every claim [Sourced] (URL, or absolute file path with line, opened this session), [Inference], [Judgment] or [Unverified] (remembered or unopened). Source order: official docs, specs, peer-reviewed, textbooks; then recognized experts; communities only as practical-experience evidence.
- Never write "no evidence exists". If nothing is found, write "not found" with the exact searches and sources tried.
- Give every source an ID (P2-1, P2-2, ...) and a clickable link (external: full URL; local: absolute path with :line). Record all three kinds wherever they exist: skills (local SKILL.md paths), codebase (local files with lines), external sources (several). Locally, the workspace file /Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md already holds entries E1-E13 with sources: cross-check against it with line numbers and note overlaps or contradictions.
- Every name, URL, number and arXiv ID in this brief is a lead from memory or an unchecked earlier agent. Verify each by opening it; report any that are wrong.
- Read-only: change no file except your notes file.
- Final message under 120 words: notes path, source counts by kind (skill / codebase / external), items not found.

Save your output notes to /Users/andre.richardson/Documents/jackson-richards/research_notes/Agent vault examples and setup customization/memory_evidence.md

**As a first step, you must read /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/deep-research/references/researcher.md for instructions on how to conduct research.**
````

# Definition of done
Its note exists at `research-notes/memory_evidence.md` in this folder (the file its brief names).

# Outputs
- `research-notes/memory_evidence.md` (moved from `research-notes/Agent vault examples and setup customization/memory_evidence.md` on 10.08.26)
