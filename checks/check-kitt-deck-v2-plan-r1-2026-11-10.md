# Check: KITT deck v2 plan, round 1 (2026-11-10)
Verdict: FAIL (7 blocking, 10 listed non-blocking plus table notes)
Reviewer: fresh Sonnet, medium effort, read-only except this file. No git, no installs, nothing published.
S = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions
Opened in full this session: S/tasks/plan.md, S/tasks/todo.md, S/tasks/plan-review-checklist.md, S/plans/deck-v2-spec.md, S/plans/deck-v2-plan.md, planning-and-task-breakdown SKILL.md (read to "Output Files"), battery-harness AGENTS.md, the answers record from "refine this" to the end, both earlier receipts, pictures 1 and 2 (viewed as images).

## Script output (python3 -I; shell for counts)
```
Quotes attributed to Jackson in plan.md / todo.md vs the answers record (substring test):
 plan.md: "Approve; fix the 13 in the plan (Recommended)" IN-TAIL | "the layout pics i didnt send for their color" IN-TAIL
          "then use this" IN-TAIL | "Only my two sizes" IN-TAIL | "A copy after each section (Recommended)" IN-TAIL
          "no git right now" IN-FULL (record: "yes, no git right now. im not committing any of this slop...")
 todo.md: "i sent 2 for the color 1 and 2", "two for the slide layout", "paged organized grouped sectioned",
          "ensure it looks and functions as it should", "without fabrication", "Nothing dropped", "Only my two sizes" all IN-TAIL
 Not Jackson's words (rule/heading/section names, expected not in record): "Plan only up to the next decision Jackson must make"
   = found 1x in AGENTS.md; "Plans pass review in three rounds at most", "Small pieces, never the whole thing at once" = AGENTS headings.
 => every Jackson quote is word for word. 0 mismatches.
deck-v2-plan.md asks 1-5 quotes: all FOUND in record (incl. "Yes; reads allowed (Recommended)").
Counts:
 grep -c '<section' reports/kitt-catch-up-slides-v1.html -> 105
 unique http hrefs in reports/kitt-catch-up.html        -> 53 (158 total href="http)
 Section point counts (heading) vs script (list items + table rows with <td>):
  1 In one minute 7 | li 7 + rows 0 = 7        2 What KITT is building 15 | 15
  3 Who's who 26 | li 16 + rows 10 = 26        4 Key terms 18 | 18
  5 Progress so far (dated) 16 | 16            6 Last 30 days 47 | 47
  7 What Squire was supposed to tell you 14 | 14   8 Documents to read first 11 | 11
  9 Gaps and disagreements 19 | li 12 + rows 7 = 19   Sum 173 = plan's "173 in all". All match.
 Pattern classes in spec "Pattern classes, one per layout pattern above": 13 listed (title ... vertical-timeline). Matches "13 layout styles".
 Hexes on pictures 1 and 2 (viewed): 6 + 7 = 13, equal to the spec list.
Paths named in the plan: exist = reports/kitt-catch-up-slides-v1.html, reports/kitt-catch-up.html, reports/sections/*.md (10 files),
 plans/deck-v2-spec.md, plans/deck-v2-plan.md, plans/contrast.txt (already exists), tasks/plan.md.before-revision, tasks/todo.md.before-revision,
 tasks/plan-review-checklist.md, the 4 picture files under research-notes/reference-pictures/, handoff/HANDOVER-2026-11-10-0532.md (heading "How to work after the compact" present).
 To be written (marked so in spec or todo): plans/deck-v2-layout-spec.md, plans/content-map/*, reports/deck-v2/** (tests, snapshots, samples). reports/deck-v2/build.py is named by no task (see N-b below).
Old-plan leftovers: grep in plan.md and todo.md for 1280, 390, dark, D1, D6: 0 hits. todo.md "light" 1 hit = "outlines on light slides" (valid). plans/deck-v2-plan.md: 1280 x1, 390 x1, D1 x3, D6 x2 = STALE (see B4).
```

## Table: checklist lines (A, N, R) in tasks/plan-review-checklist.md
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| A1 simple design has criterion + named check | FAIL | todo T3 only: "body text at least 20px, at 3440x1440 and 2056x1329"; T4: "compared side by side with pictures 3-4" | Spec criterion 6 ("no element is only decoration (main agent's screenshot review)") and "simple, content first" appear in no task criterion; "simple" is not quoted anywhere in plan or todo. | BLOCKING B1: add to T4 and T7 criteria: "no element is only decoration; checked by the main agent's screenshot review, result written to a file" plus the 20px test named as part of it. |
| A2 "und it as a new team member" criterion + check | PASS (nb) | T2 Verification: "as a new hire (words needing a look-up)"; T7 "success criteria 1-10" | Check is named with a receipt per section; the T2 acceptance list itself lacks a line for it, and spec criterion 10 (title is a question, slide answers it) is checked only at T7. | Non-blocking: add acceptance line "each target slide title is a question a new member would ask". |
| A3 "Not stated" count + stop rule | PASS | T2-total: "count of "Not stated" lines per Part, with the spec's stop rule applied" | Present, and in the risk table. "Part" is never defined (see B7 / N-b). | none |
| A4 sectioned checked as required | PASS | T3: "a Part divider starts each section, and every slide shows its section" | Required, not allowed. | none |
| A5 105 baseline, target from map, Jackson approves | PASS (nb) | T2-total: "total slides against v1's 105"; Checkpoint A: "Jackson approves T1 and the content map (T2)" | The approval line does not say "slide count". No T3 test that the final count is below 105 (spec criterion 2); only T7 by reference. | Non-blocking: Checkpoint A "approves the target slide count"; add count test to T7 line. |
| A6 pictures on disk, hexes checked | PASS | T1: "13 hex codes are re-read from picture-1-colour-ocean-slate.png and picture-2-colour-grey-blues.webp" | Files exist, names match; I read the 13 hexes off both images and they match the spec. | none |
| A7 no unmarked additions to patterns | PASS | T1: "anything not in a picture is marked (mine)" | Rule stated. | none |
| A8 tests written and shown failing first | PASS (task too big, see R9) | T3: "Every test fails on the broken sample page, for the reason it names (output saved in `reports/deck-v2/tests/first-run-fails.txt`)" | Present, with good-sample control. | see B5 |
| A9 save point per section | PASS (nb) | T5: "copy to `reports/deck-v2/snapshots/after-T5.html`" | Spec says "copy the deck and builder"; plan copies the deck only. | Non-blocking: say "deck and builder". |
| A10 every task has the six fields; later tasks one line | FAIL | T2-total: "**Acceptance criteria:** totals match the nine files (script); stop-rule result stated. **Dependencies:** T2a-T2i. **Files:** ... **Scope:** XS." | No Verification field (planning skill Step 4 requires it). T4-T7 one-liners are allowed. | Non-blocking: add "Verification: fresh checker reads the README against the nine files". |
| A11 author decisions marked "(mine)"; Open Questions true | FAIL | plan.md Decisions: only two "(mine)" items; todo: "Who: a Sonnet helper (medium effort) drafts each"; nine-way T2 split; "good-sample.html"; "plans/content-map/" layout | Unmarked author choices: nine-task T2 split, T2-total as separate task, medium effort for every checker, the good-sample control, the content-map file layout, "(summary)"-opening test wording. "Open Questions: None" is not used (good). | Non-blocking: mark each "(mine)"; effort level is allowed by AGENTS but is still a pick, so mark it. |
| A-nb non-blocking items | FAIL (part) | todo T2: "word for word in `reports/kitt-catch-up.html` or `reports/sections/*.md` (script; this search includes the gap files only if Jackson says yes to plan open question 1)" | "reports/sections/*.md" already matches the five "-gaps.md" files (ls shows 10 .md files), so the criterion contradicts itself. Links "at least once" PASS; helper model+effort PASS; dependency graph PASS; plan approval via question box: plan.md says only "Status: draft for Jackson's approval", no question-box step. | BLOCKING B6 for the glob; nb: add "plan approval goes through the question box". |
| N1 position pointer "next line" | PASS | spec: "each phrase traced in the "Traced to" note below" | Fixed. | none |
| N2 "Slice 1" | PASS | spec: "Slice 1 ("first build", the sources' words)" | Fixed. | none |
| N3 roadmap note length | PASS | spec: "each with a note of 2-3 lines" | Fixed. | none |
| N4 case slide | PASS | spec: "its title comes from the source's own words, or the card says "Not stated in the sources" (mine)" | Fixed. | none |
| N5 team term meaning only from a source, plus a T2 step | PASS (nb, partial) | spec rule: "used only once a source states it"; todo T2: "Section b also looks for a source that explains "PlanviewOne"" | Rule is general (ADR, PlanviewOne, any team term); the T2 step covers one term in one section. | Non-blocking: every T2 task records, for each team term or product name it uses, the source that states its meaning, else "Not stated in the sources". |
| N6 tech versions | PASS | spec: "Python 3.14.4, Playwright 1.60.0, Chromium build 1248" | Fixed. | none |
| N7 Sections index not a slide | PASS | spec: "it is a control like Back and Next, not a slide, so it has no pattern class" | Fixed. | none |
| N8 outline floor is a question | PASS | spec Q3 "Darker outlines, rest as written (Recommended)" | Answered by Jackson. | none |
| N9 secondary text not on #B0B2B8 | PASS | spec: "#45505C and #2A5367 ... 3.88:1 and 3.91:1 on #B0B2B8, which fail" | Fixed; the colour test (T3) measures pairs. | none |
| N10 marks on numbers | PASS (nb) | grep spec: 5 "ˢʳᶜ", 0 "ⁱⁿᶠ" | Numbers carry sources, but "ⁱⁿᶠ" is never used. | Non-blocking: none needed in plan; note only. |
| N11 gap files in or out | PASS | spec Assumption 2: "including them is mine, put to Jackson at plan approval"; plan open question 1 | Raised as a question. | (glob defect is B6) |
| N12 plain phrases for "hash", "console errors", "remote resources" | PASS | spec: "its "hash", the part after # in the address"; "no remote resources" | Fixed in the spec. | none |
| N13 Checkpoint A/T1/T2 defined | PASS | spec: "T1, T2 and the later task numbers are the steps in `tasks/todo.md`, and "Checkpoint A" is the first point where Jackson reviews" | Fixed. | none |
| R1 helpers named with model + effort | PASS | todo: "Every helper: Sonnet, medium effort"; plan risks "fresh Sonnet checker (medium effort)" | OK. | none |
| R2 no git writes, installs, publishing | PASS | todo: "No git, no installs, nothing published." | OK. | none |
| R3 no line-number pointers | FAIL (nb) | plan.md: "This is open question 1 below." / "This is open question 2 below." | Positional pointer ("below"); the spec's own N1 was the same fault. No numbered line pointers found (script grep). | Non-blocking: write "Open Questions item 1". |
| R4 plain words | FAIL (nb) | plan.md: "Tests use Python Playwright"; todo: "13 hex codes", "contrast", "`check_sources.py`", "Part divider", "layout-style labels" | Technical words not explained in the same sentence (the spec explains Playwright; the plan does not). | Non-blocking: one everyday phrase each ("a tool that opens the deck in a real browser", "colour codes", "how easy text is to read against its background"). |
| R5 every number has its source | FAIL (nb) | plan.md Decisions: "(mine; v1's layout went wrong when a helper read the pictures)"; todo T3: "all 53 source links" | The v1 claim has no source (grep of skipped-ledger.md and the handoff: no hit); "53" and "13" in todo carry no mark. 105 and 173 carry "ˢʳᶜ". | Non-blocking: cite the source of the v1 claim or delete it; add "ˢʳᶜ" to 53 and 13. |
| R6 commands run, output kept | PASS (nb) | plan.md: "105 slides counted by script ˢʳᶜ" | Plan names no command still to be run; the scripted counts match mine, but their output file is not named. | Non-blocking: name where the count output is kept. |
| R7 answers match record word for word | PASS | see script output | 0 mismatches. | none |
| R8 each test names what of Jackson's it checks | PASS (nb) | todo T3 eight bullets, each with a quote or "spec question N" | All eight named. Gaps: no test for Q2 (dark title/Part, light rest), for the final count below 105, or "context line 1-3 sentences"; the spec's "screenshots of every slide at each test size" is in no task. | Non-blocking: add these to T3 or T7. |
| R9 one small piece per task | FAIL | todo T3: "Write the tests ... and a broken sample page ... Run every test ... Each test names ... Files: test_slides.py, check_sources.py, the two sample pages, the output file. Scope: M" | Eight test jobs, five files, in one task. AGENTS "Small pieces": "one piece is one problem or one small change in one file, with a test that fails first". T2f is one helper for 47 points with a quote per phrase. | BLOCKING B5. |

## Blocking
- B1 (A1): no criterion or named check for "simple design that focuses more on the content presentation". Fix: as in A1.
- B2 wrong dependency, circular. todo T2: "**Dependencies:** None ... **Files:** one map file each, plus `reports/deck-v2/tests/check_sources.py` (T3)" and its criteria rely on "(script)", while T3 says "the link and content-map tests also need T2" and plan.md says "T3 ... those two are written last". T2's checking script is written by T3, which needs T2's output; no task builds the T2 scripts first. Fix: add a small task T2-script (before T2a-i) that writes the T2 map checker (point/link coverage, quote-in-source) and shows it failing on a bad map; split `check_sources.py` into that script (map vs source page) and a later deck-vs-map test in T3.
- B3 contradiction with open question 2. plan.md: "The main agent reads the pictures and does every side-by-side visual check itself, with no helper (mine ...)" vs todo T1 Verification: "a fresh Sonnet checker (medium effort) compares each trait with the pictures and leaves a receipt". A helper reads the pictures in T1. Fix: remove the checker from T1 (main agent compares, writes the result to a file) or change open question 2 to carve out T1; Jackson answers question 2, so the plan must not contradict it.
- B4 stale file the plan points helpers to. plan.md: "Jackson's asks, word for word: `plans/deck-v2-plan.md`". That file's title is "Plan: KITT deck v2 (the one file every helper works from)" and still holds "D6 Works: ... no overflow or footer overlap at 1280x800 and 390x844", "D1 Slides merged: no slide holds a single short point", old D4 patterns, "Drift check ... D1-D7". These contradict the approved spec (sizes "Only my two sizes", 3-point rule, 13 patterns). Fix: cut that file down to the five asks and a pointer to the spec, or mark D1-D7 "superseded by the spec" (a rewrite of that file is itself a step to add).
- B5 (R9): T3 too large (eight jobs, five files); T2f 47 points in one helper task. Fix: split T3 by job (colour; layout label; fit at two sizes; navigation and section checks; no errors/no remote; opening-line and footer; links and map points; points per slide), one test function each with its own failing-first output; split T2f by source sub-block (the page's own sub-headings) or state why not.
- B6 (A-nb): "reports/sections/*.md" includes the gap files, contradicting "includes the gap files only if Jackson says yes". Fix: name the files: "the five section files `reports/sections/[1-5]-*.md` without '-gaps'; the gap files are added only after Jackson says yes to Open Questions item 1"; T2 dependency on that answer, written into the task.
- B7 content map leaves out slides the spec requires. Spec Layout: title, roadmap, "Where to start" recap, a Part divider and an opening question for each Part, "Each Part ends with a "What is still unknown" card". todo T2 maps only the 173 source points. T2-total's "total slides" therefore omits these slides, yet Jackson approves the target count at Checkpoint A, and the stop rule counts "Not stated" lines "per Part". Fix: add to T2 (or a new task T2j) the structural slides with their text and sources; define "Part" (nine source sections, or the roadmap's "three parts") by asking Jackson, since the spec uses both ("every section starts with a Part divider" and "the sections grouped into three parts").

## Non-blocking (beyond the table)
- NB1 plan.md "Order of work" diagram: the line "─> T5 first section ..." hangs off the T3 row and reads as T3 -> T5. Fix: redraw as a list of "X needs Y" lines.
- NB2 plan.md Task List shows "T2 Content map" but todo holds T2a-T2i and T2-total. Fix: list them in plan.md.
- NB3 `reports/deck-v2/build.py` (spec "Commands") is created by no task; screenshots to `reports/deck-v2/screens/` are in no task. Fix: say in the T4 line that it writes build.py, and that T5/T6 save screenshots.
- NB4 T2 has no failing-first test of its own scripts (see B2).
- NB5 plan.md Open Questions 1-2 must be answered before T2 (source set) and T1 (who checks); dependencies say "None". Fix: write them as dependencies.
- NB6 todo T3 colour test "text at least 4.5:1" is stricter than the spec's "large text at least 3:1" (Q5 note). Fix: say "all text 4.5:1 (stricter than the standard's large-text 3:1)" so nobody "fixes" it.
- NB7 T1 re-saves `plans/contrast.txt`, which already exists. Fix: "extend" or "re-run and overwrite".
- NB8 "(handoff "How to work after the compact")" names no file. Fix: add handoff/HANDOVER-2026-11-10-0532.md.
- NB9 T4 says "compared side by side" but names no output file for what matches and what does not (spec criterion 5). Fix: name it.
- NB10 Spec Q7 note "near-repeats may share one card with both quotes shown" is in no task; add it to T2's merge rule.
(Table non-blocking items A2, A5, A9, A10, A11, A-nb, N5, N10, R3, R4, R5, R6, R8 are counted below.)

## What I tried to break
- Every double-quoted string in plan.md, todo.md and deck-v2-plan.md against the answers record by script (0 mismatches; non-record strings checked against AGENTS.md).
- Recounted 105, 53, all nine section point counts (headings against list items + table rows), 173, and the 13 pattern classes.
- Read the 13 hexes off pictures 1 and 2 directly; matched the spec.
- Hunted old-plan leftovers (1280, 390, dark, D1-D7): clean in plan.md and todo.md, present in deck-v2-plan.md.
- Traced dependencies end to end: found the T2 <-> T3 loop on `check_sources.py`.
- Compared each of Jackson's 10 spec answers with the plan: Q1 pictures (T1, T4: ok); Q2 dark/light (no check, R8); Q3 outlines #686D77 (T1 ok); Q4 3 points/target/stop rule (T2, T2-total ok, B7); Q5 4.5:1 (T3, T1 ok); Q6 two sizes (T3 ok); Q7 nothing dropped (T2 ok, NB10); Q8 20px (T3 ok); Q9 rules (T2 lines, T3 footer test ok; 1-3 sentence test missing); Q10 copy after each section (T5, T6 ok, NB: builder).
- Looked for contradictions between plan.md decisions and todo tasks: found B3.
- Looked for unsourced claims: found "v1's layout went wrong when a helper read the pictures".
- Checked the planning skill's Step 4 fields on every task block: only T2-total lacks Verification.

## Not done
- Did not run any Playwright or build step (none exists yet).
- Did not open pictures 3 and 4 (the plan's layout claims are checked in T1, not here).
- Did not read the skill's Output Files tail beyond "Never overwrite an incomplete plan".
- Did not re-check the spec contrast numbers (a prior receipt did).
- Did not open the five section files (counts come from the catch-up page).
- Did not check the open-question order for "one at a time" use beyond reading plan.md.

FAIL. Counts: checklist lines judged 34 (A1-A11, A-nb, N1-N13, R1-R9): 26 pass (incl. pass-with-note), 8 fail (A1, A10, A11, A-nb, R3, R4, R5, R9); blocking 7 (B1-B7); non-blocking 10 listed (NB1-NB10) plus the notes inside the table.
