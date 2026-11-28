# Tasks: KITT catch-up deck v2
Plan: `tasks/plan.md`. Rules: the approved spec `plans/deck-v2-spec.md`. Folder: the session folder `agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/`; paths in this file start there. Earlier version: `tasks/todo.md.before-revision`.
Every helper: Sonnet, medium effort (effort level mine), unless a task says otherwise; each ends with a "Not done" list, and each item on it is sent back or put to Jackson. No git, no installs, nothing published.

## Task T1: Layout and colour spec
**Description:** Write `plans/deck-v2-layout-spec.md`. For each of the 13 layout styles in the spec's outline rules, it sets out what goes where, the sizes, the spacing and the footer, with the picture each trait comes from (picture 3 or 4, by file name in `research-notes/reference-pictures/`); anything not in a picture is marked (mine). It also gives each colour role from the spec, with its measured contrast (contrast: how strongly a colour stands out from what is behind it; a hex code such as #183346 names one exact colour).
**Acceptance criteria:**
- [ ] All 13 styles described, each trait naming its picture file or marked (mine).
- [ ] The 13 hex codes are re-read from picture-1-colour-ocean-slate.png and picture-2-colour-grey-blues.webp by the main agent and match the spec's list; any mismatch stops the task and goes to Jackson.
- [ ] No style has a part that is only decoration; every part holds content or helps find it (spec Success criterion 6, Jackson's "simple design that focuses more on the content presentation").
- [ ] Every text and background pair is measured by script, with output saved in `plans/contrast.txt`: text at least 4.5:1 (Jackson's pick), outlines on light slides #686D77 at 4.36:1 (Jackson's pick).
**Verification:** contrast script output saved; the main agent has done the first reading of the pictures; a fresh Sonnet checker (medium effort) then gives a second, independent read of each trait against the pictures and leaves a receipt in `jackson-richards/checks/` (plan Open question 2); Jackson approves at Checkpoint A.
**Dependencies:** None. **Files:** `plans/deck-v2-layout-spec.md`, `plans/contrast.txt`. **Scope:** S. **Who:** main agent.

## Task T2-0: Content-map checker
**Description:** Write `reports/deck-v2/tests/check_map.py`. For one content-map file it checks: every point and link of that source section appears at least once; every quoted source phrase is word for word in the allowed sources (`reports/kitt-catch-up.html` and the five section files `reports/sections/1-squire.md` ... `5-docs.md`; the five `*-gaps.md` files are added only if Jackson says yes to plan Open question 1); every content slide has at least 3 points or a recorded reason (Jackson's pick, spec question 4); every opening line is 1-3 sentences and ends "(summary)", or says "Not stated in the sources". Make a broken map sample, `plans/content-map/broken-sample.md`, that breaks each rule once.
**Acceptance criteria:**
- [ ] The checker fails on the broken sample, once per broken rule (output saved in `reports/deck-v2/tests/check-map-first-run.txt`).
- [ ] It passes on a one-row good sample, `plans/content-map/good-sample.md` (mine), so it fails only for the reasons it names.
**Verification:** the main agent re-runs both and reads the output. **Dependencies:** None. **Files:** the checker, two samples, the output file. **Scope:** S. **Who:** main agent; one function per rule, each under 40 lines.

## Tasks T2a-T2i: Content map, one source section each
**Description:** One task per section of `reports/kitt-catch-up.html`, in its order: a "In one minute" (7 points), b "What KITT is building, explained" (15), c "Who's who" (26), d "Key terms" (18), e "Progress so far (dated)" (16), f1 and f2 "Last 30 days", points 1-24 and 25-47, g "What Squire was supposed to tell you about KITT" (14), h "Documents to read first" (11), i "Gaps and disagreements" (19). Point counts are from the page's own headings, 173 in all, and match a script count of list items plus table rows in each section ("Who's who" 16 + 10 rows; "Gaps and disagreements" 12 + 7 rows) ˢʳᶜ. Each task writes `plans/content-map/section-<letter>.md`, a table (layout mine) with: point, source link, target slide and its question title, layout style, the opening line built from source phrases, and each phrase's source quote (or "Not stated in the sources"), plus each merge and its reason. In every section, a team word or product name (for example "PlanviewOne") gets its meaning only from a source, or the slide says "Not stated in the sources" (spec outline rules).
**Acceptance criteria:**
- [ ] `check_map.py` passes on the section's file.
- [ ] The section's slide count is stated.
**Verification:** a fresh Sonnet checker (medium effort) reads every opening line against its quotes (same meaning, added meaning, or no source) and as a new hire (words needing a look-up), and leaves a receipt per section; the main agent reads every row.
**Dependencies:** T2-0. The ten tasks touch different files, so they may run side by side. **Files:** one map file each. **Scope:** S each. **Who:** a Sonnet helper (medium effort) drafts each; the main agent reviews.

## Task T2-frame: The deck's own frame slides
**Description:** Write `plans/content-map/frame.md`: the slides the spec requires that hold no source point of their own: the title slide, the roadmap (three steps), "Where to start", a Part divider and an opening question per Part, and the "What is still unknown" card that ends each Part. Each one's words come from source phrases or the section headings, under the same rules.
**Acceptance criteria:** every frame slide the spec names is listed; `check_map.py` passes on it. **Verification:** the same fresh-checker read as T2a-T2i. **Dependencies:** T2-0, and Jackson's answer to plan Open question 3 (what a "Part" is). **Files:** `plans/content-map/frame.md`. **Scope:** S. **Who:** main agent.

## Task T2-total: Slide count
**Description:** Add up T2a-T2i and T2-frame into `plans/content-map/README.md`: total slides against v1's 105, each merge's reason, and the count of "Not stated" lines per Part, with the spec's stop rule applied (more "Not stated" lines than sourced ones in any Part stops the build and Jackson is told).
**Acceptance criteria:** the total is under 105 (spec Success criterion 2); totals match the files (script); stop-rule result stated.
**Verification:** the main agent re-runs the totals script and reads it. **Dependencies:** T2a-T2i, T2-frame. **Files:** `plans/content-map/README.md`. **Scope:** XS. **Who:** main agent.

## Tasks T3a-T3h: Tests, one job each, shown failing first
**Description:** Each task adds one test function to `reports/deck-v2/tests/test_slides.py` (Playwright: a tool that opens the deck in a real browser and clicks through it on its own) and one broken slide to `reports/deck-v2/tests/broken-sample.html`, runs it on the broken sample and on `reports/deck-v2/tests/good-sample.html` (a one-slide good page, mine), and appends the output to `reports/deck-v2/tests/first-run.txt`. In the same file, so one after another:
- T3a colours only from pictures 1-2, text at least 4.5:1 ("i sent 2 for the color 1 and 2"; spec question 5);
- T3b title and Part slides dark, content slides light ("Dark title and Parts, light rest (Recommended)");
- T3c each slide carries one of the 13 layout-style labels ("two for the slide layout");
- T3d nothing spills over or overlaps the footer, and body text is at least 20px, at 3440x1440 and 2056x1329 ("Only my two sizes"; spec question 8);
- T3e arrow keys, Back and Next buttons, the Sections index and each slide's web address reach the right slide; a Part divider starts each Part; every slide shows its section ("paged organized grouped sectioned");
- T3f no browser errors and nothing loaded from the internet ("ensure it looks and functions as it should");
- T3g every content slide has a 1-3 sentence opening line marked "(summary)" or "Not stated in the sources", and a footer with its sources and the "(summary)" note ("without fabrication");
- T3h all 53 source links and every content-map point appear, and the slide count is under 105 (spec questions 4 and 7, "Nothing dropped").
**Acceptance criteria (each task):**
- [ ] The test fails on the broken sample for the reason it names.
- [ ] It passes on the good sample.
**Verification:** the main agent re-runs and reads the output; after T3h, a fresh Sonnet checker (medium effort) checks that each test checks what it names and leaves a receipt.
**Dependencies:** T3a-T3f the spec only; T3g-T3h also T2-total; each after the one before it (same file). **Files:** the test file, the two sample pages, the output file. **Scope:** XS each. **Who:** main agent; each test function under 40 lines.

## Checkpoint A
- [ ] Jackson approves T1 and the content map (T2-0 to T2-total), and sees the T2-0 and T3 failing-test output.

## After Checkpoint A (one line each until Jackson answers there)
- T4: one reference slide per layout style, with real content from T2, built by `reports/deck-v2/build.py`; screenshots of each at both sizes saved in `reports/deck-v2/screens/` and compared side by side with pictures 3-4; then Checkpoint B (Jackson approves).
- T5: first section (title, roadmap, "In one minute"); copy to `reports/deck-v2/snapshots/after-T5.html`; then Checkpoint C (Jackson sees it).
- T6a-T6h: one section each, in the order of T2b-T2i (T2f's two halves make one section), each checked and copied to `reports/deck-v2/snapshots/` before the next starts.
- T7: whole deck against the spec's success criteria 1-10, with a final fresh checker receipt; every number in the report to Jackson measured by the main agent.
