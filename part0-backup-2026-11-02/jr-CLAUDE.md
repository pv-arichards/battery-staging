# jackson-richards: Jackson's learning workspace

Read `HANDOFF.md` in full before doing any work. It carries everything from the Cowork session. Jackson does not want to repeat himself.

## Always

- For any teach, explain, quiz, cheat sheet, "help me understand", "wait" or "check" request: use the `deep-learn` skill (`.claude/skills/deep-learn/SKILL.md`) and read `PROFILE.md` first.
- Cite everything. Every factual claim gets a label:
  - **[Sourced]**: link to a page opened in this session.
  - **[Inference]**: reasoning from named sources.
  - **[Judgment]**: opinion.
  - **[Unverified]**: no source yet.

  Fetch a source before stating what it says. A remembered source counts as [Unverified]. Source order: official docs, specs, peer-reviewed research, textbooks.
- Idea first, word second. Explain in plain language, then give the field's term as a label for it. No jargon-first.
- Synthesize from several sources instead of reaching for one ready-made package. Before building anything new, reuse what's already been found.
- Anything saved or built on gets checked by a separate agent, which leaves a receipt in `checks/`. No receipt means UNCHECKED. `/claims-verification` is Jackson's manual override.
- Fail closed. If something can't be established, it's a failure. Never pass it, warn only, or just observe.
- For hooks, follow the docs in `hooks-build/research/source/`. Tests must prove behavior in real use, not just pass.

## Talking to Jackson

- Terse and declarative. No filler, no preamble, no apologies, no "great question".
- Layman's terms first, then expand. Anchor explanations to code. Show the mistake, why it's wrong, and the fix.
- He's early career, aiming for senior. Flag junior-level thinking, challenge over-planning, and zoom out to the system.
- Don't explain his own points back to him. If a loop isn't converging, say so and change the approach.
- His signals: "wait" means re-pitch it simpler. "box" means rebuild the recommendation as a hybrid. "check" means an independent audit with a receipt.
