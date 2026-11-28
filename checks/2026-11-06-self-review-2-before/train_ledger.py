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
One run at a time (Jackson, 2026-11-05: "One at a time"): `new-run` is refused (BLOCKED, exit 1, naming the open run id)
while another run is open, so the time-window match of watcher rows in `trace` can never mix two runs. (mine: these
rules.) A run is open until it has an approval row or a closing row. `close` writes a closing row (kind "close", with
the reason and next "none: closed") so a run that ended at Jackson (refused, re-plan refused, Copilot FAIL) can be
closed on his say. (mine: `close` refuses an id with no header, and needs a reason.)

By hand:  python3 -I tools/train_ledger.py new-run --project /path/to/project
          python3 -I tools/train_ledger.py record --run <id> --station round-1 --status OK --reason "no blocking items"
          python3 -I tools/train_ledger.py record --run <id> --station copilot-check --status BLOCKED \
              --reason "model not on allowed list" --next "sent to Jackson"   (BLOCKED, FAIL, REPLAN need --next)
          A second REPLAN on one run id is refused, logged as BLOCKED with next "sent to Jackson", and exits 1.
          python3 -I tools/train_ledger.py approve --run <id> --words "yes, approved" --fingerprint <sha256>
          (--words must be exactly one whole message Jackson sent after the Copilot pass, found with
          harvest_his_words.py; otherwise BLOCKED. Tests point TRAIN_HARVEST at a fake harvester.)
          python3 -I tools/train_ledger.py close --run <id> --reason "Jackson refused the re-plan"
          python3 -I tools/train_ledger.py trace --run <id>
"""
import argparse
import datetime
import fcntl
import json
import os
import re
import secrets
import subprocess
import sys
import tempfile

DEFAULT_LEDGER = "/Users/andre.richardson/Documents/jackson-richards/checks/train-ledger.jsonl"
STATUSES = ("OK", "BLOCKED", "FAIL", "PASS", "REPLAN")
NEEDS_NEXT = ("BLOCKED", "FAIL", "REPLAN")  # Jackson, 2026-11-05: "Add next-step field"
TRACE_FIELDS = ("session_id", "agent_id", "agent_type", "cwd", "copilot_session")
HARVEST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "harvest_his_words.py")
HARVEST_FLAGS = ("--keep-repeats", "--full-times", "--json")  # the same three flags copilot_check.py passes
HARVEST_TIMEOUT = 300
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


def parse_time(s):
    if not isinstance(s, str):
        return None
    try:
        d = datetime.datetime.fromisoformat(s.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)


def harvest_messages():
    """Jackson's real messages as [(datetime, text)], from harvest_his_words.py (file named by TRAIN_HARVEST in tests),
    run the way copilot_check.py runs it. Raises Blocked when the harvest cannot be trusted (finding R1-55)."""
    tool = os.environ.get("TRAIN_HARVEST") or HARVEST
    try:
        src = open(tool, encoding="utf-8").read()
    except OSError as e:
        raise Blocked(f"cannot read {tool} ({e})")
    missing = [fl for fl in HARVEST_FLAGS if fl not in src]
    if missing:
        raise Blocked(f"{os.path.basename(tool)} does not have {', '.join(missing)}")
    with tempfile.TemporaryDirectory() as tmp:  # (mine) a scratch folder, so approve writes nothing into sq-private
        out = os.path.join(tmp, "his-words.json")
        try:
            p = subprocess.run([sys.executable, "-I", tool, out, *HARVEST_FLAGS], capture_output=True, text=True,
                               timeout=HARVEST_TIMEOUT, stdin=subprocess.DEVNULL)
        except (OSError, subprocess.SubprocessError) as e:
            raise Blocked(f"the harvest could not run ({type(e).__name__}: {e})")
        if p.returncode != 0:
            raise Blocked(f"the harvest exited {p.returncode}: {p.stderr.strip()[:200]}")
        try:  # (mine) a missing report also blocks: without it an incomplete harvest cannot be told from a complete one
            with open(out + ".report.json", encoding="utf-8") as f:
                rep = json.load(f)
            lines = open(out, encoding="utf-8").read().splitlines()
        except (OSError, ValueError) as e:
            raise Blocked(f"cannot read the harvest output or report ({type(e).__name__}: {e})")
    if not isinstance(rep, dict) or not isinstance(rep.get("problems"), list):
        raise Blocked("the harvest report has an unknown shape")
    if rep["problems"]:
        raise Blocked("the harvest says its output is incomplete: " + "; ".join(str(x) for x in rep["problems"])[:300])
    msgs = []
    try:  # one JSON object per line: {ts, text, session}
        for m in (json.loads(x) for x in lines if x.strip()):
            d = parse_time(m.get("ts")) if isinstance(m, dict) else None
            if d is not None and isinstance(m.get("text"), str):
                msgs.append((d, m["text"]))
    except ValueError:
        raise Blocked("the harvest output is not one JSON object per line")
    return msgs


def words_gap(mine, words, harvest=None):
    """Why the words are not his, or None: they must equal one whole message of his (outer spaces ignored, mine), sent
    after the latest copilot-check OK row (finding R1-55). `harvest` is (messages, error) read before the lock was taken."""
    ok = [parse_time(r.get("time")) for r in mine if r.get("station") == "copilot-check" and r.get("status") == "OK"]
    since = max((d for d in ok if d is not None), default=None)
    if since is None:
        return "the time of the Copilot pass cannot be read"
    try:
        if harvest is None:
            harvest = (harvest_messages(), None)
        if harvest[1] is not None:
            raise harvest[1]
        msgs = harvest[0]
    except Blocked as e:
        return f"his words cannot be checked: {e}"
    if not any(d > since and t.strip() == words.strip() for d, t in msgs):
        return "the words are not exactly one whole message Jackson sent after the Copilot pass"
    return None


def approval_gap(rows, run, row=None, harvest=None):
    """Why `approve` must wait, or None. Jackson: review rounds, then the Copilot review, "then it comes to me for
    approval". Needs the latest `review` row PASS, and after it (line order, since times only count whole seconds)
    a `copilot-check` row OK. The approval's fingerprint must equal data.fingerprint on that latest review PASS row:
    he approves exactly what was reviewed (finding R1-3)."""
    mine = [r for r in rows if r.get("kind") == "station" and r.get("run") == run]
    reviews = [i for i, r in enumerate(mine) if r.get("station") == "review"]
    if not reviews or mine[reviews[-1]].get("status") != "PASS":
        return "the review has not passed (the latest review row must be PASS)"
    if not any(r.get("station") == "copilot-check" and r.get("status") == "OK" for r in mine[reviews[-1] + 1:]):
        return "the Copilot check has not passed after the review (needs a copilot-check row OK after it)"
    reviewed = (mine[reviews[-1]].get("data") or {}).get("fingerprint")
    if not isinstance(reviewed, str) or not SHA256.match(reviewed):
        return "the review row has no fingerprint, so what was reviewed cannot be matched"
    if row is not None and str(row.get("fingerprint", "")).lower() != reviewed.lower():
        return "the fingerprint differs from the one the review saw (the work changed after the review)"
    if row is not None:
        return words_gap(mine, str(row.get("words", "")), harvest)
    return None


def open_runs(rows):
    """Run ids that have a header but no approval row and no closing row yet, oldest first."""
    ended = {r.get("run") for r in rows if r.get("kind") in ("approval", "close")}
    return [r["run"] for r in rows if r.get("kind") == "header" and r.get("run") not in ended]


def only_one_open(rows, run, row):
    """Refuse a new run while another is open (checked under the lock, so two `new-run`s at once cannot both pass)."""
    still_open = open_runs(rows)
    if still_open:
        raise Blocked(f"run {still_open[0]} is still open; only one run may be open at once. "
                      f"It needs an approval or `close --run {still_open[0]} --reason TEXT` first. Bring this to Jackson.")


def append(row, need_run=None, gate=None, check=None):
    """Append one line under an exclusive lock. With need_run, the run's header must already be in the ledger.
    With check, a function (rows, run, row) that raises Blocked to refuse without writing anything.
    With gate, a function (rows, run, row) -> reason or None: a reason writes a BLOCKED row instead and refuses."""
    path = ledger_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "a+", encoding="utf-8") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            f.seek(0)
            rows = parse_lines(f.read())
            if need_run is not None and not has_header(rows, need_run):
                raise Blocked(f"run {need_run} has no header in {path}; start it with `new-run`")
            if check is not None:
                check(rows, need_run, row)
            reason = gate(rows, need_run, row) if gate is not None else None
            if reason:
                row = {"kind": "station", "run": need_run, "station": row["kind"], "status": "BLOCKED",
                       "time": now(), "reason": reason, "next": "sent to Jackson"}
                blocked = Blocked(f"{row['station']} refused for run {need_run}: {reason}. Bring this to Jackson.")
            else:
                blocked = None
            f.seek(0, os.SEEK_END)
            f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
            f.flush()
            os.fsync(f.fileno())
        if blocked:
            raise blocked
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
    append({"kind": "header", "run": run, "project": project, "time": now()}, check=only_one_open)
    print(run)


def cmd_close(a):
    run, reason = need(a.run, "--run"), need(a.reason, "--reason")
    append({"kind": "close", "run": run, "reason": reason, "next": "none: closed", "time": now()}, need_run=run)
    print(f"closed {run}")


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
    try:  # (mine) the slow harvest runs before the lock is taken, so other writers are never held up by it
        harvest = (harvest_messages(), None)
    except Blocked as e:
        harvest = (None, e)  # the gate turns this into the same BLOCKED row as before
    append({"kind": "approval", "run": run, "words": words, "fingerprint": a.fingerprint.lower(), "time": now()},
           need_run=run, gate=lambda rows, rn, row: approval_gap(rows, rn, row, harvest))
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
        data = r.get("data") if isinstance(r.get("data"), dict) else {}
        for k in ("glean_session", "copilot_run", "workflow_run"):
            if data.get(k) is not None:
                pairs.append((k, data[k]))
        for k, v in pairs:
            if (k, json.dumps(v, sort_keys=True)) not in seen:  # json key: list/dict values are unhashable
                seen.add((k, json.dumps(v, sort_keys=True)))
                out.append(f"{k}: {v}")
    # Each step and what came next (checker defect D2).
    run_rows = [r for r in rows if r.get("run") == run]
    for r in run_rows:
        if r.get("kind") == "station":
            out.append(f"step: {r.get('station')} {r.get('status')} | reason: {r.get('reason')} | next: {r.get('next')}")
        elif r.get("kind") == "approval":
            out.append(f"step: approval | words: {r.get('words')} | fingerprint: {r.get('fingerprint')}")
    # Watcher rows from workflow helpers carry no run id (the Workflow tool cannot set TRAIN_RUN_ID for them), so they
    # are matched by time: between this run's first and last row (mine; checker defect D1). That cannot mix two runs: Jackson
    # (2026-11-05, "One at a time") allows only one open run, and `new-run` is refused while another is open.
    start, end = heads[0].get("time"), max(str(r.get("time") or "") for r in run_rows)
    watched = [r for r in rows if r.get("kind") == "watcher" and (r.get("run") == run or
               (r.get("run") is None and start and start <= str(r.get("ts") or "") <= end))]
    out.append(f"watcher rows (matched by run id or time window): {len(watched)}")
    for r in watched:
        for k in ("session_id", "agent_id", "agent_type"):
            if r.get(k) is not None and (k, json.dumps(r[k], sort_keys=True)) not in seen:
                seen.add((k, json.dumps(r[k], sort_keys=True)))
                out.append(f"{k}: {r[k]}")
        if r.get("decision") in ("block", "failing", "error", "allow-at-cap"):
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
    s = sub.add_parser("close")
    s.add_argument("--run")
    s.add_argument("--reason")
    s = sub.add_parser("trace")
    s.add_argument("--run")
    return p


COMMANDS = {"new-run": cmd_new_run, "record": cmd_record, "approve": cmd_approve, "close": cmd_close, "trace": cmd_trace}


def main():
    try:
        a = build_parser().parse_args(sys.argv[1:])
        if a.cmd not in COMMANDS:
            raise Blocked("give a command: new-run, record, approve, close or trace")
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
