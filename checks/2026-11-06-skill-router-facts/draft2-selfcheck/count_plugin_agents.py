"""Count agent files (read-only) in the installed plugin folders and say how many name a tools list without Skill.
Why: the router gives helpers the Skill tool only for Battery's 11 helper files; other helpers have no settled answer
(round-1 finding C-B4). This counts how many there are so the open question carries a number.
By hand:  python3 -I count_plugin_agents.py
"""
import glob, json, os, re, sys

HOME = os.path.expanduser("~")
ROOTS = []
inst = json.load(open(HOME + "/.claude/plugins/installed_plugins.json"))
for name, entries in inst["plugins"].items():
    for e in entries:
        ROOTS.append((name, e["installPath"]))
RPM = HOME + "/Library/Application Support/Claude/local-agent-mode-sessions"
for p in glob.glob(RPM + "/*/*/rpm/plugin_*"):
    ROOTS.append(("rpm:" + os.path.basename(p), p))

def tools_line(path):
    head = open(path, encoding="utf-8", errors="replace").read(3000)
    m = re.match(r"---\n(.*?)\n---", head, re.S)
    if not m:
        return "NOFRONT"
    t = re.search(r"^tools:\s*(.*)$", m.group(1), re.M)
    return t.group(1).strip() if t else "ALL"

total = no_skill = all_tools = 0
for label, root in ROOTS:
    files = glob.glob(root + "/agents/*.md")
    if not files:
        continue
    n_ns = n_all = 0
    for f in files:
        t = tools_line(f)
        if t in ("ALL", "NOFRONT", "*"):
            n_all += 1
        elif "Skill" not in t:
            n_ns += 1
    print("%-60s agents=%3d  tools_list_without_Skill=%3d  no_tools_line_or_all=%3d" % (label[:60], len(files), n_ns, n_all))
    total += len(files); no_skill += n_ns; all_tools += n_all
print("TOTAL agents=%d tools_list_without_Skill=%d no_tools_line_or_all=%d" % (total, no_skill, all_tools))
sys.exit(0)
