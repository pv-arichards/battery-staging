# Check receipt: unlock-research/anthropic.md

Checked 2026-11-06 by a separate adversarial agent (read-only except this receipt).
File checked: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/unlock-research/anthropic.md
Method: opened every cited file:line with sed, compared to the quote in the file (fixed-string grep where the quote is plain text; markdown link markup in the source counted as equal to the stripped quote). Checked live vs saved copies by diff. Checked U file sizes and SHA-256.

## VERDICT: FAIL (4 blocking)

## Requested special checks

1. "Skill hooks persist for the rest of the session" (hooks.md:661, skills.md:411): CONFIRMED verbatim.
   - hooks.md:661: "Skill hooks: Claude Code registers them when you or Claude invoke the skill and keeps running them for the rest of the session, on turns after the skill's own turn as well. To have Claude Code remove a hook after its first successful run instead, set once: true on it." Same phrase exists in the live copy.
   - skills.md:411: "...registers when the skill is invoked and keeps running for the rest of the session." Also skills.md:1218 agrees ("from the time the skill is invoked until the session ends").
   - Subagent contrast (hooks.md:660, sub-agents.md:757) also verbatim. Section 0.1 is correct. One unlabeled inference: "The only built-in way to remove one is once: true" (not stated by the docs; see minor M-3).
2. "onFailure has no effect on Stop" (hooks.md:951-953): CONFIRMED verbatim as a quote. The doc's own reason is "exit code 2 on these events sends Claude back to keep working, and Claude can't repair a hook that won't run". BUT the file draws a wrong generalization from it (blocking B-1) and states "A crashed Stop hook = reply ends unchecked" without an inference label (minor M-4).

## Blocking findings

### B-1. "The only fail-closed place is PreToolUse" is contradicted by the cited page
- Location: anthropic.md line 60 ("Also the only place the docs give a fail-closed switch that works") and line 212 ("Rule behind all four (mine): the only fail-closed place is PreToolUse (M2)"). This rule drives all of Designs A-D.
- Evidence: hooks.md:904 says onFailure "block" is set "on a command or http hook" and hooks.md:~941-948: "With "block" set, a failure does what exit code 2 does on that event, except on PermissionRequest, where it denies the request. For example, a PreToolUse failure blocks the tool call and a UserPromptSubmit failure blocks the prompt." The exclusion list (hooks.md:951-955) names only Stop, SubagentStop, TaskCompleted, TeammateIdle, and background (async/asyncRewake) hooks. So UserPromptSubmit, UserPromptExpansion, PermissionRequest and TaskCreated (exit 2 blocks, 2655) are also covered by the switch as written. PreToolUse is not the only fail-closed place.
- Fix: replace with "onFailure: block works on command/http hooks on every event except Stop, SubagentStop, TaskCompleted, TeammateIdle and async hooks (hooks.md:904, ~941-955); PreToolUse is the one that gates tool calls". Re-check Design C/D reasoning that depends on the "only" claim.

### B-2. Design A fix (c) cites a line that does not support it, and the real mechanism is different
- Location: line 225 "(c) in -p runs add a permission host or use the PermissionRequest auto-approve (H hooks.md:2001)" and line 90 quote.
- Evidence: hooks.md:2001 says only: "In non-interactive mode with the -p flag, Claude Code offers them only when the run has a permission host to receive the prompt, such as an Agent SDK canUseTool callback." It says nothing about PermissionRequest. hooks.md:2003-2008 says what satisfies the requirement: "A PreToolUse hook satisfies that requirement when it ... Returns permissionDecision: "allow" together with updatedInput". A PermissionRequest hook only runs when a prompt would appear (2082), and the tool is not offered in -p without a host, so it cannot be shown to fix the problem. Unsupported fact.
- Also line 90's quote "In `-p` mode ExitPlanMode is offered only when the run has a permission host" is not verbatim (it is a paraphrase inside quotation marks; the source reads as above).
- Fix: change (c) to "in -p runs a PreToolUse hook that returns allow with updatedInput on ExitPlanMode satisfies the permission-host requirement (hooks.md:2003-2008)"; drop the PermissionRequest claim; quote 2001 verbatim.

### B-3. Design B's core step (agent frontmatter hooks fire for a `context: fork` skill's subagent) is not established by the cited pages
- Location: Design B steps 1-4 (lines 228-232) and "Strongest case for" (line 234: "No settings change for the inner lock").
- Evidence: sub-agents.md:761 says frontmatter hooks fire "when the agent is spawned as a subagent through the Agent tool or an @-mention, and when the agent runs as the main session via --agent or the agent setting." A skill with `context: fork` + `agent:` (skills.md:409, 795) is a third path that sentence does not list. The file's "Open items" (section 6) do not list this gap, so the design is presented as built only from established mechanisms. Also tools-reference.md:53 says SubagentHandback goes "to subagents that the Agent tool runs locally other than forks" and only in auto mode; whether a skill-forked subagent counts is not addressed (skills.md:799 says context:fork is not a conversation fork, which helps, but the file does not say this).
- Fix: add to section 6: "Whether a user-level agent's frontmatter hooks fire when that agent is started by a skill's context: fork + agent: (sub-agents.md:761 lists other paths only)". Mark Design B step 2 and the "no settings change" claim ⁱⁿᶠ/NOT ESTABLISHED until tested with /hooks or a live run.

### B-4. Wrong line citation for a load-bearing fact (M12) and an unsupported setting of its use
- Location: line 171: "`${CLAUDE_SKILL_DIR}` is substituted in skill text ˢʳᶜ SK skills.md:490".
- Evidence: skills.md:490 is the `${CLAUDE_PROJECT_DIR}` row. `${CLAUDE_SKILL_DIR}` is row 489, and the substitution sentence is skills.md:494 ("Claude Code substitutes `${CLAUDE_SKILL_DIR}` and `${CLAUDE_PROJECT_DIR}` in two places: the skill's markdown content, and Bash rules in the allowed-tools frontmatter"). The fact is real, but the citation opens the wrong line. Under the project rule (ˢʳᶜ must be an opened page that says it) this is a wrong citation. Severity set to blocking because Designs B/C rely on a gate script finding the skill file via this variable.
- Fix: cite SK skills.md:489 and 494. Note the substitution is in skill text/allowed-tools, not in hook command strings or `metadata`; the file does not claim hooks get it, but Design C step 4 (hook reads `metadata`) needs the skill path from somewhere else, so add that as NOT ESTABLISHED.

## Minor findings

- M-1. Line 12: "the diff touched only Monitor-tool matching, PreCompact output, and auto-mode wording" is incomplete. My diff of saved vs live also shows: Notification type `auth_storage_failure` (hooks.md, hooks-guide.md), "Recently denied" renamed "Recently blocked", "denies" changed to "blocks" in auto-mode text, EnterWorktree tool rewrite (tools-reference.md), `--bare` hooks note and `/context all` (best-practices.md), the `effort` row and onFailure line (an Agent SDK pointer appended, hooks.md:916 live) in skills.md/hooks.md. None of these touch a quoted passage; I confirmed the key quotes still exist in the live hooks.md (rest-of-session phrase, "no effect on these hooks", "after its first successful run"). Fix: reword to "differences exist in these areas; no quote in this file changed".
- M-2. Non-verbatim text inside quotation marks:
  - line 128/129: "Prompt hooks send the hook input and your prompt to a Claude model" (H hooks.md:3917). Source: "1. Send the hook input and your prompt to a Claude model, by default the one Claude Code uses for background functionality". Fixed-string grep of the file's quote: 0 hits.
  - line 129: "Agent hooks... spawn a subagent that can read files..." (hooks.md:4014): source reads "an agent hook spawns a subagent that can read files, search code, and inspect the codebase to verify conditions". Meaning intact.
  - line 58: hooks-guide.md:972 quote reorders the two sentences (deny sentence comes first in the source) while joined with "...".
  - line 90 (see B-2).
  Fix: quote exactly or remove quotation marks.
- M-3. Line 9: "The only built-in way to remove [a skill hook] is once: true" is not stated by the docs; unlabeled inference. Fix: tag ⁱⁿᶠ or say "the only way the docs name".
- M-4. Line 121: "A crashed Stop hook = reply ends unchecked" has no label. The docs say only that onFailure has no effect and that "On most events ... Claude Code still carries out the action" (hooks.md:904); the Stop-specific crash outcome is not stated. Fix: tag ⁱⁿᶠ. Same for line 103 "(fail-open on hook crash)" for TaskCompleted.
- M-5. Line 69/193: citation "U plugin-evals.md:21" for "Each run is a real model call that costs money" opens the "[!NOTE]" header; the sentence is at line 23. Fix: cite :23.
- M-6. Line 75: "No `permission_mode`-free guarantee; fine." is unintelligible and unsupported. Fix: delete.
- M-7. Line 201: "Opus 5+" is not in tools-reference.md:593 (it names Opus 4.7, Sonnet 4.6, Haiku 4.5 and earlier models). Sonnet 5.5 absence is inference, and the file does tag the Sonnet 5.5 sentence ⁱⁿᶠ in M5. Fix: remove "Opus 5+" or tag ⁱⁿᶠ.
- M-8. Line 58: "Input carries `permission_mode`" omits hooks.md:737's own caveat "Not all events receive this field. Check the JSON example in each hook event section". Design A relies on it at PreToolUse; the PreToolUse example is not cited. Fix: add the caveat and cite the PreToolUse example, or mark ⁱⁿᶠ.
- M-9. Design A gap not flagged: step 1 denies all but a read allowlist, yet hooks.md:1945 says "Claude writes the plan to a file on disk before calling the tool". If that write passes through PreToolUse, the lock blocks the plan file; step 4 needs that file. The file lists failure modes for plan mode but not this one. Fix: add "Fails if the plan-file write is denied by step 1 -> guard: allow Write to the plan path (path in planFilePath / confirm from a live run)".
- M-10. Section 0.2 lists "a user-level agent file's frontmatter hooks" as a place that exists before the skill call; per sub-agents.md:761 those hooks run only when the agent is spawned or runs as main session (via `--agent` or the `agent` setting, which is a flag/setting). The table (line 198) notes this; section 0.2 should too.
- M-11. Design D step 2 uses a "Stop-type event" in a skill; the file itself notes skill-frontmatter event support is NOT ESTABLISHED, but hooks.md:660 (Stop converts to SubagentStop) is stated for subagent hooks only. Already caveated in "Strongest case against"; just ensure D is not cited as built only from verified mechanisms.

## Verified as correct (no action)

hooks.md: 416, 434, 658, 660, 661, 663, 680, 682, 686, 691, 732-737, 798, 904, 951-953, 1004, 1557, 1559, 1580-1590, 1735, 1741, 1945-1953, 1961, 1966, 1995-1997, 2082-2085, 2159, 2351-2404, 2591, 2597, 2618, 2622-2628, 2655, 2679-2683, 2713-2714, 2744-2748, 2814, 3873-3888, 3974-3977, 4012-4023, 414.
hooks-guide.md: 425-447, 827, 949, 957, 972, 976, 985.
skills.md: 391, 393, 404, 405, 411, 414, 617, 619, 632, 639, 643, 793-814, 893, 953, 962, 1218.
sub-agents.md: 234, 303, 306, 590, 757, 761, 763, 767. permission-modes.md: 53, 294, 302-306, 326, 664. tools-reference.md: 30, 53, 593, 599-601. goal.md: 38, 56, 120, 126, 173, 181. best-practices.md: 247-249, 280. plugins-mods-reference.md: 92, 97-109, 372. plugins-mods-events.md: 98-100, 118-120, 282, 292. U permissions.md: 658, 660. U plugin-evals.md: 184-194, 223, 235-237, 461, 483, 571-584. U live hooks: 388-390 (Monitor sentence verbatim).
Hash table: byte sizes and SHA-256 of all 8 U files match the file's table. goal.md saved SHA prefix 752950e9 matches (live goal.md compare not re-fetched).
Candidate designs: every cited mechanism (M1-M14) exists in the sources except the unproven Design B combination (B-3) and the wrong fix in Design A (B-2). Designs C and D cite real mechanisms; C and D lean on the wrong "only PreToolUse" rule (B-1).

## Blocking list (for caller)
B-1 "only fail-closed place is PreToolUse" contradicted by hooks.md:904/~941-955.
B-2 Design A fix (c) cites hooks.md:2001, which does not mention PermissionRequest; correct mechanism is PreToolUse allow+updatedInput (2003-2008); line 90 quote not verbatim.
B-3 Design B: agent-frontmatter hooks firing under a `context: fork` skill is not established (sub-agents.md:761 lists other paths); not in open items.
B-4 Wrong line for `${CLAUDE_SKILL_DIR}` (490 is CLAUDE_PROJECT_DIR; correct 489/494).
