"""The watcher: a hook script that catches helpers going wrong, so they do not fail in silence.

Jackson (spec US6): "if an agent is skipping steps, blocked, failing, running in a loop, wasting tokens, or drifting
from their task, the main agent must catch this". Jackson (US7): "so that agents are not failing in silence".

It reads one hook event as JSON on stdin (the shape in hooks-build/research/source/hooks.md) and keeps a small state
file per helper (agent_id) so it can count. Five events are watched:
- PreToolUse: blocks (exit 2, reason on stderr, which the helper sees as the tool's error) when the helper
  - LOOP: makes the same read-only call (same tool, same input) for the 3rd time with no Edit, Write or NotebookEdit
    allowed in between (a file that was just changed is worth reading again, so those calls start the count over),
    or makes the same changing call 3 times (R1-39). Jackson, 2026-11-06, "Same-file change": a change resets the
    count of identical reads only if the change was to the same file being re-read;
  - WASTE: makes more than TRAIN_MAX_CALLS tool calls (default 40). This counts calls, not turns. Claude Code's own
    turn limit (the agent file's maxTurns, sub-agents.md line 304) ends a helper first when it is lower, so WASTE is a
    backstop for helpers that pack many calls into few turns, not a copy of maxTurns (mine, R1-61);
  - DRIFT: names a file path outside the allowed folders. The folders are TRAIN_ALLOWED_ROOTS (colon-separated) when
    that is set and not empty, for every tool; otherwise the hook input's own cwd and scratchpad_dir (hooks.md lines
    734-735), because the six jx-*.md agents call the watcher with no environment (R1-59; Jackson, 2026-11-06: "Session + scratch").
    R1-32 (Jackson, 2026-11-06: "Keep both folders"): without TRAIN_ALLOWED_ROOTS, the reading tools (Read, Grep, Glob) may also read anywhere under
    /Users/andre.richardson/Documents/jackson-richards and /Users/andre.richardson/.claude, the two folders where
    the rules and sources live, so the watcher does not stop a helper from doing its task. Writing tools (Edit, Write,
    NotebookEdit, MultiEdit) stay limited to cwd and scratchpad_dir.
  LOCKED FILES (Jackson, 2026-11-06: "Lock the train's own files"): whatever the allowed roots are, a changing tool
  (Write, Edit, NotebookEdit, MultiEdit) is always blocked ("BLOCKED drift: ... is one of the train's own files") from
  battery-harness/tools/ (every file), battery-harness/.claude/agents/, battery-harness/.claude/skills/jx-audit-tree-shake/,
  battery-harness/.claude/skills/bat-code-review-workflow/, ~/.claude/agents/ (the links), the run log (TRAIN_LEDGER or
  its default), <workspace>/checks/copilot-runs/ and the watcher's own state folder (TRAIN_WATCH_DIR or its
  default <workspace>/checks/train-watch/). Hole H4 (2026-11-07) added: the settings files (settings.json and
  settings.local.json in battery-harness/.claude/, <workspace>/.claude/ and ~/.claude/settings.json), AGENTS.md and
  CLAUDE.md (battery-harness, <workspace>, ~/.claude/CLAUDE.md), and Copilot's log, manifests and Jackson's saved
  messages (<workspace>/checks/copilot-runs.jsonl, checks/copilot-manifests/, sq-private/; these three are left out of
  the Bash compare below, because the main agent's Copilot step writes them). Links and ".." are resolved before comparing. Reading stays
  allowed. This lock cannot stop a Bash call, because running code can write anywhere; Bash is covered by the
  check before and after below instead.
  BASH CHECK BEFORE AND AFTER (Jackson, 2026-11-06: "Check before and after"; kept: "Keep check before/after"): on
  PreToolUse of a Bash call the watcher saves a fingerprint (sha256 of each file) of everything under the locked
  places, in the helper's state, keyed by the call (tool_use_id). On PostToolUse and PostToolUseFailure of that call it
  fingerprints again and compares. Any file changed, added or removed is a stop: exit 2, a watcher ledger row with
  decision "block" naming every changed file, and stderr "BLOCKED locked-file change: <files>; the run stops and goes
  to Jackson; restore the files from the backup before anything else". Two files are left out of that rule because
  the watcher writes them on every call: the run log (TRAIN_LEDGER) may only grow (its earlier bytes must be the same;
  a change to them is a stop) and the watcher's own state folder is not compared. If the fingerprint cannot be taken
  or saved, or an after has no saved before, the call is blocked and the reason says so (fail closed). WARNING: this
  runs after the Bash call, so it cannot undo or prevent the change; PostToolUse exit 2 only shows the helper the
  message (hooks.md line 1002), the damage is already done and the files must be restored from the backup. It only
  works for a helper whose agent file wires the watcher on PreToolUse, PostToolUse and PostToolUseFailure.
  The SubagentHandback and StructuredOutput tools (the ways a helper hands its answer back) are never blocked or counted as work, and nothing in the watcher (state file, ledger, settings) can
  stop it, so a helper can always hand its report back.
- PostToolUseFailure: counts failures; the 3rd is recorded as "failing" in the ledger. It blocks only when it is a
  Bash call that changed a locked file (see the check above).
- PostToolUse: does nothing for any tool but Bash; for Bash it is the "after" of the check above.
- SubagentStop: blocks (JSON, exit 0) a helper that stops after 0 tool calls (skipped its steps). It blocks at most
  twice per helper, which stays under Claude Code's cap of 8 blocks.

Every decision appends one JSON line to the ledger (TRAIN_LEDGER, default <workspace>/checks/train-ledger.jsonl).
State lives in TRAIN_WATCH_DIR (default <workspace>/checks/train-watch/).

Fail closed: if the watcher itself breaks (bad input, unreadable state, bad setting, ledger cannot be written), it says
why on stderr and exits 2 on PreToolUse; on SubagentStop it prints the block JSON; on other events it exits 2 so the
reason reaches Claude. Known gaps: DRIFT checks the path fields of the tool input (file_path, path, notebook_path,
paths, file_paths), not paths typed inside a Bash command (the Bash check above sees only the result, on the locked
places, not what was typed). Two Bash calls of one helper running at the same time can each be blamed for the other's
change. A Bash call that only writes outside the locked places is not checked. A helper that goes quiet (stalls) is not detected: hooks
run on events (hooks.md lines 34-68) and none fires on a timer, so the watcher cannot see a helper that has stopped
calling tools but has not stopped; Claude Code's maxTurns is what ends it.

Not installed anywhere by this file. Run: python3 -I tools/train_watcher.py < hook.json"""
import datetime
import fcntl
import hashlib
import json
import os
import re
import sys
import time

LOOP_LIMIT = 3          # same tool + same input seen this many times => blocked
DEFAULT_MAX_CALLS = 40  # Jackson, 2026-11-06: "Set it from data"; tool calls per helper before WASTE blocks
STOP_BLOCK_CAP = 2      # SubagentStop blocks per helper (Claude Code's own cap is 8)
FAILING_AT = 3          # tool failures per helper before it is recorded as failing
EXEMPT_TOOLS = ("SubagentHandback", "StructuredOutput")  # G43: the six review helpers answer through StructuredOutput
CHANGING_TOOLS = ("Edit", "Write", "NotebookEdit", "MultiEdit")  # after one of these, earlier reads are worth repeating
PATH_KEYS = ("file_path", "path", "notebook_path", "paths", "file_paths")
READING_TOOLS = ("Read", "Grep", "Glob")  # these may also read under DEFAULT_READ_ROOTS; every other tool may not
# R1-32 (Jackson, 2026-11-06: "Keep both folders": these two roots, because the rules and sources a helper must read live there)
DEFAULT_READ_ROOTS = ("/Users/andre.richardson/Documents/jackson-richards", "/Users/andre.richardson/.claude")


def workspace_root():
    # tools/ -> battery-harness -> pv-arichards -> jackson-richards
    return os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def default_ledger():
    return os.path.join(workspace_root(), "checks", "train-ledger.jsonl")


def default_state_dir():
    return os.path.join(workspace_root(), "checks", "train-watch")


def max_calls():
    raw = os.environ.get("TRAIN_MAX_CALLS", str(DEFAULT_MAX_CALLS))
    try:
        n = int(raw)
        if n < 1:
            raise ValueError
    except ValueError:
        raise ValueError("TRAIN_MAX_CALLS must be a whole number of 1 or more, got %r" % raw)
    return n


def allowed_roots(payload, tool=None):
    """Env setting wins (for every tool). Without it: the hook input's cwd and scratchpad_dir (hooks.md 734-735), plus
    DEFAULT_READ_ROOTS for the reading tools only (R1-32). [] = cannot tell."""
    raw = os.environ.get("TRAIN_ALLOWED_ROOTS", "")
    if raw.strip():
        return [os.path.realpath(os.path.expanduser(r)) for r in raw.split(":") if r]
    cwd = payload.get("cwd")
    if not (isinstance(cwd, str) and os.path.isabs(cwd)):
        return []
    roots = [os.path.realpath(cwd)]
    pad = payload.get("scratchpad_dir")
    if isinstance(pad, str) and os.path.isabs(pad):
        roots.append(os.path.realpath(pad))
    if tool in READING_TOOLS:
        roots.extend(os.path.realpath(r) for r in DEFAULT_READ_ROOTS)
    return roots


def state_key(payload):
    """Safe file name for this helper. The main session has no agent_id, so it is tracked by session_id."""
    agent = payload.get("agent_id")
    ident = agent if isinstance(agent, str) and agent else "main-" + str(payload.get("session_id"))
    if re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9_.-]{0,99}", ident) and ".." not in ident:
        return ident
    return "x-" + hashlib.sha256(ident.encode()).hexdigest()[:24]


def new_state():
    # seen = counts of changing calls; seen_ro = counts of read-only calls, ro_paths = the resolved file paths each read named; a changing call removes only the reads that named its paths
    return {"calls": 0, "seen": {}, "seen_ro": {}, "ro_paths": {}, "failures": 0, "stop_blocks": 0, "fingerprints": {}}


def load_state(path):
    if not os.path.exists(path):
        return new_state()
    with open(path) as f:
        st = json.load(f)
    if not isinstance(st, dict) or not all(k in st for k in ("calls", "seen", "failures", "stop_blocks")):
        raise ValueError("state file %s is not a watcher state" % path)
    st.setdefault("seen_ro", {})
    st.setdefault("ro_paths", {})
    st.setdefault("fingerprints", {})  # Bash check before and after: call id -> fingerprint taken before the call
    return st


def save_state(path, st):
    tmp = path + ".tmp%d" % os.getpid()
    with open(tmp, "w") as f:
        json.dump(st, f)
    os.replace(tmp, path)


BASH_STOP_NEXT = ("the run stops and goes to Jackson; the changed locked files must be restored from the backup "
                  "before anything else")
# Jackson, 2026-11-05: "Add next-step field". What happens after each decision that is not a plain allow.
NEXT_STEPS = {
    ("PreToolUse", "block"): "call refused; the helper gets the reason as the tool's error and must change course",
    ("PostToolUse", "block"): BASH_STOP_NEXT,
    ("PostToolUseFailure", "block"): BASH_STOP_NEXT,
    ("SubagentStop", "block"): "stop refused; the helper is sent back to work with the reason",
    ("PostToolUseFailure", "failing"): "the main agent reads this row when the helper returns and corrects it",
    ("SubagentStop", "allow-at-cap"): "stop allowed at the block cap; the main agent must check the helper's work",
    # R1-61: the watcher itself broke. What happens depends on the event, so each has its own line.
    ("PreToolUse", "error"): "this call was refused because the watcher broke; the helper sees the error; the main "
                             "agent must fix the watcher",
    ("PostToolUseFailure", "error"): "the failure was not counted because the watcher broke; Claude sees the error "
                                     "text; the main agent must fix the watcher",
    ("SubagentStop", "error"): "the helper is sent back to work with the error text because the watcher broke; the "
                               "main agent must fix the watcher",
}
ERROR_NEXT_DEFAULT = "the watcher itself broke on this input; the main agent must fix the watcher"


def next_step(event, decision, reason):
    if decision == "error":
        return NEXT_STEPS.get((event, "error"), ERROR_NEXT_DEFAULT)
    if decision == "allow-at-cap":
        return NEXT_STEPS[("SubagentStop", "allow-at-cap")]
    return NEXT_STEPS.get((event, decision))


def append_ledger(payload, event, decision, reason):
    row = {
        "ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "kind": "watcher",
        "run": os.environ.get("TRAIN_RUN_ID") or None,
        "session_id": payload.get("session_id"),
        "agent_id": payload.get("agent_id"),
        "agent_type": payload.get("agent_type"),
        "cwd": payload.get("cwd"),
        "event": event,
        "decision": decision,
        "reason": reason,
        "next": next_step(event, decision, reason),
        "tool_name": payload.get("tool_name"),
    }
    path = os.environ.get("TRAIN_LEDGER") or default_ledger()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        os.write(fd, (json.dumps(row) + "\n").encode())
    finally:
        os.close(fd)


def input_hash(tool, tool_input):
    blob = json.dumps([tool, tool_input], sort_keys=True, default=str)
    return hashlib.sha256(blob.encode()).hexdigest()


def paths_in(tool_input):
    out = []
    if not isinstance(tool_input, dict):
        return out
    for key in PATH_KEYS:
        if key not in tool_input or tool_input[key] is None:
            continue
        val = tool_input[key]
        vals = val if isinstance(val, list) else [val]
        for v in vals:
            if not isinstance(v, str):
                raise ValueError("tool_input.%s holds %r, not text, so it cannot be checked" % (key, v))
            out.append(v)
    return out


def inside(path, root):
    return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def resolve_path(raw, cwd):
    p = os.path.expanduser(raw)
    if not os.path.isabs(p):
        p = os.path.join(cwd or os.getcwd(), p)
    return os.path.realpath(p)


def locked_places():
    """The train's own files (Jackson, 2026-11-06: "Lock the train's own files"). Each is kept as written and with
    links resolved, so a write through a link is caught and so is a write to a link that points nowhere."""
    harness = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    skills = os.path.join(harness, ".claude", "skills")
    places = [os.path.join(harness, "tools"), os.path.join(harness, ".claude", "agents"),
              os.path.join(skills, "jx-audit-tree-shake"), os.path.join(skills, "bat-code-review-workflow"),
              os.path.expanduser("~/.claude/agents"), os.environ.get("TRAIN_LEDGER") or default_ledger(),
              os.path.join(workspace_root(), "checks", "copilot-runs"),
              os.environ.get("TRAIN_WATCH_DIR") or default_state_dir()]  # the watcher's own counts
    places += rules_files(harness) + main_agent_files()
    places = [os.path.abspath(os.path.expanduser(x)) for x in places]
    return places + [os.path.realpath(x) for x in places]


def rules_files(harness):
    """Hole H4 (J/checks/2026-11-07-train-independent-check.md): the settings files (hooks and permissions) and the
    rules files every agent reads. Nothing in the train writes them, so they are in the Bash before/after compare too."""
    ws, home = workspace_root(), os.path.expanduser("~/.claude")
    return [os.path.join(d, ".claude", n) for d in (harness, ws) for n in ("settings.json", "settings.local.json")] + [
        os.path.join(home, "settings.json"), os.path.join(home, "CLAUDE.md")] + [
        os.path.join(d, n) for d in (harness, ws) for n in ("AGENTS.md", "CLAUDE.md")]


def main_agent_files():
    """Hole H4: Copilot's log, its manifests and Jackson's saved messages (copilot_check.py log_path, manifest_dir,
    his_words_path), which the Copilot send check trusts. The main agent's Copilot step writes them, so they are left
    out of the Bash before/after compare (mine, put to Jackson 2026-11-07); Write and Edit to them are blocked."""
    ws = workspace_root()
    return [os.path.join(ws, "checks", "copilot-runs.jsonl"), os.path.join(ws, "checks", "copilot-manifests"),
            os.path.join(ws, "sq-private"),
            os.path.join(ws, "checks", "copilot-staging")]  # Jackson, 2026-11-07: "Yes, use it" (Copilot's staging folder)


def locked_reason(tool_input, payload):
    """Block text if a changing tool names one of the train's own files, else None. Reads are not affected."""
    if payload.get("tool_name") not in CHANGING_TOOLS:
        return None
    cwd = payload.get("cwd")
    places = locked_places()
    for raw in paths_in(tool_input):
        p = os.path.expanduser(raw)
        if not os.path.isabs(p):
            p = os.path.join(cwd or os.getcwd(), p)
        for form in (os.path.abspath(p), os.path.realpath(p)):  # abspath removes "..", realpath follows links
            # casefold: this Mac's disk ignores letter case, so Tools/x.py is tools/x.py (re-check N1, 2026-11-07)
            if any(inside(form.casefold(), x.casefold()) for x in places):
                return ("BLOCKED drift: %s is one of the train's own files; a helper may not change it. Leave it "
                        "alone, hand back what you have, and say what you wanted changed" % raw)
    return None


def save_state_or_say(path, st):
    """Fail closed: a state that cannot be saved also loses the Bash fingerprint, so say so."""
    try:
        save_state(path, st)
    except OSError as exc:
        raise OSError("the watcher state could not be saved, so the locked-file fingerprint is not kept: %s" % exc)


def call_key(payload):
    call = payload.get("tool_use_id")
    if not (isinstance(call, str) and call):
        raise ValueError("the Bash call has no tool_use_id, so its locked-file fingerprint cannot be matched to it")
    return call


def raise_walk_error(exc):
    raise exc


def hash_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def entry_digest(path):
    """sha256 of a file. A link also records where it points, so pointing it elsewhere is a change."""
    if not os.path.islink(path):
        return hash_file(path)
    return "link:%s:%s" % (os.readlink(path), hash_file(path) if os.path.isfile(path) else "none")


def walk_entries(top, skip):
    """Every file and every link under top (or top itself if it is a file), except what is inside a skipped place."""
    if os.path.isdir(top):
        for root, dirs, names in os.walk(top, onerror=raise_walk_error):
            dirs[:] = [d for d in dirs if not any(inside(os.path.join(root, d), x) for x in skip)]
            yield from (os.path.join(root, n) for n in names + [d for d in dirs if os.path.islink(os.path.join(root, d))])
    elif os.path.lexists(top):
        yield top


def fingerprint_ledger(path):
    """Size and sha256 of the run log, so a later look can check its first bytes are the same. None = no run log yet."""
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        data = f.read()
    return {"size": len(data), "sha": hashlib.sha256(data).hexdigest()}


def take_fingerprint():
    """sha256 of every file under the locked places, except the watcher's state folder; the run log is kept apart."""
    ledger = os.environ.get("TRAIN_LEDGER") or default_ledger()
    state = os.environ.get("TRAIN_WATCH_DIR") or default_state_dir()
    left_out = [ledger, state] + main_agent_files()
    skip = {os.path.abspath(x) for x in left_out} | {os.path.realpath(x) for x in left_out}
    files = {}
    try:
        for top in sorted(set(locked_places()) - skip):
            for path in walk_entries(top, skip):
                if path not in skip:
                    files[path] = entry_digest(path)
        return {"files": files, "ledger": fingerprint_ledger(os.path.abspath(ledger)), "ledger_path": os.path.abspath(ledger)}
    except OSError as exc:
        raise OSError("the locked-file fingerprint could not be taken (%s): %s" % (getattr(exc, "filename", None), exc))


def running_dir():
    """Where a runner's Bash call keeps its "running" mark while it runs (Jackson, 2026-11-07: "Side by side, Copilot
    waits"; "Stage, then move in"). copilot_check.py's move step reads it. Inside the watcher's state folder, which the
    Bash compare leaves out."""
    return os.path.join(os.environ.get("TRAIN_WATCH_DIR") or default_state_dir(), "bash-running")


def mark_running(call, agent=None):
    try:
        os.makedirs(running_dir(), exist_ok=True)
        with open(os.path.join(running_dir(), safe_name(call)), "w") as f:
            json.dump({"call": call, "agent": agent}, f)  # the agent, so its stop can clear it (X3)
    except OSError as exc:  # fail closed: without the mark the move step could write mid-call
        raise OSError("the running mark could not be saved, so the locked-file fingerprint is not kept: %s" % exc)


def clear_running(call):
    try:
        os.remove(os.path.join(running_dir(), safe_name(call)))
    except FileNotFoundError:
        pass


def clear_agent_marks(agent):
    """X3: a helper that stops leaves no running mark behind (its after-checks may never have run)."""
    for name in bash_calls_running():
        path = os.path.join(running_dir(), name)
        try:
            with open(path) as f:
                owner = json.load(f).get("agent")
        except (OSError, ValueError, AttributeError):
            continue  # unreadable: keep it (fail closed: the move step waits, then goes to Jackson)
        if agent and owner == agent:
            clear_running(name)


def safe_name(call):
    """The call id as a file name: letters, digits, '_' and '-' kept, anything else changed to '_'."""
    return "".join(c if c.isalnum() or c in "_-" else "_" for c in call)[:200] or "_"


def bash_calls_running():
    """The ids of runner Bash calls that have a "running" mark (their before is taken, their after not yet done)."""
    d = running_dir()
    return sorted(os.listdir(d)) if os.path.isdir(d) else []


HOOK_CUTOFF_SECONDS = 600  # a command hook is cancelled at 600 s with no decision (hooks.md:414, :877)
POLL_SECONDS = 0.1  # (mine) how often a wait looks again


def moving_dir():
    """Where copilot_check.py's move step keeps its mark while it writes into checks/copilot-runs/ (Jackson, 2026-11-07:
    "Stage, then move in"). Inside the watcher's state folder."""
    return os.path.join(os.environ.get("TRAIN_WATCH_DIR") or default_state_dir(), "copilot-moving")


def process_alive(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def copilot_moving():
    """Move marks now held. X3: a mark named <run>-<pid> whose process is gone (a killed Copilot step) is removed."""
    d = moving_dir()
    names = sorted(os.listdir(d)) if os.path.isdir(d) else []
    live = []
    for name in names:
        tail = name.rsplit("-", 1)[-1]
        if tail.isdigit() and not process_alive(int(tail)):
            try:
                os.remove(os.path.join(d, name))
            except OSError:
                live.append(name)  # cannot remove it: keep waiting on it (fail closed)
            continue
        live.append(name)
    return live


def wait_limits():
    """{"runner_wait_seconds", "move_wait_seconds"} from the measured-times file (TRAIN_WAITS, default
    tools/train_waits.json; Jackson, 2026-11-07: "Set it from data"). Missing, unreadable or not under the hook cutoff:
    ValueError, so every wait fails closed until the times are measured."""
    path = os.environ.get("TRAIN_WAITS") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "train_waits.json")
    try:
        with open(path) as f:
            limits = json.load(f)
    except (OSError, ValueError) as exc:
        raise ValueError("the wait limits are not set (%s: %s); measure them first (task_plan.md M1)" % (path, exc))
    for k in ("runner_wait_seconds", "move_wait_seconds"):
        v = limits.get(k) if isinstance(limits, dict) else None
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not 0 < v < HOOK_CUTOFF_SECONDS:
            raise ValueError("the wait limit %s in %s must be a number above 0 and below the %d-second hook cutoff, "
                             "got %r" % (k, path, HOOK_CUTOFF_SECONDS, v))
    return limits


def wait_for_move_step(call, agent=None):
    """Runner side of "Copilot waits": the running mark is already set. If a move step is under way, step back (clear the
    mark), wait for it to end, then set the mark again and look once more. Returns None, or the block text on run-out."""
    while copilot_moving():
        clear_running(call)
        limit = wait_limits()["runner_wait_seconds"]
        end = time.monotonic() + limit
        while copilot_moving():
            if time.monotonic() >= end:
                return ("BLOCKED wait: Copilot's move step did not finish within %s seconds; the run stops and goes to "
                        "Jackson" % limit)
            time.sleep(POLL_SECONDS)
        mark_running(call, agent)
    return None


def keep_fingerprint(st, call, fp, limit=20):
    """Saved in the state, keyed by the call. Oldest dropped past the limit (a call that never finished leaves one)."""
    st["fingerprints"][call] = fp
    while len(st["fingerprints"]) > limit:
        del st["fingerprints"][next(iter(st["fingerprints"]))]


def ledger_changed(before, now_path):
    """True if the run log lost bytes or changed any of its earlier bytes (growing is fine)."""
    if before is None:
        return False
    if not os.path.exists(now_path):
        return True
    with open(now_path, "rb") as f:
        head = f.read(before["size"])
    return len(head) < before["size"] or hashlib.sha256(head).hexdigest() != before["sha"]


def changed_names(before, after):
    old, new = before["files"], after["files"]
    names = [p for p in set(old) | set(new) if old.get(p) != new.get(p)]
    if ledger_changed(before["ledger"], before["ledger_path"]):
        names.append(before["ledger_path"])
    return sorted(names)


def locked_change(payload, st):
    """Block text if the locked places changed during this Bash call, else None. Uses up the saved 'before'."""
    call = call_key(payload)
    before = st["fingerprints"].pop(call, None)
    try:
        if before is None:
            raise ValueError("no locked-file fingerprint was saved before this Bash call, so the locked files cannot be compared")
        names = changed_names(before, take_fingerprint())
    finally:
        clear_running(call)  # the after is done (or failed closed): the call no longer holds the move step back
    if not names:
        return None
    return "BLOCKED locked-file change: %s; the run stops and goes to Jackson; restore the files from the backup before anything else" % ", ".join(names)


def drift_reason(tool_input, payload):
    cwd = payload.get("cwd")
    paths = paths_in(tool_input)
    if not paths:
        return None
    locked = locked_reason(tool_input, payload)
    if locked:
        return locked
    roots = allowed_roots(payload, payload.get("tool_name"))
    if not roots:
        raise ValueError("TRAIN_ALLOWED_ROOTS is not set and the hook input has no absolute cwd, so the path %r "
                         "cannot be checked" % paths[0])
    for raw in paths:
        p = resolve_path(raw, cwd)
        if not any(inside(p, r) for r in roots):
            return "BLOCKED drift: %s is outside the allowed roots (%s); stay inside your task's folders" % (
                raw, ", ".join(roots))
    return None


def decide_pre(payload, st):
    tool = payload.get("tool_name")
    if not isinstance(tool, str) or not tool:
        raise ValueError("PreToolUse event has no tool_name")
    cap = max_calls()
    tool_input = payload.get("tool_input", {})
    st["calls"] += 1
    h = input_hash(tool, tool_input)
    changing = tool in CHANGING_TOOLS
    seen = st["seen"] if changing else st["seen_ro"]
    seen[h] = seen.get(h, 0) + 1
    if not changing:
        st["ro_paths"][h] = [resolve_path(x, payload.get("cwd")) for x in paths_in(tool_input)]
    if seen[h] >= LOOP_LIMIT:
        return "block", "BLOCKED loop: %s repeated %d times; try a different approach" % (tool, LOOP_LIMIT)
    if st["calls"] > cap:
        return "block", "BLOCKED waste: %d tool calls, cap is %d; stop and hand back what you have" % (
            st["calls"], cap)
    drift = drift_reason(tool_input, payload)
    if drift:
        return "block", drift
    if tool == "Bash":
        call = call_key(payload)
        mark_running(call, payload.get("agent_id"))  # before the fingerprint, so a move step that starts now waits for this call
        try:
            waited = wait_for_move_step(call, payload.get("agent_id"))
            if waited:
                return "block", waited
            keep_fingerprint(st, call, take_fingerprint())
        except Exception:
            clear_running(call)
            raise
    if changing:
        named = {resolve_path(x, payload.get("cwd")) for x in paths_in(tool_input)}
        for k in [k for k, v in st["ro_paths"].items() if named & set(v)]:  # same-file change (Jackson, 2026-11-06)
            st["seen_ro"].pop(k, None)
            del st["ro_paths"][k]
    return "allow", "call %d of %d" % (st["calls"], cap)


def decide_post(payload, st):
    """The 'after' of the Bash check. Only Bash calls get here (process() ignores the other tools)."""
    changed = locked_change(payload, st)
    if changed:
        return "block", changed
    return "allow", "no locked file changed"


def decide_failure(payload, st):
    st["failures"] += 1
    n = st["failures"]
    err = str(payload.get("error", ""))[:200]
    reason = "%d tool failures so far; last: %s %s" % (n, payload.get("tool_name"), err)
    if payload.get("tool_name") == "Bash":
        changed = locked_change(payload, st)
        if changed:
            return "block", changed
    return ("failing" if n >= FAILING_AT else "counted"), reason


def decide_stop(payload, st):
    clear_agent_marks(payload.get("agent_id"))  # X3
    if st["calls"] == 0:
        if st["stop_blocks"] < STOP_BLOCK_CAP:
            st["stop_blocks"] += 1
            return "block", ("BLOCKED skipped steps: you made 0 tool calls. Do the work with tools (read the "
                             "sources, run the checks) before you report.")
        return "allow-at-cap", "0 tool calls but the stop-block cap (%d) is reached; allowing" % STOP_BLOCK_CAP
    return "allow", "%d tool calls made" % st["calls"]


DECIDERS = {"PreToolUse": decide_pre, "PostToolUse": decide_post, "PostToolUseFailure": decide_failure, "SubagentStop": decide_stop}


def process(payload):
    """Returns (event, decision, reason). Counting and the ledger line happen under one lock per helper."""
    event = payload.get("hook_event_name")
    if not isinstance(event, str) or not event:
        raise ValueError("input has no hook_event_name")
    if event not in DECIDERS or (event == "PostToolUse" and payload.get("tool_name") != "Bash"):
        append_ledger(payload, event, "ignored", "event is not watched")
        return event, "ignored", "event is not watched"
    if event == "PreToolUse" and payload.get("tool_name") in EXEMPT_TOOLS:
        # R1-61: handing back must get through whatever is wrong with the state, the ledger or the settings.
        reason = "handing back is never blocked"
        try:
            append_ledger(payload, event, "allow", reason)
        except Exception as exc:  # not silent: say it, but let the report through
            sys.stderr.write("watcher error (handback allowed): %s: %s\n" % (type(exc).__name__, exc))
        return event, "allow", reason
    state_dir = os.environ.get("TRAIN_WATCH_DIR") or default_state_dir()
    os.makedirs(state_dir, exist_ok=True)
    key = state_key(payload)
    lock = os.open(os.path.join(state_dir, key + ".lock"), os.O_WRONLY | os.O_CREAT, 0o644)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX)
        path = os.path.join(state_dir, key + ".json")
        st = load_state(path)
        decision, reason = DECIDERS[event](payload, st)
        save_state_or_say(path, st)
        append_ledger(payload, event, decision, reason)
    finally:
        os.close(lock)
    return event, decision, reason


def emit(event, decision, reason):
    """Turn a decision into the hook's output. Returns the exit code."""
    if decision == "block" and event in ("PreToolUse", "PostToolUse", "PostToolUseFailure"):
        sys.stderr.write(reason + "\n")
        return 2
    if decision == "block" and event == "SubagentStop":
        sys.stdout.write(json.dumps({"decision": "block", "reason": reason}) + "\n")
    return 0


def error_stop_may_block(payload):
    """G45: the error stop-block has its own count, kept in its own file so a damaged state file cannot hide it.
    Same cap as the zero-call stop-block (STOP_BLOCK_CAP). If the count cannot be read or saved, block (fail closed)."""
    try:
        state_dir = os.environ.get("TRAIN_WATCH_DIR") or default_state_dir()
        os.makedirs(state_dir, exist_ok=True)
        path = os.path.join(state_dir, state_key(payload) + ".errstops")
        try:
            with open(path) as f:
                n = int(f.read().strip())
        except (OSError, ValueError):
            n = 0
        if n >= STOP_BLOCK_CAP:
            return False
        with open(path, "w") as f:
            f.write(str(n + 1))
        return True
    except Exception as exc:
        sys.stderr.write("watcher error (error-stop count not kept): %s: %s\n" % (type(exc).__name__, exc))
        return True


def record_error(payload, event, reason):
    """Try the ledger; if it fails, say so in plain text on stderr so the error is not lost."""
    try:
        append_ledger(payload if isinstance(payload, dict) else {}, event, "error", reason)
    except Exception as exc:
        sys.stderr.write("watcher error (ledger not written: %s: %s): %s\n" % (type(exc).__name__, exc, reason))


def main():
    payload, event = {}, None
    try:
        payload = json.loads(sys.stdin.read())
        if not isinstance(payload, dict):
            raise ValueError("input is not a JSON object")
        event = payload.get("hook_event_name")
        return emit(*process(payload))
    except Exception as exc:  # fail closed: say why
        label = "BLOCKED watcher error" if event in (None, "PreToolUse") else "watcher error"
        reason = "%s: %s: %s" % (label, type(exc).__name__, exc)
        record_error(payload, event, reason)
        if event == "SubagentStop":
            if error_stop_may_block(payload):
                sys.stdout.write(json.dumps({"decision": "block", "reason": reason}) + "\n")
            return 0
        sys.stderr.write(reason + "\n")
        return 2


if __name__ == "__main__":
    sys.exit(main())
