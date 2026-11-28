---
name: probe-missing-example-verdicts
kind: subagent-task
subagent_folder: subagents/22-probe-missing-example-verdicts
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a84b7de5fe0302083
agent_type: general-purpose
model: opus
background: true
launched_at: 2026-10-07T23:47:14-04:00
state: killed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a84b7de5fe0302083.jsonl
parent_transcript_line: 1132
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

Write your report to `/Users/andre.richardson/Documents/jackson-richards/checks/2026-10-07-2344-r2-not-found-and-verdicts.md` as one table with the columns Claim | Verdict | URL | Verbatim excerpt | Fix. Add a final section, "What I tried to break". Don't edit any other file.

Material under check: the negative and verdict statements in the report at `/Users/andre.richardson/Documents/jackson-richards/reports/Agent vault examples and setup customization.md`. Find every sentence that contains "not found", "not established", "untested", "not searched", "partly found" or "examples found", plus the per-component verdict sentence in the opening paragraph, and copy each word for word as a Claim. The reader of this report challenged exactly this kind of statement: "you could verifiably not find an example?"

Method, for each claim: (1) For a "not found" or "untested" claim, run at least six genuinely different searches (different wording, GitHub repo and code search, arXiv, vendor docs and blogs, practitioner write-ups, NuGet or package registries where relevant) and open the best candidates. Verdict meaning: "holds" = after your own independent attempt it is still not found (list the exact searches); "wrong" = you found a counterexample (give its URL and a verbatim full-sentence excerpt showing it is what the claim says is missing); "overstated" = a partial or adjacent match exists (say how it differs); "still unverified" = you could not search or open enough to tell. (2) For an "examples found" or "partly found" verdict, open the cited examples and judge whether they really show what the component needs; verdict "overstated" if the examples are weaker than the verdict says, "wrong" if they do not show it. Never write that something does not exist; absence of search results is not evidence of absence. Read-only: change no file except your receipt.

Final message, under 120 words: the receipt path, the count of each verdict, and the list of claims found wrong.
````

# Definition of done
Not met. Stopped before it wrote its receipt; it left no output.

# Outputs
- none
