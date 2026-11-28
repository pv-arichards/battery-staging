# Independent re-check: intuitive-design.md and interaction-design.md (after fixes P1 to P16)

Date: 2026-11-02. Read-only check (no git, `sq-private/` not opened). Only this receipt was written.
First check: `/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-02-design-research-check.md`. Fix list: `.../workspace/research/design-research-fixes-2026-11-02.md`.
Files checked (under `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/workspace/research/`): `intuitive-design.md`, `interaction-design.md`, and their record folders `2026-11-01-what-makes-an-interface-feel-intuitive-t/` and `2026-11-01-what-is-interaction-design-what-are-its-/`.
Spec checked against: `docs/specs/2026-10-31-home-screen-proof/spec.md` (930 lines, modified Nov 1 21:51). Jackson's quotes: `workspace/scratch/home-build-plan-2026-10-31.md`.
Scripts used (scratch, not in the repo): `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards-pv-arichards-battery-harness-pv-engineering-squire-dashboard/d251fa6f-a5c1-41e6-8499-a71272d3b513/scratchpad/w/{quotes,g,live}.py`. Written fresh; the first check's scripts were not reused.

## Overall result

Fixes P1 to P4, P6 to P12 and P14 to P16 landed correctly. Two did not fully land: P5 (the fix introduced a wording error about the Naumann abstract) and P13 (the right home-screen parts, but every spec line number cited is now wrong). The citation base is sound: all quotes exact, saved and live. The new problems are in how the home-screen checks line up with the spec (R2 to R6, R11) and in a few claims worded past their quote (R1, R7, R8). None needs new research; all are edits.

## Part A: did each fix from the first check land?

| # | Fix | Result | Evidence |
|---|---|---|---|
| P1 | Pavlus sentence is his own words; Raskin only "he says" | PASS | `intuitive-design.md` section 1. On the saved page (S5) "No technology is intuitive..." is Pavlus's own sentence; Raskin's 1994 words come later and are not in the record. Q68 added and matched. |
| P2 | "richer" removed | PASS | Principle 16 now reads "Designers' and users' mental models differ (C13)"; C13/Q14 say exactly that. |
| P3 | Heuristics page added to principle 14 | PASS | Principle 14 cites `ten-usability-heuristics` (C33, Q23); Q23 is on that page. |
| P4 | Usability-101 URL added to principle 13; "or tour" dropped | PASS | Principle 13 cites it (C32, Q36); "or tour" is gone. |
| P5 | Definition attributed to Blackler and Hurtienne; Naumann only lists it | FAIL (new error) | The Blackler part is right (Q58 is in the saved S17 abstract). But the file says Naumann's "abstract does not define it". The saved S18 abstract opens "we present a general definition of the concept 'intuitive use of user interfaces'" and says it "refers to a special kind of interaction process between users and technical systems that use the users' intuition". See R1. |
| P6 | Q87 to Q91 added; C31 and C2 cite them | PASS | All five quotes found in saved S18 and S1 and on the live pages. Section 1 cites them. Record quotes now run Q1 to Q91 (91 lines). |
| P7 | Apple links end in `.md` | PASS | All 18 distinct interaction URLs and all 24 intuitive URLs match `sources.json` exactly (script). Live `.md` pages return the quotes. |
| P8 | "only" dropped in P3; "quiet status" labeled | PASS | Text uses Apple's wording (Q34, Q35) and labels the reading [Inference]. |
| P9 | Three-moment grouping labeled | PASS | P13 says NN/g names two kinds, Apple adds failed drops, the grouping is [Inference]. |
| P10 | Apple's words used; "supplement, not replace" | PASS | P10 quotes Q40 (matches S7 "As much as possible, don't make people wait..."). P16 uses Q52/Q53; "visible button" labeled [Inference]. Record C11 and C22 reworded to match. |
| P11 | "websites" not "tools"; P20 link labeled | PASS | Principle 3 says websites and labels the desktop step [Inference]; P20 labels the P1 to P4 link [Inference]; Q64 is sourced. |
| P12 | One home per overlap, pointers elsewhere | PASS (2 leftovers, R9) | Intuitive 9 and 14 and interaction P20 are pointers. Feedback, undo, confirmation live in interaction; gulfs and signifiers in intuitive 5. Counts check: 17 + 1 pointer, 19 + 1 pointer, closing question says 19. |
| P13 | Home-screen parts come from the spec | FAIL | The parts are right (dashboard of widgets in arrange mode, toggle, page menu, Zen, Refresh inside Advisory, dock dropped). The line numbers cited are wrong against the current spec. See R2. |
| P14 | Refresh confirmation settled by Jackson's words | PASS | Scratch file line 164 "Pretend only", line 435 "We're only testing that the UI works...", line 458 (B435) exist and say what the file claims. Spec B164/B225 (lines 299, 331, 509, 510) agree. The "should not confirm" step is labeled [Inference] and flags the real-refresh cost (AGENTS.md line 81). |
| P15 | "One person is a start, not a pass" | PASS | Present in principle 16 check, citing C35/Q64. |
| P16 | Headers say what the script proves | PASS (needs one more update) | Both headers say the script proves only that quotes match. Both still say "have not been re-checked"; update to point at this receipt (R10). |

## Part B: full re-check

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Every record quote is in its saved source | PASS | 68 + 91 = 159 quotes, 0 misses on a punctuation-insensitive match, 0 on a strict match except Q10 (interaction S3), which differs only by a stripped-tag space before a comma. All 51 saved-file sha256 values match `sources.json`. `research.py check` returns PASS on both records. |
| 2 | Quoted words inside the two summary files are real source quotes | PASS | Script extracted every quoted phrase of 12+ characters. Every phrase presented as a source quote is in the saved sources. The rest are question wording, Jackson's quotes (checked in the scratch file) and the "Unknown skill" notes. |
| 3 | Every claim cites a saved source whose quote supports it | PASS with gaps | Every C and Q id used in the files exists in its record (Q73/Q75 in intuitive are explicit pointers to the interaction record). Claim-to-quote mapping read by hand for every cited claim. Gaps: R1, R7, R8. |
| 4 | Inferences labeled | PASS with 1 gap | Working definition, difference from interaction design, all "Check" lines and the UNKNOWN items are labeled. One unlabeled step: R8. |
| 5 | Subjects separate, pointers not duplicates | PASS | See P12 row. Each file has its own section 3 and they agree. Two small leftovers in R9. |
| 6 | No accessibility drift | PASS (advisory) | Search for accessib, a11y, screen reader, keyboard, WCAG, contrast, assistive: only the two disclosures that accessibility was not researched. Interaction P4 (focus state), P5 ("without a mouse") and P15 ("arrow keys") are sourced to NN/g usability pages. One conflict with a decision of Jackson's: R3. |
| 7 | Each home-screen check follows from its principle | PASS | All 17 + 19 checks test what their principle says. |
| 8 | Each check matches the spec | FAIL | R2 to R6 and R11 below. |
| 9 | At least 8 cited URLs opened live | PASS | 43 distinct addresses fetched live, all HTTP 200, 159 of 159 quotes present on the live page (including the new Q68 and Q87 to Q91). List at the end. |

## Remaining problems and fixes

### Wording and citation

- **R1. P5 fix introduced an error (intuitive section 1, and record C7).** Text: Naumann et al. "list the same idea among the aspects they discuss; their abstract does not define it." The saved S18 abstract states a general definition and calls intuitive use "a characteristic of human-machine systems" (a trait of the system, not only a person's verdict; this also belongs among the counter-sources to the section 1 headline "a verdict a person gives, not a trait the design has"). Fix: write "Naumann et al. (2007) state a general definition in their abstract (a special kind of interaction process between users and technical systems that use the users' intuition) and list non-conscious use of previous knowledge as one of the aspects they discuss (Q59)". Add both abstract sentences to the record as new quotes, reword C7, and add one counter-source line noting they call it a characteristic of the human-machine system.
- **R7. Claims worded past their saved quote.** The saved page supports each one, but no quote line in the record does. Same class as the first check's P6. Fix for each: add a quote line, then cite it.
  - intuitive C4 "train the user" (S1: "You can train the user, thereby increasing their current knowledge"); principle 13 cites C4.
  - intuitive C16 "Nielsen (2000)" date (S8 page: July 22, 2000).
  - interaction C30 and section 3: "a fresh design that breaks expectations is usually worse" (S23: "Typically, a fresh design will be a worse design simply because it's new and thus breaks user expectations"). Q84 and Q85 alone do not say "worse".
  - interaction C14 "can also distract and annoy" (S4: "or can be distracting, annoying, and dizzying").
  - interaction C20 "menu commands" and "people often try drag and drop everywhere" (S8, text after Q43/Q48).
  - interaction C25 "prefers offering undo" (S17: "do try your best to offer undo"); Q67 is only the tail of that sentence.
  - interaction P5 "to avoid accidental flashes" (S20: "To prevent the color change from happening when users don't mean to hover...").
  - interaction P8 check: "200 to 300 ms" for big screen changes (S4: "a duration of 200-300 ms can be appropriate") and "none linear" (S4: "Linear motion is usually perceived as unnatural"). Q18 says only "most frequently ... ease-out", so "none linear" is stronger than the quote; add the S4 quote or label it [Inference].
  - interaction P15 "arrow keys" and section 4 lines ("on mobile a menu can be less error-prone", "experiment ... small changes feel very different", the 1968/1993/2014 dates): all on the saved pages (S5, S4, S3), none in a quote.
- **R8. Unlabeled step in intuitive principle 5.** "standard conventions and signifiers help cross both [gulfs] (C24...)". Q49 says standard conventions help cross both gulfs; nothing in the record says signifiers do. Fix: "standard conventions help cross both (C24); that signifiers do too is [Inference]", or add a source.
- **R9. Small leftovers from the P12 split.** (a) interaction P1 still cites C27 and the two-gulfs page, although the gulfs now live in intuitive principle 5 and P1's text does not mention them. Fix: drop C27 and that URL from P1, or add one line saying why P1 needs them. (b) interaction P4 cites only C7, but its "loading state" is C9/Q81 (same URL). Fix: add C9, Q81 to P4.
- **R10. Headers and UNCHECKED lines.** Both files say the fixed files "have not been re-checked". After the fixes below are applied, change that to point at this receipt (`/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-02-design-research-recheck.md`) and state what it found; do the same in `design-research-fixes-2026-11-02.md`. Until then the "UNCHECKED" wording is accurate.

### Home-screen checks against the spec

Spec facts used (current `spec.md` line numbers): dashboard and widgets defined on line 32, listed on line 81; page menu line 37; Zen mode line 41; Refresh defined on line 35 and sitting in the Advisory on lines 101 and 508 to 510; dock dropped line 107 (B182); arrange mode first, then drag (A127 to A130, lines 555 to 558); others shift when a widget is dropped on another, "like ios" (A132, line 560); grid-aligned drop (A135); reset in settings (A137, line 565); no keyboard-focus pointing effect on page names (B341, line 384); page names dimmed at rest and undimmed on pointing (A202, A203, lines 636, 637); stand-in refresh cycle refreshing, done, failed (B225, line 331).

Matches found: the dashboard toggle sits in the header (B437); Refresh is a pretend cycle (B164, B225); a reset layout exists (so P17's "Is there a reset layout?" has an answer); grid snap (P15 "snap" matches A135); orbit labels are visible at rest, dimmed (P5's "only appear on hover" gets a clear answer); the failed message sits in the Advisory (P19 matches A79 to A81).

- **R2. P13 fix: every spec line number is wrong now (interaction "Home screen parts" paragraph).** Cited versus the current spec:
  - "dashboard of widgets ... arrange mode (line 31)": line 31 is the "Home screen" and "Header" definitions. The dashboard and widgets are on line 32; arrange mode is on lines 555 to 558 (A127 to A130).
  - "dashboard toggle (line 79; B437)": line 79 is "The header (S108)". The toggle is on line 81; B437 is on lines 327 and 398.
  - "page menu (line 36)": line 36 is "Current page". The page menu is on line 37.
  - "Zen mode (line 40)": line 40 is "UI". Zen is on line 41.
  - "Refresh ... (lines 33, 97, 499)": line 33 is "Control", line 97 is the coverage floors, line 499 is the Advisory's "Interim" line. Refresh is on line 35 and in the Advisory on lines 101 and 508 to 510.
  - "dock is dropped (line 103; B182)": line 103 is the corner-menu rule. The dock line is 107.
  The content of the list is right; only the numbers are wrong (the spec was edited after they were taken, or they came from another copy). Fix: cite by acceptance id and decision id, which do not move: arrange mode A127 to A130, Refresh A82 to A84 with B164/B225, toggle B437/B401/B402, dock B182, Zen B327/B328. Re-check any line number by script after each spec edit.
- **R3. P4 check conflicts with a decision of Jackson's.** P4 says to put "each orbit item through all states", focus included, and asks if each is visibly different. Spec line 384 (B341): pointing effects on keyboard focus: "No" for page names; the plan file line 458 repeats it ("page names get no keyboard-focus effect (B341 'No', his direct answer)"). Keyboard focus also sits next to accessibility, which B226 puts out of scope. Fix: in P4 run enabled, hover and pressed for orbit items; run focus only where B341 does not say no; add "B341: no keyboard-focus effect on page names, so do not report its absence".
- **R4. Checks ignore arrange mode, and P14 tests a timing the spec did not ask for.** The spec lets widgets be dragged only after arrange mode is turned on (A127 to A130). P1's list of visible states omits arrange mode on/off. P12 asks "can a first-time viewer tell which widgets move?" without saying dragging is off until arrange mode is on. P14 asks whether neighbours "shift before release"; the spec says they shift when the widget is dropped on another, "like ios" (A132, B405). Fix: add arrange mode on/off to P1; in P12 ask first "can a viewer tell arrange mode is on and that widgets can now move?" and test the signifier in both modes; reword P14 to "does the page show where the widget will land before the drop?" and label it [Inference] that this goes beyond A132. See question 2.
- **R5. Checks name things the proof does not have.**
  - P16 lists "swipe, long press, scroll on the orbit". The spec's gestures are: drag in arrange mode (A127), dragging a widget edge to resize (A118, B412), drag or arrow keys for free look in Zen mode (lines 129, 165, B170), and scroll when widgets no longer fit (A144, B418). Fix: use that list.
  - P18 asks about "removing a widget". The spec has no remove; it has reset layout in settings (A137). Fix: drop "removing a widget", keep reset layout.
  - P2 says "widget lifts under the pointer"; the spec has no lift on widgets (the only lift is a clock hand, S128). Fix: "widget follows the pointer".
  - P3's message list omits two messages the spec requires: "page not built yet" after a widget click (A125) and the failure line (A79 to A81). Fix: add both.
- **R6. Some intuitive checks need real content the proof does not show.** Principles 1, 2, 8 and 15 ask about what Jackson knows of Slack, meetings and Confluence, what "what needs me" contains, and the time to answer "what needs me / what changed / what is coming up". The proof is UI only with stand-in data, and Jackson's standing rule (plan file line 435, B435) is that real data is not asked about for the home proof. The Advisory's headings are Interim, Today and Upcoming (A73). Fix: reword these four checks to the screen itself (the six widget names, the three headings, where things sit, clicks to reach each page) and keep the content questions for the later real build, labeled as such. B435 already answers this, so no new question to Jackson. Note: principle 4 will flag the widget names Focals, Flux, KITT and Primacy as possible internal terms; that is a finding, not an error.
- **R11. Principle 10 will fail by Jackson's own decision.** The check says the main places must be visible without opening a menu; B187 is "Page menu only" (spec line 146). Fix: add "B187 is his decision: report what you see; do not call it a defect without asking him."

### Style (minor)

- "ease-out" (interaction P8) and "heuristic" (both files) are not defined. AGENTS.md says plain words, with any technical term explained in the same sentence. Fix: "ease-out (starts fast, ends slow)" and "Nielsen's ten rules of thumb (heuristics)".

## Live check (item 9)

43 addresses, HTTP 200 each, quotes present: articles.uie.com/design_intuitive (10/10), nngroup mental-models (7/7), ten-usability-heuristics (10/10 intuitive, 5/5 interaction), asktog 006intuitvsfamiliar (4/4), technologyreview 513061 (4/4), usability-101 (3/3), lawsofux jakobs-law (2/2), end-of-web-design (2/2), jnd.org signifiers-not-affordances (2/2), flat-ui (4/4), user-mistakes (4/4), clickable-elements (2/2), find-navigation-desktop-not-hamburger (2/2), recognition-and-recall (2/2), dl.gi.de Blackler (1/1), springer Naumann (1/1), progressive-disclosure (1/1), information-scent (1/1), visual-hierarchy (1/1), aesthetic-usability (1/1), 5-users (1/1), interaction-cost (1/1), ixdf.org topics (1/1), ixdf.org article (1/1), interaction-design.org topics (5/5), response-times (5/5), animation-duration (7/7), drag-drop (12/12), Apple feedback.md (5/5), motion.md (5/5), drag-and-drop.md (6/6), gestures.md (5/5), undo-and-redo.md (4/4), progress-indicators (4/4), error-message-guidelines (2/2), microinteractions (1/1), confirmation-dialog (3/3), jnd.org gestural-interfaces (9/9), two-ux-gulfs (3/3), button-states (6/6), MDN :hover (1/1), match-system-real-world (1/1), fresh-vs-familiar (2/2).

## What was good

- The quote base is exact and live: 159 of 159.
- The first check's sourcing and labeling problems are fixed cleanly and are traceable in the fix file and the records.
- Jackson's pretend-Refresh decision is quoted with correct line numbers and flagged for revisit if a real refresh is added.
- Inference, UNKNOWN items and blocked pages are still disclosed.

## Questions for you

1. Apply R1 to R11 and the style fix now? Options: yes, all / only the wording and citation items (R1, R7 to R10) / you pick. Suggested default: yes, all; a separate reviewer then rechecks the edited lines.
2. Should the proof show where a dragged widget will land before the drop (R4)? The spec says the others shift when it is dropped (A132, "like ios"). Options: keep the spec as is and drop the "before release" test from P14 / add the preview to the spec. Suggested default: keep the spec as is. This is your decision, not mine.
