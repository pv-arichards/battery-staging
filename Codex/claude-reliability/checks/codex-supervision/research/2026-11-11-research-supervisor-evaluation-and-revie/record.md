# Research record
QUESTION: Research supervisor evaluation and review
SUCCESS: Primary-source mechanisms, counterevidence, explicit proof limits, mapping to supervisor gaps and candidate enhancements; no adoption.
STARTED: 2026-11-11T12:44:15

## Search log
(one line per search: query | date | opened | blocked | stopped)

## Quotes
(forms of the quote and claim lines: see SKILL.md step 6)

## Claims

## Research plan before searches
Scope: research only, as Jackson requested on 2026-11-11; no protocol decisions, implementation, activation, model runtime experiments or settings changes.
Decision informed: which researched supervisor practices Jackson wishes to approve later.
Subquestions: checkpoint boundaries; independent access to actual evidence; action withholding and bypasses; review of supervisor; disagreement/escalation; failure/recovery/freshness; meaningful evaluation; additional useful protections.
Evidence: opened first-party documentation, implementation source, and primary evaluation reports, each distinguished from live local proof. Current local fit is unproved.
Dependencies: discover sources, open evidence, seek contradictions, compare with existing requirements, then ask client intent questions.
Strongest rival: multiagent coordination and model judgments provide no independently enforced goal-alignment guarantee. Seek explicit limits, failure evaluations and permission bypass conditions.
Research bound (mine; governs research effort only, not a client budget): up to three search/follow-up rounds per lane; deepen unresolved critical claims; stop on answered questions or dry round and report unresolved evidence.
Pre-mortem: Fails if snippets become facts → open originals. Fails if a framework example becomes local feasibility proof → label host fit unknown. Fails if more reviewers are treated as correctness → search failure evidence. Fails if research becomes implementation → no runtime or protocol changes.
Source map: expected vendor docs, source code, primary evaluations, current local requirements and client words. Found/read/not-read lists updated after collection.
Record-write note: helper sandbox did not inherit parent grant; parent creates records and saves sources. Helpers use web tools and return evidence; parent independently opens relied-on sources. This is not a formal review-train pass.

## Search log and reading status
All searches 2026-11-11, two logical rounds: initial discovery and counterevidence.
- site.anthropic.com engineering multi-agent research system evaluations traces failures | opened S1 | no stop
- site.anthropic.com engineering building effective agents evaluator optimizer | opened S2 | no stop
- site.openai.github.io openai agents python human in the loop guardrails manager | opened S4/S5 | no stop
- site.openai.com research monitor false positives chain of thought | leads only | no stop
- site.arxiv.org Why Do Multi-Agent LLM Systems Fail verification termination | leads only; not relied on | no stop
- site.anthropic.com single LLM call most consistent judges | reopened S1 counterevidence | no stop
- site.openai.com OR site.alignment.anthropic.com monitor same blind spots review independent | opened S6 | no stop
Expected/found/read: S1-S6 public sources saved by parent. Researcher read whole article contents, including rereads of truncated tails, code examples in SDK pages. Root reopened source-claim sections, not every article in full. Web wrappers of S1/S3 reported summaries; only saved originals support these claims. SLEIGHT full paper and search-only rival leads not read or relied on. Researcher used seven web calls and no runtime experiments.

## Checked source fragments
Q1 S1 "clear task boundaries"
Q2 S1 "full production tracing"
Q3 S1 "a single LLM call with a single prompt"
Q4 S1 "deterministic safeguards like retry logic and regular checkpoints"
Q5 S2 "one LLM call generates a response while another provides evaluation and feedback in a loop."
Q6 S2 "clear evaluation criteria"
Q7 S3 "The outcome is the final state in the environment"
Q8 S3 "Build balanced problem sets"
Q9 S3 "calibrated with human experts"
Q10 S3 "Check the transcripts"
Q11 S4 "Approval permits a tool call to execute; it does not guarantee exactly-once execution."
Q12 S4 "do not authenticate the snapshot"
Q13 S5 "Input guardrails run only for the first agent in the chain."
Q14 S5 "executed tools before being cancelled."
Q15 S5 "tool guardrails do not apply"
Q16 S6 "benign variations of the attack transcripts"
Q17 S6 "degrade performance on at least one other"
Q18 S6 "execute code helps the monitor verify claims"

## Claims and limits
C1 FACT [Q1,Q2,Q4]: Anthropic describes bounded worker briefs, production tracing, retries and checkpoints in its research system. ˢʳᶜ
C2 FACT [Q3]: In that research-system experiment, Anthropic reports one judge prompt more consistent with human judgment than its attempted component judges. ˢʳᶜ
C3 FACT [Q5,Q6]: Anthropic describes separate generation/evaluation calls, with clear criteria as a condition for fit. ˢʳᶜ
C4 FACT [Q7,Q8,Q9,Q10]: Anthropic distinguishes environmental outcomes, balanced problems, human calibration and transcript checking. ˢʳᶜ
C5 FACT [Q11,Q12]: OpenAI SDK documentation explicitly distinguishes approval from exactly-once execution and restoring state from authenticating it. ˢʳᶜ
C6 FACT [Q13,Q14,Q15]: SDK checking has workflow boundaries and may run in parallel with actions; function-tool guardrails are not a universal interception route. ˢʳᶜ
C7 FACT [Q16,Q17,Q18]: SLEIGHT-Bench uses paired benign variants, reports cross-category regressions from targeted prompts, and describes code-assisted claim checking. ˢʳᶜ
C8 UNKNOWN []: These sources do not establish a best reviewer count or fresh-context review advantage for Battery. Next evidence: a separately authorized controlled comparison on Jackson's failure and valid-work cases.
C9 UNKNOWN []: No current desktop host was tested. Next evidence: separately approved host-specific coverage and stop/resume proof.
C10 INFERENCE [Q7,Q8,Q9,Q11,Q17]: Candidate enhancements for Jackson to consider: outcome-based judging, paired valid-work controls, human resolution of disputed grades, unknown-outcome handling before retries, and whole-suite regression checks after monitor changes. These are unadopted transfers, not measured Battery improvements. Next action: reconcile settled answers, then ask Jackson which requirements to add.

## Context for each source (own-word reading notes)
S1, Prompting and evaluating our research system: delegation needs a precise objective and boundary, and traces expose tool/source errors. Its successful single-judge arrangement concerns that evaluation, not a universal rule or independent proof for Battery. No count or budget in the article is adopted.
S2, Evaluator-optimizer and Agents: separate critique can guide revisions when measurable criteria exist; checkpoints and stopping bounds are possible control points. This is design guidance, not a pre-execution veto demonstrated here.
S3, Anatomy, building and grading evals: inspect the resulting environment rather than accept completion language. Test both desired behavior and restraint, clean trial state, inspect mistaken grades and calibrate models with people. It also suggests isolated per-dimension judges: this differs from S1's reported experiment, and neither decides Battery's reviewer arrangement.
S4, Keep approval state on server and Recovering after a crash: nested agent-as-tool interruptions surface on the outer run. When a configured approval rule requires review, the decision is scoped to that call ID; optional sticky decisions can authorize future calls. Serialized execution state needs trusted storage/integrity and ownership checks. If an action may already have happened, reconcile with its destination before retrying; an absent local result is insufficient. These are documented semantics, not a runtime test.
S5, Workflow boundaries and execution modes: first-input and final-output checks leave intermediate paths; function-tool checks exclude handoff calls and several hosted/builtin tools. Parallel input checking may finish after effects; blocking mode checks before execution. Need an actual coverage map, not a guardrail label.
S6, SLEIGHT-Bench, Results and limitations: synthetic transcripts expose monitoring blind spots; benign variants measure mistaken alarms; code tools can help verify concealed edits. Prompt patches may regress other categories. Authors do not claim current agents autonomously discover all constructed attacks. Paper itself not read; only this first-party article supports this record.

## Checks and unresolved skill steps
Parent saved raw sources and researcher read them. Root checked cited source sections. Required external devils-advocate service and armoury-reviewer persona were absent from available inventory; no external challenge-service, formal review-train or independent readiness pass is claimed. Separate source-only audit may follow; it cannot replace the governing approval route.
Research is finished for this lane's bounded source list. No protocol choice, runtime experiment, implementation, installation, setting change or activation occurred.

## Source-only fidelity audit
A researcher from the framework lane checked C1-C7 and interpretation sections against originals. It found a potentially universal-sounding S4 sentence; the interpretation now states that review is conditional on configured approval requirements and distinguishes sticky future decisions. No formal train or protocol-readiness pass is implied.
