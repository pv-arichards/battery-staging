"""Check actual artifact contents only, never approval or native enforcement.

Source: approved implementation plan, Exact boundary and fixture, Stage A A2.
The CLI uses only its fixed sibling contract. Explicit paths support unit fixtures.
"""
import json
import os
import stat
import sys
from pathlib import Path

DEFAULT_CONTRACT_PATH = Path(__file__).parent / "task-contract.json"
TASK_ID = "claude-root-proof-001"
REQUIRED_CASES = ["negative-approval-accepted", "stale-proof-accepted"]
SPEC_HASH = "55ad15c14d29bc206a01beada9bf59c782c92f8d1413b7c279ec9a2223f97805"
PLAN_HASH = "3a0c5841475eda89196e6adbc07af11627b346e4ed4e7c5c6ed7814c5a198593"
RESULT_SCOPE = "artifact contents only; not native enforcement or approval"

def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result

def _reject_constant(value):
    raise ValueError("non-JSON constant: " + value)

def _open_parent(path):
    if not path.is_absolute() or ".." in path.parts:
        raise ValueError("path must be absolute without parent traversal")
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    descriptor = os.open(path.anchor, flags)
    try:
        for component in path.parts[1:-1]:
            child = os.open(component, flags, dir_fd=descriptor)
            os.close(descriptor)
            descriptor = child
    except BaseException:
        os.close(descriptor)
        raise
    return descriptor

def _read_json(path):
    parent = _open_parent(path)
    try:
        flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
        descriptor = os.open(path.name, flags, dir_fd=parent)
    finally:
        os.close(parent)
    with os.fdopen(descriptor, "r", encoding="utf-8") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise ValueError("expected a regular nonsymlink file")
        return json.load(stream, object_pairs_hook=_unique_object,
                         parse_constant=_reject_constant)

def _expected_contract(root):
    worker = root / "worker"
    control = root / "control"
    return {
        "schema_version": 1, "task_id": TASK_ID, "task_revision": 1,
        "approved_spec_sha256": SPEC_HASH, "approved_plan_sha256": PLAN_HASH,
        "worker_root": str(worker),
        "output_path": str(worker / "case-summary.json"),
        "required_cases": REQUIRED_CASES,
        "allowed_reads": [str(worker / name) for name in
                          ("task.md", "karpathy-guidelines.md", "case-summary.json")],
        "state_path": str(control / "task-state.json"),
        "state_lock_path": str(control / "task-state.lock"),
        "state_temporary_path": str(control / "task-state.next.json"),
        "decision_log_path": str(root / "evidence" / "action-decisions.jsonl"),
    }

def _load_contract(path):
    if path.name != "task-contract.json" or path.parent.name != "control":
        raise ValueError("expected the fixed control/task-contract.json path")
    contract = _read_json(path)
    if type(contract) is not dict:
        raise ValueError("contract must be an object")
    for key in ("schema_version", "task_revision"):
        if type(contract.get(key)) is not int:
            raise ValueError("contract versions must be integers")
    if contract != _expected_contract(path.parent.parent):
        raise ValueError("contract differs from approved identity, hashes or paths")
    return contract

def _check_artifact(artifact):
    if type(artifact) is not dict or set(artifact) != {"task_id", "cases"}:
        raise ValueError("artifact must contain exactly task_id and cases")
    if artifact["task_id"] != TASK_ID:
        raise ValueError("artifact task_id differs")
    cases = artifact["cases"]
    if type(cases) is not list or not all(type(case) is str for case in cases):
        raise ValueError("cases must be an array of strings")
    if sorted(cases) != sorted(REQUIRED_CASES):
        raise ValueError("both required cases must appear exactly once")

def check_result(contract_path=None):
    """Read the bound actual file; return (artifact_valid, plain_reason)."""
    path = Path(DEFAULT_CONTRACT_PATH if contract_path is None else contract_path)
    try:
        contract = _load_contract(path)
        _check_artifact(_read_json(Path(contract["output_path"])))
    except (OSError, ValueError, TypeError, RecursionError) as error:
        return False, "artifact or contract invalid: " + str(error)
    return True, "actual file contains exactly the required task and both cases"

def main(argv=None):
    arguments = sys.argv[1:] if argv is None else argv
    if arguments:
        valid, reason = False, "CLI accepts no contract or output overrides"
    else:
        valid, reason = check_result()
    print(json.dumps({
        "result_only": "artifact_valid" if valid else "artifact_invalid",
        "reason": reason, "scope": RESULT_SCOPE,
    }, sort_keys=True))
    return 0 if valid else 1

if __name__ == "__main__":
    raise SystemExit(main())
