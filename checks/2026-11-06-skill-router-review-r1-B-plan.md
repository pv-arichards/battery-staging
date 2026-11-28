# Round 1, Part B (his words), plan.md, plus S5 and S7

Reviewed: OUT/plan.md (187 lines, read in full). Opened: the contract; review-checklist.md; the record R from line 228 to 295 and lines 43-107; the intent file I (all 81 lines). Result: 3 blocking, 6 minor. S5 passes. S7 passes (one note).

R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md. I = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/intent/skill-router.md.

## S5: quotes attributed to Jackson (fixed-string grep, record vs plan.md)
Command: `grep -c -F -- "<quote>" R` and the same on plan.md. Every quote below returns record=1 or more and plan=1:
- "You will have a plan in place that guides ... No exceptions." (plan:6, R:253)
- "Yes, add it" (plan:27, R:89)
- "that skill checking script is the one exception ... so I can fix it." (plan:28, R:264)
- "non tech lang only" (plan:29, R:289)
- "Never let it through" (plan:30, R:290)
- "Practice folder only" (plan:31; record=2, R:291 and R:293)
- "Practice folder first" (plan:31, R:293)
- Q answers in plan:24: "Above + tool loader", "Missing + per task", "Battery file, hook-read", "Small slice, both. get the mvp working now first and then add more", "Script, then agent" (all exact). The bare "Both" for Q1, Q2, Q9, Q14 matches (record has 5 hits).
- Record line numbers cited (R:89, R:92, R:253, R:264, R:284, R:289-293) were each opened and are correct. I line cites (I:4, :40, :43, :57, :73, :75, :76) are correct.
- Result: no mismatched or shortened quote. No (note) text is passed off as his words: plan:26 marks (note) correctly at plan:28, :30, :31, :32.

## S7: private words
`grep -n -i -E "kitt|wlu|squire|gallant|@[a-z]+\.|glean|employer|work org|company" plan.md` returns nothing. The only organisation-like string is the real folder name `pv-arichards` in the B path (plan:10), which is the repo's real path (AGENTS.md and I use it). Whether `pv-arichards` is a work-org name I cannot establish from any file I opened. Fix if it is: leave the path as is (it is a real path) and ask Jackson; no change needed otherwise.

## Blocking

1. plan.md:62, :148-156 (6b-3, 6b-4, 6b-5, 6b-6, 6b-7, 6b-8): the plan holds seven questions until after the practice test, and the record holds only two. Evidence: R:292 says "Held for after the spike (options need its facts): what counts as a new task; what proof of every step looks like." (6b-1 and 6b-2 only). R:253: "Do not proceed without asking more questions that you could have asked now." R:257: "If you don't have clarity on that, you continue to ask questions." 6b-3 (which skills the "write a plan" job routes to; Q13 says the slice is "decided with him"), 6b-4 (no-fit behaviour) and 6b-5 (map path; it also duplicates 6a M1) do not need practice-test facts. Holding them is the author's choice and is not marked (mine). Fix: move 6b-3, 6b-4, 6b-5 (and 6b-6, 6b-8 if answerable now) into 6a so they go to him before Piece 0, or mark the holding choice (mine) with the reason each one needs spike facts.

2. plan.md:24, :148-156, whole file: the carried approvals in the intent file are not carried. plan:24 only says they "are in I:35-64; they are not copied here", and I:35-64 holds the decisions table; the carried approvals are I:59-64. Nothing in the plan names or traces: the approved success list, 5 + 15 items (I:61, R:43-74); the core rule (I:62, R:91); his order "first, we need to know what we're enforcing to know how to enforce it" (I:63, R:97); "one shared start-to-finish path ... each step tied to a hook event, reusing stage-map-draft-3" (I:64, R:107). Grep of plan.md for `stage-map`, `success list`, `core rule`, `Karpathy`, `enforcing` returns 0 hits. Also absent: the purpose and test (I:25-29, R:272-273: no skill or source behind an action, claim or output = junior = failure), Users "every agent on this Mac" (I:31-33), Q3 (testing, I:41), Q4 and Out of scope (I:42, I:79-81: "Turning off add-ons,More skill merges,Work account setup"); grep for `Q3`, `Q4`, `out of scope`, `work account`, `add-ons` returns 0 hits. The checklist Part B names "the carried approvals in the intent file" as required. Fix: add a short section 2 line per carried item and per missing Q (Q3, Q4), each marked either "in first slice, tested by U/Piece n", or "later, per Q13", or "out of scope"; add the out-of-scope list to section 9.

3. plan.md:64, :92, :96-100 (Piece 2 gate lifts on a Skill call; U1 pass test "then the refused tool succeeds"): Q10 is "it only counts in any situation if the agent shows proof of actual usage" (R:276; I:48 "A call counts only with proof that every step of the skill was used"). Q1 says refuse "until that skill is called" (R:247). The plan builds the gate to credit any Skill call (fact 2, Piece 2 "record by after-tool check") and never says that this treats a bare call as "called", which Q10 says does not count on its own. This is an unflagged gap between two of his answers, and it decides what the gate does. 6b-2 asks only "what proof looks like", not whether the gate waits for proof. Fix: add to 6b-2 (or to a new held question) "does the gate lift on the call, or only after proof", and state in Piece 2's row that the call-only lifting is a placeholder (mine) until he answers.

## Minor

4. plan.md:28, :152 (6b-4 re-ask of the no-fit rule). R:248 records "when no skill fits or a skill can't be found, the router tells him ... never blocks" (his words via AGENTS.md "Fail closed") and R:252 (confirmed intent v1, "Yes") says "no fit -> tell him ... never block". R:264 (later) says the ONLY no-block case is "skill cannot be found"; R:284 (v2, "Yes") says "fail closed except skill-not-found"; I:43/:73 keep "no skill fits". The plan states the conflict correctly (plan:28) and I do not find it misquoted. But it does not cite R:248/R:252, so he is not shown that two earlier answers say no-fit never blocks. Fix: add R:248 and R:252 to plan:28 and to 6b-4 so the question carries all the record's lines.

5. plan.md:12 and 6a: the plan has Q6's "exempt by matcher" (R:265) but adds an in-script allow list as a second guard (plan:162, task 0.3 line 113) and the pre-mortem presents it as design. Not marked (mine). Fix: mark "(mine)" at plan:162 and :113, or drop to a spike item.

6. plan.md:40, :64, :100, :163 (preload credit). Q8: "Each helper owes its own calls" (I:46, R:268 "in a helper"). Crediting a helper's preloaded skills is a design choice that could change that answer; it is stated as plain fact/design (fact 5 "the gate must credit preloads", Piece 2 "credit for preloads") and only partly placed in 6b-7. Fix: mark "(mine)" on the credit rule in fact 5 / Piece 2 and make 6b-7 ask "do preloads count" first.

7. Unmarked author choices (each is a placeholder to correct; none has an M-number): "4 hours ... a report at two-thirds" (plan:84; M4 covers only the timebox hours); "within 6 turns" and "rerun once" (plan:92); "explicit 2-second timeout" (plan:93); "3 tries" (plan:118; M10 covers only 50 and U8's 3 runs); "his click" and "backup first" (plan:71, :72); the Piece/Checkpoint structure and the order "riskiest first" (plan:106; the record only supports "loads I propose and he approves", R:50); helper-per-task assignments are covered by M11. Fix: add "(mine)" and an M-item (or fold into M6/M10/M12) for each.

8. plan.md:66, :97-99 (Piece 3 and U6/U8). R:290 says "each send-back names the exact claim and what's missing" (carried at plan:30 as a note). No test or pass condition in U6, U8 or Piece 3 checks that a send-back names the claim and the gap; U8's pass test only checks ok:false vs ok:true. The plan does not say how it will be checked instead (AGENTS.md "Test what Jackson asked for"). Fix: add to U8 a pass condition that the returned reason names the claim and the missing source, or state the check in Piece 3.

9. plan.md:55 vs Q13 (R:280 "get the mvp working now first and then add more"; MEMORY.md "MVP first, always"): Piece 0 tests items for Pieces 2-3 (U5, U6, U8, U9: Workflow helpers, reply-end limit, Sonnet hook) before Piece 1 exists. The practice test is supported by R:255, R:258 and R:291, so I do not call it a violation, but the plan does not say why all nine items run before the MVP's first piece, and that choice is not marked (mine). Fix: mark the nine-item scope (mine) and put a one-line reason next to the roadmap row, or split U5, U6, U8 off to run after Piece 1.

## Checked and found carried
- Q1, Q2, Q5, Q6, Q7, Q8, Q9, Q10 (name only), Q11, Q12, Q13, Q14, Q15 are present in plan:24 with exact answers. Q7 "no limit" is carried as U1c (12 is marked mine, M6).
- "Never let it through": plan:30, Piece 3 (plan:66), pre-mortem (plan:168) carry it; the limit raise needs his yes. Nothing lets a reply through.
- "Practice folder first": plan:31 and the roadmap (Piece 0 first, 6a app session, 6b Mac-wide) match R:293. Non-goals (plan:83) keep `~/.claude/settings.json` untouched in Piece 0.
- Required test case R:89: carried as Piece 4 and plan:27.
- Q5 exception ("skill cannot be found" does not block): carried at plan:28, :167; hook crash/time-out/bad output block (plan:165) matches R:265.
- Held questions R:292 (new task, proof of every step) are held, not guessed (6b-1, 6b-2).
- "non tech lang only" (R:289): plan body uses plain-word glosses; questions are multiple choice.
