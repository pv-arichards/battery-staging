# Check receipt 3: unlock-research/anthropic.md (revision 3), F1-F8 only

Checked 2026-11-06 by a separate agent. Read-only except this receipt.
File checked: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/unlock-research/anthropic.md (332 lines)
Prior receipt: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-unlock-research-anthropic-check-2.md
Scope: only F1-F8 and lines touched by their fixes. Sources opened this turn: hooks-build/research/source/ (H) and unlock-research/sources/ (U), plus skills.md (SK).

## VERDICT: FAIL (all 8 findings fixed; 1 wrong line cite introduced on a touched line)

## F1: FIXED
Line 256 (Design A step 8) and line 287 (Design C step 5) now say the ConfigChange hook stops an edited file "from taking effect in this session" and add a PreToolUse deny on settings/skill paths tagged ⁱⁿᶠ. Failure bullets added at lines 264 and 298. Line 216/217 quotes verbatim: hooks.md:2965 "When blocked, the new settings are not applied to the running session."; 2916 and 2926 match.

## F2: FIXED
Line 262 now quotes the 3-step list from hooks.md:2005-2007 (cited 2003-2008) in full, states the hook must collect the approval through its own UI, that allow replaces the human approval, use only in -p runs, and that PermissionRequest is not shown to fix it (hooks.md:2082 "Runs when Claude Code is about to ask you for permission"). Line 255 repeats this. Quote is verbatim apart from the markdown list numbering, which the file discloses ("list items joined"). hooks.md:2009 "Returning "allow" alone is not sufficient" verbatim at line 116.

## F3: FIXED
Line 258 now reads "...except the step 5 recorder (PostToolUse), which step 6 covers by denying when the receipt is absent."

## F4: FIXED
Design A Sources (line 257) now include M12; line 263 adds the failure "list of before-building checks cannot be found" with the guard (router-owned list keyed by skill name, or plugin-root path route). Step 4 (line 252) says how a hook finds the file is NOT ESTABLISHED.

## F5: FIXED on substance, but see NEW-1 for the cite
Line 249: allowlist now includes EnterPlanMode (H tools-reference.md:30 confirms the tool). The wrong "Monitor needs its own matcher" phrase is gone; it now says a no-matcher hook runs on Monitor calls and can deny them, which U live-2026-11-06-hooks.md:394 supports ("with no matcher, the hook gets the Monitor call's own input") and 392 ("A hook that runs for a Monitor command can deny it").

## F6: FIXED
Line 14 now says the switch "gives a real block only on events where exit 2 blocks, minus Stop, SubagentStop, TaskCompleted, TeammateIdle and background hooks", and that on PostToolUse it gives nothing (ⁱⁿᶠ, 949 + 1002). hooks.md:949, 951-955, 1002 verified.

## F7: FIXED
- Line 65: Skill now cited to hooks.md:1557 (text verified: "a PreToolUse hook matching the Skill tool fires only when Claude calls the tool"); 1735 cited only for "any tool name" (verified, plus Write/Edit/ExitPlanMode named there).
- Line 91 "Only reads are affected" tagged ⁱⁿᶠ (1741 verified).
- Line 117 "(a deny still works)" tagged ⁱⁿᶠ with hooks-guide.md:972 (verified).
- Line 203 now uses double quotes: "can never pass without the plugin, so counting it would push the without-arm toward zero" is a verbatim substring of U plugin-evals.md:235.

## F8: FIXED
Line 286 tags the commit-recognition clause ⁱⁿᶠ and cites M2 line 89 (hooks.md:434 `if` filter best-effort, verified). Line 297 adds the failure and guard (deny Bash after unlock except an allowlist, or gate on a git hook).

## New problems introduced by the fixes

### NEW-1 (wrong line cite, minor): line 249
Text: "A hook with no matcher also runs on Monitor calls and can deny them (U live-2026-11-06-hooks.md:388-392)".
Evidence: the "no matcher" sentence is at U live-2026-11-06-hooks.md:394 (grep -n this turn). Lines 388-392 hold the section heading (388), the Bash-matcher paragraph (390) and "A hook that runs for a Monitor command can deny it..." (392). The no-matcher claim is outside the cited range.
Fix: change the cite to 388-394.

### NEW-2 (weak cite, not counted as fail): line 249
"Allowlist, not blocklist: Bash can write (H hooks.md:434)". Line 434 says the `if` filter is best-effort; it does not say Bash can write. It supports "don't pattern-match Bash" but not the stated clause. This text predates the fixes. Fix: cite it as ⁱⁿᶠ for "Bash can write", keep 434 for the best-effort filter.

## Not-fixed list
None of F1-F8 is unfixed. The FAIL is solely NEW-1 (a wrong line cite on a line the F5 fix touched). Apply the one-cite fix and it passes.

## Non-verbatim quotes on touched lines
None found. Quotes opened: hooks.md 949, 951-955, 1557, 1735, 1741, 2005-2009, 2082, 2916, 2926, 2965, 2979-2981, 904, 1945; hooks-guide 972; U permissions 658; U plugin-evals 235; SK skills 951-953.
- Orchestrator fix after check-3 (2026-11-06): line 249 cite changed to live-2026-11-06-hooks.md:388-394 (line 394 holds the no-matcher sentence, shown above) and "Bash can write" tagged ⁱⁿᶠ. Verified by sed/grep.
