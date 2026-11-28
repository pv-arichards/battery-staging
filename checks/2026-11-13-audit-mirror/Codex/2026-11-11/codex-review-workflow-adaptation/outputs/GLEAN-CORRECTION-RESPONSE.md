# Glean correction check — actual response

One approved call under D23 returned the following finding and limitations. The service trace reports GPT-6 Luna (`GPT6_LUNA`, `CREATOR_OPENAI`); effort is not exposed. These are reported model labels, not independent architecture proof. Raw tracking/trace metadata is retained privately in work/instruction-correction-glean-response.json and omitted here. Source: actual response bytes and model trace. This is a reviewer opinion, not an accepted finding, final pass or work approval. ˢʳᶜ

## Finding

**A1 — “Stop, retry and recovery reference,” row “A helper call throws”; and item 12, “Retain changed files…”**  
**Severity:** Medium · **Confidence:** High

The procedure promises one follow-up for an unusable fixer, but the supplied runner only follows up when the fixer returns no object at all. `callFixer` returns any object immediately; for example, a fixer that returns `{}` is treated as having answered. `checkFixReport` then marks the result unresolved, and `fixCause` does not make the promised follow-up unless a changed-file report is missing.

**Failure path:** The fixer returns an object that cannot support a valid repair report, but includes no missing changed-file report to trigger `askLines`. The procedure says to retry once; the runner proceeds without that retry.

**Smallest in-scope direction:** Qualify the retry instruction to match the runner’s actual retry condition, or identify the runner mismatch as unresolved rather than implying the fallback is implemented. Supporting evidence: S5, `callFixer`, `fixCause`, `checkFixReport`, and `askLines`; counterevidence: A1’s retry language in item 12 and the recovery table.

## Cannot assess

I cannot assess the full-source fidelity of the omitted role bodies, adopted QA originals, train/ledger/Copilot implementation, current global rule/import bodies, later full-writing rulings, or shared answer archive. The packet itself excludes those sources. I also cannot verify live host enforcement, tool removal, step limits, cancellation, protected-set comparisons, publication exclusions, or watcher/ledger acceptance from the supplied observations.

