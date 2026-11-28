# Quality review: answer linking rule (Task 7)

Reviewer: independent quality reviewer (methodology). Date: 2026-11-03.
Reviewed: `engineer-direction/knowledge/synthesis/answer-linking-rule.md` (102 lines), against `fit-rule.md` (101 lines), the "Method" and Task 7, 8, 10 sections of `input/ideas/engineer-type-map-plan.md`, `engineer-type-list.md`, `output/data-analysis/his-answers-extract.csv`, `drafts/questionnaire-answers-2026-11-02.md`, and `knowledge/_meta/log.md` line 43. All opened this turn ˢʳᶜ.
Marking in this file: ˢʳᶜ = read in a file this turn. ⁱⁿᶠ = my reading or prediction. I did not run two agents on the cases below, so every "would two agents agree" statement is ⁱⁿᶠ.

## Verdict: PASS WITH FIXES

The skeleton is sound: the three design requirements are all present; marks are never "said"; the never-linked list is clear; the file does not rate anything. But the one test the fit rule depends on (direct vs partial) is not reliably decidable as written, the rule states no assumptions and no limitations, and there are two routes by which strength can drift toward a result. Fixes 1 to 6 are needed before Review point 2 lock. Fixes 7 to 10 are small. After a lock, none of this can be edited, so fix it now.

## Scorecard

| # | Check | Result |
|---|---|---|
| 1 | Assumptions stated | FAIL. None listed. |
| 2 | Limitations named | FAIL. None listed. |
| 3 | Direct/partial decidable by two agents | FAIL as written (two tests that disagree; 3 hard cases below). |
| 4 | Fits the fit rule | PARTLY. Same label ("main work") but the fit rule never defines it, and words-against ignores strength. |
| 5 | Nothing bends links toward a result | PARTLY. Strength is "written before ratings", but the writer sees the mark, and the default points one way. |
| 6 | Plain words, no codes, marks never "said" | PASS with two small notes. |
| 7 | Careful peer reviewer accepts | Not yet. A peer would ask for an agreement measure, assumptions, limitations. |

## 1. Assumptions (FAIL)

The file has no assumptions section. These are in use but unstated ⁱⁿᶠ:
- The type list's one-sentence descriptions are good enough to judge "main work". They are the assistant's own rewrite and the type list says each is "my working choice" ˢʳᶜ (type list, line 20).
- Every type's source row has a duty list. Not true: many types rest on abstracts or contents pages only ˢʳᶜ (type list, rows 19 to 30 say "abstracts only"; type 17 says "Thin basis").
- An item names one activity. Many name two (see case 3).
- A different agent from the same model family checks independently. It is correlated, not independent ⁱⁿᶠ.

Fix: add a section "What this rule assumes" with those four, each with its consequence.

## 2. Limitations (FAIL)

Unnamed, and each changes what the links can show ⁱⁿᶠ:
- Strength only changes a result for Dislike marks (fit rule row 1 and the side-part rule). For Like and Unsure it has no effect. So 9 marks carry the weight of the whole direct/partial test, and 6 of those 9 link to no type under the rule as written (rows 4, 7, 8, 9 are management items; row 6 is a timeline condition; row 5 is an industry item) ˢʳᶜ (extract). Left: rows 1, 2, 3 (fraud, harmful content, AI-chip compiler).
- The 36 industry items ("software and AI systems used in ...") have no clause. They are not conditions of work, not management, not levels.
- Two items about the same activity can carry different marks (row 1 Dislike vs row 24 Unsure for fraud; row 63 Like vs row 27 Unsure for on call). The rule does not say how they combine. The ledger already pairs them (ledger line 142) ˢʳᶜ.
- The checker re-reads written links. It does not look for links that should exist and were never written.

Fix: add a section "What this rule cannot do" with those four lines.

## 3. Is the direct/partial test decidable? (FAIL as written)

Root problem: the rule gives two tests that do not match. "Mainly about" (line 45, first half) is a majority test. "If you took this activity away, the type would be a different job" (same line) is a necessity test. A type whose sentence names three activities has three activities that each pass the necessity test and none that passes the majority test. Two agents will pick differently ⁱⁿᶠ. A third problem: the test needs "the source's own list of duties", which does not exist for abstract-only types.

### Hard case 1: row 3, "Build compiler software for an AI chip", Dislike, no note

This is the highest-stakes link in the file: it is one of only three Dislikes that can reach a type ⁱⁿᶠ, and a direct link here makes the type poor under fit rule row 1; a partial link makes it partial ˢʳᶜ (fit rule lines 56 to 58).
- Candidate type 21, model optimization engineer. Its sentence: "Shrinks and speeds up trained models ... quantization ... and compilers" ˢʳᶜ (type list).
- Majority test: compilers is one of two named techniques, so about half. Agent A says partial.
- Necessity test: remove compilers and the job still shrinks models by quantization. Agent B says partial. But remove it from the sentence and the sentence changes. Agent C says direct.
- Candidate type 6, AI hardware engineer: sentence names chips and GPU programming, not compilers. Agent A says partial, Agent C says no link ⁱⁿᶠ.
- Settled by the test? No. The result (poor or partial for type 21) flips on a coin toss.

### Hard case 2: row 125, "Defending the software and data around AI systems from attackers", Like, with a long note

Note, exact: "security is fun but as part of the job scope - not the main function. i want to create, tinker, innovate, optimize, and push the boundaries. security is maint and small incremental changes that only stay within the realm of security. fun but limiting" ˢʳᶜ.
- Type 9, AI security engineer: sentence "Defends AI systems against deliberate attacks ... and tests systems for weak spots" ˢʳᶜ. Strength: direct. Both agents agree ⁱⁿᶠ. The test works here.
- But the mark is Like and the note says security as the main function is not what he wants. The rule keeps the note on the mark row and says it "is not a separate link" (line 40 region, "His note ... stays on the same link row"). The fit rule has "words against the type" as an automatic poor (row 1) and treats notes as a separate step 3 ˢʳᶜ. So: is this note "written words against"? The rule is silent. Agent A leaves it as a Like with a note (type 9 can reach strong if some other words support it). Agent B also writes a words-link "against" (type 9 is poor). Different final ratings from the same evidence ⁱⁿᶠ.
- Settled by the test? Strength yes, direction no.

### Hard case 3: rows 146, 147, 149 (C2-02 "You stay deep in the codebase", C2-03 "You guide the approach and execution of one particular team", C2-05 "You go deep into knotty problems ...")

- Two "never linked" clauses compete: "managing or leading people" (line 58) and "job levels" (line 59). Row 147 fits both. Rows 146 and 149 fit neither: they describe how work is done, not level or people. The log says tech lead, architect, staff engineer are not types and "levels are left off" ˢʳᶜ (log line 43), and the type list calls them step-up paths of any type ˢʳᶜ. The rule does not mention step-up paths.
- Agent A applies the levels clause to all C2 items (8 Likes disappear). Agent B applies the test to rows 146 and 149: "stay deep in the codebase" is the software engineer's main work, so direct; Agent C says it is a way of working, not a duty, so no link ⁱⁿᶠ.
- Settled by the test? No. Row 147 ends "no type" by two different reasons; rows 146 and 149 split three ways.

Other hard items the test will split on ⁱⁿᶠ: row 64 and 133 ("own your work end to end"), row 63 ("be on call"), rows 75 and 130 (program management of an AI platform: not people-managing, but line 58 says "managing or leading").

### Fixes for check 3

**Fix 1 (blocking).** Replace the two lines under "Direct" and "Partial" (lines 45 and 46) with one mechanical test. Exact text:

> **Direct:** the activity in the item is named in the type's one-sentence description in `engineer-type-list.md`, in words that mean the same activity. **Partial:** it is not named in that sentence, but the type's source row lists it as a duty. **No link:** neither. Judge from the item's wording and the type's sentence only. Do not use "mainly about" or "a different job" as tests.

Why: it turns a judgement into a lookup, which two agents will do alike far more often ⁱⁿᶠ. Cost: types with long sentences get more direct links, so more Dislikes can reach poor. Fix for that cost: the type list is read by Jackson at Review point 1 already; add one line "The sentences are frozen at the lock date (file date and a hash written in the log). A later change to a sentence is a Deviation and every strength that used it is redone."

**Fix 2 (blocking).** Add a section "Items that name two activities" with this text: "If an item names two activities, write one link per activity and give each its own strength. If the two cannot be told apart in the type's sentence, the item is linked at the weaker strength and flagged 'two activities'."

**Fix 3 (blocking).** Add to "How his marks and notes are linked":

> A note that gives a reason for or against the work of a type is also written as a words-link (direction supports or against, his exact note, mark row named in the reason). The mark and the note stay on the mark row too. If a note is only about how he feels about doing it (for example "wouldnt be excited", "if i must"), it stays on the mark row only.

This is a call for Jackson (it decides whether row 125 can make type 9 poor). Options: (a) as written above: pro, his clearest "against" words count; con, the "wouldnt be excited" notes (rows 1, 2, 24, 25) sit near the line and need a rule, which the last sentence gives. (b) notes never count as words: pro, simple; con, row 125 is ignored by the fit rule's step 1 although it is his clearest reason. Recommend (a). Mark as a point he can change at Review point 2.

**Fix 4 (blocking).** Add a clause for the 36 industry items: "Items about the field the work is used in (the 36 items 'Working on software and AI systems used in ...') link to a type only if the type's own sentence or source row names that field; otherwise 'no type: field, not a kind of work'." Why: row 5 (law enforcement, Dislike) and the Unsure marks on health care, road transport, insurance, courts and so on need an owner. Options: (a) as above: pro, medical-device type 17 can pick up the health care mark; con, many "no type". (b) always "no type": pro, simple; con, throws away his marks on fields where a type names the field (types 16, 17, 25, 26, 32). Recommend (a). Point for Jackson.

**Fix 5 (blocking).** Under the conditions, people and levels bullets add: "Items that describe how the work is done (staying deep in the code, working on hard problems until solved, owning a system) are tested like any other item, even when they sit in the senior-path block. Only items about title, level, recognition, or who you lead link to no type, and the row says which of these it is." And cite the source for the level line: add "(log, 2026-11-03, 'Senior paths')" after the quote. Add: "Program management of a platform is not managing people; it is tested like any other item."

**Fix 6 (blocking). Measure agreement before the lock matters.** Add to "Checking, in the order it happens": "Before batch 1, two fresh agents, working alone, write strength and 'no link' for the same 20 items chosen to include rows 1, 2, 3 and 125 and 146 to 150. Agreement is counted and written in the log. If they differ on more than 4 of 20, this rule is reopened before any batch starts. Then, for the whole run, rows 1 to 9 (all Dislikes) and every 'against' words-link are written by two agents independently and compared; every difference goes to Jackson at Review point 4, not to a default." The threshold of 4 in 20 is my proposal ⁱⁿᶠ; Jackson can set a different one. Why: the checker as written re-reads a link already written (anchoring) and the rule has no measured agreement, which a peer reviewer will ask for.

## 4. Fit with the fit rule (PARTLY)

- Same label: fit rule says "main work" and "side part" (lines 50 and 54 of the fit rule); linking rule line 45 says direct is "main work" and line 46 says partial is a "side part". The words match. ˢʳᶜ
- But the fit rule never says "link" or "direct" or "partial". A reader of the fit rule alone cannot tell who decides main work, or how. Fix 7: in `fit-rule.md` section 2, after "Main work vs side part.", add one sentence: "A Dislike is on the type's main work when its link in `answer-type-links.csv` is 'direct', and on a side part when it is 'partial' (see `answer-linking-rule.md`)."
- Could they disagree? Yes, three ways.
  1. Under the current two tests, "main work" in the fit rule is ambiguous (case 1), so the same Dislike could be main work for one agent and side part for another.
  2. Words. Fit rule row 1 makes any words against a type poor, with no main/side split ˢʳᶜ. The linking rule gives words-links a strength too (same parts, line 39). Plan decision 5, "Main work only", covers a Dislike mark only. Result: the same dislike for a side part makes a type poor if it was written in words and only partial if it was marked. This is almost certainly not what Jackson meant ⁱⁿᶠ. **Fix 8 (call for Jackson):** either (a) apply the direct/partial split to "against" words too (add to fit rule row 1: "words against the type's main work") or (b) state in both files that words against any part of the work make the type poor, on purpose. Recommend (a), same as his decision 5; example: row 125's note is against security as the main function, but he says security as a part is fun, so (a) would not make a type with a security side part poor.
  3. Several marks for one activity (row 1 Dislike, row 24 Unsure). Fit rule row 1 says "a linked Dislike", so one Dislike beats any number of Likes ˢʳᶜ. Fix 9: add in the linking rule "Items the ledger pairs as the same activity are linked to the same types with the same strength, so the fit rule sees them together." Without it the pair can be linked to different types.

## 5. Can the linker bend links toward an expected result? (PARTLY)

Good: strength is written before ratings; links go to a different checker; all are printed for Jackson; pay and postings are excluded ˢʳᶜ.

Open routes ⁱⁿᶠ:
1. **The writer sees the mark.** The link row carries the mark, and the rule explains that a Dislike on a direct link makes a type poor (line 48). An agent that wants a reliability type to survive can mark its Dislike link "partial". Guard: **Fix 10:** strength and "no link" are decided by an agent given only the item wording and the type's sentence (no mark, no note); a script then joins the marks. Add this to checking step 1.
2. **The default points one way.** Line 50: if undecidable, "partial". Partial can only help a type (a Dislike stays at partial). The project rule is fail closed ˢʳᶜ (project CLAUDE.md). Guard: a third value "undecided", counted and shown in `links-by-type.md`, treated as partial in Task 12, with Task 12 also recording whether any type's result changes if undecided Dislikes were direct. If it flips, the type is flagged to Jackson.
3. **Omission.** The final script (line 90) accepts a "no type" row for any item. A Dislike link can be left out and nobody sees it. Guard: Fix 6 (two independent agents on rows 1 to 9); plus the final script lists every "no type" row for a Dislike mark in the receipt.
4. **Checker not independent.** Same model family, sees the writer's answer first. Guard: Fix 6 sampling, and the checker first writes its own strength for each link in the batch before reading the writer's.

## 6. Plain words, no codes, marks never "said" (PASS)

- Scanned the file for item codes (letter-number patterns), ledger codes and "said". None of the item codes appear; "said" appears only for his exact words (line 55: "Only his exact written words count as 'said'") ˢʳᶜ. Line 59 says "he said, in his exact words" about the job-levels quote; it is his exact text in the log (line 43) ˢʳᶜ, so this is correct, but it needs its source (Fix 5).
- Type slugs and file names appear in backticks. They are file keys, not codes of the kind the plan bans (the plan names "questionnaire items or ledger rows"). Fine.
- Two small words to simplify: "slug" (line 31 and elsewhere; say "type key") and "extract" (say "answers table"). Optional.
- "RFP" is spelled out in the file ("requests for proposal") ˢʳᶜ.

## 7. Would a careful peer reviewer accept it?

Not as written ⁱⁿᶠ. Reasons they would give: no assumptions, no limitations, no measured agreement, a test that mixes two criteria, a default that flatters the thing being tested, and a checker that anchors on the writer's answer. After Fixes 1 to 10 and a logged 20-item agreement count, I expect yes ⁱⁿᶠ, with the remaining weak point named openly: the type sentences are the assistant's wording, and the whole direct/partial split rests on them.

## Smaller fixes

- The "Points Jackson can change" list (lines 96 to 100) should add Fix 3, Fix 4 and Fix 8 as numbered points.
- Plan Task 7 asks for 6 items; the file adds the industry, conditions, levels and management clauses. The log supports levels (line 43) and the type list supports management ("no people-manager roles"). Cite both in the file.
- Row 11 (A14, Unsure) has the note "i wouldnt say no but would be excited only for the cap feather": the meaning is unclear ˢʳᶜ. Rule: add to the never-linked list or to "unclear": "A note whose meaning cannot be read is copied exactly, flagged, and sent to Jackson at Review point 3." Fix: add that line.

## Summary of fixes

| # | Where | Blocking |
|---|---|---|
| 1 | Replace the direct/partial test with the "named in the type's sentence" lookup; freeze sentences at lock | Yes |
| 2 | Two-activity items | Yes |
| 3 | Notes that give a reason become words-links (Jackson's call) | Yes |
| 4 | Industry items (Jackson's call) | Yes |
| 5 | Work-style items inside the senior-path block; cite the quote | Yes |
| 6 | 20-item agreement check; two independent agents on Dislikes and "against" words | Yes |
| 7 | One sentence in the fit rule tying "main work" to "direct" | No |
| 8 | Words-against strength mismatch (Jackson's call) | No, but decide before lock |
| 9 | Same-activity pairs linked alike | No |
| 10 | Strength decided blind to the mark; "undecided" value instead of default partial | No, but strongly advised |
| - | Add "What this rule assumes" and "What this rule cannot do" sections | Yes (checks 1 and 2) |
