"""Tests for expect_fail.py. By hand:  python3 -I test_expect_fail.py"""
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "expect_fail.py")
FAILING = "import unittest\nclass T(unittest.TestCase):\n    def test_x(self):\n        self.assertEqual(1, 2)\nunittest.main()\n"
PASSING = "import unittest\nclass T(unittest.TestCase):\n    def test_x(self):\n        self.assertEqual(1, 1)\nunittest.main()\n"
CRASHING = "import not_a_real_module_xyz\n"


def run_test_source(src):
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
        f.write(src)
    r = subprocess.run([sys.executable, "-I", TOOL, "--", sys.executable, "-I", f.name], capture_output=True, text=True)
    os.unlink(f.name)
    return r


class ExpectFail(unittest.TestCase):
    def test_failing_tests_are_ok(self):
        self.assertEqual(run_test_source(FAILING).returncode, 0)

    def test_passing_tests_are_not_ok(self):
        self.assertEqual(run_test_source(PASSING).returncode, 1)

    def test_import_crash_is_not_ok(self):
        self.assertEqual(run_test_source(CRASHING).returncode, 1)

    def test_missing_command_is_not_ok(self):
        r = subprocess.run([sys.executable, "-I", TOOL, "--", sys.executable, "-I", "/no/such/test_file.py"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)


if __name__ == "__main__":
    unittest.main()
