# Jury — diagnosis before replacement

Status: accepted rule with proposed operational details and checks; no implemented gate or completed DoD claimed. Authority: REQUESTS.md U54, read with U23/U27/U39/U43/U45. ˢʳᶜ

## Accepted rule

Jackson accepted the recommended policies but required diagnosis and troubleshooting before creating a fresh instance. The one-fresh-replacement limit still applies; all three assessments remain required. User closure authority, successor obligations and objective code-enforcement requirements remain unchanged. Sources: exact U54 and the accepted policy/replacement records in SPEC.md. ˢʳᶜ

## Proposed operational branch — not a new approved DoD

| Condition | Proposed next action | Evidence to retain |
|---|---|---|
| An assessment/process fails validation or cannot finish. | Record the actual error; begin diagnosis rather than dispatching a fresh seat. | Case/round/seat, original output/error and observed failure condition. |
| Evidence points to shared input, missing source, tool/configuration, permission or resource trouble. | Troubleshoot that shared condition before a replacement encounters it. | Checked cause hypothesis, applicable source, changes made within authority, relevant recheck and unresolved gaps. |
| Evidence points to the existing instance itself. | Establish why replacement is the justified corrective step after troubleshooting, not a blind retry. | Instance-specific evidence, checks attempted and the basis for expecting a new instance to differ. |
| A relevant blocker remains unknown or untreated. | Retain the affected case hold; identify the next diagnostic action/owner or escalate a needed client decision. | Unknowns and recovery action; no fabricated cause or success. |
| Troubleshooting supports a permitted fresh attempt. | Use the one approved fresh replacement with the current permitted brief and evidence; preserve blind assessment conditions. | Diagnostic record, current inputs, replacement count and the new attempt's actual result. |
| The fresh replacement also fails. | Stop and notify Jackson as agreed; retain the failed recovery evidence. | Both failure records and the remaining blocker; no second replacement inferred. |

The rows specify a proposed way to make U54 reviewable; they are not claims that diagnosis is always conclusive or that a new instance cannot fail. ⁱⁿᶠ Fix: confirm concrete observable acceptance checks through the required interview and demonstrate the selected behavior before relying on enforcement.

## Candidate verification scenarios

- Shared invalid input: a new instance cannot be dispatched with the same untreated known defect merely because the first failed. Proposed check; source U54. ⁱⁿᶠ Fix: demonstrate diagnosis and relevant input correction before the allowed replacement.
- Provider/permission/resource failure: replacement cannot masquerade as a fix when the same unresolved condition applies. Proposed check; sources U54 and failure audit. ⁱⁿᶠ Fix: preserve the hold/recovery owner and show the permitted resolution or escalation.
- Instance-specific corruption/interruption: replacement can be the justified repair after evidence-based troubleshooting, without demanding an impossible repair of the old instance. Proposed check; source U54's sequencing requirement. ⁱⁿᶠ Fix: establish the permitted evidence and test a representative instance-specific case.
- Troubleshooting changes decisive evidence: affected jurors reconsider under the already agreed all-three rule; do not retain invalidated conclusions. Proposed check; sources U26/U54. ⁱⁿᶠ Fix: trace changed inputs to the affected assessments.
- Diagnostics consume the approved stage allowance without resolving the cause: the case escalates rather than looping indefinitely or claiming success. Proposed check; sources U42/U54 stage policy. ⁱⁿᶠ Fix: agree actual boundaries and demonstrate the stop/recovery path.

## Observed example and limits

The earlier review called an unexpected Opus advisor. The recovery record identified the configured advisor and missing process disable, prepared a process-only control and an explicit full-read sequence, then observed a corrected Sonnet-only run with 28 complete source deliveries. This is a concrete reviewed incident/recovery record, not proof of all Jury failure handling. [Corrected outcome](/Users/andre.richardson/Documents/Codex/2026-11-11/jury-planning-recovery/outputs/CORRECTED-REVIEW-OUTCOME.md), [receipt](/Users/andre.richardson/Documents/Codex/2026-11-11/jury-planning-recovery/outputs/REVIEW-REPAIR-RECEIPT.json). ˢʳᶜ

## Guards against waste and scope drift

- Fails if diagnosis becomes an unlimited investigation → guard with the accepted bounded-stage policy and escalation at its approved boundary. ⁱⁿᶠ Fix: propose actual stage conditions from verified usage rather than invent numeric limits.
- Fails if an asserted cause is accepted as established → guard with recorded observations, competing explanations where relevant and a check linked to the actual failure. ⁱⁿᶠ Fix: keep unknown causes explicit and verify the relevant result.
- Fails if troubleshooting silently authorizes extra agents/model calls/settings changes → guard by preserving the existing approval scope and replacement accounting. ⁱⁿᶠ Fix: use authorized checks; obtain any genuinely missing authority before dependent work.
- Fails if a cleared diagnostic record is mistaken for a completed assessment or resolved case → guard by requiring the actual replacement outcome, all assessments and Jackson's eventual closure. ⁱⁿᶠ Fix: test those distinct transitions under the accepted criteria.

## Diagnosis priority reaffirmed — U60

Jackson says exactly: “I think the more important thing would be to try to figure out what exactly went wrong before we start trying to replace anything.” Diagnosis and troubleshooting remain the first recovery obligation. Replacement is a possible later remedy, not the assumed response to failure. At U60 this answer selected none of the replacement-count options. Later E01 settles one fresh replacement per failed seat after diagnosis/U62; failure of a replacement stops/notifies Jackson. Accounting is no longer an unanswered policy question. Source: exact REQUESTS.md U60, reaffirming U54. ˢʳᶜ

Next authorized factual work: inspect actual failure records and selected interface behavior, separate observed symptoms from supported causes, and identify the evidence needed to check a correction. Concrete diagnostic DoDs still require the client interview. No replacement, additional model session or implementation is authorized by this clarification. Source: existing phase/permission boundaries and U60. ˢʳᶜ

## Diagnostic proof standard confirmed — U62

Jackson answered exactly “c” to the preceding diagnostic-proof question, selecting “Require reproduction where possible; bring exceptions to you”. Demonstrate the original failure and the correction where possible. If reproduction remains unavailable within the approved investigation limits, present corroborating evidence, the correction check and remaining uncertainty to Jackson for his decision before resuming. Source: exact U62 and preceding option C. ˢʳᶜ

This sets the diagnosis/resumption standard. It grants no automatic exception, numeric investigation limit, new model run, provider trial, replacement allowance, implementation or case closure. If the applicable investigation limits or execution authority are not established, they must not be invented. Source: the selected option’s limits and current SPEC authority boundaries. ˢʳᶜ
