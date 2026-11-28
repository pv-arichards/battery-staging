"""Report the longest function in each Python file and exit 1 when any function is over the limit (default 40 lines).

Why: Jackson, 2026-11-06: "40 lines" for function size and "use the Single Respon Princ for funcs so that agents are
reading atomic intentional files and funcs" (B/AGENTS.md:103, "Small pieces, never the whole thing at once").
By hand:  python3 -I max_function_lines.py [--limit N] file.py|folder [...]     Exit 0 only when every function fits; a folder means its .py files.
"""
import ast
import glob
import os
import sys

DEFAULT_LIMIT = 40  # from B/AGENTS.md:103 (Jackson: "40 lines")


def function_lengths(path):
    """Return a list of (name, first_line, line_count) for every function and method in the file."""
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    out = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out.append((node.name, node.lineno, node.end_lineno - node.lineno + 1))
    return out


def parse_args(argv):
    limit, files = DEFAULT_LIMIT, []
    i = 0
    while i < len(argv):
        if argv[i] == "--limit":
            limit = int(argv[i + 1])
            i += 2
        else:
            files.append(argv[i])
            i += 1
    return limit, files


def expand(paths):
    """A folder stands for every .py file directly inside it."""
    out = []
    for p in paths:
        out += sorted(glob.glob(os.path.join(p, "*.py"))) if os.path.isdir(p) else [p]
    return out


def main():
    limit, files = parse_args(sys.argv[1:])
    files = expand(files)
    if not files:
        print("usage: max_function_lines.py [--limit N] file.py ...")
        return 2
    bad = 0
    for path in files:
        lens = function_lengths(path)
        longest = max(lens, key=lambda t: t[2]) if lens else ("(none)", 0, 0)
        over = [t for t in lens if t[2] > limit]
        print("%s: longest %s at line %d, %d lines; %d over %d" % (path, longest[0], longest[1], longest[2], len(over), limit))
        for name, line, n in over:
            print("    OVER  %s (line %d) is %d lines" % (name, line, n))
        bad += len(over)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
