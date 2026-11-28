# Check receipt: engineer-type-map-design.md

Date: 2026-11-03. Checker: independent agent (Sonnet), read-only except this file.
Checked: `engineer-direction/input/ideas/engineer-type-map-design.md` (128 lines)
Against: plan `/Users/andre.richardson/.claude/plans/background-from-the-session-joyful-raccoon.md` (sections "What he approved", the record after it, "Example entry v2", "Design draft"), `drafts/ledger-2026-11-02.md`, `drafts/questionnaire-answers-2026-11-02.md`.
Labels: ˢʳᶜ = opened or run this check. ⁱⁿᶠ = not verified.

## VERDICT: PASS WITH FIXES

Nothing in the doc contradicts his answers. Every quoted string of his is exact except one bracketed insertion. The approved example is identical to Example entry v2 (diff run, 0 differences ˢʳᶜ). The doc has 7 defects that need fixing before sign-off, none of them structural. The biggest are: the hand-off step is missing, the `../drafts/` path is broken, and the word "mark" is used for two different things.

## Scripted checks (run this turn ˢʳᶜ)

| Check | Result |
|---|---|
| Every double-quoted string of his appears in plan or ledger | Pass. "what type of engineer that I want to be in the AI space" (ledger S06), "I am not looking for a new job." (plan line 37), "less time spent in code review of agent slop", "a systematic flow of self improvement", the likelihood quote (ledger S26): exact. One difference: "forced to be [reliable] due to…" adds a bracketed word (finding 7). |
| Codes (S01.., A1.., P1.., C1-.., C2-.., B1..) in doc | None found (regex run) |
| Lines containing "Not investigated:" | Exactly 1 (line 94). Heading line 90 also contains "NOT investigated" (finding 10) |
| Example entry vs plan "Example entry v2" | Identical (diff) |
| Like marks cited in the example (A28, A29, P2, C1-16) | All in the "## Like" section of the answers file (lines 88, 89, 139, 169) |
| Dislike marks vs "No Dislike mark touches this work" | The 9 Dislikes (A9, A10, A15, A50, B1.23, C1-04, C1-23, C2-07, C2-08) were read; none is about evaluation work. Claim holds |
| Job postings, companies to apply to, job growth or outlook in doc | None. The doc only names Levels.fyi and the Bureau of Labor Statistics as pay sources. Pay is present, which is allowed |

## Section table

| Doc section | Verdict | Plan line (trace) |
|---|---|---|
| Frontmatter (title, type, tags, status, author) | Partly not approved: `author: mixed` and the tags are not in the plan (finding 11) | none |
| Research Question | Traced. Question: plan 114 and 33-34. "Types" covers part-job and hardware roles: plan 34, 114. "Can come out no": plan 114 ("a type can come out poor fit"). "Mark" definition: plan 41, 116 | "Which types of engineer in or near AI/ML — including roles where AI is only part of the job, and hardware-side roles — fit Jackson best…" |
| Relevance | Traced. Goal quote exact (ledger S06, plan 31). "Not looking for a new job" exact (plan 37). "Research only": plan 37 ("All you're doing is research") | "I am not looking for a new job." |
| Method: type "mixed" and steps 1-5 | Steps traced to plan 43 and 18. "Mixed", locked and revisable are described correctly against the brief. The plan itself does not use these words (finding 12). "7 items" is untraced (finding 5) | "(1) build type list… (2) link each of his 152 answers… (3) fit = where his Likes and Dislikes land, his written words weighing most; (4) a short pick-one-over-the-other round only where top types tie." |
| Method: Locked / May be revised | Locked = linking rule and fit rule, revisable with logging = fit judgement from his words. Correct per the brief. No plan line says "locked" (finding 12) | plan 43 for the rule content |
| Data Sources | Traced: O*NET and NIST as examples (plan 40), "any reliable pay source" (plan 48), his record, ledger and answers (plan 117). The `../drafts/` path is wrong (finding 2). Jargon unexplained (finding 4) | "Official + technical (Recommended)"; "Any reliable pay source" |
| Output Target | Traced: map document (plan 119), one page with cards sorted by fit and a table, click for detail (plan 22, 20, 92), pick round, "he cuts it down" (plan 34) | "Page: one web page showing both views, cards sorted by fit and a side-by-side table… click for detail." |
| Expected Results | Mostly traced (plan 33, 116, 43). "Some types are expected to come out poor" is added, not approved (finding 6) | "a type can come out poor fit" |
| Ethical / Methodological Risks | Traced. All 4 rows and guards match plan 119. Hard rule matches plan 16 and 37 | "my reading sold as his (guard: exact quotes only, labels)…" |
| Feasibility | Not approved. The section is not in the plan, and both lines say "Not decided" (finding 8) | none |
| Scope Boundaries | Traced to plan 115 and 35. The out-list is complete: managers, military aircraft and defense systems, postings, companies, applying, growth or outlook, employer. Salary correctly dropped from the out-list (plan 48) | "Out = people-manager roles; military aircraft and defense systems; job postings, companies…" |
| Entry format (rules) | Traced to plan 19, 54, 94. Bottom line first, one combined list, short, plain, no codes, readings marked in words, no "unglamorous parts". Matches | "bottom line first… no 'unglamorous parts'" |
| Approved example | Identical to Example entry v2. Quotes exact except finding 7. Two wording problems in his-words bullets (finding 9). Jargon in the approved text (finding 4) | plan 96-111 |
| Next Step | Incomplete. The hand-off to writing-research-plan is missing (finding 1) | plan 11-12 (steps 5-6) |

## Findings, most severe first

1. **MEDIUM-HIGH: the hand-off is missing from Next Step.**
   - The doc ends: "His sign-off on this document. Nothing else is built before that."
   - The approved plan (steps 5-6, Context line 4, Verification) says: after his sign-off, hand off to `research-superpowers:writing-research-plan`; the full map is built only after that plan exists and he approves it.
   - Fix: replace the Next Step body with: "1. His sign-off on this document (changes go back through a new check). 2. After sign-off, hand off to the writing-research-plan step (the research-superpowers skill that writes the step-by-step research plan). 3. The full map is built only after that plan exists and he approves it. Nothing else is built before then."

2. **MEDIUM: the `../drafts/` link is broken.**
   - Data Sources line 58 says the three input files "live in `../drafts/`".
   - The doc sits at `engineer-direction/input/ideas/`. `../drafts/` resolves to `engineer-direction/input/drafts/`, which does not exist (ls run, "No such file or directory").
   - The files are at `jackson-richards/drafts/`.
   - The three files are named in plain text, not linked, so "linked, not copied" is not yet true.
   - Fix: write "`../../../drafts/`" or "`drafts/` at the jackson-richards root", and make each file name a real relative link: `../../../drafts/engineer-direction-record.md`, `../../../drafts/ledger-2026-11-02.md`, `../../../drafts/questionnaire-answers-2026-11-02.md`.

3. **MEDIUM: "mark" means two different things (plain-words failure).**
   - Line 19 defines "mark" as his Like/Unsure/Dislike button.
   - The doc then uses "mark" for the strong/partial/poor result: Method step 3 says "the marks are strong, partial or poor"; Output Target says "its fit mark"; Expected Results says "Every type carries a mark: strong, partial or poor" and "Every mark cites his exact words or his marks".
   - A reader cannot tell which "mark" is meant. The risk is that the doc breaks its own rule: "Marks are never 'what he said'".
   - Fix: keep "mark" only for his buttons. Call the result a "fit rating" everywhere. Examples: "Every type carries a fit rating: strong, partial or poor"; "Every fit rating cites his exact words or his marks"; "the fit rating is strong, partial or poor". Replace "its fit mark" with "its fit rating". The plan uses "mark" for both (lines 33, 116), so this is a doc-only repair.

4. **MEDIUM: technical terms are not explained in the same sentence.**
   - Needs a gloss: "AI/ML" (title, Research Question, Scope; ML is machine learning), "O*NET" (the US government's database of job tasks), "NIST" (the US standards agency), "middle half" in the example's pay line (the range covering the middle 50% of reports), "regressions" inside a quote (an old bug coming back), "tech lead, architect, staff engineer" (Scope line 92).
   - Fix, doc text outside the example: "AI and machine learning (ML)"; "official job definitions (for example, O*NET, the US government's database of what each job involves)"; "standards (for example, NIST, the US standards agency)".
   - Fix, example text: the example is Jackson-approved. Change its wording only with his yes. Raise "middle half" and "regressions" at sign-off and propose: "middle half (the range between the 25th and 75th percent of reports)".

5. **MEDIUM: "the 7 items that could not be read" is not traceable to any file.**
   - The count comes only from the plan (lines 18, 42, 43).
   - The ledger names 4 items marked as not understood (S45-S48, ledger lines 57-60), and "cap feather" (S41) is unclear. The answers file has no "7".
   - Four items carry "dk/idu/idk" notes in the answers file (A11, A38, P3, P14, lines 36, 39, 49, 52 ˢʳᶜ). I could not reproduce 7.
   - Fix: the next step should list the exact items, from the answers file. Until then, word it "Explain the items that could not be read (the plan counts 7) and re-mark them", and add "Doubt: only 4 are visible in the ledger. Fix: list them by name in the research plan." Or have the doc author attach the 7-item list.

6. **LOW-MEDIUM: "Some types are expected to come out poor" is an unapproved prediction.**
   - Expected Results line 71. The plan says only that a type can come out poor (plan 114). A prediction pre-judges the result and weakens "can come out negative".
   - Fix: "A type can come out poor; that is a valid result."

7. **LOW: bracket insertion in a quote of his.**
   - The example has "forced to be [reliable] due to the mechanisms put in place". His words (S03) are "forced to be due to the mechanisms put in place", and "be" refers back to "trustworthy and reliable".
   - The project rule is "Quote him exactly, never shortened" (engineer-direction/CLAUDE.md). A bracket is a standard editorial mark, but it picks "reliable" over "trustworthy and reliable".
   - Fix, if he agrees: "forced to be due to the mechanisms put in place" (exact), with "my reading: 'be' means trustworthy and reliable". Raise at sign-off.

8. **LOW: the Feasibility section is not approved and is a placeholder.**
   - It contains "Time frame: Not decided." and "Effort and cost: Not decided." The plan's approved design sections are question, scope, method, sources, output, risks, plus entry format and page (plan lines 9, 18-20). Plan step 3 asks for a self-review that catches placeholders.
   - Fix: delete the section, or keep it as "Not discussed with him; to be set in the research plan."

9. **LOW: two bullets in the example describe his words slightly beyond what he wrote.**
   - "You described wanting 'a systematic flow of self improvement'". S02 says "i like the idea of neural networking where you… build databases full of insights that can teach us how to build a systematic flow of self improvement." He said he likes the idea, not that he wants it.
   - "You asked how to get a model that is…". The ledger notes S03 is his own question in a pasted draft, and "not shown as asked to the assistant".
   - Fix (needs his OK as the example is approved): "You wrote that you like the idea of building 'a systematic flow of self improvement'"; "You wrote the question: how to get a model…".

10. **LOW: the heading makes "not investigated" appear twice.**
    - Line 90: "Scope Boundaries (what is NOT investigated)". A case-insensitive search finds 2 hits, though only 1 is a "Not investigated:" line.
    - Fix: rename the heading "Scope Boundaries".

11. **LOW: frontmatter has untraced fields.**
    - `author: mixed` is not in the plan and means nothing in context, and `tags` are not approved. The tags are harmless.
    - Fix: `author: Claude, for Jackson's sign-off` (or whatever the template field means), and keep or drop the tags.

12. **INFO: the "locked / revisable" split comes from the brief, not the plan.**
    - The plan's method text (line 43) has no "locked" or "revisable". The doc matches the brief's split exactly (linking rule and fit rule locked; fit judgement from his words revisable with logging).
    - Fix: record Jackson's approval of this split when he signs off, since the plan has no quote for it.

## Missing from the doc

- The open check at plan line 44: whether O*NET's Interest Profiler keys each item to a type in advance (my assumption, not yet sourced). Fix: add one line to Next Step or Risks: "Open check for the research plan: verify from O*NET documents whether its Interest Profiler links each item to a type before relying on it."
- Plan line 42 friction: 117 of 152 marks are Like, so marks alone separate types poorly. This is why his words weigh most, but the doc never says so. Optional fix: one clause under the fit rule: "most marks are Like (117 of 152), so marks alone separate types poorly."
- His words asked for "why would it be fun" (plan 46, 53). The approved format (plan 19) says "why it fits you". It traces to the plan, but the word "fun" is gone. Confirm at sign-off.
- Not missing: hardware, military and manager exclusions, pay allowed, sources, page layout, entry format, risks.

## Not verified

- Pay figures ($170,000-$375,000, median $250,888, 5,839 entries, BLS medians $120,230-$140,300) and the quoted source sentences were not re-fetched live. They trace to plan lines 61-111, which note an earlier agent check. ⁱⁿᶠ. Fix: re-fetch levels.fyi and the three source pages in a separate check if you want these ˢʳᶜ.
