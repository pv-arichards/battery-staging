---
title: "Pay sources: Levels.fyi and BLS Occupational Outlook Handbook"
type: source
created: 2026-11-03
updated: 2026-11-03
status: draft
author: llm
bibkey: levels-2026-pay-sources
tags: [pay, levels-fyi, bls]
original_unavailable:
  form: html-only
  note: "Web pages on levels.fyi and bls.gov, opened 2026-11-03 with WebFetch (page text returned as a summary by the fetch tool). No PDF issued. Cite by page and tab."
---

# Pay sources

Only pay is taken from these pages; nothing else from them is recorded. All four pages opened 2026-11-03. Figures below are what the fetch returned; they are listed so a checker can match them on the page, and are not the pay table for any type (that is Task 15).

| Source | Link | What it measures | Date opened |
|---|---|---|---|
| Levels.fyi, ML / AI Software Engineer pay, United States (USD) | https://www.levels.fyi/t/software-engineer/focus/ml-ai | Total compensation = base salary plus annualized stock plus bonus, as self-reported by professionals (the page says submissions are checked against offer letters and W-2s and reviewed before publication). Group: ML / AI software engineers, United States. | 2026-11-03 |
| BLS Occupational Outlook Handbook, Data Scientists, Pay tab | https://www.bls.gov/ooh/math/data-scientists.htm#tab-5 | Median annual wage for the occupation, May 2025: half of workers earned more, half less; also the lowest 10 percent and highest 10 percent cut points. | 2026-11-03 |
| BLS Occupational Outlook Handbook, Computer and Information Research Scientists, Pay tab | https://www.bls.gov/ooh/computer-and-information-technology/computer-and-information-research-scientists.htm#tab-5 | Same measure (median annual wage, May 2025, with lowest and highest 10 percent cut points) for this occupation. | 2026-11-03 |
| BLS Occupational Outlook Handbook, Software Developers, Quality Assurance Analysts, and Testers, Pay tab | https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm#tab-5 | Same measure, May 2025, reported for three groups: software developers, software quality assurance analysts and testers, and the combined group. | 2026-11-03 |

## Figures the pages showed (pay only)

Levels.fyi, ML / AI Software Engineer, United States, total compensation, page last updated November 2, 2026 (per the page):
- Median $250,888; 25th percentile $170,000; 75th percentile $374,750; 90th percentile $517,000 (exact figures from the visible page text via the fetch tool; the page's raw HTML carries rounded values, e.g. 251000, 375000)
- Sample: 5,839 salaries reported
- The summary was not broken down by level or years of experience; the full page offers level and city filters.
- Note from the page: sites that report base salary alone show lower figures for the same roles, because they leave out stock and bonus.

BLS, Data Scientists (page title "Data Scientists : Occupational Outlook Handbook: : U.S. Bureau of Labor Statistics", last modified August 27, 2026):
- Median annual wage $120,230 (May 2025); lowest 10 percent earned less than $67,240; highest 10 percent earned more than $199,130

BLS, Computer and Information Research Scientists (last modified August 27, 2026):
- Median annual wage $140,300 per year ($67.45 per hour, from the page's Quick Facts box, not the Pay tab) (May 2025); lowest 10 percent earned less than $82,200; highest 10 percent earned more than $230,630

BLS, Software Developers, Quality Assurance Analysts, and Testers (last modified August 27, 2026), May 2025:
- Software developers: median $135,980; lowest 10 percent less than $82,460; highest 10 percent more than $214,670
- Software quality assurance analysts and testers: median $104,300; lowest 10 percent less than $61,440; highest 10 percent more than $167,010
- Combined group: median $134,040

## What differs between the two kinds of source (plain words)

- Levels.fyi measures total pay (base plus stock plus bonus) reported by individual people, so it runs higher and is not a government count.
- BLS measures the middle wage for a whole occupation from a government survey; the page's median is "half earned more, half less". The page does not say whether stock is included, so that is not stated here (ⁱⁿᶠ: the fetch did not return it; Fix: the Task 15 checker opens the BLS pay tab and reads the definition of wage used).

## BibTeX (belongs in output/bibtex/references.bib; not added there, logged deviation)

```bibtex
@misc{levels-2026-pay-sources,
  author       = {{Levels.fyi}},
  title        = {ML / AI Software Engineer pay, United States},
  year         = {2026},
  howpublished = {\url{https://www.levels.fyi/t/software-engineer/focus/ml-ai}},
  note         = {Opened 2026-11-03}
}

@misc{bls-2026-ooh-data-scientists-pay,
  author       = {{U.S. Bureau of Labor Statistics}},
  title        = {Data Scientists: Occupational Outlook Handbook, pay},
  year         = {2026},
  howpublished = {\url{https://www.bls.gov/ooh/math/data-scientists.htm}},
  note         = {Opened 2026-11-03; last modified 2026-08-27}
}

@misc{bls-2026-ooh-research-scientists-pay,
  author       = {{U.S. Bureau of Labor Statistics}},
  title        = {Computer and Information Research Scientists: Occupational Outlook Handbook, pay},
  year         = {2026},
  howpublished = {\url{https://www.bls.gov/ooh/computer-and-information-technology/computer-and-information-research-scientists.htm}},
  note         = {Opened 2026-11-03; last modified 2026-08-27}
}

@misc{bls-2026-ooh-software-developers-pay,
  author       = {{U.S. Bureau of Labor Statistics}},
  title        = {Software Developers, Quality Assurance Analysts, and Testers: Occupational Outlook Handbook, pay},
  year         = {2026},
  howpublished = {\url{https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm}},
  note         = {Opened 2026-11-03; last modified 2026-08-27}
}
```
