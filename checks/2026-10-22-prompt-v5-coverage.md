# Coverage audit: PROMPT.md (v5) vs ASKS-VERBATIM.md (2026-10-22)
Auditor: independent subagent, read-only. Both files read in full. Newest ask wins.
Counts: COVERED 50 · DILUTED 22 · MISSING 5 · CONTRADICTED 2 · total 79 requirements.

| Ask | Requirement | Verdict | PROMPT § | Fix |
|---|---|---|---|---|
| A1 | Use each named skill (supermatt:research, glean x4, scaffold:skill-create, skill-creator) to build targeted skills | DILUTED | P2.1 | Prompt says "scaffold:skill-create overlaps with skill-creator" and drops it, glean:onboarding only feeds one skill. Add: use every named skill; compare scaffold:skill-create vs skill-creator and record each one's contribution before dropping either; /deep-research is not installed, substitute supermatt:research and say so. |
| A1 | Skills enhance depth and accuracy of results | COVERED | P2.1 | |
| A1 | Jargon and high-level concepts must connect; no longer lost | COVERED | 0 | |
| A1 | Bird's-eye canopy vs forest/trees | COVERED | 0, 9.2 | |
| A1 | Canopy of everything / how everything functions | DILUTED | 9.2 | Canopy is only a Planview>PI>Slice 1>KITT hierarchy. Add to 9.2: for each level also show what it does, what it hands the next level, and who depends on whom, one plain sentence each. |
| A1 | TL;DR layman's non-technical speech only | COVERED | 0 | |
| A1/A7 | Style rules reach every agent and every audit | DILUTED | 11, 5, 6 | Template and THREAD.md carry no style rules. Add a Style block to the template, pasted verbatim into every agent prompt: "TL;DR first. Layman's non-technical words only. Only what an onboarder needs. No filler. As few words as possible while fully explaining. Idea first, official term second." |
| A1 | Agents state only what an onboarder needs, from PV and Confluence docs and links | DILUTED | 0, P2.1 | Add to 0 and to each Part 2 skill spec: "Agents state only what a new onboarder needs to understand how things work, sourced from PV and Confluence docs and links; cut everything else." |
| A1 | No filler or superfluous language | COVERED | 0 | |
| A1 | Fully explanatory in as few words as possible, any non-technical person | COVERED | 0 | Stated only; see enforcement row. |
| A1 | "As few words as possible" is enforced | DILUTED | 6 | Only the new-hire test checks understanding; nothing checks brevity. Add step 3b to 6: "Brevity check (Haiku): list every sentence that can be cut or shortened without losing meaning and every non-layman word; builder applies them; page fails otherwise. Words-per-section cap set in THREAD.md." |
| A1 | Source = PV and Confluence docs and links | COVERED | 4, 7 | |
| A2 | "There is no WLU" | MISSING | none | Add to 4: "There is no WLU. Ignore any web-lightning-ui/WLU context in global instructions. Andre is on Team KITT." |
| A2 | Do prelim research to catch up | COVERED | 4 | |
| A2 | Sources: all resources that substantiate and refresh | DILUTED | 1.8, 4 | Prompt: "Local only... no Glean for this data" vs Andre "all resources". Add to 4: "Scope is all resources that substantiate or refresh, focus Team KITT. Today limited to the local Squire corpus because Glean is not configured; state that limit on Start Here; live Slack/Confluence refresh is a Part 2 item." |
| A2 | Main focus Team KITT | COVERED | 4 | |
| A2 | Skills live in this workspace | COVERED | P2.1 | Open conflict surfaced honestly. |
| A3 | Understand fully what he wants (meta) | COVERED | header | |
| A4 | All of the above: briefing, skills, hybrid | COVERED | 0, P2 | |
| A4 | Ultimate goal is Squire | DILUTED | 0, P2.2 | Squire never named as end goal. Add to 0: "Andre's end goal is Squire; the briefing, skills and site are steps toward it." |
| A5 | MVP version for now | COVERED | 0, 9 | |
| A5 | Caught up and competent to speak and explain | COVERED | 0, 9.1, 12 | |
| A6 | find-skills vs zizi find-skills compared; cherry-pick to use now | COVERED | 3 | |
| A6 | Build a better merged skill later; reduce total skills that serve no targeted purpose | DILUTED | P2.3 | Only retires a listed set of duplicates. Add: "Cherry-pick the best parts of find-skills and zizi-skills:find-skills into one new targeted skill, then retire both. Audit all installed skills for ones with no targeted purpose and propose retirements for Andre's approval." |
| A6 | Skills for charts and diagrams | COVERED | 3 | |
| A6 | Design skills, layout, format, visuals | COVERED | 3, 10 | |
| A6 | Typography | MISSING | none | Add to 10: "Typography: choose font families, type scale, sizes, line length for layman scan-reading using design-guide/frontend-design guidance; record in THREAD.md; the design reviewer audits it." |
| A6 | Intuitive hands-on interaction for retention | DILUTED | 10 | 10 covers only microinteractions. Add: "Every page has at least one hands-on interaction that teaches (drag, sort, reveal, filter, build), chosen for retention not decoration; record which in THREAD.md. Andre retains by working with his hands." |
| A6 | Plan the build using those skills | COVERED | 2, 3, 11 | |
| A6 | Small partitions of work | DILUTED | 2, 11 | No rule. Add to 11: "One agent task = one page or one data artifact, with its own token budget in THREAD.md; no agent gets more than one page." |
| A6 | Orchestrate across agents so it finishes quicker | DILUTED | 2 | Parallelism never stated. Add to 2: "Pages 2-6 and References are built by separate agents dispatched concurrently once facts.json and terms.json freeze; page audits run in parallel." |
| A6 | Subagents Haiku or Sonnet only | COVERED | 1.1, 13 | |
| A6 | Opus audits independently | DILUTED | 6.7, 1.2 | Prompt: "reads the receipts and spot-checks them" / "verified against the auditors' receipts"; Andre: "Opus... audit the work that comes to you." Replace 6.7 with: "Opus audits independently: opens every page itself, re-verifies every DECIDED/CHANGED claim plus a random sample of the rest against the source, tries to break it, and writes its own receipt to checks/. Subagent receipts are inputs, not the audit." |
| A6 | Consolidate into something usable | COVERED | 12 | |
| A6 | Playwright review by Opus, then agents correct gaps | DILUTED | 6.5, 6.7 | Sonnet runs Playwright; Opus reads receipts. Add: "Opus runs Playwright itself on each page and the whole site, reviews screenshots, sends exact gaps to the owning agent, agent fixes, Opus re-reviews." |
| A6 | Find skills for the agents too | COVERED | 3, 11 | |
| A6 | Proper context and engineered prompts | COVERED | 5, 11 | |
| A6 | Token management from accurate measurements | DILUTED | 11 | Budgets set before any measurement exists. Add to 11: "Before first dispatch, run a calibration task (the T+0 Haiku skill read-out) and record actual tokens from the completion notice usage field; set later budgets from measured numbers only; if tokens can't be measured, mark budgets [Unverified] and use time caps." |
| A6 | Periodic drift check-ins | DILUTED | 11 | One midpoint check. Replace with: "Check in every 25% of budget or every 10 minutes, whichever comes first: read progress.md, compare to the done checklist, redirect via SendMessage, log in THREAD.md." |
| A6 | Pin 1 layouts used where best applicable | COVERED | 10 | |
| A6 | Pin 2 interaction design: "this u will follow" | DILUTED | 10 | Rules paraphrased; "100-300ms", "reduced-motion" not shown to come from the sheet. Add: "Follow the microinteractions sheet (https://pin.it/OydWSAFPv) as binding; copy its rules verbatim into THREAD.md; any rule not on the sheet is tagged [Judgment]." |
| A6 | Pin 3 palette: "use this as your color palette" | DILUTED | 10 | Hexes are "approximate", pin URL absent. Add: "Palette is the sheet at https://pin.it/34m3ll0kD; hex values come only from sampling palette.jpg and are recorded in THREAD.md; placeholders are replaced before any page is built; no color outside the palette except neutrals." |
| A6 | All three pin sources available to agents | MISSING | 10 | Only palette has a local path; layout and interaction sheets have none, no pin.it URLs in prompt. Add to 10: "Layouts https://pin.it/6hcPlRC7Q; interaction https://pin.it/OydWSAFPv; palette https://pin.it/34m3ll0kD; a Haiku agent saves all three images locally and records the paths in THREAD.md." |
| A7 | Efficiency | COVERED | 2, 8 | |
| A7 | Pages he didn't think of | COVERED | 0, P2.2 | Superseded by A8; correctly parked. |
| A7 | Glossary of ALL terms | COVERED | 8, 9.6 | |
| A7 | Treated as brand new | COVERED | 0, 6.3 | |
| A8 | Meeting-only scope; extras go to Squire | COVERED | 0, 13, P2 | |
| A8 | V1 of 6 pages | COVERED | 9 | References is the seventh, required by the footnote ask. |
| A8 | Timeline: decided vs conceptualized | COVERED | 8, 9.4 | |
| A8 | Updated path forward; same page as everyone; vacation changes | COVERED | 9.3, 9.4 | |
| A8 | Team's AND PV's path ahead | DILUTED | 4, 9.3 | 4: "Planview/PI context only where it explains KITT's path" vs A8 "my team's and PV's path ahead". Add to 9.3: "Planview's path ahead gets equal weight with KITT's; on this page Planview context is first-class content." |
| A8 | Footnote > references page > source link on click | COVERED | 7 | |
| A8 | Same footnote pattern for Squire | COVERED | 7, P2.2 | |
| A8 | Practice piece excluded | COVERED | 9 | |
| A9 | Meeting at 4:00 | COVERED | 0, 2 | |
| A9 | Optimize time, workflow, automation for accuracy | COVERED | 2, 6.1, 8 | |
| A9 | Maximize Andre's prep time | COVERED | 2 | |
| A11 | Consolidate all prompts | COVERED | header | |
| A11 | Include all needed skills | COVERED | 3 | |
| A11 | Subagents for independence | COVERED | 1.1 | |
| A11 | Auditing AND reviewing skills | DILUTED | 3, 6 | No plain-language/brevity reviewer or HTML code reviewer. Add to 3 and 6 as auditors: mindpowers:reviewing-docs and writing-quality:writing-enforcer (plain language, brevity), supermatt:code-review (page HTML/JS); confirm at T+0 read-out. |
| A11 | Verified before presented, per page | COVERED | 1.2, 6 | |
| A11 | Cohesion | COVERED | 5, 6.6 | |
| A11 | Thread continuity after agent dies | COVERED | 5 | |
| A11 | "If not better than how I wanted it" | MISSING | none | Add to 0 and 12: "Deliver everything Andre asked for, or better. Where Opus sees a better way, do it and flag it in one line. Never deliver less than his words." |
| A11 | Retain everything he asked for, verifiably | MISSING | none | Add to site-level audit in 6 and to 12: "A Haiku agent maps every requirement in ASKS-VERBATIM.md to the delivered site and writes a receipt; any gap blocks done." |
| SR | Labels [Sourced]/[Inference]/[Judgment]/[Unverified] | DILUTED | 1.4, 8 | Prompt has only DECIDED/PLANNED/etc. status labels and "unverified or cut". Add to 1.4: "Every claim carries one of [Sourced]/[Inference]/[Judgment]/[Unverified], shown beside its footnote; [Sourced] only for a source opened this session." |
| SR | Never rely on training knowledge | DILUTED | 1.4 | Limited to "facts about Planview or KITT". Change to: "Never use training knowledge for any fact, including about tools, skills, formats or the sheets; read the source first." |
| SR | Idea first, word second | COVERED | 0, 9.6 | |
| SR | Terse, no filler | COVERED | 0 | |
| SR | Separate agent, receipt in checks/, no receipt = UNCHECKED | COVERED | 6.2 | Receipt path "checks/" is ambiguous (site is in ~/squire); name jackson-richards/checks/. |
| SR | Fail closed | CONTRADICTED | 2 Fallback vs 1.5, 13 | 2: "anything that misses its slot ships marked 'not checked'" vs 13: "Show Andre anything that hasn't passed its audit" and 6: "a page that fails the audit isn't shown". Replace 2 Fallback with: "Anything that misses its slot is not shown. Andre is told which page is missing and why. The checked markdown brief is the backup." |
| SR | Synthesize several sources; reuse prior finds | COVERED | 4, 8 | |
| SR | pv-arichards not to touch | DILUTED | P2.4 | Andre: "has nothing to do with you"; Part 2.4 proposes reading it. Delete P2.4 or replace with: "Never read or write pv-arichards." |
| SR | Unknowns queued for Elijah | COVERED | 1.7, 5 | |
| SR | Newest wins | COVERED | header, 1.7 | |
| SR | Keep hedges and attribution | COVERED | 1.6 | |
| A8/A9 | Dark theme and 375px screenshots (4 combos per page) cut against meeting-only scope and time ([Judgment]) | CONTRADICTED | 6.5, 10 | Replace in 6.5 and 10: "Single light theme and 1280px desktop only for the 4:00 meeting; dark mode and 375px move to Squire (Part 2)." |

## Fixes applied (main session)
All 29 items applied to PROMPT.md (now v6). #7 was adapted: 1280px light is required for 4pm; 375px and dark are checked only if time allows, otherwise moved to PART 2 [Judgment]. #29: pv-arichards set to never read or written. The "Who's who" note was answered: it is part of the 6-page v1 Andre approved in A8. v6 has not been re-audited.
