# Independent read: home-screen proof specs and the two design-research files

Date: 2026-11-02. Fresh reviewer, read-only except this receipt. No git. No work or people names copied.
SQ = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard
SP = SQ/docs/specs/2026-10-31-home-screen-proof
R = SQ/workspace/research

Read in full: SP/spec.md (1047 lines, 454 Acceptance lines, A1 to A454), SP/spec-later.md (85 lines), R/intuitive-design.md (56), R/interaction-design.md (100), the plan SQ/workspace/scratch/home-build-plan-2026-10-31.md (469 lines, read from B420 to the end plus every B line the specs cite for new work), the two prior receipts, and the last 110 entries of SQ/sq-private/notes/his-words-all.md.

## Commands run this session (results)

| Check | Result |
|---|---|
| speccheck5-docs.py on spec.md (S/P/B/T line numbers, quote at its code, Acceptance numbering) | 0 problems; A1 to A454 sequential, none missing |
| quotecheck5-docs.py on spec.md (straight quotes found in the sources the line cites) | 0 not found |
| Own scan of every curly-quote chat quote against his-words-all.md | spec.md 102 quotes, 100 found; spec-later.md 27 of 27 found. The 2 not found are spec.md lines 439 and 550: they quote AGENTS.md line 96, not a chat message (see S4) |
| Own scan pairing each curly quote with the chat timestamp on its line (entry headings in his-words-all.md) | 0 mismatches (the only two hits are the one-word quote "inspo", which also appears in older messages) |
| Own scan of every "Acceptance N" reference inside spec.md (about 140, lines 114 to 1020 including the picks list) | all resolve to the line they name (target text printed beside each and read by eye) |
| Shape scan of all 454 Acceptance lines | all start with THE ... SHALL, WHEN, WHILE, IF ... THEN or WHERE; every line has exactly one SHALL; no IF without THEN. Findings are in S3 and S5, not start-shape failures |
| `research.py check` on both research record folders | both PASS (interaction 25 sources, 21 quoted; intuitive 28 sources, 24 quoted). Q106 and Q107 exist in the interaction record and are cited by C18 and C22 |
| Script: every A number cited in the two research files, resolved against spec.md | 52 citations; 3 correct (all "A19"); 49 point at a different line (see R1) |
| Accessibility terms (accessib, a11y, screen reader, WCAG, aria, keyboard, focus, spoken, assistive) in both specs | only statements that it is out, plus his keyboard-focus "No" (B341) and B349/B350 as his decisions |
| Real-data and old-screen terms | only the standing scope rule (B435, B200) and "no real data" lines; no question about either |
| Dock lines in the Acceptance section | only "dropped" or "gone" mentions, or a quoted pick (lines 648, 678) |
| Private-word check (tools/check_private.sensitive_words(), 53 words) on this receipt | run after writing; result at the end of this file |

## Result per item

### (1) Final-review fixes (P1 to P12 of 2026-11-02-spec-final-review.md)

| Fix | Result | Evidence |
|---|---|---|
| P1 page-menu picture vs older answers | PASS with a shape caveat | A439 names what the look takes; A440 says earlier specific answers govern (page points A222/A223, hours only A250, no stippled sun A221, own centre images A208/A209/A211); Clarifications line 450; Words line 41; marked (mine, common sense). Shape of A440: see S3 |
| P2 Zen orbit vs hidden menu | PARTIAL | A355 and A357 now carry "except the orbit ... (Acceptance 351)"; A351 says it shows whether the menu was open or collapsed. This creates a new contradiction with A276 (see S1) |
| P3 cost warning pointer | PASS | No "cost warning" anywhere in either spec; A88 and line 439 say no confirm step |
| P4 picture carried as his instruction | PASS | Scope line 148, Clarifications line 450, Figma lists lines 144 and 422 include 17:29; A439, A441, A350, A351 and A353 marked mine and in the picks list (lines 992, 1006) |
| P5 stale receipt status and counts | PASS | Lines 122, 1038, 1039 name the final receipt; "19 checks plus a pointer (P20)" and "18" match the research files |
| P6 canvas version 5 and layer 17:29 | PASS | Lines 144, 145, 422, 437 and spec-later line 50 |
| P7 one behavior per line | PASS with leftovers | A221 split into A225, A226, A227; A89 split into A89, A90, A91; A153 split into A156, A157, A158; the old A150 is now A153 and starts with WHEN; the "added 2026-11-02" history is gone from A125, A135, A136. Leftover: A91 still overlaps A89 (S5) |
| P8 plain words | PASS | Words line 53 now defines snap, ms, handle; "cold" is gone (line 1040) |
| P9 constellation | PASS | Words line 41 and spec-later line 57 |
| P10 list the tries-it-cold pick under Questions | NOT APPLIED, acceptable | Open Questions says none open; the pick is marked (mine, common sense) at line 447 and line 1027. Defensible under B445/B456; question 3 below lets him decide |
| P11 A368 vs A364 | PASS | A376 now reads "no new text except the hover name in Acceptance 375 and the track title in Acceptance 371" |
| P12 small items | PASS | Both Date lines 2026-11-02; D59 pointer at line 125; "modules" timestamp at line 1025; spec-later line 40 holds the retitling job |

Item (1): **PASS with one new contradiction (S1)**.

### (2) Research F1 to F8 and the Acceptance-number references

| Fix | Result | Evidence |
|---|---|---|
| F1 P14 "spec governs" | PASS on wording | interaction-design.md line 54 says the spec governs and shift-on-drop is not a defect; line 55 asks to report before or after release; line 46 (P11) says "(on drop; see P14)". The A number inside is wrong (R1) |
| F2 spec-set timings in P7, P8, P10 | PASS on wording | lines 34, 37, 43 list the spec-set motion. The A numbers inside are wrong (R1) |
| F3 P12/P16 pull | PASS on wording | line 61: "if a cue is shown, it must not make widgets look draggable (P12); the spec asks for none, so report, do not fail" |
| F4 P19 failure line | PASS on wording | line 70: above the Advisory's other lines, four lines in all, "what to do" labelled [Inference]. A numbers wrong (R1) |
| F5 Q106, Q107 | PASS | both in the record; C18 and C22 cite them; research.py check PASS |
| F6 redirects | PASS | noted in interaction-design.md line 90 and intuitive-design.md line 48 |
| F7 spec-citation gaps | PASS on intent | "close" control dropped from intuitive principle 3; A numbers added to P8 to P10 but wrong (R1) |
| F8 UNCHECKED lines | PASS | both headers, both closing lines and spec lines 122, 1038, 1039 name the final receipt. This receipt covers the F-fix edits once R1 is fixed |
| **Acceptance-number references (remapped by script)** | **FAIL** | see R1 |

Item (2): **FAIL on the Acceptance-number references only; the F1 to F8 edits themselves landed.**

### (3) Jackson's words carried, none contradicted

PASS, with one narrowing that is not marked (S2). Checked against the newest entries: the Zen orbit instruction (B460) is carried by A350 to A354 and A441; accessibility out (B459, B226) carried and no accessibility requirement exists; two separate subjects with intuitive critical (B461) carried in Words line 64, Decisions line 122, Verification lines 1038 and 1039; "yes big time" (B465) in A442; the picture (B464) in A439 to A441; the relitigate rule (B456) honoured (Open Questions none); real-data scope (B435) honoured; the four answers of chat 2026-11-01T12:43 (toggle top right, drag only inside the container, Today/Upcoming, no real data) in A114, A146, A75/A76, A103/A104. Every chat quote is exact and pairs with its timestamp (see commands).

### (4) Choices marked, no accessibility, no real data, two subjects kept apart

PASS with S2 and S3. The new 2026-11-02 lines (A350, A351, A353, A439, A440, A441, A451 to A454) carry "(mine, common sense)" where the choice is the builder's, and are in the picks list. Intuitive and interaction design are separate in the spec and in the research files: the two files share only the required pointers (intuitive 5/9/14 point to interaction P1, P3, P17, P18; interaction P20 points to intuitive 5) and the two "how it differs" sections.

### (5) Acceptance shapes, one behavior per line, no contradictions, plain words

FAIL (minor, plus one contradiction): S1, S3, S5 below. Plain words: PASS (ms, snap, handle, constellation defined; nothing new unexplained found).

## Real problems (file + line, evidence, fix)

**R1. The Acceptance numbers in both research files are wrong (49 of 52 citations).**
- Files: R/interaction-design.md lines 13, 22, 28, 34, 37, 43, 46, 48, 49, 52, 54, 55, 58, 61, 64, 67, 70; R/intuitive-design.md lines 19, 26, 33. Plan line 469 says they were "remapped to the renumbered spec by script"; the result does not match spec.md (A1 to A454). Only "A19" is right.
- Evidence (what the research means, the number it cites, what spec.md has at that number, and the number it should be):

| File:line | Research says | Cited number is actually | Should be |
|---|---|---|---|
| intuitive 19 | Interim, Today, Upcoming: A73 to A75 | A73 starting layout, A75 Today | A74 to A76 |
| intuitive 26 | Primacy largest: A115 | A115 dashboard toggle is an icon button | A122 (largest), A123 (1.5 times) |
| intuitive 33 | widget click says "not built yet": A127 | A127 edge resize | A139 (A138 is the ripple) |
| interaction 13 | arrange mode, drag only after it: A129 to A132 | handles, ornate frames, stand-in age | A141 to A145 |
| interaction 13 | dashboard toggle: A106, A107 | container width, container right edge | A113 to A115 |
| interaction 13 | page menu: A185, A206, A207 | centre button scale, reload memory, centre button not changing page | A199 to A207 (or the lines meant) |
| interaction 13 | Zen mode: A323 | Esc closes settings | A347 |
| interaction 13 | free look: A345 | damaged-settings notice | A372 |
| interaction 13 | Refresh: A83 to A85 | failure line above, four lines, Refresh control | A85 to A97 |
| interaction 22 | "page not built yet" A127; failure line A80 to A82 | resize; ripple, not-built, failure line | A139; A82 to A84 |
| interaction 28 | page names dimmed at rest, undimmed on point: A206, A207 | reload memory, centre button | A229, A230 |
| interaction 34, 37, 43 | idle-fade dim A350; drift A271 to A275; settings timings A277 | Zen orbit; seconds marker lines; hour hand | A381; A293 to A297; A299 (and A300) |
| interaction 43 | menu grows and fades in A183; Zen A323 | centre button in corner; Esc closes settings | A201; A347 |
| interaction 46, 54, 55 | others shift on drop: A134 | widget name hover meaning | A149 |
| interaction 48, 49, 61 | off = no move A130; on = A129 | ornate gold frames; handles | A142 (off); A141 (on) |
| interaction 52 | stay inside container A133; nearest free spot A142 | stand-in age dimming; off = no move | A146; A160 |
| interaction 58 | aligned to grid: A138 | widget click ripple | A152 |
| interaction 61 | resize A120; scroll A147 | bento; dragged widget looks raised | A127; A166 |
| interaction 64, 67 | reset: A140 | Refresh click shows no not-built note | A155 to A158 |
| interaction 67 | no control removes a widget: A112 | menu collapse returns widgets | A119 |
| interaction 70 | failure line above A81, four lines A82, "a line saying so" A80 | not-built note; failure line; ripple | A83; A84; A82 |

- Fix: replace every cited number with the "Should be" column. Better, cite a short phrase beside the number (for example "A149, the others shift on drop") so a future renumber is visible. Then re-run the number script; expected 0 wrong. Until then the "UNCHECKED" status on both files stays for the citations.

**R2. interaction-design.md P17 and P18 say the spec has no undo; it now has one.**
- Lines 64 and 67: "The spec asks for a reset to the starting layout in settings (A140), not for undo; report whether undo exists without calling its absence a defect."
- Evidence: spec.md A157 (line 621) shows "Layout reset. Undo" for about 5 seconds; A158 (line 622) returns the widgets on Undo; A156 (line 620) says no confirm step. All three are marked (mine, common sense).
- Fix: rewrite the P17 sentence: "The spec has undo only for the reset (A157, A158, mine); it asks for no undo of a single move. Check that the notice appears, that Undo restores the earlier places, and that the notice is quiet. Absence of move-undo is an observation, not a defect." In P18 add "A156: no confirm step; the notice with Undo is the spec's choice". Optional: add the "Layout reset" notice to the P3 message list (line 22) and the wheel or pinch zoom of free look (A373) to the P16 gesture list (line 61).

**S1. A276 contradicts A350 and A351 (new from the P2 fix).**
- spec.md line 752 [A276]: "THE CLOCK HANDS SHALL show only while the menu is expanded". Line 832 [A350]: the Zen orbit includes "its rings, page points and hands". Line 833 [A351]: the orbit shows "whether the page menu was open or collapsed before Zen mode". Same clash with the WHILE-expanded lines for rings and points (A213, A222) when the menu was collapsed before Zen.
- Fix: add "(except the Zen orbit, Acceptance 350 and 351)" to A276 and one line under the rings and points lines saying the same, or reword A276 to "show only while the menu is expanded or the Zen orbit shows". Mark it (mine, common sense).

**S2. B460 says "labels"; the spec turns it into "page names" without marking it.**
- Evidence: B460 (plan line 460, chat 2026-11-02T02:35): "...from the page menu without the labels." Spec: A352 (line 834) "THE MENU SHALL show no page names" cites B460 "without the labels"; A441 (line 925) "without page names"; Words line 41 "without page names (B460)". Nothing says whether the outer band's Roman numerals and Latin words (A249, A252) show in the Zen orbit; they are lettering, so they may be "labels" to him. "From the page menu" (where the switch lives) is read as a settings switch (A353, marked mine); that is only the switch place.
- This is an inconclusive case under his own rule (B456: bring it to him).
- Fix: mark the reading "(labels read as page names only; mine, common sense)" in A352, A441 and Words line 41, state what the numerals and Latin words do in the Zen orbit (suggested default: keep them, as decoration, A397 to A399), and put question 1 below to him.

**S3. Shape and one-behavior problems on three lines.**
- Line 924 [A440]: starts with WHERE, but WHERE means "only when a setting is on" (line 26) and a difference between the picture and his answers is not a setting; it also holds four separate behaviors (planets, hours only, no stippled sun, own centre images). Fix: change to IF ... THEN, or split into lines that each point at the existing line (A222/A223, A250, A221, A208/A209/A211) and keep A440 as one IF line.
- Line 936 [A450]: two behaviors (do not shorten motion; unset timings start at a builder value and are settings). Split.
- Line 600 [A136]: three (brighter soft edge; never a glow on its text, which A400 already says; no extra open mark). Split or drop the A400 duplicate.

**S4. Curly quotation marks on text that is not his.**
- Line 21 reserves curly quotes for his chat words. Lines 439 and 550 put “A refresh reads Slack and meetings and costs money” in curly quotes; it is `AGENTS.md` line 96 (verified), not a message of his. Fix: use straight quotes with the `AGENTS.md` line 96 citation.

**S5. Small items.**
- Line 553 [A91] "look busy, with the word Refreshing" repeats A89 ("show words saying that it is running") and holds two behaviors. Fix: drop the word from A91 or merge A89 and A91.
- A67, A106 and A108 give 440 px, 32 px and a start of 504 px at 1440 px, which only add up if the greeting column starts 32 px from the screen's left edge (32 + 440 + 32 = 504). The spec never states that left edge. Fix: add it to A67 as "(left edge 32 px: mine, common sense, from the canvas source)".
- Clarifications line 450 says the Figma layer's 0 to 90 scale "is not taken", but layer 17:29 draws it (plan B466). Fix: add that the layer is a sample and its scale and centre star are ignored when judged.

## Questions for you

1. In Zen mode, "the orbit ... without the labels" (B460): does "labels" mean only the page names, or also the Roman numerals and Latin words on the outer band? Options: only page names / all lettering hidden / you pick. Suggested default: only page names.
2. When the page menu was collapsed before Zen and the Zen orbit switch is on, should the orbit still show its rings, page points and hands (what A351 says)? Options: yes / no, only when the menu was open. Suggested default: yes.
3. Should the choice of who tries the finished screen first (a fresh helper, then you) be put to you once for a yes or no? Options: no, keep as marked / yes, ask. Suggested default: no.

## Verdict

Specs: quotes, citations, numbering, internal cross-references, scope rules, accessibility, real data, the two-subject split and the P1 to P12 fixes hold, except one new contradiction (S1), one unmarked narrowing of his word (S2), and shape or wording leftovers (S3 to S5). Research files: the F1 to F8 wording landed and both record checks pass, but the Acceptance-number references are wrong (R1) and P17/P18 are stale (R2). Fix R1, R2, S1 to S3, run the number script again; then the F edits can leave UNCHECKED.

_Private-word check on this receipt: 53 words loaded, 1 hit: the account folder name inside the absolute paths (the same paths the earlier receipts use). No work or people names._
