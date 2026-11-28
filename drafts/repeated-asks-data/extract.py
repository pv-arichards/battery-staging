import json, sys, os, glob, re
out = sys.argv[1]
files = sorted(glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl')))
rows = []
for f in files:
    proj = os.path.basename(os.path.dirname(f))
    sess = os.path.basename(f)[:-6]
    with open(f, errors='replace') as fh:
        for line in fh:
            try: d = json.loads(line)
            except Exception: continue
            if d.get('type') != 'user' or d.get('isMeta') or d.get('isSidechain'): continue
            m = d.get('message', {})
            c = m.get('content')
            if isinstance(c, list):
                txt = ' '.join(x.get('text','') for x in c if isinstance(x, dict) and x.get('type')=='text')
            elif isinstance(c, str): txt = c
            else: continue
            txt = txt.strip()
            if not txt: continue
            # drop harness-injected wrappers
            if txt.startswith('<') and re.match(r'^<(command-|local-command|system-reminder|task-notification|bash-|user-memory|agent-message)', txt): continue
            if 'tool_result' in str(c)[:200] and not isinstance(c, str): pass
            rows.append({'project': proj, 'session': sess, 'at': d.get('timestamp',''), 'text': txt})
with open(out, 'w') as o:
    for r in rows: o.write(json.dumps(r) + '\n')
print(len(files), 'files', len(rows), 'messages', sum(len(r['text']) for r in rows), 'chars')
from collections import Counter
for p, n in Counter(r['project'] for r in rows).most_common(): print(n, p)
