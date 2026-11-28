"""Print the keys of every compaction row in one session log (read only): type, subtype, isCompactSummary, trigger and version.

Why: "after the last reset" must come from the session log itself where it can, because a crashed reset script leaves a stale record
that no later check can see (D/hooks.md:1169: the session-start check cannot refuse). This shows what a real compaction leaves in a log.
By hand:  python3 -I show_compact_rows.py <session log .jsonl>
"""
import json
import sys


def compaction_rows(path):
    out = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for n, line in enumerate(f, 1):
            if '"compact_boundary"' not in line and '"isCompactSummary":true' not in line:
                continue
            d = json.loads(line)
            out.append((n, d.get("type"), d.get("subtype"), d.get("isCompactSummary"), (d.get("compactMetadata") or {}).get("trigger"), d.get("version")))
    return out


def main():
    if len(sys.argv) != 2:
        print("usage: show_compact_rows.py <session log>")
        return 2
    rows = compaction_rows(sys.argv[1])
    print("row | type | subtype | isCompactSummary | trigger | version")
    for r in rows:
        print(" | ".join(str(x) for x in r))
    print("compaction rows:", len(rows))
    return 0 if rows else 1


if __name__ == "__main__":
    sys.exit(main())
