import os, re, json

def record_dir():
    return os.environ.get("ROUTER_RECORD_DIR", "/private/tmp/claude-501/router-proto/records")

def record_path(session_id):
    if not isinstance(session_id, str) or not re.fullmatch(r"[A-Za-z0-9._-]{1,128}", session_id) or session_id in (".", ".."):
        raise ValueError("bad session_id")
    return os.path.join(record_dir(), session_id + ".jsonl")

def read_recorded(session_id, subject):
    """Set of skills recorded for (session, subject). Missing file = empty. Corrupt/unreadable raises."""
    p = record_path(session_id)
    if not os.path.exists(p):
        return set()
    out = set()
    with open(p, encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            r = json.loads(line)
            if r["session_id"] == session_id and r["agent_id"] == subject:
                out.add(r["skill"])
    return out
