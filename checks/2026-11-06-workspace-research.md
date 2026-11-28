# Workspace research, 2026-11-06

Labels: SRC = opened this session. NOT ESTABLISHED = no source found; where I looked is named.
Abbreviations: W = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/his-words-all.md (13281 lines). J = /Users/andre.richardson/Documents/jackson-richards. B = J/pv-arichards/battery-harness. Date headers are the prompt time from W.

## 1. The required workspace (his words, W line)

Location and registry
- W:2837 (2026-10-08T04:01): "move your work in a dir within this one called agent-workspace/sessions/<timestamp ie, 10.07.26-23.58.[whatever milli nano sec - you tell whats best for collision avoidance] + your main objective in 4 hyphen words>. then make agent-workspace/agent-registry.json and append your metadata as a sign int sheet that points to your sessions folder"
  - "this one" = J (the session ran in jackson-richards). Result on disk: J/agent-workspace/agent-registry.json and J/agent-workspace/sessions/.
- W:2843 (04:22): "you are setting the standard for your successors ... include a place for memory, scratch, user-prompts (where you record my prompts verbatim when they tie directly to a task of some kind. also needs a handoff that it writes to as a handoff (follow the handoff skills for guidance) to the agent post compact and to a successor on session end. make sure the folder and file names you choose are semantic for all you create (and will be a template)."
- W:2845: "what metadata are u registering so that if an agents ctx, memory, tasks, etc need to be accessed it can easily be looked up?" (a question to the agent; the answer is the registry fields below, not his words).
- W:2841: "this is serving as a reset to claude code to do things the right way from scratch which means rubrix needs to be disabled and scraped for parts later".

Memory (ram / rom), plans
- W:2857 (04:57): "you retain scratch/ as memory/rom.md so that you have a place for temp notes. plus your plans from Plan mode are written in an agents folder - plans/. not in your internal files. MEMORY.md should be within your workspace to as memory/rom.md"
- W:2873 (05:55): "ram - temp. rom - perm. RAM/ROM"
- W:2912 (07:14): "I also stated that you're not using the MEMORY.md."
- W:2921 (07:27): "Memory is ROM, scratch is RAM. You don't keep all four."
- W:2945 (07:58): "It's ROM and RAM only."
- Conflict inside his own words: W:2857 says scratch "as memory/rom.md" and "temp notes"; W:2873 says ram is temp and rom is perm. The built result follows W:2873 (memory/ram.md + memory/rom.md). He wrote "RAM/ROM" in W:2873, so the later words stand; I treat W:2857 as superseded. NOT ESTABLISHED that he confirmed the exact wording "ram.md"/"rom.md" as file names beyond W:2857 "memory/rom.md" and W:2873.

Command and handoff
- W:2860: "with a command pv-agent-init. it will also create the workspace file structure and register itself to begin work"
- W:2851: "yes handoffs are direct passes to postcompact agent and agent handing off to direct successor as mind transfer from agent to the next - not a brand new agent gen its own derivation/summary of its predecessor. thats ctx loss."
- W:2858: task = "anything that requires you to complete something by the close of your session or to be passed to your successor to finish for you."
- W:2861: hooks are a Backorder, "(a task that is default ordered after all your current tasks if none exist, otherwise first. it only changes order on my auth)".
- W:2883: "u dont trigger compact. i do."

Naming, tags, nesting
- W:2837 + W:2843: folder = timestamp + "your main objective in 4 hyphen words"; names semantic.
- W:2842: "the rest is fine but can <9-digit sub-second> be shortened?" (he asked to shorten the sub-second part; on disk it is 3 digits, `.584`).
- W:2865 (04:57, tags): "tags can also be the agents 4 word session name used on the session folder name, and the 4 word tasks the agents work on that name tasks handled during that agents lifecycle. those tasks are housed with the responsible agents folder."
- W:2876 (05:55) subagents: "subs register within their main agents list[] of subs so the family of workers stay nested together on a tree of tasks. subs will nest their folders with the main parent agent. it also needs dirs for its research and memory so it stores its task list so it stays aligned with the definition of done throughout its work."
- W:2885 (06:14): "its subagents[]"
- W:2854: "Constellation, mindmap, etc leave off, thats not an agent workspace item."
- W:2921: tags fine but "you don't enact them until they're available" (W:2921).
- W:2875: "idu 'One shared directory per project, not per session; ...'. the vault is pv-richards/"; W:2886: "pv-richards has nothing to do with you." (vault is out of scope for the workspace.)

Exact tree that exists (SRC: find on J/agent-workspace, depth 6)
```
agent-workspace/
  agent-registry.json            (append-only sign-in sheet)
  sessions/
    10.08.26-00.03.25.584-customize-supermatt-setup-needs/
      session-manifest.json
      handoff/handoff.md
      memory/ {ram.md, rom.md, + 4 permanent notes}
      user-prompts/<MM.DD.YY-HH.MM.SS.mmm>-<task-name>.md   (36 files)
      plans/ (2 files)   tasks/ (task-order.md + 20 task files, <four-words>.md)
      reports/  research-notes/ (8 files + 1 evidence folder)  verification-receipts/ (empty, 0 files)
      subagents/NN-<four-hyphen-words>/ {tasks/task.md, memory/, + research-notes|verification-receipts|reports as needed}   (29 folders, 01-29)
    10.22.26-battery-expertise/ {research/ (5 files), stopped-opus-run/ (3 files)}
  sessions.zip, wayfinder-skill-catalog.tsv   (loose files at the root)
```
Registry fields (SRC: agent-registry.json): top level `schema_version, description, entries[], session_template, glossary`. Entry: `session_id, app_session_name, app_session_ref, model, harness, role, objective, objective_slug, signed_in_at, session_started_at, session_folder, workspace, transcript, contents{...counts}, moved_from, state_at_sign_in, notes, manifest, renamed_from, tags`. Rules in the file: append under an exclusive flock, temp file then atomic replace; folder made with mkdir (fails if the name exists); mutable facts live in the session's `session-manifest.json`. Manifest keys (SRC): `schema_version, session_key, session_id, session_ids_seen, registry, status, status_updated_at, last_activity, tags, context, memory, tasks, plans, handoff, prompts, outputs, children, layout, renamed_from, moved_from, subagents, subagents_note`; each `subagents[]` entry: `n, name, folder, agent_id, agent_type, model, launched_at, state, task, transcript, outputs`.
- Folder name pattern in registry: `MM.DD.YY-HH.MM.SS.mmm-<four-hyphen-words>`; registry itself records the flaw that MM.DD.YY does not sort across a year.
- Registry says `pv-agent-init` is "not built yet; task build-pv-agent-init". SRC: `find /Users/andre.richardson/.claude` and `find B` for `*pv-agent-init*` returned nothing; grep of B/memory, AGENTS.md, CLAUDE.md, README.md, GLOSSARY.md, J/CLAUDE.md, J/HANDOFF.md for `pv-agent-init` and `agent-workspace` returned nothing. So the command does not exist anywhere I searched.

## 2. Did Battery or anything later change it?

- W:4590 (2026-10-29T07:37): "Battery is the harness within which all work on this laptop will go in order to inherit harness rules". It says nothing about the workspace; it does not move or redefine it. NOT ESTABLISHED that any later message moves it: I grepped W (agent-workspace, workspace, rom.md, ram, user-prompts, handoff/, pv-agent-init, sessions/, plans/, memory) and the only later hits are references to the existing folder (W:3257, 3263, 3351, 4479 use J/agent-workspace/sessions as is) and unrelated "workspace" uses (W:6826-6830 asks why track "your workspace"; W:12391 "Workspace, symlink out" answers where the train's agent files live, W:12447 "jackson-richards, linked").
- Later words that reinforce it, not change it: W:3887 (2026-10-22T17:41): "ensure you think of where and how to format the filetree for all of the state you manage for this work. efficiency means persisting state versus keeping it in your memory." W:12973 (2026-11-05T10:23): "you logged nothing to your workspace to keep track of everything I gave you." Neither names a new location; both say state belongs in files, not agent memory.
- B/AGENTS.md line 97, rule "Everything lives in the workspace" (dated 2026-11-06): "Keep all of an agent's notes, memory, plans, research, task lists and handoffs in its workspace, so a successor finds everything in one place. Nothing lives only in the agent's private memory, home-folder plan files, or temporary folders." Its quote ("Nothing should be living in your memory. You have a whole workspace ... nothing in your root folders, your private files, your temp folders") is NOT in W (grep for "nothing should be living", "whole workspace", "temp folders" found 0 hits) because W was last rebuilt before that message; only AGENTS.md carries it. Fix: rebuild W with harvest_his_words.py to confirm the quote.
- B/AGENTS.md line 89 "A rule is a requirement"; line 93 "Anthropic's advice wins, with Jackson's approval" (applies to every conflict below); line 113 "Rubrix is retired".
- Battery files (B/memory/, README.md, GLOSSARY.md) contain no workspace rule or path (SRC grep, 0 hits for agent-workspace). B/memory/ holds HANDOVER-*, LEDGER, COMPACT-PROMPTS: Battery itself keeps handoffs outside agent-workspace.

Open contradictions (each needs Jackson's decision, none decided here)
1. The workspace is J/agent-workspace (W:2837), but Battery handoffs sit in B/memory/ and Battery is the stated harness for all work (W:4590). NOT ESTABLISHED whether Battery sessions use the J workspace, a workspace inside B, or B/memory/ for handoffs.
2. W:2857 relocates MEMORY.md into the workspace and W:2912 says he is not using it ("MEMORY.md should be within your workspace to as memory/rom.md"; W:2912 "you're not using the MEMORY.md"), yet 40 files (MEMORY.md + 39 topics) in the harness auto memory folder exist and the user's own instructions define them (they are loaded every session; see 4).
3. Plan mode writes to ~/.claude/plans/ by default; manifest `plans.note`: "redirect is Backorder route-plan-mode-files". Not done: battery-skill-suite.md is in ~/.claude/plans/ (SRC).
4. J/agent-workspace/sessions/10.22.26-battery-expertise breaks the template: no seconds, no registry entry, no manifest, folder `research/` not `research-notes/`, plus `stopped-opus-run/`. Loose root files (sessions.zip, wayfinder-skill-catalog.tsv) are undocumented there.
5. The registry says the "known flaw" of MM.DD.YY sorting; he has not ruled on it. NOT ESTABLISHED.
6. W:2857 vs W:2873 (scratch-as-rom vs ram/rom) above.

## 3. This session (6a295511, skill-router) files outside the workspace, and where each belongs

Template folders (SRC: manifest layout) used below. A new session folder would be `agent-workspace/sessions/<MM.DD.YY-HH.MM.SS.mmm>-<four-hyphen-words>/`; the four words are Jackson's call, not chosen here (NOT ESTABLISHED).

| File | Facts (SRC) | Belongs in |
|---|---|---|
| /Users/andre.richardson/.claude/plans/battery-skill-suite.md | 102616 bytes, Nov 6 02:38 when re-checked (live file, size changes; recheck before use); "the record" (answers in his exact words); handovers say R wins | `plans/` of this session, plus a pointer in session-manifest.json `plans`. A copy plus the original in ~/.claude/plans because Plan mode still writes there; to stop writing there needs the `plansDirectory` setting (mentioned in permission-modes.md:761; its definition page is not in the local sources) = a settings change, needs his yes |
| /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory/ | 40 files = MEMORY.md (5757 bytes, Nov 6 01:54) + 39 topic files, e.g. anthropic-is-tie-breaker.md, inf-to-src-rule-pending.md (Nov 6) | `memory/rom.md` (permanent) per W:2857, but see section 4: the harness loads this folder |
| /private/tmp/claude-501/router-facts-env (proj/, ups.jsonl), router-probe (proj/, logs/ with R1-R3 stream/debug/stderr and hook .jsonl logs), router-proto (common.py, gate.py, record.py, test_proto.py, test_output.txt, __pycache__), router-proto-attack (attack.py, common.py, gate.py, record.py, test_proto.py, run_attacks.py to run_attacks4.py, attack_out_1-4.txt) | prototypes, probe logs, attack output | `memory/ram.md` is only a note file; these are code and logs, so `research-notes/` (probe logs, facts) and a work folder for prototypes. Folder for code: NOT ESTABLISHED, the template has none. The session also has scratchpad /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/6a295511-.../scratchpad (8 entries, ls this turn: cm.txt, cns.out, g.sh, h2t.py, isot, l.py, ln.py, q.py) = same question |
| /var/folders/5n/ljx_sq2j0rz6pk1kjk_5rnnw0000gn/T/HANDOVER-2026-11-06-0139.md (12423 bytes) and HANDOVER-2026-11-04-FINAL.md (15554). Also in that temp folder: squire-HANDOVER-2026-11-02.md (17149) and squire-HANDOVER-2026-11-04.md (8226), named for the squire work; not verified which session wrote them | identical in size to B/memory copy of 0139; made because the handoff skills ask for a temp copy | `handoff/handoff.md` of the session. Temp copy is a duplicate by design (B/AGENTS.md "Ready to hand off" says both places); conflicts with line 97 "nothing lives only in ... temporary folders" only if it is the only copy. It is not |
| B/memory/HANDOVER-2026-11-06-0139.md (12423 bytes), HANDOVER-2026-11-06-0128.SUPERSEDED.md (10336), HANDOVER-2026-11-04-*.md, HANDOVER-2026-10-30-0534.md, LEDGER-2026-11-04.md, COMPACT-PROMPTS.md | Battery's own folder | `handoff/` (current + superseded). Open: contradiction 1 above |
| J/checks/2026-11-06-skill-router-facts (battery.md, claude-help.txt, docs.md, draft-brief*.md, env.md, earlier-work.md, probe-logging.md, probe-logs ...) | the handover names it `F` | `research-notes/` (and `verification-receipts/` for checker output); J/checks/ is the pre-workspace location named in J/CLAUDE.md ("a receipt in checks/") |
| This file: J/checks/2026-11-06-workspace-research.md | written as asked | `research-notes/` |

Not inventoried (not asked): hooks-build/, other J/checks files.

## 4. What the harness auto-loads; what breaks if moved; how to keep rules loading

Source: J/hooks-build/research/source/memory.md (saved Anthropic doc, opened).
- Auto memory: memory.md:513 "Each project gets its own memory directory at ~/.claude/projects/<project>/memory/" (path derived from the git repository); :531-533 the folder holds MEMORY.md as an index, "loaded into every session"; :547 first 200 lines or 25KB of MEMORY.md load at start of every conversation; topic files are read on demand (:539). :517 `autoMemoryDirectory` in settings.json relocates it; :527 a project-level setting is honored under the workspace-trust rule. :557 the main conversation's auto memory is not loaded into subagents (a fork inherits).
  - If the 40 files (MEMORY.md + 39 topics) are moved into agent-workspace and the folder stays empty/unset: every session loses MEMORY.md, i.e. all of his rule files listed in the MEMORY.md index (e.g. gold-standard, talk-simply). The only fixes in the doc are `autoMemoryDirectory` (a settings change = needs his approval) or copying the same text into a CLAUDE.md, which counts as new duplicated text (B/AGENTS.md "Rethink anything wasteful"). Decision belongs to Jackson. NOT ESTABLISHED: whether `autoMemoryDirectory` can point inside J/agent-workspace without breaking the doc's :513 per-project lookup (not tested).
  - This conflicts with W:2857/2912 ("not using MEMORY.md"), so Jackson must choose: relocate by setting, or leave the harness memory and keep workspace rom.md. Anthropic says (:547) MEMORY.md is the loaded file; under B/AGENTS.md line 93 that is a case to put to him quoting both.
- ~/.claude/plans/: not an instruction file. NOT ESTABLISHED in the sources I opened that Claude Code loads it into context; permission-modes.md:761 only says the session's own plan files are exempt from protected paths. Moving it breaks nothing known, but Plan mode keeps writing there unless `plansDirectory` is set.
- /private/tmp/... and /var/folders/...: loaded by nothing I found (NOT ESTABLISHED for every file; no doc says it).
- CLAUDE.md loading (memory.md:142-146): loaded from the working directory and every directory above it at launch; subdirectories' CLAUDE.md load on demand when Claude reads/writes/edits a file there. Order is filesystem root down to cwd; concatenated, not overriding (:144).
  - So J/CLAUDE.md loads for any session with cwd at or under J; B/CLAUDE.md (`@AGENTS.md`) loads for cwd in B. Squire has CLAUDE.md `@AGENTS.md` and its own copy of the Battery rules (squire AGENTS.md "Battery's rules (copied)"; reason given there: a parent folder's imports may be disabled).
  - AGENTS.md alone is read only if no CLAUDE.md exists in or above the working directory (:356-357, :368-371), hence every AGENTS.md here is imported from a CLAUDE.md.
  - `~/.claude/CLAUDE.md` loads for every project (:60); `~/.claude/rules/*.md` too (:273); that folder does not exist (SRC ls error). `.claude/rules/` loads at launch without `paths` frontmatter (:188) and supports symlinks (:254-260), external targets need approval (:258).
  - Subagents: :377 says subagents that start without project instructions start without AGENTS.md too (detail in the sub-agents doc, not opened, so exactly which subagents load which file is NOT ESTABLISHED). Fix: open https://code.claude.com/docs/en/sub-agents.md "What loads at startup" before relying on it.
  - `--add-dir` directories do not load CLAUDE.md by default (:154); set CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1 (:159).
- To make every agent get the workspace rule: put it once in a file all sessions load. Candidates, from the doc, each a Jackson decision: `~/.claude/CLAUDE.md` (user-wide), B/AGENTS.md via B/CLAUDE.md (already holds line 97 for cwd under B), and J/CLAUDE.md (cwd under J; today it has no workspace rule, grep 0 hits). Copies in Squire and any other repo need a drift test (squire has tools/test_battery_rules.py). A workspace-local CLAUDE.md in agent-workspace/ only loads when cwd is there or a file there is touched (:146).

## Gaps / next actions
- Rebuild W (python3 -I B/tools/harvest_his_words.py W) and re-grep for the 2026-11-06 quotes. 
- Ask Jackson: (a) which workspace root Battery sessions use; (b) memory: set autoMemoryDirectory or keep the harness folder; (c) plansDirectory; (d) session folder name for the router session; (e) where prototype code lives; (f) fix 10.22.26-battery-expertise to the template or leave it.
- pv-agent-init does not exist; build task is `build-pv-agent-init` (tasks/ in the old session).
