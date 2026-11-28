"""Copy the few rows of two saved Claude Code chat logs that show a skill being called into small fixture files (read-only on the logs).
Why: the router must confirm each skill call in the session's own log (Jackson, 2026-11-06 "Both", R:296); the logs live under
~/.claude/projects, so the rows the tests need are saved here instead of only there (B/AGENTS.md:71 item 8).
By hand:  python3 -I extract_fixtures.py
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LOGS = "/Users/andre.richardson/.claude/projects/-private-tmp-claude-501-router-probe-proj/"
JOBS = [
    ("04ec40c1-84ae-4bd9-b600-233e469c2ac0.jsonl", "session-log-skill-call.jsonl", "agent call: tool_use Skill row and its tool_result row"),
    ("6352b754-9886-47d3-98bf-fb885da720e3.jsonl", "session-log-typed-skill.jsonl", "typed /skill: the command row and the skill text row"),
]


def wanted(row, kind):
    msg = row.get("message") if isinstance(row.get("message"), dict) else {}
    content = msg.get("content")
    if kind.startswith("agent"):
        if row.get("type") not in ("assistant", "user") or not isinstance(content, list):
            return False
        return any((b.get("type") == "tool_use" and b.get("name") == "Skill") or
                   (b.get("type") == "tool_result" and b.get("tool_use_id") == "toolu_018HW4KumEcVy59Vmhe3D1wj") for b in content)
    if row.get("type") != "user":
        return False
    text = content if isinstance(content, str) else json.dumps(content)
    return "<command-name>" in text or "Base directory for this skill" in text


def main():
    os.makedirs(os.path.join(HERE, "fixtures"), exist_ok=True)
    for src, dst, kind in JOBS:
        n = 0
        with open(os.path.join(HERE, "fixtures", dst), "w", encoding="utf-8") as out:
            for line in open(LOGS + src, encoding="utf-8"):
                if wanted(json.loads(line), kind):
                    out.write(line.rstrip("\n") + "\n")
                    n += 1
        print("%s: %d rows (%s)" % (dst, n, kind))
    return 0


sys.exit(main())
