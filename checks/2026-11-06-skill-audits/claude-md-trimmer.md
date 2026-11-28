# Audit: daymade/claude-code-skills@claude-md-progressive-disclosurer

Date: 2026-11-06. Not installed. Raw copies of every shipped file are in `claude-md-trimmer/` (SKILL.md, references/progressive_disclosure_principles.md, references/verification-recipes.md, scripts/markdown_headings.py, scripts/profile_claude_md.py, scripts/sink_sections.py, tests/test_scripts.py, LICENSE). Fetched from raw.githubusercontent.com, path `daymade-claude-code/claude-md-progressive-disclosurer/` on `main` (the skills.sh page maps to this repo). Nothing private was sent; only public GET requests.

Labels: ˢʳᶜ = file or page opened this session. ⁱⁿᶠ = my reasoning.

## Language fact
SKILL.md and the principles file are written in Chinese (with English headings and code). ˢʳᶜ (SKILL.md lines 12-563). Jackson would have to rely on translation to review it. Fix: any adaptation must be rewritten in English by us, not copied.

## (1) What it does, step by step
Trigger (frontmatter): "Optimizes or restructures CLAUDE.md/AGENTS.md with progressive disclosure and zero information loss" when the user asks to optimize, audit, slim, split, etc. ˢʳᶜ SKILL.md:3-9

1. Step 1, baseline: back up the file and its references, record path, byte hash and time. ˢʳᶜ SKILL.md:127
2. Step 2.0, measure: `/context`, `/memory`, per-heading byte table (`scripts/profile_claude_md.py`, read-only), long-line distribution. ˢʳᶜ SKILL.md:135-158
3. Step 2.1, "signal triage": asks "删掉这一条，Claude 会不会犯错？" (if deleted, would Claude err?). If no, and it is inferable, a standard convention, obvious, covered by another source, or a stale one-off fix, it goes on a "candidate deletion" list. ˢʳᶜ SKILL.md:162-171. Safety bar: "候选删除不等于已获授权" (a candidate is not an authorized deletion). ˢʳᶜ SKILL.md:173
4. Step 2.2, sort what survives: high-frequency or severe stays in Level 1 (CLAUDE.md); triggered/low-frequency goes to Level 2 (reference files). ˢʳᶜ SKILL.md:177-187
5. Step 3, move sections to `docs/references/{topic}-sop.md`. Iron rule: "原样移动，禁止压缩" (move verbatim, no compression). For 3 or more sections it uses `scripts/sink_sections.py`. ˢʳᶜ SKILL.md:195-217
6. Step 4, rewrite Level 1: leave plain-text pointers with a "when to read" trigger. Hard gate: confirm the target file really has the text before writing any pointer. ˢʳᶜ SKILL.md:219-230
7. Step 5, verify: whole-byte-string check that each original section is inside its target; heading check; a clause-by-clause diff for compressed restatements; optional one independent reviewer. ˢʳᶜ SKILL.md:232-273

## (2) What it would change
- Yes, it edits CLAUDE.md itself. `sink_sections.py` writes the source file in place: `Path(src_path).write_bytes(new)`. ˢʳᶜ scripts/sink_sections.py (splice step).
- Moves: the original section text goes verbatim into a reference file under a provenance header "[date 下沉] ... 原文 verbatim 存档" (appended with `open(..., 'ab')`). ˢʳᶜ
- Replaces it in CLAUDE.md with a "snippet file" that must be a compressed replacement keeping the original heading. The snippet is written by the model. Spec text: "compressed replacement". ˢʳᶜ sink_sections.py docstring. Minimum snippet size is 200 bytes (a stub guard). ˢʳᶜ
- Creates new reference files; backs up source (`.bak.presink.<ts>`) and touched targets (`.bak.<ts>`). ˢʳᶜ
- Explicitly allows candidate deletion of "anti-signals" after user approval, and "correcting" or "retiring" rules by "current authority" (SKILL.md:25, 255 "已被用户或现行权威推翻的旧规则" must not be put back). ˢʳᶜ
- It does not call any model by itself. The model (Claude) does the judgment and writes snippets; the Python only moves, checks, backs up. ⁱⁿᶠ (from reading all three scripts; no LLM calls found).

## (3) Safety
- Deletes text? The script does not delete the moved text: the original goes verbatim to the reference first, and the source is restored from backup if the whole-string check fails. ˢʳᶜ sink_sections.py (verify and rollback step). It is not a transaction: on failure "reference appends kept". ˢʳᶜ
- Deletion happens at the SKILL.md workflow level (2.1 candidate list, 5b "纠错/已授权退役"), gated on user approval in prose. The gate is a written instruction, not code. ⁱⁿᶠ
- No dry-run for `sink_sections.py`: "一运行就写备份、reference 和源文件，没有 dry-run" (writes at once, no dry-run). ˢʳᶜ SKILL.md:191
- Network: grep of all scripts and tests for urlopen, requests, socket, curl, os.system found nothing; the only imports are stdlib (argparse, json, os, pathlib, shutil, datetime, re). `tests/test_scripts.py` uses `subprocess` to run the skill's own scripts. ˢʳᶜ (grep result this session). SKILL.md has links to web pages (docs/papers) but the skill fetches nothing itself. verification-recipes.md contains a recipe that runs `codex debug prompt-input` and prints hook probe results; it is manual text, not auto-run. ˢʳᶜ
- Auto-run? No hooks or settings shipped (file list has only SKILL.md, references, scripts, tests). It triggers by description match, so a casual "slim my CLAUDE.md" could load it. ⁱⁿᶠ. Its SKILL.md says it explicitly tells the model not to create hooks/monitors ("不为缩小指令而新建 hook、监控或 Skill"). ˢʳᶜ SKILL.md:28
- Writes to the symlinked `~/.claude/...` targets are refused by default ("拒写 symlink 目标"). ˢʳᶜ. Relevant here: Battery's rules are symlinked into `~/.claude`. Fix if adapted: keep that guard.

## (4) Fit to the client's root cause and rules
Root cause: no single home for rules; files contradict; Anthropic says keep CLAUDE.md under 200 lines (memory.md:88 ˢʳᶜ).

Where it fits:
- It targets "single source of truth" (its words: 单一信息源) as the test rather than line count. ˢʳᶜ SKILL.md:38. This matches the "no single home" cause.
- It tells the model to fix conflicts first: "先修会改变当前任务决策的冲突、失效规则..." ˢʳᶜ SKILL.md:28.
- Original-text move with a whole-string byte check is the strongest safeguard I found, stronger than the two installed Anthropic skills (see 5).

Where it conflicts with Jackson's rules:
- He says "Never water down Jackson's request" and "Quote Jackson exactly and never shorten a quote" (battery-harness/AGENTS.md lines 33-36 and 67 ˢʳᶜ).
- The workflow's end product is a **compressed restatement in CLAUDE.md** (the always-loaded file) of each moved section, written by the model. For a section holding his quoted rules, the always-loaded copy becomes a paraphrase. The exact words survive only in the reference file. That is a real risk of "shortening or paraphrasing his quoted rules" in the place Claude reads first. ˢʳᶜ (sink_sections.py snippet step; SKILL.md Step 4). Mitigation inside the skill: mixed paragraphs must be moved whole first and the L1 text is a "派生重述" (derived restatement) that coexists. ˢʳᶜ SKILL.md anti-pattern 6, principles case 14. It is still a paraphrase in L1.
- Principle 4 tells the model to soften emphasis: "换成平常语气" (change to ordinary tone) for CRITICAL/MUST/"铁律". ˢʳᶜ SKILL.md:385. Jackson's files use "Never", "stop", "must". Rewriting these changes his tone. The same line says the rule's boundary stays, and anti-pattern 6 forbids rewriting a quoted sentence in a mixed paragraph. ˢʳᶜ. So the guard exists for sentences in mixed paragraphs but not for plain rule bullets. ⁱⁿᶠ
- Step 2.1 proposes deleting "stale one-off fixes" and "common sense" lines. Some Jackson rules (for example "Facts only", "Talk simply") could be classed as obvious by the model. The skill says the user decides. ˢʳᶜ SKILL.md:173. Risk depends on the model following that gate.
- Bypass: the skill allows retiring rules "依据现行权威纠错" (corrected on current authority). A tie-breaker between Anthropic and Jackson is memory item "Anthropic is the tie-breaker" (MEMORY.md). ˢʳᶜ. That would be a reason to override his rule without him. ⁱⁿᶠ. Fix: require a quote-exact diff and his yes per change.

On Anthropic's 200-line target specifically: the skill refuses line count as a goal: "禁止在优化方案 / 总结中出现'从 X 行精简到 Y 行'" and says the official length advice is "用于发现可拆分内容，不是通过/失败阈值" (for finding things to split, not a pass/fail line). ˢʳᶜ SKILL.md:20, 39. It cites research (arXiv 2605.10039) saying length and position showed no detectable effect in one test. ˢʳᶜ principles evidence table. That disagrees with Anthropic memory.md:88 ("Longer files consume more context and reduce adherence"). On conflict, memory item "Anthropic is the tie-breaker" says follow Anthropic. Fix: Battery keeps the 200-line check as its own rule on top.

## (5) Overlap and agreement with installed skills and Anthropic guidance
Installed (read this session):
- `claude-md-improver` (plugin `claude-md-management` 1.0.0): `/Users/andre.richardson/.claude/plugins/cache/claude-plugins-official/claude-md-management/1.0.0/skills/claude-md-improver/SKILL.md`. Finds all CLAUDE.md files, scores them out of 100 (A-F) on commands, architecture, non-obvious patterns, conciseness, currency, actionability, prints a report, asks approval, then edits with the Edit tool. Focus: add useful info and keep it minimal. ˢʳᶜ. Same plugin ships copies under `~/Library/Application Support/Claude/local-agent-mode-sessions/.../skills/claude-md-improver/SKILL.md` (path exists, not diffed) and `.trash`.
- `claude-md-management:revise-claude-md` (command file `commands/revise-claude-md.md`, same plugin): reflects on the session, drafts one-line additions, shows diffs, applies with approval. Adds only. ˢʳᶜ
- Neither mentions `.claude/rules/`, `paths:` frontmatter, or imports (grep for rules/, path-spec, import returned only a template placeholder). ˢʳᶜ. Neither moves text, splits files, or verifies byte-for-byte.

Overlap: all three audit and edit CLAUDE.md with approval. The daymade skill does something the two do not: split a big file into references with verbatim storage, measure, check pointers. The two Anthropic-marketplace skills do something it does not: score quality and add missing commands.

Agreement with Anthropic memory.md (opened this session):
- Imports: agrees. It states imports load in full at start and save no context ("@import 不省上下文"), matching memory.md:88 and the import section. ˢʳᶜ SKILL.md:324-334. It forbids using `@import` as an offload tool.
- `.claude/rules/` and `paths:`: partly. It says path-related rules go in `.claude/rules/` with `paths:` and that unconditional rules still load every session (SKILL.md:103, 154). ˢʳᶜ. But its main workflow routes to `docs/references/` plain-text pointers (read on demand by the model), not to `.claude/rules/`. Pointers depend on Claude choosing to read the file; `paths:` rules load automatically on a matching file read. For Jackson's "no single home" problem the right home is rules plus paths; the skill treats that as an option, not the default. ⁱⁿᶠ. Fix: adapt Step 3 so path-bound rules go to `.claude/rules/*.md` with `paths:`.
- Audit: memory.md:92-98 documents `/doctor prompt-audit` for conflicts, which finds contradictions and edits only on request. The daymade skill never mentions it (grep not run on that string; I did not find it in the text I read). ⁱⁿᶠ. Fix: use `/doctor prompt-audit` for the contradiction part.

## (6) Reputation, last commit, license
- Repo daymade/claude-code-skills: created 2025-10-22, 1,517 stars, 232 forks, 5 open issues, pushed 2026-11-06T07:22Z. ˢʳᶜ GitHub API.
- This skill's path last changed 2026-10-09 ("docs: preserve shared instructions and verify runtime loading"); before that 2026-09-24 (two commits). ˢʳᶜ GitHub commits API. Version in marketplace commit: 1.2.0 to 1.2.1 on 2026-04-19. ˢʳᶜ
- License: MIT, copyright 2025 daymade. ˢʳᶜ LICENSE
- Author is an individual, not Anthropic. The commits are co-authored by Claude (model-written repo). ˢʳᶜ commit messages. No external review of this skill found; I did not search for third-party reviews. ⁱⁿᶠ
- Tests: 233 lines, python parse of all scripts OK; I did not run the tests (they invoke the skill's scripts, which write files). ˢʳᶜ parse check only.

## (7) Verdict: ADAPT INTO BATTERY (do not adopt as is)

Reasons, sourced:
1. Keep: verbatim move, whole-byte check, backup, symlink refusal, pointer gate, measure-first. These match Jackson's rules about exact quotes and "verified before presented". ˢʳᶜ (scripts, SKILL.md Steps 3-5)
2. Do not adopt as is, because: (a) its L1 output is a model-written compressed restatement, which can paraphrase his quoted rules in the loaded file ˢʳᶜ; (b) it tells the model to soften emphasis and to retire "outdated" rules on its own reading of authority ˢʳᶜ; (c) Chinese-language instructions Jackson cannot review directly ˢʳᶜ; (d) it argues against the 200-line target Anthropic gives ˢʳᶜ; (e) default destination is plain pointers, not `.claude/rules/` ˢʳᶜ; (f) no dry-run, so a bad spec writes immediately ˢʳᶜ.
3. Why not REJECT: nothing else I read does verbatim moves with byte verification; the two installed skills only add or score. ˢʳᶜ
4. What to build (Battery): an English skill that (i) lists every contradiction with exact quotes and file:line, (ii) moves rules to one home (`.claude/rules/` with `paths:` where scoped) as byte-identical copies, (iii) leaves in CLAUDE.md only a pointer or Jackson's exact words, never a paraphrase, (iv) shows exact diffs and needs his "yes" per change, (v) adds a dry-run, (vi) checks Anthropic's 200-line target as its own rule, (vii) records a receipt in `checks/`.

Unchecked: whether installed Cowork copy of claude-md-improver matches the cache copy; whether `/doctor prompt-audit` is available in this install (needs Claude Code v2.1.283 or later per memory.md:92-98; version not checked). Fix: diff the two SKILL.md files and run `claude --version` before design.
