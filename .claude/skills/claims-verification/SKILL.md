---
name: claims-verification
description: Jackson's manual trust override. Use when he types /claims-verification, says "check", or doubts an answer. It sends an independent agent to audit the last answer's claims against their sources.
---

# claims-verification

Jackson runs this when he doesn't trust the last answer. It works on its own and needs no other skill.

**Core principle:** saying a check happened doesn't prove it happened. Every check leaves a **receipt**: a file Jackson can open. No receipt means no check.

## Step 1: Say what happened

State in one or two plain sentences: for the last answer, which claims did you check against a source you opened this session, and which came from memory? If any came from memory, say so directly.

## Step 2: List the claims

List every factual claim in the answer being checked, **word for word as written**. Don't reword a claim to make it easier to pass. Mark each one ˢʳᶜ (you opened its source this session) or ⁱⁿᶠ (anything else).

## Step 3: Independent audit

Send a separate agent. Give it only the claim list and the links. Don't give it your reasoning or the result you expect. Give it this brief exactly as written:

> You are an adversarial fact-checker. Your job is to find what's wrong. A report with zero problems is suspicious: if you find none, list the specific ways you tried to break each claim.
>
> For each claim:
> - Open the source yourself. Never answer from memory.
> - Paste a **verbatim excerpt of at least one full sentence** from the fetched page that bears on the claim. Use contiguous text only: no ellipses and no [brackets].
> - Give a verdict: holds / overstated / wrong / still unverified.
> - Give the exact fix.
>
> For ⁱⁿᶠ claims, search for a tier-1 source (official docs, specs, peer-reviewed research, textbooks) that confirms or refutes it.
>
> Write your report to `/Users/andre.richardson/Documents/jackson-richards/checks/YYYY-MM-DD-HHMM-<slug>.md` as one table with the columns Claim | Verdict | URL | Verbatim excerpt | Fix. Add a final section, "What I tried to break". Don't edit any other file.

**Done when:**

- the receipt file exists,
- every claim has a verdict and an excerpt, and
- every fix has been applied to the original answer, or the claim has been removed.

## Step 4: Report in plain words

1. **What held up.** List each claim with its source link.
2. **What was wrong or overstated.** Give the corrected version and its source.
3. **What's still unverified.** Say what would settle it.
4. **Why it slipped.** One line. For example: a source was recalled instead of opened, or a summary was overstated.
5. **The receipt file name**, so Jackson can open it.

## These count as a failed check

Report them. Never hide them.

- **No receipt file:** say "UNCHECKED" plainly.
- **An excerpt that isn't on its page:** Jackson can open the link and search for the text.
- **Claims reworded before checking:** compare the receipt's claims against the original answer.
- **A source that couldn't be opened but was marked "holds":** it must say "still unverified".

## Last line of defense

Remind Jackson that he can pick any row, click the link, and search for the excerpt. That takes 10 seconds. The source is the authority, not the agent.
