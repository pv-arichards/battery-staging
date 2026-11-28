"""Tests for what Jackson asked (2026-11-02): "stop giving me outputs that you have not verified to be sound." Each
case is one of the mistakes that reached him that day."""
import io
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_commands_run as c  # noqa: E402

FENCE = "`" * 3


def reply(*blocks, lang="bash"):
    return "Steps:\n\n" + "\n\n".join(f"{FENCE}{lang}\n{b}\n{FENCE}" for b in blocks) + "\n"


def transcript(commands):
    f = tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False)
    for cmd in commands:
        f.write(json.dumps({"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Bash", "input": {"command": cmd}}]}}) + "\n")
    f.write(json.dumps({"type": "user", "message": {"role": "user", "content": "grep -x ran by Jackson"}}) + "\n")
    f.close()
    return f.name


class CommandsRunTests(unittest.TestCase):
    def check(self, msg, ran):
        return c.hook_output({"last_assistant_message": msg, "transcript_path": transcript(ran)})

    def test_a_command_never_run_blocks(self):
        out = self.check(reply("grep -i supermatt -e eb9bad6a file"), ["grep -i -e supermatt -e eb9bad6a file"])
        self.assertEqual(out["decision"], "block")
        self.assertIn("never run", out["reason"])

    def test_a_claude_code_command_in_a_shell_block_blocks(self):
        out = self.check(reply("/reload-plugins"), [])
        self.assertIn("Claude Code command", out["reason"])

    def test_steps_run_in_another_order_block(self):
        out = self.check(reply("cp a a.bak", "sed -i '' '/x/d' a"), ["sed -i '' '/x/d' a", "cp a a.bak"])
        self.assertIn("not after block 1", out["reason"])

    def test_steps_run_as_given_pass_even_inside_a_scratch_test_command(self):
        ran = ['T=$(mktemp -d); HOME=$T; cp a a.bak && sed -i \'\' \'/x/d\' a']
        self.assertIsNone(self.check(reply("cp a a.bak", "sed -i '' '/x/d' a"), ran))

    def test_prompt_signs_and_comment_lines_are_ignored(self):
        self.assertIsNone(self.check(reply("# list the folder\n$ ls -la /tmp"), ["ls -la /tmp"]))

    def test_spacing_differences_do_not_matter(self):
        self.assertIsNone(self.check(reply("ls   -la\n  /tmp"), ["ls -la /tmp"]))

    def test_only_the_agents_own_bash_runs_count_not_jacksons(self):
        out = self.check(reply("grep -x ran by Jackson"), [])
        self.assertEqual(out["decision"], "block")

    def test_an_undo_step_in_a_reply_blocks_unless_he_asked_to_undo(self):
        msg = "Do this:\n\n" + reply("cp a a.bak")[8:] + "\nTo undo:\n\n" + reply("mv a.bak a")[8:]
        ran = ["cp a a.bak; mv a.bak a"]
        self.assertIn("undo step", self.check(msg, ran)["reason"])
        path = transcript(ran)
        with open(path, "a") as f:
            f.write(json.dumps({"type": "user", "message": {"role": "user", "content": "please undo that"}}) + "\n")
        self.assertIsNone(c.hook_output({"last_assistant_message": msg, "transcript_path": path}))

    def test_a_reply_with_no_shell_block_passes(self):
        self.assertIsNone(self.check("No commands here. `inline` is fine.\n" + reply("print(1)", lang="python"), []))

    def test_a_crash_blocks_with_one_json_object_and_exit_0(self):
        # hooks.md:798: on Stop, exit 2 with a missing-file message is a non-blocking error, so block with JSON.
        for stdin in ["not json", json.dumps({"last_assistant_message": reply("ls"), "transcript_path": "/nonexistent/t.jsonl"})]:
            with mock.patch.object(sys, "stdin", io.StringIO(stdin)), mock.patch.object(sys, "argv", ["x"]), \
                    mock.patch.object(sys, "stdout", io.StringIO()) as out:
                self.assertEqual(c.main(), 0)
            self.assertEqual(json.loads(out.getvalue())["decision"], "block")


if __name__ == "__main__":
    unittest.main()
