"""Glue for bat-code-review-workflow: after each station, record it in the run log and say which station is next.

Stations, in order (Jackson, 2026-11-05: review rounds, then the outside review, "then it comes to me for approval";
"Copilot replaces Glean"):
  review    the tree-shake in fix mode, 3 rounds ("3 rounds, then re-plan once")
  copilot   tools/copilot_check.py prepare + run (it writes its own run-log row as station copilot-check)
  approval  Jackson's own words, kept by tools/train_ledger.py approve with a fingerprint of the files

Commands (each prints one line "NEXT: <station>" and exits 0, or "BLOCKED: <why>" and exits 1):
  after-review  --run ID --result FILE   FILE = the tree-shake's result JSON
      CLEAN -> NEXT: copilot.  REPLAN -> recorded (the run log refuses a second one: "Code blocks it") -> NEXT: replan.
      Anything else (REPORTED, GAVE_UP, WAITING_ON_OWNER, BLOCKED) -> NEXT: jackson.
  after-copilot --run ID --result FILE   FILE = copilot_check.py run's JSON
      status OK + verdict PASS -> NEXT: approval.  FAIL or BLOCKED -> NEXT: jackson.
      (mine: Jackson gave "[No preference]" on whether a Copilot FAIL uses up a round, so a FAIL stops and goes to him
      until he picks.)
  fingerprint   FILE ...                 one sha256 over the files' paths and bytes, for train_ledger.py approve
"""
import hashlib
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
    return argv[argv.index(name) + 1]


def after_review(argv):
    run, res = opt(argv, "--run"), load(opt(argv, "--result"))
    verdict = res.get("verdict")
    data = json.dumps({"verdict": verdict, "rounds": res.get("rounds"), "blockingCurve": res.get("blockingCurve"),
                       "round2Blockers": res.get("round2Blockers"), "workflow_run": res.get("runId")})
    if res.get("trainRunId") not in (None, run):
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


def after_copilot(argv):
    run, res = opt(argv, "--run"), load(opt(argv, "--result"))
    if res.get("status") == "OK" and res.get("verdict") == "PASS":
        return "approval"
    if res.get("status") not in ("OK", "BLOCKED"):
        raise Blocked(f"copilot result has unknown status {res.get('status')!r}")
    return "jackson"


def fingerprint(files):
    if not files:
        raise Blocked("give at least one file")
    h = hashlib.sha256()
    for f in sorted(files):
        p = pathlib.Path(f).resolve()
        try:
            h.update(str(p).encode() + b"\0" + p.read_bytes() + b"\0")
        except OSError as e:
            raise Blocked(f"cannot read {f}: {e}")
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
            print(fingerprint(rest))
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
