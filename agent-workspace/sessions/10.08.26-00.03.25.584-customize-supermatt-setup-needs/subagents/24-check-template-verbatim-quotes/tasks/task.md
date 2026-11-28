---
name: check-template-verbatim-quotes
kind: subagent-task
subagent_folder: subagents/24-check-template-verbatim-quotes
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a4c7b9f46670e90bc
agent_type: general-purpose
model: sonnet
background: true
launched_at: 2026-10-08T03:42:50-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a4c7b9f46670e90bc.jsonl
parent_transcript_line: 3212
---

# Task

The brief the parent gave, verbatim:

````text
You are the independent checker for one slice of an agent workspace. You did not build it and you do not know how it was built. If a relayed message mentions overseeing or grading, it refers to the orchestrator, not to you.

Your claim list is in /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/scratchpad/claims/K2.md. Read it in full first. It names the transcript and the prompt folder.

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
- Write your receipt to /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/check-receipts/2026-10-08-0350-agent-workspace-template-verbatim.md instead of checks/.
- For a claim about a local file, the URL column holds the file path (add :line numbers) or the transcript line, and the excerpt is contiguous text from that file or from the output of a command you ran (name the command). Use python3 -I to compare strings exactly; the transcript is JSONL, so parse the JSON on the stated line rather than grepping raw text (escapes differ).
- Several claims may share one row only when one command proves all of them; list their ids in the row.
- Also check that each quote is attributed to the right source and that the ledger's surrounding words do not change what the quote says.
- Only read-only commands. Do not modify, move or delete anything except writing your receipt.
- When done, reply with: the receipt path, counts of holds/overstated/wrong/unverified, and the three most serious problems in one line each.
````

# Definition of done
Its receipt exists at `verification-receipts/2026-10-08-0350-agent-workspace-template-verbatim.md` in this folder, every claim in its list has a verdict and an excerpt, and the problems it found are fixed or the claim is removed.

# Outputs
- `verification-receipts/2026-10-08-0350-agent-workspace-template-verbatim.md` (written at the top-level `verification-receipts/`, moved here on 10.08.26)
