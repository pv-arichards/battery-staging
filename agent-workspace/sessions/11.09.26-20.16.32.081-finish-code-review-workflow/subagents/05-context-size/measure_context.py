"""Print the real context size (tokens) of each reply in a Claude Code session log,
read from the usage record the API returns (input + cache write + cache read).
Usage: python3 -I measure_context.py <session.jsonl> [--after-compact]"""
import json, sys

def replies(lines):
    seen = set()
    for i, e in enumerate(lines):
        m = e.get("message") or {}
        u = m.get("usage")
        if e.get("type") != "assistant" or not u or m.get("id") in seen:
            continue
        seen.add(m.get("id"))
        tot = sum(u.get(k, 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        yield i, tot, u.get("cache_read_input_tokens", 0), u.get("cache_creation_input_tokens", 0)

def main():
    lines = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
    start = 0
    if "--after-compact" in sys.argv:
        start = max(i for i, e in enumerate(lines) if e.get("isCompactSummary") or e.get("subtype") == "compact_boundary")
    for i, tot, cr, cw in replies(lines):
        if i >= start:
            print(f"line {i}\tcontext {tot}\tcache_read {cr}\tcache_write {cw}")

if __name__ == "__main__":
    main()
