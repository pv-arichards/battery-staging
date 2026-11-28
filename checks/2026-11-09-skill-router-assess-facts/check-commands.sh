#!/bin/bash
# check-commands.sh: the pass/fail command for each task in
# battery-harness/docs/specs/2026-11-09-skill-router-restart/plan.md (draft 3).
# Why: Jackson, 2026-11-06 (record line 253): "You will have a plan in place that guides every single sequential step that you take".
#      Every task's Check in the plan is one line here, so each can be run on good and bad stand-in files before any task runs.
# Use:  bash check-commands.sh <name> [args]      exit 0 = pass, anything else = fail
#       names: t1 t2 review t7 t8 t9 fingerprint
# By hand: F2DIR=<folder> bash check-commands.sh t1   (F2DIR defaults to the real facts folder)
J=/Users/andre.richardson/Documents/jackson-richards
B=$J/pv-arichards/battery-harness
P=${PROTODIR:-$J/checks/2026-11-06-skill-router-facts/router-proto-copy}
F=${F2DIR:-$J/checks/2026-11-09-skill-router-assess-facts}

case "$1" in
fingerprint)  # fingerprint <outfile>: SHA-256 of the files no task may change
  out=$2
  { find "$P" -type f ! -path '*/__pycache__/*' ! -name '*.pyc' | sort
    find "$B/tools" -type f ! -path '*/__pycache__/*' ! -name '*.pyc' | sort
    find "$B/.claude/agents" -type f | sort
    echo "$HOME/.claude/settings.json"
  } | while read -r f; do shasum -a 256 "$f"; done > "$out"
  test -s "$out" ;;
t1)  # inventory exists, every path in it exists, before-fingerprint saved
  test -s "$F/inventory.md" && test -s "$F/inventory-paths.txt" && test -s "$F/fingerprint-before.txt" || exit 1
  ! (while read -r p; do test -e "$p" || echo MISSING "$p"; done < "$F/inventory-paths.txt" | grep -q MISSING) ;;
t2)  # five replay outputs, risk-lines list, five table rows each saying what the script ran against
  for x in a b c d e; do test -s "$F/replay-out-$x.txt" || exit 1; done
  test -s "$F/replay-risk-lines.txt" || exit 1
  test "$(grep -c -E '^\| [a-e] \| .*\| (PROTO code|model of old design|both) \|' "$F/replay.md")" = 5 ;;
review)  # review <file name in PROTO or tools> <review file>: states the real line count; five labels each cited or "none found"
  src=$2; rv=$F/$3
  if test -f "$P/$src"; then path=$P/$src; else path=$B/tools/$src; fi
  n=$(wc -l < "$path" | tr -d ' ')
  head -1 "$rv" | grep -qx "Read: $src lines 1 to $n of $n" || exit 1
  for l in Correctness Readability Architecture Security Performance; do
    line=$(grep -m1 "^$l:" "$rv") || exit 1
    echo "$line" | grep -q -E "none found after reading lines 1 to $n|$src:[0-9]+" || exit 1
  done ;;
t7)  # tamper table: T1..T12 and X1..X7 each once, each with a "how shown" value
  t="$F/tamper-table.md"; test -s "$t" || exit 1
  for i in 1 2 3 4 5 6 7 8 9 10 11 12; do test "$(grep -c -E "^\| T$i \|" "$t")" = 1 || exit 1; done
  for i in 1 2 3 4 5 6 7; do test "$(grep -c -E "^\| X$i \|" "$t")" = 1 || exit 1; done
  test "$(grep -c -E '^\| (T|X)[0-9]+ \|.*\| (replayed against PROTO code|replayed against model|read in code|saved docs only|not run live) \|' "$t")" = 19 ;;
t8)  # docs recheck: the ids the table cites (D1, D2, ...) equal the ids rechecked, and there is at least one
  a=$(grep -o -E '\bD[0-9]+\b' "$F/tamper-table.md" | sort -u)
  b=$(grep -o -E '^D[0-9]+ (current|changed|could not check)' "$F/docs-recheck.md" | cut -d' ' -f1 | sort -u)
  test -n "$a" && test "$a" = "$b" ;;
t9)  # after-fingerprint equals before-fingerprint (no file changed)
  bash "$0" fingerprint "$F/fingerprint-after.txt" && diff -q "$F/fingerprint-before.txt" "$F/fingerprint-after.txt" >/dev/null ;;
*) echo "usage: check-commands.sh t1|t2|review|t7|t8|t9|fingerprint"; exit 2 ;;
esac
