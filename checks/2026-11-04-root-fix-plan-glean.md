# Glean cross-model review of root-fix plan v1 (2026-11-04)

Reviewer: Glean chat (model reported as GPT-6 Luna). chatId b583e6ca2ffc4c7db1e71bfd8d4f9757. Its input was a summary of plan v1, not the full file. Its output is Glean's words, not Jackson's.

## Would change the plan (Glean)
1. Rank rules as mechanical / reviewable / advisory; hook only reliable signals.
2. `tool.call` and `agent.spawn` are not documented hook events. RECONCILE: noise. They are mod events in the Claude Code 2.1.317 mod API types (claude-code.d.ts), and Glean was not given that source. Still, the plan should name the mod API and its version.
3. "Explore/Plan load no CLAUDE.md" needs a version-specific test. RECONCILE: already a piece-1 probe; also cite the research record line.
4. The draft-gate trigger is easy to bypass or misfire. Fix: an explicit review mode.
5. A gate on the Agent tool doesn't stop drafts made or shown by the main agent. Define every route.
6. A brief-presence check is a reminder, not compliance.

## Costly
1. A hard session limit is a blunt proxy; pilot it first, or hand off at the threshold.
2. The tables may become paperwork; tie entries to claims and sample them.
3. The study gives no cutoff; validate on the user's own data.
4. Too many interventions at once; pilot in sequence and measure.

## Minor
1. Factual conflicts can be resolved from sources; ask only about user-owned choices.
2. Banned phrases can be evaded or misfire.
3. "All agents, every project" is not yet shown.
