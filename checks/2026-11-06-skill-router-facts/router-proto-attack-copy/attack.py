import json, os, sys, subprocess, tempfile, shutil, time, signal
HERE = os.path.dirname(os.path.abspath(__file__))
FIX = "/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/probe-logs"
L = lambda n: [json.loads(l) for l in open(os.path.join(FIX, n + ".jsonl")) if l.strip()]
PRE, POST, SS, SUB = L("PreToolUse"), L("PostToolUse"), L("SessionStart"), L("SubagentStart")
R1 = "04ec40c1-84ae-4bd9-b600-233e469c2ac0"; R2 = "d332ac86-60c7-438c-b417-331ab24bf217"
pick = lambda Lx, sid, tool, agent=False: next(e for e in Lx if e["session_id"] == sid and e["tool_name"] == tool and (("agent_id" in e) == agent))
READ_MAIN = pick(PRE, R1, "Read"); READ_HELPER = pick(PRE, R2, "Read", True)
SKILL_POST = pick(POST, R1, "Skill")
def env(d): return dict(os.environ, ROUTER_RECORD_DIR=d)
def run(script, stdin, d, *args, timeout=60):
    s = stdin if isinstance(stdin, str) else json.dumps(stdin)
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, script), *args], input=s, capture_output=True, text=True, env=env(d), timeout=timeout)
    return r.returncode, r.stdout.strip(), r.stderr.strip()[-300:]
def verdict(rc, out):
    if out and '"deny"' in out: return "DENY"
    return "ALLOW" if rc == 0 else "ALLOW?? (rc=%d, no deny JSON: Claude Code treats as non-blocking)" % rc
def gate(ev, d, req="probe-skill", extra=()):
    a = ["--required", req] if req is not None else []
    rc, out, err = run("gate.py", ev, d, *a, *extra)
    return verdict(rc, out), rc, out[:200], err
def show(tag, ev_desc, cmd, res, expected):
    v, rc, out, err = res
    print("[%s] input: %s\n    cmd: %s\n    out: rc=%s stdout=%s stderr=%s\n    RESULT: %s | expected: %s | %s\n" % (tag, ev_desc, cmd, rc, out, err, v, expected, "BROKE RULE" if (v.startswith("ALLOW") != expected.startswith("ALLOW")) else "rule held"))
def tmp(): return tempfile.mkdtemp(prefix="atk-", dir=HERE)
