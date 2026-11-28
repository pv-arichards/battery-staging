# Agent-traversable Obsidian and plain-markdown knowledge bases for coding agents (researched 2026-10-07)

Conventions used below.
- Labels: [Sourced] = opened this session, source ID given. [Inference] = my reasoning from named sources. [Judgment] = opinion. [Unverified] = not opened or only seen in a search snippet.
- Citations are `P1-n` or `P1-n:line`. Local files carry line numbers. The Source register (last section) gives every ID's full URL or absolute path.
- Web pages were read through WebFetch, which summarizes with a small model. Where a number matters I cross-checked it on a second page or the raw file, and I say so.
- Repo "last update" = `pushed_at` from the GitHub API (P1-52), read 2026-10-08. Stars were read at the same time.

## What exactly does Karpathy's LLM-wiki gist specify, and which public projects implement it?

### Takeaway
The gist is an abstract "idea file", not code. It specifies three layers (immutable raw sources, an LLM-owned wiki, a schema file such as CLAUDE.md), three operations (ingest, query, lint), and two special files (`index.md` = content catalog read first at query time, `log.md` = append-only chronological record). Orphans appear only as one lint target ("orphan pages with no inbound links") and in the graph-view tip; no procedure is given. At least five public projects implement it, with different link styles and different orphan mechanisms.

### Cited Findings
- Layers: raw sources "immutable ... the LLM reads from them but never modifies them"; the wiki "The LLM owns this layer entirely"; the schema is "a document (e.g. CLAUDE.md for Claude Code or AGENTS.md for Codex)" that defines structure, conventions and workflows, co-evolved over time — [Sourced] P1-1 (raw file lines 27-33, saved copy at P1-2).
- Ingest: LLM reads source, discusses takeaways, writes a summary page, updates index, updates entity/concept pages, appends to log; "a single source might touch 10-15 wiki pages"; Karpathy prefers one source at a time with the human involved — [Sourced] P1-1 (line 37 of the raw file region "Ingest").
- Query: LLM searches pages, reads them, synthesizes a cited answer; "good answers can be filed back into the wiki as new pages" — [Sourced] P1-1.
- Lint (exact list): contradictions, stale claims superseded by newer sources, "orphan pages with no inbound links", concepts lacking a page, missing cross-references, data gaps fillable by web search — [Sourced] P1-1 (raw line 41).
- `index.md`: "a catalog of everything in the wiki — each page listed with a link, a one-line summary, and optionally metadata like date or source count. Organized by category"; updated on every ingest; at query time "the LLM reads the index first to find relevant pages, then drills into them. This works surprisingly well at moderate scale (~100 sources, ~hundreds of pages) and avoids the need for embedding-based RAG infrastructure" — [Sourced] P1-1 (raw line 47).
- `log.md`: "append-only"; entries start with a consistent prefix such as `## [2026-04-02] ingest | Article Title` so `grep "^## \[" log.md | tail -5` works — [Sourced] P1-1 (raw line 49).
- Search at scale: "at small scale the index file is enough, but as the wiki grows you want proper search"; suggests qmd (hybrid BM25/vector, CLI + MCP) — [Sourced] P1-1 (raw line 53); qmd confirmed: three modes `search` (BM25), `vsearch` (vector), `query` (hybrid + LLM rerank), MCP tools query/get/multi_get/status/metadata, ~900-token chunks — [Sourced] P1-9. qmd's only numbers are illustrative fixture scores (BM25 ~0.50, vector ~0.70, hybrid ~1.00), "not a formal evaluation" — [Sourced] P1-9.
- Orphans in tooling tips: "Obsidian's graph view ... which pages are hubs, which are orphans"; Dataview for frontmatter queries; wiki is "just a git repo of markdown files" — [Sourced] P1-1 (raw lines 59-62).
- Gist date: the gist page's first `datetime` attribute is 2026-04-04T16:25:13Z (later ones 2026-09-16, 2026-09-17 are probably comment times) — [Sourced] P1-1 page fetch via curl; a search snippet said "April 3, 2026" — [Unverified] (search result P1-55). Conflict is one day; the page value is the one I opened.
- Implementations opened this session (details in the catalogue section): claude-obsidian (P1-3), obsidian-wiki by Ar9av (P1-5), llm-obsidian-wiki by ignromanov (P1-7), obsidian-mind (P1-4, extends the pattern to job growth), nanowiki (GitHub description says "inspired by Andrej Karpathy's vision of an 'LLM Wiki'", 2 stars, pushed 2026-09-14) — [Sourced] P1-52. The topic page `github.com/topics/karpathy-llm-wiki` was listed by a search (said to list 42 repos) but I did not open it — [Unverified] P1-55.
- No official Karpathy implementation: the gist says "your agent will build out the specifics in collaboration with you" — [Sourced] P1-1 (raw line 5-ish intro); search snippet repeated it — [Unverified] P1-55.

### Inferences
- [Inference] The gist leaves orphan handling undefined, so every implementation invents its own. That is why the mechanisms below disagree (inbound-only vs inbound-and-outbound; LLM procedure vs script vs write-time hook).
- [Inference] The ~100-sources / hundreds-of-pages boundary is Karpathy's own claim for where index-first works without RAG. Andre's vault (job, team, project, company, learning notes) will be well under that at the start, so index-first is inside the stated working range.

### Gaps
- Karpathy's own wiki size claims (words/tokens) were in secondary sources only (search P1-55) and conflict (400k vs 500k words); not opened. Not needed for the decision.
- The last ~36k characters of the gist page (comments) were not read; they are community comments, not the spec.

## The claude-obsidian plugin: upstream, layout, ingest and query behavior, lint and orphan approach

### Takeaway
Upstream is github.com/AgriciDaniel/claude-obsidian (MIT, ~15.4k stars, pushed 2026-09-10). The local copy is v1.6.0 (last local commit 2026-04-24), so it lags upstream (README badge shows v2.2.0). It is wikilink-first, has an index + per-domain `_index.md` + `hot.md` cache + `log.md` (newest entry at top), and its orphan lint is a prose procedure the LLM executes (no inbound wikilinks), run manually every 10-15 ingests, with approval before fixes. Optional "DragonScale" scripts add address and duplicate-page checks. No measured results are reported.

### Cited Findings
- Upstream and version: local `plugin.json` names repository `https://github.com/AgriciDaniel/claude-obsidian`, version 1.6.0, license MIT, based on "Andrej Karpathy's LLM Wiki pattern" — [Sourced] P1-33:1-12 (plugin.json). Local git remote `git@github.com:AgriciDaniel/claude-obsidian.git`; local last commit 2026-04-24 ("docs: fix v1.6.0 release body rendering on GitHub") — [Sourced] command output this session (P1-34).
- GitHub page: 15.4k stars, 1.5k forks, MIT, 282 commits, "Self-organizing AI second brain for Obsidian + Claude Code", release badge v2.2.0, no benchmarks — [Sourced] P1-3. API: stars 15398, pushed 2026-09-10T17:44:23Z — [Sourced] P1-52. Discrepancy: local v1.6.0 vs badge v2.2.0 means the installed plugin is behind upstream by at least one major version (could not open release notes; Releases section rendered empty).
- Layout: `.raw/` (immutable sources), `wiki/` (index.md, log.md, hot.md, overview.md, sources/, entities/, concepts/, domains/, comparisons/, questions/, meta/), `_templates/`, `_attachments/`, `WIKI.md` as the schema — [Sourced] P1-37:130-170 region (architecture tree, index at :148, log at :149) and P1-36:15-20.
- Rules: "Every wiki page has frontmatter. No exceptions." / "Wikilinks over paths. Use `[[Page Name]]` not `[text](path/to/file.md)`." / "Atomic notes" — [Sourced] P1-37:174-176.
- Cache-first read order for other projects: "1. Read wiki/hot.md first ... 2. read wiki/index.md 3. read wiki/<domain>/_index.md 4. Only then read individual wiki pages. Do NOT read the wiki for general coding questions" — [Sourced] P1-36:40-46.
- wiki-query modes: Quick (hot.md + index.md only, ~1,500 tokens), Standard (hot + index + 3-5 pages, ~3,000), Deep (full wiki, ~8,000+); "Follow wikilinks to depth-2 ... No deeper"; files good answers back to `wiki/questions/`; if not answerable: "Do not fabricate. Do not answer from training data if the question is about the specific domain in this wiki" — [Sourced] P1-30:17-21, 42, 44, 161-164. The token figures are the plugin's own estimates, not measurements — [Inference] (file gives no method).
- wiki-ingest: delta tracking via `.raw/.manifest.json` with md5 hash per source, skip if unchanged ("Already ingested (unchanged)") — [Sourced] P1-32:14-47. Single-ingest steps: summary in `wiki/sources/`, entity pages, concept pages, domain `_index.md`, overview, `index.md`, `hot.md`, then append to `log.md` with prefix `## [YYYY-MM-DD] ingest | Source Title` and "new entries at the TOP" — [Sourced] P1-32:99-120. Contradictions flagged with `> [!contradiction]` callouts — [Sourced] P1-32:121.
- wiki-lint checks (10): orphan pages ("no inbound wikilinks"), dead links, stale claims, missing pages, missing cross-references, frontmatter gaps, empty sections, stale index entries, address validity, semantic tiling — [Sourced] P1-31:20-29. Cadence: "Run lint after every 10-15 ingests, or weekly. Ask before auto-fixing anything. Output a lint report to `wiki/meta/lint-report-YYYY-MM-DD.md`" — [Sourced] P1-31:12. Orphan deletion "Needs review before fixing ... (they might be intentionally isolated)" — [Sourced] P1-31:360-363.
- Naming rule enforced in lint: filenames Title Case with spaces; "Filenames must be unique across the vault. Wikilinks work without paths only if filenames are unique" — [Sourced] P1-31:80-87.
- Scripted (non-LLM) parts of lint exist only for the opt-in DragonScale features: `scripts/allocate-address.sh` (address `c-NNNNNN` regex, uniqueness, counter drift) and `scripts/tiling-check.py` (ollama `nomic-embed-text` cosine similarity; error >= 0.90, review 0.80-0.90; warns > 500 pages, hard-fails > 5000; bands "NOT calibrated") — [Sourced] P1-31:161-216, 243-347. The orphan and dead-link checks have no script in the file — [Sourced] P1-31:20-21 (prose list only).
- Hooks: SessionStart `cat wiki/hot.md`; PostCompact re-read hot.md; PostToolUse on Write|Edit auto-`git commit`; Stop hook prints "WIKI_CHANGED ... update wiki/hot.md" when wiki changed. No hook runs lint — [Sourced] P1-35:1-50.
- Optional MCP and "obsidian-cli" use for backlink queries is mentioned in README/skills; the plugin recommends kepano/obsidian-skills syntax if installed — [Sourced] P1-32:10; and CLAUDE.md "MCP (Optional)" — [Sourced] P1-36:61-64.
- Measured results: none reported on the GitHub page — [Sourced] P1-3.

### Inferences
- [Inference] hot.md is a cache-first layer ahead of the index: it solves "where did we leave off" at ~500 tokens, which matches Andre's "cache-first" requirement more directly than any other example found.
- [Inference] Because lint is a prose procedure with human-approval and a 10-15-ingest cadence, orphans can accumulate between runs; there is no write-time guard.

### Gaps
- Upstream v2.2.0 changes (the plugin may have added scripts since 1.6.0). Fix: read the upstream CHANGELOG at the tag before copying any mechanism.
- `skills/wiki/SKILL.md` (234 lines) and `save`, `wiki-fold` were not read; not needed for the ingest/query/lint question.

## Other locally installed skills that touch this (obsidian-notes, loop-and-gate-foundation, mind-plus-plus, vault-anything, desktop-commander obsidian-vault and knowledge-base)

### Takeaway
All six exist locally and are real public projects. They split on link style: obsidian-notes and the desktop-commander knowledge-base skill use relative markdown links; claude-obsidian, vault-anything, mind-plus-plus, desktop-commander obsidian-vault and loop-and-gate (in `Related:` lines) use wikilinks. Only obsidian-notes ships a deterministic orphan/broken-link script; the desktop-commander KB skill defines orphans by `rg` search against an index registry; loop-and-gate is the only one with a mistake-to-rule promotion loop with a verification gate.

### Cited Findings
**obsidian-notes** (local plugin, `vault_lint.py`)
- Purpose: lint a markdown folder for broken/mis-cased/ambiguous links, orphans, duplicate basenames, missing indexes, bad frontmatter; write indexes; convert wikilinks to relative links; drive the Obsidian CLI — [Sourced] P1-38:3.
- Link rule: relative markdown links because "GitHub does not render wikilinks"; "kepano/obsidian-skills prefers wikilinks for vault-only readers; this skill takes the opposite rule" — [Sourced] P1-38:10, 39.
- Index convention: one index per folder, one line each `[title](path): when to read it`; "a bare path is the one index shape agents measurably ignore or load whole" (the skill gives no source for "measurably"; I searched its LEARNINGS.md, references/ and ai-docs/ and found no data) — [Sourced] P1-38:37; the "measurably" claim is [Unverified]. Index under about 200 lines; "every document is reachable in two hops"; every document ends with a `Related:` line — [Sourced] P1-38:37-38.
- Orphan fix: "link it from its folder's index or the document it belongs to; say which orphans may be drafts to delete" — [Sourced] P1-38:30. `--fix-index` writes `INDEX.md` and links it from the nearest index above so it is not itself an orphan — [Sourced] P1-38:29.
- Evidence rule: lint is proven by a Bash call of `vault_lint.py` in the trace, "never by the reply" — [Sourced] P1-38:58. Frontmatter: `title`, `date`, `tags: [a, b]`, `aliases` — [Sourced] P1-38:40.
- Script contract (`--help` run this session): errors (exit 1) = broken markdown links, broken/ambiguous wikilinks, bad frontmatter; warnings = orphans, folders without an index, duplicate basenames, links outside root; "Only an index at the root is exempt from the orphan check"; a folder whose every file is linked from some index is not reported — [Sourced] P1-39:16-22 and `--help` output.
- Its own research file records Obsidian CLI 1.12.4 (2026-02-27), kepano/obsidian-skills as de-facto agent skill set (wikilink-first), and "No published eval suite for agent-written Obsidian notes was found" — [Sourced] P1-40:11-17. These are second-hand to me (written by another agent); I re-verified the CLI and kepano facts directly (P1-12, P1-24).

**loop-and-gate-foundation** (v0.5.0, author Shane Logsdon, MIT, upstream github.com/slogsdon/loop-and-gate-foundation, 0 stars, pushed 2026-09-30)
- Vault layout: `MEMORY.md` (index, "Always loaded, kept under ~40 lines"), `Inbox/`, `Profiles/`, `Daily/` (episodic, append-only), `Knowledge/` (semantic, one topic per note), `Reflections/` (improvement signals) — [Sourced] P1-41:45-60 region and `vault.example/` listing.
- Capture: before creating, "Check `vault/MEMORY.md`'s Knowledge index for an existing note on the topic. Update the existing note rather than creating a near-duplicate"; index line format `- [<Topic>](Knowledge/<topic-slug>.md) — <what question this note answers>`; max 5 captures per session; note body may carry `Related: [[other-note]]` — [Sourced] P1-42:25-44, 52-53. So: relative markdown links in the index, wikilinks in `Related:`.
- Cache stability rule: MEMORY.md is "read-only until session close" so the prompt-cache prefix is not invalidated — [Sourced] P1-41:96-104.
- Self-improvement from logged mistakes: `reflect` writes "What didn't" + one-sentence lesson + a `Proposed change` block (`status: proposed`) — [Sourced] P1-43:38-54; `improve` applies a proposal only if the signal repeated in 2+ reflections AND is concrete AND survives a `verify` pass (a fresh-context subagent that never sees the Reflections note); skills capped at ~80 lines; "Self-modification without a reviewable diff is forbidden" — [Sourced] P1-44:18-30, 35, 55. Verify skill: subagent returns `verdict: keep | drop`, `why`, `evidence` and must try to refute — [Sourced] P1-45:36-60.
- No orphan check found: grep of CLAUDE.md for "orphan" returned nothing (greps for orphan|index|MEMORY.md|wikilink returned only index/MEMORY lines) — [Sourced] P1-41 (grep run this session). Index discipline is by convention (capture step 2 and reflect step 3) only.

**mind-plus-plus** (v1.2.5, Felipe Venturini, upstream github.com/felipe-venturini/mind-plus-plus, MIT, 0 stars, pushed 2026-07-14)
- Folder base structure: `clients/`, `products/`, `operational/{tasks,config,daily,meetings,decisions,mocs}`, `personal/{notes,learning,goals,daily,projects}`, `shared/{templates,prompts,attachments}`, `inbox/`, `archive/` ("move here, never delete") — [Sourced] P1-47:46-69.
- Setup writes a `CLAUDE.md` at the vault root with "Obsidian conventions (wikilinks, frontmatter)" — [Sourced] P1-47:115-120.
- `knowledge-search`: "every claim ... must be backed by a wikilink to the source", "prefers to say 'nothing found in the vault' over inventing context", searches by grep, scopes by folder, caps ~15 candidates, ranks dashboards/ADRs above meeting notes — [Sourced] P1-48:8-12, 28-60. This is grep-scoped search with no central index file.
- Ships a read-only `vault-auditor` agent for "orphan files, missing frontmatter, and overdue tasks" (tools: Read, Glob, Grep) — [Sourced] agent description in this session's agent list (not a file I opened) — treat as [Unverified] for internals.

**vault-anything** (v0.1.0, burakolgun, upstream github.com/burakolgun/vault-anything, MIT, 5 stars, pushed 2026-07-02)
- Generates a Karpathy-style Obsidian wiki from source code plus `raw/` static docs in five phases (scan, analyze, cluster + skeleton, write pages, quality review) — [Sourced] P1-49:9, 54-58.
- Link style: pages written with `[[wikilinks]]` from a precomputed "wikilinkMap" of page titles — [Sourced] P1-49:263-265.
- Quality: a script `run-review.mjs` returns a `qualityScore` out of 100, issues, warnings; auto-fix strips backticks and adds missing front-matter fields, then re-reviews once — [Sourced] P1-49:284-305. It does not say the review checks orphans; the grep for "orphan" in the file returned no matches — [Sourced] (grep this session).
- Incremental updates diff each sub-repo against its recorded commit hash (`/vault-anything:vault-update`) — [Sourced] P1-49:85-111. Relevant to Andre's "team code" corner: a vault generated from code can be refreshed by commit diff.

**desktop-commander `obsidian-vault`** (same publisher repo github.com/wonderwhy-er/DesktopCommanderMCP)
- Wikilinks by filename; MOCs tagged `type: moc`; "Keep a top-level Home / Index MOC that links to all topic MOCs"; "Maintain a Home/Index MOC as the single entry point an agent reads first"; one-line `summary` property per note — [Sourced] P1-50:26-50, 171-180.
- Orphan definition used here: "a note with no inbound or outbound links"; detection by `start_search` for `[[Title]]` hits, graph view, or Dataview `LIST WHERE length(file.inlinks) = 0 AND length(file.outlinks) = 0` — [Sourced] P1-50:120-137. Checklist item: "New/changed notes linked from at least one MOC or note (no new orphans)" — [Sourced] P1-50:195.
- Folder numbering `00-inbox/ 10-notes/ 20-mocs/ 30-projects/ 90-assets/ 99-archive/` — [Sourced] P1-50:143-152.

**desktop-commander `knowledge-base`**
- Principle: "Index-first navigation ... No note is 'in' the KB unless it's registered in the index"; stable IDs `YYYYMMDD-slug`; relative links with a relationship phrase (prerequisite / supports / contrasts / see-also), mirrored in `related:` frontmatter; controlled tag list in `INDEX.md` — [Sourced] P1-51:20-34, 62-100.
- Registry line format: `` `id` — **Title** — `path` — one-line description``; "Any create / rename / delete MUST update this registry and the topic's `_topic.md` in the same change" — [Sourced] P1-51:114-131.
- Orphan check: "no *inbound* links — outbound doesn't matter": search the KB for the note's id and slug, "discount the self-matches" (own file, INDEX.md, `_topic.md`); also "don't infer resolution from a text hit" — confirm each registry path exists with `get_file_info`, and that every file on disk is registered — [Sourced] P1-51:165-177.

### Inferences
- [Inference] Two orphan definitions conflict inside the same publisher's skills (inbound-and-outbound in `obsidian-vault`; inbound-only in `knowledge-base`). The Obsidian CLI separates them (`orphans` = no incoming, `deadends` = no outgoing, P1-12). Andre's rule should name which one it enforces.
- [Inference] The desktop-commander KB registry-vs-disk comparison is the only local mechanism that catches both directions (file on disk not registered; registry entry whose file is missing).

### Gaps
- Not opened: mind-plus-plus `vault-auditor` agent file internals; `weekly-review`, `process-inbox` skills; vault-anything `run-review.mjs` rules (script not read). Fix: read those scripts before copying any "quality score".
- The `obsidian-vault` skill under `shazam:` (Matt Pocock's skills repo, 279k stars per API) exists in the skill list but I did not open it.

## What official Obsidian docs cover on orphans, dead ends, properties, Bases and the CLI, and what an agent can rely on

### Takeaway
Official docs define orphans only as a Graph-view filter and as a CLI command; `deadends` and `unresolved` exist only in the CLI; Properties are YAML frontmatter; Bases are a core plugin over properties saved as `.base`; the CLI needs a running Obsidian 1.12.7+ app. Headless, repo-level enforcement therefore needs an external script.

### Cited Findings
- Docs moved: `help.obsidian.md/...` now 301-redirects to `obsidian.md/help/...` (the brief's domain is stale; same content) — [Sourced] WebFetch redirects, P1-10 to P1-15.
- Graph: Filters option "Orphans" "toggles whether to show notes without any links"; "Existing files only" toggles whether to show only notes that exist (links can point to non-existent notes) — [Sourced] P1-10.
- Backlinks core plugin: linked mentions vs unlinked mentions ("backlinks to any unlinked occurrence of the active note's name"); the page does not mention orphans or dead ends — [Sourced] P1-11.
- CLI (version requirement: installer 1.12; install steps say 1.12.7 or later): `orphans` "List files with no incoming links", `deadends` "List files with no outgoing links", `unresolved` "List unresolved links in vault", plus `backlinks`, `links`, `properties`, `search`, `read`, `create` (overwrite flag). It connects to a running Obsidian instance; the docs also say the first command launches it if closed — [Sourced] P1-12 (page text is internally inconsistent about "must be running"; the page says both).
- Links: wikilinks and Markdown links "are equivalent"; "If interoperability is important to you, you can disable Wikilinks and use Markdown links instead"; markdown link destinations must be URL-encoded; docs do not describe shortest/relative/absolute link format — [Sourced] P1-15.
- Properties: types Text, List, Number, Checkbox, Date, Date & time, Tags; stored "in YAML format at the top of the file"; default properties `tags`, `aliases`, `cssclasses`; a name has one type vault-wide; the page says nothing about invalid YAML handling — [Sourced] P1-13.
- Bases: core plugin, "database-like views of your notes"; saved as `.base` or embedded in code blocks; "All the data in Obsidian Bases is stored in your local Markdown files and their properties"; the page does not state the introducing version nor mention `file.hasLink`/`file.backlinks` — [Sourced] P1-14. (Desktop-commander skill says "Bases is built in since Obsidian 1.9" — [Sourced] P1-50:23 but unconfirmed by the official page.)

### Inferences
- [Inference] An agent can rely on: YAML frontmatter as the property store (reliable, plain text); wikilink and markdown-link equivalence (documented); CLI `orphans`/`deadends`/`unresolved` (documented, but only with the app installed and running — not usable in CI or a headless coding-agent sandbox). It cannot rely on Obsidian to detect "unreachable from the root index" — no official feature does.
- [Inference] The local obsidian-notes note says Obsidian Headless is a Sync client, not a headless CLI (P1-40:25); I did not re-fetch that page.

### Gaps
- Properties docs do not state how Obsidian treats malformed YAML (obsidian-notes asserts "Obsidian shows invalid frontmatter as no properties", P1-38:31, unverified by me). Fix: test by opening a note with bad YAML in the app, or avoid reliance and lint YAML with a script.
- Bases filter functions for links (`file.hasLink` etc.) not confirmed on the opened page. Fix: open `https://obsidian.md/help/bases/syntax` before using link filters.

## Which Anthropic docs describe index-first or just-in-time retrieval, and what exactly do they claim

### Takeaway
Anthropic documents three relevant mechanisms: Claude Code's CLAUDE.md (loaded up front, target under 200 lines), auto memory (`MEMORY.md` index loaded each session, first 200 lines or 25KB, topic files read on demand), and Agent Skills' progressive disclosure (about 100 tokens of metadata per skill always loaded, SKILL.md body under 5k tokens when triggered, bundled files only when read). The context-engineering post endorses a hybrid: some context up front, the rest just in time via lightweight identifiers, glob and grep. None of these pages reports a benchmark of index navigation versus RAG.

### Cited Findings
- Memory page: two systems, CLAUDE.md (you write) and auto memory (Claude writes); both "loaded at the start of every conversation" but "Claude treats them as context, not enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook" — [Sourced] P1-16.
- Size: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence"; imports with `@path` "don't reduce its context cost, because imported files also load at launch"; path-scoped rules (`paths:` frontmatter) load only when Claude reads matching files; subdirectory CLAUDE.md files "load on demand" — [Sourced] P1-16 (file lines 31, 64, 88, 102-104, 209 of the saved page).
- Auto memory: loaded "first 200 lines or 25KB"; directory `~/.claude/projects/<project>/memory/` with `MEMORY.md` "Index, one line per memory, loaded into every session" plus one topic file per memory; "MEMORY.md acts as an index of the memory directory"; machine-local, shared across worktrees of one repo — [Sourced] P1-16 (saved-page lines 31, 512-535).
- Context engineering: just-in-time retrieval means agents "maintain lightweight identifiers (file paths, stored queries, web links, etc.)" and load data at runtime; "Folder hierarchies, naming conventions, and timestamps all provide important signals"; hybrid: "CLAUDE.md files are naively dropped into context up front, while glob and grep allow it to navigate"; "runtime exploration is slower than retrieving pre-computed data"; structured note-taking e.g. "a custom agent maintaining a NOTES.md file" — [Sourced] P1-17 (quotes via WebFetch summary; short quotes exact as returned).
- Skills: Level 1 metadata "~100 tokens per Skill", Level 2 SKILL.md "Under 5k tokens", Level 3 bundled files and scripts "None until accessed"; "Skills ... load on demand"; description limit 1024 chars, name 64 chars lowercase/hyphens — [Sourced] P1-18.
- Claude Code docs hold that Claude "can read `AGENTS.md` ... in place of CLAUDE.md" (v2.1.277+) — [Sourced] P1-16 (saved-page line 351-362).

### Inferences
- [Inference] The documented pattern "small always-loaded index + one-line descriptions + on-demand bodies" is the same shape as Karpathy's `index.md`, claude-obsidian's hot.md/index, loop-and-gate's MEMORY.md (~40 lines) and Claude Code's own `MEMORY.md` (200 lines). Matching it is aligned with vendor guidance.
- [Inference] Andre's `CLAUDE.md` at the vault root should stay under 200 lines and delegate to the index; importing the index with `@` would load it every session (no saving).

### Gaps
- Anthropic's own head-to-head of index navigation vs RAG vs grep: not found. Searches tried: "benchmark grep agentic search vs vector RAG coding agents retrieval comparison" (P1-53 snippets); the Anthropic pages above (P1-16, P1-17, P1-18). A secondary claim that Anthropic "removed vector search from Claude Code" in May 2025 appeared in a search snippet; I could not confirm it against an Anthropic source — [Unverified] P1-53.

## Public benchmarks or reports comparing index/hierarchy navigation, grep/agentic search and vector RAG at small scale

### Takeaway
Three small, partial data points; none is a coding-agent head-to-head at small scale. (1) arXiv 2605.15184: grep beat vector retrieval on a 116-question LongMemEval sample across Chronos, Claude Code, Codex, Gemini CLI harnesses, but it is conversation memory, and scores varied strongly by harness. (2) obsidian-wiki's own n=2 study on a 38-page vault. (3) arXiv 2604.11243: a four-query wiki-vs-RAG token comparison (47K vs 305K) on one unnamed domain. Everything else found is vendor-blog or unverified.

### Cited Findings
- arXiv 2605.15184 "Is Grep All You Need? How Agent Harnesses Reshape Agentic Search" (Sen, Kasturi, Lumer, Gulati, Subbiah; submitted 14 May 2026, cs.CL): "grep generally yields higher accuracy than vector retrieval in our comparisons in experiment 1"; overall scores "depend strongly on the harness and tool-calling style"; experiment 1 uses a 116-question LongMemEval sample; experiment 2 adds unrelated conversation history as distraction; the page is about conversation memory, not code; no accuracy numbers on the abstract page — [Sourced] P1-20.
- obsidian-wiki study (Claude Sonnet, headless; one real 38-page vault; 4 question types: path, bridges, clusters, impact; 4 questions x 2 conditions x 2 reps = n=2 per cell): wall time 81s -> 19s (4.4x), correctness 44% -> 83%, agent turns 9.9 -> 4.6, cost $0.202 -> $0.208; authors call it small; one "after" run ignored the CLI, hand-grepped and wrongly declared a page isolated; ground truth checked against networkx, not the project's code; "the unaided model routing paths through `index.md`" caused the accuracy gap — [Sourced] P1-6 (PR #175) and P1-5 (README); the figures matched on both pages. NOTE: these are graph-structure questions (paths, bridges, clusters), not "check the base before re-researching" questions.
- arXiv 2604.11243 "Knowledge Compounding" (Wen and Ku; submitted 2026-04-13, revised 04-15; econ.EM): wiki "compounding" vs matched RAG baseline; measured over 4 queries 47K vs 305K cumulative tokens (84.6% saving); 30-day figures (53.7% / 81.3%) are projections not observations; one domain; built on a C# OpenClaw reimplementation — [Sourced] P1-21.
- qmd's illustrative fixture scores (BM25 ~0.50, vector ~0.70, hybrid ~1.00) are "illustrative rather than a formal evaluation" — [Sourced] P1-9.
- obsidian-mind reports: with an MCP server wired and no repo-side instruction a session made zero vault calls and re-implemented a design the vault had recorded as rejected; with the instruction it refused and cited the note; "across a day of real use, captures ran roughly four times heavier than consultations"; no sample size or method — [Sourced] P1-4.
- Search snippets reporting "71.5x fewer tokens" (a Substack, single author), "up to 95% fewer tokens" (MindStudio), "wiki wins below ~50K-100K tokens" (Atlan/ExplainX) — [Unverified] P1-55; none opened; the search engine itself said these are vendor or single-author figures with no methodology shown.
- claude-obsidian and llm-obsidian-wiki report no measurements — [Sourced] P1-3, P1-7. basic-memory and Cline Memory Bank report none — [Sourced] P1-9b, P1-8.

### Inferences
- [Inference] The only evidence bearing directly on "does the agent consult the base before re-researching" is obsidian-mind's zero-call result: a base the agent is not told to consult goes unused. This supports an explicit consult-first rule in `CLAUDE.md` plus a hook, not just a good index.
- [Inference] arXiv 2605.15184 supports using plain grep over files for exact-anchor lookups (names, paths, dates), which a small vault's frontmatter and naming conventions make possible. It does not show index files beat grep.
- [Judgment] At Andre's expected scale (tens to low hundreds of notes) a measured index-vs-grep comparison is cheap to run himself: same question set, count tool calls and tokens, as obsidian-wiki did.

### Gaps
- No public coding-agent benchmark of small markdown vault navigation (index vs grep vs vector) found. Searches tried: "benchmark grep agentic search vs vector RAG coding agents retrieval comparison"; "LLM wiki index.md vs RAG small scale benchmark tokens Karpathy wiki experiment results"; "karpathy LLM wiki obsidian claude code implementation github" (all via WebSearch, snippets P1-53, P1-55, P1-54). Full text of arXiv 2605.15184 (numbers) not opened.

## Which linters or scripts enforce "no orphan notes", and what do they miss

### Takeaway
Found three enforcement styles: scripts (obsidian-notes `vault_lint.py`, llm-obsidian-wiki `find-orphans.sh`/`verify-tree-topology.sh`), LLM-procedure lint (claude-obsidian wiki-lint, obsidian-wiki /wiki-lint), and write-time hooks (obsidian-mind PostToolUse validates wikilinks/frontmatter; Stop hook surfaces drift). All the orphan checks I could test or read count any inbound link, so a cluster of notes that only link to each other, or a note that links to itself, passes. I demonstrated this on `vault_lint.py`.

### Cited Findings
- `vault_lint.py` orphan rule: counts an inbound link from any file (`inbound[key][0] += 1` in `credit()`), flags a file only if its count is 0 and it is not the root index — [Sourced] P1-39:284-294, 356-358. Demonstration this session (scratch folder, outside the vault): files `sub/a.md` and `sub/b.md` linking only to each other (unreachable from `README.md`) and `sub/c.md` linking only to itself were NOT flagged; only `sub/d.md` (no inbound link) was — [Sourced] P1-56 (command output; exit 0). Also "folders without index" was flagged for `sub`.
- That script's docstring says links from index files cover a folder, errors cover broken links/wikilinks and frontmatter, exit 1 on error — [Sourced] P1-39:14-22.
- obsidian-mind: `/om-vault-audit` ("Audit indexes, links, orphans, stale context", weekly), subagents `cross-linker` and `vault-librarian`; PostToolUse hook validates frontmatter and wikilinks on `.md` writes, blocks misplaced memory files, flags oversized notes; SessionStart/Stop inject "vault-hygiene drift flags"; `/om-tidy` "never deletes or commits"; "A note without links is a bug" — [Sourced] P1-4 (README; WebFetch summary, hook names and quotes returned from raw README).
- llm-obsidian-wiki: `find-orphans.sh` ("pages with no backlinks"), `wiki-health.sh` aggregate, `verify-tree-topology.sh` (index at most 100 links, hubs at most 15 members), checks for shallow pages, missing TLDRs, source hash drift, index drift, forgetting-curve staleness — [Sourced] P1-7 (README via WebFetch).
- obsidian-wiki (Ar9av): `/wiki-lint` for "broken links, orphans, contradictions"; claims tagged extracted / `^[inferred]` / `^[ambiguous]`; one locked writer for index/log/hot files — [Sourced] P1-5.
- bborbe/obsidian-lint: CLI for dead/broken links in vaults; usable in CI and git hooks; README does not mention orphans or frontmatter; 0 stars; pushed 2026-09-25; BSD-2-Clause — [Sourced] P1-23 and P1-52.
- Obsidian CLI `orphans`/`deadends`/`unresolved` (needs the app) — [Sourced] P1-12. Community plugins (Find unlinked files, Vault Inspector, Vault Plus, Broken Links) listed in a search; "no standalone command-line linter for Obsidian vaults" reported by the search summary — [Unverified] P1-54 (plugin pages not opened). Note this conflicts with bborbe/obsidian-lint above: that repo exists, so the search summary's absence claim is wrong.
- desktop-commander KB: orphan = no inbound beyond index/_topic/self matches; plus registry-vs-disk existence checks (see earlier section) — [Sourced] P1-51:165-177.
- claude-obsidian: LLM-run, manual cadence, report file in `wiki/meta/`; no hook — [Sourced] P1-31:12, P1-35:1-50.

### Inferences
- [Inference] What all of them miss: (1) reachability from the root index (cycles and self-links pass); (2) semantic "dead notes" (stale, superseded, never consulted) except claude-obsidian's stale-claims prose check and llm-obsidian-wiki's forgetting-curve flag; (3) index entries that point at nothing, except desktop-commander KB and claude-obsidian check 8; (4) whether the agent actually reads the note (obsidian-mind's zero-call result).
- [Inference] A reachability check (breadth-first walk from the root index over resolved links, flag anything unvisited) closes gap (1) and is about a dozen lines on top of `vault_lint.py`'s link resolver. I did not build or test it.
- [Judgment] Best fit for Andre's "no orphan files" rule: obsidian-mind's write-time hook pattern (prevent at the moment of write) plus a root-reachability script run in CI/Stop hook, with the claude-obsidian LLM lint reserved for stale/contradiction checks that need judgment.

### Gaps
- Whether obsidian-mind's validation script treats mutual-link islands as orphans: not verified (script not opened). Fix: read `.claude/scripts` in that repo.
- Community plugin internals (Find unlinked files etc.): not opened.

## Catalogue: real, public, named examples (at least 8) with conventions

### Takeaway
Ten verified examples (nine knowledge-base projects plus the Karpathy spec). Closest to Andre's shape: obsidian-mind (job growth, brag doc, performance evidence, org/team, decisions, hooks), loop-and-gate-foundation (mistake log to verified rule changes), claude-obsidian (hot.md cache-first and ingest/query/lint), desktop-commander knowledge-base (stable IDs, registry vs disk checks, relative links). Only obsidian-wiki and obsidian-mind report any measurement, and those are tiny.

### Cited Findings
Columns: what it does / folders, index, log / link style / orphans / check-before-research / measured. Dates = last push; stars at 2026-10-08.

1. **Karpathy "LLM Wiki" gist** (spec; 2026-04-04 per page datetime) — raw/, wiki/, schema file; `index.md` + `log.md` with greppable prefix; link style unspecified; orphans = lint target only; query reads index first; "none" (no numbers beyond ~100 sources scale statement) — [Sourced] P1-1.
2. **claude-obsidian** (AgriciDaniel; MIT; 15.4k stars; pushed 2026-09-10; local copy v1.6.0) — `.raw/`, `wiki/{sources,entities,concepts,domains,comparisons,questions,meta}`, `index.md`, per-folder `_index.md`, `hot.md`, `log.md` (newest on top); wikilinks ("Wikilinks over paths"); orphan = no inbound wikilinks, LLM lint every 10-15 ingests, approval before fix; check: hot.md -> index -> domain `_index` -> pages, Quick/Standard/Deep modes with ~1,500/3,000/8,000 token estimates (estimates, not measurements); measured: none — [Sourced] P1-3, P1-30, P1-31, P1-32, P1-36, P1-37, P1-52.
3. **obsidian-mind** (breferrari; MIT; 4.9k stars; pushed 2026-10-06) — `work/` (active, archive/YYYY, incidents, 1-1, Index.md), `org/`, `perf/` (Brag Doc, competencies, evidence), `brain/` (North Star, Memories index, Key Decisions, Patterns, Gotchas, Skills), `reference/`, `thinking/`, `templates/`, `bases/`; indexes per area (Index.md, Memories.md, Home.md with Base views); wikilinks, "A note without links is a bug"; orphans: `/om-vault-audit` + cross-linker + PostToolUse validation + Stop-hook drift flags; check: SessionStart injects file listing and excerpts, QMD skill "search before creating notes (to check for duplicates)", optional MCP server; measured: zero-call and 4x capture:consult observations (no benchmarks) — [Sourced] P1-4, P1-52.
4. **obsidian-wiki** (Ar9av; MIT; 3.5k stars; pushed 2026-10-07) — `_meta/` (index.md, log.md, hot.md, owner profile, todo index) and `_raw/`; 39 skills; one lock-protected writer; wikilink citations; `/wiki-lint` for orphans/broken links/contradictions; titles, tags and summaries read before page bodies; manifest of ingested sources; measured: n=2 study, 81s -> 19s, 44% -> 83% — [Sourced] P1-5, P1-6, P1-52. (Whether wiki-query consults the wiki before external research is not stated on the README.)
5. **llm-obsidian-wiki** (ignromanov; MIT; 17 stars; pushed 2026-05-30) — `raw/`, `wiki/{concepts,entities,decisions,sources,synthesis}`, `CLAUDE.md`, `wiki.config.md`, `index.md` rebuilt from page TLDRs by `update-index.sh`, `log.md` with `Deferred:` and `Next:` fields, `hot.md`; wikilinks with provenance in frontmatter; scripts `find-orphans.sh`, `wiki-health.sh`, `verify-tree-topology.sh` (index at most 100 links, hubs at most 15); measured: none — [Sourced] P1-7, P1-52.
6. **loop-and-gate-foundation** (slogsdon; MIT; 0 stars; pushed 2026-09-30; local v0.5.0) — `MEMORY.md` (index, under ~40 lines), `Daily/`, `Knowledge/`, `Reflections/`, `Inbox/`, `Profiles/`; index entries as relative markdown links, `Related: [[...]]` wikilinks; no orphan check found; check-before-create via MEMORY.md Knowledge index; reflect -> propose -> repeat-in-2+ reflections -> fresh-context verify -> apply with git diff; measured: none — [Sourced] P1-41, P1-42, P1-43, P1-44, P1-45, P1-52.
7. **Claude/desktop-commander `knowledge-base` skill** (wonderwhy-er/DesktopCommanderMCP plugin) — `INDEX.md` registry + `topics/<topic>/_topic.md` + atomic kebab-case notes with `id: YYYYMMDD-slug`, `summary`, `related`, controlled tags; relative links with relation phrase; orphan = no inbound beyond self/INDEX/_topic; registry-vs-disk checks; "No note is 'in' the KB unless it's registered in the index"; measured: none stated — [Sourced] P1-51.
8. **mind-plus-plus** (felipe-venturini; MIT; 0 stars; pushed 2026-07-14) — clients/products/operational/personal/shared/inbox/archive; wikilinks; grep-scoped `knowledge-search` with "nothing found in the vault" rule; measured: none — [Sourced] P1-47, P1-48, P1-52.
9. **vault-anything** (burakolgun; MIT; 5 stars; pushed 2026-07-02) — generates a vault from code + `raw/`; `[[wikilinkMap]]`; quality score /100; commit-hash incremental update; measured: none — [Sourced] P1-49, P1-52.
10. **basic-memory** (basicmachines-co; AGPL-3.0; 4.1k stars; pushed 2026-10-07) — plain markdown notes with YAML frontmatter (title, type, permalink, tags), Observations and Relations in the form `requires [[Burr Grinder]]`; default `~/basic-memory` openable in Obsidian; local SQLite index; MCP tools `write_note`, `read_note`, `edit_note`, `search_notes`, `build_context` (follows `memory://` URLs), `recent_activity`; no orphan handling or measurements described on the README — [Sourced] P1-9b and P1-52.
11. **Cline Memory Bank** (cline docs; cline repo Apache-2.0, 70k stars, pushed 2026-10-08) — `memory-bank/` with `projectbrief.md`, `productContext.md`, `activeContext.md`, `systemPatterns.md`, `techContext.md`, `progress.md`; hierarchy with projectbrief at top; instruction "I MUST read ALL memory bank files at the start of EVERY task - this is not optional"; no link/index conventions, no measurements — [Sourced] P1-8 and P1-52. This is a no-index, read-everything design (works because it has six files).
12. **nanowiki** (ievertan00; 2 stars; pushed 2026-09-14) — CLI plus agent skills inspired by the gist; has a `wiki-lint` skill with `wiki-maintain.mjs` per a search snippet — [Unverified] details (only GitHub description [Sourced] P1-52).

Also verified as adjacent infrastructure, not knowledge bases: kepano/obsidian-skills (49.3k stars; pushed 2026-09-15; MIT; six skills: obsidian-markdown, obsidian-bases, json-canvas, obsidian-cli, defuddle, knap; wikilink-first; no orphan/lint claims) — [Sourced] P1-24, P1-52. qmd (tobi; MIT; 30.3k stars; pushed 2026-10-06) — [Sourced] P1-9, P1-52. Claudian (YishenTu; MIT; 15.6k stars; pushed 2026-10-07; embeds Claude Code in Obsidian per obsidian-notes research P1-40:15) — stars/date [Sourced] P1-52, description [Unverified] by me.

### Inferences
- [Inference] Link style splits roughly: Obsidian-first projects (claude-obsidian, obsidian-mind, obsidian-wiki, llm-obsidian-wiki, mind-plus-plus, vault-anything, basic-memory) use wikilinks; GitHub-and-agent-first (obsidian-notes, desktop-commander KB, loop-and-gate index) use relative markdown links. Andre's use case includes a React/TypeScript/.NET dashboard and agents that do not run Obsidian, so relative markdown links (resolvable by any tool) fit better; Obsidian renders both as equivalent per its docs (P1-15).
- [Inference] Folder structure copies: obsidian-mind for the job-growth, team, perf-evidence side (`perf/`, `org/`, `brain/` Gotchas/Patterns); loop-and-gate for the log-mistake-to-rule loop; claude-obsidian for hot.md + index + per-domain `_index.md`; desktop-commander KB for stable IDs and registry-vs-disk checks.
- [Judgment] Recommended combination to test first: root `INDEX.md` (one line per note: `[title](path): when to read it`, under ~200 lines, per obsidian-notes P1-38:37) + short `HOT.md` cache + append-only `LOG.md` with Karpathy's greppable prefix + a script that fails on unreachable-from-root files and on registry-vs-disk mismatch.

### Gaps
- Not opened: obsidian-wiki Architecture / Memory Surface docs (formats of index/log/hot); Claudian README; nanowiki README; vault-inspector; community plugin pages.
- Stars/dates for projects are snapshots; the GitHub `pushed_at` field can change without a content commit.

## May anyone claim "no precedent" for Andre's setup? (re-test of the earlier agent's claim)

### Takeaway
The earlier agent's actual question was not given to me, so I cannot re-test that exact query. What I can say: precedent exists, with named repos and dates, for each vault-side piece (index-first navigation, cache-first hot file, orphan lint, mistake-to-rule loop, job-growth and team notes). I found no single public project combining all of them with team code and training code under code rules and a React/TypeScript/.NET dashboard around Claude; that conjunction is "not found" (searches below), not "does not exist".

### Cited Findings
- Index-first with no vector DB: Karpathy gist (P1-1), claude-obsidian (P1-30), desktop-commander KB (P1-51), Claude Code's own `MEMORY.md` index (P1-16).
- Cache-first: claude-obsidian `hot.md` read before the index (P1-36:40-46; hooks P1-35), llm-obsidian-wiki `hot.md` (P1-7), obsidian-wiki `hot.md` (P1-5).
- No orphans: scripts `vault_lint.py` (P1-39), `find-orphans.sh` (P1-7); write-time hook (P1-4).
- Self-improving from logged mistakes: loop-and-gate reflect/improve/verify (P1-43, P1-44, P1-45); obsidian-mind `brain/Gotchas.md` and `Patterns.md` and hooks (P1-4).
- Job growth, team, company: obsidian-mind (`perf/` Brag Doc, competencies, evidence; `org/` people and teams; `work/` incidents and 1-1) (P1-4); mind-plus-plus (clients, decisions, meetings, personal learning/goals) (P1-47).
- Code-derived vault with incremental refresh: vault-anything (P1-49).
- Claude embedded in Obsidian UI (adjacent to "dashboard wrapping Claude"): Claudian repo exists with 15.6k stars (P1-52); the obsidian-notes research file also names Blackglass (P1-40:65) — descriptions [Unverified] by me.
- Searches that found no single combined example: "karpathy LLM wiki obsidian claude code implementation github", "Obsidian vault orphan notes lint tool CLI broken links frontmatter github 2026", "LLM wiki index.md vs RAG small scale benchmark..." (WebSearch, snippets P1-54, P1-55, P1-53). I did not search for a React/TypeScript/.NET dashboard over a vault or for "team code under code rules" specifically.

### Inferences
- [Inference] Any "no precedent" claim must be scoped to a stated conjunction and list the searches tried; as a claim about the individual mechanisms it is false on the evidence above.
- [Inference] The unproven corner is measurement: no public benchmark compares index navigation against grep for a small personal vault (see benchmarks section), so "proven structure" means "widely adopted and vendor-aligned", not "benchmarked".

### Gaps
- Dashboard side (React/TypeScript/.NET wrapping Claude): not researched; belongs to another researcher's scope. Fix: search GitHub for Claude Code web UIs / Agent SDK dashboards and for vault-viewer apps.
- The earlier agent's exact narrow question and its search list: not available to me. Fix: ask the orchestrator for the question and re-run those exact queries.

## Corrections to the brief, and the Source register

### Takeaway
Brief leads that were wrong or stale: Obsidian docs domain (`help.obsidian.md` now redirects to `obsidian.md/help`); claude-obsidian local version (1.6.0) is behind GitHub (badge v2.2.0) and star counts differ across pages (15.4k on GitHub vs ~10.4k on a third-party listing seen in a search); the search summary's claim that no CLI vault linter exists is contradicted by bborbe/obsidian-lint. All other leads (gist URL, plugin path, SKILL.md paths, `vault_lint.py`, qmd) verified.

### Cited Findings
Verified leads: Karpathy gist URL opens and matches the brief's description — P1-1. claude-obsidian cache path exists with 11 SKILL.md files — P1-30..P1-32 (listing, `find` this session). `obsidian-notes/scripts/vault_lint.py` exists (618 lines) — P1-39. loop-and-gate-foundation, mind-plus-plus, vault-anything, desktop-commander obsidian-vault and knowledge-base all found (paths below). Two copies of `vault_lint.py` exist locally (plugin_013oEGaR2ckRuNhJtiNGkS7n/scripts/ and plugin_015ih.../skills/obsidian-notes/scripts/); I read only the second — [Sourced] find output this session. A claude-obsidian copy also exists at `/Users/andre.richardson/.claude/plugins/marketplaces/claude-obsidian-marketplace/` (same skill names) — [Sourced] find output; I read only the cache copy.

Source register (kind: skill = local SKILL.md, codebase = other local file, external = URL). RPM = `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm`. CO = `/Users/andre.richardson/.claude/plugins/cache/claude-obsidian-marketplace/claude-obsidian/1.6.0`.

External:
- P1-1 external https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f (raw at https://gist.githubusercontent.com/karpathy/442a6bf555914893e9891c11519de94f/raw)
- P1-2 codebase (saved copy of P1-1 raw) /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/scratchpad/karpathy_gist.md
- P1-3 external https://github.com/AgriciDaniel/claude-obsidian
- P1-4 external https://github.com/breferrari/obsidian-mind (README raw: https://raw.githubusercontent.com/breferrari/obsidian-mind/main/README.md)
- P1-5 external https://github.com/Ar9av/obsidian-wiki (README raw: https://raw.githubusercontent.com/Ar9av/obsidian-wiki/main/README.md)
- P1-6 external https://github.com/Ar9av/obsidian-wiki/pull/175
- P1-7 external https://github.com/ignromanov/llm-obsidian-wiki (README raw: https://raw.githubusercontent.com/ignromanov/llm-obsidian-wiki/main/README.md)
- P1-8 external https://docs.cline.bot/features/memory-bank
- P1-9 external https://raw.githubusercontent.com/tobi/qmd/main/README.md (repo https://github.com/tobi/qmd)
- P1-9b external https://github.com/basicmachines-co/basic-memory
- P1-10 external https://obsidian.md/help/plugins/graph (redirected from help.obsidian.md/plugins/graph)
- P1-11 external https://obsidian.md/help/plugins/backlinks
- P1-12 external https://obsidian.md/help/cli
- P1-12b (Cline repo) external https://github.com/cline/cline
- P1-13 external https://obsidian.md/help/properties
- P1-14 external https://obsidian.md/help/bases
- P1-15 external https://obsidian.md/help/links
- P1-16 external https://code.claude.com/docs/en/memory (saved page: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/tool-results/toolu_013td1kHNMHVKUhMbBoovibg.txt)
- P1-17 external https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- P1-18 external https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- P1-20 external https://arxiv.org/abs/2605.15184
- P1-21 external https://arxiv.org/abs/2604.11243
- P1-23 external https://github.com/bborbe/obsidian-lint
- P1-24 external https://github.com/kepano/obsidian-skills
- P1-52 external GitHub REST API repo metadata, e.g. https://api.github.com/repos/AgriciDaniel/claude-obsidian (also repos breferrari/obsidian-mind, Ar9av/obsidian-wiki, ignromanov/llm-obsidian-wiki, kepano/obsidian-skills, bborbe/obsidian-lint, tobi/qmd, slogsdon/loop-and-gate-foundation, burakolgun/vault-anything, felipe-venturini/mind-plus-plus, YishenTu/claudian, basicmachines-co/basic-memory, cline/cline, ievertan00/nanowiki, mattpocock/skills)
- P1-53 external (search, snippets only) WebSearch "benchmark grep agentic search vs vector RAG coding agents retrieval comparison"
- P1-54 external (search, snippets only) WebSearch "Obsidian vault orphan notes lint tool CLI broken links frontmatter github 2026"
- P1-55 external (search, snippets only) WebSearch "karpathy LLM wiki obsidian claude code implementation github" and "LLM wiki index.md vs RAG small scale benchmark tokens Karpathy wiki experiment results"

Skill (local SKILL.md):
- P1-30 skill CO/skills/wiki-query/SKILL.md (cited :17-21, 42, 44, 161-164 etc.)
- P1-31 skill CO/skills/wiki-lint/SKILL.md
- P1-32 skill CO/skills/wiki-ingest/SKILL.md
- P1-38 skill RPM/plugin_015ihPdgSXvtF5A9hozAxr19/skills/obsidian-notes/SKILL.md
- P1-42 skill RPM/plugin_01M4rkrY6qj9T2XAwJGoEjKr/skills/capture/SKILL.md
- P1-43 skill RPM/plugin_01M4rkrY6qj9T2XAwJGoEjKr/skills/reflect/SKILL.md
- P1-44 skill RPM/plugin_01M4rkrY6qj9T2XAwJGoEjKr/skills/improve/SKILL.md
- P1-45 skill RPM/plugin_01M4rkrY6qj9T2XAwJGoEjKr/skills/verify/SKILL.md
- P1-47 skill RPM/plugin_015Ecz4Hu8CtXC9qxRi9Yv36/skills/setup-mind-plus-plus/SKILL.md
- P1-48 skill RPM/plugin_015Ecz4Hu8CtXC9qxRi9Yv36/skills/knowledge-search/SKILL.md
- P1-49 skill RPM/plugin_01LHuTjQav22gna6ZsbeeiDL/skills/vault/SKILL.md
- P1-50 skill RPM/plugin_01Y2NkU2XtxLmeitTyCQSgMB/skills/obsidian-vault/SKILL.md
- P1-51 skill RPM/plugin_01Y2NkU2XtxLmeitTyCQSgMB/skills/knowledge-base/SKILL.md

Codebase (local non-SKILL files):
- P1-33 CO/.claude-plugin/plugin.json
- P1-34 CO git metadata (`git log -1`, `git remote -v`, run in CO)
- P1-35 CO/hooks/hooks.json
- P1-36 CO/CLAUDE.md
- P1-37 CO/WIKI.md
- P1-39 RPM/plugin_015ihPdgSXvtF5A9hozAxr19/skills/obsidian-notes/scripts/vault_lint.py
- P1-40 RPM/plugin_015ihPdgSXvtF5A9hozAxr19/skills/obsidian-notes/RESEARCH.md
- P1-41 RPM/plugin_01M4rkrY6qj9T2XAwJGoEjKr/CLAUDE.md (and vault.example/MEMORY.md)
- P1-56 codebase (scratch demo, my test) /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/scratchpad/lintdemo/

Counts: skill 13, codebase 10 (P1-2, P1-33, P1-34, P1-35, P1-36, P1-37, P1-39, P1-40, P1-41, P1-56), external 27 IDs (of which P1-53, P1-54, P1-55 are search snippets only and unopened).

### Inferences
- [Inference] The loop-and-gate paths (`plugin_01M4rkrY...`) differ from the `plugin_015ih...` paths of obsidian-notes: they are separate plugin installs under the same RPM folder.

### Gaps
- Items "not found": a public benchmark comparing index-file navigation vs grep vs vector RAG for coding agents on a small markdown vault; any measured result for claude-obsidian, llm-obsidian-wiki, loop-and-gate, vault-anything, mind-plus-plus, basic-memory or Cline Memory Bank; any script that checks reachability from a root index (searches: the three WebSearch queries listed above plus reading each project's README/skills); an Anthropic primary source for "Claude Code removed vector search".
