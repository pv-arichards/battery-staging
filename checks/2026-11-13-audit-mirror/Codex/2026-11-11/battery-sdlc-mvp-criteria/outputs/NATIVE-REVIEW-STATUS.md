# Native record review — actual route status

**One further review authorized; canonical resume blocked by a consent-reader tool fault.** Jackson's U6060 Yes supplies the requested decision. The resume command exited 1 before a new Workflow began; do not ask for duplicate consent. [Current request](CURRENT-REVIEW-REQUEST.md), [actual refusal](../work/native-review-resume-refusal-source.json), [defect packet](NATIVE-CONSENT-READER-FAILURE.md). ˢʳᶜ

## Actual attempts

| Attempt | Observed outcome | Evidence |
|---|---|---|
| Initialization probe | Workflow available; resolved model claude-sonnet-5-5. Stopped after initialization; not a review. Usage unknown. | [probe receipt](../work/native-review-initialization-probe.json) |
| First caller, Manual/headless | Workflow approval refused because no approval surface existed. No Workflow helpers/result. Caller also skipped contract reads and used unnecessary chained shell commands. | [caller result](../work/native-session-caller-result.json), [public events](../work/native-session-public-events.jsonl) |
| Second caller, Auto | Real Workflow ran, requested Sonnet/medium, actual helpers reported claude-sonnet-5-5. All 40 helper calls completed; cap prevented seven root-cause calls. Verdict BLOCKED. | [args](../work/native-session-review-args.json), [actual result](../work/native-session-review-result.json), [caller result](../work/native-attempt-2-caller-result.json) |

The second caller's invocation used Auto as documented for headless operation; Jackson selected the native route at U4999, not Auto by name. The choice of Auto was the parent's operational choice, not an exact client approval of that setting. No persistent setting or bypassPermissions mode was used. Sources: [exact answer](DECISIONS.md#u4999), [actual invocation](../work/native-attempt-2-control.json). ˢʳᶜ The review raised an approval-scope concern that remains open. ⁱⁿᶠ Reason: interpreting general route authority is not the same as an explicit setting choice. Fix: the later U6060 Yes explicitly covers automatic permission checks for the new review; retain the older scope question as history rather than inventing retroactive approval.

## Retained result and limits

- Run: `2026-11-12-e580c57f`; Workflow task `wyid382fq`; runtime `wf_7c31e498-121`. Source: [trace](../work/native-review-train-trace.txt). ˢʳᶜ
- Result object extracted from the actual runtime output, not reconstructed from the caller's prose. Source: [extraction provenance](../work/native-session-result-extraction.json). ˢʳᶜ
- All ten frozen work/source files were unchanged at review completion. Source: [post-review comparison](../work/native-post-review-integrity.json). ˢʳᶜ
- Runtime reported 1 high and 6 medium blockers; seven root-cause calls were not made. These are review findings, not seven independently proven defects. Source: [actual result](../work/native-session-review-result.json). ˢʳᶜ
- Trace includes three refused path reads outside the helpers' allowed folders. Do not equate completed helper calls with complete source coverage. Source: [trace](../work/native-review-train-trace.txt). ˢʳᶜ
- CLI reports list-price usage estimates of $0.2729531 for the first caller and $3.7017837 for the second. These are runtime estimates, not a verified bill or complete session cost; initialization and parent usage are not included. Source: caller result `total_cost_usd` fields; [cost receipt](../work/native-review-usage.json). ˢʳᶜ

## Current action

Author record corrections remain tracked under T24/T25; [NATIVE-REVIEW-FINDINGS.md](NATIVE-REVIEW-FINDINGS.md) retains findings. T26 now has client approval but remains held by the consent-reader failure. No eligible pass or Sound claim exists. Do not resume from a stale `running` file or repeat the first denied caller. Source: [controller receipt](../work/native-review-controller-receipt.json), [TODO](TODO.md). ˢʳᶜ

A separately bounded Sonnet implementation worker corrected the checker; parent tests and actual record execution are retained separately. CLI result estimates per invocation are in work/checker-correction-helper-result.json, checker-correction-helper-resume-result.json and checker-correction-helper-boundary-result.json; their accounting overlap is not established, so no summed cost is claimed. Source: those actual result files. ˢʳᶜ
