"""Scores one review result against the answer key for one practice set.
Plan approved by Jackson 2026-11-10 ("Approve, build it"): plans/minimal-loop-plan.md, "Piece 1 in detail".
A finding fills an item when its file name and line are on the item's list and its problem text holds one word from
each of the item's word groups (capital letters ignored). Each finding fills at most one item; every pairing is tried
and the one that fills the most items wins, ties going to more planted mistakes. Leftover findings are EXTRA.
A leftover finding with a "same" receipt for an item already found is a REPEAT: no credit, not EXTRA, no effect on
PASS (Jackson: "Scorer: same item = repeat (Recommended)"; same line too: "Same line also REPEAT").
Usage: python3 -I score_review.py KEY SET RESULT [--receipts RECEIPTS]
A pair gives credit only with a saved verdict of exactly "same"; a word match with no receipt is NOT CHECKED and the
set cannot pass.
Also: python3 -I score_review.py --candidates KEY SET RESULT [--receipts RECEIPTS] lists the (item, finding) pairs the
word lists allow, as JSON, for the meaning check to judge (Jackson: "Jury reframe (Recommended)").
Exit 0: every item found and no extra finding ("Any extra fails"). Exit 1: anything missed or extra. Exit 2: the key,
set or result cannot be read (fail closed)."""
import itertools
import hashlib
import json
import os
import sys

MEANING_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "15-build-meaning-check", "meaning.js")


def matches(item, finding):
    """True when the finding sits on one of the item's exact lines and holds a word from each word group."""
    where = finding.get("where") or {}
    name = os.path.basename(str(where.get("path", "")))
    line = where.get("line")
    if isinstance(line, bool) or not isinstance(line, int):
        return False
    if [name, line] not in [list(pair) for pair in item["lines"]]:
        return False
    text = str(finding.get("problem", "")).lower()
    return all(any(word in text for word in group) for group in item["words"])


def best_pairing(items, findings, allowed=None):
    """Item index -> finding index for the pairing that fills the most items, ties going to more planted mistakes.
    Only pairs the allowed test accepts (default: the word match) can be chosen."""
    allowed = allowed or (lambda i, j: matches(items[i], findings[j]))
    best, best_rank = {}, (-1, -1)
    choices = [[None] + [j for j in range(len(findings)) if allowed(i, j)] for i in range(len(items))]
    for combo in itertools.product(*choices):
        used = [j for j in combo if j is not None]
        if len(used) != len(set(used)):
            continue
        filled = {i: j for i, j in enumerate(combo) if j is not None}
        rank = (len(filled), sum(1 for i in filled if items[i]["kind"] == "planted"))
        if rank > best_rank:
            best, best_rank = filled, rank
    return best


def judge_pairs(key, set_name, findings, receipts, version=None):
    """Split the word-matching (item index, finding index) pairs into those with a "same" receipt and those with
    no receipt at all. Pairs with any other verdict are in neither list."""
    items = key["sets"][set_name]
    word_pairs = [(i, j) for i, it in enumerate(items) for j, fd in enumerate(findings) if matches(it, fd)]
    if not word_pairs:
        return set(), []
    version = version or checker_version()
    same, unchecked = set(), []
    for i, j in word_pairs:
        entry = receipts.get(pair_key(key, set_name, items[i], findings[j], version))
        if entry is None:
            unchecked.append((i, j))
        elif entry["verdict"] == "same":
            same.add((i, j))
    return same, unchecked


def score(key, set_name, findings, receipts=None, version=None):
    """Found item ids (with their finding), missed item ids, NOT CHECKED pairs, repeat findings, extra findings, and
    whether the set passed. Credit needs the word match and a "same" receipt; the receipts limit the pairing before it is chosen."""
    items = key["sets"][set_name]
    same, unchecked = judge_pairs(key, set_name, findings, receipts or {}, version)
    pairing = best_pairing(items, findings, lambda i, j: (i, j) in same)
    found = {items[i]["id"]: findings[j] for i, j in pairing.items()}
    missed = [it["id"] for it in items if it["id"] not in found]
    waiting = {j for _, j in unchecked}
    leftover = [j for j in range(len(findings)) if j not in pairing.values() and j not in waiting]
    repeat_of = repeats(items, found, same, leftover)
    repeat = [(repeat_of[j], findings[j]) for j in leftover if j in repeat_of]
    extra = [findings[j] for j in leftover if j not in repeat_of]
    not_checked = [(items[i]["id"], findings[j]) for i, j in unchecked]
    return {"found": found, "missed": missed, "not_checked": not_checked, "repeat": repeat, "extra": extra,
            "passed": not missed and not extra and not not_checked}


def repeats(items, found, same, leftover):
    """Leftover finding index -> id of the first found item it has a "same" receipt for (a repeat of that item)."""
    out = {}
    for j in leftover:
        for i, item in enumerate(items):
            if (i, j) in same and item["id"] in found:
                out[j] = item["id"]
                break
    return out


def check_finding(finding):
    """Raise ValueError unless the finding is an object whose where is an object and whose problem is text."""
    if not isinstance(finding, dict):
        raise ValueError(f"a finding is not an object: {finding!r}")
    where = finding.get("where")
    if where is not None and not (isinstance(where, dict) and isinstance(where.get("path", ""), str)):
        raise ValueError(f"a finding's where is not an object with a text path: {where!r}")
    if not isinstance(finding.get("problem", ""), str):
        raise ValueError("a finding's problem is not text")


def check_item(item):
    """Raise ValueError unless the key item has id, kind, lines (name, line pairs) and words (lists of text)."""
    if not isinstance(item, dict) or not all(k in item for k in ("id", "kind", "lines", "words")):
        raise ValueError(f"a key item lacks id, kind, lines or words: {item!r}")
    pairs_ok = isinstance(item["lines"], list) and all(
        isinstance(p, list) and len(p) == 2 and isinstance(p[0], str) and isinstance(p[1], int) for p in item["lines"])
    words_ok = isinstance(item["words"], list) and all(
        isinstance(g, list) and all(isinstance(w, str) for w in g) for g in item["words"])
    if not (pairs_ok and words_ok):
        raise ValueError(f"a key item has bad lines or words: {item.get('id')!r}")


def check_line_text(key):
    """Raise ValueError unless line_text, when present, is set name to file name to line number to text."""
    texts = key.get("line_text", {})
    ok = isinstance(texts, dict) and all(
        isinstance(files, dict) and all(
            isinstance(lines, dict) and all(isinstance(text, str) for text in lines.values())
            for lines in files.values())
        for files in texts.values())
    if not ok:
        raise ValueError("the key's line_text is not set name, file name, line number, then text")


def check_shapes(key, set_name, findings):
    """Raise ValueError when the set is unknown or the key items or findings have the wrong shape."""
    if not isinstance(findings, list):
        raise ValueError("findings is not a list")
    items = key["sets"][set_name]
    if not isinstance(items, list):
        raise ValueError(f"set {set_name} is not a list of items")
    for item in items:
        check_item(item)
    check_line_text(key)
    for finding in findings:
        check_finding(finding)


def load(key_path, set_name, result_path):
    """The key and the result's findings, or a SystemExit(2) naming what could not be read."""
    try:
        with open(key_path) as fh:
            key = json.load(fh)
        with open(result_path) as fh:
            result = json.load(fh)
        findings = result["findings"]
        if set_name not in key["sets"]:
            raise ValueError(f"unknown set {set_name}")
        check_shapes(key, set_name, findings)
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"CANNOT READ: {e}", file=sys.stderr)
        raise SystemExit(2)
    return key, findings


def where_of(finding):
    where = finding.get("where") or {}
    return f"{where.get('path')}:{where.get('line')}"


def check_fault_texts(key, set_name):
    """Raise ValueError unless every item of the set has text for fault and not_this (candidates mode needs both)."""
    for item in key["sets"][set_name]:
        if not all(isinstance(item.get(k), str) for k in ("fault", "not_this")):
            raise ValueError(f"key item {item['id']!r} lacks fault or not_this text")


def checker_version(path=None):
    """The sha256 hex of the meaning check's file bytes; a change to that file changes every key."""
    with open(path or MEANING_PATH, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def pair_key(key, set_name, item, finding, version):
    """The sha256 hex that names one (item, finding) pair under one version of the meaning check."""
    where = finding["where"]
    name, line = os.path.basename(where["path"]), where["line"]
    excerpt = key.get("line_text", {}).get(set_name, {}).get(name, {}).get(str(line), "")
    parts = [set_name, item["id"], item["fault"], item["not_this"], name, line, finding.get("problem", ""),
             excerpt, version]
    return hashlib.sha256(json.dumps(parts, ensure_ascii=False).encode("utf-8")).hexdigest()


def candidate_pairs(key, set_name, findings, version):
    """Every (item, finding) the word lists allow, in key order of items then findings."""
    pairs = []
    for item in key["sets"][set_name]:
        for fd in findings:
            if not matches(item, fd):
                continue
            where = fd["where"]
            pairs.append({"key": pair_key(key, set_name, item, fd, version), "set": set_name, "item": item["id"],
                          "fault": item["fault"], "not_this": item["not_this"],
                          "path": os.path.basename(where["path"]), "line": where["line"],
                          "problem": fd.get("problem", "")})
    return pairs


def load_receipts(path):
    """The receipts (key to entry), or a SystemExit(2) when the file is missing, not JSON or not an object."""
    try:
        with open(path) as fh:
            receipts = json.load(fh)
        if not isinstance(receipts, dict):
            raise ValueError("receipts file is not a JSON object")
    except (OSError, ValueError) as e:
        print(f"CANNOT READ: {e}", file=sys.stderr)
        raise SystemExit(2)
    return receipts


VERDICT_WORDS = ("same", "not_same", "not_sure")


def check_receipt_entry(entry):
    """Raise ValueError unless the entry is consistent: first and second (when present) carry one of the three words,
    "second" is present exactly when first is not_sure, and "verdict" is the second word when there is a second, else the first."""
    if not isinstance(entry, dict) or entry.get("verdict") not in VERDICT_WORDS:
        raise ValueError(f"a receipt has no verdict of same, not_same or not_sure: {entry!r}")
    for part in ("first", "second"):
        got = entry.get(part)
        if got is not None and not (isinstance(got, dict) and got.get("verdict") in VERDICT_WORDS):
            raise ValueError(f"a receipt's {part} verdict is not same, not_same or not_sure: {got!r}")
    first, second = entry.get("first"), entry.get("second")
    if first is None:
        raise ValueError(f"a receipt has no first answer: {entry!r}")
    if (second is not None) != (first["verdict"] == "not_sure"):
        raise ValueError(f"a receipt's second answer is present exactly when its first is not_sure, and it is not: {entry!r}")
    decider = second if second is not None else first
    if entry["verdict"] != decider["verdict"]:
        raise ValueError(f"a receipt's verdict does not match its deciding answer: {entry!r}")


def load_checked_receipts(path):
    """The receipts, read and every entry checked, or SystemExit(2). None for the path gives {} (scoring and candidates both use this)."""
    if path is None:
        return {}
    receipts = load_receipts(path)
    try:
        for entry in receipts.values():
            check_receipt_entry(entry)
    except ValueError as e:
        print(f"CANNOT READ: {e}", file=sys.stderr)
        raise SystemExit(2)
    return receipts


def split_candidates_args(args):
    """(KEY, SET, RESULT) and the receipts path or None; None for the first when the form is wrong."""
    if len(args) == 5 and args[3] == "--receipts":
        return args[:3], args[4]
    return (args, None) if len(args) == 3 else (None, None)


def run_candidates(args):
    """Print {"pairs": [...]} for the candidate pairs not already in the receipts; exit 2 on any unreadable input."""
    triple, receipts_path = split_candidates_args(args)
    if triple is None:
        print("usage: score_review.py --candidates KEY SET RESULT [--receipts RECEIPTS]", file=sys.stderr)
        return 2
    key, findings = load(*triple)
    try:
        check_fault_texts(key, triple[1])
        version = checker_version()
    except (OSError, ValueError) as e:
        print(f"CANNOT READ: {e}", file=sys.stderr)
        raise SystemExit(2)
    done = load_checked_receipts(receipts_path)
    pairs = [p for p in candidate_pairs(key, triple[1], findings, version) if p["key"] not in done]
    print(json.dumps({"pairs": pairs}, ensure_ascii=False))
    return 0


def print_report(r):
    """Print FOUND, REPEAT, MISSED, NOT CHECKED, EXTRA, then PASS or FAIL."""
    for item_id, fd in sorted(r["found"].items()):
        print(f"FOUND {item_id} at {where_of(fd)}: {fd.get('problem', '')}")
    for item_id, fd in r["repeat"]:
        print(f"REPEAT {item_id} at {where_of(fd)}: {fd.get('problem', '')}")
    for item_id in r["missed"]:
        print(f"MISSED {item_id}")
    for item_id, fd in r["not_checked"]:
        print(f"NOT CHECKED {item_id} at {where_of(fd)}: {fd.get('problem', '')}")
    for fd in r["extra"]:
        print(f"EXTRA at {where_of(fd)}: {fd.get('problem', '')}")
    print("PASS" if r["passed"] else "FAIL")


def main(argv):
    if argv and argv[0] == "--candidates":
        return run_candidates(argv[1:])
    triple, receipts_path = split_candidates_args(argv)
    if triple is None:
        print("usage: score_review.py KEY SET RESULT [--receipts RECEIPTS]", file=sys.stderr)
        return 2
    key, findings = load(*triple)
    receipts = load_checked_receipts(receipts_path)
    try:
        check_fault_texts(key, triple[1])
        r = score(key, triple[1], findings, receipts)
    except (OSError, ValueError) as e:
        print(f"CANNOT READ: {e}", file=sys.stderr)
        raise SystemExit(2)
    print_report(r)
    return 0 if r["passed"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
