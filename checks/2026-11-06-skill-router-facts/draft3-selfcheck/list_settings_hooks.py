"""Print every check (hook) in ~/.claude/settings.json: event, matcher, type, a short command, timeout and onFailure; read only.

Why: round 2 found plan facts written from a settings file that had since lost its rubrix checks (B/AGENTS.md:115, "Rubrix is retired";
R:323). Facts about his settings must come from a read made in the same session as the draft.
By hand:  python3 -I list_settings_hooks.py [settings.json]
"""
import json
import os
import sys


def short(cmd):
    cmd = cmd.replace(os.path.expanduser("~"), "~")
    return cmd if len(cmd) <= 150 else cmd[:147] + "..."


def rows(settings):
    out = []
    for event, groups in settings.get("hooks", {}).items():
        for g in groups:
            for h in g.get("hooks", []):
                out.append((event, g.get("matcher", "(none)"), h.get("type"), short(h.get("command", "")), h.get("timeout", "none"), h.get("onFailure", "none")))
    return out


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/.claude/settings.json")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    settings = json.loads(text)
    print("event | matcher | type | command | timeout | onFailure")
    for r in rows(settings):
        print(" | ".join(str(x) for x in r))
    print("hook entries:", len(rows(settings)), " lines mentioning rubrix:", sum(1 for ln in text.split("\n") if "rubrix" in ln.lower()))
    print("top-level keys:", ", ".join(settings.keys()))
    print("permissions.deny present:", "deny" in settings.get("permissions", {}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
