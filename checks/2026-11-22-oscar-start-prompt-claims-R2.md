# Receipt R2: check of START-PROMPT-oscar-successor.md (2026-11-22)
Checker: Sonnet, default effort. `date -u` at script run: Sun Nov 22 11:43:57 UTC 2026.
Order followed: skills claims-verification and verify-before-done called; plan written to /Users/andre.richardson/Documents/jackson-richards/checks/PLAN-2026-11-22-oscar-start-prompt-check-R2.md before any read; then reads. One agent, no second helper (said plainly). No live cold-start run.
Target: /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3/memory/START-PROMPT-oscar-successor.md
VERDICT: FAIL (3 leftover faults; 6 of round 1's 7 items cured, 1 partly).

## Round-1 cures
1. Step-0 clash with the frozen After prompt: PARTLY cured. Prompt now says "step 0's Foreman address is from the old account ... send it nothing before Jackson's word." COMPACT-PROMPTS also has step 5 (harvest writes files) and step 7; the note names only step 0. Fix: add "step 5 (harvest) waits for his word too", or put it to him.
2. "rules win" unsourced: cured. grep -c 'rules win' = 0. Replaced by "A clash between a rule and a file goes to Jackson."
3. "department head" unsourced: cured. grep -c 'department head' = 0. Prompt now says head-or-staff is NOT settled, quotes S144 and S147 whole (both found in SECRETARY-RECORD.md lines 43 and 40) and says ask Jackson. "his department is product management (S481)": S481 says "product manager"; the word "department" is an inference (see leftover 3).
4. Point 3 completeness: cured in the map (B, row 3 says NOT shown, gaps in OSCAR-TODOS item 1). Not in the prompt body (see leftover 2).
5. Sonnet/Haiku wording: cured. Now "follow the rulebook's Sonnet/Haiku policy, model and effort named; a stronger one only on his yes."
6. Addendum section 6 older prompt: cured. Header says "This prompt replaces the shorter one in the addendum's section 6." (addendum has `## 6. First message to paste...`).
7. Stale "not yet read" line: cured. Header now cites the round-1 receipt, which opens.
(Round 1's receipt lists six faults, not seven; I read the seventh as the claim-21 and fault-1 split.)

## Scripts re-run
- Paths: 17 distinct full paths in the prompt, `test -e`: 17 OK, 0 MISSING.
- Headings: 15 of 15 log headings, 8 of 8 rulebook headings, AGENDA "NOT ACCOMPLISHED WHEN THIS FOREMAN WAS SUNSET" (1), Foreman addendum two headings (3 matches), Oscar addendum sections 2 to 5 present, "Waiting on him" present. All exact.
- Quotes: S481 whole (line 1681 grep -F = hit); S483 question and reply "writes" whole (lines 1712-1716); S144 and S147 quotes exact (lines 43, 40).
- Marks (shasum -a 256, first 12) now vs prompt:
  - HANDOVER-2026-11-21-oscar5-r3 e89f936a8eac = match
  - COMPACT-PROMPTS-oscar5-r3 b20ed0ab9e07 = match
  - oscar-addendum 93269da66949 = match
  - OSCAR-PROTOCOLS bdba67fbe527 = match
  - OSCAR-TODOS 535bacae30d2 = match
  - SUCCESSOR-PROMPT-MUST-HOLD: prompt says fa4661100f9e, NOW d8af29ac17ab = MISMATCH
  - HANDOVER-2026-11-22-foreman-addendum: prompt says bec83f47e419, NOW fa3f392f7793 = MISMATCH (file is called live in the prompt, so drift is expected, but the prompt's mark is now wrong)

## Leftover faults
1. (new in round 2: the standard moved) SUCCESSOR-PROMPT-MUST-HOLD.md now holds THIRTEEN things, not twelve. Jackson answered "B: Change it", adding "plus protocols for the roles that do have them WIP or otherwise" (thing 13). Its mark is now d8af29ac17ab. The prompt and map say "twelve" and cite the old mark. Fix: change to thirteen, update the mark, add map row 13.
2. Thing 13 not met in the prompt: it must name Oscar's protocols file (it does, OSCAR-PROTOCOLS.md) AND "say plainly how far along it is". The prompt does not; only the map says completeness is not shown. Fix: add to the prompt a line, e.g. "OSCAR-PROTOCOLS.md is unfinished: gaps a, a2, b, c, d are open in OSCAR-TODOS.md item 1; the addendum's section 2 rules are not yet written into it." (verify against OSCAR-TODOS before sending). Also the prompt never mentions that the Foreman's, Recorder's and Tango's protocol states exist; optional, Oscar's own is what thing 13 asks for.
3. Marks: update the Foreman addendum mark to fa3f392f7793 (or say plainly it is a live file with no fixed mark). Also "his department is product management (S481)": S481 says "product manager" only; fix: "(S481: product manager)" and drop "department".
4. Step 0 only partly cured (cure 1 above): step 5 harvest and step 7 not named.

## The point list (13 now), grade
1 met (head or staff left open, quotes exact) | 2 met | 3 met by pointer, honest in map | 4 met | 5 met | 6 met | 7 met | 8 met | 9 met | 10 met | 11 met except stale foreman-addendum mark | 12 partly (step 5 of After prompt) | 13 not met in prompt text (leftover 2).

## What I tried to break
Re-ran every path, heading, mark and quote by script; looked for the removed unsourced phrases; compared the must-hold list's current text and mark against what the prompt says; checked that the quoted S147 note about "wrong derivation" is in the record line. Not tested: a live fresh agent following it.
