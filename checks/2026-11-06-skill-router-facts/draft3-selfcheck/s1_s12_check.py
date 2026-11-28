"""Run the review checklist's script checks S1 to S12 on the skill router spec and plan (draft 3).

Why: Jackson, 2026-11-05 (B/AGENTS.md:59, "Plans pass review in three drafts at most"): "an agent finds all of its errors
in the first round until it finds them all." The checklist (OUT/review-checklist.md, "Script checks") says these run on
every draft before a reviewer sees it. The draft-2 copy of this script missed 6 of 6 faults a reviewer planted (wrong Needs,
a Needs loop, a Check replaced by `true`, an unlisted (mine) pick, a garbage Size, an unsourced number); this copy is
tested against those same six by mutation_tests.py.
Checks: S1 owner and roadmap, S2 inputs and Needs, S3 one check command that names the task's own file, S4 sources and
cites (AGENTS.md cites need the heading beside the line), S5 quotes (a cited quote must sit on the cited line),
S6 paths, S7 private words, S8 task shape (files, Size, title), S9 plain words, S10 picks of mine, S11 numbers,
S12 length.
By hand:  python3 -I s1_s12_check.py <spec.md> <plan.md>      Exit 0 only when every check passes.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python3 -I hides the script's own folder
import s_lib as L  # noqa: E402  helpers shared by the checks (tasks, roots, Needs)
import s_text as T  # noqa: E402  checks on the text (cites, quotes, numbers, picks)


def check_owner_and_title(t):
    own = t["f"].get("Owner") or ""
    if not re.match(L.OWNER_RE, own):
        L.fail("S1", t["where"], "owner is not me, Jackson, or Sonnet/Haiku with effort: %r" % own[:40])
    if re.search(r"(?i)\band\b", t["title"]):
        L.fail("S8", t["where"], "task title has 'and' (a sign of two tasks): " + t["title"][:60])


def check_fields_present(t):
    for n in L.FIELDS:
        if not t["f"].get(n):
            L.fail("S3" if n in ("Files", "Check") else "S1", t["where"], "missing field " + n)


def check_files_and_size(t):
    paths = L.paths_in(t["f"].get("Files") or "")
    n = len(set(paths))
    size = (t["f"].get("Size") or "").strip().rstrip(".")
    allowed = L.SIZE_BY_FILES.get(n)
    if n > 5:
        L.fail("S8", t["where"], "Files names %d paths; a task touches about 5 at most (planning skill SKILL.md:251)" % n)
    elif allowed is None or size not in allowed:
        L.fail("S8", t["where"], "Size %r does not fit %d file(s); allowed %s" % (size, n, sorted(allowed or [])))


def check_needs(tasks):
    ids = [t["id"] for t in tasks]
    for t in tasks:
        toks, bad = L.needs_tokens(t["f"].get("Needs") or "")
        for b in bad:
            L.fail("S2", t["where"], "Needs has %r, which is not a task id or 'yes'" % b)
        for tok in toks:
            if tok != "yes" and tok not in ids:
                L.fail("S2", t["where"], "Needs names task %s, which does not exist" % tok)
            elif tok != "yes" and ids.index(tok) >= ids.index(t["id"]):
                L.fail("S2", t["where"], "Needs names task %s, which is not earlier in the list" % tok)
    cyc = L.find_cycle({t["id"]: [x for x in L.needs_tokens(t["f"].get("Needs") or "")[0] if x != "yes"] for t in tasks})
    if cyc:
        L.fail("S2", "plan", "Needs loop: " + " -> ".join(cyc))


def check_reads(tasks, roots):
    maker = L.maker_map(tasks, roots)
    for t in tasks:
        closure = L.closure_of(t["id"], tasks)
        for p in L.paths_in(t["f"].get("Reads") or ""):
            if "<" in p or "*" in p:
                continue
            k = L.key(p, roots) or ""
            m = L.find_maker(k, maker)
            under = L.makers_under(k, maker)
            exists = os.path.exists(L.absolute(p, roots) or "")
            for x in ({m} if m else set()) | under:
                if x != t["id"] and x not in closure:
                    L.fail("S2", t["where"], "reads %s made by task %s, which is not in this task's Needs chain" % (p, x))
            if not m and not under and not exists:
                L.fail("S2", t["where"], "reads %s: not on disk and not made by any task" % p)


def check_command(t, tasks, roots, cmds):
    chk = t["f"].get("Check") or ""
    spans = re.findall(r"`([^`]+)`", chk)
    if len(spans) != 1:
        L.fail("S3", t["where"], "Check must hold exactly one command in backticks (found %d)" % len(spans))
        return
    cmd = spans[0]
    if re.match(r"^\s*(true|:|echo\b|exit\b|printf\b|\[)", cmd) or re.search(r"(\|\||;)\s*(true|:|exit 0)\b", cmd):
        L.fail("S3", t["where"], "Check is a command that cannot fail: " + cmd[:60])
    named = [L.key(p, roots) for p in L.paths_in((t["f"].get("Files") or "") + " " + (t["f"].get("Reads") or ""))]
    hit = [p for p in named if p and (p in cmd or os.path.dirname(p) in cmd)]  # a command on a folder covers its files
    if not hit:
        L.fail("S3", t["where"], "Check names none of the task's own Files or Reads paths: " + cmd[:70])
    check_marker(t, tasks, roots, cmds, cmd, chk, hit)


def check_marker(t, tasks, roots, cmds, cmd, chk, hit):
    if cmd in cmds:
        return
    m = L.MARKER.search(chk)
    if not m:
        L.fail("S3", t["where"], "command not in commands-run.txt and no '(runs after task N creates it)' marker: " + cmd[:70])
        return
    n = m.group(1)
    maker = L.maker_map(tasks, roots)
    makers = {L.find_maker(p, maker) for p in hit}
    if n not in makers:
        L.fail("S3", t["where"], "marker names task %s, which does not make any path the command uses" % n)
    elif n != t["id"] and n not in L.closure_of(t["id"], tasks):
        L.fail("S3", t["where"], "marker names task %s, which is not before this task" % n)


def check_tasks(plan_lines, roots, cmds):
    tasks = L.tasks_of(plan_lines)
    if not tasks:
        L.fail("S1", "plan", "no task blocks found (a line starting **N.M)")
        return tasks
    for t in tasks:
        check_fields_present(t)
        check_owner_and_title(t)
        check_files_and_size(t)
    check_needs(tasks)
    check_reads(tasks, roots)
    for t in tasks:
        check_command(t, tasks, roots, cmds)
    return tasks


def check_roadmap(lines):
    n = 0
    for i, ln in enumerate(lines, 1):
        if not re.match(r"^\| (Piece|Checkpoint) ", ln):
            continue
        n += 1
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) != 4 or not all(cells):
            L.fail("S1", "plan:%d" % i, "roadmap row needs 4 filled cells (step, what, owner, waits on)")
        elif not re.match(L.OWNER_RE, cells[2]):
            L.fail("S1", "plan:%d" % i, "roadmap owner is not me, Jackson or Sonnet/Haiku with effort: " + cells[2][:30])
    if n < L.MIN_ROADMAP_ROWS:
        L.fail("S1", "plan", "roadmap has only %d rows" % n)


def spec_names_task_file(line, plan_tasks, tid):
    """True when the spec line mentions a file (by base name) that task tid lists under Files."""
    task = next(t for t in plan_tasks if t["id"] == tid)
    return any(os.path.basename(p.rstrip("/")) in line for p in L.paths_in(task["f"].get("Files") or ""))


def check_spec_commands(spec_lines, plan_tasks, cmds):
    ids = {t["id"] for t in plan_tasks}
    for i, ln in enumerate(spec_lines, 1):
        for m in re.finditer(r"`([^`]+)`", ln):
            if not L.is_command(m.group(1)) or m.group(1) in cmds:
                continue
            mk = L.MARKER.search(ln[m.end():m.end() + 80])
            if not mk or mk.group(1) not in ids:
                L.fail("S3", "spec:%d" % i, "command not in commands-run.txt and no marker naming a plan task: " + m.group(1)[:70])
            elif not spec_names_task_file(ln, plan_tasks, mk.group(1)):
                L.fail("S3", "spec:%d" % i, "marker names task %s, but the line does not name a file that task makes" % mk.group(1))


def check_plan_prose_commands(lines, tasks, cmds):
    inside = set()
    for t in tasks:
        inside.update(range(t["line"], t["line"] + t["text"].count("\n") + 1))
    for i, ln in enumerate(lines, 1):
        if i in inside:
            continue
        for m in re.finditer(r"`([^`]+)`", ln):
            if L.is_command(m.group(1)) and m.group(1) not in cmds and not L.MARKER.search(ln[m.end():m.end() + 80]):
                L.fail("S3", "plan:%d" % i, "command outside a task is not in commands-run.txt: " + m.group(1)[:70])


def check_per_file(name, lines, roots, state):
    T.check_cites(lines, name)
    T.check_agents_cites(lines, name)
    T.check_facts_sourced(lines, name)
    T.check_quotes(lines, name, state["general"])
    T.check_paths(lines, name, roots, state["created"])
    T.check_private(lines, name)
    T.check_jargon(lines, name)
    T.check_numbers(lines, name)


def check_lengths(spec, plan):
    for name, lines in (("spec", spec), ("plan", plan)):
        n = len(lines) - (1 if lines and lines[-1] == "" else 0)
        if n > L.CAP[name]:
            L.fail("S12", name, "%d lines, cap %d" % (n, L.CAP[name]))


def report():
    by = {}
    for c, w, m in L.FAILS:
        by.setdefault(c, []).append((w, m))
    for c in ["S%d" % i for i in range(1, 13)]:
        items = by.get(c, [])
        print("%s: %s (%d problems)" % (c, "PASS" if not items else "FAIL", len(items)))
        for w, m in items[:40]:
            print("    %s  %s" % (w, m))
        if len(items) > 40:
            print("    ... %d more" % (len(items) - 40))
    print("OVERALL:", "PASS" if not L.FAILS else "FAIL")
    return 0 if not L.FAILS else 1


def main():
    spec, plan = L.read(sys.argv[1]), L.read(sys.argv[2])
    cmds = L.commands_run()
    roots = L.expand_roots(spec + plan)
    created = L.created_paths(plan, roots)
    state = {"general": T.corpus_text(), "created": created}
    tasks = check_tasks(plan, roots, cmds)
    check_roadmap(plan)
    check_spec_commands(spec, tasks, cmds)
    check_plan_prose_commands(plan, tasks, cmds)
    for name, lines in (("spec", spec), ("plan", plan)):
        check_per_file(name, lines, roots, state)
    T.check_picks(spec, plan)
    check_lengths(spec, plan)
    return report()


if __name__ == "__main__":
    sys.exit(main())
