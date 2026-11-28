import sys, os, json, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import read_recorded

ALLOW = {"Skill", "AskUserQuestion", "ExitPlanMode", "ToolSearch", "SubagentHandback"}

def deny(reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
        "permissionDecision": "deny", "permissionDecisionReason": reason}}))

def main(argv=None):
    try:
        ap = argparse.ArgumentParser()
        ap.add_argument("--required", default="")
        args = ap.parse_args(argv)
        required = [s.strip() for s in args.required.split(",") if s.strip()]
        ev = json.loads(sys.stdin.read())
        tool = ev["tool_name"]
        if tool in ALLOW:
            return 0
        sid = ev["session_id"]
        subject = ev.get("agent_id") or "main"
        have = read_recorded(sid, subject)
        missing = [s for s in required if s not in have]
        if missing:
            deny("Load required skill(s) first via the Skill tool: " + ", ".join(missing))
        return 0
    except BaseException as e:  # fail closed, incl. SystemExit from argparse
        deny("router gate error (fail closed): %s: %s" % (type(e).__name__, e))
        return 0

if __name__ == "__main__":
    sys.exit(main())
