# Receipt: check of START-PROMPT-oscar-successor.md (2026-11-22)
Checker: Sonnet, default effort. Started 2026-11-22 11:40:52Z (`date -u`), finished 11:41:42Z+ (second `date -u` read 11:41:42Z at the last evidence run).
Order followed: skills claims-verification then verify-before-done called; plan written to /Users/andre.richardson/Documents/jackson-richards/checks/PLAN-2026-11-22-oscar-start-prompt-check.md before any read; then reads.
Limits (said plainly): this was a checker run by one agent; no second helper was started (the "separate agent" step of claims-verification is not done: I am the separate checker). The cold-start test was a read-through, not a live run with a fresh agent (unavailable).

Target: /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3/memory/START-PROMPT-oscar-successor.md
List: /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3/work/ways-of-working-jury/handoff-final-review/SUCCESSOR-PROMPT-MUST-HOLD.md

## Counts
holds 19 | overstated 1 | unverified 2 | wrong (order clash) 1 | total 23

## Claims table (word for word from the prompt)
| # | Claim | Verdict | Evidence (pasted from commands) |
|---|---|---|---|
| 1 | "Oscar is the product manager. Tango is in charge of the actual rights and coding . Alpha is the engineering manager, and Golf is the QA/QE department." (record row S481, whole) | holds | SECRETARY-RECORD.md line 1681: `- S481 (his words, exact ... ): "Oscar is the product manager. Tango is in charge of the actual rights and coding . Alpha is the engineering manager, and Golf is the QA/QE department."` grep -c of the exact string on that line = 1. The quote is the whole message (next row S482 is a separate message). |
| 2 | S483: the Foreman asked "Still open from before: “Tango is in charge of the actual rights and coding”: is “rights” the word “writes”?" and his whole reply was "writes" | holds | Line 1712-1716: `> > Still open from before: “Tango is in charge of the actual rights and coding”: is “rights” the word “writes”?` then `> writes`. grep -cF of the question = 1. |
| 3 | mark fa4661100f9e for SUCCESSOR-PROMPT-MUST-HOLD.md | holds | `MUSTHOLD fa4661100f9e` (shasum -a 256, first 12) |
| 4 | HANDOVER-2026-11-21-oscar5-r3.md e89f936a8eac | holds | `HANDOVER-2026-11-21-oscar5-r3.md e89f936a8eac` |
| 5 | COMPACT-PROMPTS-oscar5-r3.md b20ed0ab9e07 | holds | `COMPACT-PROMPTS-oscar5-r3.md b20ed0ab9e07` |
| 6 | HANDOVER-2026-11-22-oscar-addendum.md 93269da66949 | holds | `HANDOVER-2026-11-22-oscar-addendum.md 93269da66949` |
| 7 | OSCAR-PROTOCOLS.md bdba67fbe527 | holds | `OSCAR-PROTOCOLS.md bdba67fbe527` |
| 8 | OSCAR-TODOS.md 535bacae30d2 | holds | `OSCAR-TODOS.md 535bacae30d2` |
| 9 | Every full path opens (16 distinct paths) | holds | `test -e` loop: 16 lines "OK", 0 "MISSING" (W, 6 memory files, SECRETARY-RECORD, SECRETARY-REPLY-INBOX, AGENDA, AGENT-TASKS, FOREMAN-PROTOCOLS, THE-WAY..., ORDER-handoff-review, SUCCESSOR-PROMPT-MUST-HOLD, FINDINGS-round3, AGENTS.md). |
| 10 | All 15 log headings named exist (exact words) in FOREMAN-PROTOCOLS.md | holds | each grep for a line starting `#` containing the exact heading returned count 1 (15 of 15). |
| 11 | All 8 rulebook headings named exist | holds | grep -c "^### <heading>" returned 1 for Plain words only, Fewest words, Put every question in one place, Sign off before you present, Helpers use host-native models, Git writes wait for Jackson's yes, Test what Jackson asked for, Plans pass review in three rounds at most. |
| 12 | AGENDA.md heading "NOT ACCOMPLISHED WHEN THIS FOREMAN WAS SUNSET", items 1 to 47 | holds | line 5 `## NOT ACCOMPLISHED WHEN THIS FOREMAN WAS SUNSET (written ...`; item lines `46. SAVED FOR AFTER THE TRANSFER...`, `47. READ FIRST AFTER THE TRANSFER...`. (Prompt's heading is a prefix of the full heading; it opens.) |
| 13 | Addendum: section 2 newest rules, section 3 fixes owed, section 4 open questions, section 5 one next action, last bullet of section 2 = saved for after transfer | holds | headings `## 2. His rules since the freeze`, `## 3. Fixes owed`, `## 4. Open questions to Jackson`, `## 5. One next action`; last bullet of section 2 begins "Hold for after the transfer". |
| 14 | Foreman addendum headings "Agents and how to reach them" and "Codex when its limit lifts" | holds | lines 41 and 44 of HANDOVER-2026-11-22-foreman-addendum.md. |
| 15 | OSCAR-TODOS.md has "Waiting on him" | holds | line 11 `## Waiting on him (Oscar holds the item; he decides)` |
| 16 | AGENT-TASKS.md failed its third check, six faults, in FINDINGS-round3.md | holds | FINDINGS-round3.md: `ROUND 3: FAIL, 6 open faults (1 cure done wrongly, 5 new).` |
| 17 | post "HANDOFF-oscar-fix-R1 ..." per ORDER-handoff-review.md | holds | ORDER line 32: `Writer, per fix: "HANDOFF-<agent>-fix-R<n> <path> <sha12> | ..."`. The literal "oscar-fix-R1" is not in that file; it is the template filled in. |
| 18 | "Oscar is the product manager of the client's Battery OS forum; he is a department head." | unverified (half) | Product manager: S481 holds. "Department head": OSCAR-PROTOCOLS.md says "Any department head can do this." and "Department heads are principal" but I found no line of his naming Oscar a department head. The frozen After prompt says the "department split is PAUSED, S489". Fix: drop "he is a department head" or cite the row where he says it. |
| 19 | "Where the rules and a file clash, the rules win; bring the clash to him." | unverified | grep for "rules win" / file clash across memory/*.md, the log and AGENTS.md found only the prompt itself; COMPACT-PROMPTS says only "clashes for him". No Jackson source for "the rules win". Fix: change to "bring the clash to him" or cite his words. |
| 20 | "Claude helpers run on Sonnet or Haiku, named with their effort; a stronger model only on his yes." | overstated | Rulebook "Helpers use host-native models": choose model and effort by task; "Do not treat the lowest model that clears a threshold ... as the selection rule"; "Claude's native Sonnet/Haiku policy remains unchanged." Fix: write "Claude helpers use the Sonnet/Haiku policy, model and effort named; a stronger one only on his yes." |
| 21 | READ item 2: "The 'After' prompt in COMPACT-PROMPTS-oscar5-r3.md (frozen)" | wrong as an order (clash) | COMPACT-PROMPTS lines 6-12: "0. After the switch, before any work: send ONE short 'live' message to the verified foreman address and wait for its reply; no reply means hold" and "5. ... run the harvest once (it writes files ...)" and "7. Hold every send until a current foreman address is verified." The start prompt says give no agent an order before his word, and the Foreman is sunset (addendum / AGENDA). A fresh agent reading the After prompt is told to send a message and write files first. The start prompt does not say which After-prompt steps are void. Fix: add "Of the After prompt, steps 0 and 5 (live message to the old foreman, harvest) are void until Jackson says; follow only his word" (his decision, so put it to him first), or ask him in Questions. |
| 22 | No secret or personal detail | holds | grep for keys, tokens, passwords, emails: no hits. Only "andre" inside required file paths (the home folder name); unavoidable in full paths. |
| 23 | "The Foreman and the Recorder sit under Oscar as staff." | holds | Log: `"E: Under Oscar"`; `"Recorder sits under Oscar."`; addendum: "The Recorder sits under Oscar as staff." |

## The 12 points (grade: met / partly / not met)
1. Who you are, where you sit: partly met. Name, role (product manager), successor in fresh chat, Foreman and Recorder under Oscar are in. Department is not stated (only "department head", unsourced, claim 18).
2. One file first, read order: met. Five full paths in order (first: the handoff).
3. Every rule he gave: partly met. Prompt points to OSCAR-PROTOCOLS.md plus addendum section 2 and carries the "do not repeat" line. But the addendum section 3 says the section 2 rules are still to be written into OSCAR-PROTOCOLS.md, and TODOS item 1 has open gaps; so "every rule" is reached only by two files together, not shown complete. The prompt's own map admits this.
4. How to speak to him: met. Plain, caveman, sourced/inferred with reason and fix, "Questions for you", letters A-D, one question per message on "grill", skill named as he types.
5. Whose orders count: met.
6. How helpers are started: met (with claim 20 wording fix).
7. Forum words and shape: met. "Forum" not "jury", one Principal, delegate, adjourn, Battery first then agents.
8. What is open, what waits on him: met. TODOS, AGENDA 1-47, AGENT-TASKS, FINDINGS-round3, addendum 2 and 4.
9. Limits that stand: met. (Rulebook "never print secrets" has no heading cited; the sentence is in the prompt.)
10. Ways he has set: met.
11. How to reach others: met. Inbox path, Codex thread ids by full path to the Foreman addendum headings, one message per command there, Claude windows found in app, recheck list with marks. Small gap: the Foreman addendum has no mark in the prompt; it is not frozen.
12. First action when he speaks: partly met. Read, tell him what is open, no orders, "Questions for you", and one next action are in. But the frozen After prompt's step 0 (claim 21) can pull a fresh agent into sending and file writing first.

Tally: met 9, partly 3 (1, 3, 12), not met 0.

## What I tried to break
- Re-ran every sha256 now; compared with each mark.
- Opened each cited heading by exact string, not only by path.
- Checked the two Jackson quotes against the source line and the following row to see whether they are cut from a longer message.
- Searched for the prompt's own "rules win" and "department head" claims in all of memory, the log and the rulebook.
- Looked for an unmarked second start prompt: addendum section 6 holds a different, shorter first message (reads three files, not five). A fresh agent seeing both could be confused. Fix: add one line to the prompt: "The addendum's section 6 is an older shorter prompt; this one replaces it."
- Stale line: prompt line 2 says "A separate agent has not yet read this file." This receipt is that read; change to name this receipt once fixes are made.
- Not tested: a live fresh agent following the prompt; Jackson's confirmation of the twelve-point list (the prompt says it is not confirmed; true).

## Faults, most severe first
1. Step-0 clash from the frozen After prompt (claim 21). Fix: add a line saying which steps are void or put the choice to Jackson.
2. "the rules win" unsourced (claim 19). Fix: delete "the rules win" or cite his words.
3. "he is a department head" unsourced (claim 18) and department not named (point 1). Fix: cite or remove.
4. Point 3 completeness not shown (OSCAR-PROTOCOLS.md still waiting on section 2 entries). Fix: leave as is but keep the open-gap note in the first Questions for you of Oscar's first reply.
5. Sonnet/Haiku wording overstated (claim 20). Fix as above.
6. Addendum section 6 second prompt, and stale "not yet read" line. Fixes above.
