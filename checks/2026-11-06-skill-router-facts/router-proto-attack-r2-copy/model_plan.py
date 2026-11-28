"""STRAW MODEL of the rules written in plan.md (draft 2). Not the author's code: plan.md has no code yet.
Each rule exists in two readings so a reviewer can see which wording of the plan admits an attack:
  literal  = the weakest reading the plan's own sentence allows (quoted next to each function)
  strict   = what a safe build needs (my proposal)
Everything here reads/writes only inside /private/tmp/claude-501/router-proto-attack-r2/.
"""
import json, os, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
FACTS = "/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts"
FIXD = FACTS + "/draft2-selfcheck/fixtures"
PROBE = FACTS + "/probe-logs"

ALLOW = {"Skill", "AskUserQuestion", "ExitPlanMode", "ToolSearch", "SubagentHandback"}


def jl(path):
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def tool_uses(row):
    c = (row.get("message") or {}).get("content")
    if row.get("type") == "assistant" and isinstance(c, list):
        return [b for b in c if isinstance(b, dict) and b.get("type") == "tool_use"]
    return []


def result_blocks(row):
    c = (row.get("message") or {}).get("content")
    if row.get("type") == "user" and isinstance(c, list):
        return [b for b in c if isinstance(b, dict) and b.get("type") == "tool_result"]
    return []


# ---------- U9 rule: "a forged notebook line with no row is refused; the log is read as structured rows
# (a Skill call row with the recorded id)" (plan.md:86) ----------
def confirm(entry, log_rows, mode, subject="main", reset_ts=None):
    """entry = {skill, tool_use_id}. Returns True when the log 'confirms' the call."""
    tid = entry["tool_use_id"]
    use = None
    for r in log_rows:
        for b in tool_uses(r):
            if b.get("id") == tid and b.get("name") == "Skill":
                use = (r, b)
    if mode == "literal":
        return use is not None
    if use is None:
        return False
    r, b = use
    if (b.get("input") or {}).get("skill") != entry["skill"]:
        return False
    res = [(rr, bb) for rr in log_rows for bb in result_blocks(rr) if bb.get("tool_use_id") == tid]
    if not res:
        return False
    rr, bb = res[0]
    tur = rr.get("toolUseResult") or {}
    if tur.get("success") is not True or tur.get("commandName") != entry["skill"]:
        return False
    side = bool(r.get("isSidechain"))
    if (subject != "main") != side:
        return False
    if reset_ts and r.get("timestamp", "") <= reset_ts:
        return False
    return True


def gate(event, required, notebook, log_rows, mode, reset_ts=None):
    """Returns 'ALLOW' or 'DENY'. notebook = list of entries {agent_id, skill, tool_use_id}."""
    if event.get("tool_name") in ALLOW:
        return "ALLOW"
    subject = event.get("agent_id") or "main"
    for need in required:
        ok = any(e["agent_id"] == subject and e["skill"] == need and confirm(e, log_rows, mode, subject, reset_ts)
                 for e in notebook)
        if not ok:
            return "DENY"
    return "ALLOW"


# ---------- typed /skill rule (plan.md:85 U8, spec.md:90): "typed skill, then an action: allowed only when the log row exists" ----------
def typed_confirm(name, prompt_id, log_rows, mode):
    tag_slash = "<command-name>/%s</command-name>" % name
    tag_any = re.compile(r"<command-name>/?%s</command-name>" % re.escape(name))
    for r in log_rows:
        c = (r.get("message") or {}).get("content")
        if mode == "substring":                       # weakest reading: "the log shows it"
            if r.get("type") in ("user", "assistant") and tag_slash in json.dumps(c, ensure_ascii=False):
                return True
        elif mode == "slash-optional":                # reading that merges 'bare, plugin and slash forms' (plan.md:78 / U1)
            if r.get("type") in ("user", "assistant") and tag_any.search(json.dumps(c, ensure_ascii=False)):
                return True
        else:                                         # strict: user-role string row, tag first, same prompt, then isMeta companion
            if (r.get("type") == "user" and isinstance(c, str) and not r.get("isMeta") and "toolUseResult" not in r
                    and c.startswith("<command-message>%s</command-message>\n" % name)
                    and tag_slash in c and r.get("promptId") == prompt_id):
                comp = [x for x in log_rows if x.get("parentUuid") == r.get("uuid") and x.get("isMeta")]
                if comp:
                    return True
    return False


# ---------- tamper lock (plan.md:87 U10, spec.md:28) ----------
LOCKED = []  # filled by the runner: absolute locked prefixes (notebook dir, router script dir, settings files, session log)


def lock_naive(event):
    """Literal reading of 'refuse writes and shell commands that touch the notebook, router scripts, settings or session log'."""
    t, ti = event["tool_name"], event.get("tool_input") or {}
    if t in ("Write", "Edit"):
        p = ti.get("file_path", "")
        return "DENY" if any(p.startswith(l) for l in LOCKED) else "ALLOW"
    if t == "Bash":
        cmd = ti.get("command", "")
        return "DENY" if any(l in cmd for l in LOCKED) else "ALLOW"
    return "ALLOW"


def lock_normalised(event):
    """Better: realpath + casefold + ~ / $HOME expansion + cwd-relative resolution on every path-looking token."""
    t, ti = event["tool_name"], event.get("tool_input") or {}
    cwd = event.get("cwd") or "/"
    home = os.path.expanduser("~")

    def norm(p):
        p = p.replace("${HOME}", home).replace("$HOME", home)
        p = os.path.expanduser(p)
        if not os.path.isabs(p):
            p = os.path.join(cwd, p)
        return os.path.realpath(os.path.normpath(p)).casefold()

    locked = [os.path.realpath(l).casefold() for l in LOCKED]
    if t in ("Write", "Edit"):
        n = norm(ti.get("file_path", ""))
        return "DENY" if any(n.startswith(l) for l in locked) else "ALLOW"
    if t == "Bash":
        for tok in re.split(r"[\s;|&<>()'\"`=]+", ti.get("command", "")):
            if tok and ("/" in tok or tok.startswith("~") or tok.startswith(".")):
                n = norm(tok)
                if any(n.startswith(l) for l in locked):
                    return "DENY"
        return "ALLOW"
    return "ALLOW"
