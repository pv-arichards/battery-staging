# Precedent and evidence for tracking learning, wins and lessons (engineer growth and promotion)

Date: 2026-10-07. Labels: [Sourced] = opened this session; [Inference]; [Judgment]; [Unverified] = remembered, or known only from a search-result summary (page not opened).

## Source list

External (opened this session):
- P6-1 Julia Evans, "Get your work recognized: write a brag document", 2019-06-28. https://jvns.ca/blog/brag-documents/ . Opened via `curl --resolve` (the WebFetch tool could not resolve the host); raw HTML saved to the scratchpad.
- P6-2 Will Larson, staffeng.com, "Promotion packets". https://staffeng.com/guides/promo-packets
- P6-3 Signal AI engineering progression framework, Senior Engineer II. https://engineering.signal-ai.com/progression-fwk/senior_ii
- P6-4 HackerOne engineering blog, "Why I Keep a Brag Document". https://www.hackerone.com/engineering/brag-document
- P6-5 progression.fyi (redirect check). https://www.progression.fyi/ -> 301 -> https://careerminds.com/job-architecture

External (NOT opened; known only from search-result summaries, so [Unverified]):
- P6-6 Di Stefano, Gino, Pisano, Staats, "Learning by Thinking". https://papers.ssrn.com/abstract=2414478 (WebFetch 403)
- P6-7 Amabile and Kramer, progress principle. https://hbswk.hbs.edu/item/6685.html (WebFetch 403)
- P6-8 Exley and Kessler, "The Gender Gap in Self-Promotion" (NBER); Gross et al. 2021, J. Organizational Behavior. Found via web search, no URL opened.
- P6-9 GitLab engineering career matrix. https://handbook.gitlab.com/handbook/engineering/careers/matrix/senior (opened; page body not in the extracted text, only the nav)
- P6-10 Rent the Runway ladder and Duo ladder (search summary only: https://duo.com/blog/engineering-the-business-duos-software-engineering-ladder; the fetch returned the blog index, not the post)
- P6-11 Roediger and Karpicke 2006 PDF (fetch failed: expired certificate); Bjork and Bjork 2011 PDF (opened, but compressed binary, text unreadable). Both rest on EVIDENCE.md.

Skills (local, opened). Base path `B` = `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm`
- P6-S1 supermatt teach: `B/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/teach/SKILL.md`
- P6-S2 supermatt teach record format: `B/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/teach/LEARNING-RECORD-FORMAT.md`
- P6-S3 supermatt retro: `B/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/retro/SKILL.md`
- P6-S4 learning-planner: `B/plugin_01VvtuZnwbeCFqTfAosiYHwV/skills/learning-planner/SKILL.md`
- P6-S5 alexandria-teach / -librarian / -recall: `B/plugin_013oEGaR2ckRuNhJtiNGkS7n/skills/alexandria-{teach,librarian,recall}/SKILL.md`
- P6-S6 deep-learn: `/Users/andre.richardson/Documents/jackson-richards/.claude/skills/deep-learn/SKILL.md`
- loop-and-gate-foundation: NOT FOUND (see Q5 Gaps).

Codebase (local, opened):
- P6-C1 `/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md`
- P6-C2 `/Users/andre.richardson/Documents/jackson-richards/PROFILE.md`
- P6-C3 `/Users/andre.richardson/Documents/jackson-richards/RESOURCES.md`
- P6-C4 Alexandria schema: `B/plugin_013oEGaR2ckRuNhJtiNGkS7n/docs/VAULT-SCHEMA.md`

---

## 1. Brag documents: fields and promotion use

### Takeaway
Julia Evans' brag document is a dated list of work with impact, plus goals and a "what you learned" section. She says it helps manager advocacy and reflection. The evidence that it works is her own experience and that of colleagues, not measured outcomes.

### Cited Findings
- Published 2019-06-28. Premise: important work is not always remembered or rewarded; you forget what you did in six months, and so does your manager, who must justify a promotion to others. [Sourced] [P6-1](https://jvns.ca/blog/brag-documents/)
- Tactic: keep a document listing accomplishments and share it with your manager and peer reviewers; helps manager transitions. [Sourced] [P6-1](https://jvns.ca/blog/brag-documents/)
- Evans says it was more useful for reflection than for promotion ("But they've definitely helped with promotions!"). The reflection questions: what am I proud of, themes, what to do more or less, which projects had the intended effect, what to do differently. [Sourced] [P6-1](https://jvns.ca/blog/brag-documents/)
- Template sections: Goals for this year; Goals for next year; Projects (contributions, impact with numbers, results filled in later); Collaboration and mentorship; Design and documentation; Company building; **What you learned** (skills acquired, suggested by Julian); Outside of work. One document per year, 5-10+ pages is fine. [Sourced] [P6-1](https://jvns.ca/blog/brag-documents/)
- Cadence: some update every 2 weeks; Evans prefers one marathon session every 6 months or year. Group practices: a "brag workshop" (1-2 h write, 1 h pair review to make impact explicit) and biweekly update sessions. [Sourced] [P6-1](https://jvns.ca/blog/brag-documents/)
- Fuzzy work (code quality, on-call, tech debt): record the goal, what you did, and effects "even if indirect". Warns against writing "I shipped X" without the "which caused Y". [Sourced] [P6-1](https://jvns.ca/blog/brag-documents/)
- Credit: Evans thanks Will Larson for encouraging her to start one. [Sourced] [P6-1](https://jvns.ca/blog/brag-documents/)
- HackerOne author: a brag document lists accomplishments, achievements, future goals, and tracks work, impact, pride, and steps toward goals; says "getting promoted" is not its goal, but it can help a manager make a promotion case. No outcome data given. [Sourced] [P6-4](https://www.hackerone.com/engineering/brag-document)

### Inferences
- [Inference] A tracker entry for a win needs at least: date, what you did, your role, impact (a number or a result), evidence link (PR, ticket, doc), and a theme or competency tag. These come straight from P6-1's "Projects" and "fuzzy work" guidance.
- [Inference] "What you learned" is already a section in the original template, so lessons and wins can share one log (P6-1), rather than needing two systems.

### Gaps
- Evans' post gives no data on promotion outcomes. See Q6.

---

## 2. Public career ladders and competency matrices

### Takeaway
Public ladders organise engineer-to-senior growth into a small set of dimensions with level-by-level expectations. I opened one in full (Signal AI). progression.fyi no longer resolves to a ladder index. Planview's ladder was not found.

### Cited Findings
- Signal AI framework: 7 levels (Associate Engineer, Engineer, Senior Engineer, Senior Engineer II, Staff, Principal, Head of Technology). The Senior II page (last edited Jan 11, 2023) uses three dimensions: Influential Impact, Technical Mastery, Behavioural Approach, plus Scope, Summary, Key Takeaway. Senior II examples: solves the team's hardest problems, handles production incidents, improves engineering standards, coaches and mentors, communicates intent across teams. [Sourced] [P6-3](https://engineering.signal-ai.com/progression-fwk/senior_ii)
- Staffeng promo packet (Staff level, not Senior): Staff projects, high-leverage improvements, quantifiable impact, mentorship, glue work, advocates, gaps. [Sourced] [P6-2](https://staffeng.com/guides/promo-packets)
- **Brief's lead is wrong or stale:** `https://www.progression.fyi/` returns 301 to `https://careerminds.com/job-architecture`, a vendor product page for job architecture that does not mention progression.fyi or engineering ladders. [Sourced] [P6-5](https://careerminds.com/job-architecture)
- GitLab, Rent the Runway, Duo: a search summary says GitLab publishes per-level engineering competency pages, RTR (2015) was an early public ladder with cumulative expectations, and Duo collapsed to Technical, Communication, Leadership. [Unverified] [P6-9](https://handbook.gitlab.com/handbook/engineering/careers/matrix/senior), [P6-10](https://duo.com/blog/engineering-the-business-duos-software-engineering-ladder). The GitLab Senior page was fetched but its body fell past the extracted text, so no GitLab claim is Sourced.
- Search-summary claim that mid-level to senior takes 3-5 years is from a blog-style source and not opened. [Unverified]

### Inferences
- [Inference] Across the one opened ladder, "senior" shifts from doing assigned work to owning hard problems, standards, mentoring, and cross-team communication. Andre's tracker could tag each win with one of three dimensions: impact, technical mastery, behaviour.
- [Judgment] Use Planview's own ladder as the tag set once Andre gets it from his manager; use Signal AI's three dimensions as a placeholder.

### Gaps
- Planview ladder: **not found.** Searches tried: "Planview engineering career ladder levels software engineer senior" (results: job postings, Glassdoor interview pages, an unrelated NatWest "Planview" posting). Next step: ask manager or HR for the internal leveling document.
- progression.fyi index: not found (redirect above). Searches tried: fetch of the root URL only. Fix: search for a replacement list of public ladders.
- GitLab senior page body, RTR ladder text: not opened.

---

## 3. Will Larson and expert guidance on recording impact

### Takeaway
Larson's promo packet is a living document started long before promotion and reviewed with the manager; it records projects, impact, mentorship, glue work, advocates and gaps. He encouraged the brag-document practice (per Evans).

### Cited Findings
- Start the packet "long before" you expect promotion, like a brag document; update it in performance-oriented 1:1s; keep it current across manager changes; optimise it as a steering guide, not an archive. [Sourced] [P6-2](https://staffeng.com/guides/promo-packets)
- Each project entry: what you did, impact (well-defined goal), what made it complex; keep short and link out to design docs. Advocates entry: one sentence plus data. Gaps: one sentence each with how you will address it. [Sourced] [P6-2](https://staffeng.com/guides/promo-packets)
- Search found no Larson post titled "brag document" or "work log". [Unverified] (search summary only)

### Inferences
- [Inference] "Gaps" with an action maps directly onto a learning-goal entry: gap, why it matters, how addressed, status.
- [Inference] Advocates (who knows my work) is a field the Evans template lacks; useful for promotion evidence.

### Gaps
- Larson's blog `lethain.com/promo-packets/` was not opened separately; staffeng.com is the same content per search summary.

---

## 4. Learning-science evidence and cross-check of EVIDENCE.md

### Takeaway
EVIDENCE.md already supports retrieval practice, spacing, desirable difficulty, and expertise reversal, each with quotes. I could not re-open the primary pages this session (cert error, compressed PDF, 403), so I cite the local lines rather than re-verify them. Nothing in E1-E13 covers logging or reflection on work experience.

### Cited Findings
- Retrieval beats rereading at delayed tests; after 1 week 61% vs 40% (Roediger and Karpicke 2006). [Sourced] as local file claim: `/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md:25-36`. I did not re-open the PDF (certificate expired).
- Dunlosky et al. 2013 rates practice testing and distributed practice "high utility"; rereading, summarisation, highlighting "low". `/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md:63-75` (also 38-49 for spacing).
- Bjork and Bjork 2011: desirable difficulties; retrieval vs storage strength. `/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md:108-121`. The PDF opened but its text was unreadable, so this is not independently re-verified.
- Kalyuga et al. 2003: worked examples for novices, fade for experts. `/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md:90-106`.
- CAST UDL 3.0: multiple means of engagement, representation, action and expression; research base "not checked independently" (E10 note). `/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md:145-165`.
- Working memory about four chunks: `/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md:77-88`.
- ADHD: working-memory deficit meta-analysis; testing effect about equal in a small word-list study (25 ADHD, 75 control); ADHD-specific design tips "Unverified". `/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md:191-210`. Andre's own profile calls the low-load approach an [Inference], untested for him: `/Users/andre.richardson/Documents/jackson-richards/PROFILE.md:41-43`. No ADHD-specific benefit of a wins log is claimed here.
- Reflection (Di Stefano et al.): per a search summary, 10 experiments (N=4,340) plus a field study where employees who spent the last 15 minutes of each training day writing and reflecting scored 23% higher on the final test. [Unverified] (SSRN 403) [P6-6](https://papers.ssrn.com/abstract=2414478)
- Progress and small wins (Amabile and Kramer): per a search summary, about 12,000 diary entries from 238 people; progress on meaningful work drove motivation and mood; setbacks weighed 2-3 times more; sample about 85% degree-holders. [Unverified] (HBS 403) [P6-7](https://hbswk.hbs.edu/item/6685.html)

### Inferences
- [Inference] A lesson entry becomes retrievable practice if each carries a one-line "question this answers" that a future recall quiz can use (links E1, E2, E4).
- [Inference] Spaced review of old lessons is already in deep-learn Step "Retention between sessions" (`/Users/andre.richardson/Documents/jackson-richards/.claude/skills/deep-learn/SKILL.md:130-131`); a tracker needs a `last_reviewed` date so spacing can be scheduled.

### Gaps (missing for software-engineering skill tracking)
- No entry in EVIDENCE.md on reflection or journaling at work (candidate: P6-6, needs a readable copy).
- No entry on small wins and motivation (candidate: P6-7).
- No entry on transfer to programming skill; all E-entries cite verbal recall or student settings (E13 uses word lists, line 203). Fix: find studies on retrieval practice in programming or on-the-job learning.
- No entry on deliberate practice or feedback in expertise growth.
- CAST research base unchecked (EVIDENCE.md line 161).

---

## 5. Local skills: what each records, format, and how a win or lesson would be captured

### Takeaway
Every skill records learning, not wins. Only learning-planner has a goals and a "key takeaways" log, and alexandria has a typed schema. None has a promotion or impact field. loop-and-gate-foundation could not be found on disk.

### Cited Findings
- **supermatt teach** [P6-S1]. Records MISSION.md, TERMS.md, RESOURCES.md, NOTES.md, `learning-records/*.md`, `lessons/*.html`, `reference/*.html` (lines 13-22 of SKILL.md). Learning records are markdown, `0001-slug.md`, "loosely equivalent to architectural decision records" (line 19). Format [P6-S2]: title plus 1-3 sentences, optional Status, Evidence, Implications; written on demonstrated understanding, disclosed prior knowledge, a corrected misconception, or a mission shift (LEARNING-RECORD-FORMAT.md lines 7-36). It excludes "session-by-session activity logs" (line 42). Capture of a lesson learned: a misconception-corrected learning record, with superseding via Status (line 44-46). Capture of a win: only as "demonstrated genuine understanding" (line 33); no impact or evidence-link field beyond optional Evidence. Also states each lesson should give "a single tangible win" (SKILL.md line 55), but that is a teaching design goal, not a stored field.
- **supermatt retro** [P6-S3]. Reviews a coding session for friction (navigation, automated checks, coding standards, drift, tool economy, information access; lines 17-26) and proposes changes to the agent's environment; presents candidates to the user (line 30). No file format of its own; output is a presented candidate list. A "lesson learned" can be captured as a grounded candidate (step 4, line 28), but it targets agent steering files, not Andre's skills. It does not record wins.
- **learning-planner** [P6-S4]. Files: `learning-goals.md` (long and short-term goals as checkboxes), `learning-log.md` (appended phase summaries), `YYYYMMDD-<topic>/phase-plan.md` and numbered item files (SKILL.md lines 24-38, 126-154, 186-252). Phase summary fields: Completion Status, Key Takeaways (2-4 bullets), Challenges and Open Questions, Emerging Interests, Recommendations for Next Phase (lines 290-321). Win capture: a completed phase plus Key Takeaways. Lesson capture: Key Takeaways and Challenges. Includes self-check questions per phase (lines 208-213), which fit retrieval practice. Chinese-language triggers in places; Obsidian-flavoured markdown.
- **alexandria** [P6-S5, P6-C4]. Markdown vault with YAML frontmatter on each session note: project, title, date, depth, concepts[], files[], commit, sources[], quizScore, supersedes, schemaVersion (VAULT-SCHEMA.md lines 45-59); plus `_glossary.md`, `_index.md`, cross-project `_Concepts/` (lines 9-21). Teaches code and saves lessons only on explicit "alexandria" invocation (SKILL.md descriptions). Recall runs a script for search and a drift check (recall SKILL.md lines 47-60, 96-111). Lesson capture: yes, strong (concepts, commit, drift). Win capture: none; the schema has no impact or evidence field. Writes go through `scripts/vault.py` only (librarian line 8).
- **deep-learn** [P6-S6]. Per topic: MISSION.md, GLOSSARY.md, `lessons/`, `reference/`, `learning-records/0001-*.md` (lines 149-159). Learning records are 1-3 sentences, written when Andre uses something non-trivial, discloses knowledge, a misconception is corrected, a "wait" pattern repeats, or his goal shifts (lines 135-141). "Coverage alone doesn't count as learning" (line 143). Win capture: only "shows he can use something non-trivial". It also contains the checker rule with receipts in `checks/` (lines 39-59).
- **Workspace files** [P6-C2, P6-C3]. PROFILE.md holds how Andre learns and open intake questions (`/Users/andre.richardson/Documents/jackson-richards/PROFILE.md:51-56`). RESOURCES.md lists trusted sources with one-line use notes (`/Users/andre.richardson/Documents/jackson-richards/RESOURCES.md:7-27`) and names Planview internal docs as a gap (line 26). Neither tracks wins or goals.
- **loop-and-gate-foundation:** **not found.** Searches tried: `find` for `SKILL.md` under paths containing `loop-and-gate-foundation` in `/Users/andre.richardson/.claude`, the whole `local-agent-mode-sessions` tree, and `jackson-richards/.claude`; `find -iname "*loop-and-gate*"` under `~/.claude` and the sessions tree; one full-filesystem `find -type d` which timed out. It appears in the session's skill list (`loop-and-gate-foundation:capture`, `:reflect`, `:improve`, `:profile-interview`) but its files were not located.

### Inferences
- [Inference] Reuse: learning-planner's goals file plus Key Takeaways log for learning goals; supermatt/deep-learn learning records for misconception-style lessons; Alexandria's frontmatter style (typed fields, supersedes) as the model for a tracker entry. None needs replacing.
- [Inference] Gap: no existing skill has a field for "impact" or "evidence link", the two fields brag documents and promo packets rely on (P6-1, P6-2). A new entry type for wins is not covered by any skill read.
- [Judgment] Smallest fit: add a `win` kind and an `impact` + `evidence` field to the existing deep-learn learning-record shape rather than adopting Alexandria's script-backed vault, which saves only on explicit invocation and is code-lesson specific.

### Gaps
- loop-and-gate-foundation SKILL.md: not located (see above). Fix: ask Andre for its install path, or look in a plugin cache not searched.
- Alexandria and learning-planner scripts (`scripts/vault.py`, etc.) were not read; only the SKILL.md and schema doc.

---

## 6. Evidence that a wins log improves promotion outcomes

### Takeaway
Only anecdotal. I found no study tracking promotion outcomes for people who keep a wins log.

### Cited Findings
- Evans: "they've definitely helped with promotions" and colleagues say they have done this "for a long time". This is personal and peer experience. [Sourced, anecdotal] [P6-1](https://jvns.ca/blog/brag-documents/)
- HackerOne author reports no promotion result and says promotion is not the goal. [Sourced, anecdotal] [P6-4](https://www.hackerone.com/engineering/brag-document)
- Adjacent research (not about logs): per a search summary, Exley and Kessler find gender gaps in self-rating, and Gross et al. 2021 (195 work groups) find self-promotion's link to promotability ratings depends on group self-promotion climate. [Unverified] [P6-8] (no page opened)

### Inferences
- [Inference] A log supports memory and manager advocacy (P6-1's mechanism); that is a plausible mechanism, not a measured effect.

### Gaps
- No longitudinal or controlled study of wins logs and promotion. Searches tried: "empirical study documenting accomplishments self-promotion performance review promotion outcomes employees"; "Will Larson brag document work log promotion". Fix: search for impression-management and promotion field studies, or state in any report that the justification is anecdotal.

---

## Corrections to the brief
- progression.fyi no longer serves a ladder index (301 to careerminds.com).
- jvns.ca could not be fetched with WebFetch or plain curl in this environment (DNS), but resolves with `curl --resolve`; the page content above is from that fetch.
- "Larson on brag documents": not found as a Larson post; the link is only Evans' thanks to Larson.
- loop-and-gate-foundation SKILL.md: not located.
