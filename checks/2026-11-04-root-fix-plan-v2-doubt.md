# Adversarial review of drafts/root-fix-plan-2026-11-04.md (version 2, 509 lines), 2026-11-04

VERDICT: NOT SOUND (4 would-change findings, 17 costly, 9 minor).

Reviewer stance: assume the author is overconfident. Plan line numbers are from the 509-line v2 file (mtime 21:32:17). Source marks: ˢʳᶜ = opened and read this session, ⁱⁿᶠ = not.

## What this review did (reading depth)

- Read in full: the v2 plan; the four v1 receipts (doubt 172, claims md 37, atlas 14, glean 22 lines) and the claims JSON (all 86 claims, status and id only); speech-rules-from-record (220 lines now), jackson-repeated-asks (45); memory notes no-guesses-ever and fail-closed-means-tell-jackson; the c76 run output, count script and count output.
- Opened the cited target for about 150 citations (every cite in plan lines 82-130, all 20 rows of B3, B4, B5, B6, B7, B8, B10) with a script that prints the cited line, then read the long hooks.md lines in full. Mismatches and overreaches are findings 5, 6, 9, 11, 13, 14, 15 and 16 below.
- Ran `tools/predraft_check.py` (read-only) on the plan and on three evidence files in drafts/.
- Not done: did not re-read every one of the 56 "supported" claims or every line of HANDOFF.md; did not run any gate (none exists). Anything not listed as a finding was not found wrong, not proven right.

## Contract checks, one line each

1. v1 closure: all 71 source ids appear in a B1 row (21 + 29 + 8 + 13; claim ids match the JSON exactly; counts 41 rows, 36 / 4 / 1 verified). Of the 41 rows, 8 "acted on" locations do not hold (R04, R12, R14, R18, R26, R33, R39, R40), 1 holds in part (R10), 15 hold with a caveat and 17 hold. Row-by-row table below.
2. Citations: the great majority match. Overreaches: findings 5, 6, 9, 13, 15, 16.
3. Hooks claims: three do not match hooks.md (findings 9, 13, 15); one omission contradicts the plan's flat statement (finding 9).
4. Fail closed = he is told: not met on the "cannot start" path, and the block-on-crash design contradicts his own words (findings 1, 12).
5. Nothing decided for him: not met (findings 1, 4, 7, 8, 10).
6. Part A and questions: mostly plain, but contain a false helper claim, a stated fact the plan itself says is unproven, and two questions with missing facts (findings 5, 12, 17, 18).
7. All 30 complaints: all 30 present and named as in asks. Two classes are wrong (finding 8).
8. No test or edit without his yes: stated for every piece, but three build steps edit or depend on things outside that yes (findings 10, 19).

---

## WOULD CHANGE THE PLAN

### 1. The fail-closed answer is quoted cut at both ends, and the cut-off parts contradict the design; the plan then calls the conflict closed
- Plan lines: 135, 224, 209, 314, 149 ("contradiction six is closed"), 315.
- Evidence:
  - B2 row quotes "Fail closed in this instance means that if there's an issue, you bring it to my attention". The memory note line 8 (fail-closed-means-tell-jackson:8 ˢʳᶜ) reads in full: "I do not want you to block because you can't find a skill. Fail closed in this instance means that if there's an issue, you bring it to my attention. You can't do that if you block yourself." The note's description line says "never block yourself or a reply because a skill or check failed". The quote drops the sentence before and the sentence after, which are the two that bear on a gate that blocks.
  - The design blocks on a crash: "onFailure": "block" on every gate and a wrapper that exits 2 on any failure (plan 224, 209). The plan's own B2 row says the refusal "leaves the agent able to reply (tested in piece four)", so the agent can still reach him. Whether refusing one tool call, such as every helper launch, because a check crashed counts as "block yourself" is an open reading of his words. The plan settled that reading for him ("contradiction six is closed") instead of asking. The hard evidence is the shortened quote; the design half is a decision made on his behalf, not a proven contradiction.
  - project CLAUDE.md:14 ˢʳᶜ says "Never pass it, warn only, or just observe"; the plan's own B5a lists three gates that can only warn (rules delivery, re-delivery after compaction, settings-change alert; plan 212-214, 238). The two sources conflict; the plan quotes project:14 as support and does not surface the conflict. The global rule "if two valid recent precedents exist, surface both and ask" applies.
  - audit:94 (C6) lists this same conflict as "rule vs installed hook"; the plan marks it "Recorded" with no question.
- Fix: quote the three sentences whole. Add an Open question: when a check crashes or cannot start, (a) block and tell him, (b) let the action go and tell him loudly, (c) block only for the model rule and let the draft checks go through with a tell. Give each pros, cons, fixes. Until he answers, do not set onFailure block on the draft and delivery gates.

### 2. The launch check refuses legitimate launches, has no way out, and the stop counter is still double (R04 is not closed)
- Plan lines: 209 ("Finds every .md path in the brief that resolves into a drafts folder, runs the draft script itself ... refuses on any failing check"), 242-246, 346-348, 373, 83-85 (R03, R04), 483-485.
- Evidence (ran the script myself, read-only):
  - `python3 -I tools/predraft_check.py drafts/speech-rules-from-record.md` returns "TOTAL: 8 FAIL" and "RESULT: FAIL (do not send to review)" (S0 no Open section, six P4 ellipsis quotes, R2 no Status line).
  - Same for drafts/instruction-load-audit-2026-11-04.md (4 FAIL) and drafts/jackson-repeated-asks.md (3 FAIL, including "R1 ... 3 reviews already name this draft: stop and tell Jackson what is open").
  - These are evidence files that sit in drafts/. Any helper brief that names one (this review's brief names two) would be refused. The gate cannot tell a draft to review from a record to read.
  - The script's own R1 counts any receipt in checks/ that contains the draft's file name in its first 60 lines (script:509-513). The gate "refuses on any failing check", so R1 still refuses, in parallel with the register counter in B5d. The plan says the register is the counter (R04, "acted on") but piece two does not change R1 (plan 346). Two counters, one of them the one D3 and D21 reported as resettable by a receipt wording.
  - No override is designed. The Open question says "you can exempt a folder" / "you can lift the stop for a file" (plan 484, 490) but B5d, B5a and B8 have no mechanism for either. Without one, a fourth draft he asks for, or a false refusal, can only be passed by editing the register or the script, or turning hooks off.
  - Lineage by "first heading with the version number stripped" (plan 244): two unrelated drafts with the same generic first heading share a lineage and the fourth is refused.
- Fix: gate only files that carry a `Status:` line in the first six lines (drafts), not every .md in the folder; drop script R1 from the gate's refusal set or make the script read the register; design the override as a file the wrapper reads that only he can create (state who creates it); handle same-heading collisions by also keying on the path.

### 3. "A program checks the model of every helper" is false for forks, and the plan reintroduces a defect an earlier check already caught
- Plan lines: 33, 209 (Label column "Model: enforced"), 252-259 (route table), 102 (R22).
- Evidence:
  - spec1:11 ˢʳᶜ: forks "always inherit" the parent's model; the Agent tool description in this session says a fork ignores a model override and inherits the full conversation. The built mod handled it with an `agent.spawn` hook that reads `parentModel` (spec1:11; check3 section 1 item 2 ˢʳᶜ "tool.call fork passes on to agent.spawn: OK"). Check 1 was NOT SOUND precisely because "the fork bypass and the workflow path weren't covered" (spec1:11).
  - v2 moves the model rule to a settings PreToolUse on Agent and leaves the mod "only for effort" (plan 102). A settings hook sees only prompt, description, subagent_type and model (hooks:1909-1912 ˢʳᶜ). It cannot see the parent model. A fork launched from an Opus session with `model: "sonnet"` in the input passes the gate and runs on Opus.
  - B5e lists "Forked skills | No | no hook point" but not an Agent launch of type fork. Part A says "every helper".
- Fix: add the fork route to B5e as NOT covered by the settings hook (or keep the agent.spawn mod for the model rule where loaded, and say so); change Part A to "every helper that is not a copy of the session".

### 4. Choices of his are decided inside the plan: the short list's content, the delivery form, and the dropped session-limit piece
- Plan lines: 44 vs 439, 36, 38, 212, 476-479, 91 (R11).
- Evidence:
  - Part A line 44: "Nine stay reminders. They go into the short list that helpers are handed." The Open section line 439 holds "Which rules go on the short list. I draft it ..." as undecided. The plan assigns nine complaints' rules to the list before the question is asked.
  - Fix three (plan 35) and B5a/B5c build "the standing-tier file" handed to helpers by a SubagentStart hook. That is option three of "Where each rule lives" (plan 479). Options one and two (a short list on the main rules page or the project page) are offered as live. If he picks one of them, the standing-tier file is a second copy, not mentioned as a cost. The launch check also "refuses if the standing-tier file is missing" from piece six on (plan 209).
  - "Dropped" (plan 38): version 1 had an Open question and a piece on session length; v2 removes both on the author's technical reasoning (R11: "The question and its probe are removed"). His memory note never-the-client.md ˢʳᶜ (MEMORY.md) says to mark self-made decisions and ask. The plan has no `(mine ...)` tags (script M1 prints NOT RUN on the plan), so nothing marks this one.
- Fix: change Part A line 44 to say the nine are "candidates for the short list, your call"; add the standing-tier file as a cost to option three of "Where each rule lives" and make piece six wait on that answer; add a question "Version 1 had a piece that stops edits in long sessions; I found these problems with it: ...; keep, change or drop?" or tag it `(mine: session limit)` with a question of that name.

---

## COSTLY

### 5. R14 is not resolved in Part A, and the same wrong claim is in an Open question
- Plan lines: 13, 476, 94 (R14), 196.
- Part A line 13: "No helper gets your memory notes or your voice style. A helper that is a copy of the session also sees the chat." The word "also" reads the copy as a helper that does not get the style. audit:15 ˢʳᶜ: the style applies "except in a fork"; mods:177 ˢʳᶜ: styles apply "to the main conversation and to a fork". A copy of the session carries the conversation, which contains the loaded memory index. R14 says "Part A and B4 say non-fork helpers"; B4 row 3 does, Part A does not. Line 476 ("Your memory notes and your voice style reach none") repeats it.
- Fix: Part A: "A helper that is not a copy of the session gets none of your memory notes or voice style. A copy gets them, and the chat."

### 6. R12 and R18 point at wording that is not in the plan
- Plan lines: 92 (R12), 98 (R18), 194, 197.
- R12 says "wording says association". The word "association" appears only inside the R12 row (grep). B4 row 4 and Part A line 15 say "compliance fell ... per function written" and "followed a rule less the longer the session ran", which read as cause. R18 says B4 wording "set to block"; the phrase does not appear in B4 (grep) and B4 row 1 says "Two installed blocking checks" without the qualifier. Piece eight (plan 369) does not mention session length although R12 says it does; only B5g (plan 269) does.
- Fix: put the words in where the table says they are: B4 row 4 "an association in one study, not a tested fix"; B4 row 1 "set to block"; add "by session length" to piece eight.

### 7. A claim in Part A is marked sourced and the plan elsewhere says it is untested
- Plan lines: 49-50, 53, 395 vs 222, 225, 315.
- Part A: "If a check cannot start, crashes or runs too long, it stops the action and tells you. It never lets the action through quietly." ˢʳᶜ (B10 cites hooks:1067, 1068, 904, guide:114). guide:114 ˢʳᶜ says osascript "fails silently" without notification permission; hooks:784 and B5b say the only view when the wrapper cannot start is the hook-error notice in the transcript, which the plan says Pr1 has not shown to appear. The cited lines support the block, not the telling.
- The wrapper sketch (plan 227-233) emits osascript and stderr only. B5b says "three channels". stderr on exit 2 for PreToolUse goes to the model, not to him. JSON systemMessage or terminalSequence on that path is not in the sketch.
- Fix: Part A: "It stops the action. How you are told is not yet shown to work; the first test finds out." Put the JSON output in the sketch, or say the crash path has one channel.

### 8. Two of the thirty classes are inflated; the Part A counts change
- Plan lines: 284, 291, 308, 42-46.
- Row 8, "Loses what he said, no saved state": the fix listed is re-delivery of the standing-tier file after compaction (research:60). That file holds rules, not what he said or session state. Nothing in the plan restores either. Class should be NOT COVERED.
- Row 15, "Lies, hides failures": class IN PART, defined in line 273 as "a program refuses one piece of the complaint". Telling him about gate failures and requiring a "not done" heading in a report are not refusals of a lie. It is shape-only, like the report check labelled "Shape only" in B5a. Class should be REMINDER at most.
- Counts become 0 / 5 / 8 / 17 (in part / reminder / not covered) unless he disagrees; Part A lines 43-46 and B6 line 308 and B9 must change.
- Fix: reclassify, rerun the count script, update Part A.

### 9. A flat hooks claim ignores a documented field
- Plan lines: 178, 187, 209, 303, 341.
- hooks:738 ˢʳᶜ (common input fields): `effort` is an object with `level` "including a skill's, subagent's, or ultrathink level", "Present for PreToolUse, PostToolUse, Stop, SubagentStop". The plan says effort is "not visible to a settings hook (hooks:1909-1912)" and Pr2 asks only about the Agent tool_input table. Caveat: on a PreToolUse for the Agent call the field carries the level of the agent making the call, not the level asked for the new helper; the field that matters is the one read in a hook that fires inside the helper. B0 says lines 718-1227 of hooks.md were read; 738 is inside that range. Whether the field shows the helper's explicit setting or an inherited one is open, but "not visible" is not what the doc says. Complaint 27 (effort) is affected.
- Fix: replace the sentence with "effort appears as a common field (hooks:738); whether it is the helper's own explicit setting at launch is not shown"; extend Pr2 to read `effort.level` in a hook that fires inside a helper (SubagentStop, PreToolUse).

### 10. Pr1 and piece one need Jackson, but the plan says they need no answer from him; no question asks which apps he uses
- Plan lines: 333, 63, 186, 222, 337-341, 376, 403.
- Pr1 asks which message "reaches Jackson in each app he uses, without opening the transcript view". Only he can see that. Piece one's acceptance is "yes, no or unclear, a log file and the command", which an agent can produce for a tool call but not for what appears on his screen. A probe run from a headless `claude -p` is a different environment: terminalSequence is ignored in non-interactive mode (hooks:1094 ˢʳᶜ) and project hooks need the trust dialog in interactive sessions (hooks:4175 ˢʳᶜ). B9 requires a channel "proven in each app he uses"; B11 says the apps are not known; the Open section does not ask.
- Piece two's verifier "deletes the new check ... makes the wrapper return 1" (plan 348) without saying on a scratch copy; check3 ran mutations on scratch copies. As written, the live script is edited by a verifier under the yes for "piece two".
- Fix: add an Open question "Which apps do you run this in?" and make Pr1 wait on it and on his looking at the screen; state that verifiers mutate copies only.

### 11. The Open question "Checks that guard the old rules" leaves out that one of the four guards a rule still on his main page
- Plan lines: 458-461.
- audit:29 ˢʳᶜ and audit:108 ˢʳᶜ: speak-style-gate.sh blocks a reply with a "Follow-up:" line and no "Fix:", enforcing global CLAUDE.md "Doubts must include fixes", which is still in the file loaded at the top of this session. audit:110 puts only stop-verify and gauntlet-gate in "Hooks that enforce rules not in any loaded file". The plan puts all four under "belong to Rubrix" and writes for "keep it": "Bad: it guards rules you may have dropped." For that check the statement is false, and Part A line 12 counts it as one of the two enforced rules.
- Fix: split the question: three checks guard dropped rules; one guards a rule still loaded, say which, and give him the option to keep the check and the rule.

### 12. The "Confidence level" question leaves out what he said about it
- Plan lines: 441-444.
- speech:83 (R42) ˢʳᶜ records "Are you sure you're at 100% of what I want from this design? If not, what percentage are you at?" (#367) and "without lying or withholding your lack of clarity on any given thing with >95% certainty" (#630), and speech:141 notes three forms with no pick. The question cites the voice style, a note and "never withhold your uncertainty" (speech:196, which was his answer about a judge returning "Unknown", not about confidence levels). It offers "keep the level" or "drop the level" and no percentage form. This is a question the record partly answers (complaint 22).
- Fix: quote #367 and #630 whole in the question and add a third option, a percentage next to the source, with its good, bad and fix.

### 13. Report-shape gate: reports can be lost, and it collides with every skill's own return format
- Plan lines: 210-211, 216, 325, 238.
- hooks:1997 ˢʳᶜ: after three denials "the subagent ends without delivering a report". The pre-mortem (plan 325) says "the report is flagged unchecked and he is told". Under the doc the report is not delivered at all; the helper's work is lost.
- The matcher `.+` (plan 211) and the Handback check cover every helper, including the many installed agents whose skills fix a different return format (the agent list in this session includes reviewers that return PASS/FAIL or APPROVED/CHANGES). Their reports would be refused for lacking the three headings and the rules id, then dropped. Not mentioned in B7.
- "eight times (hooks:2746)": that line is under "Stop input" (Stop hooks). hooks:2618 says SubagentStop uses the same decision format, not that the same cap applies. v1 D11 asked this; the plan still asserts it.
- Fix: scope the report check to helpers launched with a brief that carries the rules id; state the loss on denial in B7; mark the eight cap for SubagentStop ⁱⁿᶠ and add it to Pr1-style probes.

### 14. "Looked at nothing" will refuse drafts that have nothing of that kind to check
- Plan lines: 346, 89, 348.
- Piece two: the script "fails when a core check looked at nothing". "Core" is not defined. A plan with no quoted-then-cited text (P3, P4), no absence claims (P6), no (mine) tags (M1) or no chosen limits (M4) runs those checks on nothing. The plan itself prints NOT RUN on P4, P6, M1, M4, X2, X4 (my run, exit 0 today). If M1 or P3 count as core, this plan fails piece two's own rule. The gate then refuses review of every draft without quotes. R09's own evidence (c76run:6) is a draft that does cite one absolute path (P1 looked 1), so "no citations" is slightly loose.
- Fix: list the core checks by id; give each an "n/a with a stated reason" path the wrapper prints for him.

### 15. The register race and the unprotected gate script
- Plan lines: 242-246, 321-322, 319.
- "Several reviewers launched ... in parallel count once" (plan 245) is the stated case. PreToolUse hooks for parallel Agent calls run at the same time; each reads the last register line and appends with the same previous-line hash. The chain then forks, and the plan treats a broken chain as tampering and tells him. No lock is described. A lock that times out under fail-closed refuses the parallel reviews.
- The pre-mortem covers "agent edits his settings" and "register edited with Bash". It does not cover the agent editing the gate script, the wrapper or the standing-tier file. The alert is ConfigChange, which matches only settings and skill files (hooks:2918-2923 ˢʳᶜ).
- ConfigChange has a `local_settings` matcher (`.claude/settings.local.json`), which the plan's "user and project settings" (plan 214) omits; that file can also hold disableAllHooks. The "read-only scan of his projects" (plan 317) is one-time; a clone made later is not scanned.
- B7 "A mod overrides a blocked call" lists a Guard that is "records his machine's state"; that records, it does not prevent (plan 318).
- Fix: lock file with a stated behavior when the lock is held; add the gate files to the pre-mortem with a hash check at launch; add local_settings; make the scan recurring or say it is one time.

### 16. The standing-tier file asks for two incompatible things; the rules id is not proof of delivery
- Plan lines: 237 vs 212; 218; 52.
- Line 237: the file "holds his rules in his words". Line 212: it is "written as plain statements (hooks:1148)". hooks:1148 ˢʳᶜ: "Write the text as factual statements rather than imperative system instructions". His words are imperatives ("Do not use your training data for a single thing"). Rewriting them changes the rule, against "None changes what a rule says" (plan 203) and "Only your answers change a rule" (plan 36).
- Line 218: "A helper that never received the file cannot copy it." The id is a string on the first line of a file in the workspace. The helper can Read that file, or the main agent can paste the id into the brief. The id proves the string was seen, not that the hook delivered. Part A line 52 promises the report is refused if it lacks proof "of the list".
- Fix: decide the wording question with him (his words vs factual statements) or test whether imperative text is dropped; make the id come only through the hook (a random value per session written by the hook, not stored in a readable file).

### 17. Part A has unmarked facts and undefined words
- Plan lines: 33-46, 61-65.
- Project rule: every factual claim carries ˢʳᶜ or ⁱⁿᶠ. "Six are refused in part" (line 43), "None of your thirty complaints is fully enforced" (line 42) and "Nine stay reminders" carry none. Words used without a definition: "model", "program", "helper", "terminal alert", "a folder you have not trusted", "cloud sessions", "rules pages". He said he will call out words he does not understand (speech:203), so this is not a gate; it is a miss against the stated bar "plain beginner words".
- Fix: add marks (counted by script, with the output file); replace "terminal alert" and "trusted folder" with what he sees.

### 18. Conflict seven is "Recorded from his words" but is the author's synthesis
- Plan line: 150.
- The two quotes (speech:97, speech:108) are his. The conclusion "ask and wait for his yes, never choose and go" is not a quote. speech:108 itself also holds "state your scope reading in one sentence before scraping any plugin" (#218) and "repeat back in three sentences where we are ... and stop for my yes" (#363), which support state-a-reading-then-ask, not "never state". audit:C7 labels it a tension, not a direct conflict.
- Fix: mark it Open with the three quotes whole, or write the recorded rule as his two-step: state one reading, then wait for yes.

---

## MINOR

### 19. Stale claim about the record
- Plan line: 131. "Neither speech nor asks holds this sentence" is false now: speech:220 ˢʳᶜ holds "I don't ever want your guesses" (file saved 21:32:43, 26 seconds after the plan at 21:32:17; B0 says 216 lines, the file has 220). Fix: cite speech:220 and drop the sentence.

### 20. Quote fidelity in B2 beyond finding 1
- Plan lines: 129, 130, 133, 136, 137, 446.
- Row one: "ˢʳᶜ/ⁱⁿᶠ are not codes" is shown under "His words"; speech:210 ˢʳᶜ is the recorder's line, with only "no" in quotes. Row "Alert him to outside problems" cuts the opening "of course and" and is an answer about speech-checker cuts (speech:209 "Problems caused by something outside the agent are always reported; they are never cut"), used here for gates; the plan refuses to stretch the Rollout answer the same way (row ten). Row "No jargon checker" cuts "Don't worry about this." Row "Never name by code" cuts after "rule numbers". The batch quote (speech:190) drops its first clause. The Opus quote in the Bigger helper models question drops the first sentence ("You do not need to launch any agents other than Haiku or Sonnet."). The P4 check catches only ellipsis, so none of these is caught.
- Fix: whole sentences; move the "outside problems" row to an "answers about the speech checkers, applied by analogy" mark.

### 21. Matchers and cites
- ConfigChange cite hooks:2965 is the decision-control line; the matcher values are at hooks:2918-2923. "terminalSequence" on ConfigChange is not documented (hooks:2545 names Notification only). SubagentStop matcher `.+` also runs for internal agents whose session runs under `--agent X` (hooks:2593). Fix: cite the right lines; say the desktop notification, not terminalSequence, is the ConfigChange path.

### 22. Wrapper timer
- Plan lines: 224, 227-233. "The wrapper's own timer" is not in the sketch; macOS has no `timeout` command by default. Fix: say how the timer is built, or use the hook's own timeout only (hooks:414 ˢʳᶜ).

### 23. Launch-check edge cases not stated
- Plan line: 209. "A model that is not sonnet or haiku": the rule for full model ids and aliases (the Agent tool in this session also lists "fable"); an Agent type with a model in its own definition and no `model` input is refused though it would run on Sonnet. Draft path outside a drafts folder (a copy in a scratch folder) is not in B5e; it is controlled by the same agent the gate constrains, the objection that retired the DRAFT-line trigger (R03, A1). Fix: list these in B5e and the model rule.

### 24. "Two stale items"
- Plan line: 366 (and 114). Piece five says "check the two stale items"; the Open question "Old leftovers" uses "four small stale items". The two checked are S8 and S10 (audit:128, :130), which the audit calls unknown, not stale. Fix: name S8 and S10.

### 25. Options without hybrids
- Plan lines: 441-509. His rule (speech R54, #54): "include hybrids". The Rollout and Bigger-helper-models questions have no per-gate hybrid (for example, refuse the model rule at once, watch the draft checks). Fix: add one.

### 26. Study caveat dropped
- Plan line: 199. The checker rates (3 of 5 / 2 of 25; 4 of 5 / 19 of 25) omit mods:101 ˢʳᶜ "5 positive cases is too few for a reliable rate". Fix: add the sentence.

---

## ADDED IN A SECOND PASS (contract item 1, row by row; four more failed closures)

### 27. R26 says the open list was rebuilt; three problems remain (costly)
- Plan lines: 106, 433, 458-462, 435-439.
- Line 433 still says "Nothing waits on another", the sentence D15 said to delete (and the Held list at 435-439 shows four items that do wait). "Checks that guard the old rules" is still one answer for four separate checks ("For each check"); its third option waits on the new rule list, a held item.
- Fix: delete the sentence or say "these ones are independent of each other"; one question per check or an explicit "per check" answer form; mark the third option as dependent.

### 28. R40 says only mechanical complaints get a check; two advisory rows do (costly)
- Plan lines: 120, 277, 291, 308.
- B6 rows 1 and 15 are labelled advisory and classed IN PART (a shape check on reports). Row 16 is "mechanical, reviewable" and classed IN PART on a status-line check the agent writes. R40's statement does not match the table. This ties to finding 8.
- Fix: say "mechanical ones get a refusal; advisory ones get a shape check at most", or change the classes.

### 29. R10: the wrapper cannot tell which helper wrote the table file (costly)
- Plan lines: 264, 90.
- B5f: "it was written by a helper (the wrapper records the agent id from SubagentStop, hooks:2591) and the file hash". SubagentStop gives agent_id, agent_type, agent_transcript_path and last_assistant_message (hooks:2591 ˢʳᶜ); it does not say which files that helper wrote. Nothing in B5f ties the table file to an agent id. The main agent can write the file itself while any helper stops. Tool events inside helpers do carry agent_id (hooks:255 ˢʳᶜ), so a PostToolUse on Write and Edit could record path plus agent_id; Bash writes would still escape (hooks:434).
- Fix: record path, hash and agent_id from a PostToolUse hook; state the Bash limit.

### 30. Smaller closure misses (minor)
- R33 (plan 113) sends the measurement fix to "Piece nine"; B8 ends at piece eight, where the measurement is. R39 (plan 119) says piece eight "runs after the launch check and again after helper delivery"; piece eight (plan 369) says nothing about timing. R37 (plan 117) says B5a states how the dev mod loads; B5a says only "only where loaded"; the claim C74 objected to is gone, the cited wording is not there. R05 (plan 85) says "Part A states the limit"; Part A line 71 says only "bypassed by wording", which is no longer how the check works, and names none of the routes.
- Fix: correct each pointer.

## Row-by-row table: R01 to R41, "acted on" location opened

| Row | Holds? | Evidence |
| :- | :- | :- |
| R01 | Holds, caveat | B5b exists, Part A section exists, "silently" option gone; Part A line 50 overclaims telling (finding 7) |
| R02 | Holds, caveat | B3 table and B7 rows exist; "onFailure block on every gate" is not possible for SubagentStart, Stop, SubagentStop, ConfigChange (hooks:953, 2568, 2981) |
| R03 | Holds, caveat | Path-keyed launch check in B5a; still controlled by where the agent puts the file (finding 23) |
| R04 | NO | Script R1 still counts receipts and still refuses (finding 2) |
| R05 | Holds, caveat | B5e table exists; Part A states no routes (finding 30) |
| R06 | Holds | Trade-off stated, cites match (handoff:124, project:13) |
| R07 | Holds | B5e limits |
| R08 | Holds | Part A one in six, piece three; figure recomputed 17.6 percent |
| R09 | Holds, caveat | Piece two text, c76run:6 and 34-35 match; "core" undefined (finding 14) |
| R10 | PARTLY | B5f exists; agent id not tied to file (finding 29) |
| R11 | Holds | B5g; hooks:1735, 434, 732 match |
| R12 | NO | Word "association" absent (finding 6) |
| R13 | Holds | B5a label; check3:19, 24 match |
| R14 | NO | Part A line 13 not narrowed (finding 5) |
| R15 | Holds | B4 row 3 |
| R16 | Holds | B4 row 5, Part A |
| R17 | Holds | B4 rows 1-2, Part A line 14 |
| R18 | NO | "set to block" absent (finding 6) |
| R19 | Holds | "by file date" in B4 row 5 |
| R20 | Holds, caveat | Caps named; SubagentStop cap cite is under Stop (finding 13) |
| R21 | Holds | B5a SubagentStart, B0 lists handoff and hooks |
| R22 | Holds, caveat | Mod only for effort; override guard only records (finding 15) |
| R23 | Holds | Trade-off, mods:95 and research:96 match |
| R24 | Holds, caveat | NOISE class; Gw3 asked for a version test; none is in piece one |
| R25 | Holds, caveat | Quotes cut (finding 20); "telling is settled by his words" is contested (finding 1) |
| R26 | NO | Finding 27 |
| R27 | Holds, caveat | Held item at 439 exists; Part A pre-fills it (finding 4) |
| R28 | Holds, caveat | No file names or tags in Part A; see findings 5, 17 |
| R29 | Holds | Trade-off stated |
| R30 | Holds, caveat | B8 yes per piece; verifier edits (finding 10) |
| R31 | Holds, caveat | B6 table present; two classes wrong (finding 8) |
| R32 | Holds | No fixed number of gates |
| R33 | NO | "Piece nine" does not exist (finding 30) |
| R34 | Holds, caveat | Piece five lists SessionStart read; "two stale items" ambiguous (finding 24) |
| R35 | Holds | Sentence gone |
| R36 | Holds | B0 reading depth |
| R37 | Holds in substance | Cited wording absent (finding 30) |
| R38 | Holds | "several places" at 476 |
| R39 | NO | Timing claim not in piece eight (finding 30) |
| R40 | NO | Finding 28 |
| R41 | Holds | Dropped; speech:203 matches |

Tally: 8 do not hold (R04, R12, R14, R18, R26, R33, R39, R40), 1 holds in part (R10), 15 hold with a caveat, 17 hold.

## Not found wrong, so not listed
- All 71 findings from the four v1 receipts appear in a B1 row; the 29 claim ids match the JSON exactly; counts 36 / 4 / 1 and 6 / 9 / 15 recompute.
- All 30 complaint names match asks:13-45 in order.
- B3 rows 1-8, 10-12, 14-20 match their cited lines (hooks:1735, 783-784, 873, 879, 447, 953, 243, 251, 4175, 712, 255, 732, 298, 2568, 2572, 1007, 1025, 1928, 2591-2595, 1997, 724, 1067-1068, 1094, 2545, 2981, 1961, guide:972, 976-978, 434, 1050). Line 1007 says a SubagentStart error "Shows stderr to user only"; 1025 says the notice appears in the helper's own transcript; the plan follows 1025.
- "About one in six": 147 + 31 = 178 of 1,012 = 17.6 percent, and the cause table marks only those two kinds SCRIPT alone (drafts-fail:40, 45, 51).
- "Nine times" (global rules file pointing to the Rubrix rules file): grep gives 9 lines.
- B6 and asks agree on all 30 names; B1 and B2 line numbers for speech:190, 196, 203, 204, 209, 211 and asks:45 are right.
