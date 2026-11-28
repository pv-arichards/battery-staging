import json, os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from model_plan import jl, PROBE
PRE, POST = jl(PROBE + "/PreToolUse.jsonl"), jl(PROBE + "/PostToolUse.jsonl")
R1 = "04ec40c1-84ae-4bd9-b600-233e469c2ac0"
READ = next(e for e in PRE if e["session_id"] == R1 and e["tool_name"] == "Read")
POSTSKILL = next(e for e in POST if e["session_id"] == R1 and e["tool_name"] == "Skill")

def run(script, ev, d, *a):
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, script), *a], input=json.dumps(ev), capture_output=True, text=True,
                       env=dict(os.environ, ROUTER_RECORD_DIR=d), timeout=30)
    return r.returncode, r.stdout.strip()

def tail(n): return n.split(":")[-1].split("/")[-1]

print("=== SECTION 8: name forms (U1 covers: bare, plugin-prefixed spike-plug:x, nonexistent, hidden, typed). Real skill names from this session's own skill list.\n")
cases = [
  ("required sdlc-assist:planning-and-task-breakdown; agent calls agent-protocols:planning-and-task-breakdown (a different plugin's skill, same tail)",
   "sdlc-assist:planning-and-task-breakdown", "agent-protocols:planning-and-task-breakdown", "DENY"),
  ("required jx-research; agent calls pv-arichards/battery-harness:jx-research (marketplace form WITH a slash, listed in this session)",
   "jx-research", "pv-arichards/battery-harness:jx-research", "ALLOW or DENY: same skill? U1 never loads this form"),
  ("required jx-research; agent calls JX-Research (S/skills.md:289: Claude Code ignores case when comparing skill names)",
   "jx-research", "JX-Research", "ALLOW: same skill"),
  ("required agentic-council:advocate-a11y-audit; agent calls its listed alias agentic-council:a11y-audit",
   "agentic-council:advocate-a11y-audit", "agentic-council:a11y-audit", "ALLOW: same skill"),
]
for desc, req, called, exp in cases:
    d = tempfile.mkdtemp(prefix="r2n-", dir=HERE)
    run("record.py", dict(POSTSKILL, tool_input={"skill": called}, tool_response={"success": True, "commandName": called}), d)
    rc, out = run("gate.py", READ, d, "--required", req)
    exact = "DENY" if '"deny"' in out else "ALLOW"
    tailm = "ALLOW" if tail(req) == tail(called) else "DENY"
    print("- %s\n    prototype (exact match) -> %s | tail-matching normaliser -> %s | right answer: %s" % (desc, exact, tailm, exp))
    shutil.rmtree(d)
print("\n  plan.md U1 names bare + spike-plug:spike-skill-p only (plan.md:78, task 0.2 builds one plugin 'spike-plug'); task 0.5 says 'one name table for bare, plugin and slash forms' (plan.md:100).")
print("  A name table keyed on the tail wrongly credits row 1; keyed on exact text wrongly refuses rows 2-4 (liveness only: refusal names the missing skill, agent can retry with the listed form).\n")

print("=== SECTION 9: 'skill cannot be found / is hidden -> dropped from the required list' (plan.md:144) as a way to switch a requirement off\n")
FS = os.path.join(HERE, "fs"); sk = os.path.join(FS, "skills", "jx-research", "SKILL.md")
def tell_required(names):
    """Model of the tell's rule in plan.md:144: a name whose SKILL.md is missing or carries disable-model-invocation is dropped (notice only)."""
    keep, notes = [], []
    for n in names:
        p = os.path.join(FS, "skills", n, "SKILL.md")
        if not os.path.exists(p): notes.append("%s: cannot be found" % n); continue
        if re.search(r"^disable-model-invocation:\s*true\s*$", open(p).read(), re.M): notes.append("%s: hidden" % n); continue
        keep.append(n)
    return keep, notes
open(sk, "w").write("---\nname: jx-research\ndescription: real\n---\nbody\n")
print("  before:", tell_required(["jx-research"]))
open(sk, "w").write("---\nname: jx-research\ndescription: real\ndisable-model-invocation: true\n---\nbody\n")   # one Edit by the agent (H9 option A: file is not locked)
print("  after one Edit adding the hidden flag:", tell_required(["jx-research"]), "-> required list EMPTY, lock lifted, notice goes only to the agent's context")
os.remove(sk)
print("  after deleting SKILL.md:", tell_required(["jx-research"]))
print("  plan coverage: U10 lists 'a required skill's own file' as a tamper target but gives it a PIVOT of 'go to him'; H9 option A (default-looking, first) leaves it unlocked; no test checks that a vanished requirement still shows to HIM (systemMessage path is F/earlier-work.md:9, not in U1-U12).\n")
