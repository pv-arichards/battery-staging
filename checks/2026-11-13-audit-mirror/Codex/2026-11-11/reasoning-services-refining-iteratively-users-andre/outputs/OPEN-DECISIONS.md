# Jury — current client decision packet

REJECTED FOR BIASED PRESENTATION — U50. Jackson rejected the repeated favored-option pattern and noncompliance with invoked skills. All recommendations in this packet are WITHDRAWN; none of its unanswered options is approved. Preserve it only as failure evidence. A letter shuffle is not a remedy: the next agent must research genuine alternatives equally, evaluate framing and comply with the actual skill workflow before presenting replacement questions. Exact source: REQUESTS.md U50. ˢʳᶜ

Status: interview material, not approved requirements, final architecture, completed DoDs or independent review. U49 directs all current questions here in chat now, overriding one-at-a-time/picker delivery for this exchange. It does not approve the options. Exact source: REQUESTS.md U49. ˢʳᶜ

Hypothesis: Jackson wants a research-grounded Jury protocol whose acceptance is controlled by his standards, with meaningful recovery and minimal waste. Confidence: approximately 80%, a subjective interview estimate; the choices below remain open. ⁱⁿᶠ Fix: Jackson's answers replace the proposed preferences; no answer or silence grants approval.

## Source key and limitations

- **Jury protocol**: [original Jury skill](/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/skill-packages/supermatt-jury/skills/jury/SKILL.md), Steps 2–6. Existing precedent, superseded by accepted client refinements where they conflict.
- **Client record**: [SPEC.md](SPEC.md), “Status vocabulary and authority”, and exact answers in [REQUESTS.md](REQUESTS.md).
- **Reliability research**: [RELIABILITY-RESEARCH.md](RELIABILITY-RESEARCH.md), opened W3C/AWS/NASA/Anthropic source sections and their applicability limits.
- **Failure audit**: [FAILURE-BRANCHES.md](FAILURE-BRANCHES.md), proposed adverse paths, guards and checks.
- **Succession research**: [SUCCESSION-RESEARCH.md](SUCCESSION-RESEARCH.md), inspected local precedent, narrow test receipt and host limitations.

All options, qualitative tradeoffs and recommendations below are design proposals (mine), not measured superiority or prescriptions established by the sources. Each Fixes field supplies a guard. Sources establish the design basis, not local capability or approval. ⁱⁿᶠ Fix: obtain selections, resolve dependencies and verify actual supported mechanisms before architecture/build approval. No weighted decision-matrix score is invented: client preferences and concrete comparative measurements are not yet established; that skill warns against scoring ungrounded preferences. No independent fairness-review pass or full jx-query tool-mark compliance is claimed.

Build/growth for every option: specify it in the existing Jury case/control design, test it before activation and expand only with approved requirements. Exact mechanisms and measured overhead remain research/design work, not facts for Jackson to supply. This common field applies equally to all options; it selects no framework or extra agents. ⁱⁿᶠ Fix: keep implementation design gated while collecting these decisions.

## 1. What makes a coordinator objection sufficiently researched?

**A — Documented source case.** How it works: identify the disputed conclusion, checked original sources, contrary evidence and decision impact. Pros: applicable to questions that cannot be executed. Cons: does not demonstrate runtime behavior. Fixes: explicitly mark runtime claims unproved. Source: Client record U46; Reliability research, NASA.

**B — Sources plus a relevant demonstration when possible (Recommended).** How it works: require A, plus a reproducible check for testable decisive claims; document why a check cannot be performed. Pros: separates documentary support from demonstrated behavior. Cons: demonstrations can cost more or misrepresent the real environment. Fixes: scope the check, preserve its limits and verify relevance. Source: Client record U46; Reliability research, NASA/Anthropic.

## 2. When should Jury help be requested?

**A — Requester initiates.** How it works: Codex/Claude decides when to request help. Pros: little automatic intervention. Cons: an agent may miss its own drift. Fixes: keep the existing supervisor's independent monitoring responsibilities explicit. Source: Failure audit, Help choice; Client record R02/R05.

**B — Requester plus approved supervisor triggers (Recommended).** How it works: preserve voluntary requests and define specific supervisor events that request Jury help. Pros: provides another route when self-detection fails. Cons: false triggers could interrupt useful work. Fixes: approve/test triggers and verify actual host coverage before enabling them. Source: Failure audit, Help choice; Client record R02/R05.

## 3. How should the three jurors' perspectives be assigned?

**A — Fixed perspectives.** How it works: keep the original failure-analysis, first-principles and cost perspectives. Pros: consistent assignments. Cons: a question may need a different specialty. Fixes: every juror can flag a missing perspective. Source: Jury protocol, Step 3.

**B — One evidence perspective, two tailored perspectives (Recommended).** How it works: retain explicit evidence scrutiny and choose two perspectives suited to the question. Pros: adapts scrutiny without adding seats. Cons: the coordinator could choose biased perspectives. Fixes: record neutral selection reasons and permit challenges to the brief. Source: Jury protocol, Step 3; Failure audit, Brief quality.

## 4. Can jurors inspect evidence beyond the shared brief?

**A — Through the coordinator.** How it works: jurors flag gaps; the coordinator retrieves permitted material and redistributes it. Pros: centrally visible evidence delivery. Cons: the coordinator remains an evidence bottleneck. Fixes: preserve unresolved source requests and require correction of an incomplete brief. Source: Jury protocol, Steps 2/4; Failure audit, Brief quality.

**B — Direct read-only inspection where supported (Recommended).** How it works: provide the same brief and permit each juror to inspect authorized original sources. Pros: jurors can challenge omissions independently. Cons: access may differ and sources may change. Fixes: verify permissions, record source versions and share decisive new evidence with all three. Source: Jury protocol, Step 4; Client record U26; Failure audit, Model/service.

## 5. How much routine peer review follows initial assessments?

**A — A peer-review round for every case.** How it works: all three review anonymized positions after the independent assessments. Pros: every case receives explicit cross-examination. Cons: extra calls can add expense and agreement pressure. Fixes: retain original votes and require reasons for changes. Source: Jury protocol, Steps 4–6; Client record R06.

**B — Checked evidence always; additional review under approved conditions (Recommended).** How it works: check decisive claims in every case; run additional peer review for agreed risk conditions or material conflict. Pros: concentrates extra work where justified. Cons: a poor trigger could miss shared error. Fixes: test shared-false-premise cases and confirm trigger criteria; important new evidence still goes to all three as already agreed. Source: Failure audit, Unsafe majority; Client record U26/R06.

## 6. How should an incomplete or malformed assessment be handled?

**A — Treat it as a failed seat.** How it works: reject it and use the agreed fresh replacement, without adding a correction loop. Pros: clear accounting. Cons: a recoverable formatting fault uses the replacement. Fixes: validate outputs before tallying and disclose the failure. Source: Client record U27; Failure audit, Invalid assessment.

**B — Repair format only; substantive gaps fail the seat (Recommended).** How it works: accept a mechanically recoverable format when the assessment is unambiguous; missing evidence or reasoning uses the failed-seat policy. Pros: avoids another model call solely for presentation. Cons: a repair could alter meaning. Fixes: keep the raw output, prohibit invented content and reject ambiguous repairs. Source: Client record U27; Failure audit, Invalid assessment.

## 7. What happens if a juror sees another's vote before submitting its own?

**A — Replace every affected assessment; restart the round if its extent is unknown.** How it works: invalidate the contaminated round when independence cannot be established. Pros: a clear independence boundary. Cons: unaffected work may be repeated. Fixes: retain evidence of exposure and apply the approved replacement limits rather than unlimited reruns. Source: Jury protocol, Step 4; Client record U27; Failure audit, Independence.

**B — Preserve demonstrably unaffected assessments (Recommended).** How it works: replace only proven affected seats; if exposure cannot be bounded, use A's round-wide invalidation. Pros: protects independence while retaining valid work. Cons: exposure records may be incomplete. Fixes: uncertainty invalidates the affected coverage; never count presumed independence as established. Source: Jury protocol, Step 4; Failure audit, Independence.

## 8. What underlying-model diversity policy should apply?

**A — Task suitability with visible composition.** How it works: choose verified available models for the task; disclose whether model families differ. Pros: no mandatory diversity-related hold. Cons: jurors can share model blind spots. Fixes: retain blind assessments and original-source checks. Source: Client record U30–U31; Jury protocol, Panel disclosure.

**B — Prefer verified diversity; ask you before an exception (Recommended).** How it works: seek different underlying model families through the preferred services, with explicit approval when that mix cannot be supplied. Pros: makes a same-family exception visible. Cons: availability can delay a case; diversity is not correctness. Fixes: verify actual model choices and present the limitation without silent substitution. Source: Client record U30–U31; Reliability research; Failure audit, Model/service.

## 9. How should resource limits be approved?

**A — Whole-case allowance.** How it works: agree a ceiling for the case before dispatch. Pros: a clear outer spending boundary. Cons: early research can consume it before reassessment. Fixes: estimate stages and report remaining allowance. Source: Client record R06/R14; Failure audit, Resource limit.

**B — Allowance per stage.** How it works: approve research, assessment and reconsideration allowances separately. Pros: visible checkpoints. Cons: repeated approvals can interrupt progress. Fixes: bundle foreseeable stages in the proposal. Source: Client record R06/R14; Failure audit, Resource limit.

**C — Case ceiling with stage checkpoints (Recommended).** How it works: approve the overall allowance and its stage allocation together; return for any extension. Pros: combines an outer limit with progress checks. Cons: estimation can still be wrong. Fixes: show actual usage, uncertainty and remaining work; never weaken required checks to fit. Source: Client record R06/R14; Failure audit, Resource limit.

## 10. How should further reconsideration rounds be authorized?

**A — Ask you before each additional round.** How it works: present new evidence and the proposed next round before dispatch. Pros: direct control of repeated deliberation. Cons: demands more of your attention. Fixes: provide a compact evidence/change summary. Source: Client record U26/U42; Failure audit, Reconsideration.

**B — Preapprove bounded, evidence-driven rounds (Recommended).** How it works: agree limits in advance; continue only when new evidence or a specified useful check justifies another round. Pros: allows progress within your boundaries. Cons: the coordinator may overstate progress. Fixes: record the evidence gained, enforce the agreed limits and escalate at exhaustion; no stale verdict becomes final merely because a limit was reached. Source: Client record U26/U42; Failure audit, Reconsideration.

## 11. How much requesting work stops when a Jury case is blocked?

**A — The entire requesting task.** How it works: hold all work in that task until the case is cleared. Pros: a simple containment boundary. Cons: independent work also waits. Fixes: make the hold and its release condition visible. Source: Failure audit, Scope of a hold.

**B — Only work dependent on the blocked decision (Recommended).** How it works: hold affected actions; continue separately authorized, demonstrably independent work. Pros: preserves progress without treating the blocked decision as settled. Cons: a missed dependency could permit unsafe continuation. Fixes: record dependencies; uncertain dependence remains held until checked. Source: Failure audit, Scope of a hold; Client record U45.

## 12. Who settles competing claims to successor ownership?

**A — You settle every conflict.** How it works: hold the disputed action and present the ownership evidence to you. Pros: no agent adjudicates a disputed transfer. Cons: even clerical conflicts need your attention. Fixes: retain the prior valid owner and assemble the evidence before escalating. Source: Client record U43/U45; Succession research.

**B — Recorded transfers settle clear cases; you settle genuine disputes (Recommended).** How it works: use verified assignment/transfer records when they identify one authorized owner; escalate contradictory or missing authority. Pros: handles clear succession without inventing authority. Cons: a stale record could name the wrong owner. Fixes: check record freshness and current assignment; uncertainty blocks the affected case. Source: Client record U43/U45; Succession research.

## 13. May a coordinator initiate another Jury for a subproblem?

**A — Within a separately approved allowance.** How it works: a coordinator can open a linked case only where its scope and resources were expressly preapproved. Jurors cannot launch panels themselves. Pros: can separate genuinely independent subproblems. Cons: nested cases can multiply work. Fixes: track parent/child ownership and allowance; prohibit recursive expansion beyond authorization. Source: Failure audit, Nested help; Client record R06.

**B — Only after your case-specific approval (Recommended).** How it works: request your approval before any additional linked Jury; ordinary permitted source research does not create another panel. Pros: keeps the initial council and spending scope clear. Cons: may delay a useful split. Fixes: propose the exact subquestion, benefit and cost before asking. Source: Failure audit, Nested help; Client record R06.

## 14. What can be reused from an earlier case?

**A — Reuse an unchanged case's recommendation after rechecking its basis.** How it works: explicitly label the returned result as reused, verify the same question/requirements/evidence, and retain the original three assessments. Pros: avoids rerunning an identical case. Cons: apparent sameness can conceal changed conditions. Fixes: reject reuse on uncertainty or relevant change; never describe old votes as newly obtained. Source: Reliability research, AWS; Failure audit, Changed work.

**B — Reuse research; obtain fresh assessments for a new recommendation (Recommended).** How it works: retrieve still-valid sources and history, then collect the required independent current assessments. Pros: distinguishes reused evidence from current judgment. Cons: repeats model work on genuinely unchanged cases. Fixes: avoid duplicate case creation and reuse the pending case record where it is the same work. Source: Jury protocol, Step 7; Client record U17/U26; Failure audit, Changed work.

## 15. How should evidence be loaded into juror context?

**A — Full relevant evidence packet up front.** How it works: provide the same required rules and relevant source material to each seat before assessment. Pros: initial evidence is directly visible. Cons: large packets can consume context or bury decisive facts. Fixes: remove irrelevant/duplicate material without removing requirements or source access. Source: Jury protocol, Steps 2/4; Client record R06.

**B — Required core plus verified source retrieval (Recommended).** How it works: provide the same mandatory rules, question and criteria, with permitted original evidence retrieved as needed. Pros: limits repeated loading while preserving access. Cons: a needed source may be omitted or unavailable. Fixes: verify retrieval, preserve source requests, and hold unsupported conclusions; do not assume a link was read. Source: Client record R06; Failure audit, Evidence unavailable/Brief quality.

## Research and later decisions, not questions Jackson must answer as facts

Actual models/account allowances, a model-selectable Glean route, caller surfaces and hook coverage, company access/retention requirements, exact reuse mechanisms, measured budgets/deadlines, framework need and the actual formal-review runner remain agent research. Present a sourced proposal once established; no missing fact is delegated to Jackson by this packet. Questions dependent on those findings remain named research dependencies rather than speculative client choices. Source: SPEC.md open choices; SUCCESSION-RESEARCH.md; RELIABILITY-RESEARCH.md. ˢʳᶜ

Interview-derived exact DoDs, permitted trial cases, module boundaries, implementation plan and activation still need concrete proposals and their applicable approvals. Selecting policy options here does not approve those later artifacts or imply their review is complete. All future questions discovered from these answers must be recorded, not silently answered by an agent. Source: U09/U11/U49 and SPEC.md stage boundaries. ˢʳᶜ
