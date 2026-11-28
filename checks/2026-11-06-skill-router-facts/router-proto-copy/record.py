import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import record_path, record_dir

def append(session_id, subject, skill):
    p = record_path(session_id)
    os.makedirs(record_dir(), exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(json.dumps({"session_id": session_id, "agent_id": subject, "skill": skill}) + "\n")

def parse_skills(text):
    """Return list from frontmatter `skills:` (inline [a, b] or block '- a'). Raises on no frontmatter."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("no frontmatter")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise ValueError("unterminated frontmatter")
    fm = lines[1:end]
    for i, l in enumerate(fm):
        if l.startswith("skills:"):
            rest = l[len("skills:"):].strip()
            if rest.startswith("["):
                if not rest.endswith("]"):
                    raise ValueError("bad inline list")
                items = [s.strip().strip("'\"") for s in rest[1:-1].split(",")]
                return [s for s in items if s]
            if rest == "":
                items = []
                for l2 in fm[i + 1:]:
                    if l2.strip().startswith("- "):
                        items.append(l2.strip()[2:].strip().strip("'\""))
                    elif l2.strip() == "":
                        continue
                    else:
                        break
                return items
            raise ValueError("unsupported skills form")
    return []  # no skills key: helper preloads nothing

def find_helper_file(cwd, agent_type):
    if not isinstance(agent_type, str) or not agent_type or "/" in agent_type or agent_type.startswith("."):
        raise ValueError("bad agent_type")
    for base in (cwd, os.path.expanduser("~")):
        if not isinstance(base, str):
            continue
        p = os.path.join(base, ".claude", "agents", agent_type + ".md")
        if os.path.isfile(p):
            return p
    raise FileNotFoundError("helper file not found for " + agent_type)

def fail_closed(msg):
    print(json.dumps({"fail_closed": True, "message": "record.py could not credit preloaded skills: " + msg}))

def main():
    try:
        ev = json.loads(sys.stdin.read())
        name = ev["hook_event_name"]
        sid = ev["session_id"]
    except Exception as e:
        fail_closed("bad input: %s" % e); return 0
    try:
        if name == "PostToolUse" and ev.get("tool_name") == "Skill":
            skill = ev["tool_input"]["skill"]
            if not isinstance(skill, str) or not skill:
                raise ValueError("bad skill name")
            append(sid, ev.get("agent_id") or "main", skill)
        elif name == "SessionStart":
            p = record_path(sid)
            if os.path.exists(p):
                os.remove(p)
        elif name == "SubagentStart":
            path = find_helper_file(ev.get("cwd"), ev.get("agent_type"))
            with open(path, encoding="utf-8") as f:
                skills = parse_skills(f.read())
            for s in skills:
                append(sid, ev["agent_id"], s)
    except Exception as e:
        fail_closed("%s: %s" % (type(e).__name__, e))
    return 0

if __name__ == "__main__":
    sys.exit(main())
