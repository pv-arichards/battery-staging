# Reviewer arrangements — factual comparison

Scope: compare A, internal Codex review plus Jury help with Copilot participating only there; and B, the same internal Codex review plus Jury help and a separate Copilot outside check. This is research for the parent's requested comparison, not a policy selection or authorization to run either arrangement.

**These are not two interchangeable single reviewers.** The records distinguish an internal review process, a separate outside check of finished work, and broader Jury help with recommendations and later outcome verification. Sources: [internal review request, “Ordered internal review action”][internal]; [original train, “Stations, in order”][train]; [Jury requirements, “Objective and scope interpretation” and accepted lifecycle][jury]. ˢʳᶜ

| Dimension | Internal Codex review — present in A and B | Separate Copilot check — B retains; A removes | Jury — available when invoked in either arrangement |
|---|---|---|---|
| Purpose | Find, challenge, investigate and correct defects against the original request and approved checks. | Outside reading of the finished work against the client's request and criteria, after internal review. | Help Codex/Claude with decisions, confusion, drift, brainstorming, debugging, research or coding. |
| Inputs | Target, original request, approved checks, original sources; fresh review roles without the author's private reasoning. | Explicitly prepared files, exact request, readable criteria and saved check output; separate send consent. | Current question, requirements, permitted evidence and authority; independent initial assessments are described in the control draft. |
| Outputs/checks | Findings, challenges, cause investigation, scoped repairs, independent scope checks and reread evidence; built-work tests apply where relevant. | Verdict, findings and cannot-check items; reads actual test output as a second look, while the train's test remains the execution proof. | All three assessments; checked decisive evidence; supported two-vote recommendation, dissent and required verification; important new evidence returns to all three. |
| Permission and final authority | The demonstrated route was one-use permission for one writing draft; internal CLEAN does not clear outside review or approve the adaptation. | Required in the older train; a failed or uncheckable result has explicit correction/escalation paths; Jackson approves final work. | Recommendation does not authorize implementation or close the case. Only Jackson resolves it; coordinator cannot substitute its own choice. |
| Evidence | [Internal request][internal], “Exact boundary” and “Ordered internal review action”; [actual controller][controller] and [round-two receipts][r2], [recheck][recheck]. ˢʳᶜ | [Original train][train], stations 3 and 6–9; [confirmed intent][intent], “Outcome”. ˢʳᶜ | [Exact requests][requests], U05/U11/U15/U18/U22–U26/U46; [Jury requirements][jury], accepted decisions; [control draft][control], “Proposed bounded stages”. ˢʳᶜ |

The Copilot station's read-only/no-command restriction is its **configured local role**, as stated in train station 3. It is not evidence that the Copilot product generally cannot execute tools. This report makes no general product-capability claim. Source: [original train][train], station 3. ˢʳᶜ

## Independence and votes

The internal review’s existing council is distinct from the new Jury. Its documented design, risk and testing members examine and challenge the whole packet; a chair opens cited evidence and synthesizes, with evidence rather than majority agreement deciding the explanation. The new Jury instead has a coordinator and three voting seats under the accepted assessment, evidence and dissent rules. This describes separate documented processes, not an integrated Jury implementation or permission to replace defect proof with votes. Sources: [Codex instructions](/Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/outputs/CODEX-REVIEW-INSTRUCTIONS.md), “Use bounded later rounds and the existing council”; [Jury requirements][jury], confirmed U15/U22–U26 and status. ˢʳᶜ

- Internal Codex uses multiple fresh roles, not a single reviewer. The actual controller and round-two receipts document a bounded writing review; they do not prove independence from shared model weaknesses or runtime enforcement. Sources: [controller][controller], `calls`, `limitations`, `verdict_scope`; [round-two receipt][r2]. ˢʳᶜ
- The outside station adds a separate assessment after internal review. Calling it Copilot does not establish a different underlying model. U30–U31 discuss services supplying models; U64 explicitly separates service names from model variety. Sources: [train][train], stations 6–8; [requests][requests], U30–U31/U64; [Jury requirements][jury], “Model variety confirmed — U64”. ˢʳᶜ
- Jury requires one coordinator and three voting jurors, all three assessments completed, two agreeing for a recommendation, substantive dissent examined, and all-three reconsideration of verified potentially decision-changing information. At least two approved underlying models are required; the agreeing pair may share one model and must be shown when it does. Votes do not replace source checks or outcome verification. Sources: [requests][requests], U15/U22–U26; [Jury requirements][jury], accepted decisions and “Model variety confirmed — U64”; [control draft][control], proposed decision order, rows 6–8 and 11–13. ˢʳᶜ

## What changes between A and B

| A: remove the separate station | B: retain the separate station |
|---|---|
| Removes its separate file preparation, send-consent, outside verdict and station-specific retry/escalation requirement from the compared arrangement. The same internal Codex process remains. | Keeps those requirements alongside the same internal Codex process. Copilot participation in a Jury would be a separate assignment from this finished-work check. |
| No automatic replacement mapping is established: Jury is broader help, and the reviewed requirements do not select mandatory Jury use for every task or a Jury result that replaces the outside PASS. | A Jury recommendation does not satisfy the older train's separate Copilot gate: the train requires that station's result before approval. |
| Source: arrangement A as assigned; [train][train], stations 6–9; [Jury requirements][jury], “Objective and scope interpretation”, “Open choices and research gaps”. ˢʳᶜ | Source: arrangement B as assigned; [train][train], stations 6–9; [Jury requirements][jury], U11 normal-process boundary and accepted recommendation/closure rules. ˢʳᶜ |

The confirmed original intent explicitly names Copilot as outside review before Jackson. U30–U31 favor Copilot/Glean resources for jurors but contain no explicit removal of that station. The later role question is recorded as an execution hold, preserving the earlier one-use send approval. This establishes the recorded disagreement; it does not select A or B. Sources: [intent][intent]; [interview][interview], Q5b; [requests][requests], U30–U31; [authority checkpoint][authority], “Later evidence now reopened”; [controller][controller], `outside_review`. ˢʳᶜ

## Readiness and measured evidence

- **Internal Codex:** actual controller and opened round-two role receipts record internal CLEAN on the instruction draft. Full workflow approval remains pending; the record disclaims canonical train acceptance and native watcher/ledger equivalence. This one-use review does not establish Codex-wide readiness. Sources: [controller][controller], `internal_verdict`, `verdict_scope`, `limitations`; [result][result]; [r2][r2], [recheck][recheck]. ˢʳᶜ
- **Outside Copilot:** current adaptation record says one send approved, execution held, `ran: false`. This is neither an unapproved send nor a completed outside review. Sources: [controller][controller], `outside_review`; [authority checkpoint][authority]. ˢʳᶜ
- **Jury:** the reviewed specification/control draft explicitly remain planning records, not an implemented/activated controller or verified provider integration. Sources: [Jury requirements][jury], status, R01/R03/R06 and “Current approval state and next gate”; [control draft][control], status and “Current next approval boundary”. ˢʳᶜ
- **Cost, latency and quality:** no matched A/B measurements are supplied by these reviewed records. Jury R06 explicitly records no baseline or savings claim. Controller call counts and trace intervals describe one internal instruction review; they do not measure comparative correctness, total billing or A/B elapsed time. No empirical superiority, savings amount or reliability ranking is established here. Sources: [Jury requirements][jury], R06; [controller][controller], `calls_started`, `observed_timing.limit`, `verdict_scope`. ˢʳᶜ

## Read receipt and limits

Opened original train, intent and interview in full; adaptation request/result/authority checkpoint in full; Jury REQUESTS/SPEC/control draft in sections, recovering truncated relevant passages; actual controller's named verdict/authority/limitation fields and actual round-two receipts. Runtime features above are attributed to documents unless supported by those bounded receipts. No new reviewer run, provider trial, send or policy change was performed for this comparison. This file is author research awaiting parent verification, not formal train clearance.

Applied research/source-first comparison, scope preservation and measurement discipline. Read Battery AGENTS and its two shared-rule imports, jackson-richards AGENTS/HANDOFF, the adaptation handover, and shared baseline skill bodies; some combined skill output truncated and only the affected context/code-simplification/interview portions were reread separately. No implementation, interview, sequential-thinking service, formal train or nested review was claimed. Next: parent checks this comparison against the opened sources and reports remaining decision boundaries without inferring their answers.

[train]: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/bat-code-review-workflow/SKILL.md
[intent]: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-05-bat-code-review-workflow/intent.md
[interview]: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-05-bat-code-review-workflow/interview-log.md
[internal]: /Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/outputs/REVIEW-REQUEST.md
[result]: /Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/outputs/INTERNAL-REVIEW-RESULT.md
[authority]: /Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/outputs/COPILOT-ROLE-AUTHORITY.md
[controller]: /Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/work/review-controller.json
[r2]: /Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/work/review-r2-writing.md
[recheck]: /Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/work/review-r2-recheck-words.md
[requests]: /Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/REQUESTS.md
[jury]: /Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/SPEC.md
[control]: /Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/JURY-CONTROL-DRAFT.md
