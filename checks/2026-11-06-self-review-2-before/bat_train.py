"""Glue for bat-code-review-workflow: after each station, record it in the run log and say which station is next.

Stations, in order (Jackson, 2026-11-05: review rounds, then the outside review, "then it comes to me for approval";
"Copilot replaces Glean"):
  review    the tree-shake in fix mode, 3 rounds ("3 rounds, then re-plan once")
  copilot   tools/copilot_check.py prepare + run (it writes its own run-log row as station copilot-check)
  approval  Jackson's own words, kept by tools/train_ledger.py approve with a fingerprint of the files

Commands (each prints one line "NEXT: <station>" and exits 0, or "BLOCKED: <why>" and exits 1):
  after-review  --run ID --result FILE --root DIR --files FILE ...   FILE = the tree-shake's result JSON;
      DIR and the files after --files are what the review saw. Their fingerprint is kept in the review row's data as
      "fingerprint" (blocked if --root or --files is missing, so the row always says what was reviewed).
      CLEAN -> NEXT: copilot.  REPLAN -> recorded (the run log refuses a second one: "Code blocks it") -> NEXT: replan.
      Anything else (REPORTED, GAVE_UP, WAITING_ON_OWNER, BLOCKED) -> NEXT: jackson.
  after-copilot --run ID --result FILE   FILE = copilot_check.py run's JSON
      status OK + verdict PASS -> NEXT: approval.  FAIL or BLOCKED -> NEXT: jackson.
      (mine: Jackson gave "[No preference]" on whether a Copilot FAIL uses up a round, so a FAIL stops and goes to him
      until he picks.)
  fingerprint   --root DIR FILE ...      one sha256 over each file's name inside DIR and its bytes, for train_ledger.py
      approve. Same bytes under the same names give the same fingerprint wherever the folder sits. A file outside DIR
      is blocked. (Comparing it at approval is a later change in train_ledger.py.)
"""
import hashlib
import importlib.util
import json
import pathlib
import subprocess
import sys

TOOLS = pathlib.Path(__file__).resolve().parent
LEDGER = TOOLS / "train_ledger.py"


class Blocked(Exception):
    pass


def ledger(*args):
    p = subprocess.run([sys.executable, "-I", str(LEDGER), *args], capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        raise Blocked("run log refused: " + (p.stdout or p.stderr).strip()[:300])
    return p.stdout.strip()


def load(path):
    try:
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise Blocked(f"cannot read result {path}: {e}")
    if not isinstance(data, dict):
        raise Blocked(f"result {path} is not a JSON object")
    return data


def opt(argv, name):
    if name not in argv or argv.index(name) + 1 >= len(argv):
        raise Blocked(f"{name} is required")
    value = argv[argv.index(name) + 1]
    if value.startswith("--"):  # (mine, from review finding R1-1) a value that looks like an option is a typo
        raise Blocked(f"{name} needs a value, got {value!r}")
    return value


def files_after(argv, name):
    """The values after `name`, up to the next --option."""
    if name not in argv:
        raise Blocked(f"{name} is required")
    out = []
    for a in argv[argv.index(name) + 1:]:
        if a.startswith("--"):
            break
        out.append(a)
    return out


def after_review(argv):
    run, res = opt(argv, "--run"), load(opt(argv, "--result"))
    fp = fingerprint(opt(argv, "--root"), files_after(argv, "--files"))
    verdict = res.get("verdict")
    data = json.dumps({"verdict": verdict, "rounds": res.get("rounds"), "blockingCurve": res.get("blockingCurve"),
                       "round2Blockers": res.get("round2Blockers"), "workflow_run": res.get("runId"),
                       "fingerprint": fp})
    if res.get("trainRunId") != run:
        raise Blocked(f"result belongs to train run {res.get('trainRunId')}, not {run}")
    if verdict == "CLEAN":
        ledger("record", "--run", run, "--station", "review", "--status", "PASS", "--reason", "CLEAN",
               "--next", "copilot review", "--data", data)
        return "copilot"
    if verdict == "REPLAN":
        stuck = "; ".join(str(s.get("problem")) for s in res.get("stuck") or [])[:400]
        ledger("record", "--run", run, "--station", "review", "--status", "REPLAN", "--reason",
               "same finding open in all 3 rounds: " + (stuck or "(none listed)"),
               "--next", "re-plan once, then review again", "--data", data)
        return "replan"
    reason = f"{verdict}: {res.get('error') or 'not clean'}"
    ledger("record", "--run", run, "--station", "review", "--status", "BLOCKED" if verdict == "BLOCKED" else "FAIL",
           "--reason", reason[:400], "--next", "sent to Jackson", "--data", data)
    return "jackson"


def run_log():
    """The run log's rows, read by train_ledger.py's own reader (same file, same lock, same refusals)."""
    spec = importlib.util.spec_from_file_location("train_ledger", LEDGER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    try:
        return mod.read_rows(), mod.has_header
    except Exception as e:
        raise Blocked(f"cannot read the run log: {e}")


def after_copilot(argv):
    run, res = opt(argv, "--run"), load(opt(argv, "--result"))
    # (mine, from review finding R1-1) Jackson: one run number ties the review, the Copilot review and the approval.
    rows, has_header = run_log()
    if not has_header(rows, run):
        raise Blocked(f"run {run} has no header in the run log")
    reviews = [r for r in rows if r.get("run") == run and r.get("station") == "review"]
    if not reviews or reviews[-1].get("status") != "PASS":
        raise Blocked(f"run {run} has no passed review as its latest review row")
    if res.get("train_run") != run:
        raise Blocked(f"copilot result belongs to train run {res.get('train_run')}, not {run}")
    if res.get("status") == "OK" and res.get("verdict") == "PASS":
        return "approval"
    if res.get("status") not in ("OK", "BLOCKED"):
        raise Blocked(f"copilot result has unknown status {res.get('status')!r}")
    return "jackson"


def fingerprint(root, files):
    if not files:
        raise Blocked("give at least one file")
    base = pathlib.Path(root).resolve()
    items = []
    for f in files:
        p = pathlib.Path(f).resolve()
        try:
            name = p.relative_to(base).as_posix()
        except ValueError:
            raise Blocked(f"{f} is not inside --root {root}")
        try:
            items.append((name, p.read_bytes()))
        except OSError as e:
            raise Blocked(f"cannot read {f}: {e}")
    h = hashlib.sha256()
    for name, data in sorted(items):
        h.update(name.encode() + b"\0" + data + b"\0")
    return h.hexdigest()


def main():
    argv = sys.argv[1:]
    try:
        if not argv:
            raise Blocked("give a command: after-review, after-copilot or fingerprint")
        cmd, rest = argv[0], argv[1:]
        if cmd == "after-review":
            print("NEXT: " + after_review(rest))
        elif cmd == "after-copilot":
            print("NEXT: " + after_copilot(rest))
        elif cmd == "fingerprint":
            if rest[:1] != ["--root"]:
                raise Blocked("fingerprint --root DIR FILE ... (--root comes first)")
            print(fingerprint(opt(rest, "--root"), files_after(rest, "--root")[1:]))
        else:
            raise Blocked(f"unknown command {cmd!r}")
    except Blocked as e:
        print(f"BLOCKED: {e}")
        return 1
    except Exception as e:  # fail closed
        print(f"BLOCKED: bat_train.py failed ({type(e).__name__}: {e})")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
