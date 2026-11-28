# Jury — diagnosis of the recorded planning/review failures

Status: bounded investigation of existing records under U61, following U54/U60's diagnosis-first requirement. No fresh model/provider run, replacement, production fix or independent clearance. The saved-event checks and their limits are retained in [evidence](../work/recovery-diagnostic-evidence.json). ˢʳᶜ

## Findings first

The records show different failures in model restrictions, source completion and question quality. They do not establish a single common cause or that replacing a juror would fix them. Sources: direct raw-event replay and the opened launcher/checker code; recovery COMPLETION-OUTCOME.md. ˢʳᶜ

| Incident | Observed failure and supported mechanism | Correction already observed | What remains unproved |
|---|---|---|---|
| F01 — unexpected advisor | REVIEW's saved stream contains an advisor server-tool call and Opus in final usage despite a Sonnet/read-only launch. Its historical execution check records an Opus advisor default; the original launch manifest has no explicit advisor-disable override. Anthropic documents advisor operation as a separate server tool, with no permission-rule/hook-matcher tool name. Narrow local tool lists were not sufficient in this run. | The separately approved REVIEW-REPAIR manifest sets the documented advisor disable. Its raw stream has no server-tool call and reports Sonnet only. | Several launch/input controls changed together. This is not a one-variable causal experiment or proof every model path is constrained. The historical default observation is not a claim about today's settings. |
| F02 — incomplete required reading | Original REVIEW has no Read call for eleven baseline skill names. In ALTERNATIVES-RESEARCH, the rulings Read result says it was cut by the token cap: 186 source lines were returned and 611 were missing. There was no second Read of that file. The prompt required paging, but the launcher checks tools/models during execution and leaves source coverage to a separate later checker. | REVIEW-REPAIR's existing content receipt records complete returned text for its 28 assigned sources. Later COMPLETION supplies all 35 source texts in JSON; this investigation decoded and matched each text/hash/byte count to the saved launch packet. | Delivery and a Read event do not establish understanding or use of the source. No installed general source-completion gate is demonstrated by these runs. Historical skill-name comparison is discovery, not proof that similarly named files are equivalent. |
| F03 — additional Haiku usage | ALTERNATIVES-RESEARCH visibly contains Sonnet assistant messages and no server-tool event, but final usage includes Haiku. It allowed WebSearch/WebFetch. Anthropic documents most WebFetch operations as using a separate model call and returning extracted rather than raw text. | The separately approved COMPLETION disables advisor and WebFetch, omits web tools, supplies the sources, and reports Sonnet-only usage with no server calls. | Exact attribution of Haiku's usage to individual internal calls is not available in these events. Several controls changed; there is no isolated test proving which change removed every auxiliary call. |
| F04 — unacceptable questions despite complete delivery | COMPLETION's full-input/model checks passed, but its question draft still combined decisions, assumed permissions and mishandled historical facts. The host retained specific findings and rejected delivery. | Those findings remain recorded for correction; no semantic/fairness pass is claimed. | The model's internal reason for each error is unknown. Input checks do not prove question correctness; another instance is not an established corrective measure. |

F01 sources: REVIEW/REVIEW-REPAIR raw streams and manifests; historical REVIEW-EXECUTION-CHECK.json; [advisor controls](https://code.claude.com/docs/en/advisor#turn-the-advisor-off); [tools reference, available tools](https://code.claude.com/docs/en/tools#check-which-tools-are-available). Relevant official sections opened directly. ˢʳᶜ

F02 sources: raw Read calls/results and ALTERNATIVES-RESEARCH launch snapshot; run-alternatives-research.py and check-alternatives-research.py, both read in full; REVIEW-REPAIR-CONTENT-CHECK.json, relevant fields; COMPLETION's actual saved prompt/launch packet decoded by the local analysis. Raw metadata counts the final blank line differently; the 797/186/611 figures use the snapshot's splitlines convention. ˢʳᶜ

F03 sources: ALTERNATIVES-RESEARCH and COMPLETION raw events/manifests; run-completion.py; [WebFetch behavior](https://code.claude.com/docs/en/tools#webfetch-tool-behavior). Final usage identifies models, not complete internal call provenance. ˢʳᶜ

F04 source: [completion findings](/Users/andre.richardson/Documents/Codex/2026-11-11/jury-planning-recovery/outputs/COMPLETION-OUTCOME.md#host-acceptance-result), read in full. Its source-delivery boundary is historical; it does not approve later source changes. ˢʳᶜ

## Faults in this investigation's own checks — F05

The first local delivery cross-check incorrectly searched for unencoded source text inside the JSON-encoded prompt. It reported missing text even though decoding the supplied JSON produces exact matches. That failed check is [retained](../work/recovery-diagnostic-failed-literal-check.json). A subsequent parser attempt incorrectly expected literal backslash-n wrappers where actual whitespace is present; it raised a boundary error. The corrected parser verifies the container boundary, decodes JSON, and compares exact source text, hashes, byte counts and prompt identity. These were analysis-checker faults, not evidence of missing model input. Source: actual command failures and corrected analysis execution. ˢʳᶜ

A negative-control test then constructed changed trailing text but omitted the changed suffix argument when calling the check. Its false failure is [retained](../work/recovery-diagnostic-failed-test-setup.json). The saved test now passes that argument; it demonstrates rejection of missing entries, duplicate paths and unexpected trailing content, and detection of altered text and supplied hashes while accepting the original payload. [Current test receipt](../work/recovery-diagnostic-negative-controls.json). These are tests of this local evidence checker, not Jury enforcement. ˢʳᶜ

## Implications for the draft — proposed, not approved diagnostic DoDs

Each implication below is a proposed guard drawn from an observed incident, not proof an unbuilt control works. ⁱⁿᶠ Fix: confirm observable expectations with Jackson, then specify and demonstrate only the approved control.

| Failure mode | Proposed guard / remaining action |
|---|---|
| A local model/tool restriction leaves a separate model path enabled. | Inventory effective model paths, settings and internal tool behavior before dispatch. Compare observed event and final usage evidence with the actual authorization; unknown provenance stays unknown. |
| A required Read is cut short or mandatory material is omitted. | Check the required-source set and actual returned/delivered coverage before accepting dependent findings. Resolve gaps under existing authority; a new instance is not the default repair. |
| A process exits successfully while breaking the work contract. | Keep process exit, instruction/model compliance, source completeness, substantive correctness and client acceptance as separate observations. |
| Complete-looking input/output hides wrong interpretation or hidden decisions. | Check the substance against exact decisions and the required question format, with the mandated independent review before claiming readiness. |
| A checker blames the source when its own assumptions are wrong. | Inspect the actual source format, retain failed checks, and test both unchanged valid evidence and deliberately invalid variants. |

The existing U60 priority stands: identify the failure and supported cause first, troubleshoot within current authority, check the correction, and only then consider whether a permitted replacement addresses anything remaining. Unknown causes must not be relabeled as proven. Source: exact U54/U60; SPEC, diagnosis priority. ˢʳᶜ

## What was and was not demonstrated

- Nine historical-record reconciliation checks passed, including the exact interrupted source span, original advisor usage, later observed model boundary and recomputed full-text delivery. [Receipt](../work/recovery-diagnostic-evidence.json). ˢʳᶜ
- Six local checker controls passed, including a valid original and intentionally damaged input variants. [Receipt](../work/recovery-diagnostic-negative-controls.json). ˢʳᶜ
- No failure was reproduced by starting a fresh model/provider run in this investigation. No new advisor/permission/settings change or product fix was applied. These checks replay historical evidence; they do not complete the debugging skill's live reproduction/regression/end-to-end stages. Source: current tool activity and debugging-and-error-recovery sequence. ˢʳᶜ
- Source coverage was targeted: relevant saved tool/result/model records, manifest settings, launcher/checker code and cited official sections. No entire transcript's reasoning, company-data policy, whole website or universal provider behavior was audited. Source: actual inspection scope. ˢʳᶜ

## Next boundary

Next work: use these observed failure classes to prepare the diagnostic acceptance question, then reconcile approved outcomes into the existing case flow. The exact proof standard is Jackson's decision; no hypothetical root cause, diagnosis timeout, numeric allowance, replacement-count option or additional model run is accepted here. Source: U11's interview-derived DoDs; U54/U60/U61 and current task authority. ˢʳᶜ

## Diagnostic proof standard confirmed — U62

Jackson answered exactly “c” to the preceding diagnostic-proof question, selecting “Require reproduction where possible; bring exceptions to you”. Demonstrate the original failure and the correction where possible. If reproduction remains unavailable within the approved investigation limits, present corroborating evidence, the correction check and remaining uncertainty to Jackson for his decision before resuming. Source: exact U62 and preceding option C. ˢʳᶜ

This sets the diagnosis/resumption standard. It grants no automatic exception, numeric investigation limit, new model run, provider trial, replacement allowance, implementation or case closure. If the applicable investigation limits or execution authority are not established, they must not be invented. Source: the selected option’s limits and current SPEC authority boundaries. ˢʳᶜ

## F06 — Copilot executable collision found during U63

Symptom: the instruction-list command returned no sources in the chat workspace and failed as an unknown command from Battery. Source: actual two-directory commands retained in work/copilot-route-checks.json. ˢʳᶜ

Supported cause: command lookup selected different executables. The workspace selected the GitHub npm entrypoint; Battery selected `/opt/homebrew/bin/copilot`, resolving into Homebrew’s Copilot 1.34.1. The opened Homebrew formula and installed README identify that product as AWS Copilot, for deploying container services. This establishes the product mismatch, not which shell setup caused the PATH difference. Sources: command lookup, resolved identities, formula/README. ˢʳᶜ

Checked correction: using the already installed explicit GitHub entrypoint from the same Battery directory made the read-only instruction inspection succeed and discover AGENTS.md/CLAUDE.md. This reproduced the command-routing failure and verified the correction for that inspection, without replacing an agent or editing PATH. Sources: explicit command/result in work/copilot-route-checks.json. ˢʳᶜ

Limits: the workspace inspection’s empty list excludes host-projected instructions by its own help; it does not mean this Codex chat has no governing rules. Source discovery does not prove that a future juror obeys the rules. The GitHub wrapper package records version 1.0.105 while the command reports CLI 1.0.109; exact native/cache selection was not traced, so a package version alone is not a verified runtime pin. Sources: package metadata, local version output and instruction-list help. ˢʳᶜ

Proposed recurrence guard: identify the intended product/entrypoint/version in the selected execution environment before a future approved dispatch, and reject a mismatched route rather than replacing the juror. This is not an installed Jury control. ⁱⁿᶠ Fix: include the verified routing check in the approved adapter specification and its acceptance cases.
