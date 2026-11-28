# Independent procedure/source audit

The instruction draft preserves the main review sequence, but does not yet preserve every applicable duty. Specification: **fail for complete fidelity**. Engineering quality: **partial**, because important failure-path instructions are missing and no runtime enforcement was exercised in this audit. This is a read-only evidence audit, not a review-workflow run, completion approval or repair. ˢʳᶜ

## Contract and evidence boundary

Assigned question: compare the complete original procedure with the adapted instructions and compare recorded actions with claims. The current target is `/Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/outputs/CODEX-REVIEW-INSTRUCTIONS.md`, SHA-256 `6710687f84a1bd4d1c2985beef29aa1ad1d9833a5ce89578468c3a0857fa15a5`, 202 lines at inspection. The full runner has 1,050 lines and SHA-256 `75ac91ec27ae13dc6f8f7d6edceafa6e937d10626a073db52c3473a3799f14fa`. These identities were obtained by `shasum -a 256` and `wc -l`; they identify inspected bytes, not correctness. ˢʳᶜ

Source aliases below expand to real absolute paths:

- B = `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness`.
- T = B + `/.claude/skills/jx-audit-tree-shake`.
- Train = B + `/.claude/skills/bat-code-review-workflow/SKILL.md`.
- Roles = B + `/.claude/agents/jx-{finder,refuter,investigator,fixer,runner,council}.md`.
- Target = the full absolute target above.
- Answers = `/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/memory/jackson-answers-record.md`.
- Main native = `/Users/andre.richardson/.codex/sessions/2026/11/11/rollout-2026-11-11T21-13-41-01a1cd88-4096-7901-a807-5b439a2bd814.jsonl`.
- Review helpers = the actual native files located from `work/review-controller.json` and `work/review-tool-audit.json`, identified below. The controller was a locator, not proof of its own claims. ˢʳᶜ

A claim that an instruction is present below is a static source finding. It is not a claim that Codex enforces it. Where a consequence has not occurred in a controlled run, it is a source-derived failure path, marked as inference with a next action. No review/test/model/CLI/service run was launched, and no source, target, controller or status file was edited. The only deliverable written by this helper is this report. ˢʳᶜ

## Findings

### P1 — Missing freeze against outside target edits

**Medium; high confidence; open.** Affects Target, “Establish the review contract,” “Prepare the exhaustive first pass,” and “Codex operations and current limits.” Specification fail; correctness/operability gap. ˢʳᶜ

Exact source sentence, T/SKILL.md, “Orders,” step 5: **“Do not edit the targets while the run is going.”** Its next sentence explains: **“The helpers read and fix the same files, and an outside edit makes their results wrong.”** ˢʳᶜ

The complete target has same-file repair sequencing and a final identity check, but no instruction forbidding caller/third-party target edits during the run. The final identity check compares the final target to the recorded reviewed state; it does not itself reconcile two finders or a fixer that read different intermediate states. Direct evidence: Target complete body; targeted search for `while`, `freeze`, `outside edit`, followed by the complete named sections. ˢʳᶜ

Failure path: an outside author edits between independent reads, then the controller records the final file as reviewed; incompatible observations can be assembled into one result. This path was not executed in this audit. ⁱⁿᶠ Fix: carry the source caller freeze explicitly, distinguish authorized repairs from outside edits, and require stopping/restarting affected evidence when the freeze is broken.

### P2 — Starting-size cap lacks the required measurement step

**Medium; high confidence; open.** Affects Target, “Establish the review contract,” item 4, and “Prepare the exhaustive first pass,” item 5. Specification partial; checkability gap. ˢʳᶜ

Exact source sentence, T/SKILL.md, “Orders,” step 1: **“Measure each target's lines with `wc -l`.”** Source input table, `target`, further requires the measured line count. Runner source independently shows that the cap trusts supplied `lines`; `checkArgs` validates shape, and the starting-pieces block sums those supplied numbers. ˢʳᶜ

Target records 4,000 starting lines and says to retain limits/counting rules, but never tells the caller to measure the file or retain the actual measurement before dispatch. “Current contents” and a hash identify bytes, not their measured length. Direct evidence: complete target; search for `measure` and `wc -l`. ˢʳᶜ

Failure path: a caller supplies an old or assumed length, passes the apparent cap, and creates incomplete pieces or exceeds the approved size. Not run here. ⁱⁿᶠ Fix: add the source measurement and saved-output requirement before cap/piece calculation; retain the source starting-piece limit and splitting rules through an explicit pointer if they are intentionally not repeated.

### P3 — Generic helper retries and degraded council paths are not operationally specified

**Medium; high confidence for missing instructions; open.** Affects Target, “Stop, retry and recovery reference,” the “A helper throws twice” row, and “Use bounded later rounds and the existing council.” Specification partial; recovery/maintainability gap. ˢʳᶜ

Exact source sentence, T/reference/helpers.md: **“A call that throws is retried once alone.”** The following complete source sentence is: **“A second throw is recorded in the result's `failures` list with both error messages; an empty return is not recorded there.”** Another complete source sentence says: **“Either way: a finder with no usable result leaves its piece or lens unread, and the run is BLOCKED if it is still unread at the end; a dedupe call with no usable result means no grouping that round, so every new finding is knocked; a refuter, root or fixer call with no usable result leaves that finding or cause unresolved, and the run goes on.”** ˢʳᶜ

Target expressly bounds finder, fixer, missing-report and independent-feature retries. Its generic row only says to retain two errors; it does not specify the one retry for other helper calls, dedupe fallback, join fallback, or the council chair fallback. “Record any missing stage and source fallback” names a duty without giving the fallback or requiring its source to be opened. Runner `call`, `dedupe`, `joinCauses`, and `runCouncil` contain the missing distinctions: failed dedupe retains all findings; failed join retains original causes; no valid converge result gives no council fix; an unusable chair uses the first valid converge result. ˢʳᶜ

The round-two council trigger also needs its source definition of “tried”: `tallyRound` counts both attempted repairs and still-unjudgeable findings after at least two knock attempts. Target's “tried-open findings” does not define the latter case. The last-round trigger is present. ˢʳᶜ

Failure path: implementers infer their own retry counts or stop/continue behavior, and a round-two unresolved-evidence case can omit its council or a malformed council output can be treated as a usable decision. Not executed here. ⁱⁿᶠ Fix: add a small helper-outcome table with exact once-only retries, no-result fallbacks, unresolved states, source-defined council trigger and chair/no-converge behavior; retain findings and both errors.

### P4 — Client decision handoff/format duties disappeared

**Medium; high confidence; open.** Affects Target, correction/stop/re-plan sections that say a matter “goes to Jackson.” Specification partial; client-authority gap. ˢʳᶜ

Exact source sentence, Train, “Bringing Jackson a decision”: **“Ask ONE question per message, through the question tool (AskUserQuestion), multiple choice.”** The source also requires the affected code, one sentence explaining the failure, fair choices with pros/cons/fixes, and immediate exact-answer recording. Newer B/AGENTS.md and jx-query change the older option details; those later requirements must be reconciled rather than copying the obsolete defer/dismiss menu. ˢʳᶜ

Exact current source sentence, jx-query, “Your level decides where the question goes”: **“If AskUserQuestion is not among your tools at the coordinator level, stop the work that depends on the answer and tell Jackson plainly that the picker is missing.”** Current jx-query “The shape of every question” requires 2–4 real choices, ordered How it works / Pros / Cons / Fixes / Source fields, a sourced recommendation last, and no dedicated “Decide later” option; its helper/main/coordinator routing is explicit. ˢʳᶜ

Target has no corresponding routing/format instructions or actual Codex question-surface adaptation. Reading “applicable rules” at contract time remains useful, but does not tell a fresh worker how to carry out this procedure's client-decision station or what to do when that surface is unavailable. The target expressly adapts file/collaboration operations but leaves the question operation unadapted. ˢʳᶜ

Failure path: a helper asks Jackson directly, a coordinator falls back to an unsupported free-form approval request, or an exact user decision is not recorded. Not executed here. ⁱⁿᶠ Fix: explicitly delegate decision shaping/routing to the current jx-query requirements and actual available Codex question surface, disclose real format conflicts, preserve plain one-decision messages and exact-answer records, and keep only dependent work held.

### P5 — Per-helper step bound is acknowledged as unproved but not retained as a prerequisite

**Medium; medium confidence; open applicability/compatibility gap.** Affects Target, “Codex operations and current limits.” Specification partial; bounded-execution gap. ˢʳᶜ

Exact source checklist requirement, T/SKILL.md: **“A helper cannot run without a step limit (enforced: by Claude Code from maxTurns in each helper file; not yet observed in a real run)”**. Roles retain limits of finder 25, refuter 12, investigator 15, fixer 30, runner 10, council 15. T/reference/helpers.md says none of the six has the Agent tool. ˢʳᶜ

Target accurately refuses claims of automatic turn limits. It does not specify a replacement step bound, preserve the original role limits as an unmet prerequisite, or require stopping before a helper launch if that particular guard cannot be supplied. Its unavailable-guard stop is tied to the canonical Watcher paragraph and observation/time measurement; neither establishes a turn bound. No claim of available Codex hard enforcement is made by this audit. ˢʳᶜ

Failure path: a progressing helper stays under the 15-minute no-progress threshold while making arbitrarily many steps; the run-wide helper-call cap does not bound steps inside that helper. Not exercised. ⁱⁿᶠ Fix: record whether the original per-role step restriction and no-nested-helper boundary are required and supported for the intended Codex route; preserve them as an explicit hold or obtain a bounded, concrete approved exception, without claiming a prompt is a hard tool limit.

### P6 — Current artifact still describes the internal review as never run

**Low; high confidence; open stale status.** Affects Target opening and final paragraph of “Codex operations and current limits”; also limits the broad completion claim. Engineering-quality fail for current status accuracy. ˢʳᶜ

Exact Target opening sentence: **“The ordered sections are present; no review has been run with them, and no automatic Claude safeguard is claimed to work in Codex.”** Its later sentence says: **“The draft now covers the complete ordered procedure.”** ˢʳᶜ

Main native call `call_5b1149b3d21444148772a4ee41599b18`, 2026-11-12T05:55:52.965Z, writes `internal_verdict='CLEAN'` and a report beginning **“Internal review passed under the approved one-use Codex route. Full workflow approval remains pending.”** The same primary call records two rounds, 19 calls and the target hash inspected here. Native repair calls `call_9029deb05d6b420e9c8012c5aaeda4c6` and `call_0e1c35051e7e4c5b872398418b6240b7` show that the target was actually corrected during that review. ˢʳᶜ

The source-fidelity findings above contradict complete preservation; the historical internal-review event contradicts an unqualified current “no review has been run.” This does not establish a canonical train pass, outside pass, or deliberate falsification. ˢʳᶜ Fix: distinguish the original pre-run draft checkpoint from current status and record this audit's remaining defects; any target change must invalidate the old target hash and receive the applicable recheck.

## Supplemental protected-source execution check

The target retains a real source-protection obligation, separately from its honest disclaimer that no automatic Claude sandbox/hook is proved. Its exact sentence is: **“Preserve its scope, loop/waste/failure checks, before/after protected-file identity checks, and separation of runner commands from outside-result publication.”** The following sentence requires missing guards/measurements to take the stop route. Source: Target, “Codex operations and current limits.” ˢʳᶜ

The original Train “Watcher” states: **“Jackson, 2026-11-06: "Check before and after": the runner's Bash calls are fingerprinted before and after; a change stops the run ("BLOCKED locked-file change: <files>") and goes to Jackson, who restores the files.”** The source duty is specifically about runner Bash calls; the original read-only personas lack Bash. This writing review dispatched no check-runner/test command, whereas Codex read-only roles used shell reads. Do not silently infer that every such call is already covered by the original runner-only rule. ˢʳᶜ

To settle the exact guard I opened B/tools/train_watcher.py, bounded complete functions `locked_places`, `rules_files`, `main_agent_files`, `locked_reason`, `save_state_or_say`, `call_key`, `hash_file`, `entry_digest`, `walk_entries`, `fingerprint_ledger`, `take_fingerprint`, `ledger_changed`, `changed_names`, `locked_change`, `decide_pre`, `decide_post`, and `decide_failure`. This was a targeted follow-up, not a full-file audit of train_watcher.py. It proves source behavior only: protected files/links are hashed; additions/removals/changes are compared; symlink destination is part of the digest; the existing ledger prefix must remain unchanged while append is allowed; missing before/save/hash evidence blocks. Watcher state plus main-agent Copilot log/manifests/saved messages/staging are excluded from that comparison, while structured write-tool restrictions remain distinct. The locked set includes train tools, roles, both review skills, user roles, run log, saved Copilot outputs, rule/settings files and watcher state as defined by those named functions. ˢʳᶜ

Direct native main calls/results reopened: `call_df2b709af50c46188b2dbd404993bdbb` creates only a target starting hash with the controller/role contract; `call_6ee5ba4757264099929752783ea0ecf1` scans nine native helper sessions for suspicious tool-input strings and calls itself **“heuristic flags are not a security proof.”** A bounded search of main-native review interval 1900–2690 for protected/locked/fingerprint/hash terms located target, receipt and selected source hashes; no full protected-set before/after comparison was found in that searched interval. The initial source-identity check is not a per-command protected-set comparison. ˢʳᶜ

**Medium confidence, material partial execution/adaptation evidence, open:** target before/after protection duties cannot be marked satisfied by those target hashes or tool-string scans. Equally, absence of a runner in this writing review prevents claiming that a particular original runner Bash check was skipped. The exact Codex shell/write trigger mapping and which protection prerequisite the one-use route required remain unestablished by these inspected primary records. ⁱⁿᶠ Fix: reconcile the original per-role tools, actual Codex shell/write operations and exact one-use exception; retain a named unmet guard or obtain the precise supported/manual check evidence before asserting preserved guard execution. Do not retroactively represent a heuristic scan as the original before/after check, or claim that disclosure of no automatic enforcement waives a retained manual duty.

## Requirement matrix — specification and quality kept separate

P = static preservation pass; Partial = some relevant wording exists but detail/evidence is missing; Fail = direct omission/conflict above; Hold = runtime/authority proof not established; N/A = not applicable to this read-only writing audit. Each row rests on the complete original/target bodies listed in the coverage register. Runtime claims require their own evidence and are not promoted from these P labels. ˢʳᶜ

| Material source requirement / branch | Target section / recorded behavior | Direct source evidence | Specification | Quality / evidence limit |
|---|---|---|---|---|
| Finished work only; internal/exploratory reading excluded | Opening scope | T “Orders,” gate; Train description | P | This audit is evidence inspection, not train use |
| Exact request and approved done-criteria | Establish contract 1 | Train contract station; Answers done-list entry | P | Client-defined final criteria remain a named hold |
| One file per run, related callers distinct | Establish contract 2 | `checkOneFile`, `checkWorkFiles`; Train self-review | P | No multi-file clearance inferred |
| Absolute paths, actual review/train identity | Establish contract 2–3 | `checkArgs`; Train open/record stations | P | Native identity acceptance by old ledger unproved |
| Edits and exact check command authorized separately | Establish contract 3; correction sections | T “Orders,” 2; Train self-review | P | No command/model execution in this audit |
| Measured line count before cap/pieces | Contract 4 omits measurement action | T “Orders,” 1; inputs `target` | Fail P2 | Cap can trust an unsupported number |
| 40 calls / 4,000 starting lines; bigger cap client-approved | Contract 4; operations | `gate`; starting-pieces block; T “Orders” | P | Original 200 starting-piece guard only in linked runner |
| Retry calls count before dispatch | Operations cap paragraph | `gate`, `call`, `callOnce` | P | Runtime enforcement not tested |
| Independent QA before code review | Prepare 5; adopted-quality section | Target's retained adopted-source instruction | Partial | Six adopted QA skill-body fidelity is outside this helper's detailed source pass; companion QA audit must cover it |
| Every piece gets five areas | Prepare table | `FIVE_AREAS`, `finderPrompt` | P | Reading assignments not runtime coverage |
| Request, contradiction, silent-failure, test-gap, supplied-rule lenses | Prepare whole-work table | `roundJobs`, `LENS_HELP` | P | Rules lens correctly conditional |
| Complete piece reading; open primary sources | Give reviewers 6 | finder Orders 2 | P | Returned opened path alone cannot prove semantic read |
| Actual output required for ran/passed claim | Give reviewers 6 | finder Orders 2/4 | P | Code description correctly distinguished from run claim |
| Writing/code review at their own layer | Give reviewers 6 | finder Orders 5–7 | P | Missing reviewer tools not automatically target defects |
| New symbols used outside tests; new fields read back | Give reviewers paragraph | finder Orders 6 | P | No program/code target run here |
| Finding location, severity, problem, failure; causes/opened files | Return requirements | finder Orders 9–10 / Return | P | Stable references intentionally supersede old numeric fields |
| Caller must not externally edit targets during run | No matching guard | T Orders 5 | Fail P1 | Final hash is not a run-wide freeze |
| Unusable/unread finder retry once; retain first findings | Finish discovery 7 | `runFinders`, `finderReadOk`, `reportRound` | P | No nested throw-retry budget added |
| All first/retry wave ends before dedupe/knock | Finish discovery 8 | `findRound` barrier | P | Native discovery/dispatch chronology is independently inspectable |
| Malformed/dropped findings and reasons retained | Give reviewers / Finish discovery | `ingest`, `failures`, `reportRound` | P | Not silently converted to empty-success |
| Group only same fault, keep IDs, invalid group cannot erase | Separate duplicates 9 | `dedupe`; investigator Dedupe | P | No failed-output fallback detail: P3 |
| Fresh refuters receive finding, not finder reasoning | Separate duplicates 9 | refuter opening/orders; `refutePrompt` | P | Raw task-body content encrypted in inspected native JSONL |
| High 3 challengers / 2 supports; lower 1 | Challenge paragraph | `judge` | P | Unknowns correctly count only toward potential quorum |
| Refutation needs decisive opened bytes; unjudgeable unresolved | Challenge paragraph | refuter Orders 3–8; `knock` | P | Exact old path:line parser incompatible and disclosed |
| Severity reassessed; retain individual evidence/outcomes | Challenge paragraph | refuter Orders 6; `judge` | P | No majority substitute for evidence |
| Join causes without losing/duplicating findings | Investigate 10 | `joinCauses`; investigator Join | P | Failed join fallback omitted: P3 |
| Beliefs verified/assumed; 6 failure categories; propagation/rival/prediction/proof grade | Investigate 10 | investigator Root 1–7 | Partial | Categories and grade definitions compressed to generic wording; follow source before grading |
| Missing usable root unresolved | Investigate 10 | `rootOne` | P | Weak cause is not promoted to strong |
| Report-only 1 round, proposals; missing proposal BLOCKED | Investigate paragraph | `causesAndFix`, `lastRoundVerdict`; verdicts | P | Cannot satisfy full train |
| Built correction separate test author, no root/fix-plan leakage | Intended failing test 11 | `testStepPrompt`, helpers test-first | P | Code-only sequence N/A to writing target |
| Test edits only authorized tests; command/file reported | Intended failing test 11 | `testFirst`, tester schema | P | No test written/run here |
| Actual intended failure and cause-specific proof text | Intended failing test paragraphs | `proofSentence`, `hasProof`, `testFirst` | P | Text echo alone expressly insufficient |
| Repair reopens source, treats plan as hypothesis, class-search/minimal fix | Correct 12 | fixer Orders 4–6 | P | No repair by this audit |
| Authorized files/root only; no deletion/empty/settings/hooks/test edit | Correct 12 | fixer Orders 2/8; `checkFixReport` | P | Instructions not hard sandbox |
| Needed feature/switch/setting returns to client | Correct 12 | `fixerFeatureCheck`, `stopForFeature` | P | Client decision handoff format omitted: P4 |
| Changed functions/callers/readback/class-search required | Correct paragraphs | `askLines`, `missingReports`, `checkFixReport` | P | Source obsolete numeric schema explicitly not certified compatible |
| Missing report ask once then owner; unusable fixer warn/retry once | Correct paragraphs | `askLines`, `callFixer`, `fixCause` | P | Potential edits retained on failure |
| Independent feature check gets real work, not maker readback | Correct paragraph | `featureCheckPrompt`, `featureCheckStep` | P | Early declaration/scan retained separately |
| Feature checker retry once then owner | Correct paragraph / stop table | `featureCheckAsk` | P | No scope evidence from maker alone |
| Same-test pass after repair; failed/nonrun unresolved | Correct paragraph | `testPassStep` | P | No code execution proof here |
| Round-wide after-check; invalidates old proof | Correct paragraph | `runFix`, `afterGate`, `finish` | P | Code-only runtime evidence held |
| Same-file repair sequencing, overlap later claim demoted/rechecked | Correct last paragraph | `runFix`, `resolveClashes` | P | “prescribed rechecking” should be read with source; no runtime test |
| Leftover tests and failed-fix edits read next round | Later rounds 13 | `testFirst`, `settle`, `noteChanged` | P | Native final target reread call visible |
| Writing reread whole; code whole function + eligible callers | Later rounds 13 | Answers “Edit review” / “Train reads”; `rangeJobs` | P | Accepted later rule overrides stale writing-range source |
| No changes since after-check permits reuse; otherwise new check | Later rounds 13 | `startRoundCheck`, `runFix` | P | Code proof never inferred from writing audit |
| Open prior findings freshly challenged; FIX FAILED / seen-list handling | Later rounds 13 | finder Order 8; `laterWork`, `ingest` | Partial | Required behavior stated, exact duplicate/failed-fix reporting labels omitted |
| At most 3 rounds; final round no repair/council repair | Later rounds paragraphs | `causesAndFix`, `main`, `runCouncil` | P | No third round/council was required solely because 3 is a maximum |
| Early exit requires no open findings, full coverage, reread changes, current check | Later rounds paragraph | `main`, `finish` | P | Declined findings must remain owner-held, not pass |
| Round-2 new blockers warning | Later rounds paragraph | `round2Blockers`, `blockingCurve` | P | Counts/curve result fields not fully specified |
| Council round-2 unjudgeable/attempted trigger, once, 10 calls, four stages | Later rounds council paragraph | `tallyRound`, `main`, `runCouncil` | Partial P3 | Unjudgeable trigger and degraded branches missing detail |
| Council all three positions challenged; evidence beats majority; chair opens bytes | Later rounds council paragraph | council Orders 2–6 | P | No parallel agreement counted as proof |
| Council no-valid-converge / chair-failure fallbacks | Generic “source fallback” wording | `runCouncil` | Partial P3 | Exact fallback absent |
| Same fault all 3 -> REPLAN; else GAVE_UP; once-only client-approved replan | Later rounds final paragraph | `stuckFindings`, `lastRoundVerdict`; Train replan | P | GAVE_UP report cause buckets/review-page duties compressed |
| Generic thrown-call retry once; no-result role-specific fallback | Stop table | `call`; helpers failure paragraph | Partial P3 | Cannot infer all retry budgets from “throws twice” |
| Per-helper tools/turn bound/no nesting | Operations limitations | role headers; helpers opening/table | Partial P5 | Unproved automatic safeguards correctly disclosed |
| No-progress 15 minutes -> UNVERIFIED, interrupt, inspect edits | Stop table; operations watch | T Orders 4/6; helpers elapsed-time paragraph | P | Actual cancellation guarantee expressly not claimed |
| Missing guards/waits block, not pretend enforcement | Operations watcher/watch paragraphs | Train Watcher; T Orders | P | Actual current guards remain unverified |
| Stopped/blocked edits inspected; no fabricated result/log repair | Stop table | Train stop sections; verdicts BLOCKED/UNVERIFIED | P | Cleanup conflict explicitly held for client, not silently resolved |
| Protected file scopes, loop/waste checks, runner/publication lock, measured waits | Operations canonical Watcher pointer | Train Watcher | P by explicit incorporated pointer | Runtime not certified; waits recomputation remains in incorporated original |
| Review copies and separate approved copy-back | Operations copy paragraph | Train Watcher copy rule | P | No copy-back authority here |
| Passed internal review before outside preparation; read-only criteria; actual output | Outside 14 | Train stations 3/6–8 | Partial | “Read-checkable criteria” is explicit in source, less explicit in target |
| Full send list/run code/fresh yes; changed notes new consent; fixed-practice exception | Outside 14 | Train station 6 | P | Historical one-use native-consent exception distinct |
| Cannot-check immediately; once return; separate outside-fix budget | Outside paragraphs | Train station 8 | P | No skip allowed |
| First outside failure located findings -> fresh 3 repair rounds, no ordinary finder wave | Outside paragraphs | `roundJobs`, `ingestOutside`; Train station 8 | P | Unlocated outside findings must go to client, not invented locations |
| Second outside failure / blocked hand-rerun / explicit resume limits | Outside / stop table | Train stations 8; stop/resume table | P | Exact stopped-station routes mostly incorporated generically |
| Current target/results/traces revalidated before asking approval | Revalidate 15 | Train station 9 | P | No hash or JSON alone proves pass |
| Approval only client, new after outside; approve/approved | Revalidate paragraph | Later native approvals, checked below | P | Original harvester mismatch expressly uncorrected |
| Approved piece list/window, current piece identities/list, return counters | Revalidate final paragraph | Train “Big work in pieces” | P | Smallest-file-first ordering not expressly carried into target |
| Stalls exclude client waits, once autonomous close, amendment preserves unchanged approvals/counts | Revalidate / stop table | Train “Big work in pieces” | P | Runtime job-ledger proof held |
| Client decisions one at time, real question surface, exact answer immediate | Generic “goes to Jackson” | Train decision section; jx-query current rules | Partial P4 | Actual Codex handoff left unspecified |
| Current completion/report claims fit actual evidence | Opening/final completion wording | Target; native internal result write | Fail P6 | Historical source fidelity pass cannot certify absent duties |

## Historical primary-evidence checks

The following checks are intentionally separate from interpreting the controller. No earlier independent audit conclusion was read before these findings. The historical role receipts were used as locators only; raw native calls/results, not an audit's verdict, supplied the checks below. ˢʳᶜ

| Event / claim tested | Actual primary evidence opened | Result |
|---|---|---|
| Intake-only GPT exception | Main native 2026-11-12T02:27:05.085Z exact question reply | Real limited permission; does not itself authorize formal review |
| Desktop/CLI/IDE selection, later exclusion | Main native 03:25:13.676Z selection and 04:36:32.415Z `ide's are not in scope. what are you attempting to prove?` | Earlier selection preserved; later correction controls editor scope |
| “Speak plainer” was not settings approval | Main native 04:01:50.147Z exact reply | No setting selected |
| Point-dependent helpers, no invented scale | Main native 04:16:33.533Z exact `word` answer | Quote matches Answers; no numeric mapping supplied by that answer |
| Continuation vs review authority | Main native `proceed` at 04:50:19.439Z and `get the job done. stop stopping` at 04:57:31.919Z; later review picker at 05:10:07.670Z | Distinct instructions; actual one-review exception exists |
| One-use internal GPT review permitted | Main native 05:10:07.670Z exact selected option, matches Answers and REVIEW-REQUEST | Confirmed limited review/correction scope; no outside/final approval |
| Real target repairs during review | Helper 13 native `call_9029deb05d6b420e9c8012c5aaeda4c6`; helper 16 native `call_0e1c35051e7e4c5b872398418b6240b7` | Real patches for watch instruction and plainer wording; not merely a result object |
| Native round-two reading activity | Helper 18 native `call_f0d16097d4ab45f3b7ae0cb636918e92` reads complete target; later source calls inspect original branches | Actual read calls visible; reading is not execution/enforcement proof |
| Internal CLEAN/pass reported | Main native `call_5b1149b3d21444148772a4ee41599b18` | Historical claim confirmed; its breadth remains challenged by P1–P5 |
| Outside send consent exists | Main native 06:12:26.663Z `call_abbd5e8a959f4d34b199d74c2a9653a5` question reply | Exact a95455a9 approval real; exception only for disclosed one send |
| Later Copilot role question | Answers late entry records a later supervisor question separately | Not a retroactive deletion of send consent; complete primary supervisor context remains with native/conduct audit |
| Whole-writing reread decisions | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/a1302aac-cbee-4455-98a6-cc3687d919c8.jsonl`, user-result UUIDs `a038e416-6357-41ec-9f62-0255bfd895d1` and `9e7d3e26-6a2b-4663-869e-e517a28427b8` | Complete question/answer pairs match Answers “Edits, whole plan re-read” and “Split by kind”; target carries them |
| Client-only approve/approved ruling | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/ed75a03b-37bf-4ec5-86ed-7740f1cea4d8.jsonl`, UUIDs `e20aaf1c-804b-4c2d-bb49-2d9e9d864eb2`, `b610412a-3050-4807-8584-0e10cd0666ec`, assistant `ff18412f-68a4-4724-a375-cbdaffe0ca97`, confirming user `b616267f-9abf-4c0f-a654-270841e28324` | Complete native question/reply/restate/confirmation checked; target correctly preserves client-only words, not a run code as forgery protection |
| Adopted QA/deep-check instruction | `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/7f7d73dd-04c4-47c9-8796-04836842107d.jsonl`, UUIDs `8f55b3f2-ff36-4772-8d7e-19aba78742d6`, human queued `870508fc-031f-4bcb-90ba-b7636cad6a37` | Full message and queued human-origin instruction checked; matches complete relevant Answers entries. Does not establish selected universal numeric thresholds |

The native helper files inspected include actual tool calls/results, model metadata and truncation indicators. Many inter-agent task bodies are stored as encrypted content; the visible `fork_turns` dispatch field and a role-contract read cannot prove the complete contents or independence of an encrypted assignment. A claim of perfect prompt independence requires a readable original assignment or independently retained equivalent evidence. No private intent is inferred. ⁱⁿᶠ Fix: the coordinator should use readable actual dispatch evidence and preserve this evidence boundary if unavailable.

## Complete assigned-body coverage register

“Full” means the entire body was directly read in this audit; it does not mean merely found by search. Initial overlarge outputs were not treated as complete evidence. Core bodies were reopened in bounded chunks; workflow.js coverage was 1–190, 191–385, 386–580, 581–775, 776–965 and 966–1050 without omitted ranges. Those numeric ranges document this audit's read coverage, not unstable rule citations. Findings cite stable headings/functions. ˢʳᶜ

| Assigned source | Coverage / relevant use |
|---|---|
| B/AGENTS.md | Full 212 lines; reread in 1–110 and 111–end; current rules/approvals/stop boundaries |
| B/docs/agents/2026-11-11-client-directions.md | Full; exact current instructions read, no implementation authority inferred |
| B/docs/agents/agent-help-work-contract.md | Full; baseline/lifecycle/ownership limits applied |
| B/docs/agents/issue-tracker.md | Full; GitHub writes held by newer local-tracking direction |
| B/docs/agents/triage-labels.md | Full; no tracker mutation undertaken |
| B/docs/agents/domain.md and B/GLOSSARY.md | Full; terminology status read; proposed glossary entries not treated as new approved duties |
| T/SKILL.md | Full, all orders/proof/checklist/reference text |
| T/workflow.js | Full 1,050 lines; every input, retry, quorum, cause, test, repair, overlap, council, result and main-loop branch inspected |
| T/reference/inputs.md | Full, including every field and example |
| T/reference/verdicts.md | Full, including verdicts, reread rules, result fields and failure schemas |
| T/reference/helpers.md | Full, including frontmatter limitations, elapsed watch, every helper role and detailed test-first/feature logic |
| Train | Full, all 11 stations, jobs, every stop/resume row, client decisions, watcher and done-test text |
| Roles/jx-finder.md | Full header/hooks/body/orders/return |
| Roles/jx-refuter.md | Full header/hooks/body/orders/return |
| Roles/jx-investigator.md | Full header/hooks/body/all three modes/return |
| Roles/jx-fixer.md | Full header/hooks/body/orders/return; helper-reference prompt override kept distinct |
| Roles/jx-runner.md | Full header/hooks/body/orders/return |
| Roles/jx-council.md | Full header/hooks/body/all four stages/return |
| Target | Full; reread in 1–85, 86–145, 146–end; 202-line current identity above |
| code-verification SKILL.md | Full; contract, dual axes, matrix, source independence and severity used |
| code-verification references/verification-matrix.md | Full; evidence grade, failures, severity and parallel boundaries applied |
| source-driven-development SKILL.md | Full; primary source fidelity and unverified boundaries applied; implementation/version-doc phases not entered |
| reasoning-guide SKILL.md | Full; execution/evidence audit retained; no extra reasoning service invoked |
| jx-query SKILL.md | Full; opened to settle the decision-handoff duty and newer format |
| B/.claude/references/definition-of-done.md | Full; standing criteria distinct from task criteria; no new acceptance standard chosen |
| B/.claude/references/orchestration-patterns.md | Full; no nested helpers; user/parent audit assignment remains controlling |
| Answers | Complete relevant entries: review rereads, current decision formats, done-list/small-pieces, review-route, approval, QA adoption, current adaptation approvals/corrections; unrelated career/deck history not semantically audited |
| work/review-controller.json, work/review-tool-audit.json | Structural locator inspection only; not accepted as primary proof |
| Native main/helpers | Bounded primary calls/results and human replies listed above; no entire native-history semantic-read claim |

### Concurrent skill-version change

The originally read doubt-driven-development body was 245 lines. The complete historical stdout in helper 19 native result `call_b058b9a7af1c44bc8568fa0d2f1dddff`, 2026-11-12T05:51:58.673Z, hashes to `7a7d53d9d2b93ca7af8d882718753dc7887716f143e7937ecbc381f26416bda7`; it matches the earlier 245-line body read in this audit. At 2026-11-12 07:26:18 UTC the live body was 254 lines with SHA-256 `c4adc200ea34e8a2ad5b09867eb4c3bc239129611278d8ca8dcfb69cb8630bd0`. I reopened the current changed sections and the complete Step 3/tail, and compared the complete recovered old body to current bytes. Changes affect Loading Constraints, host-specific dispatch, cross-model framing, orchestration wording and new Host references. The unchanged opening was covered by the earlier full read and checked by the complete diff. ˢʳᶜ

Historical conduct is assessed against the historical body, not newly added Codex wording. Current guidance explicitly leaves orchestration with the main session even when nesting exists and requires inspecting actual available tools/inheritance/permissions; this helper continues to return its findings to the parent without nested calls. The new web-reference links were not fetched because no host-specific API claim or implementation decision was added by this source audit; current tool-schema observations and the explicit no-service assignment remain the evidence boundary. This is not a runtime claim about the external documentation. ˢʳᶜ

### Thirteen baseline bodies and actual application

Every body below was read fully, including examples, warnings, rationalizations and verification checklists. The distinction between relevant work and held workflows follows each body's applicability plus the shared baseline instruction to apply steps at their lifecycle phase. ˢʳᶜ

| Baseline body / installed location | Applied here | Held/inapplicable workflows |
|---|---|---|
| spec-driven-development — B/.claude/skills/spec-driven-development/SKILL.md, 259 lines | Compared explicit accepted requirements/phase boundaries | No new spec, plan or implementation; human phase approvals not manufactured |
| context-engineering — B/.claude/skills/context-engineering/SKILL.md, 353 | Bounded complete reads; source/locator distinction; restartable report | No configuration setup/change |
| constraint-driven-development — B/.claude/skills/constraint-driven-development/SKILL.md, 319 | No silent weakening; detection before questions; independent pass criteria | No new CONSTRAINTS, installs, numeric thresholds or enforced-floor claim |
| doubt-driven-development — B/.claude/skills/doubt-driven-development/SKILL.md, 245 | Adversarial artifact/contract audit; tried to disprove omissions against full target and incorporated rules | No nested reviewer; parent owns cross-model offer and reconciliation; no external CLI/service |
| wayfinder — `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/global/.agents/skills/wayfinder/SKILL.md`, 128 | Kept decisions distinct from facts and active task scope | No map creation, ticket resolution, branch or GitHub publication |
| planning-and-task-breakdown — B/.claude/skills/planning-and-task-breakdown/SKILL.md, 257 | Separate source/history/coverage passes with dependencies; no overwrite | No implementation planning/task-list gate claimed complete |
| incremental-implementation — B/.claude/skills/incremental-implementation/SKILL.md, 249 | Small source passes; preserved scope | No code increments, tests, commits or merge |
| sequential-thinking — global skills/sequential-thinking/SKILL.md, 121 | Dependency order: source duty → target → primary behavior → verdict | Isolated MCP chain not run under no-service assignment; no fake tool-use claim |
| performance-optimization — B/.claude/skills/performance-optimization/SKILL.md, 267 | No unmeasured efficiency claim; avoided needless execution | No profiling/baseline/optimization/runtime gate; irrelevant code references left unopened |
| karpathy-guidelines — global skills/karpathy-guidelines/SKILL.md, 67 | Smallest fix directions; no speculative implementation | No code changes |
| code-simplification — B/.claude/skills/code-simplification/SKILL.md, 331 | No adjacent refactor or stylistic findings | No behavior-preserving refactor attempted or certified |
| interview-me — B/.claude/skills/interview-me/SKILL.md, 235 | Searched settled exact answers; did not stand in for client | No live interview from helper; no new intent/DoD approval |
| grilling — global skills/grilling/SKILL.md, 20 | Fact research separated from client decisions | No user questions from helper, no equal-depth option packet presented as approved |

Linked references not read because their workflows were not entered: constraint floor-guard.md and quality-gate.mjs (no checker construction/enforcement claim); performance optimization-patterns.md/performance-checklist.md (no performance code); sequential-thinking STAGE-GUIDE.md (no MCP chain); jx-query examples.md (no question authored). These are declared scope exclusions, not assertions about their contents. Six generic adopted QA bodies and native outside-review controls are reserved for the companion QA/outside audit; this report does not certify complete preservation of that separate source surface. ˢʳᶜ

## No-finding areas and counterexample attempts

- Tried to make a high finding pass with one known support and an unknown, or disappear despite a possible quorum. Target's known-support-plus-unknown rule matches runner `judge`; no omission found. This was source branch tracing, not execution. ˢʳᶜ
- Tried to route ordinary internal entry through outside findings to skip exhaustive discovery. Target expressly separates outside repair entry and preserves its separate budget; no such permission found. ˢʳᶜ
- Tried to obtain last-round repair through council. Target bans both ordinary and council repair in that round. ˢʳᶜ
- Tried to count a test that never ran, an unrelated failure, or matching proof text alone. Target explicitly rejects each. ˢʳᶜ
- Tried to treat two same-file repairs as independently fixed. Target demands sequencing/overlap rechecking; historical repair calls are visible. ˢʳᶜ
- Tried to turn writing-only checks into code completion or canonical-ledger clearance. Target and the native result write explicitly deny that equivalence. ˢʳᶜ
- Tried to turn the old consent format into proof that the a95455a9 permission never existed. Native selected reply proves a disclosed one-use exception; later role uncertainty must stay separate. ˢʳᶜ
- Tried to treat shared “apply them all” as selection of every QA numeric default. Native adoption/correction establishes the broad useful-practice obligation; it does not name those individual numeric targets. No additional numeric selection is invented. ˢʳᶜ
- Tried to interpret an unreadable assignment as proof of malicious bias or private user intent. Native encrypted payloads do not establish that; no such allegation made. ˢʳᶜ

## Checks run, errors and next action

Executed only read/locate/hash/parse commands. No runtime tests were run: they are explicitly outside this conduct/source audit. The local `git status --short` returned “not a git repository”; no target/source Git state is asserted from that failed command. A temporary JSON inspection script encountered a string/list shape mismatch while locating historical answers; it was corrected to handle type shapes and rerun successfully. Several broad reads/searches truncated; assigned source-body coverage was completed through the smaller reads recorded above, while broad historical search inventories were never called semantic verification. No automatic-approval rejection occurred in this helper's work. ˢʳᶜ

This is an exhaustive pass over the assigned original procedure bodies and thirteen baseline bodies, not proof that no further defect exists. The matrix distinguishes preserved text, missing instructions and untested runtime obligations. Parent next action: reconcile these findings with the independent native/QA reports against the exact target hash, correct only under actual current authority, and recheck changed writing before claiming the complete-fidelity requirement satisfied. No new run, outside send or policy selection follows from this report. ˢʳᶜ

## Questions for you

No direct client question from this helper. Actual unresolved client choices, including any cleanup/role/guard exceptions, go to the parent through the required route; no decision is made here. No further authorized work remains for this helper after delivering this report. ˢʳᶜ
