"""List every finding in the round-1 and round-2 review receipts as a token round/part/id plus its first words; read only.

Why: Jackson, 2026-11-05 (B/AGENTS.md:59, "Plans pass review in three drafts at most"): "an agent finds all of its errors in the first round
until it finds them all. And then it corrects them". Draft 3 must show every finding fixed or not applicable; this builds the master list
that build_findings_map.py checks the map against, so a finding cannot be left out by accident.
By hand:  python3 -I list_findings.py       Prints one line per finding, then the count per receipt.
"""
import glob
import os
import re

CHECKS = "/Users/andre.richardson/Documents/jackson-richards/checks"
HEAD = re.compile(r"^(?:#{2,4}\s+|\*\*)?((?:R2-|C-|D-)?[BMm]\d+|M-S7|G2?-\d+)\b[.\s*(:)]")
NUM = re.compile(r"^(\d+)\.\s+(.*)")
SECTION = re.compile(r"^#{1,3}\s+(?:\*\*)?(BLOCKING|MINOR|Blocking|Minor)\b")


def receipt_name(path):
    m = re.match(r"2026-11-06-skill-router-review-(r\d)-(.+)\.md", os.path.basename(path))
    return m.group(1), m.group(2)


def parse(path):
    rnd, part = receipt_name(path)
    sect, out, seen = None, [], set()
    for ln in open(path, encoding="utf-8").read().split("\n"):
        sm = SECTION.match(ln)
        if sm:
            sect = sm.group(1).lower()
            continue
        if ln.startswith("## ") and not sm:
            sect = None if "Blocking" not in ln and "BLOCKING" not in ln and "Minor" not in ln and "MINOR" not in ln else sect
        m = HEAD.match(ln)
        if m:
            tok = m.group(1)
        elif sect and NUM.match(ln) and part in ("F-plan", "B-plan"):
            tok = NUM.match(ln).group(1)
        else:
            continue
        key = "%s/%s/%s" % (rnd, part, tok)
        if key not in seen:
            seen.add(key)
            out.append((key, ln.strip()[:90]))
    return out


def main():
    total = 0
    for path in sorted(glob.glob(CHECKS + "/2026-11-06-skill-router-review-r*.md")):
        items = parse(path)
        total += len(items)
        for k, t in items:
            print("%-22s %s" % (k, t))
        print("-- %s: %d findings" % (os.path.basename(path), len(items)))
    print("TOTAL", total)


if __name__ == "__main__":
    main()
