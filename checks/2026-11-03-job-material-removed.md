# Receipt: job-material removal check (2026-11-03)

**VERDICT: FAIL**

Reason (fail closed): the questionnaire still presents "the role research" as a live source type, and still explains a "(title-derived)" tag as "the source gave only a job title". Both are references to the removed job-derived sourcing that are not the allowed removal notes. Fix is in Problems, item P1. Checks 1, 3 and 4 pass. Check 2 passes on every listed pattern except the two residual references.

Scope: `drafts/` only. Checker wrote this receipt and no other file. All commands run from `/Users/andre.richardson/Documents/jackson-richards/drafts` unless shown with a path.

---

## Check 1: removed role-map files are gone

Command:
```
for f in engineer-role-map-2026-11-02.md ai-engineer-role-map-2026-11-02.md; do [ -e "$f" ] && echo "EXISTS: $f" || echo "absent: $f"; done; ls -la | grep -i role
```
Output:
```
absent: engineer-role-map-2026-11-02.md
absent: ai-engineer-role-map-2026-11-02.md
no role-map entries in listing
```
Result: PASS.

---

## Check 2: no job-source, company-hiring, role-map, or outlook text

Command (case-insensitive term count across the 5 questionnaire files; `grep -oi -- "<term>" <files> | wc -l`):
```
greenhouse ashby job-board jobboard "job board" lever.co workable careers hiring "job posting" posting
anthropic openai xai "scale ai" databricks stripe cloudflare discord pinterest spotify airbnb datadog
duolingo figma elastic gitlab okta coinbase palantir tenstorrent zoox anduril hermeus dropbox
"role map" role-map career-ladder "career ladder" "job growth" "job outlook" outlook salary salaries
"job market" bls occupational "role research" role-research company
```
Output (trimmed; only non-zero counts printed):
```
188  job posting
188  posting
8  career-ladder
1  role research
188  role-research
25  company
(term scan done)
```
Notes on the non-zero counts:
- `greenhouse`, `ashby`, `job-board`, `lever.co`, `workable`, `careers`, `hiring`, all 35 company names, `role map`/`role-map`, `job growth`, `job outlook`, `outlook`, `salary`/`salaries`, `job market`, `bls`, `occupational`: 0 hits. PASS.
- `company` (25): all reviewed. Generic uses ("your company's systems", "a company that does not make you proud", "a company's own staff", "company documents"), plus the removal-note sentences. None names a company as a job source. PASS.
- `posting` / `job posting` / `role-research` (188 each): every hit sits in a row Note cell that reads exactly "role-research source removed 2026-11-03 (it was built from job postings)", or in the status/source-tag sentences. Exceptions are listed under P1 below.
- `career-ladder` (8): all in "company career-ladder source removed 2026-11-03" note cells, or in the status sentence. PASS as removal notes.

Command (non-removal-note lines that mention posting, role-research, career-ladder, or role map):
```
grep -niE "posting|role[- ]research|career[- ]ladder|role map|role-map" <5 files> | grep -vE "<exact removal-note wording>"
```
Output (trimmed):
```
jackson-questionnaire-2026-11-02.md:10: - The **Source** column is for me. It shows where each item came from: your own words, the role research, or an official page. "(title-derived)" means the source gave only a job title. ...
jackson-questionnaire-2026-11-02.md:30: Source tags: ... Earlier role-research sources were removed 2026-11-03 because they were built from job postings. ...
jackson-questionnaire-2026-11-02.md:193: Status: DRAFT, repaired after two audits. Role-research and company career-ladder sources removed 2026-11-03 (built from job postings or about one company). ...
questionnaire-parts/section-a-kinds-of-work.md:5: Source tags: ... Earlier role-research sources were removed 2026-11-03 because they were built from job postings. ...
questionnaire-parts/section-c-conditions-values-path.md:3: Status: DRAFT, repaired after two audits. Role-research and company career-ladder sources removed 2026-11-03 (built from job postings or about one company). ...
```
Classification:
- Lines 30, 193 (master), 5 (section A), 3 (section C): removal and status sentences. Allowed.
- Line 10 (master): **not** a removal note. It presents "the role research" as a current source type and describes "(title-derived)" as a job-title source. FAIL, see P1.

Command (job-title and job-source tags):
```
grep -c "title-derived" <5 files> ; grep -ohE "https?://[A-Za-z0-9./_?=&%#:~+-]+" <6 files> | sort | uniq -c
```
Output:
```
jackson-questionnaire-2026-11-02.md:1
questionnaire-parts/section-a-kinds-of-work.md:0
questionnaire-parts/section-b-domains-and-problems.md:0
questionnaire-parts/section-c-conditions-values-path.md:0
questionnaire-parts/section-d-words-and-lines-to-define.md:0
questionnaire-answers-2026-11-02.md:0
      2 https://careertech.org/career-clusters/
      1 https://claude.ai/artifact/2ZSKU5Z8rdhTCkPCSFd2WS
```
- `title-derived`: 1 hit, the legend at line 10 only. No row uses it. Residual, see P1.
- `careertech.org/career-clusters/`: Advance CTE National Career Clusters Framework, an education taxonomy. It is not a job-posting site, not a company, and not on the forbidden list. Noted, not failed.
- `claude.ai/artifact/...`: the answers-page source link. Not a job source.
- No greenhouse, ashby, or job-board URLs.

Result: FAIL, on P1 only. All listed company names, hiring, outlook, salary, and job-posting-link patterns: 0 hits.

---

## Check 3: statements and answers intact

Command (parse every row whose first cell is an item ID; the regex was checked to match two-digit IDs such as A10 and C1-01):
```
python3 (inline): expected = A1-A53, B1.1-B1.36, P1-P30, C1-01..C1-23, C2-01..C2-10  (152 IDs)
```
Output:
```
master (jackson-questionnaire-2026-11-02.md): ids=152   expected found: 152 / 152   missing: []   empty statement: []   dupes: {}   unexpected: []
answers (questionnaire-answers-2026-11-02.md): ids=152   expected covered: 152 / 152
parts: section-a = 53 rows, section-b = 66 rows (B1.x and P items), section-c = 33 rows (C1-01..C1-23, C2-01..C2-10)
```
Job-source text in answers file (same term list as Check 2):
```
grep -niE "greenhouse|ashby|job|posting|role[- ]research|career|<company names>|salary|outlook|growth" questionnaire-answers-2026-11-02.md
```
Output (trimmed): the only hits are Andre's own words ("my job is secure", "how is that a job?", "if thats the job then thats the job", "security ... as part of the job scope", "Your job is split" in the C1-19 statement line). No job-source text. The grep returned no "career" or company-name hits.

Result: PASS on the defined criteria.

Limitation (not a failure of the criteria): no pre-edit baseline exists in this folder (`drafts/` is not a git repo, and no snapshot was found). I can show every ID is present, non-empty, and that the answers file has no job-source text. I cannot show byte-for-byte equality with the pre-edit text.
- Fix to close it: restore a pre-edit copy from the Obsidian vault or Time Machine to diff against, or accept the criteria as the standard.

---

## Check 4: damage to tables

Command (per-table pipe-count check: each data row's `|` count must equal its header's `|` count, separator rows skipped):
```
python3 (inline) over: jackson-questionnaire-2026-11-02.md, section-a, section-b, section-c, questionnaire-answers-2026-11-02.md
```
Output:
```
jackson-questionnaire-2026-11-02.md: rows keyed 153, pipe-mismatch rows: 0
section-a-kinds-of-work.md: rows keyed 53, pipe-mismatch rows: 0
section-b-domains-and-problems.md: rows keyed 66, pipe-mismatch rows: 0
section-c-conditions-values-path.md: rows keyed 34, pipe-mismatch rows: 0
questionnaire-answers-2026-11-02.md: answers rows checked 152, mismatch 0
```
Result: PASS. No broken table rows.

Other damage observed (not table breakage):
- Note cells on C2-02 (master line 232 and section-c line 42) mix a live StaffEng source sentence with the "company career-ladder source removed 2026-11-03" removal note. Readable, but the row now carries both. See P2.

---

## Problems

**P1. Residual job-derived source wording (blocks PASS).** Master line 10 (`jackson-questionnaire-2026-11-02.md`) reads: "your own words, the role research, or an official page. ... "(title-derived)" means the source gave only a job title."
- Why it fails: "the role research" is still presented as a live source type, and "job title" is a job-derived source class. Neither is one of the allowed removal notes.
- Fix: change line 10 to "your own words or an official page" and delete the "(title-derived)" sentence. Then remove the `(title-derived)` legend text entirely, since its one hit is that sentence. Re-run Check 2 and Check 4 after the edit.

**P2. StaffEng career-ladder sourcing remains (judgment call, not failed by the listed patterns).** Rows C1-23, C2-02 through C2-10 cite the StaffEng archetypes page. The removed source was a "company career-ladder" built from one company. StaffEng is not a company, so it is not on the forbidden list. But it is a career-ladder-style source, and the files do not establish whether it was built from job postings.
- Fix: Jackson decides whether StaffEng counts as a career-ladder source. If yes, remove StaffEng citations from those 11 rows, then clean the C2-02 Note cell so it holds only the removal note. If no, record that decision in the status sentence so the next check does not re-open it.

**P3. No pre-edit baseline.** See the Check 3 limitation. Fix: diff against a pre-edit snapshot from Time Machine or the vault, or accept the criteria as the standard for "intact".

**P4. Not a failure: careertech.org link.** The Advance CTE career-clusters URL in master line 104 and section-b line 5 is an education taxonomy, not a job source. Noted for completeness.

---

Files read or run: `drafts/` questionnaire files (5), `drafts/questionnaire-answers-2026-11-02.md`, `HANDOFF.md` (read in full per project CLAUDE.md). No file was modified except this receipt.
