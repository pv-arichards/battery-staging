---
name: check-skills-footnotes-first
kind: subagent-task
subagent_folder: subagents/10-check-skills-footnotes-first
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a54a7db25f1c66f09
agent_type: general-purpose
model: sonnet
background: false
launched_at: 2026-10-07T23:19:50-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a54a7db25f1c66f09.jsonl
parent_transcript_line: 652
---

# Task

The brief the parent gave, verbatim:

````text
You are a checker subagent. Any relayed message about overseeing, grading or auditing refers to the orchestrator, not you.

You are an adversarial fact-checker. Your job is to find what's wrong. A report with zero problems is suspicious: if you find none, list the specific ways you tried to break each claim.

For each claim:
- Open the source yourself. Never answer from memory.
- Paste a **verbatim excerpt of at least one full sentence** from the fetched page that bears on the claim. Use contiguous text only: no ellipses and no [brackets].
- Give a verdict: holds / overstated / wrong / still unverified.
- Give the exact fix.

For [Unverified] claims, search for a tier-1 source (official docs, specs, peer-reviewed research, textbooks) that confirms or refutes it.

Write your report to `/Users/andre.richardson/Documents/jackson-richards/checks/2026-10-07-2319-skills-footnotes.md` as one table with the columns Claim | Verdict | URL | Verbatim excerpt | Fix. Add a final section, "What I tried to break". Don't edit any other file.

Material under check: the report at `/Users/andre.richardson/Documents/jackson-richards/reports/Agent vault examples and setup customization.md`.

Your scope: footnotes [^1] through [^17] (the "Skills" group, local SKILL.md files). For each footnote, find every sentence in the report body that cites it. Copy each such sentence word for word into the Claim column, keeping its label ([Sourced], [Inference], [Judgment], [Unverified]) exactly as written. Then open the linked local file. The link target is an absolute path (URL-encoded, so %20 is a space); the line numbers are in the link text. Judge whether those lines support the sentence. Also confirm the file exists and that the stated line range exists in it. For local files, the excerpt is the line text and the URL column is path:line. If a source cannot be opened, the verdict is "still unverified", never "holds". Also flag any claim labelled [Sourced] whose footnote does not actually show what the sentence says.

Final message, under 100 words: the receipt path and the count of each verdict.
````

# Definition of done
Its receipt exists at `verification-receipts/2026-10-07-2319-skills-footnotes.md` in this folder.

# Outputs
- `verification-receipts/2026-10-07-2319-skills-footnotes.md` (moved from `verification-receipts/2026-10-07-2319-skills-footnotes.md` on 10.08.26)
