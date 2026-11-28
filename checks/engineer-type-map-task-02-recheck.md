# Re-check receipt: Task 2 (O*NET occupations list), round 2

Checker: separate agent, not the owner and not the round-1 checker. Date: 2026-11-03. Fails closed.
Target: `/Users/andre.richardson/Documents/jackson-richards/engineer-direction/knowledge/sources/onet-occupations-checked.md` (67 rows)
First receipt: `/Users/andre.richardson/Documents/jackson-richards/checks/engineer-type-map-task-02-check.md`

## Verdict: PASS WITH FIXES

F1 to F6 are fixed and rows 48 to 67 are accurate. The completeness target is not met: **missing: 1** firm (17-3027.00), plus 4 borderline that need a decision. Fixes are mechanical (1 to 5 rows and one boundary sentence). The stop-criterion "missing: 0" cannot be written until they are applied.

## Files read
- First receipt (all 78 lines); the file under check (all 133 lines); plan Task 2 and Stop Criterion 1 (`engineer-direction/input/ideas/engineer-type-map-plan.md`, lines 45-48, 116-124); `engineer-direction/CLAUDE.md` (scope rules).
- Live pages from onetonline.org, fetched by curl this session (page text treated as data, no instructions found): 20 summary pages for rows 48-67; 15-1299.00; 15-1252.00; 17-2061.00; the 19 summary pages of every row with verdict "listed" or "folded" (rows 1-9, 11, 12, 14, 16, 17, 20, 21, 24, 25, 48); search page `find/quick?s=software architect`.

## Checks and results

**1. F1 to F6 fixed, and rows 48-67 opened.**
- Title and code of all 20 added rows match each page `<title>` exactly (20 of 20). Links are the `link/summary/<code>` form. 67 rows, 67 distinct codes, no duplicates. PASS.
- Description fit: all 20 compared with the page description and tasks; all fit (for example row 61 "writes code for the small processors": task "Install or program computer hardware or machine or instrumentation software in microprocessor-based systems"; row 59 "satellites, aircraft and ground sensors": task "Analyze data acquired from aircraft, satellites, or ground-based platforms"). PASS.
- Verdicts reasoned: each has a reason. Row 53 (IT Project Managers, "Lead and guide the work of technical staff") left out as project/people-manager role: reasoned and tied to his scope. Row 48 folded into data engineer: page says "Design, model, or implement corporate data warehousing", same work as row 16; reasoned. Rows 59, 60 flagged correctly (row 60: page lists exactly one member, 15-2099.01, which is row 27). PASS.
- F1 (missing related rows): the 12 named occupations are now rows 48-60. PASS. F2: 17-3024.00, 17-3012.00, 17-3028.00, 17-3029.08, 17-3021.00 are rows 61-65, 17-2141.00 and 17-2112.00 are rows 66-67. PASS. F3 (false "all opened" claim): replaced by a boundary statement; **but that statement is itself not accurate, see finding G1**. F4: fixed (below). F5: fixed (below, check 5). F6: the line now reads "No pay, demand or hiring data..." with none of the flagged words (check 5). PASS for F1, F2, F4, F5, F6; F3 PASS WITH FIX (G1).

**2. 15-1299.00 members.** Page lists nine: .01 Web Administrators, .02 GIS Technologists and Technicians, .03 Document Management Specialists, .04 Penetration Testers, .05 Information Security Engineers, .06 Digital Forensics Analysts, .07 Blockchain Engineers, .08 Computer Systems Engineers/Architects, .09 Information Technology Project Managers. Row 38 lists rows 51, 47, 52, 12, 11, 22, 10, 5, 53. Each row number holds the matching code (checked in the table). 9 of 9 match, none extra. PASS.

**3. Senior titles.** 15-1252.00 page sample reported titles include "Software Architect" (full list: Application Developer, ..., Software Architect, Software Developer, ...). 17-2061.00 page sample reported titles include "Staff Engineer". Both confirmed. The file states both correctly, with rows 3 and 6. The "software architect" search order on the live page is 15-1252.00, 15-1211.00, 15-1243.00, 15-1299.08, 15-1253.00; the file's sentence lists Software QA before Computer Systems Engineers/Architects (cosmetic, G3). PASS.

**4. Completeness (missing count).** For every "listed" and "folded" row (19 rows), I read the "Related Occupations" section (10 entries each) and the "Also see" lines (15-2051.00: Business Intelligence Analysts, Clinical Data Managers; 17-2072.00: RFID Specialists; 15-1243.00: Data Warehousing Specialists; 15-2041.00: Biostatisticians; all four are rows). Related entries not rows (10 distinct codes):
- **17-3027.00 Mechanical Engineering Technologists and Technicians**: related to Computer Hardware Engineers (row 6), Electrical Engineers (row 8) and Mechatronics Engineers (row 14). It is an engineering technician in the hardware/robotics groups, the same kind as rows 28, 29, 61-65. The file's own boundary sentence says every related occupation in the "engineering-technician groups" is a row, yet names "mechanical technicians" as not rows. **Counted as missing: 1.**
- Borderline, not counted as missing, need Jackson/lead decision (fail closed): 49-2094.00 Electrical and Electronics Repairers, Commercial and Industrial Equipment (related to rows 8 and 9) and 49-2095.00 Electrical and Electronics Repairers, Powerhouse, Substation, and Relay (related to row 8): in the electrical and electronics area, but repair trades; the file names "electrical repairers" as outside the groups. 43-9111.00 Statistical Assistants (related to row 2): office-support data role. 13-1199.07 Security Management Specialists (related to row 11): security management.
- Outside the plan's groups, no row needed: 11-3013.01 Security Managers (people-manager anyway), 13-1161.01 Search Marketing Strategists, 19-3011.01 Environmental Economists, 19-3022.00 Survey Researchers, 13-1111.00 Management Analysts.
- Catch-all 17-2199.00 members .03 Energy Engineers and .10 Wind Energy Engineers: disclosed in the file as outside the groups. Accepted.
- Rows 1 to 7 and 8,9,11,12,16,17,20,21,24,25,48: all other related entries are rows.

**missing: 1** (17-3027.00). If the lead decides the 4 borderline are in scope: missing: 5.

**5. Header, counts, forbidden text, Aerospace wording.**
- Header "Row count: 67 occupations": table has 67 rows. PASS.
- Counts recomputed from the table: Listed 7 (rows 1-7), Folded 12 (rows 8, 9, 11, 12, 14, 16, 17, 20, 21, 24, 25, 48), Left out 48; 7 + 12 + 48 = 67. Matches the file. People-manager rows 36, 37, 53 and aerospace rows 30, 65 match their rows. PASS.
- grep for "outlook", "wage", "openings", "job posting", "careers", "apply for", "apply to", plus "salary", "find jobs", "growth": 0 hits. PASS.
- Rows 30 and 65 are worded as a judgement for Jackson (row 30: "as a judgement for Jackson to confirm at Review point 1", quotes his words, says what is lost and how the row would flip; row 65: same judgement, for Jackson to confirm). PASS.

## Findings and exact fixes

**G1 (blocking for "missing: 0").** Add row 68: Mechanical Engineering Technologists and Technicians, 17-3027.00, `https://www.onetonline.org/link/summary/17-3027.00`, a plain sentence from its page, verdict "Left out: technician role under engineers." Then change the header and Counts to 68 total / 49 left out, and edit the boundary paragraph: remove "mechanical technicians" from the "Not opened and not rows" list. Also decide the 4 borderline (49-2094.00, 49-2095.00, 43-9111.00, 13-1199.07): either add each as a row (left out, reason) or write in the boundary paragraph that repair trades, office-support roles and security management are outside the groups and name these four codes as the examples. A new checker repeats check 4 afterwards and writes "missing: 0".

**G2 (cosmetic).** The boundary paragraph says electrical repairers and mechanical technicians were "Not opened". After G1, state that they were seen only as related-list entries.

**G3 (cosmetic).** In "Finding on senior hands-on roles", reorder the search results to match the page: Software Developers, Computer Systems Analysts, Database Architects, Computer Systems Engineers/Architects, Software QA Analysts and Testers.

## Fixes shown as applied
None. This checker changed no other file.
