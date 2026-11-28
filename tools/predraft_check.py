#!/usr/bin/env python3
"""predraft_check.py: run every scriptable pre-draft / pre-review check on a draft file
and on the files it cites. Written 2026-11-04 from the causes in
drafts/why-drafts-fail-2026-11-04.md.

Usage:
    python3 tools/predraft_check.py DRAFT.md [--checks-dir DIR] [--no-color]

Exit code: 0 = no FAIL, 1 = at least one FAIL, 2 = could not run (fail closed).
FAIL = a defect the script can prove. WARN = needs a person to look. INFO = counted only.

The checks assume the draft's own conventions (the format used by guard-piece-2-spec.md):
  * a "Sources, by short name" list: `- short name = `/abs/path``
  * citations written `short name:LINE`, `short name:LO-HI`, `short name:12, :15-16`
  * marks  ˢʳᶜ (opened or run this session)  and  ⁱⁿᶠ (anything else)
  * a "(mine: question name)" tag on every choice Jackson did not make
  * sections for Jackson: everything under "# PART A" and "# OPEN FOR JACKSON", plus
    any line containing "For Jackson:".
A check that cannot establish its answer (file unreadable, convention missing) reports FAIL,
never a silent pass.
"""
import hashlib
import os
import re
import sys
import time

SRC = "ˢʳᶜ"   # ˢʳᶜ
INF = "ⁱⁿᶠ"   # ⁱⁿᶠ

results = []  # (check_id, level, line, message)
checked = {}  # check_id -> number of items the check actually looked at


def tick(cid, n=1):
    checked[cid] = checked.get(cid, 0) + n


def add(cid, level, line, msg):
    results.append((cid, level, line, msg))


def norm(s):
    s = s.lower()
    s = re.sub(r"[`*_\"]", "", s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("—", "-").replace("–", "-").replace("…", "...")
    return re.sub(r"\s+", " ", s).strip()


_file_cache = {}


def jn(rows):
    """Join source lines for quote matching; drop leading comment stars of .d.ts blocks."""
    return " ".join(re.sub(r"^\s*\*\s?", "", x) for x in rows)


def read_lines(path):
    """Return list of lines or None if unreadable. Cached."""
    if path in _file_cache:
        return _file_cache[path]
    try:
        with open(path, encoding="utf-8", errors="strict") as f:
            data = f.read().split("\n")
    except (OSError, UnicodeDecodeError):
        data = None
    _file_cache[path] = data
    return data


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 2
    draft = os.path.abspath(argv[1])
    checks_dir = None
    if "--checks-dir" in argv:
        checks_dir = argv[argv.index("--checks-dir") + 1]
    lines0 = read_lines(draft)
    if lines0 is None:
        print("FAIL: cannot read draft %s" % draft)
        return 2
    L = [""] + lines0  # 1-indexed
    N = len(L) - 1
    if checks_dir is None:
        # drafts/ and checks/ are siblings in the workspace
        checks_dir = os.path.join(os.path.dirname(os.path.dirname(draft)), "checks")

    # ---------- structure ----------
    in_code = [False] * (N + 1)
    fence = False
    for i in range(1, N + 1):
        if L[i].lstrip().startswith("```") or L[i].lstrip().startswith("~~~"):
            in_code[i] = True
            fence = not fence
        else:
            in_code[i] = fence

    def find_line(rx, start=1):
        for i in range(start, N + 1):
            if re.match(rx, L[i]):
                return i
        return None

    a_start = find_line(r"# PART A")
    b_start = find_line(r"# PART B")
    open_start = find_line(r"# OPEN FOR JACKSON")
    jack = [False] * (N + 1)
    if a_start and b_start:
        for i in range(a_start, b_start):
            jack[i] = True
    else:
        add("S0", "WARN", 0, "no '# PART A' / '# PART B' headings: Jackson-facing part A not found, code checks skip it")
    if open_start:
        for i in range(open_start, N + 1):
            jack[i] = True
    else:
        add("S0", "FAIL", 0, "no '# OPEN FOR JACKSON' section: nothing can be matched to (mine) items")
    for i in range(1, N + 1):
        if "For Jackson:" in L[i]:
            jack[i] = True

    # ---------- short names (B0) ----------
    names = {}   # short name -> abs path
    memory_dir = None
    b0 = find_line(r"#+ B0\.")
    if b0:
        i = b0 + 1
        while i <= N and not re.match(r"#+ ", L[i]):
            m = re.match(r"- (.+?) = (.*)$", L[i])
            if m:
                nm, rhs = m.group(1).strip(), m.group(2)
                pm = re.search(r"`(/[^`]+)`", rhs)
                if pm:
                    p = pm.group(1)
                    if "<name>" in p:
                        memory_dir = p.split("<name>")[0]
                        names[nm] = None
                    elif "..." in p:
                        names[nm] = None
                    else:
                        names[nm] = p
                else:
                    names[nm] = None
            i += 1
    else:
        add("P2", "WARN", 0, "no 'B0. Sources, by short name' section: only full-path citations can be checked")
    named = sorted([n for n, p in names.items() if p], key=len, reverse=True)

    # ---------- citations ----------
    # list of (line, file, lo, hi, label)
    cites = []
    tail = r"((?:\s*,\s*:?\d+(?:-\d+)?)*)"
    for i in range(1, N + 1):
        if in_code[i]:
            continue
        text = L[i]
        spans = []
        for nm in named:
            for m in re.finditer(re.escape(nm) + r":(\d+(?:-\d+)?)" + tail, text):
                spans.append((m.start(), nm, names[nm], m.group(1) + m.group(2)))
        for m in re.finditer(r"memory\s+`([\w\-]+)(?:\.md)?`:(\d+(?:-\d+)?)" + tail, text):
            if memory_dir:
                spans.append((m.start(), "memory " + m.group(1), os.path.join(memory_dir, m.group(1) + ".md"), m.group(2) + m.group(3)))
        for m in re.finditer(r"`(/[^`]+?):(\d+(?:-\d+)?)" + tail + "`?", text):
            spans.append((m.start(), m.group(1), m.group(1), m.group(2) + m.group(3)))
        for pos, nm, path, nums in spans:
            for part in re.findall(r"\d+(?:-\d+)?", nums):
                lo, hi = (int(x) for x in part.split("-")) if "-" in part else (int(part), int(part))
                cites.append((i, path, lo, hi, nm, pos))

    seen = set()
    for (ln, path, lo, hi, nm, _pos) in cites:
        key = (ln, path, lo, hi)
        if key in seen:
            continue
        seen.add(key)
        data = read_lines(path)
        if data is None:
            add("P2", "FAIL", ln, "cannot read %s (cited as '%s:%d-%d'): cannot establish the citation" % (path, nm, lo, hi))
            continue
        if lo < 1 or hi < lo or hi > len(data):
            add("P2", "FAIL", ln, "'%s:%d-%d' is past the end of %s (%d lines)" % (nm, lo, hi, os.path.basename(path), len(data)))
            continue
        if not any(x.strip() for x in data[lo - 1:hi]):
            add("P2", "FAIL", ln, "'%s:%d-%d' is blank in %s" % (nm, lo, hi, os.path.basename(path)))
            continue
        add("P2", "PASS", ln, "%s:%d-%d" % (nm, lo, hi))

    # ---------- absolute paths ----------
    pathre = re.compile(r"`(/[^`\n]+)`|(/(?:Users|private|tmp|var|Library)/[^\s`'\"<>|)\]]*)")
    path_lines = {}
    for i in range(1, N + 1):
        for m in pathre.finditer(L[i]):
            p = m.group(1) or m.group(2)
            p = re.sub(r":\d+(?:-\d+)?(?:,\s*:?\d+(?:-\d+)?)*$", "", p)
            p = p.rstrip(".,;:)")
            if not p.startswith(("/Users", "/private", "/tmp", "/var", "/Library")):
                continue
            if "..." in p or "<" in p or p.startswith("/absolute/"):
                continue
            path_lines.setdefault(p, []).append(i)
    volatile = []
    for p, lns in sorted(path_lines.items()):
        if not os.path.exists(p):
            add("P1", "FAIL", lns[0], "path does not exist: %s (also lines %s)" % (p, ",".join(map(str, lns[1:6])) or "-"))
        else:
            add("P1", "PASS", lns[0], p)
            if p.startswith("/private/tmp") or p.startswith("/tmp"):
                volatile.append((lns[0], p))
    if volatile:
        add("P1", "WARN", volatile[0][0], "%d cited paths live under /private/tmp (lost on reboot or cleanup); copy the evidence into the workspace before relying on it: %s" % (len(volatile), "; ".join(os.path.basename(p) for _, p in volatile[:6])))

    # ---------- quotes in cited lines ----------
    qre = re.compile(r"\"([^\"\n]{12,})\"|“([^”\n]{12,})”")
    by_line = {}
    for (ln, path, lo, hi, nm, pos) in cites:
        by_line.setdefault(ln, []).append((path, lo, hi, nm, pos))
    for i in range(1, N + 1):
        if in_code[i]:
            continue
        for m in qre.finditer(L[i]):
            q = m.group(1) or m.group(2)
            # a real quote opens on a word and does not end on a space; anything else is a
            # pair of quote marks matched across two different quotes
            if not (q[0].isalnum() or q[0] in "*\u2026`'(") or q[-1].isspace():
                continue
            if re.search(r"\u2026|\.\.\.", q) and not q.strip().startswith("/"):
                add("P4", "FAIL", i, "quote is shortened with an ellipsis (rule: exact quotes, never '...'): \"%s\"" % q[:70])
            if i not in by_line:
                continue
            # the citation that belongs to this quote: next one within 90 chars after it, else the nearest before it
            after = [c for c in by_line[i] if 0 <= c[4] - m.end() <= 90]
            bound = any(0 <= c[4] - m.end() <= 25 for c in by_line[i])
            before = [c for c in by_line[i] if 0 <= m.start() - c[4] <= 90]
            mine_c = after or before
            if not mine_c:
                continue
            nq = norm(q)
            if re.search(r"\.\.\.", nq):
                nq = nq.split("...")[0].strip()
            if len(nq) < 10:
                continue
            in_range = elsewhere = near = readable = False
            for (path, lo, hi, nm, _p) in mine_c:
                data = read_lines(path)
                if data is None:
                    continue
                readable = True
                if nq in norm(jn(data[lo - 1:hi])):
                    in_range = True
                if nq in norm(jn(data[max(0, lo - 4):hi + 3])):
                    near = True
                if nq in norm(jn(data)):
                    elsewhere = True
            if not readable:
                add("P3", "FAIL", i, "quote cannot be checked, cited file unreadable: \"%s\"" % q[:60])
            elif in_range:
                add("P3", "PASS", i, "quote found in cited lines")
            elif near:
                add("P3", "WARN", i, "quote found within 3 lines of the cited range, not inside it: \"%s\"" % q[:60])
            elif elsewhere:
                add("P3", "FAIL" if bound else "WARN", i, "quote is in the cited file but NOT at the cited line(s): \"%s\"" % q[:60])
            elif bound:
                add("P3", "FAIL", i, "quote directly followed by a citation, but the words are not in the cited lines (altered or wrong source): \"%s\"" % q[:70])
            else:
                add("P3", "WARN", i, "quote with a citation nearby is not in the cited file (own wording, or the cite belongs to another phrase); read it: \"%s\"" % q[:60])

    # ---------- marks have a locator; absence claims show the search ----------
    loc = re.compile(r"[\w\-]:\d+|/(?:Users|private|tmp)/|https?://|\((?:run|read|ls|grep|`ls`)|this session|\bgrep\b|\bran\b|`claude |\bls\b")
    no_loc = []
    partA_src = 0
    for i in range(1, N + 1):
        if in_code[i] or SRC not in L[i]:
            continue
        if a_start and b_start and a_start <= i < b_start:
            partA_src += L[i].count(SRC)
            continue
        if i in by_line or loc.search(L[i]):
            continue
        no_loc.append(i)
    for i in no_loc:
        add("P5", "WARN", i, "%s mark with no file:line, path, URL or run note on the same line: %s" % (SRC, L[i].strip()[:90]))
    if a_start and b_start:
        b1 = find_line(r"#+ B1\.")
        rows = 0
        if b1:
            j = b1 + 1
            while j <= N and not re.match(r"#{1,2} ", L[j]) and not re.match(r"### B1b", L[j]):
                if re.match(r"\|(?!\s*-)", L[j]) and not L[j].startswith("| Part A"):
                    rows += 1
                j += 1
        add("P5", "INFO", a_start, "Part A carries %d %s marks; their locators must be in B1 (%d rows). Script cannot match them one to one." % (partA_src, SRC, rows))
    absre = re.compile(r"\b(no file|nowhere|no such|does not exist|not in any|found no|none of|never appears|no [a-z]+ (?:exists|holds))\b", re.I)
    for i in range(1, N + 1):
        if in_code[i] or SRC not in L[i]:
            continue
        if absre.search(L[i]) and not re.search(r"grep|\bls\b|search|scan|\bfind\b|ran\b|\brun\b", L[i], re.I):
            add("P6", "WARN", i, "absence claim marked %s without the search that shows it: %s" % (SRC, L[i].strip()[:90]))

    # ---------- (mine) tags vs Open section ----------
    titles = {}
    blocks = {}
    if open_start:
        cur = None
        for i in range(open_start, N + 1):
            m = re.match(r"\*\*(.+?)\.\*\*", L[i])
            if m:
                cur = norm(m.group(1))
                titles[cur] = i
                blocks[cur] = [(i, L[i][m.end():])]
            elif cur:
                blocks[cur].append((i, L[i]))
    tag = re.compile(r"\(mine(?::\s*([^)]*))?\)")
    mine_counts = {}
    for i in range(1, N + 1):
        if in_code[i] or "= a choice neither" in L[i]:
            continue
        for m in tag.finditer(L[i]):
            nm = norm(m.group(1) or "")
            if nm == "question name":
                continue
            tick("M1")
            if not nm:
                add("M1", "FAIL", i, "(mine) with no question name: cannot be matched to the Open section")
                continue
            mine_counts[nm] = mine_counts.get(nm, 0) + 1
            if nm not in titles:
                add("M1", "FAIL", i, "(mine: %s) has no question titled that in the Open section" % nm)
    if mine_counts:
        add("M1", "INFO", 0, "(mine) tags by question: " + ", ".join("%s=%d" % kv for kv in sorted(mine_counts.items())))
    for t, ln in titles.items():
        tick("M2")
        tick("M3")
        if not any("Needed before" in x for _, x in blocks[t]):
            add("M2", "FAIL", ln, "Open question '%s' has no 'Needed before ...' line" % t)
    # independence: a block that points at another question
    for t, blk in blocks.items():
        txt = " ".join(x for _, x in blk)
        for o in titles:
            if o == t:
                continue
            for w in o.split():
                if len(w) >= 5 and w != "question" and re.search(r"\bquestions?\b[^.\n]{0,25}\b%s\b" % re.escape(w), txt, re.I):
                    add("M3", "WARN", titles[t], "Open question '%s' points at question '%s'; the section says none waits on another" % (t, o))
                    break

    # numbers that look like a chosen limit but carry no source and no (mine) tag
    limit_re = re.compile(r"\b\d+(?:\.\d+)?\s?(?:seconds?|secs?|ms|milliseconds|minutes?|tokens|characters|retries|MiB|MB)\b|\b(?:one|two|three|four|five|six|seven|eight|nine|ten) retr(?:y|ies)\b", re.I)
    for i in range(1, N + 1):
        if in_code[i] or jack[i] or not limit_re.search(L[i]):
            continue
        tick("M4")
        if i in by_line or "(mine" in L[i] or re.search(r"https?://|rules file|memory `|project instructions", L[i]):
            continue
        add("M4", "WARN", i, "a number that looks like a chosen limit has no source and no (mine) tag: %s" % L[i].strip()[:90])

    # ---------- cross-references ----------
    bdef = set()
    for i in range(1, N + 1):
        m = re.match(r"#{2,4} B(\d+)([a-z]?)\b", L[i])
        if m:
            bdef.add("B" + m.group(1) + m.group(2))
    fdef = set()
    for i in range(1, N + 1):
        m = re.match(r"- F(\d+)\.", L[i])
        if m:
            fdef.add("F" + m.group(1))
    for i in range(1, N + 1):
        if in_code[i]:
            continue
        for m in re.finditer(r"\bB(\d+)([a-z]?)\b", L[i]):
            ref = "B" + m.group(1) + m.group(2)
            tick("X1")
            if bdef and ref not in bdef and not re.match(r"#{2,4} B", L[i]):
                add("X1", "FAIL", i, "reference to section %s, no such heading" % ref)
        for m in re.finditer(r"\bF(\d+)\b", L[i]):
            tick("X2")
            if fdef and ("F" + m.group(1)) not in fdef and not re.search(r"rules file|doubt file|finding", L[i][max(0, m.start() - 20):m.start()]):
                add("X2", "FAIL", i, "reference to fail rule F%s, not defined" % m.group(1))
        for m in re.finditer(r"question\s+[\"“]([^\"”]+)[\"”]", L[i]):
            t = norm(m.group(1))
            tick("X3")
            if titles and t not in titles:
                add("X3", "FAIL", i, "refers to question \"%s\"; no Open question has that title" % m.group(1))
        m = re.search(r"Needs answers to:\s*([^.]+)\.", L[i])
        if m and titles:
            for item in [norm(x) for x in m.group(1).split(",")]:
                tick("X3")
                if item and item not in titles:
                    add("X3", "FAIL", i, "build step needs answer '%s'; no Open question has that title" % item)
    # findings from the receipt named as "doubt file" (or any checks/ receipt in the first 12 lines)
    receipt = None
    for i in range(1, min(N, 12) + 1):
        m = re.search(r"`(/[^`]*?/checks/[^`]+\.md)`", L[i])
        if m:
            receipt = m.group(1)
            break
    if receipt:
        rdata = read_lines(receipt)
        if rdata is None:
            add("X4", "FAIL", 0, "cannot read the receipt named at the top: %s" % receipt)
        else:
            fnums = set()
            for x in rdata:
                m = re.match(r"#{2,4} (\d+)\.|^\s{0,3}(\d{1,3})\. ", x)
                if m:
                    fnums.add(int(m.group(1) or m.group(2)))
            mapped = set()
            sec = find_line(r"#+ B\d+\. Where each of the")
            if sec:
                j = sec + 1
                while j <= N and not re.match(r"#{1,2} |---", L[j]):
                    m = re.match(r"\|\s*(\d+)\s", L[j])
                    if m:
                        mapped.add(int(m.group(1)))
                    j += 1
            claim = re.search(r"The (\d+) problems", " ".join(L[1:15]))
            if claim and int(claim.group(1)) != len(fnums):
                add("X4", "FAIL", 0, "draft says %s problems; receipt numbers %d findings" % (claim.group(1), len(fnums)))
            missing = sorted(fnums - mapped)
            if not sec:
                add("X4", "FAIL", 0, "no 'Where each of the N problems went' table: cannot show every finding was applied")
            elif missing:
                add("X4", "FAIL", sec, "receipt findings with no row in the 'where it went' table: %s" % missing)
            else:
                add("X4", "PASS", sec, "all %d receipt findings have a row" % len(fnums))
            for i in range(1, N + 1):
                for m in re.finditer(r"(?:doubt file|receipt) finding (\d+)", L[i]):
                    if int(m.group(1)) not in fnums:
                        add("X4", "FAIL", i, "cites finding %s; receipt has no such finding" % m.group(1))
    # criteria: defined once, used elsewhere, and build-step check lists name real ones
    crit = {}
    csec = find_line(r"#+ B?\d*\.?\s*Success criteria")
    if csec:
        j = csec + 1
        while j <= N and not re.match(r"#{1,2} ", L[j]):
            m = re.match(r"- \*\*(.+?)\.\*\*", L[j])
            if m:
                crit[norm(m.group(1))] = j
            j += 1
        full = norm(" ".join(L[1:N + 1]))
        for c, ln in crit.items():
            tick("X5")
            others = norm(" ".join(L[k] for k in range(1, N + 1) if k != ln))
            if c not in others:
                add("X5", "FAIL", ln, "criterion '%s' is named nowhere else (no build step or test points at it)" % c)
        for i in range(1, N + 1):
            m = re.search(r"Check(?: \(separate agent\))?:\s*(.+)$", L[i])
            if m and not in_code[i]:
                first = re.split(r"\.\s+(?=[A-Z])", m.group(1))[0]
                items = [norm(re.sub(r"\([^)]*\)", "", x)).strip(" .") for x in first.split(",")]
                hits = [x for x in items if x in crit or any(c.startswith(x) for c in crit if x)]
                if len(hits) >= 2:
                    for x in items:
                        if x and x not in hits and not re.match(r"(every|plus|live)", x):
                            add("X5", "WARN", i, "build-step check names '%s', which is not a success criterion" % x)
    else:
        add("X5", "WARN", 0, "no 'Success criteria' section found")

    # ---------- Jackson-facing text: codes, file:line, banned words ----------
    allow = {"UTF-8", "SHA256", "GPT-4"}
    code_re = re.compile(r"\b[A-Za-z]{1,4}-?\d{1,5}[a-z]?\b")
    flc = re.compile(r"[\w.\-]+:\d{1,6}\b")
    apol = re.compile(r"\b(sorry|apolog\w*|forgive me|my bad|my mistake|my fault|I regret)\b", re.I)
    agree = re.compile(r"\b(you['’]?re|you are) (absolutely |completely |totally )?right\b|great question", re.I)
    for i in range(1, N + 1):
        if not jack[i] or in_code[i]:
            continue
        tick("C1")
        tick("C2")
        tick("C3")
        t = L[i].replace(SRC, "").replace(INF, "")
        stripped = re.sub(r"\"[^\"\n]*\"|“[^”\n]*”", "", t)
        bt = re.findall(r"`[^`]+`", stripped)
        if bt:
            add("C3", "WARN", i, "backticked technical text in a Jackson part: %s" % ", ".join(bt[:3]))
        plain = re.sub(r"`[^`]*`", "", stripped)
        for m in code_re.finditer(plain):
            tok = m.group(0)
            if tok in allow or re.fullmatch(r"\d.*", tok):
                continue
            add("C1", "FAIL", i, "code-like label '%s' in a Jackson part (he asked for no codes)" % tok)
        for m in flc.finditer(plain):
            add("C3", "FAIL", i, "file:line style reference '%s' in a Jackson part" % m.group(0))
        hit = apol.search(plain) or agree.search(plain)
        if hit:
            lvl = "WARN" if hit.group(0).lower().startswith("apolog") and not re.search(r"\bI apolog", plain) else "FAIL"
            add("C2", lvl, i, "banned phrase (apology or 'you're right') in a Jackson part: %s" % hit.group(0))
        if re.search(r"\bbattery\b", plain):
            add("C2", "FAIL", i, "lowercase 'battery' (proper name: Battery)")
        if re.search(r"\bKit\b", plain) or "WLU" in plain:
            add("C2", "FAIL", i, "old team name (Kit/WLU); team is KITT")
        if re.search(r"\bAndre\b", plain):
            add("C2", "FAIL", i, "'Andre' in a Jackson part (call him Jackson)")
        nums = re.findall(r"(?<![\w.\-])\d+(?:\.\d+)?(?![\w\-])", re.sub(r"\d{4}-\d\d-\d\d", "", plain))
        if nums:
            add("C3", "WARN", i, "numerals in a Jackson part (%s): %s" % (",".join(nums[:4]), L[i].strip()[:70]))

    # ---------- round counter and status ----------
    title = L[1] if N else ""
    vm = re.search(r"version (\d+)", title)
    base = os.path.basename(draft)
    related = []
    if os.path.isdir(checks_dir):
        for fn in sorted(os.listdir(checks_dir)):
            fp = os.path.join(checks_dir, fn)
            if not fn.endswith(".md"):
                continue
            d = read_lines(fp)
            if d and any(base in x for x in d[:60]):
                related.append(fn)
    else:
        add("R1", "FAIL", 0, "checks dir not found: %s (cannot count review rounds)" % checks_dir)
    ver = int(vm.group(1)) if vm else None
    add("R1", "INFO", 1, "title says version %s; %d receipt(s) in checks/ name this draft: %s" % (ver, len(related), ", ".join(related) or "none"))
    if ver is not None and ver >= 4:
        add("R1", "FAIL", 1, "this is draft %d. Rule (plans-three-drafts-max): a plan passes review in 3 drafts at most; draft 3 failing means stop and tell Jackson what is open" % ver)
    elif len(related) >= 3:
        add("R1", "FAIL", 1, "%d reviews already name this draft: stop and tell Jackson what is open" % len(related))
    sm = None
    tick("R2")
    for i in range(1, min(N, 6) + 1):
        sm = re.match(r"Status:\s*(\w+)", L[i])
        if sm:
            break
    if not sm:
        add("R2", "FAIL", 0, "no 'Status:' line near the top (project rule: no receipt means UNCHECKED)")
    elif sm.group(1).upper() != "UNCHECKED":
        newest = max([os.path.getmtime(os.path.join(checks_dir, f)) for f in related] or [0])
        if newest < os.path.getmtime(draft):
            add("R2", "FAIL", i, "status says %s but no receipt in checks/ is newer than the draft" % sm.group(1))
    else:
        add("R2", "INFO", i, "status UNCHECKED (correct while no separate agent has checked this version)")

    # ---------- enumeration hint (left-out items) ----------
    stop = set("which about their there would these those other where while should could between before after under using never always every".split())
    for (ln, path, lo, hi, nm, _pos) in cites:
        if hi - lo < 2 or hi - lo > 14 or not path.endswith(".md"):
            continue
        data = read_lines(path)
        if not data or hi > len(data):
            continue
        tick("E1")
        items = [x for x in data[lo - 1:hi] if re.match(r"\s*(?:[-*]|\d+\.)\s+\S|\|", x)]
        if len(items) < 3:
            continue
        miss = 0
        draftline = norm(L[ln])
        for it in items:
            toks = sorted({w for w in re.findall(r"[a-z]{6,}", norm(it)) if w not in stop}, key=len, reverse=True)[:3]
            if toks and not any(w in draftline for w in toks):
                miss += 1
        if miss:
            add("E1", "INFO", ln, "cites %s:%d-%d, which holds %d list items; %d show no word echoed on this line (check nothing was left out)" % (nm, lo, hi, len(items), miss))

    return report(draft, N, L, related)


def report(draft, N, L, related):
    with open(draft, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()[:16]
    print("predraft_check.py  %s" % time.strftime("%Y-%m-%d %H:%M:%S"))
    print("draft: %s (%d lines, sha256 %s)" % (draft, N, sha))
    order = ["S0", "P1", "P2", "P3", "P4", "P5", "P6", "M1", "M2", "M3", "M4", "X1", "X2", "X3", "X4", "X5", "C1", "C2", "C3", "R1", "R2", "E1"]
    desc = {
        "S0": "structure found", "P1": "cited absolute paths exist", "P2": "cited file:line exists and is not blank",
        "P3": "quoted words are at the cited line", "P4": "no quote shortened with an ellipsis",
        "P5": "%s mark has a locator" % SRC, "P6": "absence claims show the search",
        "M1": "every (mine) tag has an Open question", "M2": "every Open question says what it blocks",
        "M3": "Open questions are independent", "M4": "chosen limits carry a source or (mine)", "X1": "section references resolve", "X2": "fail-rule references resolve",
        "X3": "question names resolve", "X4": "every receipt finding has a row", "X5": "criteria are used and defined",
        "C1": "no codes in Jackson parts", "C2": "no banned words in Jackson parts", "C3": "no file:line, backticks or numerals in Jackson parts",
        "R1": "draft number within 3", "R2": "status and receipt", "E1": "cited lists echoed (hint only)",
    }
    fails = warns = 0
    print()
    print("%-4s %-52s %5s %5s %5s %7s" % ("id", "check", "FAIL", "WARN", "PASS", "looked"))
    for cid in order:
        rs = [r for r in results if r[0] == cid]
        if not rs and not checked.get(cid):
            if cid == "S0":
                continue
            print("%-4s %-52s  NOT RUN (found nothing to check; a check that looked at nothing is not a pass)" % (cid, desc.get(cid, "")))
            continue
        f = sum(1 for r in rs if r[1] == "FAIL")
        w = sum(1 for r in rs if r[1] == "WARN")
        p = sum(1 for r in rs if r[1] == "PASS")
        fails += f
        warns += w
        looked = checked.get(cid, 0) + p + f + w if cid not in ("P3",) else p + f + w
        print("%-4s %-52s %5d %5d %5d %7d" % (cid, desc.get(cid, ""), f, w, p, looked))
    print()
    print("TOTAL: %d FAIL, %d WARN" % (fails, warns))
    print()
    for cid in order:
        for (c, lvl, ln, msg) in results:
            if c == cid and lvl in ("FAIL", "WARN", "INFO"):
                print("[%s] %s line %d: %s" % (lvl, c, ln, msg))
    print()
    print("RESULT: %s" % ("FAIL (do not send to review)" if fails else "no scriptable FAIL; WARN items still need a reader"))
    return 1 if fails else 0


def selftest():
    """Prove the checks can fail: build a draft with known defects and require each check to fire."""
    import tempfile
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, "drafts"))
    os.makedirs(os.path.join(d, "checks"))
    src = os.path.join(d, "src.md")
    open(src, "w").write("- horizon turquoise\n- meadow emerald\n- umbrella platypus\n- narwhal aardvark\n")
    rc = os.path.join(d, "checks", "r.md")
    open(rc, "w").write("# review\n### 1. first\n### 2. second\n")
    dr = os.path.join(d, "drafts", "toy-spec.md")
    open(dr, "w").write("\n".join([
        "# toy, piece 9 (version 4)",
        "",
        "Status: UNCHECKED. The 2 problems are in `%s`." % rc,
        "",
        "# PART A. FOR JACKSON",
        "Fix T20 next. Sorry about that. See src:1.",
        "# PART B. FOR THE BUILDER",
        "## B0. Sources, by short name",
        "- src = `%s`" % src,
        "## B1. Facts",
        "- F1. a fail rule",
        "A claim ˢʳᶜ and nothing else. No file holds the answer ˢʳᶜ. Rule F9 applies; see question \"ghost\". Wait 45 seconds between tries.",
        "Coverage line cites src:1-4 only.",
        "A fact ˢʳᶜ (src:1). Quote \"the sky is purple today\" (src:1). Cut quote \"the sky is blue and so\u2026\" ok.",
        "Bad cite src:99. Missing `/Users/nobody/none.txt` here. A choice (mine: ghost question). See B7.",
        "## B13. Success criteria",
        "- **Lonely rule.** Nothing points here.",
        "## B19. Where each of the 2 problems went",
        "| 1 | done |",
        "# OPEN FOR JACKSON",
        "**Real question.** Which? Fix: the question on second.",
        "Needed before the first step.",
        "**Second question.** Which?",
    ]))
    def run(path):
        results.clear()
        checked.clear()
        _file_cache.clear()
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            main(["x", path])
        return {(c, l) for c, l, _, _ in results}
    fired = run(dr)
    need = [("P1", "FAIL"), ("P2", "FAIL"), ("P3", "FAIL"), ("P4", "FAIL"), ("P5", "WARN"), ("P6", "WARN"), ("M1", "FAIL"),
            ("M2", "FAIL"), ("M3", "WARN"), ("M4", "WARN"), ("X1", "FAIL"), ("X2", "FAIL"), ("X3", "FAIL"), ("X4", "FAIL"),
            ("X5", "FAIL"), ("C1", "FAIL"), ("C2", "FAIL"), ("C3", "FAIL"), ("R1", "FAIL"), ("E1", "INFO")]
    # R2: the same draft claiming to be checked while no newer receipt exists
    dr2 = os.path.join(d, "drafts", "toy-spec2.md")
    open(dr2, "w").write(open(dr).read().replace("Status: UNCHECKED", "Status: CHECKED", 1))
    if ("R2", "FAIL") in run(dr2):
        fired.add(("R2", "FAIL"))
    need.append(("R2", "FAIL"))
    bad = [n for n in need if n not in fired]
    for n in need:
        print("selftest %-4s %-5s %s" % (n[0], n[1], "fires" if n in fired else "DID NOT FIRE"))
    print("SELFTEST:", "PASS (every check can fail)" if not bad else "FAIL: %s" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    try:
        sys.exit(main(sys.argv))
    except Exception as e:  # fail closed
        print("FAIL: predraft_check could not complete: %r" % (e,))
        sys.exit(2)
