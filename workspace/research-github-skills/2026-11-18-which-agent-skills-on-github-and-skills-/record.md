# Research record
QUESTION: Which agent skills on GitHub and skills.sh are best-rated for verifying finished work, code review, and verify-before-claiming-done, and what ordered steps do they use?
SUCCESS: Per skill: repo URL, live stars with date, skills.sh installs, licence, tool support, ordered SKILL.md steps quoted; plus common core, unique steps, conflicts, and UNKNOWNs
STARTED: 2026-11-18T05:28:53
MODE: Thorough, run in the main agent (no jx-researcher helper used). Star counts and installs below were read from pages and API answers saved on 2026-11-18.

## Plan
- Decision informed: which verification and review skills Jackson might adopt or adapt, and what steps they share.
- Subquestions: (1) which skills exist and how popular they are; (2) their ordered steps from the raw SKILL.md; (3) tool support (Claude Code, Codex, both); (4) common core, unique steps, conflicts.
- Rival answer to check: that a skill with the most stars is the best verifier (counter: stars measure the whole repo, not one skill; installs per skill differ).
- Cost cap: 3 rounds. Stop at a dry round.
- Round 1: saved the 7 named repos, skills.sh home, GitHub trees, raw SKILL.md. Round 2: skills.sh search API for verification, code review, verify, qa, audit, completion, review, systematic debugging, pre-completion; followed up on mattpocock, caveman, principal-engineer, wshobson, coderabbit, getsentry. Round 3: tool-support evidence (Codex docs, Claude docs). Round 4 (counter-search after red-team): arXiv benchmarks on whether skills help.

## Search log
(query | date | opened | blocked | stopped)
repo pages of the 7 named repos + skills.sh home | 2026-11-18 | S1-S8 | none | no
GitHub trees of the 7 repos (recursive, not truncated) | 2026-11-18 | S9-S15 | none | no
skills.sh skill pages (superpowers x3, addy, anthropics webapp-testing, ecc verification-loop) | 2026-11-18 | S16-S21 | none | no
skills.sh api q=verification | 2026-11-18 | S24 | none | no
skills.sh api q=code review, verify, qa, audit, completion, review | 2026-11-18 | S25-S30 | none | no
skills.sh api q=systematic debugging, pre-completion | 2026-11-18 | S79, S80 | none | no
mattpocock/skills repo + tree | 2026-11-18 | S22, S23 | none | no
raw SKILL.md files (superpowers 5, addy 4, ecc 2, anthropics 1, openai 1, vercel 1, awesome-copilot 3, mattpocock 2) | 2026-11-18 | S31-S49 | none | no
caveman, principal-engineer, wshobson/agents, coderabbitai/skills, getsentry/skills repos + trees + raw SKILL.md | 2026-11-18 | S50-S65 | none | no
Codex skills doc and Claude Code skills doc | 2026-11-18 | S66, S67 | none | no
raw LICENSE files | 2026-11-18 | S68-S78 | none | no
Counter-search: skills that disagree with 'run everything fresh then stop' (e.g. superpowers asks for review subagent; verify-and-stop says stop and do nothing more) | 2026-11-18 | S60, S32, S62 | none | no
agent skills effectiveness study (web search, titles only) then arXiv abstracts | 2026-11-18 | S81, S82 | none | no
NOT SEARCHED: GitHub issue/discussion threads about quality of these skills; Reddit/blog reviews. Not opened.

## Quotes
Q1 S1 "Stars 319.7k stars Watchers"
Q2 S2 "Stars 197.0k stars Watchers"
Q3 S3 "Stars 28.8k stars Watchers"
Q4 S4 "Stars 118.8k stars Watchers"
Q5 S5 "Stars 306.0k stars Watchers"
Q6 S6 "Stars 34.4k stars Watchers"
Q7 S7 "Stars 41.3k stars Watchers"
Q8 S23 "Stars 327.1k stars Watchers"
Q9 S50 "Stars 121.2k stars Watchers"
Q10 S51 "Stars 6 stars Watchers"
Q11 S52 "Stars 42.6k stars Watchers"
Q12 S53 "Stars 221 stars Watchers"
Q13 S54 "Stars 1.2k stars Watchers"
Q14 S68 line 5 "Permission is hereby granted, free of charge"
Q15 S69 line 5 "Permission is hereby granted, free of charge"
Q16 S70 line 5 "Permission is hereby granted, free of charge"
Q17 S71 line 5 "Permission is hereby granted, free of charge"
Q18 S72 line 5 "Permission is hereby granted, free of charge"
Q19 S73 line 5 "Permission is hereby granted, free of charge"
Q20 S74 line 5 "Permission is hereby granted, free of charge"
Q21 S75 line 180 "Licensed under the Apache License, Version 2.0"
Q22 S76 line 192 "Licensed under the Apache License, Version 2.0"
Q23 S77 line 192 "Licensed under the Apache License, Version 2.0"
Q24 S78 line 191 "Licensed under the Apache License, Version 2.0"
Q25 S2 "Many skills in this repo are open source (Apache 2.0)"
Q26 S3 "The license of an individual skill can be found directly inside the skill's directory inside the"
Q27 S24 ""id":"obra/superpowers/verification-before-completion","source":"obra/superpowers","skillId":"verification-before-completion","name":"verification-before-completion","installs":280908"
Q28 S24 ""id":"affaan-m/ecc/verification-loop","source":"affaan-m/ecc","skillId":"verification-loop","name":"verification-loop","installs":13113"
Q29 S25 ""id":"mattpocock/skills/code-review","source":"mattpocock/skills","skillId":"code-review","name":"code-review","installs":904954"
Q30 S25 ""id":"obra/superpowers/requesting-code-review","source":"obra/superpowers","skillId":"requesting-code-review","name":"requesting-code-review","installs":285049"
Q31 S25 ""id":"obra/superpowers/receiving-code-review","source":"obra/superpowers","skillId":"receiving-code-review","name":"receiving-code-review","installs":243208"
Q32 S25 ""id":"addyosmani/agent-skills/code-review-and-quality","source":"addyosmani/agent-skills","skillId":"code-review-and-quality","name":"code-review-and-quality","installs":90165"
Q33 S25 ""id":"coderabbitai/skills/code-review","source":"coderabbitai/skills","skillId":"code-review","name":"code-review","installs":16697"
Q34 S25 ""id":"getsentry/skills/code-review","source":"getsentry/skills","skillId":"code-review","name":"code-review","installs":5821"
Q35 S25 ""id":"wshobson/agents/code-review-excellence","source":"wshobson/agents","skillId":"code-review-excellence","name":"code-review-excellence","installs":31238"
Q36 S29 ""id":"riekelt/principal-engineer/verifying-before-done","source":"riekelt/principal-engineer","skillId":"verifying-before-done","name":"verifying-before-done","installs":26033"
Q37 S29 ""id":"juliusbrussee/caveman/verify-and-stop","source":"juliusbrussee/caveman","skillId":"verify-and-stop","name":"verify-and-stop","installs":127928"
Q38 S79 ""id":"obra/superpowers/systematic-debugging","source":"obra/superpowers","skillId":"systematic-debugging","name":"systematic-debugging","installs":338113"
Q39 S21 "Installs 7.0K Repository affaan-m/ecc GitHub Stars 305.6K First Seen May 19, 2026"
Q40 S20 "Installs 208.2K Repository anthropics/skills GitHub Stars 196.7K First Seen Jan 19, 2026"
Q41 S1 "Superpowers is available via the official Codex plugin marketplace"
Q42 S1 "Superpowers is available via the official Claude plugin marketplace"
Q43 S4 "Install as a native Codex plugin (Codex CLI v0.122+)"
Q44 S5 "Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond."
Q45 S3 "Skills Catalog for Codex"
Q46 S2 "You can register this repository as a Claude Code Plugin marketplace by running the following command in Claude Code"
Q47 S23 "codex plugin marketplace add mattpocock/skills"
Q48 S53 "Codex users can install the official CodeRabbit plugin"
Q49 S52 "Plugins, agents, skills, and commands for Claude Code, Codex CLI, Cursor, OpenCode, Antigravity CLI, GitHub Copilot, and Pi"
Q50 S66 "A skill is a directory with a SKILL.md file plus optional scripts and references."
Q51 S66 "ChatGPT and Codex start with each skill"
Q52 S67 line 22 "Claude Code skills follow the [Agent Skills](https://agentskills.io) open standard, which works across multiple AI tools."
Q53 S67 line 22 "Claude Code extends the standard with additional features like"
Q54 S31 line 17 "NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE"
Q55 S31 line 27 "1. IDENTIFY: What command proves this claim?"
Q56 S31 line 28 "2. RUN: Execute the FULL command (fresh, complete)"
Q57 S31 line 29 "3. READ: Full output, check exit code, count failures"
Q58 S31 line 30 "4. VERIFY: Does output confirm the claim?"
Q59 S31 line 33 "5. ONLY THEN: Make the claim"
Q60 S31 line 35 "Skip any step = lying, not verifying"
Q61 S31 line 84 "Write → Run (pass) → Revert fix → Run (MUST FAIL) → Restore → Run (pass)"
Q62 S31 line 96 "Re-read plan → Create checklist → Verify each → Report gaps or completion"
Q63 S31 line 102 "Agent reports success → Check VCS diff → Verify changes → Report actual state"
Q64 S31 line 20 "If you haven't run the verification command in this message, you cannot claim it passes."
Q65 S32 line 8 "Dispatch a code reviewer subagent to catch issues before they cascade."
Q66 S32 line 26 "**1. Get git SHAs:**"
Q67 S32 line 32 "**2. Dispatch code reviewer subagent:**"
Q68 S32 line 34 "Dispatch a `general-purpose` subagent, filling the template at [code-reviewer.md](code-reviewer.md)"
Q69 S32 line 42 "**3. Act on feedback:**"
Q70 S32 line 43 "- Fix Critical issues immediately"
Q71 S32 line 44 "- Fix Important issues before proceeding"
Q72 S32 line 46 "- Push back if reviewer is wrong (with reasoning)"
Q73 S32 line 80 "Hand it precisely crafted context, never your session's history."
Q74 S34 line 19 "1. READ: Complete feedback without reacting"
Q75 S34 line 21 "3. VERIFY: Check against codebase reality"
Q76 S34 line 24 "6. IMPLEMENT: One item at a time, test each"
Q77 S33 line 17 "NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST"
Q78 S33 line 46 "You MUST complete each phase before proceeding to the next."
Q79 S33 line 48 "### Phase 1: Root Cause Investigation"
Q80 S33 line 120 "### Phase 2: Pattern Analysis"
Q81 S33 line 143 "### Phase 3: Hypothesis and Testing"
Q82 S33 line 168 "### Phase 4: Implementation"
Q83 S33 line 189 "Use the `superpowers:verification-before-completion` skill before claiming success"
Q84 S33 line 195 "**If ≥ 3: STOP and question the architecture (step 5 below)**"
Q85 S35 line 14 "## Step 1: Verify Tests"
Q86 S35 line 18 "**If tests fail**, report the failures and stop"
Q87 S40 line 3 "Run a six-phase verification of a Claude Code session's work"
Q88 S40 line 23 "### Phase 1: Build Verification"
Q89 S40 line 32 "If build fails, STOP and fix before continuing."
Q90 S40 line 34 "### Phase 2: Type Check"
Q91 S40 line 46 "### Phase 3: Lint Check"
Q92 S40 line 59 "### Phase 4: Test Suite"
Q93 S40 line 66 "# Target: 80% minimum"
Q94 S40 line 75 "### Phase 5: Security Scan"
Q95 S40 line 85 "### Phase 6: Diff Review"
Q96 S40 line 102 "Passing local checks, review, merge, or release does not establish"
Q97 S40 line 125 "Overall:   [READY/NOT READY] for PR"
Q98 S41 line 3 "description: "A comprehensive verification system for Claude Code sessions. Use when verifying a Claude Code session's work before claiming it is complete.""
Q99 S62 line 16 "1. **Drive the change at its surface, capture what it did.**"
Q100 S62 line 17 "2. **Run the verify command, paste its output.**"
Q101 S62 line 18 "3. **Report faithfully, both directions.**"
Q102 S62 line 19 "4. **Distrust green.**"
Q103 S62 line 20 "5. **Distinguish the tiers.**"
Q104 S62 line 21 "6. **Lookback before declaring complete.**"
Q105 S62 line 22 "7. **Independent verification for top-tier changes.**"
Q106 S62 line 22 "The author of a change is the worst-placed person to verify it."
Q107 S62 line 19 "confirm it can fail (break the code, watch it go red, unbreak it)"
Q108 S60 line 8 "Translate acceptance conditions into smallest sufficient proof set."
Q109 S60 line 10 "- Reuse still-current results with matching repository state."
Q110 S60 line 11 "- Run focused checks before wider gates."
Q111 S60 line 12 "- Distinguish pass, fail, unavailable, and blocked exactly."
Q112 S60 line 16 "Stop immediately when acceptance proof is complete."
Q113 S60 line 14 "- Do not add polish, cleanup, or unrelated tests after criteria pass."
Q114 S36 line 10 "Review covers five axes: correctness, readability, architecture, security, and performance."
Q115 S36 line 142 "### Step 1: Understand the Context"
Q116 S36 line 152 "### Step 2: Review the Tests First"
Q117 S36 line 164 "Answer the last question by experiment, not by reading."
Q118 S36 line 166 "### Step 3: Review the Implementation"
Q119 S36 line 179 "### Step 4: Categorize Findings"
Q120 S36 line 181 "Zero findings is a valid result; do not invent one."
Q121 S36 line 197 "### Step 5: Verify the Verification"
Q122 S36 line 217 "Model B reviews for correctness and architecture"
Q123 S36 line 223 "Human makes the final call"
Q124 S36 line 12 "**The approval standard:** Approve a change when it definitely improves overall code health"
Q125 S38 line 26 "1. STOP adding features or making changes"
Q126 S38 line 31 "6. RESUME only after verification passes"
Q127 S38 line 154 "### Step 6: Verify End-to-End"
Q128 S38 line 297 "- [ ] A regression test exists that fails without the fix"
Q129 S39 line 55 "- [ ] Step 1: CLAIM — wrote the claim + why-it-matters"
Q130 S39 line 57 "- [ ] Step 3: DOUBT — invoked fresh-context reviewer with adversarial prompt"
Q131 S39 line 59 "- [ ] Step 5: STOP — met stop condition (trivial findings, 3 cycles, or user override)"
Q132 S39 line 188 "- 3 cycles completed (escalate to user, don't grind a fourth alone), **or**"
Q133 S39 line 83 "Strip your reasoning."
Q134 S48 line 17 "### 1. Pin the fixed point"
Q135 S48 line 25 "### 2. Identify the spec source"
Q136 S48 line 34 "### 3. Identify the standards sources"
Q137 S48 line 58 "### 4. Spawn both sub-agents in parallel"
Q138 S48 line 78 "Present the two reports under `## Standards` and `## Spec` headings"
Q139 S48 line 11 "Start every sub-agent with a fresh context window."
Q140 S48 line 78 "Do **not** merge or rerank findings"
Q141 S49 line 15 "Once done, call the Skill tool with "code-review" to review the work."
Q142 S49 line 13 "Run typechecking regularly, single test files regularly, and the full test suite once at the end."
Q143 S63 line 87 "### Phase 1: Context Gathering (2-3 minutes)"
Q144 S63 line 99 "### Phase 2: High-Level Review (5-10 minutes)"
Q145 S63 line 119 "### Phase 3: Line-by-Line Review (10-20 minutes)"
Q146 S63 line 149 "### Phase 4: Summary & Decision (2-3 minutes)"
Q147 S64 line 44 "### 1. Check CLI and Authentication"
Q148 S64 line 63 "Use `--agent` for output optimized for AI agents:"
Q149 S65 line 8 "Follow these guidelines when reviewing code for Sentry projects."
Q150 S44 line 16 "1. Fetch the latest guidelines from the source URL below"
Q151 S44 line 17 "2. Read the specified files (or prompt user for files/pattern)"
Q152 S44 line 18 "3. Check against all rules in the fetched guidelines"
Q153 S44 line 19 "4. Output findings in the terse `file:line` format"
Q154 S42 line 9 "To test local web applications, write native Python Playwright scripts."
Q155 S42 line 4 "license: Complete terms in LICENSE.txt"
Q156 S43 line 29 "1. Verify gh authentication."
Q157 S43 line 33 "Prefer the current branch PR: `gh pr view --json number,url`."
Q158 S43 line 35 "3. Inspect failing checks (GitHub Actions only)."
Q159 S45 line 3 "Produce an evidence-based review only"
Q160 S46 line 8 "Run a three-layer verification pipeline on AI-generated output."
Q161 S47 line 8 "Use this skill when reviewing pull requests in this repository."
Q162 S32 line 15 "- After each task in subagent-driven development"
Q163 S36 line 188 "| **Critical:** | Blocks merge |"
Q164 S31 line 42 "Test command output: 0 failures | Previous run"
Q165 S81 "Our results show that skills provide limited benefits: 92 of 98 skills have no statistically significant effect"
Q166 S82 "Curated Skills raise the average pass rate from 33.9% to 50.5%"
Q167 S82 "Focused Skills with at most three modules outperform larger or exhaustive bundles"

## Claims
C1 FACT [Q1, Q14, Q42, Q41]: obra/superpowers (https://github.com/obra/superpowers): 319.7k stars (page data stargazerCount 319656) on the GitHub page saved 2026-11-18; MIT licence (LICENSE file); installs for Claude Code (official Claude plugin marketplace) and Codex (official Codex plugin marketplace).
C2 FACT [Q2, Q25, Q46, Q23]: anthropics/skills (https://github.com/anthropics/skills): 197.0k stars (page data stargazerCount 196964) on the page saved 2026-11-18; no repo-level LICENSE file in the file tree, README says many skills are Apache 2.0 and webapp-testing carries an Apache 2.0 LICENSE.txt; README describes install in Claude Code only (no Codex install text found in the page).
C3 FACT [Q3, Q26, Q45, Q24]: openai/skills (https://github.com/openai/skills): 28.8k stars (page data stargazerCount 28812) on the page saved 2026-11-18; no repo-level LICENSE, each skill has its own (the gh-fix-ci one is Apache 2.0); catalog is titled 'Skills Catalog for Codex'.
C4 FACT [Q4, Q15, Q43]: addyosmani/agent-skills (https://github.com/addyosmani/agent-skills): 118.8k stars (page data stargazerCount 118794) on the page saved 2026-11-18; MIT licence; README gives a native Codex plugin install, and also lists Claude Code (the README names Claude Code, Cursor, Codex, Copilot, Cline among 70+ agents).
C5 FACT [Q5, Q16, Q44]: affaan-m/everything-claude-code, now titled 'affaan-m/ECC' on GitHub (https://github.com/affaan-m/everything-claude-code): 306.0k stars (page data stargazerCount 305972) on the page saved 2026-11-18; MIT licence; described as for Claude Code, Codex, Opencode, Cursor and beyond.
C6 UNKNOWN []: vercel-labs/agent-skills (https://github.com/vercel-labs/agent-skills): the saved page and file tree show 34.4k stars (page data stargazerCount 34441) but no LICENSE file in the tree (S14) and no Claude Code or Codex text on the page (S6); licence and tool support are UNKNOWN. Its only review-type skill is web-design-guidelines (UI code review).
C7 FACT [Q6]: vercel-labs/agent-skills has 34.4k stars (page data stargazerCount 34441) on the page saved 2026-11-18.
C8 FACT [Q7, Q17]: github/awesome-copilot (https://github.com/github/awesome-copilot): 41.3k stars (page data stargazerCount 41300) on the page saved 2026-11-18; MIT licence; built for GitHub Copilot (the saved page has zero mentions of Claude Code or Codex).
C9 FACT [Q8, Q18, Q47]: mattpocock/skills (https://github.com/mattpocock/skills), found through skills.sh search: 327.1k stars (page data stargazerCount 327083) on the page saved 2026-11-18; MIT licence; README gives both a Claude Code plugin install and a Codex plugin marketplace install.
C10 FACT [Q9, Q22]: juliusbrussee/caveman (https://github.com/juliusbrussee/caveman): 121.2k stars (page data stargazerCount 121173) on the page saved 2026-11-18; Apache 2.0 (the page also lists an MIT licence file).
C11 FACT [Q11, Q19, Q49]: wshobson/agents (https://github.com/wshobson/agents): 42.6k stars (page data stargazerCount 42645) on the page saved 2026-11-18; MIT licence; page says it targets Claude Code, Codex CLI, Cursor, OpenCode and others.
C12 FACT [Q12, Q20, Q48]: coderabbitai/skills (https://github.com/coderabbitai/skills): 221 stars on the page saved 2026-11-18; MIT licence; Codex install is via the official CodeRabbit plugin. Its code-review skill needs the CodeRabbit CLI and an account.
C13 FACT [Q13, Q21]: getsentry/skills (https://github.com/getsentry/skills): 1.2k stars (page data stargazerCount 1177) on the page saved 2026-11-18; Apache 2.0 licence file.
C14 FACT [Q10]: riekelt/principal-engineer (https://github.com/riekelt/principal-engineer): 6 stars on the page saved 2026-11-18. No LICENSE file found in its tree (S56), so licence is UNKNOWN; the page mentions Claude Code but not Codex.
C15 FACT [Q27, Q30, Q31, Q38]: skills.sh install counts from its search API on 2026-11-18: superpowers verification-before-completion 280,908; requesting-code-review 285,049; receiving-code-review 243,208; systematic-debugging 338,113.
C16 FACT [Q29, Q32, Q33, Q34, Q35]: skills.sh install counts (search API, 2026-11-18): mattpocock code-review 904,954; addyosmani code-review-and-quality 90,165; coderabbitai code-review 16,697; getsentry code-review 5,821; wshobson code-review-excellence 31,238.
C17 FACT [Q28, Q39]: skills.sh install count for affaan-m/ecc verification-loop is 13,113 in the search API and 'Installs 7.0K' on the skill's own page; both saved 2026-11-18 and they disagree. I could not tell which is current.
C18 FACT [Q36, Q37]: skills.sh install counts (search API, 2026-11-18): riekelt/principal-engineer verifying-before-done 26,033; juliusbrussee/caveman verify-and-stop 127,928.
C19 FACT [Q40]: skills.sh page for anthropics/skills webapp-testing shows 208.2K installs (page saved 2026-11-18).
C20 UNKNOWN []: skills.sh has no star-style rating; only install counts and security-audit badges appear in the saved pages. 'Best-rated' here therefore means stars of the whole repo plus skills.sh installs of the single skill. Install counts of vercel-labs, openai and awesome-copilot review-type skills were not looked up.
C21 FACT [Q52, Q53, Q50, Q51]: Both tools read the same SKILL.md format: Claude Code's docs say its skills follow the Agent Skills open standard and add extra features; Codex's docs say a skill is a directory with a SKILL.md file and it loads the full SKILL.md when it picks a skill.
C22 FACT [Q54, Q55, Q56, Q57, Q58, Q59, Q60]: superpowers verification-before-completion (S31) orders: IDENTIFY the proving command, RUN it fresh and in full, READ the full output and exit code, VERIFY the output confirms the claim, ONLY THEN make the claim. Rule: no completion claims without fresh verification evidence.
C23 FACT [Q64, Q61, Q62, Q63]: The same skill adds special cases: regression tests need red-green (revert the fix, it MUST fail, restore); requirements need a re-read plan and per-item checklist; a delegated agent's success report must be checked against the VCS diff.
C24 FACT [Q65, Q66, Q67, Q69, Q70, Q71, Q72, Q73]: superpowers requesting-code-review (S32) orders: 1 get the base and head git SHAs, 2 dispatch a reviewer subagent with a template and only crafted context (never session history), 3 act on feedback (Critical now, Important before proceeding, push back if the reviewer is wrong).
C25 FACT [Q74, Q75, Q76]: superpowers receiving-code-review (S34) orders: READ, UNDERSTAND, VERIFY against the codebase, EVALUATE, RESPOND, IMPLEMENT one item at a time and test each.
C26 FACT [Q77, Q78, Q79, Q80, Q81, Q82, Q83, Q84]: superpowers systematic-debugging (S33): four phases in order (root cause investigation, pattern analysis, hypothesis and testing, implementation); each must finish before the next; no fixes before root cause; after 3 failed fixes stop and question the architecture; verify the fix with verification-before-completion.
C27 FACT [Q85, Q86]: superpowers finishing-a-development-branch (S35) opens with Step 1 Verify Tests: run the full suite; on failure report and stop before offering merge or PR options.
C28 FACT [Q87, Q88, Q89, Q90, Q91, Q92, Q93, Q94, Q95]: ECC verification-loop (S40) has six phases in order: 1 build (STOP and fix if it fails), 2 type check, 3 lint, 4 tests with coverage (target 80 percent), 5 security grep, 6 diff review.
C29 FACT [Q96, Q97]: ECC verification-loop then asks for a PASS/FAIL report ending 'Overall: [READY/NOT READY] for PR', treats target-environment checks separately from local checks (the continuous-mode text also names a /verify command, which I could not quote).
C30 FACT [Q99, Q100, Q101, Q102, Q103, Q104, Q105]: riekelt verifying-before-done (S62) has seven ordered steps: 1 drive the change at its surface, 2 run the verify command and paste output, 3 report faithfully both ways, 4 distrust green, 5 distinguish implemented, deployed and externally verified, 6 lookback sweep of the diff, 7 independent verification for top-tier changes.
C31 FACT [Q106, Q107]: riekelt verifying-before-done says the author is the worst-placed person to verify, and says to confirm a test can fail by breaking the code and watching it go red.
C32 FACT [Q108, Q109, Q110, Q111, Q113, Q112]: caveman verify-and-stop (S60), 16 lines: turn acceptance conditions into the smallest sufficient proof set, reuse still-current results, run focused checks before wider gates, label pass/fail/unavailable/blocked exactly, add no polish after the criteria pass, stop and report commands, results and unresolved risk only.
C33 FACT [Q114, Q115, Q116, Q117, Q118, Q119, Q120, Q121]: addyosmani code-review-and-quality (S36): five axes (correctness, readability, architecture, security, performance); steps in order: 1 understand context, 2 review the tests first (and test them by mutation, not by reading), 3 review implementation per axis, 4 categorize findings by severity (zero findings is valid), 5 verify the verification (what tests ran, did the build pass).
C34 FACT [Q122, Q123, Q124]: addyosmani code-review-and-quality also describes a multi-model pattern (one model writes, another reviews, human decides) and an approval standard: approve when the change definitely improves overall code health.
C35 FACT [Q125, Q126, Q127, Q128]: addyosmani debugging-and-error-recovery (S38): stop the line (stop, preserve evidence, diagnose, fix root cause, guard, resume only after verification passes); Step 6 verify end-to-end; checklist requires a regression test that fails without the fix.
C36 FACT [Q129, Q130, Q131, Q132, Q133]: addyosmani doubt-driven-development (S39): CLAIM, EXTRACT, DOUBT (fresh-context adversarial reviewer, reasoning stripped), RECONCILE, STOP; the loop stops at trivial findings, or after 3 cycles then escalates to the user.
C37 FACT [Q134, Q135, Q136, Q137, Q138, Q139, Q140]: mattpocock code-review (S48): 1 pin the fixed point, 2 identify the spec source, 3 identify the standards sources, 4 spawn Standards and Spec sub-agents in parallel with fresh context, 5 aggregate without merging or reranking the two axes.
C38 FACT [Q141, Q142]: mattpocock implement (S49): use tdd, run typechecking and single tests regularly, the full suite once at the end, then call the code-review skill, then commit.
C39 FACT [Q143, Q144, Q145, Q146]: wshobson code-review-excellence (S63): four timed phases: context gathering, high-level review, line-by-line review, summary and decision.
C40 FACT [Q147, Q148]: coderabbitai code-review (S64): 1 check the CLI and authentication, 2 run the review with the CodeRabbit CLI; it sends code diffs to the CodeRabbit API.
C41 FACT [Q149]: getsentry code-review (S65) is a checklist (problems, design, test coverage, long-term impact) plus tone and approval rules, not an ordered procedure; it is Sentry and Django specific.
C42 FACT [Q150, Q151, Q152, Q153]: vercel-labs web-design-guidelines (S44): fetch the latest guidelines from a URL, read the files, check against all rules, output findings in file:line format. It reviews UI code only.
C43 FACT [Q154, Q155]: anthropics/skills has no code-review or verification skill in its file tree (S10 lists 20 SKILL.md files); the closest is webapp-testing (S42), which drives Playwright against a local app.
C44 FACT [Q156, Q157, Q158]: openai/skills (curated and system folders, S11) has no code-review or verification skill; the closest is gh-fix-ci (S43): verify gh auth, resolve the PR, inspect failing checks, then plan a fix and implement after approval.
C45 FACT [Q159, Q160, Q161]: github/awesome-copilot: verify-agent-action (S45) reviews a proposed agent action before it runs; doublecheck (S46) fact-checks AI output in three layers; code-review (S47) reviews pull requests into awesome-copilot itself. None is a general finished-work verifier.
C46 INFERENCE [Q55, Q59, Q52, Q50]: superpowers verification-before-completion works in Codex as written: its text names no Claude-only tool, and Codex loads any SKILL.md that has name and description. Basis: S31 has no tool names, and the Codex and Claude docs quoted here.
C47 INFERENCE [Q68, Q73]: superpowers requesting-code-review is partly Claude-flavoured: it tells the agent to dispatch a 'general-purpose' subagent (a Claude Code subagent type name) and points to a code-reviewer.md template. In Codex the idea works only if Codex can launch a subagent; the skill gives no Codex wording. Not tested.
C48 INFERENCE [Q87, Q98]: ECC verification-loop says 'Claude Code session' (and its continuous mode names /verify), but its commands are plain npm, tsc, grep, git; a second copy under .agents/skills/ drops the metadata and is worded for Claude Code sessions too. The steps run in Codex; the wording is Claude-first. Not tested in Codex.
C49 INFERENCE [Q139, Q141]: mattpocock code-review and implement call 'the Skill tool' and sub-agents: Claude Code wording. The README also gives a Codex install, so the author intends both; whether Codex runs the sub-agent step as written was not tested.
C50 INFERENCE [Q108, Q112]: caveman verify-and-stop and riekelt verifying-before-done use no tool names, so they read the same in both. Riekelt's has a REQUIRED BACKGROUND pointer to a separate principal-engineering skill.
C51 INFERENCE [Q55, Q56, Q57, Q58, Q88, Q92, Q127, Q83, Q100, Q110]: Common core 1: run the real check commands fresh and read their output before claiming anything. Appears in superpowers verification-before-completion, ECC verification-loop (build, types, lint, tests), addyosmani debugging Step 6, superpowers systematic-debugging (points to verification-before-completion), riekelt step 2, and caveman verify-and-stop (focused checks first).
C52 INFERENCE [Q63, Q121, Q106, Q67, Q139, Q133]: Common core 2: do not let the author be the only judge; a fresh reviewer or independent check looks at the work with crafted context. Appears in superpowers requesting-code-review, mattpocock code-review (fresh-context sub-agents), addyosmani doubt-driven-development (reasoning stripped), riekelt step 7, and superpowers' rule to check an agent's report against the VCS diff.
C53 INFERENCE [Q61, Q128, Q117, Q107]: Common core 3: prove a test can fail. superpowers (red-green revert), addyosmani (regression test fails without the fix; mutation check in code review) and riekelt (break the code, watch it go red) all say this.
C54 INFERENCE [Q70, Q163, Q140]: Common core 4: sort findings by severity and act in that order. superpowers (Critical now, Important before proceeding), addyosmani (Critical, required, Nit, FYI) agree on this; mattpocock keeps its two axes separate instead of ranking across them.
C55 INFERENCE [Q62, Q104, Q135, Q115]: Common core 5: check the work against the original requirement or spec, not only against tests. superpowers 'Requirements: re-read plan, checklist', riekelt 'every acceptance criterion actually met', mattpocock 'Spec' axis, addyosmani Step 1 understand context.
C56 INFERENCE [Q89, Q86, Q126, Q84, Q132]: Common core 6: stop on failure instead of pushing on. ECC phase 1 (stop and fix), superpowers finishing step 1 (report and stop), addyosmani stop-the-line, superpowers 3-failed-fixes stop, addyosmani 3-cycle cap with escalation.
C57 INFERENCE [Q103, Q96, Q101, Q111]: Unique steps: riekelt separates implemented, deployed and externally verified (step 5) and says report both ways, not only overclaiming; ECC separately reports target-environment acceptance; caveman requires the exact words pass, fail, unavailable or blocked.
C58 INFERENCE [Q94, Q93, Q95, Q114]: Unique steps: ECC includes a grep-based secrets scan and an 80 percent coverage target; addyosmani covers five axes including performance and architecture; neither is in the superpowers verification skill.
C59 INFERENCE [Q73, Q139]: Unique steps: superpowers' reviewer gets git SHAs and a description only; mattpocock gives each sub-agent the diff, the standards files and a smell list.
C60 INFERENCE [Q112, Q113, Q162, Q141]: Conflict 1 (scope after pass): caveman verify-and-stop says stop immediately and add no polish after criteria pass, while superpowers requesting-code-review makes a reviewer pass mandatory after each task, and mattpocock implement calls code-review after the tests, then commits. They differ on whether a review step follows a passing check.
C61 INFERENCE [Q93, Q97, Q58, Q102]: Conflict 2 (what proves done): ECC treats a coverage figure (80 percent) and a READY/NOT READY report as the gate; riekelt says a green suite can be wrong and tells you to drive the changed code at its surface; superpowers says the full command must be fresh and complete. ECC's phases are gates in a fixed order; riekelt says gates alone do not prove the change.
C62 INFERENCE [Q124, Q120, Q70]: Conflict 3 (review bar): addyosmani says approve when the change improves code health even if imperfect and zero findings is valid; superpowers requesting-code-review says never proceed with unfixed Important issues. The thresholds differ.
C63 INFERENCE [Q64, Q164, Q109]: Conflict 4 (reuse of old results): superpowers says a previous run is not sufficient and you must run fresh in this message; caveman verify-and-stop says to reuse still-current results with matching repository state. Superpowers has no 'still current' exception.
C64 INFERENCE [Q137, Q67, Q122]: Conflict 5 (reviewer count): mattpocock runs two parallel sub-agents on two separate axes; superpowers dispatches one reviewer; addyosmani describes a second model reviewing then a human deciding. They give different numbers of reviewers.
C65 FACT [Q165, Q166, Q167]: Counter-evidence (arXiv abstracts saved 2026-11-18): SWE-Skills-Bench found 92 of 98 public skills had no significant effect on pass rate; SkillsBench found curated skills raised average pass rate from 33.9 to 50.5 percent and that focused skills (3 modules or fewer) beat large bundles. Popularity of a skill therefore does not show it helps.
C66 UNKNOWN []: Not established: whether any skill named in this record was among the skills those two benchmarks tested, so I cannot say if the studies support or weaken any one of them.
C67 UNKNOWN []: Scope limit of the common core (red-team finding): it is drawn only from skills whose steps I read in full or in the quoted parts: superpowers verification-before-completion, requesting-code-review, receiving-code-review, systematic-debugging (phases 1 to 4), finishing-a-development-branch (heading and step 1); ECC verification-loop; riekelt verifying-before-done; caveman verify-and-stop; addyosmani code-review-and-quality, debugging-and-error-recovery, doubt-driven-development (process steps); mattpocock code-review and implement; wshobson code-review-excellence (phase headings); vercel web-design-guidelines. Skills I only skimmed or did not open (for example coderabbit references, sentry beyond its checklist, awesome-copilot doublecheck beyond its headings) are not counted. It is a pattern across about 15 skills, not a measured consensus of all candidates.
C68 UNKNOWN []: Codex support was not run: a codex program exists at /Users/andre.richardson/.local/bin/codex on this machine, but I did not start it because the brief was research only and a run would use the client's Codex account. Next step if wanted: run one small skill (for example superpowers verification-before-completion) through codex on a scratch task and compare with Claude Code.
C69 UNKNOWN []: Not established: whether any skill above was run in Codex by me. Codex support above rests on the repos' own install text and on the two docs pages, not on a Codex run.
C70 UNKNOWN []: Not established: independent ratings of skill quality (reviews, issue threads, blog tests). I did not open any; stars and installs measure popularity, not correctness.
C71 UNKNOWN []: Not established: licences of vercel-labs/agent-skills and riekelt/principal-engineer (no LICENSE file in either tree), and per-skill licences for the superpowers and addyosmani skills beyond the repo-level MIT file.
C72 UNKNOWN []: Not opened in full: superpowers systematic-debugging sections beyond phase 4, the code-reviewer.md template that requesting-code-review points to, the references/ files of coderabbitai, and the long tails of addyosmani test-driven-development, awesome-copilot doublecheck and wshobson code-review-excellence. Steps for these come from headings and the lines quoted only.
C73 UNKNOWN []: Not looked up: skills.sh install counts for openai and vercel-labs skills, or for the long-tail verification skills (for example kumaran-is verification-before-completion appears at 4 installs, S80).
