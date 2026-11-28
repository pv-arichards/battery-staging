"""Run the review checklist's script checks S1 to S7, plus length and plain-word checks, on the skill router spec and plan.

Why: Jackson, 2026-11-05 (B/AGENTS.md "Plans pass review in three drafts at most"): "an agent finds all of its errors
in the first round until it finds them all." The checklist (OUT/review-checklist.md, "Script checks") says these run on
every draft before a reviewer sees it. A check that has never failed proves nothing, so this was first run on draft 1.
Checks: S1 owner, S2 inputs, S3 output and a pass/fail command that was run, S4 sources, S5 quotes, S6 paths, S7 private
words, S8 length, S9 plain words (jargon only if it is in the "Words" list).
By hand:  python3 -I s1_s7_check.py <spec.md> <plan.md>      Exit 0 only when every check passes.
"""
import glob
import os
import re
import sys

J = "/Users/andre.richardson/Documents/jackson-richards"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT_FIXED = {
    "J": J,
    "B": J + "/pv-arichards/battery-harness",
    "F": J + "/checks/2026-11-06-skill-router-facts",
    "D": J + "/hooks-build/research/source",
    "K": "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm",
    "S": J + "/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/sources",
    "OUT": J + "/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router",
    "H": "/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/hooks",
    "G": "/Users/andre.richardson/.claude/rubrix-gates",
}
SINGLE = {  # "X:NN" cites that point at one file
    "R": "/Users/andre.richardson/.claude/plans/battery-skill-suite.md",
    "I": ROOT_FIXED["B"] + "/docs/intent/skill-router.md",
    "M": "/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory/MEMORY.md",
}
CREATED_ROOTS = {"P": "/private/tmp/claude-501/router-spike", "E": J + "/checks/2026-11-06-skill-router-spike"}
COMMANDS_RUN = os.path.join(HERE, "commands-run.txt")
MARKER = re.compile(r"\(runs after task (\d+\.\d+) creates it\)")
CMD_START = ("python3", "claude", "grep", "cmp", "ls ", "jq", "bash", "cd ", "find", "wc ", "diff", "sed", "cat ")
SPECS_OTHER = [f for f in glob.glob(ROOT_FIXED["B"] + "/docs/specs/2026-11-0*/*.md") if "/2026-11-06-skill-router/" not in f]
GENERAL_CORPUS = (
    [ROOT_FIXED["B"] + "/AGENTS.md", "/Users/andre.richardson/.claude/CLAUDE.md", J + "/CLAUDE.md"]
    + list(SINGLE.values())
    + glob.glob(ROOT_FIXED["F"] + "/*.md")
    + glob.glob(ROOT_FIXED["F"] + "/unlock-research/*.md")
    + glob.glob(ROOT_FIXED["D"] + "/*.md")
    + glob.glob(ROOT_FIXED["S"] + "/*.md")
    + glob.glob(os.path.dirname(SINGLE["M"]) + "/*.md")
    + glob.glob(ROOT_FIXED["K"] + "/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/planning-and-task-breakdown/SKILL.md")
    + glob.glob(ROOT_FIXED["K"] + "/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/research-spike-and-poc/SKILL.md")
    + glob.glob(ROOT_FIXED["K"] + "/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/spec-driven-development/SKILL.md")
    + SPECS_OTHER
    + [ROOT_FIXED["B"] + "/tools/check_named_skills.py"]
)  # never the drafts under test, never the review receipts (they repeat draft 1)
CITE_CORPUS = {"R": [SINGLE["R"]], "I": [SINGLE["I"]], "M": [SINGLE["M"]], "AGENTS": [ROOT_FIXED["B"] + "/AGENTS.md"]}
PRIVATE = re.compile(r"(?i)(\bkitt\b|\bwlu\b|gallant|squire|glean|employer|elijah|@[a-z0-9-]+\.[a-z]{2,}|work (e-?mail|org\b))")
JARGON = ["JSON", "matcher", "onFailure", "stdin", "stdout", "spike", "fixture", "lookahead", "preload", "compaction",
          "atomic", "symlink", "transcript", "regex", "env var", "idempot", "race condition"]
FAILS = []
CREATED_NOTE = re.compile(r"created by (task|Piece) |\(none exists")


def fail(check, where, msg):
    FAILS.append((check, where, msg))


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read().split("\n")


def expand_roots(lines):
    roots = dict(ROOT_FIXED)
    roots.update(CREATED_ROOTS)
    for ln in lines:
        m = re.match(r"^- (\w+) = (\S+)", ln)
        if m and m.group(1) in ("OUT", "P", "E", "B", "F", "J"):
            val = m.group(2).rstrip(";,.")
            parts = val.split("/", 1)
            if parts[0] in roots and len(parts) == 2 and parts[0] != m.group(1):
                val = roots[parts[0]] + "/" + parts[1]
            if m.group(1) not in ("P", "E", "OUT"):
                roots[m.group(1)] = val
    return roots


def resolve(token, roots):
    token = token.rstrip(".,;:)]")
    if token.startswith("/"):
        return token
    head, _, rest = token.partition("/")
    base = roots.get(head)
    return (base + "/" + rest) if base else None


PATH_RE = re.compile(r"(?<![\w/.:-])((?:J|B|F|D|K|S|H|G|OUT|P|E)/[^\s`'\"|,;)\]]+|/(?:Users|private)/[^\s`'\"|,;)\]]+)")
CITE_FILE_RE = re.compile(r"(?<![\w/.-])((?:J|B|F|D|K|S|H|G|OUT)/[\w.@+\-/]+\.(?:md|py|json|jsonl|sh|txt|js)):(\d+)(?:-(\d+))?")
CITE_SINGLE_RE = re.compile(r"(?<![\w/.-])([RIM]):(\d+)(?:-(\d+))?")


def tasks_of(lines):
    """Task blocks: a line that starts with **N.M, then the lines up to the next task or a heading."""
    blocks, cur = [], None
    for i, ln in enumerate(lines, 1):
        m = re.match(r"^\*\*(\d+\.\d+)[ .:]", ln)
        if m:
            cur = {"id": m.group(1), "line": i, "text": ln}
            blocks.append(cur)
            continue
        if cur is not None:
            if ln.startswith("#") or ln.strip() == "":
                cur = None
            else:
                cur["text"] += "\n" + ln
    return blocks


def field(text, name, nxt):
    m = re.search(name + r":\s*(.*?)(?=\s(?:" + "|".join(nxt) + r"):|\Z)", text, re.S)
    return m.group(1).strip() if m else None


FIELDS = ["Owner", "Reads", "Files", "Accept", "Check", "Needs", "Size"]


def check_tasks(plan_lines, roots, cmds):
    blocks = tasks_of(plan_lines)
    if not blocks:
        fail("S1", "plan", "no task blocks found (a line starting **N.M)")
        return
    created = {}  # path -> task number that creates it
    order = [b["id"] for b in blocks]
    for b in blocks:
        t = b["text"]
        f = {n: field(t, n, [x for x in FIELDS if x != n]) for n in FIELDS}
        for n in FIELDS:
            if not f[n]:
                fail("S3" if n in ("Files", "Check") else "S1", "plan:%d task %s" % (b["line"], b["id"]), "missing field " + n)
        own = f["Owner"] or ""
        if not re.match(r"^(me|Jackson|Sonnet (low|medium|high)|Haiku (low|medium|high))\b", own):
            fail("S1", "plan:%d task %s" % (b["line"], b["id"]), "owner is not me, Jackson, or Sonnet/Haiku with effort: %r" % own[:40])
        nfiles = len(PATH_RE.findall(f["Files"] or ""))
        if nfiles > 5:
            fail("S8", "plan:%d task %s" % (b["line"], b["id"]), "Files names %d paths; a task touches about 5 at most" % nfiles)
        for p in PATH_RE.findall(f["Files"] or ""):
            created.setdefault(p.rstrip(".,;:)]"), b["id"])
        b["fields"] = f
    for b in blocks:
        f = b["fields"]
        for p in PATH_RE.findall(f.get("Reads") or ""):
            p = p.rstrip(".,;:)]")
            if "<" in p or "*" in p:
                continue
            real = resolve(p, roots)
            ok = real and os.path.exists(real)
            maker = created.get(p)
            if not ok and not (maker and order.index(maker) < order.index(b["id"])):
                fail("S2", "plan:%d task %s" % (b["line"], b["id"]), "reads %s: not on disk and not made by an earlier task" % p)
        chk = f.get("Check") or ""
        spans = list(re.finditer(r"`([^`]+)`", chk))
        if not spans:
            fail("S3", "plan:%d task %s" % (b["line"], b["id"]), "Check has no backticked command")
        for m in spans:
            fail_if_unrun(m.group(1), chk[m.end():m.end() + 80], b, order, created, cmds, "plan:%d task %s" % (b["line"], b["id"]))


def fail_if_unrun(cmd, around, b, order, created, cmds, where):
    if cmd in cmds:
        return
    m = MARKER.search(around)
    if m and (b is None or (m.group(1) in order and order.index(m.group(1)) <= order.index(b["id"]))):
        return
    fail("S3", where, "command not in commands-run.txt and no '(runs after task N creates it)' marker: " + cmd[:80])


def check_commands_everywhere(lines, name, cmds, block_lines):
    for i, ln in enumerate(lines, 1):
        if i in block_lines:
            continue
        for m in re.finditer(r"`([^`]+)`", ln):
            if m.group(1).startswith(CMD_START):
                fail_if_unrun(m.group(1), ln[m.end():m.end() + 80], None, [], {}, cmds, "%s:%d" % (name, i))


def check_roadmap(lines):
    n = 0
    for i, ln in enumerate(lines, 1):
        if re.match(r"^\| (Piece|Checkpoint) ", ln):
            n += 1
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cells) != 4 or not all(cells):
                fail("S1", "plan:%d" % i, "roadmap row needs 4 filled cells (step, what, owner, waits on)")
            elif not re.match(r"^(me|Jackson|Sonnet (low|medium|high)|Haiku (low|medium|high))\b", cells[2]):
                fail("S1", "plan:%d" % i, "roadmap owner is not me, Jackson or Sonnet/Haiku with effort: " + cells[2][:30])
    if n < 10:
        fail("S1", "plan", "roadmap has only %d rows" % n)


def check_cites(lines, name):
    for i, ln in enumerate(lines, 1):
        for path, a, b in CITE_FILE_RE.findall(ln):
            check_cite(ROOT_FIXED[path.split("/")[0]] + "/" + path.split("/", 1)[1], a, b, "%s:%d" % (name, i), path)
        for key, a, b in CITE_SINGLE_RE.findall(ln):
            check_cite(SINGLE[key], a, b, "%s:%d" % (name, i), key)


def check_cite(real, a, b, where, shown):
    if not os.path.exists(real):
        fail("S4", where, "cited file does not exist: " + shown)
        return
    src = read(real)
    for n in {int(a), int(b or a)}:
        if n < 1 or n > len(src):
            fail("S4", where, "%s:%d is past the end of the file (%d lines)" % (shown, n, len(src)))
        elif src[n - 1].strip() == "" or (real.endswith(".md") and src[n - 1].lstrip().startswith("#")):
            fail("S4", where, "%s:%d is blank or a heading line, not the text it backs" % (shown, n))


def check_facts_sourced(lines, name):
    in_facts = False
    for i, ln in enumerate(lines, 1):
        if ln.startswith("## "):
            in_facts = bool(re.match(r"^## \d*\.?\s*Facts", ln))
            continue
        if in_facts and re.match(r"^\d+\. ", ln):
            if not (CITE_FILE_RE.search(ln) or CITE_SINGLE_RE.search(ln) or "commands-run" in ln or "(mine)" in ln):
                fail("S4", "%s:%d" % (name, i), "numbered fact has no file:line source, commands-run.txt, or (mine)")


def squash(text):
    return re.sub(r"\s+", " ", text.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"'))


def corpus_of(paths):
    return "\n".join(squash("\n".join(read(p))) for p in paths if os.path.exists(p))


def check_quotes(lines, name, general_text, cite_texts):
    """A quote followed by an R, I or B/AGENTS.md cite must be word for word in THAT file; any other quote in the general sources."""
    for i, ln in enumerate(lines, 1):
        stripped = re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), ln)
        for m in re.finditer(r'"([^"]*)"', stripped):
            q = m.group(1)
            if len(q) < 6 or " " not in q.strip():
                continue
            if "..." in q or "\u2026" in q:
                fail("S5", "%s:%d" % (name, i), "quote has an ellipsis (never shorten a quote): " + q[:60])
                continue
            after = stripped[m.end():m.end() + 40]
            key = None
            c = re.match(r"\s*\((?:[^()]*?;\s*)?(R|I|M):\d", after) or re.match(r"\s*\((B/AGENTS\.md):\d", after)
            if c:
                key = "AGENTS" if c.group(1).startswith("B/") else c.group(1)
            text = cite_texts[key] if key else general_text
            if squash(q) not in text:
                fail("S5", "%s:%d" % (name, i), "quote not found word for word in %s: %s" % (key or "any source", q[:70]))


def check_paths(lines, name, roots, created_all):
    for i, ln in enumerate(lines, 1):
        if ln.startswith("- ") and re.match(r"^- \w+ = ", ln):
            continue
        for tok in PATH_RE.findall(re.sub(r"(?<=\w):\d+(-\d+)?", "", ln)):
            tok = tok.rstrip(".,;:)]")
            if "<" in tok or "*" in tok or "…" in tok or "{" in tok:
                continue
            head = tok.split("/", 1)[0]
            real = resolve(tok, roots)
            if head in ("P", "E") or (real and real.startswith(tuple(CREATED_ROOTS.values()))):
                if not any(real == c or real.startswith(c.rstrip("/") + "/") or c.startswith(real.rstrip("/") + "/") for c in created_all) and not CREATED_NOTE.search(ln):
                    fail("S6", "%s:%d" % (name, i), "path %s is not on disk and no task lists it under Files" % tok)
            elif real is None or not os.path.exists(real):
                if not CREATED_NOTE.search(ln):
                    fail("S6", "%s:%d" % (name, i), "path does not exist: " + tok)


def words_block(lines):
    out, on = [], False
    for ln in lines:
        if ln.startswith("## "):
            on = bool(re.match(r"^## .*Words", ln))
            continue
        if on:
            out.append(ln)
    return out


def main():
    spec_p, plan_p = sys.argv[1], sys.argv[2]
    spec, plan = read(spec_p), read(plan_p)
    cmds = set()
    if os.path.exists(COMMANDS_RUN):
        cmds = {ln[2:].strip() for ln in read(COMMANDS_RUN) if ln.startswith("$ ")}
    general_text = corpus_of(GENERAL_CORPUS)
    cite_texts = {k: corpus_of(v) for k, v in CITE_CORPUS.items()}
    for name, lines in (("spec", spec), ("plan", plan)):
        roots = expand_roots(lines)
        blocks = tasks_of(lines) if name == "plan" else []
        created_all = set()
        plan_roots = expand_roots(plan)
        for b in tasks_of(plan):
            fl = field(b["text"], "Files", [x for x in FIELDS if x != "Files"]) or ""
            for p in PATH_RE.findall(fl):
                a = resolve(p.rstrip(".,;:)]"), plan_roots)
                if a:
                    created_all.add(a)
        block_lines = set()
        for b in blocks:
            block_lines.update(range(b["line"], b["line"] + b["text"].count("\n") + 1))
        if name == "plan":
            check_tasks(lines, roots, cmds)
            check_roadmap(lines)
        check_commands_everywhere(lines, name, cmds, block_lines)
        check_cites(lines, name)
        check_facts_sourced(lines, name)
        check_quotes(lines, name, general_text, cite_texts)
        check_paths(lines, name, roots, created_all)
        for i, ln in enumerate(lines, 1):
            if PRIVATE.search(ln.replace("pv-arichards", "")):
                fail("S7", "%s:%d" % (name, i), "private word: " + PRIVATE.search(ln.replace("pv-arichards", "")).group(0))
        words = "\n".join(words_block(lines)).lower()
        in_code, body_lines = False, []
        wset = set(words_block(lines))
        for l in lines:
            if l.startswith("```"):
                in_code = not in_code
                continue
            if not in_code and l not in wset:
                body_lines.append(l)
        body = "\n".join(body_lines)
        for term in JARGON:
            if re.search(r"(?i)(?<![\w./-])" + re.escape(term), re.sub(r"`[^`]*`", " ", body)) and term.lower() not in words:
                fail("S9", name, "jargon term used but not in the Words list: " + term)
    sec7 = "\n".join(plan[next((i for i, l in enumerate(plan) if l.startswith("## 7.")), len(plan)):]).lower()
    for name, lines in (("spec", spec), ("plan", plan)):
        start7 = next((i for i, l in enumerate(lines) if l.startswith("## 7.")), len(lines)) if name == "plan" else len(lines)
        for i, ln in enumerate(lines[:start7], 1):
            for m in re.finditer(r"\(mine\b", ln):
                if ln[max(0, m.start() - 1):m.start()] == '"':
                    continue
                words = re.findall(r"[A-Za-z0-9]+", ln[:m.start()])
                label = words[-1].lower() if words else ""
                if not label or not re.search(r"(?<![a-z0-9])" + re.escape(label) + r"(?![a-z0-9])", sec7):
                    fail("S10", "%s:%d" % (name, i), "a (mine) pick labelled %r is not listed in plan.md section 7 (Q1 or H9)" % label)
    cap = {"spec": 130, "plan": 260}
    for name, lines in (("spec", spec), ("plan", plan)):
        n = len([1 for _ in lines]) - (1 if lines and lines[-1] == "" else 0)
        if n > cap[name]:
            fail("S8", name, "%d lines, cap about %d" % (n, cap[name]))
    by = {}
    for c, w, m in FAILS:
        by.setdefault(c, []).append((w, m))
    for c in ("S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10"):
        items = by.get(c, [])
        print("%s: %s (%d problems)" % (c, "PASS" if not items else "FAIL", len(items)))
        for w, m in items[:40]:
            print("    %s  %s" % (w, m))
        if len(items) > 40:
            print("    ... %d more" % (len(items) - 40))
    print("OVERALL:", "PASS" if not FAILS else "FAIL")
    return 0 if not FAILS else 1


def read_plan_created(plan_lines):
    out = []
    for b in tasks_of(plan_lines):
        fl = field(b["text"], "Files", [x for x in FIELDS if x != "Files"]) or ""
        out.extend(p.rstrip(".,;:)]") for p in PATH_RE.findall(fl))
    return out


if __name__ == "__main__":
    sys.exit(main())
