# Final check: deck-v2-spec.md (2026-11-10)
Verdict: PASS (0 blocking, 13 non-blocking)
Checker: fresh, Sonnet, medium effort, read-only except this file, no git, nothing published.
Opened this session: the whole spec; the plan (asks); all 9 earlier receipts in full; SKILL.md (spec-driven-development); reports/sections/5-docs.md and 1-squire.md; plans/contrast.txt; memory/his-words-all.md; the WCAG research folder; pictures 3 and 4 (viewed as images).
Session folder = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/

## 3. python3 -I checks (output)
```
"Traced to" quotes (spec vs file):
 the one write-and-record system for platform data        in spec True | in 5-docs True
 System of record (SoR): the place treated as the true copy  True | True
 KITT's Fact Reader and Fact Writer are the read and write doors to the Fact Store  True | True
 for Project 2030 (the PlanviewOne rebuild)               True | True
 named on other teams' dependency rows                    True | True
 his team (KITT, inside Portfolio Intelligence            spec True | 1-squire True
 (other quoted strings in the note: "What is still unknown", "your team", "his team", "(summary)" = the spec's own words, expected)
Success criteria numbers: ['1'..'10']  (1..10, no gap, no repeat)
Open questions numbers:   ['1'..'10']  (1..10, no gap, no repeat)
grep -c '<section' reports/kitt-catch-up-slides-v1.html -> 105   (grep -o | wc -l -> 105)
unique http hrefs in reports/kitt-catch-up.html           -> 53    (double-quote and single-quote patterns both 53)
Client quotes in spec found in memory/his-words-all.md: all 7 True (the two asks, "this is not nontechnical laymans...", the "Plain meaning..." line, "Run it, HTML deck (Recommended)", "then use this", "no git right now")
WCAG 1.4.3 quotes in saved research folder text: both True
Contrast (WCAG relative luminance), stated vs recomputed:
 0B1620 on E3EDF0 15.34 (spec 15.34) | E3EDF0 on 183346 11.02 (11.02) | 142834 on C5C7CC 8.98 (8.98)
 142834 on B0B2B8 7.16 (7.16) | 45505C on E3EDF0 6.90 (6.90) | 2A5367 on E3EDF0 6.97 (6.97)
 537B8E on E3EDF0 3.84 (3.84) | 8D8F97 on E3EDF0 2.71 (2.71) | 9AB7C1 on 183346 6.20 (6.20) | 686D77 on E3EDF0 4.36 (4.36)
 All 10 stated ratios match.
 Extra (not stated in spec): 45505C on B0B2B8 3.88; 2A5367 on B0B2B8 3.91; 45505C on C5C7CC 4.86; 2A5367 on C5C7CC 4.90
```
Pattern class check: spec lists 13 classes (title, roadmap, recap, opening-question, primary-source, part-divider, key-concept, comparison, two-card-case, numbered-process, four-column-process, main-side-cards, vertical-timeline). Layout section's used patterns: Title, Roadmap, Recap (the "Recap slide" and "Recap / summary slide" bullets, merged and said so), Opening question, Primary source, Part divider, Key concept, Comparison, Two-card case, Numbered process, Four-column process, Main block plus side cards, vertical timeline = 13. Not-used patterns are said so ("Discussion prompt ... not used", "no chart is drawn"). One to one: YES.

## 4. Sample slide outline
Every bracket is a placeholder ("[Part]-[slide]", "[pattern class]", "[the question this slide answers]", "[heading]", "[fact in everyday words] (summary)", "[short quote, word for word]", "[link]", "[page name in everyday words]"). Fixed text is only structure: "(summary)", "In everyday words:", "Sources:", "(summary) = our plain retelling of the sources". No real content. PASS.

## 1. Earlier findings that fall inside the spec
(Plan = deck-v2-plan.md. "R1" = check-kitt-deck-v2-plan; "R2s" = check-kitt-deck-v2-spec-2026-11-10; "R2" = ...-spec-r2.)

| Receipt item | Status | Exact quote now in the spec |
|---|---|---|
| R1 B1 no check for simple/content-first | fixed | "body text at least 20px at 1280 wide (size mine, no source found; open question 8) (script); no element is only decoration" |
| R1 B2 no check for "understand as new hire" | fixed | criteria 9 and 10 ("records answered / not answered per slide") |
| R1 B3 "Not stated" could fill deck; checker unnamed | fixed | "if any Part has more 'Not stated' lines than sourced ones, the build stops and Jackson is told (mine, open question 4)"; "A fresh Sonnet checker (medium effort)" |
| R1 B4 sectioned only half checked | fixed | "title, roadmap, a Part divider before each section, Sections index reaches every part (script)" |
| R1 B5 merging not forced | fixed | "total slide count fewer than the 105 of v1 ... target set in the content inventory (T2) ... Jackson approves it at Checkpoint A" |
| R1 B6 pictures not on disk / (note) | fixed | "Pictures saved in the workspace: research-notes/reference-pictures/" (4 files exist; I viewed 3 and 4) |
| R1 B7 "disagreement strip" unmarked | fixed | `"The axis of disagreement" (picture 3's words). Use (mine)` |
| R1 B8 tests not built / shown failing first | fixed | "each test above is first shown failing on a known-bad sample page, with the output saved, before any slide is built" |
| R1 B9 no save point | fixed | "how to keep a save point ... after-Tn.html; open question 10" |
| R1 B11 agent decisions unmarked | fixed | sizes "(sizes mine, open question 6)", floor "(open question 5)", dark/light "(mine, open question 2)"; installs under "Ask first". "main agent does T1" is plan-level |
| R1 B10, NB4, NB5 | plan-level, out of spec scope | |
| R1 NB1/NB2 quote scope, links once | fixed | "Always: facts only from the source page and its section files"; "all 53 source links ... present" |
| R1 NB3 helper model+effort | fixed | "a fresh Sonnet checker (medium effort)" (criteria 3, 9, 10 and Content rules) |
| R1 NB6 approval pending | fixed | "draft for Jackson's approval ... Nothing is built from it until he approves" |
| R2s B1 unmarked decisions | fixed | as R1 B11 plus "Slice 1" now explained (but see new N2) |
| R2s B2 criteria 2, 3 no real check | fixed | criterion 3 "Script check: every context line names a source that exists in the inventory" plus checker "holds / does not hold" |
| R2s NB1 picture 3 traits | fixed | Primary source, Opening question, Discussion prompt "not used", photos "none is used (mine)", "Today, we pick up here", serif |
| R2s NB2 picture 4 traits | fixed | four-column with arrow, donut "no chart is drawn (mine)" |
| R2s NB3 roadmap "three or four", case slide wording | partly | roadmap now "exactly three numbered steps" (fixed). Case slide still "one with the facts and one with 'how this connects'" (picture 3's right card is "Reading the case through today's concepts"); see N4 |
| R2s NB4 snippet needed | fixed | an outline snippet exists |
| R2s NB5 Tech stack | partly | "tested with Python Playwright and its installed Chromium (... chromium-1248 ...)": no Python or Playwright version; see N6 |
| R2s NB6 "nothing dropped" flagged | fixed | Assumption 3 and "Ask first: ... dropping any source point" |
| R2 B1 snippet repeated rejected wording | fixed | snippet is now a placeholder outline; the traced example holds the plain wording |
| R2 B2 20px unmarked | fixed | "(size mine, no source found; open question 8)"; Q8 matches |
| R2 NB1 "well under 105" | fixed | "fewer than the 105" |
| R2 NB2 no stop rule | fixed | see R1 B3 |
| R2 NB3 "light and dark" screenshots | fixed | "(the earlier 'light and dark' is removed: no dark mode was asked for, mine)" |
| R2 NB4 criteria order 8,10,9 | fixed | python3: 1..10 in order |
| R2 NB5 Q5 "source pending" | fixed | Q5 "(source: WCAG 2.2, Success Criterion 1.4.3, see Colours; using it for this deck is mine)" |
| R2 NB6 checker model/effort | fixed | "Sonnet ... (medium effort)"; Content rules "Check (mine)" |
| R2 NB7 tests-first, save point lines | fixed | see R1 B8, B9 |
| R2 NB8 files named but not on disk | fixed | "`reports/deck-v2/` (to be created)", "(both to be written, T1 and T2)" (ls: reports/deck-v2 absent, consistent) |
| R2 NB9 sources/marks on numbers; outline contrast | partly | numbers now carry their command or file, but the marks are sparse (1 "ˢʳᶜ", 0 "ⁱⁿᶠ" by grep). Outlines: "#8D8F97 on #E3EDF0 2.71:1 ... this stays open (open question 3 ...)"; see N8, N11 |
| R3 snippet link text "ADR-0021" | fixed | no ADR in the outline; link rule "Link text names the page in everyday words" |
| R3 unmarked comparison "door" | fixed | "doors" is the source's own word (5-docs.md: "the read and write doors"); no other comparison in the spec |
| R3 look-up words in snippet | fixed (one left, see N5) | "In Project 2030 (the rebuild of PlanviewOne), the Fact Store is the one place where information is saved and kept." |
| R3 blockquote/URL exact | n/a now | outline has placeholder quote; traced quotes all True above |
| R3 "(summary)" adds meaning ("everyone trusts") | fixed | "It is treated as the true copy; that is what 'system of record' means." |
| R3 Q9 for snippet rules | fixed | Q9 lists the rules |
| R3 numbering, stale Q5 | fixed | see above |
| R4 "That way", "The team calls", "anyone", "team page" | fixed | none of these phrases remain in the spec |
| R4 Q for example sentence | fixed | Q9 "The traced example sentence's wording" |
| R4 numbering / Q5 | fixed | see above |
| R5 "the product's information" | fixed | now "the one place where information is saved and kept" |
| R5 door hedge dropped | fixed | "two doors that other teams' plans name as KITT's (your team's)" and "that limit goes in the Part's 'What is still unknown' card" |
| R5 "KITT" and "(summary)" look-up | fixed | "(your team's)"; footer "(summary) = our plain retelling of the sources" |
| R6 "(summary)" same-slide explanation | fixed | "explained in the footer of every content slide ... so it is explained on the same slide" |
| R6 Q9 missing placement; "your team" unmarked; Check unmarked | fixed | Q9 names the footer line and "(your team's)"; "Check (mine): a fresh Sonnet checker" |
| R7 door hedge in context line | fixed | see R5 |
| R7 placeholder heading "Who uses it" | fixed | outline uses "[heading]" |
| R7 context line 3 sentences vs "1-2" | fixed | "(1-3 sentences, mine)" |
| R7 pattern class "content" not in list | fixed | outline uses `[pattern class]`; list of 13 given |
| R7 id/data-part unmarked | fixed | `id="s[Part]-[slide]"`, `data-part="[Part name]"`, "every bracket is filled from the content inventory" |
| R8 footer omits Nebula link | fixed | "a slide with this sentence links both the Fact Store page and the Nebula plan page in its footer"; rule "one link for every source any line on this slide rests on" |
| R8 pattern-class rule ambiguous, recap collision | fixed | explicit list of 13; "the 'Recap slide' and 'Recap / summary slide' above are one pattern" |
| R8 card 2 lacks "(summary)" | fixed | both outline cards end "(summary)" |
| R8 Q9 "(your team)" wording | fixed | Q9 "(including "(your team's)" for the source's "his team")" |
| R8 PlanviewOne look-up | not fixed | see N5 |
| R8 "facts" look-up in plain line | moot | the concrete plain line is gone from the outline |
| R8 optional "dependency lists" wording | not changed (optional) | "that other teams' plans name as KITT's" vs source "named on other teams' dependency rows"; same meaning |

Totals: fixed 56 rows (grouped as above), partly 3 (R2s NB3, R2s NB5, R2 NB9), not fixed 1 (R8 PlanviewOne), plan-level out of scope 3 (R1 B10, NB4, NB5).

## 2. New defects (whole-spec pass). None blocking.
| # | Rule broken | Exact quote | Severity | Fix |
|---|---|---|---|---|
| N1 | no pointers by position | "(mine; each phrase traced in the next line)" | non-blocking | Say "traced in the 'Traced to' note below" |
| N2 | no fabrication / wrong attribution | "Slice 1 (the team's first delivery, as the sources call it)"; 5-docs.md says "Slice 1 (first build)" | non-blocking | Write "Slice 1 (first build)"; drop "delivery" and "team's" |
| N3 | picture fidelity | "each with a two-line note" (Roadmap) | non-blocking | Picture 3's roadmap notes run two to three lines (viewed); write "a short note (two to three lines)" |
| N4 | author decision unmarked | "Two-card case slide: two outlined cards side by side, one with the facts and one with "how this connects"." | non-blocking | Picture 3's slide is a case card plus a card titled "Reading the case through today's concepts". Say that, and mark "how this connects" as "(mine)" |
| N5 | plain words | "In Project 2030 (the rebuild of PlanviewOne), the Fact Store ..." | non-blocking | PlanviewOne is not explained, so the spec's own Check line could list it. Either state a source meaning, or add to Q9: "company product names such as PlanviewOne are taken as known to a new hire (mine)" |
| N6 | skill template: Tech Stack with versions | "One HTML file ... built by a Python 3 script; tested with Python Playwright and its installed Chromium" | non-blocking | Add the versions from `python3 --version` and `pip show playwright` |
| N7 | one-to-one patterns | "a Sections index jumps to any part (the index is mine, not in the pictures)" vs criterion 5 "each slide carries a pattern class from the list" | non-blocking | Say the Sections index is a control (like Back/Next), not a slide, or give it a class |
| N8 | every decision a question | "#8D8F97 on #E3EDF0 2.71:1 ... stays open (open question 3 ...)" but Q3 is only "Are the colour roles right?" | non-blocking | Add the outline-contrast floor to Q3 or Q5 explicitly. I did not open WCAG 1.4.11 (non-text contrast), so no figure is claimed |
| N9 | spec trap in colour roles | "card fills #C5C7CC and #B0B2B8 with text #142834"; secondary text #45505C and accent #2A5367 not restricted | non-blocking | #45505C and #2A5367 fall to 3.88 and 3.91 on #B0B2B8 (computed). Add: "secondary and accent text only on #E3EDF0 or #C5C7CC" |
| N10 | every number/fact carries source, labelled | grep: 1 "ˢʳᶜ", 0 "ⁱⁿᶠ" in the spec | non-blocking | Add ˢʳᶜ after each sourced number (105, 53, Chromium) and ⁱⁿᶠ with reason after any unsourced fact |
| N11 | source scope | "Content comes only from the existing catch-up page ... and its five section files" | non-blocking | reports/sections holds 10 files (1-5 plus five "-gaps" files). Say whether the "-gaps" files are in or out |
| N12 | plain words for Jackson | "hash per slide", "no overlap with the footer", "console errors", "remote resources" | non-blocking | One everyday phrase beside each |
| N13 | undefined references | "Checkpoint A", "T1", "T2" | non-blocking | Plan terms, not defined in the spec; say "the plan's first checkpoint" or define in one line |

## What I tried to break
- Matched every "Traced to" quote against its named file by script (6 True), the client quotes against his-words-all.md (7 True), the WCAG quotes against the saved page (2 True).
- Recomputed all 10 stated contrast ratios plus 4 extras; all stated ones match.
- Counted numbering 1..10 for criteria and questions: clean.
- Counted `<section` (105) and unique links (53) two ways each.
- Looked for line-number pointers: none by number; one position pointer (N1).
- Compared the Layout section with pictures 3 and 4 as images: found roadmap note length (N3) and the case-card label (N4); everything else matched.
- Mapped Layout patterns to the 13 classes one to one: matches; found only the Sections-index gap (N7).
- Read the outline for real content: none.
- Looked at whether the traced example sentence still passes its own Check: PlanviewOne is the one open word (N5).
- Checked each "(mine)" for an open question: all covered except the outline-contrast floor (N8) and "how this connects" (N4).
- Checked source wording of "Slice 1": found "first build", not "first delivery" (N2).

## Not done
- Did not re-run research.py check on the WCAG record (quotes matched by my own text match).
- Did not re-read the 13 hex codes off pictures 1 and 2; relied on R1/R2/R2s, which read them.
- Did not open the Confluence pages; relied on the section files.
- Did not open WCAG 1.4.11 (non-text contrast).
- Plan files (tasks/plan.md, todo.md) not read; plan-level items marked out of scope.
- Did not read the full answers record beyond matching the quotes in memory/his-words-all.md.

PASS. Counts: blocking 0; non-blocking 13 new; earlier findings: 56 fixed, 3 partly, 1 not fixed, 3 plan-level.
