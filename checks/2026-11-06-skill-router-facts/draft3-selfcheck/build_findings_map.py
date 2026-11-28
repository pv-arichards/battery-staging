"""Build findings-map.md: every finding in the 18 review receipts (round 1 and round 2) and where draft 3 fixes it, or why it does not apply.

Why: Jackson, 2026-11-05 (B/AGENTS.md:59, "Plans pass review in three drafts at most"): fix everything found and prove it. Each row names an
anchor text; this script looks it up in the draft (or the checking script) and writes the line number, and exits 1 if an anchor is missing, if a
finding of the master list (list_findings.py) is not covered exactly once, or if a row names a finding that does not exist, so a "fixed" claim
cannot point at nothing and no finding can be skipped.
Rows are read from findings_rows.txt: ids | STATUS | file | anchor | note   (ids look like r2/A-plan: B1,B2; r1/G-proto: G-1)
By hand:  python3 -I build_findings_map.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python3 -I hides the script's own folder
import list_findings as LF  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router/"
FILES = {"spec": OUT + "spec.md", "plan": OUT + "plan.md", "chk": HERE + "/s1_s12_check.py", "cmd": HERE + "/commands-run.txt",
         "rt": HERE + "/red-team.md", "lib": HERE + "/s_lib.py", "txt": HERE + "/s_text.py", "mut": HERE + "/mutation_tests.py"}
BLOCKING = re.compile(r"^(B\d+|R2-B\d+|C-B\d+|D-B\d+|G2?-[1-3])$")


def master():
    """Return {token: (severity, summary)} for every finding in the receipts."""
    import glob
    out = {}
    for path in sorted(glob.glob(LF.CHECKS + "/2026-11-06-skill-router-review-r*.md")):
        rnd, part = LF.receipt_name(path)
        for key, text in LF.parse(path):
            tok = key.split("/")[2]
            blocking = bool(BLOCKING.match(tok)) or (part == "B-plan" and rnd == "r1" and tok in ("1", "2", "3")) or (part == "G-proto" and rnd == "r2" and re.match(r"G2-[1-8]$", tok))
            out[key] = ("blocking" if blocking else "minor", re.sub(r"^[#*\s]*", "", text)[:80])
    return out


def parse_ids(cell):
    toks = []
    for grp in cell.split(";"):
        head, _, ids = grp.strip().partition(":")
        toks += ["%s/%s" % (head.strip(), i.strip()) for i in ids.split(",") if i.strip()]
    return toks


ROW_RE = re.compile(r"^(.*?) \| (FIXED|NA) \| ([\w-]+) \| (.*) \| ([^|]*)$")


def load_rows():
    """Read findings_rows.txt; the anchor may hold pipes (a table row), so the row is split by the status and file words and by the last pipe."""
    rows = []
    for n, ln in enumerate(open(HERE + "/findings_rows.txt", encoding="utf-8"), 1):
        if not ln.strip() or ln.startswith("#"):
            continue
        m = ROW_RE.match(ln.rstrip("\n"))
        if not m:
            print("BAD ROW at findings_rows.txt:%d" % n)
            sys.exit(1)
        anchor = m.group(4).strip().strip("|").strip()
        rows.append((n, parse_ids(m.group(1)), m.group(2), m.group(3), anchor, m.group(5).strip()))
    return rows


def locate(fkey, anchor):
    if anchor == "-":
        return "-"
    lines = open(FILES[fkey], encoding="utf-8").read().split("\n")
    for i, ln in enumerate(lines, 1):
        if anchor in ln:
            return "%s:%d" % (os.path.basename(FILES[fkey]), i)
    return None


def main():
    mast, rows, seen, bad, out = master(), load_rows(), {}, 0, []
    out += ["# Findings of rounds 1 and 2 and where draft 3 fixes each (built by build_findings_map.py)", "",
            "Sources: the 18 receipts J/checks/2026-11-06-skill-router-review-r1-*.md and r2-*.md (list_findings.py gives the master list). FIXED = the anchor text is at the line shown. NA = not applicable, with the reason.", "",
            "| Finding | Severity | What | Status | Where | Note |", "|---|---|---|---|---|---|"]
    for n, toks, status, fkey, anchor, note in rows:
        where = locate(fkey, anchor)
        if where is None:
            print("ANCHOR MISSING at findings_rows.txt:%d (%s): %r" % (n, fkey, anchor))
            bad += 1
            where = "MISSING"
        if status == "NA" and (not note or anchor != "-" and not note):
            print("NA row needs a reason at findings_rows.txt:%d" % n)
            bad += 1
        for t in toks:
            if t not in mast:
                print("UNKNOWN FINDING %s at findings_rows.txt:%d" % (t, n))
                bad += 1
            elif t in seen:
                print("DUPLICATE FINDING %s at findings_rows.txt:%d and :%d" % (t, seen[t], n))
                bad += 1
            else:
                seen[t] = n
                out.append("| %s | %s | %s | %s | %s | %s |" % (t, mast[t][0], mast[t][1].replace("|", "/"), status, where, note))
    missing = [t for t in mast if t not in seen]
    for t in missing:
        print("NOT COVERED:", t, mast[t][1])
    bad += len(missing)
    fixed = sum(1 for r in rows for _ in r[1] if r[2] == "FIXED")
    na = sum(1 for r in rows for _ in r[1] if r[2] == "NA")
    out += ["", "Totals: %d findings (%d blocking); FIXED %d, NA %d." % (len(mast), sum(1 for v in mast.values() if v[0] == "blocking"), fixed, na)]
    open(HERE + "/findings-map.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("findings", len(mast), "covered", len(seen), "problems", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
