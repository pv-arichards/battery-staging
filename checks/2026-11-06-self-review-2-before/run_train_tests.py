"""Runs every test suite of bat-code-review-workflow once; exit 0 only if all pass. The train's review `check`."""
import pathlib
import subprocess
import sys

B = pathlib.Path(__file__).resolve().parent.parent
T = B / ".claude" / "skills" / "jx-audit-tree-shake"
SUITES = [[sys.executable, "-I", str(B / "tools" / n)] for n in
          ("test_train_ledger.py", "test_train_watcher.py", "test_bat_train.py", "test_harvest_his_words.py",
           "test_copilot_check.py")] + [["node", str(T / "tests" / "workflow.test.js")],
                                        ["node", str(T / "tests" / "skill.test.js")],
                                        ["node", str(T / "tests" / "harness.test.js")]]
failed = 0
for cmd in SUITES:
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=str(B), timeout=600)
    tail = ((p.stdout or "") + (p.stderr or "")).strip().splitlines()[-1:] or [""]
    print(("PASS " if p.returncode == 0 else "FAIL ") + pathlib.Path(cmd[-1]).name + " | " + tail[0])
    failed += p.returncode != 0
print("ok" if failed == 0 else f"{failed} failed")
sys.exit(1 if failed else 0)
