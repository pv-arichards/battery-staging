# Replaces each finding's problem text in a saved loop result with the exact text from the run journal
# (matched by path, line and the first 30 characters), and fails if any finding has no single match.
import json,sys,html,unicodedata
res_path,journal=sys.argv[1],sys.argv[2]
r=json.load(open(res_path))
real=[]
for line in open(journal):
    d=json.loads(line)
    if d.get("type")=="result" and isinstance(d.get("result"),dict):
        real += d["result"].get("findings",[])
norm=lambda s: unicodedata.normalize("NFC",html.unescape(s))
bad=0
for part in ("findings","knocked"):
    for f in r[part]:
        m=[x for x in real if x["path"]==f["where"]["path"] and x["line"]==f["where"]["line"] and norm(x["problem"])[:30]==norm(f["problem"])[:30]]
        if len(m)!=1: bad+=1; print("NO SINGLE MATCH:",f["where"],f["problem"][:60]); continue
        f["problem"]=m[0]["problem"]
json.dump(r,open(res_path,"w"),ensure_ascii=False,indent=1)
print(res_path.split("/")[-1],"texts from journal; unmatched:",bad); sys.exit(1 if bad else 0)
