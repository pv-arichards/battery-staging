# PROMPT v9 (work moved to pv-kitt/meeting-prep-2026-10-22): KITT prep site (now) + onboarding system (after the meeting)

This consolidates every ask in ASKS-VERBATIM.md (A1–A13) and the standing rules. Where asks conflict, the newest wins. Each section's tag shows which ask it serves.

---

## 0. Who this is for and what "done" means [A1, A5, A7, A8]
- Andre Richardson, software engineer on Team KITT (Portfolio Intelligence "2030", Slice 1, Planview). Treat him as brand new to the company: assume no knowledge of the company, product, team, tools or jargon. He was on vacation and needs to be on the same page as everyone else.
- Output style: TL;DR first, layman's non-technical words, fully explanatory in as few words as possible, no filler. Idea first, official term second. Bird's-eye canopy first, then drill down.
- **Now (PART 1):** an interactive local HTML prep site for his **meeting at 4:00 today, Thu 2026-10-22** [A9]: the "1-on-1 with Andre & Elijah" Outlook event, organizer Elijah Manor, originally 3:00–3:25pm ET [Outlook calendar, read 2026-10-22 12:17]. It must leave him able to speak about and explain what he knows.
- **End goal is Squire** [A4]. The briefing, skills and site are steps toward it.
- **Deliver everything Andre asked for, or better** [A11]. Where Opus sees a better way, do it and flag it in one line. Never deliver less than his words.
- Agents state only what a new onboarder needs to understand how things work, sourced from PV and Confluence docs and links. Cut everything else [A1].
- **After the meeting (PART 2):** the reusable onboarding skills and the Squire extras. These are written down here so nothing is lost, but they don't run before 4pm.

## 1. Non-negotiables (every phase) [A6, A11, standing rules]
1. **Opus orchestrates and audits; it does not build.** Subagents do all the work, so Opus stays independent and can adversarially audit what comes back. **Subagents run on Haiku or Sonnet only, never Opus.**
2. **Nothing reaches Andre unaudited.** Every page passes the per-page audit gate (§6) before Opus tells him it's live. Opus audits independently (§6 step 7). Subagent receipts are inputs, not the audit.
3. **Persist state; don't hold it in memory** [A11, A12]. Agents die and forget, and so does Opus's context. All state lives in files (§5). Every agent reads the files first and writes back last. Opus re-reads `status.json` + `docs/handoff/meeting-prep.md` before every dispatch and audit, so the work can resume from disk alone after any agent ends or after a context reset.
4. **Cite everything.** Every factual sentence on the site has a clickable footnote (§7). No footnote means the sentence is cut. Each reference on references.html shows its label: [Sourced] (source opened in this run) or [Judgment] (design choices only). [Unverified] items are never on the site; they go to questions-for-superiors.md. Never use training knowledge for any fact, including about tools, skills, formats or the reference sheets: read the source first.
5. **Assume nothing; fill no gaps** [A12]. Neither Opus nor any agent writes anything the sources don't say: no inferred definitions, no guessed roles, no "probably" links between facts. If the docs don't say it, it becomes an entry in `questions-for-superiors.md` (§5a), and the site shows "Not in our docs; question queued" with a link to it. This overrides any instruction elsewhere in this prompt that would require content the sources lack (e.g. a glossary entry or a canopy "what it hands the next level" line). [Inference] is not allowed on the site; [Judgment] is allowed only for design choices, never for facts.
6. **Fail closed.** If a claim, status or link can't be established, it's marked unverified or cut. It never passes.
7. **Keep hedges and attribution.** "Maybe" stays "maybe", and one person's idea is never presented as the team's position.
8. **Newest source wins.** Conflicts are shown, never smoothed over. Unknowns go to questions-for-superiors.md, never guessed.
9. **Local output only (nothing published or sent).** Reading sources through the connectors named in §4 is allowed. No publishing, no sending, no claude.ai pages, no Glean for this data. Write only inside the work folder in §5; read nothing else under pv-arichards (Andre named this one folder [A13]).

## 2. Schedule (hard) [A5, A9]
Times are ET. They start when Andre says go (target 1:50).
| By | Milestone | Andre |
|---|---|---|
| T+5 | Skill read-out done (§3) | — |
| T+15 | **Start Here page live and audited** (built from the already-checked brief; footnotes point to the brief's receipts) | Starts prepping |
| T+40 | facts.json + terms.json + local transcripts; status labels double-blind | Reads Start Here |
| T+40 → 3:15 | Pages 2–6 + References + Questions each go live as they pass the audit gate | Reads each as it lands |
| **3:15** | **Content freeze** | — |
| 3:15–3:35 | Whole-site audit (§6 site level); one fix round | — |
| **3:40** | **Final site + receipts**; Andre has 20 clean minutes plus everything read while it streamed | Final pass |

Parallel: once facts.json and terms.json freeze, pages 2–6 and References are built by separate agents dispatched at the same time, and their page audits run in parallel.

Fallback: anything that misses its slot is **not shown**. Andre is told in one line which page is missing and why. The checked markdown brief (`drafts/2026-10-22-elijah-1on1-prep.md`) is the backup. The schedule never overrides accuracy.

## 3. Skills: who uses what [A1, A6, A11]
At T+0 a Haiku agent reads each SKILL.md below and returns a 3-line summary of each. Opus confirms the pick or swaps it before any agent is briefed. Each agent prompt names its 1–2 skills **by file path** so the agent reads them.

| Role | Skills |
|---|---|
| Opus planning, agent prompts | `workflow-authoring`, `supermatt:writing-for-agents`, `scaffold:route-model` (model per task), `superpowers:subagent-driven-development` |
| Teaching shape, plain words | `deep-learn` (+ PROFILE.md, EVIDENCE.md), `zizi-skills:plain-language`, `codebase-to-course` (interactive-lesson pattern) |
| Page structure and layout | `zizi-skills:information-architecture`, `frontend-design`, `zizi-skills:design-guide` |
| Charts and diagrams | `dataviz`, `artifact-diagramming`, `diagrams:diagram` |
| Interaction | `design-skills:interaction-design` |
| Fact and claim auditing | `claims-verification`, `anthropic-skills:check-claims`, `mindpowers:fact-checking`, `writing-quality:claim-boundary-checker` |
| Plain language and brevity review | `mindpowers:reviewing-docs`, `writing-quality:writing-enforcer` |
| Page code review (HTML/JS) | `supermatt:code-review` |
| Design and accessibility review | `design-skills:design-critique`, `design-skills:accessibility-audit` |
| Browser review | `playwright-cli`, `supermatt:qa`, `webapp-testing` |
| "Done" gate | `superpowers:verification-before-completion` |
| Finding missing skills | `zizi-skills:find-skills` (CLI version recorded in skills/registry-search.md; asks before installing). **Never install without Andre's OK.** |

**Team-role lenses (from `10x-Team:10x-team`)** [A12]. Opus read its SKILL.md (568 lines) at 13:40. The description says it "automatically switches between" 12 roles, and it begins every project with brainstorming behind a HARD-GATE. Its full orchestrator is therefore not run: role-switching inside one context breaks independent auditing, and the brainstorm gate doesn't fit the deadline [Judgment]. Two parts are used:
- The repo's edited **Project State Protocol** (`docs/progress/<slug>.md`, `docs/handoff/<slug>.md`, `docs/decisions/<role>/_index.md + <slug>.md`, `docs/reviews/`; `[DISCOVERED]` tags) shapes §5, scoped inside the work folder with slug `meeting-prep`. status.json is the machine twin of docs/progress/meeting-prep.md.
- Five role skills are read by the matching subagents as review lenses. Per the repo's AGENTS.md, use the repo's **edited copies** in `battery-harness/.claude/skills/<role>/SKILL.md`, not the plugin originals: `product-manager` (scope and success criteria vs ASKS-VERBATIM), `principal-architect` (site structure, data flow from facts.json), `engineering-manager` (task breakdown, budgets, sequencing), `staff-engineer` (cohesion across pages, shared patterns), `qa-engineer` (quality gates, edge cases). The DBA, security, DevOps, SRE, CTO, SDE and senior-engineer roles don't apply to a local static site.

**Registry search (`zizi-skills:find-skills`, run 2026-10-22 13:40)** [A12]: nothing worth installing before 4pm.
- `mattpocock/skills@research` (699.9K installs) is Matt Pocock's research skill; `supermatt:research` covers it.
- `affaan-m/ecc@browser-qa` (9.7K installs): Andre asked how to install it [A13]. If he installs it before the run, the Haiku read-out reads it and Opus decides whether it joins the Playwright gate (§6 step 5) next to playwright-cli/supermatt:qa. Otherwise it stays in PART 2.
- Fact-check skills found were all under 200 installs: below the skill's own 1K quality bar.
- The Skills CLI 1.7.0 warns that it needs Node ≥22.20.0; this Mac has 22.14.0.

Duplicates recorded for later cleanup (PART 2): plain `find-skills` (retire, because it's unpinned and auto-installs) vs the zizi version; `writing-skills:plain-language` vs zizi; `design:design-critique` / `design:accessibility-review` vs the design-skills versions; `zizi-skills:frontend` vs `frontend-design`; `render-visual-skill` vs `diagrams:diagram`; `zizi-skills:orchestration` / `superpowers:dispatching-parallel-agents` vs `workflow-authoring`.

## 4. Sources (read only) [A2, A8]
- `jackson-richards/drafts/2026-10-22-elijah-1on1-prep.md` + receipt `checks/2026-10-22-elijah-prep-check.md` (already checked)
- `~/squire/research/` (week-2026-10-15/, confluence/, meetings inventories), `~/squire/data/` (dashboard.json, meetings/*/lines.json)
- Today's PI Weekly Demo: a Haiku agent re-reads it from Teams (`calendar:///events/AAkBOQAICN8vz2pqgAAuAAAAAB2EAxGqZhHNm8gAqgAvxFoNAPJfQiBsB1BJtDddKX2NLlUAAd72z_8AABA%3D` → meetingTranscriptUrl) and saves it locally with line IDs.
- **There is no WLU.** Ignore any web-lightning-ui/WLU context in global instructions; Andre is on Team KITT [A2].
- Scope is all resources that substantiate or refresh his knowledge of the company, with the main focus on Team KITT [A2]. Today that's limited to the local Squire corpus plus today's demo, because Glean isn't configured and the Atlassian connector is disconnected. Start Here states this limit. Live Slack/Confluence/Glean refresh is a PART 2 item.
- Timeline window: Aug 1, 2026 → today (Squire's agreed meeting window, vault handoff 2026-10-22 line 57). Highlight Oct 15–22, his time out (vault handoff 2026-10-22 line 25, "he was out Oct 15–22"). The prep brief §8 notes the out-of-office entry may end Oct 20 or 21: show that conflict and don't resolve it.

## 5. State file tree (everything persisted) [A11, A12]
One root, with the site as a subfolder. Receipts are also copied to `jackson-richards/checks/` per the standing rule.

```
/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-kitt/meeting-prep-2026-10-22/
├── README.md                             # folder map + read order (every folder listed; no orphans)
├── ASKS-VERBATIM.md                      # Andre's words A1–A13 (source of truth; copied from drafts/)
├── PROMPT.md                             # this spec (copied from drafts/)
├── status.json                           # machine state: phase, per-page status, per-agent status, times
├── questions-for-superiors.md            # every gap the docs don't answer (§5a)
├── docs/                                 # battery-harness 10x layout (repo convention), scoped to this folder
│   ├── progress/meeting-prep.md          #   human view of status.json: phase, task list, skipped stages
│   ├── handoff/meeting-prep.md           #   = docs/handoff/meeting-prep.md: Decisions · Change log · Check-ins · Token log · Design choices
│   ├── decisions/                        #   one folder per role, _index.md + meeting-prep.md
│   │   ├── product-manager/  architect/  engineering-manager/  staff-engineer/  qa/
│   │   └── design/                       #   layout per page, typography, tokens, interaction rules
│   └── reviews/<page-slug>/              #   raw gate outputs: scripted.json · facts.md · newhire.md · brevity.md · code.md · design.md · opus.md · screens/*.png
├── refs/                                 # pins/*.jpg + rules copied verbatim from each sheet
├── skills/                               # readout.md (skill summaries), registry-search.md
├── data/
│   ├── sources-manifest.json             # every source file/URL read: path, sha256, date read
│   ├── facts.json                        # one source of truth for claims (§8)
│   ├── terms.json                        # mined terms; each has a sourced definition or a question id
│   └── transcripts/<meeting>.json        # saved transcript lines with ids
├── agents/<NN-role-slug>/                # one folder per agent run
│   ├── brief.md · progress.md · output.md · usage.json
└── site/                                 # what Andre opens; built only from data/, never from raw sources
    ├── index.html (Start Here) · canopy.html · path-ahead.html · timeline.html · people.html · glossary.html · references.html · questions.html
    ├── transcripts/<meeting>.html        # one anchor per line (#L0015)
    ├── assets/ tokens.css · footnote.js · app.js
    └── data/ facts.json · terms.json     # copied from ../data at build time
```
Location note [A13]: the work lives here because Andre named this folder. It sits inside the battery-harness git repo. Nothing is committed or pushed without Andre's OK (the repo's 10x protocol commits and pushes on a feature branch; that protocol isn't run here). The repo's `.claude/settings.local.json` excludes the parent jackson-richards CLAUDE.md, so every agent brief must carry the citation, plain-language, fail-closed and no-gap rules itself (§11 style block + §1).
Formats (machine state is JSON, human logs are markdown, no state lives only in chat):
- status.json = {phase, updated_at, pages:{slug:{state:"queued|building|auditing|live|blocked", audit_receipts:[paths], round}}, agents:{id:{role, model, state, budget_tokens, actual_tokens}}}
- docs/handoff/meeting-prep.md sections, in order: Decisions (tagged) · Change log · Check-ins · Token log · Design choices
- usage.json = {tokens, duration_s, model}
- `docs/reviews/` holds raw gate outputs. `jackson-richards/checks/` holds one receipt per gate, named `2026-10-22-prep-<page>-<gate>.md`.
- ASKS-VERBATIM.md and PROMPT.md are **copied** into the work folder; the originals stay in drafts/, so existing receipts still resolve.

Rules:
- **status.json is the resume point.** Opus updates it on every state change: dispatch, check-in, audit result, page live. A fresh Opus session resumes by reading README → status.json → docs/handoff/meeting-prep.md → docs/decisions/.
- **Agents write only inside their own `agents/<id>/` folder plus the one output file named in their brief.** Only Opus writes status.json, docs/progress/, docs/handoff/ and docs/decisions/.
- Tags: decisions from Andre's words are `[ANDRE A#]`; Opus design choices are `[OPUS]`; facts reverse-read from sources are `[DISCOVERED <source>]`.

### 5a. questions-for-superiors.md [A12]
One entry per gap: id · the question in plain words · why it matters for Andre · which sources were searched (paths) · who is named in the sources as owning that area (only if a source names them; otherwise "unknown") · which page shows it.
Seeded with the known open items, each cited to the vault handoff 2026-10-22 lines 25–31 or to the prep brief §8 and its receipt: who takes the Unit of Work and whether it blocks KITT; where "part of the mutation store" stops; KITT's written scope (LeanKit card unread); one policy or two in Slice 1; the Oct 20/21 Fact Store transcripts; Eric's page 9012248583 (404); who owns notifications; what PVDS stands for (no source defines it). The site's **Questions** page renders this file.

## 6. Audit gates [A6, A11]
**Per page (before going live), in order:**
1. **Scripted (seconds):** every [n] resolves; every link opens or exists locally; no console errors; WCAG AA contrast; only fact IDs from facts.json are used.
2. **Fact auditor (Haiku, using the claims-verification skills):** every footnote on the page: claim vs verbatim quote vs status label vs claim label vs link. Writes a receipt to `jackson-richards/checks/`.
3. **New-hire test (Haiku, no company context):** lists every word or idea it couldn't follow. Each one is rewritten from sources, added to the glossary with a sourced definition, or queued as a question. No definition is invented.
3b. **Brevity and plain-language check (Haiku, reviewing-docs + writing-enforcer):** lists every sentence that can be cut or shortened without losing meaning, and every non-layman word. The builder applies the changes or the page fails. The words-per-section cap is set in docs/handoff/meeting-prep.md.
3c. **Code review (Sonnet, supermatt:code-review):** the page's HTML/JS.
4. **Design/UX reviewer (Sonnet, design-critique + accessibility-audit + interaction-design):** layout matches the chosen sheet type, typography follows docs/handoff/meeting-prep.md, microinteractions follow the sheet, there's at least one hands-on teaching interaction, colors stay within the palette, and there are at most about 4 new ideas per screen.
5. **Playwright (Sonnet, playwright-cli / supermatt:qa):** screenshots at 1280px in the light theme (required for 4pm), clicking every interaction and footnote. 375px and dark theme are checked in the site-level pass only if time allows, otherwise they move to PART 2 [Judgment].
6. **Cohesion check (Opus, against docs/handoff/meeting-prep.md):** same terms, same status for the same fact, links to the other pages work, nothing contradicts a live page.
7. **Opus audits independently:** opens the page itself and runs Playwright on it, reviews the screenshots, re-verifies every DECIDED and CHANGED claim plus a random sample of the rest against the source, and tries to break it. It writes its own receipt to `jackson-richards/checks/`. Gaps go back to the owning agent with exact fixes, and Opus re-reviews (at most 2 rounds). Then the page is marked live and Andre is told in one line. If it's still failing after round 2, the page is not shown (§2 fallback).

**Site level (after the 3:15 freeze):** all footnotes re-checked (split across Haiku agents); a full Playwright run (Opus runs it itself and reviews the screenshots); a cohesion check across all pages; a **requirements trace** (a Haiku agent maps every requirement in ASKS-VERBATIM.md to the delivered site and writes a receipt, and any gap blocks done); `verification-before-completion`; and a final receipt. All receipts go in `jackson-richards/checks/`.

## 7. Footnotes and References [A8]
- Every factual sentence ends with a superscript [n] linking to `references.html#ref-n`.
- Each reference shows: source label, who, date, a short verbatim quote, a **link out**, and ↩ back-links to every place it's cited.
- Links out: Slack permalink (`planview.slack.com/archives/...`), Confluence URL (`innotas.atlassian.net/wiki/spaces/PSP0/pages/...`), or a **local transcript page** (`transcripts/<meeting>.html#L0015`) with the cited line highlighted, because Teams has no per-line links.
- The same footnote pattern is recorded as a Squire requirement (PART 2).

## 8. Data first: one source of truth [A7 efficiency]
- **facts.json** (Haiku extracts it): `{id, claim_plain, quote_verbatim, who, date, source_type, source_link, source_label, status, status_votes}`.
- **Status, labeled by two agents blind to each other:** Sonnet A and Sonnet B label independently. Opus rules on disagreements by reading the source. Labels, choosing the lowest one the quote supports:
  - DECIDED: an authority says it's final, or a doc says Accepted.
  - PLANNED: there's an owner or a date.
  - PROPOSED.
  - OPEN: a question, or sources conflict.
  - CHANGED: links to the item it replaced.
- **terms.json:** a script mines every acronym, capitalized term and repeated phrase from all sources. The glossary must cover 100% of them.
- Pages render from facts.json and terms.json only. No page agent re-reads raw sources. Exception: Start Here is built from the checked brief. At T+40 its footnotes are re-mapped to facts.json IDs and it is re-audited.

## 9. Pages (6 + References + Questions = 8) [A7, A8, A12]
1. **Start Here:** 3-line TL;DR, the say-it-out-loud script (assembled only from footnoted facts, no new claims), the top questions (from questions-for-superiors.md), and a reading path. It states the source limits from §4. Readable in 2 minutes.
2. **Canopy:** Planview → Portfolio Intelligence (2030) → Slice 1 → KITT. Clickable zoom diagram; each box opens a plain explanation. For each level, one plain sentence each on what it does, what it hands to the next level, and who depends on whom: how everything functions, not just the hierarchy [A1]. Only where the sources say it; any missing line becomes a question [A12].
3. **Path ahead:** KITT's and Planview's direction, shown as "before vacation (concept, up in the air) → now (fleshed out)". Planview's path ahead gets equal weight with KITT's [A8].
4. **Timeline:** dated events from Aug 1 to today, with status badges and a status filter. It also shows a status-count chart (DECIDED/PLANNED/PROPOSED/OPEN/CHANGED) drawn only from facts.json. Oct 15–22 highlighted. CHANGED items link to what they replaced.
5. **Who's who:** each person in the sources and their role **as stated in sources**. "What to ask them about" appears only where a source ties them to a topic; otherwise "Not in our docs; question queued".
6. **Glossary:** every mined term, written for day one. A definition only from a source; otherwise "Not in our docs; question queued" [A12]. Format: plain meaning (from source) → the source's own example → official term → footnote. Level and related terms appear only where a source states them. Acronyms expanded. Search.
R. **References:** as in §7.
Q. **Questions for superiors** (added by Opus [OPUS] to satisfy A12; flag it to Andre in one line, and fold it into Start Here if he objects): renders questions-for-superiors.md, grouped by who can answer, linked from every "Not in our docs" marker.
(The practice/quiz page is dropped for now [A8]. Who's who is part of the 6-page v1 that Andre approved in A8.)
**Every page has at least one hands-on interaction that teaches** (drag, sort, reveal, filter, build), chosen for retention, not decoration. Record which one in docs/handoff/meeting-prep.md [A6].

## 10. Design [A6]
- **Reference sheets** [A6]: layouts https://pin.it/6hcPlRC7Q · interaction https://pin.it/OydWSAFPv · palette https://pin.it/34m3ll0kD. At T+0 a Haiku agent saves all three images locally (pin page → og:image) and records their paths in docs/handoff/meeting-prep.md.
- **Layout** (the "Types of Web Design Layout" sheet): choose per page and record the choice in docs/handoff/meeting-prep.md. Suggested: Start Here = F-shape; Canopy = interactive; Path ahead = split screen; Timeline = Z-shape or vertical; Who's who and Glossary = card grid; References = two-column. Fixed navigation across all pages.
- **Interaction** ("The Art of Microinteractions" sheet) is **binding**. Copy its rules verbatim into docs/handoff/meeting-prep.md: button states, hover, loading/skeleton, success/error feedback, swipe, notifications, delight; purposeful, subtle, fast (100–300ms), consistent, human. Any rule not on the sheet (e.g. reduced-motion) is tagged [Judgment].
- **Palette** (the Japanese poster banners) is binding. Hex values come only from sampling palette.jpg, are recorded in docs/handoff/meeting-prep.md, and replace these eyeballed placeholders, which are NOT USED and only listed for reference: vermilion #D9432B, cream #EFE7D6, teal #4E9AA0, jade #2F6E5E, ink #1A1A1A, crimson #9E2A22, bronze #B08A4A. No color outside the palette except neutrals. Sample from refs/palette.jpg (saved at T+0 from the pin).
- **Typography:** choose font families, type scale, sizes and line length for layman scan-reading, using design-guide/frontend-design guidance. Record the choices in docs/handoff/meeting-prep.md; the design reviewer audits them.
- Learning rules from EVIDENCE.md: at most about 4 new ideas per screen (E5), a worked example before abstraction (E6), many ways in (E10), plain language (E11).

## 11. Agent prompt template (every agent) [A6]
**Small partitions:** one agent task = one page or one data artifact, with its own token budget in docs/handoff/meeting-prep.md. No agent gets more than one page.

**Style block, pasted verbatim into every agent prompt** [A1]: "TL;DR first. Layman's non-technical words only. Only what an onboarder needs. No filler. As few words as possible while fully explaining. Idea first, official term second. Every factual sentence footnoted."

**Agents and skills:** agents never search for or install skills. If an agent needs a skill it lacks, it lists it under "Skill gaps" in output.md; Opus runs zizi-skills:find-skills and asks Andre before installing.

**Agent death or stall:** Opus launches a fresh agent with the same brief.md plus the dead agent's progress.md and output.md, and logs it in docs/handoff/meeting-prep.md.

Template: Read README.md + status.json + docs/handoff/meeting-prep.md + the docs/decisions/ files named in the brief → goal (1 line) → exact input files → the skills to read by path → output path → done checklist → token budget → "append progress to agents/<NN-role-slug>/progress.md after each step" → write output.md in your agents/<id>/ folder. Never write outside your folder except the one output file named in the brief. Never add content the sources don't contain: add the gap to your output.md under "Questions" and Opus moves it to questions-for-superiors.md.
**Check-ins:** every 25% of budget or every 10 minutes, whichever comes first, Opus reads progress.md, compares it to the done checklist, redirects drift with SendMessage, and logs the check-in in docs/handoff/meeting-prep.md.
**Token management:** the T+0 skill read-out is the calibration task. Opus records its actual tokens from the completion notice. Later budgets are set from measured numbers only, and each agent's actual vs budget is logged in docs/handoff/meeting-prep.md. If tokens can't be measured, budgets are marked [Unverified] and time caps are used instead.

## 12. Done when [A5, A8, A11]
- All 8 pages (6 + References + Questions) are live from `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-kitt/meeting-prep-2026-10-22/site/index.html`, opened in his browser.
- status.json shows every page live with receipts; the work tree matches §5 (no undocumented folders); no site claim lacks a source (the scripted check compares facts.json entries against sources-manifest.json).
- Every footnote has a passing receipt. The glossary covers 100% of terms.json. The new-hire test finds zero terms that are neither defined from a source nor queued as a question. There are no console errors and AA contrast passes. The cohesion check is clean.
- The requirements trace shows every ask in ASKS-VERBATIM.md delivered, or delivered better and flagged.
- Andre can explain the canopy and the decided-vs-open path in under 2 minutes.

## 13. Do not
Publish, send or post anything. Install skills without asking. Write anywhere outside the §5 work folder, or read other pv-arichards content. Commit or push to the battery-harness repo. Use Opus subagents. Add pages beyond the 8 in §9 before the meeting. Change content after the 3:15 freeze. Show Andre anything that hasn't passed its audit.

---

# PART 2: after the meeting (parked, not lost) [A1, A2, A4, A6, A7]
Runs only with Andre's approval, one partition at a time.
1. **Reusable onboarding skills** [A1, A2]: built with `anthropic-skills:skill-creator` (evals) and `glean:skill-creation-guide`. Where they live: Andre said "This workspace". **Open conflict:** Squire's refresh runs from `~/.squire-run` and can't load project skills from jackson-richards. Decide this with Andre. Candidates:
   - `kitt-sources-sweep` (`supermatt:research`, `glean:search`, `glean:project-awareness`, `glean:using-glean`)
   - `kitt-canopy-map` (`glean:onboarding`)
   - `kitt-jargon-decoder`
   - `kitt-plain-check` (independent checker with receipts)
   Use every skill Andre named. Compare `scaffold:skill-create` with skill-creator and record what each contributes before dropping either. `/deep-research` isn't installed: substitute `supermatt:research` and say so. Glean needs its server URL first. Each skill states only what a new onboarder needs, from PV and Confluence docs and links, in TL;DR layman's words.
2. **Squire extras** [A4, A7]: rituals and meetings, decisions log, unwritten rules, a tools map, practice quizzes with spaced review, staleness flags, a printable cheat sheet, site search, and the footnote/references pattern (§7) as a Squire requirement.
3. **Candidate install (needs OK):** `affaan-m/ecc@browser-qa` (9.7K installs), checked against supermatt:qa/playwright-cli first. Upgrade Node to ≥22.20.0 for Skills CLI 1.7.0.
4. **Skill cleanup** [A6]: cherry-pick the best parts of `find-skills` and `zizi-skills:find-skills` into one new targeted skill, then retire both. Audit all installed skills for ones with no targeted purpose and propose retirements, including the duplicates in §3. Each retirement needs Andre's approval.
5. **pv-arichards:** only the §5 work folder is used [A13]. The rest stays untouched (earlier: "pv-richards has nothing to do with you").
