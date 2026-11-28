#!/usr/bin/env python3
"""Turn a Teams WebVTT transcript (or plain text/markdown notes, or .docx) into
numbered, citable lines.

Usage:
  vtt_to_lines.py INPUT [--json OUT.json] [--text OUT.txt] [--meeting-id ID]
                        [--merge-gap SECONDS]
With no --json/--text, the numbered lines are printed to stdout.

Line IDs are the citation anchors for the whole skill:
  transcripts -> L0001 [00:03:12] Speaker: text
  notes/docx  -> P001 text            (one per paragraph)

Python 3 stdlib only.
"""
import argparse
import hashlib
import html
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

UNLABELED = "Unlabeled speaker"  # never guess a name for these
TIMING_RE = re.compile(
    r"^\s*((?:\d+:)?\d{1,2}:\d{2}(?:[.,]\d{1,3})?)\s*-->\s*"
    r"((?:\d+:)?\d{1,2}:\d{2}(?:[.,]\d{1,3})?)"
)
V_TAG_RE = re.compile(r"<v(?:\.[^\s>]*)?\s+([^>]*)>", re.IGNORECASE)
ANY_TAG_RE = re.compile(r"</?[^>]+>")
W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def parse_ts(ts):
    """'00:03:12.500' / '03:12.5' -> seconds (float)."""
    parts = ts.replace(",", ".").split(":")
    secs = 0.0
    for p in parts:
        secs = secs * 60 + float(p)
    return secs


def fmt_ts(seconds):
    s = int(seconds)
    return "%02d:%02d:%02d" % (s // 3600, (s % 3600) // 60, s % 60)


def clean_text(s):
    s = ANY_TAG_RE.sub("", s)
    s = html.unescape(s).replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


def split_payload(payload):
    """Split a cue payload into [(speaker|None, text)] honouring <v Name> tags."""
    segments = []
    pos = 0
    speaker = None
    for m in V_TAG_RE.finditer(payload):
        before = payload[pos:m.start()]
        if before.strip():
            segments.append((speaker, before))
        speaker = clean_text(m.group(1)) or None
        pos = m.end()
    tail = payload[pos:]
    if tail.strip():
        segments.append((speaker, tail))
    out = []
    for spk, txt in segments:
        txt = clean_text(txt)
        if txt:
            out.append((spk, txt))
    return out


def parse_vtt(text):
    text = text.lstrip("﻿").replace("\r\n", "\n").replace("\r", "\n")
    blocks = re.split(r"\n{2,}", text.strip("\n"))
    cues = []
    order = 0
    for block in blocks:
        lines = block.split("\n")
        if lines and lines[0].startswith("WEBVTT"):
            continue
        if lines and re.match(r"^(NOTE|STYLE|REGION)\b", lines[0]):
            continue
        idx = None
        for i, ln in enumerate(lines[:2]):
            if TIMING_RE.match(ln):
                idx = i
                break
        if idx is None:
            continue
        m = TIMING_RE.match(lines[idx])
        start, end = parse_ts(m.group(1)), parse_ts(m.group(2))
        payload = "\n".join(lines[idx + 1:])
        for spk, txt in split_payload(payload):
            cues.append({"start": start, "end": end, "speaker": spk or UNLABELED,
                         "text": txt, "order": order})
            order += 1
    # Teams cues may overlap and arrive out of order: sort by start (stable).
    cues.sort(key=lambda c: (c["start"], c["order"]))
    return cues


def merge_cues(cues, gap):
    merged = []
    for c in cues:
        prev = merged[-1] if merged else None
        if prev and prev["speaker"] == c["speaker"] and c["start"] - prev["end"] <= gap:
            prev["text"] = prev["text"] + " " + c["text"]
            prev["end"] = max(prev["end"], c["end"])
        else:
            merged.append(dict(c))
    return merged


def cues_to_lines(cues):
    lines = []
    for i, c in enumerate(cues, 1):
        lines.append({"id": "L%04d" % i, "t": fmt_ts(c["start"]),
                      "start_s": round(c["start"], 3), "speaker": c["speaker"],
                      "text": c["text"]})
    return lines


def paragraphs_to_lines(paras):
    return [{"id": "P%03d" % i, "t": None, "start_s": None, "speaker": None,
             "text": re.sub(r"\s+", " ", p).strip()}
            for i, p in enumerate(paras, 1)]


def text_paragraphs(text):
    text = text.lstrip("﻿").replace("\r\n", "\n").replace("\r", "\n")
    return [p for p in (re.sub(r"\s*\n\s*", " ", b).strip()
                        for b in re.split(r"\n\s*\n", text)) if p]


def docx_paragraphs(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml")
    root = ET.fromstring(xml)
    paras = []
    for p in root.iter(W_NS + "p"):
        buf = []
        for el in p.iter():
            if el.tag == W_NS + "t" and el.text:
                buf.append(el.text)
            elif el.tag in (W_NS + "tab", W_NS + "br"):
                buf.append(" ")
        s = re.sub(r"\s+", " ", "".join(buf)).strip()
        if s:
            paras.append(s)
    return paras


def detect_kind(path, raw):
    low = path.lower()
    if low.endswith(".docx") or raw[:2] == b"PK":
        return "docx"
    if low.endswith(".vtt") or raw.lstrip(b"\xef\xbb\xbf")[:6] == b"WEBVTT":
        return "vtt"
    return "text"


def convert(path, merge_gap=4.0, meeting_id=None):
    with open(path, "rb") as f:
        raw = f.read()
    kind = detect_kind(path, raw)
    if kind == "vtt":
        lines = cues_to_lines(merge_cues(parse_vtt(raw.decode("utf-8", "replace")), merge_gap))
    elif kind == "docx":
        lines = paragraphs_to_lines(docx_paragraphs(path))
    else:
        lines = paragraphs_to_lines(text_paragraphs(raw.decode("utf-8", "replace")))
    return {"meeting_id": meeting_id, "source_file": path.rsplit("/", 1)[-1],
            "source_kind": kind, "transcript_sha256": sha256_bytes(raw),
            "line_count": len(lines), "lines": lines}


def render_line(ln):
    if ln["id"].startswith("L"):
        return "%s [%s] %s: %s" % (ln["id"], ln["t"], ln["speaker"], ln["text"])
    return "%s %s" % (ln["id"], ln["text"])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("input")
    ap.add_argument("--json", dest="json_out")
    ap.add_argument("--text", dest="text_out")
    ap.add_argument("--meeting-id")
    ap.add_argument("--merge-gap", type=float, default=4.0,
                    help="merge same-speaker cues separated by <= N seconds (default 4)")
    a = ap.parse_args(argv)
    doc = convert(a.input, a.merge_gap, a.meeting_id)
    rendered = "\n".join(render_line(l) for l in doc["lines"]) + "\n"
    if a.json_out:
        with open(a.json_out, "w", encoding="utf-8") as f:
            json.dump(doc, f, indent=1, ensure_ascii=False)
    if a.text_out:
        with open(a.text_out, "w", encoding="utf-8") as f:
            f.write(rendered)
    if not a.json_out and not a.text_out:
        sys.stdout.write(rendered)
    else:
        print("%s: %d lines, sha256=%s" % (doc["source_kind"], doc["line_count"],
                                           doc["transcript_sha256"]), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
