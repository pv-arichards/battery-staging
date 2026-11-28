# 03 - How to phrase hook reminder text (Anthropic official guidance)

Retrieved 2026-09-24. Every rule below traces to a quoted Anthropic source. Anything I inferred myself is labeled **[inference, unsourced]**.

## Sources

| Tag | Source | URL |
|---|---|---|
| HOOKS | Hooks reference, "Add context for Claude" and "Stop decision control" | https://code.claude.com/docs/en/hooks.md |
| HGUIDE | Hooks guide, "Re-inject context after compaction" | https://code.claude.com/docs/en/hooks-guide.md |
| MEM | Memory docs, "Write effective instructions" and "Troubleshoot" | https://code.claude.com/docs/en/memory.md |
| CCBP | Claude Code best practices, "Write an effective CLAUDE.md" | https://code.claude.com/docs/en/best-practices.md |
| PBP | Prompting best practices (the old `claude-4-best-practices`, `be-clear-and-direct` and `system-prompts` URLs all redirect here) | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices |
| F5 | Prompting Claude Fable 5 | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5 |
| O55 | Prompting Claude Opus 5.5 | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 |
| CTX | Anthropic engineering blog, "Effective context engineering for AI agents" (Sep 29, 2025) | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |

Note: the prompt-engineering overview page (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) now only links to PBP as "the living reference". It has no phrasing rules of its own.

---

## Part 1 - Primary source: HOOKS "Add context for Claude" (quoted in full where it matters)

**How the reminder is delivered (HOOKS, Add context for Claude):**
> "The `additionalContext` field passes a string from your hook into Claude's context window. Claude Code wraps the string in a system reminder and inserts it into the conversation at the point where the hook fired. Claude reads the reminder on the next model request, but it doesn't appear as a chat message in the interface."

**Where it lands, by event (HOOKS):**
> "SessionStart and SubagentStart: at the start of the conversation, before the first prompt"
> "UserPromptSubmit and UserPromptExpansion: alongside the submitted prompt"
> "PreToolUse, PostToolUse, PostToolUseFailure, and PostToolBatch: next to the tool result"
> "Stop and SubagentStop: at the end of the turn. The conversation continues so Claude can act on the feedback."

**Size limit (HOOKS):**
> "If a value exceeds 10,000 characters, Claude Code writes the text to a file in the session directory and passes Claude the file path with a preview of up to the first 2,000 characters instead. Claude can read the file, but Claude Code doesn't ask it to."

**What belongs in it (HOOKS):**
> "Use `additionalContext` for information Claude should know about the current state of your environment or the operation that just ran:
> * **Environment state**: the current branch, deployment target, or active feature flags
> * **Conditional project rules**: which test command applies to the file just edited, which directories are read-only in this worktree
> * **External data**: open issues assigned to you, recent CI results, content fetched from an internal service"

> "For instructions that never change, prefer CLAUDE.md. It loads without running a script and is the standard place for static project conventions."

**PHRASING RULE + PROMPT-INJECTION WARNING (HOOKS), in full:**
> "Write the text as factual statements rather than imperative system instructions. Phrasing such as "The deployment target is production" or "This repo uses `bun test`" reads as project information. Text framed as out-of-band system commands can trigger Claude's prompt-injection defenses, which causes Claude to surface the text to you instead of treating it as context."

**Staleness on resume (HOOKS):**
> "For mid-session events like `PostToolUse` or `UserPromptSubmit`, when you resume with `--continue` or `--resume`, Claude Code replays the saved text rather than re-running the hook for past turns, so values like timestamps or commit SHAs become stale. `SessionStart` hooks run again on resume..."

**The docs' own example (HOOKS):**
> `"additionalContext": "This file is generated. Edit src/schema.ts and run \`bun generate\` instead."`
(This is a fact first, then a short plain request.)

**Stop hooks (HOOKS, Stop decision control):**
> "`reason` | Required when `decision` is `"block"`. Tells Claude why it should continue"
> "Use `additionalContext` when the hook is working as designed and giving Claude guidance, such as "run the test suite before finishing"."
Example value given: `"Please run the test suite before finishing"`.

**After compaction (HGUIDE, Re-inject context after compaction):**
> "Use a `SessionStart` hook with a `compact` matcher to re-inject critical context after every compaction."
Example value: `'Reminder: use Bun, not npm. Run bun test before committing. Current sprint: auth refactor.'`

---

## Part 2 - Supporting guidance, one guideline per row

| # | Guideline | Short verbatim quote | Source / section |
|---|---|---|---|
| G1 | Be explicit and specific | "Claude responds well to clear, explicit instructions." | PBP, Be clear and direct |
| G2 | Colleague test | "Show your prompt to a colleague with minimal context on the task and ask them to follow it. If they'd be confused, Claude will be too." | PBP, Be clear and direct (Golden rule) |
| G3 | Give the reason why | "Providing context or motivation behind your instructions, such as explaining to Claude why such behavior is important, can help Claude better understand your goals" | PBP, Add context to improve performance |
| G3b | Reason beats bare NEVER | Less effective: "NEVER use ellipses". More effective: "...read aloud by a text-to-speech engine, so never use ellipses since the text-to-speech engine will not know how to pronounce them." Also: "Claude is smart enough to generalize from the explanation." | PBP, Add context to improve performance |
| G3c | Reason, newest models | "Give the reason, not only the request" / "context lets it connect the task to relevant information rather than inferring intent on its own." | F5, Give the reason, not only the request |
| G4 | Say what to do, not what not to do | "Tell Claude what to do instead of what not to do" (Instead of "Do not use markdown", try "Your response should be composed of smoothly flowing prose paragraphs.") | PBP, Control the format of responses |
| G5 | Match prompt style to output | "The formatting style used in your prompt may influence Claude's response style." | PBP, Control the format of responses |
| G6 | XML tags separate content types | "XML tags help Claude parse complex prompts unambiguously, especially when your prompt mixes instructions, context, examples, and variable inputs." | PBP, Structure prompts with XML tags |
| G7 | Dial back aggressive language | "If your prompts were designed to reduce undertriggering on tools or skills, these models may now overtrigger. The fix is to dial back any aggressive language. Where you might have said "CRITICAL: You MUST use this tool when...", you can use more normal prompting like "Use this tool when..."." | PBP, Tool usage |
| G7b | Over-prompting overtriggers | "Instructions like "If in doubt, use [tool]" will cause overtriggering." | PBP, Overthinking and excessive thoroughness |
| G7c | Migration: tone down | "Tune anti-laziness prompting... dial back that guidance... may overtrigger on instructions that were needed for previous models." | PBP, Migration considerations #6 |
| G8 | Brief instructions work on newest models | "you can steer most behaviors with a brief instruction rather than enumerating each behavior by name." | F5, Strong instruction following |
| G9 | Emphasis, used sparingly | "If Claude keeps skipping one instruction, add emphasis such as "IMPORTANT" to that line alone. If you emphasize many lines, none of them stands out." | CCBP, Write an effective CLAUDE.md |
| G10 | Specific enough to check | "write instructions that are concrete enough to verify." e.g. "Run `npm test` before committing" instead of "Test your changes" | MEM, Write effective instructions (Specificity) |
| G11 | Concise = followed more | "The more specific and concise your instructions, the more consistently Claude follows them." | MEM, CLAUDE.md vs auto memory |
| G12 | Length reduces adherence | "Longer files consume more context and reduce adherence." (target under 200 lines) | MEM, Write effective instructions (Size) |
| G13 | Prune test | "For each line, ask: "Would removing this cause Claude to make mistakes?" If not, cut it. Bloated CLAUDE.md files cause Claude to ignore your actual instructions!" | CCBP, Write an effective CLAUDE.md |
| G14 | No contradictions | "if two rules contradict each other, Claude may pick one arbitrarily." | MEM, Write effective instructions (Consistency) |
| G15 | Structure | "use markdown headers and bullets to group related instructions." | MEM, Write effective instructions (Structure) |
| G16 | Context, not enforcement | "Claude treats them as context, not enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead." | MEM, CLAUDE.md vs auto memory |
| G17 | Must-happen steps: hook, not prose | "If the instruction is something that must run at a specific point, such as before every commit or after each file edit, write it as a hook instead." | MEM, Troubleshoot |
| G18 | Minimal high-signal tokens | "find the *smallest* *possible* set of high-signal tokens that maximize the likelihood of some desired outcome." | CTX, The anatomy of effective context |
| G19 | Right altitude | "specific enough to guide behavior effectively, yet flexible enough to provide the model with strong heuristics to guide behavior." Failure modes: "brittle if-else hardcoded prompts" vs. guidance that "falsely assumes shared context". | CTX, The anatomy of effective context |
| G20 | Minimal is not the same as short | "minimal does not necessarily mean short; you still need to give the agent sufficient information up front" | CTX, The anatomy of effective context |
| G21 | Attention budget | "Every new token introduced depletes this budget by some amount" | CTX, Why context engineering is important |
| G22 | No laundry lists | "teams will often stuff a laundry list of edge cases into a prompt... We do not recommend this." | CTX, The anatomy of effective context |
| G23 | Start minimal, add on failure | "start by testing a minimal prompt... then add clear instructions and examples to improve performance based on failure modes" | CTX, The anatomy of effective context |
| G24 | Per-turn reminders: short and capped | Example reminder: "The user hasn't heard from you in a while — say in a few words what you're doing, then continue." and "stop after two or three reminders rather than sending more." | O55, user-facing progress updates |
| G25 | Newest models resist injected instructions | "Claude Opus 5.5 resists indirect prompt injection, meaning instructions that arrive through tool results, web pages, and on-screen or browser content, better than any earlier Opus model." | O55, safeguards / pasted content |

---

## Part 3 - The five questions, resolved

### (a) Imperative ("Do X") or factual ("This project requires X because Y")?

- **HOOKS** is the only source that addresses hook-injected text directly, and it says **factual**: "Write the text as factual statements rather than imperative system instructions." The reason given is the injection risk: text "framed as out-of-band system commands" can make Claude show the text to the user instead of using it.
- **PBP / MEM / CCBP** are written for system prompts and CLAUDE.md, and they use imperatives freely ("Run `npm test` before committing", "Use this tool when...").
- **The hooks docs' own examples mix both.** "This file is generated. Edit src/schema.ts and run `bun generate` instead." (HOOKS). "Please run the test suite before finishing" (HOOKS, Stop). "Reminder: use Bun, not npm. Run bun test before committing." (HGUIDE).
- **Resolution [inference, unsourced, but consistent with all the quotes]:** the thing to avoid is not the imperative mood itself. It is text that *poses as a system or authority command* coming from outside the conversation ("SYSTEM: you must now...", "OVERRIDE", "Ignore previous instructions"). Safe pattern: **state the fact and the reason first, then at most one plain, polite request tied to it.** Example: "This repo's tests run with `bun test` (npm is not installed). Run `bun test` before committing." Stop hooks are the case where a short request is plainly expected (HOOKS: "Tells Claude why it should continue").

### (b) Does negative phrasing ("don't forget", "never") help or hurt?

- PBP: "Tell Claude what to do instead of what not to do." A bare "NEVER use ellipses" is labeled "Less effective".
- But PBP's "More effective" version still says "never", and it works because a reason is attached. So the fix is **positive target + reason**, not a ban on the word "never".
- CTX: skip laundry lists of edge-case prohibitions.
- **Verdict:** negatives *hurt when they stand alone*. Lead with the desired action. Keep a "never" only for a real hard line, and always give it a reason. "Don't forget X" gives Claude nothing to act on; "X is due at stop: run Y" does. **[the "don't forget" example is my inference; the rule it applies is PBP]**

### (c) ALL-CAPS / IMPORTANT emphasis on newer models?

- PBP (Tool usage): these models "may now overtrigger. The fix is to dial back any aggressive language" and move from "CRITICAL: You MUST..." to "Use this tool when...". The same point is repeated under migration #6.
- CCBP: emphasis is allowed as a **targeted fix**: "add emphasis such as "IMPORTANT" to that line alone. If you emphasize many lines, none of them stands out."
- **Not a real conflict.** The default is plain language. Add one IMPORTANT only after you've seen that exact rule get skipped. Never put it on every reminder. Hook reminders repeat every prompt or tool call, so a shouted reminder gets amplified by repetition, which is the overtriggering failure. **[the amplification point is inference]** ALL-CAPS "SYSTEM"-style framing also matches the "out-of-band system commands" pattern that HOOKS warns can trip injection defenses.

### (d) Giving the reason why

This is the strongest point of agreement across sources. PBP: explaining "why such behavior is important" helps, and "Claude is smart enough to generalize from the explanation." F5 (newest model): "Give the reason, not only the request." HOOKS' factual framing ("This file is generated...") is itself a reason. **Verdict: always include the why, in one short clause.**

### (e) Length and altitude

- Hard ceiling: 10,000 chars, and above that Claude only gets a 2,000-char preview plus a file path (HOOKS).
- Adherence falls as length grows (MEM, CCBP). The goal is the smallest set of high-signal tokens (CTX).
- Altitude (CTX): no hardcoded if/else logic, and no vague "be careful" that assumes shared context. Give a concrete, checkable heuristic.
- O55's official per-turn reminder is **one sentence**, and it is capped at 2 to 3 repeats.
- Static rules belong in CLAUDE.md, not hooks (HOOKS). Hooks carry *state* and *conditional* rules.
- **Verdict [the numbers are inference, calibrated to the sources above]:** SessionStart runs once, so a few lines of state or conditional context is fine (well under 2,000 chars). UserPromptSubmit, PostToolUse and Stop fire repeatedly, so aim for 1 to 2 sentences each.

---

## Part 4 - Conflicts between sources (flagged)

1. **Factual vs imperative.** HOOKS says factual. HOOKS and HGUIDE's own examples use imperatives ("Run bun test before committing", "Please run the test suite before finishing"). PBP and MEM use imperatives throughout. The best reading is that the danger is *out-of-band system-command framing*, not polite requests (see (a)).
2. **Emphasis.** PBP says dial back CRITICAL/MUST. CCBP says add IMPORTANT to a single skipped line. These fit together as "default plain, single targeted escalation".
3. **"Never".** PBP says to phrase things positively, but PBP's own "more effective" example keeps "never" with a reason. So the reason is what matters.
4. **Short vs sufficient.** CTX: "minimal does not necessarily mean short". Everyone else pushes concise. They fit together: cut every token that doesn't change behavior, but keep the fact and the reason.
5. **Hooks vs CLAUDE.md for rules.** MEM says a must-happen step should be a hook, but that means an *executing* hook (a block or check), not reminder text. HOOKS says unchanging instructions belong in CLAUDE.md. So an injected reminder should carry changing state and conditional rules. Real enforcement needs a PreToolUse or Stop `decision: "block"` (MEM G16/G17).
6. **Model version.** PBP says to re-check model-specific techniques against your own evals: "treat it as measured on that model and re-check it against your own evals before applying it to another." Guidance here is current for Opus 5.5 / Fable 5.x as of retrieval.

---

## Part 5 - Checklist: How to write a hook reminder

1. **Is it static?** Put it in CLAUDE.md instead. Hooks carry state and conditional rules. (HOOKS, "For instructions that never change, prefer CLAUDE.md")
2. **Must it be enforced?** Use a blocking PreToolUse/Stop decision, not reminder text. Reminders are context, not enforcement. (MEM G16, G17)
3. **Lead with a fact, not a command.** "This repo uses `bun test`." (HOOKS, factual statements)
4. **Never pose as the system.** No "SYSTEM:", "OVERRIDE", "ignore previous", or fake authority. It can trip injection defenses and Claude will surface it to the user. (HOOKS, prompt-injection warning; O55 G25)
5. **Include the why in one clause.** (PBP G3, F5 G3c)
6. **At most one plain action, phrased positively.** "Run `bun test` before committing", not "Don't forget tests". (PBP G4; HOOKS Stop example)
7. **Be concrete enough to verify.** Name the command, path or file. (MEM G10; PBP G1)
8. **Pass the colleague test.** Would a new colleague know what to do from this text alone? (PBP G2)
9. **No CAPS or CRITICAL by default.** Add one "IMPORTANT" only to a single rule you have observed being skipped. (PBP G7; CCBP G9)
10. **Keep it short.** 1 to 2 sentences for per-prompt, per-tool and stop hooks. A few lines for SessionStart. Always far below the 10,000-char file-offload threshold. (HOOKS size limit; CTX G18; O55 G24) **[exact counts are inference]**
11. **Right altitude.** Give a heuristic, not an if/else tree, and not a vague "be careful". (CTX G19)
12. **No contradictions** with CLAUDE.md or other hooks. Claude may pick one arbitrarily. (MEM G14)
13. **Wrap mixed content in XML tags** if a reminder includes external data such as CI output or issue text, so data stays apart from guidance. (PBP G6) **[applying it to hooks is inference]**
14. **Avoid volatile values in mid-session hooks,** like timestamps or SHAs, because they replay stale on resume. Put refreshable state in SessionStart. (HOOKS, resume note)
15. **Cap repetition.** Don't fire the same nudge endlessly. O55 stops after 2 to 3. Stop hooks are capped at 8 consecutive continuations. (O55 G24; HOOKS Stop decision control)
16. **Start minimal, then iterate on observed failures.** Test whether behavior actually shifts. (CTX G23; CCBP "test changes by observing whether Claude's behavior actually shifts")

### Template
```
<fact about current state or rule>, because <reason>. <one plain action, if needed>.
```
Example (PostToolUse on a generated file): "src/api/types.ts is generated from src/schema.ts, so edits to it are overwritten. Edit src/schema.ts and run `bun generate` instead."
