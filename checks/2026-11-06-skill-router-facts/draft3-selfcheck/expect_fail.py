"""Run one test command and exit 0 only if the tests ran and failed (a unittest "FAILED (" line), not if the command was missing or crashed.

Why: a test written first must fail for the right reason (B/AGENTS.md:47, "Test what Jackson asked for"; sdlc-assist
test-driven-development: tests are the specification). "The file is missing" is not the right reason, so a crash,
a missing file or a command-not-found (exit 126, 127, 2) is rejected.
By hand:  python3 -I expect_fail.py -- python3 -I /path/to/test_x.py     Exit 0 only when the tests ran and some failed.
"""
import subprocess
import sys


def split_command(argv):
    if "--" not in argv:
        return None
    return argv[argv.index("--") + 1:]


def verdict(returncode, output):
    """Return (ok, reason) for a finished test command."""
    if returncode == 0:
        return False, "the tests passed, so they did not fail first"
    if returncode in (2, 126, 127) or "Traceback" in output and "FAILED (" not in output:
        return False, "the command crashed or was missing (exit %d), which is not a failing test" % returncode
    if "FAILED (" not in output:
        return False, "no 'FAILED (' line: the tests did not report failures"
    return True, "tests ran and failed as required"


def main():
    cmd = split_command(sys.argv[1:])
    if not cmd:
        print("usage: expect_fail.py -- <test command>")
        return 3
    r = subprocess.run(cmd, capture_output=True, text=True)
    ok, reason = verdict(r.returncode, r.stdout + r.stderr)
    print("expect_fail: %s: %s" % ("OK" if ok else "NOT OK", reason))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
