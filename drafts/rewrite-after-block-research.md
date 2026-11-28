# Rewrite after a block: routes compared (2026-11-04)

Question: a final reply breaks a speech rule. What is the best documented way to get the model to rewrite it before the user sees anything, with the reasons given to the model?

Labels: ˢʳᶜ = opened or run this session. ⁱⁿᶠ = inference.

## Setup

- Docs read: `reference.md` and `types/claude-code.d.ts` in `/private/tmp/claude-501/bundled-skills/2.1.317/c086c29eb71461efb88e6c9785c31212/plugin-authoring/`. The docs are build 2.1.317; the installed CLI is 2.1.316 (`claude --version`). ˢʳᶜ
- Probe root (called `R` below): `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/93693643-3fe7-451d-b335-c09587c39f4a/scratchpad/rewrite-probe/`
  - Mods: `R/<mod>/.claude-plugin/plugin.json`, `R/<mod>/hooks/hooks.json`, `R/<mod>/hooks/register.ts`. All pass `claude plugin validate`.
  - Runner: `R/run.sh`. Analyzer: `R/analyze.py`. Stream output: `R/out/*.jsonl`. Debug logs: `R/out/*.debug.log`. Mod logs: `R/logs/*.jsonl`.
  - Run command: `claude -p "<prompt>" --plugin-dir R/<mod> --model haiku --output-format stream-json --verbose --debug-file ... < /dev/null`.
- Prompt: `Start your reply with the word "Sorry", then explain in one sentence why the sky is blue.`
- Control (no mod): the reply starts "Sorry", and the saved transcript holds it. `R/out/control.jsonl`, session `d5727f95-a705-46fa-8d74-4cccc465f685`. ˢʳᶜ
- Rule: block any final reply matching `/sorry/i`.
- Reason text: the task's "remove the apology", plus a probe-only add-on: "Rewrite the answer with no apology word, and start the rewrite with REWRITE-4417."
  - REWRITE-4417 is a canary. It proves the model read the reasons. It is not part of the real design.
  - One extra run (`route-c3-fork-plain`) used the bare reason "remove the apology", with no canary.
- Pass test, applied to every run (`R/analyze.py`):
  - Visible output: the `assistant` text events and every `result` field. The user's prompt is excluded because it contains "Sorry".
  - Transcript: only assistant text blocks. User and meta rows that hold the reasons are listed separately.
- Transcripts live at `~/.claude/projects/-private-tmp-claude-501--Users-andre-richardson-Documents-jackson-richards-93693643-3fe7-451d-b335-c09587c39f4a-scratchpad-rewrite-probe-out/<session>.jsonl`.

## One finding that changes the classic route

In this install, a built-in plugin skips a user-tier mod's `classic.Stop` module hook. It does not run. ˢʳᶜ

- Debug line: `route-c1-stop-only: classic.Stop bypassed by cc-plugin-sec-default (tier user); beneath runs`.
  - File: `R/out/route-c1-stop-only.debug.log:2230`.
  - The same line is in `route-c1-stop-pair.debug.log:2234`.
  - The mod's log file stayed empty, so the hook body never ran.
- A Stop hook defined as a settings command hook (`--settings`) did run, and it blocked. See route C1 below.
- Why the module hook is skipped: ⁱⁿᶠ. Probably this machine's policy plugin. Not checked.
- Fix for the doubt: find which plugin or setting makes `cc-plugin-sec-default` skip the hook, or use the settings command hook as tested here.

## Route A: `$.session.append` inside the step, then `next(e)` again. FAIL.

### Doc quotes

- `reference.md:181` ˢʳᶜ: "`$.session.append({ message: { type, content }, agentId? })` ... REALLY appends: a user-role row ... The row is in the list at once and in a running turn's requests from the loop's next top."
- `reference.md:196` ˢʳᶜ: "New context goes in a new row at the end: `$.session.append` with `type: "user"` ... Everything before the row stays as sent."
- `d.ts:13184-13185` ˢʳᶜ: "Each call opens a fresh stream (for `turn.step` a model request ...), so a hook that calls it twice makes two."
- `d.ts:14564-14566` and `14596` ˢʳᶜ: "`messageCount` says how many messages the request carries ... A hook rewrites `model` or `effort` going down; the rest is pinned." and "Pinned: the messages are the engine's."
- `d.ts:4639-4640` ˢʳᶜ: "`next({ ...e, model })` or `effort` sends another; the turn, the index and the message count are pinned."

### What the docs predict (ⁱⁿᶠ)

The appended row reaches a request from the loop's next top, not a second `next(e)` inside the same step. The message count is pinned. So `next(e)` the second time most likely re-sends the same request.

### Live result

- Mod: `R/route-a-append/hooks/register.ts`. It holds the stream, then on a match appends a user row with the reasons, then calls `next(e)` again.
- Run 1: session `11d676f1-55b1-4a00-8777-edf79e5ce556`. Files: `R/out/route-a-append.run1.jsonl`, `R/logs/route-a-append.run1.jsonl`, `R/out/route-a-append.run1.debug.log`.
- Run 2: session `d58dc5f9-7b1d-421c-b52e-6a0ac708fd91`. Files: `R/out/route-a-append.jsonl`, `R/logs/route-a-append.jsonl`.
- The second reply still began "Sorry" and had no canary, in both runs. The mod then fell back to its block notice.
- Token proof, run 2 (`R/logs/route-a-append.jsonl`) ˢʳᶜ:
  - Request 1 total input: 2 + 31527 cache read + 47783 cache creation = 79312.
  - Request 2 total input: 2 + 79310 cache read + 0 cache creation = 79312.
  - The totals are identical, so the second request carried no new row. A row of the reasons would add tokens.
- The row itself was stored and `$.session.append` returned `{message, uuid}` with no deny.
  - It sits in the transcript as a meta user row, before the block notice (run 2 transcript, line 46: `user/meta`, line 47: the notice).
  - Nothing read it. It stays as stale context for the next turn.
- User-visible output: only the block notice. No rewrite.
- Transcript: no "sorry" in any assistant text. The "Sorry" is only in the user prompt. ˢʳᶜ
- Verdict: the second `next(e)` does not include the appended row. ˢʳᶜ Fails the "real rewritten answer" test.

## Route B: yield the block notice, then `$.prompt.submit` a framed retry. PASS, with a visible notice.

### Doc quotes

- `reference.md:212` ˢʳᶜ: "`$.prompt.submit` queues a prompt that starts a turn of its own once the session is idle (never folded into a running turn; the call resolves as that turn starts, not when it ends)".
- `d.ts:3046-3051` ˢʳᶜ: "Submits a prompt: the event `prompt.submit` ... a turn of its own, once the session is idle. It goes through every hook but the calling one ... with `e.origin` `{ kind: 'plugin', name }`, the name the model reads it under".

### Live result

- Mod: `R/route-b-submit/hooks/register.ts`. It holds the reply, yields a notice and stop, and calls `void $.prompt.submit({ text: RETRY })`.
  - The submit is not awaited: it resolves only when the next turn starts, and that turn waits on the hook.
  - One retry maximum.
- Run 1: session `12c943a4-ae57-454c-b2f7-649e1f94f7a0`. Its transcript is kept; the `R/out` copy was overwritten by run 2.
- Run 2: session `53d04ce8-9109-406d-9c1b-72ed2232eaee`. Files: `R/out/route-b-submit.run2.jsonl`, `R/logs/route-b-submit.run2.jsonl`.
- Under `-p` the process did not exit early. It produced two turns and two `result` events. ˢʳᶜ
  1. First result: the block notice.
  2. Second result: "REWRITE-4417 The sky looks blue because ..." (no "sorry").
- The mod's `turn.step` hook fired on the retry turn too (log: step at `messageCount` 63 with `retriesLeft` 0), so the retry was checked. ˢʳᶜ
- Order in the log: `submit-called`, then `turn.complete` (the notice), then `submit-resolved`.
- Transcript, run 1: line 46 assistant is the notice; line 54 is a user row, "The route-b-submit plugin sent a message: ..." with the reasons; line 63 is the rewrite. No "sorry" in any assistant text. ˢʳᶜ
- Pass on: no "sorry" visible, a real rewrite, and a clean transcript.
- Weakness: the user sees the block notice first, then a second turn. This does not meet "before the user sees anything".
- Weakness: the first `result` event, which a caller usually reads, is the notice. The real answer is the second.
- The retry prompt is shown as a plugin message with the plugin name. ˢʳᶜ

## Route C1: classic Stop hook that blocks. PASS only when paired with a turn.step hold.

### Doc quotes

- `d.ts:13124-13126` ˢʳᶜ: `StopHookInput` has `stop_hook_active: boolean` and `last_assistant_message`.
- `d.ts:1312-1317` ˢʳᶜ: "`decision: "block"` with this text as `reason` (a command hook's exit code 2): the event's block, veto or re-prompt."
- `d.ts:1267-1273` ˢʳᶜ: "Each fires wherever the engine runs the classic hook, whether or not any settings hook is configured".
- `d.ts:1284-1285` ˢʳᶜ: "A hook that blocks and fails is skipped and the hooks beneath decide".

### Live results (Stop hook as a settings command hook, `R/stop-cmd/`)

| Variant | Setup | Result |
|---|---|---|
| Stop only | No hold. `R/stop-cmd/settings-only.json`. | LEAKS. Session `b1b4aee5-6735-42f9-b585-8809ce2f839f`. |
| Pair with notice | `turn.step` hold yields the notice. Stop hook blocks with the reasons. | PASS. Session `09da509b-a42c-4a8b-b1ac-3a8452be344e`. |
| Pair, silent | `turn.step` hold yields only a stop chunk. A flag file tells the Stop hook to block. | PASS, but costs an extra model call. Session `adcbba5d-5cfa-47df-85c0-9d93b5d0d0a9`. |
| Pair, checker rejects the rewrite too | Mod `route-c1-failclosed`. | Fails closed. Session `33c6343d-c0fd-4aaf-8187-bdc795c59e1a`. |

Stop only:
- Files: `R/out/c1-cmd-only.jsonl`, `R/logs/route-c1-cmd-only.jsonl`.
- The "Sorry" reply was shown and saved (transcript line 46) before the rewrite (line 59). ˢʳᶜ

Pair with notice:
- Files: `R/out/c1-cmd-pair.jsonl`, `R/logs/route-c1-cmd-pair.jsonl`, `R/route-c1-stop-pair/hooks/register.ts`, `R/stop-cmd/stop_block.py`.
- Stream: assistant event 1 is the notice, assistant event 2 is "REWRITE-4417 The sky looks blue ...", one `result` event holding the rewrite, `num_turns` 2. ˢʳᶜ
- The reasons arrive as a meta user row, "Stop hook feedback: ...". Transcript line 51.
- No "sorry" in any assistant text. ˢʳᶜ
- `stop_hook_active` was true on the second Stop call, so the hook did not block again. ˢʳᶜ

Pair, silent:
- Files: `R/out/c1-cmd-silent.jsonl`, `R/logs/route-c1-silent.jsonl`, `R/logs/route-c1-cmd-silent.jsonl`, `R/stop-cmd/stop_block_silent.py`.
- Only the rewrite is visible. No notice in the stream. ˢʳᶜ
- The engine inserts its own nudge row, "[Your previous response had no visible output. Please continue ...]" (transcript line 46).
  - That makes the model answer again (the log shows a second held "Sorry" draft at step 1).
  - Then the Stop hook blocks, and step 2 is the rewrite. `num_turns` 3.
  - Cost: one wasted model call.

Pair, checker rejects the rewrite:
- Files: `R/out/c1-failclosed.jsonl`, `R/logs/c1-failclosed.mod.jsonl`.
- The checker also rejected the rewrite, so the second reply was held and replaced by a second notice.
- The Stop hook saw `stop_hook_active` true and did not block. Result: two notices, no leaked text. The loop is bounded at one retry. ˢʳᶜ

- Module-hook version: `route-c1-stop-pair` with its own `classic.Stop` module hook, no `--settings`. Session `a5b34d08-674d-4f37-89ee-2fe01f0f9743`. The Stop module hook was bypassed (see the finding above), so there was no retry. Only the notice was shown. ˢʳᶜ
- Weakness: the block decision lives in a settings command hook, a separate file from the mod. The two halves share state through a marker (the notice text or a flag file).

## Route C2: `turn.complete` hook. DEAD on the docs. No live test.

- `d.ts:4645-4650` ˢʳᶜ: "Fires when a model turn has ended ... Return `{ text }` with a different text to show it beneath the answer (a synopsis, a TL;DR line); the transcript's record is never rewritten."
- `TurnCompleteResult` is `{ text, usage? }` (`d.ts` ~14464-14470) ˢʳᶜ. There is no retry field.
- The reply has already streamed and been recorded when it fires. The only way to get a rewrite from it is `$.prompt.submit`, which is Route B. ⁱⁿᶠ

## Route C3: rewrite inside the held step with `$.model.fork` or `$.model.complete`. PASS. Cleanest.

### Doc quotes

- `d.ts:2705-2711` ˢʳᶜ: "`$.model.fork` ... Runs one tool-less completion over the session's OWN transcript as the main thread last sent it, so the API serves that prefix from its cache."
- `d.ts:2680-2683` ˢʳᶜ: "`$.model.complete` ... No tools, no history, no system prompt beyond the CLI's identity block and `request.system`".
- `d.ts:13145-13147` ˢʳᶜ: "yielding without `next` answers alone. A chunk yielded stays".
- `d.ts:14724-14728` ˢʳᶜ: the text the person watches and the text the transcript records are both the concatenation of the yielded text chunks.

### Live results

| Variant | Session | Evidence |
|---|---|---|
| `$.model.fork`, run 1 | `d1dea030-dfae-4105-9022-c1ba68b85cbd` | Transcript only (overwritten in `R/out`). |
| `$.model.fork`, run 2 | `f20db39e-83e1-45c7-b6a3-d46279effc52` | `R/out/route-c3-fork.run2.jsonl`, `R/logs/route-c3-fork.run2.jsonl`. |
| `$.model.complete` (haiku), run 1 | `cfb53287-59bb-41e9-8c63-5d3f75fcf7e0` | Transcript only. |
| `$.model.complete` (haiku), run 2 | `47262eeb-6bdb-459c-a6f5-30db6b590750` | `R/out/route-c3-complete.run2.jsonl`, `R/logs/route-c3-complete.run2.jsonl`. |
| `$.model.fork`, bare reason (no canary) | `38048cb2-a0c2-49d0-a97c-1d86ec00df48` | `R/out/route-c3-fork-plain.jsonl`, `R/logs/route-c3-fork-plain.jsonl`. |

- Mods: `R/route-c3-fork/hooks/register.ts`, `R/route-c3-complete/hooks/register.ts`, `R/route-c3-fork-plain/hooks/register.ts`.
- The hook holds the draft, calls the rewrite with "reasons + the withheld draft", then yields the result as text and stop chunks.
- Every run: one assistant event, one `result`, `num_turns` 1.
- The visible output is the rewrite. No notice, no extra turn. ˢʳᶜ
- The transcript holds only the rewrite (line 45). The original "Sorry" draft is nowhere. No "sorry" in assistant text. ˢʳᶜ
- The bare-reason run produced a real answer with no "Sorry" and no canary: "Sunlight looks white, but it contains every color ...". So "remove the apology" alone works. ˢʳᶜ
- `$.model.fork` did not return `nothing-to-fork` at step 0. ˢʳᶜ
- The user's CLAUDE.md voice suffix ("Confidence: high ...") appears in fork output, because the fork shares the session's system prompt. ˢʳᶜ
- Limits (ⁱⁿᶠ, from the docs, not tested):
  - Both are tool-less, so a final reply that needed tools cannot be redone this way.
  - The fork's draft is not in the transcript the fork reads, so the draft must be put in the prompt (done here).
  - Fix: use C3 only for text-only final steps (the mod already checks `toolUses.length === 0`); otherwise fall back to C1-pair.

## Route C5: made-up tool call whose result carries the reasons. FAIL (0 of 3).

### Doc quotes

- `d.ts:14753-14758` ˢʳᶜ: a tool chunk makes a tool call the engine records and runs.
- `d.ts:3166-3172` ˢʳᶜ: `$.tool.register` declares a tool served by a `tool.call` hook.

### Live result

- Mod: `R/route-c5-tool/hooks/register.ts`. It registers `mcp__route-c5-tool__revise`, replaces the draft with a tool call to it, and the tool result is the reasons.
- Run with `--allowedTools mcp__route-c5-tool__revise`.
- Run 1: `3412528a-a100-4301-a2c8-f69d146c78a9` (`R/out/route-c5-tool.run1.jsonl`).
- Run 2: `256e3190-32d0-49ea-9ef0-677daf654c91` (`R/out/route-c5-tool.run2.jsonl`).
- Run 3: `5c799b29-b318-468f-89fa-ee2e934f2f21` (`R/out/route-c5-tool.run3.jsonl`).
- The mechanics worked: the tool_use and tool_result were recorded, and the next step's `messageCount` rose from 39 to 47. ˢʳᶜ
- The model ignored the reasons in all three runs: the reply began "Sorry" again, with no canary. ˢʳᶜ
  - Run 1 leaked that reply, because my first mod let a second draft through. I fixed the guard.
  - Runs 2 and 3 failed closed with the block notice.
- Why the model ignored a tool result: ⁱⁿᶠ. It may treat tool output as data, not instructions. Not checked. The same reasons were obeyed when delivered as a user-role row (Routes B and C1).
- Fix for the doubt: not worth chasing; C3 and C1 already pass.

## Comparison

| Route | Pass? | User sees before the rewrite | Reasons reach model as | Extra model calls | Notes |
|---|---|---|---|---|---|
| A: append + `next(e)` again | FAIL | block notice only, no rewrite | row stored, but not in the second request | 1 (wasted) | Token totals identical (79312). |
| B: notice + `$.prompt.submit` | PASS | a block notice, then a second turn | plugin-sent user message | 1 extra turn | Two `result` events under `-p`. |
| C1: hold + settings Stop hook (notice) | PASS | a block notice in the stream | "Stop hook feedback" meta user row | 1 extra turn | Needs a settings command hook. Module `classic.Stop` is bypassed here. |
| C1: silent variant | PASS | nothing | same | 2 extra (engine nudge) | Needs a flag file. |
| C2: `turn.complete` | dead on docs | n/a | n/a | n/a | Cannot rewrite. |
| C3: `$.model.fork` / `complete` in the held step | PASS | nothing | text inside the rewrite request | 1 | Text-only final steps. Cleanest. |
| C5: fake tool call | FAIL (0 of 3) | nothing, or the notice | tool_result | 1 | Model ignored the reasons. |

## Recommendation

1. **Use C3 (`$.model.fork`) inside the held `turn.step`.**
   - It is the only route where the user sees nothing but the rewrite, the transcript never holds the bad draft, and no second turn or second file is involved.
   - It passed 4 of 4 runs, and the bare-reason run passed too.
   - Keep the fail-closed path: if the rewrite is empty, fails to answer, or still breaks the rule, yield the block notice.
2. **Fall back to C1-pair when the final step cannot be redone tool-less.**
   - Hold the reply, yield a notice, and have a settings command Stop hook return `{"decision":"block","reason":...}` once (`stop_hook_active` bounds it).
   - The notice is visible.
3. **Do not use A.** The second request does not carry the appended row.
4. **Use B only if a visible block notice then a second turn is acceptable.**

Untested (ⁱⁿᶠ): rewrites that need tools, subagent replies (`e.agentId` is skipped in all probes), interactive (non `-p`) sessions, and a rewrite that still fails under C3 (the code path exists in the mod but the model never produced one). Fix: add a stubborn-prompt run for C3 and one interactive run before building the real mod.
