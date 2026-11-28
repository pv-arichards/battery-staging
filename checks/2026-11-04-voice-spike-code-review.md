# Receipt: voice-spike code review

- Date: 2026-11-04
- Reviewer model: Sonnet 5.5 (independent, read-only; mod not edited, not run)
- Files reviewed (read in full): `/Users/andre.richardson/.claude/dev-mods/93693643-3fe7-451d-b335-c09587c39f4a/voice-spike/hooks/register.ts`, `hooks/hooks.json`, `.claude-plugin/plugin.json`
- Docs read: `types/claude-code.d.ts` (cited as d.ts:LINE) and `reference.md` (ref:LINE) in `/private/tmp/claude-501/bundled-skills/2.1.317/c086c29eb71461efb88e6c9785c31212/plugin-authoring/`
- Verdict: **FIX FIRST**
- Method limit: static read against docs only. Nothing was executed, so runtime behavior is not proven. Doubts are listed as findings (fail closed).

## Findings, by severity

### HIGH

1. **Q1 (retry) can return a false NEGATIVE, and a negative cannot be read.**
   - ref:192: "A `prompt.compose` answer that changes is not sent while the thread's recorded prompt stands." Sections are "fixed" for a whole thread. A section that appears only while `isRetrying` is true is exactly a changed answer.
   - So "NOT seen" is the docs-predicted outcome, and it cannot tell "hook never re-fired" from "fired, never sent" from "sent, model ignored it".
   - The `isRetrying` flag itself is set before `next(e)` (register.ts:81-83) and the stream is consumed inside the `try`, so the flag order is fine. The problem is the engine caching, not the flag.
   - Fix: (a) log every `prompt.compose` call (count, `isRetrying`, section ids returned) so "fired" is separate from "sent". (b) Add a positive control: a `control` mode that adds the same PINEAPPLE section always, set before the first message of a fresh session, to show the model obeys it when sent. (c) Log the full first-draft and retry answers, not 60 chars. (d) If the section never lands, test the doc-endorsed route instead: `$.session.append` with a `type: "user"` row (ref:196), which is where the docs say new context goes.

2. **A log failure blocks every reply in EVERY mode, including `off`, and `/spike off` cannot fix it.**
   - `log()` (register.ts:18-26) is awaited inside `turn.step` (lines 70, 88). `$.fs.write` can reject (d.ts:3382). A throw sends the step to the `.catch`, which yields BLOCKED with `toolUses: []` (lines 99-105).
   - Result: replies blocked and tool calls dropped even in `off`, and `/spike off` does nothing because the fault is the log, not the mode.
   - Fix: wrap the body of `log` in try/catch and swallow the error (or `$.ui.status` it). Also try/catch the `log` and `$.ui.status` calls inside the `.catch` handler. A throwing handler leaves the hook skipped, so the original text would pass (ref:79, "a handler that itself throws leaves the hook skipped too"). That would fake a Q2 "leak".

3. **Q2: the catch handler's result shape and chunk set are not proven valid.**
   - It yields one text chunk and returns a result with no stop chunk. d.ts:14540-14545 and the d.ts:14800 stop-chunk doc call the stop "the last chunk of one response". d.ts:14405 says a hook that yields its own response gets the rest "supplied" by the engine, but only for engine chunks, and that sentence does not say a stop chunk may be omitted.
   - `usage: null` is allowed (d.ts:14634). `stopReason: 'end_turn'` is a valid value (d.ts:14792). The `TurnStepResult` fields are all present.
   - Unresolved: the docs do not say whether the engine accepts a made-up response with no stop chunk, or refuses it and falls back.
   - Fix: yield `{ kind: 'stop', stopReason: 'end_turn', usage: null }` after the text chunk. Log whether the person saw the notice, so a refusal is not read as "blocked".

4. **Q2: "any original text reaches the person" has an unresolved path.**
   - d.ts:13136 says "A chunk yielded stays: a hook that fails mid-stream is left, the rest from beneath it", and d.ts:1205 says the handler "continu[es] the stream". The docs do not say whether the engine's remaining stream (the rest of the abandoned `first` iterator, whose request is still running) is appended after the catch's chunks.
   - The hook yields nothing before throwing (chunks are held, lines 61-66), so the held text itself cannot leak. But the engine may still record or show the original response.
   - Fix: after the crash, read the transcript (`$.session.messages()`) and log whether the original answer text was recorded. Judge "no leak" from what is shown AND recorded, not from the notice alone.

5. **`/spike` may not be registered when the mod is hot-loaded mid-session.**
   - The command is registered only in `session.start` (register.ts:29-32), and that hook fires once when the session is ready (ref:208).
   - Hot reload of a dev mod does not obviously re-fire it. Without the command there is no `/spike off` escape.
   - Fix: restart the session after the mod loads, and confirm `/spike` appears in the typeahead before using it. Or also register the command lazily on the first `prompt.submit` or `turn.start`.

### MEDIUM

6. **Holding and re-yielding every chunk on tool steps is unproven.**
   - Replaying `tool`, `input` and `engine` chunks after the source stream ended (register.ts:97-98): chunks keep their `ref` when passed on (d.ts:1235), but "this step's only" (d.ts:14395) does not say a ref stays valid after the stream finished.
   - Order is preserved and results are returned as-is. Tool calls are probably fine, but this is a doubt.
   - Fix: first test `/spike off` with a prompt that makes a tool call (for example "read hooks.json"). In the hook, yield everything except `text` chunks immediately and hold only `text`, if the replay misbehaves.
   - The cost of holding is that there is no live streaming. This is expected for the spike.

7. **PINEAPPLE check is a weak test.** `startsWith` after `trimStart` (line 87) fails on a leading quote, markdown, or any preface the model adds. Fix: also log `r2.answer.includes(MARKER)`, and log the first-draft answer for comparison.

8. **Crash mode throws on ANY text chunk, including pre-tool narration (line 63).** On such a step the catch ends the turn with `toolUses: []`, dropping the tool call. That muddies Q2. Fix: throw only when the step is the final answer, or accept it and note it in the result.

9. **`String(next.error)` logs `[object Object]` (line 100).** `error` is a `HookFailure` object (d.ts:5350). Fix: log `next.error.kind` and `next.error.message`.

### LOW

10. **`$.fs.write` has no append (d.ts:3382, "the whole new content"). Read-modify-write (lines 19-25) is correct but racy.** It is fine for a single sequential main loop. Subagent steps return before logging (line 57), so the race risk is low. Fix: none needed for the spike. Note that a read failure is swallowed and would silently restart the log from empty.
11. **`isRetrying` is module-global.** A concurrent subagent `prompt.compose` during a retry would also get the section (ref:192 thread note). It is cleared in `finally`. Low risk.
12. **Types.** `const chunks = []` and `const again = []` are evolving arrays and compile under `noImplicitAny`. The catch generator's `yield` literal may need `as const` (`kind: 'text'`). Fix: annotate `TurnStepChunk[]` (import the type) and run `claude plugin validate` and `tsc -p` before trying it.
13. **`e.args.trim() as Mode`** is fine. The command registration shape matches CommandSpec (d.ts:1922). `command.run` with `{ command: 'spike' }` returning `{ text }` is valid (d.ts:1873).
14. **Manifests.** `hooks.json` `{ "modules": ["./register.ts"] }` and `plugin.json` are minimal and match ref:14. No issue found.

## Session-usability answer

- `/spike off` is a `command.run`, not a `turn.step`, so it should work in `crash` mode, provided the command is registered (finding 5). Mode lives in module memory and resets on reload (ref:154).
- It will NOT help when the failure is the log write (finding 2). Fix findings 2 and 5 before the first live run.
