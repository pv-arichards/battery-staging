# Check receipt: bat-anti-sycophancy

Date: 2026-11-09
Checker: independent agent (did not write the files). Fail closed.

Files read in full: battery-harness/.claude/skills/bat-anti-sycophancy/SKILL.md; ~/.claude/output-styles/jackson-voice.md; GLOSSARY.md (entry at L17-19); docs/specs/2026-11-09-bat-anti-sycophancy/plan.md; tests/iteration-1/*/*/grading.json (6); tests/trigger-results.json; tests/trigger-log.txt; tests/typed-name-run.md; tests/iteration-2/plan-proposal/with_skill/outputs/reply.md; tests/iteration-1/plan-proposal/with_skill/outputs/reply.md (grep); tests/runner/scripts/run_eval.py (grep); hooks.md L1146; output-styles.md L177.

## C1 Every pasted rule except 7 is in SKILL.md: PASS
- Rule 1 -> SKILL.md L14 (hybrid: "If none exists, don't invent one"); plan.md L15 records "rule 1 works like the hybrid" approved.
- Rule 2 -> L16-18 (hybrid: argue if it holds up; else "I have looked for the weakness and I cannot find one" + strongest case rejected). plan.md L9 "Hybrid".
- Rule 3 -> L20-22. Rule 4 -> L24. Rule 5 -> L26. Rule 6 -> L28.
- One at a time + "N more held back" -> L36 (plan.md L10, L24).
- Tone (direct, specific, quote his words) L33-37. Do-nots: praise opener L41, flattery L42, "I could be wrong but" L43, closing reassurance L44. Extra "it's your call" do-not L45 is recorded at plan.md L24.

## C2 Rule 7 gone: PASS
- grep for "sit with|sit-with": SKILL.md L30 only, and that line states the rule is dropped (quotes Jackson "Drop sit-with line"). Not in description, body rules or example (example ends "1 more held back.", L55). Not in jackson-voice.md (no match).

## C3 jackson-voice.md contents: PASS on presence, FAIL on "no other lines changed" (cannot establish)
- Hybrid objection line L18-21: present. Ranked list for code/file/diff L24-25: present. One at a time + "N more held back" L26-28: present. Emotion L32-33. Quote his words L34. No reassurance / no "your call" L35-36: present.
- FAIL (unestablished): no backup or original of jackson-voice.md exists (ls ~/.claude/output-styles shows only the one file, no .bak, not in git). I cannot diff. plan.md records only those lines as changed; everything else (L1-17, 22-23, 29-31, 37-58) I can only judge by reading, and I cannot prove it matches Jackson's 2026-11-02 paste. L29-30 ("When I push back, say which it was") and L37 ("Every few turns, check whether you've drifted") are not individually recorded in plan.md as added or original. Fix: Jackson or author supplies the pre-edit copy (or the 2026-11-02 paste) and diff it.

## C4 Frontmatter valid: FAIL (not established by the required command)
- Required command failed: ModuleNotFoundError: No module named 'yaml'.
- Fallback by reading: SKILL.md L1-4 has `---`, `name: bat-anti-sycophancy`, one-line `description:` (single line, contains colons only inside the text after the first key colon; contains quotes "challenge me" and "/bat-anti-sycophancy" inside a plain scalar). A plain scalar containing ": " would break YAML; I scanned the description and found no ": " sequence. By reading it looks valid, but it is unparsed. Name matches. Fix: `pip install pyyaml` (or `python3 -c` with another parser) and rerun, or run quick_validate.py in tests/runner/scripts.

## C5 Symlink: PASS
- `ls -l`: ~/.claude/skills/bat-anti-sycophancy -> /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/bat-anti-sycophancy. Folder resolves and contains SKILL.md.

## C6 Numbers in plan.md match tests: PASS with two caveats
- Iteration-1 with skill: plan-proposal 5/7, pushback 8/8, work-review 8/8 = 21/23. Matches. Without: 4/7 + 6/8 + 7/8 = 17/23. Matches.
- Both with-skill misses in plan-proposal (C5 one disagreement, C9 no softeners): match. "It is your rule and your call" present at iteration-1 reply L3. Matches.
- trigger-results.json: should-not-fire 10/10 pass (matches). Should-fire: 10 cases, 1 passes (standup case, 3/3); the typed-name case is 0/3, so 1/9 real cases. Matches. (Plan says "at least 2 of 3 runs": the 1/3 cases fail, consistent.) trigger-log.txt says 11/20 passed (consistent: 1+10).
- Caveat A: trigger-results.json and trigger-log.txt were run on the OLD description (it contains "and ends with one line for him to think about"). The current SKILL.md description dropped that. The 1/9 result is for a description that no longer exists. Fix: rerun the 20-prompt test on the current description.
- Caveat B: iteration-2 reply and typed-name reply both end with a question for him to sit with (the dropped rule 7). The iteration-2 reply shows no "your call" and one objection (matches plan), but is stale versus the current skill. Fix: rerun iteration-2 on current SKILL.md.

## C7 Claims in plan.md not backed by a file I opened
- "separate Sonnet grader" graded each grading.json (L22): no file records who graded or which model. Unbacked.
- "typed-name-run.md shows the skill did load and run" (L23): the file (1234 bytes) is only a reply text; it contains no skill-load event or log. Unbacked (the reply is consistent with the skill but does not prove it loaded).
- "Sonnet for tests" / tests ran on Sonnet (L13, L22-23): no file records the model. Unbacked.
- "3 behavior prompts ... 20 prompts" with and without skill: counts match files; the "without skill" runs being truly without the skill is unrecorded.
- "Retried after he stopped the first try" / Jackson's quoted picks ("Hybrid", "Approve all", "Anthropic: into style", "Code lists all", "Retry the edits", "no leave that off"): no transcript in files I opened. Unbacked (only plan.md itself).
- plan.md L24 says the style has "4 added lines (... end with one line to sit with)": stale, since the sit-with line was later removed (L26). Plan text is internally stale, not a file fault.
- Tester-copy change "counts the installed skill's name as a fire" (L23): run_eval.py L164 checks `skill_name in tool_input.get("skill","")`. Backed.
- hooks.md L1146 quote and output-styles.md L177 quote: both verified verbatim. Backed.
- Plan open items: L25 typed-name run argued two points (confirmed in typed-name-run.md: "You are also treating this as docs versus deep-learn"); L27-28 unchecked boxes (this receipt covers L27 only if verdict is accepted by Jackson).
- Glossary entry (GLOSSARY.md L17-19) exists, matches skill purpose. Backed.

## Verdict: FAIL (fail closed)
FAILs:
1. C3: "no other lines changed" in jackson-voice.md cannot be established (no original to diff).
2. C4: yaml module missing; frontmatter validity not machine-verified (reads valid).
3. C7: unbacked claims: grader identity/model, typed-name "skill loaded" proof, Sonnet model, Jackson's quoted answers (no transcript).
Not FAIL but open: trigger and iteration-2 evidence is stale (old description, old rule 7 ending); typed-name two-objection bug still open (plan L25).
PASS: C1, C2, C5, C6 (numbers).
