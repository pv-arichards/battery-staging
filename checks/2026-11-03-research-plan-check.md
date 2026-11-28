# Check receipt: engineer-type-map-plan.md

Date: 2026-11-03. Checker: independent agent, writes this file only.
Labels: ˢʳᶜ = opened or run this check. ⁱⁿᶠ = not verified.
Files read in full ˢʳᶜ: the plan (319 lines); `writing-research-plan/SKILL.md`; `engineer-type-map-design.md`; `knowledge/_meta/log.md`; `engineer-direction/CLAUDE.md`; `drafts/ledger-2026-11-02.md`; `drafts/questionnaire-answers-2026-11-02.md`. Pages fetched this check ˢʳᶜ: both WGU URLs. Commands run ˢʳᶜ: ls of the project folders, a count of the Like rows, and greps of the plan.

## VERDICT: PASS WITH FIXES

Fails closed on one point: finding 1 must be fixed or labelled BEFORE he signs off on the hypothesis. The rest can be fixed in the same edit. Nothing found is structural.

## Passed (checked ˢʳᶜ)

- Hypothesis in the plan (line 19) is identical to the log draft (log line 26), character for character. The gauge quote and the WGU addition match log lines 22 and 24.
- Reliability definition quote (Task 6) is identical to answer D3 / ledger S26.
- Counts: Dislike 9 (rows listed), Unsure 26 (6+7+4+9), Like 117 (script count). 152 marks / 19 = 8 batches, 134-152 is the last. 10 written answers = D1-D9 + pride.
- The 4 not-understood items are identified correctly: A11 "dk what this is", A38 "idu how this works", P3 "idk what this means", P14 "idk what this is" (ledger S45-S48). Their paraphrases match the item wording. The 3 questions back are correct: A42, A43, C1-07; quotes exact (ledger S37-S39). Task 9 = 7 rows.
- Mark vs "said": Task 7, 12, 17 keep the distinction. No codes in entries (Task 16 and Verification check for them). No job postings, companies, growth or outlook anywhere in the plan except as banned items.
- Every task has a file path, owner, checker and receipt path. Frontmatter, `pre-registered: true` blocks and the Deviations Log follow the skill's mixed template. Status `draft` and the status note are an allowed, labelled deviation.
- WGU pages re-opened ˢʳᶜ. Bachelor's page program name "Accelerated Computer Science Bachelor's and Master's Degree" matches. All 21 course names in the plan match the page's list exactly, same order. The master's page lists exactly the 10 names in the plan, same order. Master's page heading is "AI & Machine Learning". No course name is wrong.

## Findings, by severity

### 1. HIGH. Gauge part 3 presents my reading as his definition (plan lines 46, 19)
Plan says: "In his words from the questionnaire: work that makes 'life for people and the earth better'." The source is the pride answer: "meaning those that do not make life for people and the earth better. instead they use resources to make it worse to benefit the few". It describes companies that do NOT make him proud. The ledger (S33 note, section 3) says "He did not say what makes a company one he is proud of" and the positive criterion is "not stated". "Impact in the world" = "makes life better" is therefore not his words. The log's parenthetical in the hypothesis was written by the assistant and is "Not yet locked".
Fix: in line 46 replace "In his words from the questionnaire" with "My reading, not his words: his pride answer describes what he does NOT want ('those that do not make life for people and the earth better'); the positive version is my inversion. Proposal awaiting his decision at hypothesis sign-off." Put the same label on the parenthetical in the hypothesis (line 19) and list it in the sign-off question so he can accept or reword it.

### 2. HIGH. Gauge parts 1 and 2 add content he did not say, unlabelled (lines 44-45)
He said "ai related work in software and hardware". Plan turns this into "software and/or hardware" and "AI work, or work with AI as a real part of it". Both widen or narrow his words and are written as decided. (The design does say roles "where AI is only part of the job" are in scope, but the "real part" test is new.)
Fix: label both as "proposal, awaiting his decision", and state in one sentence how a software-only type is rated on part 2 (yes, partly or no); his own words "software and hardware" also appear in ledger S23 and S28 ("combine all disciplines").

### 3. HIGH. Fit rule contradicts itself, and departs from the approved design without saying so (line 167-168 vs design lines 41-43)
- A type with all four gauge parts yes, no Dislike, but "evidence mostly marks with no written words" is both "strong" and "partial". Strong has no marks-only exception, partial has one. No tie-break exists.
- "Three gauge parts yes" is partial, but what the fourth is (partly, not no) is not said; "a mix of Like and Unsure marks" is partial even when all four gauge parts are yes.
- Design locks the fit rule as "Likes and Dislikes decide, his written words weigh most". The plan adds the gauge as an override (any gauge part "no" = poor). That is a change to an approved, to-be-locked rule. It is labelled "proposed by me", but not named as a departure from the design.
Fix: rewrite as a decision table with no overlap, e.g. strong = four yes AND no linked Dislike AND no words against; partial = every case not strong and not poor; poor = any part "no" OR linked Dislike OR words against. Add one sentence: "This adds the gauge to the design's fit rule; proposal awaiting his decision at Review point 2." Name how "marks-only evidence" lowers a rating, or delete that clause.

### 4. MEDIUM. The hypothesis test can pass or fail by construction (lines 20-25, Task 14)
- "Confirmed" is true when there are zero reliability types meeting the gauge (nothing to be below). Add: confirmed requires at least one reliability type that meets all four parts.
- The half "any type that fails a gauge part rates higher than a type that meets all four" cannot happen: poor = any part no, strong = all four yes. It cannot be falsified. "Fails" for a "partly" is also undefined.
- Task 13 pick round yields win counts; Task 14 never says how wins turn into "rates higher". Fix: write in Task 14 "a type with more pick-round wins counts as higher; equal wins = not separated". Fix the other two as above or drop the vacuous half.

### 5. MEDIUM. Design scope not covered by any task: senior hands-on paths
Design line 93 puts "tech lead, architect, staff engineer" in scope. The plan has no mention (grep for staff / architect / tech lead returns nothing ˢʳᶜ). Task 2 groups and Task 3 areas omit them; Task 2 excludes people-managers only.
Fix: add to Task 3's list of areas "senior hands-on growth paths (tech lead, architect, staff engineer)" with 2 technical sources, and add the group to Task 2's O*NET search.

### 6. MEDIUM. Task 18 cannot build the columns it promises; Task 17 has no build script
- Task 18 says the table has "the same columns as the map's summary table" (includes reliability and gauge result), but its script reads only fit-ratings, pay and course-links. Gauge ratings (`type-gauge-ratings.csv`) and `reliability-grouping.md` are not inputs.
- Task 19 says apply cuts to BOTH `engineer-type-map.md` and `.html` "by re-running the build script". Only the html has one (`build-map-page.py`). The md in Task 17 has no script and no path for one.
Fix: add both files to Task 18's inputs; add to Task 17 a script `output/code/build-map-doc.py` that builds the md from the entity files and csvs, with its own check, or change Task 19 to state how the md is cut.

### 7. MEDIUM. His ranking and the record file are never linked (Task 8 step 4, Data Sources)
Fit step (4) uses "his ranking of the eight lines where it bears on the type", but no task links the ranking to types and the linking rule (Task 7) does not cover it. The record file `engineer-direction-record.md` is listed as a source and read by no task. Ledger also says the wording of the eight lines is mine; only the order is his.
Fix: add to Task 7 a rule for ranking-to-type links (or delete step 4), say "order his, wording mine" in Task 8, and either add a Task 10 step that reads the record or delete it from Data Sources.

### 8. MEDIUM. Course count can double-count (Task 11, line 47)
Three course names appear in both lists: Computer Architecture and Systems; Applied Algorithms and Reasoning; Artificial Intelligence and Machine Learning Foundations (checked ˢʳᶜ). The "at least 3 named courses" threshold and "count courses per type" do not say distinct. Also the plan labels the first list "Bachelor's core courses", but the page calls it "Computer Science Bridge Courses", and separately lists courses "fulfilled by your associate degree" (page says unofficial estimate). Whether Jackson's program includes those is not recorded.
Fix: write "count distinct course names" in line 47 and Task 11; rename the list "Bridge courses (bachelor's side)" or ask him which list applies; note the associate-degree list is out of the count unless he says otherwise.

### 9. LOW-MEDIUM. Banned-word scripts would fail on legitimate text (Tasks 3, 17)
Task 17 bans "apply" and Task 3 searches "apply". The item wording includes "apply AI inside a company's products" (A47), and "apply" appears in the plan itself (5 hits ˢʳᶜ). Result: a script check that fails correct work, or gets ignored.
Fix: use exact phrases: "apply for", "apply to", "job posting", "careers", "job growth", "job outlook", "openings", with the "does not do" section exempt.

### 10. LOW. Smaller measurability and sourcing gaps
- Task 5: "companion log line" has no file or name. Fix: name `output/data-analysis/his-answers-extract.log`.
- Task 5/10: the CSV has no ID column ("item wording, mark, note") yet Task 10 checks "152 marks each appear" and rows by number across a file that also holds the written answers and ranking as "sections". Duplicate notes ("if i must" x6) make wording-only matching ambiguous. Fix: add a plain row-number column (not the questionnaire code) and put written answers and ranking in two separate CSVs.
- Task 10: a 19-row batch with sourced links per type is likely over 15 minutes (skill: split above 15). Fix: batches of 10, or state the 15-minute estimate.
- Tasks 2-3 sources have no bibkeys in `references.bib` (only Task 1 adds them). Skill: no citation without a key. Fix: add a bibkey step to Task 2 and 3.
- Task 10 words-links reads ledger rows S45-S48 (the 4 not-understood notes) and S37-S39 (questions). Rule says not linked as preferences. Fix: add "skip rows S22, S37-S39, S45-S48, S50, S51" to the ledger step.
- Verification: "Review points 1 to 5" omits the pick round (Task 13), which also needs his answers. Fix: label it Review point 4b or add it to the list.

## Proposals awaiting his decision (allowed, labelled in the plan unless noted)

- Gauge part 4 threshold (3 / 1-2 / 0 courses): labelled.
- Fit result rule: labelled, but see finding 3.
- Reliability test sentence in Task 6 ("Example of the form"): labelled as example; he reads it at Review point 2.
- NOT labelled (findings 1, 2): "impact" definition, "software and/or hardware", "AI as a real part".

## Not found (searched, absent)

No job postings, companies to apply to, or job growth/outlook content in the plan. No codes for his statements or items. No "he said" attached to a mark. No task without file path, owner, checker or receipt.
