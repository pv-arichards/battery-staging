# Independent Jury review — incomplete result

**UNVERIFIED. The run produced partial independent findings, but no final Workflow verdict or review clearance.** Source: [actual run summary](../work/independent-review-outcome.json), [partial helper results](../work/independent-review-partial-results.json). ˢʳᶜ

## What happened

Jackson approved the listed packet and Anthropic's first-party Claude service. The original JX workflow launched once against the unchanged, 158-line JURY-CONTROL-DRAFT.md with fixes disabled. Forty helper calls started; 38 structured helper results were retained. All 40 retained helper metadata records identify claude-sonnet-5-5. Medium effort was requested; effective effort is not separately proved by that metadata. Sources: explicit approval, original Workflow tool call, journal and helper metadata. ˢʳᶜ

The readers reported that the guard blocked two approved recovery documents. I stopped the launch process after identifying that setup failure. The local process group is absent; no final Workflow object was captured and the task output file is empty. The CLI's zero exit status and success label are **not** a review verdict: its final message says the workflow was still running and it had no result. Source: execution receipt, task-output inspection, process check and journal. ˢʳᶜ

No original reviewed file or approved review-data file changed. No repair, replacement review, new provider trial, cap increase or Copilot send was started. Source: post-stop hash comparison in independent-review-outcome.json. ˢʳᶜ

## Diagnosed setup failures — my responsibility

1. **The declared files and actual read permissions disagreed.** The CLI added the recovery folder, but TRAIN_ALLOWED_ROOTS omitted it. The watcher gives that environment variable precedence. Running the existing guard function reproduced denial of both recovery files and two code-verification source files. Adding the two missing parent folders in that diagnostic interpreter removes all four denials. This is a local guard-function correction check, not a successful corrected live run. Source: [guard diagnosis](../work/independent-review-guard-diagnosis.json). ˢʳᶜ
2. **The exact data list was instruction-only.** The root-level guard would permit excluded author reports and the current review stream. A helper report explicitly references the unlisted audit-checker-negative-controls.py. Without complete per-helper tool-read logs, I cannot certify exactly which unlisted content was read or that every reviewer remained blind to author material. Source: [read-isolation check](../work/independent-review-read-isolation-check.json), refute:R1-5 helper results. ˢʳᶜ
3. **The parent did not return the final workflow result.** Its CLI response ended with “I have no result yet”; the background journal continued. No completion notice or aggregate result was captured before the stop. The parent also reports that Bash was disabled, so its requested wc command did not execute; it used a Grep count. The root agent's prior wc measurement does not manufacture the missing CLI proof mark. Source: execution result and stream. ˢʳᶜ
4. **Supervision did not prevent the wasted work early enough.** I checked file integrity before launch but did not exercise the read guard against every allowed and excluded path. By the stop, 40 helper calls had started. The pure-function check shows this permission mismatch was discoverable before a model run. Source: preflight, actual run counts and guard diagnosis. ˢʳᶜ

Direction for correction: isolate only the approved data in a read-only staging area, verify that permitted reads succeed and excluded reads fail, retain the real completion result, and establish an effective stop/observation route before any proposed retry. These are proposed safeguards, not an implemented or verified replacement harness. ⁱⁿᶠ Reason: no corrected live setup has been tested. Fix: prepare and check the concrete operating changes before seeking another model-run authorization.

Current author follow-up: [all initial finding dispositions](INDEPENDENT-REVIEW-FINDINGS.md) covers every40 raw finding entry with source checks and unimplemented fix directions. This does not supply the missing final Workflow verdict. ˢʳᶜ

## Useful findings retained — not a completed reconciliation

The six initial readers produced 40 finding entries, including duplicates, qualifications and disputed items. This is **not 40 confirmed bugs**. The records include refutations and severity reductions. No complete doubt-cycle or final train pass follows. Source: actual helper result shapes and interrupted journal. ˢʳᶜ

| Issue raised | What the source supports | Current disposition |
|---|---|---|
| Wrong model mix is treated as missing answers. | V checks both completed seats and model mix; its only No branch goes to W, awaiting another result. Three completed answers from one model are not missing answers. The table separately requires missing model proof/route diagnosis. | Concrete diagram/table gap, independently raised and source-checked. Fix direction: distinguish the two failure conditions. Source: control draft “Proposed working flow”, row 6; refute:R1-25. ˢʳᶜ |
| Important new evidence can emerge during routine review. | N leads only to O; no feedback edge from that review stage explicitly returns new decisive evidence to all three. Table row 8 requires reconsideration. | Concrete missing branch to clarify; not a demonstrated runtime failure. Source: draft diagram/table; refute:R1-20. Fix direction: show how that event returns through reconsideration. ˢʳᶜ |
| A failed replacement's stop branch is unchecked. | The draft has I -- No --> J, but the literal-edge checker does not assert that branch. | Confirmed check-coverage gap. It does not mean the current diagram already loops. Source: draft and check-diagnostic-proof-flow.py; refute:R1-7. Fix direction: make the appropriate regression check sensitive to that accepted outcome. ˢʳᶜ |
| Recovery/reuse policies have no corresponding candidate scenarios. | E01 prose includes separate exposure accounting, individual answer freshness and no allowance reset by renaming; the scenario table does not explicitly exercise all of them. | Incomplete candidate coverage, not invented approved DoDs. Source: draft “Candidate checks”, accepted-policy record and refute:R1-28. Fix direction: include these subjects in the actual acceptance interview and verification map. ˢʳᶜ |
| Ordered rules may be read as first-match or stage-specific. | The draft says evaluate the current stage but does not explicitly define matching/precedence for overlapping rows. | Clarity gap; the strongest “rows can never fire” claim assumes first-match and is not established. Source: table introduction and refute:R1-34. Fix direction: state the intended evaluation rule without changing accepted policy. ˢʳᶜ |
| Every hold ends at H. | H has no drawn return edge, but its label preserves an owner and next action; the text promises recovery and declares diagram compression. | Missing illustrated recovery path; claiming actual abandonment is too strong. Source: draft diagram and scope note; refute:R1-26/R1-35. Fix direction: make the resumption/escalation path explicit. ˢʳᶜ |

## Findings that must not be blindly accepted

- A reviewer could not read E01 and therefore could not verify its details. That is this setup's evidence-access failure, not proof those client decisions are fabricated. The accepted-policy record explicitly includes separate exposure accounting, per-seat limits, no reset by seat changes, and individual freshness checks. Source: actual accepted-policy file versus refute:R1-30. ˢʳᶜ
- One reviewer said the supplied historical receipt did not identify Sonnet-only completion. It contains runs.COMPLETION.final_usage_models = [claude-sonnet-5-5], alongside the source count. Raw-source revalidation is a separate question; the claimed absence from this supplied receipt is wrong. Source: actual recovery-diagnostic-evidence.json versus refute:R1-17. ˢʳᶜ
- “Where exposed” does not waive model identity: the draft separately holds unverified identity and requires the verified two-model mix. The refuter rejected that bypass claim. Source: control draft accepted constraints/row 6 and refute:R1-4. ˢʳᶜ
- Lack of web access does not prove an earlier page was never opened. Any inaccessible citation remains unverified in this review. Source: helper source-access limits and recorded citation claims. ˢʳᶜ

These checks distinguish source-supported observations from reviewer overstatements; they are author triage of interrupted results, not completion of the mandatory independent review/reconciliation sequence. Source: run status and doubt-driven review requirements. ˢʳᶜ

## Resource and authority record

The launcher elapsed about 171 seconds. The CLI reports list-price costUSD of 6.517259, with substantial cached input; this is **not an actual charge or Max-subscription billing receipt**. Requested and observed use are retained in independent-review-outcome.json. No token savings or capped total cost is claimed. ˢʳᶜ

The train records review BLOCKED, explicitly describing the review as UNVERIFIED. The first attempt to record status UNVERIFIED was rejected because the ledger enum does not support it; the corrected record uses BLOCKED and keeps the actual incomplete outcome in its reason/data. This was a ledger-input correction, not another review run. Source: actual record outputs and trace. ˢʳᶜ

The single launch authorization has been used. A corrected process and fresh invocation require the applicable approval; no automatic rerun, restored helper allowance or broader disclosure is inferred. The overall exhaustive-verification goal is not achieved, and the rest of the Jury package has no independent clearance from this one target's interrupted review. Source: original grant and scoped workflow rules. ˢʳᶜ
