"""Saves the meaning check's verdicts into the receipts file that score_review.py --receipts reads.
Plan section: "Piece 1b in detail" (plans/minimal-loop-plan.md, approved by Jackson 2026-11-10).
Verdicts are never overwritten: a key already saved with the same entry is left alone, and a key saved with a
different entry stops the whole run (nothing is written).
Usage: python3 -I receipts.py MEANING_RESULT RECEIPTS
Exit 0: saved (or already there). Exit 1: a conflict, or the meaning run was cut short. Exit 2: CANNOT READ or CANNOT WRITE."""
import fcntl
import json
import os
import sys
import tempfile

WORDS = ("same", "not_same", "not_sure")


def read_json(path):
    """The JSON in the file, or ValueError saying why it cannot be read."""
    try:
        with open(path) as fh:
            return json.load(fh)
    except (OSError, ValueError) as e:
        raise ValueError(f"{path}: {e}")


def check_answer(answer, label):
    """Raise ValueError unless the answer is an object whose verdict is one of the three words."""
    if not isinstance(answer, dict) or answer.get("verdict") not in WORDS:
        raise ValueError(f"{label} is not an answer with a verdict of same, not_same or not_sure: {answer!r}")


def check_second(entry):
    """Raise ValueError unless the second answer is present exactly when the first said not_sure."""
    first_unsure = entry["first"]["verdict"] == "not_sure"
    second = entry.get("second")
    if first_unsure and second is None:
        raise ValueError(f"{entry['key']}: first answer is not_sure but there is no second answer")
    if not first_unsure and second is not None:
        raise ValueError(f"{entry['key']}: a second answer is present although the first was not not_sure")
    if second is not None:
        check_answer(second, f"{entry['key']}: second")


def check_verdict(entry):
    """Raise ValueError unless the verdict entry is complete and its deciding verdict matches its answers."""
    if not isinstance(entry, dict) or not isinstance(entry.get("key"), str) or not entry["key"]:
        raise ValueError(f"a verdict entry has no key: {entry!r}")
    if "first" not in entry:
        raise ValueError(f"{entry['key']}: no first answer")
    check_answer(entry["first"], f"{entry['key']}: first")
    if entry.get("verdict") not in WORDS:
        raise ValueError(f"{entry['key']}: verdict is not same, not_same or not_sure")
    check_second(entry)
    second = entry.get("second")
    deciding = second["verdict"] if second is not None else entry["first"]["verdict"]
    if entry["verdict"] != deciding:
        raise ValueError(f"{entry['key']}: verdict {entry['verdict']} does not match the answers (should be {deciding})")


def check_text_list(result, name):
    """Raise ValueError unless result[name] is a list of text lines."""
    if not isinstance(result.get(name), list) or not all(isinstance(t, str) for t in result[name]):
        raise ValueError(f"meaning result: {name} is not a list of text")


def check_result(result):
    """Raise ValueError unless the meaning result has the shape meaning.js returns, with every verdict sound."""
    if not isinstance(result, dict) or not isinstance(result.get("verdicts"), list):
        raise ValueError("meaning result is not an object with a verdicts list")
    if not isinstance(result.get("complete"), bool):
        raise ValueError("meaning result has no true/false complete")
    check_text_list(result, "notRun")
    check_text_list(result, "failed")
    for entry in result["verdicts"]:
        check_verdict(entry)


def entry_of(verdict):
    """The receipt saved for one verdict entry."""
    return {"verdict": verdict["verdict"], "first": verdict["first"], "second": verdict.get("second")}


def load_receipts(path):
    """The saved receipts ({} when the file does not exist yet), or ValueError when the file is the wrong shape."""
    if not os.path.exists(path):
        return {}
    receipts = read_json(path)
    if not isinstance(receipts, dict) or not all(isinstance(v, dict) for v in receipts.values()):
        raise ValueError(f"{path}: receipts file is not an object of entries")
    return receipts


def merge(receipts, verdicts):
    """(merged copy, added count, present count, conflicting keys); the old receipts are never changed."""
    merged = dict(receipts)
    added = present = 0
    conflicts = []
    for verdict in verdicts:
        entry = entry_of(verdict)
        if verdict["key"] not in merged:
            merged[verdict["key"]] = entry
            added += 1
        elif merged[verdict["key"]] == entry:
            present += 1
        else:
            conflicts.append(verdict["key"])
    return merged, added, present, conflicts


def write_atomic(path, receipts):
    """Write a temporary file in the same folder, then rename it over the target."""
    folder = os.path.dirname(os.path.abspath(path))
    fd, temp = tempfile.mkstemp(dir=folder, prefix=".receipts-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w") as fh:
            json.dump(receipts, fh, sort_keys=True, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(temp, path)
    except BaseException:
        if os.path.exists(temp):
            os.unlink(temp)
        raise


def save(result, receipts_path):
    """Merge and write; return the exit code (1 for a conflict, 0 otherwise) and print the counts.
    The lock file beside the receipts is held from before the read until after the rename, so runs
    started together cannot drop each other's entries. The lock file is left in place on purpose."""
    with open(receipts_path + ".lock", "a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        merged, added, present, conflicts = merge(load_receipts(receipts_path), result["verdicts"])
        if conflicts:
            for key in conflicts:
                print(f"CONFLICT {key}", file=sys.stderr)
            return 1
        if added or not os.path.exists(receipts_path):
            write_atomic(receipts_path, merged)
    print(f"{added} added, {present} already present")
    return 0


def main(argv):
    if len(argv) != 2:
        print("usage: receipts.py MEANING_RESULT RECEIPTS", file=sys.stderr)
        return 2
    try:
        result = read_json(argv[0])
        check_result(result)
        code = save(result, argv[1])
    except ValueError as e:
        print(f"CANNOT READ: {e}", file=sys.stderr)
        return 2
    except OSError as e:
        print(f"CANNOT WRITE: {e}", file=sys.stderr)
        return 2
    for line in result["notRun"] + result["failed"]:
        print(line, file=sys.stderr)
    return code or (0 if result["complete"] else 1)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
