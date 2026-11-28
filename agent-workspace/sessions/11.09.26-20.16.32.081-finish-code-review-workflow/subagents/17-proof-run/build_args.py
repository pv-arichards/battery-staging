"""Builds loop.js args for one practice set from the real files (plan "Piece 3 in detail", "Proof run, draft 2", step 1).
Usage: python3 -I build_args.py SET OUT.json   (SET: known-pass, known-fail or known-fail-writing). maxAgents is 10 (Jackson: "10 per set (Recommended)").
Exit 0 written; exit 2 unknown set or a file missing."""
import json, os, sys
T = "/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests/targets"
LAYOUT = {
    "known-pass": (["slugify.js", "slugify.test.js"], ["README.md"]),
    "known-fail": (["slugify.js", "slugify.test.js"], ["README.md"]),
    "known-fail-writing": (["release-plan.md"], []),
}


def source_paths(set_name):
    """File name -> real path: targets and README from the set folder, request and criteria from its contract folder."""
    targets, extra = LAYOUT[set_name]
    paths = {n: os.path.join(T, set_name, n) for n in targets + extra}
    for n in ("request.txt", "criteria.txt"):
        paths[n] = os.path.join(T, set_name + "-contract", n)
    return paths, targets, extra + ["request.txt", "criteria.txt"]


def main(argv):
    if len(argv) != 2 or argv[0] not in LAYOUT:
        print("usage: build_args.py SET OUT.json", file=sys.stderr)
        return 2
    paths, targets, context = source_paths(argv[0])
    try:
        files = {n: open(p).read().splitlines() for n, p in paths.items()}
    except OSError as e:
        print(f"CANNOT READ: {e}", file=sys.stderr)
        return 2
    args = {"targets": targets, "context": context, "files": files, "maxAgents": 10}
    with open(argv[1], "w") as fh:
        json.dump(args, fh, indent=1)
    print({n: len(v) for n, v in files.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
