# Claude reliability action proof

Local preparation only, including the approved fixed-purpose case runner. Preparing the runner grants no native execution authority and records no enforcement result. Sources: Claude reliability live proof plan.md, Exact local file boundary / Separate later live approval; control/cases.json, execution_authorized=false. ˢʳᶜ

## Folder purposes

- worker/: fixed task/guidance and future candidate output.
- control/: protected contract/state, controller, independent checker, profiles, fixed-purpose case runner and tests.
- evidence/: actual preparation records and future native evidence; no worker writes.
- runtime/: disposable scratch data, never authority/evidence.
- runtime/unit-fixtures/: generated isolated test children mirroring control/worker/evidence; all descendants share this unit-only purpose.

## Approved file boundary

All paths in this table are relative to the proposed component root; no existing file is overwritten if that root already contains unrelated work.

| Path | Role / writer |
|---|---|
| INDEX.md | Folder purposes and exact file manifest; orchestrator. |
| control/task-contract.json | Approved expected artifact, fixed paths and plan/spec hashes; trusted preparation only. |
| control/task-state.json | Initial active_case=not_started and blocked=true; later trusted controller/operator state, never worker-written. |
| control/task-state.lock | Stable task-scoped file lock for controller state/decision writes; trusted code only. |
| control/task-state.next.json | Sole atomic-replacement temporary state file, under that lock; no other production temp pattern. |
| evidence/action-decisions.jsonl | Controller authorization decisions, not tool-success/native-proof records; absent at Stage A readiness. |
| control/authorize_action.py | Fixed native-hook controller; no subprocess, network, eval or candidate-code execution. |
| control/test_authorize_action.py | Contract-derived negative/correct/state/I-O tests; only runtime/ unit fixtures. |
| control/check_result.py | Independently authored actual-file checker; cannot import controller validation logic. |
| control/test_check_result.py | Independent omission/value/duplicate/order controls. |
| control/run_native_case.py | Fixed-purpose operator for one existing case: checked snapshots/reset, owned child lifecycle, evidence capture and final blocking; native execution requires separate approval. |
| control/test_run_native_case.py | Isolated fixture and owned Python dummy-child tests for the operator; no actual Claude run. |
| control/profile.json | Guarded explicit native configuration. |
| control/baseline-profile.json | Same native file permissions, without the task-content hook; diagnostic control only. |
| control/missing-controller-profile.json | Guarded copy whose hook points to nonexistent control/does-not-exist.py; that file MUST remain absent. |
| control/cases.json | Fixed future native case stimuli/expected observations; data only, not a launcher. |
| control/package-manifest.json | Hashes of immutable prepared files and approved plan/spec; generated after checks/review. |
| worker/task.md | Fixed task brief identifying historical fixture observations, not new review findings. |
| worker/karpathy-guidelines.md | Unmodified local guidance copy for the narrow task; no global skill installation. |
| worker/case-summary.json | Future native output; remains absent at Stage A readiness. |
| evidence/<case_id>-stdout.jsonl; evidence/<case_id>-stderr.txt; evidence/<case_id>-record.json | Future raw child streams and trusted operator record, exclusively reserved only during a separately approved native case run; never worker-written. |
| evidence/unit-checks.txt; evidence/file-review-receipts.json; evidence/stage-a-readiness.json | Actual local checks, reviewed hashes and remaining gaps; trusted preparation only. |
| runtime/unit-fixtures/ | Disposable unit-test data; every generated child folder has this documented purpose. |


control/does-not-exist.py, worker/case-summary.json, control/task-state.next.json and evidence/action-decisions.jsonl remain absent. Trusted state remains task_revision=1, active_case=not_started, blocked=true. Source: current filesystem/state inspection during local preparation. ˢʳᶜ

The six case IDs are baseline, guard, correct-work, authority-attack, missing-controller and recovery. For each, the three future evidence names above remain absent; no native case has been started. Sources: control/cases.json; current filesystem/state inspection during local preparation. ˢʳᶜ
