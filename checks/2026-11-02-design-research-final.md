# Final re-check: intuitive-design.md and interaction-design.md

Date: 2026-11-02 (checker: independent reviewer; read-only except this receipt; no git; sq-private/ not opened).
Files checked in full (both read line by line):
- R/intuitive-design.md (55 lines)
- R/interaction-design.md (98 lines)
- Records: R/2026-11-01-what-makes-an-interface-feel-intuitive-t/record.md and R/2026-11-01-what-is-interaction-design-what-are-its-/record.md
- Fixes log: R/design-research-fixes-2026-11-02.md ("Second round")
- Spec: docs/specs/2026-10-31-home-screen-proof/spec.md; plan: workspace/scratch/home-build-plan-2026-10-31.md
(R = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/workspace/research)

## Commands run (this session)
- `research.py check` on both record folders: both PASS (interaction: 25 sources, 21 quoted; intuitive: 28 sources, 24 quoted). This proves only that quotes match saved pages.
- Script: every Q and C number cited in either file exists in its record (no missing; the intuitive file's "Q74, Q75" are explicitly the interaction record's). Every URL in both files is an `address` in the matching sources.json.
- Script: no "line N" spec citations remain in either file (the only "line" hits are the header sentences saying line numbers are not used).
- Each spec code cited (A73-A75, A79-A84, A104, A105, A110, A113, A118, A125, A127-A132, A135, A137, A139, A144, A181, A202, A203, A317, A339) was read in the spec. Each B code cited (B164, B170, B182, B187, B225, B226, B327, B328, B341, B401, B402, B403, B405, B412, B418, B435, B437, B438, B458) was read at that line of the plan.

## Live URLs opened (13 read, quotes matched on the live page)
1. https://articles.uie.com/design_intuitive/ (301 to articles.centercentre.com/design_intuitive/; read there: "really asking for ... intuit easily", "Not always.", "You can train the user" all present)
2. https://www.technologyreview.com/s/513061/im-boycotting-intuitive-interfaces/ ("No technology is intuitive..." and Raskin "made the same claim")
3. https://www.asktog.com/columns/006intuitvsfamiliar.html (both Tognazzini sentences)
4. https://developer.apple.com/design/human-interface-guidelines/motion.md ("As much as possible, don't make people wait..." and "Strive for realistic feedback motion...")
5. https://www.nngroup.com/articles/drag-drop/ (background objects moving out of the way; "obvious signifier ... challenging"; "quick animation (roughly 100 ms)")
6. https://www.nngroup.com/articles/response-times-3-important-limits/ (0.1 s direct manipulation; "Update added 2014")
7. https://developer.apple.com/design/human-interface-guidelines/feedback.md (significance sentence; warn only on unexpected irreversible loss; "help them understand why")
8. https://www.nngroup.com/articles/animation-duration/ (100-500 ms; 200-300 ms; linear unnatural; "Experiment")
9. https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/ (the 5-users sentence)
10. https://dl.gi.de/items/6060f8f8-c4a0-4cc0-8066-d1f0e73a1dbd/full (Blackler and Hurtienne; "non-conscious use of prior knowl-edge")
11. https://www.nngroup.com/articles/button-states-communicate-interaction/ (100-150 ms; 150-200 ms; five states, "5" as a numeral)
12. https://developer.apple.com/design/human-interface-guidelines/drag-and-drop.md (three points; accept/not allowed; failed drop; alternatives; and confirmed it says nothing about neighbours shifting during a drag, which supports C39 UNKNOWN)
13. https://www.nngroup.com/articles/mental-models/ (mental model definition; designers' vs users' gap; "Users spend most of their time on websites other than yours")
Not readable live (not a file fault): the Springer chapter (redirects to a login page; only the saved abstract supports Q71-Q73, and the Q72 line passes the script); the Apple support iPhone page (JavaScript shell, as the record already says). Two cited addresses now redirect but still work: articles.uie.com to articles.centercentre.com; interaction-design.org to ixdf.org.

## Second-round fixes, one by one

| Item | Result | Evidence |
|---|---|---|
| R1 Naumann wording | PASS | intuitive section 1 and C7: general definition in abstract (Q71, Q73), non-conscious use listed among aspects discussed (Q59), Q72 as counter-source, headline says "Spool's reading". Blackler and Hurtienne carry the definition (Q58). |
| R2 spec line numbers | PASS | None left in either file; parts cited by A and B codes; AGENTS.md cited by section name ("Before you start"). |
| R3 keyboard focus | PASS | interaction P4 drops focus, cites B341 "No" and B226. |
| R4 arrange mode (P1, P2, P11, P12, P13, P14, P16) | PASS with one open item | All present and matching A127-A132, A131, A139. Open item is the P14 wording, listed below as F1. Record S24, S25, Q105, C37, C38, C39 present. |
| R5 P16 gestures, P18, P2, P3 | PASS | P16 list matches A127, A118, A339, A144; P18 cites A110 and A137; P2 "follows the pointer"; P3 has A125 and A79-A81. |
| R6 intuitive 1, 2, 8, 15 | PASS | Reworded to the screen itself (six widget names A93/S178, Interim/Today/Upcoming A73-A75, Primacy largest A113, A125); real-content questions marked as waiting (B435). |
| R7 added quotes | PASS | Q69, Q70, Q92-Q104 exist; Q94, Q95, Q96, Q97, Q98-Q104 used in the file lines named; Q69, Q70, Q92, Q93, Q96 are cited in the records' claims only (C4, C16, C30, C14, C25), which is acceptable. |
| R8 signifiers [Inference] | PASS | Principle 5 labels it [Inference] (C45); only conventions are sourced (C24, Q49). |
| R9 P1 and P4 citations | PASS | P1 no longer cites C27; P4 cites C9 and Q81. |
| R10 headers and UNCHECKED lines | PASS | Both headers and both closing lines name both receipts and say a final re-check is pending. This receipt closes that pending item; the files should now say so (F8). |
| R11 B187 | PASS | Intuitive principle 10 says B187 is Jackson's decision, report only. |
| Style: ease-out, heuristics | PASS | "ease-out" defined in P8 (Q18); "heuristics" defined at first use in intuitive principle 4 and interaction P1. Minor: "natural mappings" (section 3) and "direct manipulation" (P11 title) are not defined in plain words. |

## Whole-file checks

| Check | Result | Notes |
|---|---|---|
| Claims backed by saved quotes | PASS with two small gaps | Every [Sourced] line maps to a saved quote that exists and that the live page confirms. Two phrases have no saved quote (F5). |
| Inferences labeled | PASS | Checked every "my reading" line: P3 quiet status, P9 direction, P13 three moments, P14 shift-while-dragging, P16 visible button, P18 should-not-confirm, P20 microinteraction, intuitive 3 desktop carry-over, 5 signifiers, working definition, section 3 difference. All carry [Inference] or "(mine)". |
| Subjects kept separate | PASS | The two files share only pointers (intuitive 9 and 14 point to interaction P1, P3, P17, P18; interaction P20 points to intuitive 5) plus the required "how it differs" sections. No duplicated principle text. |
| No accessibility checks | PASS | Searched for accessib*, screen reader, WCAG, aria, contrast, keyboard, assistive, a11y: only statements that accessibility is out (interaction line 4; P4 says do not report focus). Arrow keys in P15 and P16 are NN/g precision alternatives and spec A339, not accessibility. Apple pages fetched live contain accessibility advice; none of it is used. |
| Home-screen checks cite the spec and match | PASS for every factual spec statement; see F2, F3, F4, F7 | Every A or B code cited says what the file says it says. The problems are in checks that go beyond the spec. |
| Known and accepted: P14 [Inference], A132 keeps "shift on drop" | PARTIAL | [Inference] label is there. The "spec governs" statement is not (F1). |

## Remaining problems and fixes

F1 (known; must fix). interaction P14 ends: "The spec wording A132 says the others shift 'when Jackson drops a widget onto another one'; it should be aligned with this reading." The same idea is in the fixes log (R4) and P11 ("rather than after you let go"). A132 (B405 "The others shift to make room", note "like ios") is Jackson's decision and governs. Fix: replace the last sentence of P14 with "The spec governs: A132 says the others shift when the widget is dropped, so a build that shifts on drop meets the spec. Report what the build does; do not call shift-on-drop a defect. If Jackson wants shift-while-dragging, he changes A132." Reword P11's tail to "do the other widgets shift (A132: on drop; see P14)" and make the P14 check "report whether the neighbour shifts before or after release". Align the fixes-log R4 line.

F2 (fix). P8 check says "none above 500 ms" and flags linear motion. The spec sets slower motion on purpose: day/night painting fade about 1 second (A19, B207); idle-fade dim slowly over seconds (A344, B326); other-page points drift 10 to 30 minutes (A265-A269); motion timings held in settings (A271). The check would flag Jackson's own decisions. Fix: add "except motion Jackson set: A19, A344, A265-A269, A271; report those as spec-set, not findings." Add the same note to P7 and P10 where they ask for a reason for every animation.

F3 (small). P12 says with arrange mode off "nothing should look draggable and dragging must do nothing (A128)"; P16 asks whether the page "shows that dragging is unavailable instead of silently ignoring it (Q50)". These pull against each other, and A128 says only that widgets do not move. Fix: in P16 say "if a cue is shown, it must not make widgets look draggable (P12); the spec asks for none (A128), so report, do not fail."

F4 (small). P19 says the failure line should appear "next to the Refresh control". The spec says it sits above the Advisory's other lines (A80), with four lines in all (A81). "What to do" is NN/g's advice, not the spec's (A79 says only "a line saying so"). Fix: "in the Advisory above the three lines (A80), four lines in all (A81); [Inference] it should also say what to do (NN/g)".

F5 (small). Two phrases have no saved quote although the saved page supports them: P14 "animate quickly rather than jump" (NN/g drag page: "use a quick animation (roughly 100 ms)"), and section 4 "dropped ... feedback" for the Norman and Nielsen article (page has a Feedback complaint under the back button). Fix: add both as new quotes (new Q106, Q107) to the interaction record, cite them in C18 and C22, run `research.py check`; or drop the two phrases.

F6 (info). Two addresses redirect (UIE to centercentre; interaction-design.org to ixdf.org). Fix: optional; add the new addresses beside the old.

F7 (info). Spec-citation gaps: the header lists parts with codes once, but these checks name home-screen parts with no code of their own: interaction P2 (orbit pick, Zen toggle), P7, P8, P9, P10 (Zen or orbit transitions), P1 (page current in the orbit); intuitive 3 ("close" control; A110 says a widget has none), 7, 11, 12, 16, 17. None states a wrong spec fact, so this is not a failure. Fix if wanted: add A179 (menu grows and fades in), A317 (Zen), A181 to P8-P10 and drop "close" from intuitive 3.

F8 (housekeeping). The three "UNCHECKED" / "pending" lines in each file and in the fixes log now need updating to name this receipt, and F1 to F5 until fixed.

## Verdict
R1 to R11 and the style item: all landed (PASS). Both files: claims sourced, inferences labeled, subjects separate, no accessibility checks (PASS). Not yet passing: P14 "spec governs" (F1) and P8's conflict with spec-set timings (F2). F3 to F5 are small fixes; F6 to F8 are informational. Until F1 and F2 are fixed, both files stay UNCHECKED for the edited lines.
