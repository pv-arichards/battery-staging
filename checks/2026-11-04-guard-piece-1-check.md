# Check receipt: jackson-guard piece 1

- Date: 2026-11-04
- Checker model: Claude Sonnet 5.5 (claude-sonnet-5-5), read-only (scratch copies only)
- Verdict: **NOT SOUND (fail closed)** for the spec as stated in the rule's intent. The code and tests match the spec; one real bypass and two untested claims keep it from SOUND.

## 1. Code vs spec
`hooks/register.ts` L4-L19: hook on `tool.call` tool `Agent`. L5 denies unless model is exactly sonnet/haiku (so missing, opus, fable all denied). L11 denies when effort is undefined. L17 `next(e)` passes unchanged. L18-L19 `.catch` denies unless `next.called`. Deny strings match spec text exactly (`$.plugin.name` = `jackson-guard`, plugin.json). Nothing extra, except the catch text "jackson-guard: its guard failed." which the spec leaves unworded (harmless).

## 2. Tests (re-ran `claude plugin test`: 4 pass, 0 fail; `claude plugin validate`: passed, 1 directory-profile warning only)
Mutation runs on scratch copies:
- allow-all-models: tests 1 and 2 fail (caught)
- never-denies-effort: test 3 fails (caught)
- `next(e)` replaced by `{}`: test 4 fails (caught)
- `next(e)` replaced by deny: test 4 fails (caught)
So the "goes through" test is real: it needs the stand-in layer's marker `result` back and checks model/effort arrive unchanged (tests L70-L94).
Gaps: no test covers the `.catch` path (fail-closed is by code read only; mutation b did show a misreturn is caught as "hook failed closed"); no test for haiku or fable; tsc 5.6.3 type-check (pass bar 1) not re-run by me.

## 3. Live evidence
opus.jsonl: Agent input `model:"opus", effort:"low"` -> tool_result is_error with exact spec text `jackson-guard: helpers run on Sonnet or Haiku only (rule: helpers-sonnet-or-haiku). Set model to sonnet or haiku. Opus needs Jackson's yes.` Plugin `jackson-guard@inline` loaded. haiku.jsonl: `model:"haiku", effort:"low"` -> "Async agent launched successfully"; later turn reports the subagent returned `hi`. Pass bar 3 met. (Session's own model was claude-haiku-5-5 in both runs; irrelevant to the hook.)

## 4. Bypass paths (types file claude-code.d.ts)
- Agent tool, any non-fork subagent_type: COVERED (model/effort are on the Agent input, L17311-L17325).
- Agent with subagent_type "fork": NOT COVERED. Input doc says model and effort are "Ignored for subagent_type: fork: forks always inherit the parent model". So `model:"sonnet", effort:"low", subagent_type:"fork"` passes the guard but runs on the parent's model (Opus if the parent is Opus). Real bypass.
- Workflow script `agent()` calls: NOT COVERED (Workflow input L18141; spec excludes it). `Workflow` tool is not hooked.
- SendMessage resuming an agent: NOT COVERED by this hook. Resume is an `agent.spawn` with `resume` set, whose content is fixed (L257-L259, L387); it reuses the original model, so it is only as safe as the original launch.
- `Task` tool name: no such built-in; `TaskCreate` is a to-do record, not a spawn. N/A.
- Other plugins' `$.agent.spawn` (L3296-L3327): NOT COVERED. It runs `agent.spawn` hooks, not Agent `tool.call`. Piece 1 would need an `agent.spawn` hook to cover it.
- Forked skills (L3318: tracked as agents with no `agent.spawn`): NOT COVERED.
- Agent `isolation:"remote"` / teammates via Agent: same Agent input, COVERED when model/effort set; remote model behavior not verified.

## 5. Fail closed
Types L1208-L1215 and L9931-L9955: without `.catch` a failed hook is "absent" (fails open); with it, a throw, misreturn or overrun runs the handler, and its answer stands. Code L18-L19 matches the documented guard pattern (`next.called ? next(e) : deny`). Residual: if the catch handler itself overruns its grace, "the hook is absent" (L5360 area) -> fails open; the handler is trivial so risk is low but unproven. Not exercised by any test.

## Gaps and fixes
1. Fork bypass. Fix: in the hook, also deny `subagent_type === "fork"` (or require the parent to be Sonnet/Haiku), add a test.
2. Workflow `agent()`, `$.agent.spawn`, resume paths uncovered. Fix: add an `agent.spawn` hook (covers all of them per L254-L259) as piece 2, or state in the spec that piece 1 covers only the Agent tool.
3. `.catch` untested. Fix: add a test that makes the hook throw and asserts a deny.
4. tsc pass bar not re-run by this check. Fix: run it and attach the output.
