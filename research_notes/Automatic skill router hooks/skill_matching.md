# Skill discovery and matching in Claude Code, for an automatic skill router (skill map first, then skill descriptions)

Scope: read-only research from saved local files; no web. Every fact is cited file:line. A fact that is not in the saved docs is under "Gaps" or marked LOCAL OBSERVATION (looked at on this Mac, not from a doc).

Path shorthand used in every citation:
- R = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research
- S = R/sources (saved Anthropic pages). Files used: S/skills.md (Claude Code skills page), S/authoring.md (Platform "Skill authoring best practices", saved with its url in its header, authoring.md:3), S/best-practices.md (Claude Code best practices), S/plugins.md (plugins overview), S/hooks.md (hooks reference), S/eng-blog.txt (Anthropic engineering post "Equipping agents with Agent Skills", eng-blog.txt:1)
- P = R/prep (earlier work files)
- Anthropic's own words are quoted exactly. Where a file is a note-taker's or Claude's own summary (not Anthropic), it is labeled "(earlier notes)".

---

## 1. How Claude decides to use a skill (description, when_to_use, caps, the listing budget, what is always in context vs loaded on call)

### Takeaway
Claude does not run a lookup. A listing of skill names plus descriptions sits in context every turn, and the model matches the request to a description. The full SKILL.md loads only when the skill is invoked. The listing has two size limits (a 1,536-character cap per entry, and a total budget of 1% of the context window); when the total overflows, descriptions are dropped (least-used first) but names are kept.

### Cited Findings

What is always in context vs loaded on call
- "Claude uses skills when relevant, or you can invoke one directly with `/skill-name`." — S/skills.md:9
- "Unlike CLAUDE.md content, a skill's body loads only when it's used, so long reference material costs almost nothing until you need it." — S/skills.md:11
- Table, default row: "Description always in context, full skill loads when invoked". `disable-model-invocation: true` row: "Description not in context, full skill loads when invoked". `user-invocable: false` row: "Description always in context, full skill loads when invoked". — S/skills.md:584-588
- "In a regular session, skill descriptions are loaded into context so Claude knows what's available, but full skill content only loads when invoked. Subagents with preloaded skills work differently: the full skill content is injected at startup." — S/skills.md:592
- Platform doc, same design: "At startup, only the metadata (name and description) from all Skills is pre-loaded. Claude reads `SKILL.md` only when the Skill becomes relevant, and reads additional files only as needed." — S/authoring.md:22
- Engineering post (fragment at eng-blog.txt:66 reads "of every installed skill into its system prompt."; the full sentence is split across lines, so only the fragment is quoted); and eng-blog.txt:76: "A SKILL.md file must begin with YAML Frontmatter that contains a file name and description, which is loaded into its system prompt at startup."). Trigger picture: "the context window has the core system prompt and the metadata for each of the installed skills, along with the user's initial message" — S/eng-blog.txt:104.
- For plugins: "for each skill, agent, and command that Claude can invoke on its own, the name and description are in Claude's context on every turn so that Claude knows it exists. Those tokens count toward your usage and leave less room in the context window even in sessions where nothing from the plugin runs. The full text of a skill or agent loads only when it's used." — S/plugins.md:51
- /skill-doctor's own report text on what the listing is: "context = this skill's one-line listing in the system prompt, included every turn (dash = not in the current listing, costs nothing; full SKILL.md loads only when it runs)" — P/skill-doctor.txt:20-21 (output Jackson pasted; this is the Claude Code command's output, not a doc page)
- Once invoked, the skill text stays: "the rendered `SKILL.md` content enters the conversation as a single message and stays there across later turns." — S/skills.md:607. Claude Code "does not re-read the skill file on later turns" — S/skills.md:607 and :1219.

Description and when_to_use fields
- `description`: "What the skill does and when to use it. Claude uses this to decide when to apply the skill. If omitted, uses the first non-empty line of the markdown content. Put the key use case first: the combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing to reduce context usage." — S/skills.md:398
- `when_to_use`: "Additional context for when Claude should invoke the skill, such as trigger phrases or example requests. Appended to `description` in the skill listing and counts toward the 1,536-character cap." — S/skills.md:399
- "All fields are optional. Only `description` is recommended so Claude knows when to use the skill." — S/skills.md:391
- `<` and `>` in `description`/`when_to_use` display as `&lt;`/`&gt;`; use square brackets instead. — S/skills.md:1232-1237
- `paths`: "Glob patterns that limit when this skill is activated... Claude loads the skill automatically only when working with files matching the patterns." — S/skills.md:412
- Platform doc limits (Platform/API surface): `name` max 64 characters, lowercase letters, numbers, hyphens, no XML tags, no reserved words `anthropic`/`claude`; `description` must be non-empty, max 1,024 characters, no XML tags, "Should describe what the Skill does and when to use it" — S/authoring.md:149-163
- Writing rules from Anthropic: third person ("The description is injected into the system prompt, and inconsistent point-of-view can cause discovery problems") — S/authoring.md:205-211; "Be specific and include key terms. Include both what the Skill does and specific triggers/contexts for when to use it." — S/authoring.md:213; "The description is critical for skill selection: Claude uses it to choose the right Skill from potentially 100+ available Skills." — S/authoring.md:215; vague examples to avoid ("Helps with documents", "Processes data") — S/authoring.md:237-249
- "The `name` and `description` in your Skill's metadata are particularly critical. Claude uses these when determining whether to trigger the Skill in response to the current task." — S/authoring.md:846

The listing budget
- "Claude Code loads a listing of skill names and descriptions into context so Claude knows what's available. The listing always contains every skill name, but if you have many skills, Claude Code drops some descriptions to fit the listing's character budget, which removes the keywords Claude needs to match your request. The budget scales at 1% of the model's context window. When the listing overflows, Claude Code drops descriptions starting with the skills you invoke least, so the skills you use most keep their full text." — S/skills.md:1224
- Tools to see it: `/doctor` estimates the listing's cost; `/skill-doctor` shows cost and use per skill; overflow writes a warning to the debug log (`--debug`) — S/skills.md:1226. The `/context` Skills row "reports the size of the listing after the budget is applied" — S/skills.md:1228.
- Knobs: "set the `skillListingBudgetFraction` setting (for example, `0.02` = 2%) or the `SLASH_COMMAND_TOOL_CHAR_BUDGET` environment variable to a fixed character count. To free budget for other skills, set low-priority entries to `"name-only"` in `skillOverrides`... each entry's combined text is capped at 1,536 characters regardless of budget. The cap is configurable with `skillListingMaxDescChars`." — S/skills.md:1230
- `/skill-doctor`: "Every skill in the skill listing adds to your context on every turn, whether or not Claude ever uses it." Needs v2.1.252 or later. Covers skills other than bundled and enterprise ones. — S/skills.md:945-949
- Measured on this machine (Jackson ran /skill-doctor, 2026-11-04): 578 listed rows, 442 never used, 136 used at least once (earlier notes) — P/facts-after-round-2.md:3; report footer: "8 skills loaded but never invoked. Each one adds to the system prompt every turn." and "115 plugin skills loaded but never invoked... Plugin skills can't be turned off individually — disable those plugins in /plugin." — P/skill-doctor.txt:24-25. Earlier notes also record "This session's own skill list shows many skills with no description." — P/facts-after-round-2.md:8 (matches the budget drop above).

How a skill is matched to a request (what Anthropic says)
- Troubleshooting steps when a skill does not trigger: "Check the description includes keywords users would naturally say... Verify the skill appears in `What skills are available?`... Try rephrasing your request to match the description more closely... Invoke it directly with `/skill-name`" — S/skills.md:1192-1197
- Malformed frontmatter: "If the frontmatter YAML is malformed, Claude Code loads the skill body with empty metadata, so `/skill-name` still works but Claude can't match against your `description`." — S/skills.md:1201. Also the frontmatter is read "only when the opening `---` is the file's first line. Otherwise it treats the whole file, `---` markers included, as skill content." — S/skills.md:393. A field it does not recognize is ignored with no error — S/skills.md:391.
- Trigger rate can be measured: "write an eval case with a `tool_used: Skill` grader and run it with `claude plugin eval`" (plugin skills) — S/skills.md:1203; skill-creator "Description tuning: generates should-trigger and should-not-trigger prompts, measures the hit rate, and proposes description edits" — S/skills.md:984
- Earlier notes (Claude's summary of Anthropic pages): skill triggering is the model matching the request to a description — P/research-records/2026-11-04-according-to-anthropic-s-official-docs-w/record.md:117 (claim C5)

Nested skills load late
- Project skills load from the start directory and every parent up to the repo root; "Skills in a `.claude/skills/` directory below where you started don't load at startup. They load the first time Claude reads or edits a file in that subdirectory... Until then they don't appear in the `/` menu and you can't invoke them by name." — S/skills.md:177-181

Skill content after compaction (affects a router that relies on a skill staying loaded)
- "Claude Code re-attaches the most recent invocation of each skill after the summary, keeping the first 5,000 tokens of each. Re-attached skills share a combined budget of 25,000 tokens... older skills can be dropped entirely after compaction." — S/skills.md:611. Fix text: "invoke the skill again... put the most important instructions near the top of `SKILL.md`." — S/skills.md:1220

### Inferences
- A router that depends on descriptions is exposed to two failures the docs describe: the description was dropped from the listing (budget overflow, least-used first, S/skills.md:1224) and the text was cut at 1,536 characters (S/skills.md:398). A skill map that names a skill by name does not depend on its description, because "The listing always contains every skill name" (S/skills.md:1224) and the Skill tool can invoke by name. (inference; Anthropic does not say "use a map".)
- The same machine has 578 listed skill rows (P/skill-doctor.txt via P/facts-after-round-2.md:3), so overflow of the 1% budget is likely here. Fix: check `/context` Skills row or `claude --debug` for the overflow warning (S/skills.md:1226-1228) before trusting description matching.

### Gaps
- How Claude Code's model actually matches a request to a description is not documented beyond "Claude uses this to decide" (S/skills.md:398). No algorithm, score or threshold appears in the saved docs. Fix: treat matching as model judgement; measure with `claude plugin eval` (S/skills.md:1203) or the skill-creator hit-rate tool (S/skills.md:984).
- Whether Claude Code enforces the Platform doc's 1,024-character description limit (S/authoring.md:161) or only the 1,536 combined listing cap (S/skills.md:398) is not stated. The two pages are different Anthropic surfaces (Platform API doc vs Claude Code doc); both are Anthropic, no tie-break needed, but the saved files do not reconcile them. Fix: stay under 1,024 for descriptions to satisfy both.
- Exact size of the 1% budget in characters on this machine, and which descriptions were dropped, are not in the saved docs. Fix: run `/context` and `/doctor` (S/skills.md:1226-1228) in a live session.
- Whether a plugin skill's description is subject to the same drop rule is not stated separately; S/skills.md:1224 speaks of "skills" in general and S/plugins.md:51 says plugin skill descriptions are in context every turn. Fix: read the Skills row of `/context` in a session with plugins enabled.

---

## 2. Skill names as invoked (personal, project, plugin, "plugin:skill"); disable-model-invocation, user-invocable; skillOverrides and what it can't do for plugin skills

### Takeaway
Personal and project skills are invoked as `/name` (frontmatter `name` or the folder name). Plugin skills are `/plugin-name:skill-name`. `disable-model-invocation: true` hides the skill from Claude entirely; `user-invocable: false` hides it from the user only. `skillOverrides` has four states but "Plugin skills are not affected by `skillOverrides`"; a plugin skill can only be removed by disabling its whole plugin.

### Cited Findings

Where skills live and how names form
- Locations table: Enterprise (managed settings directory `.claude/skills/<skill-name>/SKILL.md`); Personal `~/.claude/skills/<skill-name>/SKILL.md`; Project `.claude/skills/<skill-name>/SKILL.md`; Nested `<subdir>/.claude/skills/...`; Additional directory (`--add-dir`); Plugin `<plugin>/skills/<skill-name>/SKILL.md` "as `/plugin-name:skill-name`"; claude.ai account skills. — S/skills.md:156-164
- Command-name table: personal/project: "Frontmatter `name` or the directory name" (`.claude/skills/deploy-staging/SKILL.md` becomes `/deploy-staging`, or `/deploy` with `name: deploy`); plugin: "Frontmatter `name` or the directory name, namespaced by plugin" (`my-plugin/skills/review/SKILL.md` becomes `/my-plugin:review`, or `/my-plugin:fancy` with `name: fancy`); nested clash: `/apps/web:deploy`; added directory clash: `/cli:verify`; `.claude/commands/frontend/component.md` becomes `/frontend:component`; synced claude.ai skill: `/anthropic-skills:deploy`. — S/skills.md:443-452
- Plugin `name` quirks: "The bare `/fancy` also invokes the skill unless another command already uses that name. If the `name` you write already starts with the plugin's own prefix, Claude Code doesn't add the prefix again on v2.1.246 or later... From v2.1.216 through v2.1.245, Claude Code doubled the prefix" — S/skills.md:454. Plugin-root SKILL.md: `name` supplies the final segment — S/skills.md:451, 458.
- Same name in several places: enterprise over personal over project; "A plugin skill and a skill at any of the locations above: Both load, because plugin skills are namespaced"; skill replaces a bundled command; skill beats a `.claude/commands/` file — S/skills.md:209-219
- Skill folders can be symlinks; loaded once even if several locations point at the same target; plugin skills "handle symlinks differently" — S/skills.md:168
- Reserved: folder `synced` is skipped; `anthropic-skills` and `anthropic-skills:` names do not load outside a plugin — S/skills.md:169-170, 295-299
- Names with a zero-width space, control char, `<` or `>`, odd blanks are refused; in plugin skill folders these become hyphens in the command name — S/skills.md:462-475
- Slash form must be at the start of a message to run directly: "At the start of your message... `/deploy staging`: Claude Code runs the skill directly". After plain text the name "counts as your permission for that message" but does not run directly — S/skills.md:596-603
- Permission rules: `Skill(name)` exact, `Skill(name *)` prefix; deny of an unqualified name also blocks a nested `apps/web:deploy`; synced skills are approved as `Skill(anthropic-skills:pdf)` — S/skills.md:872-901. The table shows no explicit example for a normal plugin skill's `plugin:skill` form in a rule; only the synced forms `Skill(anthropic-skills:deploy)` and `Skill(deploy:deploy)` — S/skills.md:891-892.
- Not every built-in is invokable by Claude: "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`. Other built-in commands such as `/compact` are not." — S/skills.md:861

disable-model-invocation and user-invocable
- `disable-model-invocation: true`: "Set to `true` to prevent Claude from automatically loading this skill... Also prevents the skill from being preloaded into subagents and from running when a session-scoped scheduled task fires with the skill as its prompt. Default: `false`." — S/skills.md:402
- `user-invocable: false`: "Claude Code hides it from the `/` menu and doesn't run it when you type `/name`." — S/skills.md:403
- Plain-words rules: "`disable-model-invocation: true`: Claude can't invoke the skill on its own"; "`user-invocable: false`: Only Claude can invoke the skill." — S/skills.md:559-561
- "If Claude tries anyway, Claude Code blocks the call and instructs it not to reproduce the deploy steps another way, so expect Claude to suggest running `/deploy` yourself." — S/skills.md:580
- "Hide individual skills by adding `disable-model-invocation: true` to their frontmatter. This removes the skill from Claude's context entirely." and "With `user-invocable: false`, you can't invoke the skill, but Claude still can. To keep Claude from invoking it through the Skill tool, set `disable-model-invocation: true`." — S/skills.md:903-907
- Battery's own handoff skills use this: they "set `disable-model-invocation: true`, which hides them from the agent's skill list" so a script must open their files directly — /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md (the "Ready to hand off or compact" rule; and the "Fail closed" rule: "A skill hidden from the skill list is still a skill: open its file and follow it"). (Battery project rule, not Anthropic.)
- Best-practices page: for workflows with side effects add `disable-model-invocation: true`; "Claude then can't start the skill on its own, and it only runs when you type `/release` yourself." — S/best-practices.md:197

skillOverrides
- "The `skillOverrides` setting controls skill visibility from your settings instead of the skill's own frontmatter. Use it for skills whose SKILL.md you don't want to edit... The `/skills` menu writes it for you: highlight a skill and press `Space` to cycle states, then `Esc` to save to `.claude/settings.local.json`." — S/skills.md:911
- Four states: `"on"` (listed to Claude: name and description; in `/` menu: yes); `"name-only"` (name only; yes); `"user-invocable-only"` (hidden from Claude; yes in menu); `"off"` (hidden; hidden in menu). — S/skills.md:913-920
- `"off"` also hides from Remote Control and Agent SDK command lists; "Invoking a hidden skill by its full name returns the `skillOverrides` error instead of running it." — S/skills.md:924. A skill absent from the map is `"on"` — S/skills.md:926.
- Aliases: managed/`--settings` entries under an alias apply to the skill behind it (restrict only); user/project/local settings match skill names only — S/skills.md:937-939
- "Plugin skills are not affected by `skillOverrides`. Manage those through `/plugin` instead." — S/skills.md:941
- Same limit stated twice more: for a baseline run "Skill that a plugin provides: `skillOverrides` doesn't apply to plugin skills. Use `claude plugin eval` instead" — S/skills.md:960; "Plugin skill: disable or uninstall the plugin that provides it, from the `/plugin` menu or with `/plugin uninstall <plugin-name>@<marketplace-name>`" — S/skills.md:330; and /skill-doctor: "Plugin skills can't be turned off individually — disable those plugins in /plugin." — P/skill-doctor.txt:25
- Disable without uninstalling: `/plugin` or `claude plugin disable` — S/plugins.md:59
- Earlier-notes consequence for Battery: "An add-on's skills can only go by turning off the whole add-on; hiding one skill does not work for add-ons ('Plugin skills are not affected by `skillOverrides`', S/skills.md:941)" — R/train-mvp-spec.md:64

### Inferences
- A router cannot use `skillOverrides` to hide or shrink individual plugin skills (e.g. `agentic-council:*`, `agent-protocols:*`). It can only (a) leave them listed, (b) turn the whole plugin off, or (c) not route to them. (follows from S/skills.md:941)
- A router that wants a skill Claude cannot auto-pick but a human or script can run must use `disable-model-invocation: true`; the script then must read the SKILL.md itself (the model cannot call it via the Skill tool, S/skills.md:580, 903).

### Gaps
- The exact form a Skill-tool call or a permission rule takes for a plugin skill (`plugin:skill`) is shown only by the plugin command table (S/skills.md:450) and not in the permission-rule examples (S/skills.md:872-893). Fix: test `Skill(plugin-name:skill-name)` in a live session before relying on it.
- The saved docs do not say whether a `name` field with a colon in a personal/project skill is accepted (only a plugin `name` starting with the plugin prefix is covered, S/skills.md:454). Fix: avoid colons in personal/project names.

---

## 3. How a hook or script could read every installed skill's name and description from disk

### Takeaway
Every skill is a folder with a `SKILL.md` whose YAML frontmatter holds `name` and `description` (and `when_to_use`). Personal and project skills sit in known folders; plugin skills sit under `~/.claude/plugins/`, with the exact subfolders not described in the saved docs. A `UserPromptSubmit` hook receives the prompt text and can inject text (up to 10,000 characters) as context, but must finish in 30 seconds by default.

### Cited Findings

Where the files are (from the docs)
- Personal: `~/.claude/skills/<skill-name>/SKILL.md`; project: `.claude/skills/<skill-name>/SKILL.md` (start directory and every parent up to the repo root); nested: `<subdir>/.claude/skills/...`; `--add-dir` directories' `.claude/skills/`; enterprise: `.claude/skills/` inside the managed settings directory; plugin: `<plugin>/skills/<skill-name>/SKILL.md`. — S/skills.md:156-164, 177
- Older format still works: `.claude/commands/<name>.md` (same frontmatter except `name` and `paths`; name is the file name without extension; subfolders join with `:`). — S/skills.md:172, 448-449
- Synced claude.ai skills download into `~/.claude/skills/synced/`; skills Claude Code removes go to `~/.claude/skills/.trash/` (skip it); a skill folder can be a symlink — S/skills.md:168, 242, 270, 1241
- Plugin files: "**Disk**: `~/.claude/plugins/` holds what Claude Code has fetched and installed." — S/plugins.md:82. A plugin directory holds `skills/review/SKILL.md`, `.claude-plugin/plugin.json`, etc. — S/plugins.md:27, 37 (diagram description). A skill folder can also carry its own `.claude-plugin/plugin.json` — S/skills.md:173.
- Skills in `~/.claude/skills/` are not read by Cowork or cloud sessions — S/skills.md:223-225
- Frontmatter rules a parser must copy: `---` must be line 1; if YAML fails the skill still loads with no fields; unrecognised fields are ignored; `description` falls back to "the first non-empty line of the markdown content"; field names are lowercase-hyphen "except `when_to_use`"; booleans accept yes/no/on/off/1/0 in any case. — S/skills.md:378, 391, 393, 398
- Disk checks Anthropic provides: `claude plugin validate .claude/skills` or `claude plugin validate ~/.claude/skills` finds SKILL.md files whose frontmatter does not parse (v2.1.233 or later) — S/skills.md:1205. `claude --debug` shows the parse error and the `[names]` refusals — S/skills.md:462-475, 1201.
- Live changes: Claude Code watches skill directories and picks up add/edit/remove within the session; a skills folder that did not exist at session start needs `/reload-skills` — S/skills.md:318-320. So a router's own cache of the disk scan can go stale. (Anthropic describes Claude's own reload; a router's cache is the router's problem.)
- Earlier notes built exactly such a list: "installed skills on disk, 2026-11-04 (trash skipped; cached add-on copies included)", name | one-line description per row, 928 lines (927 skill rows) — P/installed-skills-2026-11-04.txt:1-2, 928; spike-charter says "927 skill rows" — R/spike-charter.md:13. Its rows mix display names ("API Design", "Agent Development") with slugs ("10x-team") — R/walkthrough.md:31 (earlier notes; the file lines are P/installed-skills-2026-11-04.txt:3-4). The five folders it was built from: `~/.claude/skills`, `~/.claude/plugins`, `~/Library/Application Support/Claude/local-agent-mode-sessions`, `battery-harness/.claude/skills`, `~/.agents/skills` — P/facts-after-round-1.md:5. The find command: `find ... -path "*/.trash/*" -prune -o -name SKILL.md -print | sort` gave 3409 SKILL.md paths, because of cached copies — P/commands-run.txt:9-12.
- LOCAL OBSERVATION (this Mac, 2026-11-05, not from a doc): `~/.claude/plugins/` holds `cache/`, `installed_plugins.json` (version 2; each plugin has `installPath`, `scope`, `version`), `marketplaces/`, `synced/` and `store/`; there are several copies of the same plugin skills under `cache/` and `synced/`; `~/.claude/skills/` has 72 entries plus a `.trash/`. The SKILL.md of `jx-research` begins with `---` then `name:` and a quoted `description:` string. A scanner that reads the whole disk finds duplicates and stale copies; reading `installed_plugins.json` `installPath` values would find the live ones. The saved docs do not describe `installed_plugins.json`.

How a hook gets the prompt and injects context (hooks.md)
- `UserPromptSubmit` "Runs when a prompt is submitted, before Claude processes it. This allows you to add additional context based on the prompt/conversation, validate prompts, or block certain types of prompts." — S/hooks.md:1470-1472 (section starts 1468)
- It also fires on scheduled-task firing, a background subagent reporting back, and a message from another session — S/hooks.md:1474-1478
- Input: JSON with `session_id`, `transcript_path`, `cwd`, `permission_mode`, `hook_event_name`, and `prompt`; "Pasted content... arrives expanded in place" — S/hooks.md:1494-1509
- A typed `/skill` arrives as typed: "the hook receives that line as you typed it rather than the expanded skill content." — S/hooks.md:1509. `UserPromptExpansion` fires when a typed command expands and "matches on `command_name`" — S/hooks.md:1553-1559. "a `PreToolUse` hook matching the `Skill` tool fires only when Claude calls the tool, but typing `/skillname` directly bypasses `PreToolUse`." — S/hooks.md:1557
- Context injection on exit 0: "Plain text stdout" or JSON `additionalContext`; "Neither channel produces a visible transcript entry. Plain stdout and the `additionalContext` value are each injected as a system reminder that starts with the hook's name; Claude reads both." — S/hooks.md:1515-1520; field table — S/hooks.md:1528; for several hooks "Claude receives all of the values" — S/hooks.md:1134
- Plain-text stdout becomes context only on `UserPromptSubmit`, `UserPromptExpansion`, `SessionStart`, `PostModelSwitch`; "Claude never sees stderr from a hook that exits 0." — S/hooks.md:814-816
- Cap: strings and plain stdout "are capped at 10,000 characters"; above that the text goes to a file with a preview of up to 2,000 characters, "Claude can read the file, but Claude Code doesn't ask it to." — S/hooks.md:1050, 1138
- Limits: "`UserPromptSubmit`: can't replace the prompt; it only injects `additionalContext` alongside it" — S/hooks.md:1177. Default timeout 30 seconds for command hooks on this event; "a stuck hook stalls the session" — S/hooks.md:414, 1480. On timeout "its output, including any `additionalContext`, is discarded. The prompt still reaches Claude without that context." Unless `onFailure: "block"` — S/hooks.md:1482, 949.
- Blocking: `decision: "block"` stops the prompt; "A blocked prompt never reaches Claude, but its text isn't removed everywhere" — S/hooks.md:1522-1530 (field table; the section "What a blocked prompt leaves behind" follows it).
- Matchers: `UserPromptSubmit` has "no matcher support... always fires on every occurrence" — S/hooks.md:311.
- Hooks do not run, and Claude does not get the skill list, in `--bare` mode (earlier notes quoting S6/S7 pages): "in bare mode Claude does not get the list of available skills" — P/research-records/2026-11-04-according-to-anthropic-s-official-docs-w/record.md:139 (C27), quote Q86 at record.md:110.
- Hook-time latency: each `UserPromptSubmit` command hook leaves a debug-log line with duration (v2.1.296 or later) — S/hooks.md:4240.

### Inferences
- A router hook has a 30-second budget per prompt (S/hooks.md:1480). A scan of 3,409 SKILL.md files (P/commands-run.txt:12) on every prompt is wasteful; build the name/description index ahead of time (on SessionStart or by a build step) and have the prompt hook only read the index. (inference; fits S/hooks.md:1480 and "Rethink anything wasteful" in AGENTS.md)
- The injected text should stay far below 10,000 characters (S/hooks.md:1050) and, if it exceeds the cap, Claude may not read it (S/hooks.md:1138).
- If the hook must match typed `/name` commands, it receives them raw (S/hooks.md:1509); to act on the expanded skill use `UserPromptExpansion` (S/hooks.md:1553).
- Fail-open: a hook that times out passes the prompt through without the context (S/hooks.md:1482), so a router hook that "must" route needs `onFailure: "block"` or a second check (S/hooks.md:949) — Battery's own ruling is to flag, not block (R/prep/rulings.md:193-198, 204-206).

### Gaps
- The saved docs do not document the on-disk layout under `~/.claude/plugins/` (cache, synced, installed_plugins.json). S/plugins.md:82 only says the folder "holds what Claude Code has fetched and installed" and points to the "Plugin loading reference" page (https://code.claude.com/docs/en/plugins/loading.md), which is not saved locally. Fix: save that page and read its "where the files are on disk" section before the scanner relies on `installed_plugins.json`.
- Whether the SKILL.md frontmatter can use multi-line YAML for `description` (block scalars) and how Claude Code truncates it is not stated; only the 1,536 cap is. Fix: parse with a real YAML parser and test with the `claude plugin validate` command (S/skills.md:1205).
- Whether `UserPromptSubmit` hook input includes the list of skills in the current listing is not stated; the input fields shown do not include it (S/hooks.md:1500-1509). So the hook must scan disk or an index itself.

---

## 4. What Anthropic says about making Claude use the right skill reliably, and about rules that "get lost"

### Takeaway
Anthropic says a skill (like CLAUDE.md) is an instruction Claude decides about, with no guarantee. For something that must happen every time, use a hook. Rules get lost when a file grows too long, when descriptions are dropped from the listing, when a skill is not re-read on later turns, and after compaction.

### Cited Findings

Instructions vs enforcement
- "Non-deterministic: you write the instruction, and Claude (the model) reads it. This can be your prompt, `CLAUDE.md`, or a skill... there's no *guarantee* that it'll follow your instructions. It can still decide not to do things, or do other things." — S/best-practices.md:43
- "Deterministic: you configure the instruction, and Claude Code (the harness) *has* to execute this. This can be a hook, a deny rule, or a managed setting." — S/best-practices.md:44. Table row "What to do": Claude decides = "Your prompt, `CLAUDE.md`, skills Claude picks up itself"; enforced = "Hooks, and which skills only you can start" — S/best-practices.md:50
- "Most of the time, you want Claude to decide. Almost every guideline has exceptions" — S/best-practices.md:56
- "If you keep adding emphasis to a `CLAUDE.md` line and Claude still misses it, that's a sign the line belongs in a hook." — S/best-practices.md:67
- "If something has to happen every time, make it a hook, a deny rule, or a managed setting. `CLAUDE.md` is for guidelines, and Claude is allowed to decide a guideline doesn't apply." — S/best-practices.md:294
- "a hook is for a rule with *zero* exceptions... Don't overdo it" and "Whatever the scope, keep the enforced set small... If you ever find yourself at forty of them, most are probably preferences" — S/best-practices.md:328, 368
- "A `prompt` or `agent` hook asks *another model* to decide, so it isn't deterministic either. For real enforcement, use a `command` or `http` hook, and add `onFailure: "block"`..." — S/best-practices.md:307

Rules that "get lost"
- "If Claude keeps ignoring a line that *is* in `CLAUDE.md`, adding IMPORTANT probably won't fix it. Either the file has grown long enough that the line gets lost, or the line is a rule that can't have exceptions, in which case it belongs in a hook." — S/best-practices.md:172
- "every line in it takes a little of Claude's attention on *every* task, whether it's relevant or not" (CLAUDE.md) — S/best-practices.md:135. Memory guide recommends under 200 lines — S/best-practices.md:164
- Skill-specific: "Claude stops following a skill" has three cases. (1) "Claude skipped a rule that must hold every time: move the rule into a hook... define the hook in the skill's `hooks` frontmatter. That hook applies from the time the skill is invoked until the session ends." (2) "Claude skipped guidance it should apply with judgment: word the guidance so it applies to the whole task, for example 'Run the tests after every edit' rather than 'Run the tests'." (3) "The conversation was compacted: invoke the skill again to restore its full content... put the most important instructions near the top of `SKILL.md`." — S/skills.md:1216-1220
- Compaction numbers: first 5,000 tokens of each invoked skill; 25,000 token combined budget; newest skill first — S/skills.md:611
- Descriptions dropped when many skills: S/skills.md:1224 (quoted in section 1).
- Hook limits that also "lose" a rule: failed or timed-out hook usually lets the action through (earlier notes: "On most events, when a hook fails or times out, Claude Code still carries out the action." — P/research-records/.../record.md:59 (Q36), claim C13 at record.md:125); Stop hook override after eight blocks — S/best-practices.md:288.

Making Claude pick the right skill
- Anthropic's ways to force a specific skill: type `/name` at the start of the message — "Claude Code runs the skill directly" (S/skills.md:598-601); stack up to six skills at the start (terminal only; SDK/`-p` loads only the first) — S/skills.md:699-701; name it in words after other text = permission, not a run — S/skills.md:601. For helpers: a subagent's `skills` field preloads full skill text: "The full skill content is injected, not only the description." (earlier notes quoting the sub-agents page) — R/train-mvp-spec.md:17; a missing listed skill is skipped with only a debug warning — R/train-mvp-spec.md:18.
- Anthropic's advice for good matching: descriptions with "specific triggers/contexts" (S/authoring.md:213); consistent names, e.g. gerund form (S/authoring.md:168-199); "Avoid vague names: `helper`, `utils`, `tools`" — S/authoring.md:189; keep SKILL.md under 500 lines — S/authoring.md:257 and S/skills.md:553; "Skill triggers too often: Make the description more specific; Add `disable-model-invocation: true` if you only want manual invocation" — S/skills.md:1209-1212.
- Test selection rather than assume: "Seeing a skill trigger tells you Claude found it, not that it did what you intended. To know a skill is working, measure separately whether Claude invokes it on the prompts it should, and whether the output matches what you expect" — S/skills.md:953; baseline each prompt in a fresh session with and without the skill — S/skills.md:955; authoring.md says "Create evaluations BEFORE writing extensive documentation" and "There is not currently a built-in way to run these evaluations" for the Platform surface — S/authoring.md:750, 778. Observation of real use: "Observe how Claude navigates Skills" — S/authoring.md:837-846.
- Anthropic's recommended build order for steps that must follow a sequence: use a script/workflow. "Workflows are systems where LLMs and tools are orchestrated through predefined code paths"; "workflows offer predictability and consistency for well-defined tasks" — building-effective-agents text quoted in R/brief.md:41 (file S/building-effective-agents.txt:62, 68). Dynamic workflows: "A workflow moves the plan into code" etc. (earlier notes) — P/research-records/.../record.md:71 (Q48) and claim C19 at record.md:131.
- Earlier-notes synthesis of the Anthropic answer to "must happen every time": "a hook (command or http, with onFailure block where needed) for single rules and for a gate before Claude stops; a script that holds the plan (dynamic workflow, or your own script around claude -p or the SDK) for a whole sequence. No page I read gives one recipe that combines order, check, loop-back and right skill per step." — P/research-records/.../record.md:144 (claim C32, marked INFERENCE there). Whether Anthropic publishes a measured trigger-reliability percentage: "UNKNOWN"; only qualitative statements found — record.md:145 (C33).

### Inferences
- Because skill choice is model judgement and rules in context can be lost, Anthropic's own split implies: put the "which skill belongs at this moment" decision in a place that is re-supplied each time (a `UserPromptSubmit` `additionalContext` is re-injected with every prompt, S/hooks.md:1520), not in a skill body that is loaded once and may be compacted (S/skills.md:611). (inference; Anthropic does not describe this exact use.)
- A router hook that only flags (Battery ruling R32) is itself "non-deterministic" in effect: Claude reads the flag and may ignore it (S/best-practices.md:43). Only a block (`decision: "block"`, S/hooks.md:1522) is enforcement, and Jackson has ruled flag, not block (R/prep/rulings.md:193-198). Fix: put the rule that "a skill must have been called" on the Stop hook with exit 2 if Jackson changes his ruling (S/best-practices.md:249, 270-288).

### Gaps
- No Anthropic-published reliability rate for skill triggering, hook firing or CLAUDE.md compliance was found in the saved pages (record.md:145). Fix: measure on this machine with `claude plugin eval` and a `tool_used: Skill` grader (S/skills.md:1203) or the skill-creator hit-rate tool (S/skills.md:984); the plugin-evals page (https://code.claude.com/docs/en/plugin-evals) is not saved locally (the earlier record says it was not opened, record.md:145).
- Whether Anthropic says anything about a "skill map" file as a pattern is not in the saved docs. The closest is progressive disclosure: a SKILL.md as "an overview that points Claude to detailed materials as needed, like a table of contents" — S/authoring.md:253. Earlier notes found that a third-party skill puts routing in CLAUDE.md, which conflicts with "the map doesn't bloat rules files" — P/plan-frozen-2026-11-04b.md:74 and :56; Jackson: "go with official best recs" — P/rulings.md:177-178 (R29), R41 at rulings.md:236-239 (home of the map not chosen).

---

## 5. What earlier skill-map research in this workspace already found (summary with file:line; not redone)

### Takeaway
Earlier work (2026-11-03 to 2026-11-05) fixed Jackson's goal and rulings, froze a method, then ran a small test: a 7-station map placed 99 of 100 steps of one real session, but the order jumps back as often as forward, and the map has no fixed order. No final station list, no skill-per-station scoring, and no router exists yet in these files.

### Cited Findings

Jackson's goal and rulings (his words, exact)
- Goal: "my goal is to reduce the amount of skills on this system by creating a suite of skills that will be used within a skill map that routes agents to these skills depending on the scenario the agent finds itself in." — R/brief.md:22 (cites battery-skill-suite.md:7); R/prep/rulings.md:16-18 (R1)
- Original ask, a map that evaluates each prompt: "what abt a skill map that triggers whenever you receive a prompt that evals it for key words that routes to skills you must invoke and actually use. if neither of thise things are true, you are blocked from proceeding." — R/prep/rulings.md:189-191 (R31). The "blocked" part is replaced by "Gate only flags" — R/prep/rulings.md:193-198 (R32); "It's not fail closed in the hook. It's fail closed where if it's discovered, you need to bring it to my attention" — R/prep/rulings.md:200-202 (R33); "No, flag me" for a crashed checker — R/prep/rulings.md:204-206 (R34); "Never refuse, only warn but bring to my attn as a fail close" for the name check — R/prep/rulings.md:208-210 (R35); prompts the map does not match: "yes also flag it fail closed so a filter can be added to catch these edge cases" — R/prep/rulings.md:212-214 (R36)
- Core rule: "No agent should work without a plan, without a refined prompt, without spec-driven development, source-driven development, doubt-driven development, reasoning skills. The Carpathy discipline..." — R/prep/rulings.md:220-222 (R64). That reading ("skills before the plan") was answered "Not quite" — R/prep/rulings.md:249-251 (R77) and replaced by the reframe — R/prep/rulings.md:257-260 (R79)
- Reframe: "So what tasks do agents mainly do that can be broken up into a series of steps? From when an agent starts to when it finishes. What skills should be appearing in those moments to guide them from start to finish? Let's break it down that way." — R/brief.md:23; R/prep/rulings.md:258 (R79). Train picture: "all agents have to do is get on the train. It will take it from station to station until it's complete and the agent gets off" — R/brief.md:25; R/prep/rulings.md:270-274 (R82)
- Where the map lives: "is this the best place to house that since this file can only be but so long?" and "go with official best recs"; home not chosen; "The map doesn't bloat rules files" is on the success list — R/prep/rulings.md:236-239 (R41)
- Anthropic wins ties: "what Anthropic says to do is always the default and tie breaker" — R/prep/rulings.md:130-132 (R18)
- Why he wants fewer skills: "i send similar skills because im not sure per their skill descriptions which is/are better..." — R/prep/rulings.md:172-174 (R28)
- Order of work: framework first, enforcement later — "Once we establish that framework, then we can begin to add the enforcements to make it all stick." — R/brief.md:34; R/prep/rulings.md:268

Step orders and which tool-call actions happen
- Tool-call order shows no clean stations: 39 sessions with steps; top 3-step runs `shell > read > shell` 166 and `shell > delegate > shell` 138 — P/step-orders-output.txt:1, 42, 43 (also quoted in R/spike-charter.md:10). Call counts by kind (trial): shell 2393, report 1555, read 1426, build 1402, delegate 1080, tool 929, check 750, skill 349, ask 276, publish 208, setup 142, research 100, git 28, plan 20 — R/brief.md:65 (from P/step-count-prototype.txt:16-22). 349 Skill-tool calls over 39 sessions.
- The counting rules are labeled "(mine)" and are a trial until Jackson confirms — R/brief.md:46, 62.

The station frame
- Anthropic's seven feature-dev phases (default frame): Discovery (line 20), Codebase Exploration (36), Clarifying Questions (57), Architecture Design (73), Implementation (85), Quality Review (101), Summary (113) of `sources/claudecodehq-sweep/deep/src/feature-dev-workflow.md` — R/brief.md:40; byte-identical to Anthropic's copy — R/sources/claudecodehq-sweep/summary.md:8, 13.
- Sweep (365 playbooks from third-party claudecodehq.com): 43 helps, 7 borrow, 15 maybe, 22 drop; station-map borrows: feature-dev-workflow, multi-stage-prompt-pipeline, subagent-driven-development (at least 9 copies on this Mac; its "rulings, not stalls" clashes with ask-first), long-horizon-agent-prompting — R/sources/claudecodehq-sweep/summary.md:9, 12-17. Evidence level: "claimed only" except three "tested" — summary.md:10.
- Moments Claude Code can act on (reused): a prompt arrives, before a file write, after each tool, a helper finishes, a reply ends — R/brief.md:31 (from R/../2026-11-02-verify-every-turn/stage-map-draft-3.md:21-28, not opened here).

The v0 station map (the one concrete map that exists)
- File: R/prep/spike/station-map.json (7,735 bytes). Stations, with skills and owner: Take the request (grilling, jx-prompt-refining; main agent; line 5-12), Research (jx-research, source-driven-development; helper on Sonnet; lines 34-41), Write the plan (spec-driven-development, planning-and-task-breakdown, karpathy-guidelines; main agent; lines 59-67), Challenge the plan (doubt-driven-development, jx-logic-red-teaming-ideas, jx-logic-reasoning-chain; helper on Sonnet; lines 85-93), Build (incremental-implementation, karpathy-guidelines; main agent; lines 111-118), Independent check (code-review, jx-logic-red-teaming-ideas; helper on Sonnet; lines 132-139), Hand back (jx-handoff; main agent; lines 153-159). Each station also has an exit check and a loop-back. It is labeled v0, "not your station list" — R/walkthrough.md:19.
- Format (fail-closed check): station fields `name, does, skills (names exactly as in the installed list), owner, exit_check, loop_back, why[{source,quote}]`; the check fails on a skill not in the installed list, missing fields, a quote not on its cited line, etc. — R/prep/spike/FORMAT.md:3-13.
- Test on one real session (d6e835f7, 100 distinct task items): 99 of 100 placed; counts: Take the request 16, Research 25, Write the plan 33, Challenge the plan 2, Build 6, Independent check 5, Hand back 12; "fits no station: 1 of 100 = 1.0%"; "comparisons 98: jumps back 37, forward 38, same 23" — R/prep/spike/session-run-1.md:123-131. Three findings: the biggest stations are not the ones the map stresses; "The order is not a line"; "The map breaks on 'ask Jackson one question' and 'record his answer'" because they recur at every point — R/prep/spike/session-run-1.md:150-152. Placement was by one reader, not independently checked — R/prep/spike/session-run-1.md:5.
- Blind second reader: items 100, blind reader agrees on 79; the biggest split is "Take the request" vs "Hand back" (14) — R/prep/spike/blind-agreement.txt:1-3.
- Charter's own warning: "Order of tool calls shows no clean stations... So a 'step' here is not a tool call" — R/spike-charter.md:10. Jackson approved "task list from evidence (his sessions, skill usage, Anthropic pages), not memory" — R/spike-charter.md:11.
- Walkthrough's reason for the small test instead of the 36-piece plan: 45 blocking review items, 17 "missing owner, producer or step left to figure out", 11 "claim with no source or a false claim" — R/walkthrough.md:8; handoff note: "Text-only rules were broken again and again" — R/walkthrough.md:9. Third review of the 36-piece list: "NO, I would not sign off as is" — R/walkthrough.md:10.

How skills get loaded into a train step (piece 1, earlier spec)
- Subagent `skills` field injects full skill text (R/train-mvp-spec.md:17); a missing listed skill is skipped with only a debug warning (R/train-mvp-spec.md:18); leaving `Skill` out of `tools` stops a helper loading skills itself (R/train-mvp-spec.md:19); the test is a probe skill with a random marker that only the helper with `skills: [zz-probe]` should return (R/train-mvp-spec.md:27-39). Status of that test: described as draft 3; no result file read here (gap).

Skill cost and use on this machine
- /skill-doctor output pasted by Jackson, 2026-11-04: 578 rows, 442 never used, 136 used — P/facts-after-round-2.md:3; footer P/skill-doctor.txt:24-25. Add-on review: 34 never-used add-ons read, 10 keep as design references, 12 maybe, 12 off — P/facts-after-round-2.md:5; 11 of the 12 off are turned off, `cowork-plugin-management` still loads and Jackson said "Leave it" — P/facts-after-round-2.md:6; R/prep/rulings.md:550-552 (R111). This session's skill list shows many skills with no description — P/facts-after-round-2.md:8.
- Skills used in the 136 used: includes `karpathy-guidelines` 17 uses, `frontend-design:frontend-design` 7, `figma:figma-use` 5 — P/skill-doctor.txt:566, 569, 574 (rows listed as used; `karpathy-guidelines` 17×, `frontend-design:frontend-design` 7×, `figma:figma-use` 5× per the rows' uses column).
- Fifteen skill-making points Jackson put on the success list ("Add all"): listing budget (skills.md:1224, 1230), trigger rate and cost measure, baseline per skill, description rules (third person vs "triggers only"; conflict for him), must-hold rules in hooks, hooks fail open, hook output over 10,000 chars, compaction drops older skills, audit outside skills, same-name precedence, size limits, bad frontmatter, staleness, counters for discipline skills, one durable state file — P/plan-frozen-2026-11-04b.md:58-73. Contradictions noted there: a third-party skill puts routing in CLAUDE.md vs "no bloat"; another allows skipping evals vs a separate checker — P/plan-frozen-2026-11-04b.md:74.
- Earlier record on Anthropic's reliability answer (Anthropic quotes Q1-Q86, claims C1-C39): P/research-records/2026-11-04-according-to-anthropic-s-official-docs-w/record.md:24-155. Key claims already there: instruction in CLAUDE.md or a skill is "a request, not a guarantee" (C1, line 113); a skill's outcome can vary (C3, 115); Claude can stop following a skill, skill not re-read, compaction keeps 5,000 tokens each (C4, 116); skill triggering is matching a request to a description and descriptions can be dropped (C5, 117); typed `/name` guarantees the text loads, not that Claude follows every line (C6, 118); a plugin is packaging, not an extra guarantee (C18 INFERENCE, 130); `--bare` has no skills list and no hooks from settings (C27, 139); no single Anthropic recipe combines order, check, loop-back and right skill per step (C32 INFERENCE, 144); no measured reliability percentage found (C33 UNKNOWN, 145).

What the earlier work did NOT produce (so the router cannot assume it exists)
- No final station list or skill-per-station choice: "Which skills go into the map (R42). Not decided." — R/prep/rulings.md:416 (item listed under open items), R42 at rulings.md:241-243.
- No scoring run, no merged design: the brief's output files `findings.md` and `merged-design.md` (R/brief.md:5) are not in the folder (file listing from `find`, 2026-11-05).
- No enforcement/hook design: held for after the framework (R/brief.md:33-37; R/prep/rulings.md:268).
- No result for the train piece-1 probe was found in the files read (R/train-mvp-spec.md describes it only); `prep/train-2/` holds later merge-check files not read here.

### Inferences
- The v0 map's own test (session-run-1.md:150-152) says a router that assumes a fixed station order will mis-route often, since 37 of 98 consecutive items jump back. So a skill map should be keyed to the current job (what the agent is doing now) rather than to a position in a sequence. (inference from R/prep/spike/session-run-1.md:131, 150-152)
- "Ask Jackson a question" and "record his answer" recur everywhere (session-run-1.md:152), so the map needs an always-on layer for those two jobs. (inference)
- The v0 map's skills are names such as `grilling`, `jx-prompt-refining`, `jx-handoff`; the project's skill list in this session also shows `jx-query` replacing grilling ("Use instead of any other grilling, interview or question skill") — that is the skill's own description in this session's skill list, not a file read here. Fix: before reuse, re-check v0 station skills against the current installed list (the format check does this: R/prep/spike/FORMAT.md:13).

### Gaps
- The brief's skill-per-station scoring (five marks) and station list were not run; there is no ranked list of skills per moment (R/brief.md:81-98 describes the plan only).
- Not opened: R/pieces.md (399 lines; only lines 20-28 and grep hits read), R/merge-check-spec.md, `prep/train-2/`, `addon-review/` batch files, `sources/desktop.md`, `sources/install.md`, `sources/claudecodehq-sweep/` files other than summary.md. Fix: read pieces.md and addon-review/summary.md if the router design needs the earlier 36-piece list or the add-on keeps.
- Record of whether Jackson accepted the v0 map or the "Questions for you" in R/spike-charter.md:48-52 was not found in the files read. Fix: read /Users/andre.richardson/.claude/plans/battery-skill-suite.md (the plan file named at R/brief.md:6) for his latest answers.

---

## Not in the saved docs (summary list, for the report writer)
- How the model matches a prompt to descriptions (no algorithm) — see Q1 gaps.
- Plugin install layout under `~/.claude/plugins/` — only LOCAL OBSERVATION above; the "Plugin loading reference" page (https://code.claude.com/docs/en/plugins/loading.md) is linked at S/plugins.md:85 and is not saved.
- A measured trigger rate or hook reliability number — none found (P/research-records/.../record.md:145).
- Any Anthropic statement about a "skill map" or router file — none found; nearest is progressive disclosure (S/authoring.md:253) and the hook `additionalContext` path (S/hooks.md:1515-1520).
- Whether Anthropic's `Skill` tool call can be intercepted before the model uses the skill: `PreToolUse` matching the `Skill` tool "fires only when Claude calls the tool" (S/hooks.md:1557); the matcher syntax for the tool name is not read here. Fix: read the PreToolUse matcher section of S/hooks.md before designing a "was a skill called" check.
