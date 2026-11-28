---
name: probe-missing-example-claims
kind: subagent-task
subagent_folder: subagents/15-probe-missing-example-claims
parent_session: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
agent_id: a9223022ccb4b3730
agent_type: general-purpose
model: opus
background: false
launched_at: 2026-10-07T23:20:19-04:00
state: completed
transcript: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/subagents/agent-a9223022ccb4b3730.jsonl
parent_transcript_line: 657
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

Write your report to `/Users/andre.richardson/Documents/jackson-richards/checks/2026-10-07-2319-not-found-claims.md` as one table with the columns Claim | Verdict | URL | Verbatim excerpt | Fix. Add a final section, "What I tried to break". Don't edit any other file.

Material under check: the "not found" and "not established" statements in the report at `/Users/andre.richardson/Documents/jackson-richards/reports/Agent vault examples and setup customization.md`. They sit on lines 7, 9, 21, 27, 33, 39, 43 and 45 (open the file and copy each sentence containing "not found", "not established" or "was not searched for" word for word as a Claim). The reader of this report challenged exactly these: "you could verifiably not find an example?" Your job is to try to FIND the thing each sentence says was not found.

Method, for each such claim: run at least six genuinely different searches (different wording, different sites, GitHub code and repo search, arXiv, Anthropic docs, vendor blogs, practitioner write-ups), and open the best candidates. Verdict meaning here: "holds" = after your own independent attempt it is still not found (list the exact searches); "wrong" = you found a counterexample (give its URL and a verbatim excerpt of a full sentence showing it is what the claim says is missing); "overstated" = you found a partial or adjacent match (say how it differs); "still unverified" = you could not search or open enough to tell. Never write that something does not exist; absence of search results is not evidence of absence. Things to look for, one per claim: (1) a script or tool that checks every note is reachable by links from a root index in an Obsidian or markdown vault; (2) any measurement of an agent consulting stored research notes before re-researching; (3) any benchmark of index-first navigation versus grep versus vector retrieval on a small markdown vault; a measured hook- or skill-edit mistake loop; an independent replication of ContextCov; a controlled study of hooks versus CLAUDE.md compliance; (4) a .NET/C#-backed web dashboard that drives Claude Code or the Claude Agent SDK (check NuGet, GitHub, and Microsoft or community write-ups); (5) a published example of one personal workspace that runs Claude Code across several company repos plus a separate notes vault with per-repo rules; (6) a study linking a wins log or brag document to promotion outcomes; (7) Planview's public engineering career ladder (try planview.com, careers pages, Glassdoor-free sources only); (8) who "Jackson" is in the user's local files: search read-only under /Users/andre.richardson/.claude, /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev and /Users/andre.richardson/Documents/jackson-richards (including `git config --global user.name`) and quote the lines you find. Read-only: change no file except your receipt.

Final message, under 120 words: the receipt path, the count of each verdict, and the list of claims found wrong.
````

# Definition of done
Its receipt exists at `verification-receipts/2026-10-07-2319-not-found-claims.md` in this folder.

# Outputs
- `verification-receipts/2026-10-07-2319-not-found-claims.md` (moved from `verification-receipts/2026-10-07-2319-not-found-claims.md` on 10.08.26)
