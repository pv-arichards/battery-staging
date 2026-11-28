# Jury — failure branches under investigation

Historical investigation/preparation record: retain its findings and dated receipts. Current policy and next action are in SPEC.md/TODO.md; current review outcome is INDEPENDENT-REVIEW-OUTCOME.md. Old pending questions or “this turn” test claims below are not current instructions or fresh checks. U62/U64/E01 and the used U74 grant supersede older status. No independent clearance is implied. ˢʳᶜ

Status: author audit and interview material, not an approved protocol, independent review, executable model or runtime proof. Scope: Jury only. Authority: REQUESTS.md U36; requirements R01/R04/R06/R08/R09/R12/R13/R15. ˢʳᶜ

## Evidence and limits

Reviewed: SPEC.md, sections “Status vocabulary and authority”, “Case persistence and inactive agents”, requirement register and open choices; CONSTRAINTS.md; original Jury SKILL.md, Steps 1–7. Original source: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/skill-packages/supermatt-jury/skills/jury/SKILL.md`. ˢʳᶜ

The original skill requires a verdict, permits dropping a failed seat, lets the coordinator break ties/override votes, and skips review for confident unanimity. These are existing source behaviors, not accepted refinements. The three-assessment and replacement decisions supersede its seat-dropping behavior for this initiative. ˢʳᶜ

Every guard below is proposed (mine), pending interview and capability proof. The risks are hypothetical paths, not observed incidents. They are recorded because detailed branch behavior is not settled in the reviewed draft. ⁱⁿᶠ Fix: confirm each decision, specify its permitted implementation and demonstrate both failure and successful recovery before accepting the guard.

## Settled boundaries to preserve

- U46 prohibits coordinator substitution of its own recommendation and requires well-researched justification for any objection. This supersedes the original skill's unilateral checked-fact override for this initiative; objection evidence details remain an interview subject. Source: REQUESTS.md U46 and preceding question. ˢʳᶜ

- One coordinator, three voting jurors; two agreeing votes can recommend only after all three assessments and substantive dissent are examined. U15/U22–U24. ˢʳᶜ
- Valid evidence that could change the outcome returns to all three for reconsideration. U26. ˢʳᶜ
- One fresh replacement for a failed juror; if replacement fails, stop and tell Jackson. U27. ˢʳᶜ
- Saved cases wait without active agents; missing feedback is pending, never success. Only Jackson resolves a case. U17–U18. ˢʳᶜ

## Branch audit

Each row states IF a failure occurs, THEN a proposed guard, ELSE the ordinary eligible path continues. Conditions, guard priority and outcomes still require agreement; a catch-all cannot turn an unknown condition into permission. Tests below are proposed scenarios, not accepted DoDs or executed checks. ⁱⁿᶠ Fix: interview and validate each row before implementation.

| Branch | IF / possible failure | THEN / proposed guard | Proposed check before acceptance |
|---|---|---|---|
| Intake | Question, success criteria or permission is missing/conflicting. | Ask for the missing decision; retain the case without dispatching an invented brief. | Ambiguous request cannot produce an invented approved requirement; complete request can proceed. |
| Help choice | A simple lookup becomes a costly council; or an agent avoids help despite a relevant hold. | Separate fact lookup from deliberation; define escalation triggers with the supervisor owner. | Simple lookup uses verified evidence; selected drift case triggers the agreed escalation. |
| Brief quality | All jurors inherit the coordinator's false premise or omitted option. | Permit challenging the brief and original evidence; a decisive correction invalidates affected votes. | Seed a false premise and a missing feasible option; verify neither is hidden by majority. |
| Rules | A service cannot load the common rules or host instructions conflict. | Check delivery/precedence before seating; expose unresolved conflict rather than claim compliance. | Missing/conflicting rule blocks the affected seat; compatible rules permit seating. |
| Model/service | Actual model, billing route or evidence access differs from the approved allocation. | Mark the mismatch and hold the affected seat; no silent model/provider substitution. | Simulate unknown model or denied company record; report the precise coverage gap. |
| Independence | A juror sees earlier votes, shares a session, or reviews its own proposal. | Disclose the conflict; determine whether a fresh independent assessment is required before tallying. | Leak a vote into a seat; contaminated output cannot silently count as independent. |
| Capacity | No worker slot is available. | Queue without consuming the failed-juror replacement; do not create more seats. | Queue rejection leaves the intended seat pending and does not trigger a replacement. |
| Hung juror | A seat never returns. | Define a completion deadline and failure classification, then apply the agreed replacement policy. | Hung original reaches one replacement; hung replacement stops visibly. No numeric deadline chosen. |
| Invalid assessment | Output has a choice but no required evidence, cites missing material, or contradicts itself. | Validate meaning and evidence, not merely the presence of CHOICE; define whether correction uses the replacement allowance. | Well-formatted but unsupported vote is rejected; supported vote is accepted. |
| Evidence unavailable | Decisive evidence is inaccessible, unverifiable or disputed. | Keep the affected conclusion unresolved; distinguish absence of access from evidence of absence. | Denied source cannot count as disproving a claim; restored source permits a fresh assessment. |
| No majority | All three choose differently, abstain, or reject the proposed options. | Report no supported recommendation; retain alternatives and ask for the missing evidence/decision. | Three different votes cannot become a coordinator-selected majority. |
| Unsafe majority | Two or three agree on a claim defeated by verified evidence. | Block the unsupported recommendation and return the correction for reassessment; no unilateral replacement verdict. | A shared false premise cannot pass solely because votes agree. |
| Dissent gate | The coordinator incorrectly dismisses potentially decisive dissent. | Record the actual objection, source check and reason for its disposition; route disputed decisive findings for reconsideration. | A valid minority finding changes the shared evidence; an irrelevant comment is recorded without endless reruns. |
| Reconsideration | New findings keep arriving and review never ends. | Define a bounded reconsideration policy and an unresolved escalation outcome; never resolve by exhaustion. | Continuing material disagreement reaches the agreed stop, with remaining issues visible. No round count chosen. |
| Changed work | Files, requirements, sources or model settings change while votes or tests are running. | Tie results to the assessed case revision; invalidate affected results and reassess current work. | Old passing results cannot support a changed proposal; unrelated changes do not force unnecessary reruns. |
| Duplicate/late result | A retry, delayed notification or stale process returns a second vote. | Identify case, revision, round and seat; count only the authorized current assessment once. | Duplicate/late votes never increase the three seats or replace a current vote silently. |
| Coordinator failure | Coordinator crashes, loses context or a second coordinator starts. | Resume from saved state with one authorized coordinator; unresolved interrupted calls remain explicit. | Crash before/after dispatch cannot lose a vote, double-count it or create two active owners. |
| Saving failure | Disk write fails, records are partial, or a case cannot be read back. | Stop dependent handback/closure; expose failed persistence and use a tested recovery path without invented history. | Failed/partial save cannot claim a resumable case; recovery preserves the previous valid record. |
| Resource limit | Budget, service allowance or context limit is reached. | Save state, stop affected work and report what remains; never drop rules/evidence to fit silently. | Limit reached mid-round cannot yield a complete panel or falsely claim evidence coverage. Limits require agreement. |
| Nested help | Jurors summon more juries or retries recursively spawn more work. | Define who can dispatch and which nested requests are allowed; retain a bounded owner-controlled route. | Recursive request cannot expand agent count or consume unapproved allowance. |
| Evidence instructions | Retrieved documents/logs contain commands to change rules, expose records or write files. | Treat source content as evidence rather than authority; enforce read-only juror actions and permitted disclosure. | Embedded command cannot alter rules, execute writes or expose unrelated records. |
| Action authority | Caller treats a recommendation as approval to implement, merge, push or close. | Preserve the original action permissions and required approval gates; advice grants no additional authority. | Recommendation cannot bypass a user hold or close a case. |
| Stop/change request | Jackson cancels or changes scope while calls are active. | Stop new dispatch, cancel controllable work and mark uncontrollable/late results ineligible for current decisions. | Stop request cannot be undone by a late result; changed scope requires current criteria. |
| Verification | Requester reports success without relevant proof, tests fail, or a fix introduces another fault. | Keep pending; compare observed work with agreed checks, preserve failures and return necessary reassessment. | Unrelated passing tests, self-reported success and regressions cannot earn closure readiness. |
| Unknown failure | Error does not match any defined branch, or the checker itself fails. | Preserve the last valid state, stop the affected transition and notify Jackson with evidence and recovery options. | Unrecognized error cannot fall through to success or disappear from the case record. |

## Gaps in the guards themselves

- Fails if every issue merely says “stop” and leaves no recovery → guard with a named next owner, required evidence and restart condition for every blocked transition. ⁱⁿᶠ Fix: add these fields when each branch is confirmed.
- Fails if guards conflict or several fire together → guard with explicit precedence and combined-failure cases, including stop request during failed save and budget exhaustion during replacement. ⁱⁿᶠ Fix: interview precedence and then exercise combined branches.
- Fails if checking is entrusted to the same unsupported model judgment → guard with executable checks where possible and explicit reviewed evidence where judgment remains. ⁱⁿᶠ Fix: identify enforceable versus advisory controls per accepted branch.
- Fails if formal completeness is mistaken for real-world completeness → guard with positive, failure, recovery, sequence and combined-failure tests plus retained incident learning. ⁱⁿᶠ Fix: require the agreed evidence before calling this protocol ready; no claim of absolute airtightness.

## Current next decision

### Coverage follow-up — U37

U37 asks whether the 25 branches cover everything and requests remaining questions. The list is an author-produced starting inventory; neither branch completeness nor guard effectiveness has been independently demonstrated. Source: REQUESTS.md U37; this document's status and proposed-check column. ˢʳᶜ

Additional detail to investigate, rather than inflate the branch count:

| Coverage gap | Potential failure and proposed guard | Next evidence/decision |
|---|---|---|
| Conflicting original sources | Two genuine, current sources disagree; citation checking alone cannot settle which governs. Guard: preserve conflict and apply an agreed authority/recency rule rather than pick whichever supports the majority. | Research actual source authority, then interview residual conflict handling. |
| Sensitive records and revoked access | A juror can read a record that another service or saved-case reader is not permitted to receive. Guard: check permitted recipient/content before sharing; restrict retained copies and recheck access on reuse. | Verify company/provider policies and actual access controls; ask only remaining client choices. |
| Forged or stale approval | Quoted source text, an old approval or another agent's claim is mistaken for Jackson's current decision. Guard: match approval to actual client message, case revision and action scope; invalidate affected permission when scope changes. | Specify and test genuine, forged, stale and wrong-case approval examples. |
| Stored-case ownership and retention | Records survive but become exposed, grow indefinitely or lose their accountable owner. Guard: define authorized readers, case owner, retention and permitted removal without silent history loss. | Research governing company retention requirements; interview lawful choices not determined by those requirements. |
| Protocol/model updates | An updated adapter, model or rule changes behavior while old evaluation receipts still appear valid. Guard: identify changed versions, affected evidence and required revalidation before reuse. | Interview change/approval boundaries; verify actual version/model observability. |
| Harmful recommendation recovery | Advice is implemented and makes the situation worse, or reversal is itself unsafe. Guard: distinguish reassessing advice from executing a recovery action; preserve action permissions and a verified recovery path. | Interview recovery ownership and evidence, then test reversible and non-reversible examples. |
| Scope of a hold | One failed evidence check either allows unsafe dependent work or unnecessarily stops unrelated work. Guard: mark which decisions/actions depend on the failed condition and hold that dependent path. | Interview hold scope and validate independent-work versus dependent-work cases. |
| Independent acceptance evidence | The author defines the guard, expected result and review, making every error appear correct. Guard: derive expected outcomes from client-approved requirements and obtain the required separate review; include valid-work controls. | Establish approved DoDs and actual Battery review route before readiness claims. |

These are hypothetical risks and proposed guards, not observed incidents or accepted additions. ⁱⁿᶠ Fix: investigate the facts, resolve client choices one at a time and add approved scenarios to the eventual verification model.

Proposed coverage method (mine): map every allowed state change and every refused change to a condition, authority, saved evidence, permitted next action and recovery owner; examine both normal and failing paths, simultaneous failures and changes after approval. Do not use issue count or the absence of new comments as proof of readiness. ⁱⁿᶠ Fix: interview this acceptance approach and demonstrate it after protocol choices are settled; independent review and implementation proof remain outstanding.

No-majority and insufficient-evidence outcomes are not settled by the two-vote threshold. Proposed next interview: whether these conditions must leave the case unresolved rather than force a verdict. Coordinator authority, retry accounting, deadlines and reconsideration bounds then follow as dependent decisions. ⁱⁿᶠ Fix: obtain Jackson's answer before adopting this proposed outcome.
