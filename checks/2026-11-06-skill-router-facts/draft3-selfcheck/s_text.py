"""Text checks for s1_s12_check.py: cites, AGENTS.md heading cites, quotes on the cited line, paths, private words, plain words,
numbers and picks of mine. Standard library only; every function is 40 lines or fewer.

Why: round 2 found cites that landed on the wrong rule after AGENTS.md grew (B/AGENTS.md:99, "Everything lives in the workspace" and
the rules above it were edited by another session), quotes cut short, and numbers with no source (B/AGENTS.md:119, "No guess
without a reason it could not be sourced").
By hand:  python3 -I max_function_lines.py s_text.py     Exit 0 when every function fits.
"""
import glob
import os
import re

import s_lib as L

ALPHA_WORDS = "three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|twenty|thirty|forty|fifty|hundred"
UNITS = ("minutes?|mins?|hours?|seconds?|secs?|runs?|turns?|writers?|tries|times|files?|lines?|bytes?|MB|KB|characters?|chars?|"
         "tokens?|helpers?|skills?|rows?|cases?|passes|rounds?|drafts?|rules?|tricks?|items?|entries|names?|steps?|tasks?|pieces?|"
         "tests?|commands?|agents?|folders?|sessions?|chats?|prompts?|attempts?|errors?|checks?|problems?|findings?|questions?|"
         "options?|words?|events?|tools?")
NUM_RE = re.compile(r"(?<![\w./:-])(\d+|" + ALPHA_WORDS + r")(?![\w./:-])[\s-]+(?:" + UNITS + r")\b", re.I)
REASON_RE = re.compile(r"(?i)\b(because|reason|no official source|no source)\b")


def check_cite(real, a, b, where, shown):
    if not os.path.exists(real):
        L.fail("S4", where, "cited file does not exist: " + shown)
        return
    src = L.lines_of(real)
    for n in {int(a), int(b or a)}:
        if n < 1 or n > len(src):
            L.fail("S4", where, "%s:%d is past the end of the file (%d lines)" % (shown, n, len(src)))
        elif src[n - 1].strip() == "" or (real.endswith(".md") and src[n - 1].lstrip().startswith("#")):
            L.fail("S4", where, "%s:%d is blank or a heading line, not the text it backs" % (shown, n))


def check_cites(lines, name):
    for i, ln in enumerate(lines, 1):
        for path, a, b in L.CITE_FILE_RE.findall(ln):
            head, _, rest = path.partition("/")
            check_cite(L.ROOT_FIXED[head] + "/" + rest, a, b, "%s:%d" % (name, i), path)
        for k, a, b in L.CITE_SINGLE_RE.findall(ln):
            check_cite(L.SINGLE[k], a, b, "%s:%d" % (name, i), k)


def agents_headings():
    """List of (line number, heading text) for every '### ' heading of B/AGENTS.md."""
    return [(i, ln[4:].strip()) for i, ln in enumerate(L.lines_of(L.AGENTS), 1) if ln.startswith("### ")]


def heading_of(n, heads):
    owner = None
    for h in heads:
        if h[0] < n:
            owner = h
    return owner


def check_agents_cites(lines, name):
    heads = agents_headings()
    rx = re.compile(r'B/AGENTS\.md:(\d+)(?:-(\d+))?(?:\s*\("([^"]+)"\))?')
    for i, ln in enumerate(lines, 1):
        for m in rx.finditer(ln):
            a, b, phrase = int(m.group(1)), int(m.group(2) or m.group(1)), m.group(3)
            where = "%s:%d" % (name, i)
            if not phrase:
                L.fail("S4", where, "B/AGENTS.md:%d has no heading beside it; write B/AGENTS.md:%d (\"Heading\")" % (a, a))
                continue
            for n in (a, b):
                h = heading_of(n, heads)
                if not h or phrase.lower() not in h[1].lower():
                    L.fail("S4", where, "B/AGENTS.md:%d is under %r, not %r" % (n, h[1] if h else None, phrase))


def check_facts_sourced(lines, name):
    in_facts = False
    for i, ln in enumerate(lines, 1):
        if ln.startswith("## "):
            in_facts = bool(re.match(r"^## \d*\.?\s*Facts", ln))
            continue
        if in_facts and re.match(r"^\d+\. ", ln):
            if not (L.CITE_FILE_RE.search(ln) or L.CITE_SINGLE_RE.search(ln) or "commands-run" in ln or "(mine:" in ln):
                L.fail("S4", "%s:%d" % (name, i), "numbered fact has no file:line source, commands-run.txt, or (mine: label)")


def corpus_paths():
    f, d, s, u, k = (L.ROOT_FIXED[x] for x in ("F", "D", "S", "U", "K"))
    others = [p for p in glob.glob(L.ROOT_FIXED["B"] + "/docs/specs/2026-11-0*/*.md") if "/2026-11-06-skill-router/" not in p]
    skills = ["plugin_015Jd5L2zjednqzPtpNHDtGL/skills/planning-and-task-breakdown", "plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/research-spike-and-poc",
              "plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/spec-driven-development"]
    out = [L.AGENTS, "/Users/andre.richardson/.claude/CLAUDE.md", L.J + "/CLAUDE.md", L.SINGLE["R"], L.SINGLE["I"]]
    mine = ("draft-brief", "review-r1-contract", "review-r2-contract")  # the orchestrator's own text is not a source of quotes
    out += [x for x in glob.glob(f + "/*.md") if not os.path.basename(x).startswith(mine)] + glob.glob(f + "/unlock-research/*.md") + glob.glob(d + "/*.md") + glob.glob(s + "/*.md")
    out += glob.glob(u + "/permissions.md") + glob.glob(u + "/live-2026-11-06-*.md")
    out += [k + "/" + x + "/SKILL.md" for x in skills] + others
    out += [L.ROOT_FIXED["B"] + "/tools/check_named_skills.py", L.ROOT_FIXED["B"] + "/.claude/skills/bat-incremental-implementation/SKILL.md"]
    return out


def corpus_text():
    return "\n".join(L.squash("\n".join(L.read(p))) for p in corpus_paths() if os.path.exists(p))


def cite_after(after):
    """Return (key, first line, last line) when a quote is followed by an R, I or B/AGENTS.md cite, else None."""
    m = re.match(r"\s*\((?:[^()]*?;\s*)?(R|I):(\d+)(?:-(\d+))?", after)
    if m:
        return m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
    m = re.match(r"\s*\(B/AGENTS\.md:(\d+)(?:-(\d+))?", after)
    return ("AGENTS", int(m.group(1)), int(m.group(2) or m.group(1))) if m else None


def cited_text(c):
    path = L.AGENTS if c[0] == "AGENTS" else L.SINGLE[c[0]]
    src = L.lines_of(path)
    return L.squash("\n".join(src[c[1] - 1:c[2]]))


def check_quotes(lines, name, general):
    """A quote followed by an R, I or AGENTS cite must sit word for word on THAT line; any other quote anywhere in the sources."""
    for i, ln in enumerate(lines, 1):
        stripped = re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), ln)
        for m in re.finditer(r'"([^"]*)"', stripped):
            q = m.group(1)
            if len(q) < 6 or " " not in q.strip():
                continue
            where = "%s:%d" % (name, i)
            if "..." in q or "…" in q:
                L.fail("S5", where, "quote has an ellipsis (never shorten a quote): " + q[:60])
                continue
            c = cite_after(stripped[m.end():m.end() + 60])
            text = cited_text(c) if c else general
            if L.squash(q) not in text:
                L.fail("S5", where, "quote not found word for word %s: %s" % ("on the cited line" if c else "in any source", q[:70]))


def check_paths(lines, name, roots, created):
    for i, ln in enumerate(lines, 1):
        if re.match(r"^- \w+ = ", ln):
            continue
        for tok in L.PATH_RE.findall(re.sub(r"(?<=\w):\d+(-\d+)?", "", ln)):
            tok = tok.rstrip(".,;:)]")
            if any(c in tok for c in "<*…{"):
                continue
            real = L.absolute(tok, roots)
            if real and os.path.exists(real):
                continue
            k = real.rstrip("/") if real else ""
            rel = any(k == c or k.startswith(c + "/") or c.startswith(k + "/") for c in list(created) + L.CREATED_DIRS)
            if not rel and not L.CREATED_NOTE.search(ln):
                L.fail("S6", "%s:%d" % (name, i), "path does not exist and no task lists it under Files: " + tok)


def check_private(lines, name):
    for i, ln in enumerate(lines, 1):
        m = L.PRIVATE.search(ln.replace("pv-arichards", ""))
        if m:
            L.fail("S7", "%s:%d" % (name, i), "private word: " + m.group(0))


def words_block(lines):
    out, on = [], False
    for ln in lines:
        if ln.startswith("## "):
            on = bool(re.match(r"^## .*Words", ln))
            continue
        if on:
            out.append(ln)
    return out


def body_outside_words(lines):
    wset, in_code, out = set(words_block(lines)), False, []
    for ln in lines:
        if ln.startswith("```"):
            in_code = not in_code
        elif not in_code and ln not in wset:
            out.append(ln)
    return out


def check_jargon(lines, name):
    words = "\n".join(words_block(lines)).lower()
    body = re.sub(r"`[^`]*`", " ", "\n".join(body_outside_words(lines)))
    for term in L.JARGON:
        tail = "" if term in L.STEMS else r"s?(?![a-z])"
        if re.search(r"(?i)(?<![\w./-])" + re.escape(term) + tail, body) and term.lower() not in words:
            L.fail("S9", name, "technical term used but not in the Words list: " + term)


def strip_noise(ln):
    ln = re.sub(r"`[^`]*`", " ", ln)
    ln = L.CITE_ANY_RE.sub(" ", ln)
    ln = re.sub(r"\d{4}-\d{2}-\d{2}|\b\d+(\.\d+)+\b|\b[A-Z]{1,2}-?\d+\b|^\s*\d+\.\s|(?<=[A-Za-z])\d+|Piece \d+|task \d+", " ", ln)
    return re.sub(r"\(mine: [^)]*\)", " ", ln)


def number_hits(ln):
    hits = []
    for m in NUM_RE.finditer(strip_noise(ln)):
        tok = m.group(1)
        if tok.isdigit() and int(tok) < 2:
            continue
        hits.append(m.group(0))
    return hits


def check_numbers(lines, name):
    in_code = False
    for i, ln in enumerate(lines, 1):
        if ln.startswith("```"):
            in_code = not in_code
            continue
        if in_code or ln.startswith("#"):
            continue
        hits = number_hits(ln)
        sourced = L.CITE_ANY_RE.search(ln) or ("ⁱⁿᶠ" in ln and REASON_RE.search(ln))
        if hits and not sourced:
            L.fail("S11", "%s:%d" % (name, i), "number with no source or no reason it could not be sourced: %r" % hits[0])


def picks_listed(plan):
    start = next((i for i, ln in enumerate(plan) if ln.startswith("## ") and "Questions" in ln), len(plan))
    return start, {m.group(1).strip() for ln in plan[start:] for m in [re.match(r"^- \(mine: ([^)]+)\)", ln)] if m}


def check_picks(spec, plan):
    start, listed = picks_listed(plan)
    for name, lines in (("spec", spec), ("plan", plan[:start])):
        for i, ln in enumerate(lines, 1):
            ln = re.sub(r"`[^`]*`", " ", ln)  # a (mine: ...) shown inside backticks is an example, not a pick
            for m in re.finditer(r"\(mine\b(?::\s*([^)]+))?\)", ln):
                if ln[max(0, m.start() - 1):m.start()] == '"':
                    continue
                label = (m.group(1) or "").strip()
                if not label:
                    L.fail("S10", "%s:%d" % (name, i), "a bare (mine) with no label; write (mine: label) and list it under Questions")
                elif label not in listed:
                    L.fail("S10", "%s:%d" % (name, i), "(mine: %s) is not listed in the picks list under Questions" % label)
