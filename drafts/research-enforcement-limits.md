# Research: what a hook or mod can and cannot enforce

Date: 2026-11-04. Every source below was opened this session (ˢʳᶜ). Quotes are under 15 words. Anything marked ⁱⁿᶠ is my reasoning, not a source.

## Claim under test

"No hook or mod can make an AI coding agent (1) have good design taste, (2) think like a senior engineer, or (3) ask good clarifying questions. A mod can only block skipped steps and have a second model check results, and that judge can be fooled."

## Verdicts

| Part | Verdict | Why in one line |
|---|---|---|
| 1. Design taste | PARTLY | Guidance and rubrics measurably move output off the generic default. No source shows a judge reliably predicting one person's taste. |
| 2. Senior-engineer thinking | PARTLY | Real checks (tests, typecheck) and fresh-context critics catch real defects. Nothing makes the agent "think" like a senior. |
| 3. Good clarifying questions | PARTLY | Models under-ask, and prompting alone barely helps. Training helps, and a harness can force a human checkpoint. |
| "Judge can be fooled" | SUPPORTED | Attacks and built-in biases are documented. |
| "Mod can only block + second-model check" | REFUTED as worded | Mods can also inject context, run non-model checks, and hold for a human. |

---

## Part 1: Design taste

### Against (taste cannot be enforced)

- Default output is generic without guidance. Claude "will almost always conform to Inter fonts, purple gradients on white backgrounds." ˢʳᶜ https://claude.com/blog/improving-frontend-design-through-skills
- The same post says Claude "samples from this high-probability center." ˢʳᶜ same URL. Plain reading: taste is not the model's default.
- Judging one person's taste is unreliable. Dong et al. (arXiv 2406.11657) found "low and inconsistent agreement with human ground truth." ˢʳᶜ https://arxiv.org/abs/2406.11657
- Cause given there: "The personas typically used are often overly simplistic, resulting in low predictive power." ˢʳᶜ same URL
- Judges are biased in general. Zheng et al. examine "position, verbosity, and self-enhancement biases." ˢʳᶜ https://arxiv.org/abs/2306.05685
- Anthropic's own advice on qualitative judging: LLM graders "Requires calibration with human graders for accuracy." ˢʳᶜ https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents

### For (taste can be measurably improved)

- Guidance changes output. Typography guidance alone "leads to significant improvement." ˢʳᶜ https://claude.com/blog/improving-frontend-design-through-skills
- A skill lets Claude "generate distinctive interfaces without per-request prompt engineering." ˢʳᶜ same URL
- Anthropic says qualitative criteria are gradable: "qualitative measures can be valuable if consistently applied." ˢʳᶜ https://platform.claude.com/docs/en/test-and-evaluate/define-success
- Their own example scale: "Rate coherence from 1 (nonsensical) to 5 (perfectly logical)". ˢʳᶜ same URL
- Anthropic recommends rubrics: "create clear, structured rubrics to grade each dimension of a task." ˢʳᶜ https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Judges that report uncertainty do better. Dong et al. got "much higher agreement (above 80%) on high-certainty samples for binary tasks." ˢʳᶜ https://arxiv.org/abs/2406.11657
- Judges also do well against crowds of humans. Zheng et al.: "over 80% agreement." ˢʳᶜ https://arxiv.org/abs/2306.05685 (that is crowd preference, not one person's taste).
- Visual checking is a built-in Claude Code pattern. It says to ask Claude for "evidence: the command it ran and its output, or the screenshot." ˢʳᶜ https://code.claude.com/docs/en/best-practices

### Gap

- I found no paper that tests a judge fed one person's past approvals and rejections as reference examples and reports agreement with that person's later verdicts. Search returned only Dong et al. and loosely related recommender papers. ⁱⁿᶠ (absence of results in one search is not proof none exist). Fix: run this as an experiment on Jackson's own `TASTE.md` verdicts (hold out some, see if the judge predicts them).

### Strongest mechanism

Reference examples plus per-dimension rubric judge, with the judge allowed to answer "Unknown" (Anthropic: "give the LLM a way out") ˢʳᶜ https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents. Anything the judge is unsure about is held for Jackson. The human stays the final taste check.

---

## Part 2: Thinking like a senior engineer

### Against

- Self-review without outside signal does not work. "LLMs struggle to self-correct their responses without external feedback." ˢʳᶜ https://arxiv.org/abs/2310.01798
- Worse: "their performance even degrades after self-correction." ˢʳᶜ same URL
- Anthropic warns a reviewer invents work: "A reviewer that's asked to find problems will always find *something*." ˢʳᶜ https://code.claude.com/docs/en/best-practices
- A model-based hook is not enforcement: "A `prompt` or `agent` hook asks *another model* to decide, so it isn't deterministic either." ˢʳᶜ same URL
- Model critics can mislead. CriticGPT can produce "hallucinated bugs that could mislead humans." ˢʳᶜ https://arxiv.org/abs/2407.00215
- Judges favor themselves: "scores its own outputs higher than others'." ˢʳᶜ https://arxiv.org/abs/2404.13076 (shows why a same-model judge is weak; ⁱⁿᶠ on how strongly it applies to a Claude reviewing Claude).
- Judges can be pushed by the thing they grade. Zheng et al. found the judge can be misled by the answer it is grading: "LLM makes exactly the same mistake as the given answers". ˢʳᶜ https://arxiv.org/html/2306.05685v4

### For

- Anthropic's own rule: "it's crucial for the agents to gain 'ground truth' from the environment at each step." ˢʳᶜ https://www.anthropic.com/engineering/building-effective-agents
- This is what Huang et al. implies: the failure is "without external feedback," so tests, typechecks and linters (external, non-model) are the fix. ⁱⁿᶠ (my reading of the abstract; the abstract itself does not say external feedback works).
- Evaluator-optimizer is Anthropic's endorsed pattern, "when we have clear evaluation criteria." ˢʳᶜ https://www.anthropic.com/engineering/building-effective-agents
- Its fit test: "the LLM can provide such feedback." ˢʳᶜ same URL
- Deterministic gates exist: hooks are "Deterministic: you configure the instruction, and Claude Code (the harness) *has* to execute this." ˢʳᶜ https://code.claude.com/docs/en/best-practices
- Stop-hook gate: exit code 2 "Prevents Claude from stopping, continues the conversation." ˢʳᶜ https://code.claude.com/docs/en/hooks
- Fresh reviewer: a code review runs in a subagent "that never saw your conversation." ˢʳᶜ https://code.claude.com/docs/en/best-practices
- Reviewer with no edit rights: "that limit is enforced by Claude Code rather than requested in a prompt." ˢʳᶜ same URL
- Critics add real value: "models catch more bugs than human contractors paid for code review." ˢʳᶜ https://arxiv.org/abs/2407.00215
- Same paper: "human-machine teams of critics and contractors catch similar numbers of bugs." ˢʳᶜ same URL

### Strongest mechanism

A non-model gate first (`command` hook running tests, typecheck, lint, with `onFailure: "block"`), then a read-only fresh-context reviewer that compares the work against a written SPEC and a rubric. Grade what was produced, not the path: "better to grade what the agent produced, not the path it took." ˢʳᶜ https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents

---

## Part 3: Asking good clarifying questions

### Against

- Models do not know when to ask. "Models struggle to distinguish between well-specified and underspecified instructions." ˢʳᶜ https://arxiv.org/abs/2502.13069
- "the limited practical utility of current LLMs in identifying and clarifying ambiguous user queries." ˢʳᶜ https://arxiv.org/abs/2405.12063
- Prompting tricks barely help: chain-of-thought and few-shot "yield only marginal enhancements in identifying ambiguity." ˢʳᶜ same URL
- They may backfire: "may result in overconfidence in LLMs." ˢʳᶜ same URL
- Models answer too soon: a "consistent under-clarification bias" across ten LLMs. ˢʳᶜ https://arxiv.org/abs/2512.21120
- The SDK lets a harness show Claude's questions but not write them: "You can't add your own questions to this flow." ˢʳᶜ https://code.claude.com/docs/en/agent-sdk/approvals
- Subagents cannot ask: "`AskUserQuestion` is not currently available in subagents." ˢʳᶜ same URL

### For

- Asking pays off. Interactive handling of underspecified tasks gave gains "up to 74% over the non-interactive settings." ˢʳᶜ https://arxiv.org/abs/2502.13069
- Training works. ClarifyCoder reports a "52% good question rate (30% absolute increase)." ˢʳᶜ https://arxiv.org/abs/2504.16331
- Same paper: it "fine-tunes an LLM to identify ambiguities and request clarification before code generation." ˢʳᶜ same URL
- Training on future-turn preference labels: "This allows LLMs to learn to ask clarifying questions." ˢʳᶜ https://arxiv.org/abs/2410.13788
- A multi-turn method, ClarifyAgent, is credited with "substantially improving robustness across ambiguity conditions." ˢʳᶜ https://arxiv.org/abs/2512.21120
- Claude Code ships the behavior: "Ask Claude to interview you instead." ˢʳᶜ https://code.claude.com/docs/en/best-practices
- Its prompt: "Interview me until you could write the spec, then write it to SPEC.md." ˢʳᶜ same URL
- The tool exists for this: "it calls the `AskUserQuestion` tool." ˢʳᶜ https://code.claude.com/docs/en/agent-sdk/approvals
- Agents can pause on purpose: "Agents can then pause for human feedback at checkpoints or when encountering blockers." ˢʳᶜ https://www.anthropic.com/engineering/building-effective-agents

### Strongest mechanism

Do not trust the model to decide when to ask. Make the ask structural: no edits until a SPEC.md exists that Jackson has approved (a `PreToolUse` deny on Edit/Write until that file is present and approved). The deny gate itself is ⁱⁿᶠ (my design, built from the documented PreToolUse deny and the documented interview pattern). Fix for the weakness that the model can write a lazy spec: the spec must list its open questions, and Jackson answers them in chat (human in the loop).

---

## On "the judge can be fooled"

- Deliberate attacks work. JudgeDeceiver is "highly effective" and "these defenses are insufficient." ˢʳᶜ https://arxiv.org/abs/2403.17710
- Short phrases inflate grades: "scores can be drastically inflated." ˢʳᶜ https://arxiv.org/abs/2402.14016
- Same paper: "judge-LLMs are significantly more susceptible to these adversarial attacks" (absolute scoring more than comparative). ˢʳᶜ same URL
- Built-in bias without any attacker: position bias, where even GPT-4 gave consistent results only 65.0% of the time. ˢʳᶜ https://arxiv.org/html/2306.05685v4
- Caveat: those attacks are crafted by an adversary. A coding agent is not necessarily attacking its judge. The accident risks are bias and self-preference, not injection. ⁱⁿᶠ

## Where the original claim is wrong

- "Can only block skipped steps." A hook can also feed context back. Stop hooks "also accept `hookSpecificOutput.additionalContext`." ˢʳᶜ https://code.claude.com/docs/en/hooks
- It can run non-model checks, not just a second model. Anthropic ranks these first: "Code-based grading: Fastest and most reliable." ˢʳᶜ https://platform.claude.com/docs/en/test-and-evaluate/develop-tests
- It can hold for a human, which no model judge can fool.

## What this means for the mods (plain words)

- A mod cannot give the agent taste, seniority, or good judgment about when to ask. The sources back that part of the claim.
- A mod can make the agent's mistakes show up and stop at the right moments. That is a smaller promise than "good taste", and it is a real one.
- Rank the checks by how hard they are to fool:
  1. Plain code checks (tests, typecheck, file exists, spec approved). Cannot be talked around.
  2. A human stop (Jackson approves the spec, the design, the taste call). Cannot be fooled by wording.
  3. A rubric judge that sees Jackson's past approvals and rejections, and says "Unknown" when unsure. Useful, never final.
  4. A same-model self-check with no new evidence. Weakest. Huang et al. says it can make things worse.
- Taste: use the judge only to flag likely misses against `TASTE.md`; Jackson decides. Test the judge on held-out verdicts before trusting it.
- Senior thinking: let tests and a fresh read-only reviewer do the work. Tell the reviewer to skip style nitpicks so it does not invent findings.
- Questions: force a spec step and a human answer, not "please ask questions" in a prompt. Prompting alone is "marginal" in the evidence.
- Label each mod honestly. Say "blocks X" or "flags Y for Jackson", never "ensures good Z".

## Sources not fully read (limits of this report)

- Anthropic hooks page: read about two-thirds; the Stop section and prompt/agent-hook detail were not in the fetched text, so claims about those rely on the best-practices page. ⁱⁿᶠ for details of `"ok": false` behavior. Fix: re-fetch the Stop and prompt-hook sections.
- Fetches were summarized by a small model; quotes are as returned, not checked against full pages. Fix: spot-check against page text before relying on any single quote.
- arXiv 2607.11354 (user preference induction for judges) exists (metadata read) but the abstract could not be read, so it is not cited as evidence.
