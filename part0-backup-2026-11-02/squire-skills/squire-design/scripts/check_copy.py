#!/usr/bin/env python3
"""Check UI copy against the mechanical PVDS voice rules (checklist item 19).

Stdlib only. Source of every rule: PVDS content pages
  /content/writing-guidelines/grammar-and-mechanics  (no em dashes, semicolons, ampersands)
  /content/writing-guidelines/date-conventions       ("Jan 1, 2024", no ordinals, no ISO in UI)
  /content/writing-guidelines/user-feedback          (no exclamation points, no "successfully")
  /content/writing-guidelines/terminology            (email, sign in, information, select, show)
It cannot judge sentence case, active voice, or tone. Those stay a manual read.

Usage: check_copy.py FILE [FILE ...]
  .json  every string value is checked, except machine fields (href, ISO dates)
  .html  <style>, <script> and comments are dropped, then tags are stripped
  other  checked as plain text
Exit 0 when clean, 1 when findings exist, 2 on a read error.
"""
import json
import re
import sys

MACHINE_KEYS = {"href", "date", "updatedAt", "generatedAt", "lastVisit", "when", "due"}
ISO = re.compile(r"\b\d{4}-\d{2}-\d{2}(?:T[\d:]+)?\b")
FULL_ISO = re.compile(r"^\d{4}-\d{2}-\d{2}(?:T[\d:]+)?$")

RULES = [
    ("em dash", re.compile("\u2014"), "Avoid em dashes. Simplify the wording instead."),
    ("exclamation point", re.compile(r"!"), "No exclamation points."),
    ("successfully", re.compile(r"\bsuccessful(?:ly)?\b", re.I), "Do not write 'successfully' in success messages."),
    ("ordinal", re.compile(r"\b\d+(?:st|nd|rd|th)\b", re.I), "No ordinals in dates, write 'Jan 1, 2024'."),
    ("ISO date", ISO, "Use 'Jan 1, 2024'. YYYY-MM-DD is for date pickers only."),
    ("semicolon", re.compile(r";"), "Avoid semicolons."),
    ("ampersand", re.compile(r"&(?!\w+;)"), "Avoid ampersands."),
    ("e-mail", re.compile(r"\be-mail\b", re.I), "Write 'email'."),
    ("log in", re.compile(r"\blog[ -]?in\b", re.I), "Write 'sign in'."),
    ("info", re.compile(r"\binfo\b", re.I), "Write 'information'."),
    ("choose", re.compile(r"\bchoose\b", re.I), "Write 'select'."),
    ("unhide", re.compile(r"\bunhide\b", re.I), "Write 'show'."),
]


def strings_from_json(node, key=None):
    if isinstance(node, dict):
        for k, v in node.items():
            yield from strings_from_json(v, k)
    elif isinstance(node, list):
        for v in node:
            yield from strings_from_json(v, key)
    elif isinstance(node, str):
        if key in MACHINE_KEYS or FULL_ISO.match(node):
            return
        yield node


def text_from_html(html):
    html = re.sub(r"<!--.*?-->", " ", html, flags=re.S)
    html = re.sub(r"<(style|script)\b.*?</\1>", " ", html, flags=re.S | re.I)
    html = re.sub(r"<[^>]+>", " ", html)
    return html


def chunks_for(path):
    with open(path, encoding="utf-8") as fh:
        raw = fh.read()
    if path.endswith(".json"):
        return list(strings_from_json(json.loads(raw)))
    if path.endswith((".html", ".htm")):
        return [text_from_html(raw)]
    return [raw]


def check_text(text):
    """Return a list of (rule name, advice, snippet) for one string."""
    found = []
    for name, rx, advice in RULES:
        m = rx.search(text)
        if m:
            start = max(0, m.start() - 20)
            found.append((name, advice, text[start:m.end() + 20].strip()))
    return found


def main(argv):
    paths = argv[1:]
    if not paths:
        print(__doc__)
        return 2
    total = 0
    for path in paths:
        try:
            chunks = chunks_for(path)
        except (OSError, ValueError) as e:
            print("error: %s: %s" % (path, e), file=sys.stderr)
            return 2
        for chunk in chunks:
            for name, advice, snippet in check_text(chunk):
                total += 1
                print("%s: %s: ...%s... %s" % (path, name, snippet, advice))
    print("%d finding(s)" % total)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
