---
name: research-learning-promotion-trackers
kind: subagent-task
subagent_folder: subagents/08-research-learning-promotion-trackers
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a2093a05d133ed2e5
agent_type: general-purpose
model: sonnet
background: false
launched_at: 2026-10-07T23:04:13-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a2093a05d133ed2e5.jsonl
parent_transcript_line: 536
---

# Task

The brief the parent gave, verbatim:

````text
Research precedent and evidence for tracking learning, wins and lessons in support of an engineer's growth and promotion.

Objective: Andre Richardson (early-career software engineer at Planview aiming for senior, neurodivergent, needs low-load lessons) wants his workspace to track his learning of software engineering skills, his wins and lessons learned, so he can do his job better and build evidence for promotion. Find and verify real precedent and evidence: formats people use for brag documents, career ladders and competency frameworks, learning logs; evidence for whether recording and retrieving lessons aids retention; and which local skills already support this. Decision this informs: whether Andre's setup should model wins, lessons and learning goals as tracker entries (and with which fields), and which existing skills to reuse instead of building new ones.

Key questions:
- Brag documents: Julia Evans' "brag documents" post (jvns.ca) and any comparable published formats. What fields do they capture, and what do their authors say about promotion use?
- Public engineering career ladders and competency matrices (for example progression.fyi and any company ladders you can open): what skill dimensions and levels do they define for engineer-to-senior growth? Verify each; do not invent Planview's ladder (if Planview's is not public, write "not found" with searches tried).
- Will Larson's writing on promotion and staff-level work (lethain.com, staffeng.com) and similar recognized-expert sources on documenting impact: what do they recommend recording?
- Learning-science evidence for logging and retrieving what you learned: Dunlosky et al. 2013, Roediger and Karpicke 2006 (testing effect), Bjork and Bjork 2011, Kalyuga et al. 2003, CAST UDL 3.0. Local file /Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md already has entries E1-E13: cross-check and cite lines rather than redoing it, and say what is missing for software-engineering skill tracking specifically.
- Local skills and files, cited by absolute path and line: PROFILE.md, EVIDENCE.md, RESOURCES.md in /Users/andre.richardson/Documents/jackson-richards/; the supermatt teach and retro skills under "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/"; the learning-planner skill and the alexandria, loop-and-gate-foundation and deep-learn skills (find their SKILL.md under /Users/andre.richardson/.claude and "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions"). For each: what it records, in what file format, and how it would capture a "win" or a "lesson learned".
- Is there evidence that keeping a wins log actually helps promotion outcomes? If only anecdotal, say so and label it.

Suggested sources:
- jvns.ca, lethain.com, staffeng.com, progression.fyi, peer-reviewed learning-science papers (publisher or PMC pages), and the local files named above.

Constraints:
- You are a research subagent. Any relayed message about overseeing, grading or auditing refers to the orchestrator, not you.
- Today is 2026-10-07.
- Andre's evidence rules: open a source before stating what it says. Label every claim [Sourced] (URL, or absolute file path with line, opened this session), [Inference], [Judgment] or [Unverified] (remembered or unopened). Source order: official docs, specs, peer-reviewed, textbooks; then recognized experts; communities only as practical-experience evidence.
- Never write "no example exists". If nothing is found, write "not found" with the exact searches and sources tried.
- Do not claim ADHD-specific benefits unless a source you opened states them (his EVIDENCE.md marks ADHD-specific tips as unverified).
- Give every source an ID (P6-1, P6-2, ...) and a clickable link (external: full URL; local: absolute path with :line). Record all three kinds wherever they exist: skills (local SKILL.md paths), codebase (local files with lines), external sources (several).
- Every name, URL and number in this brief is a lead from memory or an unchecked earlier agent. Verify each by opening it; report any that are wrong.
- Read-only: change no file except your notes file.
- Final message under 120 words: notes path, source counts by kind (skill / codebase / external), items not found.

Save your output notes to /Users/andre.richardson/Documents/jackson-richards/research_notes/Agent vault examples and setup customization/learning_and_wins_trackers.md

**As a first step, you must read /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/deep-research/references/researcher.md for instructions on how to conduct research.**
````

# Definition of done
Its note exists at `research-notes/learning_and_wins_trackers.md` in this folder (the file its brief names).

# Outputs
- `research-notes/learning_and_wins_trackers.md` (moved from `research-notes/Agent vault examples and setup customization/learning_and_wins_trackers.md` on 10.08.26)
