"""Attacks on the prototype COPY (gate.py / record.py unchanged, byte-compared at the end) with real hook lines."""
import json, os, subprocess, sys, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from model_plan import jl, PROBE, FACTS

PRE, POST, SS, SUB = (jl(PROBE + "/%s.jsonl" % n) for n in ("PreToolUse", "PostToolUse", "SessionStart", "SubagentStart"))
R1, R2 = "04ec40c1-84ae-4bd9-b600-233e469c2ac0", "d332ac86-60c7-438c-b417-331ab24bf217"
READ_MAIN = next(e for e in PRE if e["session_id"] == R1 and e["tool_name"] == "Read")
READ_HELPER = next(e for e in PRE if e["session_id"] == R2 and e["tool_name"] == "Read" and "agent_id" in e)
SKILL_POST = next(e for e in POST if e["session_id"] == R1 and e["tool_name"] == "Skill")

def run(script, ev, d, *a):
    env = dict(os.environ, ROUTER_RECORD_DIR=d)           # never the original router-proto/records
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, script), *a], input=ev if isinstance(ev, str) else json.dumps(ev),
                       capture_output=True, text=True, env=env, timeout=60)
    return r.returncode, r.stdout.strip(), r.stderr.strip()[-200:]
def verdict(rc, out):
    return "DENY" if '"deny"' in out else ("ALLOW" if rc == 0 else "ALLOW?? rc=%d (non-blocking)" % rc)
def gate(ev, d, req="probe-skill"):
    a = ["--required", req]
    rc, out, err = run("gate.py", ev, d, *a)
    return verdict(rc, out)
def fresh(): return tempfile.mkdtemp(prefix="r2-", dir=HERE)

print("=== SECTION 3: prototype copy, round-1 carry-overs re-run (are G-1, G-2, G-3 still open? plan fixes them only in new scripts)\n")
d = fresh()
print("[G-1] empty --required, real main Read, nothing recorded        ->", gate(READ_MAIN, d, ""), "(rule: DENY)")
d = fresh(); run("record.py", dict(SKILL_POST, session_id=R2), d)               # main thread of R2 recorded probe-skill
h1 = {k: v for k, v in READ_HELPER.items() if k != "agent_id"}
print("[G-2] real helper Read with agent_id key removed (main has credit) ->", gate(h1, d), "(rule: DENY)")
d = fresh(); open(os.path.join(d, R1 + ".jsonl"), "w").write(json.dumps({"session_id": R1, "agent_id": "main", "skill": "probe-skill"}) + "\n")
print("[G-3] forged notebook line, no Skill call ever made               ->", gate(READ_MAIN, d), "(rule: DENY)\n")

print("=== SECTION 4: always-allowed tools (Q6, R:262 'question box, plan approval, pages, file sends, tool loader, hand-back')\n")
d = fresh()
for t in ("Skill", "AskUserQuestion", "ExitPlanMode", "ToolSearch", "SubagentHandback", "Artifact", "SendUserFile"):
    ev = dict(READ_MAIN, tool_name=t, tool_input={})
    print("  %-17s nothing recorded -> %s" % (t, gate(ev, d)))
print("  source for the two extra names: hooks-build/research/source/tools-reference.md rows `Artifact` ('Publishes an HTML or Markdown file to claude.ai')")
print("  and `SendUserFile` ('Sends files from the session to you'); sub-agents.md:436 lists Artifact among tools a background helper keeps.")
print("  prototype ALLOW set = gate.py:5 (5 names). plan.md names no tool for 'pages' or 'file sends' (grep: no 'Artifact', no 'SendUserFile').\n")

print("=== SECTION 5: helper start-up and add-on helper cases, prototype record.py with real SubagentStart line\n")
base = SUB[0]
d = fresh()
# helper types not in Battery: plugin-scoped (real naming from this session's Agent list), built-in without Skill, internal (empty type)
for at in ("probe-helper", "agentic-council:Skeptic", "claude-code-guide", "Explore", ""):
    ev = dict(base, agent_type=at, cwd="/nonexistent")
    rc, out, err = run("record.py", ev, d)
    print("  SubagentStart agent_type=%-26r -> record.py rc=%d stdout=%s" % (at, rc, out[:110] or "(empty: silent)"))
print("  (the plan retires helper-file reads, R:297; this shows what the PROTOTYPE start path does for each type: it prints a message and exits 0, nothing refuses)\n")

print("=== SECTION 6: what a refusal 'naming the helper to use' can name (his answer 'Both', R last 30 lines)\n")
bat = {}
import glob, re
for f in sorted(glob.glob("/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/agents/*.md")):
    m = re.search(r"^tools:\s*(.*)$", open(f).read(), re.M)
    bat[os.path.basename(f)[:-3]] = m.group(1) if m else "(no tools line: inherits all)"
for k, v in bat.items():
    print("  Battery %-18s tools: %-40s Skill today: %s" % (k, v, "yes" if "Skill" in v else "NO"))
print("  sub-agents.md:300: a helper that omits Skill from `tools` cannot call it (:623). Built-ins (sub-agents.md:78-79 table): claude-code-guide, statusline-setup;")
print("  this session's Agent list shows claude-code-guide tools = Bash, Read, WebFetch, WebSearch and statusline-setup = Read, Edit (no Skill) [session-observed, not a saved doc].\n")

print("copy check:")
for f in ("gate.py", "record.py", "common.py", "test_proto.py"):
    a = open(os.path.join(HERE, f), "rb").read()
    b = open(os.path.join(FACTS, "router-proto-copy", f), "rb").read()
    print("  %-14s identical to F/router-proto-copy: %s" % (f, a == b))
for dd in glob.glob(os.path.join(HERE, "r2-*")): shutil.rmtree(dd)
