"""Runs, one after another, every test file (a script that checks one part of the work) for Battery's review train, which
is the chain of review steps an agent's work goes through before it reaches Jackson. Prints PASS or FAIL for each test
file. When it finishes it gives back the number 0 (the signal a program gives to say everything went well) only when
every test file passes; if any test file fails or cannot run, it gives back the number 1 instead. This is the pass/fail
test the review uses."""
import pathlib
import subprocess
import sys

B = pathlib.Path(__file__).resolve().parent.parent
T = B / ".claude" / "skills" / "jx-audit-tree-shake"
SUITES = [[sys.executable, "-I", str(B / "tools" / n)] for n in
          ("test_train_ledger.py", "test_train_watcher.py", "test_bat_train.py", "test_harvest_his_words.py",
           "test_copilot_check.py", "test_run_train_tests.py", "test_skill_sheet.py", "test_gate_reviews.py",
           "test_check_rule_pointers.py")] + [["node", str(T / "tests" / "workflow.test.js")],
                                        ["node", str(T / "tests" / "skill.test.js")],
                                        ["node", str(T / "tests" / "harness.test.js")]]
TIMEOUT = 120  # seconds one test file may run before it counts as stuck (Jackson, 2026-11-06: "2 minutes")


def run_all(suites, timeout):
    """Runs each test file in order. A stuck one (it ran too long and never finished) or a missing one prints FAIL naming it; the
    rest still run. Gives back the number 0 (everything went well) only when every one passed, otherwise 1."""
    failed = 0
    for cmd in suites:
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, cwd=str(B), timeout=timeout)
        except subprocess.TimeoutExpired:
            print("FAIL " + pathlib.Path(cmd[-1]).name + f" | could not run: timed out after {timeout} seconds")
            failed += 1
            continue
        except OSError as e:
            print("FAIL " + pathlib.Path(cmd[-1]).name + f" | could not run: {e}")
            failed += 1
            continue
        lines = ((p.stdout or "") + (p.stderr or "")).strip().splitlines()
        if p.returncode == 0 and not lines:
            # Finding R1-2: a test file that printed nothing did not show it ran any test, so it cannot count as a pass.
            print("FAIL " + pathlib.Path(cmd[-1]).name + " | ran but printed nothing")
            failed += 1
            continue
        print(("PASS " if p.returncode == 0 else "FAIL ") + pathlib.Path(cmd[-1]).name + " | " + (lines[-1] if lines else ""))
        failed += p.returncode != 0
    print("ok" if failed == 0 else f"{failed} failed")
    return 1 if failed else 0


def unlisted_js_tests(suites, tests_dir):
    """Finding R1-1: gives back the names of the *.test.js files directly inside tests_dir that no entry in suites runs.
    Only the top level is searched, so the known-fail and known-pass sample folders below it are left out."""
    listed = {pathlib.Path(c[-1]).resolve() for c in suites}
    return sorted(f.name for f in tests_dir.glob("*.test.js") if f.resolve() not in listed)


def main():
    """Runs every listed test file, then prints a FAIL line for each *.test.js file on disk that is not in the list.
    Gives back 0 only when all passed and none were missing from the list, otherwise 1."""
    code = run_all(SUITES, TIMEOUT)
    missing = unlisted_js_tests(SUITES, T / "tests")
    for name in missing:
        print("FAIL " + name + " | not in the list of test files, so it was never run")
    if missing:
        print(f"{len(missing)} not in the list")
    return 1 if (code or missing) else 0


if __name__ == "__main__":
    sys.exit(main())
