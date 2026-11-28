"""Self-check for one section's slide file. Usage: python3 check_part.py <letter>  (b..i)
Checks: every link of the source section is used; each content slide has 3+ points, a 1-3 sentence
opening line ending "(summary)" (or "Not stated in the sources"), and a sources list holding every link
its points use; every quote in the trace file is word for word in the file it names."""
import html, importlib.util, re, sys
from pathlib import Path

S = Path(__file__).resolve().parents[3]
SECTIONS = {"a": 1, "b": 2, "c": 3, "d": 4, "e": 5, "f": 6, "g": 7, "h": 8, "i": 9}
STYLES = {"primary-source", "key-concept", "comparison", "two-card-case", "numbered-process",
          "four-column-process", "main-side-cards", "vertical-timeline"}


def source_links(n):
    page = (S / "reports/kitt-catch-up.html").read_text()
    part = re.split(r"<h2", page)[n].split("<h2")[0]
    return {html.unescape(u) for u in re.findall(r'href="(http[^"]+)"', part)}


def point_links(pt):
    out = [pt["link"]] if "link" in pt else []
    return out + pt.get("links", [])


def check_slide(sl, fails):
    sid = sl.get("id", "?")
    if sl.get("style") not in STYLES:
        fails.append(f"{sid}: style {sl.get('style')} not allowed")
    ctx = sl.get("context", "").strip()
    sentences = [x for x in re.split(r"(?<=[.!?])\s+", ctx.replace("(summary)", "").strip()) if x]
    if not (ctx.endswith("(summary)") or "Not stated in the sources" in ctx) or not 1 <= len(sentences) <= 3:
        fails.append(f"{sid}: opening line")
    if len(sl.get("points", [])) < 3 and not sl.get("thin_reason"):
        fails.append(f"{sid}: fewer than 3 points and no thin_reason")
    srcs = {u for u, _ in sl.get("sources", [])}
    for pt in sl.get("points", []):
        if not point_links(pt):
            fails.append(f"{sid}: point '{pt.get('label')}' has no link")
        for u, _ in point_links(pt):
            if u not in srcs:
                fails.append(f"{sid}: {u} used but not in sources")
    if not sl.get("title", "").endswith("?"):
        fails.append(f"{sid}: title is not a question")


def check_trace(letter, fails):
    trace = Path(__file__).with_name(f"section_{letter}-trace.md")
    if not trace.exists():
        fails.append("trace file missing")
        return 0
    rows = 0
    for line in trace.read_text().splitlines():
        m = re.match(r"\|(.+?)\|\s*`(.+?)`\s*\|\s*(\S+)\s*\|", line)
        if not m:
            continue
        rows += 1
        quote, fname = m.group(2), m.group(3)
        target = S / "reports" / fname if fname.startswith("kitt") else S / "reports/sections" / fname
        text = html.unescape(target.read_text()) if target.exists() else ""
        if quote not in text:
            fails.append(f"trace quote not in {fname}: {quote[:60]}")
    if rows == 0:
        fails.append("trace has no rows")
    return rows


OVER_JS = """() => [...document.querySelectorAll('section.slide')].map(s => {
  document.querySelectorAll('section.slide').forEach(x => x.classList.toggle('on', x === s));
  const box = s.getBoundingClientRect(), f = s.querySelector('footer').getBoundingClientRect().top; let m = 0, w = 0;
  for (const el of s.querySelectorAll('*')) { if (el.closest('footer')) continue;
    const sc = el.closest('.words .scroll'); if (sc && el !== sc) continue; const r = el.getBoundingClientRect();
    if (r.height) { m = Math.max(m, r.bottom); w = Math.max(w, r.right - box.right); } }
  return [s.id, Math.round(m - f), Math.round(w)]; })"""


def check_fit(slides, fails):
    """Each slide must fit at Jackson's two sizes (3440x1440, 2056x1329) with text at 20px or more."""
    import tempfile, copy
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import build
    from playwright.sync_api import sync_playwright
    page_html = build.render([dict(copy.deepcopy(s), id=f"t{k}") for k, s in enumerate(slides)])
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as fh:
        fh.write(page_html)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, h in ((3440, 1440), (2056, 1329), (2056, 1180)):
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.goto(Path(fh.name).as_uri())
            for (sid, down, right), sl in zip(pg.evaluate(OVER_JS), slides):
                if down > 0 or right > 1:
                    fails.append(f"{sl.get('id')}: too much for one slide at {w}x{h}: {down}px past the footer, {right}px past the right edge (split it or tighten wording, same meaning)")
        b.close()


def main(letter):
    spec = importlib.util.spec_from_file_location("part", Path(__file__).with_name(f"section_{letter}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fails, used = [], set()
    for sl in mod.SLIDES:
        check_slide(sl, fails)
        used |= {u for pt in sl.get("points", []) for u, _ in point_links(pt)}
    missing = source_links(SECTIONS[letter]) - used
    fails += [f"source link not used: {u}" for u in sorted(missing)]
    rows = check_trace(letter, fails)
    check_fit(mod.SLIDES, fails)
    for f in fails:
        print("FAIL", f)
    print(f"SUMMARY section {letter}: {len(mod.SLIDES)} slides, {rows} trace rows, {len(fails)} problems")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
