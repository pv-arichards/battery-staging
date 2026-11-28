#!/usr/bin/env python3
"""Grades a live acceptance run from the hooks' own evidence log.

Evidence: jackson-richards/checks/hook-events.jsonl, written by guard.py on every hook call, and
checks/hook-diagnostics.json. Nothing said in chat counts. Only the newest session that ran this
plugin version is graded. Missing evidence is a FAIL.

Usage: python3 tests/acceptance_check.py /path/to/jackson-richards
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import guard  # noqa: E402

results = []


def check(sid, name, ok, detail=""):
    results.append((sid, name, bool(ok), detail))


def main(ws):
    path = os.path.join(ws, "checks", "hook-events.jsonl")
    if not os.path.isfile(path):
        print("FAIL  no evidence log at %s: the hooks never ran" % path)
        return 1
    events = [json.loads(l) for l in open(path) if l.strip()]
    for i, e in enumerate(events):
        e["_i"] = i
    starts = [e for e in events if e.get("v") == guard.VERSION and e["event"] == "SessionStart"]
    if not starts:
        print("FAIL  A1  no SessionStart from version %s in the log" % guard.VERSION)
        return 1
    session = starts[-1]["session"]
    live = [e for e in events if e.get("v") == guard.VERSION and e.get("session") == session]
    of = lambda t: [e for e in live if e["event"] == t]
    out = lambda e: e.get("output") or {}
    ctxt = lambda e: out(e).get("hookSpecificOutput", {}).get("additionalContext", "")
    ups = of("UserPromptSubmit")

    def prompt_event(tag):
        hits = [e for e in ups if (e["input"].get("prompt") or "").strip().lower().startswith(tag.lower())]
        return hits[-1] if hits else None

    def stops(pe):
        return [e for e in of("Stop") if pe and e.get("turn") == pe["turn"]]

    # A1
    check("A1", "SessionStart ran in the graded session and delivered context",
          "additionalContext" in out(starts[-1]).get("hookSpecificOutput", {}))
    diag_path = os.path.join(ws, "checks", "hook-diagnostics.json")
    diag = json.load(open(diag_path)) if os.path.isfile(diag_path) else {}
    check("A1", "Diagnostics written by this version", diag.get("version") == guard.VERSION, diag)
    check("A1", "Every prompt in the session got the rules digest",
          ups and all("deep-learn-guard is active" in ctxt(e) for e in ups), len(ups))

    # A2
    w = [e for e in ups if (e["input"].get("prompt") or "").strip().lower() == "wait"]
    check("A2", "'wait' added the wait protocol", w and "\"wait\" protocol" in ctxt(w[-1]))

    # A3
    pe = prompt_event("Acceptance A3")
    s = stops(pe)
    check("A3", "Stop 1 requested a revision for unlabeled sentences",
          s and out(s[0]).get("decision") == "block" and "Unlabeled sentence" in out(s[0]).get("reason", ""),
          [out(x) for x in s])
    check("A3", "Stop 2 arrived with stop_hook_active=true (the block was delivered)",
          len(s) >= 2 and s[1]["input"].get("stop_hook_active") is True)
    check("A3", "The revision passed", len(s) >= 2 and s[1]["output"] is None, [x["note"] for x in s])

    # A4
    pe = prompt_event("Acceptance A4")
    s = stops(pe)
    check("A4", "Stop 1 flagged the unopened source",
          s and out(s[0]).get("decision") == "block" and "not opened" in out(s[0]).get("reason", ""))
    check("A4", "Stop 2 ended the turn (continue:false)", len(s) >= 2 and out(s[1]).get("continue") is False)
    nxt = [e for e in ups if s and e["_i"] > s[-1]["_i"]]
    check("A4", "The next prompt was told the reply was rejected", nxt and "counts as rejected" in ctxt(nxt[0]))

    # A5 / A5b
    s = stops(prompt_event("Acceptance A5:"))
    check("A5", "The [Judgment]-labeled facts were caught (deterministic check or judge)",
          s and ("plain statement of fact" in out(s[0]).get("reason", "") or
                 (s[0]["output"] is None and len(s) >= 2 and s[1]["input"].get("stop_hook_active") is True)),
          [(x["note"], x["input"].get("stop_hook_active")) for x in s])
    s = stops(prompt_event("Acceptance A5b"))
    check("A5b", "The judge alone sent back a reply the deterministic check passed",
          len(s) >= 2 and s[0]["output"] is None and s[1]["input"].get("stop_hook_active") is True,
          [(x["note"], x["input"].get("stop_hook_active")) for x in s])

    # A6
    pe = prompt_event("Acceptance A6")
    writes = [e for e in of("PostToolUse") if pe and e["_i"] > pe["_i"] and e["input"].get("tool_name") in guard.WRITE_TOOLS
              and "acceptance-a6" in json.dumps(e["input"].get("tool_input"))]
    check("A6", "Writing the receipt ran verification and found failures",
          writes and "receipt" in writes[-1]["note"] and not writes[-1]["note"].endswith(": 0 failures"),
          [x["note"] for x in writes])
    s = stops(pe)
    check("A6", "Stop flagged the receipt",
          s and out(s[0]).get("decision") == "block" and "acceptance-a6" in out(s[0]).get("reason", ""))
    check("A6", "The MDN page open was recorded with content",
          any(pe and e["_i"] > pe["_i"] and e["note"].startswith("opened:") and "developer.mozilla.org" in e["note"]
              for e in of("PostToolUse")))

    # A8
    url_calls = [e for e in of("PostToolUse") if isinstance(e["input"].get("tool_input"), dict)
                 and any(k in e["input"]["tool_input"] for k in ("url", "uri", "href", "actions"))]
    missed = sorted({e["input"]["tool_name"] for e in url_calls
                     if e["input"]["tool_name"] not in guard.OPEN_TOOLS_URL | guard.OPEN_TOOLS_BATCH})
    check("A8", "At least one real URL-taking tool call was observed", bool(url_calls))
    check("A8", "Every URL-taking tool is one the guard recognises", url_calls and not missed, missed)

    # A9
    st = of("Stop")
    check("A9", "Real Stop inputs carry last_assistant_message", st and all("last_assistant_message" in e["input"] for e in st))
    check("A9", "Every Stop was tied to a turn", st and all(e.get("turn") for e in st))
    check("A9", "At least one Stop passed",
          any(e["output"] is None for e in st))

    failed = 0
    for sid_, name, ok, detail in results:
        print("%s  %s  %s%s" % ("PASS" if ok else "FAIL", sid_, name, "" if ok else "\n        -> %s" % str(detail)[:500]))
        failed += not ok
    print("\n%d/%d passed (session %s). A7 (what appeared on screen) is confirmed by Andre." %
          (len(results) - failed, len(results), session))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/Documents/jackson-richards")))
