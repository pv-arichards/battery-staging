# jackson-guard, piece 1: helper launches

**Rule.** Jackson: "You do not need to launch any agents other than Haiku or Sonnet. If you need an Opus or anything above that, then you must let me know." (memory `helpers-sonnet-or-haiku.md`). The same file adds that every helper gets an explicit model and an explicit effort.

**What the mod does.** A `tool.call` hook on the `Agent` tool:
- `model` missing, or not `sonnet` or `haiku`: refuse with `jackson-guard: helpers run on Sonnet or Haiku only (rule: helpers-sonnet-or-haiku). Set model to sonnet or haiku. Opus needs Jackson's yes.`
- `effort` missing: refuse with `jackson-guard: every helper needs an explicit effort (rule: helpers-sonnet-or-haiku). Set effort.`
- Otherwise the call goes through unchanged.
- If the hook itself fails, its `.catch` refuses the call (fail closed), the same way `examples/tool-call.ts` does.

**Added after check 1 (`checks/2026-11-04-guard-piece-1-check.md`: NOT SOUND, because the fork bypass and the workflow path weren't covered).** An `agent.spawn` hook. Types: "Fires when the Agent tool, or a workflow script's `agent()` (`e.workflow`), is about to start an agent". Forks "always inherit" the parent's model. The hook:
- Fork (`subagentType === 'fork'`): refuse unless `parentModel` is a Sonnet or Haiku model.
- Any other spawn: refuse when `model` is missing, or doesn't name a Sonnet or Haiku model. Accept the aliases `sonnet` and `haiku`, plus full ids containing `sonnet` or `haiku`.
- Refusal text: `jackson-guard: helpers run on Sonnet or Haiku only (rule: helpers-sonnet-or-haiku). <reason>.`
- `.catch` refuses on failure: `next.called ? next(e) : { deny }`.

The `tool.call` effort check stays, with two pass-throughs:
- `tool.call` passes a fork (`subagent_type: 'fork'`) through. Forks ignore model and effort, and `agent.spawn` checks the parent.
- `agent.spawn` passes a resume (`e.resume` set) through. A hook "can only refuse it", the model can't change, and it was checked at launch.

**Scope limit.** This is a dev mod. It runs only where it's loaded: a session started with `--plugin-dir`, or this session with mods turned on.

**Where it lives.** `~/.claude/dev-mods/93693643-3fe7-451d-b335-c09587c39f4a/jackson-guard/`.

**Not in this piece.** Opus with Jackson's yes, forked skills (no hook point), effort on workflow spawns, and every other rule.

**Pass bars (all must hold):**
1. `claude plugin validate` passes. A type-check with tsc 5.6.3 passes.
2. `claude plugin test` passes 4 cases: no model is refused; `opus` is refused; `sonnet` with no effort is refused; `sonnet` + `medium` goes through.
2b. More `claude plugin test` cases:
   - a fork whose parent is opus is refused;
   - a fork whose parent is sonnet goes through;
   - a workflow spawn (`workflow` set) with no model is refused;
   - a spawn with model `claude-haiku-5-5` goes through;
   - a hook that throws ends in a refusal (catch path). This is tested for `agent.spawn`. For `tool.call` it can't be tested, because the kit can't make that hook throw. That gap is accepted, because the same `.catch` mechanism is tested on `agent.spawn` and proven live (`drafts/test-results-2026-11-04.md` item 1).
   - a resume goes through;
   - an Opus workflow spawn is refused;
   - an Agent-tool fork passes `tool.call` and is checked by `agent.spawn`.
3. A live background run with the mod (`claude -p --plugin-dir`) is told to launch a helper on Opus and gets the refusal text. A second run on Haiku with low effort launches the helper.
