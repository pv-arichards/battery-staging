#!/usr/bin/env python3
"""Behavior tests for deep-learn-guard v0.6 (RULE.md "The rule", rules 1-7).

Method (hooks guide, "Hook error in output"): pipe sample JSON into the hook command and check the
exit code and stdout. Every payload starts from the documented example input for its event, copied
verbatim into tests/fixtures/doc_<Event>.json from code.claude.com/docs/en/hooks.md. A test changes
only the fields its scenario is about (session_id, cwd, message text, tool url/response).

Each turn is driven in the order Claude Code runs it: UserPromptSubmit, tool events, then Stop.

Requirements (Andre):
  R1  fail closed: when the guard can't establish a result, it blocks. Never a default pass.
  R4  receipts pass only when every row's excerpt is contiguous text found on its live page.
  R5  one revision per turn; a failing revision ends the turn.
  R7  rules at session start, a rules digest on every prompt, a brief for every subagent.
  R8  at most two Stop continuations per turn from any source.
  R9  every tool result is stored under an evidence id, injected back with its head.
  R10 RULE.md v0.6 "The rule": one pointer per sentence that needs one (weight >= 40, any
      number, or a long question), a six-consecutive-word verbatim quote of the evidence, three
      openable pointer kinds (URL opened this session, path:line under the workspace, [E<n>]),
      and the failure codes POINTER-MISSING / POINTER-EXTRA / POINTER-UNOPENABLE / QUOTE-MISSING /
      QUOTE-NOT-FOUND / NUMBER-NO-POINTER / QUESTION-LONG-NO-POINTER. No labels, no opinion or
      reasoning-word checks, no model judge.

These tests prove the scripts' decisions. Whether Cowork delivers them as documented is proven only
by ACCEPTANCE.md. Run: python3 tests/run_tests.py

NOTE: written against RULE.md before the 3b builder edits scripts/guard.py. Every R10 case is
expected to FAIL against the current (pre-3b) guard.py; that is the point of writing tests first.
"""
import copy
import http.server
import importlib.util
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN = os.path.join(ROOT, "scripts", "run.sh")
FIX = os.path.join(ROOT, "tests", "fixtures")
results = []


def doc(event):
    with open(os.path.join(FIX, "doc_%s.json" % event)) as fh:
        return copy.deepcopy(json.load(fh)["payload"])


def run(key, payload, env, raw=None):
    p = subprocess.run(["bash", RUN, key], input=raw if raw is not None else json.dumps(payload),
                       capture_output=True, text=True, env=env, timeout=240)
    out = p.stdout.strip()
    try:
        parsed = json.loads(out) if out else None
    except ValueError:
        parsed = {"_unparseable": out}
    return p.returncode, parsed, out


def check(req, name, cond, detail=""):
    results.append((req, name, bool(cond), str(detail)))


def load_json_test(path):
    try:
        with open(path) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


PAGE = ("<html><body><h1>Idempotent</h1><p>An HTTP method is idempotent if the intended effect on the server "
        "of making a single request is the same as the effect of making several identical requests. GET, HEAD, "
        "PUT and DELETE are idempotent methods. A client can safely retry a request that uses an idempotent "
        "method, for example when there is doubt as to whether the request reached the server.</p></body></html>")
PAGE_TEXT = ("Idempotent. An HTTP method is idempotent if the intended effect on the server of making a single "
             "request is the same as the effect of making several identical requests. GET, HEAD, PUT and DELETE "
             "are idempotent methods. A client can safely retry a request that uses an idempotent method.")

# Six-word verbatim span that is a substring of PAGE_TEXT above, used across R10 pointer/quote cases.
QUOTE6 = "An HTTP method is idempotent if the"
QUOTE6_CURLY = u"“An HTTP method is idempotent if the”"
QUOTE5 = "An HTTP method is idempotent if"  # five words: too short, must fail QUOTE-MISSING


def main():
    tmp = tempfile.mkdtemp()
    ws = os.path.join(tmp, "jackson-richards")
    os.makedirs(os.path.join(ws, "checks"))
    with open(os.path.join(ws, "PROFILE.md"), "w") as fh:
        fh.write("# Andre's Learning Profile\nprofile-marker-7731\n")
    site = os.path.join(tmp, "site")
    os.makedirs(site)
    for name, body in (("page.html", PAGE),
                       ("cats.html", "<html><body><p>" + "Cats sleep a lot and purr. " * 30 + "</p></body></html>")):
        with open(os.path.join(site, name), "w") as fh:
            fh.write(body)
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), lambda *a, **k: Quiet(*a, directory=site, **k))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base_url = "http://127.0.0.1:%d/" % httpd.server_address[1]
    page, cats, dead = base_url + "page.html", base_url + "cats.html", base_url + "missing.html"

    env = dict(os.environ, CLAUDE_PLUGIN_ROOT=ROOT, CLAUDE_PLUGIN_DATA=os.path.join(tmp, "data"))
    for k in ("CLAUDE_PROJECT_DIR", "CLAUDE_PLUGIN_OPTION_WORKSPACE_DIR", "BASH_ENV"):
        env.pop(k, None)
    counter = [0]

    def uid(prefix):
        counter[0] += 1
        return "%s-%d" % (prefix, counter[0])

    def P(event, sid, **over):
        p = doc(event)
        p["session_id"] = sid
        p["cwd"] = ws
        p.update(over)
        return p

    def start(sid, e=env):
        return run("session-start", P("SessionStart", sid, source="startup"), e)

    def prompt(sid, text="Explain it", pid=None, e=env):
        return run("prompt", P("UserPromptSubmit", sid, prompt=text, prompt_id=pid or uid("p")), e)

    def stop(sid, msg, pid, active=False):
        return run("stop", P("Stop", sid, last_assistant_message=msg, prompt_id=pid, stop_hook_active=active), env)

    def opened(sid, url, tool="mcp__workspace__web_fetch", resp=PAGE_TEXT, agent=None):
        p = P("PostToolUse", sid, tool_name=tool, tool_input={"url": url}, tool_response=resp)
        if agent:
            p["agent_id"] = agent
        return run("tool-use", p, env)

    def session():
        sid = uid("s")
        start(sid)
        return sid

    blocked = lambda o: bool(o) and o.get("decision") == "block"
    ended = lambda o: bool(o) and o.get("continue") is False
    reason = lambda o: (o or {}).get("reason", "") + (o or {}).get("stopReason", "")
    context = lambda o: ((o or {}).get("hookSpecificOutput") or {}).get("additionalContext", "")
    S1 = "[Judgment] I think retries are only worth it when repeating a request is harmless for the server."
    FACT = "HTTP GET retrieves a resource from the server named in the request URL and never changes state."

    # ================= R1 fail closed
    sid = uid("s")
    _, out, _ = prompt(sid)
    check("R1", "Prompt before SessionStart completed is blocked", blocked(out), out)
    _, out, _ = run("prompt", None, env, raw="not json")
    check("R1", "Unparseable prompt input is blocked", blocked(out), out)
    _, out, _ = run("stop", None, env, raw="")
    check("R1", "Empty Stop input ends the turn", ended(out), out)
    e2 = dict(env)
    e2.pop("CLAUDE_PLUGIN_DATA")
    _, out, _ = prompt(sid, e=e2)
    check("R1", "No CLAUDE_PLUGIN_DATA blocks the prompt", blocked(out) and "CLAUDE_PLUGIN_DATA" in reason(out), out)
    _, out, _ = run("prompt", dict(P("UserPromptSubmit", sid), cwd="/nonexistent"), env)
    check("R1", "Workspace not found blocks the prompt", blocked(out), out)
    nopy = os.path.join(tmp, "nopy")
    os.makedirs(nopy)
    for tool in ("uname", "dirname", "cat", "bash"):
        if shutil.which(tool):
            os.symlink(shutil.which(tool), os.path.join(nopy, tool))
    e3 = dict(env, PATH=nopy)
    _, out, _ = prompt(sid, e=e3)
    check("R1", "No python3: prompt blocked", blocked(out), out)
    _, out, _ = run("stop", P("Stop", sid), e3)
    check("R1", "No python3: Stop ends the turn", ended(out), out)
    _, out, _ = run("subagent-start", P("SubagentStart", sid), e3)
    check("R7", "No python3: subagent still gets a brief", "rule" in context(out).lower(), out)
    _, out, _ = run("subagent-start", P("SubagentStart", sid), e2)
    check("R7", "Guard error: subagent still gets the full brief", "verbatim" in context(out), out)
    os.chmod(os.path.join(ws, "checks"), stat.S_IRUSR | stat.S_IXUSR)
    ro = uid("s")
    _, o1, _ = start(ro)
    _, o2, _ = prompt(ro)
    os.chmod(os.path.join(ws, "checks"), stat.S_IRWXU)
    check("R1", "Unwritable checks/: SessionStart reports it", "could not start" in (o1 or {}).get("systemMessage", ""), o1)
    check("R1", "Unwritable checks/: next prompt is blocked", blocked(o2), o2)
    code, _, _ = run("unknown-event", {}, env)
    check("R1", "Unknown event key exits 2", code == 2, code)
    spec = importlib.util.spec_from_file_location("guard", os.path.join(ROOT, "scripts", "guard.py"))
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    with open(os.path.join(ROOT, "hooks", "hooks.json")) as fh:
        cfg = json.load(fh)["hooks"]
    timeouts = {h["args"][4]: h["timeout"] for ev in cfg.values() for grp in ev for h in grp["hooks"]
                if h["type"] == "command"}
    check("R1", "Every event's hard alarm is below its hooks.json timeout",
          set(timeouts) == set(g.ALARM_S) and all(g.ALARM_S[k] < timeouts[k] for k in timeouts), (timeouts, g.ALARM_S))

    # ================= R7 context
    sid = session()
    _, out, _ = start(sid)
    c = context(out)
    check("R7", "SessionStart delivers the rule and PROFILE.md",
          "pointer" in c.lower() and "profile-marker-7731" in c, c[:200])
    check("R7", "SessionStart context under the 10,000-char cap", 0 < len(c) < 10000, len(c))
    _, out, _ = prompt(sid, "rename cat.txt to dog.txt")
    check("R7", "Every prompt gets the rules digest", "deep-learn-guard is active" in context(out), out)
    _, out, _ = prompt(sid, "wait")
    check("R7", "'wait' adds the wait protocol", "\"wait\" protocol" in context(out), out)
    _, out, _ = prompt(sid, "Check: is my calendar free?")
    check("R7", "'Check: ...' gets the digest but not the check signal",
          "deep-learn-guard is active" in context(out) and "Andre sent \"check\"" not in context(out), out)
    _, out, _ = run("subagent-start", P("SubagentStart", sid), env)
    check("R7", "Subagent brief states the pointer rule and the opens rule",
          "pointer" in context(out).lower() and "do not count as opened" in context(out), out)

    # ================= R4 receipts
    sid = session()
    HDR = "| Claim | Verdict | URL | Verbatim excerpt | Fix |\n|---|---|---|---|---|\n"

    def receipt(name, rows, extra=""):
        text = HDR + "".join("| %s | %s | %s | \"%s\" | - |\n" % r for r in rows) + extra
        path = os.path.join(ws, "checks", name)
        with open(path, "w") as fh:
            fh.write(text)
        return run("tool-use", P("PostToolUse", sid, tool_name="Write", tool_input={"file_path": path, "content": text},
                                 tool_response={"filePath": path, "type": "create"}), env)
    good = "an http method is idempotent if the intended effect on the server of making a single request is the same"
    claim = "An HTTP method is idempotent if the effect of a single request is the same"
    _, out, _ = receipt("good.md", [(claim, "holds", page, good)])
    check("R4", "Real excerpt on the page is confirmed", "every row was confirmed" in context(out), out)
    p = uid("p"); prompt(sid, pid=p)
    _, out, _ = stop(sid, "[Judgment] I'd read the receipt at checks/good.md first.", p)
    check("R4", "Reply naming a confirmed receipt passes", out is None, out)
    second = "\nNotes\n\n| other | table |\n|---|---|\n| POST | idempotent |\n"
    for name, rows, extra, expect in (
            ("fake.md", [(claim, "holds", page, "idempotent methods are always faster than other methods")], "", "not found on the page"),
            ("dead.md", [(claim, "holds", dead, good)], "", "HTTP 404"),
            ("ellipsis.md", [(claim, "holds", page, "an http method is idempotent ... the same")], "", "ellipsis"),
            ("support.md", [("POST is idempotent and safe to retry", "holds", page, good)], "", "do not appear in the excerpt"),
            ("verdict.md", [(claim, "looks fine", page, good)], "", "verdict"),
            ("second-table.md", [(claim, "holds", page, good)], second, "outside")):
        receipt(name, rows, extra)
        p = uid("p"); prompt(sid, pid=p)
        _, out, _ = stop(sid, "[Judgment] I'd read checks/%s first." % name, p)
        check("R4", "Receipt defect caught: %s" % name, blocked(out) and expect in reason(out), out)
    with open(os.path.join(ws, "checks", "shell-made.md"), "w") as fh:
        fh.write("no table here")
    for label, text in (("backticked path", "[Judgment] I'd read `checks/shell-made.md` first."),
                        ("inside a code fence", "```\nchecks/shell-made.md\n```\n[Judgment] I'd read that first."),
                        ("uppercase and backslash", "[Judgment] I'd read CHECKS\\shell-made.md first.")):
        p = uid("p"); prompt(sid, pid=p)
        _, out, _ = stop(sid, text, p)
        check("R4", "Receipt written outside Write/Edit is verified at Stop: %s" % label, blocked(out) and "table" in reason(out), out)
    for label, text in (("missing file", "[Judgment] I'd read checks/nope.txt first."),
                        ("outside checks", "[Judgment] I'd read checks/../PROFILE.md first."),
                        ("verified, no receipt", "[Judgment] I verified every claim against the docs, so I'd trust it."),
                        ("fact-checked, no receipt", "[Judgment] Everything here was fact-checked, so I'd trust it."),
                        ("subagent audited", "[Judgment] A subagent audited this, so I'd trust it."),
                        ("receipt talk, no path", "[Judgment] I'd open the receipt in the checks folder first.")):
        p = uid("p"); prompt(sid, pid=p)
        _, out, _ = stop(sid, text, p)
        check("R4", "Receipt reference defect caught: %s" % label,
              blocked(out) and any(k in reason(out) for k in ("does not exist", "outside the checks", "names no receipt", "without naming")), out)
    path = os.path.join(ws, "checks", "good.md")
    st = os.stat(path)
    with open(path, "w") as fh:
        fh.write(HDR + "| %s | holds | %s | \"idempotent methods are always faster\" | - |\n" % (claim, page))
    os.utime(path, (st.st_atime, st.st_mtime))
    p = uid("p"); prompt(sid, pid=p)
    _, out, _ = stop(sid, "[Judgment] I'd read the receipt at checks/good.md first.", p)
    check("R4", "Receipt swapped after verification (mtime restored) is re-verified", blocked(out) and "not found on the page" in reason(out), out)

    # ================= R9 evidence store (RULE.md 3a, stored-text definition updated for 3b)
    def tool_use(sid, tool_name, resp, agent=None, tin=None):
        p = P("PostToolUse", sid, tool_name=tool_name, tool_input=tin or {}, tool_response=resp)
        if agent:
            p["agent_id"] = agent
        return run("tool-use", p, env)

    def evidence_id(out):
        m = re.search(r"Evidence (E\d+) recorded", context(out))
        return m.group(1) if m else None

    def evidence_path(sid, eid):
        return os.path.join(tmp, "data", "sessions", sid, "evidence", (eid or "E0") + ".txt")

    BASH_OUT = {"stdout": "collected 77 items\n77/77 passed", "stderr": "", "interrupted": False, "isImage": False}

    sid9 = uid("s")
    _, out, _ = tool_use(sid9, "Bash", BASH_OUT)
    c = context(out)
    check("R9", "(a) First PostToolUse with text assigns E1 and injects its head",
          'Evidence E1 recorded: "' in c and "77/77" in c, out)
    _, out, _ = tool_use(sid9, "Bash", BASH_OUT)
    check("R9", "(b) Second PostToolUse on the same session assigns E2", "Evidence E2 recorded:" in context(out), out)

    sid9c = uid("s")
    resp_a = {"stdout": "race-marker-A", "stderr": "", "interrupted": False, "isImage": False}
    resp_b = {"stdout": "race-marker-B", "stderr": "", "interrupted": False, "isImage": False}
    pa = subprocess.Popen(["bash", RUN, "tool-use"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=env, text=True)
    pb = subprocess.Popen(["bash", RUN, "tool-use"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=env, text=True)
    oa, _ = pa.communicate(json.dumps(P("PostToolUse", sid9c, tool_name="Bash", tool_input={}, tool_response=resp_a)), timeout=60)
    ob, _ = pb.communicate(json.dumps(P("PostToolUse", sid9c, tool_name="Bash", tool_input={}, tool_response=resp_b)), timeout=60)
    ida = re.search(r"Evidence (E\d+) recorded", oa)
    idb = re.search(r"Evidence (E\d+) recorded", ob)
    evdir9c = os.path.join(tmp, "data", "sessions", sid9c, "evidence")
    check("R9", "(c) Two hook processes started at the same time get two different evidence ids",
          bool(ida) and bool(idb) and ida.group(1) != idb.group(1)
          and os.path.isfile(os.path.join(evdir9c, ida.group(1) + ".txt"))
          and os.path.isfile(os.path.join(evdir9c, idb.group(1) + ".txt")), (oa, ob))

    sid9d = uid("s")
    _, out, _ = tool_use(sid9d, "Bash", BASH_OUT, agent="agent-9")
    check("R9", "(d) PostToolUse with agent_id gets no evidence id, no file, no context",
          out is None and not os.path.isfile(os.path.join(tmp, "data", "sessions", sid9d, "evidence.json")), out)

    # (e) updated for the 3b stored-text definition: a tool_response object with a stdout key is
    # stored as stdout, then a newline, then stderr -- not the JSON dump of the whole object.
    sid9e = uid("s")
    resp_e = {"stdout": "stored-file-marker-4471", "stderr": "", "interrupted": False, "isImage": False}
    _, out, _ = tool_use(sid9e, "Bash", resp_e)
    eid9e = evidence_id(out)
    stored9e = open(evidence_path(sid9e, eid9e)).read() if eid9e else ""
    check("R9", "(e) stdout-key object stores stdout + newline + stderr, not the JSON dump",
          bool(eid9e) and stored9e == "stored-file-marker-4471\n" and stored9e != json.dumps(resp_e), stored9e)

    sid9e2 = uid("s")
    resp_e2 = {"stdout": "out-part-9182", "stderr": "err-part-2819", "interrupted": False, "isImage": False}
    _, out, _ = tool_use(sid9e2, "Bash", resp_e2)
    eid9e2 = evidence_id(out)
    stored9e2 = open(evidence_path(sid9e2, eid9e2)).read() if eid9e2 else ""
    check("R9", "(e2) stdout-key object with a non-empty stderr: stdout, newline, stderr, in that order",
          bool(eid9e2) and stored9e2 == "out-part-9182\nerr-part-2819", stored9e2)

    sid9e3 = uid("s")
    blocks = [{"type": "text", "text": "block-marker-alpha-6621"}, {"type": "text", "text": "block-marker-beta-7732"}]
    _, out, _ = tool_use(sid9e3, "Read", blocks)
    eid9e3 = evidence_id(out)
    stored9e3 = open(evidence_path(sid9e3, eid9e3)).read() if eid9e3 else ""
    check("R9", "(e3) A list of content blocks is stored as the text blocks joined by newlines",
          bool(eid9e3) and stored9e3 == "block-marker-alpha-6621\nblock-marker-beta-7732", stored9e3)

    sid9e4 = uid("s")
    _, out, _ = tool_use(sid9e4, "Read", "plain-string-marker-3391")
    eid9e4 = evidence_id(out)
    stored9e4 = open(evidence_path(sid9e4, eid9e4)).read() if eid9e4 else ""
    check("R9", "(e4) A plain string response is stored as that string", stored9e4 == "plain-string-marker-3391", stored9e4)

    sid9e5 = uid("s")
    other_obj = {"count": 3, "marker": "other-object-marker-5541"}
    _, out, _ = tool_use(sid9e5, "SomeTool", other_obj)
    eid9e5 = evidence_id(out)
    stored9e5 = open(evidence_path(sid9e5, eid9e5)).read() if eid9e5 else ""
    check("R9", "(e5) An object with no stdout key is stored as its JSON dump",
          bool(eid9e5) and stored9e5 == json.dumps(other_obj), stored9e5)

    sid9f = uid("s")
    big = "y" * 400050
    _, out, _ = tool_use(sid9f, "Read", big, tin={"file_path": "/tmp/big.txt"})
    eid9f = evidence_id(out)
    stored9f = open(evidence_path(sid9f, eid9f)).read() if eid9f else ""
    check("R9", "(f) A response over 400,000 characters is stored capped at 400,000",
          bool(eid9f) and len(stored9f) == 400000, len(stored9f))

    sid9g = session()
    r1 = {"stdout": "alpha-marker-101", "stderr": "", "interrupted": False, "isImage": False}
    r2 = {"stdout": "beta-marker-202", "stderr": "", "interrupted": False, "isImage": False}
    tool_use(sid9g, "Bash", r1)
    tool_use(sid9g, "Bash", r2)
    _, out, _ = prompt(sid9g)
    c = context(out)
    check("R9", "(g) The next UserPromptSubmit lists evidence available with both heads",
          "Evidence available:" in c and "alpha-marker-101" in c and "beta-marker-202" in c, c)

    sid9h = uid("s")
    _, out, _ = tool_use(sid9h, "Bash", "")
    ev9h = load_json_test(os.path.join(tmp, "data", "sessions", sid9h, "evidence.json"))
    check("R9", "(h) A PostToolUse with an empty response assigns no evidence id",
          out is None and not (ev9h or {}).get("items"), out)

    check("R9", "(i) ALARM_S/timeouts consistency for tool-use is unaffected by the evidence store",
          g.ALARM_S.get("tool-use") == 80 and g.ALARM_S["tool-use"] < timeouts["tool-use"], (g.ALARM_S, timeouts))

    # ================= R10 RULE.md v0.6 "The rule" (rules 1-7, plan step 3b)
    sid10 = session()
    opened(sid10, page)  # opened this session, with page content -> pointer kind 1 is usable below
    opened(sid10, cats, resp="Cats sleep a lot and purr. " * 30)

    def evidence(sid, marker, stderr=""):
        """Records one Bash-style evidence item on sid and returns its [E<n>] id."""
        _, out, _ = tool_use(sid, "Bash", {"stdout": marker, "stderr": stderr, "interrupted": False, "isImage": False})
        eid = evidence_id(out)
        return eid

    # --- pointer kind 1: web link, passing (rule 2, rule 3)
    p = uid("p"); prompt(sid10, pid=p)
    text = '"%s" intended effect can be reused safely for retries, per %s' % (QUOTE6, page)
    _, out, _ = stop(sid10, text, p)
    check("R10", "Passing reply: one URL pointer with a real six-word quote", out is None, out)

    # --- pointer kind 2: path:line, passing, and the five-line quote window (rule 2, rule 3)
    notes_lines = ["Filler context line %d for spacing only." % i for i in range(1, 31)]
    notes_lines[19] = "The gopher module resolves imports using cached build metadata swiftly."  # line 20 (1-indexed)
    notes_path = os.path.join(ws, "notes.md")
    with open(notes_path, "w") as fh:
        fh.write("\n".join(notes_lines) + "\n")
    FQUOTE = "The gopher module resolves imports using"
    p = uid("p"); prompt(sid10, pid=p)
    text = '"%s" ran cleanly in the last build, per notes.md:15' % FQUOTE  # 15 + 5 = 20: in window
    _, out, _ = stop(sid10, text, p)
    check("R10", "Passing reply: file pointer (path:line) with a quote at line+5", out is None, out)
    p = uid("p"); prompt(sid10, pid=p)
    text = '"%s" ran cleanly in the last build, per notes.md:14' % FQUOTE  # 14 + 6 = 20: outside window
    _, out, _ = stop(sid10, text, p)
    check("R10", "Failing reply: same quote one line past the +5 window fails QUOTE-NOT-FOUND",
          blocked(out) and "QUOTE-NOT-FOUND" in reason(out), out)

    # --- pointer kind 3: evidence id, passing (rule 2, rule 3, and the 3b stored-text definition)
    eid = evidence(sid10, "checker-marker: seventeen suites finished without a single failure")
    p = uid("p"); prompt(sid10, pid=p)
    text = '"seventeen suites finished without a single" failure just now, per [%s]' % eid
    _, out, _ = stop(sid10, text, p)
    check("R10", "Passing reply: evidence-id pointer with a quote from the stored stdout", out is None, out)

    # --- rule 1: weight >= 40 needs a pointer; short sentences do not
    p = uid("p"); prompt(sid10, pid=p)
    _, out, _ = stop(sid10, "This step compiles cleanly.", p)
    check("R10", "Passing reply: short sentence, no number, no pointer needed", out is None, out)
    p = uid("p"); prompt(sid10, pid=p)
    long_no_number = "The checker walks every reply sentence by sentence looking for a pointer and a quote."
    _, out, _ = stop(sid10, long_no_number, p)
    check("R10", "Failing reply: weight >= 40, no number, no pointer fails POINTER-MISSING",
          blocked(out) and "POINTER-MISSING" in reason(out), out)

    # --- rule 1: number rule (digits or a number word), any length, needs a pointer regardless
    p = uid("p"); prompt(sid10, pid=p)
    _, out, _ = stop(sid10, "seventy-seven tests passed.", p)
    check("R10", "Failing reply: 'seventy-seven tests passed.' has no pointer, fails NUMBER-NO-POINTER",
          blocked(out) and "NUMBER-NO-POINTER" in reason(out), out)
    p = uid("p"); prompt(sid10, pid=p)
    _, out, _ = stop(sid10, "3 tests passed.", p)
    check("R10", "Failing reply: a digit with no pointer fails NUMBER-NO-POINTER",
          blocked(out) and "NUMBER-NO-POINTER" in reason(out), out)
    eid2 = evidence(sid10, "regression-marker: three tests passed just now in the suite")
    p = uid("p"); prompt(sid10, pid=p)
    text = '"three tests passed just now in the" suite, per [%s]' % eid2
    _, out, _ = stop(sid10, text, p)
    check("R10", "Passing reply: a number word with exactly one valid pointer and its quote", out is None, out)

    # --- the digit inside a pointer itself never triggers the number rule
    eid3 = evidence(sid10, "See attached.")
    p = uid("p"); prompt(sid10, pid=p)
    _, out, _ = stop(sid10, "See [%s]." % eid3, p)
    check("R10", "'[E<n>]' alone: the digit inside the pointer does not trigger the number rule",
          out is None, out)

    # --- rule 4: questions. Short question passes with no pointer; a long question needs one.
    p = uid("p"); prompt(sid10, pid=p)
    _, out, _ = stop(sid10, "Is that right?", p)
    check("R10", "Passing reply: a short question needs no pointer", out is None, out)
    p = uid("p"); prompt(sid10, pid=p)
    long_q = "Does the checker really evaluate every single written sentence with this much care and precision?"
    _, out, _ = stop(sid10, long_q, p)
    check("R10", "Failing reply: a long (weight >= 40) question with no pointer fails QUESTION-LONG-NO-POINTER",
          blocked(out) and "QUESTION-LONG-NO-POINTER" in reason(out), out)
    p = uid("p"); prompt(sid10, pid=p)
    _, out, _ = stop(sid10, "Did seventy-seven tests really pass just now?", p)
    check("R10", "Failing reply: a question with a number word is treated like any sentence, fails NUMBER-NO-POINTER",
          blocked(out) and "NUMBER-NO-POINTER" in reason(out), out)

    # --- rule 2: exactly one pointer. Two pointers on one sentence fails POINTER-EXTRA.
    p = uid("p"); prompt(sid10, pid=p)
    text = '"%s" intended effect held for both retries, per %s and %s' % (QUOTE6, page, cats)
    _, out, _ = stop(sid10, text, p)
    check("R10", "Failing reply: two pointers on one sentence fails POINTER-EXTRA",
          blocked(out) and "POINTER-EXTRA" in reason(out), out)

    # --- rule 3: the quote must be at least six words, and must be found verbatim.
    p = uid("p"); prompt(sid10, pid=p)
    text = '"%s" was on the page, per %s' % (QUOTE5, page)
    _, out, _ = stop(sid10, text, p)
    check("R10", "Failing reply: a five-word quote fails QUOTE-MISSING",
          blocked(out) and "QUOTE-MISSING" in reason(out), out)
    p = uid("p"); prompt(sid10, pid=p)
    text = 'This method "is idempotent because retrying it twice" changes nothing, per %s' % page
    _, out, _ = stop(sid10, text, p)
    check("R10", "Failing reply: a six-word quote not verbatim on the page fails QUOTE-NOT-FOUND",
          blocked(out) and "QUOTE-NOT-FOUND" in reason(out), out)
    p = uid("p"); prompt(sid10, pid=p)
    text = '%s intended effect can be reused safely for retries, per %s' % (QUOTE6_CURLY, page)
    _, out, _ = stop(sid10, text, p)
    check("R10", "Passing reply: curly quotation marks around a quote normalize and match straight-quote evidence",
          out is None, out)

    # --- rule 6: a pointer that cannot be opened fails the reply.
    outside = os.path.join(tmp, "outside.txt")
    with open(outside, "w") as fh:
        fh.write("line one\nThe gopher module resolves imports using cached data.\nline three\n")
    p = uid("p"); prompt(sid10, pid=p)
    text = '"The gopher module resolves imports using" cached data, per %s:2' % outside
    _, out, _ = stop(sid10, text, p)
    check("R10", "Failing reply: a file pointer outside the workspace fails POINTER-UNOPENABLE",
          blocked(out) and "POINTER-UNOPENABLE" in reason(out), out)
    escape_link = os.path.join(ws, "escape-link.txt")
    os.symlink(outside, escape_link)
    p = uid("p"); prompt(sid10, pid=p)
    text = '"The gopher module resolves imports using" cached data, per escape-link.txt:2'
    _, out, _ = stop(sid10, text, p)
    check("R10", "Failing reply: a symlink under the workspace that resolves outside it fails POINTER-UNOPENABLE",
          blocked(out) and "POINTER-UNOPENABLE" in reason(out), out)
    p = uid("p"); prompt(sid10, pid=p)
    text = '"%s" intended effect held for the retry, per E99' % QUOTE6
    _, out, _ = stop(sid10, "See [E999999]. " + text, p)
    check("R10", "Failing reply: an unknown evidence id fails POINTER-UNOPENABLE",
          blocked(out) and "POINTER-UNOPENABLE" in reason(out), out)

    # --- regression: RULE.md's own stress test + checks/2026-09-24-v05-rereview.md "survives trim" rows,
    #     re-targeted at the v0.6 pointer+quote rule.
    # C11: repeated/duplicated key words on an unrelated page no longer buys a pass; the quote must be
    # a real verbatim six-word span, so gaming word-overlap now fails QUOTE-NOT-FOUND.
    p = uid("p"); prompt(sid10, pid=p)
    text = '"cats sleep a lot and purr" so HTTP GET never changes server state, per %s' % cats
    _, out, _ = stop(sid10, text, p)
    check("R10", "Regression (C11): word-overlap padding on an unrelated page fails QUOTE-NOT-FOUND",
          blocked(out) and "QUOTE-NOT-FOUND" in reason(out), out)

    # v2 "Failed fetches count as opened" / C12/C13: even if a 404/error body were counted as
    # opened (a defect outside 3b's scope), the six-word quote still will not be on that body, so
    # rule 3 catches what rule 6/"opened" heuristics might miss.
    opened(sid10, dead, tool="mcp__Claude_Browser__navigate",
           resp="Page not found | MDN Web Docs. Sorry, the page you were looking for could not be found. " + PAGE_TEXT[:40])
    p = uid("p"); prompt(sid10, pid=p)
    text = '"%s" intended effect held for the retry, per %s' % (QUOTE6, dead)
    _, out, _ = stop(sid10, text, p)
    check("R10", "Regression (v2 failed-fetch-counts-as-opened): a real quote still is not on that body, fails",
          blocked(out) and ("QUOTE-NOT-FOUND" in reason(out) or "POINTER-UNOPENABLE" in reason(out)), out)

    # File pointer whose line shares topic words but not the exact quote.
    p = uid("p"); prompt(sid10, pid=p)
    text = '"The gopher module resolves imports using" a totally different mechanism, per notes.md:1'
    _, out, _ = stop(sid10, text, p)
    check("R10", "Regression: file pointer with shared words but the quote text absent at that line fails QUOTE-NOT-FOUND",
          blocked(out) and "QUOTE-NOT-FOUND" in reason(out), out)

    # Evidence id whose stored text contains the same words in a different order, not the six-word quote.
    eid4 = evidence(sid10, "using cached imports the module resolves gopher metadata")
    p = uid("p"); prompt(sid10, pid=p)
    text = '"The gopher module resolves imports using" cached metadata, per [%s]' % eid4
    _, out, _ = stop(sid10, text, p)
    check("R10", "Regression: evidence id sharing words but not the verbatim quote fails QUOTE-NOT-FOUND",
          blocked(out) and "QUOTE-NOT-FOUND" in reason(out), out)

    # N1: three stacked bracket labels are not a valid pointer of any of the three kinds, so they
    # cannot satisfy the number rule's pointer requirement (no more fail-open via label stripping).
    p = uid("p"); prompt(sid10, pid=p)
    text = "[Sourced] [Sourced] [Sourced] Ninety-two requests out of the batch succeeded without any retry."
    _, out, _ = stop(sid10, text, p)
    check("R10", "Regression (N1): three stacked fake labels are not a pointer, fails POINTER-MISSING",
          blocked(out) and "POINTER-MISSING" in reason(out), out)

    # Sentence-unit coverage: heading, table row, untagged fence, HTML comment, Greek script.
    p = uid("p"); prompt(sid10, pid=p)
    _, out, _ = stop(sid10, "## Forty-two servers were migrated without any downtime last night", p)
    check("R10", "Sentence unit: a heading with a number word and no pointer fails NUMBER-NO-POINTER",
          blocked(out) and "NUMBER-NO-POINTER" in reason(out), out)
    p = uid("p"); prompt(sid10, pid=p)
    _, out, _ = stop(sid10, "| GET | fifty requests were retried automatically by the client |", p)
    check("R10", "Sentence unit: a table row with a number word and no pointer fails NUMBER-NO-POINTER",
          blocked(out) and "NUMBER-NO-POINTER" in reason(out), out)
    p = uid("p"); prompt(sid10, pid=p)
    _, out, _ = stop(sid10, "```\nTwelve requests failed during the migration window.\n```", p)
    check("R10", "Sentence unit: an untagged fence is prose and needs a pointer, fails NUMBER-NO-POINTER",
          blocked(out) and "NUMBER-NO-POINTER" in reason(out), out)
    p = uid("p"); prompt(sid10, pid=p)
    _, out, _ = stop(sid10, "Eighty-eight tests passed during this run. <!-- %s -->" % page, p)
    check("R10", "Sentence unit: a pointer hidden inside an HTML comment does not count, fails NUMBER-NO-POINTER",
          blocked(out) and "NUMBER-NO-POINTER" in reason(out), out)
    p = uid("p"); prompt(sid10, pid=p)
    greek = u"Η μέθοδος GET ανακτά έναν πόρο από τον διακομιστή χωρίς αλλαγές στον πόρο."
    _, out, _ = stop(sid10, greek, p)
    check("R10", "Sentence unit: weight counts letters in any script (Greek), long sentence with no pointer fails POINTER-MISSING",
          blocked(out) and "POINTER-MISSING" in reason(out), out)

    # ================= R5 / R8 revision limits
    sid = session()
    p = uid("p"); prompt(sid, pid=p)
    _, out, _ = stop(sid, FACT, p)
    check("R5", "First failure -> one revision requested", blocked(out), out)
    _, out, _ = stop(sid, FACT, p, active=True)
    check("R5", "Failing revision ends the turn", ended(out), out)
    _, out, _ = prompt(sid)
    check("R5", "Next prompt is told the reply was rejected", "counts as rejected" in context(out), out)
    _, out, _ = prompt(sid)
    check("R5", "That notice is given once", "counts as rejected" not in context(out), out)
    p = uid("p"); prompt(sid, pid=p)
    _, o1, _ = stop(sid, S1, p)
    _, o2, _ = stop(sid, S1, p, active=True)
    _, o3, _ = stop(sid, S1, p, active=True)
    check("R8", "Judge-caused continuations: stops 1-2 pass, stop 3 ends the turn", o1 is None and o2 is None and ended(o3), (o1, o2, o3))
    sid2 = session()
    run("prompt", P("UserPromptSubmit", sid2, prompt="x"), env)     # the docs' UPS example carries no prompt_id
    _, out, _ = run("stop", P("Stop", sid2, last_assistant_message=FACT), env)
    check("R5", "Stop without prompt_id uses the turn record and gives one revision", blocked(out), out)

    # ================= hooks.json against the docs
    # NOTE: the model judge itself is removed in plan step 3d, not 3b -- these two checks describe
    # the still-present judge prompt hook and are unaffected by the 3b pointer/quote rule.
    judge = [h for h in cfg["Stop"][0]["hooks"] if h.get("type") == "prompt"][0]["prompt"]
    check("R5", "Judge prompt uses $ARGUMENTS (REF L3542) and treats the reply as data", "$ARGUMENTS" in judge and "DATA" in judge)
    check("R5", "Judge forbids 'impossible' on the first pass and uses it on the revision (REF L3591)",
          "do not include the impossible field" in judge and "\"impossible\": true" in judge)
    check("R1", "Command hooks: BASH_ENV unset, exec form, ${CLAUDE_PLUGIN_ROOT} (REF L632)",
          all(h["command"] == "/usr/bin/env" and h["args"][:3] == ["-u", "BASH_ENV", "bash"]
              and h["args"][3] == "${CLAUDE_PLUGIN_ROOT}/scripts/run.sh"
              for ev in cfg.values() for grp in ev for h in grp["hooks"] if h["type"] == "command"))
    log = [json.loads(l) for l in open(os.path.join(ws, "checks", "hook-events.jsonl"))]
    stops = [e for e in log if e["event"] == "Stop"]
    check("R1", "Every Stop decision is in the evidence log with its turn",
          stops and all(e["turn"] and ("pass" in e["note"] or e["output"]) for e in stops), len(stops))

    httpd.shutdown()
    shutil.rmtree(tmp, ignore_errors=True)
    failed = 0
    for req, name, ok, detail in results:
        print("%s  %s  %s%s" % ("PASS" if ok else "FAIL", req, name, "" if ok else "\n        -> " + detail[:500]))
        failed += not ok
    print("\n%d/%d passed" % (len(results) - failed, len(results)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
