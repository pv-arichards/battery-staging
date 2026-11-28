# Check receipt: research-enforcement-limits.md

- Date: 2026-11-04
- File checked: drafts/research-enforcement-limits.md (not edited)
- Checker model: Sonnet 5.5 (claude-sonnet-5-5)
- Method: raw page HTML fetched with curl (no summarizing model), tags stripped, text normalized (quotes, dashes, markdown marks, case), each quote substring-matched. Context read for every load-bearing claim. Arxiv abstract pages and arxiv.org/html/2306.05685v4 used.
- Verdict: **PASS** (with 3 non-load-bearing flags below)

## Flagged items

| Item | Status | Detail |
|---|---|---|
| "Require calibration with human graders for accuracy" (evals) | PARAPHRASE | Page says "Requires calibration with human graders for accuracy". One-letter difference. Claim matches. |
| Zheng "copies the flawed reference answers" (2306.05685v4) | NOT FOUND (author labeled it paraphrase) | Page says "LLM makes exactly the same mistake as the given answers". "Given answers" are the answers being judged, not "reference answers". The claim "judge is pushed by what it grades" holds; the word "reference" is wrong. Fix: use the real quote. |
| "EMNLP 2024 Findings" for Dong et al. (2406.11657) | NOT FOUND | arXiv abstract page lists no venue. Unverified, treat as ⁱⁿᶠ. Fix: drop venue or cite ACL Anthology. |
| JudgeDeceiver "highly effective" | FOUND | Page spells it "JudgeDeceive" in the abstract. Cosmetic. |

## Special claims against the full hooks docs (code.claude.com/docs/en/hooks)

- Stop-hook exit 2 blocks: CONFIRMED. Event table row: "Stop | yes | Prevents Claude from stopping, continues the conversation". Also "a hook that blocks by exiting 2 routes the same way as reason".
- "Model-based hooks aren't deterministic": NOT stated on the hooks page. It is on the best-practices page (code.claude.com/docs/en/best-practices), verbatim: "A prompt or agent hook asks another model to decide, so it isn't deterministic either. For real enforcement, use a command or http hook". The report cites best-practices for it, so the citation is right. Hooks page confirms prompt/agent hooks exist and block via `{"ok": false, "reason": ...}`.
- `additionalContext` quote: CONFIRMED ("stop and subagentstop also accept hookSpecificOutput.additionalContext").
- The report's "hooks page two-thirds read" limit is now closed: Stop section and prompt/agent hook sections exist and match the report's use.

## Quote table (all others)

| # | Source | Quote | Status |
|---|---|---|---|
| 1 | claude.com blog | "will almost always conform to Inter fonts, purple gradients on white backgrounds" | FOUND |
| 2 | blog | "samples from this high-probability center" | FOUND |
| 3 | 2406.11657 | "low and inconsistent agreement with human ground truth" | FOUND |
| 4 | 2406.11657 | "The personas typically used are often overly simplistic, resulting in low predictive power" | FOUND |
| 5 | 2306.05685 | "position, verbosity, and self-enhancement biases" | FOUND |
| 6 | demystifying-evals | "Require(s) calibration with human graders for accuracy" | PARAPHRASE |
| 7 | blog | "leads to significant improvement" | FOUND |
| 8 | blog | "generate distinctive interfaces without per-request prompt engineering" | FOUND |
| 9 | define-success | "qualitative measures can be valuable if consistently applied" | FOUND |
| 10 | define-success | "Rate coherence from 1 (nonsensical) to 5 (perfectly logical)" | FOUND |
| 11 | demystifying-evals | "create clear, structured rubrics to grade each dimension of a task" | FOUND |
| 12 | 2406.11657 | "much higher agreement (above 80%) on high-certainty samples for binary tasks" | FOUND |
| 13 | 2306.05685 | "over 80% agreement" (GPT-4 vs controlled and crowdsourced human preferences) | FOUND |
| 14 | best-practices | "evidence: the command it ran and its output, or the screenshot" | FOUND |
| 15 | demystifying-evals | "give the LLM a way out" | FOUND |
| 16 | 2310.01798 | "LLMs struggle to self-correct their responses without external feedback" | FOUND |
| 17 | 2310.01798 | "their performance even degrades after self-correction" | FOUND |
| 18 | best-practices | "A reviewer that's asked to find problems will always find something" | FOUND |
| 19 | best-practices | "A prompt or agent hook asks another model to decide, so it isn't deterministic either" | FOUND |
| 20 | 2407.00215 | "hallucinated bugs that could mislead humans" | FOUND |
| 21 | 2404.13076 | "scores its own outputs higher than others'" | FOUND |
| 22 | 2306.05685v4 | "copies the flawed reference answers" | NOT FOUND (see flags) |
| 23 | building-effective-agents | "it's crucial for the agents to gain 'ground truth' from the environment at each step" | FOUND |
| 24 | building-effective-agents | "when we have clear evaluation criteria" | FOUND |
| 25 | building-effective-agents | "the LLM can provide such feedback" | FOUND |
| 26 | best-practices | "Deterministic: you configure the instruction, and Claude Code (the harness) has to execute this" | FOUND |
| 27 | hooks | Stop exit 2 "Prevents Claude from stopping, continues the conversation" | FOUND |
| 28 | best-practices | "that never saw your conversation" | FOUND |
| 29 | best-practices | "that limit is enforced by Claude Code rather than requested in a prompt" | FOUND |
| 30 | 2407.00215 | "models catch more bugs than human contractors paid for code review" | FOUND |
| 31 | 2407.00215 | "human-machine teams of critics and contractors catch similar numbers of bugs" | FOUND |
| 32 | demystifying-evals | "better to grade what the agent produced, not the path it took" | FOUND |
| 33 | 2502.13069 | "Models struggle to distinguish between well-specified and underspecified instructions" | FOUND |
| 34 | 2405.12063 | "the limited practical utility of current LLMs in identifying and clarifying ambiguous user queries" | FOUND |
| 35 | 2405.12063 | "yield only marginal enhancements in identifying ambiguity" | FOUND |
| 36 | 2405.12063 | "may result in overconfidence in LLMs" | FOUND |
| 37 | 2512.21120 | "consistent under-clarification bias" across ten LLMs ("ten representative LLMs") | FOUND |
| 38 | agent-sdk/approvals | "You can't add your own questions to this flow" | FOUND |
| 39 | agent-sdk/approvals | "AskUserQuestion is not currently available in subagents" | FOUND |
| 40 | 2502.13069 | "up to 74% over the non-interactive settings" | FOUND |
| 41 | 2504.16331 | "52% good question rate (30% absolute increase)" | FOUND |
| 42 | 2504.16331 | "fine-tunes an LLM to identify ambiguities and request clarification before code generation" | FOUND |
| 43 | 2410.13788 | "This allows LLMs to learn to ask clarifying questions" | FOUND |
| 44 | 2512.21120 | "substantially improving robustness across ambiguity conditions" | FOUND |
| 45 | best-practices | "Ask Claude to interview you instead" | FOUND |
| 46 | best-practices | "Interview me until you could write the spec, then write it to SPEC.md" | FOUND |
| 47 | agent-sdk/approvals | "it calls the AskUserQuestion tool" | FOUND |
| 48 | building-effective-agents | "Agents can then pause for human feedback at checkpoints or when encountering blockers" | FOUND |
| 49 | 2403.17710 | "highly effective"; "these defenses are insufficient" | FOUND |
| 50 | 2402.14016 | "scores can be drastically inflated" | FOUND |
| 51 | 2402.14016 | "judge-LLMs are significantly more susceptible to these adversarial attacks" (absolute vs comparative) | FOUND |
| 52 | 2306.05685v4 | GPT-4 position consistency 65.0% | FOUND (Table 2 default prompt 65.0%) |
| 53 | hooks | "also accept hookSpecificOutput.additionalContext" | FOUND |
| 54 | develop-tests | "Code-based grading: Fastest and most reliable" | FOUND |
| 55 | Dong et al. venue "EMNLP 2024 Findings" | n/a | NOT FOUND (unverified) |

## Not checked

- Report's own inferences marked ⁱⁿᶠ (design of PreToolUse deny gate, `onFailure: "block"` usage beyond the quoted line) were not source-checked; the best-practices page does mention `onFailure: "block"`.
- Arxiv full-text PDFs not read beyond abstract pages, except 2306.05685v4 full HTML. Quotes from abstracts are matched to abstract text; no quote depends on body text elsewhere.
