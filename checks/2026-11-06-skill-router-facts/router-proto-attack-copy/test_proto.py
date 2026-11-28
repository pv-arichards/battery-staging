import unittest, subprocess, json, os, sys, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
FIX = "/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/probe-logs"

def lines(name):
    return [json.loads(l) for l in open(os.path.join(FIX, name + ".jsonl")) if l.strip()]

PRE, POST, SS, SUB = lines("PreToolUse"), lines("PostToolUse"), lines("SessionStart"), lines("SubagentStart")
R1 = "04ec40c1-84ae-4bd9-b600-233e469c2ac0"
R2 = "d332ac86-60c7-438c-b417-331ab24bf217"
pick = lambda L, sid, tool, agent=False: next(
    e for e in L if e["session_id"] == sid and e["tool_name"] == tool and (("agent_id" in e) == agent))

class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.env = dict(os.environ, ROUTER_RECORD_DIR=self.d)
    def tearDown(self):
        shutil.rmtree(self.d)
    def run_py(self, script, stdin, *args):
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, script), *args],
                           input=stdin if isinstance(stdin, str) else json.dumps(stdin),
                           capture_output=True, text=True, env=self.env)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout
    def gate(self, ev, req="probe-skill"):
        out = self.run_py("gate.py", ev, "--required", req)
        return json.loads(out)["hookSpecificOutput"] if out.strip() else None
    def assertDenied(self, d, naming=None):
        self.assertEqual(d["permissionDecision"], "deny")
        if naming: self.assertIn(naming, d["permissionDecisionReason"])

    def test_skill_call_allowed(self):
        self.assertIsNone(self.gate(pick(PRE, R1, "Skill")))
    def test_read_before_skill_denied(self):
        self.assertDenied(self.gate(pick(PRE, R1, "Read")), "probe-skill")
    def test_read_after_skill_recorded_allowed(self):
        self.run_py("record.py", pick(POST, R1, "Skill"))
        self.assertIsNone(self.gate(pick(PRE, R1, "Read")))
    def test_helper_allowed_only_after_preload_credit(self):
        h = pick(PRE, R2, "Read", agent=True)
        self.assertDenied(self.gate(h), "probe-skill")
        out = self.run_py("record.py", SUB[0])
        self.assertEqual(out.strip(), "")
        self.assertIsNone(self.gate(h))
        # main thread of same session NOT credited by helper preload
        main_read = dict(pick(PRE, R1, "Read"), session_id=R2)
        self.assertDenied(self.gate(main_read), "probe-skill")
    def test_session_start_clears(self):
        self.run_py("record.py", pick(POST, R1, "Skill"))
        self.assertIsNone(self.gate(pick(PRE, R1, "Read")))
        self.run_py("record.py", next(e for e in SS if e["session_id"] == R1))
        self.assertDenied(self.gate(pick(PRE, R1, "Read")))
    def test_garbage_stdin_denied(self):
        for g in ["not json", "", "[]", "null", '{"tool_name":"Read"}', '{"tool_name":"Read","session_id":"../x"}']:
            self.assertDenied(self.gate(g) if False else (lambda o: json.loads(o)["hookSpecificOutput"])(
                self.run_py("gate.py", g, "--required", "probe-skill")))
    def test_corrupt_record_denied(self):
        open(os.path.join(self.d, R1 + ".jsonl"), "w").write("{garbage\n")
        self.assertDenied(self.gate(pick(PRE, R1, "Read")))
    def test_allow_list_with_nothing_recorded(self):
        for t in ["Skill", "AskUserQuestion", "ExitPlanMode", "ToolSearch", "SubagentHandback"]:
            self.assertIsNone(self.gate(dict(pick(PRE, R1, "Read"), tool_name=t)), t)
    def test_record_fail_closed_missing_helper(self):
        ev = dict(SUB[0], agent_type="no-such-helper", cwd="/nonexistent")
        out = json.loads(self.run_py("record.py", ev))
        self.assertTrue(out["fail_closed"])
    def test_record_fail_closed_garbage(self):
        self.assertTrue(json.loads(self.run_py("record.py", "garbage"))["fail_closed"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
