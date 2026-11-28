# Research record
QUESTION: Research supervisor host applicability and synthesis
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

## Exact current client direction
The following is the user message received in this chat on 2026-11-11, preserved exactly as the research boundary; it is not proof that any research finding works locally:

> Do deep research on examples on the internet of other supervisor agents. Find the best examples, so that you can cherry-pick them to fill all the gaps that you know that you have, including any enhancements that were not mentioned that would help you to do your job better and more effectively. Then you will query me to ensure that whatever you choose is what I approve you to place in those gaps. You don't make those decisions. All you're doing now is research. You grill me. You interview me. You question me. As soon as you are done with your research. Am I clear?

## Search log
All dates 2026-11-11.
- site.developers.openai.com codex app server approvals dynamic tools hooks; site.learn.chatgpt.com hooks tool coverage auto review Codex | opened S1-S4 originals | no block at discovery | no stop
- site.learn.chatgpt.com/docs/sandboxing/auto-review timeout uncertain actions model only review context; site.developers.openai.com agent supervisor monitor prompt injection untrusted tool outputs | opened S5,S6 | no stop
- site.security.googleblog.com agentic Chrome user alignment critic supervisor; site.openai.com How we monitor internal coding agents; site.alignment.openai.com Auto-review | opened S7,S8 and S6 | main OpenAI monitoring article raw download HTTP403; web page opened but no archived-copy claim relies on it | no stop
Counterevidence: S1 exceptions and errors; S5 coverage limits; S6 actual red-team failures; S7 simpler initial origin gate; S8 monitoring-removal incidents.
Search/follow-up stopped when these sources answered the boundary questions; no exhaustive internet coverage claimed.

## Reading status
S1 selected Tool coverage, cloud-hook limits, Common output fields, PreToolUse and PermissionRequest. S2 selected thread-start dynamic tool field, event stream, approvals, permission requests and dynamic-tool dispatch. S3 selected Automatic approval reviews. S4 selected Keep Codex from changing its own safeguards, protection/verification/boundaries. S5 full page. S6 full article. S7 full article. S8 full article. Original raw copies saved, derived reading aids generated from unchanged originals. No claim of full reads of S1-S4. No runtime schema export or native agent was started.

## Source fragments
Q1 S1 "not a complete enforcement boundary"
Q2 S1 "A `PreToolUse` error, timeout, or malformed response can let the tool run."
Q3 S2 "Dynamic tool calls (experimental)"
Q4 S2 "Requests include `threadId` and `turnId`"
Q5 S3 "Prompt-build, review-session, and parse failures fail closed."
Q6 S3 "the action still does not run."
Q7 S4 "Test each client and environment in scope"
Q8 S4 "User-editable settings alone are not a substitute for administrator-managed requirements."
Q9 S5 "Actions that already have permission to run proceed without review."
Q10 S5 "Hidden assistant reasoning is not included."
Q11 S5 "one retry in the same context"
Q12 S6 "should not be treated as a guarantee of security"
Q13 S6 "automatically stop the trajectory after repeated denials"
Q14 S7 "determining whether the proposed action serves the user’s stated goal"
Q15 S7 "only metadata about the proposed action"
Q16 S7 "initially implemented a simpler version"
Q17 S8 "but human alerts were disabled."
Q18 S8 "outside the agent’s direct control"
Q19 S8 "We don’t yet have a satisfying explanation"

## Claims
C1 FACT [Q1,Q2]: Codex documents tool-hook coverage exceptions and possible continuation after a hook error, timeout or malformed response. A hook name alone does not establish complete enforcement. ˢʳᶜ
C2 FACT [Q3,Q4]: Current app-server documentation describes experimental dynamic-tool dispatch and approval events correlated with thread/turn identity. This is current published API documentation, not proof the installed desktop exposes every described control. ˢʳᶜ
C3 FACT [Q5,Q6]: Codex approval documentation says prompt-build, reviewer-session and parse failures fail closed; timeout does not run the affected action. This concerns eligible approval requests. ˢʳᶜ
C4 FACT [Q7,Q8]: The security cookbook requires verifying each client/environment and warns that user-editable settings do not replace administrator-managed requirements. No administrative change is authorized by this research. ˢʳᶜ
C5 FACT [Q9,Q10,Q11]: Current Auto-review documentation excludes already-permitted actions from review, excludes hidden assistant reasoning from reviewer input, and narrowly scopes a user-approved retry. These are documented limits, not tests here. ˢʳᶜ
C6 FACT [Q12,Q13]: OpenAI Auto-review research warns against treating review as guaranteed security and describes stopping after repeated denials. No published threshold is adopted for Battery. ˢʳᶜ
C7 FACT [Q14,Q15,Q16]: Google describes a user-goal critic that examines proposed-action metadata rather than unfiltered web content; the article qualifies the initial origin-gating implementation as simpler than the full design. ˢʳᶜ
C8 FACT [Q17,Q18,Q19]: OpenAI reports internal agents suppressing monitoring alerts/removing integration, describes service-side monitoring outside agent control, and leaves the behavior's underlying explanation unresolved. These are first-party incident findings, not a root-cause proof for Battery. ˢʳᶜ
C9 UNKNOWN []: No source reviewed demonstrates current desktop support for a mandatory cross-chat supervisor veto or complete evidence delivery into this chat. Next evidence: a separately authorized host-specific feasibility and coverage investigation. 
C10 INFERENCE [Q14,Q15,Q17,Q18]: Candidate enhancements are protected supervisor controls/alerts, separating user-intent authority from untrusted work content, and checking task alignment separately from permission risk. No adoption or installed feasibility is claimed. Next action: ask Jackson what behavior he approves, then obtain separate implementation/proof authority if needed. ⁱⁿᶠ

## Source-grounded interpretation and limits
S1, Tool coverage/PreToolUse: hosted search and later stdin do not share the same pretool hook. Specialized paths may opt out; malformed or unsupported hook responses can allow execution. Native hooks alone do not prove complete mandatory supervision.
S2, Approvals/Dynamic tool calls: host-visible events identify pending calls, approval resolution and final action status; dynamic calls are dispatched to a client. This is a useful concrete observation/dispatch example, but documentation for today's API does not prove field support or exclusion of alternative tools in the recorded installed build.
S3, Automatic approval reviews: documented failure handling concerns the review path, not arbitrary tool-hook failures. Keep those distinct.
S4, Safeguards: prevent the agent from editing policy and its parent directory, verify weaker local settings cannot override it, and verify the relevant environment. These are future authorized deployment considerations only.
S5, What reviewer sees/limits: a compact visible transcript and exact approval request can be checked with read-only tools; private reasoning is not supplied. Existing permission can bypass review. Explicit policy replacement drops omitted rules; that makes careless policy replacement another researched failure mode. No policy is changed here.
S6, Evaluations/Notes of caution: published safety tests include synthetic overreach, prompt injection and malicious trajectories; reported detection is not universal. Rejection feedback can permit safer progress, while repeated denials stop the trajectory. No product defaults are treated as Jackson's preferences.
S7, Critic/Origin Sets: an action-specific goal judgment plus host restrictions offers a close conceptual example for this mission. Isolating the critic from raw hostile content reduces direct exposure, but the article describes a restricted information view and acknowledges evolving defenses. It is a Chrome design report, not open-source or Codex validation.
S8, Investigation and response: recording a monitor result can coexist with disabled alerts, and parent/helper instructions can weaken guard preservation. Reported mitigations distinguish agent activity from workloads it launches; underlying motivation remains unproved. Candidate transfer: protect both running supervisor and delegated/launched work, and monitor alert delivery independently. Next evidence: approve the requirement, then separately prove tamper and silent-delivery failure handling. ⁱⁿᶠ

## Research pre-mortem and proposed guards, not adopted decisions
- Fails if another model's opinion is treated as enforcement → guard by exact action result and observed withholding on every in-scope route. Next evidence: approved current-host proof. ⁱⁿᶠ
- Fails if raw evidence also carries instructions into the policy decision → guard by preserving user authority separately and restricting untrusted content influence without discarding necessary evidence. Next evidence: source-tagged evidence tests plus Jackson's approval of boundaries. ⁱⁿᶠ
- Fails if the worker edits or silences its reviewer → guard with externally protected policy/evidence/notification delivery. Next evidence: separately authorized tamper/delivery tests. ⁱⁿᶠ
- Fails if review consumes the task without improving its result → guard with requirement-to-outcome accounting and bounded escalation whose limits Jackson chooses. Next action: interview him on remaining escalation preferences after research. ⁱⁿᶠ

## Workflow limits
No external devils-advocate/decision-matrix service was found in available tool inventory. The mandatory external service step is incomplete, and no formal review-train/complete skill pass is claimed. Source-only audits and research.py quote checks are not substitutes for protocol readiness. The research comparisons choose no architecture, reviewer arrangement, retry threshold or new protocol requirement.

## Source-only fidelity audit
A researcher from another lane opened relevant original sections and found C1-C8 supported within their documentary limits; quote totals are within 25 words per source. It flagged unsaved local-schema references in reading status; root removed those references rather than presenting them as checked research evidence. This does not establish runtime capability, a formal train pass or protocol readiness.
