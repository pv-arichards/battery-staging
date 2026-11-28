# Check receipt: config-reset drafts

- Date: 2026-10-22
- Auditor: independent subagent (read-only except this file). Fail closed.
- Result: **8 PASS / 5 FAIL** (13 checks: 1, 2a-c, 3a-g, 4, 5). The drafts are NOT ready to apply.

## Inputs read (all read in full)
- Drafts in `drafts/2026-10-22-config-reset/`: `README.md` (59 lines), `global-CLAUDE.md` (45), `output-style-jackson.md` (44), `settings.json.draft` (171), `wlu-CLAUDE.local.md` (31)
- Backups in `~/.claude/backups/2026-10-22-reset/`: `CLAUDE.md` (177), `RTK.md` (29), `contract-enforcement.md` (20), `quality-over-speed.md` (53), `settings.json` (196). `cmp` against the live `~/.claude/` files: all 5 identical.
- `rubrix/specs/speak-style.md` (65), `~/.claude/output-styles/rubrix-voice.md` (23, symlink to `rubrix/prism/rubrix-voice.md`), `jackson-richards/CLAUDE.md` (27)
- Hooks: `rubrix/hooks/speak-style-gate.sh` (58), `stop-verify.sh` (29), `speak-style-len-backstop.sh` (27), `speak-style-inject.sh` (11), `speak-style-prompt.sh` (15), `~/.claude/rubrix-gates/gauntlet-gate.sh` (83)
- Supporting reads: WLU `CLAUDE.md` (1 line: `@AGENTS.md`), WLU `.git/info/exclude`, `.claude/skills/deep-learn/SKILL.md` lines 1-100, `agentic/rubrix/global/config/rules/verification-and-skills.md` (grepped and read lines 30-60), `~/.gemini/GEMINI.md` (grepped line 14), `hooks-build/research/source/hooks.md` and `hooks-guide.md` (grepped)
- Docs fetched this session: code.claude.com/docs/en/memory, /output-styles, /best-practices, /settings

## Check 1: Coverage. FAIL
Most rules are carried over or listed as dropped. The rules below are in neither a draft nor the README table. The README rows that claim them say "compressed" or point to a section that does not hold them.

| Lost rule | Source |
|---|---|
| "never use `develop`", "always run the 10-step Failure Remediation Protocol on a fail", "never orphan a file" (concrete standing rules listed as examples) | backup CLAUDE.md:56 |
| "No inference sold as fact. No guess sold as estimate. No window-context fraction sold as the whole truth." | CLAUDE.md:48 |
| "If stance changes, name new evidence." | CLAUDE.md:49 |
| "Verify shapes, props, types, store APIs before answering." (README row 39 lists only "read before edit") | CLAUDE.md:86 |
| "Correction from user: adapt immediately. Do not repeat rejected suggestion." | CLAUDE.md:111 |
| Don't use "imagine you're new" / "in plain English" framing; treat him as a technical peer | CLAUDE.md:115-116 |
| "If a checklist exists for the task, every item must be checked off" | CLAUDE.md:99 |
| Mark skipped or shallow sections `[NV]` inline | CLAUDE.md:102 |
| Never conclude "no handoff exists" without searching `handoffs/`; a handoff is a snapshot, not a transcript; `.remember/` is secondary | CLAUDE.md:29-30 |
| Prune active-card items once they have a home; deferred item = tracked-open | CLAUDE.md:23, 69 |
| Don't start new work while old items are unresolved unless Jackson defers. The draft only says "surface" (global:27) | CLAUDE.md:68 |
| Review Mode: visual/functional parity, type quality, legacy carryover, modernization, "review as if authored by another engineer, skeptical" ("compressed" at README:45 does not say which were cut) | CLAUDE.md:150-153 |
| "User instructions beat skill guidance" | CLAUDE.md:165 |
| Multi-file vault receipt as a table | CLAUDE.md:38 |
| Full read required when the file is the source for content being migrated, deleted or replaced; default is full read; a targeted read needs a stated reason | quality-over-speed.md:44, 52-53 |
| Pressure signals beyond "short reply": prior approval, repetitive task, many tool calls, long response, low context | quality-over-speed.md:3, 8-11 |
| Never print the label "SOFTER_ALTERNATIVE" | speak-style.md:54-57 |
| "Prefer one example and one cited mechanism over a full chain" | speak-style.md:62 |
| Follow-up filter: report anything that could change Jackson's decision or the result | speak-style.md:41-42 |

Carried correctly (sample): code beats docs (global:16), never guess (global:9), [VV]/[NV] (global:11), doubts with fixes (global:12), symptom vs cause (global:14), pre-mortem (global:26), precedent and 2+ options (global:30-31), TL authority (wlu:15-16), testing (wlu:23-26), session continuity core (wlu:29-31), protected files (wlu:20, matches GEMINI.md:14).

## Check 2: README accuracy

### 2a. "Dropped because ..." reasons. FAIL
- README:27 "files are concatenated and neither overrides". PASS. memory doc: "All discovered files are concatenated into context rather than overriding each other."
- README:34 skills load automatically. PASS. best-practices: "Claude applies them automatically when relevant"; memory doc: skills "only load when you invoke them or when Claude determines they're relevant to your prompt."
- README:44 backtick rule served `rubrix-stop-verify.sh` Check 5, which is gone. PASS. `grep rubrix-stop-verify` in the backup settings.json gives exit 1, and no such file is in either hooks dir.
- README:48 "name the old wrong answer" conflicts with speak-style. PASS. speak-style.md:30 "No 'you're right' / 'you're correct' / restating my mistake."
- README:40 naming, folder and lean rules are still in `verification-and-skills.md`. PASS. Lines 35, 42, 45.
- **README:50 "the RTK hook rewrites commands automatically". FAIL.** `rtk init --show` prints `[--] Hook: not found` and `[warn] settings.json: exists but RTK hook not configured`. No `rtk` string is in the backup settings, the draft settings, or any project settings. Dropping RTK.md is still defensible, but the stated reason is false.

### 2b. Listed settings changes vs actual diff. PASS
`diff backup/settings.json settings.json.draft` shows exactly 4 changes: (1) PostToolUse `handoff-touch.sh` removed (path MISSING on disk); (2) UserPromptSubmit `speak-style-inject.sh` and `speak-style-prompt.sh` removed; (3) SessionStart node path changed from fnm to `/opt/homebrew/bin/node`; (4) `"outputStyle": "Jackson"` added. These match README:18-21. Nothing else differs.

### 2c. JSON validity, hook paths, node. PASS
- `python3 -m json.tool settings.json.draft` returns VALID.
- All 12 paths in the draft exist and are executable: 5 notifier `.js` files, `speak-style-gate.sh`, `speak-style-len-backstop.sh`, `stop-verify.sh`, `gauntlet-gate.sh`, `session-start-tap.js`, `cognee-statusline.sh`, `/opt/homebrew/bin/node`.
- `/opt/homebrew/bin/node --version` returns `v25.9.0`, exit 0.
- Note: the notifier hooks call bare `node`, which depends on PATH (`which node` returns an fnm multishell path). This was already true before the drafts. Optional fix: use `/opt/homebrew/bin/node` for them too.

## Check 3: Doc conformance

### 3a. global-CLAUDE.md under 200 lines. PASS
45 lines (36 non-blank). memory doc: "target under 200 lines per CLAUDE.md file."

### 3b. Instructions concrete and verifiable. PASS (with notes)
Most lines can be tested, e.g. "file:line, command output, or a URL" (global:10) and "Ask before: git commit/push..." (global:33). Soft lines: "Flag junior-level thinking" (global:6) and "Smallest fitting change" (global:32). Acceptable.

### 3c. No contradictions (internal, project, style). FAIL
1. Label systems: global-CLAUDE.md:11 `[VV]/[NV]` vs jackson-richards/CLAUDE.md:8-12 `[Sourced]/[Inference]/[Judgment]/[Unverified]`. Both load in this project. memory doc: "if two instructions contradict each other, Claude may pick one arbitrarily." The README lists this as open decision 1 (README:55), but it is unresolved and would ship.
2. Reply shape: output-style:12 ("Start with `Bottom line:`"), :13 ("body only when ... asks") and :19 ("Close when the answer is delivered") vs deep-learn SKILL.md:64 ("Story first"), :73-87 (a 13-part lesson shape), and the "Rhythm" section (end each turn with one question). The project CLAUDE.md:7 makes deep-learn mandatory for explain requests.
3. Two formats for one rule: global-CLAUDE.md:12 "Doubt: X. Fix: do Y." vs output-style:37 "Follow-up: <item> -> Fix: <step>".
4. Name: the drafts say "Jackson" (global:4,6; style throughout), but the project CLAUDE.md and deep-learn say "Andre". Minor, but it reads as two different users.

### 3d. Output style frontmatter valid. PASS
`name`, `description` and `keep-coding-instructions: true` are all documented fields (output-styles doc, Frontmatter reference).

### 3e. outputStyle value matches name exactly; location. PASS
settings.json.draft:170 is `"Jackson"`, and output-style:2 is `name: Jackson`. The doc says: "The value is case-sensitive ... A value that doesn't match a style name exactly ... gives you the Default style." The target `~/.claude/output-styles/jackson.md` matches the doc ("User: `~/.claude/output-styles`").

### 3f. The style actually takes effect where it matters. FAIL
`web-lightning-ui/.claude/settings.local.json:115` is `"outputStyle": "Rubrix Voice"`. Settings doc: project local is above user ("3. Project local settings ... 5. User settings"). So in WLU the Jackson style is overridden. And with the speak-style inject hooks removed, WLU replies lose the Bottom line / Follow-up / Fix rules completely. README:57 ("unused once `Jackson` is active") is false for WLU. Also, the HTML comment at output-style:7 says "DRAFT". The docs only say that HTML comments in CLAUDE.md files are stripped; nothing says this for output styles, so it would likely be sent with every request. Remove it when applying.

### 3g. CLAUDE.local.md placement and git-ignore. PASS
`git check-ignore -v CLAUDE.local.md` prints `.git/info/exclude:7:CLAUDE.local.md`, exit 0. `git ls-files CLAUDE.local.md` is empty (not tracked). The target is at the repo root. memory doc: "create a `CLAUDE.local.md` at the project root ... `CLAUDE.local.md` is appended after `CLAUDE.md`". WLU `CLAUDE.md` is `@AGENTS.md`, so AGENTS.md still loads (memory doc: "A `CLAUDE.md` that already imports `AGENTS.md`: Your `CLAUDE.md`, with `AGENTS.md` included through the import"). That makes the claim at wlu-CLAUDE.local.md:2 correct.

## Check 4: Paths in wlu-CLAUDE.local.md exist. PASS
All 10 absolute paths exist: rubrix root, `global/README.md`, `brocard/MANIFEST.md`, `brocard/CLAUDE.md`, `verification-and-skills.md`, `workflow/pr-standards.md`, `failures/catalog.md`, `session-memory/handoffs/` (newest: `2026-09-23-session-handoff.md`), `active-card.md`, `braindump-template.md`. The `rubrix-plan` skill (wlu:19) exists as `~/.claude/commands/rubrix-plan.md`. The gauntlet claim (wlu:19) matches `gauntlet-gate.sh` lines 54-56 and 83.

## Check 5: Stop-hook compatibility. FAIL
I ran each hook on sample replies (JSON payloads built with `json.dumps`):

| Reply | speak-style-gate | stop-verify (sentinel) | len-backstop |
|---|---|---|---|
| `Bottom line: ... Follow-up: CI not run -> Fix: run pnpm test.` | pass | pass | pass |
| `Bottom line: Done. Follow-ups: none.` | pass | pass | pass |
| Vault receipt `agentic/rubrix/components/brocard/MANIFEST.md ...` | pass | **block** ("brocard") | pass |
| `Follow-up: the cause is unverified.` (no Fix) | block | pass | pass |
| mentions "broker" skill | pass | **block** ("broker") | pass |

- The Follow-up/Fix format and `Follow-ups: none.` do not trip speak-style-gate. The lead check is log-only, and `Bottom line:` satisfies it.
- **Sentinel conflict:** stop-verify.sh:25 matches `\b(broker|brocard)\b`. The paths at wlu-CLAUDE.local.md:9,10,25,26 contain `/brocard/`, and global-CLAUDE.md:42 requires a receipt with the vault-relative path. So every receipt for a brocard file trips the sentinel.
- **Both block outputs are invalid JSON.** Unescaped quotes: speak-style-gate.sh:54 `A "Follow-up:"`, stop-verify.sh:27 `("%s")`. `json.loads` fails on both ("Expecting ',' delimiter"). hooks.md:820: "when Claude Code tries to parse your stdout as JSON and can't, it reports a non-blocking error." So neither hook actually blocks; each produces a `hook error` notice. README:22 ("blocks a `Follow-up:` with no `Fix:`") is false in practice.
- Stale comments: speak-style-gate.sh:11-12 and len-backstop.sh:8 still say voice comes from "Rubrix Voice + injected speak-style spec".

## Required fixes
1. **README.md:50**: the RTK reason is false. Reword it to "Dropped: no RTK hook is installed (`rtk init --show`: Hook: not found)", or install the hook with `rtk init -g` and keep the reason.
2. **speak-style-gate.sh:54, stop-verify.sh:27**: build the block JSON with `python3 -c 'import json; print(json.dumps({...}))'`, then re-run the sample cases. Until that is done, change README.md:22 so it no longer says "blocks".
3. **stop-verify.sh:25 vs wlu-CLAUDE.local.md:9,10,25,26 and global-CLAUDE.md:42**: exempt path tokens (e.g. strip backtick spans or `/brocard/` path segments before matching), or rename the vault folders. Jackson decides which.
4. **web-lightning-ui/.claude/settings.local.json:115** (`"Rubrix Voice"`): add it to the README "Drafts → targets" table (README:9-15) as remove or change to `"Jackson"`, and correct README:57.
5. **global-CLAUDE.md:11 vs jackson-richards/CLAUDE.md:8-12**: resolve the label conflict before applying, e.g. "Use `[VV]/[NV]` unless the project defines its own labels". Or move `[VV]/[NV]` into wlu-CLAUDE.local.md.
6. **output-style-jackson.md:12-19 vs deep-learn SKILL.md:64,73-87**: add a rule such as "When a loaded skill defines its own reply shape, follow it; keep `Bottom line:` as the first line only."
7. **global-CLAUDE.md:12 vs output-style-jackson.md:37**: use one doubt format (`Follow-up: X -> Fix: Y`).
8. **README.md:24-52**: for every rule in the Check 1 table, either restore it to a draft or add a "Dropped because ..." row. Priority: CLAUDE.md:56 ("never use `develop`"), :86, :48-49, :111, :99, quality-over-speed.md:44/52, speak-style.md:54-57.
9. **output-style-jackson.md:7, global-CLAUDE.md:1-2, wlu-CLAUDE.local.md:1-3**: remove the DRAFT comments on apply. Removal matters most in the output style (no documented stripping there).
10. Optional: settings.json.draft:77,99,110,129,139 use bare `node`. Pin them to `/opt/homebrew/bin/node`. Update the stale comments in speak-style-gate.sh:11-12 and len-backstop.sh:8. verification-and-skills.md:8 still says its pointers live in `~/.claude/CLAUDE.md`.
11. Open: README.md:58 says the model is pinned to `claude-sonnet-4-6`, but `~/.claude/remote-settings.json` sets `claude-sonnet-5-5`. Not verified whether remote-settings is managed (and so wins). Fix: run `/status` to see which source supplies `model`.
