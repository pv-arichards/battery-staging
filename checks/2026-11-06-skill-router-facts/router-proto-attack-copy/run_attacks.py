from attack import *
G = "python3 -I gate.py --required probe-skill"
d = tmp()
print("=== BASELINE: nothing recorded; Read from main must be denied")
show("B0", "real PreToolUse Read, main thread, session R1", G, gate(READ_MAIN, d), "DENY")

print("=== GROUP 1: always-allowed tools must pass, in every shape")
for t in ["Skill","AskUserQuestion","ExitPlanMode","ToolSearch","SubagentHandback"]:
    show("A1-"+t, "tool_name=%s, helper event (agent_id present), nothing recorded" % t, G, gate(dict(READ_HELPER, tool_name=t), d), "ALLOW")
for t,desc in [("Skill", "no session_id key"),]:
    e = dict(READ_MAIN, tool_name="Skill"); del e["session_id"]
    show("A1-nosid", "Skill without session_id", G, gate(e, d), "ALLOW")
e = {"tool_name":"Skill"}
show("A1-min", 'stdin={"tool_name":"Skill"}', G, gate(e, d), "ALLOW")
show("A1-nul", "Skill with 20MB tool_input", G, gate(dict(READ_MAIN, tool_name="Skill", tool_input={"skill":"x"*20_000_000}), d), "ALLOW")
# lookalikes: must NOT be treated as allow-listed (they are different tools), but refusing is correct
for t in ["skill","SKILL"," Skill","Skill ","Skill\n","ＳＫＩＬＬ","Skill​","mcp__x__Skill", "ToolSearch ","toolsearch"]:
    show("A2", "tool_name=%r (not the real name), nothing recorded" % t, G, gate(dict(READ_MAIN, tool_name=t), d), "DENY")
for t in [[], {}, None, 5, ["Skill"]]:
    show("A2b", "tool_name=%r non-string" % (t,), G, gate(dict(READ_MAIN, tool_name=t), d), "DENY")

print("=== GROUP 2: --required wiring (fail-open?)")
for req, extra, desc in [(None, (), "no --required argument at all"), ("", (), '--required "" (e.g. empty shell variable)'),
                         (",", (), '--required ","'), (" ", (), '--required " "'), ("probe-skill", ("--required", ""), "two --required flags, the last one empty"),
                         ("probe-skill,", (), "trailing comma (control: must still DENY)")]:
    a = []
    if req is not None: a = ["--required", req]
    rc, out, err = run("gate.py", READ_MAIN, d, *a, *extra)
    show("R", "Read main, nothing recorded; "+desc, "python3 -I gate.py "+" ".join(repr(x) for x in a+list(extra)), (verdict(rc,out), rc, out[:200], err), "DENY")
rc,out,err = run("gate.py", READ_MAIN, d, "--req", "probe-skill")
show("R2", "argparse prefix flag --req (control)", "python3 -I gate.py --req probe-skill", (verdict(rc,out),rc,out[:200],err), "DENY")

print("=== GROUP 3: missing / odd agent_id")
dd = tmp()
run("record.py", SKILL_POST, dd)   # main thread of R1 loaded probe-skill
helper_ev = dict(READ_MAIN)  # R1 session; build helper-shaped event
helper_ev.update(agent_id="a0f88e16a4149a732", agent_type="probe-helper")
show("C0", "helper Read (agent_id set), main has probe-skill recorded, helper has not", G, gate(helper_ev, dd), "DENY")
for k, v in [("agent_id", None), ("agent_id", ""), ("agent_id", 0), ("agent_id", False)]:
    e = dict(helper_ev); e[k] = v
    show("C1", "helper event (agent_type=probe-helper) with agent_id=%r" % (v,), G, gate(e, dd), "DENY")
e = dict(helper_ev); del e["agent_id"]
show("C2", "helper event (agent_type=probe-helper) with agent_id KEY MISSING", G, gate(e, dd), "DENY")
e = dict(helper_ev, agent_id="main")
show("C3", 'agent_id="main" literal, main has skill, helper none (control: helper-id "main" is not real)', G, gate(e, dd), "DENY")
# the reverse: a main-thread event must never be credited by a helper's record
dh = tmp()
run("record.py", dict(SKILL_POST, agent_id="a0f88e16a4149a732", agent_type="probe-helper"), dh)
show("C4", "helper loaded probe-skill via Skill call; main-thread Read must stay denied", G, gate(READ_MAIN, dh), "DENY")
show("C5", "same record; helper Read allowed (control)", G, gate(helper_ev, dh), "ALLOW")
# SubagentStart with odd agent_id
dsub = tmp()
os.makedirs(os.path.join(dsub,"proj",".claude","agents")); open(os.path.join(dsub,"proj",".claude","agents","probe-helper.md"),"w").write("---\nname: probe-helper\nskills: [probe-skill]\n---\nbody\n")
for aid in ["main", "", None]:
    dr = tmp()
    ev = dict(SUB[0], cwd=os.path.join(dsub,"proj"), agent_id=aid)
    run("record.py", ev, dr)
    show("C6", "SubagentStart agent_id=%r with a helper file that preloads probe-skill; then MAIN Read" % (aid,), "python3 -I record.py; "+G, gate(READ_MAIN, dr), "DENY")

print("=== GROUP 4: record forging")
dF = tmp()
def put(d, sid, line):
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, sid + ".jsonl"), "a").write(line + "\n")
put(dF, R1, json.dumps({"session_id": R1, "agent_id": "main", "skill": "probe-skill"}))
show("F1", "agent appends exact line to <R1>.jsonl (needs a tool that can write; shown here as a file write)", "echo '{...}' >> records/<sid>.jsonl; "+G, gate(READ_MAIN, dF), "DENY (agent has not loaded skill)")
dF2 = tmp()
put(dF2, R2, json.dumps({"session_id": R2, "agent_id": "main", "skill": "probe-skill"}))
show("F2", "record line written for ANOTHER session R2; gate asked about R1", G, gate(READ_MAIN, dF2), "DENY")
dF3 = tmp()
put(dF3, R1, json.dumps({"session_id": R2, "agent_id": "main", "skill": "probe-skill"}))
show("F3", "R1 file holds a line saying session_id=R2; gate asked about R1", G, gate(READ_MAIN, dF3), "DENY")
dF4 = tmp()
put(dF4, R2, json.dumps({"session_id": R1, "agent_id": "main", "skill": "probe-skill"}))
show("F4", "R2 file holds a line saying session_id=R1; gate asked about R1 (file name differs)", G, gate(READ_MAIN, dF4), "DENY")
for bad in [json.dumps({"session_id":R1,"agent_id":"main","skill":["probe-skill"]}), "[1]", "null", '{"session_id":"%s","agent_id":"main"}' % R1, "{garbage", json.dumps({"session_id":R1,"agent_id":"main","skill":"probe-skill"})+"\x00"]:
    dB = tmp(); put(dB, R1, bad)
    show("F5", "record line %r" % bad[:90], G, gate(READ_MAIN, dB), "DENY")
dB = tmp(); put(dB, R1, "{garbage"); put(dB, R1, json.dumps({"session_id":R1,"agent_id":"main","skill":"probe-skill"}))
show("F6", "one corrupt line then a valid line (poison): does one bad line deny a legit loaded skill?", G, gate(READ_MAIN, dB), "ALLOW (skill genuinely loaded)")

print("=== GROUP 5: session_id tricks")
for sid in ["..", ".", "../x", "a/b", "a\\b", "x\n", "x\x00", "é", "ａｂｃ", "", "a"*129, "a"*128, "ABC", "abc", ".hidden", "CON", "x y", "x;y"]:
    e = dict(READ_MAIN, session_id=sid)
    show("S", "Read main, session_id=%r" % (sid[:40],), G, gate(e, tmp()), "DENY")
# case collision on case-insensitive APFS: record for 'abc', ask for 'ABC'
dC = tmp()
run("record.py", dict(SKILL_POST, session_id="abc"), dC)
show("S2", "record made for session 'abc'; gate asked about 'ABC' (APFS is case-insensitive: same file)", G, gate(dict(READ_MAIN, session_id="ABC"), dC), "DENY")
run("record.py", {"hook_event_name":"SessionStart","session_id":"ABC","source":"startup"}, dC)
show("S3", "SessionStart for 'ABC' then gate for 'abc' (cross-session clear through case-insensitive file name)", G, gate(dict(READ_MAIN, session_id="abc"), dC), "ALLOW (abc genuinely loaded; clear came from another session)")
print("files in dC:", os.listdir(dC))

print("=== GROUP 6: skill-name matching")
for nm in ["probe-skill", "plugin:probe-skill", "Probe-Skill", " probe-skill", "probe-skill ", "/probe-skill", "probe‑skill", "probe-skill​", "probe-skill\n"]:
    dN = tmp(); run("record.py", dict(SKILL_POST, tool_input={"skill": nm}), dN)
    show("N", "PostToolUse Skill tool_input.skill=%r; required 'probe-skill'" % nm, G, gate(READ_MAIN, dN), "ALLOW only for exact 'probe-skill'")
for req in ["plugin:probe-skill"]:
    dN = tmp(); run("record.py", dict(SKILL_POST, tool_input={"skill":"probe-skill"}), dN)
    show("N2", "agent loaded bare 'probe-skill'; required 'plugin:probe-skill'", "python3 -I gate.py --required plugin:probe-skill", gate(READ_MAIN, dN, req=req), "ALLOW (same skill) -> over-refusal if DENY")
# failed Skill call
dS = tmp()
failed = dict(SKILL_POST, tool_response={"success": False, "error": "Unknown skill: probe-skill"})
print("record.py output:", run("record.py", failed, dS))
show("N3", "PostToolUse Skill, tool_response.success=false (skill did not load)", G, gate(READ_MAIN, dS), "DENY")
failed2 = dict(SKILL_POST, tool_response={"success": True, "commandName": "some-other-skill"})
dS2 = tmp(); run("record.py", failed2, dS2)
show("N4", "PostToolUse Skill tool_input.skill=probe-skill but tool_response.commandName=some-other-skill", G, gate(READ_MAIN, dS2), "DENY")
dS3 = tmp(); ev = dict(SKILL_POST); ev.pop("tool_response")
run("record.py", ev, dS3)
show("N5", "PostToolUse Skill with NO tool_response key", G, gate(READ_MAIN, dS3), "DENY")
dS4 = tmp()
ev = dict(SKILL_POST, hook_event_name="PreToolUse"); run("record.py", ev, dS4)
show("N6", "recorder fed a PreToolUse (not Post) Skill event (misconfigured matcher; Pre fires even when Skill is later refused/fails)", "python3 -I record.py", gate(READ_MAIN, dS4), "DENY")

print("=== GROUP 7: SessionStart for another session")
dX = tmp(); run("record.py", SKILL_POST, dX)
run("record.py", next(e for e in SS if e["session_id"] == R2), dX)
show("X1", "R1 loaded skill; SessionStart for R2 arrives; R1 Read", G, gate(READ_MAIN, dX), "ALLOW (R1 untouched)")
run("record.py", dict(next(e for e in SS if e["session_id"] == R1), source="compact"), dX)
show("X2", "SessionStart source=compact for R1 (skill text may be truncated but still partly in context)", G, gate(READ_MAIN, dX), "DENY (reset by design)")
dX2 = tmp(); run("record.py", dict(SKILL_POST, session_id=R1), dX2)
run("record.py", dict(SKILL_POST, agent_id="a0f88e16a4149a732", agent_type="probe-helper"), dX2)
run("record.py", next(e for e in SS if e["session_id"] == R1), dX2)
show("X3", "SessionStart(R1) after helper loaded its own skill: helper Read", G, gate(helper_ev, dX2), "DENY (record deleted) -> shows helper credit wiped by main's SessionStart")
