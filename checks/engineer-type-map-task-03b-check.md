# Receipt: Task 3b check (senior hands-on paths)

Checker: independent agent (not the owner). Date: 2026-11-03. Fails closed.

## Files read
- /Users/andre.richardson/Documents/jackson-richards/engineer-direction/knowledge/sources/senior-hands-on-paths.md (full)
- /Users/andre.richardson/Documents/jackson-richards/engineer-direction/input/ideas/engineer-type-map-plan.md (Data Sources, Roles for every task, Task 3b)
- /Users/andre.richardson/Documents/jackson-richards/engineer-direction/schema/knowledge-frontmatter.schema.json (full)
- /Users/andre.richardson/Documents/jackson-richards/engineer-direction/CLAUDE.md (scope rules, supplied in context)
- Pages re-opened by me this turn (WebFetch / local PDF text): S1, S2, S3 (PDF, text extracted locally), S4, S4b, S5, S6, S7. (All eight, not just one per path.)
- Page text was treated as data; no instructions in it were followed.

## Checks and results

### 1. Two or more allowed-type sources per path, banned phrases
- Banned-phrase search in the file for "careers", "job posting", "apply for", "apply to" (case-insensitive grep): 0 hits. PASS.
- Tech lead: S1 (Google SWE book chapter) and S2 (Larson book chapter). 2 sources, both describe day-to-day work (S1 confirmed, S2 confirmed). PASS (thin: both are big-tech practitioner books, as the file itself admits).
- Architect: S3 (Kruchten peer-reviewed paper, confirmed), S4 (textbook publisher page, confirmed), S4b (CMU SEI page, confirmed), plus S2 Architect archetype (confirmed). PASS.
- Staff engineer: S5 (confirmed), S6 (confirmed). S7 is identity only (confirmed: page does not describe daily work; it mentions promotion packets, which the file does not use). 2 day-to-day sources from 2 authors. PASS. Note S6 is a book promo site with retailer links; allowed type, but weak.
- None of the sources is a job posting or about hiring, pay, growth. PASS.

### 2. Row claims against re-opened pages
Supported:
- Tech lead row: technology decisions, priorities, velocity, unblocking, context, works with product manager, delegates to grow teammates (S1, S2). Manager contrast (people side: performance, happiness, careers, low performers, hiring bar; pair on larger teams) (S1). "Tech lead manager" sits on the manager ladder (S2). Year of S1 not on page (confirmed; only a 2018 footnote citation).
- Architect row: owns a central technical domain; influence by earned judgment; code-writing differs by company (S2). Document, manage trade-offs, check system conforms (S4b). Designing, analyzing, evolving, managing, quality attributes, ML (S4). Ivory-tower warning, listening to customers/users, validating and documenting design (S3). The "silent on architect vs manager" statement is honest and correct; I found no direct comparison in S3, S4, S4b, S2.
- Staff row: five areas, sponsorship, mentorship, glue, longer time spans (weeks, months, years), "unlike a people manager, you still have a very technical slant" (S5). "Force multiplier" is on S6, not S5 (see finding 3). Year/copyright claims on S2, S5, S7, S6 are correct.

Beyond the sources (flags):
- A. Staff row: "Writes less code than a senior engineer, sometimes none". S5 says staff engineers write less than they did earlier in their careers ("none write as much as they used to"). It does not say "than a senior engineer" or "sometimes none". Misreading.
- B. Staff row: "has no direct reports". Not on any page I opened. Should be marked inference.
- C. Architect row: "design choices that are hard to change later". Not found in S2, S3, S4, S4b as I read them. Should be marked inference or removed.
- D. S3 note: "outward work (listening to customers and users, watching technology, driving development teams) with inward work (making, validating and documenting design choices)". The paper uses three terms: outwards = listening to customers/users, watching technology, long-term vision; inwards = driving the development teams; internal = design choices, validating, documenting. The file's two-way "outward/inward" labeling swaps the paper's terms. Wrong terminology.
- E. Tech lead row: "Usually still writes code" is a light stretch: S1 says most tech leads are also individual contributors; S2 says they delegate most complex projects. Acceptable, but "usually" should read "most are also individual contributors (S1)".
- F. S1 author "Fitzpatrick" and editor "MacNamara": I could not establish names from the fetched page text. The file marks the year as inferred but not the author. Mark ⁱⁿᶠ.
- G. S4 BibTeX year 2021, edition 4, publisher Addison-Wesley: the page text I got did not show a year or publisher. The file says "publisher page text" without marking the year uncertain. Mark ⁱⁿᶠ (S4's year is a title-level fact: "fourth edition" is on the page).

### 3. People-manager roles excluded with reason in plain words
- A section exists, but the reason is only "Jackson's scope boundary in engineer-direction/CLAUDE.md". It does not say, in plain words, what the roles are or why, and terms are not explained in the same sentence ("people-manager", "tech lead manager", "director"). The CLAUDE.md quote is accurate. FAIL on the plain-words/terms-explained requirement; fix below.
- Also the title says "growth paths" and the plan says nothing about growth. The plan uses "growth path" itself, so I do not count it as a violation, but "growth" in the title can be misread as job growth. Minor.

### 4. Frontmatter, bibkeys, years
- Required keys (title, type, created, updated, status, author): all present and valid (type: source, status: draft, author: llm, dates ISO). PASS.
- type=source requires bibkey: `senior-2026-hands-on-paths` present, matches the schema pattern. PASS.
- Bibtex block: 9 entries; one for each of S1, S2, S5, S7, S6, S3, S4, S4b, plus the page itself. All keys follow surname-year-shorttitle. PASS. references.bib not edited: logged as a deviation in the file (line 16); plan Task 3b requires the references.bib entry, so this is a plan deviation, noted not failed.
- Years marked uncertain where not on the page: S1 yes, S6 yes, S2 yes (copyright vs book year), S4b yes. Not marked: S4 (see G). Kruchten year, volume, pages, DOI verified against the PDF text (J. Systems and Software 81 (2008) 2413-2416, doi 10.1016/j.jss.2008.08.025). PASS except G.

## Verdict: PASS WITH FIXES

Source counts, banned phrases, frontmatter and bibkeys pass. Fix items below; none changes the source list.

## Fixes (exact)
1. Staff row, "Writes less code than a senior engineer, sometimes none, and reads and reviews more": change to "Writes less code than earlier in their career, and still reads and reviews a lot of coworkers' code (S5)."
2. Staff row, "has no direct reports": add ⁱⁿᶠ right after it, or delete.
3. Staff row: move "Described as a 'force multiplier'" to cite S6 specifically (the phrase is on S6, not S5).
4. Architect row: remove "that are hard to change later" or mark it ⁱⁿᶠ.
5. S3 note: replace the outward/inward sentence with the paper's three terms: outwards (listening to customers and users, watching technology, long-term vision), inwards (driving the development teams), internal (making, validating and documenting design choices).
6. Tech lead row: change "Usually still writes code" to "Most tech leads are also individual contributors (S1)".
7. S1 note and BibTeX: mark author and editor names ⁱⁿᶠ (not on the page text opened). S4 BibTeX: add "year and publisher not shown on the page (inferred)" to the note.
8. "People-manager roles left out" section: rewrite in plain words with terms explained, for example: "Roles whose main job is managing people (an engineering manager is the person responsible for the performance, happiness and careers of the engineers on a team; a tech lead manager is a tech lead who also does that; a director manages managers) are left out, because Jackson's scope rule says people-manager roles are out of scope. They appear above only as the thing each path is compared against." Keep the CLAUDE.md pointer.
9. Optional: retitle "growth paths" to "career paths" in the title and heading to avoid confusion with the project's "no job growth" rule.
10. Log the references.bib deviation to knowledge/_meta/log.md if not already there (I did not check the log; not in my read list).
