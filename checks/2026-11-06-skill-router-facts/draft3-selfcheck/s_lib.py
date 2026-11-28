"""Helpers for s1_s12_check.py: roots, task parsing, cites, quotes, numbers. Standard library only; every function is 40 lines or fewer.

Why: the draft-2 checker was one file whose main() ran about 90 lines and whose checks could pass wrong plans (B/AGENTS.md:103,
"Small pieces, never the whole thing at once": "a function over 40 lines is split before review").
By hand:  python3 -I max_function_lines.py s_lib.py     Exit 0 when every function fits.
"""
import glob
import os
import re

J = "/Users/andre.richardson/Documents/jackson-richards"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT_FIXED = {
    "J": J,
    "B": J + "/pv-arichards/battery-harness",
    "F": J + "/checks/2026-11-06-skill-router-facts",
    "D": J + "/hooks-build/research/source",
    "U": J + "/checks/2026-11-06-skill-router-facts/unlock-research/sources",
    "K": "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm",
    "S": J + "/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/sources",
    "OUT": J + "/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router",
}
SINGLE = {"R": "/Users/andre.richardson/.claude/plans/battery-skill-suite.md",
          "I": ROOT_FIXED["B"] + "/docs/intent/skill-router.md"}
CREATED_ROOTS = {"P": "/private/tmp/claude-501/router-spike"}
AGENTS = ROOT_FIXED["B"] + "/AGENTS.md"
COMMANDS_RUN = os.path.join(HERE, "commands-run.txt")
MARKER = re.compile(r"\(runs after task (\d+\.\d+) creates it\)")
NOT_COMMANDS = {"python3 -I", "claude -p"}  # backticked words that name a program, not a command to run
PROGRAMS = ("python3", "claude", "grep", "cmp", "ls", "jq", "bash", "cd", "find", "wc", "diff", "sed", "cat", "shasum", "test")
CMD_START = ("python3", "claude", "grep", "cmp", "ls ", "jq", "bash", "cd ", "find", "wc ", "diff", "sed", "cat ", "shasum", "test ")
CREATED_DIRS = [J + "/checks/2026-11-06-skill-router-facts/" + d for d in ("practice-code", "practice-evidence", "practice-hashes")]  # copy targets that tasks fill
CREATED_NOTE = re.compile(r"created by (task|Piece) |\(none exists|\(created at run time\)")
OWNER_RE = r"^(me|Jackson|Sonnet (low|medium|high)|Haiku (low|medium|high))\b"
FIELDS = ["Owner", "Reads", "Files", "Accept", "Check", "Needs", "Size"]
SIZE_BY_FILES = {1: {"XS", "S"}, 2: {"S"}, 3: {"M"}, 4: {"M"}, 5: {"M"}}  # planning skill SKILL.md:127-133
CAP = {"spec": 260, "plan": 700}  # (mine) caps of this checker: no official source sets a file length; they keep each file reviewable in one run
MIN_ROADMAP_ROWS = 10  # (mine) same reason
PRIVATE = re.compile(r"(?i)(\bkitt\b|\bwlu\b|gallant|squire|glean|employer|elijah|@[a-z0-9-]+\.[a-z]{2,}|work (e-?mail|org\b))")
JARGON = ["JSON", "matcher", "onFailure", "stdin", "stdout", "stderr", "spike", "fixture", "lookahead", "preload", "compaction",
          "atomic", "symlink", "transcript", "regex", "env var", "idempot", "race condition", "headless", "exit code", "payload",
          "interpreter", "sandbox", "deny rule", "glob", "frontmatter", "unittest", "docstring", "hook", "gate"]
STEMS = {"idempot"}  # jargon terms matched as word beginnings
FAILS = []
PATH_RE = re.compile(r"(?<![\w/.:-])((?:J|B|F|D|K|S|U|OUT|P)/[^\s`'\"|,;)\]]+|/(?:Users|private)/[^\s`'\"|,;)\]]+)")
CITE_FILE_RE = re.compile(r"(?<![\w/.-])((?:J|B|F|D|K|S|U|OUT)/[\w.@+\-/]+\.(?:md|py|json|jsonl|sh|txt|js)):(\d+)(?:-(\d+))?")
CITE_SINGLE_RE = re.compile(r"(?<![\w/.-])([RI]):(\d+)(?:-(\d+))?")
CITE_ANY_RE = re.compile(r"[\w./-]+\.(?:md|py|json|jsonl|sh|txt):\d+|(?<![\w/.-])[RI]:\d+")
_CACHE = {}


def is_command(text):
    """A backticked span is a command to run when it starts with a known program, a space and at least one more word."""
    toks = text.split()
    return len(toks) >= 2 and toks[0] in PROGRAMS and text not in NOT_COMMANDS


def fail(check, where, msg):
    FAILS.append((check, where, msg))


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read().split("\n")


def lines_of(path):
    if path not in _CACHE:
        _CACHE[path] = read(path)
    return _CACHE[path]


def squash(text):
    return re.sub(r"\s+", " ", text.replace("’", "'").replace("“", '"').replace("”", '"'))


def commands_run():
    if not os.path.exists(COMMANDS_RUN):
        return set()
    return {ln[2:].strip() for ln in read(COMMANDS_RUN) if ln.startswith("$ ")}


def expand_roots(lines):
    roots = dict(ROOT_FIXED)
    roots.update(CREATED_ROOTS)
    for ln in lines:
        m = re.match(r"^- (\w+) = (\S+)", ln)
        if m and m.group(1) in ("B", "F", "J", "OUT"):
            val = m.group(2).rstrip(";,.")
            head, _, rest = val.partition("/")
            if head in roots and rest and head != m.group(1):
                val = roots[head] + "/" + rest
            roots[m.group(1)] = val if m.group(1) not in ("OUT",) else roots["OUT"]
    return roots


def absolute(token, roots):
    token = token.rstrip(".,;:)]")
    if token.startswith("/"):
        return token
    head, _, rest = token.partition("/")
    base = roots.get(head)
    return (base + "/" + rest) if base else None


def key(token, roots):
    a = absolute(token, roots)
    return a.rstrip("/") if a else None


def paths_in(text):
    return [p.rstrip(".,;:)]") for p in PATH_RE.findall(text)]


def field(text, name, nxt):
    m = re.search(name + r":\s*(.*?)(?=\s(?:" + "|".join(nxt) + r"):|\Z)", text, re.S)
    return m.group(1).strip() if m else None


def tasks_of(lines):
    """Task blocks: a line that starts **N.M Title.**, then the lines up to the next blank line or heading."""
    blocks, cur = [], None
    for i, ln in enumerate(lines, 1):
        m = re.match(r"^\*\*(\d+\.\d+)\s+(.*?)\*\*", ln)
        if m:
            cur = {"id": m.group(1), "title": m.group(2).rstrip(". "), "line": i, "text": ln, "where": "plan:%d task %s" % (i, m.group(1))}
            blocks.append(cur)
        elif cur is not None:
            if ln.startswith("#") or ln.strip() == "":
                cur = None
            else:
                cur["text"] += "\n" + ln
    for b in blocks:
        b["f"] = {n: field(b["text"], n, [x for x in FIELDS if x != n]) for n in FIELDS}
    return blocks


def needs_tokens(text):
    toks = re.findall(r"\d+\.\d+|yes", text, re.I)
    rest = re.sub(r"\d+\.\d+|yes|and|[,.\s]", "", text, flags=re.I)
    return [t.lower() for t in toks], ([rest] if rest else [])


def graph_of(tasks):
    return {t["id"]: [x for x in needs_tokens(t["f"].get("Needs") or "")[0] if x != "yes"] for t in tasks}


def closure_of(tid, tasks):
    g, seen, stack = graph_of(tasks), set(), [tid]
    while stack:
        for n in g.get(stack.pop(), []):
            if n not in seen:
                seen.add(n)
                stack.append(n)
    return seen


def find_cycle(graph):
    state, path = {}, []

    def visit(n):
        state[n] = 1
        path.append(n)
        for m in graph.get(n, []):
            if state.get(m) == 1:
                return path[path.index(m):] + [m]
            if state.get(m) is None and m in graph:
                c = visit(m)
                if c:
                    return c
        state[n] = 2
        path.pop()
        return None

    for n in graph:
        if state.get(n) is None:
            c = visit(n)
            if c:
                return c
    return None


def maker_map(tasks, roots):
    out = {}
    for t in tasks:
        for p in paths_in(t["f"].get("Files") or ""):
            k = key(p, roots)
            if k:
                out.setdefault(k, t["id"])
    return out


def find_maker(k, maker):
    if k in maker:
        return maker[k]
    for mk, tid in maker.items():
        if k.startswith(mk + "/"):
            return tid
    return None


def makers_under(k, maker):
    """Task ids that make a file inside folder k."""
    return {tid for mk, tid in maker.items() if mk.startswith(k + "/")}


def created_paths(plan_lines, roots):
    return {k for k in maker_map(tasks_of(plan_lines), roots)}
