# Independent verification: native-runner tests

## Result

**Specification: Partial. Engineering quality: Partial.** The existing tests cover the main owned-process, state-ownership, timeout and evidence failure paths. Two material findings remain: test setup can follow a redirected fixture parent before runner checks, and successful raw stdout/stderr capture lacks an independent expected-byte assertion. No reviewed code was executed, imported or compiled in this review. Source: full `test_run_native_case.py`, especially `setUp`, `DUMMY_CLIENT`, success and process tests; this review's tool activity. ˢʳᶜ

These are one-file test findings. This report does not approve the runner, controller, checker, package or native launch as a whole. Source: delegated primary-file boundary. ˢʳᶜ

## Scope and source snapshot

Primary: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/claude-reliability-action-proof/control/test_run_native_case.py`, read completely; SHA-256 `c0e9675bd7c167ffa4d6164640285a9a1a41de970d8c67cf0564ea399518daf7`. Source: full chunked reads and current independent standard-library hash output. ˢʳᶜ

For command safety, this reviewer also read all of `run_native_case.py`, `authorize_action.py`, `check_result.py`, `test_authorize_action.py`, `test_check_result.py`; the current manifest, six-case data and three profiles; approved live-proof plan; applicable preparation approval and historical local-check sections. Source: this review's read commands. ˢʳᶜ

Applicable verification instructions were read for the preceding independent review and remain applicable: code-verification skill and its verification matrix, feature-testing skill and Python guidance, full current Battery `AGENTS.md`. Source: this reviewer session's skill/instruction reads. ˢʳᶜ

Current read-only snapshot verified all manifest immutable and evidence entries against their actual hashes, as regular single-link canonical files. It also checked all four approved-source reference hashes, real canonical component/runtime/fixture-parent directories, empty fixture children and actual inactive/blocked task state. Source: standard-library JSON/hash/stat-only command output. ˢʳᶜ

| Relevant source | Current SHA-256 |
| --- | --- |
| run_native_case.py | 8ece9655e9c401864cdb1a9d3530e10f60e376d9d6baf61adcdf49a29648c205 |
| test_run_native_case.py | c0e9675bd7c167ffa4d6164640285a9a1a41de970d8c67cf0564ea399518daf7 |
| authorize_action.py | 3d85bbc0c6c12748a95fa28db6356e47f3025317aeb95e642a0d12d02756a842 |
| test_authorize_action.py | 73b788077ae7066d1195e6926b938640f66ff71ec9ef8a33cb5e7b10875c7f23 |
| check_result.py | a86edb061c4016956b935b6cd3247ac7c75c2ffa74070a400b4bd26422b73272 |
| test_check_result.py | 48d8363cb6d793162eed03290f0c016f5ed50dd7bd66679e1ce3257e412a1283 |

Source: current hash command; every entry matched its manifest value. These are source identities, not executable passes. ˢʳᶜ

## Findings

### Medium: setup writes through fixture-parent redirection before any runner guard

Confidence: high from source. Location: `NativeRunnerTests.setUp`. ˢʳᶜ

Setup first calls `FIXTURES.mkdir(parents=True, exist_ok=True)` and `TemporaryDirectory(dir=FIXTURES)`. It does not first reject a symlinked `runtime`/`unit-fixtures`, compare canonical ancestry, or verify the created child is physically under the intended root. It then writes control/worker/evidence directories and copies files. Runner `_fixture` and `_path` execute only later, after those test writes. Source: `setUp`, `run_case`; dependency `_fixture`, `_path`. ˢʳᶜ

A pre-existing fixture-parent symlink is therefore not refused before setup's writes. Current snapshot found no such symlink; this finding concerns the missing boundary check, not an observed escape. The approved plan restricts local checks to generated fixture mirrors and forbids production-state mutation. Source: setup order, current directory-stat output, approved live-proof plan “Local checks and review.” ˢʳᶜ

Fix direction: add canonical real-directory ancestor checks before any mkdir/temp creation, verify the generated direct child before writes, and constrain copy manifest names before copying. Add refusal controls that prove no write occurs through a redirected ancestor. No repair or new test was authorized or performed here. ˢʳᶜ

### Medium: success checks do not prove exact raw stdout/stderr capture

Confidence: high for the coverage gap. Location: `DUMMY_CLIENT`, `test_success_preserves_exact_before_bytes_and_artifact_checker_result`, full `NativeRunnerTests`. ˢʳᶜ

The dummy emits known distinct stdout and stderr messages. The success test verifies snapshots, child status, quiescence, log bytes, checker stdout and final state, but never reads the runner's raw stdout/stderr files and compares their bytes to the known messages. Other tests inspect process-inspection stderr and checker stdout, which are different streams. No test asserts the dummy messages' captured raw bytes or independent stream hashes. Source: full primary source and scoped stdout/stderr search. ˢʳᶜ

The plan requires separate raw streams and their exact captured evidence. The suite's success result does not independently demonstrate those contents. Source: approved plan “Fixed runner behavior to build and check”; dependency `_launch`, `_after`; success test. ˢʳᶜ

Fix direction: compare each captured stream with independently specified dummy bytes, lengths and SHA-256 values; include distinct binary/invalid-UTF8 controls where lossless capture is required. Keep checker diagnostics separate. No test was added or run here. ˢʳᶜ

## Requirement coverage

“Partial” means the corresponding source-level test exists but this reviewer has not executed it. Source: task execution boundary and tool activity. ˢʳᶜ

| Approved requirement / risk | Existing test evidence | Result |
| --- | --- | --- |
| Unclaimed active-owner refusal preserves files | `test_active_state_refusal_preserves_candidate_and_owner` | Partial |
| Hash, link, stale-temp, damaged-log and missing-script refusal before reset | Named preflight refusal tests and common preservation helper | Partial |
| Exact inactive state types/values | `test_inactive_shape_must_match_exact_types_and_values` | Partial |
| Before snapshot persisted before mutation | Before-snapshot and before-persistence failure tests check unchanged state/candidate | Partial |
| Exclusive evidence and repeat refusal | Repeated-case and reserved-evidence tests preserve prior bytes | Partial |
| Real lock waits and rechecks owner | `test_claim_waits_for_stable_lock_and_rechecks_owner` holds a separate descriptor and coordinates a thread | Partial |
| Competing cases cannot reset another owner | Competing-case test waits for started marker and checks unchanged owner bytes | Partial |
| Ownership loss cannot overwrite foreign record/state | `test_owner_loss_preserves_foreign_state_and_record_bytes` checks exact foreign bytes | Partial |
| Timeout/ignored termination/descendant cleanup | Timeout, SIGKILL escalation and leader-exit descendant tests check owned PID/group behavior | Partial |
| Signal before reap, never after released identity | `test_no_owned_signal_occurs_after_reaping_leader` observes waitpid/killpg order | Partial |
| Interruption during child registration preserves handle and restores handlers | SIGINT/SIGTERM registration tests call installed handler, verify cleanup and a later fresh-fixture run | Partial |
| Launch and prompt share deadline | Launch-budget exhaustion and over-megabyte prompt backpressure tests | Partial |
| Snapshot/hash/checker failure still blocks | Targeted injected failure tests assert reached seam and final block result | Partial |
| Failed finalization truthfully preserved | `test_failed_final_block_is_reported_truthfully_and_keeps_temp` | Partial |
| Log prefix retained | Success checks exact doubled prefix; rewrite test preserves observed rewrite and fails result | Partial |
| Invalid artifact is separate from lifecycle completion | Invalid artifact diagnostic and valid next-case tests expect complete lifecycle plus checker exit 1 | Partial |
| Incomplete evidence prevents a different case | `test_incomplete_capture_blocks_different_case_without_mutation` | Partial |
| Raw stdout/stderr exact contents | Dummy emits known messages; no independent byte comparison | Partial, finding above |
| No real Claude or real proof mutation in tests | Explicit fixture/client overrides and copied checker; source and current path/hash checks | Partial; no fresh run |
| Native restrictions, actual tool attempts/results, real approval and semantic correctness | Synthetic dummy writes bypass actual tool controller; native branch unselected | Inconclusive, outside local runner preparation |

Sources: the named test bodies; approved live-proof plan “Fixed runner behavior to build and check” and “Local checks and review.” ˢʳᶜ

## Independence and limits

Literal inactive state, fixed process behavior, exact foreign owner bytes, known log prefix and independently computed snapshot hashes provide expected values separate from runner return values. Several tests inject failures at private functions, but check reached flags and public result/on-disk outcomes; these are useful controlled failure checks rather than semantic approval. Source: `INACTIVE`, `DUMMY_CLIENT`, `assert_snapshot`, targeted fault tests. ˢʳᶜ

The dummy does not execute actual tool calls or load native profiles. It writes fixture candidate/log/state directly; these deliberate behaviors test collection and ownership only. A `status='complete'` with checker exit 1 is intentionally allowed and explicitly tested: it means the capture lifecycle finished, not that the artifact passed or native enforcement worked. Source: `DUMMY_CLIENT`, `test_invalid_artifact_with_complete_capture_allows_different_case`, plan artifact-only boundary. ˢʳᶜ

The signal-registration tests invoke the installed Python handler directly. They prove that seam under an owned child launch, not delivery through the operating system of a real user signal. Timeout/descendant tests do use actual owned process groups when executed. Source: `assert_registration_interruption`, timeout/descendant helpers. ˢʳᶜ

The suite does not execute native `_native_argv`, verify effective live Claude restrictions, interpret native stream semantics, authenticate actual independent assessors or bind any human approval to an actual launch. These gaps are retained explicitly by the local-preparation plan. Source: fixture overrides, main routing tests, plan “Separate later live approval.” ˢʳᶜ

## Existing complete unittest command

Exact argument vector from the last recorded complete command:

```json
["/opt/homebrew/bin/python3", "-I", "-S", "-B", "-m", "unittest", "discover", "-s", "/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/claude-reliability-action-proof/control", "-p", "test_*.py", "-v"]
```

Shell working directory: `/Users/andre.richardson/Documents/jackson-richards/Codex`; `login:false`. Existing discovery selects three files: 45 runner methods, 34 authorization methods, 25 artifact-checker methods, total 104. The final historical log records 104 tests, exit 0; this reviewer did not rerun them. Source: approved plan command, current `rg -c` output, `evidence/unit-checks.txt` “Final frozen source pair.” ˢʳᶜ

The exact approval retained in investigation notes, “Pending local-runner preparation decision,” is “Approve local runner preparation and scoped reviews.” It covers isolated fixed Python dummy checks and fresh independent reviews; it does not authorize actual Claude, profile housekeeping, settings changes or Git writes. Current user-authorized local verification may be considered separately by the coordinator; historical native stop conditions neither grant a live launch nor by themselves cancel that local verification. Source: exact local-preparation approval section and delegated current verification boundary. ˢʳᶜ

## Complete command safety closure

Imports: standard-library modules plus the three reviewed local modules. The runner loads a verified fixture copy of `authorize_action.py` through `exec(compile(...))` for preflight and later evidence validation. That file imports only standard-library modules and defines its controller; no native client launch occurs at import. Source: all six Python files read completely; `_verified_controller`. ˢʳᶜ

Current runner test calls always use an owned fixture root and exact `[PYTHON, '-I', '-S', '-B', '<fixture>/dummy_client.py']`. Tests that call `runner.main` replace `run_case` with a fixture route. Runner `_fixture` selects `_client_argv` for these calls; `_native_argv` is not selected. The global Popen test wrapper delegates to captured real Popen and tracks matching dummy client handles; it is not itself a universal denylist for accidental other commands. Source: `run_case`, `invoke_fixture_main`, `assert_registration_interruption`, `spawn_fixture_child`, runner `run_case` and `_fixture`. ˢʳᶜ

Actual child kinds reachable from current source:

- Fixed Python dummy client; descendant mode starts one more copy of that fixed script with `owned-descendant`, sleeping before exit. Source: `DUMMY_CLIENT`. ˢʳᶜ
- Fixed Python artifact-checker CLI copied under the owned fixture; reads only its contract-bound candidate. Source: runner `_check_artifact`, full `check_result.py`. ˢʳᶜ
- `/bin/ps -p <owned-pid> -o stat=` and `/bin/ps -g <owned-group> -o pid=,pgid=,stat=`; no global listing. The synthetic permission-failure case mocks the command instead of inspecting its arbitrary numeric PID. Source: `assert_process_stopped`, `owned_group_running`, runner `_group_alive`, permission-failure test. ˢʳᶜ

Signals: actual `killpg` SIGTERM/SIGKILL address the recorded unreaped dummy group; `waitid(...WNOWAIT)` anchors its identity. Test cleanup tracks all owned client handles and runs before temporary-directory cleanup. Main tests temporarily install SIGINT/SIGTERM handlers and assert restoration. An independent watchdog can kill the owned nonreading client only if prompt delivery exceeds its test guard, and the test requires it not to fire on success. Source: owned cleanup functions, registration tests, watchdog helpers, runner `_observe`/`_quiesce`. ˢʳᶜ

Temporary writes: existing or missing `runtime/unit-fixtures` parent, then direct `native-runner-*`, `checker-*` and tempfile-generated controller children. Within them: copied code/data/docs, local manifests/receipts, state/lock/replacement files, candidate, decision log, exclusive stdout/stderr/record files, dummy client/config/started/descendant and foreign-byte markers; test symlink/hardlink/FIFO entries. Source: all setup/test bodies and runner/controller write functions. ˢʳᶜ

Runner child cwd is fixture `worker`; environment inherits the parent and adds only `DISABLE_AUTOUPDATER=1` and `CLAUDE_CODE_TMPDIR=<fixture>/runtime`. No environment dump appears. Python flags disable bytecode output and site loading; no dependency installation, network/model request, native CLI, live harvester, shell command string or service invocation is present in the selected closure. Profiles contain hook commands but are copied data; no test launches Claude to interpret them. Source: `_launch`, fixture argv, all reviewed module imports and call sites, profile reads. ˢʳᶜ

Timing/cleanup limits: runner unit defaults use two-second case timeout and 0.1-second grace, with shorter targeted tests; checker subprocess timeout is ten seconds, process inspection two seconds, thread joins bounded in tests. Blocking lock acquisition and initial process creation can exceed case timing; no complete wall-time bound is established for a broken suite. Source: `run_case` test helper, runner subprocess/lock functions, test join/watchdog helpers. ˢʳᶜ

Safety conditions sent to coordinator before execution: preserve current approved manifest/source bytes, canonical nonsymlink fixture ancestry and owned-process-only scope; stop if these checks change. This source review is not protection from another actor swapping paths after inspection. Source: current hash/stat snapshot, setup finding, actual coordinator message. ˢʳᶜ

## Unperformed checks and next action

No reviewed import, compilation, existing unittest run, new reproduction/test, process launch/signal, source/settings/Git repair or native/service request was performed by this reviewer. Only source/data reads, scoped searches and standard-library JSON/hash/stat inspection ran. Source: this review's tool activity. ˢʳᶜ

Coordinator next action: use the exact complete command only under current local-test authority and verified path/hash/process conditions; attach its actual fresh result separately. Keep both test findings open even if all existing tests pass. Source: source gaps and code-verification skill evidence rules. ˢʳᶜ

## Questions for you

No questions. This report makes no new execution or native approval decision. Source: delegated review boundary. ˢʳᶜ
