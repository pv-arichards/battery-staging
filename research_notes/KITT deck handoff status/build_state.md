# KITT catch-up slides, deck v2: what is built, what the checks last said, what is missing

Paths: S = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions ; D = S/reports/deck-v2 ; checks = /Users/andre.richardson/Documents/jackson-richards/checks .
Method: local files only, read-only, nothing run except `ls`, `diff`, `grep`, and read-only Python that parsed the saved HTML and loaded the parts files (no bytecode written). build.py and the test scripts were NOT run. Every statement names its file. "(inferred)" = my reasoning, not read.

## Key question 1: What is in D, and what does each folder hold?

### Takeaway
D holds the finished deck file (78 slides, 266,677 bytes, changed 07:56:43), its builder (`build.py`, `content.py`), one data file per section in `parts/`, one test script in `tests/`, and many saved copies and pictures. The tests folder does NOT hold the files the plan names (`test_slides.py`, `check_sources.py`, `good-sample.html`, `check_map.py`).

### Cited findings (from `ls -lT D`, `find D -type f`)
- Top level of D: `build.py` (20,736 bytes, 07:56:43), `content.py` (6,827, 07:55:56), `kitt-catch-up-slides.html` (266,677, 07:56:43), `visual-check-slice1.md` (06:47:25), and folders `parts`, `screens`, `sheets`, `snapshots`, `tests`, `walkthrough`. No README in D itself. The only README is `D/parts/README.md` (07:26:44).
- `parts/`: one Python data file per section (the slide words), plus a "trace" note per section, plus briefs and a checker. Files: `section_b.py` ... `section_i.py`, `section_frame.py`, `glossary.py` (the shared word list, 64 keys), `section_b-trace.md` ... `section_i-trace.md`, `section_frame-trace.md` (each row = one sentence plus the exact source words), `BRIEF.md` (rules for section writers), `CHECKER_BRIEF.md` (rules for section checkers), `check_part.py` (self-check: links used, 3+ points, opening line, trace quotes found word for word, fit at both screen sizes), `README.md` (totals note), `__pycache__/`. There is NO `section_a.py`: section a ("In one minute") lives inside `D/content.py` (slides s1-3 and s1-4, plus title, roadmap, Part 1 divider and opening question).
- `tests/`: `test_slice.py` (the one test script, 07:56:43), `run-full.txt` (last full run, 07:56:46), `run-deck.txt` (06:47:02, run on the first small slice, 6 slides), `first-run-broken.txt` (06:46:28, the tests run on a bad page, all failing), `broken-sample.html` (the bad page). `parts/README.md` and `tests/first-run-broken.txt` are the only saved "fails first" proof.
- `snapshots/`: saved copies at moments in time: `after-slice1.html`, `after-slice1-build.py`, `after-slice1-content.py` (06:47), `build-before-styles.py` (06:56), `glossary-before-check.py` (07:25), `after-full-deck.html` (07:32:19, 240,980 bytes), `final-build.py` (07:44:25), `final-2026-11-10.html` (07:45:58, 242,191 bytes), `build-before-canvas.py` (07:51:26), `test_slice-before-canvas.py` (07:53:24), `final-sidebar-2026-11-10.html` (07:57:24, 266,677 bytes), `test_slice-before-r1.py` (06:53).
- `screens/`: 160 or so screenshots from 07:31-07:32 (`s0-1-2056x1329.png` ... `s1-27-3440x1440.png`, each slide at Jackson's two sizes, slides s0-1..s1-27 only) plus three newer pictures: `canvas-s2-3.png` (07:52:53), `check-s2-14.png` (07:41:47), `cue-check.png` (07:56:47). Older `screens/` set (not these) is in S/reports/screens.
- `sheets/`: `sheet01.png` ... `sheet13.png` (all 07:57:17-07:57:23), contact sheets, 6 slides per sheet, 78 slides in all (checked: sheet01 = slides 1-6, sheet13 = slides 73-78).
- `walkthrough/`: 7 pictures from 07:46:06 (`01-s0-1.png`, `02-s0-2.png`, `06-s1-3.png`, `13-s1-10.png`, `33-s2-3.png`, `68-s3-8.png`, `78-s3-18.png`); a sampled click-through of the 07:45 version (inferred from the time and names).
- Other notes in D: `visual-check-slice1.md` only (the main agent's picture-3/4 comparison of slice 1; see question 5).

### Inferences
- (inferred) The files `plans/content-map/`, `plans/deck-v2-layout-spec.md`, `tests/check_map.py`, `tests/test_slides.py`, `tests/good-sample.html`, `tests/check_sources.py` that `S/tasks/todo.md` and `S/plans/deck-v2-spec.md` (Commands, Project structure) name do not exist (see question 3). The deck was built by a different route: section data files in `parts/`, `check_part.py`, and `test_slice.py`.

### Gaps
- None for the listing.

## Key question 2: What do the build files do?

### Takeaway
`build.py` stitches `content.py` + `parts/section_*.py` + the frame file into one HTML page with inline CSS/JS. Slide size is fixed at 1920x1080 and scaled to the window; every content slide has a right-hand panel "Words on this slide" holding word meanings and sources.

### Cited findings
- `build.py` docstring: "Builds reports/deck-v2/kitt-catch-up-slides.html from content.py. Usage: python3 build.py". Function `assemble()` orders: title, roadmap, Part 0 start slide (from `section_frame.py`), then Part 1 divider/opening question (from `content.py`), `s1-3`, `s1-4`, then sections b..i; `FRAMES` (comment: "Frame wording for Parts 2 and 3 is mine, from the section headings (Jackson approved 3 Parts)") supplies the Part 2 and Part 3 divider and opening-question slides; each Part ends with a "What is still unknown" slide from `section_frame.py`. `PART_OF = {"a": 1, "b": 1, "c": 1, "d": 1, "e": 2, "f": 2, "g": 2, "h": 3, "i": 3}`.
- Page parts in `build.py`: `CSS` (colour variables `--ink:#0B1620; --bg:#E3EDF0; --dark:#183346; --fill1:#C5C7CC; --fill2:#B0B2B8; --fill3:#9AB7C1; --fill4:#8D8F97; --line:#686D77; --accent:#2A5367` etc.), `JS` (fit-to-window, keys, buttons, hash), `footer()`, `point_html()`, `points_block()` (one branch per layout style: key-concept, four-column-process, comparison, two-card-case, numbered-process, main-side-cards, vertical-timeline, primary-source), `body()`, `index_html()`, `render()`, `build()`.
- Word handling in `build.py`: `CANON` (one fixed meaning each for planviewone, squire, fact store, mutation store, fact reader, fact writer, enrichment, storage engine, poc), `resolve_terms()` ("Replace 'Not stated' entries with the shared word list's sourced meaning (Jackson's pick: 'Use the draft, labelled (Recommended)')"), `DRAFT_NOTE = "draft = Squire's glossary draft, not yet final"`.
- Local file links: `link()` turns `file:` links into absolute `file:///Users/andre.richardson/...` addresses (checked in the HTML: 25 such links, e.g. `file:///Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/kitt-catch-up.html`). (inferred) They only work on this Mac.
- `content.py`: `PARTS` (the three roadmap steps: "01 The team and its work", "02 Where the work stands", "03 What to read, and what is unknown") and `SLIDES` (6 slides: s0-1 title "Your team, KITT", s0-2 roadmap "How this deck is laid out", s1-1 Part 1 divider, s1-2 opening question, s1-3, s1-4).
- Frame data `parts/section_frame.py` docstring: "Frame slides: Part 0 start slide, and one 'What is still unknown' slide ending each Part (1, 2, 3)."

### Gaps
- I did not run `build.py` (instructed), so I did not confirm that a fresh build reproduces the file. `D/snapshots/final-sidebar-2026-11-10.html` is byte for byte the live deck (`cmp`), and the 07:38 final receipt says a fresh `build.render(build.SLIDES)` matched the file at that time (for the earlier version).

## Key question 3: What do the written requirements say, and which tasks were done?

### Takeaway
Requirements: `S/plans/deck-v2-spec.md` (approved, ten "Success criteria", Content rules, Layout, Colours, Tech stack). `S/plans/deck-v2-plan.md` holds Jackson's exact asks and an OLD "Done when" list D1-D7 (it says the spec wins). `S/tasks/todo.md` is a task list T1, T2-0, T2a-i, T2-frame, T2-total, T3a-h, Checkpoint A, then T4-T7 as one-liners; most of its output files were never made.

### Cited findings
- Jackson's asks (plan): "create it as a paged organized grouped sectioned structured slide presentation using playwright to ensure it looks and functions as it should. im looking for simple design that focuses more on the content presentation and the ability for me to und it as a new team member"; "some of these slides could have been combined to not waste page space."; "much of this is just quotes but nothing connects anything or explains their context. can you not do that without fabrication?".
- Tasks in `S/tasks/todo.md` whose named files are missing (searched with `ls`/`find`): T1 `plans/deck-v2-layout-spec.md` (not present; `plans/contrast.txt` is present, 05:09); T2-0 `tests/check_map.py` and `plans/content-map/broken-sample.md` (not present); T2a-i, T2-frame, T2-total `plans/content-map/` (the folder does not exist); T3 `tests/test_slides.py` and `tests/good-sample.html` and `tests/first-run.txt` (not in D/tests; a file `S/reports/tests/test_slides.py` is the v1 test). The spec's "Commands" (`python3 reports/deck-v2/tests/test_slides.py`, `check_sources.py`) do not match what exists (`tests/test_slice.py`). Checkpoint A, B and C approvals: no file found that records them (searched `S/tasks`, `S/plans`, D).
- `S/verification-receipts/` is EMPTY (`ls -lT` printed "total 0"). The real receipts are in `/Users/andre.richardson/Documents/jackson-richards/checks/` (see question 10).

### Inferences
- (inferred) The content-map route in `todo.md` was replaced by the section-by-section route in `parts/BRIEF.md`; no file records Jackson approving that change. Fix for the next agent: ask Jackson whether to accept the parts/ route as the content map, or write the missing content map.

### Gaps
- Whether Jackson saw/approved reference slides (Checkpoint B) or the Part grouping beyond the quoted "3 Parts, 9 sections inside" in `content.py` docstring: not found in the files I read.

## Key question 4: What is in the deck file itself?

### Takeaway
78 slides, 3 Parts plus an opening, 70 content slides, no placeholder or unfinished text. All 70 content titles end with a question mark. Navigation is Back / Sections / Next buttons, Left/Right arrow keys, and an address (`#s2-14`) per slide; there is no side navigation bar. The right-hand panel is a words-and-sources panel, not navigation.

### Cited findings (parsed `D/kitt-catch-up-slides.html`)
- Counts: `<section` slides 78; classes: key-concept 39, comparison 10, vertical-timeline 6, numbered-process 6, four-column-process 5, main-side-cards 4, part-divider 3, opening-question 3, title 1, roadmap 1. Content slides (class "content") 70. Slides with fewer than 3 `.point`s: s2-4 (2) and s2-5 (2), both with `data-thin-reason="Each row carries a quote and who said it; a third row would not fit above the footer."`
- Sections ("where" label on each slide) and slide ids:
  - Opening: s0-1 title "Your team, KITT"; s0-2 roadmap "How this deck is laid out"; s0-3 "Part 0 · Where to start", title "What should I read first?"
  - Part 1 "The team and its work" (s1-1 divider, s1-2 opening question "What is my team building, and where does it stand?"): "In one minute" s1-3, s1-4; "What KITT is building, explained" s1-5 to s1-9; "Who's who" s1-10 to s1-18; "Key terms" s1-19 to s1-26; "What is still unknown" s1-27.
  - Part 2 "Where the work stands" (s2-1 divider, s2-2 question): "Progress so far (dated)" s2-3 to s2-8; "Last 30 days: 2026-10-11 to 2026-11-10" s2-9 to s2-22; "What Squire was supposed to tell you about KITT" s2-23 to s2-29; "What is still unknown" s2-30.
  - Part 3 "What to read, and what is unknown" (s3-1 divider, s3-2 question): "Documents to read first" s3-3 to s3-6; "Gaps and disagreements" s3-7 to s3-17; "What is still unknown" s3-18.
- Navigation (from `JS` in `build.py` and the HTML): buttons `Back`, `Sections`, `Next`; `keydown` handler: `if(e.key==='ArrowRight')show(i+1);if(e.key==='ArrowLeft')show(i-1);` (no Home/End/PageUp/Space keys); each slide's address `location.hash` = `#<slide id>`; the Sections button opens a dialog `#index` that lists ALL 78 slides by title with their section label (`index_html()`), not only the 3 Parts. (This differs from v1's tests in `S/reports/tests/last-run.txt`, which had Home/End/PageUp/PageDown; v2 does not.)
- Footer on each slide: section name left, page number "n / 78" right; middle text on content slides: "(summary) = our plain retelling of the sources" plus, when a draft word list entry is used, "draft = Squire's glossary draft, not yet final". The source links moved from the footer into the right-hand panel "Sources" (`build.py` body(): `<aside class="words" ...>`).
- Placeholder search (case-insensitive) on the deck: "TODO" 0, "lorem" 0, "placeholder" 0, "FIXME" 0, "XXX" 0, "coming soon" 0, "to be written" 0, "unfinished" 0. "TBD" 9 hits, ALL quoted source words, not unfinished work: e.g. "Status PROPOSED, with ten open questions, all with owner "TBD". (summary)"; "It sits in the "TBD column" of the org page, with Oren Tamam as lead. (summary)"; "Owner: the Org Structure page says a Lumen area; Squire's notes say the TBD column."; word-list rows `TBD: Not stated in the sources`. "draft" 201 hits are the label "draft" for Squire's glossary draft, not unfinished work.
- Empty slides: none (every section has more than 40 characters of text). "Not stated in the sources" occurs 127 times in the deck (opening lines, point text, and word-list rows together); `parts/README.md` says "Words still 'Not stated in the sources' after the shared word list: 110 entries."
- Links: 72 unique web addresses in the deck; the source page `S/reports/kitt-catch-up.html` has 53 unique web addresses (my count with `re.findall(r'href="(http[^"]+)"')`; matches the spec's 53). Plus 25 `file:` links.
- `s2-5` (checked because the last final receipt named it): it now reads "Josh Bush wrote that the team is calling it the "fact store"" and no longer says "settled on the name". Grep of the deck for the other phrases that receipt flagged ("The name is settled", "the rebuild that Project 2030 is", "Squire is not defined", "catch-up tool", "Fact Reader, Enrichment"): 0 hits each.

### Inferences
- (inferred) The deck text appears complete in the sense that no section of the source page is missing a slide; this rests on the parts-to-deck check in question 5, not on a point-by-point comparison I made against the source page.

### Gaps
- I did not compare every source point (173 per `todo.md`) to the deck. The receipts did this per section (question 10); none exists after 07:43.

## Key question 5: Requirements compared with the built deck

### Takeaway
Done or mostly done: slide count under 105, merging, opening lines on every content slide, Part structure, colours, readable text size, navigation, no browser errors. Partly done / not proven: "every point appears", plain words, every context line holds, layout comparison to pictures, and the plain-words standard (the latest independent receipts all say FAIL and nothing was re-checked after the last edits).

### Success criteria of the spec (`S/plans/deck-v2-spec.md`, "Success criteria"), one by one
| # | Requirement (spec words, short) | Status | Evidence |
|---|---|---|---|
| 1 | "All source points and all 53 source links ... appear" | Links DONE; points PARTLY (not scripted) | `tests/run-full.txt`: "PASS test_slice_points_and_links: all 53 links". No point-by-point script exists (`check_map.py` and the content map were never made). Section receipts check points by section (question 10); the newest receipts for sections f and g say FAIL. |
| 2 | Merged: "at least 3 points" per content slide, fewer than 105 slides | DONE with 2 recorded exceptions | 78 slides (`parts/README.md`: "Slides: 78 (v1 had 105). Content slides: 70."); `run-full.txt` shows every content slide at 3+ points except s2-4 and s2-5 (2 each, with the reason in `data-thin-reason`). The e-section receipt's blocking item about a false thin reason was on s2-6 (e4) and s2-6 now has 3 points (inferred fixed). The spec's "Jackson approves the exact target count at Checkpoint A": no record found. |
| 3 | Connected: every content slide opens with a 1-3 sentence line marked "(summary)" or "Not stated in the sources"; fresh checker records holds/does not hold; "Not stated" count reported with Part stop rule | Opening lines DONE (script); "holds" checks PARTLY | `run-full.txt`: "PASS test_opening_lines_and_footers: 70 content slides have opening line and footer". Checker "holds/does not hold" is done inside each section receipt; the last receipts still list blocking items (question 10). The per-Part count of "Not stated" opening lines versus sourced ones, and the stop rule result: not found (only the word-entry count of 110 in `parts/README.md`). |
| 4 | Paged, grouped, sectioned: title, roadmap, Part divider per section, Sections index reaches every part | DONE | s0-1 title, s0-2 roadmap, dividers s1-1, s2-1, s3-1; Sections dialog lists all 78 slides (`index_html()`). `run-full.txt`: "PASS test_sections_shown: every slide shows its section; Part 1 opens with a divider" (with --full, all three Parts checked, per `test_sections_shown` code); "PASS test_navigation". The nav test clicks only the LAST slide's link in the Sections list (code: `ids[-1]`), so each Part link was not clicked (inferred small gap). |
| 5 | Layout: each slide carries one of the 13 pattern classes; main agent compares screenshots with pictures 3-4 in a file; Jackson approves reference slides | Class check DONE; picture comparison PARTLY; approval NOT FOUND | `run-full.txt`: "PASS test_layout_style_labels: 78 slides labelled". Classes used: 10 of 13. NOT used: `recap`, `primary-source`, `two-card-case` (spec: "Where to start" was meant to use the "recap" pattern, key quotes the "primary-source" pattern, the case slide the "two-card-case" pattern; the "Where to start" slide s0-3 carries class key-concept). Comparison file: only `D/visual-check-slice1.md` (slice 1: title, roadmap, Part divider, opening question, key concepts, four columns) exists; no written comparison for the later patterns. The 07:38 receipt `check-kitt-deck-v2-final-2026-11-10.md` Check 4 compared 11 screens to the pictures and found "No slide was broken, overlapped or cut off in the 11 viewed", with non-blocking notes (cramped numerals on s2-9 and s2-15, unbalanced main/side cards on s1-6 and s2-25). Those were of the 07:32 layout, before the sidebar/canvas change. |
| 6 | Simple, content first: body text at least 20px at each test size | DONE (script) | `run-full.txt`: "PASS test_fits_at_his_sizes: fits at 5 window sizes, text 20px or more on the slide canvas". Note: the 20px is measured on the fixed 1920x1080 canvas (test docstring: "20px on the 1920x1080 slide canvas"); shown size is scaled by `--s = min(innerWidth/1920,(innerHeight-64)/1080)`, so in a window smaller than 1920x1080 (the test includes 1440x800) the shown text is under 20px (inferred from the formula). At his two sizes the scale is above 1 (inferred from the formula: 3440x1440 gives about 1.27; 2056x1329 about 1.07). |
| 7 | Colours only the 13 hexes; text/background at 4.5:1 | DONE | `run-full.txt`: "PASS test_colours_only_from_pictures: all colours from pictures 1-2"; "PASS test_text_contrast: 2916 text items at 4.5:1 or more". |
| 8 | Playwright tests pass at all sizes, re-run by the main agent | DONE as of 07:56:46 | `run-full.txt`: "SUMMARY: 11 passed, 0 failed". Run time 07:56:46 is after the file change at 07:56:43. |
| 9 | Plain words: checker look-up list empty, or each word explained on that slide | NOT PROVEN | Section and glossary receipts list unexplained words; most are marked "Not stated in the sources" in the panel (127 occurrences). The last final-round receipt `check-kitt-deck-v2-final-r2-2026-11-10.md` is FAIL (item 3). No receipt after 07:43 re-reads the plain-words test on the current deck. |
| 10 | Each content slide's title is a question and the slide answers it (fresh checker) | Titles DONE; "answers it" NOT SEEN | All 70 content titles end with "?" (my parse). No receipt I read records "answered / not answered per slide". |

### Content rules and other items
- "Disagreements shown side by side": 10 slides use `comparison` (s1-10, s1-18, s2-11, s3-7 to s3-13). DONE.
- "Each Part ends with a 'What is still unknown' card": s1-27, s2-30, s3-18, each a slide, not a card. DONE.
- "Quotes ... short, after the context line": cards show a quote then "In everyday words:" lines (seen in sheets 1-13). DONE (visual).
- "Source links in the footer" (spec Code style) -> now in the right-hand panel "Sources" for content slides (the footer lists section, summary note and page number). Differs from spec text; (inferred) deliberate, see question 6; no note records Jackson's approval except the test docstring quoting him: "you could have just put them in a sidebar".
- Tech stack: one HTML file, inline CSS/JS, no libraries (`build.py` writes one file; `test_no_errors_no_internet` PASS). DONE. Nothing published; no git (no evidence of either).
- Spec "Never: ... git writes": nothing seen.

### Section data files versus the built deck (every title from each `parts/section_*.py` was tested for presence in the deck HTML)
| File | Exists | Slides | Titles found in deck |
|---|---|---|---|
| (section a) `content.py` | yes (`content.py`; there is no `section_a.py`) | 6 incl. title/roadmap/Part 1 start | yes (s0-1, s0-2, s1-1..s1-4) |
| `parts/section_b.py` | yes | 5 | all (s1-5..s1-9) |
| `parts/section_c.py` | yes | 9 | all (s1-10..s1-18) |
| `parts/section_d.py` | yes | 8 | all (s1-19..s1-26) |
| `parts/section_e.py` | yes | 6 | all (s2-3..s2-8) |
| `parts/section_f.py` | yes | 14 | all (s2-9..s2-22) |
| `parts/section_g.py` | yes | 7 | all (s2-23..s2-29) |
| `parts/section_h.py` | yes | 4 | all (s3-3..s3-6) |
| `parts/section_i.py` | yes | 11 | all (s3-7..s3-17) |
| `parts/section_frame.py` | yes | 4 | all (s0-3, s1-27, s2-30, s3-18) |
| `parts/glossary.py` | yes | (word list, 64 keys) | used by `resolve_terms()` for the panel words |
Plus 4 slides generated by `build.py` `FRAMES` (Part 2 and 3 divider and opening question). Total 6+64+4+4 = 78 (my sum, matches the deck).

### Inferences
- (inferred) Biggest open requirement gaps for a finisher: (a) plain words/connected-line checks have no passing receipt for the current text; (b) "every point appears" has no script; (c) patterns `recap`, `primary-source`, `two-card-case` unused, and no written layout comparison beyond slice 1; (d) no record of Jackson approving the sidebar, the parts route, or the reference slides; (e) the spec's ask that source links sit in the footer.

### Gaps
- Whether Jackson has seen/approved anything after the Part grouping: not found. Fix: ask Jackson.

## Key question 6: Does the live deck match the newest snapshot, and what did "canvas" change?

### Takeaway
The live deck is byte for byte the newest snapshot (`final-sidebar-2026-11-10.html`), and differs from the earlier `final-2026-11-10.html`. The last change ("canvas") made every slide a fixed 1920x1080 page scaled to the window and moved the word meanings and sources into a right-hand panel.

### Cited findings
- `diff -q D/kitt-catch-up-slides.html D/snapshots/final-2026-11-10.html`: "differ" (a diff of about 496,000 bytes of output; the older file has 242,191 bytes, no panel).
- `diff -q ... final-sidebar-2026-11-10.html`: no output; `cmp`: identical. Both are 266,677 bytes.
- `D/build.py` versus `D/snapshots/final-build.py` (07:44): differ by the whole canvas+sidebar change AND a line in `assemble()`: `s["where"] = re.sub(r"· \d+\. ", "· ", s["where"])  # same section label style everywhere` (the `final-build.py` lacks it; `build-before-canvas.py` has it). So that line was added between 07:44 and 07:51.
- `D/build.py` versus `D/snapshots/build-before-canvas.py` (07:51:26), what the "canvas" change did:
  - `.slide` was `position:relative; width:min(100vw, ...16/9)` sized by percent; now `.frame` and `.slide{position:absolute; width:1920px; height:1080px; transform:scale(var(--s))}` with new JS `function fit(){stage.style.setProperty('--s',Math.min(innerWidth/1920,(innerHeight-64)/1080));}`.
  - New right-hand panel: `.slide.content.on{display:grid;grid-template-columns:minmax(0,1fr) 440px;column-gap:40px}`, `.words{...}` with a scrolling area and a cue "Scroll for more words and sources ↓" (`.cue`, JS `cue()`).
  - `terms_html()` (words printed as a paragraph at the bottom of the slide) replaced for content slides by `side_terms()` inside `<aside class="words">`, plus a "Sources" list there; the content-slide footer lost its source links.
  - New canon term `poc`; footer text for content slides changed; heading `.roadmap h2,.content h2{font-size:40px...}`; footer fixed in px.
- `tests/test_slice.py` versus `snapshots/test_slice-before-canvas.py` (07:53): adds `WINDOWS = SIZES + [(3440,1300),(2056,1180),(1440,800)]`, a skip of the scrolling panel in the fit check, source links now counted from `.words .srcs a[href]`, and a new test `test_sidebar_readable` (docstring quotes Jackson: "you could have just put them in a sidebar").
- Reason for the change (inferred): `screens/check-s2-14.png` (07:41, before the panel) shows the old bottom "Words on this slide" paragraph running into the footer ("disagree on where it sits)" lands on "Part 2 · Last 30 days: 2026-10-11 to 2026-11-10"), i.e. the overlap Jackson later called "jumbled and overriding each other" (that phrase is in the `test_slice.py` comment).
- After the 07:51 snapshot, these files changed: `parts/section_f.py` 07:53:42, `parts/section_e.py` and `parts/section_i.py` 07:55:56, `content.py` 07:55:56, `build.py` and `parts/check_part.py` and `tests/test_slice.py` 07:56:43. No receipt in `checks/` is later than 07:43:10.

### Gaps
- I cannot say what was edited in section_e/i/f at 07:53-07:55 without a before-copy (none saved; `snapshots/` has no copies of those). Fix: ask the previous agent, or diff against `snapshots/after-full-deck.html` text.

## Key question 7: What the newest pictures show

### Takeaway
At 2056x1329-sized windows the deck reads cleanly: dark title and Part slides, light content slides, a grey right-hand panel. Visible faults: the panel text is cut off on many slides and needs scrolling; one slide still shows a stray cut-off line below the panel; several slides have large empty areas.

### Cited findings (I opened sheet01, sheet02, sheet05, sheet08, sheet13, cue-check, canvas-s2-3, check-s2-14; sheets 03, 04, 06, 07, 09, 10, 11, 12 and the `walkthrough/` and `screens/s*` pictures I did NOT open)
- `sheets/sheet01.png` (slides 1-6): s1 dark title "Your team, KITT" with label, right meta lines; s2 roadmap with 01/02/03 and a huge empty lower half; s3 "What should I read first?" with 3 outlined cards and the panel ending in "Scroll for more words and sources ↓" with the last term "Foundation Capabilities" cut in half; s4 dark Part 1 divider; s5 opening question (empty lower half, by design like picture 3); s6 "What is KITT" with three cards and the panel fitting fully.
- `sheets/sheet02.png` (7-12): four-column slide with unequal column heights and the arrow top right; key-concept and side-card slides; panels end with the scroll cue and cut-off words on 8, 9, 10, 11, 12.
- `sheets/sheet05.png` (slides 25-30): key-concept slides with outlined cards; the panel cue appears on slides 25, 28, 29, 30; slides 26 and 27 panels fit.
- `sheets/sheet08.png` (slides 43-48): numbered cards ("1 2 3" sitting on the card tops) and 4-column cards; the panel cue appears on slides 43, 44, 45, 47, 48 (45 and 47 also cut); slide 46 panel fits. Cards on 47 are of uneven heights (as the cards size to text).
- `sheets/sheet13.png` (73-78 = s3-13, s3-14, s3-16, s3-17 and so on): slides 73, 74, 76 leave the lower half of the content area empty; slide 75 and 77 fill. No overlapping text seen.
- `screens/cue-check.png` (07:56:47, slide 8/78, "What is the Fact Store, and what does it hold?"): clean; panel ends mid-word at "data a capability works out for itself and" above the cue "Scroll for more words and sources ↓". Fault: cut-off text (by design, scroll needed).
- `screens/canvas-s2-3.png` (07:52:53, slide 33/78, "Which pages were dated in July and early October...", title wraps to 2 lines): clean; below the cue bar at the panel's bottom edge, a thin strip of text from the next line peeks out (about 2 small marks under "Scroll for more words and sources"). Fault: small stray text below the cue. This picture is from BEFORE the final 07:56 build (inferred; 07:52 vs 07:56:43), so it may be fixed.
- `screens/check-s2-14.png` (07:41:47, slide 44/78, old layout, before the panel): the bottom paragraph "Words on this slide: ..." runs into the footer and the footer's left label wraps to 3 lines ("Part 2 · Last 30 days: 2026-10-11 to 2026-11-10"). Fault: overlap with the footer. Fixed by the later panel change (compare `sheets/sheet08.png` slide 44, which shows the panel instead).
- Contrast: no unreadable text seen in the pictures I opened; grey text on the grey card colours is readable in the images. The test measured 2916 items at 4.5:1 or better.

### Gaps
- Cut-off panel text means a reader must scroll the panel; the previous agent chose this (cue added). Fix: ask Jackson whether he accepts scroll, or shorten the word lists, or widen the panel.

## Key question 8: What `tests/run-full.txt` says, and what is not tested

### Takeaway
11 checks, 11 passed, 0 failed (SUMMARY line quoted below). Several spec requirements have no test.

### Cited findings
- `D/tests/run-full.txt` (07:56:46): "SUMMARY: 11 passed, 0 failed". There is no failure to quote. Lines (short): PASS test_colours_only_from_pictures; PASS test_text_contrast (2916 items); PASS test_dark_title_and_parts (78 slides right); PASS test_layout_style_labels (78 labelled); PASS test_sections_shown; PASS test_opening_lines_and_footers (70 content slides); PASS test_slice_points_and_links (all 53 links; points per slide listed, lowest 2 on s2-4 and s2-5); PASS test_sidebar_readable (70); PASS test_navigation (78 slides); PASS test_fits_at_his_sizes (5 window sizes); PASS test_no_errors_no_internet.
- Tests were first shown failing on a bad page: `tests/first-run-broken.txt` "SUMMARY: 0 passed, 10 failed" (10 tests then). The 11th test (`test_sidebar_readable`) has no saved failing run (no later broken-sample output; `broken-sample.html` has no panel).
- NOT tested by script (spec's "Testing strategy" and Success criteria): every source point present (only the 53 links); each Part link in the Sections index; context lines match their sources; plain words; "question title answered"; picture matching; Jackson's two sizes inside a large browser window with chrome (partly covered by WINDOWS); text actually shown at 20px or more when the window is smaller than 1920x1080 (the test measures canvas pixels); screenshots of EVERY slide at both sizes (only s0-1..s1-27 exist in `screens/`; the 07:57 `sheets/` cover all 78 at one size, size not recorded).
- Test run covers `kitt-catch-up-slides.html` only; it opens each slide with page script and reads computed styles.

### Gaps
- Did not re-run the tests (instructed).

## Key question 9: S/reports, which file is the current deck

### Takeaway
The current deck is `S/reports/deck-v2/kitt-catch-up-slides.html` (07:56:43). Everything else in `S/reports` is the source page, older decks, or their tests.

### Cited findings (`ls -lT S/reports`)
- `kitt-catch-up.html` (65,411 bytes, 04:11:45): the SOURCE page of facts the deck retells (53 links). Not a deck.
- `kitt-catch-up-before-fix.html` (63,816, 04:10:27): an earlier copy of the source page.
- `kitt-catch-up-slides-v1.html` (111,795, 04:56:48): version 1 deck, 105 slides, kept unchanged (spec: "the 105-slide version, kept unchanged").
- `kitt-catch-up-slides.html` (111,795, 05:03:08): a copy of v1 (same size and time as `-v1` and `tests/build_slides.py`; (inferred) the old default file, not the new deck).
- `kitt-catch-up-slides-v2-partial.html` (114,545, 05:03:08): an early v2 attempt (inferred from name and size; with `tests/build_slides_v2_partial.py`).
- `sections/` (folder, 11 files): the five research notes `1-squire.md`, `2-slack.md`, `3-teams.md`, `4-github.md`, `5-docs.md`, five `*-gaps.md` files (later gap fills, 05:16-05:31), and `6-fact-store-arch.md` (06:50, 2,577 bytes; the spec does not list it; (inferred) not used in the deck).
- `tests/` (folder): v1 builder/tests (`build_slides.py`, `test_slides.py`, `last-run.txt`: 105 slides, "PASS Next button lands on the right slide through the whole deck").
- `screens/` (212 entries, 05:03) and `screens-v1/` (212 entries, 04:56): screenshots of v1.
- `deck-v2/` (this folder, modified 07:54:16): the new deck.

### Gaps
- I did not open the v1, partial or copy decks to confirm they are what the names suggest beyond sizes and times. Fix: `diff -q` the copies if it matters.

## Key question 10: Checks by a separate reviewer for deck v2

### Takeaway
S/verification-receipts/ is empty. The receipts are 40 files named `check-kitt-deck-v2-*` in `/Users/andre.richardson/Documents/jackson-richards/checks/`. The newest is 07:43:10. The newest verdict on the deck is FAIL, and edits after it (sidebar, canvas, later section edits at 07:53-07:56) are unreviewed.

### Cited findings (all read where noted; verdict lines copied from each file)
- Final-round on the whole deck: `check-kitt-deck-v2-final-2026-11-10.md` (07:38:36, read in full) -> "FAIL": 4 blocking groups (PlanviewOne said the wrong way round; Fact Reader/Enrichment word listed in the wrong sense; Mutation Store to Fact Store rename stated as settled in some slides and unsettled in others; Squire explained several ways), 17 non-blocking, "OK items: 9"; it ran `test_slice.py --full` -> "10 passed, 0 failed" and said these tests "do not check meaning". `check-kitt-deck-v2-final-r2-2026-11-10.md` (07:43:10, read in full) -> "FAIL": items 1, 2 (with a quote caveat), 4 fixed; item 3 (rename) "NOT FIXED (partly)" on s2-5 and s2-9. My grep of the current deck shows those phrases are gone (question 4), but no later receipt confirms it.
- Glossary: `check-kitt-deck-v2-glossary-2026-11-10.md` (07:25:24, read the ending) -> "FAIL (the quotes and labels are all correct; slide-fit is not)": 76 of 76 quotes exact, 6 blocking entries (walkthrough; hardcoded; evaluation; pi; ps-p0/psp0; enrichment).
- Slice 1: `check-kitt-deck-v2-slice1-2026-11-10.md` (06:52:42) -> "FAIL" (6 blocking, 14 non-blocking).
- Section receipts (verdict lines read; first number = round):
  - b: r1 FAIL (plain lines); r2 PASS (0 blocking, 3 non-blocking).
  - c: r1 FAIL (3 blocking); r2 FAIL (1); r3 PASS (0 blocking, 4 non-blocking).
  - d: r1 (checked content, no verdict line found by my grep; noted non-blocking items); r2 FAIL (1 blocking); r3 PASS (0 blocking).
  - e: r1, r2 (verdict line not found by my grep); r3 FAIL (1 blocking: e4's thin reason untrue; 2 of 2 round-2 blocking fixed).
  - f part 1 (f1a-f4b): r1, r2; r3 FAIL (1 blocking: fit on f1a, f1b, f2, f4b).
  - f part 2 (f5a-f8b): r1 FAIL (6 blocking); r2 FAIL (1); r3 FAIL (2 blocking: f5a wording "is checked" where source says it is a plan; f6a does not fit by 29px).
  - frame: r1 FAIL (6 groups); r2 FAIL (2 groups: false "Not stated" terms; ADR-0030 draft note stated as fact).
  - g: r1 FAIL (1 blocking); r2 FAIL (1); r3 FAIL (2 blocking).
  - h: r1 (no verdict line found by my grep); r2 PASS (0 blocking, 6 non-blocking).
  - i: r1 FAIL (3 blocking); r2 PASS (0 blocking, 3 non-blocking).
- Plan and spec receipts (not about the built deck): `check-kitt-deck-v2-plan-*` r1 FAIL (7 blocking), r2 FAIL (1 blocking, B4b); `check-kitt-deck-v2-spec-*` through r8 FAIL; `check-kitt-deck-v2-spec-final-2026-11-10.md` -> "PASS (0 blocking, 13 non-blocking)"; `check-kitt-deck-v2-spec-q1-layout-2026-11-10.md` -> FAIL (minor).
- (inferred) The "fit" blocking items (f part 1, f6a) were later fixed by splitting or tightening (check_part.py in `section_f.py` at 07:53) and by the canvas change; no receipt confirms.

### Inferences
- (inferred) Nobody outside the builder has reviewed: the panel/canvas layout, the final text of sections e, f, g, i after 07:43, or the whole deck after the last edits. Fix: run one fresh review of the whole current deck (read the HTML text, the 13 sheets at full size, and the two checks that failed last: g r3 and f r3).

### Gaps
- Verdict lines for d-r1, e-r1, e-r2, f-part1-r1, f-part1-r2, h-r1 were not found by my pattern search; I did not read those files in full. Fix: open them if a verdict is needed.

## Summary of what a finisher must do (all inferred from the above, in order of how much each one blocks "done")
1. Re-check the current text: last receipts say FAIL for the whole deck (final r2), section g (r3), section f parts (r3), and frame (r2); nothing was checked after 07:43. Fix: one independent check of the whole deck, with receipt in `checks/`.
2. Decide with Jackson: scrolling words panel (cut-off lines on many slides) and source links moved out of the footer; no record of his approval.
3. Make or drop the missing planned files (content map, point-by-point check script, layout comparison beyond slice 1, patterns `recap`/`primary-source`/`two-card-case`), or get Jackson's yes to the parts/ route instead.
4. Add tests for: every point present, each Part link in the Sections index, rendered text size in smaller windows, and a failing-first run for `test_sidebar_readable`.
5. Fix visible faults: stray text under the panel cue (if still present after 07:56), empty lower halves on s0-2, s3-13, s3-14, s3-16 (slides 73, 74, 76 of the sheet; deck slide n = position n of 78).

## Questions for you
No questions: this was a read-only research task; the open choices are listed in the "Gaps" and "Summary" parts above for the caller.
