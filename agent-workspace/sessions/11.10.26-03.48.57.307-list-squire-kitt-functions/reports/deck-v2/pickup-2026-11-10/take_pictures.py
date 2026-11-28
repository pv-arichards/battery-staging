"""Pictures of every slide of the deck as it stands. Changes nothing in the deck.
Usage: python3 take_pictures.py <path-to-html> <out-folder>
Sizes: Jackson's two screens ("3440x1440 and 2056x1329 are my two sizes", approved spec),
plus 2056x1180 (mine: his smaller screen minus a browser's bars, the size the deck's own test uses)."""
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

SIZES = [(3440, 1440), (2056, 1329), (2056, 1180)]

def main(html, out):
    url = Path(html).resolve().as_uri()
    out = Path(out)
    facts = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for w, h in SIZES:
            folder = out / f"{w}x{h}"
            folder.mkdir(parents=True, exist_ok=True)
            page = browser.new_page(viewport={"width": w, "height": h})
            page.goto(url)
            page.wait_for_timeout(300)
            ids = page.evaluate("[...document.querySelectorAll('section.slide')].map(s => s.id)")
            rows = []
            for n, sid in enumerate(ids, 1):
                page.goto(url + "#" + sid)
                page.wait_for_timeout(120)
                shown = page.evaluate("[...document.querySelectorAll('section.slide.on')].map(s => s.id)")
                info = page.evaluate("""(sid) => { const s = document.getElementById(sid);
                    const w = s.querySelector('.words'); if (!w) return {sidebar: false};
                    const sc = w.querySelector('.scroll') || w;
                    return {sidebar: true, needs_scroll: sc.scrollHeight > sc.clientHeight + 2,
                            hidden_px: Math.max(0, sc.scrollHeight - sc.clientHeight)}; }""", sid)
                name = f"{n:02d}-{sid}.png"
                page.screenshot(path=str(folder / name))
                rows.append({"n": n, "id": sid, "shown": shown, "file": name, **info})
            facts[f"{w}x{h}"] = rows
            page.close()
        browser.close()
    (out / "facts.json").write_text(json.dumps(facts, indent=1))
    for size, rows in facts.items():
        wrong = [r["id"] for r in rows if r["shown"] != [r["id"]]]
        side = [r for r in rows if r.get("sidebar")]
        scroll = [r for r in side if r.get("needs_scroll")]
        print(f"{size}: {len(rows)} pictures; wrong slide shown: {len(wrong)} {wrong[:5]}; "
              f"slides with a sidebar: {len(side)}; sidebar needs scrolling: {len(scroll)}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
