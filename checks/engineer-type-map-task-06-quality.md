---
title: "Quality review of the reliability grouping (Task 6)"
type: check
created: 2026-11-03
reviewer: methodological quality reviewer (separate from the author)
target: engineer-direction/knowledge/synthesis/reliability-grouping.md
---

# Quality review: reliability grouping

**Verdict: PASS WITH FIXES.** The grouping is sound enough to put in front of Jackson at Review point 2. I would give the same verdict as the file on all 32 types under the test sentence as written. But the sentence is narrower than his own words in two places, three verdicts are less safe than the file says, the group is small enough to tilt the hypothesis test, and the file is missing its lock line and its assumptions. None of this needs a redesign. Nothing here changes the rule; where I name a choice, it is Jackson's.

Files read in full: the grouping file; the plan's Hypothesis, Falsification Criteria, Result rules, Task 6, Task 13 and Task 14; `engineer-type-list.md`; `technical-role-families.md` (all 73 rows); the O*NET rows the grouping cites (1 to 7 and 30); `drafts/engineer-direction-record.md` lines 5 to 14, 66 to 72 and 160 to 175. I did not read any rating, mark link, fit result or pay file, and I did not look at how any type might rate.

## Summary

| Check | Result |
|---|---|
| 1. Test sentence follows from his definition and can be decided | PARTLY. Quote is exact; the sentence leaves out half of what he said, and "main daily work" cannot be read from most source rows. |
| 2. The 32 verdicts re-read against their source rows | 32 of 32 same verdict as the file. Confidence differs on 5 (below). Two borderline types are not named. |
| 3. Size of the group and what it does to the test | 3 of 32. The test is not trivially true or false, but it is tilted and fragile. |
| 4. Assumptions and limitations named | FAIL. Weak spots are listed; assumptions are not. |
| 5. Plain words, no codes, no marks, ratings or pay | PASS, with one wording point on the lock line and one on the file check. |

## Check 1: the test sentence

Tested sentence: "A type is 'reliability' if its main daily work is measuring, testing, constraining or checking an AI system's answers or actions against what was asked for, so that wrong or off-spec output is caught or prevented."

What holds:
- The definition quoted in the file matches the plan character for character, and matches his answer to the "what makes an AI system reliable" question in the record (line 169). I compared the plan and the file by script.
- The sentence has a clear thing checked (an AI system), a clear target (what was asked for) and a clear test of "how much" (main daily work, not a step inside other work). That makes most verdicts decidable.

What does not hold, each with a fix:

1. **The sentence covers only the second half of his definition.** His definition has two parts: the AI "deals only in facts, deep research, and official docs or the best practices" (what it is grounded in), and agents "returning what my prompts specifies" more often over time (what it does). The sentence turns the second part into checking and drops the first part and the "over time" part. Two other things he said point the same way. In the record (line 11) he asks how to "translate the nondeterministic into deterministic protocols and guardrails" so a model is "forced" to be reliable "due to the mechanisms put in place". In his written answer D2 he says "retraining" means "training you to not be counterproductive". So by his own words, building guardrails and training a model to follow instructions are also "making AI reliable". The sentence names "constraining" but no verdict applies it that way: types 9, 15 and 18 were all ruled out on a checking reading. 
   **Fix.** Do not edit the sentence on your own. At Review point 2, show Jackson the sentence next to those three quotes (lines 11 and 169 of the record, and D2) and ask: "Does 'making AI reliable' include building guardrails and grounding the model in documents, or only checking its output?" Record his answer in the log. If he says it includes them, types 15 and 18 (and possibly 9) move; the file should say so before the lock, not after.

2. **"Main daily work" cannot be read from the sources for most types.** Of the 73 rows, the large majority are abstract-only or overview-only pages (the families file says so row by row). Those pages describe a field, not a job's days. The file handles this for type 17 (thin source, so "not reliability") but never says that this is the rule it uses everywhere.
   **Fix.** Add one sentence under the test sentence, for Jackson to approve: "Where the source row does not show that checking is the main work, the verdict is 'not reliability'." This is the same fail-closed stance the project already takes, and it states what the file already does.

3. **"or prevented" and "constraining" stretch the sentence.** "Prevented" is what lets security work (type 9: prompt injection, hijacked instructions) look like reliability. The file stops that with "the check must be against what was asked for". That works for type 9, but then risk and safety (type 11) passes on a source about harm, not about matching a request (see check 2). The two are treated by different yardsticks.
   **Fix.** Add to the sentence's explanation: "Harm caused by an attacker is not off-spec output; harm caused by the system's own failures (reward cheating, distribution shift) is." That is the line the file already draws between types 9 and 11; it should be written, not implied.

## Check 2: the 32 verdicts re-read

Method: for each row I opened the source rows the file cites (O*NET rows and technical families) and the type list's one-sentence description, and asked whether the main work is checking an AI system's answers against what was asked for. Same verdict means the same "reliability" or "not reliability" label.

**Same verdict, nothing to add (23 types):** 1, 2, 3, 5, 6, 7, 8, 12, 13, 14, 16, 19, 20, 21, 23, 25, 26, 27, 28, 29, 30, 32, and type 10, the one reliability verdict I agree with most firmly (both sources are about defining success and grading answers). Type 14 is worth a line: the data-validation page checks the data going in, not the AI's answers, so "not reliability" holds under the test as written.

**Same verdict, but the file is more confident than the source supports (5 types). These are the disagreements I would list:**

| # | Type | File says | What I found | Same verdict? |
|---|---|---|---|---|
| 11 | AI risk and safety engineer | reliability, no borderline flag | Both sources are thin. The standards-agency page names its four functions only as graphic text and the framework document was not opened. The second source (Amodei et al.) is abstract-only. The type is about harm and risk management, which is wider than "output matches what was asked". It is the only "reliability" verdict resting on such a source with no warning. | Same, but add the flag. If it flips, reliability falls to two types (10 and 24). |
| 24 | AI coding tools engineer | reliability (borderline) | Both sources are benchmarks that measure AI-written code against tests (SWE-bench, HumanEval). That is stronger evidence for "measuring" than the file claims. The "also builds the tools" worry comes from the type list's wording, not from either source. | Same. The file's stated doubt is about the wrong thing: the sources show measuring only, and say nothing about building. |
| 15 | AI agent and tooling engineer | not reliability, no borderline flag | The source row lists "one model checking another" and "tests in a sandbox", and the type is the closest one to what he actually complains about (agents skipping steps). Under the sentence as written, not reliability is right, because building agents is the main work. Under his own wider words (check 1, point 1) it is the type most likely to move. | Same under the sentence; flag it as borderline. |
| 18 | Retrieval engineer for language-model apps | not reliability, no borderline flag | The second source measures "the share of misses" and the whole type is about grounding answers in documents, which is the first half of his definition ("official docs"). Under the sentence, improving a search step is not checking answers. | Same under the sentence; flag it as borderline. |
| 4 | Software tester | not reliability (borderline) | The O*NET file's own verdict text calls this row the "closest official match to checking AI output". The grouping says the row never says the thing tested is AI. Both are true; the row is about ordinary software. | Same. Add a line that the O*NET file's note is the reason the file calls it borderline. |

Count: 23 firm, 5 in the table above, 4 below = 32.

**Types the file marks borderline that I leave as marked:** 9 (attacks, not off-spec output), 22 (understanding a model, not checking it), 31 (checking is a step in a chain, and the source does not present it as a named job), 17 (single regulator page). For these I agree with the file and its reasoning.

**Disagreements, in one list:**
- None flips a verdict under the sentence as written.
- Types 11, 15 and 18 need a borderline flag the file does not give.
- Type 24's doubt should be rewritten to say that the sources show only measuring.

**Missing from the type list rather than the grouping:** the file reasonably groups only the 32 types it was given. Large-scale evaluation work for agent harnesses appears only inside type 10 and type 15. I did not look for types the list is missing; that is the type list's own check.

## Check 3: size of the group and what it does to the test

The group is 3 of 32 (types 10, 11, 24). Counted honestly it is nearer 1 to 3: type 10 is firm, type 24 is a close call by the file's own words, and type 11 is thin (check 2). This does not make the test trivially true or false, but it matters in four ways. I am describing the effect, not changing the rule.

1. **The first way to fail is easy.** The rule says the hypothesis is falsified if no reliability type meets the gauge. With one to three types in the group, that happens if one or two of them fail one gauge part. The same rule with a group of eight would be much harder to fail this way. I did not check any gauge result, so I cannot say whether it will happen.
2. **Confirming is hard.** "Confirmed" needs at least one reliability type that rates higher than every non-reliability type that meets the gauge. There are 29 non-reliability types. Ratings have only three levels. Between types with the same rating, the only tie-break is pick-round wins, and the plan counts wins only from reliability-versus-non-reliability pairs. So a rival can have at most as many wins as there are reliability types in the tie group (at most 3, possibly 1). Small numbers like these tie often, and a tie means "not separated". So the likely results are "not separated" or "falsified"; "confirmed" needs a clear win over many types.
3. **One type carries the result.** If type 11 or 24 moves out at Review point 2, the group is two types, or one. Then the verdict rests on whether a single type does well.
4. **A quirk in "rates higher".** The rule compares total win counts, not who beat whom. A reliability type that lost its direct pair to a rival can still count as higher than that rival if it won more pairs overall. That is the plan's rule and I leave it, but a small group makes it visible.

What the group does well: it was fixed before any rating, so nobody can tune the group to make the result come out. That is the main protection and it should be kept.

**Fix (reporting only, no rule change).** Add a short section "What the size of the group means for the test" with the four points above in plain words. In the Task 14 report, the plan already allows exploratory statements; add one: "Result if the group were drawn strictly (types 10 and 11 only), as locked (10, 11, 24), and widely (adding 4, 9, 15, 18), labelled exploratory." The locked result stays the only official one.

## Check 4: assumptions and limitations

The "Weak spots" section is good: it names thin rows, the type 24 call and the types 4 and 9 call, and gives a fix for each. It does not list assumptions, and it does not name these limits:

**Assumptions the grouping makes without saying so:**
- The type list's one-sentence descriptions are a fair summary of the source rows (the grouping often leans on them).
- "Main daily work" can be inferred from a page that describes a field.
- The 32 types are the right units. Merged types (for example type 6, type 14 and type 7) get a single verdict, though a merged type may hold both kinds of work. Type 14 absorbs the data-labelling family, which is about finding wrong labels in test sets and is nearer to checking than the rest of that type.
- A type is either in or out. There is no "partly", so a type that is half checking, half building falls out.

**Limits to name:**
- The grouping tests a type, not a person's job. A person in a "not reliability" type may spend their week on reliability work.
- The sentence is a proposal until Jackson approves it, so every verdict depends on it.
- All verdicts are my reading, not a ruling from the sources.

**Fix.** Add a section "Assumptions and limits" after "Weak spots" with exactly the bullets above, in these words.

## Check 5: plain words, no codes, no marks, ratings or pay

- No marks, ratings, fit results or pay are used. I searched the file for "mark", "rating", "rated", "pay", "like", "dislike", "unsure". The only hits are the word "marked" (borderline labels) and a sentence saying the file records none of these. Pass.
- No questionnaire codes or ledger codes appear. The row references ("O*NET row N", "Family N") are file row numbers the file explains. They are not codes in the sense of the plan's rule. Pass.
- **The lock line is missing.** Task 6 says to write "the lock line: date, and 'no type is rated yet', and list the files that exist in `output/data-analysis/`". The file has the file list (five files; I checked it against the folder and it matches) and a "draft, locked only after his yes" status, but no line that says "no type is rated yet" and no date for the lock.
  **Fix.** Add, at the end, exactly: "Lock line: this file is locked on the date Jackson says yes at Review point 2 (date to be written then). No type is rated yet. Files in `output/data-analysis/` at that moment: the five listed above."
- **A plan check may fail on a technicality.** Task 6's checker looks for "no file named `*fit*` or `*gauge*`". `knowledge/synthesis/fit-rule.md` already exists (written at 04:59, before the grouping's last edit at 05:01). It is the rule file, not a ratings file, and the plan's own Task 8 creates it, so the intent is clearly about ratings. But the plan is literal.
  **Fix.** In the Task 6 receipt, the checker should state which reading it used ("no ratings file in `output/data-analysis/`; the Task 8 rule file `fit-rule.md` is a draft and is not read by this file"). In this file, add one line under the lock line: "`fit-rule.md` exists as a draft and was not read to build this grouping."

## Issues to fix, in order

1. Add the lock line (check 5), the `fit-rule.md` line (check 5).
2. Add borderline flags for types 11, 15 and 18, and rewrite the type 24 doubt to say the sources show only measuring (check 2).
3. Add the two sentences to the test explanation (fail closed on "main daily work"; the attacker versus system-failure line) (check 1, points 2 and 3).
4. Add the "Assumptions and limits" section (check 4).
5. Add the "What the size of the group means for the test" section and the exploratory reporting line (check 3).
6. Put the question about guardrails and grounding to Jackson at Review point 2, with the three quotes, and log his answer (check 1, point 1). This is his decision, not the author's.

## What I did not check

- Whether any type meets the gauge, or how any type rates: not read, by design.
- Whether the type list is complete: that is the type-list check.
- Pages behind the sources: I judged each verdict from the source rows and descriptions in the files, not by reopening the web pages.
