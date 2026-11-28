import re, sys
# prototype: split markdown at headings; per section count lines and done-point candidates
path = sys.argv[1]; limit = int(sys.argv[2])
lines = open(path, encoding="utf-8").read().split("\n")
if lines and lines[-1] == "": lines.pop()
heads = []; infence = False
for i, l in enumerate(lines, 1):
    if l.lstrip().startswith("```"): infence = not infence
    if not infence:
        m = re.match(r"^(#{1,6})\s+(.*)$", l)
        if m: heads.append((i, len(m.group(1)), m.group(2)))
secs = []
for k, (ln, lvl, title) in enumerate(heads):
    end = len(lines)
    for ln2, lvl2, _ in heads[k+1:]:
        if lvl2 <= lvl: end = ln2 - 1; break
    own_end = heads[k+1][0]-1 if k+1 < len(heads) else len(lines)  # up to next heading of any level
    body = lines[ln-1:own_end]
    accept = sum(1 for b in body if re.match(r"^\s*(\*\*)?Accept(\*\*)?\s*:", b, re.I))
    ac = sum(1 for b in body if re.match(r"^\s*[-*]\s+\[[ xX]\]", b))
    secs.append((ln, lvl, title, own_end-ln+1, end-ln+1, accept, ac))
print("headings:", len(secs), " total lines:", len(lines))
print("sections over", limit, "lines (own text to next heading | including subsections):")
for ln, lvl, t, own, tot, a, c in secs:
    if own > limit or tot > limit: print(f"L{ln} h{lvl} '{t[:60]}' own={own} withsub={tot} accept={a} checkbox={c}")
print("--- all ---")
for ln, lvl, t, own, tot, a, c in secs: print(f"L{ln}\th{lvl}\town={own}\twithsub={tot}\taccept={a}\tcheckbox={c}\t{t[:60]}")
