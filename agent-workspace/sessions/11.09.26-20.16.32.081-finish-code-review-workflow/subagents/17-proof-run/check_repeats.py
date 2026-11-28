"""Checks that every REPEAT line in a score file appears word for word in a checker's report (Jackson's Q-a fix: every
REPEAT is listed in the proof-run report). Usage: python3 -I check_repeats.py SCORE.txt REPORT.md
Exit 0 all listed (or none); 1 any missing (each printed); 2 unreadable."""
import sys


def main(argv):
    if len(argv) != 2:
        print("usage: check_repeats.py SCORE.txt REPORT.md", file=sys.stderr)
        return 2
    try:
        repeats = [l.strip() for l in open(argv[0]) if l.startswith("REPEAT ")]
        report = open(argv[1]).read()
    except OSError as e:
        print(f"CANNOT READ: {e}", file=sys.stderr)
        return 2
    missing = [r for r in repeats if r not in report]
    for r in missing:
        print("NOT IN REPORT:", r)
    print(f"{len(repeats) - len(missing)} of {len(repeats)} REPEAT lines in the report")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
