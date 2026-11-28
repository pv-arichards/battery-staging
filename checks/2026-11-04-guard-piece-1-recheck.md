# Re-check receipt: jackson-guard piece 1 (after check 1)

- Date: 2026-11-04
- Checker: Claude Sonnet 5.5, read-only (mutations on scratch copies in the session scratchpad `mut/`)
- Verdict: **NOT SOUND (fail closed)**. All three check-1 gaps are fixed in code. Two new problems remain: a rule stricter than Jackson's (resume/wake of a Sonnet helper is blocked) and a spec line that contradicts the build. One surviving mutation also shows a thin test.

## 1. Check-1 gaps
- Fork bypass: FIXED. `hooks/register.ts` agent.spawn branch refuses a fork unless `parentModel` matches sonnet/haiku. Test "fork whose parent is opus is refused" exists.
- Workflow path: FIXED. Types (`claude-code.d.ts` L254-L259, L3 `workflow?` field L355-L372) say agent.spawn covers "a subagent, a teammate, a workflow agent or a resumed run"; the workflow field doc says "Present when a workflow script's `agent()` starts the agent" and a deny "is the error the script's `agent()` call throws". Agent tool spawns raise it too (L3298: `$.agent.spawn` is "the same call the engine makes when the Agent tool starts one"). Test "workflow spawn with no model is refused" exists.
- Catch test: PARTLY FIXED. One test makes the agent.spawn hook throw (fork with `parentModel` undefined) and expects `its guard failed`. The `tool.call` catch is still untested (see 2).
- tsc 5.6.3 pass bar: not re-run by me (no tsc run in this check). Still open from check 1.

## 2. Re-run and mutations
- `claude plugin test`: 9 pass, 0 fail. `claude plugin validate`: passed, one ICON_MISSING directory warning only.
- Mutation results (scratch copies):
  - Remove fork branch (`if (false)`): CAUGHT, 2 fail (fork-sonnet-goes-through, catch test). The "fork opus refused" test did NOT fail, because a fork with no `model` is refused by the generic branch anyway.
  - Fork branch replaced by `return next(e)` (a real fork bypass): CAUGHT, 2 fail (fork-opus, catch test).
  - Accept any model (remove whole model check): CAUGHT, 1 fail (workflow no-model).
  - Accept any model but keep the `undefined` check (an Opus workflow/plugin spawn): **SURVIVES, 9 pass**. No test sends model `opus` to agent.spawn. The Agent tool's opus is caught only by the tool.call hook, so Opus through `workflow agent()` is unproven by test.
  - spawn catch returns `next(e)`: CAUGHT, 1 fail.
  - **tool.call catch returns `next(e)`: SURVIVES, 9 pass.** Pass bar 2b asked for the catch on both hooks; only the spawn one is tested.

## 3. Uncovered, and what it takes
- SendMessage resume / teammate wake: covered by agent.spawn (`resume` set), but see 4: it is refused when `model` is unset.
- Other plugins' `$.agent.spawn`: it runs `agent.spawn` hooks, so it is covered (L3298-L3327). Effort is not checked on this path (only on the Agent tool).
- Workflow `agent()` effort: not checked. Spec says the effort check stays on tool.call only. Take: an effort check on agent.spawn, or state it out of scope.
- Forked skills (L3318: tracked as agents with no `agent.spawn`): not covered. Take: no hook point found in the types; state as out of scope.
- "Is the mod loaded in Jackson's sessions": NOT shown. It lives in `~/.claude/dev-mods/<session-uuid>/jackson-guard/`, a per-session folder; I found no `jackson-guard` in `~/.claude/settings.json`, `settings.local.json` or `plugins/installed_plugins.json`. Live runs used `--plugin-dir` (`jackson-guard@inline`). Take: install it as a persistent plugin or add a launch flag, then run the live check in a normal session.
- Live evidence (v2): opus Agent call refused with the exact text; haiku+low launched and returned `hi` with both hooks loaded. The opus refusal text is the tool.call text, so it does not prove agent.spawn live. Fork and workflow were not run live.

## 4. Stricter than Jackson's rule
Rule: helpers must be Sonnet or Haiku; need explicit model and effort; Opus needs his yes.
- **Resume / wake blocked.** Probe (scratch test): `$.agent.spawn` with `resume:{agentId}` and no `model` returns the deny `Set model to sonnet or haiku`. A resume carries no `model`, and a hook "can only refuse it" (L387). So SendMessage to a finished Sonnet helper, or waking a teammate, is refused though Jackson allows it. Fix: for `e.resume` and for `isTeammate` wakes, pass `next(e)` (the agent keeps its launch model, which was checked then).
- Minor: tool.call requires `model` and `effort` on a fork, where the types say both are ignored. A fork from a Sonnet parent with no model is refused. Fix: skip the model/effort checks when `subagent_type === 'fork'` in tool.call (the spawn hook guards the parent).
- Minor: tool.call accepts only the aliases; full ids cannot occur there (enum), so no extra block.
- Everything else matches his rule; Opus with his yes is out of scope as stated.

## 5. Spec consistency
Spec L21 "Not in this piece: Workflow-script agents" contradicts L11-L16 and the tests, which cover them. Fix: delete that clause.

## Gaps to close for SOUND
1. Let resume/teammate wakes through the agent.spawn hook, with a test.
2. Add a test for Opus on agent.spawn and a tool.call catch test (or state the tool.call catch is untested).
3. Remove the stale "Workflow-script agents" line from the spec.
4. Run tsc 5.6.3 and attach output.
5. Prove the mod loads in a normal session, or state "per-session dev mod only".
