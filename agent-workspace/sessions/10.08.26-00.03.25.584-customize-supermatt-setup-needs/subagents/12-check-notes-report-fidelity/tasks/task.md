---
name: check-notes-report-fidelity
kind: subagent-task
subagent_folder: subagents/12-check-notes-report-fidelity
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: ab20ae8011c69a3c9
agent_type: general-purpose
model: sonnet
background: false
launched_at: 2026-10-07T23:20:01-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-ab20ae8011c69a3c9.jsonl
parent_transcript_line: 654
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

Write your report to `/Users/andre.richardson/Documents/jackson-richards/checks/2026-10-07-2319-notes-to-report-fidelity.md` as one table with the columns Claim | Verdict | URL | Verbatim excerpt | Fix. Add a final section, "What I tried to break". Don't edit any other file.

Material under check: the report at `/Users/andre.richardson/Documents/jackson-richards/reports/Agent vault examples and setup customization.md` against the six research notes it was written from, in `/Users/andre.richardson/Documents/jackson-richards/research_notes/Agent vault examples and setup customization/` (vault_examples.md, memory_evidence.md, dashboard_and_trackers.md, code_rules_multi_repo.md, supermatt_setup_contract.md, learning_and_wins_trackers.md). Read all six notes in full and the whole report.

Your scope is fidelity, not the outside web. For every sentence in the report that carries a number, a quote, a label or a "not found", copy it word for word as the Claim and find the passage in the notes it came from. The Verbatim excerpt column is the note's passage; the URL column is the note path:line. Look specifically for: (a) a claim whose label was upgraded (the note says [Unverified] or [Inference], the report says [Sourced]); (b) a changed number, percentage, version, date or name; (c) a positive example, correction or caveat in the notes that the report dropped or contradicted (the vault_examples.md note says it verified 12 examples: list which the report omits); (d) a "not found" in the report whose listed searches do not match the searches the note recorded; (e) a sentence in the report that no note supports. Also confirm the report's footnotes [^39]-[^44] point at note lines that say what the report says they say.

Final message, under 100 words: the receipt path and the count of each verdict.
````

# Definition of done
Its receipt exists at `verification-receipts/2026-10-07-2319-notes-to-report-fidelity.md` in this folder.

# Outputs
- `verification-receipts/2026-10-07-2319-notes-to-report-fidelity.md` (moved from `verification-receipts/2026-10-07-2319-notes-to-report-fidelity.md` on 10.08.26)
