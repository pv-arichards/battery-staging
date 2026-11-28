"""Fallback for the retro skill's session-evidence.mjs, which refuses logs whose working folder changes mid-session
(its lines 177-182). Writes, per log, one line per record: <log>:<line> <kind> <text>. Kinds: USER (typed messages and
question-box answers), ERROR (tool results marked is_error), SUMMARY (compact summaries). Usage: normalize.py LOG OUT"""
import json, sys
log, out = sys.argv[1], sys.argv[2]
name = log.rsplit('/', 1)[-1][:8]
with open(out, 'w') as w:
    for n, l in enumerate(open(log), 1):
        try: d = json.loads(l)
        except ValueError: continue
        if d.get('isSidechain'): continue
        m = d.get('message') if isinstance(d.get('message'), dict) else {}
        c = m.get('content')
        if d.get('type') == 'user':
            if isinstance(c, str):
                t = c.strip()
                kind = 'SUMMARY' if d.get('isCompactSummary') or t.startswith('This session is being continued') else 'USER'
                if t and not t.startswith('<local-command') and not t.startswith('<command-'):
                    w.write(f"{name}:{n} {kind} {t[:1500].replace(chr(10),' ')}\n")
            elif isinstance(c, list):
                for p in c:
                    if not isinstance(p, dict): continue
                    if p.get('type') == 'text' and p.get('text','').strip() and not p['text'].startswith('<'):
                        w.write(f"{name}:{n} USER {p['text'][:1500].replace(chr(10),' ')}\n")
                    if p.get('type') == 'tool_result':
                        txt = p.get('content'); txt = txt if isinstance(txt, str) else json.dumps(txt)
                        if p.get('is_error'):
                            w.write(f"{name}:{n} ERROR {txt[:400].replace(chr(10),' ')}\n")
                        elif 'have been answered' in txt or 'The user answered' in txt:
                            w.write(f"{name}:{n} USER(answer) {txt[:1200].replace(chr(10),' ')}\n")
