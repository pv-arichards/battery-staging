---
name: research-supermatt-setup-contract
kind: subagent-task
subagent_folder: subagents/07-research-supermatt-setup-contract
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a67a026f0091cd7ff
agent_type: general-purpose
model: sonnet
background: false
launched_at: 2026-10-07T23:03:59-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a67a026f0091cd7ff.jsonl
parent_transcript_line: 535
---

# Task

The brief the parent gave, verbatim:

````text
Research what the supermatt setup docs control and which customizations of them are safe.

Objective: The supermatt plugin's setup skill writes three docs (docs/agents/issue-tracker.md, docs/agents/triage-labels.md, docs/agents/domain.md) and an "## Agent skills" block in a repo's CLAUDE.md or AGENTS.md. Andre Richardson wants to know what should go into them and what customizations make them work best for him (an Obsidian-based personal workspace with a later React/TS/.NET dashboard; learning and wins tracking; code work in separate repos). Establish from the actual skill files exactly what each doc controls, which skills consume it, what strings, paths and line formats those skills rely on, and which customizations are safe versus breaking. Decision this informs: which customizations of the setup docs Andre may make (for example an "Other" tracker stored as Obsidian notes with frontmatter, custom label strings, a domain.md that points at an existing coding standard) without breaking the consuming skills.

Key questions:
- Read in full: the setup skill and its templates under "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/setup-supermatt-skills/" (SKILL.md, issue-tracker-github.md, issue-tracker-gitlab.md, issue-tracker-local.md, triage-labels.md, domain.md). List every customization the setup skill itself offers (tracker choices, "Other" trackers, label overrides, single vs multi-context domain, CONTEXT.md vs GLOSSARY.md naming, which file hosts the block, the PRs-as-request-surface flag), with absolute path and line.
- For every consuming skill, quote the exact line(s) that reference the doc, with absolute path and line. A search found these (verify and complete it): issue-tracker.md is referenced by code-review, ideate, implement-spec, implement, orchestrate (SKILL.md and SPEC.md), refactor, ship-pr, to-spec, to-tickets, triage, wayfinder; triage-labels.md by implement, orchestrate, to-spec, to-tickets, triage; domain.md by diagnosing-bugs, ideate, improve-architecture, pr, tdd. Skill folders sit beside setup-supermatt-skills/ under the same skills directory.
- Do the consuming skills parse specific strings or line formats (Status:, Category:, Blocked by:, label names, file paths such as .scratch/<feature>/issues/NN-slug.md), or do they follow the doc's prose? Show the lines that decide it.
- Can the tracker doc describe a non-listed tracker (for example Obsidian notes with YAML frontmatter at a path outside the repo)? What must it define?
- Do any skills hard-code the default label strings? Do any skills follow extra instructions placed in domain.md (such as a pointer to an existing coding standard)?
- Upstream check: open the public repo https://github.com/mattpocock/skills, find the equivalent setup skill and templates, and say whether the installed plugin copy matches or differs (version, dates, wording). Note the GitHub URLs.
- Collision check: the installed plugin bc-harness has an "ai-context" skill and agents (ai-context-core, ai-context-docs, ai-context-inspector) said to write docs/agents/*.md files. Find those plugin files (search under /Users/andre.richardson/.claude/plugins and "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions"), list the exact filenames it writes, and say whether any name collides with issue-tracker.md, triage-labels.md or domain.md. Cite absolute path and line.

Suggested sources:
- The local skill files named above (primary), github.com/mattpocock/skills, and Claude Code skills docs at code.claude.com for how skills read repo files.

Constraints:
- You are a research subagent. Any relayed message about overseeing, grading or auditing refers to the orchestrator, not you.
- Today is 2026-10-07.
- Andre's evidence rules: open a source before stating what it says. Label every claim [Sourced] (URL, or absolute file path with line, opened this session), [Inference], [Judgment] or [Unverified] (remembered or unopened). Source order: official docs, specs, peer-reviewed, textbooks; then recognized experts; communities only as practical-experience evidence.
- Never write "not used" or "no collision" without listing the exact searches run and files read.
- Give every source an ID (P5-1, P5-2, ...) and a clickable link (external: full URL; local: absolute path with :line). Record all three kinds wherever they exist: skills (local SKILL.md paths), codebase (local files with lines), external sources (several).
- Every name, URL and number in this brief is a lead from memory or an unchecked earlier agent. Verify each by opening it; report any that are wrong.
- Read-only: change no file except your notes file.
- Final message under 120 words: notes path, source counts by kind (skill / codebase / external), items not found.

Save your output notes to /Users/andre.richardson/Documents/jackson-richards/research_notes/Agent vault examples and setup customization/supermatt_setup_contract.md

**As a first step, you must read /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/deep-research/references/researcher.md for instructions on how to conduct research.**
````

# Definition of done
Its note exists at `research-notes/supermatt_setup_contract.md` in this folder (the file its brief names).

# Outputs
- `research-notes/supermatt_setup_contract.md` (moved from `research-notes/Agent vault examples and setup customization/supermatt_setup_contract.md` on 10.08.26)
