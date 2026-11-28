#!/bin/bash
# Test 2: read-only. Prints only folder names, dates, SessionStart counts, and path strings containing handoff-doc's app id. No other log content.
D="$1"
echo "Folder listing (names only):"; ls "$D"
echo "Broken copy hooks.json mtime: $(stat -f '%Sm' -t '%Y-%m-%d %H:%M:%S' "$D/rpm/plugin_01EeW65bKBVrTxXeePEi5xbA/hooks/hooks.json")"
find "$D" -path '*/.claude/projects/*' -name '*.jsonl' -print0 | while IFS= read -r -d '' L; do
  rel="${L#$D/}"; n="${rel%%/*}"
  printf 'log %s date %s SessionStart-records %s\n' "$n" "$(stat -f %Sm -t %Y-%m-%d "$L")" "$(grep -c '"hookEvent":"SessionStart"' "$L")"
done
for s in "$D"/*/; do
  n=$(basename "$s")
  grep -rhoE '[A-Za-z0-9/._ -]{0,80}plugin_01EeW65bKBVrTxXeePEi5xbA' "$s" 2>/dev/null | sed -E 's|^.*(/T/[^/]*/[^/]*/)|…\1|' | sort -u | sed "s/^/  path in $n: /"
done
