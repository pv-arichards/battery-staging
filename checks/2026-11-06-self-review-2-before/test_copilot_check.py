"""Tests for tools/copilot_check.py (plan: docs/specs/2026-11-05-copilot-wrapper/plan.md, draft 3, and the round-3 fixes).
No network and no real Copilot: tools/fixtures/copilot/fake_copilot.py replays copies of review-run-isolated.jsonl (a real
run), each edited for one fault. Every test names its source: Jackson's quoted words, the MVP item in
docs/ideas/copilot-secondary.md, or "(mine)".
Run:  python3 -I tools/test_copilot_check.py   (from battery-harness; `-m unittest` does not work under -I)
"""
import contextlib
import copy
import datetime
import importlib.util
import io
import json
import os
import pathlib
import shutil
import stat
import sys
import tempfile
import threading
import time
import unittest

HERE = pathlib.Path(__file__).resolve().parent
FIX = HERE / "fixtures" / "copilot"
spec = importlib.util.spec_from_file_location("copilot_check", HERE / "copilot_check.py")
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)

BASE = [json.loads(x) for x in (FIX / "review-run-isolated.jsonl").read_text().splitlines() if x.strip()]
SKILL = "jx-logic-red-teaming-ideas"
TIERS = {"small": "efficiency", "normal": "balance", "hard": "intelligence"}
RULE1 = "Releases go out Tuesday to Thursday only."
RULE2 = "Every release has a named owner who stays online for two hours after it goes out."
GOOD_FINAL = (f'C1: MET - "{RULE1}"\nC2: NOT MET - "{RULE2}"\n\n**Blocking**\n- Step 5 is on a Friday.\n\n'
              "VERDICT: FAIL")
CRITERIA = ["Releases are only planned for Tuesday to Thursday.", "Every release has a named owner."]
REQUEST = "Please review this release plan.\n--not-a-flag: it must stay words, not an option.\n"


def recs():
    return copy.deepcopy(BASE)


def of_type(rs, t):
    return [r for r in rs if r["type"] == t]


def set_final(rs, content):
    for r in rs:
        if r["type"] == "assistant.message" and r["data"].get("phase") == "final_answer":
            r["data"]["content"] = content
    return rs


def replace_in(rs, rtype, old, new):
    return [json.loads(json.dumps(r).replace(old, new)) if r["type"] == rtype else r for r in rs]


def plan_text():
    for r in BASE:
        if r["type"] == "tool.execution_complete" and "# Release plan" in json.dumps(r):
            return r["data"]["result"]["content"]
    raise AssertionError("fixture has no release plan text")


class Base(unittest.TestCase):
    def setUp(self):
        self.preps = {}
        self.root = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.root, True)
        r = self.root
        self.J = r / "J"
        self.B = self.J / "pv-arichards" / "battery-harness"
        self.T = self.B / ".claude" / "skills" / "jx-audit-tree-shake"
        self.skills = self.B / ".claude" / "skills"
        (self.skills / SKILL).mkdir(parents=True)
        (self.skills / SKILL / "SKILL.md").write_text("---\nname: x\n---\nbody\n")
        (self.skills / "other-skill").mkdir()
        (self.skills / "other-skill" / "SKILL.md").write_text("---\nname: y\n---\n")
        self.targets = self.T / "tests" / "targets" / "known-fail-writing"
        self.targets.mkdir(parents=True)
        (self.targets / "release-plan.md").write_text(plan_text())
        (self.targets / "request.md").write_text(REQUEST)
        (self.targets / "criteria.md").write_text("\n".join(CRITERIA) + "\n")
        self.work = self.J / "work"
        self.work.mkdir()
        (self.work / "code.py").write_text(plan_text())
        (self.work / "request.md").write_text(REQUEST)
        (self.work / "criteria.md").write_text("\n".join(CRITERIA) + "\n")
        self.home = r / "home"
        (self.home / ".agents" / "skills").mkdir(parents=True)
        (self.home / ".copilot" / "skills").mkdir(parents=True)
        self.fake_dir = r / "fake"
        self.fake_dir.mkdir()
        (r / "bin").mkdir()
        self.bin = r / "bin" / "copilot"
        self.write_exe(self.bin, (FIX / "fake_copilot.py").read_text())
        self.harvest = r / "bin" / "harvest_his_words.py"
        self.write_exe(self.harvest, self.harvest_src(flags=True))
        self.ledger = r / "bin" / "train_ledger.py"
        self.models = r / "copilot_models.json"
        shutil.copy(cc.MODELS_FILE, self.models)
        self.patch(cc, J=self.J, B=self.B, T=self.T, BIN=str(self.bin), HARVEST=self.harvest, LEDGER_TOOL=self.ledger,
                   PERSONAL_SKILL_DIRS=[self.home / ".agents" / "skills", self.home / ".copilot" / "skills"],
                   MODELS_FILE=self.models)
        self.env = {"FAKE_DIR": str(self.fake_dir), "FAKE_HIS_WORDS": str(r / "his-words-input.json")}
        old = {k: os.environ.get(k) for k in self.env}
        os.environ.update(self.env)
        self.addCleanup(self.restore_env, old)
        self.good = self.fixture(set_final(recs(), GOOD_FINAL), "good.jsonl")
        self.set_plan([{"fixture": str(self.good)}])

    # ---- helpers
    def restore_env(self, old):
        for k, v in old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    def patch(self, mod, **kw):
        for k, v in kw.items():
            old = getattr(mod, k)
            setattr(mod, k, v)
            self.addCleanup(setattr, mod, k, old)

    def write_exe(self, path, src):
        path.write_text(f"#!{sys.executable}\n" + src)
        path.chmod(path.stat().st_mode | stat.S_IXUSR)

    def harvest_src(self, flags=True):
        note = "# supports --keep-repeats --full-times --json\n" if flags else "# old version\n"
        return note + ("import sys, os, json\nargs = sys.argv[1:]\n"
                       "open(os.environ['FAKE_DIR'] + '/harvest-args.json', 'w').write(json.dumps(args))\n"
                       "src = open(os.environ['FAKE_HIS_WORDS']).read() if os.path.exists(os.environ['FAKE_HIS_WORDS']) else '[]'\n"
                       "open(args[0], 'w').write(src)\n")

    def fixture(self, rs, name):
        p = self.root / name
        p.write_text("\n".join(json.dumps(r) for r in rs) + "\n")
        return p

    def set_plan(self, calls, size="small", **extra):
        (self.fake_dir / "plan.json").write_text(json.dumps({"tier": TIERS[size], "calls": calls, **extra}))

    def plan_fixture(self, rs, name="m.jsonl", **kw):
        self.set_plan([{"fixture": str(self.fixture(rs, name)), **kw}])

    def calls(self):
        p = self.fake_dir / "calls.jsonl"
        return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []

    def call_main(self, argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
            code = cc.main(argv)
        return code, json.loads(buf.getvalue())

    def prepare(self, targets=None, request=None, criteria=None, skills=None, size="small", test=True):
        d = self.targets if test else self.work
        targets = targets or [str(d / ("release-plan.md" if test else "code.py"))]
        argv = ["prepare"]
        for t in targets:
            argv += ["--target", t]
        argv += ["--request-file", request or str(d / "request.md"), "--criteria-file", criteria or str(d / "criteria.md")]
        for s in skills or [SKILL]:
            argv += ["--skill", s]
        argv += ["--size", size]
        code, p = self.call_main(argv)
        if code == 0:
            self.preps[p["run_id"]] = p
        return code, p

    auto_yes = True  # R1-69: every send needs his yes; YesTests turn this off and write the words themselves

    def run_id(self, run_id, *extra):
        if self.auto_yes and run_id in self.preps:
            self.give_yes(self.preps[run_id])
        return self.call_main(["run", "--manifest", run_id, *extra])

    def go(self, size="small", test=True, **kw):
        code, p = self.prepare(size=size, test=test, **kw)
        self.assertEqual(code, 0, p)
        return self.run_id(p["run_id"])

    # R1-69: the notes always need his yes ("yes" + the run code, sent after the manifest time).
    def give_yes(self, p):
        t0 = cc.parse_time(json.loads(pathlib.Path(p["manifest"]).read_text())["time"])
        stamp = (t0 + datetime.timedelta(seconds=5)).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
        pathlib.Path(self.env["FAKE_HIS_WORDS"]).write_text(json.dumps([{"timestamp": stamp, "text": "yes " + p["run_id"][-8:]}]))

    def blocked(self, out, *needles):
        code, o = out
        self.assertEqual(code, 1, o)
        self.assertEqual(o["status"], "BLOCKED", o)
        text = " | ".join(o["reasons"])
        for n in needles:
            self.assertIn(n, text)
        return o

    def log_rows(self):
        p = self.J / "checks" / "copilot-runs.jsonl"
        return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []

    def run_rows(self):
        return [r for r in self.log_rows() if r["kind"] == "run"]

    def mutated(self, fn, size="small"):
        rs = set_final(recs(), GOOD_FINAL)
        fn(rs)
        self.set_plan([{"fixture": str(self.fixture(rs, "m.jsonl"))}], size=size)
        return self.go(size=size)


class CoreTests(Base):
    # MVP item 1 / "Auto + allowed list": a clean run is OK and reports the chosen model and Copilot's verdict.
    def test_ok(self):
        code, o = self.go()
        self.assertEqual((code, o["status"], o["chosenModel"], o["verdict"]), (0, "OK", "gpt-6-luna", "FAIL"), o)
        self.assertEqual(o["premiumRequests"], 1)
        self.assertEqual(o["attempts"], 1)
        self.assertEqual(set(o) - {"criteria"}, {"status", "reasons", "verdict", "chosenModel", "premiumRequests", "run_id", "attempts", "train_run"})

    # Plan fact 6: the real recorded run itself must pass the core check (guards a checker that blocks good runs).
    def test_real_fixture_passes_check_core(self):
        cfg = cc.load_models()
        r, info = cc.check_record((FIX / "review-run-isolated.jsonl").read_text(), 0, False, cfg, "small", [SKILL], [], "")
        self.assertEqual(r, [])
        self.assertEqual(info["verdict"], "FAIL")

    # MVP "full path": a missing binary and AWS's tool of the same name are both BLOCKED, and nothing is called.
    def test_missing_binary(self):
        self.patch(cc, BIN=str(self.root / "bin" / "nope"))
        self.blocked(self.prepare(), "BINARY")

    def test_aws_binary(self):
        self.set_plan([{"fixture": str(self.good)}], version="AWS Copilot CLI v1.34")
        self.blocked(self.prepare(), "BINARY", "AWS")
        self.assertEqual(self.calls(), [])

    # "Auto + allowed list" and MVP flags: each flag dropped in turn must make the run fail.
    def test_flag_each(self):
        orig = cc.build_command
        segs = [["--model", "auto"], ["--auto-tier", "efficiency"], ["--no-ask-user"], ["--no-auto-update"],
                ["--disable-builtin-mcps"], ["--disallow-temp-dir"], ["--available-tools", "glob", "view", "skill"],
                ["--deny-tool", "shell"], ["--deny-tool", "write"], ["--deny-tool", "url"],
                ["--max-ai-credits", "30"], ["--output-format", "json"]]
        for seg in segs:
            with self.subTest(dropped=seg):
                def dropped(prompt, tier, seg=seg):
                    cmd = orig(prompt, tier)
                    for i in range(len(cmd)):
                        if cmd[i:i + len(seg)] == seg:
                            return cmd[:i] + cmd[i + len(seg):]
                    raise AssertionError(f"wrapper never had {seg}")
                self.patch(cc, build_command=dropped)
                self.blocked(self.go())
                self.patch(cc, build_command=orig)
        self.assertEqual(self.go()[1]["status"], "OK")

    # "small→efficiency, normal→balance, hard→intelligence".
    def test_tier_map(self):
        for size, tier in TIERS.items():
            with self.subTest(size=size):
                self.set_plan([{"fixture": str(self.good)}], size=size)
                (self.fake_dir / "calls.jsonl").unlink(missing_ok=True)
                self.assertEqual(self.go(size=size)[1]["status"], "OK")
                argv = self.calls()[-1]["argv"]
                self.assertEqual(argv[argv.index("--auto-tier") + 1], tier)

    # "Accept all": per-run limits small 2, normal 3, hard 5.
    def test_limits_by_size(self):
        for size, limit in (("small", 2), ("normal", 3), ("hard", 5)):
            for n, expect in ((limit, "OK"), (limit + 1, "BLOCKED")):
                with self.subTest(size=size, premium=n):
                    rs = set_final(recs(), GOOD_FINAL)
                    of_type(rs, "result")[0]["usage"]["premiumRequests"] = n
                    of_type(rs, "session.usage_checkpoint")[0]["data"]["totalPremiumRequests"] = n
                    self.plan_fixture(rs)
                    self.set_plan([{"fixture": str(self.root / "m.jsonl")}], size=size)
                    self.assertEqual(self.go(size=size)[1]["status"], expect)

    # "Accept all": remove only the risky environment variables (and, round 3, OTEL_* and COPILOT_OTEL_*).
    def test_env_clean(self):
        risky = ["COPILOT_MODEL", "COPILOT_ALLOW_ALL", "COPILOT_HOME", "COPILOT_AUTO_TIER", "COPILOT_PROVIDER_BASE_URL",
                 "COPILOT_PROVIDER_API_KEY", "COPILOT_GITHUB_TOKEN", "GH_TOKEN", "GITHUB_TOKEN", "OTEL_EXPORTER_OTLP_ENDPOINT",
                 "OTEL_SDK_DISABLED", "COPILOT_OTEL_ENABLED", "COPILOT_OTEL_FILE_EXPORTER_PATH"]
        saved = {k: os.environ.get(k) for k in risky + ["KEEP_ME_VAR"]}
        os.environ.update({k: "x" for k in risky}, KEEP_ME_VAR="kept")
        self.addCleanup(lambda: [os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v) for k, v in saved.items()])
        self.assertEqual(self.go()[1]["status"], "OK")
        env = self.calls()[0]["env"]
        for k in risky:
            self.assertNotIn(k, env)
        self.assertEqual(env["KEEP_ME_VAR"], "kept")  # only the risky ones are removed (fact 7)
        self.assertEqual(env["COPILOT_CUSTOM_INSTRUCTIONS_DIRS"], str(self.B))
        self.assertEqual(env["TMPDIR"], self.calls()[0]["cwd"])
        self.assertTrue(self.calls()[0]["cwd"].startswith(str(self.J / "checks" / "copilot-runs")))

    # Isolation: the run sees only copies of the targets and the skill, in a new folder (not the originals).
    def test_isolation(self):
        self.assertEqual(self.go()[1]["status"], "OK")
        c = self.calls()[0]
        self.assertEqual(sorted(c["files"]), sorted([".claude", ".claude/skills", f".claude/skills/{SKILL}",
                                                       f".claude/skills/{SKILL}/SKILL.md", "release-plan.md"]))
        self.assertNotEqual(pathlib.Path(c["cwd"]).resolve(), self.targets.resolve())

    # MVP "a timeout": Copilot and a grandchild that sleep forever are both killed; a timeout is a transient fault, so
    # it is rerun once and then BLOCKED (round-3 recovery ask).
    def test_timeout_kills_all_then_blocked_after_rerun(self):
        m = json.loads(self.models.read_text())
        m["time_limit_seconds"] = 2
        self.models.write_text(json.dumps(m))
        self.set_plan([{"sleep": True}])
        o = self.blocked(self.go(), "TIMEOUT")
        self.assertEqual(o["attempts"], 2)
        pids = json.loads((self.fake_dir / "pids.json").read_text())
        time.sleep(0.3)
        for name, pid in pids.items():
            with self.assertRaises(ProcessLookupError, msg=name):
                os.kill(pid, 0)

    # MVP "change count is zero": added, removed, filesModified nonzero, or missing; `false` values.
    def test_changes(self):
        def usage(rs):
            return of_type(rs, "result")[0]["usage"]
        cases = {
            "added": lambda rs: usage(rs)["codeChanges"].update(linesAdded=3),
            "removed": lambda rs: usage(rs)["codeChanges"].update(linesRemoved=1),
            "files": lambda rs: usage(rs)["codeChanges"].update(filesModified=["a.md"]),
            "no-codeChanges": lambda rs: usage(rs).pop("codeChanges"),
            "no-linesAdded": lambda rs: usage(rs)["codeChanges"].pop("linesAdded"),
            "added-false": lambda rs: usage(rs)["codeChanges"].update(linesAdded=False),
            "removed-false": lambda rs: usage(rs)["codeChanges"].update(linesRemoved=False),
            "files-false": lambda rs: usage(rs)["codeChanges"].update(filesModified=False),
        }
        for name, fn in cases.items():
            with self.subTest(name):
                o = self.blocked(self.mutated(fn), "EDIT")
                self.assertEqual(o["attempts"], 1)  # an edit fault is never rerun

    # MVP "output parses" and the process exit code.
    def test_exits(self):
        cases = {"exitCode-false": lambda rs: of_type(rs, "result")[0].update(exitCode=False),
                 "exitCode-1": lambda rs: of_type(rs, "result")[0].update(exitCode=1),
                 "exitCode-string": lambda rs: of_type(rs, "result")[0].update(exitCode="0")}
        for name, fn in cases.items():
            with self.subTest(name):
                self.blocked(self.mutated(fn), "exitCode")
        with self.subTest("process-exit-1"):
            self.set_plan([{"fixture": str(self.good), "rc": 1}])
            self.blocked(self.go(), "exit code")

    # "let nothing silently fail": duplicate result / chosen records.
    def test_duplicates(self):
        self.blocked(self.mutated(lambda rs: rs.append(copy.deepcopy(of_type(rs, "result")[0]))), "result records")
        self.blocked(self.mutated(lambda rs: rs.insert(3, copy.deepcopy(of_type(rs, "session.auto_mode_resolved")[0]))),
                     "auto_mode_resolved")

    # "Auto + allowed list"; "Never any Claude": a bad model in ANY model field.
    def test_model_anywhere(self):
        types = ["session.auto_mode_resolved", "session.tools_updated", "user.message", "model.call_start",
                 "assistant.message", "tool.execution_start", "tool.execution_complete", "model.call_final_result",
                 "session.usage_checkpoint"]
        for bad in ("claude-sonnet-5.5", "gpt-9-unlisted", "Claude-Opus"):
            for t in types:
                with self.subTest(model=bad, record=t):
                    rs = set_final(recs(), GOOD_FINAL)
                    rs = replace_in(rs, t, "gpt-6-luna", bad)
                    self.plan_fixture(rs)
                    o = self.blocked(self.go(), "MODEL")
                    self.assertEqual(o["attempts"], 1)  # a model fault is never rerun
        for name, fn in {
            "padded-chosen": lambda rs: of_type(rs, "session.auto_mode_resolved")[0]["data"].update(chosenModel="gpt-6-luna "),
            "current-only": lambda rs: of_type(rs, "session.usage_checkpoint")[0]["data"]["accountingSnapshot"].update(currentModel="claude-x"),
            "metrics-key-only": lambda rs: of_type(rs, "session.usage_checkpoint")[0]["data"]["accountingSnapshot"]["modelMetrics"].update({"claude-x": {}}),
            "modelId-only": lambda rs: of_type(rs, "session.usage_checkpoint")[0]["data"]["modelCacheState"][0].update(modelId="claude-x"),
            "call-start-no-model": lambda rs: of_type(rs, "model.call_start")[0]["data"].pop("model"),
            "model-null": lambda rs: of_type(rs, "assistant.message")[0]["data"].update(model=None),
        }.items():
            with self.subTest(name):
                self.blocked(self.mutated(fn), "MODEL")

    # "Never any Claude": even a claude model that somebody added to the allowed list is refused.
    def test_never_claude_even_if_listed(self):
        m = json.loads(self.models.read_text())
        m["allowed_models"].append("claude-sonnet-5.5")
        self.models.write_text(json.dumps(m))
        rs = set_final(recs(), GOOD_FINAL)
        for t in ("session.auto_mode_resolved", "assistant.message", "model.call_start"):
            rs = replace_in(rs, t, "gpt-6-luna", "claude-sonnet-5.5")
        self.plan_fixture(rs)
        self.blocked(self.go(), "MODEL")

    def test_allowed_second_model_ok(self):
        rs = set_final(recs(), GOOD_FINAL)
        for t in ("session.auto_mode_resolved", "session.tools_updated", "user.message", "model.call_start",
                  "assistant.message", "tool.execution_start", "tool.execution_complete", "model.call_final_result",
                  "session.usage_checkpoint"):
            rs = replace_in(rs, t, "gpt-6-luna", "mai-code-1.1-flash")
        self.plan_fixture(rs)
        o = self.go()[1]
        self.assertEqual((o["status"], o["chosenModel"]), ("OK", "mai-code-1.1-flash"), o)

    # R1-53: no real mai-code-1.1-flash record exists. If its final answer has no "final_answer" phase, the run must be
    # BLOCKED and the reason must name the model and what was missing; no other message is read as the answer.
    def test_second_model_without_final_answer_phase_blocked_naming_model(self):
        rs = set_final(recs(), GOOD_FINAL)
        for t in ("session.auto_mode_resolved", "session.tools_updated", "user.message", "model.call_start",
                  "assistant.message", "tool.execution_start", "tool.execution_complete", "model.call_final_result",
                  "session.usage_checkpoint"):
            rs = replace_in(rs, t, "gpt-6-luna", "mai-code-1.1-flash")
        for r in rs:
            if r["type"] == "assistant.message":
                r["data"].pop("phase", None)
        self.plan_fixture(rs)
        o = self.blocked(self.go(), "mai-code-1.1-flash", "final_answer")
        self.assertIsNone(o["verdict"])

    # MVP "deny and available tools".
    def test_tools(self):
        self.blocked(self.mutated(lambda rs: of_type(rs, "tool.execution_start")[0]["data"].update(toolName="edit")), "edit")
        self.blocked(self.mutated(lambda rs: of_type(rs, "assistant.message")[0]["data"]["toolRequests"][0].update(name="shell")), "shell")
        self.blocked(self.mutated(lambda rs: of_type(rs, "assistant.message")[0]["data"]["toolRequests"][0].pop("name")), "None")

    # "using specified skills every time" (and round 3: the skill call must have succeeded).
    def test_skill_used_missing_failed(self):
        self.assertEqual(self.go()[1]["status"], "OK")
        o = self.blocked(self.mutated(lambda rs: [r["data"]["arguments"].update(skill="other") for r in of_type(rs, "tool.execution_start") if r["data"]["toolName"] == "skill"]), "never called")
        self.assertEqual(o["attempts"], 2)  # skill not used is transient: one rerun
        completes = lambda rs: [r for r in of_type(rs, "tool.execution_complete") if r["data"]["toolCallId"] == of_type(rs, "tool.execution_start")[0]["data"]["toolCallId"]]
        self.blocked(self.mutated(lambda rs: completes(rs)[0]["data"].update(success=False)), "did not succeed")
        self.blocked(self.mutated(lambda rs: [rs.remove(r) for r in completes(rs)]), "did not succeed")

    # "Accept all" (a clash with a personal skill counts as BLOCKED).
    def test_skill_clash(self):
        (self.home / ".agents" / "skills" / SKILL).mkdir()
        self.blocked(self.prepare(), "clash")
        (self.home / ".agents" / "skills" / SKILL).rmdir()
        (self.home / ".copilot" / "skills" / SKILL).mkdir()
        self.blocked(self.prepare(), "clash")

    def test_skill_unknown(self):
        self.blocked(self.prepare(skills=["not-a-skill"]), "not found")

    # MVP "output parses": the final answer rules.
    def test_final_answer(self):
        def two_finals(rs):
            m = copy.deepcopy([r for r in rs if r["type"] == "assistant.message" and r["data"].get("phase") == "final_answer"][0])
            rs.insert(len(rs) - 2, m)

        def after_final(rs):
            m = copy.deepcopy(of_type(rs, "assistant.message")[0])
            rs.insert(len(rs) - 2, m)
        cases = {
            "two-finals": two_finals,
            "message-after-final": after_final,
            "no-final": lambda rs: [r["data"].pop("phase") for r in rs if r["type"] == "assistant.message" and r["data"].get("phase")],
            "verdict-inside-text": lambda rs: set_final(rs, GOOD_FINAL.replace("VERDICT: FAIL", "so my VERDICT: FAIL stands")),
            "verdict-in-code-block": lambda rs: set_final(rs, GOOD_FINAL.replace("VERDICT: FAIL", "```\nVERDICT: FAIL")),
            "pass-and-fail-lines": lambda rs: set_final(rs, GOOD_FINAL + "\nVERDICT: PASS"),
            "verdict-not-last": lambda rs: set_final(rs, GOOD_FINAL + "\nThanks."),
            "lowercase-verdict": lambda rs: set_final(rs, GOOD_FINAL.replace("VERDICT: FAIL", "Verdict: fail")),
            "no-verdict": lambda rs: set_final(rs, GOOD_FINAL.replace("VERDICT: FAIL", "")),
            "content-list": lambda rs: [r["data"].update(content=["x"]) for r in rs if r["type"] == "assistant.message" and r["data"].get("phase")],
        }
        for name, fn in cases.items():
            with self.subTest(name):
                o = self.blocked(self.mutated(fn))
                self.assertEqual(o["attempts"], 2)  # no verdict is transient: one rerun, then BLOCKED with both records

    # "let nothing silently fail": junk lines and odd shapes are BLOCKED and never crash.
    def test_bad_json_and_odd_shapes(self):
        base = (self.root / "good.jsonl").read_text()
        for name, text in {"bad-json": base + "this is not json\n", "number": base + "5\n", "null": base + "null\n",
                           "list": base + "[1,2]\n", "no-type": base + '{"data": {}}\n',
                           "deep": base + "[" * 5000 + "]" * 5000 + "\n"}.items():
            with self.subTest(name):
                (self.root / "odd.jsonl").write_text(text)
                self.set_plan([{"fixture": str(self.root / "odd.jsonl")}])
                o = self.blocked(self.go())
                self.assertEqual(o["attempts"], 2)
        shapes = {"data-is-list": lambda rs: of_type(rs, "assistant.message")[0].update(data=[1]),
                  "toolRequests-string": lambda rs: of_type(rs, "assistant.message")[0]["data"].update(toolRequests="x"),
                  "usage-is-string": lambda rs: of_type(rs, "result")[0].update(usage="x"),
                  "arguments-list": lambda rs: of_type(rs, "tool.execution_start")[0]["data"].update(arguments=[1])}
        for name, fn in shapes.items():
            with self.subTest(name):
                self.blocked(self.mutated(fn))

    # (mine) blank lines between records must not cause a false block.
    def test_blank_lines_ok(self):
        text = "\n\n".join((self.root / "good.jsonl").read_text().splitlines()) + "\n\n"
        (self.root / "blank.jsonl").write_text(text)
        self.set_plan([{"fixture": str(self.root / "blank.jsonl")}])
        self.assertEqual(self.go()[1]["status"], "OK")

    # "Accept all" limits: over the limit, no checkpoint, no premiumRequests (round 3: required).
    def test_over_limit_no_checkpoint_no_premium(self):
        def over(rs):
            of_type(rs, "result")[0]["usage"]["premiumRequests"] = 500
        o = self.blocked(self.mutated(over), "over the small limit")
        self.assertEqual(o["attempts"], 1)  # a limit fault is never rerun
        self.blocked(self.mutated(lambda rs: of_type(rs, "session.usage_checkpoint")[0]["data"].update(totalPremiumRequests=500)), "over")
        self.blocked(self.mutated(lambda rs: [rs.remove(r) for r in of_type(rs, "session.usage_checkpoint")]), "usage_checkpoint")
        self.blocked(self.mutated(lambda rs: of_type(rs, "result")[0]["usage"].pop("premiumRequests")), "premiumRequests")
        self.blocked(self.mutated(lambda rs: of_type(rs, "session.usage_checkpoint")[0]["data"].pop("totalPremiumRequests")), "totalPremiumRequests")
        self.blocked(self.mutated(lambda rs: of_type(rs, "result")[0]["usage"].update(premiumRequests=True)), "premiumRequests")


class ContractTests(Base):
    # Jackson's gap (contract brief): the prompt holds his request verbatim and every criterion, after fixed text.
    def test_prompt_has_request_verbatim_and_criteria(self):
        self.assertEqual(self.go()[1]["status"], "OK")
        argv = self.calls()[0]["argv"]
        prompt = argv[argv.index("-p") + 1]
        self.assertTrue(prompt.startswith("Review task. "))
        self.assertIn("REQUEST START\n" + REQUEST.rstrip("\n") + "\nREQUEST END", prompt)
        self.assertIn("C1: " + CRITERIA[0], prompt)
        self.assertIn("C2: " + CRITERIA[1], prompt)
        self.assertIn("release-plan.md", prompt)
        self.assertIn(SKILL, prompt)
        self.assertEqual(argv.count("-p"), 1)

    def test_criteria_answers_are_recorded(self):
        o = self.go()[1]
        self.assertEqual({k: v["status"] for k, v in o["criteria"].items()}, {"C1": "MET", "C2": "NOT MET"})
        self.assertEqual(self.run_rows()[0]["attempts"][0]["criteria"]["C2"]["quote"], RULE2)

    # "a missing criterion => BLOCKED" (and the other ways to break the per-criterion answer).
    def test_criterion_faults(self):
        cases = {
            "missing-C2": GOOD_FINAL.replace(f'C2: NOT MET - "{RULE2}"\n', ""),
            "no-quote": GOOD_FINAL.replace(f'"{RULE1}"', ""),
            "empty-quote": GOOD_FINAL.replace(f'"{RULE1}"', '""'),
            "made-up-quote": GOOD_FINAL.replace(RULE1, "Releases go out on Fridays at midnight."),
            "unknown-C3": GOOD_FINAL.replace("\n\n**Blocking", f'\nC3: MET - "{RULE1}"\n\n**Blocking'),
            "C1-twice": GOOD_FINAL.replace("\n\n**Blocking", f'\nC1: MET - "{RULE1}"\n\n**Blocking'),
            "pass-with-not-met": GOOD_FINAL.replace("VERDICT: FAIL", "VERDICT: PASS"),
            "no-met-word": GOOD_FINAL.replace("C1: MET", "C1: OK"),
        }
        for name, final in cases.items():
            with self.subTest(name):
                rs = set_final(recs(), final)
                self.plan_fixture(rs)
                self.blocked(self.go(), "NO_VERDICT")

    def test_absent_quote_allowed_on_not_met_only(self):
        self.plan_fixture(set_final(recs(), GOOD_FINAL.replace(f'C2: NOT MET - "{RULE2}"', 'C2: NOT MET - "(absent)"')))
        self.assertEqual(self.go()[1]["status"], "OK")
        self.plan_fixture(set_final(recs(), GOOD_FINAL.replace(f'C1: MET - "{RULE1}"', 'C1: MET - "(absent)"')))
        self.blocked(self.go(), "not in the sent files")

    def test_pass_when_all_met(self):
        final = GOOD_FINAL.replace("NOT MET", "MET").replace("VERDICT: FAIL", "VERDICT: PASS")
        self.plan_fixture(set_final(recs(), final))
        o = self.go()[1]
        self.assertEqual((o["status"], o["verdict"]), ("OK", "PASS"))

    def test_prepare_needs_criteria_and_request(self):
        (self.targets / "criteria.md").write_text("\n\n  \n")
        self.blocked(self.prepare(), "empty")
        (self.targets / "criteria.md").write_text("\n".join(CRITERIA))
        (self.targets / "request.md").write_text("")
        self.blocked(self.prepare(), "empty")
        self.blocked(self.prepare(request=str(self.targets / "missing.md")), "not a regular file")


class QuoteRuleTests(unittest.TestCase):
    """R1-51: a quote must be long enough to prove something, and is read whole even with inner double quotes."""
    FILE = 'const msg = "hello world"; // prints a greeting line, ok'

    def parse(self, line):
        final = line + "\n\nVERDICT: PASS"
        return cc.parse_final_answer(final, ["C1"], cc.norm(self.FILE))

    def test_one_word_quote_is_refused(self):
        _, results, problems = self.parse('C1: MET - "ok"')
        self.assertEqual(results, {})
        self.assertTrue(any("too short" in p for p in problems), problems)

    def test_quote_with_inner_double_quotes_is_read_whole(self):
        whole = self.FILE
        _, results, problems = self.parse(f'C1: MET - "{whole}"')
        self.assertEqual(problems, [])
        self.assertEqual(results["C1"]["quote"], whole)


class RecoveryTests(Base):
    def calls_made(self):
        return len(self.calls())

    # Jackson's BLOCK recovery ask: transient faults get one automatic rerun with the same inputs.
    def test_transient_then_ok(self):
        bad = set_final(recs(), GOOD_FINAL.replace("VERDICT: FAIL", ""))
        self.set_plan([{"fixture": str(self.fixture(bad, "bad.jsonl"))}, {"fixture": str(self.good)}])
        o = self.go()[1]
        self.assertEqual((o["status"], o["attempts"], self.calls_made()), ("OK", 2, 2))
        self.assertEqual(self.calls()[0]["argv"], self.calls()[1]["argv"])  # same inputs
        row = self.run_rows()[0]
        self.assertEqual(len(row["attempts"]), 2)
        self.assertTrue(row["attempts"][0]["reasons"])
        self.assertFalse(row["attempts"][1]["reasons"])

    def test_each_transient_kind_reruns_once_then_blocked_with_both_records(self):
        crash = {"rc": 1}
        parse = {"fixture": self.fixture(recs(), "junk.jsonl")}
        (self.root / "junk.jsonl").write_text("not json\n")
        noverdict = {"fixture": self.fixture(set_final(recs(), "no verdict here"), "nv.jsonl")}
        rs = set_final(recs(), GOOD_FINAL)
        for r in of_type(rs, "tool.execution_start"):
            if r["data"]["toolName"] == "skill":
                r["data"]["arguments"]["skill"] = "zzz"
        noskill = {"fixture": self.fixture(rs, "ns.jsonl")}
        for name, call in {"crash": crash, "parse": parse, "no-verdict": noverdict, "skill-not-used": noskill}.items():
            with self.subTest(name):
                (self.fake_dir / "count.txt").unlink(missing_ok=True)
                call = {**call, "fixture": str(call["fixture"])} if "fixture" in call else call
                self.set_plan([call])
                before = len(self.run_rows())
                o = self.blocked(self.go())
                self.assertEqual(o["attempts"], 2)
                self.assertEqual(int((self.fake_dir / "count.txt").read_text()), 2)
                row = self.run_rows()[before]
                self.assertEqual(len(row["attempts"]), 2)
                self.assertTrue(all(a["reasons"] for a in row["attempts"]))

    def test_model_edit_limit_never_rerun(self):
        for name, fn in {
            "model": lambda rs: of_type(rs, "session.auto_mode_resolved")[0]["data"].update(chosenModel="claude-x"),
            "edit": lambda rs: of_type(rs, "result")[0]["usage"]["codeChanges"].update(linesAdded=2),
            "limit": lambda rs: of_type(rs, "result")[0]["usage"].update(premiumRequests=99),
        }.items():
            with self.subTest(name):
                (self.fake_dir / "count.txt").unlink(missing_ok=True)
                o = self.mutated(fn)[1]
                self.assertEqual(o["attempts"], 1)
                self.assertEqual(int((self.fake_dir / "count.txt").read_text()), 1)

    def test_mixed_transient_and_model_is_not_rerun(self):
        def both(rs):
            of_type(rs, "session.auto_mode_resolved")[0]["data"].update(chosenModel="claude-x")
            set_final(rs, "no verdict")
        o = self.mutated(both)[1]
        self.assertEqual((o["status"], o["attempts"]), ("BLOCKED", 1))

    # Edge: the rerun must use the same fingerprinted files; a file that changed between attempts stops the rerun.
    def test_file_changes_between_attempts(self):
        bad = set_final(recs(), "no verdict")
        self.set_plan([{"fixture": str(self.fixture(bad, "bad.jsonl"))}])
        code, p = self.prepare()
        orig = cc.run_process

        def tamper(*a, **k):
            r = orig(*a, **k)
            (self.targets / "release-plan.md").write_text("changed")
            return r
        self.patch(cc, run_process=tamper)
        o = self.blocked(self.run_id(p["run_id"]), "changed during the run")
        self.assertEqual(o["attempts"], 1)


    # R1-46 (Jackson: "so that agents are not failing in silence"): every paid Copilot attempt stays in the run log.
    def _transient_first(self):
        bad = set_final(recs(), "no verdict")
        self.set_plan([{"fixture": str(self.fixture(bad, "bad.jsonl"))}])
        return self.prepare()[1]["run_id"]

    def test_r1_46_blocked_making_folder_on_attempt_2_keeps_attempt_1(self):
        rid = self._transient_first()
        orig, count = cc.make_workdir, [0]

        def second_fails(*a, **k):
            count[0] += 1
            if count[0] == 2:
                raise cc.Blocked("ISOLATION", "cannot make the work folder")
            return orig(*a, **k)
        self.patch(cc, make_workdir=second_fails)
        o = self.blocked(self.run_id(rid), "cannot make the work folder")
        row = self.run_rows()[0]
        self.assertEqual(len(row["attempts"]), 1)
        self.assertTrue(row["attempts"][0]["reasons"])
        self.assertIn("automatic rerun was already used", row["next"])

    def test_r1_46_blocked_writing_output_on_attempt_2_logs_both_attempts(self):
        rid = self._transient_first()
        orig, count = cc.run_process, [0]

        def second_unwritable(*a, **k):
            r = orig(*a, **k)
            count[0] += 1
            if count[0] == 2:
                (cc.runs_dir() / rid / "attempt-2" / "output.jsonl").mkdir()  # makes the write fail
            return r
        self.patch(cc, run_process=second_unwritable)
        o = self.blocked(self.run_id(rid), "cannot save the run record")
        self.assertEqual(o["attempts"], 2)
        self.assertEqual(len(self.run_rows()[0]["attempts"]), 2)

    def test_r1_46_changed_during_run_keeps_attempt_1_reasons(self):
        rid = self._transient_first()
        orig = cc.run_process

        def tamper(*a, **k):
            r = orig(*a, **k)
            (self.targets / "release-plan.md").write_text("changed")
            return r
        self.patch(cc, run_process=tamper)
        o = self.blocked(self.run_id(rid), "changed during the run", "NO_VERDICT")
        row = self.run_rows()[0]
        self.assertEqual(len(row["attempts"]), 1)
        self.assertIn("automatic rerun was already used", row["next"])


class YesTests(Base):
    auto_yes = False

    def write_words(self, manifest_time, items):
        t0 = cc.parse_time(manifest_time)
        out = [{"timestamp": (t0 + datetime.timedelta(seconds=s)).strftime("%Y-%m-%dT%H:%M:%S.%fZ"), "text": tx}
               for s, tx in items]
        pathlib.Path(self.env["FAKE_HIS_WORDS"]).write_text(json.dumps(out))
        return out

    def prep_work(self, **kw):
        code, p = self.prepare(test=False, **kw)
        self.assertEqual(code, 0, p)
        self.assertTrue(p["needs_yes"])
        return p

    def manifest_time(self, p):
        return json.loads(pathlib.Path(p["manifest"]).read_text())["time"]

    # Jackson 2026-11-05 (R1-69): "Notes need yes". Targets and both notes all inside the examples folder still need his yes.
    def test_notes_in_examples_folder_still_need_yes(self):
        code, p = self.prepare(test=True)
        self.assertEqual(code, 0, p)
        self.assertTrue(p["needs_yes"])
        self.blocked(self.run_id(p["run_id"]), "YES")
        self.assertEqual(self.calls(), [])

    # "Show list, match fresh reply": work text with no reply at all.
    def test_work_no_yes(self):
        p = self.prep_work()
        self.assertIn("work text", p["yes_rule"])
        self.blocked(self.run_id(p["run_id"]), "YES")
        self.assertEqual(self.calls(), [])

    def test_work_with_fresh_yes_and_harvest_flags(self):
        p = self.prep_work()
        self.write_words(self.manifest_time(p), [(5, "Yes " + p["run_id"][-8:])])
        code, o = self.run_id(p["run_id"])
        self.assertEqual(o["status"], "OK", o)
        self.assertEqual(json.loads((self.fake_dir / "harvest-args.json").read_text())[1:], ["--keep-repeats", "--full-times", "--json"])
        self.assertEqual(self.run_rows()[0]["yes"]["text"], "Yes " + p["run_id"][-8:])
        self.assertTrue(str(self.J / "sq-private") in json.loads((self.fake_dir / "harvest-args.json").read_text())[0])

    # Finding R1-50: a yes counts only as "yes" + one space + the run code (last 8 characters of the run id).
    def manifest_yes_rule(self, p):
        return json.loads(pathlib.Path(p["manifest"]).read_text())["yes_rule"]

    def test_run_code_shown_by_prepare(self):
        p = self.prep_work()
        code = p["run_id"][-8:]
        self.assertIn(code, p["yes_rule"])
        self.assertEqual(self.manifest_yes_rule(p), p["yes_rule"])
        self.assertTrue(any(code in line for line in p["files"]), p["files"])

    def test_plain_yes_refused(self):
        p = self.prep_work()
        self.write_words(self.manifest_time(p), [(5, "yes"), (6, "Yes."), (7, "yes please")])
        self.blocked(self.run_id(p["run_id"]), "YES")
        self.assertEqual(self.calls(), [])

    def test_yes_with_right_code_accepted(self):
        for i, tail in enumerate(("", ".", "")):
            with self.subTest(i=i):
                p = self.prep_work()
                code = p["run_id"][-8:]
                text = ("yes " + code + tail) if i < 2 else ("  YES " + code.upper() + "  ")
                self.write_words(self.manifest_time(p), [(5, text)])
                self.assertEqual(self.run_id(p["run_id"])[1]["status"], "OK")

    def test_yes_with_other_code_refused(self):
        p1, p2 = self.prep_work(), self.prep_work()
        self.assertNotEqual(p1["run_id"][-8:], p2["run_id"][-8:])
        self.write_words(self.manifest_time(p2), [(5, "yes " + p1["run_id"][-8:])])
        self.blocked(self.run_id(p2["run_id"]), "YES")

    def test_yes_with_right_code_plus_extra_words_refused(self):
        p = self.prep_work()
        code = p["run_id"][-8:]
        bad = ["yes " + code + ", but don't send it", "yes  " + code, "yes, " + code, "yes " + code + " now",
               "do not: yes " + code, code, "yes " + code + ".."]
        self.write_words(self.manifest_time(p), [(5 + i, t) for i, t in enumerate(bad)])
        self.blocked(self.run_id(p["run_id"]), "YES")

    def test_code_yes_cannot_be_used_twice(self):
        p = self.prep_work()
        code = p["run_id"][-8:]
        self.write_words(self.manifest_time(p), [(5, "yes " + code)])
        self.assertEqual(self.run_id(p["run_id"])[1]["status"], "OK")
        self.blocked(self.run_id(p["run_id"]), "already started")

    def test_work_old_yes(self):
        p = self.prep_work()
        self.write_words(self.manifest_time(p), [(-5, "yes " + p["run_id"][-8:]), (-3600, "yes " + p["run_id"][-8:])])
        self.blocked(self.run_id(p["run_id"]), "YES")

    # Round 3 finding 3: a reply 1 second after the manifest counts, 1 second before does not (times are full).
    def test_same_minute_ordering(self):
        p = self.prep_work()
        self.write_words(self.manifest_time(p), [(-1, "yes " + p["run_id"][-8:])])
        self.blocked(self.run_id(p["run_id"]), "YES")
        p2 = self.prep_work()
        self.write_words(self.manifest_time(p2), [(1, "yes " + p2["run_id"][-8:])])
        self.assertEqual(self.run_id(p2["run_id"])[1]["status"], "OK")

    def test_work_not_a_yes(self):
        for text in ("no", "yesterday I looked at it", "Do not run yes", "maybe yes", ""):
            with self.subTest(text=text):
                p = self.prep_work()
                self.write_words(self.manifest_time(p), [(5, text + " " + p["run_id"][-8:])])
                self.blocked(self.run_id(p["run_id"]), "YES")

    def test_yes_variants(self):
        for i, text in enumerate(("yes {c}", "  YES {c}  ", "Yes {c}.", "YES {C}")):
            with self.subTest(text=text):
                p = self.prep_work()
                c = p["run_id"][-8:]
                self.write_words(self.manifest_time(p), [(5, text.format(c=c, C=c.upper()))])
                self.assertEqual(self.run_id(p["run_id"])[1]["status"], "OK")

    # Round 3 finding 2: a repeated "yes" is kept by the harvest (--keep-repeats), so a later fresh "yes" is its own
    # message; but one message cannot approve two runs.
    def test_work_replayed_yes(self):
        p1, p2 = self.prep_work(), self.prep_work()
        self.write_words(self.manifest_time(p2), [(5, "yes " + p1["run_id"][-8:])])
        self.assertEqual(self.run_id(p1["run_id"])[1]["status"], "OK")
        self.blocked(self.run_id(p2["run_id"]), "YES")
        # a second, later, whole message with the same words is a new yes
        t = self.manifest_time(p2)
        self.write_words(t, [(5, "yes " + p1["run_id"][-8:]), (60, "yes " + p2["run_id"][-8:])])
        self.assertEqual(self.run_id(p2["run_id"])[1]["status"], "OK")
        used = [r["yes"] for r in self.log_rows() if isinstance(r.get("yes"), dict)]
        self.assertEqual(len({(y["time"], y["text"]) for y in used}), 2)

    def test_same_manifest_cannot_run_twice(self):
        p = self.prep_work()
        self.write_words(self.manifest_time(p), [(5, "yes " + p["run_id"][-8:]), (9, "yes " + p["run_id"][-8:])])
        self.assertEqual(self.run_id(p["run_id"])[1]["status"], "OK")
        self.blocked(self.run_id(p["run_id"]), "already started")
        code, p2 = self.prepare()
        self.write_words(self.manifest_time(p2), [(5, "yes " + p2["run_id"][-8:])])
        self.assertEqual(self.run_id(p2["run_id"])[1]["status"], "OK")
        self.blocked(self.run_id(p2["run_id"]), "already started")

    # Round 3 finding 2 again: fail closed when the harvest tool has not got the new flags.
    def test_harvest_without_flags_blocks_clearly(self):
        self.write_exe(self.harvest, self.harvest_src(flags=False))
        p = self.prep_work()
        self.write_words(self.manifest_time(p), [(5, "yes " + p["run_id"][-8:])])
        self.blocked(self.run_id(p["run_id"]), "YES", "--keep-repeats", "--full-times", "--json")
        self.assertEqual(self.calls(), [])

    def test_harvest_failure_and_bad_output_block(self):
        p = self.prep_work()
        self.write_exe(self.harvest, "# --keep-repeats --full-times --json\nimport sys\nsys.exit(3)\n")
        self.blocked(self.run_id(p["run_id"]), "harvest exited 3")
        p = self.prep_work()
        self.write_exe(self.harvest, "# --keep-repeats --full-times --json\nimport sys\nopen(sys.argv[1],'w').write('not json')\n")
        self.blocked(self.run_id(p["run_id"]), "YES")

    def test_harvest_other_shapes(self):
        p = self.prep_work()
        t0 = cc.parse_time(self.manifest_time(p)) + datetime.timedelta(seconds=5)
        rows = [[t0.isoformat(), "src", "yes " + p["run_id"][-8:]]]
        pathlib.Path(self.env["FAKE_HIS_WORDS"]).write_text(json.dumps(rows))
        self.assertEqual(self.run_id(p["run_id"])[1]["status"], "OK")

    # harvest_his_words.py --json writes one object per line: {ts, text, session}.
    def test_harvest_json_lines_format(self):
        p = self.prep_work()
        t0 = cc.parse_time(self.manifest_time(p))
        lines = [json.dumps({"ts": "", "text": "yes", "session": "s0"}),
                 json.dumps({"ts": (t0 + datetime.timedelta(seconds=3)).strftime("%Y-%m-%dT%H:%M:%S.%fZ"), "text": "yes " + p["run_id"][-8:], "session": "s1"})]
        pathlib.Path(self.env["FAKE_HIS_WORDS"]).write_text("\n".join(lines) + "\n")
        self.assertEqual(self.run_id(p["run_id"])[1]["status"], "OK")
        self.assertEqual(self.run_rows()[0]["yes"]["text"], "yes " + p["run_id"][-8:])

    # Same words, a file edited after the manifest (and after the yes).
    def test_changed_after_yes(self):
        p = self.prep_work()
        self.write_words(self.manifest_time(p), [(5, "yes " + p["run_id"][-8:])])
        (self.work / "code.py").write_text("edited after the yes")
        o = self.blocked(self.run_id(p["run_id"]), "MANIFEST", "code.py")
        self.assertNotIn("during the run", " ".join(o["reasons"]))  # caught at the start, by the fingerprint re-check
        self.assertEqual(self.calls(), [])

    # Round 3 finding 4: the manifest is an editable file; its hash and time are logged at prepare and re-checked.
    def test_manifest_tamper(self):
        p = self.prep_work()
        self.write_words(self.manifest_time(p), [(5, "yes " + p["run_id"][-8:])])
        path = pathlib.Path(p["manifest"])
        original = path.read_text()
        m = json.loads(original)
        m["yes_rule"] = "none needed: every file is a test file"
        path.write_text(json.dumps(m, indent=2) + "\n")
        self.blocked(self.run_id(p["run_id"]), "changed after prepare")
        m = json.loads(original)
        m["time"] = "2020-01-01T00:00:00.000000Z"  # backdated, so an old yes would look fresh
        path.write_text(json.dumps(m, indent=2) + "\n")
        self.blocked(self.run_id(p["run_id"]), "changed after prepare")
        path.write_text(original)
        self.assertEqual(self.run_id(p["run_id"])[1]["status"], "OK")

    def test_manifest_without_prepare_line(self):
        p = self.prep_work()
        self.write_words(self.manifest_time(p), [(5, "yes " + p["run_id"][-8:])])
        logp = self.J / "checks" / "copilot-runs.jsonl"
        logp.write_text("")
        self.blocked(self.run_id(p["run_id"]), "prepare lines")
        self.blocked(self.run_id("not-a-run-id"), "not a run id")
        self.blocked(self.run_id("2026-11-05-deadbeef"), "cannot read manifest")

    # Round 3 finding 4: test-or-work is recomputed at run from real paths. A test file swapped for a link to a work
    # file with the same bytes keeps its fingerprint but is work now.
    def test_status_recomputed_at_run(self):
        code, p = self.prepare()
        self.assertTrue(p["needs_yes"])
        plan = self.targets / "release-plan.md"
        plan.unlink()
        plan.symlink_to(self.work / "code.py")  # same bytes (setUp), so the fingerprint still matches
        self.blocked(self.run_id(p["run_id"]), "YES")  # run recomputes the same way: still needs his yes
        self.assertEqual(self.calls(), [])

    def test_manifest_claiming_no_yes_needed_is_not_trusted(self):
        p = self.prep_work()
        path = pathlib.Path(p["manifest"])
        m = json.loads(path.read_text())
        m["test_only_when_prepared"] = True
        path.write_text(json.dumps(m))
        self.blocked(self.run_id(p["run_id"]), "changed after prepare")

    # "no, test files are fine." only for the real test folders: link out, ../ path, targets-evil/ sibling.
    def test_escapes_are_work_text(self):
        outside = self.work / "code.py"
        link = self.targets / "link.md"
        link.symlink_to(outside)
        evil = self.T / "tests" / "targets-evil"
        evil.mkdir()
        (evil / "x.md").write_text("x")
        for name, target in {"link-out": str(link), "dotdot": os.path.join(str(self.targets), os.path.relpath(self.work / "code.py", self.targets)),
                             "targets-evil": str(evil / "x.md")}.items():
            with self.subTest(name):
                code, p = self.prepare(targets=[target])
                self.assertEqual(code, 0, p)
                self.assertTrue(p["needs_yes"], name)
        # a request file outside the test folders also makes the whole run work text
        code, p = self.prepare(request=str(self.work / "request.md"))
        self.assertTrue(p["needs_yes"])

    # Jackson 2026-11-05 (R1-14): "Examples only"; the calibration folder is dropped, so its files are work text.
    def test_calibration_folder_is_not_a_test_folder(self):
        cal = self.B / "tests" / "calibration"
        cal.mkdir(parents=True)
        for n, t in (("a.md", plan_text()), ("request.md", REQUEST), ("criteria.md", "\n".join(CRITERIA))):
            (cal / n).write_text(t)
        code, p = self.prepare(targets=[str(cal / "a.md")], request=str(cal / "request.md"), criteria=str(cal / "criteria.md"))
        self.assertTrue(p["needs_yes"])

    def test_dup_names_and_folder_target(self):
        other = self.work / "sub"
        other.mkdir()
        (other / "code.py").write_text("x")
        self.blocked(self.prepare(targets=[str(self.work / "code.py"), str(other / "code.py")], test=False), "base name")
        self.blocked(self.prepare(targets=[str(other)], test=False), "not a regular file")
        self.blocked(self.prepare(targets=[str(self.work / "missing")], test=False), "not a regular file")


class LogTests(Base):
    # MVP "appends to the run log": every field Jackson's plan lists.
    def test_log_contents(self):
        code, o = self.go()
        rows = self.log_rows()
        kinds = [r["kind"] for r in rows]
        self.assertEqual(kinds, ["prepare", "claim", "run"])
        run = rows[2]
        for k in ("run_id", "files", "skills", "size", "tier", "attempts", "yes", "status", "reasons", "verdict",
                  "chosenModel", "premiumRequests", "time"):
            self.assertIn(k, run)
        a = run["attempts"][0]
        for k in ("process_exit", "models", "tools", "changes", "verdict", "premiumRequests", "reasons", "criteria"):
            self.assertIn(k, a)
        self.assertEqual((run["status"], run["tier"], a["models"], a["tools"]), ("OK", "efficiency", ["gpt-6-luna"], ["glob", "skill", "view"]))
        self.assertEqual(run["files"][0]["sha256"], cc.sha256_file(self.targets / "release-plan.md"))
        self.assertEqual(rows[0]["manifest_sha256"], cc.hashlib.sha256(pathlib.Path(rows[0]["manifest_path"]).read_bytes()).hexdigest())
        saved = self.J / "checks" / "copilot-runs" / o["run_id"] / "attempt-1"
        self.assertTrue((saved / "output.jsonl").is_file() and (saved / "stderr.txt").is_file())

    def test_blocked_run_is_logged_too(self):
        self.set_plan([{"fixture": str(self.good), "rc": 1}])
        code, o = self.go()
        self.assertEqual(self.run_rows()[0]["status"], "BLOCKED")

    def test_log_lock_two_writers(self):
        big = "x" * 20000
        errs = []

        def writer(n):
            try:
                for i in range(25):
                    cc.log_append({"kind": "t", "w": n, "i": i, "pad": big})
            except Exception as e:  # noqa
                errs.append(e)
        ts = [threading.Thread(target=writer, args=(n,)) for n in range(4)]
        [t.start() for t in ts]
        [t.join() for t in ts]
        self.assertEqual(errs, [])
        lines = (self.J / "checks" / "copilot-runs.jsonl").read_text().splitlines()
        self.assertEqual(len(lines), 100)
        self.assertTrue(all(json.loads(x)["pad"] == big for x in lines))

    def test_log_lock_two_processes(self):
        import subprocess
        script = ("import importlib.util,sys,pathlib\n"
                  f"s=importlib.util.spec_from_file_location('c',{str(HERE / 'copilot_check.py')!r});c=importlib.util.module_from_spec(s);s.loader.exec_module(c)\n"
                  f"c.J=pathlib.Path({str(self.J)!r})\n"
                  "for i in range(30): c.log_append({'kind':'p','pid':sys.argv[1],'i':i,'pad':'y'*30000})\n")
        ps = [subprocess.Popen([sys.executable, "-I", "-c", script, str(n)]) for n in range(2)]
        self.assertEqual([p.wait() for p in ps], [0, 0])
        lines = (self.J / "checks" / "copilot-runs.jsonl").read_text().splitlines()
        self.assertEqual(len(lines), 60)
        [json.loads(x) for x in lines]

    # MVP "appends to the run log": a folder that is not writable gives BLOCKED, not a quiet pass.
    def test_log_fail_at_prepare_and_run(self):
        code, p = self.prepare()
        checks = self.J / "checks"
        os.chmod(checks, 0o500)
        self.addCleanup(os.chmod, checks, 0o700)
        os.chmod(checks / "copilot-runs.jsonl", 0o400)
        self.addCleanup(os.chmod, checks / "copilot-runs.jsonl", 0o600)
        self.blocked(self.run_id(p["run_id"]), "LOG")
        self.blocked(self.prepare(), "LOG", )

    def test_corrupt_log_line_blocks(self):
        code, p = self.prepare()
        with open(self.J / "checks" / "copilot-runs.jsonl", "a") as f:
            f.write("garbage\n")
        self.blocked(self.run_id(p["run_id"]), "not JSON")

    # The train ledger (another builder): written when --train-run is given; its failure is BLOCKED. The lead's change
    # (Jackson: "Add next-step field"): `record` gets a non-empty --next; the ledger refuses BLOCKED and FAIL without it.
    def ledger_script(self):
        self.write_exe(self.ledger, "import sys,os,json\n"
                       "open(os.environ['FAKE_DIR']+'/ledger.jsonl','a').write(json.dumps(sys.argv[1:])+'\\n')\n"
                       "a=sys.argv[1:]\n"
                       "st=a[a.index('--status')+1]\n"
                       "nx=a[a.index('--next')+1] if '--next' in a else ''\n"
                       "sys.exit(1 if st in ('BLOCKED','FAIL','REPLAN') and not nx.strip() else 0)\n")

    def ledger_rows(self):
        return [json.loads(x) for x in (self.fake_dir / "ledger.jsonl").read_text().splitlines()]

    def arg(self, args, flag):
        return args[args.index(flag) + 1]

    def test_train_ledger_record_fail_blocked_ok_each_carry_next(self):
        self.ledger_script()
        # Copilot says FAIL (a good run): status FAIL, next step = sent to Jackson
        code, p = self.prepare()
        code, o = self.run_id(p["run_id"], "--train-run", "2026-11-05-abcd1234")
        self.assertEqual(o["status"], "OK", o)
        a = self.ledger_rows()[-1]
        self.assertEqual(a[0], "record")
        self.assertEqual((self.arg(a, "--station"), self.arg(a, "--run"), self.arg(a, "--status")),
                         ("copilot-check", "2026-11-05-abcd1234", "FAIL"))
        self.assertIn("sent to Jackson", self.arg(a, "--next"))
        # a PASS run: status OK, next is "none: passed"
        self.plan_fixture(set_final(recs(), GOOD_FINAL.replace("NOT MET", "MET").replace("VERDICT: FAIL", "VERDICT: PASS")))
        code, p = self.prepare()
        self.assertEqual(self.run_id(p["run_id"], "--train-run", "r")[1]["status"], "OK")
        a = self.ledger_rows()[-1]
        self.assertEqual((self.arg(a, "--status"), self.arg(a, "--next")), ("OK", "none: passed"))
        # a BLOCKED run (process exit 1, rerun used): status BLOCKED, next goes to Jackson
        self.set_plan([{"fixture": str(self.good), "rc": 1}])
        code, p = self.prepare()
        code, o = self.run_id(p["run_id"], "--train-run", "r")
        self.assertEqual((code, o["status"]), (1, "BLOCKED"))
        a = self.ledger_rows()[-1]
        self.assertEqual(self.arg(a, "--status"), "BLOCKED")
        self.assertTrue(self.arg(a, "--next").strip())
        self.assertIn("Jackson", self.arg(a, "--next"))
        self.assertIn("rerun", self.arg(a, "--next"))
        # and the run log line carries the same next step
        self.assertTrue(all(r.get("next", "").strip() for r in self.run_rows()))

    def test_train_ledger_refusal_is_blocked(self):
        self.write_exe(self.ledger, "import sys\nsys.exit(4)\n")
        code, p = self.prepare()
        self.blocked(self.run_id(p["run_id"], "--train-run", "2026-11-05-abcd1234"), "ledger")
        self.ledger.unlink()
        code, p = self.prepare()
        self.blocked(self.run_id(p["run_id"], "--train-run", "x"), "does not exist")

    def test_unexpected_crash_in_run_still_leaves_log_and_ledger_rows(self):
        # R1-44; Jackson: "so that agents are not failing in silence". Source: self-review finding R1-44.
        self.ledger_script()
        code, p = self.prepare()

        def boom(*a, **k):
            raise RuntimeError("unexpected crash")
        self.patch(cc, execute=boom)
        code, o = self.run_id(p["run_id"], "--train-run", "r")
        self.assertEqual((code, o["status"]), (1, "BLOCKED"), o)
        self.assertIn("INTERNAL", " | ".join(o["reasons"]))
        rows = self.run_rows()
        self.assertEqual(len(rows), 1, rows)
        self.assertEqual(rows[0]["status"], "BLOCKED")
        self.assertTrue(rows[0]["next"].strip())
        a = self.ledger_rows()[-1]
        self.assertEqual((self.arg(a, "--station"), self.arg(a, "--status")), ("copilot-check", "BLOCKED"))
        self.assertTrue(self.arg(a, "--next").strip())

    def test_ledger_write_fails_final_run_log_row_says_blocked(self):
        # R1-45; Jackson: "so that agents are not failing in silence". A passed run whose ledger write fails.
        self.write_exe(self.ledger, "import sys\nsys.exit(4)\n")
        self.plan_fixture(set_final(recs(), GOOD_FINAL.replace("NOT MET", "MET").replace("VERDICT: FAIL", "VERDICT: PASS")))
        code, p = self.prepare()
        code, o = self.run_id(p["run_id"], "--train-run", "r")
        self.assertEqual((code, o["status"]), (1, "BLOCKED"), o)
        last = self.run_rows()[-1]
        self.assertEqual(last["status"], "BLOCKED", last)
        self.assertTrue(last["next"].strip(), last)
        self.assertIn("ledger", " | ".join(last["reasons"]))

    def test_failing_write_inside_blocked_handler_still_prints_blocked_answer(self):
        # R1-45 related note: the Blocked handler's log write must not escape as a traceback.
        def stopped(args):
            raise cc.Blocked("MANIFEST", "stopped early")

        def broken(entry):
            raise RuntimeError("log write broke")
        self.patch(cc, cmd_run=stopped, log_append=broken)
        code, o = self.call_main(["run", "--manifest", "m"])
        self.assertEqual((code, o["status"]), (1, "BLOCKED"), o)
        text = " | ".join(o["reasons"])
        self.assertIn("stopped early", text)
        self.assertIn("log write broke", text)

    # Jackson: one run number ties the review, the Copilot review and the approval together, so every printed answer of
    # `run` must say which train run it belongs to (the one given, or null).
    def test_answer_names_its_train_run_ok_blocked_and_none(self):
        self.ledger_script()
        code, p = self.prepare()
        code, o = self.run_id(p["run_id"], "--train-run", "2026-11-05-abcd1234")
        self.assertEqual((o["status"], o["train_run"]), ("OK", "2026-11-05-abcd1234"), o)
        self.set_plan([{"fixture": str(self.good), "rc": 1}])
        code, p = self.prepare()
        code, o = self.run_id(p["run_id"], "--train-run", "2026-11-05-ffff0000")
        self.assertEqual((o["status"], o["train_run"]), ("BLOCKED", "2026-11-05-ffff0000"), o)
        code, o = self.run_id("no-such-manifest", "--train-run", "2026-11-05-eeee1111")
        self.assertEqual((o["status"], o["train_run"]), ("BLOCKED", "2026-11-05-eeee1111"), o)
        code, p = self.prepare()
        code, o = self.run_id(p["run_id"])
        self.assertIn("train_run", o)
        self.assertIsNone(o["train_run"])

    def test_models_file_malformed_blocks(self):
        self.models.write_text("{not json")
        self.blocked(self.prepare(), "malformed")


if __name__ == "__main__":
    unittest.main(verbosity=1)
