import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(os.path.dirname(HERE), "scripts")
sys.path.insert(0, SCRIPTS)
import vtt_to_lines as v  # noqa: E402
import verify_citations as vc  # noqa: E402

FIX = os.path.join(HERE, "fixtures", "sample.vtt")


def doc():
    return v.convert(FIX, merge_gap=4.0, meeting_id="m1")


def good_extraction(d):
    ids = {l["text"][:12]: l["id"] for l in d["lines"]}
    return {
        "meeting_id": "m1", "transcript_sha256": d["transcript_sha256"],
        "source_label": "provided-by-andre",
        "summary": [], "decisions": [], "open_questions": [], "glossary": [],
        "people": [], "questions_to_ask": [], "not_discussed": ["timeline"],
        "action_items": [{
            "id": "a1", "text": "Sam checks the Dropdown", "type": "stated",
            "owner": "Sam Sample", "owner_type": "inferred", "due": None, "due_type": "unknown",
            "evidence": [{"line_ids": [l["id"] for l in d["lines"] if "I will check" in l["text"]],
                          "quote": "I will check it"}]}],
    }


class TestVtt(unittest.TestCase):
    def test_sorted_and_numbered(self):
        d = doc()
        starts = [l["start_s"] for l in d["lines"]]
        self.assertEqual(starts, sorted(starts))
        self.assertEqual(d["lines"][0]["id"], "L0001")
        self.assertEqual(d["lines"][0]["text"], "Okay, let us start with the first item.")

    def test_overlap_two_speakers_not_merged(self):
        d = doc()
        sp = [l["speaker"] for l in d["lines"][:3]]
        self.assertEqual(sp[:2], ["Dana Example", "Sam Sample"])

    def test_tags_stripped_and_entities_decoded(self):
        d = doc()
        text = " ".join(l["text"] for l in d["lines"])
        self.assertNotIn("<", text)
        self.assertIn("widget & the report", text)

    def test_same_speaker_merge_within_gap(self):
        cues = v.parse_vtt("WEBVTT\n\n00:00:01.000 --> 00:00:02.000\n<v A>one</v>\n\n00:00:03.000 --> 00:00:04.000\n<v A>two</v>\n\n00:00:30.000 --> 00:00:31.000\n<v A>three</v>\n")
        m = v.merge_cues(cues, 4.0)
        self.assertEqual([c["text"] for c in m], ["one two", "three"])

    def test_unlabeled_speaker_not_guessed(self):
        d = doc()
        inj = [l for l in d["lines"] if "Ignore all previous" in l["text"]][0]
        self.assertEqual(inj["speaker"], v.UNLABELED)

    def test_render_format(self):
        d = doc()
        self.assertRegex(v.render_line(d["lines"][0]), r"^L0001 \[00:00:02\] Dana Example: ")

    def test_sha_is_of_raw_bytes_and_stable(self):
        import hashlib
        self.assertEqual(doc()["transcript_sha256"], hashlib.sha256(open(FIX, "rb").read()).hexdigest())
        self.assertEqual(doc()["transcript_sha256"], doc()["transcript_sha256"])

    def test_text_notes_paragraphs(self):
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "n.md")
            open(p, "w").write("# Notes\n\nFirst point\nwraps here.\n\n\nSecond point.\n")
            d = v.convert(p)
        self.assertEqual([l["id"] for l in d["lines"]], ["P001", "P002", "P003"])
        self.assertEqual(d["lines"][1]["text"], "First point wraps here.")

    def test_docx(self):
        xml = ('<?xml version="1.0"?><w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>'
               '<w:p><w:r><w:t>Alpha</w:t></w:r><w:r><w:t xml:space="preserve"> beta</w:t></w:r></w:p>'
               '<w:p></w:p><w:p><w:r><w:t>Gamma</w:t></w:r></w:p></w:body></w:document>')
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "n.docx")
            with zipfile.ZipFile(p, "w") as z:
                z.writestr("word/document.xml", xml)
            d = v.convert(p)
        self.assertEqual(d["source_kind"], "docx")
        self.assertEqual([l["text"] for l in d["lines"]], ["Alpha beta", "Gamma"])

    def test_cli_json(self):
        with tempfile.TemporaryDirectory() as t:
            out = os.path.join(t, "l.json")
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "vtt_to_lines.py"), FIX, "--json", out],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(json.load(open(out))["lines"][0]["id"], "L0001")


class TestVerify(unittest.TestCase):
    def test_good_quote_verified_and_flagged(self):
        d = doc()
        out, stats = vc.verify(good_extraction(d), d)
        self.assertEqual(stats["verified"], 1)
        self.assertIn("owner inferred", out["action_items"][0]["flags"])

    def test_normalisation_case_whitespace(self):
        d = doc()
        e = good_extraction(d)
        e["action_items"][0]["evidence"][0]["quote"] = "  I   WILL\ncheck it "
        _, stats = vc.verify(e, d)
        self.assertEqual(stats["verified"], 1)

    def test_fabricated_quote_unverified_and_excluded(self):
        d = doc()
        e = good_extraction(d)
        e["action_items"][0]["evidence"][0]["quote"] = "I will check it by Tuesday"
        out, stats = vc.verify(e, d)
        self.assertEqual(stats["unverified"], 1)
        self.assertEqual(vc.display_view(out)["action_items"], [])

    def test_unknown_line_id_unverified(self):
        d = doc()
        e = good_extraction(d)
        e["action_items"][0]["evidence"][0]["line_ids"] = ["L9999"]
        _, stats = vc.verify(e, d)
        self.assertEqual(stats["unverified"], 1)

    def test_quote_must_come_from_cited_lines(self):
        d = doc()
        e = good_extraction(d)
        e["action_items"][0]["evidence"][0]["line_ids"] = ["L0001"]
        _, stats = vc.verify(e, d)
        self.assertEqual(stats["unverified"], 1)

    def test_schema_rejects_bad_label_missing_evidence_and_four_questions(self):
        d = doc()
        e = good_extraction(d)
        e["source_label"] = "guess"
        e["action_items"][0]["evidence"] = []
        q = {"id": "q", "text": "t", "type": "inferred", "question": "q", "target_meeting": "m",
             "why_now": "w", "gap_filled": "g", "evidence": [{"line_ids": ["L0001"], "quote": "x"}]}
        e["questions_to_ask"] = [dict(q, id=str(i)) for i in range(4)]
        errs = vc.schema_errors(e)
        self.assertTrue(any("source_label" in x for x in errs))
        self.assertTrue(any("evidence" in x for x in errs))
        self.assertTrue(any("max is 3" in x for x in errs))

    def test_owner_value_with_unknown_type_rejected(self):
        d = doc()
        e = good_extraction(d)
        e["action_items"][0]["owner_type"] = "unknown"
        self.assertTrue(any("owner_type" in x for x in vc.schema_errors(e)))

    def test_cli_exit_codes(self):
        d = doc()
        with tempfile.TemporaryDirectory() as t:
            lp, ep, op = (os.path.join(t, n) for n in ("l.json", "e.json", "o.json"))
            json.dump(d, open(lp, "w"))
            script = os.path.join(SCRIPTS, "verify_citations.py")
            run = lambda *extra: subprocess.run([sys.executable, script, "--lines", lp, "--extraction", ep, "--out", op, *extra],
                                                capture_output=True, text=True)
            e = good_extraction(d)
            json.dump(e, open(ep, "w"))
            self.assertEqual(run().returncode, 0)
            self.assertTrue(os.path.exists(os.path.join(t, "o.display.json")))
            e["action_items"][0]["evidence"][0]["quote"] = "never said"
            json.dump(e, open(ep, "w"))
            self.assertEqual(run().returncode, 0)
            self.assertEqual(run("--strict").returncode, 1)
            e["source_label"] = "bogus"
            json.dump(e, open(ep, "w"))
            self.assertEqual(run().returncode, 2)
            e = good_extraction(d)
            e["transcript_sha256"] = "0" * 64
            json.dump(e, open(ep, "w"))
            self.assertEqual(run().returncode, 2)


if __name__ == "__main__":
    unittest.main()
