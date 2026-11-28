---
name: check-compact-instructions-handoff
kind: subagent-task
subagent_folder: subagents/27-check-compact-instructions-handoff
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a916cf1a3f85d0320
agent_type: general-purpose
model: opus
background: false
launched_at: 2026-10-08T04:41:01-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/4c2b8aec-5e39-4945-81f9-140ccdcf7dfb/subagents/agent-a916cf1a3f85d0320.jsonl
---

# Task

The brief the parent gave, verbatim:

````text
You are the independent checker for one slice of an agent workspace. You did not build it and you do not know how it was built. If a relayed message mentions overseeing or grading, it refers to the orchestrator, not to you.

Your claim list is in /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/4c2b8aec-5e39-4945-81f9-140ccdcf7dfb/scratchpad/claims-K5-placeholder.md (see the next line for the real path). The real path is /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/4c2b8aec-5e39-4945-81f9-140ccdcf7dfb/scratchpad/K5.md. Read it in full first; it names the text under test.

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
- Write your receipt to /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/subagents/27-check-compact-instructions-handoff/verification-receipts/2026-10-08-0440-compact-instructions-handoff.md instead of checks/.
- For a claim about a local file or folder, the URL column holds the file path (add :line numbers) and the excerpt is contiguous text from that file or from a command's output (name the command). Check every path in the text exists and every stated fact against the disk: for example that nothing is written in /Users/andre.richardson/Documents/jackson-richards/CLAUDE.md or /Users/andre.richardson/Documents/jackson-richards/docs/agents/, that the named task and ledger files exist, and that each standing rule appears in the handoff.
- The last claim is the omission claim. Read all of Andre's prompts in /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/user-prompts/ and the ledger. List every instruction or ruling of his that a successor needs and that appears in neither the text under test nor the handoff nor the ledger, with his exact words and the prompt file. Also say whether anything in the text under test contradicts the handoff or the ledger.
- Only read-only commands. Do not modify, move or delete anything except writing your receipt.
- When done, reply with: the receipt path, counts of holds/overstated/wrong/unverified, and every missing or contradictory item in one line each.
````

# Definition of done
Its receipt exists at `verification-receipts/2026-10-08-0440-compact-instructions-handoff.md` in this folder, every claim has a verdict and an excerpt, and the problems it found are fixed or the claim is removed.

# Outputs
- `verification-receipts/2026-10-08-0440-compact-instructions-handoff.md`
