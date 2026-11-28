#!/usr/bin/env python3
"""Tests for ../kitt-catch-up-slides.html (Playwright, chromium headless, file:// URL).
Run: python3 test_slides.py   (also writes last-run.txt and ../screens/*.png)"""
import re, sys, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
REPORTS = HERE.parent
DECK = REPORTS / "kitt-catch-up-slides.html"
SOURCE = REPORTS / "kitt-catch-up.html"
SCREENS = REPORTS / "screens"
URL = DECK.as_uri()
LOG = []
RESULTS = []  # (name, ok, detail)


def out(s=""):
    print(s)
    LOG.append(s)


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    out("%s  %s%s" % ("PASS" if ok else "FAIL", name, ("  -- " + detail) if detail and not ok else ""))


def settle(page, ms=1500):
    """Link clicks change the hash; the slide follows on hashchange. Wait (bounded) for them to agree."""
    try:
        page.wait_for_function("() => { const v=[...document.querySelectorAll('.slide')].filter(s=>!s.hidden); return v.length===1 && v[0].id===location.hash.slice(1) }", timeout=ms)
    except Exception:
        pass


def active_info(page):
    return page.evaluate("""() => {
      const v=[...document.querySelectorAll('.slide')].filter(s=>{const r=s.getBoundingClientRect();
        return !s.hidden && getComputedStyle(s).display!=='none' && r.width>0 && r.height>0});
      return {n:v.length, id:v[0]?v[0].id:null, hash:location.hash.slice(1)};}""")


def main():
    SCREENS.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 800}, color_scheme="light")
        page = ctx.new_page()
        console_errors, requests = [], []
        page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: console_errors.append("pageerror: %s" % e))
        page.on("request", lambda r: requests.append(r.url))
        page.goto(URL)
        ids = page.evaluate("[...document.querySelectorAll('.slide')].map(s=>s.id)")
        M = len(ids)
        out("slides: %d" % M)

        # 1 structure: every slide has section name, 'slide N of M', footer sources
        bad = page.evaluate("""(M) => [...document.querySelectorAll('.slide')].map((s,i)=>{
          const sec=s.querySelector('.secname'), num=s.querySelector('.num'), f=s.querySelector('footer.src');
          const ok = sec && sec.textContent.trim() && num && num.textContent.trim()==='slide '+(i+1)+' of '+M
                     && f && f.textContent.trim().length>0;
          return ok?null:s.id}).filter(Boolean)""", M)
        check("every slide shows section name, 'slide N of M' and a sources footer", not bad, "bad: %s" % bad)
        check("slide ids match #sN-M pattern", all(re.fullmatch(r"s\d-\d+", i) for i in ids))
        secs = {}
        for i in ids:
            secs.setdefault(i.split("-")[0], 0)
            secs[i.split("-")[0]] += 1
        check("all 10 sections (0-9) present", sorted(secs) == ["s%d" % n for n in range(10)], str(secs))
        out("slides per section: " + ", ".join("%s=%d" % kv for kv in sorted(secs.items())))
        sizes = [len(re.findall(r"<li>", h)) for h in page.evaluate("[...document.querySelectorAll('.slide .content > ul')].map(u=>u.outerHTML)")]
        check("1-5 bullets per bullet slide", all(1 <= n <= 5 for n in sizes), str(sorted(set(sizes))))

        # 2 each slide renders and is the only one visible
        fails = []
        for i in ids:
            page.evaluate("id => { location.hash = id }", i)
            page.wait_for_function("id => location.hash==='#'+id && !document.getElementById(id).hidden", arg=i)
            a = active_info(page)
            if a["n"] != 1 or a["id"] != i:
                fails.append((i, a))
        check("every slide renders and is the only one visible when active", not fails, str(fails[:3]))

        # 3 Next/Back buttons walk the deck
        page.goto(URL + "#s0-1")
        page.evaluate("1")
        fails = []
        for k in range(1, M):
            page.click("#next")
            a = active_info(page)
            if a["id"] != ids[k] or a["hash"] != ids[k]:
                fails.append(("next", k, a))
        check("Next button lands on the right slide through the whole deck", not fails, str(fails[:3]))
        check("Next disabled on last slide", page.is_disabled("#next"))
        fails = []
        for k in range(M - 2, -1, -1):
            page.click("#back")
            a = active_info(page)
            if a["id"] != ids[k] or a["hash"] != ids[k]:
                fails.append(("back", k, a))
        check("Back button lands on the right slide through the whole deck", not fails, str(fails[:3]))
        check("Back disabled on first slide", page.is_disabled("#back"))

        # 4 keys
        page.goto(URL + "#s0-1")
        fails = []
        seq = [("ArrowRight", 1), ("PageDown", 2), ("ArrowRight", 3), ("ArrowLeft", 2), ("PageUp", 1)]
        for key, k in seq:
            page.keyboard.press(key)
            a = active_info(page)
            if a["id"] != ids[k]:
                fails.append((key, k, a))
        check("ArrowLeft/ArrowRight/PageUp/PageDown move one slide", not fails, str(fails))
        page.keyboard.press("End")
        check("End goes to last slide", active_info(page)["id"] == ids[-1])
        page.keyboard.press("Home")
        check("Home goes to first slide", active_info(page)["id"] == ids[0])
        page.keyboard.press("ArrowLeft")
        check("ArrowLeft on first slide stays on first", active_info(page)["id"] == ids[0])
        page.keyboard.press("End"); page.keyboard.press("ArrowRight")
        check("ArrowRight on last slide stays on last", active_info(page)["id"] == ids[-1])

        # 5 index links (agenda on slide 0 and the Sections panel)
        page.goto(URL + "#s0-1")
        agenda = page.evaluate("[...document.querySelectorAll('ol.agenda a')].map(a=>a.getAttribute('href'))")
        check("agenda lists the 9 content sections", len(agenda) == 9, str(agenda))
        fails = []
        for h in agenda:
            page.goto(URL + "#s0-1")
            page.click('ol.agenda a[href="%s"]' % h)
            settle(page)
            a = active_info(page)
            if a["id"] != h[1:] or a["hash"] != h[1:]:
                fails.append((h, a))
        check("agenda links land on the right slide", not fails, str(fails))
        panel = page.evaluate("[...document.querySelectorAll('#index a')].map(a=>a.getAttribute('href'))")
        fails = []
        for h in panel:
            page.goto(URL + "#s0-2")
            page.click("#idxbtn")
            vis = page.is_visible("#index")
            page.click('#index a[href="%s"]' % h)
            settle(page)
            a = active_info(page)
            if not vis or a["id"] != h[1:] or a["hash"] != h[1:] or page.is_visible("#index"):
                fails.append((h, vis, a))
        check("Sections panel opens; its %d links land on the right slide and close it" % len(panel), not fails, str(fails))
        check("Sections panel has Slack / Teams meetings / GitHub sub-links",
              page.evaluate("['Slack','Teams meetings','GitHub'].every(t=>[...document.querySelectorAll('#index .subs a')].some(a=>a.textContent===t))"))
        check("all internal # links point at a slide", all(h[1:] in ids for h in agenda + panel))

        # 6 each slide's hash loads it directly (fresh load)
        fails = []
        for i in ids:
            page.goto("about:blank")
            page.goto(URL + "#" + i)
            a = active_info(page)
            if a["id"] != i or a["n"] != 1:
                fails.append((i, a))
        check("each slide's #hash loads that slide directly (%d fresh loads)" % M, not fails, str(fails[:3]))
        page.goto(URL + "#nope")
        check("unknown hash falls back to first slide", active_info(page)["id"] == ids[0])

        # 7 links
        links = page.evaluate("[...document.querySelectorAll('a')].map(a=>a.getAttribute('href'))")
        ext = [h for h in links if h and re.match(r"https?:", h)]
        check("every <a> has a non-empty href", all(h and h.strip() for h in links), "empty: %d" % sum(1 for h in links if not (h and h.strip())))
        check("every external link has a non-empty absolute href (%d external)" % len(ext), len(ext) > 0 and all(len(h) > 12 for h in ext))
        check("no remote resources loaded", all(u.startswith("file:") or u.startswith("about:") or u.startswith("data:") for u in requests), str([u for u in requests if not u.startswith("file:")][:3]))

        # 8 source-link coverage (every link in the source's sections 1-6, 8, 9 is in the deck)
        src = SOURCE.read_text(encoding="utf-8")
        keep = []
        for m in re.finditer(r'<section id="s(\d)">(.*?)</section>', src, re.S):
            if True:
                keep += re.findall(r'href="([^"]+)"', m.group(2))
        keep = {h.replace("&amp;", "&") for h in keep if h.startswith("http")}
        deck_links = {h for h in ext}
        missing = sorted(keep - deck_links)
        check("every source link (all 9 source sections) is in the deck (%d links)" % len(keep), not missing, str(missing))

        # 9 body font size at 1280
        fs = page.evaluate("""() => { const f=[...document.querySelectorAll('.slide')].filter(s=>!s.hidden)[0];
            const li=document.querySelector('.slide .content li')||document.querySelector('.slide li');
            const li2=document.getElementById('s1-1').querySelector('li'); document.querySelector('#s1-1').hidden=false;
            const px=parseFloat(getComputedStyle(li2).fontSize); document.querySelector('#s1-1').hidden=true; return px }""")
        check("body text >= 20px at 1280 wide (got %.1fpx)" % fs, fs >= 20)

        # 10 console errors
        check("zero console errors (desktop)", not console_errors, str(console_errors[:3]))

        # 11 overflow at both sizes
        for (w, h) in ((1280, 800), (390, 844)):
            pg = b.new_context(viewport={"width": w, "height": h}).new_page()
            errs = []
            pg.on("console", lambda m, e=errs: e.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e_, e=errs: e.append(str(e_)))
            pg.goto(URL)
            bad = []
            for i in ids:
                pg.evaluate("id => { location.hash = id }", i)
                r = pg.evaluate("""id => { const s=document.getElementById(id);
                  const box=s.getBoundingClientRect(); let child=null; const ft=s.querySelector('footer.src').getBoundingClientRect().top; let over=null;
                  for (const el of s.querySelectorAll('.main *')) { const r=el.getBoundingClientRect(); if (r.height && r.bottom>ft+1) { over=el.tagName; break } }
                  for (const el of s.querySelectorAll('*')) { const r=el.getBoundingClientRect();
                    if (r.width && (r.right>box.right+1 || r.bottom>box.bottom+1 || r.left<box.left-1)) { child=el.tagName+'.'+el.className; break } }
                  const barTop=document.getElementById('bar').getBoundingClientRect().top;
                  return {over, sh:s.scrollHeight, ch:s.clientHeight, sw:s.scrollWidth, cw:s.clientWidth, child, slideBottom:box.bottom, barTop,
                          pageScroll: document.documentElement.scrollHeight>window.innerHeight+1 || document.documentElement.scrollWidth>window.innerWidth+1} }""", i)
                if r["sh"] > r["ch"] + 1 or r["sw"] > r["cw"] + 1 or r["child"] or r["over"] or r["slideBottom"] > r["barTop"] + 1 or r["pageScroll"]:
                    bad.append((i, r))
            check("no content overflows its slide box at %dx%d (%d slides)" % (w, h, M), not bad,
                  "; ".join("%s sh=%s/%s sw=%s/%s child=%s" % (i, r["sh"], r["ch"], r["sw"], r["cw"], r["child"]) for i, r in bad[:6]) + (" ... %d bad" % len(bad)))
            if w == 390:
                mf = pg.evaluate("""() => { pg=0; const s=document.getElementById('s3-5'); s.hidden=false; let m=1e9;
                  for (const t of s.querySelectorAll('svg text')) { const fs=parseFloat(getComputedStyle(t).fontSize); const c=t.getScreenCTM(); const k=Math.hypot(c.a,c.b); m=Math.min(m,fs*k) } s.hidden=true; return m }""")
                check("diagram labels render >= 11px at 390 wide (min %.1fpx)" % mf, mf >= 11)
            check("zero console errors at %dx%d" % (w, h), not errs, str(errs[:3]))
            pg.context.close()

        # 12 screenshots 1280x800 light and dark
        for scheme in ("light", "dark"):
            c = b.new_context(viewport={"width": 1280, "height": 800}, color_scheme=scheme)
            pg = c.new_page()
            pg.goto(URL)
            bg = pg.evaluate("getComputedStyle(document.body).backgroundColor")
            check("%s mode applies (body background %s)" % (scheme, bg), (bg == "rgb(255, 255, 255)") == (scheme == "light"))
            for i in ids:
                pg.evaluate("id => { location.hash = id }", i)
                pg.wait_for_function("id => !document.getElementById(id).hidden", arg=i)
                pg.screenshot(path=str(SCREENS / ("%s-%s.png" % (scheme, i))))
            c.close()
        n = len(list(SCREENS.glob("*.png")))
        check("screenshots saved: light + dark for every slide (%d files)" % n, n == 2 * M)
        b.close()

    passed = sum(1 for r in RESULTS if r[1])
    failed = len(RESULTS) - passed
    out("")
    out("SUMMARY: %d passed, %d failed, %d checks" % (passed, failed, len(RESULTS)))
    (HERE / "last-run.txt").write_text("\n".join(LOG) + "\n", encoding="utf-8")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
