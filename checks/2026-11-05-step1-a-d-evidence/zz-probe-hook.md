---
name: zz-probe-hook
description: Test-only probe for review-train test 1(a). Do not use for any task.
tools: Bash
model: haiku
effort: low
hooks:
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-05-step1-a-d-evidence/hook.sh"
---
Run exactly the Bash command you are given, once. Then report the exact tool result text you received, word for word. Do not retry and do not run anything else.
