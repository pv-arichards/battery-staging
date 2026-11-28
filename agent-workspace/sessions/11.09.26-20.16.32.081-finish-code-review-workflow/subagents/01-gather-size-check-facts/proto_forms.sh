cd /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs || exit 1
FILES=$(find . -maxdepth 2 -type f -name '*.md' | sort)
echo "files searched: $(echo "$FILES" | wc -l) (plan, spec, checklist .md files at depth 2)"
for pat in '(^|[ *])Accept:' 'Done when|done when|Done-when|done-when' 'Acceptance criteri|Acceptance' '^[[:space:]]*[-*] \[[ xX]\]' 'Pass when|Test:|Check:|Proof:|Done:|[Dd]one point|[Dd]one-point|Size:|Needs:'; do
  echo "## $pat"
  echo "$FILES" | xargs grep -cE -e "$pat" | grep -v ':0$' | sort -t: -k2 -nr | head -12
done
