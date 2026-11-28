"""Prove s1_s7_check.py can fail on draft 2: make 15 broken copies in scratch/mut, one fault each, and check the right check says FAIL.
Why: "A check that cannot miss is not a check" (B/docs/specs/2026-11-03-skill-map-research/spike-charter.md:23).
By hand:  python3 -I mutation_tests.py     Exit 0 only when every broken copy is caught by the expected check.
"""
import os, subprocess, sys

OUT = "/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router/"
HERE = os.path.dirname(os.path.abspath(__file__))
spec, plan = open(OUT + "spec.md").read(), open(OUT + "plan.md").read()
MUTS = [
    ("M1 command without marker", "S3", "plan", lambda p: p.replace("prints 9 (runs after task 0.1 creates it)", "prints 9", 1)),
    ("M2 altered Jackson quote", "S5", "spec", lambda s: s.replace("There should be no manual invocation. It's automatic.", "There should be no manual invocation at all. It's automatic.", 1)),
    ("M3 cite past end of file", "S4", "plan", lambda p: p.replace("(F/docs.md:49)", "(F/docs.md:9999)", 1) if "(F/docs.md:49)" in p else p.replace("F/docs.md:80", "F/docs.md:9999", 1)),
    ("M4 cite lands on a heading", "S4", "spec", lambda s: s.replace("(I:15)", "(I:6)", 1)),
    ("M5 owner on a larger model", "S1", "plan", lambda p: p.replace("Owner: Sonnet low (helper A). Reads: F/probe-logs/probe-settings.json", "Owner: Opus high (helper A). Reads: F/probe-logs/probe-settings.json", 1)),
    ("M6 private word", "S7", "spec", lambda s: s + "\nElijah wrote this.\n"),
    ("M7 path that does not exist", "S6", "spec", lambda s: s + "\n- see B/tools/does_not_exist.py\n"),
    ("M8 jargon not in Words", "S9", "plan", lambda p: p + "\nThe check reads stdin and prints JSON.\n"),
    ("M9 task reads a file nothing makes", "S2", "plan", lambda p: p.replace("Reads: P/spike_gate.py, P/spike_tell.py, P/run_card.py, P/spike_check.py.", "Reads: P/spike_gate.py, P/never_made.py, P/run_card.py, P/spike_check.py.", 1)),
    ("M10 plan too long", "S8", "plan", lambda p: p + "\n" * 70),
    ("M11 command not run, in spec", "S3", "spec", lambda s: s.replace("- Name check by hand:", "- Extra: `claude -p hello`\n- Name check by hand:", 1)),
    ("M13 R-cited quote taken from another source", "S5", "spec", lambda s: s.replace("\"Everything else is fail close.\" (R:264)", "\"Deny in every mode\" (R:264)", 1)),
    ("M14 R-cited quote altered, also in the plan", "S5", "plan", lambda p: p.replace("\"Name it + basic lock\" (R:308)", "\"Name it + basic lockdown\" (R:308)", 1)),
    ("M15 pick of mine not listed in Q1 or H9", "S10", "spec", lambda s: s.replace("script names (mine)", "wiring order (mine)", 1)),
    ("M12 numbered fact without a source", "S4", "plan", lambda p: p.replace("## 3. Roadmap", "3a. A made-up fact with no source.\n\n## 3. Roadmap", 1) if False else p.replace("1. Claude Code 2.1.316 is installed;", "1. Claude Code is installed;", 1).replace(" (F/env.md:4, :8).", ".", 1)),
]
bad = 0
for name, expect, which, fn in MUTS:
    d = os.path.join(HERE, "scratch", "mut", name.split()[0])
    os.makedirs(d, exist_ok=True)
    s2, p2 = spec, plan
    if which == "spec":
        s2 = fn(spec)
    else:
        p2 = fn(plan)
    changed = (s2 != spec) or (p2 != plan)
    open(d + "/spec.md", "w").write(s2)
    open(d + "/plan.md", "w").write(p2)
    r = subprocess.run([sys.executable, "-I", HERE + "/s1_s7_check.py", d + "/spec.md", d + "/plan.md"], capture_output=True, text=True)
    caught = ("%s: FAIL" % expect) in r.stdout
    ok = changed and caught and r.returncode == 1
    print("%-40s expect %s  changed=%s caught=%s -> %s" % (name, expect, changed, caught, "OK" if ok else "NOT CAUGHT"))
    bad += 0 if ok else 1
print("RESULT:", ("all %d broken copies caught" % len(MUTS)) if not bad else "%d NOT caught" % bad)
sys.exit(1 if bad else 0)
