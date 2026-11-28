#!/bin/bash
# Probe hook for test 1(a). Logs every PreToolUse input; blocks any Bash command naming 'forbidden'.
IN=$(cat)
printf '%s\n' "{\"marker\":\"HOOKMARK-56a9950422a5b74f\",\"input\":$IN}" >> /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-05-step1-a-d-evidence/hook-log.jsonl
if printf '%s' "$IN" | grep -q forbidden; then
  echo "BLOCKED HOOKMARK-56a9950422a5b74f" >&2
  printf '%s\n' "{\"marker\":\"HOOKMARK-56a9950422a5b74f\",\"event\":\"blocked\"}" >> /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-05-step1-a-d-evidence/hook-log.jsonl
  exit 2
fi
exit 0
