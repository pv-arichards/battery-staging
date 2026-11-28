#!/bin/bash
# Runs every command the draft-3 spec and plan name that can run now (read-only, or in draft3-selfcheck/scratch) and writes
# "$ command", its output and its exit code to commands-run.txt. Run: bash run_commands.sh
J=/Users/andre.richardson/Documents/jackson-richards
B=$J/pv-arichards/battery-harness
F=$J/checks/2026-11-06-skill-router-facts
S=$F/draft3-selfcheck
SC=$S/scratch
OUTF=$S/commands-run.txt
: > $OUTF
run() { echo "\$ $1" >> $OUTF; eval "$1" >> $OUTF 2>&1; echo "[exit $?]" >> $OUTF; echo >> $OUTF; }
rm -rf $SC/standin && mkdir -p $SC/standin/template $SC/standin/copy
printf 'name: spike-skill-a\n' > $SC/standin/template/SKILL.md
printf 'ALPHA\n' > $SC/standin/template/notes.txt
cp $SC/standin/template/SKILL.md $SC/standin/copy/SKILL.md
# --- versions and Battery tests
run "claude --version"
run "python3 --version"
run "jq --version"
run "python3 -I $B/tools/test_check_commands_run.py"
run "python3 -I $B/tools/test_check_named_skills.py"
run "python3 -I $B/tools/check_named_skills.py --text \"/handoff /supermatt:handoff\""
run "python3 -I $B/tools/check_named_skills.py --text \"/reasoning-services:reasoning-guide /jx-research /agent-protocols:spec-driven-development /anthropic-skills:doubt-driven-development /agent-protocols:source-driven-development /bat-incremental-implementation /sdlc-assist:planning-and-task-breakdown\""
# --- helpers and settings
run "grep -L -E '^tools:(.*[ ,])?Skill[[:space:]]*(,|\$)' $B/.claude/agents/*.md"
run "grep -c '^tools:' $B/.claude/agents/jx-council.md $B/.claude/agents/station-plan.md"
run "ls -la /Users/andre.richardson/.claude/agents"
run "python3 -I $S/count_plugin_agents.py"
run "python3 -I $S/list_settings_hooks.py"
run "shasum -a 256 /Users/andre.richardson/.claude/settings.json"
run "grep -n '^### ' $B/AGENTS.md"
# --- logs and footprint
run "grep -c '\"subtype\":\"compact_boundary\"' /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-pv-arichards-portfolio-intelligence/8fec6519-aacc-4ebd-843e-40c11cbc9e4b.jsonl"
run "python3 -I $S/show_compact_rows.py /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-pv-arichards-portfolio-intelligence/8fec6519-aacc-4ebd-843e-40c11cbc9e4b.jsonl"
run "grep -c 'router-probe' /Users/andre.richardson/.claude.json"
run "ls -d /Users/andre.richardson/.claude/projects/*router*"
run "ls $B/docs/specs/2026-11-03-skill-map-research/prep/rulings.md $B/docs/specs/2026-11-05-copilot-wrapper/review-checklist.md"
# --- the checking scripts themselves
run "python3 -I $S/test_max_function_lines.py"
run "python3 -I $S/test_expect_fail.py"
run "python3 -I $S/max_function_lines.py $B/tools/check_named_skills.py"
run "python3 -I $S/max_function_lines.py $S/s1_s12_check.py $S/s_lib.py $S/s_text.py $S/max_function_lines.py $S/expect_fail.py $S/list_settings_hooks.py $S/show_compact_rows.py"
run "python3 -I $S/max_function_lines.py $S"
# --- dry runs of the command forms the plan uses, on stand-ins (pass and fail)
run "grep -q 'name: spike-skill-a' $SC/standin/template/SKILL.md"
run "grep -q 'name: spike-skill-z' $SC/standin/template/SKILL.md"
run "ls -l $SC/standin/template/SKILL.md $SC/standin/template/notes.txt > $SC/standin/listing.txt"
run "ls -l $SC/standin/template/SKILL.md $SC/standin/template/missing.txt > $SC/standin/listing-bad.txt"
run "shasum -a 256 $SC/standin/template/SKILL.md $SC/standin/template/notes.txt > $SC/standin/tests.sha256"
run "shasum -a 256 -c $SC/standin/tests.sha256 > $SC/standin/recheck.txt"
run "printf 'changed\n' >> $SC/standin/template/notes.txt"
run "shasum -a 256 -c $SC/standin/tests.sha256 > $SC/standin/recheck-bad.txt"
run "diff -r -x runs -x __pycache__ $SC/standin/template $SC/standin/copy > $SC/standin/copies.txt"
run "grep -c '^Overall: ' $SC/standin/template/SKILL.md"
printf 'Result: PASS\nBlocking: 0\n' > $SC/standin/receipt-good.md
printf 'Result: PASS\nBlocking: 3\n' > $SC/standin/receipt-bad.md
run "test \"\$(grep -c -E '^(Result: PASS|Blocking: 0)\$' $SC/standin/receipt-good.md)\" = \"2\""
run "test \"\$(grep -c -E '^(Result: PASS|Blocking: 0)\$' $SC/standin/receipt-bad.md)\" = \"2\""
run "python3 -I $S/expect_fail.py -- python3 -I $SC/standin/no_such_test.py"
