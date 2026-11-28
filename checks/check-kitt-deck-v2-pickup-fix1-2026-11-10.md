# Check: deck v2 pickup fix 1 (four words no longer shown as "Not stated in the sources")

Checker: separate read-only checker. Date: 2026-11-10.
Folder D = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/deck-v2
Source page = D/../kitt-catch-up.html

## Verdict: FAIL (one blocking item: plain-words rule). The facts, the deck changes and the test are otherwise sound.

## Items checked

| # | What | Result | Proving words |
|---|------|--------|---------------|
| 1a | pm: quote word for word on the source page | OK | Source page, Who's who: "PM: Bhavin Patel (product manager; organizes the Weekly - PM & KITT Dev Team meeting; asked for a weekly 30-minute PM-Dev call)". Quote "Bhavin Patel (product manager" is there once. |
| 1b | pm: meaning "product manager; for KITT the page names Bhavin Patel" | OK | Same sentence, and Key terms: "KITT: the team: lead Elijah Manor, PM Bhavin Patel". Table: "Bhavin Patel ... PM". Nothing added. |
| 1c | ryan niemeyer: quote | OK | Source page: "Ryan Baumgardner (Ryan B) is front end; Ryan Niemeyer (Ryan N) is back end (Jackson, 2026-10-29). Ryan B is also called my senior by Jackson. (summary)". "is back end (Jackson, 2026-10-29)" is word for word. |
| 1d | ryan niemeyer: meaning "a KITT team member; the page says he 'is back end'" | OK on facts | "member" is stated: table row "Ryan Niemeyer / Yes / Member", and the org line "members Ryan Baumgardner, Stuart Will, Shawn LaCroix, Eric Totte, Andre Richardson, Ryan Niemeyer". "is back end" refers to Ryan Niemeyer: yes, word for word (see 1c). Not a guess. The meaning drops the attribution "(Jackson, 2026-10-29)" and "(summary)"; small, see non-blocking. |
| 1e | ryan baumgardner: quote and meaning | OK on facts | Quote "is front end" is on the page once, in the sentence in 1c: "Ryan Baumgardner (Ryan B) is front end". Member: table row "Ryan Baumgardner / Yes / Member". The quote alone does not carry the name, but the sentence around it does. |
| 1f | shawn lacroix: quote and meaning | OK on facts | Source page table: "Shawn Lacroix / Yes / Member (written Shawn LaCroix)"; disagreements row: "members Ryan Baumgardner, Stuart Will, Shawn LaCroix, ...". So "member of the KITT team on the org page (written 'Shawn LaCroix' there)" is stated. The quote only proves the spelling, not "member"; the claim rests on the table row. |
| 1g | Bhavin Patel really named as KITT's PM | OK | "KITT: the team: lead Elijah Manor, PM Bhavin Patel". Not a guess. |
| 2 | Each meaning plain enough for a new hire | WRONG | The meanings for Ryan Niemeyer and Ryan Baumgardner use "back end" / "front end" with no explanation. The same deck marks those two terms "Not stated in the sources" (slide s1-13 panel row "transcript, front end, back end"; s2-27 row "back end, front end, ps-p0, ..."). So the reader meets the term, is told the deck does not explain it, and the new meaning does not explain it either. AGENTS.md "Plain words only": "If a technical term cannot be avoided, say what it means in the same sentence." Also "org page" is not named (other rows say "Org Structure page"), minor. "product manager", "KITT team member" are plain enough (KITT is explained in the same panels). |
| 3a | Slides that differ, before vs after deck | OK | Python comparison of all 78 sections: exactly s2-5, s2-6, s2-7, s2-11, s2-13, s2-16, s2-17 differ. Everything outside the sections is identical (file size 266252 to 267265). Nothing else changed. |
| 3b | What differs in those seven | OK | Only panel rows (dt/dd). s2-5: new rows Shawn Lacroix, Ryan Niemeyer; the combined row loses those names ("branches, Josh Bush, back-end, database, gRPC, API" stays Not stated). s2-6: new rows Shawn Lacroix, Ryan Niemeyer, Ryan Baumgardner; combined row now "UI, API, Josh Bush, policy checks". s2-7: new rows Shawn Lacroix, Ryan Niemeyer; combined row loses them. s2-11: PM row now has the meaning instead of "Not stated". s2-13, s2-16, s2-17: PM taken out of the combined Not-stated row and given its own row. Rows were also moved (new rows come before the Not-stated combined row). |
| 3c | Any of the four still "Not stated" anywhere | OK | Script over every panel row in all 78 slides: no row with PM, Niemeyer, Baumgardner, Lacroix or Bhavin is Not stated. Only the glossary text has "LaCroix"; panel rows contain: s2-4 "PM / Product manager" (older, different wording, see non-blocking), s2-3 and s2-6 "Bhavin Patel, Elijah Manor", s1-13 "PM-Dev", s2-18 "PM-Dev call", channel names (#...-pm), all explained. "Weekly PM & KITT" sits in the s3-15 Not-stated row, but that is a meeting name, not the word PM. |
| 4a | Test fails on before deck | OK | `python3 tests/test_slice.py snapshots/before-pickup-fix1-2026-11-10.html --full` printed: "FAIL test_named_words_not_marked_unstated: quote missing from source page: []; marked Not stated: ['s2-5: Ryan Niemeyer', 's2-5: Shawn Lacroix', 's2-6: Ryan Niemeyer', 's2-6: Ryan Baumgardner', 's2-6: Shawn Lacroix', 's2-7: Ryan Niemeyer', 's2-7: Shawn Lacroix', 's2-11: PM', 's2-13: PM', 's2-16: PM', 's2-17: PM']" and "SUMMARY: 11 passed, 1 failed". |
| 4b | Test passes on after deck | OK | `python3 tests/test_slice.py kitt-catch-up-slides.html --full` printed: "PASS test_named_words_not_marked_unstated: 4 words the source page explains are not marked Not stated" and "SUMMARY: 12 passed, 0 failed". Matches D/pickup-2026-11-10/fix1-red.txt and fix1-green.txt. |
| 4c | Can the test pass while a wrong label shows | WRONG (weak test) | Yes. The test only looks for rows that start with "Not stated". Concrete ways it still passes: (1) the glossary meaning for Ryan Niemeyer is changed to "a designer" and the test passes; (2) the row for PM is deleted from the panel altogether; (3) the label is typed "not stated" in lower case or with other wording. It also does not check the meaning matches the source; it only checks the quote text exists on the source page. |
| 4d | Test names whose ask it checks | OK, with a note | Docstring: "Whose ask: AGENTS.md 'No non-facts in this directory'; found by the pickup recheck". That is a heading in the client's rules, so acceptable. It is not his quoted words, and "found by the pickup recheck" is the maker's own source, not his ask. |
| 5 | Pictures after the fix (s2-5, s2-6, s2-11, s2-17 opened; pictures-after-fix1/2056x1329) | OK with notes | The new rows are in the panel: s2-11 shows "PM / product manager; for KITT the page names Bhavin Patel (catch-up page)"; s2-17 shows the same. On s2-5 and s2-6 the new Shawn Lacroix row starts at the very bottom of the panel and its meaning is cut by the "Scroll for more words and sources" bar, so the reader must scroll to read it and the Niemeyer/Baumgardner rows. On s2-6 "Forecast Cost Variance", visible before, is now pushed below the fold. Nothing overlaps the slide body or leaves the slide; the panel was already a scroll box before. s2-7, s2-13, s2-16 were not opened by me in pictures (their panel text was read from the deck file instead). |
| 6 | Other problems in the two diffs | see lists | glossary.py diff: only the four new entries plus a comment, no duplicate keys (checked). test_slice.py diff: one new test, added to the run list. |

## BLOCKING

1. Plain words (client rule "Write in plain, nontechnical words"; AGENTS.md "Plain words only"): the meanings for Ryan Niemeyer ("the page says he 'is back end'") and Ryan Baumgardner ("the page says he 'is front end'") use "back end" and "front end" with no explanation, while the same deck labels those terms "Not stated in the sources" on s1-13 and s2-27. Fix: say what the page gives and no more, for example "a KITT team member; the page puts him on the 'back end' side but does not say what that means", or ask the client which wording he wants.

## NON-BLOCKING

- The test passes if the row is simply removed or given any other wording (see 4c). Fix: also check that each of the four rows exists on the slides that name the person, and that its meaning text equals the glossary's meaning.
- The four known words and quotes are typed again inside the test instead of read from parts/glossary.py, so the two can drift apart. Fix: read them from the glossary.
- The "meaning" for Niemeyer/Baumgardner leaves out "(Jackson, 2026-10-29)": on the source page this is Jackson's statement, not the org page. Fix: add "(Jackson, 2026-10-29)" or "(summary)".
- PM is defined twice with different words: s2-4 "PM / Product manager" and the new rows "product manager; for KITT the page names Bhavin Patel". Both true; s2-4 is older. Fix: leave or unify later.
- The new meaning in s2-17 sits beside the card "Eric Totte on what InScope means (PM channel)" where PM is also used for a chat channel and for "PM's disagreeing" (product managers). Meaning is still true. No fix needed.
- Same class not covered by the test: "Kit Dev team" (s2-13) is still "Not stated in the sources" although the source page has "Weekly - PM & KITT Dev Team"; "front end, back end" rows (s1-13, s2-27) as noted above. Fix: check those against the source page.
- Source part files (D/parts/section_c.py, section_f.py, section_e.py) still contain the "Not stated" text for these words; the built deck is right only because the glossary overrides them. I did not run build.py (not allowed), so I did not prove a rebuild gives the same deck. Fix: have the maker rebuild into a scratch copy and compare.
- On s2-5 and s2-6 the new rows sit at the very bottom of the panel and need scrolling (pictures after fix).

## Not done

- Did not run build.py (as instructed), so no rebuild comparison.
- Did not open the after pictures for s2-7, s2-13, s2-16 (read their panel text from the deck file instead), and did not open any other window size (3440x1440, 2056x1180).
- Did not open the maker's other files (what-is-still-wrong.md beyond its first lines, receipts-recheck).
- Did not check the Org Structure Confluence page itself; the check is against the catch-up page only, as asked.
