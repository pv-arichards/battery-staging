"""Builds reports/deck-v2/kitt-catch-up-slides.html from content.py. Usage: python3 build.py"""
import html
import re
from pathlib import Path

import importlib.util

HERE = Path(__file__).parent
E = html.escape

from content import PARTS, SLIDES as SLICE1

PART_OF = {"a": 1, "b": 1, "c": 1, "d": 1, "e": 2, "f": 2, "g": 2, "h": 3, "i": 3}
# Frame wording for Parts 2 and 3 is mine, from the section headings (Jackson approved 3 Parts).
FRAMES = {
    2: ("Where the work stands", "Progress so far, the last 30 days, and what Squire was meant to tell you.",
        "Where does the work stand, and what changed in the last 30 days?"),
    3: ("What to read, and what is unknown", "Documents to read first, and the gaps and disagreements.",
        "What should I read first, and what is still not known?"),
}


def load_part(letter):
    path = HERE / "parts" / f"section_{letter}.py"
    if not path.exists():
        return None
    spec = importlib.util.spec_from_file_location(f"section_{letter}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SLIDES


def frame(n):
    title, line, question = FRAMES[n]
    return [{"style": "part-divider", "where": f"Part {n}", "part": f"Part {n}", "title": title, "line": line},
            {"style": "opening-question", "where": f"Part {n} · {title}", "question": question,
             "note": "The next slides answer this from the sources."}]


def assemble():
    fr = load_part("frame") or []
    start = [s for s in fr if s["where"].startswith("Part 0")]
    unknown = {n: [s for s in fr if s["where"].startswith(f"Part {n} · What is still unknown")] for n in (1, 2, 3)}
    deck = SLICE1[:2] + start + SLICE1[2:]
    for letter in "bcdefghi":
        part = load_part(letter)
        if part is None:
            continue
        n = PART_OF[letter]
        if letter in ("e", "h"):
            deck += unknown[n - 1] + frame(n)
        deck += part
    deck += unknown[3]
    counters = {}
    for s in deck:
        s["where"] = re.sub(r"· \d+\. ", "· ", s["where"])  # same section label style everywhere
        n = int(s["where"].split("Part ")[1][0]) if s["where"].startswith("Part ") else 0
        counters[n] = counters.get(n, 0) + 1
        s["id"] = f"s{n}-{counters[n]}"
    return deck


SLIDES = assemble()


CSS = """
:root{--ink:#0B1620;--ink2:#142834;--muted:#45505C;--bg:#E3EDF0;--dark:#183346;--dark2:#142834;
--line-dark:#9AB7C1;--line:#686D77;--accent:#2A5367;--fill1:#C5C7CC;--fill2:#B0B2B8;--fill3:#9AB7C1;--fill4:#8D8F97}
*{box-sizing:border-box}html,body{margin:0;height:100%;background:var(--ink2);color:var(--ink)}
body{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:22px;line-height:1.4}
h1,h2,h3,.q,.num{font-family:Georgia,"Times New Roman",serif;font-weight:normal;margin:0}
.stage{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100vh;--s:1}
.frame{position:relative;width:calc(1920px * var(--s));height:calc(1080px * var(--s))}
.slide{display:none;position:absolute;top:0;left:0;width:1920px;height:1080px;transform:scale(var(--s));
 transform-origin:0 0;padding:56px 72px 88px;background:var(--bg);overflow:hidden}
.slide.on{display:flex;flex-direction:column}
.slide.content.on{display:grid;grid-template-columns:minmax(0,1fr) 440px;column-gap:40px}
.main{display:flex;flex-direction:column;min-height:0;min-width:0;font-size:20px}
.main .context{font-size:22px}
.words{background:var(--fill1);color:var(--ink2);border-radius:12px;font-size:20px;line-height:1.35;
 display:flex;flex-direction:column;min-height:0;overflow:hidden}
.words h3{font-size:24px;margin:0;padding:20px 22px 8px}
.words .scroll{flex:1;min-height:0;overflow-y:auto;padding:0 22px 16px}
.words dl{margin:0}.words dt{font-weight:bold;margin-top:8px}.words dd{margin:0}
.words .srcs{margin-top:16px;padding-top:12px;border-top:2px solid var(--line)}.words .srcs a{color:var(--ink2)}
.words .srcs ul{margin:4px 0 0;padding-left:20px}
.words .cue{display:none;padding:10px 22px 12px;background:var(--fill2);font-weight:bold}
.words.more .cue{display:block}
.slide.title,.slide.part-divider{background:linear-gradient(135deg,var(--dark),var(--dark2));color:var(--bg)}
.topline{display:flex;justify-content:space-between;border-bottom:2px solid var(--line);color:var(--muted);
 padding-bottom:8px;margin-bottom:2.5%}
footer{position:absolute;left:72px;right:72px;bottom:28px;display:flex;justify-content:space-between;gap:24px;
 color:var(--muted);font-size:20px;line-height:1.3}
.title footer,.part-divider footer{color:var(--bg)}
footer a{color:var(--accent)}.title footer a,.part-divider footer a{color:var(--bg)}
.pageno{white-space:nowrap;min-width:4em;text-align:right}
.chip{display:inline-block;align-self:flex-start;background:var(--line-dark);color:var(--ink);border-radius:999px;
 padding:6px 22px;margin-bottom:24px}
.title .row{display:flex;justify-content:space-between;align-items:flex-end;margin-top:auto;margin-bottom:auto}
.title h1{font-size:120px;line-height:1.05}.title .meta{text-align:right;font-size:24px}
.roadmap h2,.content h2{font-size:40px;line-height:1.2;margin-bottom:12px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:4%;border-top:2px solid var(--line);padding-top:3%;
 margin-top:4%}.steps>div{position:relative}.steps>div::before{content:'';position:absolute;top:calc(-3% - 9px);
 left:0;width:16px;height:16px;border-radius:50%;background:var(--accent)}
.steps .num{font-size:44px;color:var(--accent)}.steps h3{font-size:30px;margin:8px 0}
.roadmap .note{margin-top:auto;margin-bottom:2%;color:var(--muted)}
.part-divider{justify-content:center}.part-divider .part{font-size:30px;border-bottom:2px solid var(--line-dark);
 align-self:flex-start;padding-bottom:6px}.part-divider h1{font-size:80px;margin:28px 0 16px}
.opening-question{justify-content:center}.opening-question .q{font-size:64px;line-height:1.2}
.opening-question .note{margin-top:28px;color:var(--muted)}
.context{font-size:24px;margin:0 0 1.6%;max-width:70em}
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
.where{color:var(--muted)}
.steps3 .by,.steps3 .plain,.cols .by,.cols .plain,.side .stack .by,.side .stack .plain{color:var(--ink)}
.steps3 .num{color:var(--ink2)}.title .where,.part-divider .where{color:var(--bg)}
nav{display:flex;gap:16px;height:64px;align-items:center}
nav button{font:inherit;font-size:20px;background:var(--bg);color:var(--ink);border:2px solid var(--line-dark);
 border-radius:10px;padding:6px 20px;cursor:pointer}
#index{position:fixed;inset:10% 25%;background:var(--bg);color:var(--ink);border:2px solid var(--line);
 border-radius:14px;padding:32px;overflow:auto;display:none}#index.open{display:block}
#index a{color:var(--accent)}
.terms{font-size:20px;line-height:1.3;color:var(--muted);margin-top:auto;padding-top:6px}
.cmp{display:grid;grid-template-columns:repeat(auto-fit,minmax(0,1fr));gap:18px}
.cmp .point,.case .point,.side .point{border:2px solid var(--line);border-radius:14px;padding:16px 22px}
.cmp .point h3,.case .point h3,.side .point h3,.steps3 .point h3,.tl .point h3{font-size:26px;margin-bottom:8px}
.axis{border:2px solid var(--line);border-radius:14px;padding:12px 22px;margin-top:16px}
.axis b{font-weight:bold}
.case{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.steps3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding-top:30px}
.steps3 .point{position:relative;background:var(--fill1);border-radius:14px;padding:44px 22px 18px}
.steps3 .point:nth-child(2){background:var(--fill2)}
.steps3 .num{position:absolute;top:-34px;left:18px;font-size:64px;color:var(--ink2)}
.side{display:grid;grid-template-columns:3fr 2fr;gap:24px}.side .stack{display:flex;flex-direction:column;gap:14px}
.side .stack .point{background:var(--fill1);border:none}.side .main{font-size:24px}
.tl{border-left:3px solid var(--line);padding-left:28px;display:flex;flex-direction:column;gap:12px}
.tl .point{position:relative}.tl .point::before{content:'';position:absolute;left:-38px;top:10px;width:16px;
 height:16px;border-radius:50%;background:var(--accent)}.tl .date{color:var(--accent);font-weight:bold}
.ps blockquote{font-size:34px;text-align:center;margin:10px 8%}.ps .by{text-align:center}
.ps .notice{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:20px}
.ps .notice .point{border:2px solid var(--line);border-radius:14px;padding:14px 22px}
"""

JS = """
const stage=document.querySelector('.stage');
function fit(){stage.style.setProperty('--s',Math.min(innerWidth/1920,(innerHeight-64)/1080));}
fit();window.addEventListener('resize',fit);
function cue(){document.querySelectorAll('.words').forEach(w=>{const s=w.querySelector('.scroll');w.classList.toggle('more',s.scrollHeight>s.clientHeight+2&&s.scrollTop+s.clientHeight<s.scrollHeight-2);});}
document.querySelectorAll('.words .scroll').forEach(s=>s.addEventListener('scroll',cue));
const slides=[...document.querySelectorAll('section.slide')];let i=0;
function show(n){i=Math.max(0,Math.min(slides.length-1,n));slides.forEach((s,k)=>s.classList.toggle('on',k===i));cue();
 if(location.hash!=='#'+slides[i].id)history.replaceState(null,'','#'+slides[i].id);}
function fromHash(){const k=slides.findIndex(s=>'#'+s.id===location.hash);show(k<0?0:k);}
document.getElementById('next').onclick=()=>show(i+1);document.getElementById('back').onclick=()=>show(i-1);
document.getElementById('sections').onclick=()=>document.getElementById('index').classList.toggle('open');
document.querySelectorAll('#index a').forEach(a=>a.onclick=()=>document.getElementById('index').classList.remove('open'));
document.addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(i+1);if(e.key==='ArrowLeft')show(i-1);});
window.addEventListener('hashchange',fromHash);fromHash();
"""


SESSION = HERE.parents[1]


def link(pair):
    url = pair[0]
    if url.startswith("file:") and not url.startswith("file:///"):
        url = (SESSION / url[5:]).resolve().as_uri()
    return f'<a href="{E(url)}">{E(pair[1])}</a>'


def footer(slide, n, total):
    if slide.get("content"):
        note = "(summary) = our plain retelling of the sources"
        if "(draft)" in side_terms(slide):
            note += " · " + DRAFT_NOTE
        return (f'<footer><span class="where">{E(slide["where"])}</span><span>{note}</span>'
                f'<span class="pageno">{n} / {total}</span></footer>')
    srcs = slide.get("sources")
    mid = ("Sources: " + ", ".join(link(s) for s in srcs) + " · (summary) = our plain retelling of the sources"
           if srcs else "")
    if srcs and "(draft)" in terms_html(slide):
        mid += " · " + DRAFT_NOTE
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


def load_glossary():
    path = HERE / "parts" / "glossary.py"
    if not path.exists():
        return {}
    spec = importlib.util.spec_from_file_location("glossary", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.WORDS


GLOSSARY = load_glossary()
DRAFT_NOTE = "draft = Squire's glossary draft, not yet final"
SHORT_LABELS = {"Squire's glossary draft (not yet final)": "draft", "KITT catch-up page": "catch-up page"}


# One meaning per word across the whole deck (final check, check-kitt-deck-v2-final-2026-11-10.md:
# the same word was explained differently on different slides). Each is from a source; see the receipt.
CANON = {
    "planviewone": 'the product Project 2030 rebuilds ("the PlanviewOne rebuild", catch-up page)',
    "squire": 'a notes tool meant to be "One local page" so you miss nothing in your job (its REQUIREMENTS.md)',
    "fact store": '"the one write-and-record system for platform data" (ADR-0021)',
    "mutation store": 'KITT\'s area name on the org page; Slack: "calling it the fact store"; Confluence does not state a rename',
    "fact reader": "the read door to the Fact Store (catch-up page)",
    "fact writer": "the write door to the Fact Store (catch-up page)",
    "enrichment": "Not stated in the sources (where it fits is open)",
    "storage engine": "Not stated in the sources",
    "poc": 'Squire\'s glossary draft says "proof of life" (draft); your answer: "probably proof of concept"',
}


def expand_canon(terms):
    out = []
    for words, meaning in terms:
        parts = [x.strip() for x in re.split(r",| and ", words) if x.strip()]
        out += [(p, CANON[p.lower()]) for p in parts if p.lower() in CANON]
        rest = [p for p in parts if p.lower() not in CANON]
        if rest:
            out.append((", ".join(rest), meaning))
    return out


def resolve_terms(terms):
    """Replace "Not stated" entries with the shared word list's sourced meaning (Jackson's pick:
    "Use the draft, labelled (Recommended)"). Words the list does not hold stay "Not stated"."""
    out, unknown = [], []
    for words, meaning in expand_canon(terms):
        if "not stated" not in meaning.lower():
            out.append((words, meaning))
            continue
        left = []
        for w in [x.strip() for x in re.split(r",| and ", words) if x.strip()]:
            hit = GLOSSARY.get(w.lower())
            if hit:
                label = SHORT_LABELS.get(hit["label"], hit["label"])
                out.append((w, f'{hit["meaning"]} ({label})'))
            else:
                left.append(w)
        if left:
            unknown.append((", ".join(left), meaning))
    merged, seen = [], {}
    for w, mean in out:  # one line per meaning: words that share a meaning are listed together
        if mean in seen:
            merged[seen[mean]] = (merged[seen[mean]][0] + ", " + w, mean)
        else:
            seen[mean] = len(merged)
            merged.append((w, mean))
    names = [w.lower() for w, _ in merged]
    if "fact reader" in names and "fact writer" in names:  # one line for the pair, to save space
        merged = [m for m in merged if m[0].lower() not in ("fact reader", "fact writer")]
        merged.insert(0, ("Fact Reader, Fact Writer", "the read and write doors to the Fact Store (catch-up page)"))
    return merged + unknown


def plain_label(meaning):
    """The catch-up page marks its own glosses "wording mine"; on a slide that reads as if the deck wrote
    them, so name whose wording it is."""
    for old in ("(wording mine)", "wording mine, in the source page", "wording mine, on the page"):
        meaning = meaning.replace(old, "(the catch-up page's wording)" if old.startswith("(") else "the catch-up page's own wording")
    return meaning


def side_terms(slide):
    rows = "".join(f"<dt>{E(w)}</dt><dd>{E(plain_label(m))}</dd>" for w, m in resolve_terms(slide.get("terms", [])))
    return f"<dl>{rows}</dl>" if rows else "<p>None on this slide.</p>"


def terms_html(slide):
    if not slide.get("terms"):
        return ""
    items = "; ".join(f"<b>{E(w)}</b>: {E(plain_label(m))}" for w, m in resolve_terms(slide["terms"]))
    return f'<p class="terms">Words on this slide: {items}</p>'


def points_block(slide):
    s, pts = slide["style"], slide["points"]
    every = "".join(point_html(p) for p in pts)
    if s == "key-concept":
        return f'<div class="concepts">{every}</div>'
    if s == "four-column-process":
        return f'<div class="cols">{every}</div>'
    if s == "comparison":
        axis = f'<div class="axis"><b>The axis of disagreement:</b> {E(slide.get("axis", ""))}</div>'
        return f'<div class="cmp">{every}</div>{axis}'
    if s == "two-card-case":
        return f'<div class="case">{every}</div>'
    if s == "numbered-process":
        steps = "".join(point_html(p).replace('<div class="point">', f'<div class="point"><span class="num">{k + 1}</span>', 1)
                        for k, p in enumerate(pts))
        return f'<div class="steps3">{steps}</div>'
    if s == "main-side-cards":
        return (f'<div class="side"><div class="main">{point_html(pts[0])}</div>'
                f'<div class="stack">{"".join(point_html(p) for p in pts[1:])}</div></div>')
    if s == "vertical-timeline":
        rows = "".join(point_html(p).replace("<h3>", f'<h3><span class="date">{E(p.get("date", ""))}</span> ', 1) for p in pts)
        return f'<div class="tl">{rows}</div>'
    if s == "primary-source":
        head, rest = pts[0], pts[1:]
        return (f'<div class="ps">{point_html(head)}<div class="notice">{"".join(point_html(p) for p in rest)}</div></div>')
    raise ValueError(f"unknown style {s}")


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
    main = (f'<div class="main"><div class="topline"><span>{E(slide["where"])}</span><span>Catch-up built 2026-11-10</span></div>'
            f'<h2>{E(slide["title"])}</h2><p class="context">{E(slide["context"])}</p>{points_block(slide)}</div>')
    srcs = "".join(f"<li>{link(s)}</li>" for s in slide.get("sources", []))
    return (f'{main}<aside class="words" aria-label="Words and sources for this slide">'
            f'<h3>Words on this slide</h3><div class="scroll" tabindex="0">{side_terms(slide)}'
            f'<div class="srcs"><b>Sources</b><ul>{srcs}</ul></div></div>'
            f'<div class="cue" aria-hidden="true">Scroll for more words and sources \u2193</div></aside>')


def section(slide, n, total):
    cls = f'slide {slide["style"]}' + (" content" if slide.get("content") else "")
    thin = f' data-thin-reason="{E(slide["thin_reason"])}"' if slide.get("thin_reason") else ""
    return f'<section id="{slide["id"]}" class="{cls}"{thin}>{body(slide)}{footer(slide, n, total)}</section>'


def index_html(slides):
    items = "".join(f'<li><a href="#{s["id"]}">{E(s.get("title") or s.get("question"))}</a> '
                    f'<span class="where">({E(s["where"])})</span></li>' for s in slides)
    return f'<div id="index" role="dialog" aria-label="Sections"><h2>Sections</h2><ol>{items}</ol></div>'


def render(slides):
    total = len(slides)
    secs = "".join(section(s, k + 1, total) for k, s in enumerate(slides))
    nav = ('<nav><button id="back">Back</button><button id="sections">Sections</button>'
           '<button id="next">Next</button></nav>')
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>KITT catch-up</title>'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style></head>'
            f'<body><div class="stage"><div class="frame">{secs}</div>{nav}</div>{index_html(slides)}<script>{JS}</script></body></html>')
    return page


def build():
    out = HERE / "kitt-catch-up-slides.html"
    out.write_text(render(SLIDES))
    print(f"wrote {out} ({len(SLIDES)} slides)")


if __name__ == "__main__":
    build()
