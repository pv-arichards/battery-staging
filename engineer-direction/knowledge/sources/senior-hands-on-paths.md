---
title: "Senior hands-on growth paths: tech lead, architect, staff engineer"
type: source
created: 2026-11-03
updated: 2026-11-03
status: draft
author: llm
bibkey: senior-2026-hands-on-paths
tags: [task-3b, senior-hands-on, tech-lead, architect, staff-engineer]
---

# Senior hands-on growth paths (Task 3b)

Date every page below was opened: 2026-11-03. Label key: ˢʳᶜ = page opened in this task; ⁱⁿᶠ = not shown on the page I opened (reasoning or memory).

No company pages about hiring, pay or job growth are used. Plan deviation (logged): nothing was added to `output/bibtex/references.bib`; the BibTeX entries are in the block at the end of this file.

## Paths

| Path | What the work is day to day (plain words) | How it differs from a people-manager role | Sources (links) | Source type | Date opened |
|---|---|---|---|---|---|
| Tech lead | Guides how one team (or a few) builds its product: makes technology decisions, sets priorities, keeps the team moving, carries the team's context, works closely with the product manager. Most tech leads are also individual contributors (S1), but hand off more of the work as the team grows (S1) and delegate most complex projects to help teammates grow (S2). ˢʳᶜ | A tech lead owns the technical side; the manager owns the people side (performance, happiness and career growth of each person, hiring, handling low performers). The two usually work as a pair. On a small team one person can do both and is called a "tech lead manager"; that combined job is a manager job and is out of scope here. ˢʳᶜ | [S1] https://abseil.io/resources/swe-book/html/ch05.html ; [S2] https://staffeng.com/guides/staff-archetypes/ | S1: published book chapter (free online edition). S2: published book chapter (book's official site). | 2026-11-03 |
| Architect | Owns the design of a large, long-lived technical area (for example storage, APIs, or the whole system). Makes design choices, checks them, writes them down, weighs trade-offs between qualities such as speed, security and ease of change, and checks the finished system still matches the design. Must also stay in touch with users and with the developers, and not work alone. Whether architects write code differs by company. ˢʳᶜ | Influence comes from design decisions and earned trust, not from managing people. The sources I opened do not compare architect and manager directly; the pages are silent on that point. | [S3] https://philippe.kruchten.com/wp-content/uploads/2010/05/kruchten_2008_journal-of-systems-and-software.pdf ; [S4] https://www.sei.cmu.edu/library/software-architecture-in-practice-fourth-edition/ ; [S4b] http://www.sei.cmu.edu/software-architecture/ ; [S2] https://staffeng.com/guides/staff-archetypes/ (Architect archetype) | S3: peer-reviewed journal paper (Journal of Systems and Software). S4: published textbook, official page. S4b: research-institute web page (CMU SEI). S2: published book chapter. | 2026-11-03 |
| Staff engineer | Individual contributor above senior engineer. Sets technical direction with other teams, joins cross-team decisions so engineering context is heard, takes on big unclear problems, mentors and sponsors other engineers, and does the hidden work that keeps teams shipping. Writes less code than earlier in their career, and still reads and reviews a lot of coworkers' code (S5). S6 describes a Staff+ engineer as "a force multiplier". ˢʳᶜ | Stays technical ("unlike a people manager, you still have a very technical slant", as quoted on the page) and has no direct reports ⁱⁿᶠ. Influence comes through technical strategy, sponsorship and judgment across teams. Time spans are longer: weeks, months, years. ˢʳᶜ | [S5] https://staffeng.com/guides/what-do-staff-engineers-actually-do/ ; [S6] https://noidea.dog/staff ; [S7] https://staffeng.com/book | S5: published book chapter (book's official site). S6: published book's official site (outline of the book). S7: book's official page. | 2026-11-03 |

## Per-source notes

- **S1** Fitzpatrick ⁱⁿᶠ (editor MacNamara ⁱⁿᶠ; both names are not in the page text I opened), chapter "How to Lead a Team", *Software Engineering at Google*. Page shows no publication year; the year in the BibTeX is ⁱⁿᶠ (my memory: 2020, O'Reilly). It is the source for the tech lead versus manager split above. ˢʳᶜ
- **S2** Will Larson, "Staff archetypes", from *Staff Engineer: Leadership beyond the management track*. Page shows only "© Will Larson 2025"; the book year 2021 comes from S7. It lists Tech Lead, Architect, Solver, Right Hand. The page says little about engineering managers; the only contrast is that "Tech Lead Manager" sits on the manager ladder. ˢʳᶜ
- **S3** Kruchten 2008, "What do software architects really do?", J. Systems and Software 81(12), 2413-2416, doi 10.1016/j.jss.2008.08.025. Opened as PDF and text read. Says architects balance three kinds of focus: outwards (listening to customers and users, watching technology, long-term vision), inwards (driving the development teams), and internal (making, validating and documenting design choices). It also warns against architects who work in an "ivory tower". ˢʳᶜ
- **S4** Bass, Clements, Kazman, *Software Architecture in Practice*, 4th ed., Addison-Wesley ⁱⁿᶠ, 2021 ⁱⁿᶠ (year and publisher not shown on the page text I opened). Lists designing, analyzing, evolving and managing architecture, and optimizing quality attributes. This is the only page that mentions machine learning among the architect's domains. ˢʳᶜ
- **S4b** SEI "Software Architecture" page. No publication date, only a 2026 copyright. It describes practices (documenting, weighing trade-offs, checking the system matches the design), not a day-in-the-life; used only as support for the architect row. ˢʳᶜ
- **S5** Will Larson, "What do Staff engineers actually do?" Five shared areas: technical direction, mentorship and sponsorship, engineering perspective, exploration, being glue. The page gives no direct manager comparison; the contrast in the table is built from its content and one quote. ˢʳᶜ
- **S6** Tanya Reilly's book site (title *The Staff Engineer's Path*). Page names three parts: big picture thinking, project execution, leveling up. It states no publisher or year; the year in the BibTeX is ⁱⁿᶠ. It does not describe manager differences in detail. ˢʳᶜ
- **S7** Book page for *Staff Engineer: Leadership beyond the management track*, Will Larson, © 2021. It does not describe daily work; it is used only for the book's identity and year, and it frames staff as a path that stays out of management. ˢʳᶜ

## Count of sources per path

- Tech lead: 2 (S1, S2) that describe the work. S2 and S5-S7 share an author for staff; S6 is a different author for staff.
- Architect: 3 (S3, S4, S4b) plus the Architect archetype in S2.
- Staff engineer: 3 (S5, S6, S7); S5 and S6 describe daily work, S7 is identity only. This still gives 2 day-to-day sources from two different authors.

## Weak points (each with a fix)

- Doubt: tech lead has only two sources and both are books from big-tech practice, not research. Fix: Task 3 checker or a later pass may add a research paper on team leads.
- Doubt: the pages for architect, and for staff vs manager, do not compare directly with a manager. Fix: the table says so; a later pass can open the manager half of S1 (already covers tech lead vs manager) as the model for that contrast.
- Doubt: year for S1 and S6 is not on the pages. Fix: confirm from the publisher page, or leave marked ⁱⁿᶠ.

## People-manager roles left out, with reason

Roles whose main job is managing people are left out. An engineering manager is the person responsible for the performance, happiness and professional development of the engineers on a team; a tech lead manager is a tech lead who also does that; a director manages managers. They are out because Jackson's scope rule says people-manager roles are out of scope (`engineer-direction/CLAUDE.md`: "Out of scope: people-manager roles"). They appear above only as the thing each path is compared against. ˢʳᶜ (the rule); the one-line role definitions are from S1 for engineering manager and tech lead manager, and ⁱⁿᶠ for director.

## Pages opened but not used as day-to-day sources

- https://patkua.com/blog/talking-with-tech-leads/ : opened; book site for *Talking with Tech Leads*. Gives four topic areas only, no day-to-day description and no manager comparison, so it is not counted.
- https://www.computer.org/education/bodies-of-knowledge/software-engineering : opened; confirms SWEBOK v4.0 (2024) has a Software Architecture chapter. No day-to-day content, so it is not counted.

## Pages that could not be opened

- https://www.oreilly.com/library/view/the-staff-engineers/9781098118723/ : HTTP 403.
- https://www.iso.org/standard/50508.html (ISO/IEC/IEEE 42010) : HTTP 403.
- https://www.sciencedirect.com/science/article/pii/S0164121208000988 (Kruchten, publisher page) : HTTP 403. The author's own PDF copy (S3) was opened instead.

## BibTeX

```bibtex
@misc{senior-2026-hands-on-paths,
  title = {Senior hands-on growth paths: tech lead, architect, staff engineer (source notes)},
  note = {Project source page, engineer-direction, knowledge/sources/senior-hands-on-paths.md},
  year = {2026}
}

@incollection{fitzpatrick-2020-lead-a-team,
  author = {Fitzpatrick, Brian},
  editor = {MacNamara, Riona},
  title = {How to Lead a Team},
  booktitle = {Software Engineering at Google},
  year = {2020},
  note = {Author, editor and year not shown on the page text opened; from memory (inferred). Opened 2026-11-03},
  url = {https://abseil.io/resources/swe-book/html/ch05.html}
}

@incollection{larson-2021-staff-archetypes,
  author = {Larson, Will},
  title = {Staff archetypes},
  booktitle = {Staff Engineer: Leadership beyond the management track},
  year = {2021},
  note = {Page shows copyright 2025; book year 2021 from the book page. Opened 2026-11-03},
  url = {https://staffeng.com/guides/staff-archetypes/}
}

@incollection{larson-2021-what-staff-engineers-do,
  author = {Larson, Will},
  title = {What do Staff engineers actually do?},
  booktitle = {Staff Engineer: Leadership beyond the management track},
  year = {2021},
  note = {Page shows copyright 2025; book year 2021. Opened 2026-11-03},
  url = {https://staffeng.com/guides/what-do-staff-engineers-actually-do/}
}

@book{larson-2021-staff-engineer-book,
  author = {Larson, Will},
  title = {Staff Engineer: Leadership beyond the management track},
  year = {2021},
  note = {Opened 2026-11-03},
  url = {https://staffeng.com/book}
}

@book{reilly-2022-staff-engineers-path,
  author = {Reilly, Tanya},
  title = {The Staff Engineer's Path},
  year = {2022},
  note = {Year and publisher not shown on the site opened (inferred). Opened 2026-11-03},
  url = {https://noidea.dog/staff}
}

@article{kruchten-2008-what-architects-do,
  author = {Kruchten, Philippe},
  title = {What do software architects really do?},
  journal = {Journal of Systems and Software},
  volume = {81},
  number = {12},
  pages = {2413--2416},
  year = {2008},
  doi = {10.1016/j.jss.2008.08.025},
  url = {https://philippe.kruchten.com/wp-content/uploads/2010/05/kruchten_2008_journal-of-systems-and-software.pdf}
}

@book{bass-2021-software-architecture-in-practice,
  author = {Bass, Len and Clements, Paul C. and Kazman, Rick},
  title = {Software Architecture in Practice},
  edition = {4},
  publisher = {Addison-Wesley Professional},
  year = {2021},
  note = {Year and publisher not shown on the page (inferred); the page shows "fourth edition". Opened 2026-11-03},
  url = {https://www.sei.cmu.edu/library/software-architecture-in-practice-fourth-edition/}
}

@misc{sei-2026-software-architecture,
  author = {{Software Engineering Institute, Carnegie Mellon University}},
  title = {Software Architecture},
  year = {2026},
  note = {No publication date on page; 2026 is the footer copyright. Opened 2026-11-03},
  url = {http://www.sei.cmu.edu/software-architecture/}
}
```
