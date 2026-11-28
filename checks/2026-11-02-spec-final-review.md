# Final review: home-screen proof specs (spec.md and spec-later.md)

Date: 2026-11-02. Independent reviewer, read-only except this receipt. No git. No work or people names copied (private-word check run; words not printed).
SQ = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard
Read in full: SQ/docs/specs/2026-10-31-home-screen-proof/spec.md (1032 lines, 445 Acceptance lines) and spec-later.md (84 lines); the plan record SQ/workspace/scratch/home-build-plan-2026-10-31.md (468 lines); the checklist spec-r2-review-checklist.md (Parts A, B, C). Searched SQ/sq-private/notes/his-words-all.md for every chat quote and its timestamp. Also read the page-menu reference picture, the research receipts, the design-review sort and the two research files' headers.

## Commands run this session (results)

| Check | Result |
|---|---|
| speccheck5-docs.py (S/P/B/T line numbers, quote at its code, Acceptance numbering) on spec.md | 0 problems; numbering A1 to A445 sequential |
| quotecheck5-docs.py (every straight quote found in the sources its line cites) on spec.md | 0 not found |
| Same two scripts pointed at spec-later.md | 0 problems, 0 not found |
| Own scan of every curly-quote chat quote (spec.md 93, spec-later.md 29) against his-words-all.md | 122 of 122 found, exact after quote-mark normalising |
| Own scan pairing each chat quote with the timestamps on its line | All pair correctly. 5 first-pass "mismatches" were my scan binding the timestamp that follows a quote to the one before it; checked by hand, all correct (spec.md 88, 431, 434; spec-later.md 80) |
| Private-word check (tools/check_private.sensitive_words(), 53 words loaded) on both specs | 0 hits |
| Shape check (five shapes) on all 445 Acceptance lines | 438 pass; 7 failed my pattern only because of commas inside the trigger (A77, A135, A136, A142, A442, A443, A444), all correct by eye; A150 is a WHILE plus WHEN mix (see P7) |
| Every "Acceptance N" cross-reference (about 150) resolved to the line it names | All resolve correctly |
| Accessibility terms (accessib, a11y, screen reader, WCAG, aria, keyboard, focus, spoken) in both specs | Only statements that it is out; no accessibility requirement |
| Real-data and old-screen terms | Only the standing scope rule and "no real data" lines; no question about either |
| Dock lines | Every remaining mention says dropped or gone |
| "keep these as custom options" list (B258, B259, B263, B296, B305, B348) | All become settings (A239, A248, A298, A268, A176, A407); B306 and B307 correctly in the later spec |
| Quotes not in his-words-all.md | "use this as inspo for the page menu" (B464) and "yes big time" (B465) are not in that file (its last message is 2026-11-02T02:36). Both are in this session's transcript file d251fa6f-a5c1-41e6-8499-a71272d3b513.jsonl and in the plan (B464, B465). Fine |

## Result per checklist item and part

**Part A: answers carried in**
| # | Item | Result |
|---|---|---|
| 1 | Every answer reflected | FAIL (minor): B464 has no Scope or Clarifications entry; B466 and B468 not carried (P4, P6) |
| 2 | No dock lines except as dropped | PASS |
| 3 | Toggle top right, arrange mode, drag only inside the container, Today/Upcoming wording, gold plus one warning colour, UI-only scope | PASS (A112, A138 to A143, A75 and A76, A397 and A398, A101 and A102) |
| 4 | "Keep as custom options" become settings with the round-2 start | PASS |
| 5 | "Decide when you see it" items name a sample or the checkpoint | PASS (spot-checked 40) |
Part A: **FAIL (minor)**

**Part B: nothing invented**
| # | Item | Result |
|---|---|---|
| 6 | Quotes exact and at their cited line | PASS (all scripts 0) |
| 7 | Every non-Jackson choice marked (mine) | FAIL (minor): P3, P4 |
| 8 | No line asks what the record answers | PASS with one caution (P10) |
| 9 | No line asks about real data or old screens | PASS |
Part B: **FAIL (minor)**

**Part C: form and words**
| # | Item | Result |
|---|---|---|
| 10 | Five shapes, numbering sequential, one behavior per line | FAIL (minor): P7 |
| 11 | Plain words, terms explained in the sentence | FAIL (minor): P8 |
| 12 | No work names | PASS |
| 13 | No contradictions between sections or between the two specs | FAIL: P1, P2, P3, P5, P6, P11 |
Part C: **FAIL**

Requested extra checks: accessibility out **PASS**; no real data **PASS**; intuitive design and interaction design as two separate subjects **PASS** (Words line 64; Decisions line 122; Verification record lines 1023 and 1024 are separate; Scope line 148 repeats his words; the walk-through, check 16 and 17 names match the research file: check 16 is "Test with people who did not build it", 17 is "Do not take good looks for proof"); quality bar, container look, header hover names, zen accent quotes exact and correctly dated **PASS**.

## Real problems (spec line + text, evidence, fix)

**P1. The page-menu reference picture clashes with older answers, and nothing says which wins (contradiction; his own rule is to bring a conflict to him).**
- spec.md line 911 [A431]: the menu takes its look from a picture with "numbered scales ... small gold planets on the rings, constellation lines" and a "star at the centre". Line 912 [A432] extends it to the Zen orbit.
- Evidence: I opened design/source/ref-page-menu-2026-11-02.webp: it does show two gold planets on the rings, numbered scales, a star in a dark centre circle, constellation lines. Older picks: A219 (line 685) "THE MENU SHALL not draw planet pictures for the pages" from S131 "dont include other planet images"; A244 (line 714) "no minute numerals" from B291 "None, only the hours I to XII"; A217 (line 683) no stippled sun; the centre button art is his own images later (S126, B242). Plan line B466 says the Figma layer 17:29 added a numbered outer scale (0 to 90). His rule, chat 2026-11-02T01:38: if inconclusive or conflicting, bring it up. Line 450 says "None open".
- Fix: in A431 add a plain line naming what is taken from the picture (hairline rings, dense radial lines, flower-of-life band, constellation lines, dotted arcs) and what stays as he already decided (no planet pictures, hours only, centre button art his own), marked (mine, common sense); and put the planets, numbered scale and centre star to him in "Questions for you" (default: not taken, because his earlier answers are specific and "inspo" is not an instruction to copy).

**P2. Zen mode: A348 says the open menu is hidden; A344 and A432 say the menu's orbit shows (contradiction and gap).**
- spec.md line 826 [A348] "THE HOME SCREEN SHALL hide any open page menu and dashboard"; line 822 [A344] shows "the page menu's orbit (its rings, page points and hands)" when the switch is on. Only A341 (line 819) carries the "except where the Zen switches below apply" wording; A348 and A350 (line 828) do not.
- Gap: nothing says whether the orbit shows when the menu was collapsed before Zen, or whether the hands show. A342 handles only the centre button and time.
- Fix: add "except the orbit while the Zen orbit switch is on" to A348 and A350, and one line saying the orbit shows whether the menu was open or collapsed (mine, common sense), or ask him.

**P3. A87 points to a cost warning "in the later spec" that the later spec does not hold, and it is not marked as a pick of the builder.**
- spec.md line 545 [A87] "the cost warning waits for the real refresh, in the later spec"; line 438 repeats it. grep for cost, warning, confirm, real refresh in spec-later.md: no hits. The cost warning came from the research reviews, not from his words (his words: B164 "Pretend only").
- Fix: either add a line to spec-later.md Scope ("A cost warning before a real refresh runs: from the design review, mine, common sense; a real refresh costs money, AGENTS.md section Before you start") or drop the clause from A87 and line 438.

**P4. The reference picture and its extension are not carried as his instruction, and parts are unmarked builder choices.**
- B464 appears only in A431 and A432 (grep): no Scope "In" bullet, no Clarifications row, no entry in the Figma samples line 144 or the Figma list at line 421, although B466 records a new Figma layer (17:29) for it.
- Unmarked builder choices: A431's description of the picture is read by the builder (B464 says "read from the picture"); A432 "take the same look" for the Zen orbit goes beyond "for the page menu"; A344 defines the orbit as "its rings, page points and hands: the constellation" (B460 says only "the orbit ... without the labels"). None carries (mine, common sense); none is in the "My common-sense picks" list (lines 929 to 1012).
- Fix: add the Scope bullet and a Clarifications row quoting B464 and B466; mark the description, the Zen extension and the orbit's contents (mine, common sense) and add them to the picks list.

**P5. The research-receipt status is stale and the interaction check count is off.**
- spec.md lines 122, 1023, 1024 say the research files stay UNCHECKED "until the receipt 2026-11-02-design-research-check.md passes; that receipt exists and lists defects still open". Newer receipts exist: ...-recheck.md and ...-final.md. The final one says R1 to R11 passed and F1 to F8 were found; the files now say the F fixes are UNCHECKED until another reviewer leaves a receipt.
- Counts: spec says 20 interaction-design checks (lines 122, 1024). interaction-design.md line 11 and line 100 say 19 checks (P1 to P19) plus P20 as a pointer; the final receipt agrees. Intuitive 18 is correct (18 "Check:" lines).
- Fix: name the final receipt as the latest and say a reviewer receipt for the F fixes is still needed; change "20" to "19 (plus one pointer)".

**P6. The plan records two later events the spec does not carry; one spec sentence is now untrue.**
- B468: Claude Design canvas version 5 follows the spec (Zen leaves only by the faint button, 35%, and so on). spec.md line 145 and spec-later.md line 49 still speak of version 4; line 436 says a canvas that "leaves Zen on any click is a sample", which no longer describes version 5.
- B466: the Figma reference-look layer 17:29 is missing from lines 144 and 421.
- Fix: update lines 145, 436 and 421 and the later-spec line 49 to name version 5 and the 17:29 layer.

**P7. One behavior per line and shape (Part C item 10).**
- Line 687 [A221] has two SHALLs: the clicked point glides, and the old-current and previous points glide too, plus a snap-at-zero clause. Split into three lines.
- Line 547 [A89]: "ignore further presses and look busy, with the word Refreshing" is two behaviors. Split.
- Line 613 [A153]: puts the widgets back and shows a notice. Split.
- Line 610 [A150]: opens with WHILE ... , WHEN ..., which is not one of the five shapes. Rewrite as WHEN Jackson drops a widget while the page menu is open, THE WIDGET SHALL snap ... (IF ... THEN is also acceptable).
- Mild: A77 (line 535) and A132 (line 592) show a meaning "and keep the heading", the second part being a constraint; A125, A135 and A136 carry edit-history text ("added 2026-11-02") inside the requirement; move the history to Clarifications.

**P8. Plain words (Part C item 11).** Unexplained in the Words section: "ms" (milliseconds; lines 687, 691, 830, 925, 926, 1002, 1004); "handles" (the small grips on a widget's edge; lines 587, 996); "snap" and "snapping" for dropped widgets (A150, lines 610, 999; only "snap back" is defined, line 53); "tries ... cold" (line 1025; the sentence explains it, but the word is slang). Fix: add three Words entries (ms, handle, snap) in one sentence each.

**P9. The word "constellation" has two meanings across the two specs.** B460 uses it for the orbit of the page menu; spec-later.md line 56 (chat 2026-10-30T06:54) uses it for connections between things, a later feature; D60 (cited at A12 and line 130) says the app draws constellations. A431 mentions "constellation lines" as a look. Fix: one Words entry: in this spec, constellation in Zen means the orbit (B460); the connection constellations stay later (spec-later.md line 56).

**P10. Caution: Clarifications line 446 resolves the one item the sort marked "only he can answer".** The design-review sort (workspace/scratch/design-review-questions-2026-11-02.md, section 3, Q1) lists who tries the finished screen cold as the only ASK item; the spec answers it with the suggested default and marks it (mine, common sense), line 1025. That follows the spec's own B445 mechanism, but AGENTS.md says a pick marked as the builder's is a placeholder to put to Jackson. Fix: keep the pick, and also list it once under "Questions for you" with default b.

**P11. A368 and A364 read against each other.** Line 846 [A368] ends "and Zen mode shows no other new text"; line 842 [A364] shows the track title on the music bar in Zen mode. Fix: change A368 to "no other new text except the music bar's track title (A364)".

**P12. Small items.**
- Both specs' header Date line (line 5) still says 2026-11-01, but they hold 2026-11-02 additions. Change to 2026-11-02.
- Line 125 cites D50 line 8 for the zen accent without saying D59 line 5 replaced decisions 49 to 51 (lines 265 and 266 do say so); B465 settles it, so add the pointer for consistency.
- Line 1010 quotes "modules" without a timestamp on the line (it is at line 146).
- spec-later.md does not list the retitling of the six names as a later job, although spec.md line 434 says retitling is "his later job"; its line 40 only quotes S161. Add one line to the later spec.

## Notes that are not defects

- The dashboard container rule (A104, line 564) gives 2904 px at 3440 px wide, and A103 keeps it against the right edge where the desk sits (line 114, A445, A166). Line 114 already says this is judged by eye at the checkpoint and keeps the keep-clear lines; his answer "Left column, desk right" (chat 2026-10-30T08:10) assumed a left column so the desk is never hidden. The checkpoint check is the guard; nothing to change now.
- The 4.5 to 1 and 3 to 1 numbers (A383 to A387) look like accessibility numbers, but his picks B270 and B345 name them (B345 lists "3 to 1 only for the big greeting"), and line 58 says so. Keep.
- chat 2026-10-29T16:21 "i didnt ask for calm" sits beside the quoted "bold, one-of-a-kind look"; his later words (2026-10-29T18:40, "balance calm with the bold", and B465 "yes big time") govern. No change needed.

## Verdict

Quotes, citations, numbering, scope rules, accessibility, real data, private words and the two-subject split are sound. The spec is not ready to present as final: P1 and P2 are contradictions, P3 is a false pointer, and P4 to P6 are carry-over gaps from today's last events. Fix P1 to P6, then P7 to P12, and run the same scripts again (expected 0 and 0).
