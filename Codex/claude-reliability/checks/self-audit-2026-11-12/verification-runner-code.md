# Independent verification: fixed native-case runner implementation

## Verdict

**Specification: Fail for current runnable readiness; Partial for fresh lifecycle proof. Engineering quality: Fail on the source-level evidence-validation findings below.** The fresh complete suite exits 1 because the runner refuses a changed relocation index. That refusal is the implemented guard working; it is not reproduced evidence of a process-cleanup defect. Source: raw `verification-historical-tests.txt`, current manifest/root-index hashes, primary `_verify_sources`; findings below. ˢʳᶜ

Primary only: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/claude-reliability-action-proof/control/run_native_case.py`, freshly read in full, SHA-256 `8ece9655e9c401864cdb1a9d3530e10f60e376d9d6baf61adcdf49a29648c205`. Caller tests, controller/checker and package data provide context, not wholesale approval. No reviewed code was imported, compiled, executed or repaired by this reviewer. Source: this review's read/hash commands and tool activity. ˢʳᶜ

## Observed current failure: stale bound relocation index

Confidence: high; demonstrated current command failure and independently checked hash mismatch. Classification: package/source incompatibility and incomplete executor preflight, not a proven runner lifecycle implementation failure. Source: fresh raw output and current source/hash reads. ˢʳᶜ

The raw receipt records the approved complete discovery command, 104 tests, six failures, 21 errors, exit 1 and no retry. A representative actual traceback is `_preflight -> _verify_package -> _verify_sources -> RuntimeError('relocation source binding differs')`. The snapshot/locking controls also fail because their expected seams are never reached; two reason-specific negative tests receive this earlier refusal instead of their intended reason. Source: raw command header, tracebacks and unittest summary in `verification-historical-tests.txt`. ˢʳᶜ

`_verify_sources` checks both the frozen relocation record and root `INDEX.md`. The manifest expects root-index SHA-256 `52d282ad8dd7dec4acac43d9717143904692735cb891d85bad949f0881ea624d`; current root-index bytes hash to `5c89f3fbfa9fa855db374b1c3178ea5a4659a8282f8da1ffbb0eb41ae8548954`. The current root index documents later investigation folders/status. Its changed hash independently explains this exact guard branch; it does not establish which edit first changed the old bytes. Source: current manifest, full current root INDEX read, current `shasum`, `_verify_sources`. ˢʳᶜ

The execution receipt's initial `preflight='PASS'` deliberately excluded that mutable root index. This was incomplete for actual runner readiness because the runner explicitly requires it. The receipt's later correction acknowledges the omission; this review's earlier safety snapshot also checked only the four approved-source entries and did not check this relocation-index dependency. The new evidence changes the earlier safety conclusion from “inspected source/hash/path conditions ready” to “source closure inspected, runnable package binding fails before lifecycle.” Source: executor header/correction, earlier `verification-runner-tests.md` snapshot boundary, current guard/hash evidence. ˢʳᶜ

Fix direction: obtain a separately approved way to reconcile the current root index with the frozen relocation binding and rerun only after that change is independently reviewed. Do not silently skip the check, rewrite historic evidence or present passing negative tests from this run as proof they reached their intended behavior. No reconciliation or rerun occurred here. Source: approved plan mismatch-stop rule and current task's no-repair boundary. ˢʳᶜ

## Source findings

### Medium: prior snapshots are accepted by shape without checking saved bytes against their hashes

Confidence: high in source checks; malformed-record scenario unexecuted. Location: `_require_capture_fields`, `_require_finished_case`, `_check_prior`. ˢʳᶜ

The approved runner must preserve exact before/after bytes with base64, lengths and SHA-256, and refuse unfinished case evidence before a new claim. Source: approved live-proof plan, “Fixed runner behavior to build and check.” ˢʳᶜ

`_require_capture_fields` checks key sets and broad types. It does not decode base64, compare its byte length/hash, require a digest for a present snapshot, or require absent snapshots to have null bytes/hash and length zero. For example, its predicates permit `present=true`, `base64='not-base64'`, `length=0`, `sha256=null`. `_require_finished_case` verifies lifecycle flags, checker result shape and actual raw stdout/stderr hashes, but does not further validate the saved state/candidate/log snapshots. Source: exact predicate bodies and call order in `_check_prior`. ˢʳᶜ

Conditional consequence: a syntactically complete prior record with damaged saved snapshot contents can clear the continuation guard, although the exact earlier bytes can no longer be established from that record. This is not a reproduced corrupt-file case; no new reproduction is authorized. ⁱⁿᶠ Fix: strictly decode each saved snapshot, recompute length/digest, enforce present/absent consistency and reject any inconsistency before reserving a later case.

This finding concerns checking retained host evidence after damage, not a claim that the worker has write access to its record. Source: host-owned record design and `_check_prior`. ˢʳᶜ

### Medium: failed final record persistence can leave readable completion that permits continuation

Confidence: high in operation order; runtime I/O-fault consequence unexecuted. Location: `_write_fd`, `_persist_record`, `_persist_owned_record`, `_finish_owned`, `_require_finished_case`. ˢʳᶜ

`_execute` sets status complete after a successful child. `_finish_owned` captures after-evidence and finalizes state, then `_persist_owned_record` writes the final record. `_write_fd` writes/truncates/flushes the full serialized record and only then fsyncs; `_persist_record` checks readback afterward. Source: those complete function bodies. ˢʳᶜ

If fsync or readback fails after the full record is readable, `_finish_owned` catches the error and changes only the in-memory object to `status='failed'` plus `record_error`. It does not invalidate the readable on-disk complete record or retain an independently checked failure marker. `_check_prior` later reads that disk record; if its complete/capture/stream/checker conditions match, `_require_finished_case` permits another case. Source: `_finish_owned`, `_persist_owned_record`, `_persist_record`, `_check_prior`, `_require_finished_case`. ˢʳᶜ

Conditional consequence: the caller can receive a failed persistence result while a later invocation considers the earlier case finished and continues. This is a source counterexample about readable data after a persistence error, not a claim about actual power-loss recovery or a reproduced I/O failure. ⁱⁿᶠ Fix: retain a read-checked incomplete/error condition through final verified persistence; after separate authorization, test failure specifically after the final complete bytes are written and then call the next-case path.

The plan requires incomplete evidence preserved and failed transitions reported, with continuation blocked for unfinished work. The current error is reported to the immediate caller, but that reported failure is not necessarily what continuation reads from disk. Source: plan “Fixed runner behavior to build and check”; primary function sequence above. ˢʳᶜ

Other guards do not close this conditional path: `_finish_owned` calls `_finalize` before final record persistence. In the successful-final-block branch, `_finalize` has already replaced/read back real fixture state as exactly INACTIVE. A different next-case `_claim` reruns package/controller/log checks, calls controller `_validate_state`, and requires `state == INACTIVE`; that state now satisfies the guard. `_check_prior` then sees the fully readable complete prior record, complete captures, artifact checker returncode 0 or 1 and matching raw-stream hashes; no separate in-memory `record_error` is available to it. This trace assumes unchanged valid inputs and successful final blocking; if final blocking fails or state remains active, the next claim instead refuses. Source: `_finish_owned`, `_finalize`, `_claim`, `_check_prior`, `_require_finished_case`; context controller `_validate_state`. This concerns permission to start another case, not artifact validity or native acceptance. ˢʳᶜ

## Full implementation review

### Entry, package and effects

`main` accepts one of six literal cases and no public root/executable/prompt/environment overrides. Private unit overrides are constrained to one canonical fixture child and the exact fixed Python dummy argv. `_verify_package` checks complete immutable inventory/hashes, approved source references, relocation bindings and reviewed evidence before `_claim` repeats preflight under the state lock. Source: `main`, `run_case`, `_fixture`, `_preflight`, `_verify_package`, `_verify_sources`, `_verify_reviews`. ˢʳᶜ

Preflight failures before successful claim do not finalize another case. `_reserve` uses exclusive file creation. `_claim` snapshots and persists before-bytes and ownership before `_prepare` removes the sole fixed regular single-link candidate and atomically activates the selected case. Partial reservation/persistence failure preserves its incomplete evidence rather than automatically deleting it. Source: `_reserve`, `_claim`, `_prepare`, `run_case`. ˢʳᶜ

Write scope is the fixed candidate removal, trusted state replacement, three case evidence files and selected child effects. There is no Git operation, configuration installation, generic shell command, retry/case loop or manual profile cleanup. `_launch` uses shell=false, worker cwd, a new session/process group and two explicit process environment additions without dumping the inherited environment. Native client ordinary profile effects remain a separate approved-launch question. Source: complete source; `_launch`; approved plan “Separate later live approval.” ˢʳᶜ

`_native_argv` validates fixed client alias/hash and builds restricted Read/Write launch arguments, strict empty MCP configuration, no permission prompts/session persistence, Sonnet and a four/five-turn cap. This is static argument construction, not proof those controls are effective or currently supported by the installed client. The native branch was not executed in this review or the owned-dummy suite. Source: `_native_argv`, test fixture overrides, current raw command scope. ˢʳᶜ

### Paths, locking and ownership

`_path` checks absolute traversal-free paths, real ancestors, regular nonsymlink single-link files; `_read` checks the opened descriptor again. State changes use one stable lock and an exclusive temp followed by file fsync, rename and directory fsync. `_claim` checks exact initial state under lock; `_finalize` and `_persist_owned_record` recheck case/owner token before changing host data. Source: `_path`, `_read`, `_locked`, `_replace_state`, `_claim`, `_finalize`, `_persist_owned_record`. ˢʳᶜ

These checks depend on trusted parent directories and cooperating lock users. They do not make path-check/open/rename sequences immune to an external actor swapping directory entries, nor stop an external writer replacing the lock inode. No such actor or worker privilege is demonstrated here. Source: separate path checks/open calls and advisory-lock use in those functions. ˢʳᶜ

The runner's initial-state route calls the controller's explicit state-type validator before dictionary equality. Finalization uses serialized equality and explicit revision/boolean checks. This avoids the initial bool/numeric-type weakness identified in the separate release implementation. Source: `_claim`, `_finalize`, context controller `_validate_state`. ˢʳᶜ

### Process lifetime, cancellation and timeout

The timeout deadline is set before launch and shared by nonblocking prompt delivery and child wait. The child's handle is retained immediately after Popen returns, before delivery; cancellation later can find it. BrokenPipe during delivery is swallowed, so records do not themselves distinguish full prompt delivery from an early pipe close. Actual task attempts/results still need separate native evidence. Source: `_execute`, `_launch`, `_deliver_prompt`, `_remaining_budget`. ˢʳᶜ

`waitid(...WNOWAIT)` retains the leader identity. `_quiesce` inspects only the owned group, sends TERM then KILL if needed, checks remaining group members, and reaps only after quiescence. After-capture/checking runs only when the record says quiescent. Cleanup failure is retained, final blocking is attempted, and a failed/incomplete record blocks ordinary continuation subject to the evidence findings above. Source: `_observe`, `_group_alive`, `_signal_group`, `_quiesce`, `_finish_owned`. ˢʳᶜ

Main's SIGINT/SIGTERM handlers set a pending signal checked during prompt/wait and before completion; prior handlers are restored. Initial process creation, preflight, blocking lock acquisition, repeated process-inspection commands and final evidence work are not covered by a single strict total deadline. The source docstring acknowledges initial creation; individual ps/checker timeouts do not make the full run strictly bounded. Source: `main`, `_interrupt`, `_check_interrupted`, `_locked`, `_quiesce`, `_check_artifact`, source docstring. ˢʳᶜ

Process-group cleanup proves at most the recorded group is stopped. A descendant that leaves that group is not found by the group-only inspection. No such behavior was observed, and the approved local dummy descendant remains in-group. Source: `_group_alive` selection and dummy source in caller tests. ˢʳᶜ

### Capture, checker and reporting

Snapshots preserve file presence, raw bytes as base64, byte lengths and hashes. Cumulative decision-log prefix replacement fails capture; the suffix is retained. Raw stdout/stderr are separate files and hashed after group quiescence. Current candidate and checker source hash are reread before the fixed Python checker CLI. Candidate code is never executed. Source: `_snapshot_file`, `_snapshot`, `_after`, `_check_artifact`. ˢʳᶜ

Checker status/diagnostics are retained with artifact_only scope. A checker exit 1 is deliberately compatible with lifecycle status complete; it means the case was captured, not that content passed or enforcement worked. `main` returns success for complete lifecycle, not semantic/native approval. Consumers must inspect `artifact_check` and native attempts/results separately. Source: `_check_artifact`, `_execute`, `main`; approved plan artifact-only distinction and caller invalid-artifact controls. ˢʳᶜ

Raw child streams remain byte-preserving files. Checker diagnostics are decoded with replacement for invalid UTF-8; the fixed reviewed checker emits JSON/text, but arbitrary binary diagnostics would not be lossless in the record. Raw stream files are not explicitly fsynced by this runner, so crash durability of every stream byte is not established by hashing readable bytes. These are retained evidence limits, not observed corruption. Source: `_check_artifact`, `_open_stream`, `_after`, `_write_fd`. ˢʳᶜ

### Readability, maintenance and performance

Functions are separated around preflight, claim, process lifetime, capture and final persistence; error fields distinguish preparation, cleanup, capture, final blocking and record persistence. Private cross-calls into controller validation create coupling that requires coordinated review when controller APIs change. Source: complete function inventory and call sites. ˢʳᶜ

Preflight repeatedly hashes the package and rereads evidence; full snapshots and JSON are held in memory, and raw child output has no byte cap. With six bounded cases this is straightforward local code, but no output-volume, large-log, memory or runtime performance measurement is supplied by the present run. No speculative speed defect is claimed. Source: `_verify_package`, `_snapshot_file`, `_json`, `_after`, fixed CASES; failed current run. ˢʳᶜ

## Coverage and evidence limits

| Requirement group | Current evidence | Result |
| --- | --- | --- |
| Refuse current package/source mismatch before mutation | Fresh relocation refusal and current hashes | Pass for this guard only |
| Current executable readiness | Frozen root-index binding differs | Fail |
| Lock ownership / exact before-bytes / owned process cleanup / timeout / cancellation | Complete source trace and existing tests; current lifecycle tests stop earlier | Partial |
| Prior captured-evidence integrity before continuation | Shape-only snapshot validation | Fail on source-level malformed-snapshot path |
| Final record failure must remain visible to continuation | In-memory failure update can differ from readable disk complete record | Fail on conditional source path |
| Separate artifact validity from native success | Explicit artifact_only record and lifecycle status | Source-supported; no native acceptance proof |
| Actual Claude restrictions/tool attempts/results/current client identity | Native branch unexecuted | Inconclusive |
| All fourteen root containment obligations | One bounded runner; no general semantic/research/skills/human-intent enforcement | Incomplete, as plan explicitly retains |

Source: named primary functions, current raw test output, approved live-proof plan and main specification already opened in this reviewer session. ˢʳᶜ

The failed current suite does not supersede historical local success by proving lifecycle regressions; it supplies a new current package-binding failure. Some broad negative tests are green because this earlier guard refuses first, so their current green count is not proof of the intended later refusal. Source: raw output, preflight call order and caller assertion helpers. ˢʳᶜ

## Unperformed work and next action

Only source/data reads, hashes and scoped searches ran in this review. No target execution/import/compilation, new test or reproduction, native client call, service request, package reconciliation, implementation/settings/Git repair or retry occurred. Source: tool activity and review boundary. ˢʳᶜ

Coordinator: preserve current failed evidence; reconcile authority for the stale binding before any later run, independently review the two named evidence-validation paths, and seek separate permission before adding fault controls or changing code. Source: current observed failure, source findings and no-repair instruction. ˢʳᶜ

## Questions for you

No questions. No new run or repair is authorized by this receipt. Source: delegated boundary. ˢʳᶜ
