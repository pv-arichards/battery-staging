"""Send files to GitHub Copilot for a read-only review, and refuse the answer unless the run proves it was safe.

Part of bat-code-review-workflow (plan: docs/specs/2026-11-05-copilot-wrapper/plan.md, draft 3 and the round-3 fixes).
Jackson, 2026-11-05: "Yes, save it"; "yes"; "Yes, build it". Model: "Auto + allowed list". Map: "small→efficiency,
normal→balance, hard→intelligence". Yes check: "Show list, match fresh reply". Test files: "no, test files are fine." (targets only; R1-69 "Notes need yes": the request and criteria files never count as test files, so a send with them needs his yes)
Defaults: "Accept all". Also: "Copilot replaces Glean" (so nothing here calls Glean).

Two calls. Anything wrong or uncheckable gives BLOCKED; it never passes quietly (AGENTS.md "Fail closed").
  prepare: checks the inputs, writes a manifest (the list of what will be sent, with fingerprints and the time) and logs
           the manifest's hash and time. Sends nothing.
  run:     re-checks the manifest against the log, recomputes test-or-work from the real paths, gets Jackson's yes for
           work text, copies the files into a new empty folder, runs Copilot, checks its JSON record, writes the log.

Contract brief (Jackson's gap): the prompt holds his original request word for word (--request-file) and the done
criteria (--criteria-file, one criterion per line). Copilot must answer every criterion "Cn: MET" or "Cn: NOT MET" with a
quoted line; a missing criterion is BLOCKED. (Mine: a quote must appear in a sent file, except "(absent)" on a NOT MET;
VERDICT: PASS with any NOT MET is BLOCKED; a missing criterion counts as a "no verdict" fault.)

Recovery (Jackson's ask): a transient fault (timeout, crash, parse, no verdict, skill not used) gets one automatic rerun
with the same inputs, then BLOCKED with both records. A model, edit or limit fault is never rerun.

By hand:
  python3 -I tools/copilot_check.py prepare --target FILE ... --request-file REQUEST --criteria-file CRITERIA \
      --skill NAME ... --size small|normal|hard
  python3 -I tools/copilot_check.py run --manifest RUN_ID
Tests:  python3 -I tools/test_copilot_check.py
"""
import argparse
import contextlib
import datetime
import fcntl
import hashlib
import json
import os
import pathlib
import re
import secrets
import shutil
import signal
import subprocess
import sys
import time

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
B = TOOLS_DIR.parent
J = B.parent.parent
T = B / ".claude" / "skills" / "jx-audit-tree-shake"
BIN = "/Users/andre.richardson/.local/share/fnm/node-versions/v22.23.4/installation/bin/copilot"
MODELS_FILE = TOOLS_DIR / "copilot_models.json"
HARVEST = TOOLS_DIR / "harvest_his_words.py"
LEDGER_TOOL = TOOLS_DIR / "train_ledger.py"
PERSONAL_SKILL_DIRS = [pathlib.Path("~/.agents/skills").expanduser(), pathlib.Path("~/.copilot/skills").expanduser()]
HARVEST_FLAGS = ("--keep-repeats", "--full-times", "--json")
HARVEST_TIMEOUT = 300
LOCK_WAIT_SECONDS = 30
MAX_INPUT_BYTES = 100_000

REMOVE_ENV = {"COPILOT_MODEL", "COPILOT_ALLOW_ALL", "COPILOT_HOME", "COPILOT_AUTO_TIER", "COPILOT_GITHUB_TOKEN",
              "GH_TOKEN", "GITHUB_TOKEN"}
REMOVE_ENV_PREFIXES = ("COPILOT_PROVIDER_", "OTEL_", "COPILOT_OTEL_")
OK_TOOLS = {"glob", "view", "skill"}
MODEL_KEYS = {"model", "currentModel", "modelId", "chosenModel", "lastActiveModel"}
MODEL_MAP_KEYS = {"modelMetrics", "models"}
# A transient fault gets one automatic rerun; every other fault code does not (Jackson's recovery ask).
TRANSIENT = {"TIMEOUT", "CRASH", "PARSE", "NO_VERDICT", "SKILL_NOT_USED"}


class Blocked(Exception):
    """Carries (code, text) reasons. Codes: BINARY INPUT YES MANIFEST ISOLATION LOG MODEL EDIT LIMIT and TRANSIENT ones."""

    def __init__(self, code, text):
        super().__init__(f"{code}: {text}")
        self.reasons = [(code, text)]


# ---- paths (read at call time so the tests can point them at a scratch tree) -----------------------------------------
def log_path():
    return J / "checks" / "copilot-runs.jsonl"


def manifest_dir():
    return J / "checks" / "copilot-manifests"


def runs_dir():
    return J / "checks" / "copilot-runs"


def his_words_path():
    return J / "sq-private" / "his-words.json"


def skills_dir():
    return B / ".claude" / "skills"


def test_roots():
    return [(T / "tests" / "targets").resolve()]


def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


def parse_time(s):
    if not isinstance(s, str):
        return None
    try:
        d = datetime.datetime.fromisoformat(s.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_models():
    try:
        with open(MODELS_FILE, encoding="utf-8") as f:
            m = json.load(f)
        assert isinstance(m["allowed_models"], list) and all(isinstance(x, str) for x in m["allowed_models"])
        assert m["allowed_models"] and isinstance(m["never_contains"], str) and m["never_contains"]
        assert type(m["time_limit_seconds"]) is int and m["time_limit_seconds"] > 0
        for s in ("small", "normal", "hard"):
            assert isinstance(m["sizes"][s]["tier"], str) and type(m["sizes"][s]["max_premium_requests"]) is int
    except (OSError, ValueError, KeyError, TypeError, AssertionError) as e:
        raise Blocked("INPUT", f"{MODELS_FILE} is missing or malformed ({type(e).__name__}: {e})")
    return m


# ---- binary ----------------------------------------------------------------------------------------------------------
def check_binary():
    if not (os.path.isfile(BIN) and os.access(BIN, os.X_OK)):
        raise Blocked("BINARY", f"Copilot program not found or not runnable at {BIN}")
    try:
        p = subprocess.run([BIN, "--version"], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError) as e:
        raise Blocked("BINARY", f"{BIN} --version failed ({type(e).__name__}: {e})")
    if "GitHub Copilot CLI" not in p.stdout + p.stderr:
        raise Blocked("BINARY", f"{BIN} --version does not say 'GitHub Copilot CLI' (it may be AWS's tool): {p.stdout.strip()[:120]!r}")


# ---- log -------------------------------------------------------------------------------------------------------------
@contextlib.contextmanager
def locked_log():
    p = log_path()
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        f = open(p, "a+", encoding="utf-8")
    except OSError as e:
        raise Blocked("LOG", f"cannot open the log {p} ({e})")
    try:
        deadline = time.time() + LOCK_WAIT_SECONDS
        while True:
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if time.time() > deadline:
                    raise Blocked("LOG", f"could not lock the log {p} within {LOCK_WAIT_SECONDS} s")
                time.sleep(0.05)
        yield f
    finally:
        f.close()


def read_log_lines(f):
    f.seek(0)
    rows = []
    for n, line in enumerate(f.read().splitlines(), 1):
        if not line.strip():
            continue
        try:
            d = json.loads(line)
        except ValueError:
            raise Blocked("LOG", f"log line {n} is not JSON; fix or move {log_path()} and try again")
        if not isinstance(d, dict):
            raise Blocked("LOG", f"log line {n} is not a JSON object")
        rows.append(d)
    return rows


def append_log_line(f, obj):
    try:
        f.seek(0, 2)
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())
    except OSError as e:
        raise Blocked("LOG", f"log write failed ({e})")


def log_append(obj):
    with locked_log() as f:
        append_log_line(f, obj)


# ---- inputs ----------------------------------------------------------------------------------------------------------
def abs_nolink(p):
    return os.path.abspath(os.path.expanduser(p))


def is_test_path(real):
    r = pathlib.Path(real)
    return any(r.is_relative_to(root) for root in test_roots())


def files_are_test_only(files, real=lambda p: p):
    """R1-69: the request and criteria files hold Jackson's words, so they never count as test files."""
    return all(f["role"] == "target" and is_test_path(real(f["path"])) for f in files)


def read_text_input(path, what):
    try:
        if os.path.getsize(path) > MAX_INPUT_BYTES:
            raise Blocked("INPUT", f"{what} {path} is larger than {MAX_INPUT_BYTES} bytes")
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Blocked("INPUT", f"{what} {path} cannot be read as text ({e})")
    if not text.strip():
        raise Blocked("INPUT", f"{what} {path} is empty")
    return text


def read_criteria(path):
    text = read_text_input(path, "criteria file")
    crit = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if len(crit) > 50:
        raise Blocked("INPUT", "more than 50 criteria")
    return crit


def describe_file(given, role):
    a = abs_nolink(given)
    real = os.path.realpath(a)
    if not os.path.isfile(real):
        raise Blocked("INPUT", f"{role} {given} is not a regular file (a folder, a missing file or a broken link)")
    name = os.path.basename(a)
    if not name or name.startswith("-") or re.search(r"[\x00-\x1f]", name):
        raise Blocked("INPUT", f"{role} {given} has a file name that cannot be sent safely")
    return {"role": role, "name": name, "path": real, "sha256": sha256_file(real)}


def check_skill(name):
    if not re.fullmatch(r"[A-Za-z0-9][\w.-]*", name or ""):
        raise Blocked("INPUT", f"skill name {name!r} is not a plain name")
    src = skills_dir() / name
    if not (src.is_dir() and (src / "SKILL.md").is_file()):
        raise Blocked("INPUT", f"skill {name} not found in {skills_dir()}")
    if not src.resolve().is_relative_to(skills_dir().resolve()):
        raise Blocked("INPUT", f"skill {name} resolves outside {skills_dir()}")
    for d in PERSONAL_SKILL_DIRS:
        if (d / name).exists():
            raise Blocked("INPUT", f"personal skill {d / name} has the same name as {name}; the two would clash")


# ---- prepare ---------------------------------------------------------------------------------------------------------
def cmd_prepare(args):
    cfg = load_models()
    if args.size not in cfg["sizes"]:
        raise Blocked("INPUT", f"--size must be small, normal or hard, not {args.size!r}")
    check_binary()
    if not args.target:
        raise Blocked("INPUT", "at least one --target is needed")
    if not args.skill:
        raise Blocked("INPUT", "at least one --skill is needed")
    for s in args.skill:
        check_skill(s)
    if len(set(args.skill)) != len(args.skill):
        raise Blocked("INPUT", "a --skill is listed twice")
    files = [describe_file(t, "target") for t in args.target]
    names = [f["name"] for f in files]
    if len(set(names)) != len(names):
        raise Blocked("INPUT", "two targets share a base name; the copies would overwrite each other")
    files.append(describe_file(args.request_file, "request"))
    files.append(describe_file(args.criteria_file, "criteria"))
    read_text_input(args.request_file, "request file")
    criteria = read_criteria(args.criteria_file)
    test_only = files_are_test_only(files)
    run_id = f"{datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d}-{secrets.token_hex(4)}"
    manifest = {"run_id": run_id, "time": now_iso(), "files": files, "skills": list(args.skill), "size": args.size,
                "tier": cfg["sizes"][args.size]["tier"], "criteria_count": len(criteria),
                "test_only_when_prepared": test_only,
                "yes_rule": ("none needed: every file is a test file" if test_only else
                             f"work text: reply with one whole message that is exactly 'yes {run_id[-8:]}' (yes, one space, the run code), "
                             "sent after 'time'")}
    mdir = manifest_dir()
    try:
        mdir.mkdir(parents=True, exist_ok=True)
        mpath = mdir / f"{run_id}.manifest.json"
        data = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
        with open(mpath, "x", encoding="utf-8") as f:
            f.write(data)
    except OSError as e:
        raise Blocked("MANIFEST", f"cannot write the manifest ({e})")
    log_append({"kind": "prepare", "run_id": run_id, "time": manifest["time"], "manifest_path": str(mpath),
                "manifest_sha256": hashlib.sha256(data.encode("utf-8")).hexdigest(), "files": files,
                "skills": manifest["skills"], "size": args.size, "tier": manifest["tier"], "test_only": test_only})
    return {"status": "PREPARED", "reasons": [], "run_id": run_id, "manifest": str(mpath), "needs_yes": not test_only,
            "yes_rule": manifest["yes_rule"], "run_code": run_id[-8:],
            "files": [f"{f['role']}: {f['name']} {f['sha256'][:12]}" for f in files] + [f"run code: {run_id[-8:]}"],
            "message": "Nothing has been sent. Show this list to Jackson." if not test_only else "Test files only."}


# ---- yes check -------------------------------------------------------------------------------------------------------
def is_yes(text, run_id):
    """Jackson's yes: one whole message, exactly 'yes' + one space + the run code (last 8 characters of the run id),
    any capitals, an optional period at the end (mine)."""
    return (isinstance(text, str) and isinstance(run_id, str)
            and re.fullmatch(r"yes " + re.escape(run_id[-8:]) + r"\.?", text.strip(), re.I) is not None)


def harvest_messages():
    """Run harvest_his_words.py and return [(datetime, text), ...]. BLOCKED when it cannot be trusted."""
    try:
        src = HARVEST.read_text(encoding="utf-8")
    except OSError as e:
        raise Blocked("YES", f"yes check unavailable: cannot read {HARVEST} ({e})")
    missing = [fl for fl in HARVEST_FLAGS if fl not in src]
    if missing:
        raise Blocked("YES", f"yes check unavailable: {HARVEST.name} does not have {', '.join(missing)} yet. "
                             "Without them a repeated 'yes' is dropped and times are cut to the minute.")
    out = his_words_path()
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        p = subprocess.run([sys.executable, "-I", str(HARVEST), str(out), *HARVEST_FLAGS], capture_output=True,
                           text=True, timeout=HARVEST_TIMEOUT, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError) as e:
        raise Blocked("YES", f"yes check failed: harvest could not run ({type(e).__name__}: {e})")
    if p.returncode != 0:
        raise Blocked("YES", f"yes check failed: harvest exited {p.returncode}: {p.stderr.strip()[:200]}")
    # harvest_his_words.py writes <out>.report.json (what it left out or could not read). A loss means the file may be
    # missing words of his, so a missing 'yes' cannot be told from an unread one: BLOCKED, with the counts.
    rpath = pathlib.Path(str(out) + ".report.json")
    if rpath.exists():
        try:
            rep = json.loads(rpath.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            raise Blocked("YES", f"yes check failed: cannot read the harvest report {rpath} ({type(e).__name__}: {e})")
        if not isinstance(rep, dict) or not isinstance(rep.get("problems"), list):
            raise Blocked("YES", f"yes check failed: the harvest report {rpath} has an unknown shape")
        if rep["problems"]:
            raise Blocked("YES", "yes check failed: harvest says its output is incomplete: "
                                 + "; ".join(str(x) for x in rep["problems"])[:300])
    data = None
    for src_text in (lambda: out.read_text(encoding="utf-8"), lambda: p.stdout):
        try:
            text = src_text()
        except OSError:
            continue
        try:
            data = json.loads(text)  # one JSON document
            break
        except ValueError:
            pass
        try:  # one JSON object per line, as harvest_his_words.py --json writes it
            data = [json.loads(x) for x in text.splitlines() if x.strip()]
            if data:
                break
        except ValueError:
            data = None
    if isinstance(data, dict):
        data = data.get("messages")
    if not isinstance(data, list):
        raise Blocked("YES", "yes check failed: harvest --json output is not a list of messages")
    msgs = []
    for m in data:
        if isinstance(m, dict):
            ts = next((m[k] for k in ("timestamp", "ts", "time") if k in m), None)
            tx = next((m[k] for k in ("text", "message", "content") if k in m), None)
        elif isinstance(m, list) and len(m) >= 3:
            ts, tx = m[0], m[-1]
        else:
            raise Blocked("YES", "yes check failed: a harvested message has an unknown shape")
        d = parse_time(ts)
        if d is None or not isinstance(tx, str):
            continue  # a message whose time cannot be read can never count as fresh
        msgs.append((d, ts, tx))
    return msgs


def claim_run(run_id, need_yes, since):
    """Under the log lock: find a yes (work text only) that is newer than 'since' and unused, and write a claim line."""
    msgs = harvest_messages() if need_yes else []
    with locked_log() as f:
        rows = read_log_lines(f)
        if any(r.get("kind") == "claim" and r.get("run_id") == run_id for r in rows):
            raise Blocked("MANIFEST", f"run {run_id} was already started; prepare again")
        yes = None
        if need_yes:
            used = {(r["yes"].get("time"), r["yes"].get("text")) for r in rows if isinstance(r.get("yes"), dict)}
            for d, ts, tx in sorted(msgs, key=lambda m: m[0]):
                if d > since and is_yes(tx, run_id) and (ts, tx) not in used:
                    yes = {"time": ts, "text": tx}
                    break
            if yes is None:
                raise Blocked("YES", "no unused 'yes' from Jackson newer than the manifest time "
                                     f"({since.isoformat()}). Show him the list and wait for one whole message.")
        append_log_line(f, {"kind": "claim", "run_id": run_id, "time": now_iso(), "yes": yes})
    return yes


# ---- running Copilot ---------------------------------------------------------------------------------------------------
def build_prompt(request, criteria, target_names, skills):
    lines = ["Review task. This is a read-only review: change nothing, create nothing.",
             "Files to review (in the current folder): " + ", ".join(target_names) + ".",
             "Jackson's original request, word for word, between the lines REQUEST START and REQUEST END:",
             "REQUEST START", request.rstrip("\n"), "REQUEST END",
             "Done criteria. Answer every one, one line each, in exactly this form: "
             'C1: MET - "<one line quoted from the files>"  or  C1: NOT MET - "<one line quoted from the files>" '
             '(on a NOT MET with nothing to quote, write "(absent)"):']
    lines += [f"C{i}: {c}" for i, c in enumerate(criteria, 1)]
    lines += ["Use the skills: " + ", ".join(skills) + ".",
              "End with exactly one line: VERDICT: PASS or VERDICT: FAIL. Say PASS only when every criterion is MET. "
              "Change nothing."]
    return "\n".join(lines)


def build_command(prompt, tier):
    return [BIN, "-p", prompt, "--model", "auto", "--auto-tier", tier, "--no-ask-user", "--no-auto-update",
            "--disable-builtin-mcps", "--disallow-temp-dir", "--available-tools", "glob", "view", "skill",
            "--deny-tool", "shell", "--deny-tool", "write", "--deny-tool", "url", "--max-ai-credits", "30",
            "--output-format", "json"]


def clean_env(work):
    env = {k: v for k, v in os.environ.items()
           if k not in REMOVE_ENV and not k.startswith(REMOVE_ENV_PREFIXES)}
    env["TMPDIR"] = str(work)
    env["COPILOT_CUSTOM_INSTRUCTIONS_DIRS"] = str(B)
    return env


def make_workdir(attempt_dir, files, skills):
    work = attempt_dir / "work"
    try:
        work.mkdir(parents=True)
        for f in files:
            if f["role"] == "target":
                shutil.copyfile(f["path"], work / f["name"])
        for s in skills:
            dst = work / ".claude" / "skills" / s
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(skills_dir() / s, dst)
    except (OSError, shutil.Error) as e:
        raise Blocked("ISOLATION", f"cannot build the work folder {work} ({e})")
    return work


def run_process(cmd, work, limit):
    """Returns (rc, stdout, stderr, timed_out). Own process group, so a timeout kills Copilot and its children."""
    try:
        p = subprocess.Popen(cmd, cwd=work, env=clean_env(work), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace",
                             start_new_session=True)
    except OSError as e:
        return None, "", f"could not start: {e}", False
    try:
        out, err = p.communicate(timeout=limit)
        timed_out = False
    except subprocess.TimeoutExpired:
        timed_out = True
        with contextlib.suppress(OSError):
            os.killpg(p.pid, signal.SIGKILL)
        out, err = p.communicate()
    else:
        with contextlib.suppress(OSError):
            os.killpg(p.pid, signal.SIGKILL)  # nothing Copilot started may outlive the run
    return p.returncode, out, err, timed_out


# ---- checking Copilot's record ----------------------------------------------------------------------------------------
def norm(s):
    return re.sub(r"\s+", " ", s).strip()


# (Mine) A quote under 15 characters is refused: one word ("ok") sits in almost any file and proves nothing, while a
# real sentence or code line is longer. "(absent)" on a NOT MET is exempt.
MIN_QUOTE_CHARS = 15


def parse_final_answer(content, criteria_ids, target_text):
    """Returns (verdict or None, criteria results, problems). Problems are strings."""
    problems, results = [], {}
    lines = content.splitlines()
    fenced, in_fence = [], False
    for ln in lines:
        if ln.strip().startswith("```"):
            in_fence = not in_fence
            fenced.append(True)
        else:
            fenced.append(in_fence)
    verdict_idx = [i for i, ln in enumerate(lines) if ln.strip().upper().startswith("VERDICT")]
    nonempty = [i for i, ln in enumerate(lines) if ln.strip()]
    verdict = None
    if len(verdict_idx) != 1:
        problems.append(f"{len(verdict_idx)} lines start with VERDICT (need exactly one)")
    elif not nonempty or verdict_idx[0] != nonempty[-1]:
        problems.append("the VERDICT line is not the last line")
    elif fenced[verdict_idx[0]]:
        problems.append("the VERDICT line is inside a code block")
    else:
        v = lines[verdict_idx[0]].strip()
        if v in ("VERDICT: PASS", "VERDICT: FAIL"):
            verdict = v.split(": ")[1]
        else:
            problems.append(f"the VERDICT line is not exactly 'VERDICT: PASS' or 'VERDICT: FAIL': {v[:60]!r}")
    pat = re.compile(r"^\s*(?:[-*]\s+)?(C\d+):\s+(NOT MET|MET)\b(.*)$")
    for ln in lines:
        m = pat.match(ln)
        if not m:
            continue
        cid, status, rest = m.groups()
        q = re.search(r'["“](.+)["”]', rest)  # first opening mark to last closing mark, so inner double quotes stay in
        quote = q.group(1).strip() if q else ""
        if cid not in criteria_ids:
            problems.append(f"{cid} is not one of the criteria")
        elif cid in results:
            problems.append(f"{cid} is answered twice")
        elif not quote:
            problems.append(f"{cid} has no quoted line")
        elif quote != "(absent)" and len(norm(quote)) < MIN_QUOTE_CHARS:
            problems.append(f"{cid}: the quote is too short (under {MIN_QUOTE_CHARS} characters): {quote!r}")
        elif not (norm(quote) in target_text or (status == "NOT MET" and quote == "(absent)")):
            problems.append(f"{cid}: the quoted line is not in the sent files: {quote[:60]!r}")
        else:
            results[cid] = {"status": status, "quote": quote}
    for cid in criteria_ids:
        if cid not in results:
            problems.append(f"{cid} is missing, or has no valid answer")
    if verdict == "PASS":
        for cid, r in results.items():
            if r["status"] == "NOT MET":
                problems.append(f"VERDICT: PASS but {cid} is NOT MET")
    return verdict, results, problems


def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def check_record(stdout, rc, timed_out, cfg, size, skills, criteria_ids, target_text):
    """Returns (reasons [(code, text)], info). Never raises: an unexpected shape is a reason."""
    reasons, info = [], {"verdict": None, "chosenModel": None, "premiumRequests": None, "models": [], "tools": [],
                         "criteria": {}, "changes": None}
    try:
        _check_record(stdout, rc, timed_out, cfg, size, skills, criteria_ids, target_text, reasons, info)
    except Exception as e:  # a checker bug must be a block, never a crash or a pass
        reasons.append(("PARSE", f"checker could not read the record ({type(e).__name__}: {e})"))
    return reasons, info


def _check_record(stdout, rc, timed_out, cfg, size, skills, criteria_ids, target_text, R, info):
    allowed, never = cfg["allowed_models"], cfg["never_contains"].lower()
    limit = cfg["sizes"][size]["max_premium_requests"]
    if timed_out:
        R.append(("TIMEOUT", f"Copilot did not finish in {cfg['time_limit_seconds']} s"))
        return
    if rc != 0:
        R.append(("CRASH", f"Copilot process exit code is {rc!r}, not 0"))
    recs = []
    for n, line in enumerate(stdout.splitlines(), 1):
        if not line.strip():
            continue
        try:
            d = json.loads(line)
        except (ValueError, RecursionError):
            R.append(("PARSE", f"output line {n} is not JSON"))
            continue
        if not isinstance(d, dict) or not isinstance(d.get("type"), str):
            R.append(("PARSE", f"output line {n} is not a record with a type"))
            continue
        if "data" in d and not isinstance(d["data"], dict):
            R.append(("PARSE", f"output line {n} ({d['type']}) has data that is not an object"))
            continue
        recs.append(d)

    def data(d):
        x = d.get("data")
        return x if isinstance(x, dict) else {}

    # result
    results = [d for d in recs if d["type"] == "result"]
    if not results:
        R.append(("CRASH", "no result record"))
    elif len(results) > 1:
        R.append(("PARSE", f"{len(results)} result records, need exactly one"))
    if len(results) == 1:
        res = results[0]
        if type(res.get("exitCode")) is not int or res["exitCode"] != 0:
            R.append(("CRASH", f"result exitCode is {res.get('exitCode')!r}, not the integer 0"))
        usage = res.get("usage") if isinstance(res.get("usage"), dict) else {}
        cc = usage.get("codeChanges") if isinstance(usage.get("codeChanges"), dict) else None
        info["changes"] = cc
        if cc is None:
            R.append(("EDIT", "result has no codeChanges, so zero change is unproven"))
        else:
            for k in ("linesAdded", "linesRemoved"):
                if type(cc.get(k)) is not int or cc[k] != 0:
                    R.append(("EDIT", f"codeChanges.{k} is {cc.get(k)!r}, not the integer 0"))
            if cc.get("filesModified") != [] or not isinstance(cc.get("filesModified"), list):
                R.append(("EDIT", f"codeChanges.filesModified is {cc.get('filesModified')!r}, not an empty list"))
        if not is_num(usage.get("premiumRequests")):
            R.append(("LIMIT", "result.usage.premiumRequests is missing or not a number"))
    # When the record is already broken (crash, junk, no result), "missing record" findings are part of that same
    # transient fault, so they take its code; otherwise a missing record keeps its own code (never rerun).
    broken = any(c in ("CRASH", "PARSE") for c, _ in R)
    # usage checkpoints
    cps = [d for d in recs if d["type"] == "session.usage_checkpoint"]
    totals = []
    if not cps:
        R.append(("CRASH" if broken else "LIMIT", "no session.usage_checkpoint record, so the cost is unproven"))
    for cp in cps:
        t = data(cp).get("totalPremiumRequests")
        if not is_num(t):
            R.append(("LIMIT", "a usage checkpoint has no numeric totalPremiumRequests"))
        else:
            totals.append(t)
    if len(results) == 1 and isinstance(results[0].get("usage"), dict) and is_num(results[0]["usage"].get("premiumRequests")):
        totals.append(results[0]["usage"]["premiumRequests"])
    if totals:
        info["premiumRequests"] = max(totals)
        if max(totals) > limit:
            R.append(("LIMIT", f"{max(totals)} premium requests is over the {size} limit of {limit}"))
    # models
    chosen = [d for d in recs if d["type"] == "session.auto_mode_resolved"]
    if len(chosen) != 1:
        R.append(("PARSE" if chosen else ("CRASH" if broken else "MODEL"),
                  f"{len(chosen)} session.auto_mode_resolved records, need exactly one"))
    seen = []

    def model_ok(name, where):
        seen.append(name)
        if not isinstance(name, str) or name not in allowed or never in name.lower():
            R.append(("MODEL", f"model {name!r} ({where}) is not in the allowed list {allowed} or is a {never} model"))

    if len(chosen) == 1:
        info["chosenModel"] = data(chosen[0]).get("chosenModel")
    for d in recs:
        stack = [d]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                for k, v in x.items():
                    if k in MODEL_KEYS:
                        model_ok(v, f"{d['type']}.{k}")
                    if k in MODEL_MAP_KEYS and isinstance(v, dict):
                        for mk in v:
                            model_ok(mk, f"{d['type']}.{k} key")
                    if isinstance(v, (dict, list)):
                        stack.append(v)
            elif isinstance(x, list):
                stack.extend(i for i in x if isinstance(i, (dict, list)))
        if d["type"] == "model.call_start" and not isinstance(data(d).get("model"), str):
            R.append(("MODEL", "a model.call_start record has no model"))
    info["models"] = sorted({m for m in seen if isinstance(m, str)})
    # tools
    tools = []
    for d in recs:
        if d["type"] == "tool.execution_start":
            tools.append(data(d).get("toolName"))
        elif d["type"] == "assistant.message":
            tr = data(d).get("toolRequests", [])
            if not isinstance(tr, list):
                R.append(("PARSE", "toolRequests is not a list"))
                continue
            for t in tr:
                tools.append(t.get("name") if isinstance(t, dict) else None)
    info["tools"] = sorted({t for t in tools if isinstance(t, str)})
    for t in tools:
        if t not in OK_TOOLS:
            R.append(("EDIT", f"tool {t!r} is not one of {sorted(OK_TOOLS)}"))
    # skills: started by name AND completed with success true
    done_ok = {data(d).get("toolCallId") for d in recs
               if d["type"] == "tool.execution_complete" and data(d).get("success") is True}
    started = {}
    for d in recs:
        if d["type"] == "tool.execution_start" and data(d).get("toolName") == "skill":
            a = data(d).get("arguments")
            name = a.get("skill") if isinstance(a, dict) else None
            started.setdefault(name, []).append(data(d).get("toolCallId"))
    for s in skills:
        calls = started.get(s, [])
        if not calls:
            R.append(("SKILL_NOT_USED", f"skill {s} was never called"))
        elif not any(c is not None and c in done_ok for c in calls):
            R.append(("SKILL_NOT_USED", f"skill {s} was called but did not succeed"))
    # final answer
    msgs = [d for d in recs if d["type"] == "assistant.message"]
    finals = [i for i, d in enumerate(msgs) if data(d).get("phase") == "final_answer"]
    if len(finals) != 1:
        R.append(("NO_VERDICT", f"{len(finals)} final_answer messages, need exactly one "
                                f"(model {info.get('chosenModel') or info['models'] or 'unknown'}; "
                                "no assistant message has phase final_answer, and no other message is read as the answer)"
                  if not finals else f"{len(finals)} final_answer messages, need exactly one"))
    else:
        if finals[0] != len(msgs) - 1:
            R.append(("NO_VERDICT", "an assistant message comes after the final answer"))
        content = data(msgs[finals[0]]).get("content")
        if not isinstance(content, str):
            R.append(("NO_VERDICT", "the final answer has no text"))
        else:
            verdict, crit, problems = parse_final_answer(content, criteria_ids, target_text)
            info["verdict"], info["criteria"] = verdict, crit
            R.extend(("NO_VERDICT", p) for p in problems)


# ---- run -------------------------------------------------------------------------------------------------------------
def load_manifest_checked(run_id):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-[0-9a-f]{8}", run_id or ""):
        raise Blocked("MANIFEST", f"{run_id!r} is not a run id")
    mpath = manifest_dir() / f"{run_id}.manifest.json"
    try:
        raw = mpath.read_bytes()
        manifest = json.loads(raw)
    except (OSError, ValueError) as e:
        raise Blocked("MANIFEST", f"cannot read manifest {mpath} ({e})")
    with locked_log() as f:
        rows = read_log_lines(f)
    prep = [r for r in rows if r.get("kind") == "prepare" and r.get("run_id") == run_id]
    if len(prep) != 1:
        raise Blocked("MANIFEST", f"the log holds {len(prep)} prepare lines for {run_id}, need exactly one")
    prep = prep[0]
    if hashlib.sha256(raw).hexdigest() != prep.get("manifest_sha256"):
        raise Blocked("MANIFEST", "the manifest changed after prepare (its hash differs from the logged hash)")
    if not isinstance(manifest, dict) or manifest.get("time") != prep.get("time") or parse_time(prep.get("time")) is None:
        raise Blocked("MANIFEST", "the manifest time differs from the logged time")
    return manifest, prep


def recheck_files(manifest, prep):
    files = manifest.get("files")
    if not isinstance(files, list) or files != prep.get("files"):
        raise Blocked("MANIFEST", "the manifest file list differs from the logged list")
    for f in files:
        try:
            ok = sha256_file(f["path"]) == f["sha256"]
        except (OSError, KeyError, TypeError):
            ok = False
        if not ok:
            raise Blocked("MANIFEST", f"{f.get('name') if isinstance(f, dict) else f} changed or vanished since prepare")
    # Test-or-work is recomputed from the real paths now; the manifest's own word is not trusted.
    test_only = files_are_test_only(files, os.path.realpath)
    if test_only != bool(prep.get("test_only")):
        raise Blocked("MANIFEST", "test-or-work status differs from the logged status at prepare")
    return files, test_only


def cmd_run(args):
    cfg = load_models()
    check_binary()
    manifest, prep = load_manifest_checked(args.manifest)
    run_id = manifest["run_id"]
    files, test_only = recheck_files(manifest, prep)
    size, skills = manifest.get("size"), manifest.get("skills")
    if size not in cfg["sizes"] or not isinstance(skills, list) or not skills:
        raise Blocked("MANIFEST", "the manifest has no valid size or skills")
    for s in skills:
        check_skill(s)
    by_role = {r: [f for f in files if f["role"] == r] for r in ("target", "request", "criteria")}
    if not by_role["target"] or len(by_role["request"]) != 1 or len(by_role["criteria"]) != 1:
        raise Blocked("MANIFEST", "the manifest does not hold targets, one request file and one criteria file")
    request = read_text_input(by_role["request"][0]["path"], "request file")
    criteria = read_criteria(by_role["criteria"][0]["path"])
    criteria_ids = [f"C{i}" for i in range(1, len(criteria) + 1)]
    target_text = norm(" ".join(open(f["path"], encoding="utf-8", errors="replace").read() for f in by_role["target"]))
    yes = claim_run(run_id, not test_only, parse_time(prep["time"]))
    return execute(cfg, run_id, size, skills, files, by_role, request, criteria, criteria_ids, target_text, yes, test_only)


def execute(cfg, run_id, size, skills, files, by_role, request, criteria, criteria_ids, target_text, yes, test_only):
    tier = cfg["sizes"][size]["tier"]
    prompt = build_prompt(request, criteria, [f["name"] for f in by_role["target"]], skills)
    attempts, reasons, info = [], [], {}
    rerun_tried = False  # R1-46: true once a second attempt was started, even if it never got a record of its own
    for n in (1, 2):
        changed = [f["name"] for f in files if not os.path.isfile(f["path"]) or sha256_file(f["path"]) != f["sha256"]]
        if changed:  # same inputs both times: re-check the fingerprints before every attempt
            # R1-46: keep the earlier attempt's reasons; add this one after them
            reasons = reasons + [("MANIFEST", f"{', '.join(changed)} changed during the run")]
            rerun_tried = n > 1
            break
        rerun_tried = n > 1
        attempt_dir = runs_dir() / run_id / f"attempt-{n}"
        try:
            work = make_workdir(attempt_dir, files, skills)
        except Blocked as b:
            if not attempts:
                raise  # nothing paid for yet: main logs it
            reasons = reasons + b.reasons  # R1-46: attempt 1 was paid for: keep its record in the log
            break
        rc, out, err, timed_out = run_process(build_command(prompt, tier), work, cfg["time_limit_seconds"])
        try:
            (attempt_dir / "output.jsonl").write_text(out, encoding="utf-8")
            (attempt_dir / "stderr.txt").write_text(err, encoding="utf-8")
        except OSError as e:
            # R1-46: this attempt was paid for: log it (without a parsed verdict), then stop
            reasons = reasons + [("ISOLATION", f"cannot save the run record ({e})")]
            attempts.append({"n": n, "process_exit": rc, "timed_out": timed_out, "stderr": err.strip()[:500],
                             "reasons": [list(r) for r in reasons[-1:]], "verdict": None, "chosenModel": None,
                             "premiumRequests": None, "models": None, "tools": None, "criteria": None, "changes": None})
            break
        reasons, info = check_record(out, rc, timed_out, cfg, size, skills, criteria_ids, target_text)
        if rc is None and not timed_out:
            reasons.append(("CRASH", f"Copilot did not start: {err.strip()[:200]}"))
        attempts.append({"n": n, "process_exit": rc, "timed_out": timed_out, "stderr": err.strip()[:500],
                         "reasons": [list(r) for r in reasons], **{k: info[k] for k in
                         ("verdict", "chosenModel", "premiumRequests", "models", "tools", "criteria", "changes")}})
        codes = {c for c, _ in reasons}
        if not reasons or not codes <= TRANSIENT:
            break
    status = "OK" if not reasons else "BLOCKED"
    result = {"status": status, "reasons": [f"{c}: {t}" for c, t in reasons], "verdict": info.get("verdict"),
            "chosenModel": info.get("chosenModel"), "premiumRequests": info.get("premiumRequests"), "run_id": run_id,
            "attempts": len(attempts), "criteria": info.get("criteria"), "_log": {
                "kind": "run", "run_id": run_id, "time": now_iso(), "files": files, "skills": skills, "size": size,
                "tier": tier, "attempts": attempts, "yes": yes, "test_only": test_only}}
    if rerun_tried and len(attempts) < 2:  # R1-46: a second attempt began but left fewer than two records
        result["rerun_tried"] = True
    return result


def ledger_outcome(out):
    """(ledger status, what happens next). The ledger refuses a BLOCKED or FAIL row without a next step."""
    if out["status"] != "OK":
        used = "the automatic rerun was already used; " if out.get("attempts") == 2 or out.get("rerun_tried") else ""
        return "BLOCKED", used + "sent to Jackson: rerun / change setting / skip Copilot"
    if out.get("verdict") == "FAIL":
        # Jackson gave "[No preference]" on whether a Copilot FAIL uses up a round, so it goes to him (mine).
        return "FAIL", "sent to Jackson with Copilot's findings"
    return "OK", "none: passed"


def write_run_log(out, args):
    entry = out.pop("_log", None)
    if entry is None:
        return out
    status, nxt = ledger_outcome(out)
    entry.update({"status": out["status"], "reasons": out["reasons"], "verdict": out["verdict"],
                  "chosenModel": out["chosenModel"], "premiumRequests": out["premiumRequests"], "next": nxt})
    try:
        log_append(entry)
    except Blocked as b:
        out["status"] = "BLOCKED"
        out["reasons"] = out["reasons"] + [f"{c}: {t}" for c, t in b.reasons]
        return out
    if getattr(args, "train_run", None):
        try:
            if not LEDGER_TOOL.is_file():
                raise Blocked("LOG", f"--train-run given but {LEDGER_TOOL} does not exist")
            lstatus, lnext = ledger_outcome(out)
            p = subprocess.run([sys.executable, "-I", str(LEDGER_TOOL), "record", "--run", args.train_run, "--station",
                                "copilot-check", "--status", lstatus, "--next", lnext,
                                "--reason", "; ".join(out["reasons"])[:500] or "none",
                                "--data", json.dumps({"copilot_run": out["run_id"], "verdict": out["verdict"],
                                                      "chosenModel": out["chosenModel"],
                                                      "premiumRequests": out["premiumRequests"]})],
                               capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
            if p.returncode != 0:
                raise Blocked("LOG", f"train_ledger.py record failed: {(p.stderr or p.stdout).strip()[:200]}")
        except (Blocked, OSError, subprocess.SubprocessError) as e:
            out["status"] = "BLOCKED"
            out["reasons"] = out["reasons"] + [str(e) if isinstance(e, Blocked) else f"LOG: ledger write failed ({e})"]
            # R1-45: the first row said the old status; write a last row that matches the answer now given
            entry.update({"status": out["status"], "reasons": out["reasons"], "next": ledger_outcome(out)[1],
                          "time": now_iso()})
            try:
                log_append(entry)
            except Blocked as b:
                out["reasons"] = out["reasons"] + [f"{c}: {t}" for c, t in b.reasons]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(prog="copilot_check.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    pp = sub.add_parser("prepare")
    pp.add_argument("--target", action="append", default=[])
    pp.add_argument("--request-file", required=True)
    pp.add_argument("--criteria-file", required=True)
    pp.add_argument("--skill", action="append", default=[])
    pp.add_argument("--size", required=True)
    rp = sub.add_parser("run")
    rp.add_argument("--manifest", required=True)
    rp.add_argument("--train-run", default=None)
    try:
        args = ap.parse_args(argv)
    except SystemExit as e:
        return 1 if e.code else 0
    try:
        out = cmd_prepare(args) if args.cmd == "prepare" else write_run_log(cmd_run(args), args)
    except Blocked as b:
        out = {"status": "BLOCKED", "reasons": [f"{c}: {t}" for c, t in b.reasons], "verdict": None,
               "chosenModel": None, "premiumRequests": None, "run_id": getattr(args, "manifest", None)}
        if args.cmd == "run":  # a run that stopped early still leaves a log line
            out["_log"] = {"kind": "run", "run_id": args.manifest, "time": now_iso(), "attempts": [], "yes": None}
            try:
                out = write_run_log(out, args)
            except Exception as e2:  # R1-45: the log itself broke: keep the BLOCKED answer and say so
                out.pop("_log", None)
                out["reasons"].append(f"INTERNAL: could not write the log ({type(e2).__name__}: {e2})")
    except Exception as e:  # never a crash, never a quiet pass
        out = {"status": "BLOCKED", "reasons": [f"INTERNAL: {type(e).__name__}: {e}"], "verdict": None,
               "chosenModel": None, "premiumRequests": None, "run_id": getattr(args, "manifest", None)}
        if args.cmd == "run":  # R1-44: a crash must not fail in silence: leave the log line and the ledger row too
            out["_log"] = {"kind": "run", "run_id": args.manifest, "time": now_iso(), "attempts": [], "yes": None}
            try:
                out = write_run_log(out, args)
            except Exception as e2:  # the log itself broke: keep the INTERNAL answer and say so
                out.pop("_log", None)
                out["reasons"].append(f"INTERNAL: could not write the log ({type(e2).__name__}: {e2})")
    if args.cmd == "run":  # one run number ties the review, the Copilot review and the approval together
        out["train_run"] = args.train_run
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0 if out["status"] in ("OK", "PREPARED") else 1


if __name__ == "__main__":
    sys.exit(main())
