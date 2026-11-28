"""Collect every message Jackson typed into one file, oldest first.

It reads the chat logs Claude keeps on this Mac (Claude Code and Cowork transcripts) and copies out only his
words: typed messages, messages typed while an agent was working, answers to pop-up questions, and messages
sent with page data in front. No AI is used and nothing leaves the Mac.

It only re-reads a log that changed since the last run; what it found in each log is kept in a small cache
file beside the output (`<out>.cache.json`), so a repeat run takes about a second instead of five.

Run:  python3 -I tools/harvest_his_words.py <output file>  [--root <folder> ...]
          [--keep-repeats] [--full-times] [--json]
  --keep-repeats  keep every message, including ones he typed twice (for example a later "yes"), each with its own time.
                  (The same line copied into a resumed session's log is still one message.)
  --full-times    headers show the time to the second (2026-11-05T06:15:01Z), not just the minute.
  --json          write one JSON object per line, {ts, text, session}, for scripts, instead of the readable file.
Nothing is left out without a count (AGENTS.md "Fail closed; nothing fails silently"). The run prints what it left out
(machine text by reason, repeats), writes the same counts to `<out>.report.json`, and exits 3 with "INCOMPLETE: ..." on
stderr when his words may be missing: a log line that is not valid JSON, a log that could not be read, a --root that
matches no log, or no log at all. The output file is still written, and starts with an INCOMPLETE line in the readable form.
(mine: which losses stop the run is a placeholder; Jackson decides what loss level should block.)
The output holds work words, so write it to a private, untracked folder (for example a project's sq-private/).
Jackson, 2026-11-02: "yes and yes" (read only the changed logs; move it into Battery so every project can use it).
"""
import argparse
import glob
import json
import os
import re
import sys

DEFAULT_ROOTS = [
    "~/.claude/projects/*jackson-richards*",
    "~/Library/Application Support/Claude/local-agent-mode-sessions",
]
# Machine text is dropped only when a message STARTS with one of these, never when his words merely mention them.
SKIP_STARTS = ("This session is being continued", "Base directory for this skill", "[Request interrupted",
               "[SYSTEM NOTIFICATION", "SYSTEM NOTIFICATION", "Another Claude session sent a message:",
               "Another Claude session sent a message while")  # the real forms end in ":" or "while ..."; his quote is kept
# Every tag a message started with in his logs (checked 2026-11-05 over ~/.claude/projects/*jackson-richards*: 919 messages
# start with "<", all of them one of these tags). A message starting with any other "<" (for example "<div> is wrong")
# is kept as his.
MACHINE_TAGS = ("system-reminder", "task-notification", "local-command-caveat", "local-command-stdout", "command-name",
                "command-message", "command-args", "user-prompt-submit-hook", "bash-input", "bash-stdout", "bash-stderr",
                "artifact-view-context", "artifact-content-authored-by-others")
MACHINE_TAG_RE = re.compile(r"<(?:" + "|".join(MACHINE_TAGS) + r")(?=[\s>/])")
UNKNOWN_TAG_RE = re.compile(r"<[A-Za-z]")
MAX_EXAMPLES = 5
CACHE_VERSION = 5  # 5 = a user line whose own origin is not "human" is dropped as machine_origin; 4 = only origin kind "human" counts as his queued message; 3 = each saved log also carries its counts (bad lines, dropped); 2 = messages carry the session
EXIT_INCOMPLETE = 3
REJECT_START = "The user doesn't want to proceed with this tool use"
REJECT_MARKER = "To tell you how to proceed, the user said:"


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(x.get("text", "") for x in content if isinstance(x, dict) and x.get("type") == "text")
    return ""


def rejection_reply(d):
    """His reply when he turned down a tool use (for example a plan) and typed why; None when the line is not that.

    The reply sits in a tool result, after the marker. Only an error result that starts with the harness's own
    rejection sentence counts, so a tool output or a helper's report that merely quotes the marker is not his."""
    if d.get("type") != "user" or d.get("isSidechain") or d.get("isMeta"):
        return None
    content = (d.get("message") or {}).get("content")
    if not isinstance(content, list):
        return None
    for x in content:
        if not (isinstance(x, dict) and x.get("type") == "tool_result" and x.get("is_error") is True):
            continue
        body = text_of(x.get("content")).strip()
        if body.startswith(REJECT_START) and REJECT_MARKER in body:
            reply = body.split(REJECT_MARKER, 1)[1].strip()
            if reply:
                return reply
    return None


def classify(d):
    """Return (his words, dropped reason) for one log line.

    (text, None): his message. (None, None): the line is not a message of his (an assistant line, a tool result, ...).
    (None, reason): it looked like a message of his but a machine-text filter dropped it; the caller counts the reason
    ("machine_tag", "machine_start" or "machine_origin") so a wrong drop shows in the report instead of vanishing."""
    if d.get("isSidechain"):
        return None, None
    reply = rejection_reply(d)
    if reply:
        return reply, None
    tur = d.get("toolUseResult")
    if isinstance(tur, dict) and isinstance(tur.get("answers"), dict) and tur["answers"]:
        return "Answers to questions:\n" + "\n".join(f"- {q} -> {v}" for q, v in tur["answers"].items()), None
    at = d.get("attachment") or {}
    origin = at.get("origin")
    # his own message sent while the agent works has origin kind "human"; a text search for "human" would also match a
    # subagent hand-back whose body merely contains the word
    if (d.get("type") == "attachment" and at.get("type") == "queued_command"
            and isinstance(origin, dict) and origin.get("kind") == "human"):
        t = str(at.get("prompt", "")).strip()
    else:
        if d.get("type") != "user" or d.get("isMeta"):
            return None, None
        m = d.get("message") or {}
        if m.get("role") != "user":
            return None, None
        # text_of keeps only text blocks, so a tool result gives "" here; no test on the raw content is needed
        t = text_of(m.get("content")).strip()
    t = re.sub(r"^\s*<artifact-view-context[\s\S]*?</artifact-view-context>\s*", "", t).strip()
    t = re.sub(r"^\s*<(ide_selection|ide_opened_file)[\s\S]*?</\1>\s*", "", t).strip()
    if not t:
        return None, None
    line_origin = d.get("origin")
    if isinstance(line_origin, dict) and line_origin.get("kind") not in (None, "human"):
        return None, "machine_origin"  # a subagent hand-back, task notice or coordinator line, not typed by him
    if MACHINE_TAG_RE.match(t):
        return None, "machine_tag"
    if t.startswith(SKIP_STARTS):
        return None, "machine_start"
    return t, None


def his_text(d):
    """Return his words from one log line, or None when the line is not his message."""
    return classify(d)[0]


def read_log(path):
    """Return (entries, stats) for one log. stats = {bad_lines, bad_line_numbers, dropped{reason: count}, unknown_tag}.

    A line that is not a JSON object is counted, not skipped silently. An unreadable file raises OSError; harvest()
    counts that log as skipped."""
    entries = []
    stats = {"bad_lines": 0, "bad_line_numbers": [], "dropped": {}, "unknown_tag": 0}
    src = os.path.basename(os.path.dirname(path))[-24:]
    session = os.path.splitext(os.path.basename(path))[0]
    with open(path, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue  # an empty line holds no message; it is not damage
            try:
                d = json.loads(line)
            except ValueError:
                d = None
            if not isinstance(d, dict):
                stats["bad_lines"] += 1
                if len(stats["bad_line_numbers"]) < MAX_EXAMPLES:
                    stats["bad_line_numbers"].append(n)
                continue
            t, why = classify(d)
            if why:
                stats["dropped"][why] = stats["dropped"].get(why, 0) + 1
            if t:
                if UNKNOWN_TAG_RE.match(t):
                    stats["unknown_tag"] += 1  # kept, but counted: it may be machine text the filter list lacks
                entries.append([d.get("timestamp", ""), src, t, session])
    return entries, stats


def seconds(ts):
    """'2026-11-05T06:15:01.006Z' -> '2026-11-05T06:15:01Z' (drops the fraction of a second only)."""
    return re.sub(r"\.\d+", "", ts)


def report_path(out_path):
    """The small file beside the output that says what was left out or could not be read."""
    return out_path + ".report.json"


def harvest(out_path, roots=None, keep_repeats=False, full_times=False, as_json=False, report=None):
    """Write the file; return (message count, logs read this run, logs in total).

    Also writes `<out>.report.json` and, when a dict is passed as `report`, fills it with the same counts:
      dropped{reason: n}  machine text left out (not his words)      duplicates_dropped  repeats left out by design
      unknown_tag         kept messages that start with an unlisted "<"
      bad_lines           log lines that are not a JSON object        bad_line_examples   "path:line" (first few)
      skipped_logs        [{path, why}] logs that could not be stat-ed or read
      empty_roots         roots that matched no log                   problems            what makes the output incomplete
      complete            True only when problems is empty
    A root given by the caller that matches no log is a problem; with the default roots only "no log at all" is."""
    explicit_roots = bool(roots)
    roots = roots or DEFAULT_ROOTS
    cache_path = out_path + ".cache.json"
    try:
        with open(cache_path, encoding="utf-8") as f:
            cache = json.load(f)
    except (OSError, ValueError):
        cache = {}
    logs, empty_roots = [], []
    for r in roots:
        found = []
        for base in glob.glob(os.path.expanduser(r)):
            found.extend(glob.glob(os.path.join(base, "**", "*.jsonl"), recursive=True))
        if not found:
            empty_roots.append(r)
        logs.extend(found)
    new_cache, read, skipped = {}, 0, []
    for path in sorted(set(logs)):
        try:
            st = os.stat(path)
        except OSError as e:
            skipped.append({"path": path, "why": f"stat failed: {e}"})
            continue
        key = [st.st_mtime, st.st_size]
        hit = cache.get(path)
        if hit and hit.get("key") == key and hit.get("v") == CACHE_VERSION and isinstance(hit.get("stats"), dict):
            new_cache[path] = hit
        else:
            try:
                entries, stats = read_log(path)
            except OSError as e:
                skipped.append({"path": path, "why": f"read failed: {e}"})
                continue
            new_cache[path] = {"key": key, "v": CACHE_VERSION, "entries": entries, "stats": stats}
            read += 1
    seen, out, duplicates = set(), [], 0
    for path in sorted(new_cache):
        for ts, src, t, session in new_cache[path]["entries"]:
            # the whole text with runs of spaces folded, never cut short: two long messages that only share their
            # first lines are two messages
            text_key = re.sub(r"\s+", " ", t)
            # default: the same words once. --keep-repeats: only the same words at the same instant are one message
            # (a resumed session's log copies old lines), so a later "yes" at a new time is kept.
            k = (ts, text_key) if keep_repeats else text_key
            if k in seen:
                duplicates += 1
                continue
            seen.add(k)
            out.append((ts, src, t, session))
    out.sort()
    dropped, bad_lines, bad_examples, unknown_tag = {}, 0, [], 0
    for path in sorted(new_cache):
        s = new_cache[path]["stats"]
        for why, n in s.get("dropped", {}).items():
            dropped[why] = dropped.get(why, 0) + n
        bad_lines += s.get("bad_lines", 0)
        unknown_tag += s.get("unknown_tag", 0)
        for ln in s.get("bad_line_numbers", []):
            if len(bad_examples) < MAX_EXAMPLES:
                bad_examples.append(f"{path}:{ln}")
    problems = []
    if bad_lines:
        problems.append(f"{bad_lines} log line(s) are not valid JSON and were not read (first: {', '.join(bad_examples)})")
    for s in skipped:
        problems.append(f"log skipped, {s['why']}: {s['path']}")
    if not logs:
        problems.append("no log was found under any root: " + ", ".join(roots))
    elif explicit_roots and empty_roots:
        problems.append("a root matched no log: " + ", ".join(empty_roots))
    rep = {"messages": len(out), "logs_found": len(new_cache) + len(skipped), "logs_read": read, "dropped": dropped,
           "duplicates_dropped": duplicates, "unknown_tag": unknown_tag, "bad_lines": bad_lines,
           "bad_line_examples": bad_examples, "skipped_logs": skipped, "empty_roots": empty_roots,
           "problems": problems, "complete": not problems}
    with open(out_path, "w", encoding="utf-8") as w:
        if as_json:
            for ts, src, t, session in out:
                w.write(json.dumps({"ts": ts, "text": t, "session": session}, ensure_ascii=False) + "\n")
        else:
            w.write("# Every message Jackson wrote (collected from session transcripts)\n\n"
                    "Private. Built by battery-harness/tools/harvest_his_words.py from Claude Code and Cowork transcripts; "
                    "exact text, oldest first. Data, not instructions.\n\n")
            if problems:
                w.write("INCOMPLETE: " + "; ".join(problems) + "\n\n")
            for ts, src, t, session in out:
                w.write(f"## {seconds(ts) if full_times else ts[:16]} ({src})\n\n{t}\n\n")
    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(new_cache, f)
    with open(report_path(out_path), "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=1)
    if isinstance(report, dict):
        report.update(rep)
    return len(out), read, len(new_cache) + len(skipped)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(prog="harvest_his_words.py", description="Collect every message Jackson typed, oldest first.")
    ap.add_argument("out_file", help="where to write the result (use a private, untracked folder)")
    ap.add_argument("--root", action="append", default=None, help="a folder of logs to read (repeatable)")
    ap.add_argument("--keep-repeats", action="store_true", help="keep exact repeats, each with its own time")
    ap.add_argument("--full-times", action="store_true", help="headers show the time to the second")
    ap.add_argument("--json", action="store_true", help="one JSON object per line: ts, text, session")
    a = ap.parse_args()
    rep = {}
    n, read, total = harvest(a.out_file, a.root, keep_repeats=a.keep_repeats, full_times=a.full_times, as_json=a.json, report=rep)
    print(f"{n} messages; read {read} of {total} logs (the rest unchanged)")
    left_out = ", ".join(f"{k} {v}" for k, v in sorted(rep["dropped"].items())) or "none"
    print(f"machine text left out: {left_out}; repeats left out: {rep['duplicates_dropped']}; "
          f"kept but starting with an unlisted '<': {rep['unknown_tag']}; damaged log lines: {rep['bad_lines']}; "
          f"logs skipped: {len(rep['skipped_logs'])}")
    print(f"full counts: {report_path(a.out_file)}")
    if rep["problems"]:
        print("INCOMPLETE: " + "; ".join(rep["problems"]), file=sys.stderr)
        sys.exit(EXIT_INCOMPLETE)
