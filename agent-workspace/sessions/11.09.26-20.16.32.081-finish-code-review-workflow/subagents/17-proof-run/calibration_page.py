"""Calibration page for the proof run (stage D): one entry per checker verdict, for Jackson to mark right or wrong.

Jackson (2026-11-10): "after the steadiness rerun and the reference run, you get one short page of about 9 to 10
verdicts, each with the finding, the fault text and the checker's reason; you mark each right or wrong before the
proof run starts".
  build OUT.md PAIRS1 MEANING1 [PAIRS2 MEANING2 ...]  writes the page. Exit 2 on any unreadable or mismatched input.
  check OUT.md PAIRS1 MEANING1 [...]                  exit 0 only if every verdict and field text is on the page.
"""
import json
import re
import sys

HEADING = re.compile(r"^## (\d+)\. ", re.M)


class Bad(Exception):
    """Input that cannot be used; the caller exits 2."""


def load_json(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError) as e:
        raise Bad(f"cannot read {path}: {e}")


def need_str(obj, name, where):
    if not isinstance(obj, dict) or not isinstance(obj.get(name), str):
        raise Bad(f"{where}: missing or non-text {name}")


def check_answer(answer, where):
    need_str(answer, "verdict", where)
    need_str(answer, "reason", where)


def check_verdict(v):
    """Raise Bad unless the verdict has key, verdict, a first answer, and a second that is null or an answer."""
    need_str(v, "key", "a verdict")
    where = f"verdict {v['key']}"
    need_str(v, "verdict", where)
    check_answer(v.get("first"), f"{where} first answer")
    if v.get("second") is not None:
        check_answer(v["second"], f"{where} second answer")


def check_pair(p):
    for name in ("key", "set", "item", "fault", "not_this", "path", "problem"):
        need_str(p, name, f"pair {p.get('key') if isinstance(p, dict) else p}")
    if not isinstance(p.get("line"), int):
        raise Bad(f"pair {p['key']}: line is not a number")


def unique_keys(items, where):
    keys = [i["key"] for i in items]
    for k in keys:
        if keys.count(k) > 1:
            raise Bad(f"{where}: key {k} appears more than once")
    return set(keys)


def load_pair_set(pairs_path, meaning_path):
    """The (pair, verdict) joins of one pairs file and one meaning result, or Bad."""
    pairs, meaning = load_json(pairs_path), load_json(meaning_path)
    if not isinstance(pairs, dict) or not isinstance(pairs.get("pairs"), list):
        raise Bad(f"{pairs_path}: no pairs list")
    if not isinstance(meaning, dict) or meaning.get("complete") is not True:
        raise Bad(f"{meaning_path}: complete is not true")
    verdicts = meaning.get("verdicts")
    if not isinstance(verdicts, list):
        raise Bad(f"{meaning_path}: no verdicts list")
    for p in pairs["pairs"]:
        check_pair(p)
    for v in verdicts:
        check_verdict(v)
    pair_keys = unique_keys(pairs["pairs"], pairs_path)
    verdict_keys = unique_keys(verdicts, meaning_path)
    for k in sorted(verdict_keys - pair_keys):
        raise Bad(f"{meaning_path}: verdict key {k} has no pair")
    for k in sorted(pair_keys - verdict_keys):
        raise Bad(f"{pairs_path}: pair key {k} has no verdict")
    by_key = {p["key"]: p for p in pairs["pairs"]}
    return [(by_key[v["key"]], v) for v in verdicts]


def load_all(args):
    """Every joined entry from the PAIRS MEANING argument pairs, or Bad."""
    if not args or len(args) % 2:
        raise Bad("need PAIRS MEANING file pairs")
    entries = []
    for i in range(0, len(args), 2):
        entries.extend(load_pair_set(args[i], args[i + 1]))
    unique_keys([p for p, _ in entries], "all pairs files")
    return entries


def second_text(verdict):
    second = verdict.get("second")
    if not second:
        return None
    return f"{second['verdict']}: {second['reason']}"


def expected_fields(pair, verdict):
    """(label, exact text) of every checked field of an entry, in page order; the record id is last."""
    fields = [("Set", pair["set"]), ("Item", pair["item"]),
              ("File", f"{pair['path']} line {pair['line']}"), ("Finding", pair["problem"]),
              ("Fault", pair["fault"]), ("Known wrong match to watch for", pair["not_this"] or "(none)"),
              ("Deciding verdict", verdict["verdict"]),
              ("First answer", f"{verdict['first']['verdict']}: {verdict['first']['reason']}")]
    second = second_text(verdict)
    if second is not None:
        fields.append(("Second answer", second))
    return fields + [("Record id", pair["key"])]


def heading_texts(entries):
    """The heading text (after the number) of every entry; says which finding it is when an item has several."""
    totals, seen, texts = {}, {}, []
    for p, _ in entries:
        totals[(p["set"], p["item"])] = totals.get((p["set"], p["item"]), 0) + 1
    for p, _ in entries:
        ident = (p["set"], p["item"])
        seen[ident] = seen.get(ident, 0) + 1
        text = f"{p['set']} {p['item']}, {p['path']} line {p['line']}"
        if totals[ident] > 1:
            text += f", finding {seen[ident]} of {totals[ident]} for this item"
        texts.append(text)
    return texts


def render_entry(number, heading, pair, verdict):
    lines = [f"## {number}. {heading}", ""]
    for label, text in expected_fields(pair, verdict)[:-1]:
        lines.append(f"- {label}: {text}")
    lines += ["- Jackson marks: right / wrong", f"- Record id: {pair['key']}", ""]
    return "\n".join(lines)


INTRO = """Each entry below is one answer from the checker. It compared a finding from a review with a known fault.
The deciding verdict is one of three words:
- same = the checker says this finding is the known fault.
- not_same = it says this finding is a different fault.
- not_sure = it could not tell.
For each entry, read the finding, the fault and the checker's reason, then mark the answer right or wrong.
"""


def build(out_path, args):
    entries = load_all(args)
    heads = heading_texts(entries)
    body = ["# Calibration page: mark each verdict right or wrong", "", INTRO]
    body += [render_entry(n, h, p, v) for n, (h, (p, v)) in enumerate(zip(heads, entries), 1)]
    try:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(body))
    except OSError as e:
        raise Bad(f"cannot write {out_path}: {e}")
    print(f"wrote {len(entries)} entries to {out_path}")
    return 0


LABELS = ("Set", "Item", "File", "Finding", "Fault", "Known wrong match to watch for", "Deciding verdict",
          "First answer", "Second answer", "Jackson marks", "Record id")


def page_blocks(text):
    """The page split into entry blocks, one per numbered heading."""
    starts = [m.start() for m in HEADING.finditer(text)]
    return [text[s:e] for s, e in zip(starts, starts[1:] + [len(text)])]


def parse_block(block):
    """(heading line, {label: [values]}); a line that starts a known label starts a new value, others continue it."""
    head, _, rest = block.partition("\n")
    fields, current = {}, None
    for line in rest.split("\n"):
        label = next((lb for lb in LABELS if line.startswith(f"- {lb}: ")), None)
        if label:
            current = [line[len(label) + 4:]]
            fields.setdefault(label, []).append(current)
        elif current is not None:
            current.append(line)
    return head, {k: ["\n".join(v).rstrip("\n") for v in vs] for k, vs in fields.items()}


def entry_problems(parsed, number, heading, pair, verdict):
    head, fields = parsed
    name = f"entry {number} (record id {pair['key']})"
    problems = []
    if head != f"## {number}. {heading}":
        problems.append(f"{name}: heading missing or changed")
    for label, want in expected_fields(pair, verdict):
        if fields.get(label) != [want.rstrip("\n")]:
            problems.append(f"{name}: {label} missing, changed, extended or repeated")
    if verdict.get("second") is None and "Second answer" in fields:
        problems.append(f"{name}: Second answer should not be there")
    return problems


def missing_in_page(text, entries):
    problems = [] if INTRO in text else ["intro text missing or changed"]
    parsed = [parse_block(b) for b in page_blocks(text)]
    if len(parsed) != len(entries):
        problems.append(f"entry count {len(parsed)} on the page, {len(entries)} verdicts")
    by_id = {}
    for pr in parsed:
        for rid in pr[1].get("Record id", []):
            by_id.setdefault(rid, []).append(pr)
    heads = heading_texts(entries)
    for n, ((pair, verdict), heading) in enumerate(zip(entries, heads), 1):
        found = by_id.get(pair["key"], [])
        if len(found) != 1:
            problems.append(f"entry {n}: record id {pair['key']} found {len(found)} times, want 1")
            continue
        problems += entry_problems(found[0], n, heading, pair, verdict)
    return problems


def check(page_path, args):
    entries = load_all(args)
    try:
        with open(page_path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as e:
        raise Bad(f"cannot read {page_path}: {e}")
    problems = missing_in_page(text, entries)
    for p in problems:
        print(p)
    if not problems:
        print(f"ok: {len(entries)} entries")
    return 1 if problems else 0


def main(argv):
    try:
        if len(argv) >= 3 and argv[0] in ("build", "check"):
            return (build if argv[0] == "build" else check)(argv[1], argv[2:])
        raise Bad("usage: calibration_page.py build|check OUT.md PAIRS1 MEANING1 [PAIRS2 MEANING2 ...]")
    except Bad as e:
        print(f"CANNOT USE: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
