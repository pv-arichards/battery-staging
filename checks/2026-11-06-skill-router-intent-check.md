# Check: skill router intent (2026-11-06)

Date: 2026-11-06
Checker: separate adversarial helper; read-only except this receipt.

## Files checked
- /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/intent/skill-router.md (69 lines, read in full)
- /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/intent/README.md (read in full)
- Record: /Users/andre.richardson/.claude/plans/battery-skill-suite.md (289 lines, read in full, lines 1-189 and 190-289)

## Rules

1. Quotes verbatim: PASS (one minor note).
   Fixed-string grep of every double-quoted Jackson text against the record: all found (When I send a prompt / should signal and trigger automatically / There should be no manual invocation / I asked for a skill router. ; the line-7 goal sentence; the whole "personality" paragraph; "first, we need to know what we're enforcing to know how to enforce it"; the "You will have a plan in place ... No exceptions." sentence; "Both"; "Hybrid"; "Above + tool loader"; "Everything else is fail close"; "Missing + per task"; the Q10 sentence; "Every turn"; "Battery file, hook-read"; "Small slice, both. get the mvp working now first and then add more"; "Script, then agent"). Ellipsis joins keep record order (record line 226).
   Minor: skill-router.md:15 writes 'personality' in single quotes; the record (line 272) has double quotes. Nesting change only.

2. Q1-Q15 match record: PASS, with small gaps (see findings).
   - Q1 record 247; Q2 249 and 275; Q3 250; Q4 251; Q5 261 plus correction 264-265 (only no-block exception is "skill cannot be found": intent line 31 and 61 state it); Q6 262; Q7 267; Q8 268 and 270-271 (session-start reset on startup, resume, clear, compact present at line 34); Q9 274; Q10 276-277 (every step present, line 36); Q11 278; Q12 279; Q13 280; Q14 281; Q15 283. Each answer text matches.
   - Always-use list (7 skills) matches record line 150, with bat-incremental-implementation swapped per record 166 and 282.

3. Paths exist: PASS.
   ls: pv-arichards/battery-harness/AGENTS.md, docs/specs/2026-11-02-verify-every-turn/stage-map-draft-3.md, docs/intent/ all exist. AGENTS.md:45 is "### Test what Jackson asked for". Record file exists. /Users/andre.richardson/Documents/jackson-richards/checks/ exists.

4. Line numbers: PASS.
   - jackson-richards/CLAUDE.md:15 is "For hooks, follow the docs ... Tests must prove behavior in real use, not just pass." The record (line 250) cites this same line for Q3, so the citation is faithful. But the line says "behavior in real use", not "one failing test per ask"; that half comes from AGENTS.md:45.
   - Record line 7 is the request containing the quoted goal sentence: correct.
   - The intent does not use "record line 150" itself; always-use list is labeled "record, 2026-11-04" (matches line 150's date).

5. No work data in a tracked file: PASS.
   grep for @, WLU, Web Lightning, KITT, work email, org ids (3d8c, 71a9), Glean, dsvgf: no hits except line 69 "setting up the work account" (an out-of-scope item name, no email, org name or account data).

6. Plain words: FAIL (should-fix). AGENTS.md "Plain words only" requires a term to be explained in the same sentence. Unexplained: "hook" / "hook-read" (lines 31, 34, 38, 39, 52), "gate" (line 36, never defined), "fails closed" / "Fail closed" (line 61 and 31 only partly explain), "compaction" (34), "session-start hook" (34), "Sonnet checker" / "Sonnet or Haiku" (41, 62), "tool call" (27), "hook event" (52), "with/without tests" (37).

7. Omissions: PASS with should-fix gaps.
   Record line 260 items (approved success list, core rule, his order, shared path with hook events) are all present at lines 47-52, but the success list (record 44-74, incl. the 5 and 15 added) is only a pointer, not restated. Other gaps below.

## Findings

Blocking: none.

Should-fix
1. Jargon unexplained (rule 6). Fix: add a one-line plain gloss at first use, e.g. "hook = a small program Claude Code runs automatically at set moments"; "gate = the check that refuses a tool until the skill is called"; "fail closed = when something breaks, stop and tell him"; "compaction = Claude shortening a long chat"; "Sonnet/Haiku = the smaller Claude models helpers use".
2. Q13 drops record words "and their skills, decided with him" (record 280). Fix: change to "A few job types and their skills, decided with him, with hooks for just those, tested live; then grow."
3. Q5/Constraints drop "tell him at the top of the reply" and the "no skill fits" case (record 248, 252). Fix: add "Tell him at the top of the reply" to Q5 and constraints line 61.
4. Q1 says "refuses every tool call" with no mention of the Q6 pass-through tools (record 265: they stay exempt so a block cannot lock out reaching him). Fix: add "except the Q6 tools".
5. README line 3: "One file per topic. The spec and plan for a topic go in docs/specs/" is not in the record (record 287 says only: README states the folder's purpose). Fix: delete that sentence or mark it "(mine)" for his yes.

Minor
6. Single vs double quotes around personality (line 15). Fix: use the record's double quotes inside the sentence.
7. Success list is a pointer only (line 49); the 5 and 15 added items are not restated. Fix: list them or name the record lines (44-74).
8. Q3 row omits that his answer was "Both, plus I've answered this question more than once" (record 250). Fix: quote it.
9. CLAUDE.md:15 only supports "tests prove behavior in real use"; "one failing test per ask" is AGENTS.md:45. Fix: split the citation so each source backs its half.
10. "Q1 to Q15" numbering: record 109 says no item numbers in messages to him; labels are used in the record's own question boxes, so low risk. Fix: add the short question name beside each number (already done) and keep.

## Overall verdict: PASS (no blocking findings; 5 should-fix, 5 minor)

## Fixes applied (author, 2026-11-06)
Findings 1-9 fixed in skill-router.md (plain-word list added; Q1 exemptions; Q3 quote and split citation; Q5 and constraints now say "no skill fits or can't be found, tell him at the top of the reply"; Q13 phrase restored; double quotes; success list cites record lines 44-74). Finding 5: README sentence removed. Finding 10 kept as is (short question name beside each number). Quotes re-checked by grep after the fixes.
