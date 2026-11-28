#!/usr/bin/env python3
"""Counts for root-fix-plan-2026-11-04.md (version 3).
Usage: python3 -I count-reconcile-and-complaints.py DRAFT.md [--json]
Checks: (1) doubt findings 1-30 each have a row in B1a; (2) the 21 flagged claim ids each have a row in B1b;
(3) the 9 pointer rows are in B1c; (4) every version-one finding id is a source item of a B1c or B1d row and exists in the
version one receipts; (5) class counts of the B1 tables; (6) the 30 rows of B6 and their class counts."""
import re, sys, json, collections, os
W = "/Users/andre.richardson/Documents/jackson-richards"
def sect(lines, start_rx, end_rx):
    out, on = [], False
    for l in lines:
        if re.match(start_rx, l):
            on = True; continue
        if on and re.match(end_rx, l): break
        if on: out.append(l)
    return out
def rows(block):
    r = []
    for l in block:
        if l.startswith("|") and not re.match(r"\|\s*:?-", l):
            r.append([c.strip() for c in l.strip().strip("|").split("|")])
    return r
def v1_ids():
    ids = set()
    d = open(W + "/checks/2026-11-04-root-fix-plan-doubt.md", encoding="utf-8").read().split("\n")
    for x in d:
        m = re.match(r"### (\d+)\.", x)
        if m: ids.add("D" + m.group(1))
    a = open(W + "/checks/2026-11-04-root-fix-plan-atlas.md", encoding="utf-8").read().split("\n")
    for x in a:
        m = re.match(r"(\d+)\. ", x)
        if m: ids.add("A" + m.group(1))
    g = open(W + "/checks/2026-11-04-root-fix-plan-glean.md", encoding="utf-8").read().split("\n")
    sec = None
    for x in g:
        if x.startswith("## Would change"): sec = "Gw"
        elif x.startswith("## Costly"): sec = "Gc"
        elif x.startswith("## Minor"): sec = "Gm"
        m = re.match(r"(\d+)\. ", x)
        if m and sec: ids.add(sec + m.group(1))
    c = json.load(open(W + "/checks/2026-11-04-root-fix-plan-claims.json", encoding="utf-8"))
    for cl in c["claims"]:
        ids.add(cl["id"])
    return ids
def main(path):
    L = open(path, encoding="utf-8").read().split("\n")
    out = {}
    a = rows(sect(L, r"### B1a\.", r"### B1b\."))
    out["B1a_rows"] = sorted(int(r[0]) for r in a if re.fullmatch(r"\d+", r[0]))
    out["B1a_missing"] = sorted(set(range(1, 31)) - set(out["B1a_rows"]))
    out["B1a_class"] = dict(collections.Counter(r[2] for r in a if re.fullmatch(r"\d+", r[0])))
    need_c = "C03 C12 C22 C23 C29 C33 C41 C62 C71 C80 C86 C98 C99 C104 C108 C110 C111 C112 C113 C119 C123".split()
    b = rows(sect(L, r"### B1b\.", r"### B1c\."))
    got_c = [r[0] for r in b if re.fullmatch(r"C\d+", r[0])]
    out["B1b_missing"] = sorted(set(need_c) - set(got_c)); out["B1b_n"] = len(got_c)
    out["B1b_class"] = dict(collections.Counter(r[2] for r in b if re.fullmatch(r"C\d+", r[0])))
    c = rows(sect(L, r"### B1c\.", r"### B1d\."))
    c = [r for r in c if re.fullmatch(r"R\d+", r[0])]
    need_r = "R04 R10 R12 R14 R18 R26 R33 R39 R40".split()
    out["B1c_missing"] = sorted(set(need_r) - {r[0] for r in c}); out["B1c_n"] = len(c)
    d = rows(sect(L, r"### B1d\.", r"## B2\."))
    d = [r for r in d if re.fullmatch(r"R\d+", r[0])]
    out["B1d_n"] = len(d)
    allr = {r[0] for r in c} | {r[0] for r in d}
    out["v2_rows_total"] = len(allr)
    out["v2_rows_missing"] = sorted({"R%02d" % i for i in range(1, 42)} - allr)
    cls_d = collections.Counter(r[3] for r in d)
    cls_c = collections.Counter(r[3] for r in c)
    out["B1cd_class"] = dict(cls_c + cls_d)
    seen = set()
    for r in c: seen |= set(re.findall(r"\b(?:D\d+|A\d+|Gw\d+|Gc\d+|Gm\d+|C\d\d)\b", r[2]))
    for r in d: seen |= set(re.findall(r"\b(?:D\d+|A\d+|Gw\d+|Gc\d+|Gm\d+|C\d\d)\b", r[2]))
    have = v1_ids()
    need_v1 = ({"D%d" % i for i in range(1, 22)} | {"A%d" % i for i in range(1, 9)} | {"Gw%d" % i for i in range(1, 7)}
               | {"Gc%d" % i for i in range(1, 5)} | {"Gm%d" % i for i in range(1, 4)}
               | set("C04 C05 C07 C09 C10 C13 C15 C18 C21 C24 C28 C37 C39 C40 C41 C43 C44 C48 C51 C53 C58 C61 C69 C72 C74 C76 C82 C83 C84".split()))
    out["v1_required"] = len(need_v1); out["v1_present"] = len(need_v1 & seen)
    out["v1_missing"] = sorted(need_v1 - seen)
    out["v1_ids_not_in_receipts"] = sorted(seen - have)
    b6 = rows(sect(L, r"## B6\.", r"## B7\."))
    b6 = [r for r in b6 if re.fullmatch(r"\d+", r[0])]
    out["B6_rows"] = len(b6); out["B6_numbers_ok"] = [int(r[0]) for r in b6] == list(range(1, 31))
    out["B6_class"] = dict(collections.Counter(r[-1] for r in b6))
    return out
def words(n):
    return {0: "None", 5: "Five", 9: "Nine", 16: "Sixteen"}.get(n, str(n))
if __name__ == "__main__":
    o = main(sys.argv[1])
    if "--json" in sys.argv:
        print(json.dumps(o))
    else:
        for k, v in o.items(): print(k, "=", v)
