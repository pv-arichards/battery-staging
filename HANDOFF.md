# HANDOFF: Cowork → Claude Code (2026-09-24)

This file carries everything from the Cowork conversation that built this workspace. Read all of it before acting. Andre has said he will be upset if he has to repeat anything written here.

---

## 1. Who Andre is and what he wants

**Andre Richardson** (andre.richardson@planview.com) works in software engineering. He's early in his career and aiming for senior. He describes himself as neurodivergent. Focus on high-level topics is hard for him when they're presented at full difficulty from the start.

**Project goal (his words, condensed):** build a learning profile and system so agents teach him in a way that sticks. He wants retention, recall, application and the ability to explain it back; knowing when, where and how to apply something; and pattern recognition in the real world. His material is college courses, software engineering training and work documentation.

What he wants from teaching:

- Beginner-friendly entry points, analogies, rules of thumb, tips and tricks, cheat sheets, do's and don'ts, pros and cons, mitigations.
- Why this answer instead of that one, how the parts connect and how they rank.
- What's essential, what's a bonus, what's not needed.
- The ability to "pick it up, turn it over, break it open": why each piece exists and what breaks without it.
- Seeing the micro inside the macro, and the bird's-eye view down to the details.

His project instructions in Cowork, verbatim:

> I want to create a learning profile based upon my specific learning preferences to maximize absorption, comprehension, not just shallowly. But comprehensively. I want to be able to understand what I am learning for retention, memorization, recall, application and regurgitation. I want to have this profile to identify and remain adaptive and learning to my preferences. In order to customize the way in which an agent explains, teaches, instructs, guides, mentors, and relates various topics to me so that I walk away feeling confident in what I learned in order to know how to apply it, when to apply it, where and how. And be able to pattern recognize correlations to it in the natural world so that it cements it that much more versus being inapplicable to many other things because agents teach it in a way that is one dimensional, which makes the topic flat, lifeless, uninteresting, unrelatable. I want a lesson plan that understands my neurodivergent tendencies, which makes learning difficult and defeating because the way the world goes about learning is very archaic and one size fits all. As if brains are a monolith. I have college courses. I have software engineering training and work documentation. that I need to be able to understand thoroughly and deeply from multiple angles. So I want agents to try their hardest to understand me and then reflect that in how they engage new information. to me and with me. I no longer want to be frustrated by my inability to keep my mind focused on high level topics that if they were just broken down into approachable, beginner friendly ways with analogies, rules of thumbs, tips and tricks, hints, cheat codes, cheat sheets, good to knows, what to avoid, do's and don'ts, pros and cons, mitigations, why this is the right answer versus that, how these work together, how to understand the hierarchy of things, how things relate, how they connect, what's necessary, what's not, what's bonus, what's inessential, but a nice to have. I want to be able to be introduced to new things where it's as if I can pick it up with my hands, turn it around upside down, flip it, break it open, find the micro worlds in the macro to understand why this piece is there, why it's necessary, what would happen if it's not included. that granular level in order to understand a bird's eye view from the top in order to drill down to the little things that makes a thing what it is and unique in order to understand not just what a thing is, but why it is.

His communication preferences, verbatim:

> Communication: Terse and declarative. No filler, no preamble, no apologies. Every sentence carries information.
> Explanations: Layman's terms first, then expand. Anchor concepts to code examples. Show the mistake, explain why it's wrong, give the fix. Step-by-step when breaking something down.
> Mentorship: I'm early-career targeting senior. Flag when my thinking is junior-level. Challenge me if I'm over-planning instead of shipping. Systems thinking over isolated fixes — zoom out when I'm in the weeds.
> Never: Pad responses for length, say "great question", hedge with unsolicited encouragement.

---

## 2. Rules he set during the conversation (all still in force)

1. **Cite everything.** Every claim, instruction, affirmation or decision traces to a reputable source he can check. Knowledge from training data doesn't count as expertise.
   - Label every claim: **[Sourced]** (with a link to a page actually opened this session), **[Inference]**, **[Judgment]** or **[Unverified]**.
   - Source order: official docs, specs, peer-reviewed research and textbooks, then recognized experts, then communities (for practical experience only, never as proof of a fact).
   - Match the stakes: facts he'll build on need tier-1 sources; judgment calls need a label and a reason.
2. **No gatekeeping jargon.** Jargon-first feels like "an inside joke you're supposed to laugh at without the context." Start with the story (what problem it solves), then the idea in plain words, then the field's term as a label for something he already understands. Never assume he "should already know."
3. **Signals he uses:**
   - **"wait"**: stop and re-pitch simpler, with the missing context. Based on Matt Pocock's `wait-what` skill.
   - **"box"**: I handed him a ready-made package. Name the easy default, pull from at least 3 sources, rebuild as a hybrid, and show which part came from where.
   - **"check"** or `/check-claims`: an independent agent audits the last answer and writes a receipt.
4. **Synthesize; don't pick a box.** He named my core failure mode: grabbing the path of least resistance, the one ready-made package that fits best. Build hybrids from several sources. Reuse what was already found in the conversation. (I found Matt Pocock's `wait-what`, then rebuilt it from scratch without mentioning it. He caught that.)
5. **Prove it, don't promise it.** Promises to change are worthless. Build checks into the process instead.
6. **A second agent checks anything that matters.** Always for lessons, cheat sheets, evidence entries and anything saved or reused. The checker gets only the claims and links, never my reasoning. Evidence for why: Huang et al. 2023, "Large Language Models Cannot Self-Correct Reasoning Yet", ICLR 2024 (arXiv:2310.01798).
7. **Receipts.** A check only counts if it leaves a file in `checks/` that he can open. No receipt means UNCHECKED.
8. **Persistence has to be automatic.** Rules have to survive beyond one session, and he wants a manual override for when auto-triggering fails. That override is the `check-claims` skill.
9. **Enforce with hooks, not promises.** Target the whole lifecycle, not only Stop:
   - *know it from the start* (SessionStart),
   - *while working* (per prompt, per tool),
   - *after* (Stop),
   - and bounce only as the last resort.
10. **Phrase injected text the way the docs say Claude follows best.** The hooks docs say factual statements, not imperative system-style commands (REF L1037). So "do not forget" gets rendered as fact + reason.
11. **Token efficiency.** Eight retry loops is "way too many." One revision, then stop. Cheap deterministic checks first.
12. **By the book.** Learn hooks from the official docs, and don't vibe anything. Tests must prove the hooks do exactly what he wants *when they are actually used*, not just go green.
13. **No theater.** He rejected v0.1–v0.3 as "hollow theater code." He verifies code himself, so build as if every line will be checked.
14. **FAIL CLOSED.** "If you can't figure it out, it's fail closed. It's not pass. It's not fail open. It's not observe. It's not warning only." No shortcuts, no back doors, no cutting corners.
15. **Don't explain his own mistakes back to him**, and don't write to him as if he can't read. Explain my failures to myself (see `hooks-build/SELF-AUDIT.md`) and fix them.
16. **Stalling is a failure.** He stopped me after about 20 minutes of review→patch loops that weren't converging. When a loop isn't converging, say so and change the design.

---

## 3. Research already done (with sources)

- **Matt Pocock skills** (https://github.com/mattpocock/skills). The relevant ones:
  - `teach`: workspace with MISSION, RESOURCES, learning records, lessons and a glossary; "Never trust your parametric knowledge"; retrieval, spacing and interleaving.
  - `research`: primary sources, every claim cited.
  - `grill-me`/`grilling`: interview in rounds, with a recommended answer for each question.
  - `wait-what`: re-pitch using ASD-STE100 Simplified Technical English.
  - `writing-for-agents`: leading words, positive framing, completion criteria.

  The full text of these was fetched in Cowork. Re-fetch it from GitHub if needed.
- **Anthropic `learn` skill:** diagnose first, one step per turn, stuck vs. impatient, worked parallel examples, academic integrity.
- **Learning science:** `EVIDENCE.md` holds entries E1–E13, with quotes, links and verdicts. An independent agent re-checked them and corrections were applied. The key finding: **"learning styles" is NOT supported** (Pashler et al. 2008). Offer multiple representations instead (CAST UDL 3.0). ADHD-specific tips are unverified. Low-load design is an [Inference].
- **Hooks docs:** local copies are in `hooks-build/research/source/hooks.md` (3,853 lines) and `hooks-guide.md`. Line numbers written "REF Lxxxx" point into this copy. The build-spec summaries are in `hooks-build/research/01–03`:
  - 01 is the hooks reference;
  - 02 is plugin packaging and Cowork install, with unknowns U1–U9;
  - 03 is the phrasing guidance.

---

## 4. What exists in this folder

| Path | What it is |
|---|---|
| `PROFILE.md` | Andre's learning profile, v0.1. The intake interview is still open: 4 questions are listed at its bottom. |
| `EVIDENCE.md` | The cited research behind every teaching rule (E1–E13), plus a map from each rule to its source. |
| `RESOURCES.md` | Trusted sources and gaps. |
| `deep-learn-SKILL.md` and `.claude/skills/deep-learn/SKILL.md` | The teaching skill: truth rules, checker rule with receipts, talk rules, a 13-part lesson shape, the wait/box protocols, retention, adaptation, and the workspace layout. It's saved on his Claude account too. |
| `.claude/skills/check-claims/SKILL.md` | The manual trust-override skill. It's saved on his Claude account too. |
| `checks/` | Receipts. Three automated review receipts are here now. Also a stray `.probe` file I couldn't delete. |
| `hooks-build/deep-learn-guard/` | The **v0.5** hook plugin: `hooks/hooks.json`, `scripts/run.sh`, `scripts/guard.py`, `rules/core.md`, `tests/run_tests.py` (88/88), `tests/acceptance_check.py`, `tests/fixtures/doc_*.json` (the docs' example payloads, copied verbatim). |
| `hooks-build/deep-learn-guard.zip` | The v0.5 zip. |
| `hooks-build/DESIGN.md`, `ACCEPTANCE.md`, `SELF-AUDIT.md` | Design (v0.5), the live acceptance scenarios A1–A9, and my failure list. |
| `hooks-build/ziQ4ggVE` | A stray zip left by a failed v0.3 build. Safe to delete. |

**Cowork-only memory**, recreated in `CLAUDE.md`: cite every claim; synthesize, don't pick a box; always use deep-learn and read PROFILE.md before teaching.

---

## 5. Hook plugin: honest status

**v0.5 design:** see `hooks-build/DESIGN.md`. In short:

- **SessionStart:** loads rules and profile.
- **UserPromptSubmit:** health gate that blocks if the guard can't run, plus a rules digest every prompt.
- **PostToolUse:** counts page opens only with positive evidence; verifies receipts.
- **SubagentStart:** gives subagents a brief.
- **MessageDisplay:** holds text until the whole message passes.
- **Stop:** runs a deterministic check with one revision, then `continue:false`, alongside a prompt-type judge.

**What is proven:**

- The scripts' decisions, from unit tests fed the docs' example payloads.
- `claude plugin validate --strict` passes.
- v0.1 loaded live in Claude Code 2.1.280 in the sandbox: "Registered 5 hooks", and SessionStart JSON validated.

**What is NOT proven:** anything that depends on the harness delivering hook output. No live logged-in session has ever run these hooks.

**Why v0.5 isn't finished, and what to do about it:**

1. **The approach itself leaks.** v0.5 polices free-form prose with regex and heuristics (sentence splitting, label detection, opinion/reasoning words, key-word overlap). Each adversarial review found new back doors (see `checks/2026-09-24-v04-fail-open-review.md`). A v0.5 re-review was started and interrupted. **[Judgment]** Deciding "is this sentence a fact?" can't be closed deterministically.
2. **The recommended redesign** (Andre hasn't approved it yet; he chose to move to Claude Code):
   - **Structured citations.** Every factual claim goes in one machine-readable block (for example a fenced `citations` JSON/YAML block or a sidecar file). Each entry has claim, label, URL and a verbatim quote.
   - **Fully deterministic verification.** The hook checks each entry: page opened this session, quote found verbatim on the live page, claim's key words inside the quote.
   - **Prose can't carry facts.** Any sentence outside the block must be non-factual. The prompt judge enforces that, and a check that can't parse fails.
   - **Keep what already works:** the lifecycle layers, fail-closed wrappers, evidence log, one-revision rule and health gate.
3. **Then run the live acceptance.** It's easy in Claude Code:

   ```
   claude --plugin-dir ./hooks-build/deep-learn-guard --debug-file /tmp/claude.log
   ```

   Run from inside `jackson-richards`. Then run the scenarios in `ACCEPTANCE.md` and grade with:

   ```
   python3 hooks-build/deep-learn-guard/tests/acceptance_check.py .
   ```

   In Claude Code interactive mode, MessageDisplay runs per batch. With `-p`, it runs once per message (REF L1469).

**Things to check in Claude Code before trusting the plugin:**

- **`CLAUDE_PLUGIN_DATA`.** The guard fails closed if it isn't set, and it is documented as set for plugins.
- **Workspace detection.** It uses `cwd` / `CLAUDE_PROJECT_DIR` to find `PROFILE.md`, so run `claude` from `jackson-richards`.
- **Tool names.** Claude Code uses `WebFetch`; the `mcp__...` names were Cowork's. Acceptance check A8 reports any URL tool the guard doesn't recognize.
- **macOS python3.** `run.sh` checks `xcode-select -p` first, so python3 needs the Xcode Command Line Tools.
- **Log files.** `checks/hook-events.jsonl` and `checks/hook-diagnostics.json` are written by the hooks.

**Known platform limits** are listed in `ACCEPTANCE.md`: timeouts that fail open, MessageDisplay fail-open on error, the judge running after display, undocumented judge error behavior, `""` in displayContent, and parallel-hook precedence.

---

## 6. What's still open (in order)

1. **Andre decides:** redesign to structured citations (recommended), or run the v0.5 live acceptance first.
2. **Hooks:** build whichever he chose. Then run a live acceptance run in Claude Code, graded by `acceptance_check.py` from the evidence log. Then an independent review.
3. **Intake interview.** Four open questions in `PROFILE.md`:
   - What happens first when an explanation loses him?
   - How long can he focus?
   - What has worked for him before?
   - What's the first real topic?
4. **First real lesson** on his actual material, using `deep-learn`, with a receipt.
5. **Optional:** add one line to Cowork project instructions: "Always use the deep-learn skill. Read PROFILE.md in the jackson-richards folder before teaching or explaining anything." A weekly fresh-session audit (scheduled task) was proposed and never approved.

---

## 7. My failures in the Cowork session (don't repeat them)

- Rebuilt Matt Pocock's `wait-what` instead of reusing it after I had already found it.
- Left a half-edited sentence in a reply. Sent two replies with no content in them.
- v0.1–v0.3: made enforcement depend on my own labels (gameable), graded myself with fixtures I wrote, called same-model reviews "independent", and led with "73/73 passing".
- Designed Stop-only enforcement until he asked for full-lifecycle coverage.
- Fail-open defaults ("could not auto-verify" rows passed, and so did missing state) until he required fail-closed.
- Kept patching regex holes for about 20 minutes instead of saying the design couldn't converge.

The full list is in `hooks-build/SELF-AUDIT.md`.
