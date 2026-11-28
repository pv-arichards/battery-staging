# Independent check: intuitive-design.md and interaction-design.md

Date: 2026-11-02. Read-only check (no git, `sq-private/` not opened). Only this receipt was written.
Files checked (under `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/workspace/research/`):
- `intuitive-design.md` with record folder `2026-11-01-what-makes-an-interface-feel-intuitive-t/`
- `interaction-design.md` with record folder `2026-11-01-what-is-interaction-design-what-are-its-/`

Scripts used (scratch, not in the repo): `/private/tmp/claude-501/chk/{q,exact,inl,u,live,g}.py`.

## Verdict per item

| # | Item | Result | Evidence |
|---|---|---|---|
| 1a | Every record quote appears in its saved source | PASS | 67 quotes (intuitive) + 86 quotes (interaction) = 153. Normalized match 0 misses; punctuation-strict match 0 misses. All saved-file sha256 values match `sources.json`. |
| 1b | Quoted words inside the two summary files appear in saved sources | PASS | Script `inl.py`: every phrase presented as a source quote matched. The misses are the author's own question wording and check wording (for example "what needs me", "Are you sure?" was a match; "move to..." is a UI label), not source quotes. |
| 1c | Every cited URL was saved in its record | PASS with 1 defect | intuitive: all 24 cited URLs are in `sources.json`. interaction: 15 of 20 match; the 5 Apple pages were cited without `.md` but saved as `.md`. See P7. |
| 1d | Each claim's wording is supported by the quote it cites | FAIL (minor, 6 defects) | See P1 to P6 below. |
| 2 | Author's inference labeled, not stated as fact | FAIL (minor, 5 defects) | See P2, P8 to P11 below. The big items are labeled correctly (working definition, difference from interaction design, all "Check" lines, UNKNOWN list). |
| 3a | Subjects kept separate in definition | PASS | Each file has its own section 3 and they agree: interaction design is the work, intuitive is a person's verdict set by the knowledge gap. |
| 3b | No overlapping principles | FAIL (minor) | See P12. |
| 3c | Neither drifts into accessibility | PASS (advisory) | `grep` for accessib/a11y/screen reader: only the two disclosures "Accessibility was not researched / is left out". No accessibility sources or WCAG material. Advisory: interaction P4 (focus state), P5 ("without a mouse") and P15 ("arrow keys") are keyboard/input-device items next to accessibility; the sources (NN/g button states, MDN, NN/g drag-drop) frame them as usability, so no change required. |
| 4 | Each home-screen check follows from its principle | PASS with 3 notes | Walked all 18 + 20. Every check tests what its principle says. Notes: P13 (check uses an unsourced premise), P14 (see below), P15 (see below). |
| 5 | At least 10 cited URLs opened live, quote on page | PASS | 44 live fetches (43 distinct addresses), every one HTTP 200, 153 of 153 record quotes present on the live page. List below. |

## Live check (item 5)

Fetched with `urllib` (Safari user-agent), tags stripped, same matching as the saved copies. All 44 returned 200 and 100 percent of their quotes.

intuitive record: articles.uie.com/design_intuitive (10/10), nngroup mental-models (7/7), ten-usability-heuristics (10/10), asktog 006intuitvsfamiliar (4/4), technologyreview 513061 (3/3), nngroup usability-101 (3/3), lawsofux jakobs-law (2/2), nngroup end-of-web-design (2/2), jnd.org signifiers-not-affordances (2/2), flat-ui (4/4), user-mistakes (4/4), clickable-elements (2/2), find-navigation-desktop-not-hamburger (2/2), recognition-and-recall (2/2), dl.gi.de Blackler (1/1), springer Naumann (1/1), progressive-disclosure (1/1), information-scent (1/1), visual-hierarchy (1/1), aesthetic-usability (1/1), 5-users (1/1), interaction-cost (1/1), ixdf topics (1/1), ixdf article (1/1).

interaction record: interaction-design.org topics (4/4), ten-usability-heuristics (5/5), response-times (5/5), animation-duration (7/7), drag-drop (12/12), Apple feedback.md (5/5), motion.md (5/5), drag-and-drop.md (6/6), gestures.md (5/5), undo-and-redo.md (4/4), progress-indicators (4/4), error-message-guidelines (2/2), microinteractions (1/1), confirmation-dialog (3/3), jnd.org gestural-interfaces (5/5), two-ux-gulfs (3/3), button-states (6/6), match-system-real-world (1/1), MDN :hover (1/1), fresh-vs-familiar (2/2).

## Problems and fixes

Citation or wording problems (item 1d)

- **P1. intuitive-design.md section 1, Pavlus/Raskin.** It says "John Pavlus, citing Jef Raskin: 'No technology is intuitive...'". In the saved page (S5) that sentence is Pavlus's own words. Raskin is introduced after it ("Jef Raskin ... made the same claim") and his 1994 words are a different quote that is not in the record. Fix: "John Pavlus: '...'. He says Raskin made the same claim in 1994." Or add Raskin's quote to the record as its own Q.
- **P2. intuitive-design.md principle 16, "Designers' models are richer than users'."** No such statement in S2 or S11 (search for richer/more complex/more detailed: 0 hits). Q14 says only that designers' and users' models differ. Fix: "Designers' and users' models differ (Q14)", or label the word "richer" [Inference].
- **P3. intuitive-design.md principle 14.** The sentence "Mistakes are conscious errors from a mismatch between the user's model and the design" is Q23, from the ten-heuristics page (heuristic 5), but only the user-mistakes URL is cited. The user-mistakes page says "prevent such mismatches between the user's expectations and the interface", close but not the same wording. Fix: add https://www.nngroup.com/articles/ten-usability-heuristics/ (heuristic 5) to principle 14.
- **P4. intuitive-design.md principle 13.** "users do not read manuals (C32)" comes from Q36 on the usability-101 page; principle 13 does not cite that URL (it appears only under principle 15). "or tour" is unsourced. Fix: add the usability-101 URL to principle 13; drop "or tour" or mark it as yours.
- **P5. intuitive-design.md section 1, research definition (C7).** Q58 (Blackler and Hurtienne) supports "non-conscious use of prior knowledge". Q59 (Naumann abstract) only lists it as one aspect under discussion; it is not a definition. Fix: attribute the definition to Blackler and Hurtienne, and say Naumann et al. discuss the same idea.
- **P6. interaction-design.md section 1.** The list "visibility, feedback, consistency, ... scalability and reliability" is cited to Q68, which is only the lead-in sentence. The list is on the saved page (S18) but not in the record's quotes. Also "part of UX design" (C2) is on the saved S1 page ("essential part of UX design") but not in a saved quote; the file discloses this. Fix: add those two passages to the record as quotes so the record can prove them.

Citation form

- **P7. interaction-design.md Apple links.** Cited as `.../feedback`, `/motion`, `/drag-and-drop`, `/gestures`, `/undo-and-redo`; the saved and quoted pages are the `.md` versions. The un-suffixed URLs return a JavaScript shell (200 but the quote is not in the raw page; checked on feedback). Fix: cite the `.md` URLs.

Inference or stronger-than-source wording (item 2)

- **P8. interaction-design.md P3.** "an interruption only for what would cause loss" is stronger than Q34/Q35 (match the weight; warn when unexpected, irreversible loss). "Only" is yours. Fix: drop "only" or label [Inference].
- **P9. interaction-design.md P13.** "Three moments: grabbed, hovering, dropped" is a regrouping. The source (Q25) names two kinds of feedback (grabbed, and a preview before the drop); Apple adds failed drops (Q47). Fix: label the three-moment framing [Inference].
- **P10. interaction-design.md P10 and P16.** "Never make people wait" (Apple: "As much as possible") and "never as the only way" (Apple Q53: shortcut gestures supplement, not replace) are stronger than the sources. Fix: use the sources' words or label [Inference].
- **P11. intuitive-design.md principle 3, and interaction-design.md P20.** Jakob's Law evidence is about websites; the file says "tools". P20 says microinteractions "are where this happens", but Q64 only defines the term. Fix: say "websites" (as section 4 already admits) and label the P20 link [Inference].

Separation (item 3b)

- **P12. Overlap between the files.** intuitive principle 9 (status and feedback, heuristic 1) duplicates interaction P1; intuitive principle 14 (preview, back out) overlaps interaction P17 and P18 (undo, confirmation); interaction P20 (gulfs and signifiers) is close to intuitive principle 5. Both files cite the same heuristics page for these. Fix: in each file keep the principle where it belongs (feedback, undo, confirmation in interaction-design.md; signifiers, gulfs, familiarity in intuitive-design.md) and in the other leave a one-line pointer; or state in each section 3 that these three pairs overlap by design.

Home-screen checks (item 4)

- **P13. interaction-design.md "Home screen parts: draggable widget dashboard, orbit page menu, Zen mode, Refresh button".** The list has no source. SPEC.md describes a movable dock that opens widgets (lines 108 to 109), Zen mode, the orbit menu, and Refresh living inside the Advisory brief (line 174), not a standalone button. Fix: cite the SPEC lines, and adjust the wording so the checks are run against the real parts.
- **P14. interaction-design.md P18 check, "Does Refresh (harmless) ask for confirmation? It should not."** `AGENTS.md` line 81 says a real refresh "costs money". Cost cannot be undone, and Apple's rule (Q35) is to warn before unexpected, irreversible loss. "Harmless" is therefore an unchecked assumption (and a decision that belongs to Jackson). Fix: replace with a question for Jackson: should Refresh ask first because it costs money? Options: no confirmation / confirm each time / confirm only if the last refresh was recent. Default: no confirmation, since a Refresh is a deliberate click.
- **P15. intuitive-design.md principle 16 check.** One tester (Jackson, who commissioned the design) is used; Q64 says up to about 5 users and many small tests. The check still follows from the principle but its strength is limited. Fix: add "one person is a start, not a pass" to the check.

Header wording

- **P16. Both files' headers vs their last sections.** interaction-design.md says "checked PASS" in the line 3 header, and both files say in section 4/5 that no independent reviewer has checked them (UNCHECKED). The "pass" is the record's own script. Fix: write "citation script passes; independent check: this receipt" and update once P1 to P15 are fixed.

## What was good

- 153 of 153 record quotes exact (punctuation-strict), on the saved copy and on the live page.
- Inference is labeled for the working definition, the difference from interaction design, every check line, and the UNKNOWN items (Material, Cooper, Moggridge, Norman's book, Raskin original), with blocked pages disclosed.
- Counter-sources are present in both files (Raskin/Tognazzini/Pavlus on the word; drag-drop downsides, gestures, 2010 age, numbers-not-laws on the other).
- Intuitive file uses 18 principles and interaction file 20, within the stated 10 to 20.

## Questions for you

1. Should Refresh ask before running because a real refresh costs money (P14)? Options: no confirmation / confirm each time / confirm only after a recent refresh. Suggested default: no confirmation.
2. Fix P1 to P13 and P15 to P16 now? Options: yes, all / only wording defects (P1 to P11) / you pick. Suggested default: yes, all; a separate reviewer then rechecks.
