#!/usr/bin/env python3
"""Checks that each of his quotes in the plan is a whole message, or whole sentences of one, as found in his session logs.
Usage: python3 -I check-quotes-whole.py DRAFT.md   (read-only; reads the session logs named in B2a)"""
import glob, json, re, sys
P = "/Users/andre.richardson/.claude/projects/"
plan = open(sys.argv[1], encoding="utf-8").read()
# (name, log fragment to find the message, 'whole' = plan must hold the full message, or a list of whole sentences that must appear)
CASES = [
    ("many questions", "Ask as many questions up front as possible", "whole"),
    ("no guesses", "Suggestive does not mean adding your guesses", "whole"),
    ("mistake reports", "I don't care about you reporting what went wrong", "whole"),
    ("words and codes (the reply only; the log message also holds the question it answers)", "If I don't understand a word, I will just call it out", ["If I don't understand a word, I will just call it out. Don't worry about this. however do not speak to me in rule numbers such as D10 or PV-56 as these do not offer ctx and reqs the friction of me figuring out what they ref, where it is, and then find ctx"]),
    ("helper models", "You do not need to launch any agents other than Haiku or Sonnet", "whole"),
    ("scope reading", "state your scope reading in one sentence before scraping", "whole"),
    ("repeat back three", "repeat back in three sentences where we are", "whole"),
    ("one hundred percent", "Are you sure you're at 100% of what I want", "whole"),
    ("stop and ask", "you will immediately stop AND ASK QUESTIONS", ["Every small detail you will go over, every single thing I say to do, if it doesn't make sense to you, you will immediately stop AND ASK QUESTIONS!!!!!!!!! NO EXCEPTIONSSSSS!!!!!!."]),
    ("repeat back what I want", "Then you will repeat back what I want", ["Then you will repeat back what I want so that we both are in the same vein of what I want, under the same impression so there's no confusion."]),
    ("without lying", "without lying or withholding your lack of clarity", ["does this make sense so far without lying or withholding your lack of clarity on any given thing with >95% certainty?"]),
]
def message(frag):
    for f in glob.glob(P + "*/*.jsonl"):
        for line in open(f, encoding="utf-8", errors="replace"):
            if frag not in line:
                continue
            try:
                d = json.loads(line)
            except Exception:
                continue
            if d.get("type") != "user":
                continue
            c = d.get("message", {}).get("content")
            txt = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text") if isinstance(c, list) else ""
            if frag in txt and "Separate messages" not in txt and "Jackson, 2026" not in txt and "| 5 |" not in txt and "| 7 |" not in txt and len(txt) < 6000:
                return txt.strip()
    return None
bad = 0
for name, frag, mode in CASES:
    m = message(frag)
    if m is None:
        print("NO LOG MESSAGE", name); bad += 1; continue
    if mode == "whole":
        ok = m in plan
        print("whole message in plan:", "yes" if ok else "NO", name)
    else:
        ok = all((s in m and s in plan) for s in mode)
        print("whole sentence in log and plan:", "yes" if ok else "NO", name)
    bad += 0 if ok else 1
print("not whole:", bad)
