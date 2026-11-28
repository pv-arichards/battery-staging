"""Tests for deck v2 (first slice: title, roadmap, Part 1 opening, "In one minute").

Usage: python3 test_slice.py <path-to-html>
Each test names what of Jackson's it checks (AGENTS.md "Test what Jackson asked for").
"""
import re
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ALLOWED = {"#0b1620", "#183346", "#2a5367", "#537b8e", "#9ab7c1", "#e3edf0", "#c5c7cc",
           "#b0b2b8", "#293b47", "#142834", "#45505c", "#686d77", "#8d8f97"}
STYLES = {"title", "roadmap", "recap", "opening-question", "primary-source", "part-divider",
          "key-concept", "comparison", "two-card-case", "numbered-process",
          "four-column-process", "main-side-cards", "vertical-timeline"}
SIZES = [(3440, 1440), (2056, 1329)]
# Jackson's screens minus a browser's tabs and toolbar (his report: words "jumbled and overriding each other"),
# plus a small window, so a fit is proven at the window sizes he really reads in.
WINDOWS = SIZES + [(3440, 1300), (2056, 1180), (1440, 800)]
SLICE_LINKS = [
    "https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698",
    "https://planview.slack.com/archives/C0C5TTCDJJX/p1793367542011789",
    "https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850",
    "https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737",
    "https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802",
    "https://github.com/ps-p0/Planview.Framework/pull/104",
    "https://github.com/ps-p0/Planview.Capabilities/pull/64",
    "https://github.com/pv-platforma/dovetail/pull/10444",
    "https://planview.slack.com/archives/C0BLM0R93QW/p1792588010345789",
]
SUMMARY_NOTE = "(summary) = our plain retelling of the sources"
SOURCE_PAGE = Path(__file__).resolve().parents[2] / "kitt-catch-up.html"


def all_source_links():
    """Every unique web link on the catch-up page (53, counted by script 2026-11-10)."""
    import html as _h
    return sorted({_h.unescape(u) for u in re.findall(r'href="(http[^"]+)"', SOURCE_PAGE.read_text())})


FULL = "--full" in sys.argv


def rgb_to_hex(value):
    nums = re.findall(r"[\d.]+", value)
    if len(nums) == 4 and float(nums[3]) == 0:
        return None  # fully transparent
    return "#" + "".join(f"{int(float(n)):02x}" for n in nums[:3])


def luminance(hexcode):
    chans = [int(hexcode[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    chans = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in chans]
    return 0.2126 * chans[0] + 0.7152 * chans[1] + 0.0722 * chans[2]


def ratio(a, b):
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def test_colours_only_from_pictures(page, html_text):
    """Jackson: "i sent 2 for the color 1 and 2". Every colour in the CSS and on screen is one of the 13."""
    css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", html_text, re.S) + re.findall(r'style="([^"]*)"', html_text))
    bad = {h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}\b", css) if h.lower() not in ALLOWED}
    named = re.findall(r"(?<![\w-])(red|blue|green|black|white|gray|grey|orange|yellow|purple|pink|navy|teal|silver)(?![\w-])", css)
    if named:
        bad.add("named colours " + ",".join(sorted(set(named))))
    if re.search(r"#[0-9a-fA-F]{3}\b(?![0-9a-fA-F])", css):
        bad.add("3-digit hex used")
    used = page.evaluate("""() => { const out = new Set();
      for (const el of document.querySelectorAll('*')) { const s = getComputedStyle(el);
        for (const p of ['color','backgroundColor','borderTopColor','borderRightColor','borderBottomColor',
          'borderLeftColor','outlineColor','textDecorationColor']) out.add(s[p]);
        for (const p of ['boxShadow','backgroundImage','textShadow'])
          for (const m of (s[p] || '').match(/rgba?\\([^)]*\\)/g) || []) out.add(m); }
      return [...out]; }""")
    for value in used:
        hexcode = rgb_to_hex(value)
        if hexcode and hexcode not in ALLOWED:
            bad.add(hexcode)
    return not bad, f"colours not in pictures 1-2: {sorted(bad)}" if bad else "all colours from pictures 1-2"


def test_text_contrast(page, html_text):
    """Jackson's pick "4.5:1, as the standard says (Recommended)": every text colour on its background."""
    pairs = page.evaluate("""() => { const out = [];
      const bg = el => { while (el) { const c = getComputedStyle(el).backgroundColor;
          if (c && !/rgba\\(0, 0, 0, 0\\)|transparent/.test(c)) return c; el = el.parentElement; }
        return 'rgb(255, 255, 255)'; };
      for (const el of document.querySelectorAll('body *')) { if (['SCRIPT','STYLE'].includes(el.tagName)) continue;
        const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
        if (own) out.push([el.tagName, getComputedStyle(el).color, bg(el), el.textContent.trim().slice(0, 40)]); }
      return out; }""")
    fails = []
    for tag, fg, bg, text in pairs:
        fg_hex, bg_hex = rgb_to_hex(fg), rgb_to_hex(bg)
        if fg_hex and bg_hex and ratio(fg_hex, bg_hex) < 4.5:
            fails.append(f"{tag} {fg_hex} on {bg_hex} {ratio(fg_hex, bg_hex):.2f}: {text}")
    return not fails, "; ".join(fails[:5]) if fails else f"{len(pairs)} text items at 4.5:1 or more"


def test_dark_title_and_parts(page, html_text):
    """Jackson: "Dark title and Parts, light rest (Recommended)"."""
    rows = page.evaluate("""() => [...document.querySelectorAll('section.slide')].map(s =>
      [s.id, s.className, getComputedStyle(s).backgroundColor, getComputedStyle(s).backgroundImage])""")
    fails = []
    for sid, cls, bgc, bgi in rows:
        dark = "title" in cls.split() or "part-divider" in cls.split()
        has_dark = "24, 51, 70" in bgc or "24, 51, 70" in bgi
        has_light = "227, 237, 240" in bgc
        if dark != has_dark or (not dark and not has_light):
            fails.append(sid)
    return not fails and rows, f"wrong background: {fails}" if fails else f"{len(rows)} slides right"


def test_layout_style_labels(page, html_text):
    """Jackson: "two for the slide layout". Each slide carries one of the 13 layout styles."""
    rows = page.evaluate("() => [...document.querySelectorAll('section.slide')].map(s => [s.id, s.className])")
    fails = [sid for sid, cls in rows if len(set(cls.split()) & STYLES) != 1]
    return bool(rows) and not fails, f"no single style: {fails}" if fails else f"{len(rows)} slides labelled"


FIT_JS = """() => { const out = [];
  for (const s of document.querySelectorAll('section.slide')) {
    document.querySelectorAll('section.slide').forEach(x => x.classList.toggle('on', x === s));
    const box = s.getBoundingClientRect();
    if (!box.width) out.push(s.id + ' not shown when measured');
    const foot = s.querySelector('footer'); const fb = foot ? foot.getBoundingClientRect() : null;
    for (const el of s.querySelectorAll('*')) {
      if (el.closest('footer')) continue;
      const sc = el.closest('.words .scroll'); if (sc && el !== sc) continue; const r = el.getBoundingClientRect();
      if (!r.width || !r.height) continue;
      if (r.right > box.right + 1 || r.bottom > box.bottom + 1 || r.left < box.left - 1)
        out.push(s.id + ' spills: ' + el.tagName);
      if (fb && r.bottom > fb.top + 1 && r.top < fb.bottom) out.push(s.id + ' overlaps footer: ' + el.tagName);
      const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      if (own && parseFloat(getComputedStyle(el).fontSize) < 20) out.push(s.id + ' text under 20px: ' + el.tagName);
    }
    if (!foot) out.push(s.id + ' has no footer');
  } return out; }"""


def test_fits_at_his_sizes(browser, url):
    """Jackson: "Only my two sizes" (3440x1440, 2056x1329), plus real window sizes; "At least 20px (Recommended)" on the 1920x1080 slide canvas."""
    fails = []
    for width, height in WINDOWS:
        page = browser.new_page(viewport={"width": width, "height": height})
        page.goto(url)
        page.wait_for_timeout(200)
        fails += [f"{width}x{height} {f}" for f in page.evaluate(FIT_JS)]
        page.close()
    return not fails, "; ".join(fails[:6]) if fails else f"fits at {len(WINDOWS)} window sizes, text 20px or more on the slide canvas"


def test_navigation(page, html_text):
    """Jackson: "paged organized grouped sectioned ... ensure it ... functions as it should"."""
    ids = page.evaluate("() => [...document.querySelectorAll('section.slide')].map(s => s.id)")
    if len(ids) < 2:
        return False, "fewer than 2 slides"
    shown = "() => [...document.querySelectorAll('section.slide')].filter(s => getComputedStyle(s).display !== 'none').map(s => s.id)"
    fails = []
    page.evaluate("() => { location.hash = '' }")
    page.goto(page.url.split("#")[0] + "#" + ids[0])
    page.keyboard.press("ArrowRight")
    if page.evaluate(shown) != [ids[1]]:
        fails.append("ArrowRight")
    page.keyboard.press("ArrowLeft")
    if page.evaluate(shown) != [ids[0]]:
        fails.append("ArrowLeft")
    for label, want in (("Next", ids[1]), ("Back", ids[0])):
        btn = page.get_by_role("button", name=label)
        if btn.count() != 1:
            fails.append(f"no {label} button")
            continue
        btn.click()
        if page.evaluate(shown) != [want]:
            fails.append(f"{label} button does not move")
    sec = page.get_by_role("button", name="Sections")
    if sec.count() != 1:
        fails.append("no Sections button")
    else:
        sec.click()
        page.locator(f'#index a[href="#{ids[-1]}"]').click()
        page.wait_for_timeout(150)
        if page.evaluate(shown) != [ids[-1]]:
            fails.append("Sections index link does not open its slide")
    page.goto(page.url.split("#")[0] + "#" + ids[-1])
    page.reload()
    if page.evaluate(shown) != [ids[-1]]:
        fails.append("slide address does not open its slide")
    return not fails, f"navigation fails: {fails}" if fails else f"keys, buttons, Sections, addresses work ({len(ids)} slides)"


def test_sections_shown(page, html_text):
    """Jackson: "grouped sectioned". A Part divider opens Part 1; every slide shows its section."""
    rows = page.evaluate("""() => [...document.querySelectorAll('section.slide')].map(s =>
      [s.id, s.className, (s.querySelector('.where') || {}).textContent || ''])""")
    fails = [sid for sid, cls, where in rows if not where.strip()]
    for n in (1, 2, 3) if FULL else (1,):
        first = next((i for i, r in enumerate(rows) if r[0].startswith(f"s{n}-")), None)
        if first is None or "part-divider" not in rows[first][1]:
            fails.append(f"Part {n} does not open with a divider")
    return not fails, f"missing: {fails}" if fails else "every slide shows its section; Part 1 opens with a divider"


def test_opening_lines_and_footers(page, html_text):
    """Jackson: "nothing connects anything or explains their context ... without fabrication"."""
    rows = page.evaluate("""() => [...document.querySelectorAll('section.slide.content')].map(s =>
      [s.id, (s.querySelector('p.context') || {}).textContent || '',
       (s.querySelector('footer') || {}).textContent || '', s.querySelectorAll('.words .srcs a[href]').length])""")
    fails = []
    for sid, ctx, foot, links in rows:
        ctx = ctx.strip()
        sentences = [x for x in re.split(r"(?<=[.!?])\s+", ctx.replace("(summary)", "").strip()) if x]
        if not (ctx.endswith("(summary)") or "Not stated in the sources" in ctx) or not 1 <= len(sentences) <= 3:
            fails.append(f"{sid} opening line")
        if links < 1 or SUMMARY_NOTE not in foot:
            fails.append(f"{sid} footer")
    return bool(rows) and not fails, f"{fails}" if fails else f"{len(rows)} content slides have opening line and footer"


def test_slice_points_and_links(page, html_text):
    """Jackson: "Nothing dropped (Recommended)"; "Keep all three as written" (at least 3 points per slide)."""
    hrefs = set(page.evaluate("() => [...document.querySelectorAll('a[href]')].map(a => a.href)"))
    wanted = all_source_links() if FULL else SLICE_LINKS
    missing = [u for u in wanted if u not in hrefs]
    counts = page.evaluate("""() => [...document.querySelectorAll('section.slide.content')].map(s =>
      [s.id, s.querySelectorAll('.point').length, s.dataset.thinReason || ''])""")
    thin = [f"{sid}:{n}" for sid, n, why in counts if n < 3 and not why.strip()]
    counts = [[sid, n] for sid, n, why in counts]
    ok = not missing and not thin and bool(counts)
    return ok, f"missing links {missing}; thin slides {thin}" if not ok else f"all {len(wanted)} links; points per slide {counts}"


def test_sidebar_readable(page, html_text):
    """Jackson: "you could have just put them in a sidebar". Every content slide has a sidebar with its words and
    sources; one that holds more than fits says so ("Scroll for more")."""
    rows = page.evaluate("""() => [...document.querySelectorAll('section.slide.content')].map(s => {
      document.querySelectorAll('section.slide').forEach(x => x.classList.toggle('on', x === s));
      const w = s.querySelector('.words'); if (!w) return [s.id, 'no sidebar'];
      const sc = w.querySelector('.scroll') || w; sc.scrollTop = 0; sc.dispatchEvent(new Event('scroll'));
      const over = sc.scrollHeight > sc.clientHeight + 2;
      return [s.id, over && !w.classList.contains('more') ? 'overflows with no cue' : ''];})""")
    fails = [f"{sid}: {why}" for sid, why in rows if why]
    return bool(rows) and not fails, "; ".join(fails[:5]) if fails else f"{len(rows)} content slides have a readable sidebar"


def test_named_words_not_marked_unstated(page, html_text):
    """A word the catch-up page explains must not be shown to the reader as "Not stated in the sources",
    and must be shown with the shared word list's sourced meaning.
    Whose ask: Jackson, "No non-fact belongs in any file here" (AGENTS.md "No non-facts in this directory");
    approved spec: a term's meaning "is used only once a source states it". Found by the pickup recheck
    (reports/deck-v2/pickup-2026-11-10/what-is-still-wrong.md, kind A).
    The words and their source quotes are read from parts/glossary.py, not retyped here."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("glossary", Path(__file__).resolve().parents[1] / "parts" / "glossary.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    names = ["pm", "ryan niemeyer", "ryan baumgardner", "shawn lacroix"]
    missing_entry = [w for w in names if w not in mod.WORDS]
    known = {w: mod.WORDS[w] for w in names if w in mod.WORDS}
    not_in_source = [w for w, e in known.items() if e["quote"] not in Path(e["file"]).read_text()]
    import html as _h
    wrong, shown = [], {w: 0 for w in known}
    for sid, body in re.findall(r'<section[^>]*\bid="(s\d+-\d+)"[^>]*>(.*?)</section>', html_text, re.S):
        for words, meaning in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", body, re.S):
            listed = [x.strip().lower() for x in re.split(r",| and ", _h.unescape(words))]
            for w, e in known.items():
                if w not in listed:
                    continue
                if _h.unescape(meaning).strip().startswith(e["meaning"]):
                    shown[w] += 1
                else:
                    wrong.append(f"{sid}: {w}")
    never = [w for w, n in shown.items() if n == 0]
    ok = not (missing_entry or not_in_source or wrong or never)
    return ok, (f"no word-list entry: {missing_entry}; quote missing from its source: {not_in_source}; "
                f"shown without the sourced meaning: {wrong}; never shown: {never}" if not ok
                else f"{len(known)} words the source page explains are shown with their sourced meaning ({sum(shown.values())} places)")


def run(path):
    url = Path(path).resolve().as_uri()
    html_text = Path(path).read_text()
    results, errors, remote = [], [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": SIZES[1][0], "height": SIZES[1][1]})
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("request", lambda r: remote.append(r.url) if not r.url.startswith(("file:", "data:", "about:")) else None)
        page.goto(url)
        page.wait_for_timeout(300)
        for test in (test_colours_only_from_pictures, test_text_contrast, test_dark_title_and_parts,
                     test_layout_style_labels, test_sections_shown, test_opening_lines_and_footers,
                     test_slice_points_and_links, test_sidebar_readable, test_navigation,
                     test_named_words_not_marked_unstated):
            results.append((test.__name__,) + tuple(test(page, html_text)))
        results.append(("test_fits_at_his_sizes",) + tuple(test_fits_at_his_sizes(browser, url)))
        browser.close()
    results.append(("test_no_errors_no_internet", not errors and not remote,
                    f"errors {errors[:3]}; remote {remote[:3]}" if errors or remote else "no browser errors, nothing from the internet"))
    for name, ok, note in results:
        print(("PASS " if ok else "FAIL ") + name + ": " + note)
    failed = sum(1 for r in results if not r[1])
    print(f"SUMMARY: {len(results) - failed} passed, {failed} failed")
    return failed


if __name__ == "__main__":
    sys.exit(1 if run([a for a in sys.argv[1:] if not a.startswith("--")][0]) else 0)
