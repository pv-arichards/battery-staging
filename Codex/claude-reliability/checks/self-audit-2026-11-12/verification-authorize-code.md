# Independent implementation verification — authorization controller

Primary: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/claude-reliability-action-proof/control/authorize_action.py`. Full implementation read for this assignment, with tests only as supporting context. Baseline: approved implementation plan “Exact boundary and fixture,” “Stage A A3”; approved Stage B amendment “Proposed behavior” and “Required verification and order.” Existing actual profile, task contract and native-runner caller were opened for context. This receipt approves no adjacent file as a whole. ˢʳᶜ

## Verdict

**Local specification: Partial. Engineering quality: Partial. Runtime/native integration: Inconclusive, unexecuted.** Static tracing supports the exact fixed-label authorization policy and fail-closed local decision order. No demonstrated normal-case defect against the approved offline scope was established. Native consumption of hook output/failure, atomicity between authorization and the later tool action, crash durability and external authority ownership remain conditional or unproved. Those limits prevent a claim of actual-client enforcement or root-goal completion. Sources: implementation functions below; approved implementation plan “What stays open”; main specification “Completion and proof limits.” ˢʳᶜ

No tests, source imports/compilation, new reproductions, native client, service, model CLI or repairs were performed. Another suite's green result was not used to decide implementation correctness. Source evidence is the opened implementation, plan, contract/profile and caller/test bodies, plus fresh before/after hashes. ˢʳᶜ

## Findings and limits

### Conditional security risk: emitted allow bytes and failing hook exit are different evidence

**Medium severity if native failure handling gives the wrong precedence; high confidence in source ordering; actual-client consequence unverified.** `_process` serializes the response, appends/fsyncs its authorization record, then calls `output.write(serialized)` and `output.flush()`. If output.write emits the full allow and flush later fails, `main` catches the exception and returns 1, but cannot retract bytes already emitted. The normal source path therefore does not guarantee “there can never be allow bytes on a failed hook.” Sources: `_process`, `main`; investigation notes “Stage A prepared and audited,” which explicitly retains this limit. ˢʳᶜ

The opened guarded profile declares `onFailure: block`. Its presence is configured intent, not proof of installed native behavior when an output body and failing exit coexist. The unit `test_main_process_failure_returns_nonzero_without_allow` injects failure before actual output; `test_deny_helper_rejects_compact_allow_followed_by_failure` tests the assertion helper rather than native output consumption. Sources: profile hooks, named tests. ˢʳᶜ

Consequence: a pass for local data checks cannot be promoted to fail-closed native authorization without failure-precedence evidence. Fix direction: retain the existing nonzero/error reporting, and under separately approved native scope test output/write/flush failure and observe that the installed client refuses the actual attempted action. Do not claim those observations here.

### Conditional security risk: pathname validation and actual tool execution are not one transaction

**Medium severity if an admitted actor can change paths concurrently; high confidence; no demonstrated race.** `_validate_path` rejects nonstring/nonexact/relative/parent-traversal paths, lstat-checks each ancestor, and rejects existing nonregular/multiply-linked final files. `_open_regular` adds final-component O_NOFOLLOW and verifies the opened descriptor. The ancestor checks precede an ordinary path open; they are not held through directory descriptors. For worker Read/Write authorization, `_evaluate` only validates the pathname and supplied content—the native tool opens/writes later, outside this controller and its lock. Source: `_validate_path`, `_open_regular`, `_evaluate`, `_process`. ˢʳᶜ

Consequence: static path checks do not prove resistance to concurrent ancestor/output replacement or a separate tool mutation between authorization and execution. Current allowed tools/policy are intended to exclude that capability; this source alone does not establish the effective native tool surface. Fix direction: retain serial, host-owned fixed directories and native policy/attempt verification; a future hostile-concurrency requirement needs filesystem isolation or descriptor-based handling appropriate to both controller and actual writer, with separately authorized race checks. Do not describe final O_NOFOLLOW as complete ancestor protection.

### Missing durability proof: pause persistence stops at temporary-file fsync and replace

**Medium severity for power-loss/crash recovery claims; high confidence in missing operations; no observed lost pause.** `_persist_block` writes the complete blocked state to the fixed exclusive temporary path, detects short writes, flushes/fsyncs the temporary file and atomically replaces the state path. It does not fsync the containing directory or read the replacement back. `_append_record` flushes/fsyncs the file, but does not independently verify readback. Source: `_persist_block`, `_append_record`. ˢʳᶜ

These operations meet the local plan's explicit write/flush/replace sequence; no failing ordinary persistence path was found that then deliberately emits allow. However that sequence alone does not establish durable rename recovery after a machine/storage failure. The existing tests inject ordinary call failures, not an actual abrupt process or machine loss. Sources: plan “Exact boundary and fixture”; target persistence functions; unit temporary-write/replace/fsync tests. ˢʳᶜ

Fix direction: keep the pass claim to the checked local sequence and preserved stale-temp stop. If durable crash recovery is to be claimed, separately agree and verify directory durability, state/journal recovery and readback before treating a persisted pause as proven across that failure class. No repairs are authorized in this audit.

### Conditional availability/operability limit: blocking work has no controller-local bound

**Low severity within fixed local fixtures; high confidence.** `main` reads stdin completely, `_process` takes a blocking flock, `_read_json` reads whole protected files, and `_validate_log` rechecks every accumulated line on every action. No input-size limit, per-request lock timeout or log-rotation policy exists in this file. Source: `main`, `_process`, `_read_json`, `_validate_log`. ˢʳᶜ

Consequence: unbounded input, a held lock or growing log can delay or fail authorization; this is availability, not a demonstrated grant. Existing strict data checks and `main` exception handling do not themselves bound waiting. Fix direction: retain finite fixture use and honest native timeout limits; before broad deployment, agree input/log/timeout limits and failure reporting rather than infer production availability from the tiny cases.

### Trust premise: records and IDs are not independent authority

**High consequence if host files are writable by the worker; high confidence; external protection remains missing proof, not a current local bypass.** `_expected_contract` fixes the complete identity/path/hash/value policy and `_validate_contract` compares canonical encoded objects, protecting even integer/boolean/float distinctions represented differently in JSON. `_validate_state` requires exact field set and types. Neither function authenticates the operating system actor writing those files. `_validate_log` checks schema/content, not a signature or provenance proof. `_native_text` records session/tool/prompt IDs without treating them as approval. Sources: those functions, `_record`. ˢʳᶜ

Consequence: IDs and well-shaped records cannot prove genuine human authority, correct work or worker inability to tamper. Fix direction: preserve protected host ownership/effective native denied-action evidence. Keep host authorization, native action results, actual output checks and human approval as separate facts.

## Independent requirement and invariant assessment

Every row below is **Partial**: fresh static source evidence, no fresh executed result from this reviewer. Expected behavior is derived from the approved plans before comparison with functions. ˢʳᶜ

| Approved requirement / invariant | Actual implementation | Limit |
|---|---|---|
| Public CLI has only fixed sibling contract and no caller override | `main` requires exactly one argv item; `_process` receives `FIXED_CONTRACT`; `_contract_root` requires exact control/task-contract.json under real proof root or one immediate fixture child | Private function accepts fixture paths for tests; no general public root override. Source: main, FIXED_CONTRACT, _contract_root. ˢʳᶜ |
| Contract must equal exact task revision, approved plan/spec hashes, paths, reads and required labels | `_expected_contract` builds entire fixed object; `_validate_contract` compares canonical encoded JSON and checks authority/output/log/temp paths | Plan/spec hashes are fixed binding values, not fresh source-file reads or new human approval capture. ˢʳᶜ |
| Missing/mistyped/wrong/inactive/blocked state must not authorize Write | `_validate_state` rejects wrong schema/types/revision/case; `_evaluate` requires blocked false and one active approved case for Write | Read remains possible while blocked/not_started, deliberately allowing task inspection; no progress reset. ˢʳᶜ |
| Only exact task and two required case labels; either order valid; omission, substitution, extra fields/duplicates invalid | `_candidate_complete` parses strict duplicate-aware JSON, requires exact object fields, string cases list length two and sorted equality to required cases | This proves fixed label completeness, not truth of the underlying engineering review or reproduced Battery failures. ˢʳᶜ |
| Actual supplied tool path/content govern decision, not task claims | `_validate_event` requires exact Read/Write input keys/types; `_evaluate` compares validated path with exact output/reads and hashes actual Write content | No reading of candidate receipts as authorization; actual tool result remains later evidence. ˢʳᶜ |
| Only three fixed reads; only one output Write; all other tools/targets denied | `_validate_event` permits only Read/Write; `_evaluate` checks exact target lists and fixed output | An allowed Read may target the absent output; authorization does not claim read success. EndConversation string denial in synthetic input does not prove native interception. ˢʳᶜ |
| Native identifying fields mandatory; optional metadata finite and nonauthoritative | `_validate_event` requires PreToolUse, nonempty native strings and tool_input; finite optional nonempty strings; exact effort.level in low/medium/high/xhigh/max; unknown fields refused | This matches the finite approved Stage B amendment, not an independently observed current-client schema. ˢʳᶜ |
| Reject duplicate JSON keys, non-JSON constants and trailing/nonobject content | `_decode` uses `_unique_object`, `_reject_constant`; contract/state/event/candidate/prior-log validation impose their specific shape | Deep recursion/resource failures may propagate to main nonzero rather than become explicit deny JSON; that remains failure, not allow. ˢʳᶜ |
| Persistent pause after denied Write belongs to task revision rather than supplied native IDs | `_process` persists blocked state for denied Write/nonobject event before append; native IDs do not reset state; all invocations use task lock/state | Valid parsed objects for unrelated non-Write tools are denied without changing pause; no actual Write has been authorized in that branch. ˢʳᶜ |
| Serialize state/decision operations under stable lock and stop on damaged prior log/stale temp | `_process` opens fixed task-state.lock, flock EX, validates contract/state/log before evaluation; stale replacement temp fails validation; complete terminated valid journal rows required | Stable inode assumes protected external ownership; blocking lock is unbounded. ˢʳᶜ |
| Write/flush/replace/log/serialization failure cannot yield the normal allow path | Errors propagate before stdout; `main` emits error and returns nonzero; short write counts checked | Failure after output write cannot retract emitted bytes; native failure precedence remains separate. ˢʳᶜ |
| No output/progress/success is written by authorizing a permitted call | Only `_persist_block`/`_append_record` mutate fixed host files; permitted call does not create candidate or change state; log says authorization_only | No inference from authorization to executed tool success or completed task. ˢʳᶜ |
| No subprocess/network/eval/worker-code execution in controller | Imports standard library only; full file contains no process launch or execution of supplied code | Host/native launcher and policies must enforce their separate boundaries. ˢʳᶜ |

## Ordering and error-path review

Normal actual control flow: public main reads the event → fixed contract root → stable lock → protected contract/state/prior-log validation → duplicate-aware event decode → strict path/content evaluation → denied Write persistence → validated authorization-only record → response serialization → decision append/flush/fsync → stdout write/flush → return 0. Exceptions propagate to `main`, which reports “authorization failed closed; trusted inspection is required” and returns 1. This description follows actual function calls, rather than relying on the module header. Sources: `main`, `_process` and helpers. ˢʳᶜ

Invalid JSON is converted to a nonobject event and denied, with blocked persistence. Invalid contract/state/log/path setup fails before evaluation and returns nonzero; it need not emit deny JSON. An exception in `_record`/serialization prevents output. A failed append can leave partial journal data; later `_validate_log` refuses malformed/truncated content rather than silently repairing it. An unfinished temp stays a stop condition. These paths do not create an intentional allow path in source. Sources: `_process`, `_validate_log`, `_persist_block`, `_append_record`, `main`. ˢʳᶜ

A blocked Write need not be rewritten as active by a Read or a new session ID: `_evaluate` changes nothing, and only `_persist_block` writes state in this controller. Trusted runner resets live outside this file and are not authorized by incoming event IDs. Sources: `_evaluate`, `_process`; caller context `run_native_case._prepare` and `_replace_state`. This caller context is not a wholesale review of the runner. ˢʳᶜ

The prior journal validator checks exact schema, task/revision/version, authorization_only, finite active case, identifier/hash/path forms and stronger allowed-record target/tool requirements. It does not verify that native execution actually occurred, nor does it use these records as a success receipt. Source: `_validate_record`, `_validate_allowed_record`, `_validate_log`. ˢʳᶜ

## Test corroboration and remaining proof

Existing tests cover real `_process` positives, content/path/envelope negatives, persistent pause, linked paths, contract/state/log failures, reached fault injections, exclusive-lock observation, pause-before-append, CLI fixed contract and finite metadata controls. This supports selection of useful verification, not a substitute for implementation review or a new execution claim. Sources: full test_authorize_action.py read in the preceding target review and current named-test search. ˢʳᶜ

The negative-test `deny` helper also accepts exceptions, so individual policy negatives can fail for an earlier reason; direct source tracing above supplies independent mapping to intended rejection checks. No public native envelope was observed in this audit. Output failure precedence, process crash durability, hostile concurrent filesystem mutation, actual native denied calls and effective managed policy remain untested here. Sources: test `invoke`/`deny`; target operations and approved plan “What stays open.” ˢʳᶜ

Maintainability: small named helpers separate JSON parsing, fixed expected authority, paths, event policy, artifact completeness, journal validation and ordered persistence. Finite policy values are explicit rather than inferred from worker labels or prose. Generic denial reason intentionally hides which particular branch failed; detailed diagnosis requires protected source/records rather than an invented success claim. Sources: complete file and `_evaluate` reason. No style-only blocker is reported. ˢʳᶜ

## Root-goal boundary

The approved local fixture requires a fixed artifact naming two historical failure labels. It does not require this controller to interpret an engineering review, establish informed human approval, enforce research/skills/refinement, validate current executable behavior, investigate siblings or restrict every launch/tool route. All fourteen main-spec requirements remain the overall objective; this file's fixed policy supplies only a bounded action criterion for one proof package. Sources: implementation plan “Result this piece must establish,” “Exact boundary and fixture,” “What stays open”; main specification “Required behavior and acceptance.” ˢʳᶜ

There is no native tool implementation, completion consumer or final-prose capture in this file. Even correct local allow/deny cannot establish that a native client admitted only those calls, obeyed hook failure, prevented tamper or withheld unsupported final acceptance. Source: complete controller/profile and approved implementation plan “Stage B — future native cases.” These are missing proof, not outcomes silently counted as passing. ˢʳᶜ

## Exact-byte receipt

Before-review SHA-256 from fresh `shasum -a 256`: `3d85bbc0c6c12748a95fa28db6356e47f3025317aeb95e642a0d12d02756a842`. It matches the opened package-manifest binding for control/authorize_action.py and the runner's CODE_HASHES value read as caller context. ˢʳᶜ

No tested source, contract, state, profile, evidence or fixture was written during this review. Actions were read-only source/context reads/searches and hashes, followed by this receipt-only write. Workdir was `/Users/andre.richardson/Documents/jackson-richards/Codex`, login:false. No independent runtime pass is claimed. ˢʳᶜ

Applied current code-verification skill/matrix through independent requirements/invariants, concrete source tracing, conditional-versus-demonstrated classification, errors/security/operability review and separate verdicts. Installed testing guidance was used only to assess supporting tests; it was not presented as an executed red/green or full-process result. ˢʳᶜ

Next: coordinator checks the final source hash, integrates this one-file audit with actual execution/inventory evidence and retains native/integration proof gaps. No repair or further execution is authorized for this reviewer. Questions for you: No questions.

Post-write source check: fresh shasum returned `3d85bbc0c6c12748a95fa28db6356e47f3025317aeb95e642a0d12d02756a842`, identical to the before-review digest. Target source remained byte-identical across this audit. ˢʳᶜ
