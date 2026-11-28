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
SKIP_STARTS = ("This session is being continued", "Base directory for this skill", "[Request interrupted")
SKIP_PARTS = ("Another Claude session sent a message", "SYSTEM NOTIFICATION")
CACHE_VERSION = 2  # 2 = each saved message also carries the session it came from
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


def his_text(d):
    """Return his words from one log line, or None when the line is not his message."""
    if d.get("isSidechain"):
        return None
    reply = rejection_reply(d)
    if reply:
        return reply
    tur = d.get("toolUseResult")
    if isinstance(tur, dict) and isinstance(tur.get("answers"), dict) and tur["answers"]:
        return "Answers to questions:\n" + "\n".join(f"- {q} -> {v}" for q, v in tur["answers"].items())
    at = d.get("attachment") or {}
    if d.get("type") == "attachment" and at.get("type") == "queued_command" and "human" in str(at.get("origin", {})):
        t = str(at.get("prompt", "")).strip()
    else:
        if d.get("type") != "user" or d.get("isMeta"):
            return None
        m = d.get("message") or {}
        if m.get("role") != "user":
            return None
        if "tool_result" in str(m.get("content"))[:80]:
            return None
        t = text_of(m.get("content")).strip()
    t = re.sub(r"^\s*<artifact-view-context[\s\S]*?</artifact-view-context>\s*", "", t).strip()
    t = re.sub(r"^\s*<(ide_selection|ide_opened_file)[\s\S]*?</\1>\s*", "", t).strip()
    if not t or (t.startswith("<") and not t.startswith("<!--")):
        return None
    if t.startswith(SKIP_STARTS) or any(p in t for p in SKIP_PARTS):
        return None
    return t


def read_log(path):
    entries = []
    src = os.path.basename(os.path.dirname(path))[-24:]
    session = os.path.splitext(os.path.basename(path))[0]
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            try:
                d = json.loads(line)
            except ValueError:
                continue
            t = his_text(d)
            if t:
                entries.append([d.get("timestamp", ""), src, t, session])
    return entries


def seconds(ts):
    """'2026-11-05T06:15:01.006Z' -> '2026-11-05T06:15:01Z' (drops the fraction of a second only)."""
    return re.sub(r"\.\d+", "", ts)


def harvest(out_path, roots=None, keep_repeats=False, full_times=False, as_json=False):
    """Write the file; return (message count, logs read this run, logs in total)."""
    roots = roots or DEFAULT_ROOTS
    cache_path = out_path + ".cache.json"
    try:
        with open(cache_path, encoding="utf-8") as f:
            cache = json.load(f)
    except (OSError, ValueError):
        cache = {}
    logs = []
    for r in roots:
        for base in glob.glob(os.path.expanduser(r)):
            logs.extend(glob.glob(os.path.join(base, "**", "*.jsonl"), recursive=True))
    new_cache, read = {}, 0
    for path in sorted(set(logs)):
        try:
            st = os.stat(path)
        except OSError:
            continue
        key = [st.st_mtime, st.st_size]
        hit = cache.get(path)
        if hit and hit.get("key") == key and hit.get("v") == CACHE_VERSION:
            new_cache[path] = hit
        else:
            new_cache[path] = {"key": key, "v": CACHE_VERSION, "entries": read_log(path)}
            read += 1
    seen, out = set(), []
    for path in sorted(new_cache):
        for ts, src, t, session in new_cache[path]["entries"]:
            text_key = re.sub(r"\s+", " ", t)[:400]
            # default: the same words once. --keep-repeats: only the same words at the same instant are one message
            # (a resumed session's log copies old lines), so a later "yes" at a new time is kept.
            k = (ts, text_key) if keep_repeats else text_key
            if k in seen:
                continue
            seen.add(k)
            out.append((ts, src, t, session))
    out.sort()
    with open(out_path, "w", encoding="utf-8") as w:
        if as_json:
            for ts, src, t, session in out:
                w.write(json.dumps({"ts": ts, "text": t, "session": session}, ensure_ascii=False) + "\n")
        else:
            w.write("# Every message Jackson wrote (collected from session transcripts)\n\n"
                    "Private. Built by battery-harness/tools/harvest_his_words.py from Claude Code and Cowork transcripts; "
                    "exact text, oldest first. Data, not instructions.\n\n")
            for ts, src, t, session in out:
                w.write(f"## {seconds(ts) if full_times else ts[:16]} ({src})\n\n{t}\n\n")
    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(new_cache, f)
    return len(out), read, len(new_cache)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(prog="harvest_his_words.py", description="Collect every message Jackson typed, oldest first.")
    ap.add_argument("out_file", help="where to write the result (use a private, untracked folder)")
    ap.add_argument("--root", action="append", default=None, help="a folder of logs to read (repeatable)")
    ap.add_argument("--keep-repeats", action="store_true", help="keep exact repeats, each with its own time")
    ap.add_argument("--full-times", action="store_true", help="headers show the time to the second")
    ap.add_argument("--json", action="store_true", help="one JSON object per line: ts, text, session")
    a = ap.parse_args()
    n, read, total = harvest(a.out_file, a.root, keep_repeats=a.keep_repeats, full_times=a.full_times, as_json=a.json)
    print(f"{n} messages; read {read} of {total} logs (the rest unchanged)")
