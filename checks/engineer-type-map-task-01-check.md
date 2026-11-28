# Check receipt: engineer-type-map Task 1 (2026-11-03)

Checker: independent agent (not the owner). Verdict: **PASS WITH FIXES** (3 minor fixes, none change a course name, a figure, or the counts).

## Files read
- /Users/andre.richardson/Documents/jackson-richards/engineer-direction/input/ideas/engineer-type-map-plan.md (Task 1, Data Sources, Roles for every task, hard rule)
- .../engineer-direction/knowledge/sources/wgu-program-courses.md (whole)
- .../engineer-direction/knowledge/sources/pay-sources.md (whole)
- .../engineer-direction/schema/knowledge-frontmatter.schema.json (whole)
- .../engineer-direction/knowledge/_meta/log.md (tail, for the logged deviation)
- Re-opened live: the two WGU pages (raw HTML via curl, text extracted), levels.fyi ML/AI page (raw HTML via curl plus WebFetch), three BLS OOH pages (WebFetch only; curl got HTTP 403 from bls.gov).

## Checks run and results

1. WGU course names (exact string match, line by line, against the raw page text): all 31 names in the file (21 bachelor's + 10 master's) found as exact whole lines on their page, hyphen style included ("Scripting and Programming - Applications", "Network and Security - Foundations"). PASS.
   - Order: bachelor's order and master's order on the pages match the file's numbering. PASS.
   - List labels: bachelor's group labels (Computer Science; Software; Network and Security; IT Fundamentals; Mathematics Content; Cloud and Virtualization; Programming) and master's (Computer Science; Risk Management) match. Page headings "Computer Science Bridge Courses", "Artificial Intelligence/Machine Learning Courses", "Program consists of 39 total courses" / "10 courses", "Courses Fulfilled By Your Associate Degree" all present. PASS.
   - Associate list: all 18 names found exactly, group labels match; the page's own "14 courses" vs 18 names mismatch is real (page line says "An unofficial estimated 14 courses are fulfilled by your associate degree leaving 27 courses"); the file reports it correctly. Listed separately and marked not counted. PASS.
   - Overlap: the 3 names (Computer Architecture and Systems; Applied Algorithms and Reasoning; Artificial Intelligence and Machine Learning Foundations) are the only names present in both lists (programmatic check). 21+10-3 = 28 correct. PASS.
   - Program name: bachelor's page h1 is "Accelerated Computer Science Bachelor’s and Master’s Degree" (curly apostrophes), as the file says. PASS.
2. Pay figures:
   - BLS Data Scientists: $120,230 median May 2025; $67,240 / $199,130; last modified Aug 27, 2026. Match. PASS.
   - BLS Computer and Information Research Scientists: $140,300; $82,200 / $230,630; Aug 27, 2026. Match. PASS (see fix 2 on $67.45).
   - BLS Software Developers/QA/Testers: $135,980 (82,460 / 214,670); QA $104,300 (61,440 / 167,010); combined $134,040 (from chart); Aug 27, 2026. Match. PASS.
   - Levels.fyi: WebFetch returned $250,888 median, $170,000 / $374,750 / $517,000, 5,839 salaries, updated Nov 2, 2026, "base salary plus annualized stock plus bonus", offer letters and W-2s verification. All match the file. The raw HTML (curl) carries only rounded structured data (median 251000, p25 170000, p75 375000, p90 517000, total compensation) and does not contain 250888, 374750, 5,839 or the update date, so those exact values rest on WebFetch (a small-model summary) only. Consistent with the rounded values; not contradicted. PASS with caveat (fix 3).
   - "What it measures" statements match the pages. The file's own open item (whether BLS wage includes stock) is correctly tagged ⁱⁿᶠ with a fix.
3. Banned-phrase search over both files (case-insensitive): "job outlook" 0; "openings" 0; "projected" 0; "job posting" 0; "careers" 0; "apply for" 0; "apply to" 0; "job growth" 1 hit (pay-sources.md line 17: "No job growth, outlook, job counts or listings are recorded." which is a negation, no growth data); "outlook" hits are only the source name "Occupational Outlook Handbook" (title, table, BibTeX titles) and that same negation line. No job growth/outlook figures, openings, or posting text in either file. Levels.fyi page showed no postings. PASS (fix 1 optional).
4. Task 1 steps: (a) both pages opened, names copied, link and date: done. (b) differences written at top: done; bachelor's, master's, associate (separate, marked not counted), overlap marked: done. (c) pay-sources one line per source (name, link, measures, date): 4 rows, done. (d) frontmatter + bibkey + bibtex block: done; references.bib intentionally not edited, deviation is logged in knowledge/_meta/log.md (2026-11-03 deviation entry covering Tasks 1, 2, 3, 3b). `grep` confirms references.bib has 0 entries for these keys (consistent with the deviation). PASS.
5. Frontmatter vs schema: required keys title, type (source), created, updated, status (draft), author (llm) all present in both files; bibkey present (required for type=source) and matches the schema regex (programmatic check: both True); original_unavailable has only form (html-only, valid enum) and note (non-empty). jsonschema library not installed, so validation was done by hand and regex, not a validator run. One ```bibtex block in each file (pay-sources contains 4 entries; only the first matches the frontmatter bibkey, the other three keys are not declared anywhere else; acceptable). PASS.

## Findings and exact fixes
1. (Optional) pay-sources.md line 17 contains the literal phrase "job growth". It is a negation, not data. Fix: reword to "No growth, outlook, ..." is not needed for correctness; if a literal-grep gate is wanted, change to "Only pay figures are recorded; nothing else from these pages is kept."
2. pay-sources.md, BLS Research Scientists bullet: "$140,300 per year ($67.45 per hour)". The $67.45 comes from the page's Quick Facts box, not the Pay tab the row links to (#tab-5). Fix: change to "($67.45 per hour, from the Quick Facts box)" or delete the hourly figure.
3. Levels.fyi exact figures (250,888; 374,750; 5,839; Nov 2, 2026) are confirmed only via WebFetch summary; raw HTML shows rounded values. Fix: add one line under "Figures the pages showed" noting the page's structured data lists rounded values (median 251,000; p75 375,000) and the exact values come from the visible page text via WebFetch; or have the Task 15 checker re-open with a browser.
Minor, no fix required: the master's page h1 reads "AI & Machine Learning Computer Science Master's Degree"; the file's "Computer Science Master's Degree" + specialization wording is an accurate split and is already listed under heading differences.

## Fail-closed notes
- BLS pages could not be fetched raw (403); figures confirmed through WebFetch summaries only, which quoted the sentences verbatim. Treated as established because three independent quoted sentences match; byte-level confirmation of BLS not done.
- No file other than this receipt was changed.
