"""Tests for what Jackson asked (2026-11-02): "when things like this happen, i must be notified immediately. fail closed
on everything should be applied everywhere. let nothing silently fail." Each test builds a fake home folder, so it
does not depend on what is installed on this Mac."""
import io
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_named_skills as c  # noqa: E402

ORIG = c.hook_output


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


class NamedSkillTests(unittest.TestCase):
    def setUp(self):
        self.home = tempfile.mkdtemp()
        self.cwd = os.path.join(self.home, "work", "proj")
        os.makedirs(self.cwd)
        # A personal skill hidden from the agent, like ~/.claude/skills/handoff.
        write(os.path.join(self.home, ".claude/skills/handoff/SKILL.md"),
              "---\nname: handoff\ndisable-model-invocation: true\n---\nWrite a handoff.\n")
        # A plugin skill, like supermatt:handoff, and a plugin command, like agentic-council:handover.
        p = os.path.join(self.home, ".claude/plugins/cache/mk/supermatt/1.0")
        write(os.path.join(p, ".claude-plugin/plugin.json"), json.dumps({"name": "supermatt"}))
        write(os.path.join(p, "skills/handoff/SKILL.md"), "---\nname: handoff\ndisable-model-invocation: true\n---\n")
        q = os.path.join(self.home, ".claude/plugins/cache/mk/agentic-council/1.0")
        write(os.path.join(q, ".claude-plugin/plugin.json"), json.dumps({"name": "agentic-council"}))
        write(os.path.join(q, "commands/handover.md"), "---\ndescription: handover\n---\n")
        # A project skill next to the work.
        write(os.path.join(self.home, "work/.claude/skills/jx-research/SKILL.md"), "---\nname: jx-research\n---\n")

    def hook(self, prompt):
        c.plugin_roots.cache_clear()
        c.plugin_skill_files.cache_clear()
        return c.hook_output(prompt, self.cwd, self.home)

    def test_his_2026_11_02_message_finds_all_three_and_flags_the_hidden_ones(self):
        out = self.hook("./handoff /supermatt:handoff /agentic-council:handover prepare a pre and post compact message")
        ctx = out["hookSpecificOutput"]["additionalContext"]
        self.assertNotIn("decision", out)
        for n in ("/handoff:", "/supermatt:handoff:", "/agentic-council:handover:"):
            self.assertIn(n, ctx)
        self.assertEqual(ctx.count("hidden from your skill list"), 2)

    def test_a_missing_skill_blocks_the_message_and_names_it(self):
        out = self.hook("use /handoff and /supermatt:nope and /nosuch")
        self.assertEqual(out["decision"], "block")
        self.assertIn("/supermatt:nope", out["reason"])
        self.assertIn("/nosuch", out["reason"])
        self.assertNotIn("/handoff,", out["reason"])

    def test_plugin_skill_found_by_its_frontmatter_name_with_spaces(self):
        r = os.path.join(self.home, ".claude/plugins/synced/x/ultrapowers-dev")
        write(os.path.join(r, ".claude-plugin/plugin.json"), json.dumps({"name": "ultrapowers-dev"}))
        write(os.path.join(r, "skills/design-patterns/SKILL.md"), "---\nname: Design Patterns\n---\n")
        out = self.hook("/ultrapowers-dev:Design Patterns and /ultrapowers-dev:design-patterns")
        self.assertNotIn("decision", out)

    def test_bare_name_of_a_plugin_skill_blocks_and_suggests_the_full_name(self):
        out = self.hook("planning will run via the /handover skill")
        self.assertEqual(out["decision"], "block")
        self.assertIn("did you mean /agentic-council:handover", out["reason"])

    def test_project_skill_found_from_a_parent_folder(self):
        out = self.hook("run /jx-research on this")
        self.assertIn("/jx-research:", out["hookSpecificOutput"]["additionalContext"])

    def test_paths_links_and_built_in_commands_are_not_skills(self):
        self.assertIsNone(self.hook("see /tmp and https://x.com/a/b and a/b, type it as the /compact instruction"))

    def test_names_in_markdown_and_punctuation_are_caught_not_skipped(self):
        for text in ["(/nosuch)", "`/nosuch`", "**/nosuch**", '"/nosuch"', "/nosuch's", "end with /nosuch.",
                     "/supermatt:nosuch:", "/10x-Team:nosuch", "/a-b:c:nosuch", "./nosuch", "_/nosuch_"]:
            out = self.hook(text)
            self.assertEqual((out or {}).get("decision"), "block", text)

    def test_dates_and_or_links_paths_pasted_data_and_code_blocks_are_not_names(self):
        for text in ["10/31", "and/or", "https://a.b/c", "/docs/README.md", "~/x/y", ".claude/skills/x",
                     "abc+/Xyz9==", "```\n/nosuch\n```", "</div>", "/README.md", "'/verify.php'"]:
            self.assertIsNone(self.hook(text), text)

    def test_a_skill_named_like_a_built_in_or_a_top_folder_is_still_found_on_disk(self):
        write(os.path.join(self.home, ".claude/skills/status/SKILL.md"), "---\nname: status\n---\n")
        out = self.hook("run /status")
        self.assertIn("/status:", out["hookSpecificOutput"]["additionalContext"])

    def test_by_hand_mode_exits_1_when_a_name_is_missing(self):
        with mock.patch.object(sys, "argv", ["x", "--text", "/nosuch"]), mock.patch.object(sys, "stdout", io.StringIO()) as o:
            self.assertEqual(c.main(), 1)
        self.assertIn("MISSING /nosuch", o.getvalue())

    def test_hook_mode_prints_the_block_as_json(self):
        stdin = io.StringIO(json.dumps({"prompt": "/nosuch", "cwd": self.cwd}))
        with mock.patch.object(sys, "stdin", stdin), mock.patch.object(sys, "argv", ["x"]), \
                mock.patch.object(sys, "stdout", io.StringIO()) as o, mock.patch.object(c, "HOME", self.home), \
                mock.patch.object(c, "hook_output", lambda p, w: ORIG(p, w, self.home)):
            self.assertEqual(c.main(), 0)
        self.assertEqual(json.loads(o.getvalue())["decision"], "block")

    def test_the_check_itself_failing_blocks_rather_than_letting_the_message_through(self):
        with mock.patch.object(sys, "stdin", io.StringIO("not json")), mock.patch.object(sys, "argv", ["x"]), \
                mock.patch.object(sys, "stdout", io.StringIO()) as out:
            self.assertEqual(c.main(), 0)
        self.assertEqual(json.loads(out.getvalue())["decision"], "block")

    def test_helper_and_session_messages_are_not_his_and_are_skipped(self):
        # hooks.md:1474-1477: UserPromptSubmit also fires for helper reports and other sessions' messages.
        for text in ["Another Claude session sent a message:\n<agent-message from=\"x\">use /nosuch</agent-message>",
                     "<task-notification>\n<task-id>1</task-id> /nosuch</task-notification>",
                     "[SYSTEM NOTIFICATION - NOT USER INPUT] /nosuch",
                     "<bash-input>sed -i '' '/^x$/d' f</bash-input>"]:
            self.assertIsNone(self.hook(text), text[:30])
        self.assertEqual(self.hook("please use /nosuch")["decision"], "block")


if __name__ == "__main__":
    unittest.main()
