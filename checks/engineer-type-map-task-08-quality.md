---
title: "Quality review of the fit rule (Task 8)"
type: check
created: 2026-11-03
reviewer: methodological quality reviewer (separate from the author)
target: engineer-direction/knowledge/synthesis/fit-rule.md
---

# Quality review: fit rule and gauge steps

**Verdict: FAIL as written. Every issue below has an exact fix, and none needs a redesign. The file is still a draft, so fixing now is cheap. Re-check after the fixes, before Review point 2.**

Why FAIL and not PASS WITH FIXES: I built cases that land in no result and in two results (check 3), the rule gives a result that breaks its own stated principles (checks 3 and 5), and the "confirmed" result can come out true with no comparison made (check 4). A careful peer would not accept a rule that contradicts itself and then gets locked.

Files read in full: `fit-rule.md`; the plan (Method, Hypothesis, Falsification Criteria, Result rules, gauge, Tasks 8, 12, 13, 14); the "How his written words are linked" and "Strength of a link" parts of `answer-linking-rule.md` (to see what "main work" and "against" mean there). I read the plan's Task 8 text too; the same defects are in it, so the plan wording needs the same fix. I did not read the log's quotes of his answers, only confirmed that the two entries the file cites exist (`knowledge/_meta/log.md` lines 20 and 28).

## Summary table

| Check | Result |
|---|---|
| 1. Assumptions stated | FAIL (none stated) |
| 2. Limitations named | FAIL (none named) |
| 3. Exactly one result for every case | FAIL (one gap, two overlaps, one contradiction) |
| 4. Can produce every result the test needs | PARTIAL (all three ratings possible; two flaws in how the test is read off) |
| 5. Nothing lets the rater bend a result | FAIL (five open doors) |
| 6. Plain words, no codes, marks never "said" | PASS with two small fixes |
| 7. Would a careful peer accept it | No, until the fixes are in |

## Issues, each with an exact fix

### 1. Assumptions are not stated (check 1)

The file says where each decision came from, but never lists what it assumes. These are assumed without saying so:
- One gauge "no" is enough to make a type poor (the four parts are treated as all-or-nothing, not traded off).
- His words and marks are read as stable preferences and the types' source rows describe the work fairly.
- The three ratings are an ordered scale (strong above partial above poor).
- The linking in Task 10 and the course links in Task 11 are correct inputs; this rule only reads them.

**Fix.** Add a section "Assumptions" after section 1 with exactly these four bullets (one per line above), each in plain words.

### 2. Limitations are not named (check 2)

Nothing in the file says what the rule cannot do. A peer would expect at least these:
- **Built-in lean toward reliability types.** Strong needs one supporting written statement of his. His longest written definition is about making AI reliable, and the hypothesis itself came from that same writing. So the words that make a type strong are the words that suggested the hypothesis. The second half of the hypothesis (reliability rates highest) is therefore partly built into the rule, not only tested by it.
- **Few strong results likely.** Strong needs both all four "yes" and a supporting statement. Many types may have no supporting statement, so many will sit at partial and the result will lean on the pick round.
- **Knife-edge on courses.** One more or one fewer linked course moves a type between "no", "partly" and "yes", and "no" means poor. The course links come from an agent's judgement (Task 11).
- **The impact part is my reading, not a measure.** Already said in the table, but not as a limitation.
- **One person, one reader.** The rater is an agent; the check redoes only 2 of every 5 types (Task 12).

**Fix.** Add a section "Limitations" with the five bullets above. Add one required column to the Task 14 report: for each strong type that meets the gauge, "does the supporting statement come from his writing about making AI reliable: yes or no". This makes the first limitation visible instead of hidden.

### 3. Categories: gaps, overlaps and one contradiction (check 3)

The result table itself (three rows, first match wins, row 3 catches the rest) always gives one answer once the gauge parts and the evidence are known. The problems are upstream, in the gauge parts, and in two places where the rows do not do what the text says.

**3a. A case that lands in none (gap).** The source row says nothing about whether the work serves people, or nothing about AI duties. The impact and AI-work parts then have no yes, no partly and no no. The rater has to invent a value.
**Fix.** Add to section 1, under the table: "If the type's source rows do not give enough to choose, the part is written as 'not established'. 'Not established' counts as 'partly' for the result rows (it blocks strong and does not cause poor) and the rating row says 'not established' in words. A type with any 'not established' part never counts as meeting the gauge in Task 14." This follows the project's fail-closed rule without calling a type poor just because a source was thin.

**3b. A case that lands in two (overlap).**
- Impact: a source shows the work serves health and also shows it is mainly used for something shady (for example a tool used to help patients and to track people). "Yes" and "no" both fit.
- Impact: a general tool whose source also names a helpful use. "Yes" and "partly" both fit.
- AI work: AI is the main work, which also satisfies "at least one daily duty is about AI". "Yes" and "partly" both fit.
**Fix.** Add: "Pick the first that fits, in this order: 'no' first, then 'yes', then 'partly'. For AI work: 'yes' first, then 'partly', then 'no'." Also define the AI word so it is checkable: "AI is the main work = more than half of the duties the source lists are building, testing, running or checking AI systems."

**3c. Side-part Dislike can still give strong (contradiction).** The text says a Dislike on a side part makes a type "partial at most", and the evidence-only table says so, and calls it "as in the main rule". The main rule does not say it. Main row 2 asks only for: row 1 not matching, four "yes", and one supporting statement. Case: all four "yes", one supporting statement, one Dislike on a side part. Row 1 does not match (side part). Row 2 matches. Result: strong. The text promises partial. The same defect is in the plan's Task 8.
**Fix.** Change main row 2 to: "strong: Row 1 does not match AND all four gauge parts are 'yes' AND no linked Dislike on a side part AND at least one of his exact written statements supports the type." Fix the plan's Task 8 item 3.2 the same way. Add worked example G: all four "yes", one supporting statement, one Dislike on a side part, expected partial.

**3d. Words outrank marks, but a Dislike on main work beats supporting words (contradiction).** The file says where words and marks disagree, the words win. Case: one supporting statement, no words against, one Dislike on the main work. Row 1 matches on the Dislike and the result is poor. His mark overrode his written words, the opposite of the stated principle.
**Fix (needs Jackson's yes at Review point 2, so flag it to him).** Add a row 1a before row 1: "If the only thing pointing to poor is a Dislike on main work, and at least one supporting statement exists and no words are against, the result is partial, and the rating row says 'words and marks disagree; words win'." Add worked example H for it. If Jackson prefers the mark to win, delete the sentence "Where the two disagree, the written words win" instead; either way the file must stop saying both.

**3e. "Notes" and "Unsure" are named but never used.** Fit step 3 (his notes) and the sentence "an Unsure with a note counts as stronger than a bare Like" have no effect on any row. Row 3 lists "a mix of Like and Unsure marks" as partial, but a type with four "yes", one supporting statement and a mix of Like and Unsure matches row 2 and is strong. So the list in row 3 is wrong for any type that has supporting words.
**Fix.** Either give them a job or delete them. Recommended: delete step 3 and the "stronger" sentence; replace with "Notes are kept on the mark and shown in the rating row. They never change a result by themselves (a note is part of the mark, not written words; see the linking rule)." In row 3, delete "a mix of Like and Unsure marks". If Jackson wants Unsure on main work to block strong, say so as an added clause in row 2 instead.

**3f. Words against a side part kill a type; a Dislike on a side part does not (inconsistency).** Row 1 says "any of his written words points against the type", with no main/side test. His "main work only" decision covers marks only.
**Fix.** Row 1 wording: "a linked words-row with direction 'against' and strength 'direct'". A words-row against with strength 'partial' (side part) blocks strong and gives partial, the same as a Dislike on a side part. State this in the "Main work vs side part" paragraph.

### 4. Can the rule produce what the test needs (check 4)

It can produce all three ratings, and it can produce a gauge-meeting non-reliability type that outranks reliability types (a non-reliability type with a supporting statement reaches strong while the reliability types stay partial; I built that table and the plan's rule gives falsified). Task 14 already proves it with invented tables. Good. Two flaws remain in the Method and Result rules:

**4a. "Confirmed" can be true with no comparison.** If every type that meets the gauge is a reliability type, then "no non-reliability type that meets the gauge rates higher" is true with nothing behind it, and "a reliability type rates higher than every non-reliability type that meets the gauge" is true with nothing behind it. Result: confirmed, with no test run.
**Fix.** In the plan's Result rules, add to "Confirmed": "AND at least one non-reliability type meets the gauge." Add to "Not separated": "including when no non-reliability type meets the gauge (no comparison was possible)".

**4b. Win counts are not comparable when group sizes differ.** "More pick-round wins" compares raw wins. A reliability type plays one game against each non-reliability type, and a non-reliability type plays one game against each reliability type. With 3 reliability types and 1 other type, the other type can win up to 3 and each reliability type at most 1. The count favors whichever side is smaller.
**Fix.** In the plan ("Rates higher") and in Task 13 and 14, replace "more pick-round head-to-head wins" with "a higher share of games won (wins divided by games played in the pick round); equal shares means neither is higher". Write the shares, not only the wins, in `pick-round.md`.

**4c. Minor: "falsified if no reliability type meets the gauge."** That is a no-evidence result called falsified. It is the cautious choice, but it is a different thing from a type beating the others.
**Fix.** Keep it, but add to the Result rules: "this case is labelled 'falsified: no reliability type meets the gauge', so it is read as a different cause."

### 5. Ways the rater could bend a result after seeing it (check 5)

**5a. "Main work" and "side part" are not defined in this file.** The linking rule defines them (direct / partial, with a test, written down before any rating). The fit rule does not point to it, so a reader of this file alone would think the rater decides at rating time.
**Fix.** In the "Main work vs side part" paragraph add: "Main work = a link with strength 'direct' in the linking rule. Side part = strength 'partial'. The strength is set in Task 10 and cannot be changed in Task 12."

**5b. "Words against" and "supports" are not defined here either.** The linking rule gives each words-row a direction (supports, against, unclear) and says unclear counts as neither.
**Fix.** In section 3, define the terms: "supports = a words-row with direction 'supports' and strength 'direct'; against = a words-row with direction 'against'; 'unclear' counts as neither". Strong needs a 'direct' supports row, so a side-part remark cannot buy strong.

**5c. The impact part depends on how the rater reads "nothing shady or questionable".** There is no list. The rater can decide after seeing which result they want.
**Fix.** Before Task 12, ask Jackson at Review point 2 for 3 to 5 plain examples of work he counts as "shady or questionable" or "worse for the many", and write them into the gauge table's "No" column. Without his examples, name one outside published framework on harms from AI work, fetched and saved before any rating, and cite it in each impact row.

**5d. The gauge is judged by the same agent that sees his words and marks.** An agent who has just read "he dislikes this type" can drift on whether the type "serves people".
**Fix.** In Task 12, split each batch in two: agent 1 fills the four gauge parts and writes `type-gauge-ratings.csv` for the batch and does not open `answer-type-links.csv` or `words-type-links.csv`. The batch checker confirms those two files appear nowhere in agent 1's reads. Agent 2 then applies the fit steps. Add one line to this file: "The gauge for a type is written before any of his words or marks for that type are read."

**5e. The "more than 20 pairs, ask Jackson which types to drop" step (Task 13) opens a door after the ratings are visible.**
**Fix.** In Task 13, replace with: "If more than 20 pairs are needed, ask all pairs in a fixed order (type slug A to Z, reliability type first). Jackson may stop at any point. Any pair not asked is listed, and a verdict that depends on unasked pairs is labelled exploratory."

**5f. The "weight of the marks" paragraph has no operating effect (see 3e) and reads like discretion.** Fixed by 3e.

### 6. Plain words, no codes, marks never "said" (check 6)

A text search of the file found no item or ledger codes and no use of "said" for a mark; the one use of "said" is the rule against it, in quotes. The two exceptions:
- **6a.** The file cites "(plan, 'About Jackson')" for the 117 / 26 / 9 split; the plan has that under "Data Sources", in the bullet beginning "About Jackson". **Fix.** Change to "(plan, Data Sources, 'About Jackson')".
- **6b.** Words a first-time reader will trip on: "evidence only", "first match wins", "pre-registered". **Fix.** Add one plain sentence under the title: "Rule in short: we check the rows from the top and stop at the first one that fits, so each type gets one result."

### 7. The fixes are all that stands between this draft and a rule a careful peer would accept (check 7)

After the fixes above a peer would still ask these two things, which are limits, not defects:
- With one subject and a three-step scale, the result is a structured judgement, not a measurement. The Limitations section covers this.
- The grouping into reliability / not reliability is binary, so a type that does both lands on one side. **Fix.** In Task 6, write a "borderline" flag per type with one sentence; in Task 14, report whether the verdict changes if each borderline type is flipped. The locked grouping does not change; the flip is reported as exploratory.

## Required worked examples to add

Add three invented types to section 6 so the new rows are exercised:
- **G** (3c): four "yes", one supporting statement, one Dislike on a side part. Expected: partial (evidence only: partial).
- **H** (3d): four "yes", one supporting statement, no words against, one Dislike on main work. Expected: partial, row says "words and marks disagree; words win" (if Jackson keeps that principle).
- **I** (3a): impact "not established", otherwise four "yes", one supporting statement, 3 Likes. Expected: partial, and not counted as meeting the gauge.

Then run the 9 types (A to I) through the table again and confirm one result each. Update Task 8's last checkbox from "6 invented types" to "9".

## What I did not do

I changed no other file. I did not rate any type. I did not re-read his questionnaire answers or the ledger, so I make no claim about how many types will have a supporting statement; the "few strong results" limit is a risk to check in Task 12, not a finding.
