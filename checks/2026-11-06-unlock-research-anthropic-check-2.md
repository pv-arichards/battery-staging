# Check receipt 2: unlock-research/anthropic.md (revision 2)

Checked 2026-11-06 by a separate adversarial agent. Read-only except this receipt.
File checked: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/unlock-research/anthropic.md (329 lines)
Prior receipt: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-unlock-research-anthropic-check.md

## VERDICT: PASS (0 blocking, 8 minor)

## Method
- Script extracted every double-quoted string of 12+ chars from the file (ellipsis-split), normalised markdown links/backticks/bold, and fixed-string searched all of H, SK and U. Result: every source quote found. The only non-matches are the file's own scare-quotes and paraphrases in quote marks that are not attributed to a source (lines 9, 10, 14, 97, 123, 157, 243, 249, 258, 283, 284, 316).
- Second script compared each quote's actual line number to the line numbers cited on the same file line. Result: all match, except three offsets of 1-2 lines on a section title or a range (line 70 range 951-955 covers it; line 129 cites 953, text at 953; line 203 "Evaluate and iterate" is the heading at skills.md:951, cited :953 for the next sentence). No wrong-line citations.
- Opened by hand: hooks.md 416, 434, 658-661, 680-691, 732-737, 763, 798, 904, 949-955, 989-1025, 1557-1590, 1735, 1741, 1945-1966, 1995-2009, 2082-2085, 2159, 2351-2404, 2591-2618, 2622-2714, 2744-2748, 2814, 2900-2990, 3873-3888, 3917, 3974-3981, 4012-4023; hooks-guide 415-447, 827, 949, 957, 972, 976, 985; sub-agents 234, 303, 306, 590, 757-767; tools-reference 30, 53, 593-601; permission-modes 53, 294-326, 664; goal 38, 56, 120, 126, 173, 181; best-practices 247-280; skills 391-414, 489-494, 605-643, 795-814, 893, 951-970, 1218; plugins-mods-reference 92-109, 372; plugins-mods-events 98-120, 282, 292; U permissions 658, 660; U plugin-evals 21-23, 184-194, 223, 235-237, 461, 483, 571-584; U live-hooks 386-392.
- Hashes: sizes and SHA-256 of all 8 U files match the table (shasum run this turn). goal.md: saved SHA prefix 752950e95dee equals a live curl of https://code.claude.com/docs/en/goal.md run this turn (claim at line 39 now confirmed).
- Live vs saved: onFailure sentence (live hooks.md:916) and the "no effect" list (live 963-966) are identical to saved 904 / 951-954. auth_storage_failure exists only in live hooks.md; "Recently blocked" only in live best-practices. Consistent with line 16.

## Prior findings: all 15 confirmed fixed
- B-1 (only PreToolUse fails closed): fixed. 0.3 and M2 now say command/http hooks on every event except Stop, SubagentStop, TaskCompleted, TeammateIdle, async. grep for "only fail-closed|only place" finds nothing. Quotes 904, 949, 951-954 verbatim.
- B-2 (-p fix): fixed. Design A now cites 2003-2008 (PreToolUse allow + updatedInput); PermissionRequest explicitly NOT shown to fix it (2082). Line 2001 quote verbatim. See new minor F2 on how the guard is worded.
- B-3 (Design B start path): fixed. M11 states the skill `context: fork` path is NOT ESTABLISHED; open item added; Design B step 2 and its "against" list guard it.
- B-4 (CLAUDE_SKILL_DIR line): fixed. Now SK 489 and 494; both open the right text; hooks/metadata not substituted is stated; gap is an open item.
- M-1 reworded. M-2 quotes now verbatim (3917, 4014, hooks-guide 972 sentences separate). M-3 tagged ⁱⁿᶠ. M-4 Stop/TaskCompleted crash tagged ⁱⁿᶠ. M-5 cites :23. M-6 phrase deleted. M-7 "Opus 5+" gone; Sonnet 5.5 sentence tagged ⁱⁿᶠ. M-8 caveat at 737 quoted, PreToolUse example 763 and TaskCreated example (2631-2642, no permission_mode) verified. M-9 plan-file write failure and guard added to Design A. M-10 third bullet added to 0.2. M-11 Design D labelled "not built only from verified mechanisms".

## M2 event table vs hooks.md:904-955 and each event's section: correct
Every "src" row is verbatim: PreToolUse (989+949), UserPromptSubmit (949), PermissionRequest (990 "isn't honored" + 949 "denies the request"), Stop/SubagentStop/TaskCompleted/TeammateIdle excluded (953), async excluded (954). Every ⁱⁿᶠ row follows from the table: UserPromptExpansion 994 "Blocks the expansion", TaskCreated 998 "Rolls back", PostToolBatch 1004 "Stops the agentic loop", ConfigChange 1000 "Blocks the configuration change... (except policy_settings)", PostToolUse 1002 "Shows stderr to Claude; the tool already ran". Each event's own section agrees (2655, 2404, 2965, 1580-1590). Note: hooks.md also lists `mcp_tool` as a hook type; the file does not claim onFailure covers it (not stated either way in 904), so no error.

## M15 (ConfigChange) lines: correct as quoted
2916, 2926, 2965, 2979, 2981 verbatim. "onFailure not excluded" correct (951-954 lists no ConfigChange). Wording issue in designs: see F1.

## Findings

### Minor
- F1. Location: Design A step 8 ("blocks edits to settings and .claude/skills/ files") and Design C step 5. Evidence: hooks.md:2965 says a block means "the new settings are not applied to the running session"; the file on disk is still changed. 2981: a blocked change surfaces no message. So the hook protects the running session, not the file; a changed settings.json takes effect next session. M15 itself states this correctly; the design steps do not. Fix: reword to "stops an edited settings or skill file from taking effect in this session"; add "Fails if the edit persists to the next session; guard: PreToolUse deny on Write/Edit/Bash to settings paths (ⁱⁿᶠ)".
- F2. Location: Design A "Fails in -p runs" guard. Evidence: the quote "A PreToolUse hook satisfies that requirement when it... Returns permissionDecision: allow together with updatedInput" elides hooks.md:2005-2006 ("Reads the tool's input from stdin"; "Collects the answer through your own UI"). Also U permissions.md:658 says allow+updatedInput on ExitPlanMode "still runs without a prompt", which skips the human approval in step 7. Fix: quote 2003-2008 whole, say the hook must collect an answer through its own UI, and note that returning allow replaces the human approval, so use it only in -p runs.
- F3. Location: Design A "Strongest case for" says "the recorders and gates are all on events where onFailure: block really blocks". Step 5's recorder is PostToolUse, which the file's own M2 table says cannot fail closed. Fix: say "all but step 5, covered by step 6".
- F4. Location: Design A step 4 ("until every before-building check from the skill appears in the plan"). Evidence: how a hook gets the skill's checks is NOT ESTABLISHED (M12, open item 10), and Design A's Sources omit M12 and its "against" list omits this failure, unlike Design C. Fix: add M12 to Sources and the C-style guard (router-owned list keyed by skill name).
- F5. Location: Design A step 1. The allowlist names Skill, ExitPlanMode but not EnterPlanMode, while the guard tells the agent to call EnterPlanMode. The phrase "Monitor needs its own matcher" conflicts with M2 (live hooks.md:388: a Bash-matcher PreToolUse hook does run on Monitor commands and can deny; only allow/updatedInput and PostToolUse differ). Fix: add EnterPlanMode to the allowlist; drop or correct the Monitor phrase (an allowlist deny covers Monitor anyway).
- F6. Location: 0.3 line 14 "works ... on every event except". On events where exit 2 does not block (PostToolUse, StopFailure, Notification, etc.) the switch gives nothing (949 "does what exit code 2 does on that event"). M2's table says so for PostToolUse; 0.3 reads broader. Fix: "gives a block only on events where exit 2 blocks, minus these exclusions".
- F7. Untagged small inferences: line 65 lists `Skill` as matched by 1735 (that line names no Skill; supported by 1557 instead); line 91 "Only reads are affected"; line 117 "(a deny still works)"; line 205 uses single quotes inside a quote where the source (plugin-evals.md:235) uses double quotes. Fix: cite 1557 for Skill; tag the other two ⁱⁿᶠ.
- F8. Location: Design C step 4 ("plus commit/hand-back"). Recognising a commit means parsing Bash commands, which M2 line 89 says is unreliable for the `if` filter. The step has no guard. Fix: tag ⁱⁿᶠ and add "Fails if a commit is run via a wrapper; guard: deny Bash after unlock except an allowlist, or gate on git-hook instead of command text".

### Blocking
None.

## Blocking list (for caller)
None. Verdict PASS. F1-F8 are minor and can be fixed in the next edit.
