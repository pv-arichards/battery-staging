# Adversarial review: train-mvp-spec.md (2026-11-04)

Artifact: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/train-mvp-spec.md (read in full, 69 lines).
Also read in full: battery-harness/AGENTS.md (87 lines); station-map.json (7 stations); s2.txt, s5.txt, hooks.md at the cited lines.
Read-only review. Nothing was edited except this receipt. Reviewer: separate helper, no part in writing the spec.

## Result: 4 blocking, 8 should fix, 3 minor

## Blocking

### B1. Criterion 1 cannot tell preloaded text from other routes to the same text
- Spec: lines 50, 53-54, 62. Pass = helper returns a line from jx-research SKILL.md, "no Read of that SKILL.md" in its log.
- The helper in the spec (line 42) has `tools: Read, Grep, Glob, Bash`. It can open the file with `cat`, `sed`, `grep` or `Grep` and never call `Read`. The test only forbids `Read`.
- The file sits in a normal project folder: `battery-harness/.claude/skills/jx-research/SKILL.md` (found by `find`). Any file tool reaches it.
- Other routes for the same text, none controlled by the test:
  - CLAUDE.md files are injected into custom subagents (s5.txt:1097-1103 "CLAUDE.md files ... including ~/.claude/CLAUDE.md ... AGENTS.md"; workflow-authoring skill: "Subagents get the same CLAUDE.md files injected"). The spec's helper file has no `omitClaudeMd`.
  - Git status is also injected (s5.txt:1105).
  - "A line" is not defined. If it is the `description:` line (frontmatter), that text is also a skill-listing item, so it proves nothing about preloading. The spec says only "a line copied from jx-research's SKILL.md".
  - Other files that quote the skill (the spec folder's research records, the plan record) are reachable with `Grep`.
- "Its log" is not located. Subagent transcripts are at `~/.claude/projects/{project}/{sessionId}/subagents/agent-{id}.jsonl` (s5.txt:1158). The workflow-authoring skill says workflow agents write `agent-<id>.jsonl` in a transcriptDir. The spec names neither.
- Fix:
  1. Add a nonce: put a random token line in the BODY of a throwaway test skill (not in `description`). Grep CLAUDE.md, ~/.claude/CLAUDE.md, AGENTS.md and all descriptions to confirm the nonce is nowhere else.
  2. Run a control: two helpers with identical tools, one with `skills:` and one without. Pass = the first returns the nonce, the control does not.
  3. Scan the transcript for ANY tool call (Read, Bash, Grep, Glob) whose input or output holds the nonce or the skill path, not just `Read`.
  4. Set `omitClaudeMd: true` on test helpers (field exists, s5.txt:311; needs v2.1.271, installed is 2.1.316 per `claude --version`).
  5. Name the transcript path to check.

### B2. Assumption 4 rewrites the client's map and misstates the source
- Spec line 11: "Every station in the train is a helper, since a workflow's agents run inside the script (s2.txt:19-25)".
- station-map.json `owner` fields: "main agent" for Take the request, Write the plan, Build, Hand back; "helper on Sonnet" for Research, Challenge the plan, Independent check. So 4 of 7 stations are the main agent's in the client's own map. The spec turns them into helpers. This is not marked (mine) and not put to Jackson. AGENTS.md "Never water down Jackson's request" and "You are never the client" apply.
- s2.txt:19-25 is the comparison table (Subagents/Skills/Teams/Workflows). It does not say "agents run inside the script". The nearest text is s2.txt:303 and :352.
- Spec line 11 says "whether a helper can stop to ask Jackson is UNVERIFIED (s2.txt has no such line)". That is false. s2.txt:352: "No mid-run user input | A run pauses on its own only for agent permission prompts and a usage-limit wait. For sign-off between stages, run each stage as its own workflow". So the "Take the request" station (repeat back scope, ask open questions, record Jackson's answers) cannot run inside one workflow at all, and the spec claims no source covers it.
- Fix: replace assumption 4 with the s2.txt:352 fact. Put the real choice to Jackson with pros, cons and a fix for each: (a) one workflow per stage group with the main agent doing the asking stations in between, (b) all-helper train with the asking stations dropped (changes his map, needs his yes). Mark any pick (mine).

### B3. The spec never says how the 7-station map becomes the workflow
- Objective (line 14) is "run Jackson's station map as one saved workflow". The spec shows ONE helper file (`station-research`) and names two stations ("Build and Check", line 64; "Check" is not a map name: the map says "Independent check").
- Missing: station to helper table, the skill list per station (map `skills` fields), each exit_check, each `loop_back` (the map has loops: Research back to Take the request, Challenge back to Write the plan, Check back to Build). Only the fix-and-recheck cap of 3 (assumption 3) is described.
- "Task 1" and "Task 2" are cited (lines 25, 53, 54) and never defined. The Open Question on who runs plan-writing and building (line 68) is the core of the job and is deferred.
- Station skills are unqualified in the map (`spec-driven-development`, `source-driven-development`, `incremental-implementation`, `planning-and-task-breakdown`, `code-review`, `grilling`). The installed names are plugin-prefixed (agent-protocols:, sdlc-assist:, supermatt:) and `code-review` has several owners. Whether `skills:` resolves a plugin skill by bare name is not in any saved page. s5.txt:627 also says skills with `disable-model-invocation: true` cannot be preloaded; the spec checks none (found in project skills: `implement`, `ship-pr`; AGENTS.md says `handoff` and `supermatt:handoff` set it too).
- Fix: add a table (7 rows: station, owner per map, helper file or main agent, skills with exact resolvable names, exit_check, loop_back, test). Define Task 1 and Task 2 in the structure section. Test each skill name resolves and is preloadable before the full run. Move "who runs which stop" out of Open Questions into the B2 question.

### B4. Criterion 3 never runs a hook, so it cannot show the fix works
- Spec lines 17, 64: done = "3 hooks use `args`", check exits 0, `claude plugin validate` passes, backup md5 equals original. All static. The project CLAUDE.md rule: "Tests must prove behavior in real use, not just pass."
- I reproduced the bug against the real copy (path with a space). Unquoted shell form fails:
  `sh -c 'echo "{}" | node <P>/scripts/nudge.js'` gives `Error: Cannot find module '/Users/andre.richardson/Library/Application'`. Quoted `node "$P/scripts/nudge.js"` runs clean (rc 0).
  So the premise is real, but the criterion would pass on a fix that still fails at run time (for example `command: "node ${CLAUDE_PLUGIN_ROOT}/scripts/x.js"` plus an empty `args: []`, or a wrong script path).
- Fix: add a behavior step. For each of the 3 hooks, spawn `command` + `args` with the placeholder expanded to the spaced path, sample stdin JSON, and assert exit 0 and no "Cannot find module". Do this under the minimal PATH from S4. Run it before the edit (must fail) and after (must pass).

## Should fix

### S1. Facts that trace only to a skill, not a saved Anthropic page
- Contract: every Claude Code fact must trace to a saved Anthropic page.
- Spec line 21 cites the "workflow-authoring skill" for `agent(prompt, {agentType, schema, label})`. `grep` of s2.txt finds no `agentType` and no `scriptPath`. s2.txt:292-309 documents only `schema`, `label`, `stallMs`. I loaded the skill: `agentType` exists and composes with `schema`, so the claim is probably true, but it is not on a saved page.
- Spec line 28 ("Workflow tool with `scriptPath`") has the same gap. The closest saved text is s2.txt:334.
- Spec line 27 `claude plugin validate`, cited to a plan record, not to Anthropic.
- Fix: save the page that documents these (the Workflow tool reference) as s-N.txt and cite it, or mark each line UNVERIFIED.

### S2. Helpers inherit Jackson's global CLAUDE.md and AGENTS.md
- `omitClaudeMd` is absent (spec lines 38-49). Every helper gets ~/.claude/CLAUDE.md (the long "ask first", "never guess", "skill-first" rules) and battery-harness/AGENTS.md (for example "End every message with 'Questions for you'"). These can change a helper's output shape and break `schema` returns or exit checks.
- Note `battery-harness/.claude/settings.local.json` excludes only `jackson-richards/CLAUDE.md`, not ~/.claude/CLAUDE.md.
- Fix: set `omitClaudeMd: true` on every station helper, or state and test that the injected rules do not break each station's output. Mark the choice (mine).

### S3. The example helper cannot do its own station
- jx-research SKILL.md (85 lines) relies on web search and page saving and writes records (`research.py save`, `start`). The helper has `tools: Read, Grep, Glob, Bash`: no WebSearch, WebFetch or Write. Bash can run the script, but the web-search step has no tool.
- `${CLAUDE_SKILL_DIR}` appears in the skill text; whether it is substituted in preloaded subagent context is not shown on any saved page.
- Fix: list the tools per station against what its skills call; add a Station 2 smoke test that does one real jx-research `start`.

### S4. `node` on PATH: exec form depends on it, and PATH may differ for the hook runner
- `which node` in this session: `/Users/andre.richardson/.local/state/fnm_multishells/43259_1793811689480/bin/node` (v22.23.4). That path is per-shell and temporary (2342 old multishell dirs).
- Stable copy: `/opt/homebrew/bin/node` -> node 25.9.0 (a different major version). `/usr/local/bin/node` and `/usr/bin/node` do not exist.
- Under a minimal PATH, `env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin sh -c 'command -v node'` returns rc=1 (not found). hooks.md:451 says exec form "resolves `command` as an executable on `PATH`". Which PATH the Desktop/Cowork hook runner has is not in any saved page: UNVERIFIED.
- All 3 scripts exist (generate-handoff.js, inject-context.js, nudge.js) in all 5 copies; hooks.json md5 is 21e4a919013e299ad6e97ff42b7d7f1c in all 5. So "5 identical copies" and "scripts exist" both hold. Node-version fit of the scripts (22 vs 25) is untested.
- Fix: add the minimal-PATH run to B4's test, and state the node version used. Put to Jackson: use bare `node` or an absolute path (an absolute node path is allowed in exec form, hooks.md:488).

### S5. "claude plugin validate passes" does not discriminate
- Today, before any fix: `claude plugin validate <copy>` exits 0 (with 3 "without quotes" warnings and 1 ICON_MISSING warning). `--strict` exits 1.
- After the fix, the ICON_MISSING warning remains, so strict will still fail and plain validate was already passing. The criterion passes with or without the fix.
- Fix: define pass as "the 3 'uses ${CLAUDE_PLUGIN_ROOT} without quotes' warnings are gone from the output, exit 0", checked before (3 present) and after (0).

### S6. Target copy and fix form are chosen without asking, and the premise is not shown
- Spec assumptions 1-3 are marked (mine) but do not appear in Open Questions. AGENTS.md: a (mine) decision is "cut out and put to Jackson as a question". Also unmarked picks: `effort: medium` (line 46), `model: sonnet`, the `args` fix over quoting, and "a fresh reviewer" shape.
- The fix form is not unique. hooks.md:471-475 gives quoting as an equal option, and the validator offers both. Spec cites hooks.md:451 and never says it picked exec form.
- Precedent in the plan record (battery-skill-suite.md:104) fixed ALL live copies (1 + 6 + ...). The spec's assumption 2 fixes 1 of 5 against precedent, with only a (mine) tag.
- Is the target copy used at all? It lives in a Cowork-managed folder: `.../rpm/manifest.json` entry `plugin_01EeW65bKBVrTxXeePEi5xbA`, `displayName: handoff-doc`, `installationPreference: "available"`, `updatedAt 2026-10-06`. `handoff-doc` is not in `~/.claude/settings.json` `enabledPlugins` (shows frontend-design, figma, reasoning-services only). Nothing in the spec shows the hooks ever fire from that copy, or that Cowork will not overwrite the edit on sync.
- Fix: add a "Questions for you" block (AGENTS.md format, last section) with: which copies, fix form, node path, effort level, retry cap; each with pros, cons, fixes. Add a step to show the copy is live, or ask Jackson whether it is.

### S7. Criterion 2 and tests do not trace to Jackson's ask
- "Tests fail with no check present" is true for any test file (ImportError). It shows nothing about behavior.
- AGENTS.md "Test what Jackson asked for": each test names the decision number, spec section, or his quoted words. The spec ties each test to a hooks.md line (line 54), which is Anthropic's rule, not his ask ("Fix the handoff hooks"). Mark that choice as yours or map each test to his words.
- Also unspecified: whether the check treats quoted shell form as safe (hooks.md:471-475, :585 "In shell form, wrap each placeholder in double quotes") or only exec form. The two choices give different exit codes on valid files.
- Fix: list test cases (exec form safe, quoted shell safe, unquoted shell with placeholder unsafe, no placeholder safe, bad JSON exit 2) each with its source; state the quoting decision as a question.

### S8. "Done looks like ... Jackson sees the result" and the reviewer receipt are not testable as written
- Spec line 17 and criterion 4 (line 65): no definition of "sees" and no receipt format or file name. AGENTS.md "Check it before you say it" and the contract require testable criteria.
- Fix: name the receipt file (`checks/2026-11-04-train-mvp-<n>.md`), its required fields (PASS/FAIL, evidence per criterion, md5 list), and say the reviewer receives only the artifacts, not the author's conclusions. Replace "Jackson sees the result" with a testable line (the end report exists at path X and starts with any failure).

## Minor

### M1. Truncated, malformed quote
- Line 12: `"3 cycles completed (escalate to the user")ˢʳᶜ`. The real line (doubt-driven-development SKILL.md:141) reads `3 cycles completed (escalate to the user; do not grind a fourth)`. The path is not given. The skill file lives under a Library skills-plugin path that may change.
- Fix: quote exact text and give the path and line.

### M2. Project-structure folder and the "new folder" claim
- `battery-harness/.claude/agents/` does not exist today (`ls` confirms), so the s5.txt:250 restart rule applies and the spec is right on that. But the spec leaves out that `.claude/agents/` must also be documented in a component index (global CLAUDE.md "document every folder's purpose").
- Fix: add a one-line purpose note where the project documents `.claude/` folders.

### M3. Python flag note
- Line 26 says the unittest command cannot use `-I` because "it cannot import the test module, found earlier this session" (UNSOURCED here; marked ˢʳᶜ but no path). Fix: cite the run output file or re-run and cite.

## Citations checked and found accurate (scope of check, not a verdict on the spec)
- s5.txt:168 (project agents walked up from cwd), :250 (new agents directory needs restart), :302 (`model` row), :306 (`skills` row, quote exact), :312 (`effort` row), :627 (omit `Skill` from `tools`).
- hooks.md:451 (quote exact), s2.txt:196 (`/workflows`, press `s`), battery-skill-suite.md:104 (exec form applied to add-on copies; mentions `claude plugin validate`).
- The 5 hooks.json copies (md5 21e4a919013e299ad6e97ff42b7d7f1c, 3 scripts present each): 1 under `~/Library/Application Support/Claude/local-agent-mode-sessions/71a9b085.../3d8c2b82.../rpm/plugin_01EeW65bKBVrTxXeePEi5xbA`, 4 under `~/.claude/plugins/synced/` (one with a `~g2` suffix).
