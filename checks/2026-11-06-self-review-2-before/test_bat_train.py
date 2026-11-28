"""End-to-end test of bat-code-review-workflow's path, with stand-in results for the two stations that need a live helper
(the tree-shake run and the real Copilot call). Run: python3 -I tools/test_bat_train.py

Each test names the ask it proves (Jackson, 2026-11-05):
  "3 rounds, then re-plan once" / "Code blocks it"; review, then the outside review, "then it comes to me for approval";
  "trace it back to the session, to the agent, to the project"; "Add next-step field".
Review fingerprint (finding R1-3, first half): the review row keeps a fingerprint of the files the review saw, and the
fingerprint depends on file bytes and names inside the folder, not on where the folder sits.
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

TOOLS = pathlib.Path(__file__).resolve().parent
TRAIN, LEDGER = TOOLS / "bat_train.py", TOOLS / "train_ledger.py"
# (mine) a fake harvest_his_words.py for `approve`, pointed at by TRAIN_HARVEST (same pattern as test_train_ledger.py)
FAKE_HARVEST = """# supports --keep-repeats --full-times --json
import json, os, sys
msgs = json.load(open(os.environ["FAKE_MSGS"]))
open(sys.argv[1], "w").write("".join(json.dumps(m) + "\\n" for m in msgs))
open(sys.argv[1] + ".report.json", "w").write(json.dumps({"problems": [], "complete": True}))
"""
LATE = "2999-01-01T00:00:00Z"  # newer than any ledger row written during a test


class TrainPath(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.env = {"PATH": os.environ.get("PATH", ""), "TRAIN_LEDGER": str(self.tmp / "ledger.jsonl")}
        self.run_id = self.cli(LEDGER, "new-run", "--project", "/work/proj")[1].split()[-1]
        self.work = self.tmp / "work"
        self.work.mkdir()
        (self.work / "plan.md").write_text("the work")

    def cli(self, tool, *args):
        p = subprocess.run([sys.executable, "-I", str(tool), *args], capture_output=True, text=True, env=self.env)
        return p.returncode, p.stdout.strip()

    def result(self, name, obj):
        f = self.tmp / name
        f.write_text(json.dumps(obj))
        return str(f)

    def review(self, verdict, **extra):
        return self.cli(TRAIN, "after-review", "--run", self.run_id, "--result",
                        self.result("review.json", {"verdict": verdict, "rounds": 3, "trainRunId": self.run_id,
                                                    "runId": "wf-1", "stuck": [{"problem": "p"}], **extra}),
                        "--root", str(self.work), "--files", str(self.work / "plan.md"))

    def rows(self):
        return [json.loads(x) for x in (self.tmp / "ledger.jsonl").read_text().splitlines()]

    def test_clean_review_then_copilot_pass_then_jackson_approval_traces_every_station(self):
        self.assertEqual(self.review("CLEAN"), (0, "NEXT: copilot"))
        # what copilot_check.py run --train-run writes for itself, then prints
        self.cli(LEDGER, "record", "--run", self.run_id, "--station", "copilot-check", "--status", "OK",
                 "--copilot-session", "cop-1", "--next", "none: passed")
        code, out = self.cli(TRAIN, "after-copilot", "--run", self.run_id, "--result",
                             self.result("cop.json", {"status": "OK", "verdict": "PASS", "train_run": self.run_id}))
        self.assertEqual((code, out), (0, "NEXT: approval"))
        target = self.work / "plan.md"
        code, fp = self.cli(TRAIN, "fingerprint", "--root", str(self.work), str(target))
        self.assertEqual(code, 0)
        harvest, msgs = self.tmp / "fake_harvest.py", self.tmp / "msgs.json"
        harvest.write_text(FAKE_HARVEST)
        msgs.write_text(json.dumps([{"ts": LATE, "text": "yes, approved", "session": "s"}]))
        self.env.update(TRAIN_HARVEST=str(harvest), FAKE_MSGS=str(msgs))
        self.assertEqual(self.cli(LEDGER, "approve", "--run", self.run_id, "--words", "yes, approved",
                                  "--fingerprint", fp)[0], 0)
        stations = [r.get("station") or r["kind"] for r in self.rows()]
        self.assertEqual(stations, ["header", "review", "copilot-check", "approval"])
        code, trace = self.cli(LEDGER, "trace", "--run", self.run_id)
        self.assertEqual(code, 0)
        self.assertIn("cop-1", trace)

    def test_replan_once_then_a_second_replan_goes_to_jackson(self):
        self.assertEqual(self.review("REPLAN"), (0, "NEXT: replan"))
        code, out = self.review("REPLAN")
        self.assertEqual(code, 1)
        self.assertIn("Bring this to Jackson", out)
        self.assertEqual(self.rows()[-1]["next"], "sent to Jackson")

    def test_not_clean_review_goes_to_jackson_with_a_next_step(self):
        for v in ("GAVE_UP", "WAITING_ON_OWNER", "BLOCKED", "REPORTED"):
            self.assertEqual(self.review(v), (0, "NEXT: jackson"), v)
            self.assertEqual(self.rows()[-1]["next"], "sent to Jackson")

    def test_copilot_fail_or_block_goes_to_jackson(self):
        self.assertEqual(self.review("CLEAN"), (0, "NEXT: copilot"))
        for res in ({"status": "OK", "verdict": "FAIL", "train_run": self.run_id},
                    {"status": "BLOCKED", "verdict": None, "train_run": self.run_id}):
            code, out = self.cli(TRAIN, "after-copilot", "--run", self.run_id, "--result", self.result("c.json", res))
            self.assertEqual((code, out), (0, "NEXT: jackson"), res)

    def test_a_result_from_another_run_or_a_broken_file_is_blocked(self):
        code, out = self.cli(TRAIN, "after-review", "--run", self.run_id, "--result",
                             self.result("x.json", {"verdict": "CLEAN", "trainRunId": "other"}))
        self.assertEqual(code, 1)
        (self.tmp / "bad.json").write_text("{not json")
        self.assertEqual(self.cli(TRAIN, "after-copilot", "--run", self.run_id, "--result",
                                  str(self.tmp / "bad.json"))[0], 1)
        self.assertEqual(self.cli(TRAIN, "after-review", "--run", "no-such-run", "--result",
                                  self.result("y.json", {"verdict": "CLEAN"}))[0], 1)

    def test_a_review_result_with_null_or_missing_trainRunId_is_blocked_and_writes_no_review_row(self):
        for name, res in (("null", {"verdict": "CLEAN", "trainRunId": None}), ("missing", {"verdict": "CLEAN"})):
            code, out = self.cli(TRAIN, "after-review", "--run", self.run_id, "--result", self.result(name + ".json", res))
            self.assertEqual(code, 1, name)
            self.assertIn("BLOCKED", out, name)
            self.assertNotIn("review", [r.get("station") for r in self.rows()], name)

    # R1-1 (mine, from the finding): one run number ties the review, the Copilot review and the approval together
    # (Jackson, 2026-11-05: "it comes to me for approval" only after the review and the outside review).
    def copilot(self, run, res):
        return self.cli(TRAIN, "after-copilot", "--run", run, "--result", self.result("cp.json", res))

    def test_after_copilot_refuses_a_run_that_has_no_header_in_the_run_log(self):
        code, out = self.copilot("no-such-run", {"status": "OK", "verdict": "PASS", "train_run": "no-such-run"})
        self.assertEqual(code, 1)
        self.assertIn("BLOCKED", out)

    def test_after_copilot_refuses_a_run_whose_review_has_not_passed(self):
        res = {"status": "OK", "verdict": "PASS", "train_run": self.run_id}
        self.assertEqual(self.copilot(self.run_id, res)[0], 1)  # no review row at all
        self.assertEqual(self.review("GAVE_UP"), (0, "NEXT: jackson"))
        code, out = self.copilot(self.run_id, res)  # latest review row is FAIL
        self.assertEqual(code, 1)
        self.assertIn("BLOCKED", out)

    def test_after_copilot_refuses_a_result_from_another_or_no_train_run(self):
        self.assertEqual(self.review("CLEAN"), (0, "NEXT: copilot"))
        for res in ({"status": "OK", "verdict": "PASS", "train_run": "other"},
                    {"status": "OK", "verdict": "PASS", "train_run": None},
                    {"status": "OK", "verdict": "PASS"}):
            code, out = self.copilot(self.run_id, res)
            self.assertEqual(code, 1, res)
            self.assertIn("BLOCKED", out, res)

    def test_an_option_value_that_starts_with_two_dashes_is_refused(self):
        code, out = self.cli(TRAIN, "after-copilot", "--run", "--result", "x")
        self.assertEqual(code, 1)
        self.assertIn("BLOCKED", out)

    def fp(self, root, *files):
        return self.cli(TRAIN, "fingerprint", "--root", str(root), *[str(f) for f in files])

    def test_same_bytes_in_a_moved_folder_give_the_same_fingerprint_and_a_changed_byte_gives_another(self):
        moved = self.tmp / "elsewhere" / "moved"
        moved.mkdir(parents=True)
        (moved / "plan.md").write_text("the work")
        a, b = self.fp(self.work, self.work / "plan.md"), self.fp(moved, moved / "plan.md")
        self.assertEqual(a[0], 0)
        self.assertEqual(a, b)
        (moved / "plan.md").write_text("the wprk")
        c = self.fp(moved, moved / "plan.md")
        self.assertEqual(c[0], 0)
        self.assertNotEqual(a[1], c[1])

    def test_fingerprint_without_root_or_with_a_file_outside_the_root_is_blocked(self):
        self.assertEqual(self.cli(TRAIN, "fingerprint", str(self.work / "plan.md"))[0], 1)
        outside = self.tmp / "outside.md"
        outside.write_text("x")
        code, out = self.fp(self.work, outside)
        self.assertEqual(code, 1)
        self.assertIn("BLOCKED", out)

    def test_after_review_records_the_fingerprint_in_the_review_row(self):
        self.assertEqual(self.review("CLEAN"), (0, "NEXT: copilot"))
        row = [r for r in self.rows() if r.get("station") == "review"][0]
        self.assertEqual(row["data"]["fingerprint"], self.fp(self.work, self.work / "plan.md")[1])

    def test_after_review_without_root_or_files_is_blocked_and_writes_no_review_row(self):
        res = self.result("r.json", {"verdict": "CLEAN", "trainRunId": self.run_id})
        base = ("after-review", "--run", self.run_id, "--result", res)
        for extra in ((), ("--root", str(self.work)), ("--files", str(self.work / "plan.md"))):
            code, out = self.cli(TRAIN, *base, *extra)
            self.assertEqual(code, 1, extra)
            self.assertIn("BLOCKED", out, extra)
        self.assertNotIn("review", [r.get("station") for r in self.rows()])


if __name__ == "__main__":
    unittest.main()
