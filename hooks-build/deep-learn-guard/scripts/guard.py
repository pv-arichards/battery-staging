#!/usr/bin/env python3
"""deep-learn-guard v0.5: fail-closed lifecycle hooks for Andre's deep-learn rules.

Event keys (argv[1]) -> documented hook events (code.claude.com/docs/en/hooks.md, "REF"):
  session-start  SessionStart        rules + profile as context; can't block (REF L1124-1223, L1063)
  prompt         UserPromptSubmit    health gate (decision "block") + rules digest every prompt (REF L1368-1402)
  tool-use       PostToolUse         records page opens with positive evidence; verifies receipts (REF L1991-2066)
  tool-failure   PostToolUseFailure  logged; a failed tool never counts as opened (REF L2098-2159)
  subagent-start SubagentStart       brief for subagents, also sent when the guard fails (REF L2359-2396)
  stop           Stop                decision "block" once; a failing revision gets continue:false (REF L2614-2643, L955)

Fail-closed rule: anything the guard cannot establish counts as a failure. Each handler returns one
output object; main() writes it once. If that write fails the process exits 2, which blocks on the
events that can block (REF L824-846, L876-917). A hard alarm below each hook's timeout turns a slow
run into a closed result instead of a discarded one (REF L867-870).
Standard library only; Python 3.8+.
"""
import contextlib
import datetime
import fcntl
import glob
import hashlib
import html
import json
import os
import re
import signal
import sys
import tempfile
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

VERSION = "0.5.0"
PLUGIN_ROOT = os.environ.get(
    "CLAUDE_PLUGIN_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONTEXT_CAP = 9000
PROFILE_CHARS = 3500
SENTENCE_WEIGHT = 40        # letters + digits in a sentence that make it a claim needing its own label
NUMERIC_WEIGHT = 15         # a sentence with a number needs a label from this weight up
SUPPORT_RATIO = 0.5         # share of a [Sourced] sentence's content words found on its cited page
MAX_STOPS_PER_TURN = 2
# Hard caps per event, each below that hook's timeout in hooks.json.
ALARM_S = {"session-start": 15, "prompt": 15, "tool-use": 80, "tool-failure": 15,
           "subagent-start": 15, "stop": 110}
NET_BUDGET_S = {"tool-use": 60, "stop": 90}

# Tools that can open a page. Names are the tools loaded in Andre's Cowork environment
# (MCP tools are named mcp__<server>__<tool>, REF L361) plus Claude Code's WebFetch.
OPEN_TOOLS_URL = {
    "WebFetch", "mcp__workspace__web_fetch", "mcp__Claude_Browser__navigate",
    "mcp__Claude_Browser__preview_start", "mcp__claude-in-chrome__navigate",
    "mcp__Control_Chrome__open_url",
}
OPEN_TOOLS_BATCH = {"mcp__Claude_Browser__browser_batch", "mcp__claude-in-chrome__browser_batch"}
WRITE_TOOLS = {"Write", "Edit"}
CODE_LANGS = {"python", "py", "bash", "sh", "shell", "zsh", "console", "json", "yaml", "yml", "toml",
              "js", "javascript", "ts", "typescript", "jsx", "tsx", "html", "css", "sql", "go", "rust",
              "java", "c", "cpp", "csharp", "cs", "ruby", "php", "swift", "kotlin", "diff", "xml",
              "powershell", "ps1", "dockerfile", "makefile", "ini", "graphql", "regex"}

LABEL_RE = re.compile(r"\[\s*(Sourced|Inference|Judgment|Unverified)\b[^\]\n]{0,60}\](?!\()", re.I)
LABEL_LIST_RE = re.compile(
    r"(\[\s*(Sourced|Inference|Judgment|Unverified)\s*\][\s,;/]*(?:(?:or|and)\s+)?){3,}", re.I)
OPINION_RE = re.compile(
    r"\b(i|i'd|i'm|i'll|my|me|we|recommend|recommended|suggest|should|would|could|might|prefer|better|"
    r"best|worse|worst|worth|analogy|like a|think of|imagine|rule of thumb|opinion|view|feel|advice|"
    r"choose|pick|easiest|simplest|clearer|cleaner)\b", re.I)
REASONING_RE = re.compile(
    r"\b(so|therefore|thus|hence|suggests|implies|implying|likely|probably|because|follows|"
    r"means that|which means|based on|from this|from that|if that holds|e\d+)\b", re.I)
URL_RE = re.compile(u"https?://[^\\s<>\"'\\]\u2014\u2013\u3002\uff0c\u3001\u201c\u201d\u2018\u2019]+")
RECEIPT_REF_RE = re.compile(r"`checks[/\\]([^`\n]+)`|\bchecks[/\\]([^\s`'\"<>|)\]]+)", re.I)
RECEIPT_TALK_RE = re.compile(r"\b(receipts?|checks folder|checks directory)\b", re.I)
CHECK_CLAIM_RE = re.compile(
    r"(\b(i|we|a subagent|the subagent|an agent|the agent|a checker|the checker|a reviewer|it)\s+(have\s+|has\s+)?"
    r"(verified|fact-?checked|double-?checked|cross-?checked|audited|re-?checked|checked|confirmed|validated|reviewed)\b"
    r"|\b(was|were|has been|have been|got|been)\s+(independently\s+)?(verified|fact-?checked|double-?checked|"
    r"cross-?checked|audited|re-?checked|checked|confirmed|validated|reviewed)\b"
    r"|\bindependent(ly)?\s+(check|checker|agent|audit|review|verification)\w*"
    r"|\b(verified|confirmed|checked) (against|with) (the )?(source|sources|page|pages|docs|documentation)\b)", re.I)
WAIT_RE = re.compile(u"^\\s*wait\\s*([,.:;!?\u2014]|$)", re.I)
ALONE_RE = re.compile(r"^\s*(box|check)\s*[.!?]*\s*$", re.I)
CHECK_CMD_RE = re.compile(r"^\s*/check-claims\b", re.I)
REFUSAL_RE = re.compile(
    r"(not allowed|still starting|timed out|permission denied|denied by|unable to (fetch|load|reach|open)|"
    r"could not (be )?(load|fetch|reach|open)|couldn't (load|fetch|reach|open)|failed to (load|fetch|open|navigate)|"
    r"request failed|status code [45]\d\d|\bhttp [45]\d\d\b|access denied|captcha|are you a robot|just a moment|"
    r"enable javascript|<tool_use_error>|dns lookup|net::err|page could not)", re.I)
ERROR_HEAD_RE = re.compile(r"^\W*(error|failed|failure|exception)\b", re.I)
STOPWORDS = set("""about above after again against also among another because been before being below between
both could does doing down during each from further have having here hers herself himself however into itself
just more most much must myself only other ours ourselves over same should some such than that their theirs them
themselves then there these they this those through under until very were what when where which while whom
with would your yours yourself yourselves will shall every many like""".split())


class GuardError(Exception):
    """A condition the guard could not establish. Always handled as a failure."""


# ------------------------------------------------------------------ small helpers

def ctx(event, text):
    text = text.strip()
    if len(text) > CONTEXT_CAP:
        text = text[:CONTEXT_CAP - 20].rstrip() + "\n[trimmed]"
    return {"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}


def read_input():
    raw = sys.stdin.read()
    if not raw.strip():
        raise GuardError("the hook received no input on stdin")
    try:
        data = json.loads(raw)
    except ValueError:
        raise GuardError("the hook input was not valid JSON")
    if not isinstance(data, dict):
        raise GuardError("the hook input was not a JSON object")
    return data


def read_text(path, limit=None):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read(limit) if limit else fh.read()
    except OSError:
        return ""


def load_json(path, default):
    try:
        with open(path) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return default


def save_json(path, obj):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".tmp-")
    with os.fdopen(fd, "w") as fh:
        json.dump(obj, fh)
    os.replace(tmp, path)


def writable_dir(path):
    try:
        os.makedirs(path, exist_ok=True)
    except OSError:
        return False
    return os.access(path, os.W_OK | os.X_OK)


def sha(text):
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()


def norm_space(text):
    return re.sub(r"\s+", " ", (text or "").replace(u"\u200b", "")).strip()


def weight(text):
    """Letters (any script, after NFKC) plus digits, ignoring URLs."""
    t = unicodedata.normalize("NFKC", URL_RE.sub(" ", text))
    return sum(1 for ch in t if ch.isalpha() or ch.isdigit())


def content_words(text):
    t = unicodedata.normalize("NFKC", URL_RE.sub(" ", LABEL_RE.sub(" ", text))).lower()
    return [w for w in re.findall(r"[^\W\d_]{4,}", t) if w not in STOPWORDS]


def snippet(text, n=70):
    one = norm_space(text)
    return one if len(one) <= n else one[:n - 3] + "..."


# ------------------------------------------------------------------ state

def session_key(inp):
    sid = inp.get("session_id")
    if not sid:
        raise GuardError("the hook input has no session_id")
    return re.sub(r"[^A-Za-z0-9_\-]", "_", str(sid))[:80]


def state_root():
    root = os.environ.get("CLAUDE_PLUGIN_DATA")
    if not root:
        raise GuardError("CLAUDE_PLUGIN_DATA is not set, so the guard has nowhere to keep state")
    if not writable_dir(root):
        raise GuardError("CLAUDE_PLUGIN_DATA (%s) is not writable" % root)
    return root


def session_dir(inp):
    path = os.path.join(state_root(), "sessions", session_key(inp))
    os.makedirs(os.path.join(path, "pages"), exist_ok=True)
    os.makedirs(os.path.join(path, "evidence"), exist_ok=True)
    return path


@contextlib.contextmanager
def session_lock(sdir):
    """Hooks run in parallel (REF L416); every read-modify-write of session state holds this lock."""
    with open(os.path.join(sdir, ".lock"), "a") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def find_workspace(inp):
    cands = [os.environ.get("CLAUDE_PLUGIN_OPTION_WORKSPACE_DIR")]
    cwd = inp.get("cwd")
    if cwd:
        cands += [cwd, os.path.join(cwd, "jackson-richards")]
    cands += [os.environ.get("CLAUDE_PROJECT_DIR"), os.path.expanduser("~/Documents/jackson-richards")]
    cands += sorted(glob.glob("/sessions/*/mnt/jackson-richards"))
    for cand in cands:
        if cand and os.path.isfile(os.path.join(cand, "PROFILE.md")):
            return cand
    return None


def require_workspace(inp):
    ws = find_workspace(inp)
    if not ws:
        raise GuardError("PROFILE.md was not found, so the workspace (jackson-richards) is unknown")
    if not writable_dir(os.path.join(ws, "checks")):
        raise GuardError("%s/checks is not writable" % ws)
    return ws


def turn_id_of(inp, sdir):
    pid = inp.get("prompt_id")
    if pid:
        return pid
    turn = load_json(os.path.join(sdir, "turn.json"), {})
    if turn.get("turn_id"):
        return turn["turn_id"]
    raise GuardError("no prompt_id in the input and no turn record, so the turn can't be identified")


def log_event(inp, event, output, note="", turn=None):
    """Evidence log read by tests/acceptance_check.py. A log that can't be written is a failure."""
    ws = require_workspace(inp)
    rec = {"t": datetime.datetime.now().isoformat(timespec="seconds"), "v": VERSION, "event": event,
           "session": inp.get("session_id"), "prompt_id": inp.get("prompt_id"), "turn": turn,
           "agent_id": inp.get("agent_id"), "input": trim_input(inp), "output": output, "note": note}
    with open(os.path.join(ws, "checks", "hook-events.jsonl"), "a") as fh:
        fh.write(json.dumps(rec) + "\n")


def trim_input(inp):
    out = {}
    for k, v in inp.items():
        if k == "transcript_path":
            continue
        s = v if isinstance(v, str) else json.dumps(v)
        out[k] = v if len(s) <= 4000 else s[:4000] + "...[%d chars]" % len(s)
    return out


# ------------------------------------------------------------------ URLs and pages

def clean_url(url):
    url = url.strip().rstrip(".,;:!?*`_")
    while url.endswith(")") and url.count(")") > url.count("("):
        url = url[:-1].rstrip(".,;:!?*`_")
    return url


def norm_url(url):
    url = urllib.parse.unquote(clean_url(url).split("#", 1)[0])
    url = re.sub(r"^https?://", "", url, flags=re.I)
    host, _, rest = url.partition("/")
    host = re.sub(r"^www\.", "", host.lower())
    path, _, query = rest.partition("?")
    kept = [q for q in query.split("&") if q and not re.match(r"(utm_\w+|fbclid|gclid)=", q, re.I)]
    if path.endswith(".md"):
        path = path[:-3]
    base = host + "/" + path.rstrip("/")
    return (base + "?" + "&".join(sorted(kept))) if kept else base.rstrip("/")


def page_key(url):
    return hashlib.sha1(norm_url(url).encode()).hexdigest()


def response_text(resp):
    if isinstance(resp, str):
        return resp
    if isinstance(resp, list):
        return " ".join(b.get("text", "") if isinstance(b, dict) else str(b) for b in resp)
    if resp is None:
        return ""
    return json.dumps(resp)


def fetch(url, timeout):
    """(ok, text_or_reason). Any doubt is ok=False."""
    stop_at = time.time() + timeout
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 deep-learn-guard/" + VERSION})
    try:
        with urllib.request.urlopen(req, timeout=max(0.5, timeout)) as resp:
            ctype = resp.headers.get("Content-Type", "").lower()
            chunks, size = [], 0
            while size < 2_000_000:
                if time.time() > stop_at:
                    return False, "the page did not finish loading within the time limit"
                chunk = resp.read1(16384)
                if not chunk:
                    break
                chunks.append(chunk)
                size += len(chunk)
    except urllib.error.HTTPError as exc:
        return False, "HTTP %s" % exc.code
    except Exception as exc:
        return False, "fetch failed (%s)" % type(exc).__name__
    if not any(t in ctype for t in ("html", "text", "json", "xml")):
        return False, "content type %r can't be searched as text" % (ctype or "unknown")
    text = b"".join(chunks).decode("utf-8", errors="replace")
    text = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", text)
    text = html.unescape(re.sub(r"(?s)<[^>]+>", " ", text))
    if re.search(r"(?i)captcha|just a moment|enable javascript|are you a robot|access denied", text[:5000]):
        return False, "the page served a bot check instead of its content"
    return True, text


def norm_text(s):
    s = unicodedata.normalize("NFKC", s)
    for a, b in ((u"\u2019", "'"), (u"\u2018", "'"), (u"\u201c", '"'), (u"\u201d", '"'),
                 (u"\u2013", "-"), (u"\u2014", "-"), (u"\u00a0", " "), (u"\u200b", "")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", re.sub(r"[*_`]", "", s)).strip().lower()


# ------------------------------------------------------------------ receipts

URL_HEADERS = ("url", "urls", "link", "links", "source", "source url", "source link")
EXCERPT_HEADERS = ("excerpt", "quote", "verbatim")
VERDICTS = ("holds", "overstated", "wrong", "still unverified")


def split_cells(line):
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def parse_receipt(text):
    """(rows, format_failures). Every table row in the file must belong to a table that has
    Claim, Verdict, URL and excerpt columns; any other table row is a format failure."""
    rows, fails, header = [], [], None
    for n, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if not s.startswith("|"):
            if s:
                header = None
            continue
        cells = split_cells(s)
        if all(re.fullmatch(r":?-{2,}:?", c or "--") for c in cells):
            continue
        low = [c.lower().strip("* ") for c in cells]
        cols = {"url": next((i for i, c in enumerate(low) if c in URL_HEADERS), None),
                "ex": next((i for i, c in enumerate(low) if any(h in c for h in EXCERPT_HEADERS)), None),
                "claim": next((i for i, c in enumerate(low) if c.startswith("claim")), None),
                "verdict": next((i for i, c in enumerate(low) if c.startswith("verdict")), None)}
        if all(v is not None for v in cols.values()):
            header = (cols, len(cells))
            continue
        if header is None:
            fails.append("line %d is a table row outside a Claim | Verdict | URL | excerpt table" % n)
            continue
        cols, width = header
        if len(cells) != width:
            fails.append("line %d has %d cells where the table has %d (unescaped pipe?)" % (n, len(cells), width))
            continue
        urls = URL_RE.findall(cells[cols["url"]])
        rows.append({"line": n, "url": clean_url(urls[0]) if urls else None, "excerpt": cells[cols["ex"]],
                     "claim": cells[cols["claim"]], "verdict": cells[cols["verdict"]].lower().strip(" *")})
    if not rows and not fails:
        fails.append("no Claim | Verdict | URL | excerpt table was found")
    return rows, fails


def verify_receipt(text, deadline):
    """Failure strings; an empty list only when every row is confirmed."""
    rows, failures = parse_receipt(text)
    cache = {}
    for r in rows:
        tag = "line %d" % r["line"]
        if r["verdict"] not in VERDICTS:
            failures.append("%s: verdict %r is not one of %s" % (tag, r["verdict"], ", ".join(VERDICTS)))
        if r["url"] is None:
            failures.append("%s has no URL" % tag)
            continue
        ex = norm_text(r["excerpt"]).strip("\"' ")
        if len(ex) < 20:
            failures.append("%s: the excerpt is under 20 characters" % tag)
            continue
        if "..." in ex or u"\u2026" in ex or re.search(r"\[[^\]]*\]", ex):
            failures.append("%s: the excerpt uses an ellipsis or [brackets]; excerpts are contiguous "
                            "verbatim text" % tag)
            continue
        words = content_words(r["claim"])
        missing = [w for w in words if w not in ex]
        if len(missing) > (1 if len(words) >= 5 else 0):
            failures.append("%s: the claim's words %s do not appear in the excerpt, so the excerpt "
                            "does not show the claim" % (tag, ", ".join(missing[:5])))
        remaining = deadline - time.time()
        if remaining < 1:
            failures.append("%s (%s) was not checked before the time limit" % (tag, r["url"]))
            continue
        if r["url"] not in cache:
            cache[r["url"]] = fetch(r["url"], min(10, remaining))
        ok, body = cache[r["url"]]
        if not ok:
            failures.append("%s (%s): %s" % (tag, r["url"], body))
        elif ex not in norm_text(body):
            failures.append("%s (%s): the excerpt was not found on the page" % (tag, r["url"]))
    return failures


# ------------------------------------------------------------------ reply checks

def strip_markup(msg):
    """HTML comments and tags don't render, so labels inside them don't count. Fenced blocks are
    removed only when tagged with a programming language; other fences are checked as prose."""
    msg = re.sub(r"(?s)<!--.*?-->", " ", msg)
    msg = re.sub(r"</?[A-Za-z][^>\n]{0,200}>", " ", msg)

    def fence(m):
        lang = (m.group(1) or "").strip().lower()
        return " " if lang in CODE_LANGS else "\n\n" + m.group(2) + "\n\n"
    return re.sub(r"(?s)```([^\n`]*)\n(.*?)```", fence, msg)


BREAK_RE = re.compile(r"\s*(\||#|[-*+>]\s|\d+[.)]\s)")


def claim_units(msg):
    """(kind, text) units: paragraphs; every table row, heading and list item starts its own unit.
    Soft-wrapped lines inside a paragraph or item are joined (they render as one line)."""
    units = []
    for para in re.split(r"\n\s*\n", msg):
        cur = []
        for line in para.splitlines():
            if BREAK_RE.match(line):
                if cur:
                    units.append(("text", "\n".join(cur)))
                    cur = []
                if line.strip().startswith("|"):
                    units.append(("row", line))
                    continue
            cur.append(line)
        if cur:
            units.append(("text", "\n".join(cur)))
    return units


def sentences(kind, unit):
    if kind == "row":
        t = unit.strip()
        if re.fullmatch(r"[|:\-\s]+", t):
            return []
        return [" ".join(split_cells(t))]
    joined = " ".join(re.sub(r"^\s*(#+|[-*+>]|\d+[.)])\s*", "", l) for l in unit.splitlines())
    return [s for s in re.split(r"(?<=[.!?;])[\"')\]]*\s+", joined) if s.strip()]


def check_labels(body, pages):
    problems = []
    for kind, unit in claim_units(body):
        text = LABEL_LIST_RE.sub(" ", unit)
        unit_urls = [clean_url(u) for u in URL_RE.findall(text)]
        for sent in sentences(kind, text):
            w = weight(sent)
            no_code = re.sub(r"`[^`]*`", " ", URL_RE.sub(" ", LABEL_RE.sub(" ", sent)))
            has_digit = bool(re.search(r"\d", no_code))
            labels = [m.group(1).lower() for m in LABEL_RE.finditer(sent)]
            if not labels:
                if w >= SENTENCE_WEIGHT or (has_digit and w >= NUMERIC_WEIGHT):
                    problems.append("Unlabeled sentence: \"%s\". Each factual claim carries its own "
                                    "[Sourced], [Inference], [Judgment] or [Unverified] label." % snippet(sent))
                continue
            plain = LABEL_RE.sub(" ", sent)
            if "judgment" in labels and not OPINION_RE.search(plain):
                problems.append("\"%s\" is labeled [Judgment] but reads as a plain statement of fact, "
                                "with no opinion, analogy or recommendation in it." % snippet(sent))
            if "inference" in labels and not REASONING_RE.search(plain):
                problems.append("\"%s\" is labeled [Inference] but shows no reasoning step (so, because, "
                                "suggests, based on ...)." % snippet(sent))
            if "sourced" in labels:
                if not unit_urls:
                    problems.append("[Sourced] with no link in the same paragraph: \"%s\"." % snippet(sent))
                    continue
                texts = []
                for u in unit_urls:
                    page = pages.get(norm_url(u))
                    if page is None:
                        problems.append("Cited as [Sourced] but not opened with page content in this "
                                        "session by the main conversation: %s." % u)
                    else:
                        texts.append(norm_text(page))
                words = content_words(sent)
                if texts and words:
                    found = [x for x in words if any(x in t for t in texts)]
                    if len(found) < SUPPORT_RATIO * len(words):
                        problems.append("\"%s\" is labeled [Sourced], but most of its words (%s) are not on "
                                        "the cited page." % (snippet(sent), ", ".join(
                                            [x for x in words if x not in found][:5])))
    return problems


def opened_pages(sdir):
    idx = load_json(os.path.join(sdir, "opened.json"), {})
    return {k: read_text(os.path.join(sdir, "pages", v)) for k, v in idx.items()}


def check_receipts(raw, sdir, ws, deadline):
    """Runs on the raw message, so references inside code fences are checked too."""
    problems = []
    refs = sorted(set((a or b).strip().rstrip(".,;:!?") for a, b in RECEIPT_REF_RE.findall(raw)))
    claims = bool(CHECK_CLAIM_RE.search(raw))
    if not refs and claims:
        problems.append("The reply says something was checked or verified but names no receipt file in checks/.")
    elif not refs and RECEIPT_TALK_RE.search(raw):
        problems.append("The reply mentions a receipt or the checks folder without naming a checks/ file.")
    checks_dir = os.path.join(ws, "checks")
    with session_lock(sdir):
        receipts = load_json(os.path.join(sdir, "receipts.json"), {})
    for name in refs:
        path = os.path.normpath(os.path.join(checks_dir, name.replace("\\", "/")))
        if not path.startswith(checks_dir + os.sep):
            problems.append("The reply names checks/%s, which is outside the checks folder." % name)
            continue
        if not os.path.isfile(path):
            problems.append("The reply names checks/%s, and that file does not exist." % name)
            continue
        text = read_text(path)
        digest = sha(text)
        rec = receipts.get(name)
        if not rec or rec.get("sha") != digest:
            rec = {"sha": digest, "failures": verify_receipt(text, deadline)}
            with session_lock(sdir):
                current = load_json(os.path.join(sdir, "receipts.json"), {})
                current[name] = rec
                save_json(os.path.join(sdir, "receipts.json"), current)
        problems += ["Receipt checks/%s: %s." % (name, f) for f in rec["failures"]]
    return problems


def check_reply(raw, sdir, ws, deadline):
    """All problems in a reply. Deterministic, and anything unconfirmed is a problem."""
    problems = check_labels(strip_markup(raw), opened_pages(sdir))
    problems += check_receipts(raw, sdir, ws, deadline)
    return list(dict.fromkeys(problems))


# ------------------------------------------------------------------ texts

DIGEST = ("deep-learn-guard is active in this session. Every sentence that states a fact carries its own "
          "label: [Sourced] (link in the same paragraph, page opened with content in this session by the "
          "main conversation), [Inference] (shows the reasoning), [Judgment] (opinion, analogy or "
          "recommendation) or [Unverified]. Receipts in checks/ pass only when every excerpt is found "
          "verbatim on its live page. A failing reply gets one revision, and a failing revision ends the turn.")
SIGNAL_TEXT = {
    "wait": ("Andre sent \"wait\": the last explanation did not land. The deep-learn \"wait\" protocol covers "
             "this case: a simpler re-pitch with the context he was missing, a retelling of the problem it "
             "solves, and one check question."),
    "box": ("Andre sent \"box\": he sees the last recommendation as a ready-made package. The deep-learn "
            "\"box\" protocol covers this case: the easy default named out loud, at least three sources, and "
            "a rebuilt hybrid that shows which part came from where."),
    "check": ("Andre sent \"check\": he wants the last answer audited. The check-claims skill covers this case, "
              "and its receipt in checks/ is verified by this plugin against the live pages."),
}
SUBAGENT_TEXT = ("This subagent works for Andre's learning workspace. Every sentence that states a fact carries "
                 "its own label: [Sourced], [Inference], [Judgment] or [Unverified]. Pages this subagent opens "
                 "do not count as opened for the main conversation. Receipt files in checks/ are verified by a "
                 "script that fetches each URL and searches for the excerpt, so each excerpt is contiguous "
                 "verbatim text from the page (no ellipses, no [brackets]) that contains the claim's key words, "
                 "and a row whose page can't be opened fails. Receipts use one table with the columns "
                 "Claim | Verdict | URL | Verbatim excerpt | Fix, and Verdict is holds, overstated, wrong or "
                 "still unverified.")


# ------------------------------------------------------------------ handlers
# Each handler returns (output_or_None, commit_fn_or_None). main() writes the output once, then commits.

def on_session_start(inp):
    sdir = session_dir(inp)
    ws = require_workspace(inp)
    rules = read_text(os.path.join(PLUGIN_ROOT, "rules", "core.md"))
    if not rules:
        raise GuardError("rules/core.md is missing from the plugin")
    diag = {"time": datetime.datetime.now().isoformat(timespec="seconds"), "version": VERSION,
            "platform": sys.platform, "uname": " ".join(os.uname()), "python": sys.version.split()[0],
            "plugin_root": PLUGIN_ROOT, "plugin_data": os.environ.get("CLAUDE_PLUGIN_DATA"),
            "cwd": inp.get("cwd"), "workspace": ws, "source": inp.get("source"),
            "input_keys": sorted(inp.keys())}
    with open(os.path.join(ws, "checks", "hook-diagnostics.json"), "w") as fh:
        json.dump(diag, fh, indent=2)
    profile = read_text(os.path.join(ws, "PROFILE.md"), PROFILE_CHARS)
    out = ctx("SessionStart", rules + "\n\nAndre's learning profile (start of PROFILE.md):\n" + profile)
    log_event(inp, "SessionStart", out)

    def commit():
        save_json(os.path.join(sdir, "session.json"),
                  {"started": time.time(), "source": inp.get("source"), "version": VERSION})
    return out, commit


def on_prompt(inp):
    sdir = session_dir(inp)
    require_workspace(inp)
    if not os.path.isfile(os.path.join(sdir, "session.json")):
        raise GuardError("the SessionStart hook has not completed in this session, so the rules were not loaded")
    if not read_text(os.path.join(PLUGIN_ROOT, "rules", "core.md")):
        raise GuardError("rules/core.md is missing from the plugin")
    pid = inp.get("prompt_id") or "t-%.6f" % time.time()
    prompt = inp.get("prompt") or ""
    parts = [DIGEST]
    items = evidence_state(sdir).get("items") or []
    if items:
        shown = items[-20:]
        line = "Evidence available: " + ", ".join(
            "%s \"%s\"" % (it["id"], it["head"]) for it in shown)
        if len(items) > 20:
            line += " (%d recorded in this session)" % len(items)
        parts.append(line)
    if CHECK_CMD_RE.match(prompt):
        parts.append(SIGNAL_TEXT["check"])
    elif WAIT_RE.match(prompt):
        parts.append(SIGNAL_TEXT["wait"])
    elif ALONE_RE.match(prompt):
        parts.append(SIGNAL_TEXT[ALONE_RE.match(prompt).group(1).lower()])
    with session_lock(sdir):
        prev = load_json(os.path.join(sdir, "stop.json"), {})
        if prev.get("closed") and not prev.get("closed_reported"):
            parts.append("The previous reply failed the source check after its one revision. It counts as "
                         "rejected. Problems recorded: " + " ".join(prev.get("problems", []))[:1500])
            prev["closed_reported"] = True
            save_json(os.path.join(sdir, "stop.json"), prev)
        save_json(os.path.join(sdir, "turn.json"), {"turn_id": pid, "started": time.time()})
    out = ctx("UserPromptSubmit", "\n\n".join(parts))
    log_event(inp, "UserPromptSubmit", out, turn=pid)
    return out, None


def opened_urls(inp):
    name = inp.get("tool_name") or ""
    tin = inp.get("tool_input") or {}
    urls = []
    if name in OPEN_TOOLS_URL:
        urls.append(tin.get("url"))
    elif name in OPEN_TOOLS_BATCH:
        for a in tin.get("actions") or []:
            if isinstance(a, dict) and a.get("name") in ("navigate", "preview_start"):
                urls.append((a.get("input") or {}).get("url"))
    return [u for u in urls if isinstance(u, str) and re.match(r"https?://", u, re.I)]


def evidence_state(sdir):
    return load_json(os.path.join(sdir, "evidence.json"), {"next": 1, "items": []})


def record_evidence(inp, sdir, body):
    """Assigns the next evidence id (E1, E2, ...) for a PostToolUse from the main conversation
    (no agent_id) whose response text is non-empty after stripping. Hooks for parallel tool calls
    run at the same time (REF L2162), so the counter and the item list are read-modified-written
    under the session lock. Returns (id, head) or (None, None) when nothing is recorded."""
    if inp.get("agent_id") or not body.strip():
        return None, None
    head = norm_space(body)[:80]
    with session_lock(sdir):
        state = evidence_state(sdir)
        eid = "E%d" % state["next"]
        state["next"] += 1
        state["items"].append({"id": eid, "tool_name": inp.get("tool_name"),
                                "tool_use_id": inp.get("tool_use_id"), "head": head})
        save_json(os.path.join(sdir, "evidence.json"), state)
    with open(os.path.join(sdir, "evidence", eid + ".txt"), "w") as fh:
        fh.write(body[:400000])
    return eid, head


def on_tool_use(inp):
    sdir = session_dir(inp)
    require_workspace(inp)
    notes, note = [], ""
    urls = opened_urls(inp)
    body = response_text(inp.get("tool_response"))
    if urls:
        if inp.get("agent_id"):
            note = "page opened by a subagent; not counted for the main conversation"
        elif weight(body) < 200:
            note = "response has under 200 letters of page text; not counted as opened"
            notes.append("The response for %s had too little page text to count as an opened page." % ", ".join(urls))
        elif REFUSAL_RE.search(body) or ERROR_HEAD_RE.search(body[:300]):
            note = "response contains an error or refusal; not counted as opened"
            notes.append("The response for %s contains an error or refusal, so it does not count as an "
                         "opened page." % ", ".join(urls))
        else:
            with session_lock(sdir):
                idx = load_json(os.path.join(sdir, "opened.json"), {})
                for u in urls:
                    key = page_key(u)
                    with open(os.path.join(sdir, "pages", key), "w") as fh:
                        fh.write(body[:400000])
                    idx[norm_url(u)] = key
                save_json(os.path.join(sdir, "opened.json"), idx)
            note = "opened: " + " ".join(urls)

    name = inp.get("tool_name") or ""
    path = (inp.get("tool_input") or {}).get("file_path") or ""
    if name in WRITE_TOOLS and re.search(r"[/\\]checks[/\\]", path, re.I) and \
            not os.path.basename(path).startswith("hook-"):
        rel = re.split(r"[/\\]checks[/\\]", path, maxsplit=1, flags=re.I)[-1].replace("\\", "/")
        text = read_text(path)
        failures = verify_receipt(text, time.time() + NET_BUDGET_S["tool-use"])
        with session_lock(sdir):
            receipts = load_json(os.path.join(sdir, "receipts.json"), {})
            receipts[rel] = {"sha": sha(text), "failures": failures}
            save_json(os.path.join(sdir, "receipts.json"), receipts)
        notes.append(("Receipt checks/%s failed verification: %s." % (rel, "; ".join(failures))) if failures
                     else "Receipt checks/%s: every row was confirmed on its live page." % rel)
        note += " receipt %s: %d failures" % (rel, len(failures))

    eid, head = record_evidence(inp, sdir, body)
    if eid:
        notes.append("Evidence %s recorded: \"%s\"" % (eid, head))
        note += " evidence %s" % eid

    out = ctx("PostToolUse", " ".join(notes)) if notes else None
    log_event(inp, "PostToolUse", out, note.strip())
    return out, None


def on_tool_failure(inp):
    session_dir(inp)
    log_event(inp, "PostToolUseFailure", None, "failed tool; nothing counted as opened")
    return None, None


def on_subagent_start(inp):
    out = ctx("SubagentStart", SUBAGENT_TEXT)
    log_event(inp, "SubagentStart", out)
    return out, None


def on_stop(inp):
    sdir = session_dir(inp)
    ws = require_workspace(inp)
    msg = inp.get("last_assistant_message")
    if not isinstance(msg, str):
        raise GuardError("Stop input has no last_assistant_message")
    with session_lock(sdir):
        tid = turn_id_of(inp, sdir)
        state = load_json(os.path.join(sdir, "stop.json"), {})
        if state.get("turn_id") != tid:
            state = {"turn_id": tid, "stops": 0}
        state["stops"] += 1
        save_json(os.path.join(sdir, "stop.json"), state)
    problems = check_reply(msg, sdir, ws, time.time() + NET_BUDGET_S["stop"])
    if state["stops"] > MAX_STOPS_PER_TURN and not problems:
        problems = ["The reply was sent back %d times in this turn (by the source judge or another Stop hook)."
                    % (state["stops"] - 1)]
    state["problems"] = problems
    if not problems:
        state["passed"] = True
        out = None
    elif state["stops"] == 1:
        out = {"decision": "block",
               "reason": "The end-of-turn source check found %d problem(s). One revision is allowed; if the "
                         "revision still fails, the turn ends and the reply counts as rejected.\n%s"
                         % (len(problems), "\n".join("%d. %s" % (i + 1, p) for i, p in enumerate(problems)))}
    else:
        state["closed"] = True
        out = {"continue": False,
               "stopReason": "deep-learn-guard ended this turn: the reply still failed the source check after "
                             "its one revision, so it counts as rejected. Problems: " + " ".join(problems)[:1500]}
    with session_lock(sdir):
        save_json(os.path.join(sdir, "stop.json"), state)
    log_event(inp, "Stop", out, "stop %d%s" % (state["stops"], " pass" if out is None else ""), turn=tid)
    return out, None


# ------------------------------------------------------------------ fail-closed wrapper

def closed_output(event, reason):
    if event == "prompt":
        return {"decision": "block",
                "reason": "deep-learn-guard blocked this message because it can't run its checks: %s. Fix "
                          "that, or disable the plugin in Customize > Plugins." % reason}
    if event == "stop":
        return {"continue": False,
                "stopReason": "deep-learn-guard ended this turn because it could not run its checks: %s. "
                              "The reply counts as unchecked and rejected." % reason}
    if event == "session-start":
        # SessionStart can't block (REF L1063). session.json is written only after a successful run,
        # so the next UserPromptSubmit fails its health check and blocks.
        return {"systemMessage": "deep-learn-guard could not start: %s. Every message is blocked until this "
                                 "is fixed." % reason}
    if event == "subagent-start":
        return ctx("SubagentStart", SUBAGENT_TEXT)
    if event == "tool-use":
        return ctx("PostToolUse", "deep-learn-guard could not process this tool result (%s), so nothing "
                                  "from it counts as opened or verified." % reason)
    return None


HANDLERS = {"session-start": on_session_start, "prompt": on_prompt, "tool-use": on_tool_use,
            "tool-failure": on_tool_failure, "subagent-start": on_subagent_start, "stop": on_stop}


def _alarm(signum, frame):
    raise GuardError("the guard hit its time limit before finishing")


def main():
    event = sys.argv[1] if len(sys.argv) > 1 else ""
    if event not in HANDLERS:
        sys.stderr.write("deep-learn-guard: unknown event key %r\n" % event)
        return 2
    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(ALARM_S[event])
    commit = None
    try:
        out, commit = HANDLERS[event](read_input())
    except Exception as exc:
        reason = str(exc) if isinstance(exc, GuardError) else "%s: %s" % (type(exc).__name__, exc)
        out, commit = closed_output(event, reason), None
        sys.stderr.write("deep-learn-guard: %s failed closed: %s\n" % (event, reason))
    signal.alarm(0)
    try:
        if out is not None:
            sys.stdout.write(json.dumps(out))
            sys.stdout.flush()
    except Exception as exc:
        sys.stderr.write("deep-learn-guard: could not write output: %s\n" % exc)
        return 2                                    # exit 2 blocks where blocking exists (REF L876-917)
    if commit:
        try:
            commit()
        except Exception as exc:
            sys.stderr.write("deep-learn-guard: commit failed: %s\n" % exc)
    return 0


if __name__ == "__main__":
    sys.exit(main())
