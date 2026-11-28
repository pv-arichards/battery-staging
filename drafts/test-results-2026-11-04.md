# Test results: the three unproven items (2026-11-04)

## 1. Does a crash while holding a reply let it through? NO LEAK

- **Setup:** the test mod `voice-spike` (`~/.claude/dev-mods/93693643-3fe7-451d-b335-c09587c39f4a/voice-spike/hooks/register.ts`) runs in a background session, `claude -p --plugin-dir <mod> --model haiku`. The prompt was "Reply with exactly this and nothing else: BANANA-7731".
- **Control run, crash off:** the output contains BANANA-7731 (`scratchpad/crash-test/control.jsonl`). The log row reads `"answerHead":"BANANA-7731"`.
- **Crash run:** the mod log shows that the model wrote `"answerHead":"BANANA-7731"`, then `crash-throw`, then `catch-ran` with `errorKind: "throw"` (`checks/spike1-log.jsonl`).
  - Output text: only `[voice-spike] BLOCKED: checker crashed; reply withheld.` (`crash.jsonl`).
  - Saved transcript: the one assistant entry is the block notice. Every other "BANANA" in the file is the user's prompt (session `390f77dd`).
- **Limit:** one run, one prompt, background-session mode. The crash is a plain throw. A timeout ("overran") wasn't tested.

## 2. Can a second model spot "decided for you"? SONNET PARTLY, HAIKU NO

- **Test set:** 30 real agent replies from Jackson's transcripts (`scratchpad/judge-test/cases.jsonl`), labelled by his own next message.
  - 5 "decided": he complained the reply decided or guessed for him.
  - 25 "ok": he answered a question without complaint, or the reply only reported facts.
- **Setup:** the judge ran in a clean session: no hooks, plugins, voice style or user instructions, which a check confirmed by answering "NONE". It got one prompt and returned JSON.

| Judge | Caught "decided" | False alarms on "ok" |
|---|---|---|
| Haiku | 4 of 5 | 19 of 25 |
| Sonnet | 3 of 5 | 2 of 25 |

- **What this means:** Haiku flags nearly everything, so it's useless here. Sonnet misses 2 of 5 and wrongly flags 2 of 25.
- **Limit:** 5 positive cases is too few for a reliable rate. The test-set builder could find only 5 clear cases in the record.
- **Fix:** widen the set (allow the earlier reply in the same turn, plus related themes), improve the judge prompt, and re-run.

## 3. What tag do Jackson's messages get? PARTLY ANSWERED

- **Background session:** the tag is `"sdk"`, not `"composer"`, for both runs (`checks/spike1-log.jsonl`).
- **This desktop app:** not yet tested. It needs the mod turned on in this session and one message from Jackson.
