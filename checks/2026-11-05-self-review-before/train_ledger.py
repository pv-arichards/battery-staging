"""The run ledger of the code-review train: one line per station, helper, Copilot run, Glean run and approval, all under
one train run id, so any run can be traced back.

Why (spec docs/specs/2026-11-05-bat-code-review-workflow/spec.md, module run-ledger):
  US4  "And when Glean passes it, then it comes to me for approval."  -> `approve` keeps his words, the time and the
       work's fingerprint (sha256).
  US7  "so that agents are not failing in silence"  -> every failure here prints BLOCKED with its reason and exits 1;
       a write that fails is never passed over (fail closed).
  US10 "trace it back to the session, to the agent, to the project"  -> `trace` lists every session_id, agent_id,
       agent_type, cwd and Copilot/Glean session recorded for a run id.

The ledger is one JSON object per line in /Users/andre.richardson/Documents/jackson-richards/checks/train-ledger.jsonl
(override with the environment variable TRAIN_LEDGER, used by the tests). Every read and write holds an fcntl lock,
so helpers writing at the same moment do not tear or lose lines. A run id comes from `new-run`; `record`, `approve`
and `trace` refuse an id that has no header line (mine: so a typo cannot start a second, untraceable history).
A Glean session id goes in `--data` as {"glean_session": "..."}; `trace` lists it with the others.

By hand:  python3 -I tools/train_ledger.py new-run --project /path/to/project
          python3 -I tools/train_ledger.py record --run <id> --station round-1 --status OK --reason "no blocking items"
          python3 -I tools/train_ledger.py record --run <id> --station copilot-check --status BLOCKED \
              --reason "model not on allowed list" --next "sent to Jackson"   (BLOCKED, FAIL, REPLAN need --next)
          A second REPLAN on one run id is refused, logged as BLOCKED with next "sent to Jackson", and exits 1.
          python3 -I tools/train_ledger.py approve --run <id> --words "yes, approved" --fingerprint <sha256>
          python3 -I tools/train_ledger.py trace --run <id>
"""
import argparse
import datetime
import fcntl
import json
import os
import re
import secrets
import sys

DEFAULT_LEDGER = "/Users/andre.richardson/Documents/jackson-richards/checks/train-ledger.jsonl"
STATUSES = ("OK", "BLOCKED", "FAIL", "PASS", "REPLAN")
NEEDS_NEXT = ("BLOCKED", "FAIL", "REPLAN")  # Jackson, 2026-11-05: "Add next-step field"
TRACE_FIELDS = ("session_id", "agent_id", "agent_type", "cwd", "copilot_session")
SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")


class Blocked(Exception):
    """Something cannot be established; the message is shown to Jackson after the word BLOCKED."""


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Blocked(f"bad command line: {message}")


def ledger_path():
    return os.environ.get("TRAIN_LEDGER") or DEFAULT_LEDGER


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def parse_lines(text):
    """Every ledger line as a dict. A line that is not a JSON object stops everything: never skipped quietly."""
    rows = []
    for n, line in enumerate(text.splitlines(), 1):
        try:
            row = json.loads(line)
        except ValueError:
            row = None
        if not isinstance(row, dict):
            raise Blocked(f"ledger line {n} is not a JSON object; fix or remove it: {line[:80]!r}")
        rows.append(row)
    return rows


def has_header(rows, run):
    return any(r.get("kind") == "header" and r.get("run") == run for r in rows)


def append(row, need_run=None):
    """Append one line under an exclusive lock. With need_run, the run's header must already be in the ledger."""
    path = ledger_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "a+", encoding="utf-8") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            f.seek(0)
            rows = parse_lines(f.read())
            if need_run is not None and not has_header(rows, need_run):
                raise Blocked(f"run {need_run} has no header in {path}; start it with `new-run`")
            f.seek(0, os.SEEK_END)
            f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
            f.flush()
            os.fsync(f.fileno())
    except OSError as e:
        raise Blocked(f"could not write the ledger {path} ({type(e).__name__}: {e})")


def read_rows():
    path = ledger_path()
    try:
        with open(path, encoding="utf-8") as f:
            fcntl.flock(f, fcntl.LOCK_SH)
            return parse_lines(f.read())
    except OSError as e:
        raise Blocked(f"could not read the ledger {path} ({type(e).__name__}: {e})")


def need(value, name):
    if value is None or not str(value).strip():
        raise Blocked(f"{name} is required and was empty")
    return value


def cmd_new_run(a):
    project = need(a.project, "--project")
    run = f"{datetime.date.today().isoformat()}-{secrets.token_hex(4)}"
    append({"kind": "header", "run": run, "project": project, "time": now()})
    print(run)


def cmd_record(a):
    run, station = need(a.run, "--run"), need(a.station, "--station")
    if a.status not in STATUSES:
        raise Blocked(f"--status must be one of {'|'.join(STATUSES)}, got {a.status!r}")
    if a.status in NEEDS_NEXT and (a.next is None or not str(a.next).strip()):
        raise Blocked(f"--status {a.status} needs --next: say what happens next (example: \"sent to Jackson\")")
    if a.status == "REPLAN" and any(r.get("run") == run and r.get("status") == "REPLAN" for r in read_rows()):
        # Jackson, 2026-11-05: "3 rounds, then re-plan once" and "Code blocks it".
        append({"kind": "station", "run": run, "station": station, "status": "BLOCKED", "time": now(),
                "reason": "second REPLAN refused: the one re-plan for this run is used up",
                "next": "sent to Jackson"}, need_run=run)
        raise Blocked(f"run {run} already re-planned once; a second REPLAN is refused. Bring this to Jackson.")
    row = {"kind": "station", "run": run, "station": station, "status": a.status, "time": now()}
    for key in ("session_id", "agent_id", "agent_type", "cwd", "copilot_session", "reason", "next"):
        if getattr(a, key) is not None:
            row[key] = getattr(a, key)
    if a.data is not None:
        try:
            data = json.loads(a.data)
        except ValueError as e:
            raise Blocked(f"--data is not valid JSON ({e})")
        if not isinstance(data, dict):
            raise Blocked("--data must be a JSON object")
        row["data"] = data
    append(row, need_run=run)
    print(f"recorded {run} {station} {a.status}")


def cmd_approve(a):
    run, words = need(a.run, "--run"), need(a.words, "--words")
    if not SHA256.match(a.fingerprint or ""):
        raise Blocked("--fingerprint must be a sha256 (64 hex characters)")
    append({"kind": "approval", "run": run, "words": words, "fingerprint": a.fingerprint.lower(), "time": now()},
           need_run=run)
    print(f"approved {run}")


def cmd_trace(a):
    run = need(a.run, "--run")
    rows = read_rows()
    heads = [r for r in rows if r.get("kind") == "header" and r.get("run") == run]
    if not heads:
        raise Blocked(f"run {run} has no header in {ledger_path()}")
    out = [f"run: {run}", f"project: {heads[0].get('project')}"]
    seen = set()
    for r in (r for r in rows if r.get("run") == run):
        pairs = [(k, r[k]) for k in TRACE_FIELDS if r.get(k) is not None]
        glean = (r.get("data") or {}).get("glean_session") if isinstance(r.get("data"), dict) else None
        if glean is not None:
            pairs.append(("glean_session", glean))
        for k, v in pairs:
            if (k, v) not in seen:
                seen.add((k, v))
                out.append(f"{k}: {v}")
    # Each step and what came next (checker defect D2).
    run_rows = [r for r in rows if r.get("run") == run]
    for r in run_rows:
        if r.get("kind") == "station":
            out.append(f"step: {r.get('station')} {r.get('status')} | reason: {r.get('reason')} | next: {r.get('next')}")
        elif r.get("kind") == "approval":
            out.append(f"step: approval | words: {r.get('words')} | fingerprint: {r.get('fingerprint')}")
    # Watcher rows from workflow helpers carry no run id (the Workflow tool cannot set TRAIN_RUN_ID for them), so they
    # are matched by time: between this run's first and last row (mine; checker defect D1). Two runs at once would mix.
    start, end = heads[0].get("time"), max(str(r.get("time") or "") for r in run_rows)
    watched = [r for r in rows if r.get("kind") == "watcher" and (r.get("run") == run or
               (r.get("run") is None and start and start <= str(r.get("ts") or "") <= end))]
    out.append(f"watcher rows (matched by run id or time window): {len(watched)}")
    for r in watched:
        for k in ("session_id", "agent_id", "agent_type"):
            if r.get(k) is not None and (k, r[k]) not in seen:
                seen.add((k, r[k]))
                out.append(f"{k}: {r[k]}")
        if r.get("decision") in ("block", "failing", "error"):
            out.append(f"watcher {r.get('decision')}: {r.get('agent_type')} {r.get('event')} | {r.get('reason')} | "
                       f"next: {r.get('next')}")
    print("\n".join(out))


def build_parser():
    p = Parser(prog="train_ledger.py", description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", parser_class=Parser)
    s = sub.add_parser("new-run")
    s.add_argument("--project")
    s = sub.add_parser("record")
    s.add_argument("--run")
    s.add_argument("--station")
    s.add_argument("--status")
    for k in ("session-id", "agent-id", "agent-type", "cwd", "copilot-session", "reason", "next", "data"):
        s.add_argument("--" + k)
    s = sub.add_parser("approve")
    s.add_argument("--run")
    s.add_argument("--words")
    s.add_argument("--fingerprint")
    s = sub.add_parser("trace")
    s.add_argument("--run")
    return p


COMMANDS = {"new-run": cmd_new_run, "record": cmd_record, "approve": cmd_approve, "trace": cmd_trace}


def main():
    try:
        a = build_parser().parse_args(sys.argv[1:])
        if a.cmd not in COMMANDS:
            raise Blocked("give a command: new-run, record, approve or trace")
        COMMANDS[a.cmd](a)
    except Blocked as e:
        print(f"BLOCKED: {e}")
        return 1
    except Exception as e:  # fail closed: a broken ledger tool says so, never passes
        print(f"BLOCKED: train_ledger.py failed ({type(e).__name__}: {e})")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
