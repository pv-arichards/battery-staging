# Speech guard red-team (2026-11-04)

Tool: reasoning-services devils-advocate, session 1184b752-2b1b-4627-bb7e-53b437475ef1, run in a separate session. Methods: attacker, skeptic, pessimist and auditor viewpoints, plus an assumption check, a 2-week premortem and an attack tree. Coverage was 4 of 4 viewpoints, with none failed.

## Would change the design
1. Whether the judge can be trusted is unproven. Its accuracy was measured on 5 bad examples, which is too few to give a reliable number, and only 13 real "wordy" examples exist in his history.
2. A cut-only rewrite can drop a fact he needs, and nothing shows him what was dropped. The premortem rated this "Silent Censor" outcome high probability.

## Costly
3. Three routes get past the guard: visible thinking, words sent through tools, and notes before tools. The research record confirms each one.
4. Repeated rewrites and notices could block work. The premortem rated this high probability.

## Noise (generic, nothing specific to this design)
- "Security audit and penetration testing", "risk review board".
