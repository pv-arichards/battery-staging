"""Task 5: extract Jackson's answers into three CSVs and a log.

Run: python3 -I -B extract-his-answers.py

Reads (read-only):
  drafts/questionnaire-answers-2026-11-02.md  (marks, notes, ranking, written answers)
  drafts/jackson-questionnaire-2026-11-02.md  (full item wording, matched by item ID)

Writes, next to this script:
  his-answers-extract.csv   row, source_id, item_wording, mark, note
  his-written-answers.csv   row, question, his_exact_text
  his-ranking.csv           rank, wording
  his-answers-extract.log   counts and checks

The column source_id is an internal matching column only. Later human-facing
files never show codes.

Fails loudly (non-zero exit, FAIL line in the log) if any count or check differs.
"""
import csv
import os
import re
import sys

ROOT = "/Users/andre.richardson/Documents/jackson-richards"
ANSWERS = ROOT + "/drafts/questionnaire-answers-2026-11-02.md"
QUESTIONNAIRE = ROOT + "/drafts/jackson-questionnaire-2026-11-02.md"
OUT = ROOT + "/engineer-direction/output/data-analysis"

EXPECTED = {
    "marks": 152,
    "Like": 117,
    "Unsure": 26,
    "Dislike": 9,
    "written answers": 10,
    "ranked lines": 8,
}
SHORT_LIMIT = 110

log_lines = []
failures = []


def log(msg):
    log_lines.append(msg)


def fail(msg):
    failures.append(msg)
    log("FAIL: " + msg)


def read_text(path):
    # newline="" keeps every byte of line content; split on "\n" only.
    with open(path, "r", encoding="utf-8", newline="") as f:
        return f.read()


def parse_table_row(line):
    """'| a | b | c |' -> ['a','b','c'], removing exactly the one delimiter
    space on each side so spaces inside a cell (his notes) are kept."""
    if not (line.startswith("| ") and line.endswith(" |")):
        raise ValueError("not a table row: %r" % line)
    return line[2:-2].split(" | ")


# ---------- full wording from the questionnaire, keyed by item ID ----------
full_wording = {}
for line in read_text(QUESTIONNAIRE).split("\n"):
    m = re.match(r"^\| ((?:A\d+|B1\.\d+|P\d+|C1-\d+|C2-\d+)) \| ", line)
    if not m:
        continue
    item_id = m.group(1)
    cells = parse_table_row(line.rstrip("\r"))
    if item_id in full_wording:
        fail("duplicate item ID in questionnaire: " + item_id)
    full_wording[item_id] = cells[1]
log("questionnaire items with full wording found: %d" % len(full_wording))

# ---------- answers file ----------
text = read_text(ANSWERS)
lines = text.split("\n")

# header counts line cross-check
hdr = re.search(r"^Counts: (\d+) marked\. Like (\d+), Unsure (\d+), Dislike (\d+)\.$", text, re.M)
if not hdr:
    fail("header Counts line not found in answers file")
else:
    log("answers-file header says: %s" % hdr.group(0))

section = None
marks = []  # (source_id, short_statement, mark, note)
ranking = []
written = []  # (label, question, text)
i = 0
while i < len(lines):
    line = lines[i]
    if line.startswith("## "):
        section = line[3:]
    elif section in ("Dislike", "Unsure", "Like") and line.startswith("| "):
        cells = parse_table_row(line)
        if cells[0] == "ID":
            pass
        elif len(cells) != 3:
            fail("mark row with %d cells: %r" % (len(cells), line))
        else:
            marks.append((cells[0], cells[1], section, cells[2]))
    elif section and section.startswith("Ranking"):
        m = re.match(r"^(\d+)\. (.*)$", line)
        if m:
            ranking.append((int(m.group(1)), m.group(2)))
    elif section == "Written answers (verbatim)":
        m = re.match(r"^\*\*(\S+)\*\* (.*)$", line)
        if m:
            label, question = m.group(1), m.group(2)
            # expect: blank line, then "> answer"
            if lines[i + 1] != "" or not lines[i + 2].startswith("> "):
                fail("written answer %s not followed by blank + '> ' line" % label)
            else:
                written.append((label, question, lines[i + 2][2:]))
    i += 1

# ---------- counts ----------
counts = {
    "marks": len(marks),
    "Like": sum(1 for x in marks if x[2] == "Like"),
    "Unsure": sum(1 for x in marks if x[2] == "Unsure"),
    "Dislike": sum(1 for x in marks if x[2] == "Dislike"),
    "written answers": len(written),
    "ranked lines": len(ranking),
}
for k, want in EXPECTED.items():
    got = counts[k]
    if got != want:
        fail("count %s: expected %d, got %d" % (k, want, got))

if hdr and (int(hdr.group(1)), int(hdr.group(2)), int(hdr.group(3)), int(hdr.group(4))) != (
    counts["marks"], counts["Like"], counts["Unsure"], counts["Dislike"]
):
    fail("header counts differ from counted rows")

ids = [x[0] for x in marks]
if len(set(ids)) != len(ids):
    fail("duplicate item IDs in answers file")
if [r for r, _ in ranking] != list(range(1, len(ranking) + 1)):
    fail("ranking numbers are not 1..n in order")

# ---------- match each mark to full wording ----------
rows = []
for n, (sid, short, mark, note) in enumerate(marks, start=1):
    full = full_wording.get(sid)
    if full is None:
        fail("no full wording for item " + sid)
        continue
    if not full.startswith(short):
        # answers file cuts at 110 chars; short must be a prefix of full
        fail("short wording is not a prefix of full wording for %s: %r vs %r" % (sid, short, full))
    if len(short) > SHORT_LIMIT:
        fail("short wording longer than %d for %s" % (SHORT_LIMIT, sid))
    if len(full) <= SHORT_LIMIT and full != short:
        fail("full wording fits in %d but differs from short for %s" % (SHORT_LIMIT, sid))
    rows.append((n, sid, full, mark, note))
log("marks matched to full wording: %d" % len(rows))
log("marks whose wording was shortened in the answers file (full wording used): %d"
    % sum(1 for (_, _, full, _, _), (_, short, _, _) in zip(rows, marks) if full != short))

# ---------- written-answer questions cross-check with questionnaire ----------
q_text = read_text(QUESTIONNAIRE)
for label, question, _ in written:
    if label.startswith("D"):
        if ("Question: " + question) not in q_text:
            fail("question for %s not found in questionnaire file: %r" % (label, question))
    else:
        if question not in q_text:
            fail("question for %s not found in questionnaire file: %r" % (label, question))

# ---------- write CSVs (only if no failure so far) ----------
if not failures:
    os.makedirs(OUT, exist_ok=True)
    with open(OUT + "/his-answers-extract.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["row", "source_id", "item_wording", "mark", "note"])
        for r in rows:
            w.writerow(r)
    with open(OUT + "/his-written-answers.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["row", "question", "his_exact_text"])
        for n, (_, q, t) in enumerate(written, start=1):
            w.writerow([n, q, t])
    with open(OUT + "/his-ranking.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["rank", "wording"])
        for r, t in ranking:
            w.writerow([r, t])

    # read back and verify notes byte for byte against the answers file
    with open(OUT + "/his-answers-extract.csv", "r", encoding="utf-8", newline="") as f:
        back = list(csv.reader(f))[1:]
    if len(back) != EXPECTED["marks"]:
        fail("read-back row count %d" % len(back))
    for (n, sid, full, mark, note), b in zip(rows, back):
        if b != [str(n), sid, full, mark, note]:
            fail("read-back mismatch at row %d (%s)" % (n, sid))
        # the exact cell text must appear in the source file line
        if note != "" and ("| " + note + " |") not in text:
            fail("note for row %d (%s) not found byte-for-byte in answers file" % (n, sid))
    with open(OUT + "/his-written-answers.csv", "r", encoding="utf-8", newline="") as f:
        wb = list(csv.reader(f))[1:]
    for (label, q, t), b in zip(written, wb):
        if b[1] != q or b[2] != t or ("> " + t) not in text:
            fail("written answer read-back mismatch for " + label)
    log("notes non-empty: %d; notes with trailing space kept as-is: %d"
        % (sum(1 for r in rows if r[4] != ""), sum(1 for r in rows if r[4].endswith(" "))))
    log("written answers with trailing space kept as-is: %d" % sum(1 for w_ in written if w_[2].endswith(" ")))

# ---------- log ----------
out_log = []
out_log.append("his-answers-extract.log")
out_log.append("script: extract-his-answers.py (run with python3 -I -B)")
out_log.append("")
for k in ["marks", "Like", "Unsure", "Dislike", "written answers", "ranked lines"]:
    out_log.append("%s: %d (expected %d) %s" % (k, counts[k], EXPECTED[k], "OK" if counts[k] == EXPECTED[k] else "MISMATCH"))
out_log.append("")
out_log.extend(log_lines)
out_log.append("")
out_log.append("RESULT: " + ("FAIL (%d problems)" % len(failures) if failures else "PASS"))
os.makedirs(OUT, exist_ok=True)
with open(OUT + "/his-answers-extract.log", "w", encoding="utf-8", newline="") as f:
    f.write("\n".join(out_log) + "\n")

print("\n".join(out_log))
if failures:
    sys.exit("FAILED: " + "; ".join(failures[:5]))
