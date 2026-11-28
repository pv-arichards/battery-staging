#!/usr/bin/env python3
"""Verify that every extracted item is backed by an exact quote.

Usage:
  verify_citations.py --lines LINES.json --extraction EXTRACTION.json
                      --out VERIFIED.json [--report REPORT.md] [--strict]

Writes:
  VERIFIED.json          every item, annotated with verification{status,problems}
  VERIFIED.display.json  only verified items (what a UI may show)
  REPORT.md              human-readable pass/fail report (if --report)

A quote passes when, after normalisation (lower-case, collapsed whitespace,
curly quotes/dashes folded to ASCII), it is a substring of the cited lines'
text joined with a single space. Speaker names and timestamps are not part of
the text, so quote what was said.

Exit codes: 0 ok; 2 extraction fails the schema or does not match the lines
file (wrong sha256); 1 only with --strict when any item is unverified.
Python 3 stdlib only.
"""
import argparse
import copy
import json
import re
import sys

SECTIONS = ["summary", "decisions", "action_items", "open_questions",
            "glossary", "people", "questions_to_ask"]
SOURCE_LABELS = {"teams-transcript", "provided-by-andre", "meeting-chat-only"}
ITEM_TYPES = {"stated", "inferred"}
FIELD_TYPES = {"stated", "inferred", "unknown"}
LINE_ID_RE = re.compile(r"^[LP][0-9]{3,}$")
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
MAX_QUESTIONS = 3
EXTRA_REQUIRED = {
    "glossary": ["term"],
    "people": ["name"],
    "questions_to_ask": ["question", "target_meeting", "why_now", "gap_filled"],
}

_FOLD = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"',
                       "–": "-", "—": "-", "−": "-", " ": " ",
                       "…": "..."})


def norm(s):
    return re.sub(r"\s+", " ", s.translate(_FOLD)).strip().lower()


def nonempty_str(v):
    return isinstance(v, str) and v.strip() != ""


def schema_errors(ex):
    """Hand-rolled structural check mirroring references/schema.json."""
    errs = []
    if not isinstance(ex, dict):
        return ["extraction is not a JSON object"]
    if not nonempty_str(ex.get("meeting_id")):
        errs.append("meeting_id missing or empty")
    if not (isinstance(ex.get("transcript_sha256"), str) and SHA_RE.match(ex["transcript_sha256"])):
        errs.append("transcript_sha256 must be 64 lowercase hex chars")
    if ex.get("source_label") not in SOURCE_LABELS:
        errs.append("source_label must be one of %s" % sorted(SOURCE_LABELS))
    for sec in SECTIONS:
        if not isinstance(ex.get(sec), list):
            errs.append("%s must be an array" % sec)
    if not isinstance(ex.get("not_discussed"), list) or not all(isinstance(x, str) for x in ex.get("not_discussed", [])):
        errs.append("not_discussed must be an array of strings")
    if isinstance(ex.get("questions_to_ask"), list) and len(ex["questions_to_ask"]) > MAX_QUESTIONS:
        errs.append("questions_to_ask has %d items; max is %d" % (len(ex["questions_to_ask"]), MAX_QUESTIONS))
    for sec in SECTIONS:
        items = ex.get(sec)
        if not isinstance(items, list):
            continue
        for i, it in enumerate(items):
            p = "%s[%d]" % (sec, i)
            if not isinstance(it, dict):
                errs.append("%s is not an object" % p)
                continue
            for k in ("id", "text"):
                if not nonempty_str(it.get(k)):
                    errs.append("%s.%s missing or empty" % (p, k))
            if it.get("type") not in ITEM_TYPES:
                errs.append("%s.type must be stated|inferred" % p)
            ev = it.get("evidence")
            if not isinstance(ev, list) or not ev:
                errs.append("%s.evidence must be a non-empty array" % p)
            else:
                for j, e in enumerate(ev):
                    ep = "%s.evidence[%d]" % (p, j)
                    if not isinstance(e, dict):
                        errs.append("%s is not an object" % ep)
                        continue
                    ids = e.get("line_ids")
                    if not (isinstance(ids, list) and ids and all(isinstance(x, str) and LINE_ID_RE.match(x) for x in ids)):
                        errs.append("%s.line_ids must be a non-empty array of L####/P### ids" % ep)
                    if not nonempty_str(e.get("quote")):
                        errs.append("%s.quote missing or empty" % ep)
            for k in EXTRA_REQUIRED.get(sec, []):
                if not nonempty_str(it.get(k)):
                    errs.append("%s.%s missing or empty" % (p, k))
            if sec == "action_items":
                for f in ("owner", "due"):
                    if f not in it:
                        errs.append("%s.%s missing (use null when not stated)" % (p, f))
                    elif it[f] is not None and not isinstance(it[f], str):
                        errs.append("%s.%s must be string or null" % (p, f))
                    t = it.get(f + "_type")
                    if t not in FIELD_TYPES:
                        errs.append("%s.%s_type must be stated|inferred|unknown" % (p, f))
                    elif f in it:
                        if it[f] is None and t != "unknown":
                            errs.append("%s.%s is null so %s_type must be 'unknown'" % (p, f, f))
                        if isinstance(it[f], str) and t == "unknown":
                            errs.append("%s.%s has a value so %s_type cannot be 'unknown' (mark it stated or inferred)" % (p, f, f))
    return errs


def check_item(item, lines_by_id):
    problems = []
    for j, e in enumerate(item["evidence"]):
        missing = [x for x in e["line_ids"] if x not in lines_by_id]
        if missing:
            problems.append("evidence[%d]: unknown line id(s) %s" % (j, ", ".join(missing)))
            continue
        hay = norm(" ".join(lines_by_id[x]["text"] for x in e["line_ids"]))
        if norm(e["quote"]) not in hay:
            problems.append("evidence[%d]: quote is not a verbatim substring of %s" % (j, ", ".join(e["line_ids"])))
    return problems


def flags_for(sec, item):
    flags = []
    if item.get("type") == "inferred":
        flags.append("inferred")
    if sec == "action_items":
        if item.get("owner_type") == "inferred":
            flags.append("owner inferred")
        if item.get("due_type") == "inferred":
            flags.append("due date inferred")
    return flags


def verify(extraction, lines_doc):
    out = copy.deepcopy(extraction)
    by_id = {l["id"]: l for l in lines_doc["lines"]}
    stats = {"total": 0, "verified": 0, "unverified": 0, "by_section": {}}
    for sec in SECTIONS:
        sec_stats = {"verified": 0, "unverified": 0}
        for it in out[sec]:
            problems = check_item(it, by_id)
            it["verification"] = {"status": "unverified" if problems else "verified",
                                  "problems": problems}
            fl = flags_for(sec, it)
            if fl:
                it["flags"] = fl
            sec_stats[it["verification"]["status"]] += 1
            stats["total"] += 1
            stats[it["verification"]["status"]] += 1
        stats["by_section"][sec] = sec_stats
    return out, stats


def display_view(verified):
    d = copy.deepcopy(verified)
    for sec in SECTIONS:
        d[sec] = [it for it in d[sec] if it["verification"]["status"] == "verified"]
    return d


def render_report(verified, stats):
    L = ["# Citation verification report", "",
         "meeting_id: %s" % verified["meeting_id"],
         "transcript_sha256: %s" % verified["transcript_sha256"],
         "source_label: %s" % verified["source_label"], "",
         "Total items: %d | verified: %d | unverified (excluded from display): %d" %
         (stats["total"], stats["verified"], stats["unverified"]), "",
         "| section | verified | unverified |", "|---|---|---|"]
    for sec in SECTIONS:
        s = stats["by_section"][sec]
        L.append("| %s | %d | %d |" % (sec, s["verified"], s["unverified"]))
    bad = [(sec, it) for sec in SECTIONS for it in verified[sec]
           if it["verification"]["status"] == "unverified"]
    if bad:
        L += ["", "## Unverified items"]
        for sec, it in bad:
            L.append("- %s `%s`: %s" % (sec, it["id"], "; ".join(it["verification"]["problems"])))
    flagged = [(sec, it) for sec in SECTIONS for it in verified[sec] if it.get("flags")]
    if flagged:
        L += ["", "## Flagged (shown with a flag, not hidden)"]
        for sec, it in flagged:
            L.append("- %s `%s`: %s" % (sec, it["id"], ", ".join(it["flags"])))
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--lines", required=True)
    ap.add_argument("--extraction", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--report")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 if any item is unverified")
    a = ap.parse_args(argv)
    try:
        with open(a.lines, encoding="utf-8") as f:
            lines_doc = json.load(f)
        with open(a.extraction, encoding="utf-8") as f:
            extraction = json.load(f)
    except (OSError, ValueError) as e:
        print("cannot read input: %s" % e, file=sys.stderr)
        return 2
    errs = schema_errors(extraction)
    if not errs and extraction["transcript_sha256"] != lines_doc.get("transcript_sha256"):
        errs.append("transcript_sha256 does not match the lines file (extraction is for a different transcript)")
    if errs:
        print("SCHEMA INVALID (%d problem(s)):" % len(errs), file=sys.stderr)
        for e in errs:
            print("  - " + e, file=sys.stderr)
        return 2
    verified, stats = verify(extraction, lines_doc)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(verified, f, indent=1, ensure_ascii=False)
    disp = a.out[:-5] + ".display.json" if a.out.endswith(".json") else a.out + ".display.json"
    with open(disp, "w", encoding="utf-8") as f:
        json.dump(display_view(verified), f, indent=1, ensure_ascii=False)
    report = render_report(verified, stats)
    if a.report:
        with open(a.report, "w", encoding="utf-8") as f:
            f.write(report)
    print("verified %d / %d items; unverified %d (excluded from %s)" %
          (stats["verified"], stats["total"], stats["unverified"], disp))
    return 1 if (a.strict and stats["unverified"]) else 0


if __name__ == "__main__":
    sys.exit(main())
