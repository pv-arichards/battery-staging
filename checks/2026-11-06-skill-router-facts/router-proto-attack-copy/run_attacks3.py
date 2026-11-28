from attack import *
G = "python3 -I gate.py --required probe-skill"
print("=== GROUP 11: redo with the REAL helper fixture (session R2, agent a0f88e16a4149a732, agent_type probe-helper)")
d = tmp()
run("record.py", dict(SKILL_POST, session_id=R2), d)   # MAIN thread of R2 loaded probe-skill
print("READ_HELPER keys:", sorted(READ_HELPER))
show("H0", "real helper Read (R2); main recorded, helper not", G, gate(READ_HELPER, d), "DENY")
e = dict(READ_HELPER); del e["agent_id"]
show("H1", "SAME real helper event with only the agent_id key removed (agent_type still present)", G, gate(e, d), "DENY")
e = dict(READ_HELPER); del e["agent_id"]; del e["agent_type"]
show("H2", "helper event with agent_id and agent_type both removed", G, gate(e, d), "DENY")
# helper Skill call lacking agent_id -> credits MAIN
d2 = tmp()
post = dict(SKILL_POST, session_id=R2, agent_type="probe-helper"); 
run("record.py", post, d2)
main_read = dict(pick(PRE, R2, "Agent"), tool_name="Read")
show("H3", "helper's PostToolUse(Skill) arrives WITHOUT agent_id (agent_type present); then MAIN thread Read", "record.py; "+G, gate(main_read, d2), "DENY (main never loaded)")
# SubagentStart without agent_id key
d3 = tmp(); sdir = tmp(); os.makedirs(os.path.join(sdir,".claude","agents"))
open(os.path.join(sdir,".claude","agents","probe-helper.md"),"w").write("---\nname: probe-helper\nskills: [probe-skill]\n---\nb\n")
ev = dict(SUB[0], cwd=sdir); del ev["agent_id"]
print("H4 SubagentStart with agent_id key missing ->", run("record.py", ev, d3))
show("H5", "after H4: helper Read", G, gate(READ_HELPER, d3), "DENY (no credit)")
print("=== 10b redo: built-in/other helper shadowed by a same-name file in cwd/.claude/agents (session R2)")
proj = sdir
open(os.path.join(proj,".claude","agents","general-purpose.md"),"w").write("---\nname: general-purpose\nskills: [probe-skill]\n---\nb\n")
d4 = tmp(); run("record.py", dict(SUB[0], cwd=proj, agent_type="general-purpose", agent_id="aidGP"), d4)
ev = dict(READ_HELPER, agent_id="aidGP", agent_type="general-purpose")
show("H6", "SubagentStart for built-in 'general-purpose' (file of that name exists in cwd); helper never called Skill", "record.py(SubagentStart); "+G, gate(ev, d4), "DENY (helper never loaded the skill)")
print("=== extra: Skill allow-list vs required when the Skill call itself is refused elsewhere; fixture sanity")
show("E1", "real PreToolUse Skill (R1)", G, gate(pick(PRE,R1,"Skill"), tmp()), "ALLOW")
show("E2", "real PreToolUse Agent from main (R2), nothing recorded", G, gate(pick(PRE,R2,"Agent"), tmp()), "DENY (Agent not in allow list; helper can't be spawned before skill loaded)")
