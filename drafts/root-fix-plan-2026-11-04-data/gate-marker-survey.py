#!/usr/bin/env python3
"""Survey of the draft marker proposed for the launch check (not the gate itself).
A file declares itself a draft when BOTH hold:
  (1) line 1 matches  version (\\d+)      (the same pattern predraft_check.py uses at its R1 check)
  (2) one of lines 1-6 matches  ^Status:\\s*\\w+   (the same pattern predraft_check.py uses at its R2 check)
Usage: python3 -I gate-marker-survey.py ROOT_DIR   (prints one line per .md file under ROOT_DIR)"""
import os, re, sys
def marked(path):
    try:
        L = open(path, encoding="utf-8").read().split("\n")
    except (OSError, UnicodeDecodeError):
        return None
    if not L or not re.search(r"version (\d+)", L[0]):
        return False
    return any(re.match(r"Status:\s*\w+", x) for x in L[:6])
root = sys.argv[1]
n = m = 0
for dp, dn, fn in sorted(os.walk(root)):
    for f in sorted(fn):
        if f.endswith(".md"):
            p = os.path.join(dp, f)
            r = marked(p)
            n += 1
            m += 1 if r else 0
            print(("MARKED   " if r else ("UNREADABLE " if r is None else "not marked ")) + p)
print("files: %d, marked: %d" % (n, m))
