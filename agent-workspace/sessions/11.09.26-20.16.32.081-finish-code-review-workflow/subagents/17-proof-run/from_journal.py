# Rebuilds a meaning.js result from a Workflow run journal (first calls only; fails if any second call exists).
import json,sys
jdir,run_id,tokens,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
label={}; res={}
for line in open(jdir+"/journal.jsonl"):
    d=json.loads(line)
    if d.get("type")=="started": label[d["key"]]=d["label"]
    if d.get("type")=="result": res[d["key"]]=d
verdicts=[]
for k,lab in label.items():
    if not lab.startswith("judge:"): sys.exit("unexpected label "+lab)
    r=res[k]; v=r.get("result", r.get("value"))
    if isinstance(v,str): v=json.loads(v)
    key=lab[len("judge:"):]
    first={"verdict":v["verdict"],"reason":v["reason"]}
    if first["verdict"]=="not_sure": sys.exit("not_sure found: second call handling needed")
    verdicts.append({"key":key,"verdict":first["verdict"],"first":first,"second":None})
json.dump({"runId":run_id,"verdicts":verdicts,"notRun":[],"failed":[],"complete":True,"usage":{"agent_count":len(verdicts),"subagent_tokens":tokens}},open(out,"w"),indent=1)
print(len(verdicts),"verdicts saved")
