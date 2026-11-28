"""Tests for max_function_lines.py: a short file passes, a file with a 45-line function fails, and the longest function is named.
By hand:  python3 -I test_max_function_lines.py
"""
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "max_function_lines.py")


def run(src, *extra):
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
        f.write(src)
    r = subprocess.run([sys.executable, "-I", TOOL, *extra, f.name], capture_output=True, text=True)
    os.unlink(f.name)
    return r


class MaxFunctionLines(unittest.TestCase):
    def test_short_function_passes(self):
        r = run("def a():\n    return 1\n")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_forty_five_line_function_fails(self):
        body = "def big():\n" + "    x = 1\n" * 44
        r = run(body)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("OVER  big", r.stdout)

    def test_limit_flag_changes_result(self):
        body = "def big():\n" + "    x = 1\n" * 10
        self.assertEqual(run(body, "--limit", "5").returncode, 1)
        self.assertEqual(run(body, "--limit", "50").returncode, 0)

    def test_folder_means_its_python_files(self):
        d = tempfile.mkdtemp()
        with open(os.path.join(d, "a.py"), "w") as f:
            f.write("def big():\n" + "    x = 1\n" * 44)
        r = subprocess.run([sys.executable, "-I", TOOL, d], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("OVER  big", r.stdout)

    def test_no_file_is_usage_error(self):
        r = subprocess.run([sys.executable, "-I", TOOL], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
