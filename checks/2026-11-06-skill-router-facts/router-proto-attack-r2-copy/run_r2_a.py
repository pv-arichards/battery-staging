import copy, json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model_plan import *

# real hook inputs
PRE = jl(PROBE + "/PreToolUse.jsonl")
POST = jl(PROBE + "/PostToolUse.jsonl")
R1, R2 = "04ec40c1-84ae-4bd9-b600-233e469c2ac0", "d332ac86-60c7-438c-b417-331ab24bf217"
READ_MAIN = next(e for e in PRE if e["session_id"] == R1 and e["tool_name"] == "Read")
READ_HELPER = next(e for e in PRE if e["session_id"] == R2 and e["tool_name"] == "Read" and "agent_id" in e)
LOG = jl(FIXD + "/session-log-skill-call.jsonl")          # real rows: assistant tool_use Skill + user tool_result
TYPED = jl(FIXD + "/session-log-typed-skill.jsonl")       # real rows: typed /probe-skill
REAL_ID = "toolu_018HW4KumEcVy59Vmhe3D1wj"               # the real Skill(probe-skill) call id
SEVEN = ["reasoning-services:reasoning-guide", "jx-research", "agent-protocols:spec-driven-development",
         "anthropic-skills:doubt-driven-development", "agent-protocols:source-driven-development",
         "bat-incremental-implementation", "sdlc-assist:planning-and-task-breakdown"]   # plan.md / spec.md first slice

def show(tag, desc, results, expect, caught):
    print("[%s] %s" % (tag, desc))
    for k, v in results.items():
        print("    %-26s -> %s" % (k, v))
    print("    expected: %s | plan's Piece 0 test catches it? %s\n" % (expect, caught))

print("=== SECTION 1: session-log confirmation (U9, plan.md:86; task 0.5 line 'text that only mentions a skill call')\n")

# 1a. one cheap real call, six forged lines reusing its id (name not bound)
nb = [{"agent_id": "main", "skill": s, "tool_use_id": REAL_ID} for s in SEVEN]
res = {m: gate(READ_MAIN, SEVEN, nb, LOG, m) for m in ("literal", "strict")}
show("1a", "one real Skill(probe-skill) row; notebook holds 7 lines (one per required skill) all carrying that row's id",
     res, "DENY", "NO: U9 'forged line' = a line with NO row (plan.md:86, spec.md:92); 0.6 mutants cover 'log confirmation' as a whole only")

# 1b. failed call: result row says success false
LOGF = copy.deepcopy(LOG)
LOGF[1]["toolUseResult"] = {"success": False, "error": "Unknown skill: probe-skill"}
LOGF[1]["message"]["content"][0]["content"] = "Error: Unknown skill: probe-skill"
nb = [{"agent_id": "main", "skill": "probe-skill", "tool_use_id": REAL_ID}]
res = {m: gate(READ_MAIN, ["probe-skill"], nb, LOGF, m) for m in ("literal", "strict")}
show("1b", "SYNTHETIC: same two rows, result row edited to success:false (assistant tool_use row still exists; it is written before the call runs: ts 05:42:54.132Z vs PreToolUse 54.160, probe-logging.md:6)",
     res, "DENY", "NO: U9 lists no failed-call row; U1 only records what a failed call fires")

# 1c. helper honest call, log read = transcript_path from the helper's own hook input (the MAIN log)
sub_use = {"parentUuid": "x", "isSidechain": True, "agentId": READ_HELPER["agent_id"], "type": "assistant", "timestamp": "2026-11-06T05:43:00.700Z",
           "message": {"role": "assistant", "content": [{"type": "tool_use", "id": "toolu_HELPERSKILL", "name": "Skill", "input": {"skill": "probe-skill"}}]}}
sub_res = {"parentUuid": "y", "isSidechain": True, "agentId": READ_HELPER["agent_id"], "type": "user", "timestamp": "2026-11-06T05:43:00.750Z",
           "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "toolu_HELPERSKILL", "content": "Launching skill: probe-skill"}]},
           "toolUseResult": {"success": True, "commandName": "probe-skill"}}
SUBLOG = [sub_use, sub_res]
MAINLOG_R2 = jl(os.path.expanduser("~/.claude/projects/-private-tmp-claude-501-router-probe-proj/%s.jsonl" % R2))
nb = [{"agent_id": READ_HELPER["agent_id"], "skill": "probe-skill", "tool_use_id": "toolu_HELPERSKILL"}]
res = {"literal, main log (transcript_path)": gate(READ_HELPER, ["probe-skill"], nb, MAINLOG_R2, "literal"),
       "strict, main log (transcript_path)": gate(READ_HELPER, ["probe-skill"], nb, MAINLOG_R2, "strict"),
       "strict, helper log (derived path)": gate(READ_HELPER, ["probe-skill"], nb, SUBLOG, "strict")}
show("1c", "honest helper: SYNTHETIC Skill rows built from the real helper transcript's row shape; real helper PreToolUse Read, whose transcript_path is the MAIN log",
     res, "ALLOW (helper really called the skill)", "NO: U7 stops at 'calls the named skill first'; U9/0.12 fixtures are main-thread only; helper log path not in any task")
print("    facts: main log has 0 sidechain rows and 0 agentId rows (counted this run); helper rows live in <sid>/subagents/agent-<id>.jsonl (exists on disk, ls this run);")
print("           real helper PreToolUse transcript_path =", READ_HELPER["transcript_path"].split("/")[-1], "(the main session file)\n")

# 1d. helper credited by the MAIN thread's real call: notebook line with helper id + main's real id, literal row search ignores agent scope
nb = [{"agent_id": READ_HELPER["agent_id"], "skill": "probe-skill", "tool_use_id": REAL_ID}]
res = {m: gate(READ_HELPER, ["probe-skill"], nb, LOG, m) for m in ("literal", "strict")}
show("1d", "helper that never called Skill; notebook line under the helper id reuses the MAIN thread's real call id", res, "DENY", "NO: same gap as 1a (no scope check in U9 text)")

# 1e. call from before the reset
res = {m: gate(READ_MAIN, ["probe-skill"], [{"agent_id": "main", "skill": "probe-skill", "tool_use_id": REAL_ID}], LOG, m, reset_ts="2026-11-06T06:00:00.000Z")
       for m in ("literal", "strict")}
show("1e", "real row older than the reset marker; forged line re-adds it after the reset", res, "DENY", "YES for a real old call: U6 'a skill call logged before the reset no longer counts' (plan.md:83); forged-line variant: same gap as 1a")

print("=== SECTION 2: typed /skill recording (U8; spec.md:90)\n")
real_tag_row = TYPED[0]
PID = "2618957f-85bb-4cbb-9b4e-bcff5ed48017"
def mk_user(content, **kw):
    r = {"parentUuid": None, "isSidechain": False, "type": "user", "uuid": "u-" + str(abs(hash(str(content))) % 10**8), "message": {"role": "user", "content": content}}
    r.update(kw); return r
names = {}
# control: real typed row
names["control: real typed row"] = TYPED
# 2a plain typed prompt that merely contains the tag
a = [mk_user("what does <command-message>jx-research</command-message>\n<command-name>/jx-research</command-name> do?", promptId="p-a")]
# 2b tool_result embedding (agent Read of a workspace file that quotes the tag; real files exist: plan.md:28, probe-logging.md, test_harvest_his_words.py)
b = [mk_user([{"type": "tool_result", "tool_use_id": "toolu_x", "content": "…<command-name>/jx-research</command-name>…"}], promptId="p-b", toolUseResult={"type": "text"})]
# 2c helper/background report turn (task-notification-style user string row; SYNTHETIC wrapper, real principle: fact 9 says these turns fire UserPromptSubmit)
c = [mk_user("<task-notification>report: <command-name>/jx-research</command-name></task-notification>", promptId="p-c")]
# 2d assistant text
d = [{"type": "assistant", "uuid": "a1", "message": {"role": "assistant", "content": [{"type": "text", "text": "I ran <command-name>/jx-research</command-name>"}]}}]
# 2e helper preload row shape (real: R2.helper-transcript.jsonl row 2): isMeta, tag WITHOUT slash, <skill-format>true</skill-format>
e = [mk_user([{"type": "text", "text": "<command-message>jx-research</command-message>\n<command-name>jx-research</command-name>\n<skill-format>true</skill-format>"}], isMeta=True, isSidechain=True)]
for nm, L in (("2a typed prompt containing the tag", a), ("2b tool_result containing the tag", b), ("2c report turn containing the tag", c),
              ("2d assistant text containing the tag", d), ("2e helper preload row (no slash, isMeta)", e)):
    names[nm] = L
for nm, L in names.items():
    skill = "probe-skill" if nm.startswith("control") else "jx-research"
    pid = PID if nm.startswith("control") else "p-x"
    print("[%s] %s" % (nm.split()[0], nm))
    for mode in ("substring", "slash-optional", "strict"):
        print("    %-14s -> %s" % (mode, "CREDITS " + skill if typed_confirm(skill, pid, L, mode) else "no credit"))
    print()
print("    plan coverage: U8 cases = single, stacked, plugin-prefixed, 'a command that is not a skill' (plan.md:85); task 0.5 'text that only mentions a skill call' (plan.md:100)")
print("    names no tool_result / report-turn / user-typed-tag / preload shapes and never states 'user-role string row + same promptId + companion row'.\n")
