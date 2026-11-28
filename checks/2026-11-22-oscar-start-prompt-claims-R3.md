# Receipt R3: check of START-PROMPT-oscar-successor.md (2026-11-22)
Checker: Sonnet, default effort. `date -u`: Sun Nov 22 11:46:56 UTC 2026 (last command run). One agent, no second helper (said plainly). No live cold-start run.
Order followed: skills claims-verification then verify-before-done called; plan written to /Users/andre.richardson/Documents/jackson-richards/checks/PLAN-2026-11-22-oscar-start-prompt-check-R3.md before any read; then reads.
Target: /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3/memory/START-PROMPT-oscar-successor.md
Target mark: `shasum -a 256` = f9a52a4d7fed1c00... = f9a52a4d7fed (matches the mark given). 14894 bytes, read whole.

VERDICT: PASS (no blocking fault; 2 minor notes below).

## Round-2 leftover faults
1. "twelve" and old must-hold mark: CURED. Prompt header says "fourteen things" and "mark 887f52073ec0"; shasum of SUCCESSOR-PROMPT-MUST-HOLD.md now = 887f52073ec0. Map has 14 rows.
2. Thing 13 (protocols file, how far along) not in the prompt: CURED. Prompt has "YOUR PROTOCOLS FILE, HOW FAR ALONG (point 13...)": names OSCAR-PROTOCOLS.md by full path, "96 entries", entries 1-43 Oscar's, 44-96 staff, five gaps a, a2, b, c, d (OSCAR-TODOS.md item 1 line 4 lists exactly (a), (a2), (b), (c), (d)); grep of OSCAR-PROTOCOLS.md: headings "## 43." (line 152) and "## 44." (line 157) and "## 96." (line 361); count of numbered headings = 96; "Not yet in it" line exists (line 370); addendum section 2 not yet written in (addendum section 3 says "Write every rule in section 2 into OSCAR-PROTOCOLS.md").
3. Foreman-addendum mark and "department": CURED. The prompt now gives no mark for the foreman addendum and calls it a "live file" (a mark of 3249978f14d2 now; any fixed mark would be stale). "(S481: product manager)" replaces "department".
4. Step 0 partly cured (step 5 harvest, step 7 not named): CURED. Prompt now names step 0 "live" message and step 5 "tell the foreman" as sends to hold; step 5 harvest (compact prompts line 21: writes three files, no send) and step 7's pointer to M-READY-TO-TRANSFER.md. That file line 6 reads `Post "READY-TO-TRANSFER-<name> ...` so the "ends in a post" claim holds.

## Scripts re-run
- Full paths: 19 distinct /Users/... paths extracted from the prompt, `test -e`: 19 OK, 0 MISSING (includes the R1 receipt /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-22-oscar-start-prompt-claims.md and the rulebook AGENTS.md). Relative "J/messages/M-READY-TO-TRANSFER.md" also exists.
- Marks (first 12 of shasum -a 256, now vs prompt): HANDOVER-2026-11-21-oscar5-r3 e89f936a8eac = match; COMPACT-PROMPTS-oscar5-r3 b20ed0ab9e07 = match; HANDOVER-2026-11-22-oscar-addendum 93269da66949 = match; OSCAR-PROTOCOLS bdba67fbe527 = match; OSCAR-TODOS 535bacae30d2 = match; SUCCESSOR-PROMPT-MUST-HOLD 887f52073ec0 = match. Other 12-hex string in the prompt, 93783622df0b, is part of the REVAMP-MAP filename, not a mark.
- Log headings (FOREMAN-PROTOCOLS.md): 17 of 17 named headings present as the start of a "##" heading (the headings carry a date suffix; the named words are an exact prefix). 0 exact-whole-line matches, so "exact words" holds as prefix only (minor note A).
- Rulebook headings (AGENTS.md): 9 of 9 present exactly, 1 match each.
- Other headings: AGENDA "NOT ACCOMPLISHED WHEN THIS FOREMAN WAS SUNSET" 1; Foreman addendum "Agents and how to reach them" (line 41) and "Codex when its limit lifts" (line 44, date note after it); Oscar addendum sections 1-6 present (2 rules, 3 fixes, 4 questions, 5 next action, 6 first message); OSCAR-TODOS "Waiting on him" line 11.
- Quotes (python str.count, whole): S481 "Oscar is the product manager. Tango is in charge of the actual rights and coding . Alpha is the engineering manager, and Golf is the QA/QE department." = 2 hits in SECRETARY-RECORD.md (line 1681 and one more); S483 question "Still open from before: “Tango is in charge of the actual rights and coding”: is “rights” the word “writes”?" = 1 hit (line 1712 area); reply "writes" present; S144 "if youre on a jury, youre a head. staff is after then senior" = 1 hit (line 43); S171 "I don't know how to be any more clear ... You are never going to be staff." = 2 hits (line 515 and one more); FOREMAN-PROTOCOLS.md: "plus protocols for the roles that do have them WIP or otherwise" = 1 hit; "prompt refining and reasoning guide protocols WIP?" = 1 hit.
- Claim "record's earlier reading of S147 and S149 as Oscar is staff was wrong (S171 row)": OSCAR-PROTOCOLS.md line 155 says so. Holds.
- Claim "(also OSCAR-PROTOCOLS.md entry 10)": heading "## 10. Oscar is always principal (R, S171..." (line 41). Holds.
- ADR 0006 "parked since 2026-11-21T04:52Z": AGENDA line 67 "RESUME LIST ... (2026-11-21T04:52Z)". Holds as the stop point. FAILED claim for REVAMP-MAP "Golf's last round: FAIL": grep finds a FAIL line in the file. FINDINGS-round3.md says "ROUND 3: FAIL, 6 open faults". Holds.

## The 14 points (SUCCESSOR-PROMPT-MUST-HOLD.md)
1 met (first paragraph, S481, S171, headings) | 2 met (READ list, five full paths) | 3 met (OSCAR-PROTOCOLS.md plus addendum section 2; completeness honestly stated) | 4 met | 5 met | 6 met | 7 met | 8 met | 9 met | 10 met | 11 met (inbox path, Foreman addendum headings, window names found in app) | 12 met (last paragraph, addendum section 5, sends held, step 0/5/7 note) | 13 met | 14 met (ADR 0006, REVAMP-MAP, /jx-prompt-refining, "unconfirmed" stated, item 14 pointer for the rest; item 14 holds M-HIS-ANSWERS files, MOMENT-TABLE, parts/, which open from there).

## Orders to agents Jackson did not give
Prompt: "do no step that sends a message to any agent before Jackson's word"; "Give no agent an order before his word"; step 7's post held "for his word". It orders no agent. One instruction to Oscar: "find the new Foreman's window in the app" is a lookup, not an agent order. PASS. Items stated as Jackson's: points 13 and 14 are marked "NOT confirmed"/his words whole; the must-hold list is marked "NOT yet confirmed by Jackson".

## Minor notes (not blocking)
A. Log headings carry date suffixes; the prompt names them by prefix. The words are exact, so a find-by-prefix works. Fix if wanted: none needed.
B. Prompt says "Checked by a separate agent before its last fixes" (R1 receipt); this R3 and R2 receipts are not cited. Fix: optionally add the R2 and R3 receipt paths.
C. Not tested: a live fresh agent following the prompt.

## What I tried to break
Re-ran paths, marks, headings, quotes by script; checked each R2 leftover against the file text; compared prompt's "96 entries" and "1 to 43 / 44 to 96" to heading lines; looked for a stale foreman-addendum mark (none now); looked for orders to agents Jackson did not give (none); checked the step 0/5/7 claims against COMPACT-PROMPTS lines 8, 21, 23.
