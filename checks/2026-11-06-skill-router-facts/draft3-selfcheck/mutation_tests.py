"""Prove s1_s12_check.py can fail on draft 3: make broken copies in scratch/mut, one fault each, and check the right check newly fails.

Why: "A check that cannot miss is not a check" (B/docs/specs/2026-11-03-skill-map-research/spike-charter.md:23). The draft-2 copy of this
test counted a mutant as caught whenever the expected check printed FAIL, which is trivially true when the baseline already fails; this
copy requires a baseline with no failure at all, then a failure count that rises for the expected check. The first six mutants are
the six faults a round-2 reviewer planted that the draft-2 script missed (wrong Needs, a Needs loop, a Check replaced by `true`
plus the marker, an unlisted (mine) pick, a garbage Size, an unsourced number).
By hand:  python3 -I mutation_tests.py     Exit 0 only when the baseline passes and every broken copy is caught by the expected check.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router/"
CHECK = os.path.join(HERE, "s1_s12_check.py")
LINE_RE = re.compile(r"^(S\d+): (PASS|FAIL) \((\d+) problems\)", re.M)
ORIGINAL = os.path.join(HERE, "scratch", "mut", "baseline")


def sub1(text, old, new):
    """Replace the first occurrence of old; refuse silently-missing targets so a mutant can never be a no-op."""
    if old not in text:
        raise KeyError("mutation target not found: " + old[:70])
    return text.replace(old, new, 1)


def task_line(plan, tid):
    """Return the two lines (title line and fields line) of task tid as one string."""
    m = re.search(r"^\*\*" + re.escape(tid) + r" .*\n.*$", plan, re.M)
    if not m:
        raise KeyError("task not found: " + tid)
    return m.group(0)


def edit_task(plan, tid, fn):
    block = task_line(plan, tid)
    return plan.replace(block, fn(block), 1)


def build_mutants():
    """Return a list of (name, expected check, expected text in the report or None, function (spec, plan) -> (spec, plan))."""
    return [
        ("M1 wrong Needs entry (a task that does not exist)", "S2", "does not exist", lambda s, p: (s, edit_task(p, "0.19", lambda b: sub1(b, "Needs: 0.18", "Needs: 0.99")))),
        ("M1b Needs drops the task that makes a file it reads", "S2", "Needs chain", lambda s, p: (s, edit_task(p, "0.19", lambda b: sub1(b, "Needs: 0.18", "Needs: yes")))),
        ("M2 Needs loop", "S2", "Needs loop", lambda s, p: (s, edit_task(p, "0.18", lambda b: sub1(b, "Needs: 0.13,", "Needs: 0.19, 0.13,")))),
        ("M3 Check replaced by true plus the marker", "S3", "cannot fail", lambda s, p: (s, edit_task(p, "0.1", lambda b: re.sub(r"Check: `[^`]+`", "Check: `true`", b, count=1)))),
        ("M4 pick of mine not listed under Questions", "S10", "not listed", lambda s, p: (s, sub1(p, "- **Footprint**:", "- (mine: wiring order) is an unlisted pick.\n- **Footprint**:"))),
        ("M5 garbage Size", "S8", "Size", lambda s, p: (s, edit_task(p, "0.3", lambda b: sub1(b, "Size: XS.", "Size: banana.")))),
        ("M6 number with no source", "S11", "number", lambda s, p: (s, sub1(p, "- **Footprint**:", "- This step takes about 45 minutes of work.\n- **Footprint**:"))),
        ("M7 AGENTS.md cite with no heading", "S4", "no heading", lambda s, p: (sub1(s, "B/AGENTS.md:103 (\"Small pieces\")", "B/AGENTS.md:103"), p)),
        ("M8 AGENTS.md cite under the wrong heading", "S4", "is under", lambda s, p: (sub1(s, "B/AGENTS.md:103 (\"Small pieces\")", "B/AGENTS.md:103 (\"Rubrix is retired\")"), p)),
        ("M9 altered Jackson quote", "S5", "word for word", lambda s, p: (s, sub1(p, "\"Yes, no guesses\" (R:230)", "\"Yes, some guesses\" (R:230)"))),
        ("M10 quote cited to the wrong record line", "S5", "cited line", lambda s, p: (s, sub1(p, "\"Yes, no guesses\" (R:230)", "\"Yes, no guesses\" (R:231)"))),
        ("M11 owner on a larger model", "S1", "owner", lambda s, p: (s, edit_task(p, "0.1", lambda b: sub1(b, "Owner: Haiku low", "Owner: Opus high")))),
        ("M12 task title with and", "S8", "title", lambda s, p: (s, sub1(p, "**0.1 Write the settings template.**", "**0.1 Write the settings and the logs.**"))),
        ("M13 task names six files", "S8", "at most", lambda s, p: (s, edit_task(p, "0.3", lambda b: sub1(b, "Files: P/template/.claude/skills/spike-skill-a/SKILL.md.", "Files: P/a.md, P/b.md, P/c.md, P/d.md, P/e.md, P/f.md.")))),
        ("M14 private word", "S7", "private", lambda s, p: (sub1(s, "## 1. Objective", "Elijah wrote this.\n\n## 1. Objective"), p)),
        ("M15 path that does not exist", "S6", "does not exist", lambda s, p: (s + "\n- see B/tools/does_not_exist.py\n", p)),
        ("M16 technical term not in Words", "S9", "technical term", lambda s, p: (sub1(s, "## 1. Objective\n", "## 1. Objective\nThe script reads stdin.\n"), p)),
        ("M17 command not run and no marker", "S3", "marker", lambda s, p: (s, edit_task(p, "0.2", lambda b: sub1(b, " (runs after task 0.2 creates it)", "")))),
        ("M18 Check names none of the task's own paths", "S3", "names none", lambda s, p: (s, edit_task(p, "0.2", lambda b: re.sub(r"Check: `[^`]+`", "Check: `grep -q ALPHA /etc/hosts`", b, count=1)))),
        ("M19 cite past the end of the file", "S4", "past the end", lambda s, p: (s, sub1(p, "F/probe-logging.md:16", "F/probe-logging.md:9999"))),
        ("M20 plan too long", "S12", "lines", lambda s, p: (s, p + "\n" * 800)),
        ("M21 Check that cannot fail (|| true)", "S3", "cannot fail", lambda s, p: (s, edit_task(p, "0.2", lambda b: sub1(b, "notes.txt` (runs", "notes.txt || true` (runs")))),
        ("M22 marker names a task that does not make the path", "S3", "does not make", lambda s, p: (s, edit_task(p, "0.2", lambda b: sub1(b, "runs after task 0.2 creates it", "runs after task 0.3 creates it")))),
        ("M24 spec marker names the wrong task", "S3", "does not name a file", lambda s, p: (sub1(s, "(runs after task 0.19 creates it)", "(runs after task 0.18 creates it)"), p)),
        ("M25 judge task reads samples its Needs does not reach", "S2", "Needs chain", lambda s, p: (s, edit_task(p, "0.40", lambda b: sub1(b, "Needs: 0.39", "Needs: yes")))),
        ("M23 bare (mine) with no label", "S10", "bare", lambda s, p: (s, sub1(p, "- **Footprint**:", "- This is a bare (mine) pick.\n- **Footprint**:"))),
    ]


def run_check(spec, plan, name):
    d = os.path.join(HERE, "scratch", "mut", name)
    os.makedirs(d, exist_ok=True)
    with open(d + "/spec.md", "w", encoding="utf-8") as f:
        f.write(spec)
    with open(d + "/plan.md", "w", encoding="utf-8") as f:
        f.write(plan)
    r = subprocess.run([sys.executable, "-I", CHECK, d + "/spec.md", d + "/plan.md"], capture_output=True, text=True)
    counts = {m.group(1): int(m.group(3)) for m in LINE_RE.finditer(r.stdout)}
    return r.returncode, counts, r.stdout


def main():
    spec, plan = open(OUT + "spec.md", encoding="utf-8").read(), open(OUT + "plan.md", encoding="utf-8").read()
    code, base, _ = run_check(spec, plan, "baseline")
    if code != 0 or any(base.values()):
        print("BASELINE FAILS (exit %d, %s): fix the draft before testing the checker" % (code, {k: v for k, v in base.items() if v}))
        return 2
    bad = 0
    for name, expect, text, fn in build_mutants():
        try:
            s2, p2 = fn(spec, plan)
        except KeyError as e:
            print("%-58s expect %s  NOT APPLIED (%s)" % (name, expect, e))
            bad += 1
            continue
        code, counts, out = run_check(s2, p2, name.split()[0])
        newly = counts.get(expect, 0) > base.get(expect, 0)
        said = text is None or text in out
        ok = (s2 != spec or p2 != plan) and code == 1 and newly and said
        print("%-58s expect %-3s newly failed=%s says %r=%s -> %s" % (name, expect, newly, text, said, "OK" if ok else "NOT CAUGHT"))
        bad += 0 if ok else 1
    muts = build_mutants()
    print("RESULT:", ("baseline passes; all %d broken copies caught" % len(muts)) if not bad else "%d NOT caught" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
