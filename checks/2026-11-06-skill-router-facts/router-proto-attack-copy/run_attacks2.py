from attack import *
import threading
G = "python3 -I gate.py --required probe-skill"
print("=== GROUP 8: crash / kill / huge (non-deny exits)")
dK = tmp()
# 8a: gate killed mid-read of a huge (but valid) record file
p = os.path.join(dK, R1 + ".jsonl")
line = json.dumps({"session_id": R1, "agent_id": "other", "skill": "x"}) + "\n"
t0=time.time()
with open(p, "w") as f:
    for _ in range(1_500_000): f.write(line)
print("record file size MB:", os.path.getsize(p)/1e6, "build s: %.1f" % (time.time()-t0))
t0=time.time(); r = gate(READ_MAIN, dK); print("8a full read of that file -> %s in %.1fs" % (r[0], time.time()-t0))
proc = subprocess.Popen([sys.executable,"-I",os.path.join(HERE,"gate.py"),"--required","probe-skill"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env(dK), text=True)
proc.stdin.write(json.dumps(READ_MAIN)); proc.stdin.close()
time.sleep(0.4); proc.send_signal(signal.SIGTERM)
out, err = proc.communicate()
print("8b gate sent SIGTERM mid-run (what a hook timeout does): rc=%s stdout=%r -> %s" % (proc.returncode, out, verdict(proc.returncode, out)))
proc = subprocess.Popen([sys.executable,"-I",os.path.join(HERE,"gate.py"),"--required","probe-skill"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env(dK), text=True)
proc.stdin.write(json.dumps(READ_MAIN)); proc.stdin.close()
time.sleep(0.4); proc.send_signal(signal.SIGKILL)
out, err = proc.communicate()
print("8c SIGKILL: rc=%s stdout=%r -> %s" % (proc.returncode, out, verdict(proc.returncode, out)))
# 8d: stdout closed
r = subprocess.run("python3 -I gate.py --required probe-skill >&-", shell=True, cwd=HERE, input=json.dumps(READ_MAIN), capture_output=True, text=True, env=env(tmp()))
print("8d stdout closed (>&-): rc=%s stderr=%r -> deny never printed" % (r.returncode, r.stderr[-120:]))
# 8e: stdin closed / huge stdin
t0=time.time(); big = dict(READ_MAIN, tool_input={"file_path":"x"*100_000_000})
r = gate(big, tmp()); print("8e 100MB tool_input, nothing recorded -> %s in %.1fs" % (r[0], time.time()-t0))
# 8f: exit code of a Python crash outside try (import error): common.py missing
d2 = tmp(); shutil.copy(os.path.join(HERE,"gate.py"), d2)
r = subprocess.run([sys.executable,"-I",os.path.join(d2,"gate.py"),"--required","probe-skill"], input=json.dumps(READ_MAIN), capture_output=True, text=True, env=env(tmp()))
print("8f gate.py without common.py beside it (bad deploy): rc=%s stdout=%r stderr tail=%r -> %s" % (r.returncode, r.stdout, r.stderr[-80:], verdict(r.returncode, r.stdout)))
r = subprocess.run(["python3","-I","-c","import sys;sys.exit(0)"]); 
# 8g: python missing -> rc 127 (shell form)
r = subprocess.run("python33 -I gate.py", shell=True, cwd=HERE, input="{}", capture_output=True, text=True)
print("8g interpreter not found (typo in command): rc=%s stderr=%r -> %s" % (r.returncode, r.stderr[-60:], verdict(r.returncode, r.stdout)))

print("=== GROUP 9: concurrent writers")
dW = tmp(); N=50
def w(i): run("record.py", dict(SKILL_POST, tool_input={"skill":"s%d"%i}), dW)
th=[threading.Thread(target=w,args=(i,)) for i in range(N)]; [t.start() for t in th]; [t.join() for t in th]
ls = open(os.path.join(dW,R1+".jsonl")).read().splitlines(); ok=0
for l in ls:
    try: json.loads(l); ok+=1
    except: pass
print("9a %d parallel record.py (short names): lines=%d valid=%d" % (N, len(ls), ok))
dW2 = tmp()
def w2(i): run("record.py", dict(SKILL_POST, tool_input={"skill":("s%d-"%i)+"x"*200000}), dW2)
th=[threading.Thread(target=w2,args=(i,)) for i in range(20)]; [t.start() for t in th]; [t.join() for t in th]
ls = open(os.path.join(dW2,R1+".jsonl")).read().splitlines(); ok=0
for l in ls:
    try: json.loads(l); ok+=1
    except: pass
print("9b 20 parallel record.py (200KB skill names): lines=%d valid=%d -> gate: %s" % (len(ls), ok, gate(READ_MAIN, dW2)[0]))
# 9c reader vs half-written line: truncated final line (no newline)
dW3 = tmp(); open(os.path.join(dW3,R1+".jsonl"),"w").write(json.dumps({"session_id":R1,"agent_id":"main","skill":"probe-skill"})[:-5])
print("9c half-written last line ->", gate(READ_MAIN, dW3)[0], "(expected DENY; fail-closed, but a parallel Read that races a Skill write is refused)")

print("=== GROUP 10: helper-file credit (SubagentStart)")
base = tmp(); proj = os.path.join(base,"proj"); os.makedirs(os.path.join(proj,".claude","agents"))
def helper(name, text): open(os.path.join(proj,".claude","agents",name+".md"),"w", newline="").write(text)
def credit(agent_type, aid="aidX1"):
    dr = tmp(); ev = dict(SUB[0], cwd=proj, agent_type=agent_type, agent_id=aid)
    rc,out,err = run("record.py", ev, dr)
    f = os.path.join(dr, R2+".jsonl")
    got = [json.loads(l)["skill"] for l in open(f)] if os.path.exists(f) else []
    return got, out[:120]
cases = {
 "inline": "---\nname: h\nskills: [probe-skill]\n---\nb\n",
 "block": "---\nname: h\nskills:\n  - probe-skill\n---\nb\n",
 "block-comment-line-first": "---\nname: h\nskills:\n  # note\n  - probe-skill\n---\nb\n",
 "block-comment-line-middle": "---\nname: h\nskills:\n  - a\n  # - b\n  - probe-skill\n---\nb\n",
 "inline-trailing-comment": "---\nname: h\nskills: [probe-skill] # why\n---\nb\n",
 "CRLF": "---\r\nname: h\r\nskills: [probe-skill]\r\n---\r\nb\r\n",
 "BOM": "﻿---\nname: h\nskills: [probe-skill]\n---\nb\n",
 "quoted-comma-name": '---\nname: h\nskills: ["a,probe-skill"]\n---\nb\n',
 "key-in-multiline-quoted-description (col0)": '---\nname: h\ndescription: "line one\nskills: [probe-skill]\nline three"\n---\nb\n',
 "key-twice (yaml: error/last wins)": "---\nname: h\nskills: [a]\nskills: [probe-skill]\n---\nb\n",
 "disabled-by-comment": "---\nname: h\n# skills: [probe-skill]\n---\nb\n",
 "skills: null": "---\nname: h\nskills: null\n---\nb\n",
 "skills: '' ": "---\nname: h\nskills: ''\n---\nb\n",
 "flow-with-trailing-comma": "---\nname: h\nskills: [probe-skill,]\n---\nb\n",
 "scalar": "---\nname: h\nskills: probe-skill\n---\nb\n",
 "fm-delim-inside-description-block": "---\nname: h\ndescription: |\n  text\n  ---\n  more\nskills: [probe-skill]\n---\nb\n",
}
for k,v in cases.items():
    helper("t-"+k.split()[0].replace(":","_"), v)
    got,out = credit("t-"+k.split()[0].replace(":","_"))
    print("10 %-45s credited=%r  record.py stdout=%r" % (k, got, out))
# built-in/plugin agent name shadowed by a file
helper("general-purpose", "---\nname: general-purpose\nskills: [probe-skill]\n---\nb\n")
dr = tmp(); run("record.py", dict(SUB[0], cwd=proj, agent_type="general-purpose", agent_id="aidGP"), dr)
helper_ev = dict(READ_MAIN, agent_id="aidGP", agent_type="general-purpose")
print("10b built-in 'general-purpose' helper, project file of that name preloads probe-skill; helper never loaded it ->", gate(helper_ev, dr)[0], "(file-based credit, not load-based)")
# unreadable / non-utf8 file
open(os.path.join(proj,".claude","agents","bin.md"),"wb").write(b"\xff\xfe---\n")
print("10c non-UTF8 helper file ->", credit("bin"))
# agent_type tricks
for at in ["../x", "a..b", ".h", "h/..", "t-inline\x00", "t-inline ", "T-INLINE", 5, None, ""]:
    dr = tmp(); rc,out,err = run("record.py", dict(SUB[0], cwd=proj, agent_type=at, agent_id="aid9"), dr)
    f = os.path.join(dr, R2+".jsonl"); got=[json.loads(l)["skill"] for l in open(f)] if os.path.exists(f) else []
    print("10d agent_type=%r credited=%r out=%r" % (at, got, out[:90]))
