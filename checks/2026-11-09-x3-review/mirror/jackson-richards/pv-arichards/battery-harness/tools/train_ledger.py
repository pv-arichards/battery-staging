"""The run ledger of the code-review train (the chain of review steps an agent's work goes through before it reaches
Jackson; each step is a "station"): one line per station, helper, Copilot run, Glean run and approval, all under
one train run id (one number for the whole trip through the chain), so any run can be traced back.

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
and `trace` refuse an id that has no header line (accepted by Jackson, 2026-11-06: "Accept all"; so a typo cannot start a second, untraceable history).
Approval also checks the real result files (Gap G40, Jackson, 2026-11-06, D9: "Check the result files"): `approve` opens
the review result file and the Copilot result file named by the latest review row and the Copilot row after it,
recomputes each file's sha256 and checks it against the row. The review file's verdict and trainRunId must match the
row and the run; the Copilot file's status, verdict and train_run must match too. Each of those two rows must keep
`data.result_path` (the file's absolute path) and `data.result_sha256` (and the review row `data.verdict`, the Copilot
row `data.verdict`). A row that keeps less, a missing file or a file changed after it was recorded is refused and says
which field or file is wrong, with a Redo naming the station. Every earlier approval check still applies.
`trace` never drops a helper silently: for each agent-<id>.jsonl in the run's recorded workflow folders that has no watcher
row, and for each watcher row in the run's time window (header time to latest row time) from a session the run recorded,
with a helper id that has no file in those folders, it prints "INCOMPLETE: helper <id> could not be matched (<why>)", ends
with "Next: the trace may be missing helpers; check before trusting it", and exits 1 (a fully matched run prints none and
exits 0). Whether a restarted helper keeps its id is unsettled (research_notes/restarted-helper-ids.md), so this guards it.
A Glean session id goes in `--data` as {"glean_session": "..."}; `trace` lists it with the others.
Runs may be open side by side (Jackson, 2026-11-06: "Yes, run in parallel", replacing his earlier "One at a time"):
`new-run` is never refused because another run is open. This is safe because `trace` now matches a helper's watcher
rows to a run exactly, by the helper's id (the helper's file agent-<id>.jsonl in a folder named on that run's review
row), so two open runs cannot mix their rows. A run is open until it has an approval row or a closing row. `close`
writes a closing row (kind "close", with the reason and next "none: closed") so a run that ended at Jackson
(refused, re-plan refused, Copilot FAIL) can still be closed on his say. (accepted by Jackson, 2026-11-06: "Accept all"; `close` refuses an id with no
header, and needs a reason.)

By hand:  python3 -I tools/train_ledger.py new-run --project /path/to/project
          python3 -I tools/train_ledger.py record --run <id> --station round-1 --status OK --reason "no blocking items"
          python3 -I tools/train_ledger.py record --run <id> --station copilot-check --status BLOCKED \
              --reason "model not on allowed list" --next "sent to Jackson"   (BLOCKED, FAIL, REPLAN need --next)
          A second REPLAN on one run id is refused, logged as BLOCKED with next "sent to Jackson", and exits 1.
          A run whose latest row says next "sent to Jackson" waits for him (D2 "Once, then me"; D1 "Four answers"; D4 "Tool
          enforces it"): `record` refuses any new station row on it (review, copilot-check, copilot-route or any other),
          writes nothing and says "Next: this run waits for Jackson; record his answer with `train_ledger.py resume --run ID
          --answer ... --words \"...\"`", until his `resume` row or a `close` row comes after it (a closed run is refused as
          closed). `resume`, `close` and `trace` are not blocked by this. `approve` is (hole H3, 2026-11-07): it refuses a
          waiting run and writes nothing. The refusal rows `approve` writes (station "approval") are not counted as the row
          that makes a run wait, so a refused approval can still be redone.
          Hole H1 (Jackson, 2026-11-07: "Both guards"): `record` refuses a typed-in review PASS or copilot-check OK row;
          only bat_train.py after-review and copilot_check.py run write those, through record_station. Such a row also
          needs its real trace (the review's wf_ folder with journal.jsonl, agent-<id>.jsonl and a jx-* watcher row;
          Copilot's copilot-runs/<id>/ folder with attempt-<n>/output.jsonl and an OK log record), checked again by
          `approve`. Hole H2: `approve` re-takes the fingerprint from the review row's root and files.
          python3 -I tools/train_ledger.py approve --run <id> --words "yes, approved" --fingerprint <sha256>
          (--words must be exactly one whole message Jackson sent after the Copilot pass, found with
          harvest_his_words.py; otherwise BLOCKED. Tests point TRAIN_HARVEST at a fake harvester.)
          python3 -I tools/train_ledger.py close --run <id> --reason "Jackson refused the re-plan"
          python3 -I tools/train_ledger.py close --run <id> --reason "..." --words "<his exact message>"
          (Gap G33, Jackson, 2026-11-06, D8: "Agent closes once". The agent may close a stalled run itself one time, with a
          reason starting "stall:", then rerun the piece. This is the one written exception to "only Jackson closes".
          Jackson, 2026-11-06: "Needs your exact words". `close` cannot tell Jackson from the agent, so any close of a
          run whose job piece already has one counted stall (whatever the reason text, with or without "stall:") must
          carry --words: exactly one whole message Jackson sent after that run's last row, checked the way `approve`
          checks its words. Without valid words it is refused, writes nothing, and says "Next: bring this to Jackson;
          he closes it with his exact words". Closes of runs not in a job, or of a piece with no counted stall, are unchanged.)
          python3 -I tools/train_ledger.py resume --run <id> --answer {try-again,review-again,change-request,close} --words "<his exact message>"
          (Decision D1, Jackson, 2026-11-06: "Four answers" at a stop: "try again" (the same station), "I changed something,
          review again from 4", "change the request or criteria, back to 3", "close this run"; and "A step with your words".
          It records his answer to a run whose latest row was sent to Jackson ("Next: bring this to Jackson"). --words must
          be exactly one whole message Jackson sent after that row, checked the way `approve` and `close` check theirs.
          It writes one "resume" row naming the answer, his words and the station to resume: the latest row's station for
          try-again, "4 self-review of one file" for review-again, "3 write the contract" for change-request. It gives the
          run one fresh try: the count of ways back (D2, below) starts again from this row. "close" writes the closing row,
          same as `close` with his words. A run that is closed, or was not sent to Jackson, or has missing, old or not-his
          words, is refused, writes nothing, and ends with a plain Next. A piece that `work-complete` refused is
          resumed with the form below.)
          python3 -I tools/train_ledger.py resume --run <id> --answer replan-approved --plan PLANFILE --words "<his exact message>"
          (Decision D4, Jackson, 2026-11-06: "Agent writes, I approve", and 2026-11-07: "Tool enforces it". After a review ends
          REPLAN, the agent writes the re-plan from the stuck list and Jackson approves it with one multiple-choice question
          before the rerun. This records his approval. It is allowed only when the run's latest review row is a REPLAN (its
          next is replan) with no approval after it; --words must be exactly one whole message Jackson sent after that row,
          checked the way `approve` and `close` check theirs; PLANFILE must exist. It writes one "resume" row with answer
          "replan-approved", his words, plan_path (the plan's absolute path), plan_sha256 and resume_station "4 Self-review of
          ONE file". Otherwise it is refused, writes nothing, and ends with a plain Next. Each REPLAN needs its own approval.
          A closed run is still refused, and a second REPLAN is still refused by `record`; neither safety rule is loosened.)
          python3 -I tools/train_ledger.py resume --work <name> --seq <N> --answer {try-again,review-again,change-request} --words "<his exact message>"
          (The same step for a piece that `work-complete` refused twice, in place of --run: exactly one of the two forms.
          Jackson, 2026-11-06: "Count carries on", fix "your resume step gives it one fresh try". It needs the newest
          "work" row naming that piece to be one sent to Jackson, and --words one whole message of his sent after that
          row. It writes a "resume" row (name, seq, answer, words, resume_station: "2 Open the run", "4 Self-review of
          ONE file" or "3 Write the contract"); the per-piece count of ways back restarts there, so the next
          `new-run --work NAME --seq N` is allowed once, then refused again. "close" is refused for a piece: it has no
          run to close; drop it with `work-amend`.)
          python3 -I tools/train_ledger.py copy-back --run <id> --from COPYFILE --to TARGET
          (Jackson, 2026-11-06: "Review a copy". The train's own tools are locked from helpers, so a train tool is reviewed as
          a copy in the scratch folder; after his approval the main agent copies the approved file back with this command.
          It refuses, writes nothing and ends with a plain Next unless: the run is approved (an approval row exists and no
          closing row came after it); COPYFILE has the same fingerprint the approval checked (bat_train.py `fingerprint
          --root <the review row's recorded root> COPYFILE`, reused, so COPYFILE must sit inside that root, at the path it was
          reviewed under, and it covers one file); TARGET already exists (copy-back replaces a file, it never creates one);
          and the run was not already copied back. On success it copies the bytes, reads TARGET again to confirm its sha256
          equals COPYFILE's (if not, it puts the old bytes back and refuses), and writes one "copy-back" row with from, to
          and both sha256. Safety: this is the only way an approved train tool reaches its real place; a changed copy is
          never copied.)
          python3 -I tools/train_ledger.py trace --run <id>
          python3 -I tools/train_ledger.py work-open --name <name> --pieces <file.json> --window <N> --root <dir>
          (the file is {"pieces": [{"seq": 1, "path": "..."}, ...]}; seq must run 1..M with no gap or repeat and every
          path must exist; one "work" row records the name, the total M, the list and the list file's sha256; a name
          already opened is refused. This is the "open" step of the partitioning protocol, like TCP agreeing the
          numbering before it sends. Jackson, 2026-11-06: "ensure theres a Partitioning Protocol".)
          --root (required, an existing folder) is the folder every file fingerprint is measured from. Jackson,
          2026-11-06: "Train sets it once": it is given only here, its absolute path is stored in the work row (key
          "root"), and `work-status` and `work-complete` use that stored folder. A folder that is missing or is not a
          folder is refused with a Next step. A job opened before this change has no stored folder: `work-status` and
          `work-complete` refuse it and say to open the job again.
          --window N (required, a whole number 1 or more) is how many pieces may be in flight at once; the number is
          not decided yet (Jackson: "Test, then decide"). `new-run --work NAME --seq N` starts a run for piece N and is
          refused unless the work exists, N is one of its pieces, no other run holding N is still open, and N is at most
          (lowest piece with no approval) + N_window - 1 (the TCP window). Jackson: "Side by side, capped".
          python3 -I tools/train_ledger.py work-status --name <name>
          (read-only; writes nothing. Prints the total, the window, "everything before piece X is approved" (X is the
          first piece with no approval, like a TCP acknowledgment: RFC 9293 3.4), each piece's state and which pieces
          may start now. An unopened name is BLOCKED. A run whose last row was sent to Jackson (its next field) is waiting
          for him and is never counted as stalled. A piece whose open run has had no new row for longer than the stall
          limit shows "stalled: rerun once", or "stalled again: send to Jackson" when an earlier run of that piece was
          closed after sitting quiet past its limit, or closed with a reason starting "stall:" (counted from the log
          facts, whatever the close text says). "stalled: rerun once" also names the two commands: `close --run <id>
          --reason "stall: ..."`, then `new-run --work NAME --seq N`. The limit follows RFC 6298 (Computing TCP's Retransmission Timer):
          2.2 first review time R (header row to review row, seconds, oldest first; only this job's own runs count): SRTT = R, RTTVAR = R/2, limit =
          SRTT + max(G, 4*RTTVAR); 2.3 later times: RTTVAR then SRTT updated with 1/4 and 1/8; 5.5 each earlier stall of
          the piece doubles its limit. G = 1 second because the run log times are whole seconds. No review time yet: no
          stalls, said in one line.)
          python3 -I tools/train_ledger.py work-complete --name <name>
          (takes no --root: the folder is fixed at work-open, and a typed one is refused with a Next step saying so.)
          (the ONLY way to write a work-level "done" row; the end of the partitioning protocol, like TCP close: "A TCP
          implementation will reliably deliver all buffers SENT before the connection was CLOSED", RFC 9293 3.6, and the
          checksum rule, 3.1: "the receiver MUST check it". It passes only if every piece 1..M has a run with an approval
          row, each piece's file now has the same fingerprint (bat_train.py `fingerprint --root <stored folder> FILE`, reused) as in
          that approval row, and the piece list file still has the fingerprint the work row holds. On success it writes
          one "work-done" row with every piece's run id and fingerprint in piece order. Otherwise it prints BLOCKED naming
          each failing piece and why, exits 1 and writes a "work" row with status BLOCKED and next "re-review the named
          pieces", or "sent to Jackson" when the piece list changed. Each failing piece's line also gives its way back: `new-run --work NAME --seq N`, then stations 2 to 10 (G36). A second work-complete on a done work is refused.
          (accepted by Jackson, 2026-11-06: "Accept all"; the work row keeps "list_path", the piece list file's absolute path, so its fingerprint can be re-checked.)
          python3 -I tools/train_ledger.py work-amend --name <name> --pieces <new file.json> --words "<his exact message>"
          (Gap G37, Jackson, 2026-11-06, D7: "Change with my words"; he accepted building it from the two parts that already
          exist: the check of his exact words that `approve` and `close` use, and the piece-list reader `work-open` uses.
          It is the way back when the piece list changed, the list file moved, or a piece must be added or dropped. The new
          list is read with the same reader and rules as `work-open`; --words must be exactly one whole message Jackson sent
          after the job's latest row. It writes one new "work" row (amend true) with the new list and the new list file's
          fingerprint; the folder and window stay as stored at work-open. An approval of a piece is kept only if the same
          path is still in the list and its file's fingerprint is unchanged (the row's "kept" says which run is kept for
          which new piece number); every other piece must be reviewed again. A job that is not opened, or is already done,
          is refused. Any problem is refused, writes nothing, and ends with a plain Next.)
Ways back are taken once (Gap G32, Jackson, 2026-11-06, D2: "Once, then me": a way back may be taken once; the second
time goes to Jackson). This file counts two of the three loops G32 names, from the run log rows it already reads, no new
option or setting: (1) going back to the review after a file changed, counted per run: after `approve` refuses with "a file
changed after review", the first `record --station review` is allowed; once that has happened, the same thing again is
refused; (3) going back to a piece after `work-complete` refused it, counted per job piece: the first `new-run --work NAME
--seq N` after the refusal that named piece N is allowed; the second is refused. A refused return writes a row with next
"sent to Jackson" (a "review" row for loop 1, a "work" row for loop 3), writes no review row or run header, exits 1 and prints
"Next: bring this to Jackson". Loop (2), rerunning a blocked Copilot by hand, belongs to copilot_check.py (it starts the
Copilot run, and this file only receives the row after the run has already happened), so it is not counted here.
"""
import argparse
import datetime
import fcntl
import hashlib
import importlib.util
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
FILE_CHANGED = "a file changed after review: review it again (station 4)"
RESUME_HOW = "`resume --run <id> --answer {try-again,review-again,change-request,close} --words \"his exact message\"`"
ASK_NOW = f"Next: bring this to Jackson; his answer is recorded with {RESUME_HOW}"
SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")


TOOL_FAULT = "tool fault"  # a refusal starting with this is the tool's fault, so it is not sent on to Jackson


class Blocked(Exception):
    """Something cannot be established; the message is shown to Jackson after the word BLOCKED."""


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Blocked(f"bad command line: {message}. Next: run the command again with `--help` after its name to see what it takes")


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


def harvest_messages(since=None):
    """Jackson's real messages as [(datetime, text)], from harvest_his_words.py (file named by TRAIN_HARVEST in tests),
    run the way copilot_check.py runs it, with --since when given (only logs changed after the Copilot pass; Jackson,
    2026-11-06: "Fix the root"). Raises Blocked when the harvest cannot be trusted (finding R1-55)."""
    tool = os.environ.get("TRAIN_HARVEST") or HARVEST
    try:
        src = open(tool, encoding="utf-8").read()
    except OSError as e:
        raise Blocked(f"cannot read {tool} ({e})")
    missing = [fl for fl in HARVEST_FLAGS if fl not in src]
    if missing:
        raise Blocked(f"{os.path.basename(tool)} does not have {', '.join(missing)}")
    with tempfile.TemporaryDirectory() as tmp:  # (accepted by Jackson, 2026-11-06: "Accept all") a scratch folder, so approve writes nothing into sq-private
        out = os.path.join(tmp, "his-words.json")
        try:
            p = subprocess.run([sys.executable, "-I", tool, out, *HARVEST_FLAGS, *(("--since", since) if since else ())], capture_output=True, text=True,
                               timeout=HARVEST_TIMEOUT, stdin=subprocess.DEVNULL)
        except (OSError, subprocess.SubprocessError) as e:
            raise Blocked(f"the harvest could not run ({type(e).__name__}: {e})")
        if p.returncode != 0:
            raise Blocked(f"the harvest exited {p.returncode}: {p.stderr.strip()[:200]}")
        try:  # (Jackson, 2026-11-06: "Any problem refuses") a missing report also blocks: without it an incomplete harvest cannot be told from a complete one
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
    return his_message_gap(harvest, words, since, "the Copilot pass", "ask Jackson for a fresh approval message (station 9)")


def his_message_gap(harvest, words, since, after, redo):
    """Why `words` are not one whole message of Jackson's sent after `since`, or None (shared by `approve` and `close`).
    `harvest` is (messages, error) read before the lock was taken, or None to read it now."""
    try:
        if harvest is None:
            harvest = (harvest_messages(), None)
        if harvest[1] is not None:
            raise harvest[1]
        msgs = harvest[0]
    except Blocked as e:
        return f"{TOOL_FAULT}: the tool that reads his messages failed ({e}). This is not a problem with his words. The agent should fix or report the tool, not ask him again"
    if not any(d > since and t.strip() == words.strip() for d, t in msgs):
        return f"the words are not exactly one whole message Jackson sent after {after}. Redo: {redo}"
    return None


def fingerprint_now_gap(data, reviewed):
    """Why the files the review row names no longer match what was reviewed, or None. approve re-takes the fingerprint
    itself (bat_train.py fingerprint, reused) from the row's root and files, instead of trusting the one it is handed
    (hole H2, J/checks/2026-11-07-train-independent-check.md)."""
    root, files = data.get("root"), data.get("files")
    if not isinstance(root, str) or not isinstance(files, list) or not files or not all(isinstance(f, str) for f in files):
        return "the review row does not say which files were reviewed, so they cannot be checked. Redo: review it again (station 4)"
    try:
        now_fp = bat_train().fingerprint(root, files)
    except Exception as e:  # bat_train.Blocked (a file is gone or outside root): the reviewed files cannot be read
        return f"the reviewed files cannot be fingerprinted now ({e}). Redo: review it again (station 4)"
    return None if now_fp.lower() == reviewed.lower() else FILE_CHANGED


def approval_gap(rows, run, row=None, harvest=None):
    """Why `approve` must wait, or None. Jackson: review rounds, then the Copilot review, "then it comes to me for
    approval". Needs the latest `review` row PASS, and after it (line order, since times only count whole seconds)
    a `copilot-check` row OK. The approval's fingerprint must equal data.fingerprint on that latest review PASS row:
    he approves exactly what was reviewed (finding R1-3)."""
    mine = [r for r in rows if r.get("kind") == "station" and r.get("run") == run]
    reviews = [i for i, r in enumerate(mine) if r.get("station") == "review"]
    if not reviews or mine[reviews[-1]].get("status") != "PASS":
        return "the review has not passed. Redo: finish the review, then Copilot (stations 4 to 8)"
    if not any(r.get("station") == "copilot-check" and r.get("status") == "OK" for r in mine[reviews[-1] + 1:]):
        return "the Copilot check has not passed after the review. Redo: finish the review, then Copilot (stations 4 to 8)"
    reviewed = (mine[reviews[-1]].get("data") or {}).get("fingerprint")
    if not isinstance(reviewed, str) or not SHA256.match(reviewed):
        return "the review row has no fingerprint, so what was reviewed cannot be matched. Redo: review it again (station 4)"
    if row is not None and str(row.get("fingerprint", "")).lower() != reviewed.lower():
        return FILE_CHANGED
    if row is not None and fingerprint_now_gap(mine[reviews[-1]].get("data") or {}, reviewed):
        return fingerprint_now_gap(mine[reviews[-1]].get("data") or {}, reviewed)
    if row is not None:
        return words_gap(mine, str(row.get("words", "")), harvest)
    return None


REVIEW_REDO = "review it again (station 4) with bat_train.py after-review"
COPILOT_REDO = "run the Copilot check again (copilot_check.py run --train-run)"


def result_file_text(row, label, redo):
    """(the text of the result file a log row names, None), or (None, why it cannot be used). The row must keep
    result_path (where the file is) and result_sha256 (its fingerprint); the file's bytes must still match that
    fingerprint. A row that keeps less is refused naming the missing field (D9, gap G40)."""
    data = row.get("data") if isinstance(row.get("data"), dict) else {}
    for field in ("result_path", "result_sha256"):
        value = data.get(field)
        if not isinstance(value, str) or not value or (field == "result_sha256" and not SHA256.match(value)):
            return None, f"the {label} row does not keep {field}, so its result file cannot be checked. Redo: {redo}"
    try:
        with open(data["result_path"], "rb") as f:
            raw = f.read()
    except OSError as e:
        return None, f"the {label} result file {data['result_path']} cannot be opened ({e}). Redo: {redo}"
    if hashlib.sha256(raw).hexdigest() != data["result_sha256"].lower():
        return None, (f"the {label} result file {data['result_path']} changed after it was recorded: its sha256 no longer "
                      f"matches the {label} row. Redo: {redo}")
    return raw.decode("utf-8", "replace"), None


def result_file_object(row, label, redo):
    """(the result file as a JSON object, None), or (None, why not)."""
    text, why = result_file_text(row, label, redo)
    if why:
        return None, why
    try:
        obj = json.loads(text)
    except ValueError:
        obj = None
    if not isinstance(obj, dict):
        return None, f"the {label} result file {row['data']['result_path']} is not a JSON object. Redo: {redo}"
    return obj, None


def field_gap(obj, name, want, label, row, redo):
    """Why the result file's field `name` does not equal `want` (what the log row or the run says), or None."""
    if not want:
        return f"the {label} row does not keep {name}, so its result file cannot be checked against it. Redo: {redo}"
    if obj.get(name) != want:
        return (f"the {label} result file {row['data']['result_path']} has {name} {obj.get(name)!r}, "
                f"but the log says {want!r}. Redo: {redo}")
    return None


def result_files_gap(rows, run):
    """D9, gap G40 (Jackson, 2026-11-06: "Check the result files"): why approval must wait because the real review result
    file or the real Copilot result file does not match its log row, or None. A hand-typed "review PASS" plus
    "copilot-check OK" keeps no real file, so it is refused (fail closed). When the stations have not passed at all,
    this says nothing and approval_gap gives that reason."""
    mine = [r for r in rows if r.get("kind") == "station" and r.get("run") == run]
    reviews = [i for i, r in enumerate(mine) if r.get("station") == "review"]
    if not reviews or mine[reviews[-1]].get("status") != "PASS":
        return None
    oks = [r for r in mine[reviews[-1] + 1:] if r.get("station") == "copilot-check" and r.get("status") == "OK"]
    if not oks:
        return None
    review, copilot = mine[reviews[-1]], oks[-1]
    rev, why = result_file_object(review, "review", REVIEW_REDO)
    if why:
        return why
    cop, why = result_file_object(copilot, "copilot-check", COPILOT_REDO)
    if why:
        return why
    rd, cd = review.get("data") or {}, copilot.get("data") or {}
    return (field_gap(rev, "verdict", rd.get("verdict"), "review", review, REVIEW_REDO)
            or field_gap(rev, "trainRunId", run, "review", review, REVIEW_REDO)
            or field_gap(cop, "status", "OK", "copilot-check", copilot, COPILOT_REDO)
            or field_gap(cop, "verdict", cd.get("verdict"), "copilot-check", copilot, COPILOT_REDO)
            or field_gap(cop, "train_run", run, "copilot-check", copilot, COPILOT_REDO))


def review_trace_gap(rows, data):
    """Hole H1 (J/checks/2026-11-07-train-independent-check.md; Jackson, 2026-11-07: "Both guards"): why a review PASS has
    no real trace, or None. The review's workflow folder (named wf_...) must hold the run's journal.jsonl and at least one
    helper record agent-<id>.jsonl, and the watcher must have logged a jx-* helper with one of those ids. An empty folder
    and a typed-up result, the check's fake, has none of these."""
    wf = data.get("workflow_dir")
    if not isinstance(wf, str) or not os.path.basename(os.path.normpath(wf)).startswith("wf_") or not os.path.isdir(wf):
        return "the review row names no workflow folder (wf_...) that exists. Redo: " + REVIEW_REDO
    try:
        names = os.listdir(wf)
    except OSError as e:
        return f"the review's workflow folder cannot be read ({e}). Redo: " + REVIEW_REDO
    ids = {n[len("agent-"):-len(".jsonl")] for n in names if n.startswith("agent-") and n.endswith(".jsonl")}
    if "journal.jsonl" not in names or not ids:
        return f"the review's workflow folder {wf} holds no journal.jsonl or no helper record (agent-<id>.jsonl). Redo: " + REVIEW_REDO
    if not any(r.get("kind") == "watcher" and str(r.get("agent_type", "")).startswith("jx-") and r.get("agent_id") in ids
               for r in rows):
        return f"no watcher row names a jx-* helper from the review's workflow folder {wf}. Redo: " + REVIEW_REDO
    return None


def copilot_trace_gap(run, data):
    """Hole H1 ("Both guards"): why a copilot-check OK has no real trace, or None. Its result file must be
    <checks>/copilot-runs/<copilot_run>/result.json (copilot_check.py save_result_file), that folder must hold a non-empty
    attempt-<n>/output.jsonl (Copilot's own output), and <checks>/copilot-runs.jsonl must hold an OK "run" record for that
    copilot run and this train run (copilot_check.py write_run_log). The copilot-runs folder must be the one beside the
    run log, as copilot_check.py places both in jackson-richards/checks/ (re-check N2, 2026-11-07)."""
    cid, path = data.get("copilot_run"), data.get("result_path")
    if not isinstance(cid, str) or not cid or not isinstance(path, str):
        return "the copilot-check row names no copilot_run or no result_path. Redo: " + COPILOT_REDO
    folder = os.path.dirname(os.path.abspath(path))
    if os.path.basename(path) != "result.json" or os.path.basename(folder) != cid \
            or os.path.basename(os.path.dirname(folder)) != "copilot-runs":
        return f"the Copilot result {path} is not copilot-runs/{cid}/result.json. Redo: " + COPILOT_REDO
    checks = os.path.dirname(os.path.abspath(ledger_path()))  # copilot_check.py: J/checks/copilot-runs, beside the log
    if os.path.realpath(os.path.dirname(folder)) != os.path.realpath(os.path.join(checks, "copilot-runs")):
        return (f"the Copilot run folder {folder} is not beside the run log (in {checks}/copilot-runs/), where "
                "copilot_check.py saves it (re-check N2). Redo: " + COPILOT_REDO)
    try:
        outputs = [os.path.join(folder, n, "output.jsonl") for n in os.listdir(folder) if n.startswith("attempt-")]
    except OSError as e:
        return f"the Copilot run folder {folder} cannot be read ({e}). Redo: " + COPILOT_REDO
    if not any(os.path.isfile(p) and os.path.getsize(p) > 0 for p in outputs):
        return f"the Copilot run folder {folder} holds no attempt-<n>/output.jsonl from Copilot. Redo: " + COPILOT_REDO
    log = os.path.join(os.path.dirname(os.path.dirname(folder)), "copilot-runs.jsonl")
    try:
        with open(log, encoding="utf-8") as f:
            entries = parse_lines(f.read())
    except (OSError, Blocked) as e:
        return f"Copilot's log {log} cannot be read ({e}). Redo: " + COPILOT_REDO
    if not any(e.get("kind") == "run" and e.get("run_id") == cid and e.get("train_run") == run and e.get("status") == "OK"
               for e in entries):
        return f"Copilot's log {log} has no OK run record for {cid} on train run {run}. Redo: " + COPILOT_REDO
    return None


def refused_row(row, run, reason):
    """(the BLOCKED row to write, who was refused) for a gate reason. A refused run header (new-run) becomes a job row."""
    base = {"status": "BLOCKED", "time": now(), "reason": reason, "next": "sent to Jackson"}
    if row["kind"] == "header":
        return {"kind": "work", "name": row["work"], "seq": row["seq"], **base}, f"piece {row['seq']} of work {row['work']} refused"
    station = row.get("station", row["kind"])
    return {"kind": "station", "run": run, "station": station, **base}, f"{station} refused for run {run}"


def returns_taken(rows, is_refusal, is_return, is_fresh=lambda r: False):
    """(returns already taken, whether a refusal is waiting for its return), reading the rows in order. A return is a row
    that comes after a refusal and before the next one (Gap G32). A fresh row (his `resume`, D1) starts the count again."""
    taken, waiting = 0, False
    for r in rows:
        if is_fresh(r):
            taken = 0
        elif is_refusal(r):
            waiting = True
        elif waiting and is_return(r):
            taken, waiting = taken + 1, False
    return taken, waiting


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
                row, who = refused_row(row, need_run, reason)
                tail = "" if reason.startswith(TOOL_FAULT) or ASK_NOW in reason else ". Bring this to Jackson."
                blocked = Blocked(f"{who}: {reason}{tail}")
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


def whole_number(value, name, least):
    """`value` as a whole number of at least `least`, or Blocked."""
    if value is None or not re.fullmatch(r"[0-9]+", str(value).strip()) or int(value) < least:
        raise Blocked(f"{name} must be a whole number of {least} or more, got {value!r}. Next: give {name} a whole number of {least} or more")
    return int(value)


def need(value, name):
    if value is None or not str(value).strip():
        raise Blocked(f"{name} is required and was empty. Next: run the command again with {name} given")
    return value


def run_is_closed(rows, run):
    """A run is closed once it has an approval row or a closing row."""
    return any(r.get("run") == run and r.get("kind") in ("approval", "close") for r in rows)


def refuse_if_closed(rows, run, _row):
    """Runs under the ledger lock (Gap G39): a run with an approval or closing row takes no more rows. Writes nothing."""
    if run_is_closed(rows, run):
        raise Blocked("run is closed/approved; open a new run")


def current_work(rows, name):
    """The newest row that holds job `name`'s piece list: the work-open row, or the newest work-amend row (gap G37)."""
    return next((r for r in reversed(rows) if r.get("kind") == "work" and r.get("name") == name and "pieces" in r), None)


def live_runs(rows, work, seq):
    """The run ids that count for piece `seq` of job `work` under its current list (gap G37). After a work-amend only the
    runs started after it count, plus the one run the amend row kept for that piece number ("kept")."""
    at = max((i for i, r in enumerate(rows) if r.get("kind") == "work" and r.get("name") == work and r.get("amend")), default=-1)
    kept = rows[at].get("kept") or {} if at >= 0 else {}
    after = [r["run"] for i, r in enumerate(rows) if i > at and r.get("kind") == "header" and r.get("work") == work and r.get("seq") == seq]
    return ([kept[str(seq)]] if str(seq) in kept else []) + after


def window_gap(rows, work, seq):
    """Why piece `seq` of `work` may not start yet, or None. TCP-style window: only pieces inside the window may be in
    flight, so seq must be at most (lowest piece with no approved run) + window - 1."""
    opened = current_work(rows, work)
    if not opened:
        return f"work {work} has not been opened. Next: open it with `work-open` first"
    seqs = [p["seq"] for p in opened["pieces"]]
    if seq not in seqs:
        return f"piece {seq} is not one of work {work}'s pieces (1..{len(seqs)}). Next: use one of those piece numbers"
    if any(not run_is_closed(rows, run) for run in live_runs(rows, work, seq)):
        return f"piece {seq} of work {work} is already held by a run that is not closed. Next: finish that run, or close it with `close --run <id> --reason ...`"
    done = {s for s in seqs if approved_run(rows, work, s)}
    lowest = min(s for s in seqs if s not in done) if len(done) < len(seqs) else len(seqs) + 1
    if seq > lowest + opened["window"] - 1:
        return f"piece {seq} is beyond the window: piece {lowest} is the lowest not approved and the window is {opened['window']}. Next: get piece {lowest} approved, or start piece {lowest} now"
    return None


def cmd_new_run(a):
    project = need(a.project, "--project")
    if (a.work is None) != (a.seq is None):
        raise Blocked("--work and --seq go together. Next: give both, or neither")
    run = f"{datetime.date.today().isoformat()}-{secrets.token_hex(4)}"
    row = {"kind": "header", "run": run, "project": project, "time": now()}
    check = None
    if a.work is not None:
        row.update(work=a.work, seq=whole_number(a.seq, "--seq", 0))

        def check(rows, _run, _row):
            gap = window_gap(rows, row["work"], row["seq"])
            if gap:
                raise Blocked(gap)
    append(row, check=check, gate=(lambda rows, _run, new: piece_return_gap(rows, new)) if a.work is not None else None)
    print(run)


def piece_return_gap(rows, new):
    """Reason to refuse a new run that is a second return to a piece `work-complete` refused (Gap G32 loop 3, D2).
    Counted per job piece: refusals naming the piece (failed_pieces), then the run headers that follow them."""
    work, seq = new["work"], new["seq"]
    taken, waiting = returns_taken(rows, lambda r: r.get("kind") == "work" and r.get("name") == work and seq in r.get("failed_pieces", []),
                                   lambda r: r.get("kind") == "header" and r.get("work") == work and r.get("seq") == seq,
                                   lambda r: r.get("kind") == "resume" and r.get("name") == work and r.get("seq") == seq)
    if waiting and taken >= 1:
        return f"second return to piece {seq} refused: the one way back after work-complete refused it is used up. {ASK_NOW}"
    return None


ASK_JACKSON = f"Next: bring this to Jackson; he closes it with his exact words (recorded with `close --words` or {RESUME_HOW})"


def close_needs_words(rows, run):
    """True when `run` belongs to a job piece that already has one counted stall (gap G33): its close then needs his words."""
    head = next((r for r in rows if r.get("kind") == "header" and r.get("run") == run), {})
    return head.get("work") is not None and piece_stalls(rows, head["work"], head.get("seq"), stall_limit(rows, head["work"])[0]) >= 1


def last_row_time(rows, run):
    """The newest time on any row of `run`, or None."""
    return max((d for r in rows if r.get("run") == run and (d := parse_time(r.get("time")))), default=None)


def second_stall_gap(rows, run, words, harvest):
    """Refuses the close of a piece that already had a stall unless `words` are one whole message Jackson sent after the
    run's last row (Jackson, 2026-11-06: "Needs your exact words"). Writes nothing."""
    if not close_needs_words(rows, run):
        return
    since = last_row_time(rows, run)
    if not words or not words.strip() or harvest is None or since is None:
        raise Blocked(f"this piece has stalled before, and the agent may close a stalled run only once; a second close needs --words with his exact message. {ASK_JACKSON}")
    gap = his_message_gap(harvest, words, since, "this run's last row", "ask Jackson")
    if gap:
        raise Blocked(f"{gap}. {ASK_JACKSON}")


def cmd_close(a):
    run, reason = need(a.run, "--run"), need(a.reason, "--reason")
    rows, harvest = read_rows(), None
    since = last_row_time(rows, run)
    if since and a.words and a.words.strip() and close_needs_words(rows, run):  # the slow harvest runs before the lock, as in `approve`
        try:
            harvest = (harvest_messages(since.isoformat(timespec="seconds")), None)
        except Blocked as e:
            harvest = (None, e)
    append({"kind": "close", "run": run, "reason": reason, "next": "none: closed", "time": now()}, need_run=run,
           check=lambda rs, rn, row: second_stall_gap(rs, rn, a.words, harvest))
    print(f"closed {run}")


RESUME_STATIONS = {"review-again": "4 Self-review of ONE file", "change-request": "3 Write the contract"}
ANSWERS = ("try-again", "review-again", "change-request", "close")
PIECE_STATIONS = {"try-again": "2 Open the run", **RESUME_STATIONS}


def resume_gap(rows, run, answer, words, harvest):
    """Runs under the ledger lock: refuses unless the run is open, its latest row was sent to Jackson, and `words` are one
    whole message Jackson sent after that row (D1, "A step with your words"). Returns the station to resume. Writes nothing."""
    if run_is_closed(rows, run):
        raise Blocked(f"run {run} is closed/approved. Next: open a new run")
    if not waiting_for_jackson(rows, run):
        raise Blocked(f"run {run} was not sent to Jackson, so there is nothing for him to answer. Next: carry on with the run, or bring it to Jackson first")
    last = [r for r in rows if r.get("run") == run][-1]
    gap = his_message_gap(harvest, words, last_row_time(rows, run), "this run's last row", "ask Jackson")
    if gap:
        raise Blocked(f"{gap}. {ASK_NOW}")
    if answer == "try-again" and not last.get("station"):
        raise Blocked("the latest row names no station to try again. Next: use `review-again` or `change-request`, or bring this to Jackson")
    return last.get("station") if answer == "try-again" else RESUME_STATIONS.get(answer)


def piece_sent_row(rows, work, seq):
    """The newest `work` row naming piece `seq` of `work` if it was sent to Jackson and no `resume` came after it, else None."""
    named = [r for r in rows if r.get("kind") in ("work", "resume") and r.get("name") == work and (r.get("seq") == seq or seq in r.get("failed_pieces", []))]
    last = named[-1] if named else None
    return last if last and last.get("kind") == "work" and "sent to jackson" in str(last.get("next", "")).lower() else None


def cmd_resume_piece(a):
    work, seq, words = need(a.work, "--work"), whole_number(a.seq, "--seq", 0), need(a.words, "--words")
    if a.answer == "close":
        raise Blocked(f"a piece cannot be closed: it has no run to close. Next: drop it with `work-amend --name {work} --pieces <new list> --words \"his exact message\"`")
    rows, harvest = read_rows(), None
    sent = piece_sent_row(rows, work, seq)
    if sent and parse_time(sent.get("time")):
        try:
            harvest = (harvest_messages(parse_time(sent["time"]).isoformat(timespec="seconds")), None)
        except Blocked as e:
            harvest = (None, e)

    def check(rs, _rn, new):
        row = piece_sent_row(rs, work, seq)
        if row is None or parse_time(row.get("time")) is None or harvest is None:
            raise Blocked(f"piece {seq} of work {work} was not sent to Jackson, so there is nothing for him to answer. Next: carry on with the job, or bring it to Jackson first")
        gap = his_message_gap(harvest, words, parse_time(row["time"]), "the row that sent this piece to him", "ask Jackson")
        if gap:
            raise Blocked(f"{gap}. {ASK_NOW}")
        new["resume_station"] = PIECE_STATIONS[a.answer]

    row = {"kind": "resume", "name": work, "seq": seq, "answer": a.answer, "words": words, "time": now()}
    append(row, check=check)
    print(f"resumed piece {seq} of work {work} at {row['resume_station']}")


REPLAN_ANSWER = "replan-approved"
REPLAN_STATION = "4 Self-review of ONE file"
REPLAN_ASK = ("Next: bring the re-plan to Jackson as one multiple-choice question; his answer is recorded with "
              "`resume --run <id> --answer replan-approved --plan PLANFILE --words \"his exact message\"`")


def latest_review_replan(rows, run):
    """The run's latest review row if it is a REPLAN (next: replan) with no re-plan approval after it, else None."""
    mine = [r for r in rows if r.get("run") == run]
    reviews = [i for i, r in enumerate(mine) if r.get("station") == "review"]
    if not reviews:
        return None
    last = mine[reviews[-1]]
    if last.get("status") != "REPLAN" or (last.get("data") or {}).get("train_next") != "replan":
        return None
    approved = any(r.get("answer") == REPLAN_ANSWER for r in mine[reviews[-1] + 1:])
    return None if approved else last


def replan_gap(rows, run, words, harvest):
    """Runs under the ledger lock: refuses unless the run is open, its latest review row is a REPLAN not yet approved, and
    `words` are one whole message Jackson sent after that row (D4, 2026-11-06: "Agent writes, I approve"). Writes nothing."""
    if run_is_closed(rows, run):
        raise Blocked(f"run {run} is closed/approved. Next: open a new run")
    last = latest_review_replan(rows, run)
    if last is None or parse_time(last.get("time")) is None:
        raise Blocked(f"the latest review row of run {run} is not a re-plan waiting for approval (each re-plan needs its own). {REPLAN_ASK}")
    gap = his_message_gap(harvest, words, parse_time(last["time"]), "the REPLAN review row", "ask Jackson")
    if gap:
        raise Blocked(f"{gap}. {REPLAN_ASK}")


def cmd_resume_replan(a):
    """Records Jackson's approval of the agent's re-plan: his words, the plan file's path and its sha256 (D4)."""
    run, words, plan = need(a.run, "--run"), need(a.words, "--words"), need(a.plan, "--plan")
    if not os.path.isfile(plan):
        raise Blocked(f"the plan file {plan} does not exist. Next: write the re-plan, then ask Jackson")
    rows, harvest = read_rows(), None
    last = latest_review_replan(rows, run)
    if last is not None and parse_time(last.get("time")):  # the slow harvest runs before the lock, as in `close`
        try:
            harvest = (harvest_messages(parse_time(last["time"]).isoformat(timespec="seconds")), None)
        except Blocked as e:
            harvest = (None, e)
    row = {"kind": "resume", "run": run, "answer": REPLAN_ANSWER, "words": words, "plan_path": os.path.abspath(plan),
           "plan_sha256": sha256_of(plan), "resume_station": REPLAN_STATION, "time": now()}
    append(row, need_run=run, check=lambda rs, rn, _row: replan_gap(rs, rn, words, harvest))
    print(f"re-plan approved for {run}; resumed at {REPLAN_STATION}")


def cmd_resume(a):
    if a.answer == REPLAN_ANSWER and a.run is not None:
        return cmd_resume_replan(a)
    if a.plan is not None:
        raise Blocked("--plan goes only with --answer replan-approved. Next: run the command again without it")
    if a.answer not in ANSWERS:
        raise Blocked(f"--answer must be one of {', '.join(ANSWERS)}, got {a.answer!r}. Next: run the command again with one of them")
    if (a.run is None) == (a.work is None and a.seq is None) or (a.run is not None and (a.work is not None or a.seq is not None)):
        raise Blocked("give exactly one of --run ID, or --work NAME with --seq N. Next: run the command again with one form")
    if a.run is None:
        return cmd_resume_piece(a)
    run, words = need(a.run, "--run"), need(a.words, "--words")
    rows, harvest = read_rows(), None
    since = last_row_time(rows, run)
    if since:  # the slow harvest runs before the lock, as in `close`
        try:
            harvest = (harvest_messages(since.isoformat(timespec="seconds")), None)
        except Blocked as e:
            harvest = (None, e)
    row = {"kind": "close" if a.answer == "close" else "resume", "run": run, "answer": a.answer, "words": words, "time": now()}
    if a.answer == "close":
        row.update(reason="Jackson answered: close this run", next="none: closed")

    def check(rs, rn, new):
        station = resume_gap(rs, rn, a.answer, words, harvest)
        if station:
            new["resume_station"] = station

    append(row, need_run=run, check=check)
    print(f"closed {run}" if a.answer == "close" else f"resumed {run} at {row['resume_station']}")


def second_replan_gap(rows, run, _row):
    """Reason to refuse a REPLAN when this run already has one. Runs under the ledger lock, so two at once cannot both pass.
    Jackson, 2026-11-05: "3 rounds, then re-plan once" and "Code blocks it"."""
    if any(r.get("run") == run and r.get("status") == "REPLAN" for r in rows):
        return "second REPLAN refused: the one re-plan for this run is used up"
    return None


def review_return_gap(rows, run, _row):
    """Reason to refuse a review row that is a second return after a changed file (Gap G32 loop 1, D2: "Once, then me").
    Counted per run from its rows: `approve` refusals saying a file changed, then the review rows that follow them."""
    taken, waiting = returns_taken([r for r in rows if r.get("run") == run], lambda r: r.get("reason") == FILE_CHANGED,
                                   lambda r: r.get("station") == "review" and r.get("status") != "BLOCKED",
                                   lambda r: r.get("kind") == "resume")
    if waiting and taken >= 1:
        return f"second return to the review refused: the one way back after a changed file is used up. {ASK_NOW}"
    return None


WAITS_NEXT = ("Next: this run waits for Jackson; record his answer with "
              "`train_ledger.py resume --run ID --answer ... --words \"...\"`")


def refuse_if_closed_or_waiting(rows, run, row):
    """Runs under the ledger lock: `record` takes no new station row on a closed run, nor on a run whose latest row was
    sent to Jackson until his `resume` (or a `close`) comes after it (D2 "Once, then me"; D1 "Four answers"; D4 "Tool
    enforces it"). Writes nothing. The refusal rows `approve` writes (station "approval") are not looked at, so a refused
    approval still sends the run back to be redone (for example after a changed file)."""
    refuse_if_closed(rows, run, row)
    if waiting_for_jackson([r for r in rows if r.get("station") != "approval"], run):
        raise Blocked(f"run {run} was sent to Jackson and has not been answered, so no {row['station']} row is taken. {WAITS_NEXT}")


def refuse_approval_if_closed_or_waiting(rows, run, row):
    """Runs under the ledger lock: `approve` takes no approval on a closed run, nor on a run sent to Jackson and not yet
    answered (hole H3, J/checks/2026-11-07-train-independent-check.md; D2 "Once, then me"; D4 "Tool enforces it").
    Writes nothing. Earlier refused approvals (station "approval") are not looked at, so a retry is judged as before."""
    refuse_if_closed(rows, run, row)
    if waiting_for_jackson([r for r in rows if r.get("station") != "approval"], run):
        raise Blocked(f"run {run} was sent to Jackson and has not been answered, so no approval is taken. {WAITS_NEXT}")


def record_gap(rows, run, row):
    """Reasons to refuse a `record`, run under the ledger lock: a second REPLAN, or a second return to the review."""
    if row["status"] == "REPLAN" and second_replan_gap(rows, run, row):
        return second_replan_gap(rows, run, row)
    return review_return_gap(rows, run, row) if row["station"] == "review" else None


def cmd_record(a):
    run, station = need(a.run, "--run"), need(a.station, "--station")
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
    record_station(row, by_hand=True)
    print(f"recorded {run} {station} {a.status}")


PASS_ROWS = {("review", "PASS"): "bat_train.py after-review", ("copilot-check", "OK"): "copilot_check.py run --train-run"}


def trace_gap(rows, row):
    """Hole H1: the real-trace check for the two rows approval trusts (review PASS, copilot-check OK), else None."""
    data = row.get("data") if isinstance(row.get("data"), dict) else {}
    if (row.get("station"), row.get("status")) == ("review", "PASS"):
        return review_trace_gap(rows, data)
    if (row.get("station"), row.get("status")) == ("copilot-check", "OK"):
        return copilot_trace_gap(row["run"], data)
    return None


def approval_trace_gap(rows, run):
    """Hole H1: approve re-checks the real traces of the latest review PASS and the copilot-check OK after it."""
    mine = [r for r in rows if r.get("kind") == "station" and r.get("run") == run]
    reviews = [i for i, r in enumerate(mine) if r.get("station") == "review"]
    if not reviews or mine[reviews[-1]].get("status") != "PASS":
        return None
    oks = [r for r in mine[reviews[-1] + 1:] if r.get("station") == "copilot-check" and r.get("status") == "OK"]
    return trace_gap(rows, mine[reviews[-1]]) or (trace_gap(rows, oks[-1]) if oks else None)


def record_station(row, by_hand=False):
    """Write one station row with every record refusal (bad status, no next step, closed, waiting for Jackson, second
    re-plan or return). Called by `record`, and imported by bat_train.py after-review and copilot_check.py run for the
    rows they write (hole H1)."""
    if row.get("status") not in STATUSES:
        raise Blocked(f"--status must be one of {'|'.join(STATUSES)}, got {row.get('status')!r}")
    if row["status"] in NEEDS_NEXT and (row.get("next") is None or not str(row.get("next")).strip()):
        raise Blocked(f"--status {row['status']} needs --next: say what happens next (example: \"sent to Jackson\")")
    def check(rows, run, r):
        refuse_if_closed_or_waiting(rows, run, r)
        tool = PASS_ROWS.get((r.get("station"), r.get("status")))
        if by_hand and tool:  # hole H1, Jackson, 2026-11-07: "Both guards". Writes nothing.
            raise Blocked(f"a {r['station']} {r['status']} row cannot be typed in with `record`; only {tool} writes it, "
                          "from the real result. Next: run that station's tool")
    append(row, need_run=row["run"], check=check, gate=lambda rows, rn, r: record_gap(rows, rn, r) or trace_gap(rows, r))


def cmd_approve(a):
    run, words = need(a.run, "--run"), need(a.words, "--words")
    if not SHA256.match(a.fingerprint or ""):
        raise Blocked("--fingerprint must be a sha256 (64 hex characters)")
    ok = [(d, r["time"]) for r in read_rows() if r.get("kind") == "station" and r.get("run") == run
          and r.get("station") == "copilot-check" and r.get("status") == "OK" and (d := parse_time(r.get("time")))]
    since = max(ok)[1] if ok else None  # the same time words_gap uses
    try:  # (accepted by Jackson, 2026-11-06: "Accept all") the slow harvest runs before the lock is taken, so other writers are never held up by it
        harvest = (harvest_messages(since), None)
    except Blocked as e:
        harvest = (None, e)  # the gate turns this into the same BLOCKED row as before
    append({"kind": "approval", "run": run, "words": words, "fingerprint": a.fingerprint.lower(), "time": now()},
           need_run=run, check=refuse_approval_if_closed_or_waiting, gate=lambda rows, rn, row: approval_gap(rows, rn) or result_files_gap(rows, rn)
           or approval_trace_gap(rows, rn) or approval_gap(rows, rn, row, harvest))
    print(f"approved {run}")


def sha256_of(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def copy_back_gap(rows, run, src, dst):
    """Why `copy-back` must wait, or None. Every check is on the ledger rows and the two files; nothing is written."""
    mine = [r for r in rows if r.get("run") == run]
    approvals = [i for i, r in enumerate(mine) if r.get("kind") == "approval"]
    if not approvals or any(r.get("kind") == "close" for r in mine[approvals[-1] + 1:]):
        return f"run {run} is not approved (or was closed after its approval). Next: approve it first with `approve`"
    if any(r.get("kind") == "copy-back" for r in mine):
        return f"run {run} was already copied back. Next: bring this to Jackson; a second copy-back needs a new run"
    if not os.path.isfile(dst):
        return f"{dst} does not exist; copy-back replaces a file, it never creates one. Next: give --to an existing file"
    reviews = [r for r in mine if r.get("kind") == "station" and r.get("station") == "review" and r.get("status") == "PASS"]
    root = ((reviews[-1].get("data") or {}).get("root") if reviews else None)
    if not isinstance(root, str) or not root:
        return "the review row has no recorded root, so the copy cannot be matched. Next: bring this to Jackson"
    try:
        got = bat_train().fingerprint(root, [src])
    except Exception as e:
        return f"the copy {src} cannot be fingerprinted inside {root} ({e}). Next: give --from the reviewed copy"
    if got.lower() != str(mine[approvals[-1]].get("fingerprint", "")).lower():
        return f"{src} is not the file Jackson approved (its fingerprint differs). Next: review the changed copy again; nothing was copied"
    return None


def replace_file(data, dst):
    """Put `data` in `dst` (same folder temp file, then a swap, keeping the old file's permissions); return the sha256 read back."""
    old = open(dst, "rb").read()
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(dst)))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, os.stat(dst).st_mode & 0o7777)
        os.replace(tmp, dst)
    except OSError as e:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise Blocked(f"could not replace {dst} ({e}). Next: check the folder is writable, then run copy-back again")
    got = sha256_of(dst)
    if got != hashlib.sha256(data).hexdigest():
        with open(dst, "wb") as f:
            f.write(old)
        raise Blocked(f"{dst} did not read back the same as the copy; the old bytes were put back. Next: bring this to Jackson")
    return got


def cmd_copy_back(a):
    run, src, dst = need(a.run, "--run"), need(a.copyfile, "--from"), need(a.to, "--to")
    row = {"kind": "copy-back", "run": run, "from": os.path.abspath(src), "to": os.path.abspath(dst), "time": now()}

    def do_copy(rows, rn, _row):
        reason = copy_back_gap(rows, rn, src, dst)
        if reason:
            raise Blocked(reason)
        with open(src, "rb") as f:
            data = f.read()
        row["from_sha256"], row["to_sha256"] = sha256_of(src), replace_file(data, dst)
        if row["from_sha256"] != row["to_sha256"]:
            raise Blocked(f"{src} changed while it was copied. Next: bring this to Jackson")
    append(row, need_run=run, check=do_copy)
    print(f"copied back {run}")


def trace_field_lines(rows, run, seen):
    out = []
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
    return out


def trace_step_lines(run_rows):
    # Each step and what came next (checker defect D2).
    out = []
    for r in run_rows:
        if r.get("kind") == "station":
            out.append(f"step: {r.get('station')} {r.get('status')} | reason: {r.get('reason')} | next: {r.get('next')}")
        elif r.get("kind") == "approval":
            out.append(f"step: approval | words: {r.get('words')} | fingerprint: {r.get('fingerprint')}")
    return out


def trace_workflow_dirs(run_rows):
    """The workflow folders recorded on this run's review rows, each once."""
    dirs = []
    for r in run_rows:
        d = (r.get("data") or {}).get("workflow_dir") if isinstance(r.get("data"), dict) else None
        if r.get("kind") == "station" and r.get("station") == "review" and isinstance(d, str) and d not in dirs:
            dirs.append(d)
    return dirs


def trace_has_file(dirs, row):
    aid = row.get("agent_id")  # (accepted by Jackson, 2026-11-06: "Accept all") a non-text id or one with a slash can never name a helper file
    return isinstance(aid, str) and aid and "/" not in aid and any(
        os.path.isfile(os.path.join(d, f"agent-{aid}.jsonl")) for d in dirs)


def trace_watcher_lines(rows, run, run_rows, seen):
    # Watcher rows from workflow helpers carry no run id (the Workflow tool cannot set TRAIN_RUN_ID for them), so a row
    # belongs to this run when its agent_id has a file agent-<agent_id>.jsonl in a workflow_dir recorded on one of this
    # run's review rows (Jackson, 2026-11-06: exact match instead of a time window). Rows stamped with the run id count too.
    out = []
    dirs = trace_workflow_dirs(run_rows)
    watched = [r for r in rows if r.get("kind") == "watcher" and (r.get("run") == run or trace_has_file(dirs, r))]
    if not dirs:
        out.append("no workflow_dir recorded on this run: watcher rows are matched by run id only")
    out.append(f"watcher rows (matched by run id or helper file): {len(watched)}")
    for r in watched:
        for k in ("session_id", "agent_id", "agent_type"):
            if r.get(k) is not None and (k, json.dumps(r[k], sort_keys=True)) not in seen:
                seen.add((k, json.dumps(r[k], sort_keys=True)))
                out.append(f"{k}: {r[k]}")
        if r.get("decision") in ("block", "failing", "error", "allow-at-cap"):
            out.append(f"watcher {r.get('decision')}: {r.get('agent_type')} {r.get('event')} | {r.get('reason')} | "
                       f"next: {r.get('next')}")
    return out


def trace_window(run_rows):
    """(start, end) of the run: its header time to its latest row time. None for a side it cannot read."""
    times = [parse_time(r.get("time")) for r in run_rows]
    times = [t for t in times if t]
    return (min(times), max(times)) if times else (None, None)


def trace_unmatched_files(rows, dirs):
    """(helper id, why) for each agent-<id>.jsonl in the recorded folders that no watcher row names, and for each folder that cannot be read."""
    named = {r["agent_id"] for r in rows if r.get("kind") == "watcher" and isinstance(r.get("agent_id"), str)}
    found, seen = [], set()
    for d in dirs:
        try:
            names = sorted(os.listdir(d))
        except OSError as e:
            found.append(("unknown", f"workflow folder {d} cannot be read: {type(e).__name__}"))
            continue
        for n in names:
            aid = n[len("agent-"):-len(".jsonl")]
            if n.startswith("agent-") and n.endswith(".jsonl") and aid not in named and aid not in seen:
                seen.add(aid)
                found.append((aid, f"its record file {os.path.join(d, n)} has no watcher row"))
    return found


def trace_unmatched_rows(rows, run, run_rows, dirs, matched):
    """(helper id, why) for each helper with a watcher row in the run's time window, from a session this run recorded, and no file."""
    sessions = {r["session_id"] for r in list(run_rows) + matched if isinstance(r.get("session_id"), str)}
    start, end = trace_window(run_rows)
    found, seen = [], set()
    for r in rows:
        aid, ts = r.get("agent_id"), parse_time(r.get("ts"))
        late = ts is not None and start is not None and not (start <= ts <= end)
        if (r.get("kind") != "watcher" or r.get("run") not in (None, "") or not isinstance(aid, str) or not aid
                or aid in seen or late or r.get("session_id") not in sessions or trace_has_file(dirs, r)):
            continue
        seen.add(aid)
        found.append((aid, f"a watcher row from session {r.get('session_id')} is in the run's time window but no agent-{aid}.jsonl is in the recorded workflow folders"))
    return found


def trace_incomplete_lines(rows, run, run_rows):
    """Helpers `trace` could not match, one INCOMPLETE line each, then a plain Next. Empty when every helper matched."""
    dirs = trace_workflow_dirs(run_rows)
    matched = [r for r in rows if r.get("kind") == "watcher" and (r.get("run") == run or trace_has_file(dirs, r))]
    gaps = trace_unmatched_files(rows, dirs) + trace_unmatched_rows(rows, run, run_rows, dirs, matched)
    if not gaps:
        return []
    return [f"INCOMPLETE: helper {aid} could not be matched ({why})" for aid, why in gaps] + [
        "Next: the trace may be missing helpers; check before trusting it"]


def cmd_trace(a):
    run = need(a.run, "--run")
    rows = read_rows()
    heads = [r for r in rows if r.get("kind") == "header" and r.get("run") == run]
    if not heads:
        raise Blocked(f"run {run} has no header in {ledger_path()}")
    out = [f"run: {run}", f"project: {heads[0].get('project')}"]
    seen = set()
    out += trace_field_lines(rows, run, seen)
    run_rows = [r for r in rows if r.get("run") == run]
    out += trace_step_lines(run_rows)
    out += trace_watcher_lines(rows, run, run_rows, seen)
    incomplete = trace_incomplete_lines(rows, run, run_rows)
    print("\n".join(out + incomplete))
    if incomplete:
        sys.exit(1)  # an incomplete trace fails closed, like the other trace failures; the whole trace is still printed above


def read_piece_list(path, again="work-open"):
    """(pieces, sha256 of the file bytes) from a piece-list file, or Blocked when it cannot be trusted."""
    try:
        raw = open(path, "rb").read()
        pieces = json.loads(raw.decode("utf-8")).get("pieces")
    except (OSError, ValueError, AttributeError) as e:
        raise Blocked(f"cannot read a piece list from {path} ({type(e).__name__}: {e}). Next: fix the file or its path and run {again} again")
    if not isinstance(pieces, list) or not pieces:
        raise Blocked(f'the piece list must be {{"pieces": [...]}} with at least one piece. Next: fix the file and run {again} again')
    return pieces, hashlib.sha256(raw).hexdigest()


def check_piece_numbers(pieces, again="work-open"):
    """Blocked unless seq runs 1..M in order with no gap or repeat and every path exists."""
    for i, p in enumerate(pieces, 1):
        if not isinstance(p, dict) or type(p.get("seq")) is not int or not isinstance(p.get("path"), str):
            raise Blocked(f"piece {i} must be {{\"seq\": number, \"path\": text}}. Next: fix the piece list and run {again} again")
        if p["seq"] != i:
            raise Blocked(f"piece {i} has seq {p['seq']}: seq must run 1..{len(pieces)} in order, no gap or repeat. Next: renumber the piece list and run {again} again")
        if not os.path.exists(p["path"]):
            raise Blocked(f"piece {i} path does not exist: {p['path']}. Next: fix the path in the piece list and run {again} again")


def cmd_work_open(a):
    name = need(a.name, "--name")
    pieces, fingerprint = read_piece_list(need(a.pieces, "--pieces"))
    check_piece_numbers(pieces)
    window = whole_number(a.window, "--window", 1)
    root = need(a.root, "--root")
    if not os.path.isdir(root):
        raise Blocked(f"--root {root} is not an existing folder. Next: give the folder the piece files are measured from, then run work-open again")

    def not_opened(rows, _run, row):
        if any(r.get("kind") == "work" and r.get("name") == row["name"] for r in rows):
            raise Blocked(f"work {row['name']} is already opened. Next: check it with `work-status`, or open a new job under another name")
    append({"kind": "work", "name": name, "total": len(pieces), "pieces": pieces, "fingerprint": fingerprint,
            "window": window, "list_path": os.path.abspath(a.pieces), "root": os.path.abspath(root), "time": now()}, check=not_opened)
    print(name)


def piece_state(rows, work, seq):
    """One piece's state in plain words, from the runs that hold it: approved, in review, closed without approval or
    not started. An approval wins over everything; a run still open comes next."""
    runs = live_runs(rows, work, seq)
    if any(x.get("kind") == "approval" and x.get("run") in runs for x in rows):
        return "approved"
    if any(not run_is_closed(rows, run) for run in runs):
        return "in review"
    return "closed without approval" if runs else "not started"


def review_times(rows, work):
    """Seconds from each run's header row to its first review row, oldest review first, for every run of job `work`
    that has both (gap G34: the limit is worked out per job, from that job's own runs only)."""
    found = []
    for h in (r for r in rows if r.get("kind") == "header" and r.get("work") == work):
        start = parse_time(h.get("time"))
        done = [parse_time(r.get("time")) for r in rows
                if r.get("run") == h.get("run") and r.get("station") == "review"]
        done = [d for d in done if d is not None]
        if start is not None and done:
            found.append((min(done), (min(done) - start).total_seconds()))
    return [secs for _when, secs in sorted(found)]


GRANULARITY = 1  # seconds: RFC 6298 G. The run log times are whole seconds, so 1 second is the finest step they can show.


def stall_limit(rows, work):
    """(limit in seconds or None, how it was set). RFC 6298 (Computing TCP's Retransmission Timer), review times oldest
    first. 2.2 first time R: SRTT = R, RTTVAR = R/2. 2.3 each later R': RTTVAR = 3/4 RTTVAR + 1/4 |SRTT - R'| (using the
    old SRTT), then SRTT = 7/8 SRTT + 1/8 R'. 2.2: RTO = SRTT + max(G, 4 * RTTVAR), G = GRANULARITY. None: no limit yet.
    Only the runs of job `work` count."""
    times = review_times(rows, work)
    if not times:
        return None, "no stall limit yet: no review has been logged, so no piece is called stalled"
    return rfc6298(times, GRANULARITY), f"RFC 6298 from {len(times)} review time(s), oldest first (G = {GRANULARITY} second)"


def rfc6298(times, g):
    """RTO from measured times, oldest first (RFC 6298 2.2 and 2.3; G = the clock step of the times)."""
    srtt, rttvar = times[0], times[0] / 2
    for r in times[1:]:
        rttvar = 0.75 * rttvar + 0.25 * abs(srtt - r)
        srtt = 0.875 * srtt + 0.125 * r
    return srtt + max(g, 4 * rttvar)


MOVE_CLOCK = 0.001  # (mine) seconds: move-step times are read from time.monotonic and kept to the millisecond


def runner_gaps(rows):
    """Real runner Bash calls: seconds from the watcher's PreToolUse row to its PostToolUse (or failure) row, per helper,
    oldest first. Watcher times are whole seconds."""
    pre, gaps = {}, []
    for r in rows:
        if r.get("kind") != "watcher" or r.get("agent_type") != "jx-runner" or r.get("tool_name") != "Bash":
            continue
        t = parse_time(r.get("ts"))
        if r.get("event") == "PreToolUse" and t:
            pre[r.get("agent_id")] = t
        elif r.get("event") in ("PostToolUse", "PostToolUseFailure") and t and r.get("agent_id") in pre:
            gaps.append((t - pre.pop(r.get("agent_id"))).total_seconds())
    return gaps


def logged_move_times():
    """Move-step times copilot_check.py kept in its log (attempts[].move_seconds), in log order. The log sits beside
    the run log."""
    log = os.path.join(os.path.dirname(os.path.abspath(ledger_path())), "copilot-runs.jsonl")
    if not os.path.exists(log):
        return []
    with open(log, encoding="utf-8") as f:
        entries = parse_lines(f.read())
    return [float(a["move_seconds"]) for e in entries if e.get("kind") == "run" for a in e.get("attempts") or []
            if isinstance(a, dict) and isinstance(a.get("move_seconds"), (int, float))]


def cmd_waits(a):
    """Jackson, 2026-11-07: "Set it from data"; "RFC 6298, real data". Writes the two wait limits."""
    out = a.write or os.path.join(os.path.dirname(os.path.abspath(__file__)), "train_waits.json")
    seed = []
    if os.path.exists(out):
        with open(out, encoding="utf-8") as f:
            seed = list(json.load(f).get("measured_move_samples", []))
    seed += [float(x) for x in a.move_sample or []]
    moves, gaps = seed + logged_move_times(), runner_gaps(read_rows())
    if not gaps:
        raise Blocked("no real runner Bash call is in the run log yet, so the move wait cannot be set from data")
    if not moves:
        raise Blocked("no move-step time is known yet (give --move-sample, or run Copilot once), so the runner wait cannot be set")
    limits = {"runner_wait_seconds": max(1, rfc6298(moves, MOVE_CLOCK)), "move_wait_seconds": max(1, rfc6298(gaps, GRANULARITY)),
              "runner_samples": gaps, "move_samples": moves, "measured_move_samples": seed,
              "source": ("RFC 6298 (rfc6298.txt 2.2, 2.3; 2.4: under 1 s is rounded up to 1 s). runner wait from the move-step "
                         "times; move wait from the real runner before-to-after gaps in the run log (Jackson, 2026-11-07: "
                         "\"RFC 6298, real data\")"), "time": now()}
    for k in ("runner_wait_seconds", "move_wait_seconds"):
        if not limits[k] < 600:  # the hook cutoff (hooks.md:414); the watcher refuses such a file anyway
            raise Blocked(f"{k} came out at {limits[k]} s, not below the 600-second hook cutoff; bring this to Jackson")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(limits, f, indent=1)
    print(f"runner wait {limits['runner_wait_seconds']:g} s, move wait {limits['move_wait_seconds']:g} s -> {out}")


def waiting_for_jackson(rows, run):
    """True when the run's latest row says it was sent to Jackson (its next field): it waits for him, it is not stuck."""
    last = [r for r in rows if r.get("run") == run][-1:]
    return bool(last) and "sent to jackson" in str(last[0].get("next", "")).lower()


def piece_runs(rows, work, seq):
    """The run ids that hold piece `seq` of job `work` under its current list, in the order their header rows were written."""
    return live_runs(rows, work, seq)


def closed_while_stalled(rows, run, limit):
    """True when `run` was closed after sitting quiet longer than `limit` seconds, whatever its close text says (gap G33).
    The quiet time runs from its last row before the close; a run whose last row was sent to Jackson is waiting, not stalled."""
    mine = [r for r in rows if r.get("run") == run]
    close = next((r for r in mine if r.get("kind") == "close"), None)
    before = [r for r in mine[:mine.index(close)] if parse_time(r.get("time"))] if close else []
    if limit is None or not before or not parse_time(close.get("time")):
        return False
    if "sent to jackson" in str(before[-1].get("next", "")).lower():
        return False
    return (parse_time(close["time"]) - parse_time(before[-1]["time"])).total_seconds() > limit


def piece_stalls(rows, work, seq, limit):
    """How many earlier runs of this piece were stalls when closed (gap G33): a close text starting 'stall:', or a run
    closed after it sat quiet longer than its limit (the limit doubles for each stall already counted, RFC 6298 5.5)."""
    count = 0
    for run in piece_runs(rows, work, seq):
        closes = [r for r in rows if r.get("run") == run and r.get("kind") == "close"]
        if closes and (str(closes[0].get("reason", "")).startswith("stall:")
                       or closed_while_stalled(rows, run, None if limit is None else limit * 2 ** count)):
            count += 1
    return count


def stall_note(rows, work, seq, limit, at):
    """'stalled: rerun once ...', 'stalled again: send to Jackson', or None when the piece has no open run quiet too long.
    The piece's limit is the RTO doubled once for each earlier stall of the piece (RFC 6298 5.5: "RTO <- RTO * 2")."""
    runs = piece_runs(rows, work, seq)
    open_runs = [run for run in runs if not run_is_closed(rows, run) and not waiting_for_jackson(rows, run)]
    if limit is None or not open_runs:
        return None
    newest = max(parse_time(r.get("time")) for r in rows if r.get("run") in open_runs and parse_time(r.get("time")))
    stalls = piece_stalls(rows, work, seq, limit)
    if (at - newest).total_seconds() <= limit * 2 ** stalls:
        return None
    if stalls:
        return "stalled again: send to Jackson"
    return (f"stalled: rerun once. Close it with `close --run {open_runs[0]} --reason \"stall: ...\"`, "
            f"then run `new-run --work {work} --seq {seq} --project <project>`")


def stored_root(opened):
    """The folder fixed at work-open (Jackson, 2026-11-06: "Train sets it once"), or Blocked for a work opened before that."""
    root = opened.get("root")
    if not isinstance(root, str) or not root:
        raise Blocked(f"work {opened.get('name')} has no stored folder (it was opened before the folder was fixed at work-open). Next: open the job again with `work-open --root`")
    return root


def mark_changed_pieces(rows, opened, states):
    """Recheck each approved piece's file now (piece_problem, reused). One that changed shows as changed, with its way back.
    The folder is the one stored in the work row at work-open."""
    root = stored_root(opened)
    for p in opened["pieces"]:
        if states[p["seq"]] == "approved" and piece_problem(rows, opened, p, root)[0]:
            states[p["seq"]] = "changed since approval, not approved. " + way_back(opened["name"], p["seq"])


def cmd_work_status(a):
    """Read-only. TCP acknowledges 'all octets up to but not including X' (RFC 9293 3.4); here the same: everything
    before the first unapproved piece is approved. Writes nothing."""
    name = need(a.name, "--name")
    rows = read_rows()
    opened = current_work(rows, name)
    if not opened:
        raise Blocked(f"work {name} has not been opened. Next: open it with `work-open` first")
    stored_root(opened)
    seqs = [p["seq"] for p in opened["pieces"]]
    states = {s: piece_state(rows, name, s) for s in seqs}
    limit, how = stall_limit(rows, name)
    at = datetime.datetime.now(datetime.timezone.utc)
    for s in seqs:
        states[s] = (stall_note(rows, name, s, limit, at) if states[s] == "in review" else None) or states[s]
    mark_changed_pieces(rows, opened, states)
    gap = next((s for s in seqs if states[s] != "approved"), None)
    may = [s for s in seqs if states[s] != "approved" and window_gap(rows, name, s) is None]
    out = [f"work: {name}", f"total pieces: {len(seqs)}", f"window: {opened['window']}",
           f"everything before piece {gap} is approved" if gap else "every piece is approved"]
    out.append(f"stall limit: {limit:g} seconds, follows RFC 6298: {how}" if limit is not None else how)
    out += [f"piece {s}: {states[s]}" for s in seqs]
    out.append("pieces that may start now: " + (", ".join(str(s) for s in may) or "none"))
    print("\n".join(out))


def bat_train():
    """bat_train.py loaded as a module, so its fingerprint method is reused, not copied."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bat_train.py")
    spec = importlib.util.spec_from_file_location("bat_train", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def approved_run(rows, work, seq):
    """(run, fingerprint) of the newest approval row on a run that holds piece `seq` of `work`, or None."""
    runs = set(live_runs(rows, work, seq))
    found = [(r["run"], r.get("fingerprint")) for r in rows if r.get("kind") == "approval" and r.get("run") in runs]
    return found[-1] if found else None


def way_back(work, seq):
    """The way back for one piece: a new run on it, stations 2 to 10 (the newest approval counts)."""
    return f"Redo: `new-run --work {work} --seq {seq}`, then stations 2 to 10 on that run"


def piece_problem(rows, opened, piece, root):
    """(why piece fails or None, its (run, fingerprint) or None). Fingerprint of its file now, by bat_train.py."""
    seq = piece["seq"]
    back = way_back(opened["name"], seq)
    got = approved_run(rows, opened["name"], seq)
    if got is None:
        return f"piece {seq}: no run with an approval row. {back}", None
    bt = bat_train()
    try:
        now_fp = bt.fingerprint(root, [piece["path"]])
    except bt.Blocked as e:
        return f"piece {seq}: its file cannot be fingerprinted ({e}). {back}", None
    if str(got[1]).lower() != now_fp:
        return f"piece {seq}: its file changed after the approval. {back}", None
    return None, got


def amend_way_back(name):
    """The way back when the piece list changed (gap G37): `work-amend`, which needs his exact words."""
    return f"The way back is `work-amend --name {name} --pieces <new list file> --words \"<Jackson's exact message>\"`, and only Jackson's words allow it, so it is sent to him"


def list_problem(opened):
    """Why the piece list file no longer matches the work row, or None."""
    path = opened.get("list_path")
    try:
        now_fp = hashlib.sha256(open(path, "rb").read()).hexdigest()
    except (OSError, TypeError) as e:
        return f"the piece list file cannot be read ({type(e).__name__}: {e}). {amend_way_back(opened.get('name'))}"
    return None if now_fp == opened.get("fingerprint") else f"the piece list changed since the work was opened. {amend_way_back(opened.get('name'))}"


def refuse_work_complete(name, problems, list_bad, failed):
    """Write the BLOCKED work row, then refuse with every failing piece named."""
    why = "; ".join(problems)
    nxt = "sent to Jackson" if list_bad else "re-review the named pieces"
    append({"kind": "work", "name": name, "status": "BLOCKED", "reason": why, "next": nxt, "failed_pieces": failed, "time": now()})
    raise Blocked(f"work {name} cannot be completed: {why}. Next: {nxt}")


def cmd_work_complete(a):
    name = need(a.name, "--name")
    if a.root is not None:
        raise Blocked("work-complete takes no --root: the folder is fixed at work-open. Next: run work-complete again without --root")
    rows = read_rows()
    opened = current_work(rows, name)
    if opened is None:
        raise Blocked(f"work {name} has not been opened. Next: open it with `work-open` first")
    if any(r.get("kind") == "work-done" and r.get("name") == name for r in rows):
        raise Blocked(f"work {name} is already done. Next: nothing; a second work-complete is refused")
    root = stored_root(opened)
    results = [piece_problem(rows, opened, p, root) for p in opened["pieces"]]
    bad_list = list_problem(opened)
    problems = ([bad_list] if bad_list else []) + [why for why, _ in results if why]
    if problems:
        failed = [p["seq"] for p, (why, _) in zip(opened["pieces"], results) if why]
        refuse_work_complete(name, problems, bad_list is not None, failed)

    def not_done(rows, _run, row):
        if any(r.get("kind") == "work-done" and r.get("name") == row["name"] for r in rows):
            raise Blocked(f"work {row['name']} is already done. Next: nothing; a second work-complete is refused")
    done = [{"seq": p["seq"], "run": got[0], "fingerprint": got[1]} for p, (_, got) in zip(opened["pieces"], results)]
    append({"kind": "work-done", "name": name, "pieces": done, "time": now()}, check=not_done)
    print(f"work {name} done")


AMEND_ASK = ("Next: bring this to Jackson; he changes the piece list with his exact words (--words); "
             "a piece sent to him is resumed with `resume --work W --seq N --answer {try-again,review-again,change-request} --words \"his exact message\"`")


def amend_since(rows, name):
    """The newest time on any row of job `name`: its work rows, its done row, and every row of its runs (gap G37)."""
    runs = {r.get("run") for r in rows if r.get("kind") == "header" and r.get("work") == name}
    times = [parse_time(r.get("time")) for r in rows
             if (r.get("name") == name and r.get("kind") in ("work", "work-done")) or r.get("run") in runs]
    return max((d for d in times if d is not None), default=None)


def kept_approvals(rows, old, pieces, root):
    """{new piece number: approved run} for each new piece whose path is in the old list with an approval and whose file
    still has the fingerprint the approval holds (gap G37). Every other piece must be reviewed again."""
    bt, old_seq, kept = bat_train(), {p["path"]: p["seq"] for p in old["pieces"]}, {}
    for p in pieces:
        got = approved_run(rows, old["name"], old_seq.pop(p["path"])) if p["path"] in old_seq else None
        try:
            same = got is not None and str(got[1]).lower() == bt.fingerprint(root, [p["path"]])
        except bt.Blocked:
            same = False
        if same:
            kept[str(p["seq"])] = got[0]
    return kept


def amend_gap(rows, row, words, harvest):
    """Runs under the ledger lock: refuses unless job `row['name']` is open and not done and `words` are one whole message
    Jackson sent after the job's latest row; otherwise fills in the folder, window and kept approvals. Writes nothing."""
    name, old = row["name"], current_work(rows, row["name"])
    if old is None:
        raise Blocked(f"work {name} has not been opened. Next: open it with `work-open` first")
    if any(r.get("kind") == "work-done" and r.get("name") == name for r in rows):
        raise Blocked(f"work {name} is already done. Next: nothing; a finished job is not amended")
    root = stored_root(old)
    gap = his_message_gap(harvest, words, amend_since(rows, name), "the job's latest row", "ask Jackson")
    if gap:
        raise Blocked(f"{gap}. {AMEND_ASK}")
    row.update(window=old["window"], root=root, kept=kept_approvals(rows, old, row["pieces"], root))


def cmd_work_amend(a):
    name, words = need(a.name, "--name"), need(a.words, "--words")
    pieces, fingerprint = read_piece_list(need(a.pieces, "--pieces"), "work-amend")
    check_piece_numbers(pieces, "work-amend")
    since, harvest = amend_since(read_rows(), name), None
    if since:  # the slow harvest runs before the lock, as in `close`
        try:
            harvest = (harvest_messages(since.isoformat(timespec="seconds")), None)
        except Blocked as e:
            harvest = (None, e)
    row = {"kind": "work", "name": name, "total": len(pieces), "pieces": pieces, "fingerprint": fingerprint,
           "list_path": os.path.abspath(a.pieces), "amend": True, "time": now()}
    append(row, check=lambda rows, _run, new: amend_gap(rows, new, words, harvest))
    print(f"work {name} amended: {len(row['kept'])} approval(s) kept")


def add_work_parsers(sub):
    s = sub.add_parser("work-open")
    s.add_argument("--name")
    s.add_argument("--pieces")
    s.add_argument("--window")
    s.add_argument("--root")
    s = sub.add_parser("work-amend")
    s.add_argument("--name")
    s.add_argument("--pieces")
    s.add_argument("--words")
    s = sub.add_parser("work-status")
    s.add_argument("--name")
    s = sub.add_parser("work-complete")
    s.add_argument("--name")
    s.add_argument("--root")


def build_parser():
    p = Parser(prog="train_ledger.py", description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", parser_class=Parser)
    s = sub.add_parser("new-run")
    s.add_argument("--project")
    s.add_argument("--work")
    s.add_argument("--seq")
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
    s.add_argument("--words")
    s = sub.add_parser("resume")
    s.add_argument("--run")
    s.add_argument("--work")
    s.add_argument("--seq")
    s.add_argument("--answer")
    s.add_argument("--words")
    s.add_argument("--plan")
    s = sub.add_parser("copy-back")
    s.add_argument("--run")
    s.add_argument("--from", dest="copyfile")
    s.add_argument("--to")
    s = sub.add_parser("trace")
    s.add_argument("--run")
    s = sub.add_parser("waits")
    s.add_argument("--write")
    s.add_argument("--move-sample", action="append")
    add_work_parsers(sub)
    return p


COMMANDS = {"new-run": cmd_new_run, "record": cmd_record, "approve": cmd_approve, "close": cmd_close, "copy-back": cmd_copy_back, "trace": cmd_trace, "waits": cmd_waits,
            "work-open": cmd_work_open, "work-status": cmd_work_status,
            "work-complete": cmd_work_complete, "work-amend": cmd_work_amend, "resume": cmd_resume}


def main():
    try:
        a = build_parser().parse_args(sys.argv[1:])
        if a.cmd not in COMMANDS:
            raise Blocked("give a command: new-run, record, approve, close, copy-back, trace, waits, work-open, work-status, work-complete, work-amend or resume")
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
