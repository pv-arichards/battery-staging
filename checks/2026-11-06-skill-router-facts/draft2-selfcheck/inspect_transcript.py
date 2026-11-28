"""Print, for one saved Claude Code chat log, every row that shows a skill being called (read-only).
Why: the router must confirm a skill call in the session's own log before it unlocks (Jackson, 2026-11-06 "Both", R:296).
This shows what such a row looks like for an agent-made call and for a typed /skill.
By hand:  python3 -I inspect_transcript.py <log file>
"""
import json, sys


def main():
    path = sys.argv[1]
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        row = json.loads(line)
        msg = row.get("message") if isinstance(row.get("message"), dict) else {}
        content = msg.get("content")
        if isinstance(content, list):
            for b in content:
                if b.get("type") == "tool_use" and b.get("name") == "Skill":
                    print("row %d type=%s tool_use Skill id=%s input=%s" % (n, row.get("type"), b.get("id"), json.dumps(b.get("input"))))
        elif isinstance(content, str) and "<command-name>" in content:
            print("row %d type=%s isMeta=%s typed-command text=%r" % (n, row.get("type"), row.get("isMeta"), content[:90]))
    return 0


sys.exit(main())
