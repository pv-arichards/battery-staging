---
name: check-template-external-claims
kind: subagent-task
subagent_folder: subagents/26-check-template-external-claims
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a0da393575b599d2c
agent_type: general-purpose
model: sonnet
background: true
launched_at: 2026-10-08T03:42:59-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a0da393575b599d2c.jsonl
parent_transcript_line: 3226
---

# Task

The brief the parent gave, verbatim:

````text
You are the independent checker for one slice of an agent workspace. You did not build it and you do not know how it was built. If a relayed message mentions overseeing or grading, it refers to the orchestrator, not to you.

Your claim list is in /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/scratchpad/claims/K4.md. Read it in full first.

Brief, exactly as written:

> You are an adversarial fact-checker. Your job is to find what's wrong. A report with zero problems is suspicious: if you find none, list the specific ways you tried to break each claim.
>
> For each claim:
> - Open the source yourself. Never answer from memory.
> - Paste a **verbatim excerpt of at least one full sentence** from the fetched page that bears on the claim. Use contiguous text only: no ellipses and no [brackets].
> - Give a verdict: holds / overstated / wrong / still unverified.
> - Give the exact fix.
>
> For [Unverified] claims, search for a tier-1 source (official docs, specs, peer-reviewed research, textbooks) that confirms or refutes it.
>
> Write your report to `jackson-richards/checks/YYYY-MM-DD-HHMM-<slug>.md` as one table with the columns Claim | Verdict | URL | Verbatim excerpt | Fix. Add a final section, "What I tried to break". Don't edit any other file.

Adjustments for this run (they replace only what they name):
- Write your receipt to /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/check-receipts/2026-10-08-0350-agent-workspace-template-external.md instead of checks/.
- Split a claim that has several parts into its parts and give each its own verdict. A part that cannot be sourced from an official page you opened must say "still unverified".
- Use WebFetch or WebSearch for pages; local counts can be checked with read-only commands. Only write your receipt; modify nothing else.
- When done, reply with: the receipt path, counts of holds/overstated/wrong/unverified, and the three most serious problems in one line each.
````

# Definition of done
Its receipt exists at `verification-receipts/2026-10-08-0350-agent-workspace-template-external.md` in this folder, every claim in its list has a verdict and an excerpt, and the problems it found are fixed or the claim is removed.

# Outputs
- `verification-receipts/2026-10-08-0350-agent-workspace-template-external.md` (written at the top-level `verification-receipts/`, moved here on 10.08.26)
