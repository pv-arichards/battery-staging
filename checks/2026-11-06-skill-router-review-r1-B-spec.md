# Round 1, Part B (His words) + S5 + S7, on spec.md

Reviewed: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router/spec.md (all 105 lines read).
Opened: record lines 43-74, 89-107, 226, 228-295 of /Users/andre.richardson/.claude/plans/battery-skill-suite.md; intent file lines 1-81; review-checklist.md; battery-harness/AGENTS.md.
Counts: 4 blocking, 11 minor.

## S5 (quotes) result, fixed-string grep (`grep -F -c`) against the record
Match (count 1 each): "Practice folder first"; "Everything else is fail close."; the full R:264 sentence "that skill checking script is the one exception where if the skill cannot be found, you don't block, you just tell me so I can fix it."; "Never let it through"; "Script, then agent"; "Yes, add it"; "Above + tool loader"; "Missing + per task".
"Whatever I agreed upon is what these tests are to ensure you have implemented." is not in the record (count 0) but is an exact match in AGENTS.md:47 (`grep -F -c` on AGENTS.md = 1), which is the file the spec cites. Pass.
The line 18 quote fails (B4 below).

## S7 (private words) result
`grep -n -i -E "kitt|wlu|gallant|squire|@[a-z]|\.com|work (email|account|data)|employer|elijah"` on spec.md: only hit is line 102, "Put work data in tracked files (I:76)", which is the rule itself, not data. No work email, employer or work-org name. One unestablished item (M-S7 below). Pass with that note.

## BLOCKING

**B1. Q4 (out of scope) is dropped.** spec.md has no out-of-scope statement anywhere (Objective lines 17-21, Boundaries 87-104). Record R:251: "Turning off add-ons,More skill merges,Work account setup. All three stay out of the router build." Intent I:79-81 repeats it, and I:42 lists it as decision Q4. Checklist Part B requires Q1 to Q15 carried without drop. Fix: add to Objective (or Never) "Out of scope: turning off add-ons, more skill merges, work account setup (Q4, R:251, I:79-81)."

**B2. The carried approvals in the intent file are not carried.** I:59-64 says these are "still part of this intent": the approved success list with the 5 and 15 added items (R:43-74), the core rule (R:91), his order "first, we need to know what we're enforcing to know how to enforce it" (R:97), and "one shared start-to-finish path with task-specific add-ons... reusing stage-map-draft-3" (R:107). The spec's Objective points only at I:18-29, I:31-33, I:52-57 and I:66-69 (lines 18-20); `grep -n -i -E "stage-map|success list|core rule|enforc"` finds none of them in spec.md. Several of those approved items are router asks with no test row in section 5: "Requests the map doesn't match are flagged so a route can be added" (R:54), "No wasted effort: nothing loaded twice, no send-back loops" (R:57), "The map doesn't bloat rules files" (R:56), "A routed skill that can't be found or run is flagged at once" (R:55; covered only by the skill-not-found row). Fix: in Objective add a line carrying I:59-64 by reference and list each success-list item that is a router ask in the section 5 table with its test or a stated check.

**B3. Asks with no test row (checklist rule: each ask gets a failing-first test, or a stated check).** Section 5 table lines 74-85 has no row for:
- Q2 "Both": map first, then skill descriptions; he is told which skill was picked; a prompt the map misses is flagged (R:249, R:275, I:40). Not in the table, Objective or Boundaries.
- Q1's "tell" half: row line 74 tests refuse-then-allow only; "Tell on the prompt" (R:247, I:39) has no assertion.
- Q14 always-use layer: the 7 named skills each demanded on every turn (R:281, I:55-57). Only the "write a plan" job has a row (line 83).
- Q12: map file is read only by the hook (R:279, I:50). Structure line 39 states it; no test.
Fix: add one row per ask above, each with a failing-first test and source, or "checked by hand: how".

**B4. S5 fail, line 18.** The quote `"When I send a prompt... should signal and trigger automatically... There should be no manual invocation... I asked for a skill router."` is not a substring of the record: the whole string, grep -F -c = 0. Each fragment matches (record line 226, count 1 each), but the quote leaves out text between fragments (record line 226 has, for example, "based upon what type of prompt I'm sending, as far as what I'm asking for," and "It's automatic."). AGENTS.md "Work from the record": "Quote Jackson exactly and never shorten a quote." The same shortened text is at I:22, so the intent file has the same fault; the record wins (I:4). Fix: quote the full sentence(s) from record line 226, or give each fragment its own quote marks with the record line and no "..." joining.

## MINOR

**M1. Header and Always bullet add a gate he did not set (line 3, line 93).** "Nothing outside the practice folder is touched until Jackson says yes to the plan" and "Keep all practice work inside P until he says yes to the plan." His correction R:293: practice folder first; app-session and Mac-wide steps follow after it, each settings change needing his yes. "Yes to the plan" as the gate is not in the record (nearest: I:77 "a plan in place... before you touch anything in this system"). Also line 3 is false as written: the spec folder, facts folder and task 0.9's copy (line 42) are outside P. Not marked (mine). Fix: reword to R:293 and I:77, or mark "(mine)" and list as a question.

**M2. Unmarked author choices, line 28.** The flag set `--permission-mode acceptEdits --max-turns <N> --output-format stream-json --verbose --debug-file` is the author's chosen form (the facts file shows it ran, but nothing in the record asks for it). Only N is tied to a question (plan.md M12). Fix: label the form "(mine)".

**M3. Unmarked choice, line 43.** "Each practice task works in its own folder copied from P/template" is the author's design. Fix: "(mine)".

**M4. Unmarked choice, section 5 ladder steps 1 and 3 (lines 66, 68).** "offline, against saved real hook inputs" and "An app session in the practice folder, started by his click" are not in the record. R:293 says only that the app-session step follows the practice folder; it does not put the app session in the practice folder. Fix: mark "(mine)" or cite R:293 only for the order.

**M5. Test designs chosen by the author but section 5's own rule (line 63, "A test of something I chose is labeled (mine)") is not applied.** Row 75 ("six faulty-script variants, plus no-onFailure controls"), row 77 ("record what the agent does"), row 79 ("keeps blocking past 8 when the limit is raised"). The count "six" and the controls are the author's. Fix: label the chosen detail "(mine)".

**M6. Q7 row is an observation, not a failing-first test (line 77).** Q7 is answered by "Everything else is fail close" (R:267): the gate keeps refusing, no limit. "Record what the agent does" cannot fail. Fix: assert the Nth refusal is still a refusal (and the Q6 tools still pass), per R:267.

**M7. Q8 per-task half has no held row (line 78).** The Ask column of the table is "Reset on start, resume, clear, compact; each helper owes its calls", leaving out "again whenever a new task starts" (R:268, I:46). The Objective (line 21) says what counts as a new task is held, but the table has no "held until Checkpoint A" row for it, as Q10 has (line 85). Fix: add the held row.

**M8. Q10 decision not cited in his words (lines 85, 104).** Q10 is decided: a call, typed or by the agent, counts only with proof of use (R:276, I:48). Line 104 cites an Anthropic page for "treat a call as proof of use". Only the form of the proof is held (R:292). Fix: cite R:276 on line 104 and add a test that a bare call without proof is not counted.

**M9. Q15 row leaves out half of the script's job (line 80).** R:283 and I:53: the script checks missing marks AND that named skills/files exist. Row tests only the missing mark. Fix: add "script blocks a reply naming a skill or file that does not exist".

**M10. Q9 send-back detail untested (line 79).** R:290: "each send-back names the exact claim and what's missing." No test. Fix: add that assertion to the row.

**M11. Q13 success check untested (I:69, R:280).** "The first slice works end to end before anything is added." No row or stated check. Fix: add as a checkpoint row.

**M-S7. Unestablished, path root B (line 7).** `pv-arichards` appears in the path `J/pv-arichards/battery-harness`. It is also the GitHub owner in the git remote (`git remote -v` in battery-harness: github.com/pv-arichards/solemn.git) and in AGENTS.md ("pv-arichards/battery"). I could not establish from the record whether it is a personal or a work name; no Battery `tools/check_private.py` exists (`ls` failed; record line 105 says Squire has one). Fix: ask Jackson, or run Squire's check against spec.md and plan.md.

## What I checked and found consistent (no finding)
- Q5 line 75, Q6 line 76, Q9 line 79, Q11 line 81, skill-not-found line 82, write-a-plan line 83 match R:261-290, R:264, R:262, R:290, R:278, R:89.
- Held items in Objective line 21 (new task, proof of every step) match R:292.
- Boundaries cover: fail closed except skill-not-found (R:264); git yes, settings yes including the 8 limit (R:290); Sonnet/Haiku; no work data (I:76); no ~/.claude/settings.json before his yes (R:293).
- Line cites into R and I resolve to the right lines: I:39-53 (Q1-Q15), I:55-57, I:66-69, I:75, I:76, R:89, R:264, R:290-293.
