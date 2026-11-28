# Codex review instructions

**Procedure draft — current source checking and operating prerequisites remain open.** This adapts the existing Battery review instructions for Codex. A bounded historical internal writing review checked this draft using the adapted internal sequence under a one-use exception; that event does not prove complete source fidelity, full train use or general approved use. Current check/hold status is in `SESSION-DODS.md` and `SPEC.md`; no automatic Claude safeguard is claimed to work in Codex. Source: exact `REVIEW-REQUEST.md` action/authorization; native internal-result call/output `call_5b1149b3d21444148772a4ee41599b18`; current source-check and authority records. ˢʳᶜ

Use this procedure for finished code, writing, plans, research or agent instructions that are about to be claimed complete. The ordinary entry begins with exhaustive discovery; the outside-review repair entry uses the established outside findings instead. Source: original train description; tree-shake “Orders”; runner `roundJobs`, `ingestOutside`. This draft is not itself final approval to invoke a review. ˢʳᶜ

## Establish the review contract

1. Read the current work specification and applicable rules. Save Jackson's request exactly as given and the completion checks he approved, with the records showing his approval. Ask only about a genuinely missing decision after searching his saved answers. A review cannot approve work against an agent's unapproved replacement checklist. Source: original train, “Stations, in order,” contract station; historical workflow state, done-list item; Battery “You are never the client.” ˢʳᶜ

2. Identify one target file using its absolute path and current contents. Record related files needed to understand it, the allowed work folder, and whether the work is code that can be checked by a command or writing. For several target files, retain the existing approved piece-list and separate-run requirements. Reading a related file does not make it another target. Source: train, self-review station and “Big work in pieces”; runner `checkArgs`, `checkOneFile`, `checkWorkFiles`. ˢʳᶜ

3. Record the review identity, the current target state, permissions, required checks and limits before starting. Separate permission to read, permission to change files, permission to run a particular command and permission to send work outside this chat. The original train uses a review identity and a train identity; preserve their connection. Source: train contract, self-review, outside-review and approval stations; tree-shake “Orders”; runner `checkArgs`. ˢʳᶜ

4. Record the points and the resulting helper assignments when the shared Battery rules supply them. Use the existing owner's approved rule; this document selects no point scale, AI setting or helper-count formula. The original source defaults are 40 helper calls and 4,000 target lines at the start; a higher cap requires Jackson's approval, and retry calls count. Before any size-cap, piece-count or helper-dispatch decision, run a fresh `wc -l` on the absolute target path and retain its actual output with the target identity. Use that measured nonnegative whole-number count; the original runner trusts supplied `lines` and does not measure files. Count each normalized absolute path once toward the starting-line cap. Retain the source limits and their counting rules rather than silently replace them with a new formula. An intake-only helper exception does not authorize a formal review. Source: SPEC, “Helper choices from points,” “Recovered shared points and completion decisions”; tree-shake “Orders”; runner `checkArgs`. ˢʳᶜ

During a run, the caller and anyone outside its authorized repair assignments must leave the target unchanged. Only the run’s permitted repairs may change it, with the sequential changes and rechecks below. If an outside edit breaks this freeze, stop dependent review progression, record the changed state, invalidate affected coverage/findings/check proof and reopen the affected review against the current bytes before relying on a verdict. A final hash alone cannot establish which version each helper read. This carries the original caller freeze and existing evidence-invalidation rule; it creates no automatic file lock. Source: tree-shake “Orders,” step 5; train approval station; runner `runFix`, `afterGate`. ˢʳᶜ

The contract is ready for use only when its required inputs and permissions are present. Missing information remains named as missing; do not manufacture an approval, check result or review identity. Source: runner `checkArgs`; train contract/approval stations and Battery verification rules. ˢʳᶜ

## Prepare the exhaustive first pass

5. Before code-review assignments, complete the applicable independent QA described under “Apply the adopted quality checks to the work being reviewed,” with its actual authority and evidence. Using that fresh measured count, divide the single target into pieces covering the whole file. Before dispatch, open tree-shake `reference/inputs.md` and runner “pieces” / `rangeJobs`: the original split width is `Math.max(50, pieceLines || 300)` (default 300; minimum 50); each distinct starting path contributes `Math.max(1, Math.ceil(lines / width))` pieces. Over the line cap or more than 200 starting pieces returns BLOCKED before any helper call. Retain the original range bounds, last-piece-to-end handling and touching/overlapping later-range merge/split rules; the 200-piece guard applies to starting pieces only. Record each piece and the separate whole-work assignments below. Give each reviewer the exact request, work kind, its reading assignment, applicable rules and any actual current check output. Run only an already-authorized check; a failed check and a check that did not run are different outcomes. Sources: adopted QA sequence; runner `roundJobs`, `finderPrompt`, `startRoundCheck`, `noteRoundCheck`; tree-shake “Orders.” ˢʳᶜ

Each piece receives all five checks:

| Check | Review question |
|---|---|
| Correctness | Does it do what it claims? |
| Readability | Can another reader follow it? |
| Fit | Does it fit the rest of the system? |
| Security | Can it be misused or leak information? |
| Waste | Can it be needlessly slow or wasteful? |

Source: runner `FIVE_AREAS`. The labels are plain-language wording of the existing checks, not additional acceptance standards. ˢʳᶜ

Separate whole-work assignments check:

| Assignment | Required reading and result |
|---|---|
| Request | Check every part of the request against the work; identify missing work and additions that do not belong. |
| Contradictions | Search the applicable rules and named records; quote any rule the work contradicts. |
| Silent failures | Find errors caught, ignored or turned into apparent success without a report. |
| Test gaps | Find requested or required behavior that could break without any test detecting it. |
| Supplied rules | When specific rules are supplied, check each against the work. |

Sources: runner `roundJobs`, `LENS_HELP`, `finderPrompt`; finder “Orders,” whole-work checks. The last assignment is conditional on rules being supplied. ˢʳᶜ

## Give reviewers these instructions

6. Read your assigned material completely and change nothing. Open the sources behind claims yourself; another agent's summary is not a substitute. A claim that a command ran or passed needs actual run output. A description of what code does is checked against the code. Review writing as writing and code as code. A passing check proves only what that check covers. Your own unavailable tools are a limitation to report, not automatically a defect in the target. Source: finder “Orders,” source evidence, real-run evidence, altitude and current-check instructions. ˢʳᶜ

For code, account for new functions, fields, routes and hook entries; check their use outside tests and whether new stored fields are read back. For writing, support factual claims with observed evidence or retain their unknown status. Source: finder “Orders,” built-work and writing checks. ˢʳᶜ

Return every finding with:

- Its absolute file path and a stable heading, function name or exact quoted text identifying the place. Source: Battery “Point to rules by name,” superseding the older line-only finding wording. ˢʳᶜ
- Its severity: high sends the work or user the wrong way; medium forces rework or a guess; low is a gap a reader would resolve correctly. Source: finder “Orders,” finding requirements. ˢʳᶜ
- The problem and the concrete steps or inputs leading to a wrong result. A concern without a failure path is not yet a supported finding. Source: same finding requirements; runner `ingest`. ˢʳᶜ
- The source evidence you opened. Also return the complete list of opened files and suspected shared causes, retaining the identity of each finding. Source: finder return requirements and suspected-cause instruction. ˢʳᶜ

An empty finding list is usable only with evidence that the assigned material was opened. Keep malformed or unsupported returned items and their rejection reasons visible in the review record; do not quietly turn them into an empty successful review. Source: finder return requirements; runner `finderReadOk`, `ingest`, `reportRound`. ˢʳᶜ

The existing executable still requires numeric line fields. The stable references above express the newer accepted instruction; this draft does not claim the old executable accepts the adapted record. Source: runner `FINDER`, `ingest`; Battery “Point to rules by name”; source reconciliation. ˢʳᶜ

## Finish discovery before challenging findings

7. Collect all first-pass results and any allowed retries before grouping duplicates or challenging findings. If a reviewer returns nothing usable or fails to open its assigned material, retry that assignment once within the existing call limit. Keep any findings already returned. If coverage is still missing, record the precise unread piece or whole-work assignment and the blocked outcome; do not describe the first pass as complete. Source: runner `runFinders`, `finderReadOk`, `findRound`, `reportRound`; verdict reference, unread-coverage rule. ˢʳᶜ

8. Retain the completed contract, coverage record, actual reviewer identities, opened-source records, findings, rejected-answer reasons, actual check evidence, retries, limits and missing work. No grouping of duplicates or challenge begins while discovery or its retry wave is still running. Completing this stage establishes the first-pass record only; it does not establish that findings are disproved, corrected, approved or ready to report as finished. Sources: runner `findRound` discovery barrier, `ingest`, `reportRound`; train evidence/approval stations. ˢʳᶜ

## Separate duplicates and challenge findings

9. After all discovery attempts finish, group only findings about the same fault: repairing the retained finding must repair its copies. Keep every finding identity and its duplicate link. Invalid grouping must not erase findings. If dedupe returns no usable grouping, retain every new finding for its own challenge; do not substitute an empty finding list. Then assign fresh read-only challengers who receive the exact request, target and finding, not the finder’s private reasoning. Each opens the current source, tries to disprove the finding, quotes the decisive evidence and reassesses severity. The maker’s claim that it is fixed is not evidence. Source: investigator “Dedupe mode”; refuter “Orders”; runner `dedupe`, `refutePrompt`, `judge`. ˢʳᶜ

For a high-severity finding, use the existing three-challenger rule: two usable evidence-bearing supports keep it. For other severities, one support keeps it. A judgment that could not establish the facts is unknown, not support or disproof. When known supports plus unknown judgments could still reach the required support count, the finding remains unresolved; otherwise it is refuted. Retain the evidence and individual outcomes, not only the final label. Source: runner `judge`, `knock`; completion-sequence source extract. These are existing procedure counts, not a new points policy. ˢʳᶜ

## Investigate causes before repairing

10. Join only causes that explain the same fault; retain every finding exactly once, including any omitted from a joining result. If the joining result is unusable, keep the original cause groups as the finders named them. The investigator must open the source, distinguish verified beliefs from assumptions, classify the failure, test whether the cause also explains another finding or a failure elsewhere, examine a rival cause, make a prediction that could fail and try to disprove it. Record evidence strength, affected files and the proposed correction with its proof. Missing usable investigation leaves the cause unresolved. A weak explanation stays labelled weak; field names or a confident summary do not strengthen it. Source: investigator “Join mode” / “Root mode”; runner `joinCauses`, `rootOne`. ˢʳᶜ

A report-only audit ends with evidence and proposals after its single round; missing proposals for live findings block that result. It supplies no completed-train clearance. The full train requires authorized correction mode; do not substitute report-only output for it. Source: train self-review station; runner `causesAndFix`, `lastRoundVerdict`; verdict reference. ˢʳᶜ

## Establish the intended failing test separately

11. For code correction, give a separate test author the approved requirements, findings and current failure evidence, excluding the proposed cause, repair plan and implementation. It may change only authorized test files and must identify the exact test command and test file. A separate runner executes that command on the unfixed work. It must actually run, fail, and demonstrate the intended problem; an unrelated failure or a test that merely prints its own expected message is not proof. If these conditions are missing, keep the cause unresolved and do not begin the repair. Source: helper reference test-first sequence; runner `testStepPrompt`, `testFirst`, `hasProof`; recorded separate-authorship/evidence requirements in SPEC and source intake. ˢʳᶜ

The original script uses a cause-specific proof sentence, `TRAIN-PROOF: <cause id>`, to recognize the intended failure. Preserve its link to real command output; matching text alone cannot prove its origin or the expected behavior. The exact spelling is a source-author implementation detail, not permission to forge a transcript. Writing has no code-only failing-test requirement. Source: runner `proofSentence`, `hasProof`, `testFirst`; helper reference. ˢʳᶜ

## Correct within scope and independently recheck

12. Give the repair author the verified problem, proposed cause, permitted files, exact requirement and observed failing-test evidence. It must reopen the current source before accepting the proposed repair, search the same fault class, fix authorized occurrences with the smallest fitting change and report occurrences outside its authority. It may not delete or empty files, alter protected instructions/settings/hooks, edit the separate test, or add a feature, switch or setting under repair authority. Needed decisions follow the current Query route below; helpers return them to their launcher rather than asking Jackson directly. Source: fixer “Orders”; runner `fixPrompt`, `checkFixReport`, `stopForFeature`; original train protected-file rules. ˢʳᶜ

Retain changed files, named functions/sections and eligible callers, class-search results and reopened changed text. For reported in-root changed files, missing line/function reports get one `askLines` follow-up, then an owner stop if still missing. The ordinary repair’s `callFixer` immediately accepts any non-null, non-array object (`isObj`); only a first throw or non-object result reaches one follow-up warning that the first attempt may already have changed files, if the call cap permits. If that follow-up also returns no such object, `fixCause` records an owner stop naming potentially changed files; a hit call cap instead forces BLOCKED. An accepted object can fail later repair-report checks and remain unresolved without that ordinary-fixer follow-up. The source comments say usable, which can mean this object predicate; they do not establish semantic report validation or actual host schema enforcement. A bare “fixed” result does not count. Source: runner `isObj`, `FIXER`, `gate`, `callOnce`, `callFixer`, `missingReports`, `askLines`, `fixCause`, `checkFixReport`; fixer return requirements. Stable references follow Battery’s newer named-reference rule; the unchanged original executable’s line-based input is not claimed compatible. ˢʳᶜ

Run the independent feature/scope check on real changed work, without supplying the repair author’s own readback or proposal as proof. Preserve the early feature declaration/check as well. A detected new feature, or a still-unusable independent result after one follow-up, goes to Jackson. After a claimed correction, a runner executes the same separately authored test; nonexecution or failure leaves it unresolved. After all round corrections, run the required current round-wide check. Corrections and test changes invalidate earlier check proof; a failed or unrun after-check removes fixed status. Keep edits and evidence from failed attempts visible. Source: runner `fixerFeatureCheck`, `featureCheckStep`, `testPassStep`, `runFix`, `afterGate`; helper reference. ˢʳᶜ

Changes in the same file are made one after another. When two causes report changes to one path, do not trust the later fixed claim without the prescribed rechecking; record the overlap. Independent pieces can use only the currently available, approved parallel capacity. Source: runner `runFix`, `resolveClashes`; Battery small-piece rule and current collaboration limits. ˢʳᶜ

## Use bounded later rounds and the existing council

13. Edit the existing work in place. In later rounds, reread the entire writing; for code reread changed functions and their eligible callers, including callers in the declared related files. Read changed tests and failed-fix leftovers too. Freshly challenge still-open findings against current source; a maker’s assertion cannot mark them fixed. Reuse a current prior check only if nothing has changed since it ran. Source: exact “Edit review” / “Train reads” decisions; runner `laterWork`, `recheck`, `startRoundCheck`, `testFirst`; helper reference. ˢʳᶜ

The correction run has at most three rounds. The last round checks, investigates and reports; it performs no repair, including through the council. Finish early only when no finding is open, coverage is complete, there is no new change awaiting rereading, and any required current check actually passed. A new high/medium blocker in round two is evidence that the exhaustive first pass fell short; retain it. Source: runner `main`, `causesAndFix`, `finish`, `round2Blockers`. ˢʳᶜ

Preserve the exact council trigger: in correction mode, meet in round two when the current tried-open count is positive and at least the first round’s tried-open count, or in the last round when any finding is open. Here tried-open means an open finding with either a judged correction attempt (`judged` and `tried > 0`) or at least two unjudgeable knock attempts (`!judged` and `knocks >= 2`). It meets once per run: design, risk and testing members open the whole packet, state positions, challenge the other positions and converge; a chair opens the cited evidence and synthesizes. Evidence, not majority agreement, decides its explanation. Record every missing stage. A usable converge result needs a nonempty root and fix plan: if none exists, no council repair follows and the open work remains. If the chair is unusable, take the first valid converge result in the original design, risk, testing order and record which supplied it. These are the source fallbacks, not a vote or new repair authority; the final round still permits no repair. Source: council “Orders”; runner `tallyRound`, `runCouncil`, `main`. ˢʳᶜ

If the same fault remains open through all three rounds, return the re-plan result with the stuck findings; otherwise unresolved final work goes to Jackson as given up. The author prepares the re-plan, Jackson approves it before another run, and only the existing once-only re-plan route is available. A second re-plan is not an automatic new cycle. Source: runner `stuckFindings`, `lastRoundVerdict`; train re-plan station and resume rules. ˢʳᶜ

## Obtain the required outside review

14. After an actual passed internal review, prepare the exact current target, verbatim request, approved completion checks and real check output for read-only Copilot review. Show the complete send list and run code. For ordinary work, wait for Jackson’s fresh whole-message `yes <run code>` before sending; changed request/criteria require new preparation and new consent. Preserve the narrow fixed-practice exception only when all its original conditions hold. Preparation sends nothing but can write its local manifest/log. Source: train outside-review stations; `copilot_check` preparation, consent and file-identity predicates; approval-sequence source extract. ˢʳᶜ

Retain the actual output, criterion-by-criterion results and run identity. Surface every cannot-check item immediately. Jackson may rewrite/drop cannot-check criteria through the existing once-only return, followed by a new preparation and consent. A first outside failure gets the established separate three-round correction pass based on located outside findings, followed by one fresh outside review. That repair entry challenges the supplied findings rather than starting a new ordinary first-pass finder wave. A second outside failure goes to Jackson. These budgets are separate; do not silently reset or merge them. Source: train outside-review routing; runner `roundJobs`, `ingestOutside`; `bat_train` outside-failure/cannot-check routes. ˢʳᶜ

## Revalidate evidence and obtain Jackson’s final approval

15. Before asking for approval, check the exact current target identity against the reviewed state, reopen the saved internal/outside results and verify their identities and real traces. A changed target or result file invalidates affected proof and returns to review. Show Jackson the work, both verdicts, warnings, missing checks and complete trace; an incomplete trace blocks an approval request. Retain actual helper identities, chronology, observed actions and command outputs. Source: train approval/trace stations; ledger fingerprint/result/trace predicates. ˢʳᶜ

Final work approval is Jackson’s new message after the outside pass; preserve the later accepted `approve`/`approved` requirement and exact client authorship. Send consent, a re-plan answer, helper text, a delegation message or an earlier “proceed” is not that approval. A message-reading tool fault is not a reason to make Jackson repeat valid words. The old message harvester and approval predicate remain implementation discrepancies; this instruction does not declare them repaired. Source: shared approval rulings; train approval station; ledger/client-provenance source intake. ˢʳᶜ

A single run is recorded complete only with its real approval record. For multiple files, require the approved piece list, one approved run per current piece, unchanged approved file identities and unchanged list identity. List changes require Jackson’s recorded amendment; unchanged approvals can carry over but return counts do not reset. Use the stored job root/window. Client waits are not stalls; measured stalls and once-only close/reopen rules stay distinct. Source: train “Big work in pieces”; ledger completion/amendment/stall predicates. ˢʳᶜ

## Stop, retry and recovery reference

Before any needed client decision (including a repair, cap, stop or re-plan decision), read the current `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-query/SKILL.md`, sections 1–7. Search settled answers and verify factual premises first. Helpers send the complete question unchanged to their launcher with `QUESTIONS FOR LAUNCHER (jx-query):`; main agents pass it to the coordinator with `QUESTION FOR JACKSON (jx-query):`; only the coordinator presents the picker. Include one focused decision, Jackson’s exact relevant words and source, what changes/waits/stands unknown, and 2–4 real, equally researched choices (including a useful hybrid when applicable). Each choice uses `How it works:`, `Pros:`, `Cons:`, `Fixes:`, `Source:` in that order; apply the source’s option/fairness checks before presentation. Preserve the current Query shape rather than the older train’s defer/dismiss menu. Record Jackson’s actual exact answer alongside its interpretation immediately, retain the native question/reply identity and pass it to affected agents; a preselection, timeout, skipped question or confusion is no decision. Hold only work dependent on a missing answer. Source: current Query, routing/shape/steps/answer sections; Battery current multiple-choice rule. ˢʳᶜ

Inspect the coordinator’s actual question tools before use. This chat’s root has exposed `functions.request_user_input_async` (question `title` plus string `options`) and used it in Default mode; this worker does not expose it. The separate `functions.request_user_input` declaration is Plan-only. The root async tool requires the recommended answer first, conflicting with Query’s last-position rule: follow the higher-priority tool instruction and disclose that difference, without claiming literal Query marks. A file read is no native `Skill` call; a Codex question is no native `AskUserQuestion` mark. If the required picker is absent at the coordinator, name it and stop only question-dependent work; return the decision through the available parent route, without a reply-list substitute or invented tool. This observed root capability is not a promise for other workers/hosts; reinspect their live surface. Source: exposed worker declarations; root question-surface observation in `../work/instruction-correction-root-question-surface.md`; actual native async call/output `call_1ffdd9eaf5334f43a9367ff153625d69` and selected human answer; current Query. ˢʳᶜ

| Condition | Required action |
|---|---|
| Bad input, unread coverage or call/size cap | Retain the exact missing input/assignment or refused calls. It cannot become a clean result. Follow the existing indicated input-fix-and-retry-once route; a repeated refusal goes to Jackson. |
| A command never starts or permission is refused | Report nonexecution and its reason; do not invent an exit result. A runner executes only its exact approved command once and does not investigate or retry on its own. |
| A helper call throws | Retry that call once alone; a second throw records both errors in `failures`. An empty return alone receives no generic retry and is not that failure entry. Count every attempted call, including retries, before starting it. Preserve the separate `callOnce` paths: finder retries use only item 7; ordinary repair-fixer retries use only item 12 / `callFixer`; missing-change-report follow-up uses `askLines` once; independent feature-check retry uses `featureCheckAsk` once. Do not add a generic retry on top of those paths. Source: helpers reference; runner `call`, `callOnce`, `callFixer`, `askLines`, `featureCheckAsk`, `gate`. ˢʳᶜ |
| A helper shows no progress for 15 minutes | Stop review progression and mark the run UNVERIFIED. Use the available interruption control and retain its actual result and any remaining activity; do not claim guaranteed cancellation. Immediately inspect and report the work folder for half-made or unchecked edits under the existing rule for deciding what happens to edits after a stop. Source: tree-shake “Orders,” steps 4/6; helper reference; exposed `interrupt_agent` declaration. ˢʳᶜ |
| Feature needed, missing change reports, ordinary-fixer object rejection or independent feature check | Follow item 12’s exact predicates and call cap: `callFixer` retries a first throw/non-object, not every insufficient object-shaped report; `askLines` separately checks reported in-root changed files; `featureCheckAsk` separately uses `checkUsable`. Stop for Jackson on the corresponding source stop, retaining potentially changed files and missing evidence; an insufficient accepted repair object may instead remain unresolved. |
| Interrupted or stopped run | Preserve evidence of the interruption and any file changes made before the run stopped. Never create a missing result, hand-edit a damaged run log, count the run as complete or resume silently. |
| Decide what happens to edits after a stop | Inspect and report the actual files. The sources conflict on automatic undo; that general authority remains unestablished. Ask Jackson what to do with those edits before applying either conflicting cleanup instruction. |
| Blocked outside review | No skip. Before it starts, the original same-list/fresh-consent route may apply; after it starts or files change, prepare again and obtain new consent. Retain the once-only hand-rerun limit and required client-directed resume. |
| Resume or close | Follow Jackson’s fresh recorded choice: retry, review again, change request/checklist or close, subject to the original piece-specific restrictions. Preserve the existing one-return limits and chronology. |

Sources: original train “When a command stops” / “When Jackson answers a stop”; runner call/finder/fixer/feature/finish functions; runner reconciliation on cleanup authority; approval-sequence extract. Stops may leave changed files; they do not approve or verify those changes. ˢʳᶜ

## Apply the adopted quality checks to the work being reviewed

Before code review, retain independent running-program QA where applicable: read the actual diff and untracked work, derive expected outcomes from the approved request, cover negative/boundary/cancellation/repeated-action cases, test persistence through readback/restart, exercise neighboring old behavior and inspect errors/logs. Use tool-written evidence and report gaps, failures and cleanup. Do not replace observation of the running program with a passing unit-test count. Documentation-only work reports code/runtime layers as inapplicable with reasons. Source: adopted QA sources and their original presentation/correction/adoption, recovered in persona intake. ˢʳᶜ

For applicable verification layers, record each exact command, actual execution/exit/output, removed or skipped tests, regression comparison, domain-rule and cleanliness checks, and deep correctness/security/concurrency/data-integrity checks. Every applicable layer is either evidenced or explicitly not verified with a reason; coverage and test metrics do not override failing tests or open findings. Choose the test level by actual behavior/risk; do not mock the subject being tested. Source: adopted QA gate, verification, QA expert/engineer and running-program QA sources; conflict reconciliation. ˢʳᶜ

For positive worker claims, use a fresh read-only claim checker with the approved one-claim/file boundaries. It tries to disprove the claim; unreadable or unsettled evidence does not endorse it. Keep this separate from challenging a reported defect and its existing required support count for high-severity findings. Pass the original claim-check verdict without softening a rejection. Source: adopted claim-verification skill; conflict reconciliation, different claim/finding meanings. ˢʳᶜ

The six full source paths and complete retained practice inventory are in `../work/intake-conflict-reconciliation.md` and `../work/intake-personas-decisions.md`, “Retained practice IDs.” Read the applicable original skill, not only that inventory, before defining its QA work. Preserve useful deep checks and qualitative advice. Generic coverage percentages, test-mix ratios, runtime targets, model defaults and retention defaults do not become new approved completion criteria here; current client rules and agreed work criteria govern applicability. Persist the actual review evidence in the workspace. Source: exact adoption/correction and named reconciliation; Battery workspace/client-authority rules. ˢʳᶜ

## Procedure flow

```mermaid
flowchart TD
  A[Exact request and approved completion checks] --> B[Current file, permissions and limits]
  B --> Q[Applicable independent QA and actual check evidence]
  Q --> C[Exhaustive discovery and bounded retries]
  C --> D[Duplicates, then fresh challenges]
  D --> E[Causes, rivals and bounded repair proposal]
  E --> F{Correction authorized and not final round?}
  F -->|Yes, code| T[Separate test author and intended failing run]
  T --> R[Authorized repair and applicable independent rechecks]
  F -->|Yes, writing| R
  R --> H[Current round check and required rereads]
  H -->|Changes or open findings; rounds remain| C2[Required rereads and bounded later round or council]
  C2 --> D
  F -->|No| V[Evidence and honest verdict]
  H -->|No open finding or unread change| V
  V -->|Internal pass| O[Disclosed outside review and send consent]
  O -->|Pass with current proof| J[Jackson final approval]
  V -->|Blocked, unresolved or decision needed| S[Stop with evidence and permitted next action]
  O -->|First located failure| X[Outside findings and fresh bounded correction pass]
  X --> D
  O -->|Cannot check or second failure| S
```

This is a reading aid for the source procedure, not an executed flow or proof of enforcement. The text above supplies its conditional rereads, once-only returns and no-final-round-fix limits; the drawing does not create an unbounded loop. Sources: runner `main` and original train routing, adapted into the preceding instructions. ˢʳᶜ

## Codex operations and current limits

Codex has file/shell operations and helper collaboration tools in this chat. In the eventual invocation, use the actual available operations for the assignments above; do not invent a native Workflow call, a Claude persona loader or a watcher receipt. A read-only assignment is an instruction unless an actual tool restriction has been established. Source: exposed `exec_command`, `apply_patch` and collaboration declarations; original tree-shake “Orders” and helper frontmatter. No call example here starts a reviewer. ˢʳᶜ

Before launching any of the original review roles, establish its required step limit, tool boundary, no-nesting restriction and permitted model/effort from actual supported controls or exact existing owner-approved exception evidence. Open all six original role headers and tree-shake `reference/helpers.md`; the source configuration is:

| Original role | Permitted source tools | Source `maxTurns` |
|---|---|---|
| Finder | Read, Grep, Glob | 25 |
| Refuter | Read, Grep, Glob | 12 |
| Investigator | Read, Grep, Glob | 15 |
| Runner | Read, Bash | 10 |
| Fixer | Read, Grep, Glob, Edit, Write | 30 |
| Council | Read, Grep, Glob | 15 |

None has the Agent tool. Their headers use Sonnet/medium and `dontAsk`; the source model input permits only Sonnet/Haiku and allowed effort values. The source checklist requires a helper step limit and source permission-mode/readability prerequisites before a run. These source settings do not configure Codex by being copied into a task. The exposed `spawn_agent` schema offers no `maxTurns`, per-assignment tool allowlist, no-nesting switch or per-role permission-mode argument. Instructions to read only and launch no nested helpers remain obligations, not proved removal of those capabilities. The historical native role-contract call `call_df2b709af50c46188b2dbd404993bdbb` already instructed no nested helpers; it did not demonstrate tool removal. A 15-minute no-progress stop cannot replace a step bound for a helper that keeps progressing. Record the specific unsupported prerequisite and hold its dependent role launch until actual capability or precise existing exception evidence settles it; this file chooses no substitute, waiver, resource formula or new control. Source: six role headers; tree-shake checklist / inputs / helpers; exposed collaboration schema; named native contract call/output. ˢʳᶜ

When an approved review starts, open the canonical train's “Watcher” section for the protected-file list and exact command/publication restrictions. Preserve its scope, loop/waste/failure checks, before/after protected-file identity checks, and separation of runner commands from outside-result publication. Required waits use recorded measurements, not invented durations. If a required guard or measurement is unavailable, record that unmet condition and follow the stop route; wording does not supply a working guard. Source: original train “Watcher”; completed watcher/ledger/outside-review source intake. ˢʳᶜ

Map the actual Codex operation before using a protected-operation route. Original Read/Grep/Glob roles are read-only by tool selection; only the runner has Bash. Its header wires Bash pre/after/failure events: `decide_pre` saves a protected-set fingerprint keyed to the call; `decide_post` and Bash `decide_failure` require the saved before state and compare afterward. Read `locked_places`, `rules_files`, `main_agent_files`, `entry_digest`, `take_fingerprint`, `changed_names` and `ledger_changed` in `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/train_watcher.py` before mapping that duty. Preserve file/link inventory (including additions/removals and link destinations), settings/rules/train-tool protection, state/main-publication exclusions and the separately checked append-only ledger prefix. Missing or unsavable baseline/after evidence blocks; a changed protected file stops for Jackson’s source-prescribed restoration. This detects a change after Bash; it does not undo it. Source: original train “Watcher”; runner header; named Watcher functions / `locked_change`. ˢʳᶜ

For Codex `exec_command` reads, check commands and file edits, retain an explicit operation-to-source-tool/guard mapping: shell-read capability alone proves neither source-equivalent read-only tools nor the runner’s protected-set before/after comparison. `exec_command` and `apply_patch` expose no original watcher event or protected-set comparison argument. This mapping and any corresponding operating evidence are unproved here; hold each dependent guard-requiring operation until its exact supported route or existing authorization is established. Target hashes, command-input scans, prompt restrictions and the old one-use GPT route permission do not by themselves settle it. Preserve the original runner/publication separation and measured waits; do not broaden the old runner-Bash duty into a claim that a historical writing reviewer skipped a runner check. Source: exposed file/shell schemas; original role tool sets; train “Watcher”; Watcher before/after functions; native one-use approval and role contract. ˢʳᶜ

Review protected train files as approved copies. Returning a copy is a separate authorized post-approval action requiring the approved source identity, existing destination, no previous return, controlled replacement and readback. Preserve current source files throughout this adaptation; this document grants no copy-back or configuration permission. Source: original train “Watcher”; ledger `copy_back_gap`, `replace_file`, `cmd_copy_back`; original delegation boundary. ˢʳᶜ

For fresh reviewers, the exposed collaboration interface supports `fork_turns: "none"` with a self-contained task; retain the returned helper identity and real tool results. Supply the complete role requirements above, exact request, approved checks, assigned files and authorized limits. Use actual file/shell operations for reading/searching and the already-approved check command. A helper task name does not load a Claude persona. These are available-tool instructions, not evidence that the procedure has been independently used or that prompt-only restrictions are enforced. Source: exposed collaboration and file/shell schemas; canonical persona obligations. ˢʳᶜ

Before each helper call, count it against the review limit, including allowed retries; refuse a call that would exceed the limit and record the blocked work. Queue assignments within available concurrency instead of dropping them. No result may claim an automatic file lock, time/turn limit, watcher event or original ledger acceptance without actual evidence of that safeguard. Source: runner `gate`, `finish`; tree-shake “Orders”; exposed collaboration declarations and source compatibility limits. ˢʳᶜ

The caller watches each helper's progress and records its identity, actual start and observation times, observed activity, last progress time and elapsed time through its return or stop. Use `list_agents`, `wait_agent` and actual helper messages/tool activity to observe progress; waiting or an unchanged running status alone is not progress. Call/size caps do not bound elapsed time. After 15 minutes without progress, follow the UNVERIFIED stop row above and use `interrupt_agent` for the helper's current turn. That operation leaves the helper available; its declaration does not promise hard cancellation of all work. Record the returned result and any observed remaining activity, withhold continuation, and immediately inspect/report the work folder under the existing rule for deciding what happens to edits after a stop. If observation or time measurement is unavailable, record the missing guard and follow the stop route. Source: tree-shake “Orders,” steps 4/6; helper reference, elapsed-time paragraph; exposed collaboration declarations. ˢʳᶜ

The main ordered stages are present; complete source fidelity and operating readiness require current evidence against the approved checks and the unmet prerequisites above. Preserve the bounded historical internal review separately from unfinished source checking, the workflow’s outside-review/role gates and Jackson’s final approval. See `SESSION-DODS.md` and `SPEC.md` for the current scoped status; this writing correction supplies no general-use permission. Neither reading this file nor authoring a matching result object establishes a train pass. Source: current artifact; exact review/correction requests and native internal result; original train proof requirements. ˢʳᶜ

## Sources

- Original train: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/bat-code-review-workflow/SKILL.md`, “Stations, in order” and “Big work in pieces.”
- Original tree-shake instructions: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/SKILL.md`, “Orders”; `reference/inputs.md` and `reference/verdicts.md` in that folder.
- Runner: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/workflow.js`, named functions above.
- Finder: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/agents/jx-finder.md`, “Orders” and return requirements.
- Other role originals: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/agents/`, `jx-refuter.md`, `jx-investigator.md`, `jx-fixer.md`, `jx-runner.md` and `jx-council.md`, their orders/modes and return requirements.
- Current rules: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md`, “Point to rules by name,” “Test what Jackson asked for” and client-authority rules.
- Local authority and source map: `SPEC.md` and `../work/intake-instruction-map.md` in this workspace.

These originals were opened in the recorded intake; all six persona bodies and the required challenge/cause/correction/round functions were reopened for this draft. The two completion/approval extracts record additional bounded source reads. This is source reconciliation, not a formal independent review or execution proof. ˢʳᶜ
