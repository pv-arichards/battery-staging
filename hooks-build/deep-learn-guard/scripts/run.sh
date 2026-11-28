#!/bin/bash
# deep-learn-guard entry point (bash 3.2 compatible). Arg 1: event key.
# If python3 can't run, every event fails closed here, without python:
#   prompt  -> decision "block"            (UserPromptSubmit, REF L1368-1402)
#   stop    -> continue:false + stopReason  (JSON output, REF L955)
#   subagent-start -> static brief; session-start -> systemMessage (they can't block, REF L876-917)
# On macOS, /usr/bin/python3 is a stub that opens an install dialog when the Command Line Tools
# are missing, so xcode-select is checked before python3 is called.

EVENT="$1"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

python_ok() {
  if [ "$(uname -s)" = "Darwin" ]; then
    /usr/bin/xcode-select -p >/dev/null 2>&1 || return 1
  fi
  command -v python3 >/dev/null 2>&1 || return 1
  python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' >/dev/null 2>&1 || return 1
  return 0
}

if python_ok; then
  exec python3 "$HERE/guard.py" "$EVENT"
fi

REASON="python3 (3.8 or later) is not available to hooks on this machine"
case "$EVENT" in
  prompt)
    printf '{"decision": "block", "reason": "deep-learn-guard blocked this message because it cannot run its checks: %s. Fix that, or disable the plugin in Customize > Plugins."}' "$REASON"
    ;;
  stop)
    printf '{"continue": false, "stopReason": "deep-learn-guard ended this turn because it cannot run its checks: %s. The reply counts as unchecked and rejected."}' "$REASON"
    ;;
  subagent-start)
    printf '{"hookSpecificOutput": {"hookEventName": "SubagentStart", "additionalContext": "This subagent works for Andre\x27s learning workspace. Every sentence that states a fact carries its own label: [Sourced], [Inference], [Judgment] or [Unverified]. Pages this subagent opens do not count as opened for the main conversation. The deep-learn-guard checks are not running (%s), so the main conversation is blocked until that is fixed."}}' "$REASON"
    ;;
  session-start)
    printf '{"systemMessage": "deep-learn-guard could not start: %s. Every message is blocked until this is fixed."}' "$REASON"
    ;;
  *)
    ;;
esac
exit 0
