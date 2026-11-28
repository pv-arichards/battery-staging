"""Fails when a Markdown file in Battery points at a rules file by line number instead of by rule name. Battery's rule
"Point to rules by name" (battery-harness/AGENTS.md) says to point to a rule by its heading name, never its line number,
because line numbers move whenever the file changes. Takes one argument, the folder to scan (default: the Battery
folder, the parent of the tools/ folder this file sits in). Prints one line per hit as `path:line: text` and gives back
1 if any hit; prints `ok, 0 line-number pointers` and gives back 0 if none. If a folder or file cannot be read it names
it and gives back 2, so a failure never passes silently."""
import os
import pathlib
import re
import sys

SKIP_DIRS = {"memory", "sq-private", ".git", ".enola"}  # memory and sq-private hold Jackson's own saved words
RULES_FILE = r"AGENTS\.md"
# AGENTS.md:63, B/AGENTS.md:63, AGENTS.md:61-63
COLON_FORM = re.compile(RULES_FILE + r":\d+")
# AGENTS.md line 19, AGENTS.md "Some heading" (line 61): the word line or lines plus a number, after an AGENTS.md mention
WORD_FORM = re.compile(RULES_FILE + r"[^\n]*?\blines?\s+\d+")


def is_skipped_file(name):
    """True for files that are not scanned: anything not ending in .md, and his-words* files (Jackson's saved words)."""
    return not name.endswith(".md") or name.startswith("his-words")


def find_markdown(root, errors):
    """Gives back every .md file under root that is not skipped. A folder that cannot be listed is added to errors."""
    found = []
    def on_error(e):
        errors.append(f"{e.filename}: cannot list folder: {e.strerror}")
    for here, dirs, files in os.walk(root, onerror=on_error):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        found += [pathlib.Path(here) / f for f in sorted(files) if not is_skipped_file(f)]
    return found


def line_has_pointer(line):
    """True when the line points at AGENTS.md by line number in one of the forms above."""
    return bool(COLON_FORM.search(line) or WORD_FORM.search(line))


def scan_file(path, errors):
    """Gives back the hits in one file as (line number, text) pairs. A file that cannot be read is added to errors."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        errors.append(f"{path}: cannot read file: {e}")
        return []
    return [(n, ln) for n, ln in enumerate(text.splitlines(), 1) if line_has_pointer(ln)]


def default_root():
    """The Battery folder: the parent of the tools/ folder this file sits in."""
    return pathlib.Path(__file__).resolve().parent.parent


def main(argv):
    """Scans the folder given (or the default), prints the hits, and gives back 0 (none), 1 (hits) or 2 (could not read)."""
    root = pathlib.Path(argv[1]) if len(argv) > 1 else default_root()
    errors = []
    if not root.is_dir():
        print(f"{root}: not a folder, nothing was checked")
        return 2
    hits = 0
    for path in find_markdown(root, errors):
        for n, text in scan_file(path, errors):
            print(f"{path.relative_to(root)}:{n}: {text.strip()}")
            hits += 1
    for e in errors:
        print("ERROR " + e)
    if errors:
        return 2
    if hits:
        return 1
    print("ok, 0 line-number pointers")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
