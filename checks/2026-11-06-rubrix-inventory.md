# Rubrix inventory: where it can still steer or block an agent (2026-11-06)

Read-only sweep. Nothing changed. Every item below needs Jackson's yes before any edit, delete or toggle. Evidence is from files opened this session (ˢʳᶜ) unless marked ⁱⁿᶠ.

Jackson's rule (AGENTS.md:113-115): "No rubrix rule, hook, gate, skill or pointer may be anywhere it can steer or block an agent."

## A. Live blockers (hooks wired in settings, run for real)

### A1. `~/.claude/settings.json:89` runs `rubrix/hooks/stop-verify.sh` on every Stop
- Script: `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/hooks/stop-verify.sh` (header line 3-5: "Detects banned dead-name leaks (broker / brocard) in the final assistant message").
- Line 25 greps the reply for the whole words `broker` or `brocard`. Line 28 returns `decision: block`, telling the agent to use "canonical Rubrix vocabulary (Cortex/Gauntlet/Sentinel/Senate/Archivist/Prism/Dekko/Tenet)".
- Effect: any reply that says "broker" or "brocard" gets bounced once (loop guard at lines 17-20 stops a second block). This audit's own vocabulary trips it. It also pushes the agent back toward rubrix vocabulary.
- When: every session, every project, every end of turn (main session Stop).
- Fix: delete the settings.json:87-90 entry (a settings change). Needs Jackson's yes.

### A2. `~/.claude/settings.json:85` runs `speak-style-len-backstop.sh`
- Same folder. Header 3-12: length telemetry, "Does NOT block". Prints a stderr note over 200 words.
- Effect: no block. Noise only. Still a rubrix pointer in the Stop chain.
- Fix: remove settings.json:83-86 entry. Needs Jackson's yes.

### A3. `~/.claude/settings.json:81` runs `speak-style-gate.sh`
- Header 3-19. Form check is log-only ("Bottom line:" lead, line 47 message mentions "rubrix/speak-style"). The pairing check at lines 52-56 BLOCKS any reply that has a line starting `Follow-up:` with no `fix:` anywhere in the reply.
- When: every session, every Stop. Collides with the "one block per turn" ruling in his words (see section E).
- Fix: remove settings.json:79-82 entry. Needs Jackson's yes.

### A4. `~/.claude/settings.json:124-130` PreToolUse `Write|Edit` runs `~/.claude/rubrix-gates/gauntlet-gate.sh`
- `rubrix-gates/gauntlet-gate.sh` is a symlink to `jackson-dev/rubrix/gates/gauntlet-gate.sh`; `rubrix-gates/rubrix-log.sh` likewise.
- Header lines 3-20: before an edit in the WLU repo, a plan citing "Cortex" and "AGENTS.md" must exist at `~/.claude/rubrix-gates/current-plan.md`; otherwise exit 2 (hard block) with a message sending the agent to `/rubrix-plan` and "the Senate".
- Scope: line 47-50 limits it to paths under `/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/`. Edits in jackson-richards and Battery pass. Kill switch: env `RUBRIX_OFF=1` (line 30).
- `rubrix-gates/current-plan.md` (6114 bytes, Jun 22) is an old "Rubrix Plan" for card LK 2468776793. It currently satisfies the gate, so today the gate allows WLU edits (it only blocks if that file is deleted or lacks the two words). Inert state file.
- When: on every Write or Edit call, all projects. Blocks only on WLU paths. WLU is "no more" per his 2026-11-03 words, but the folder still exists.
- Open decision: `battery-harness/memory/HANDOVER-2026-11-06-0139.md:132` lists "his rubrix Write|Edit gate vs the router" as still open for Jackson.
- Fix: remove settings.json:123-131 entry. Needs Jackson's yes. Then `rubrix-gates/` is dead and can be moved to an archive (his call).

## B. Rules files that load into agents

### B1. `~/.claude/CLAUDE.md` (user level, loaded in EVERY session, every project)
Lines that point at rubrix files or rubrix vocabulary (73 lines total in file):
- :11 NEVER GUESS rule, "Full: `.../jackson-dev/agentic/rubrix/global/config/rules/verification-and-skills.md` §never-guess"
- :12 Evidence before assertion, "Enforced by Check 9" (a rubrix stop-hook check), Full: same rubrix file
- :13 Facts only, Full: same rubrix file
- :14 Skill-first check, "log proven to `.../agentic/rubrix/global/skills/REGISTRY.md`", Full: same rubrix file
- :16 "These annotations apply to Claude's responses, not to brocard content."
- :22 Pre-mortem, Full: rubrix file
- :25 "self-applied twin of the council Auditor's QQ adversarial sweep (`agentic/rubrix/components/council/seats/auditor.md`)"
- :30 TL Authority, Full: `.../agentic/rubrix/components/broker/SKILL.md` §TL Authority (also WLU-specific; on 2026-11-02 he picked "Move to WLU (Recommended)" for WLU/rubrix-only sections, his-words line 8849)
- :39 Ask, never assume, Full: `rubrix/global/config/rules/verification-and-skills.md`
- :40 Self-describing names, example `council-reconcile-findings`, Full: rubrix file
- :41 Document every folder, "Rubrix model: `.../agentic/rubrix/global/STRUCTURE.md`"
- :42 Keep canon files lean, Full: rubrix file
- Effect: steers (not blocks). Tells every agent to follow rubrix rule files and log to a rubrix registry. Some rules (never guess, cite sources) overlap with kept Battery rules.
- Fix: edit the file (rules-file edit). Needs Jackson's yes. On 2026-11-02 he picked the option "Move to WLU (Recommended)" (his-words line 8849), so WLU/rubrix-only sections should not stay global.

### B2. Project rules files with rubrix hits
- `/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md`: 0 hits (clean).
- `.../battery-harness/CLAUDE.md`: 0 hits (only `@AGENTS.md`).
- `.../battery-harness/AGENTS.md:113-115`: "Rubrix is retired" ruling. Correct, keep.
- `.../jackson-richards/engineer-direction/CLAUDE.md`: 0 hits.
- `/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/CLAUDE.local.md`: 15 lines match "rubrix" (16 with brocard/broker/gauntlet). Rubrix reading orders, "braindump-validate hook", "broker skill (auto-triggers in WLU)", `rubrix-stop-verify.sh Check 5` (lines 7-9, 11, 17, 21-29, 37-58, 84). Loads only when cwd is inside the WLU repo. WLU `CLAUDE.md` and `AGENTS.md`: 0 hits.
- `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/CLAUDE.md` (27 hits; includes the rubrix MANIFEST at line 3 and the same canon at lines 55-100, plus line 129 "rubrix Stop hook") and `jackson-dev/instructions.md` (8 hits). Load only when cwd is inside `jackson-dev`.
- `jackson-dev/rubrix/.claude/CLAUDE.md` (8042 bytes) and `jackson-dev/rubrix/.claude/settings.local.json`: load only when cwd is inside `jackson-dev/rubrix`.
- Effect: steer agents that start in WLU or the vault. Not loaded from jackson-richards or Battery.
- Fix: rules-file edits or delete of `CLAUDE.local.md` (WLU is gone per his words). Needs Jackson's yes.

### B3. WLU `.claude/settings.local.json` (`/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/.claude/settings.local.json`)
- :115 `"outputStyle": "Rubrix Voice"`: sessions in WLU load the rubrix output style (see C2).
- :54 allow rule for `~/.claude/hooks/rubrix-rules-engine.sh`: file not present in `~/.claude/hooks/` (listed; no match), so inert.
- `.claude/settings.json` in WLU (833 bytes): notifier hooks only, no rubrix.
- Fix: edit settings.local.json. Needs Jackson's yes.

### B4. Auto-memory folders (MEMORY.md loads at session start for that project; linked files are read on demand)
- `~/.claude/projects/-Users-andre-richardson-Desktop-ajcode-pv-pros-web-lightning-ui/memory/` (46 files; 17 contain "rubrix"): `MEMORY.md`, `feedback_atomicity_default.md`, `feedback_evidence_only_no_memory_basis.md`, `feedback_explain_protocol.md`, `feedback_plain_speech_default.md`, `feedback_qq_at_all_times.md`, `feedback_rubrix_scope.md`, `feedback_precedent_first_enforcement.md`, `feedback_session_failures.md`, `project_council_seat_design.md`, `project_planview_capabilities_onboarding.md`, `project_brocard_broker.md`, `project_pending_execution.md`, `user_audhd_learning_profile.md`, `user_name_preference.md`, `project_rfcs_pending_council.md`, `session_resume_prompt.md`. Its MEMORY.md index has e.g. line 8 (brocard + broker, "Phase 2 hooks deferred until rubrix stands up"), line 12 ("Rubrix scope - no code writing"), line 16 (profile that "governs all rubrix formatting decisions").
- `~/.claude/projects/-Users-andre-richardson-Desktop-ajcode-obsidian-jackson-dev/memory/` (6 files; 5 contain "rubrix"): `MEMORY.md`, `feedback_component_logs.md`, `feedback_locked_council_seat_names.md`, `feedback_read_canon_before_asking.md`, `project_rubrix_sole_user.md`.
- When: the MEMORY.md index loads into every session started with cwd in the WLU repo (first folder) or in `jackson-dev` (second); linked files load when an agent follows an index entry. Not loaded from jackson-richards or Battery. Steers (e.g. "my todos = rubrix domain only", "read canon before asking"); does not block.
- Fix: edit or archive those memory folders (Jackson's yes). Same class as B2. The jackson-richards memory (`MEMORY.md:8`, `rubrix-deprecated-for-battery.md`) says rubrix is retired and is fine.

## C. Skills, commands, styles

### C1. Four user-level slash commands in `~/.claude/commands/` (all symlinks into the vault; these are the four in his session skill list)
- `rubrix-plan.md` -> `jackson-dev/rubrix/commands/rubrix-plan.md`. Tells the agent to write a plan citing Cortex and AGENTS.md into `~/.claude/rubrix-gates/current-plan.md` before editing WLU code. Feeds the A4 gate. "Call the Senate" if unsure. Runs only when invoked (by Jackson or by the model reading the description).
- `brocard-capture-rule.md` -> `agentic/rubrix/global/commands/`. Captures a standing rule into rubrix `standing-rules.json` via a regex, council review, append script (8-step flow). Runs only when invoked. Writes into the vault.
- `broker-worklog-status.md` -> same folder. Runs `agentic/rubrix/global/skills/broker-worklog-status/status.sh` and presents "rubrix worklog" status. Runs only when invoked.
- `init-card.md` -> same folder. Runs `agentic/rubrix/global/scripts/init-card.py` to create a WLU "card workspace" (YYYY-MM-DD-task-LK#). Not named rubrix but lives in the rubrix tree and is WLU-only.
- Effect: all four appear in the skill list of every session (a description-level pointer). Not blocking.
- Fix: delete the 4 symlinks (deletion; client yes) or move them out of `~/.claude/commands/`.

### C2. Output style `~/.claude/output-styles/rubrix-voice.md`
- Symlink to `jackson-dev/rubrix/prism/rubrix-voice.md`. "Concise, direct, bullet-first voice for Rubrix work".
- Active only if selected. Global setting `outputStyle` is "Jackson Voice" (settings.json:181), and `jackson-voice.md` has no rubrix hits. WLU project overrides to Rubrix Voice (B3).
- Fix: remove symlink; fix B3. Needs Jackson's yes.

### C3. Dangling skill symlinks in `~/.claude/skills/` (point at `.../agentic/wlu/rubrix/...`, folder missing)
- Broken (verified by `find -xtype l`): `broker`, `eval-audit`, `eval-driven-dev`, `llm-obs-trace-rca`, `phoenix-evals`, `post-mortems-retrospectives`, `postmortem-writing`, `research-synthesize`, `self-improving-agent`. (`caveman-compress` is also broken but not rubrix.)
- Effect: none today (nothing to load). If someone recreates `agentic/wlu/rubrix/`, they come alive. Clutter.
- Fix: delete the 9 symlinks (deletion; client yes).
- No rubrix text in any live skill under `~/.claude/skills`, `~/.claude/agents` or the Battery `.claude/skills|agents` (grep -R, symlinks followed).

### C4. Rubrix skills inside the tree (not wired, not discoverable by Claude Code)
- `.../agentic/rubrix/global/skills/` holds `brocard-capture-rule` (SKILL.md, append-rule.py, self-check.sh), `broker-worklog-status` (status.sh), `council-*`, `pre-edit-gate`, etc. They load only if a command or pointer sends an agent there.

## D. Inert or low risk

- `~/.claude/hooks/stop-verify.sh`, `sentinel-vv.sh`, `speak-style-vv-inject.sh`: symlinks to the same scripts in `jackson-dev/rubrix/hooks/` (verified with ls -la, not copies). `~/.claude/hooks/stop-verify.sh` is the same file settings.json:89 runs by its vault path; the other two are not referenced in settings.json, so they are inert. `~/.claude/hooks/stop-verify.sh` header still says "Detects banned dead-name leaks (broker / brocard)".
- `~/.claude/rubrix-hooks-dump.md` (161908 bytes) and `~/.claude/settings.json.*.bak` (many, up to 62 KB): old dumps. Inert unless read.
- `~/.claude/plugins` (all hooks.json) and `Library/Application Support/Claude/local-agent-mode-sessions`: 0 rubrix in any hooks.json, settings, or CLAUDE.md. Only session audit/transcript logs mention the word. Clean.
- More inert mentions (not auto-loaded): `~/.claude/plans/*.md` (6 of 12 files contain rubrix), `~/.claude/context-mode/sessions/{17e3088b990bfc69,6bb3acc491873c72}-events.md`, `~/.claude/backups/2026-10-22-reset/{CLAUDE.md,settings.json}`, `~/.claude/backups/.claude.json.backup.*`, `jackson-richards/.claude/handoffs/predecessor-context-6356eff2-2026-11-04.md`, `battery-harness/.enola/facts.jsonl` (derived data, 2 hits), `jackson-richards/memory/squire-work-order.md:17`. They steer only if an agent is told to read them.
- `~/.claude.json`: 6 mentions (project history entries at lines 2007, 2090, 2213, 2428, and usage counter `rubrix-plan` at 2737). History, not rules.
- `~/.zshrc:147`: comment `# rubrix` above `alias letta-start=...`. Not loaded by agents.
- `~/.claude/contract-enforcement.md`, `quality-over-speed.md`, `RTK.md`: 0 rubrix hits; `CLAUDE.md` has no `@` imports to them (grep).
- Auto-memory `MEMORY.md:8` and `rubrix-deprecated-for-battery.md`, `team-is-kitt.md:15,17`: say rubrix is retired. They loaded into sessions and point the right way. Keep.
- Battery docs/handovers/specs mentioning rubrix (e.g. `memory/HANDOVER-2026-11-06-0139.md`, `docs/specs/2026-11-06-skill-router/spec.md`): historical, not loaded by default.
- The rubrix tree's own hooks folders (`jackson-dev/agentic/rubrix/global/hooks/`: 30+ scripts such as `rubrix-rules-engine.sh`, `rubrix-stop-verify.sh`, `pre-edit` gates; and `jackson-dev/rubrix/hooks/` with 8 scripts) are wired only by the three settings entries in A, plus nothing else I found. ⁱⁿᶠ: I did not open every script.

## E. The rubrix tree itself (`/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/`)

- `jackson-dev/rubrix/` (git repo): `.claude/`, `commands/` (rubrix-plan), `deprecated/` (an old WLU settings backup), `docs/`, `evals/`, `gates/` (gauntlet-gate.sh, rubrix-log.sh), `hooks/`, `logs/`, `prism/` (rubrix-voice.md), `specs/`.
- `jackson-dev/agentic/rubrix/`: `components/` (brocard, broker, council), `docs/`, `global/` (MANIFEST.md, README.md, STRUCTURE.md, commands, config, hooks, protocols, scripts, skills, standing-rules.json, gate-debt.json), `log/`, `planview/`, `session-memory/`.
- What loads from it today: the 3 hook scripts in A, the 4 commands in C1, rubrix-voice style (C2, WLU only), and every `Full: ...` pointer in B1 (only read if an agent obeys the pointer). `jackson-dev/agentic/wlu/` does not exist (causes C3).
- Fix: after A, B1, C1, C2 are redirected, the tree has no live inbound path. Archiving it is his call.

## F. His words on rubrix (`.../squire-dashboard/sq-private/notes/his-words-all.md`)

Entry dates come from the nearest `## YYYY-MM-DDThh:mm` heading above each line.

- Line 2841 (2026-10-08T04:22): "make another note: this is serving as a reset to claude code to do things the right way from scratch which means rubrix needs to be disabled and scraped for parts later"
- Line 3633 (2026-10-22T05:01): "rubrix will be deprecated in favor of battery. Don't you think you're getting ahead of yourself? ..."
- Line 8692 (2026-11-02T12:22): "idu. fyi rubrix is to be shuttered. Battery is the ew system harness"
- Line 8849 (2026-11-02T13:41): the assistant asked "About 63% of your global file (~/.claude/CLAUDE.md) is WLU/rubrix-only ... What should happen to those sections?". His words are only the option he picked, "Move to WLU (Recommended)": a choice among assistant options, not a free-text ruling
- Line 9692 (2026-11-03T07:56): "Web Lightning is no more. My team is now Kit. ... We can extract useful information, but we're not utilizing rubrix going forward."
- Related (rubrix hooks, not deprecation): line 2402 (2026-09-24T17:25): he asked for "additions only", "I do not want double firing hooks for one thing", "one goes off that's enough". Line 2407 (2026-09-24T17:27) holds only "Reading is right; the drafter tables the mechanisms" (a confirmation), with no hook wording. Line 2281 (2026-09-24T13:23): answered that "your own rubrix hooks were demoted to log-only" (assistant text, and his answer "Block once on hard facts only, log the rest"). Line 2330 (2026-09-24T15:03): choices about editing rubrix scripts and the sentinel word list. Line 2446 (2026-09-25T15:01): dismissed the question on rubrix + guard both blocking.
- The "rubrics should not be anywhere in which an agent can be thwarted by its deprecated directives. I've stated this before." quote is in `battery-harness/AGENTS.md:115` (dated 2026-11-06). It is not in his-words-all.md (file ends 2026-11-06T01:41; grep found no "rubrics" match). ⁱⁿᶠ: it likely came after that harvest. Fix: re-run `tools/harvest_his_words.py` if the quote must appear in the notes.
- Line 9725 is an assistant quote, not his words, so it is not a ruling.

## Ranked list (most blocking first)

1. `~/.claude/settings.json:87-90` Stop hook `stop-verify.sh`: hard-blocks any reply containing the whole words "broker" or "brocard", every session. Fix: remove entry. Needs yes.
2. `~/.claude/settings.json:79-82` Stop hook `speak-style-gate.sh`: hard-blocks a reply with "Follow-up:" and no "fix:". Fix: remove entry. Needs yes.
3. `~/.claude/settings.json:123-131` PreToolUse Write|Edit `gauntlet-gate.sh` (+ `rubrix-gates/`): exit-2 block on WLU path edits without a Cortex/AGENTS.md plan; currently allowed by a stale plan file. Fix: remove entry. Needs yes.
4. `~/.claude/CLAUDE.md` lines 11-14, 16, 22, 25, 30, 39-42: every-session rules pointing at rubrix files, a rubrix registry and the rubrix stop-hook "Check 9". Fix: rules-file edit (move WLU/rubrix parts out). Needs yes.
5. `~/.claude/commands/` four symlinks (`rubrix-plan`, `brocard-capture-rule`, `broker-worklog-status`, `init-card`): listed in every session, steer when invoked (rubrix-plan feeds the gate). Fix: remove symlinks. Needs yes.
6. Auto-memory for the WLU and jackson-dev projects (B4; 17 + 5 rubrix files; MEMORY.md loads at session start when cwd is in either): rubrix rules and scope steering. Fix: edit or archive. Needs yes.
7. `jackson-dev/CLAUDE.md`, `jackson-dev/instructions.md`, `jackson-dev/rubrix/.claude/CLAUDE.md`: steer agents started in the vault. Fix: edit or archive. Needs yes.
8. WLU `CLAUDE.local.md` (15 rubrix lines) and WLU `.claude/settings.local.json:115` ("Rubrix Voice"): steer agents started in the WLU repo. Fix: edit or delete. Needs yes.
9. `~/.claude/settings.json:83-86` Stop hook `speak-style-len-backstop.sh`: log-only, no block. Fix: remove entry. Needs yes.
10. `~/.claude/output-styles/rubrix-voice.md` symlink: inactive globally, active in WLU. Fix: remove symlink. Needs yes.
11. Nine dangling skill symlinks in `~/.claude/skills/` (`broker`, `eval-audit`, `eval-driven-dev`, `llm-obs-trace-rca`, `phoenix-evals`, `post-mortems-retrospectives`, `postmortem-writing`, `research-synthesize`, `self-improving-agent`): load nothing now. Fix: delete symlinks. Needs yes.
12. Inert leftovers: `~/.claude/hooks/{stop-verify,sentinel-vv,speak-style-vv-inject}.sh`, `~/.claude/rubrix-hooks-dump.md`, `~/.claude/settings.json*.bak`, `~/.zshrc:147` comment. Fix: archive when convenient. Needs yes.

Clean (no rubrix): plugin hooks.json files, Cowork `local-agent-mode-sessions` configs, `~/.claude/agents`, Battery `.claude/` skills and agents, `jackson-richards/CLAUDE.md`, Battery `CLAUDE.md`.
