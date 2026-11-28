"""The watcher: a hook script that catches helpers going wrong, so they do not fail in silence.

Jackson (spec US6): "if an agent is skipping steps, blocked, failing, running in a loop, wasting tokens, or drifting
from their task, the main agent must catch this". Jackson (US7): "so that agents are not failing in silence".

It reads one hook event as JSON on stdin (the shape in hooks-build/research/source/hooks.md) and keeps a small state
file per helper (agent_id) so it can count. Three events are watched:
- PreToolUse: blocks (exit 2, reason on stderr, which the helper sees as the tool's error) when the helper
  - LOOP: makes the same tool call with the same input for the 3rd time;
  - WASTE: makes more than TRAIN_MAX_CALLS tool calls (default 60);
  - DRIFT: names a file path outside TRAIN_ALLOWED_ROOTS (colon-separated; unset or empty = not checked).
  The SubagentHandback tool is never blocked or counted, so a helper can always hand its report back.
- PostToolUseFailure: counts failures; the 3rd is recorded as "failing" in the ledger. It never blocks.
- SubagentStop: blocks (JSON, exit 0) a helper that stops after 0 tool calls (skipped its steps). It blocks at most
  twice per helper, which stays under Claude Code's cap of 8 blocks.

Every decision appends one JSON line to the ledger (TRAIN_LEDGER, default <workspace>/checks/train-ledger.jsonl).
State lives in TRAIN_WATCH_DIR (default <workspace>/checks/train-watch/).

Fail closed: if the watcher itself breaks (bad input, unreadable state, bad setting, ledger cannot be written), it says
why on stderr and exits 2 on PreToolUse; on SubagentStop it prints the block JSON; on other events it exits 2 so the
reason reaches Claude. Known gap: DRIFT checks the path fields of the tool input (file_path, path, notebook_path,
paths, file_paths), not paths typed inside a Bash command.

Not installed anywhere by this file. Run: python3 -I tools/train_watcher.py < hook.json"""
import datetime
import fcntl
import hashlib
import json
import os
import re
import sys

LOOP_LIMIT = 3          # same tool + same input seen this many times => blocked
DEFAULT_MAX_CALLS = 60  # tool calls per helper before WASTE blocks
STOP_BLOCK_CAP = 2      # SubagentStop blocks per helper (Claude Code's own cap is 8)
FAILING_AT = 3          # tool failures per helper before it is recorded as failing
EXEMPT_TOOL = "SubagentHandback"
PATH_KEYS = ("file_path", "path", "notebook_path", "paths", "file_paths")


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


def allowed_roots():
    raw = os.environ.get("TRAIN_ALLOWED_ROOTS", "")
    return [os.path.realpath(os.path.expanduser(r)) for r in raw.split(":") if r]


def state_key(payload):
    """Safe file name for this helper. The main session has no agent_id, so it is tracked by session_id."""
    agent = payload.get("agent_id")
    ident = agent if isinstance(agent, str) and agent else "main-" + str(payload.get("session_id"))
    if re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9_.-]{0,99}", ident) and ".." not in ident:
        return ident
    return "x-" + hashlib.sha256(ident.encode()).hexdigest()[:24]


def new_state():
    return {"calls": 0, "seen": {}, "failures": 0, "stop_blocks": 0}


def load_state(path):
    if not os.path.exists(path):
        return new_state()
    with open(path) as f:
        st = json.load(f)
    if not isinstance(st, dict) or not all(k in st for k in new_state()):
        raise ValueError("state file %s is not a watcher state" % path)
    return st


def save_state(path, st):
    tmp = path + ".tmp%d" % os.getpid()
    with open(tmp, "w") as f:
        json.dump(st, f)
    os.replace(tmp, path)


# Jackson, 2026-11-05: "Add next-step field". What happens after each decision that is not a plain allow.
NEXT_STEPS = {
    ("PreToolUse", "block"): "call refused; the helper gets the reason as the tool's error and must change course",
    ("SubagentStop", "block"): "stop refused; the helper is sent back to work with the reason",
    ("PostToolUseFailure", "failing"): "the main agent reads this row when the helper returns and corrects it",
    ("SubagentStop", "allow-at-cap"): "stop allowed at the block cap; the main agent must check the helper's work",
}


def next_step(event, decision, reason):
    if decision == "error":
        return "action refused; the error goes to the helper and the main agent"
    if event == "SubagentStop" and decision == "allow" and "cap" in reason:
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


def drift_reason(tool_input, cwd):
    roots = allowed_roots()
    if not roots:
        return None
    for raw in paths_in(tool_input):
        p = os.path.expanduser(raw)
        if not os.path.isabs(p):
            p = os.path.join(cwd or os.getcwd(), p)
        p = os.path.realpath(p)
        if not any(inside(p, r) for r in roots):
            return "BLOCKED drift: %s is outside the allowed roots (%s); stay inside your task's folders" % (
                raw, ", ".join(roots))
    return None


def decide_pre(payload, st):
    tool = payload.get("tool_name")
    if not isinstance(tool, str) or not tool:
        raise ValueError("PreToolUse event has no tool_name")
    if tool == EXEMPT_TOOL:
        return "allow", "handing back is never blocked"
    cap = max_calls()
    tool_input = payload.get("tool_input", {})
    st["calls"] += 1
    h = input_hash(tool, tool_input)
    st["seen"][h] = st["seen"].get(h, 0) + 1
    if st["seen"][h] >= LOOP_LIMIT:
        return "block", "BLOCKED loop: %s repeated %d times; try a different approach" % (tool, LOOP_LIMIT)
    if st["calls"] > cap:
        return "block", "BLOCKED waste: %d tool calls, cap is %d; stop and hand back what you have" % (
            st["calls"], cap)
    drift = drift_reason(tool_input, payload.get("cwd"))
    if drift:
        return "block", drift
    return "allow", "call %d of %d" % (st["calls"], cap)


def decide_failure(payload, st):
    st["failures"] += 1
    n = st["failures"]
    err = str(payload.get("error", ""))[:200]
    reason = "%d tool failures so far; last: %s %s" % (n, payload.get("tool_name"), err)
    return ("failing" if n >= FAILING_AT else "counted"), reason


def decide_stop(payload, st):
    if st["calls"] == 0:
        if st["stop_blocks"] < STOP_BLOCK_CAP:
            st["stop_blocks"] += 1
            return "block", ("BLOCKED skipped steps: you made 0 tool calls. Do the work with tools (read the "
                             "sources, run the checks) before you report.")
        return "allow", "0 tool calls but the stop-block cap (%d) is reached; allowing" % STOP_BLOCK_CAP
    return "allow", "%d tool calls made" % st["calls"]


DECIDERS = {"PreToolUse": decide_pre, "PostToolUseFailure": decide_failure, "SubagentStop": decide_stop}


def process(payload):
    """Returns (event, decision, reason). Counting and the ledger line happen under one lock per helper."""
    event = payload.get("hook_event_name")
    if not isinstance(event, str) or not event:
        raise ValueError("input has no hook_event_name")
    if event not in DECIDERS:
        append_ledger(payload, event, "ignored", "event is not watched")
        return event, "ignored", "event is not watched"
    state_dir = os.environ.get("TRAIN_WATCH_DIR") or default_state_dir()
    os.makedirs(state_dir, exist_ok=True)
    key = state_key(payload)
    lock = os.open(os.path.join(state_dir, key + ".lock"), os.O_WRONLY | os.O_CREAT, 0o644)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX)
        path = os.path.join(state_dir, key + ".json")
        st = load_state(path)
        decision, reason = DECIDERS[event](payload, st)
        save_state(path, st)
        append_ledger(payload, event, decision, reason)
    finally:
        os.close(lock)
    return event, decision, reason


def emit(event, decision, reason):
    """Turn a decision into the hook's output. Returns the exit code."""
    if decision == "block" and event == "PreToolUse":
        sys.stderr.write(reason + "\n")
        return 2
    if decision == "block" and event == "SubagentStop":
        sys.stdout.write(json.dumps({"decision": "block", "reason": reason}) + "\n")
    return 0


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
        try:
            append_ledger(payload if isinstance(payload, dict) else {}, event, "error", reason)
        except Exception:
            pass
        if event == "SubagentStop":
            sys.stdout.write(json.dumps({"decision": "block", "reason": reason}) + "\n")
            return 0
        sys.stderr.write(reason + "\n")
        return 2


if __name__ == "__main__":
    sys.exit(main())
