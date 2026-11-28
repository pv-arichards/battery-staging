#!/usr/bin/env python3
"""Copy references/tokens.css and prototype/sample-data.json into prototype/index.html.

The prototype is a single file, so the tokens and the data are embedded between markers:
  /* tokens:begin */ ... /* tokens:end */      (inside the <style> element)
  <!-- data:begin --> ... <!-- data:end -->    (inside the embedded-data script element)
Run after editing tokens.css or sample-data.json. Stdlib only. Idempotent.
Usage: sync_prototype.py [--check]   (--check exits 1 if index.html is out of date)
"""
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
TOKENS = os.path.join(ROOT, "references", "tokens.css")
DATA = os.path.join(ROOT, "prototype", "sample-data.json")
PAGE = os.path.join(ROOT, "prototype", "index.html")


def build(page_text):
    with open(TOKENS, encoding="utf-8") as fh:
        tokens = fh.read().rstrip("\n")
    with open(DATA, encoding="utf-8") as fh:
        data = json.dumps(json.load(fh), indent=1, ensure_ascii=False)
    data = data.replace("</", "<\\/").replace("-->", "--\\u003e")
    out = re.sub(r"/\* tokens:begin \*/.*?/\* tokens:end \*/",
                 lambda m: "/* tokens:begin */\n" + tokens + "\n/* tokens:end */", page_text, flags=re.S)
    out = re.sub(r"<!-- data:begin -->.*?<!-- data:end -->",
                 lambda m: "<!-- data:begin -->\n" + data + "\n<!-- data:end -->", out, flags=re.S)
    return out


def main(argv):
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    new = build(page)
    if "--check" in argv:
        return 0 if new == page else 1
    if new != page:
        with open(PAGE, "w", encoding="utf-8") as fh:
            fh.write(new)
        print("updated", PAGE)
    else:
        print("already in sync")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
