# Instruction load audit, 2026-11-04

Session start folder: `Documents/jackson-richards`. Every number below was produced by a command run on 2026-11-04 (commands shown in the "How measured" section). Rule counting definitions: **bullet/numbered lines** by `grep -cE '^[[:space:]]*([-*]|[0-9]+\.)[[:space:]]'`; for AGENTS.md, **`###` sections after "## Rules for the agent"**; for memory, **one rule per file** (each file is one feedback/project note). Prose rule lines that are not bullets are added where noted.

## 1. Table per source

| Source | Words | Lines | Rules | Loads into helper agents? (source) |
|---|---|---|---|---|
| `~/.claude/CLAUDE.md` | 938 | 73 | 45 bullets + 1 prose line (L71) = 46 | YES, except built-in Explore and Plan. code.claude.com/docs/en/sub-agents: "Other built-in and custom subagents load both, unless you set `omitClaudeMd`" |
| `Documents/jackson-richards/CLAUDE.md` | 311 | 23 | 12 bullets + 1 prose line (L3) = 13 | YES, same doc quote (project CLAUDE.md is in "every level of the CLAUDE.md hierarchy") |
| `battery-harness/CLAUDE.md` | 1 | 1 | 0 (one line: `@AGENTS.md` import) | Loads on demand when a file under battery-harness is read (memory doc: "Files in subdirectories load on demand"). Helper rule: same hierarchy as main; whether a helper's own reads trigger it is UNKNOWN |
| `battery-harness/AGENTS.md` | 2324 | 87 | 17 rule sections (+4 pointer sections) | Same as above (via the import) |
| `MEMORY.md` (index) | 671 | 37 | 0 own rules; 35 pointer entries; 5064 bytes (limit 200 lines / 25KB) | NO. sub-agents doc: "the main conversation's auto memory isn't loaded" |
| 35 memory files (sum) | 7255 | 537 | 35 files; 32 inner bullets | NO (same quote). Individual files are read only if the agent opens them |
| `output-styles/jackson-voice.md` | 552 | 49 | 15 bullets + 5 prose rules (L12, L43, L45, L46, L48) = 20 | NO. sub-agents doc: "your output style doesn't shape its responses, except in a fork" |
| Rubrix rules file named by global CLAUDE.md (`Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/global/config/rules/verification-and-skills.md`) | 2785 | 89 | not counted (file is linked, not imported; loads only if Read) | NO unless read |

Totals (loaded at session start: global + project + style + MEMORY.md index): words 2472, lines 182.
Totals (everything measured, all rows above except the Rubrix file): words 12052, lines 807.
Total rules (global 46 + project 13 + style 20 + AGENTS 17 + memory 35) = 131.

Other facts: the memory docs say project CLAUDE.md "target under 200 lines" (global 73, project 23: both under). The battery-harness folder's own `.claude/settings.local.json` sets `claudeMdExcludes` for `Documents/jackson-richards/CLAUDE.md`, so a session started inside battery-harness drops the project CLAUDE.md; a session started in Documents/jackson-richards (this one) is not affected (whether nested settings are read from a parent launch is UNKNOWN).

## 2. Hooks (from `.claude/settings.json`; no hooks in `Documents/jackson-richards/.claude/settings.local.json` or `battery-harness/.claude/settings.local.json`; the 3 enabled plugins have 0 hooks.json files)

| Event | Hook | Injects text into the model? | What it does | Rule it backs |
|---|---|---|---|---|
| Stop | claude-notifier-on-stop.js | No | desktop notification | none |
| Stop | rubrix/hooks/speak-style-gate.sh | No | LOG-only for missing "Bottom line:" lead; BLOCKS only a reply with a "Follow-up:" line and no "Fix:" | global CLAUDE.md L62-67 "Doubts must include fixes", but only if the reply uses the literal word "Follow-up:" (no loaded file asks for that word) |
| Stop | rubrix/hooks/speak-style-len-backstop.sh | No | LOG-only, 200-word soft cap | none in loaded files |
| Stop | rubrix/hooks/stop-verify.sh | No | BLOCKS replies containing the words "broker" or "brocard" | none in loaded files (Rubrix vocabulary) |
| Stop | battery-harness/tools/check_commands_run.py | No | BLOCKS a reply whose shell blocks were not run first, in order; slash-commands in shell blocks; undo blocks | AGENTS.md L79 "Check it before you say it" (the command part only) |
| PermissionRequest | claude-notifier-on-permission.js | No | notification | none |
| PreToolUse (AskUserQuestion) | claude-notifier-on-question.js | No | notification | none |
| PreToolUse (Write\|Edit) | rubrix-gates/gauntlet-gate.sh | No (stderr on block) | BLOCKS edits under the WLU repo without a plan citing Cortex and AGENTS.md | none in loaded files (Rubrix/WLU) |
| UserPromptSubmit | claude-notifier-on-prompt.js | No | notification | none |
| SubagentStop | claude-notifier-on-subagent-stop.js | No | notification | none |
| SessionStart | .claude-manager/session-start-tap.js | UNKNOWN (minified; grep for additionalContext/hookSpecificOutput/systemMessage found nothing) | unknown | none |

Hook count: 11 commands across 6 events (Stop, PermissionRequest, PreToolUse, UserPromptSubmit, SubagentStop, SessionStart). Settings hooks apply inside helpers (sub-agents doc: "Hooks from settings files... all apply inside subagents").

## 3. Skills

| Source | Count | Command |
|---|---|---|
| `~/.claude/skills` dirs | 71 (59 symlinks; 60 have SKILL.md) | `ls ~/.claude/skills, count lines` |
| `Documents/jackson-richards/.claude/skills` | 2 | deep-learn, claims-verification |
| `battery-harness/.claude/skills` dirs with SKILL.md | 33 | project skills of that folder only |
| Enabled plugins in settings.json (frontend-design, figma, reasoning-services) SKILL.md files | 45 (1 + 32 + 12) | `find <plugin cache> -name SKILL.md` |

Mismatch: the skill list shown at this session's start holds many more entries (agentic-council, 10x-Team, supermatt, ultrapowers-dev and others) than the 3 enabled plugins explain. Their source is UNKNOWN to these commands; the list is not reproducible from `settings.json`. Helpers: "without it, the subagent can still discover and invoke project, user, and plugin skills through the Skill tool" (sub-agents doc). Whether a helper gets the same skill-name list in its prompt is UNKNOWN.

## 4. Duplicates (same rule in 2+ places)

Method: read every file in full, then `grep -n` the key phrase per cluster. 19 clusters.

| # | Rule | Where (path:line) |
|---|---|---|
| 1 | Never guess / ask before building | global `CLAUDE.md`:11, :26, :39 (three times in one file); AGENTS.md:37-39; memory `ask-before-building.md`, `no-guesses-ever.md`, `read-everything-before-replying.md`; MEMORY.md:3, :18, :28 |
| 2 | Verify and cite every claim | global:12, :15, :16; project `CLAUDE.md`:8-10; AGENTS.md:21-23 and :77-79; memory `sources-only-no-training-data.md`, `work-from-the-record.md` |
| 3 | Label scheme ˢʳᶜ / ⁱⁿᶠ | global:16; project:8 |
| 4 | Plain, non-technical words | project:11, :20; style:7, :43, :45; AGENTS.md:29-31; memory `talk-simply.md`:11 |
| 5 | Terse, no filler | project:19; style:43; memory `talk-simply.md`:17 |
| 6 | Layman first, then expand, anchor to code | project:20; style:45 |
| 7 | Junior to senior, challenge directly | project:21; style:46 |
| 8 | Fail closed | project:14; AGENTS.md:73-75; memory `fail-closed-means-tell-jackson.md` |
| 9 | Helpers on Sonnet or Haiku with model and effort | AGENTS.md:49-51; memory `helpers-sonnet-or-haiku.md`; `orchestrate-dont-do-hard-work.md`:18; `gold-standard.md` point 2 |
| 10 | Git writes need Jackson's yes | AGENTS.md:53-55; memory `git-writes-need-jacksons-yes.md` |
| 11 | Plans pass in 3 drafts | AGENTS.md:57-59; memory `plans-three-drafts-max.md` |
| 12 | Never the client, mark "(mine)" | AGENTS.md:61-63; memory `never-the-client.md` |
| 13 | Work from the record | AGENTS.md:65-67; memory `work-from-the-record.md` |
| 14 | Tests prove Jackson's asks | AGENTS.md:45-47; memory `tests-prove-jacksons-asks.md` |
| 15 | Never water down the request | AGENTS.md:33-35; memory `optimize-time-never-dilutes-quality.md`, `adversarial-collaborator.md`:13 |
| 16 | Read in full before acting | global:35, :46; project:3; memory `read-everything-before-replying.md` |
| 17 | Position first, no praise or validation | style:12, :16; memory `talk-simply.md`:11 ("No \"you're right\"") |
| 18 | Same Rubrix rules-file path repeated | global:11, 12, 13, 14, 22, 39, 40, 41, 42 (9 lines point to `verification-and-skills.md`; `grep -o 'jackson-dev/agentic/rubrix' | wc -l` = 11 occurrences) |
| 19 | AGENTS.md "Verify before presenting" vs "Check it before you say it" | AGENTS.md:21-23 and :77-79 (same file) |

Also: MEMORY.md repeats the `description:` line of each of its 35 files (35 pointer entries = duplicated text). 11 memory files say they are "written into" or canon in AGENTS.md (list from `grep -l 'AGENTS.md' memory/*.md`): `adversarial-collaborator, alias-only-tracked-files, figma-skills-first, fail-closed-means-tell-jackson, git-writes-need-jacksons-yes, helpers-sonnet-or-haiku, never-the-client, plans-three-drafts-max, talk-simply, work-from-the-record, tests-prove-jacksons-asks`. Memory is not loaded into helpers but AGENTS.md is, so the memory copy only costs the main session.

**Duplicate total: 19 clusters (+ 35 index lines, + 11 memory-vs-AGENTS.md pairs).**

## 5. Contradictions (exact quotes)

Searched for the examples you named: "ask in batches" (grep -i batch): not found as an instruction; only `interview-format.md`:13 argues against batches. "Don't flag junior thinking": not found; project:21 and style:46 agree. The ones below were found.

| # | Rule A | Rule B | Type |
|---|---|---|---|
| C1 | AGENTS.md:87: "Write each as a real question, with short answer choices and a suggested default" | `no-guesses-ever.md`:14: "no \"My guess\", no \"my pick\", no recommendation unless it is itself a sourced fact". Also `never-the-client.md`:8: "Defaults in a question are suggestions he can overrule, never settled." | direct |
| C2 | style:34: "Every 4th response, run an explicit audit of your recent responses against the rules above and report any violations." and style:12: "show how you intend to mitigate the mistakes" | `fix-dont-report-mistakes.md`:12: "no lists of my mistakes, no root-cause confessions" | direct |
| C3 | style:15: "Give confidence (low/medium/high) and what would change your mind." | `interview-format.md`:18: "no hypothesis, confidence guess, or recommendation unless it is a sourced fact" and `no-guesses-ever.md`:14 | direct |
| C4 | `helpers-sonnet-or-haiku.md`:11: "Opus or stronger only after asking Jackson and getting a yes." (also AGENTS.md:51) | `orchestrate-dont-do-hard-work.md`:18: "opus/high only for adversarial verification where a wrong verdict costs him" (no ask step) | direct |
| C5 | global:30: "TL (`rbaumgardner93`) is the final word on WLU code standards" (and global:11-14, :22, :39-42 Rubrix pointers) | `team-is-kitt.md`:17: "don't build on WLU or Rubrix rules"; `rubrix-deprecated-for-battery.md`:13: "don't move or extend rubrix rules into new homes" | direct |
| C6 | AGENTS.md:75: "it never stops the agent from reaching him" and `fail-closed-means-tell-jackson.md`:12: "Never design a check or hook that stops the agent from" reaching him | settings.json Stop hook `check_commands_run.py, then on failure printf '{"decision":"block",...}'` (script docstring: "Refuse to let the agent finish a reply"), plus `stop-verify.sh`, `speak-style-gate.sh`, `gauntlet-gate.sh` that also block | rule vs installed hook |
| C7 | global:37: "Ambiguous problem: state interpretations before choosing." (and global:26 "state your scope interpretation in one sentence") | AGENTS.md:39: "Drawing several guesses is not a substitute for asking."; `ask-before-building.md`:12 same for "readings" | tension |
| C8 | AGENTS.md:85-87: "End every message with a section titled \"Questions for you\"" (even "No questions.") | `talk-simply.md`:17: "Default length is the fewest words that carry the decision"; project:19: "no filler, no preamble" | tension |
| C9 | project:7: "\"wait\" or \"check\" request: use the `deep-learn` skill" | project:23: "\"check\" means an independent audit with a receipt" (two different actions for "check") | tension |
| C10 | global:15-16 and project:8 require ˢʳᶜ / ⁱⁿᶠ superscript labels on every claim | `talk-simply.md`:15: "i dont speak in numerals and codes so dont speak to me with them" | tension (possible; the labels are marks, not numerals; ask Jackson) |

**Contradiction total: 10 (6 direct, 4 tension).**

## 6. Enforced by hook versus reminder-only

Rule units = 131 (section 1). A rule counts as enforced only if a hook in `settings.json` blocks on it; log-only telemetry does not count.

| Class | Count | Which |
|---|---|---|
| Enforced (blocks), partly | 2 | AGENTS.md "Check it before you say it" (only the run-the-commands part, by `check_commands_run.py`); global "Doubts must include fixes" (only when the reply writes the literal "Follow-up:", by `speak-style-gate.sh`; no loaded file tells the model to use that word, so it rarely fires) |
| Log-only telemetry (not enforcement) | 2 hooks | `speak-style-len-backstop.sh` (200-word cap), form check inside `speak-style-gate.sh` ("Bottom line:" lead). No loaded file states either rule |
| Hooks that enforce rules not in any loaded file | 2 | `stop-verify.sh` (bans "broker"/"brocard"), `gauntlet-gate.sh` (WLU plan before edit); both Rubrix |
| Notification-only hooks | 5 | notifier x5 (stop, permission, question, prompt, subagent-stop) |
| Unknown | 1 | `session-start-tap.js` |
| **Reminder-only rules** | **129** of 131 | everything else |

Note: AGENTS.md:75 says `check_named_skills.py` "is not a hook" (by Jackson's request), so the "fail closed" skill check is by hand: reminder-only.

## 7. Stale content

| # | Item | Evidence |
|---|---|---|
| S1 | Global CLAUDE.md is built on Rubrix, which memory says is deprecated | 11 lines mention rubrix (`grep -c rubrix .claude/CLAUDE.md`): L11, 12, 13, 14, 22, 25, 30, 39, 40, 41, 42 (11 lines); path target still exists (2785 words) |
| S2 | WLU / TL authority | global:30; `team-is-kitt.md`:3 "Web Lightning (WLU) is gone"; 5 lines in settings.json permissions name web-lightning-ui / wlu / localkanban |
| S3 | 4 of 11 hook commands are Rubrix (3 Stop scripts, 1 PreToolUse gate) | settings.json hooks block |
| S4 | "Andre" naming | `user-name-jackson.md`: "Use Jackson in replies and in new or living rule files." Capital "Andre" appears 57 times in 16 memory files, plus 8 times in MEMORY.md (living index). Global CLAUDE.md "andre" hits (9) are only path names |
| S5 | Broken pointers in AGENTS.md:13 | `battery-harness/GLOSSARY.md` does not exist; `docs/adr/` does not exist (`ls`) |
| S6 | Dangling memory links | `[[andre-learning-profile]]`, `[[deep-learn-guard-status]]` (in `read-everything-before-replying.md`:21) have no file |
| S7 | Memory rules already superseded but kept | `interview-format.md` keeps the hypothesis/confidence/recommendation instructions (:15) with an override at :18 appended; two rules a reader must reconcile |
| S8 | `squire-work-order.md`:16 says the plan "still says `web/`" | plan file exists; content not re-checked here: UNKNOWN |
| S9 | Backup clutter | 12 `settings.json.*` backups in `~/.claude` (`ls .claude/settings.json.* | wc -l`) |
| S10 | Skill list at session start is larger than the enabled plugins explain | section 3 |

## 8. How measured (all run 2026-11-04)

```
wc -lw <file>                                            # words, lines per source
grep -cE '^[[:space:]]*([-*]|[0-9]+\.)[[:space:]]' <file> # bullet/numbered rules
sed -n '/^## Rules for the agent/,$p' AGENTS.md | grep -c '^### '   # = 17
grep -c '^- \[' memory/MEMORY.md                         # = 35 entries
ls memory/*.md | grep -vc MEMORY.md                      # = 35 files
ls ~/.claude/skills | wc -l ; find ~/.claude/skills -maxdepth 1 -type l | wc -l
find <plugin cache dir> -name SKILL.md | wc -l
python3 (json) over ~/.claude/settings.json hooks        # = 11 commands, 6 events
grep -n / sed -n <line>p <file>                          # every path:line and quote above
ls <path>                                                # existence checks (S5, S6, S8)
WebFetch code.claude.com/docs/en/sub-agents and /memory  # helper-loading statements
```
The generator that produced sections 1-3 is `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/93693643-3fe7-451d-b335-c09587c39f4a/scratchpad/gen.sh`.

Not established: hook output of `session-start-tap.js`; origin of the extra skills in the session list; whether a helper's prompt carries the skill-name list; whether nested `claudeMdExcludes` applies from a parent launch.
