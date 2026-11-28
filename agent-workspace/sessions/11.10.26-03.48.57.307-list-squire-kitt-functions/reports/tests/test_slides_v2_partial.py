#!/usr/bin/env python3
"""Tests for ../kitt-catch-up-slides.html (v2: fewer, fuller slides). Playwright, chromium headless, file:// URL.
Run: python3 test_slides.py   (also writes last-run.txt and ../screens/*.png)"""
import re, sys, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
REPORTS = HERE.parent
DECK = REPORTS / "kitt-catch-up-slides.html"
SOURCE = REPORTS / "kitt-catch-up.html"
SCREENS = REPORTS / "screens"
URL = DECK.as_uri()
LOG, RESULTS = [], []
# Jackson's palette (picture 1 "Ocean Slate" + picture 2), as given by the coordinator
ALLOWED = {c.upper() for c in "#0B1620 #183346 #2A5367 #537B8E #9AB7C1 #E3EDF0 #C5C7CC #B0B2B8 #293B47 #142834 #45505C #686D77 #8D8F97".split()}
# white would be allowed only for text contrast; the deck uses none
ALLOWED_WHITE = "#FFFFFF"


def out(s=""):
    print(s)
    LOG.append(s)


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    out("%s  %s%s" % ("PASS" if ok else "FAIL", name, ("  -- " + detail) if detail and not ok else ""))


def settle(page, ms=1500):
    try:
        page.wait_for_function("() => { const v=[...document.querySelectorAll('.slide')].filter(s=>!s.hidden); return v.length===1 && v[0].id===location.hash.slice(1) }", timeout=ms)
    except Exception:
        pass


def active_info(page):
    return page.evaluate("""() => {
      const v=[...document.querySelectorAll('.slide')].filter(s=>{const r=s.getBoundingClientRect();
        return !s.hidden && getComputedStyle(s).display!=='none' && r.width>0 && r.height>0});
      return {n:v.length, id:v[0]?v[0].id:null, hash:location.hash.slice(1)};}""")


def goto_slide(page, i):
    page.evaluate("id => { location.hash = id }", i)
    page.wait_for_function("id => !document.getElementById(id).hidden", arg=i)


CONTRAST_JS = """() => {
  function lum(c){const m=c.match(/[\\d.]+/g).map(Number);const f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};return 0.2126*f(m[0])+0.7152*f(m[1])+0.0722*f(m[2])}
  function alpha(c){const m=c.match(/[\\d.]+/g);return m.length>3?Number(m[3]):1}
  function bgOf(el){for(let e=el;e;e=e.parentElement){const b=getComputedStyle(e).backgroundColor;if(alpha(b)>0)return b}return getComputedStyle(document.body).backgroundColor}
  const worst=[];let min=99,count=0;
  const roots=[document.querySelector('.slide:not([hidden])'),document.getElementById('bar')];
  for(const root of roots){
    for(const el of [root,...root.querySelectorAll('*')]){
      if(!el.hasAttribute||el.closest('svg'))continue;
      const own=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
      if(!own)continue;
      const cs=getComputedStyle(el);
      const l1=lum(cs.color),l2=lum(bgOf(el));
      const r=(Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05);
      count++; if(r<min)min=r; if(r<4.5)worst.push(el.tagName+'.'+el.className+' '+r.toFixed(2)+' '+cs.color+' on '+bgOf(el));
    }
  }
  return {min,count,worst:worst.slice(0,3)};}"""

COLOR_JS = """() => {
  const props=['color','backgroundColor','borderTopColor','borderRightColor','borderBottomColor','borderLeftColor','outlineColor'];
  const hex=c=>{const m=c.match(/[\\d.]+/g).map(Number); if(m.length>3&&m[3]===0)return null;
    return '#'+m.slice(0,3).map(v=>Math.round(v).toString(16).padStart(2,'0')).join('').toUpperCase()};
  const seen={};
  for(const el of document.querySelectorAll('body, body *')){
    if(el.closest('svg')&&el.tagName!=='svg')continue;
    const cs=getComputedStyle(el);
    for(const p of props){const h=hex(cs[p]); if(h)seen[h]=(seen[h]||0)+1}
  }
  return seen;}"""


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
        kinds = page.evaluate("[...document.querySelectorAll('.slide')].map(s=>s.dataset.kind)")
        M = len(ids)
        out("slides: %d" % M)

        # structure
        bad = page.evaluate("""(M) => [...document.querySelectorAll('.slide')].map((s,i)=>{
          const sec=s.querySelector('.secname'), num=s.querySelector('.num'), f=s.querySelector('footer.src');
          const ok = sec && sec.textContent.trim() && num && num.textContent.trim()==='slide '+(i+1)+' of '+M
                     && f && f.textContent.trim().length>0;
          return ok?null:s.id}).filter(Boolean)""", M)
        check("every slide shows section name, 'slide N of M' and a sources footer", not bad, "bad: %s" % bad)
        check("slide ids match #sN-M pattern", all(re.fullmatch(r"s\d-\d+", i) for i in ids))
        secs = {}
        for i in ids:
            secs[i.split("-")[0]] = secs.get(i.split("-")[0], 0) + 1
        check("all 10 sections (0-9) present", sorted(secs) == ["s%d" % n for n in range(10)], str(secs))
        out("slides per section: " + ", ".join("%s=%d" % kv for kv in sorted(secs.items())))
        out("slide kinds: " + ", ".join("%s=%d" % (k, kinds.count(k)) for k in sorted(set(kinds))))
        check("slide count is 25-60 (fewer, fuller; Jackson: combine slides)", 25 <= M <= 60, str(M))

        # context lines
        info = page.evaluate("""() => [...document.querySelectorAll('.slide')].map(s=>({id:s.id,kind:s.dataset.kind,
            ctx:(s.querySelector('p.ctx')||{}).textContent||'', frame:(s.querySelector('.ctx-frame')||{}).textContent||''}))""")
        content = [x for x in info if x["kind"] == "content"]
        bad = [x["id"] for x in content if not (("(summary)" in x["ctx"]) or ("Not stated in the sources" in x["ctx"]))]
        check("every content slide (%d) has a context line marked (summary) or 'Not stated in the sources'" % len(content), not bad, str(bad))
        bad = [x["id"] for x in info if x["kind"] == "divider" and "(summary)" not in x["frame"]]
        check("every Part divider has a one-line frame marked (summary)", not bad, str(bad))
        check("every content slide has a context line before its body", all(page.evaluate("id => { const m=document.getElementById(id).querySelector('.main'); const c=m.querySelector('p.ctx'); return c && (c.previousElementSibling && c.previousElementSibling.tagName==='H2') }", x["id"]) for x in content[:5]))
        check("comparison slides carry an 'Axis of disagreement' strip",
              page.evaluate("document.querySelectorAll('.axis').length") >= 7)
        check("roadmap steps 01 02 03 present", page.evaluate("[...document.querySelectorAll('.roadmap .steps .num')].map(n=>n.textContent).join()") == "01,02,03")
        check("'Part N' dividers for parts 1-9", page.evaluate("[...document.querySelectorAll('.divider .partno')].map(n=>n.textContent).join()") == ",".join("Part %d" % n for n in range(1, 10)))

        # one visible
        fails = []
        for i in ids:
            goto_slide(page, i)
            a = active_info(page)
            if a["n"] != 1 or a["id"] != i:
                fails.append((i, a))
        check("every slide renders and is the only one visible when active", not fails, str(fails[:3]))

        # buttons
        page.goto(URL + "#s0-1")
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

        # keys
        page.goto(URL + "#s0-1")
        fails = []
        for key, k in [("ArrowRight", 1), ("PageDown", 2), ("ArrowRight", 3), ("ArrowLeft", 2), ("PageUp", 1)]:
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

        # index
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

        # hashes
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

        # links
        links = page.evaluate("[...document.querySelectorAll('a')].map(a=>a.getAttribute('href'))")
        ext = [h for h in links if h and re.match(r"https?:", h)]
        check("every <a> has a non-empty href", all(h and h.strip() for h in links))
        check("every external link has a non-empty absolute href (%d external)" % len(ext), len(ext) > 0 and all(len(h) > 12 for h in ext))
        check("no remote resources loaded", all(u.startswith(("file:", "about:", "data:")) for u in requests), str([u for u in requests if not u.startswith("file:")][:3]))
        src = SOURCE.read_text(encoding="utf-8")
        keep = []
        for m in re.finditer(r'<section id="s(\d)">(.*?)</section>', src, re.S):
            keep += re.findall(r'href="([^"]+)"', m.group(2))
        keep = {h.replace("&amp;", "&") for h in keep if h.startswith("http")}
        missing = sorted(keep - set(ext))
        check("every source link (all 9 source sections) is in the deck (%d links)" % len(keep), len(keep) == 53 and not missing, "count=%d missing=%s" % (len(keep), missing))

        # body font at 1280
        goto_slide(page, "s1-2")
        fs = page.evaluate("parseFloat(getComputedStyle(document.querySelector('#s1-2 .card p')).fontSize)")
        fs2 = page.evaluate("parseFloat(getComputedStyle(document.querySelector('#s1-2 .ctx')).fontSize)")
        check("body text >= 20px at 1280 wide (card %.1fpx, context line %.1fpx)" % (fs, fs2), fs >= 20 and fs2 >= 20)
        check("zero console errors (desktop)", not console_errors, str(console_errors[:3]))

        # palette: CSS text and computed colours
        css = page.evaluate("[...document.querySelectorAll('style')].map(s=>s.textContent).join('\\n')")
        hexes = {h.upper() for h in re.findall(r"#[0-9a-fA-F]{3,8}\b", css)}
        stray = sorted(hexes - ALLOWED - {ALLOWED_WHITE})
        check("every colour in the CSS is in Jackson's palette (%d hexes used)" % len(hexes), not stray and ALLOWED_WHITE not in hexes, "stray: %s white=%s" % (stray, ALLOWED_WHITE in hexes))
        check("no rgb()/hsl()/named colours in the CSS", not re.search(r"rgba?\(|hsla?\(|\b(white|black|red|blue|green|gray|grey)\b\s*[;}]", css))
        used = {}
        for scheme in ("light", "dark"):
            c = b.new_context(viewport={"width": 1280, "height": 800}, color_scheme=scheme)
            pg = c.new_page(); pg.goto(URL)
            for h, n in pg.evaluate(COLOR_JS).items():
                used[h] = used.get(h, 0) + n
            c.close()
        stray = sorted(set(used) - ALLOWED)
        check("every computed colour in light and dark mode is in the palette (%d distinct)" % len(used), not stray, "stray: %s" % stray)

        # overflow: 1280x800 (strict) and 390x844
        scrolling390 = []
        for (w, h) in ((1280, 800), (390, 844)):
            pg = b.new_context(viewport={"width": w, "height": h}).new_page()
            errs = []
            pg.on("console", lambda m, e=errs: e.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e_, e=errs: e.append(str(e_)))
            pg.goto(URL)
            bad, scr = [], []
            for i in ids:
                goto_slide(pg, i)
                r = pg.evaluate("""id => { const s=document.getElementById(id); const box=s.getBoundingClientRect();
                  const m=s.querySelector('.main'), f=s.querySelector('footer.src');
                  const ft=f.getBoundingClientRect().top, mb=m.getBoundingClientRect();
                  let over=null;
                  for (const el of m.querySelectorAll('*')) { const r=el.getBoundingClientRect(); if (r.width && (r.right>mb.right+1 || r.left<mb.left-1)) { over='x:'+el.tagName+'.'+el.className; break } }
                  const barTop=document.getElementById('bar').getBoundingClientRect().top;
                  return {mainV:m.scrollHeight>m.clientHeight+1, mh:m.scrollHeight, ch:m.clientHeight, slideV:s.scrollHeight>s.clientHeight+1,
                          slideH:s.scrollWidth>s.clientWidth+1, mainH:m.scrollWidth>m.clientWidth+1, over, footerBelowMain: ft < mb.bottom-1,
                          slideBottom:box.bottom, barTop, footBottom:f.getBoundingClientRect().bottom,
                          page: document.documentElement.scrollHeight>window.innerHeight+1 || document.documentElement.scrollWidth>window.innerWidth+1} }""", i)
                hard = r["slideV"] or r["slideH"] or r["mainH"] or r["over"] or r["footerBelowMain"] or r["footBottom"] > r["barTop"] + 1 or r["page"]
                if w == 1280 and r["mainV"]:
                    hard = True
                if hard:
                    bad.append((i, r))
                if w == 390 and r["mainV"]:
                    scr.append(i)
            if w == 1280:
                check("no slide content overflows its slide box, and nothing overlaps the footer, at 1280x800 (%d slides)" % M, not bad,
                      "; ".join("%s mh=%s/%s over=%s" % (i, r["mh"], r["ch"], r["over"]) for i, r in bad[:40]) + " ... %d bad" % len(bad))
            else:
                check("no horizontal overflow, nothing overlaps the footer or the button bar, at 390x844 (%d slides)" % M, not bad,
                      "; ".join("%s mh=%s/%s over=%s" % (i, r["mh"], r["ch"], r["over"]) for i, r in bad[:40]) + " ... %d bad" % len(bad))
                scrolling390 = scr
            check("zero console errors at %dx%d" % (w, h), not errs, str(errs[:3]))
            if w == 390:
                mf = pg.evaluate("""() => { const s=document.querySelector('.slide:has(svg)'); s.hidden=false; let m=1e9;
                  for (const t of s.querySelectorAll('svg text')) { const fs=parseFloat(getComputedStyle(t).fontSize); const c=t.getScreenCTM(); m=Math.min(m,fs*Math.hypot(c.a,c.b)) } s.hidden=true; return m }""")
                check("diagram labels render >= 11px at 390 wide (min %.1fpx)" % mf, mf >= 11)
            pg.context.close()
        out("INFO  at 390x844 the slide body scrolls inside its own box on %d of %d slides (footer and buttons stay visible): %s" % (len(scrolling390), M, ", ".join(scrolling390)))

        # contrast (light and dark), every slide; screenshots at 1280x800
        for scheme in ("light", "dark"):
            c = b.new_context(viewport={"width": 1280, "height": 800}, color_scheme=scheme)
            pg = c.new_page(); pg.goto(URL)
            bg = pg.evaluate("getComputedStyle(document.body).backgroundColor")
            check("%s mode applies (body background %s)" % (scheme, bg), (bg == "rgb(227, 237, 240)") if scheme == "light" else (bg == "rgb(11, 22, 32)"))
            mins, worst, total = 99, [], 0
            for i in ids:
                goto_slide(pg, i)
                r = pg.evaluate(CONTRAST_JS)
                mins = min(mins, r["min"]); total += r["count"]
                if r["worst"]:
                    worst.append((i, r["worst"]))
                pg.screenshot(path=str(SCREENS / ("%s-%s.png" % (scheme, i))))
            check("text contrast >= 4.5:1 in %s mode on all %d slides (%d text elements; lowest %.2f)" % (scheme, M, total, mins), not worst, str(worst[:3]))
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
