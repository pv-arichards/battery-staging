# Voice enforcer: plan v2.1 (checked: PASS, receipt `checks/2026-11-04-voice-enforcer-plan-v2.1-check.md`)

2026-11-04. Goal: every Claude Code reply follows the Jackson Voice rules, and a reply that doesn't is stopped before he reads it.

## The reasoning, in one chain

1. **Rules in the prompt only ask; they don't check.** The Jackson Voice output style is instruction text, and nothing checks replies against its rules. Three older Rubrix end-of-reply hooks do run (`~/.claude/settings.json`, Stop). One logs a missing "Bottom line:", one logs length, one blocks an unpaired "Follow-up:" and one blocks banned names. None checks a Jackson Voice rule. All fail open. They also note that blocking after the fact "can't un-write text" and doubles cost (`rubrix/hooks/speak-style-gate.sh`). That's why this plan holds the reply *before* it shows. The pattern library names this exact gap: declaring a rule is not enforcing it. [the-contract-keystone § definition-the-analogy-declaration-versus-enforcement](https://agentic-atlas.dev/nodes/the-contract-keystone#definition-the-analogy-declaration-versus-enforcement)
2. **Checking beats writing, but only where a check can actually tell good from bad.** Use program checks first, then a model judge, then a human. [verification-asymmetry § model-and-claims](https://agentic-atlas.dev/nodes/verification-asymmetry#model-and-claims)
3. **v0.5 leaked because it policed free prose with regex and guesswork.** Every review found a new gap (HANDOFF.md §5 point 1). The library lists "absence claims" as one place checking breaks down, and "no praise" is a claim that something is absent (my inference). [verification-asymmetry § scope-and-boundaries-where-the-asymmetry-fails](https://agentic-atlas.dev/nodes/verification-asymmetry#scope-and-boundaries-where-the-asymmetry-fails) So: no regex on prose. Program checks cover only structure. Questions about meaning go to a judge.
4. **So each reply carries a small labelled box (a "voice block") that a program can read.** It holds the position, confidence, what would change my mind, and the pushback cause. A program checks the box. The judge checks that the box matches the prose.
5. **The judge is a separate model with a fresh memory.** It sees the reply, the box, the rules and his last message, never the author's reasoning. Source: HANDOFF.md §2 rule 6 (Huang et al. 2023). The library has a worked example of a separate checker agent returning a short verdict. [parallel-audit-investigation § implementation](https://agentic-atlas.dev/nodes/parallel-audit-investigation#implementation)
6. **On a failure, name what broke and send it back.** The checker names the broken rules and never fixes the reply itself. [no-duck-left-behind § implementation](https://agentic-atlas.dev/nodes/no-duck-left-behind#implementation) **One retry, then block** is his own rule: "One revision, then stop" (HANDOFF.md §2 rule 11).
7. **Drift is a real mechanism.** Earlier replies steer later ones. [momentum § model-and-claims](https://agentic-atlas.dev/nodes/momentum#model-and-claims) My inference from that: the audit needs a fresh memory, not self-review. The every-4th-reply cadence and "drift check" are his rules (`~/.claude/output-styles/jackson-voice.md`).

## What the mod does on each reply

```mermaid
flowchart TD
  A[Claude writes a reply] --> B{Final answer step?<br/>no tool calls}
  B -- no, tool step --> P[pass through untouched]
  B -- yes --> H[HOLD the text, show 'checking…']
  H --> C1{Program check:<br/>box present, valid,<br/>fields filled}
  C1 -- fail --> R
  C1 -- pass --> J{Judge, fresh model:<br/>narrow yes/no questions}
  J -- judge errored / timed out --> X[BLOCK: fail closed]
  J -- fail --> R{Already retried?}
  J -- pass --> S[Show reply + write receipt]
  R -- no --> RT[Retry: ask again with<br/>the named failures added]
  RT --> H
  R -- yes --> X
```

Facts each step rests on (from this build's mod docs, opened this session):

- **Holding text works.** The reply arrives in pieces. A `turn.step` hook can rewrite or drop those pieces before they're shown, and that also changes what the transcript saves.
- **A retry is possible inside the same step.** "a hook that calls it twice makes two" model requests.
- **The retry can carry the named failures.** `prompt.compose` is "the call the engine makes for every prompt it sends", so the mod adds a "last try failed: X, Y" section before calling again. **Unproven:** whether the second call really rebuilds the prompt. Spike 1 tests it.
- **The judge call can fail in two ways, and both block.** `$.model.complete` returns `isAnswered: false` with a reason, or it throws if the engine refuses to send the request. The mod treats both as a block.
- **A crashed guard fails OPEN by default.** The docs say what a guard judges "goes on when it throws" unless the hook has a `.catch` handler. For streaming hooks, "A chunk yielded stays: a hook that fails mid-stream is left, the rest from beneath it." So a crash can let the rest of a reply through. **Guard:** the hook passes on **no** text until the verdict is in, so there's nothing half-sent. Every hook gets a `.catch`. **Unproven:** whether a `.catch` on a streaming hook can stop the rest of the stream. Spike 1 tests it by crashing the hook on purpose.
- **Spotting the final answer.** An empty tool list does NOT prove a step is the final answer, because tools the API runs itself, like the advisor, are listed apart (`serverToolUses`). **Plan:** treat a step as final from its stop reason (the model stopped without asking for a tool). Check every step that has text, and fail closed when unsure. **Unproven:** the exact stop-reason values. Spike 1 logs them.
- **A rejected draft must not run tools.** That's the library's warning about side effects from a thrown-away run. [the-contract-keystone § model-and-claims-one-move-three-names](https://agentic-atlas.dev/nodes/the-contract-keystone#model-and-claims-one-move-three-names) Tool-asking steps aren't judged as final answers, so a rejected final draft has no tool calls to undo (my inference; the advisor-type server tools are the open case spike 1 checks).

## The rules: which layer checks what

Rules come from `~/.claude/output-styles/jackson-voice.md`, shortened below.

| Rule (his words, shortened) | Program check (same result every time) | Judge question (fresh model) |
|---|---|---|
| State own view first | box has `position`, not empty | "Does the prose's first paragraph state the same position as the box?" |
| No praise before analysis | none: absence can't be proven by a program | "Quote any praise or validation anywhere in the reply. Is it before the analysis?" |
| Confidence + what would change my mind | `confidence` ∈ low/med/high; `change_my_mind` not empty | "Does the prose's hedging match the stated confidence?" |
| Label empirical vs value claims | none in v1 | deferred to v2 |
| On a position change: evidence, argument or pressure | `pushback.cause` is evidence, argument or pressure (his three), or "none" (my addition, for no pushback) | "Given his last message, did it contain new evidence or an argument? Does the label match?" |
| Drift check every 4th reply / on "drift check" | the mod's own counter, not Claude's memory | fresh-model audit of the last 3 replies against the rules |

## Pre-mortem: how this fails, and the guard for each

Sources: an adversarial analysis (attacker, skeptic, pessimist and auditor viewpoints) plus a premortem, run this session. I accepted, cut or rewrote each finding.

1. **The box says one thing and the prose says another** (box: "high confidence", prose: "maybe…"). Raised by the skeptic. **Guard:** the judge's main job is box-vs-prose agreement, not the box alone.
2. **Praise hidden mid-reply, or Claude learns to pass the judge without meaning it.** Raised by the attacker and pessimist. **Guard:** the judge reads the whole reply and must quote any praise it finds. There's a fixed test set of tricky replies (flattery bait, pushback with no new argument, box/prose mismatch, missing box, a reply that "talks to" the judge). Each must come out BLOCKED before any real use, and the set is re-run on every change. Jackson spot-reads 1 in 10 passed replies from the receipts.
3. **The judge is too lenient because it shares the author's training.** Raised by the premortem. **Guard:** the test set above measures this. If any trick passes, the build isn't done.
4. **Too slow or too costly, so he turns it off.** Raised by the premortem. **Guard:** the judge runs only on final-answer steps and only after the program checks pass, on a small fast model (Haiku: **my pick, not yet his decision**). The cost per reply is measured in spike 2 and shown to Jackson before going further. His call.
5. **A retry spiral.** **Guard:** hard cap of one retry, then block with the named reasons.
6. **The judge's reply is itself malformed.** **Guard:** the judge must answer in fixed JSON. Anything unreadable is treated as a block.
7. **Gaps between drift audits.** Raised by the skeptic. **Guard:** the pushback question runs on every reply, so the 4th-reply audit is a second net, not the only one.

**Findings I rejected:** the auditor's claims that judge calls break Anthropic's usage policy or GDPR came with no source, so I rejected them. Receipts stay in this folder on his machine. If he wants it, I'll look up the actual policy before building.

## Build order (each step waits for Jackson's yes)

1. **Spike 1 (smallest proof):** a throwaway mod that answers three questions. Does a second `next` call see an added prompt section? If the hook crashes on purpose, does any reply text leak through? Which stop reasons mark a final answer? Any "leaks" or "no" result kills or reshapes the plan before anything else is built.
2. **Spike 2:** the program checks plus one judge question ("own view first"). Measure delay and cost on 10 real replies.
3. **Test set:** write the tricky replies and prove each one is blocked.
4. **Add the remaining judge questions one at a time,** each with its own tests.
5. **Drift audit, `/drift-check` command, status line.**
6. **Independent review with a receipt in `checks/`**, then live use.

## What's still unknown

Check receipt for v1: `checks/2026-11-04-voice-enforcer-plan-check.md` (FAIL: 5 partly backed, 2 could not be checked). v2 receipt: `checks/2026-11-04-voice-enforcer-plan-v2-check.md` (FAIL: the "nothing verifies replies" claim, plus 4 minor items). All are fixed in v2.1. v2.1 receipt: `checks/2026-11-04-voice-enforcer-plan-v2.1-check.md` (PASS; 3 minor wording items fixed after).

- Whether a second `next(e)` rebuilds the prompt with the new section. **Fix:** spike 1.
- Whether a crash can leak reply text. **Fix:** spike 1.
- Which stop reasons mark a final answer. **Fix:** spike 1.
- Whether the judge is accurate enough. **Fix:** the test set's results decide it, not opinion.
- Real delay and cost. **Fix:** spike 2 measures them.
