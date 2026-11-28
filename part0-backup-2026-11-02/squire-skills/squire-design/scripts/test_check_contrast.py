"""Tests for check_contrast.py and the prototype wiring. Run: python3 -I -m unittest discover -s scripts -v"""
import contextlib
import io
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import check_contrast as cc  # noqa: E402
import check_copy  # noqa: E402

TOKENS = os.path.join(ROOT, "references", "tokens.css")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def tokens():
    return cc.parse_tokens(read(TOKENS))


class RatioMath(unittest.TestCase):
    def test_black_on_white_is_21(self):
        self.assertAlmostEqual(cc.contrast_ratio("#000000", "#ffffff"), 21.0, places=6)

    def test_same_color_is_1(self):
        self.assertAlmostEqual(cc.contrast_ratio("#336699", "#336699"), 1.0, places=6)

    def test_order_does_not_matter(self):
        self.assertEqual(cc.contrast_ratio("#123456", "#fedcba"), cc.contrast_ratio("#fedcba", "#123456"))

    def test_three_digit_hex(self):
        self.assertAlmostEqual(cc.contrast_ratio("#000", "#fff"), 21.0, places=6)

    def test_known_gray_values(self):
        # #767676 on white is the classic smallest gray that passes 4.5:1 (about 4.54).
        self.assertGreaterEqual(cc.contrast_ratio("#767676", "#ffffff"), 4.5)
        # #777777 on white is about 4.48 and must fail.
        self.assertLess(cc.contrast_ratio("#777777", "#ffffff"), 4.5)

    def test_rgb_midpoint_luminance(self):
        # sRGB 128 maps to linear 0.2158605, so luminance of #808080 is 0.2158605.
        self.assertAlmostEqual(cc.relative_luminance((128, 128, 128)), 0.2158605, places=5)

    def test_bad_color_raises(self):
        for bad in ("red", "#12", "rgba(0,0,0,.5)", "#ggg"):
            with self.assertRaises(ValueError):
                cc.parse_hex(bad)

    def test_no_rounding_at_the_boundary(self):
        # A ratio of 4.499 must fail 4.5. evaluate() compares the raw number.
        toks = {"a": "#777777", "b": "#ffffff"}
        row = cc.evaluate(toks, [("a", "b", 4.5, "1.4.3", "boundary")])[0]
        self.assertFalse(row["passed"])
        self.assertGreater(row["ratio"], 4.47)
        self.assertLess(row["ratio"], 4.5)


class Parser(unittest.TestCase):
    def test_parses_three_theme_blocks(self):
        t = tokens()
        self.assertTrue(t["light"])
        self.assertTrue(t["dark_media"])
        self.assertTrue(t["dark_attr"])

    def test_light_has_documented_pvds_names(self):
        light = tokens()["light"]
        for name in ("background-neutral-0", "background-neutral-50", "background-neutral-100",
                     "primary-500", "primary-600", "error-500", "secondary-700",
                     "text-primary", "text-secondary", "text-link", "text-inverse",
                     "border-light", "border-normal", "border-focus", "gray-0", "gray-200"):
            self.assertIn(name, light)

    def test_dark_blocks_are_identical(self):
        t = tokens()
        self.assertEqual(t["dark_media"], t["dark_attr"])

    def test_dark_overrides_only_colors_that_exist_in_light(self):
        t = tokens()
        self.assertEqual(set(t["dark_media"]) - set(t["light"]), set())

    def test_comments_are_ignored(self):
        css = ":root { /* --pvds-x: #000; */ --pvds-a: #111111; }"
        self.assertEqual(cc.parse_tokens(css)["light"], {"a": "#111111"})

    def test_unbalanced_braces_raise(self):
        with self.assertRaises(ValueError):
            cc.parse_tokens(":root { --pvds-a: #111;")


class RealTokens(unittest.TestCase):
    def _check(self, theme):
        rows = cc.evaluate(tokens()[theme])
        failures = [r for r in rows if not r["passed"]]
        self.assertEqual(failures, [], "contrast failures in %s: %r" % (theme, failures))

    def test_light_passes_wcag_aa(self):
        self._check("light")

    def test_dark_media_passes_wcag_aa(self):
        self._check("dark_media")

    def test_dark_attr_passes_wcag_aa(self):
        self._check("dark_attr")

    def test_every_pair_token_exists(self):
        light = tokens()["light"]
        for fg, bg, *_ in cc.PAIRS:
            self.assertIn(fg, light)
            self.assertIn(bg, light)

    def test_a_failing_token_is_reported(self):
        light = dict(tokens()["light"])
        light["text-secondary"] = "#bbbbbb"
        rows = cc.evaluate(light)
        self.assertTrue(any(not r["passed"] and r["fg"] == "text-secondary" for r in rows))

    def test_cli_exit_codes(self):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cc.main(["check_contrast.py", TOKENS, "--json"]), 0)
            self.assertEqual(cc.main(["check_contrast.py", os.path.join(ROOT, "nope.css")]), 2)


class Prototype(unittest.TestCase):
    page = os.path.join(ROOT, "prototype", "index.html")
    data = os.path.join(ROOT, "prototype", "sample-data.json")

    def html(self):
        return read(self.page)

    def test_embedded_tokens_match_tokens_css(self):
        m = re.search(r"/\* tokens:begin \*/\n(.*?)\n/\* tokens:end \*/", self.html(), re.S)
        self.assertIsNotNone(m)
        self.assertEqual(m.group(1), read(TOKENS).rstrip("\n"))

    def test_embedded_data_matches_sample_data(self):
        m = re.search(r"<!-- data:begin -->\n(.*?)\n<!-- data:end -->", self.html(), re.S)
        self.assertIsNotNone(m)
        embedded = json.loads(m.group(1).replace("<\\/", "</").replace("--\\u003e", "-->"))
        self.assertEqual(embedded, json.loads(read(self.data)))

    def test_no_network_loads(self):
        html = self.html()
        self.assertEqual(re.findall(r"(?:src|href)=[\"']https?://", html), [])
        self.assertNotIn("@import", html)
        self.assertNotIn("url(http", html)

    def test_single_file_has_no_external_script_or_stylesheet(self):
        html = self.html()
        self.assertNotRegex(html, r"<script[^>]+src=")
        self.assertNotRegex(html, r"<link[^>]+rel=[\"']stylesheet")

    def test_prototype_uses_only_defined_tokens(self):
        html = self.html()
        defined = set(re.findall(r"(--[a-z0-9-]+):", html))
        used = set(re.findall(r"var\((--[a-z0-9-]+)\)", html))
        self.assertEqual(sorted(used - defined), [])

    def test_sample_data_copy_is_clean(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check_copy.main(["check_copy.py", self.data]), 0)

    def test_needs_you_exceeds_cap_so_disclosure_is_demonstrated(self):
        d = json.loads(read(self.data))
        self.assertGreater(len(d["needsYou"]), 5)

    def test_at_most_three_questions_per_meeting(self):
        d = json.loads(read(self.data))["meetingPrep"]
        for m in [d["next"]] + d["later"]:
            self.assertLessEqual(len(m["questions"]), 3)

    def test_every_claim_has_a_source(self):
        d = json.loads(read(self.data))
        for it in d["needsYou"]:
            self.assertIn("href", it["source"])
            self.assertIn(it["basis"]["type"], ("stated", "inferred"))
        for t in d["topics"]:
            for it in t["items"]:
                self.assertTrue(it["sources"])
                self.assertIn(it["basis"]["type"], ("stated", "inferred"))


class SkillFiles(unittest.TestCase):
    def test_no_em_dashes_in_any_skill_file(self):
        bad = []
        for dirpath, _, files in os.walk(ROOT):
            for f in files:
                if f.endswith((".pyc",)):
                    continue
                p = os.path.join(dirpath, f)
                try:
                    if "\u2014" in read(p):
                        bad.append(os.path.relpath(p, ROOT))
                except UnicodeDecodeError:
                    pass
        self.assertEqual(bad, [])

    def test_skill_md_frontmatter(self):
        text = read(os.path.join(ROOT, "SKILL.md"))
        self.assertTrue(text.startswith("---\nname: squire-design\n"))
        self.assertLess(len(text.splitlines()), 500)

    def test_checklist_has_23_items(self):
        text = read(os.path.join(ROOT, "references", "checklist.md"))
        ids = re.findall(r"^## (\d+)\. ", text, re.M)
        self.assertEqual(ids, [str(i) for i in range(1, 24)])


class CopyChecker(unittest.TestCase):
    def test_flags_each_mechanical_rule(self):
        samples = {
            "em dash": "Done \u2014 saved",
            "exclamation point": "Saved!",
            "successfully": "Saved successfully",
            "ordinal": "Due Oct 3rd",
            "ISO date": "Due 2026-10-22",
            "semicolon": "One; two",
            "ampersand": "Tom & Ann",
            "e-mail": "Send e-mail",
            "log in": "Please log in",
            "info": "More info",
            "choose": "Choose a team",
        }
        for rule, text in samples.items():
            names = [n for n, _, _ in check_copy.check_text(text)]
            self.assertIn(rule, names, text)

    def test_clean_pvds_style_copy_passes(self):
        for text in ("Nothing needs you today.", "Last visit: Oct 21, 2026", "Jun 15, 2024 – Jun 30, 2024",
                     "Select Refresh to try again."):
            self.assertEqual(check_copy.check_text(text), [], text)

    def test_json_skips_machine_fields(self):
        strings = list(check_copy.strings_from_json({"date": "2026-10-22", "href": "#", "title": "Hello", "n": ["2026-10-22T07:00:00"]}))
        self.assertEqual(strings, ["Hello"])

    def test_html_drops_style_script_and_comments(self):
        html = "<style>a{x:y;}</style><script>var a = 'x!';</script><!-- 2026-10-22 --><p>Fine</p>"
        self.assertEqual(check_copy.check_text(check_copy.text_from_html(html)), [])


if __name__ == "__main__":
    unittest.main()
