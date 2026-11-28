#!/bin/bash
# Runs every command the draft-2 spec and plan name that can run now (read-only, or in selfcheck/scratch) and writes
# "$ command", its output and its exit code to commands-run.txt. Run: bash run_commands.sh
J=/Users/andre.richardson/Documents/jackson-richards
B=$J/pv-arichards/battery-harness
F=$J/checks/2026-11-06-skill-router-facts
S=$F/draft2-selfcheck
SC=$S/scratch
OUTF=$S/commands-run.txt
: > $OUTF
run() { echo "\$ $1" >> $OUTF; eval "$1" >> $OUTF 2>&1; echo "[exit $?]" >> $OUTF; echo >> $OUTF; }
run "claude --version"
run "python3 --version"
run "jq --version"
run "python3 -I $B/tools/test_check_commands_run.py"
run "python3 -I $B/tools/test_check_named_skills.py"
run "python3 -I $B/tools/check_named_skills.py --text \"/handoff /supermatt:handoff\""
run "python3 -I $B/tools/check_named_skills.py --text \"/reasoning-services:reasoning-guide /jx-research /agent-protocols:spec-driven-development /anthropic-skills:doubt-driven-development /agent-protocols:source-driven-development /bat-incremental-implementation /sdlc-assist:planning-and-task-breakdown\""
run "grep -c '\"type\": \"command\"' $F/probe-logs/probe-settings.json"
run "python3 -I $S/inspect_transcript.py /Users/andre.richardson/.claude/projects/-private-tmp-claude-501-router-probe-proj/04ec40c1-84ae-4bd9-b600-233e469c2ac0.jsonl"
run "python3 -I $S/inspect_transcript.py /Users/andre.richardson/.claude/projects/-private-tmp-claude-501-router-probe-proj/6352b754-9886-47d3-98bf-fb885da720e3.jsonl"
run "grep -c 'toolu_018HW4KumEcVy59Vmhe3D1wj' $F/probe-logs/PreToolUse.jsonl"
run "python3 -I $S/count_plugin_agents.py"
run "ls -la /Users/andre.richardson/.claude/agents"
run "grep -L '^tools:.*Skill' $B/.claude/agents/*.md"
run "grep -c '^tools:.*Skill' $SC/agent-with.md"
run "grep -c '^tools:.*Skill' $SC/agent-without.md"
run "find $SC/standin/template -type f"
run "cmp $SC/a.py $SC/a.py.before"
run "cmp $SC/a.py $SC/b.py"
run "grep -c '^Result: PASS' $SC/receipt-good.md"
run "grep -c '^Result: PASS' $SC/receipt-bad.md"
run "grep -c '^Blocking: 0' $SC/receipt-good.md"
run "grep -c '^Blocking: 0' $SC/receipt-bad.md"
run "grep -c '^U[0-9]' $SC/results-good.md"
run "grep -c '^U[0-9]' $SC/results-short.md"
run "python3 -I $SC/standin_test.py"
run "python3 -I $SC/standin_test_nopath.py"
run "grep -n 'claude -p' $F/probe-logging.md"
run "ls $F/probe-logs/R1.stream.jsonl $F/probe-logs/R2.stream.jsonl $F/probe-logs/R3.stream.jsonl"
run "ls -d $F/router-proto-copy $F/router-proto-attack-copy"
run "cd $F/router-proto-copy && python3 -I test_proto.py"
run "python3 -I $S/extract_fixtures.py"
run "wc -l $S/fixtures/session-log-skill-call.jsonl $S/fixtures/session-log-typed-skill.jsonl"
run "wc -c /Users/andre.richardson/.claude/skills/jx-research/SKILL.md /Users/andre.richardson/.claude/skills/bat-incremental-implementation/SKILL.md /Users/andre.richardson/.claude/plugins/cache/reasoning-services-marketplace/reasoning-services/2.4.0/skills/reasoning-guide/SKILL.md"
exit 0
