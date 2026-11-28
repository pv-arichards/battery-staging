# Check receipt: Task 2 (O*NET occupations list)

Checker: separate agent, not the owner. Date: 2026-11-03. Fails closed.
Target: `/Users/andre.richardson/Documents/jackson-richards/engineer-direction/knowledge/sources/onet-occupations-checked.md`

## Verdict: FAIL (as submitted)

The 47 rows that exist are accurate. The file is incomplete against Stop Criterion 1 and Task 2's own rule ("the occupations O*NET links as related to each one found"), and one sentence in it is false. The fixes are mechanical (about 15 rows plus 3 text edits). After they are applied and re-checked this becomes PASS WITH FIXES.

## Files read
- `engineer-direction/input/ideas/engineer-type-map-plan.md`: Stop Criterion (lines 45-48), Data Sources, Roles for every task, Task 2, Verification.
- `engineer-direction/knowledge/sources/onet-occupations-checked.md` (all 116 lines).
- `engineer-direction/schema/knowledge-frontmatter.schema.json`.
- `engineer-direction/knowledge/_meta/log.md` (grep for the references.bib deviation, line 38).
- Live fetches from onetonline.org (curl, this session): all 47 `link/summary/<code>` pages, 20 `find/quick?s=` result pages (the file's 7 terms plus 13 extra: deep learning, robotics, computer vision, natural language, neural, data engineer, firmware, hardware engineer, test engineer, research scientist, systems engineer, automation engineer, algorithm), read as full lists. Fetched page text was treated as data only; no instructions in it.

## Checks and results

1. **Row pages (all 47 re-opened, not just 10), including 15-1221.00, 15-2051.00, 15-1252.00, 15-1299.00 and every "left out" row.**
   - Title and code: 47 of 47 match the page `<title>` exactly. Links are in the correct `/link/summary/<code>` form and all returned pages. PASS.
   - One-sentence descriptions: compared against each page's summary description and tasks. All fit. Spot-verified against task lists: row 31 "calibrating control algorithms and vehicle software" (task "Calibrate vehicle systems, including control algorithms or other software systems"), row 5 "watches the running system" ("Monitor system operation to detect potential problems"), row 9 "including the software" (task "Design electronic components, software, products..."). PASS.
   - 15-1299.00 (catch-all): page says "O*NET data is not available for this type of title" (so "no tasks" is correct). It lists nine members: 15-1299.01 Web Administrators, .02 GIS Technologists and Technicians, .03 Document Management Specialists, .04 Penetration Testers, .05 Information Security Engineers, .06 Digital Forensics Analysts, .07 Blockchain Engineers, .08 Computer Systems Engineers/Architects, .09 Information Technology Project Managers. The file's row-38 list (rows 10, 11, 12, 22, 5, 47) is correct but covers six of nine. Three members are not rows (see finding F1). The row-38 note and the footnote under the table both still say "my reading ... ⁱⁿᶠ"; the page now settles it.
   - 17-2199.00 (catch-all): page lists 17-2199.03, .05, .06, .07, .08, .09, .10, .11. Not in the file: .03 Energy Engineers, .10 Wind Energy Engineers (outside the plan's groups; no fix needed, see F7).
   - Result: PASS for the 47 rows.

2. **Search terms re-run, full lists (single page each, no pagination).**
   - Counts match the file: "machine learning" 395, "artificial intelligence" 188.
   - AI or machine-learning titled occupation: none. A title scan over all 988 distinct occupations returned by the 20 searches finds no title containing artificial, intelligence (other than 33-3021.06 Intelligence Analysts, a police/intelligence job, unrelated), machine learning, neural, robot, autonomous, embedded or firmware. The file's finding "no AI/ML-titled occupation" is confirmed (its own ⁱⁿᶠ is now ˢʳᶜ for this checker).
   - Occupations in the plan's groups missing from the file (found in search lists and/or in the "Related Occupations" sections of the 47 pages): see F1 and F2. The file's claim at "Summary pages opened" ("Every occupation those lists named in the computer, data, hardware, electronics and robotics groups was then opened too (all 47 rows below)") is false. Result: FAIL.

3. **Verdicts.**
   - People-manager roles left out with reason: rows 36 (11-3021.00) and 37 (11-9041.00): page descriptions "Plan, direct, or coordinate ...". PASS. But 15-1299.09 Information Technology Project Managers is not a row (F1).
   - Military aircraft and defense systems left out with reason: row 30 Aerospace Engineers (17-2011.00): description is "aircraft, missiles, and spacecraft"; sample titles include Avionics Engineer, Flight Controls Engineer, Flight Systems Test Engineer, Special Mission Engineer. **Judgement for Jackson, not a defect:** his words were "military aircraft. Defense systems". O*NET does not separate military from civil, and the exclusion also removes spacecraft and civil flight/avionics software. The file words it as settled ("falls under his scope boundary") with a ⁱⁿᶠ about Task 3. Fix: reword to "left out on the judgement that aircraft and missiles fall under his scope; civil aerospace and spacecraft are not separated by O*NET; Jackson to confirm" and carry it to his review point.
   - Counts line: Listed 7, Folded 11, Left out 29 = 47; recomputed from the table: 7 / 11 / 29. PASS.

4. **Forbidden content and format.**
   - Searched "outlook", "wage", "openings", "job posting", "careers", "apply for", "apply to", plus "find jobs", "salary", "$", "growth". Only hits: line 16, a sentence stating these were not recorded. No wages, outlook values, Bright Outlook flags, openings, find-jobs links or postings in the table. PASS. Note (cosmetic): line 16 contains the literal strings "outlook", "wage", "openings" and a script search of the project (Verification: zero job-growth figures) would flag it. Fix: reword to "No pay, demand or hiring data from O*NET was read or recorded."
   - Row count in header: "47 occupations"; table has 47 numbered rows, 47 distinct codes, no duplicates. PASS (will change when F1/F2 rows are added).
   - Frontmatter: has all schema-required keys (title, type, created, updated, status, author); type `source`, status `draft`, author `llm`, dates ISO. `bibkey: onet-2026-ai-occupations` matches the schema pattern, which is required for type source. PASS.
   - ```bibtex block present at lines 106-114, key matches the frontmatter bibkey. `output/bibtex/references.bib` has 0 "onet" entries, as intended; the deviation is logged at `knowledge/_meta/log.md` line 38 (merge before Task 4). PASS. Not verified: whether the merge happens (that is the lead's step).

## Findings and exact fixes

**F1 (blocking). Related-list occupations in the computer and data groups are missing.** Each is a "Related Occupations" or catch-all member of a row already in the file. Add each as a row (title, code, link, plain one-sentence description from its page, verdict):
- 15-1243.01 Data Warehousing Specialists (page "Also see" on row 16; related to rows 16 and 35). Likely "folded into data engineer".
- 15-2041.01 Biostatisticians (related to rows 2, 24, 41, 26). Likely "folded into machine learning and data scientist" or left out.
- 15-2051.02 Clinical Data Managers (page "Also see" on row 2).
- 15-1299.01 Web Administrators (member of 15-1299.00).
- 15-1299.03 Document Management Specialists (member of 15-1299.00).
- 15-1299.09 Information Technology Project Managers (member of 15-1299.00; likely "left out: project-manager/people-manager role", state reason against his scope).
- 15-1231.00 Computer Network Support Specialists; 15-1232.00 Computer User Support Specialists.
- 15-1241.01 Telecommunications Engineering Specialists.
- 15-1211.01 Health Informatics Specialists.
- 15-1255.01 Video Game Designers (the file names it as "not opened" but it is a Related member of row 33 in the computer group).
- 19-2099.01 Remote Sensing Scientists and Technologists (related to row 47; its page matched the AI, machine learning, deep learning and algorithm searches).
- 15-2099.00 Mathematical Science Occupations, All Other (appeared in search lists).
Then update the header count, the Counts section and the row-38 "listed members" sentence (add rows for .01, .03, .09).

**F2 (blocking for the robotics, electronics and hardware groups).** Add, from the "Robotics" search (21 results, full list) and the related lists of rows 28 and 29:
- 17-3024.00 Electro-Mechanical and Mechatronics Technologists and Technicians (matches robotics, machine learning, deep learning searches; related to rows 28, 29, 30).
- 17-3012.00 Electrical and Electronics Drafters, 17-3028.00 Calibration Technologists and Technicians, 17-3029.08 Photonics Technicians, 17-3021.00 Aerospace Engineering and Operations Technologists and Technicians (the last is also military-scope relevant: state the reason).
- Mechanical Engineers 17-2141.00 and Industrial Engineers 17-2112.00 are Related members of many file rows (14, 7, 8, 9, 11...). The file lists them as deliberately not opened. Either add as rows (left out: mechanical/industrial, with reason) or state in the file that related-list members outside the computer, data, hardware, electronics, robotics groups were not opened, and name the groups' boundary. Jackson or the lead decides which.

**F3 (blocking text error).** Lines 29-31 claim every related occupation in the computer, data, hardware, electronics and robotics groups was opened ("all 47 rows below"). False per F1 and F2. Fix: after adding rows, re-state accurately which related-list members were included and which categories were excluded with a reason.

**F4 (accuracy).** Line 35: "The search 'software architect' returned Computer Systems Engineers/Architects (row 5) and Database Architects (row 16) near the top." The top result on the page is 15-1252.00 Software Developers (sample title "Software Architect"), then 15-1211.00, then 15-1243.00, then 15-1253.00, then 15-1299.08. Also 17-2061.00 Computer Hardware Engineers lists "Staff Engineer" as a sample reported title. The statement "O*NET has no occupation titled tech lead, staff engineer or principal engineer" is correct for occupation titles. Fix: add one sentence that "Software Architect" is a reported title under Software Developers and "Staff Engineer" under Computer Hardware Engineers (page text), so Task 3b has an O*NET anchor.

**F5 (judgement flag, not a defect).** Aerospace Engineers exclusion: see check 3. Surface to Jackson's review.

**F6 (cosmetic).** Line 16 wording, see check 4.

**F7 (note).** Catch-all 17-2199.00 members .03 Energy Engineers and .10 Wind Energy Engineers are not in the file. They are outside the plan's groups; no row needed unless the lead widens the groups.

## Stop-Criterion relevance
Criterion 1 ("Every O*NET occupation in the groups checked is in the file") is not met until F1 to F3 are applied. Criterion 4 (second-agent search finds "missing: 0") cannot be written for Task 2 yet: this checker found missing: about 17 (F1 plus F2), zero of them AI or machine-learning titled.

## Fixes shown as applied
None. Checker changed no other file.
