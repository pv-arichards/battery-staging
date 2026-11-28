---
title: "Rule for linking his answers to engineer types"
type: synthesis
created: 2026-11-03
updated: 2026-11-03
status: draft
author: llm
tags: [task-07, linking-rule, engineer-type-map]
hypothesis: engineer-type-map-plan
---

# Rule for linking his answers to engineer types

Status: draft for Review point 2.

This rule says how every one of his marks, notes and written words gets connected to an engineer type. It does not rate any type. It only decides what counts as a connection (a "link"), how strong the link is, and what is never linked. Tasks 10 and 12 follow it exactly. The type list it points at is `knowledge/synthesis/engineer-type-list.md` (32 types after his answers at Review point 1).

Items marked "proposal" below are not settled until he answers them at Review point 2. They are collected, with options, in the last section.

## The three requirements

1. **Every link needs a source.** A link exists only if a saved source row shows that the work in the type matches what the item or his words describe. No source row, no link.
2. **Every link is checked by a second agent.** The agent who writes a link never checks it. A link counts only after a different agent re-reads it against its source row and writes "pass". A link with no verdict, or a "fail", does not count (anything the checker cannot establish is a failure).
3. **Every link is visible to him.** All links are printed, type by type, in `output/data-analysis/links-by-type.md`, with his mark or his exact words next to each one, so he can read them and correct any he disagrees with at Review point 4. His corrections are logged in his exact words and applied; the rest stand.

## What a link is

A link is one row that connects one thing he gave us to one type. Each row has these parts:

- The row number of the mark (1 to 152, in the order of the answers file), or, for his written words, the place his words came from (ledger topic and line, or the record line).
- The item's exact wording (the full wording from the questionnaire, not the shortened one), or his exact words.
- His mark (Like, Unsure or Dislike), with his note copied exactly if he wrote one. For written words, instead: "supports", "against" or "unclear" (see below).
- The type key (the short name in the type list, for example `ai-evaluation-engineer`).
- The strength: "direct", "partial" or "undecided" (see the next section).
- A one-sentence reason in plain words, naming the work in the type that matches the item.
- A source row from the type list's source files (an O\*NET row in `onet-occupations-checked.md`, or a role family in `technical-role-families.md`), with a short exact quote from that row that shows the match.
- The second agent's verdict: pass or fail, plus the checker's name or run.

One item can link to several types, one row per type. An item that fits no type gets one row that says "no type" and gives the reason, so every one of the 152 marks appears at least once.

Marks and written words go in two separate files (`answer-type-links.csv` and `words-type-links.csv`) with the same parts, so a mark is never mixed up with something he said.

## Strength of a link: a lookup, not a judgement

The strength is found by looking in two places and nowhere else.

- **Direct:** the activity in the item is named in the type's one-sentence description in `engineer-type-list.md`, in words that mean the same activity. This is the type's "main work".
- **Partial:** the activity is not named in that sentence, but the type's source row lists it as a duty. This is a "side part".
- **No link:** neither of the two.
- **Undecided:** the writer cannot tell whether the words in the sentence mean the same activity as the item. The row is kept, flagged "undecided", counted, and shown to him in `links-by-type.md`.

Do not use "mainly about" or "would be a different job" as tests. Judge only from the item's wording and the type's sentence (and, for partial, the source row's duty list).

**The sentences are frozen at the lock date.** The file date and a fingerprint of the type list are written in the log at the lock. A later change to any sentence is a deviation, and every strength that used it is redone.

**The writer does not see the mark.** The strength (and "no link") for an item is decided by an agent given only the item's wording and the type's sentence and source row, with no mark and no note. A script then joins the marks to the strengths. This stops a strength from being chosen to suit the mark.

**One link per activity.** If an item names two activities, write one link per activity and give each its own strength. If the two cannot be told apart in the type's sentence, the item is linked once at "undecided" and flagged "two activities".

**Same-activity pairs.** Where the ledger pairs items as the same activity (for example the fraud item marked Dislike and its twin marked Unsure), the pair is linked to the same types with the same strength, so the fit rule sees them together.

Why strength matters: the fit rule treats a Dislike on a type's main work (direct) differently from a Dislike on a side part (partial). For Like and Unsure marks strength changes nothing, so a handful of Dislike marks carry the whole test. That is why they get extra checking (see below).

What happens to "undecided" in the rating is a proposal for him to settle (last section).

## How his marks and notes are linked

- Each of his 152 marks is read from `output/data-analysis/his-answers-extract.csv` and linked by its row number.
- A mark is called "marked", never "said". A Like, Unsure or Dislike is a mark. Only his exact written words count as "said".
- His note on a mark stays on the mark's link row, copied exactly, and is not rewritten.
- **Notes that give a reason (proposal).** A note that gives a reason for or against the work of a type is also written as a words-link (direction supports or against, his exact note, the mark row named in the reason). The mark and the note stay on the mark row too. A note that is only about how he feels about doing it (for example "wouldnt be excited") stays on the mark row only. Whether this happens at all is his decision (last section).
- **A note whose meaning cannot be read** (for example the note on the chip-networking item about being excited "only for the cap feather") is copied exactly, flagged "unclear note", not used as support or against, and sent to him at Review point 3.
- **Items about the field the work is used in** (the items that begin "Working on software and AI systems used in ...") link to a type only if the type's own sentence or source row names that field. Otherwise the row is "no type: field, not a kind of work". This is a proposal (last section).
- **Items that describe conditions of work** (for example how tight the deadlines are) link to a type only if a source row shows that condition is part of that type's work. Otherwise "no type" with that reason.
- **Items about how the work is done** (staying deep in the code, working on hard problems until they are solved, owning a system end to end) get the normal strength test like any other item, even where they sit in the senior-path block of the questionnaire.
- **Items that link to no type, and the row says which reason applies:** items only about title, level, recognition, or who you lead. People-manager work is out of scope (project rule: no people-manager roles; type list). The level reason rests on his words in the log (2026-11-03, review point 1, "Senior paths"): "job levels dont matter at all for this work". Program management of a platform is not managing people; it is tested like any other item. These are proposals as far as items go (last section).

## How his written words are linked

- Only his exact words are linked. They come from the "His exact words" column of the ledger (`drafts/ledger-2026-11-02.md`), from his 10 written answers (`output/data-analysis/his-written-answers.csv`), and from the record (`drafts/engineer-direction-record.md`), where they are not already in the ledger. The assistant's notes and paraphrases are never linked.
- Each words-link has a direction:
  - **supports:** he says he likes, wants or is drawn to the work the type does.
  - **against:** he says he does not want, is bored by, or would not do the work the type does.
  - **unclear:** the words concern the work but do not say clearly which way. An "unclear" row is kept and shown to him, but it counts as neither support nor against in the fit rule.
- A words-link also carries a strength (direct, partial or undecided), found by the same lookup, because it matters whether his "against" is about the type's main work or a side part. How that is used in the fit rule is a proposal (last section).
- A sentence of his phrased as a question about the work (for example how to make a model's behavior forced to be reliable) is linked as a statement about the work, direction decided by the test above, and marked "his question" in the reason. This is a proposal (last section).
- When his words and his marks about the same type disagree, both links are written, and the words row says "words and marks disagree". This is a proposal (last section).

## What is never linked

1. **The 4 items he marked as not understood.** They are the software that serves a model to users and routes requests across many servers; building security detection tools that use a language model; choosing which data to record so it can be used later; and running a trained model for many users quickly and reliably (serving, or inference). Each has a note saying he did not know or understand it. They are not linked until he re-marks them at Review point 3, and then they are linked with his new mark. The old mark is never used as a preference.
2. **The 3 questions he asked back** (about training people on AI, about how filling in requests for proposal is a job and not just a job function, and about customers versus clients). A question is not a preference. They are answered in Task 9, and the items are linked only after his re-mark.
3. **His complaints about the process and about the questionnaire format**, and his instructions or questions to the assistant about its own work. These are not about the work and link to no type. Task 10 lists every skipped ledger row and its reason.
4. **His ranking of the eight lines.** It is not linked to any type and is not a step in the fit rule. The order is his, but the eight wordings are mine, and the lines describe what he would give up, not kinds of work. It is shown only in the map's opening, as background.
5. **The assistant's own readings, guesses and notes** (the ledger's labels for my reading, my guess and my note). They are not his words.

## What a link does not do

- It does not give a rating. Ratings are made in a later task, from the fit rule, only after this rule is locked.
- It does not use pay. Pay is looked at in a later task and cannot change a link.
- It does not use job postings, companies to apply to, or job growth or outlook. None of those may be a source row.

## Checking, in the order it happens

1. **Before batch 1, an agreement test.** Two fresh agents, working alone, each write the strength (or "no link") for the same 20 items. The 20 are chosen to include the fraud, harmful-content and AI-chip-compiler items, the security item with the long note, and the group of "how the work is done" items in the senior-path block. How often they agree is counted and written in the log. If they differ on more than 4 of the 20, this rule is reopened before any batch starts. The number 4 is the reviewer's proposal; he can set a different one (last section).
2. **Writing a batch.** A fresh Sonnet agent writes the links for one batch of 10 marks (the last batch is 2) using only this rule, the answers table, and the saved source rows. Strength is decided blind to the mark, as above. All Dislike marks, and every "against" words-link, are written by two agents independently and compared. Every difference goes to him at Review point 4. It is not settled by a default.
3. **Checking a batch.** A different agent first writes its own strength for each link in the batch, then reads the writer's, then writes pass or fail for each link with a reason for each fail.
4. **Fixing.** A failed link is fixed or removed by a fresh agent and checked again by a different agent. Nothing moves on with an unchecked or failed link.
5. **At the end,** a final checker confirms by script that: all 152 row numbers appear at least once; every link row has a type key from the list, a source row, a strength and a verdict; no link points to the 4 not-understood items before his re-mark; every quote of his matches the answers file or the ledger exactly; and every "no type" row for a Dislike mark is listed in the receipt with its reason.

## What this rule assumes

- **The type list's one-sentence descriptions are good enough to decide "main work".** They are the assistant's own rewrite and the type list calls them a working choice. Consequence: the whole direct versus partial split rests on that wording. Guard: he read the list at Review point 1, and the sentences are frozen at the lock.
- **Every type's source row has a duty list.** This is not true for every type: some rest on abstracts or contents pages only, and a few are marked thin. Consequence: for those types "partial" can rarely be found, so an activity that is a side duty may come out as "no link" or "undecided" instead. Guard: such links are flagged and shown to him.
- **An item names one activity.** Some name two. Guard: the one-link-per-activity step above.
- **A second agent from the same model family checks independently.** It does not: it is correlated with the writer. Consequence: shared blind spots are not caught. Guard: the agreement test, the blind strength step, and two-agent writing for Dislike marks.

## What this rule cannot do

- Strength only changes a result for a Dislike mark (and for "against" words, if he agrees to the proposal below). For Like and Unsure marks it has no effect. A small number of marks therefore carry the whole direct versus partial test, and several of those link to no type under this rule (for example the people-management items). The marks that can reach a type are few.
- The many items about the field the work is used in have no clean home among kinds of work. They link to a type only when it names the field.
- Two items about the same activity can carry different marks (a Dislike on one and an Unsure on its twin). The rule links them alike, but the fit rule decides how they combine.
- The checker re-reads links that were written. It does not look for links that should exist and were never written. Guard: the two-agent writing of Dislike links, and the list of every "no type" row for a Dislike.

## Decisions for Jackson at Review point 2

Each has the reviewer's recommendation marked. Until he answers, the text above that depends on it is a proposal.

1. **Notes that give a reason become words-links?** Example: his long note on the item about defending the software and data around AI systems says security is fun as part of the job but not as the main function.
   - Yes: his clearest reasons count as his words. Cost: "wouldnt be excited" notes sit near the line and need the "only about how he feels" rule above.
   - No: notes never count as words. Simple, but the fit rule ignores his clearest reasons.
   - Reviewer recommends: yes.
2. **Items about the field of use link only if the type names that field?** Example: the law-enforcement item (Dislike) and the health care and road transport items.
   - Yes: the medical-device type can pick up a health care mark. Cost: many "no type".
   - No: field items always link to no type. Simple, but throws away his marks on fields where a type names the field.
   - Reviewer recommends: yes.
3. **When the strength cannot be decided (the "undecided" value), how is it rated?**
   - Treated as partial, with the rating step also recording whether any type's result changes if the undecided Dislikes were direct, and flagging that type to him if it does.
   - Treated as direct: the strict reading, makes more types poor.
   - Reviewer recommends: treated as partial with the "does it flip" report. (The earlier draft defaulted to partial without showing it; the new value makes the choice visible.)
4. **Do items about job levels link to no type?** Your answer "job levels dont matter at all for this work" was about senior paths (tech lead, architect, staff engineer). This extends it to questionnaire items about title, level or recognition.
   - Yes, as written.
   - No: test those items like any other.
   - Reviewer recommends: yes, with the row stating which reason applies.
5. **Do items about managing or leading people link to no type?** People-manager roles are already out of scope. The earlier draft also kept the mark "in the map's background"; that phrase is removed, because nothing you decided allows it.
   - Yes: link to no type, mark stays in the answers table only.
   - Yes, and also show those marks in the map's opening as background.
   - Reviewer recommends: the first.
6. **When your words and your marks about a type disagree, are both links written, with the words row labelled "words and marks disagree"?**
   - Yes, both written (the fit rule says your words win).
   - No: only the words are linked.
   - Reviewer recommends: yes, both written.
7. **The agreement test threshold.** The agreement test before batch 1 reopens this rule if the two agents differ on more than 4 of 20 items.
   - 4 of 20 (the reviewer's proposal).
   - A stricter or looser number you choose.
   - Reviewer recommends: 4 of 20.
8. **Does the main-work versus side-part split also apply to "against" words?** The fit rule now makes any words against a type poor. Your decision on marks was "main work only". Example: the security note is against security as the main function, but he says security as a part is fun.
   - Yes: words against a type's side part make it partial at most, same as marks.
   - No: words against any part make the type poor, on purpose.
   - Reviewer recommends: yes. This also needs a one-sentence change in the fit rule, which this file does not make.
9. **Is a sentence of yours phrased as a question about the work linked as a statement?** Example: how to turn nondeterministic behavior into forced, reliable behavior.
   - Yes, marked "his question".
   - No: left out like the questions you asked back.
   - Reviewer recommends: yes.
10. **Are items about conditions of work with no matching source row left as "no type"?** Example: tight timelines.
    - Yes, as written.
    - No: link them to a type on a guess. Not recommended.
    - Reviewer recommends: yes.
11. **Is the "unclear" direction for words kept?**
    - Yes: kept and shown to him, counts as neither support nor against.
    - No: such words are not linked.
    - Reviewer recommends: yes.

After his yes, this file is locked and changes go to the Deviations Log in `knowledge/_meta/log.md`, not into this file.
