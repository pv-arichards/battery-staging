"""Decides whether one practice set passed (plan "Proof run, draft 2", step 7): the loop result says complete true, the
meaning result (when the file exists) says complete true, and the score file ends with exit=0.
Usage: python3 -I check_set.py RESULT.json MEANING.json SCORE.txt   Exit 0 pass; 1 fail (each reason printed); 2 unreadable."""
import json, sys


def reasons(result, meaning, score_lines):
    """The list of reasons the set fails; empty when it passes."""
    out = []
    if result.get("complete") is not True:
        out.append("loop result not complete: notRun=%r failed=%r" % (result.get("notRun"), result.get("failed")))
    if meaning is not None and meaning.get("complete") is not True:
        out.append("meaning result not complete: notRun=%r failed=%r" % (meaning.get("notRun"), meaning.get("failed")))
    if not score_lines or score_lines[-1].strip() != "exit=0":
        out.append("score did not exit 0: %s" % (score_lines[-1].strip() if score_lines else "empty score file"))
    return out


def main(argv):
    if len(argv) != 3:
        print("usage: check_set.py RESULT.json MEANING.json SCORE.txt", file=sys.stderr)
        return 2
    try:
        result = json.load(open(argv[0]))
        meaning = json.load(open(argv[1]))
        score_lines = open(argv[2]).read().splitlines()
    except (OSError, ValueError) as e:
        print(f"CANNOT READ: {e}", file=sys.stderr)
        return 2
    found = reasons(result, meaning, score_lines)
    for r in found:
        print("FAIL REASON:", r)
    print("SET PASS" if not found else "SET FAIL")
    return 0 if not found else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
