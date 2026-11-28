"""Builds reports/deck-v2/kitt-catch-up-slides.html from content.py. Usage: python3 build.py"""
import html
from pathlib import Path

from content import PARTS, SLIDES

HERE = Path(__file__).parent
E = html.escape

CSS = """
:root{--ink:#0B1620;--ink2:#142834;--muted:#45505C;--bg:#E3EDF0;--dark:#183346;--dark2:#142834;
--line-dark:#9AB7C1;--line:#686D77;--accent:#2A5367;--fill1:#C5C7CC;--fill2:#B0B2B8;--fill3:#9AB7C1;--fill4:#8D8F97}
*{box-sizing:border-box}html,body{margin:0;height:100%;background:var(--ink2);color:var(--ink)}
body{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:22px;line-height:1.4}
h1,h2,h3,.q,.num{font-family:Georgia,"Times New Roman",serif;font-weight:normal;margin:0}
.stage{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100vh}
.slide{display:none;position:relative;width:min(100vw,calc((100vh - 64px)*16/9));
 height:min(calc(100vh - 64px),calc(100vw*9/16));padding:5% 6% 9%;background:var(--bg);overflow:hidden}
.slide.on{display:flex;flex-direction:column}
.slide.title,.slide.part-divider{background:linear-gradient(135deg,var(--dark),var(--dark2));color:var(--bg)}
.topline{display:flex;justify-content:space-between;border-bottom:2px solid var(--line);color:var(--muted);
 padding-bottom:8px;margin-bottom:2.5%}
footer{position:absolute;left:6%;right:6%;bottom:3%;display:flex;justify-content:space-between;gap:24px;
 color:var(--muted);font-size:20px;line-height:1.3}
.title footer,.part-divider footer{color:var(--bg)}
footer a{color:var(--accent)}.title footer a,.part-divider footer a{color:var(--bg)}
.pageno{white-space:nowrap}
.chip{display:inline-block;align-self:flex-start;background:var(--line-dark);color:var(--ink);border-radius:999px;
 padding:6px 22px;margin-bottom:24px}
.title .row{display:flex;justify-content:space-between;align-items:flex-end;margin-top:auto;margin-bottom:auto}
.title h1{font-size:120px;line-height:1.05}.title .meta{text-align:right;font-size:24px}
.roadmap h2,.content h2{font-size:52px;margin-bottom:2%}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:4%;border-top:2px solid var(--line);padding-top:3%;
 margin-top:4%}.steps>div{position:relative}.steps>div::before{content:'';position:absolute;top:calc(-3% - 9px);
 left:0;width:16px;height:16px;border-radius:50%;background:var(--accent)}
.steps .num{font-size:44px;color:var(--accent)}.steps h3{font-size:30px;margin:8px 0}
.roadmap .note{margin-top:auto;margin-bottom:2%;color:var(--muted)}
.part-divider{justify-content:center}.part-divider .part{font-size:30px;border-bottom:2px solid var(--line-dark);
 align-self:flex-start;padding-bottom:6px}.part-divider h1{font-size:80px;margin:28px 0 16px}
.opening-question{justify-content:center}.opening-question .q{font-size:64px;line-height:1.2}
.opening-question .note{margin-top:28px;color:var(--muted)}
.context{font-size:26px;margin:0 0 2.5%;max-width:62em}
.concepts{display:flex;flex-direction:column;gap:16px}
.concepts .point{display:grid;grid-template-columns:16em 1fr;gap:24px;border:2px solid var(--line);
 border-radius:14px;padding:16px 24px}
.concepts .point h3{font-style:italic;font-size:28px}
.cols{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;align-items:start;position:relative;padding-top:40px}
.cols::after{content:'\\2192';position:absolute;top:0;right:0;font-size:32px;line-height:1;color:var(--accent)}
.cols .point{border-radius:14px;padding:20px 22px;color:var(--ink)}
.cols .point:nth-child(1){background:var(--fill1)}.cols .point:nth-child(2){background:var(--fill2)}
.cols .point:nth-child(3){background:var(--fill3)}.cols .point:nth-child(4){background:var(--fill4)}
.cols .point h3{font-size:28px;margin-bottom:10px}
blockquote{margin:10px 0 6px;font-family:Georgia,serif;font-style:italic}
.by,.plain{color:var(--muted)}.cols .by,.cols .plain{color:var(--ink)}
.where{color:var(--muted)}.title .where,.part-divider .where{color:var(--bg)}
nav{display:flex;gap:16px;height:64px;align-items:center}
nav button{font:inherit;font-size:20px;background:var(--bg);color:var(--ink);border:2px solid var(--line-dark);
 border-radius:10px;padding:6px 20px;cursor:pointer}
#index{position:fixed;inset:10% 25%;background:var(--bg);color:var(--ink);border:2px solid var(--line);
 border-radius:14px;padding:32px;overflow:auto;display:none}#index.open{display:block}
#index a{color:var(--accent)}
"""

JS = """
const slides=[...document.querySelectorAll('section.slide')];let i=0;
function show(n){i=Math.max(0,Math.min(slides.length-1,n));slides.forEach((s,k)=>s.classList.toggle('on',k===i));
 if(location.hash!=='#'+slides[i].id)history.replaceState(null,'','#'+slides[i].id);}
function fromHash(){const k=slides.findIndex(s=>'#'+s.id===location.hash);show(k<0?0:k);}
document.getElementById('next').onclick=()=>show(i+1);document.getElementById('back').onclick=()=>show(i-1);
document.getElementById('sections').onclick=()=>document.getElementById('index').classList.toggle('open');
document.querySelectorAll('#index a').forEach(a=>a.onclick=()=>document.getElementById('index').classList.remove('open'));
document.addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(i+1);if(e.key==='ArrowLeft')show(i-1);});
window.addEventListener('hashchange',fromHash);fromHash();
"""


def link(pair):
    return f'<a href="{E(pair[0])}">{E(pair[1])}</a>'


def footer(slide, n, total):
    srcs = slide.get("sources")
    mid = ("Sources: " + ", ".join(link(s) for s in srcs) + " · (summary) = our plain retelling of the sources"
           if srcs else "")
    return (f'<footer><span class="where">{E(slide["where"])}</span><span>{mid}</span>'
            f'<span class="pageno">{n} / {total}</span></footer>')


def point_html(pt):
    out = f'<div class="point"><h3>{E(pt["label"])}</h3><div>'
    if "text" in pt:
        out += f'<p>{E(pt["text"])}</p>'
    if "quote" in pt:
        out += f'<blockquote>"{E(pt["quote"])}"</blockquote><p class="by">{E(pt["by"])}</p>'
    if "plain" in pt:
        out += f'<p class="plain">{E(pt["plain"])}</p>'
    return out + "</div></div>"


def body(slide):
    s = slide["style"]
    if s == "title":
        meta = "<br>".join(E(m) for m in slide["meta"])
        return (f'<span class="chip">{E(slide["label"])}</span><div class="row"><h1>{E(slide["title"])}</h1>'
                f'<div class="meta">{meta}</div></div>')
    if s == "roadmap":
        steps = "".join(f'<div><div class="num">{n}</div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for n, t, d in PARTS)
        return f'<h2>{E(slide["title"])}</h2><div class="steps">{steps}</div><p class="note">{E(slide["note"])}</p>'
    if s == "part-divider":
        return f'<div class="part">{E(slide["part"])}</div><h1>{E(slide["title"])}</h1><p>{E(slide["line"])}</p>'
    if s == "opening-question":
        return f'<p class="q">"{E(slide["question"])}"</p><p class="note">{E(slide["note"])}</p>'
    wrap = "concepts" if s == "key-concept" else "cols"
    pts = "".join(point_html(p) for p in slide["points"])
    return (f'<div class="topline"><span>{E(slide["where"])}</span><span>2026-10-11 to 2026-11-10</span></div>'
            f'<h2>{E(slide["title"])}</h2><p class="context">{E(slide["context"])}</p><div class="{wrap}">{pts}</div>')


def section(slide, n, total):
    cls = f'slide {slide["style"]}' + (" content" if slide.get("content") else "")
    return f'<section id="{slide["id"]}" class="{cls}">{body(slide)}{footer(slide, n, total)}</section>'


def index_html():
    items = "".join(f'<li><a href="#{s["id"]}">{E(s.get("title") or s.get("question"))}</a> '
                    f'<span class="where">({E(s["where"])})</span></li>' for s in SLIDES)
    return f'<div id="index" role="dialog" aria-label="Sections"><h2>Sections</h2><ol>{items}</ol></div>'


def build():
    total = len(SLIDES)
    secs = "".join(section(s, k + 1, total) for k, s in enumerate(SLIDES))
    nav = ('<nav><button id="back">Back</button><button id="sections">Sections</button>'
           '<button id="next">Next</button></nav>')
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>KITT catch-up</title>'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style></head>'
            f'<body><div class="stage">{secs}{nav}</div>{index_html()}<script>{JS}</script></body></html>')
    out = HERE / "kitt-catch-up-slides.html"
    out.write_text(page)
    print(f"wrote {out} ({total} slides)")


if __name__ == "__main__":
    build()
