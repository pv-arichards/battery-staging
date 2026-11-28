# Config reset drafts — 2026-10-22

Nothing here is live. Each draft replaces or creates one target file after Jackson approves.

## Backup (done, verified byte-identical with `cmp`)
`~/.claude/backups/2026-10-22-reset/`: `CLAUDE.md`, `RTK.md`, `contract-enforcement.md`, `quality-over-speed.md`, `settings.json`.

## Drafts → targets
| Draft | Target | Action on apply |
|---|---|---|
| `global-CLAUDE.md` | `~/.claude/CLAUDE.md` | Replace |
| `output-style-jackson.md` | `~/.claude/output-styles/jackson.md` | Create |
| `settings.json.draft` | `~/.claude/settings.json` | Replace |
| `wlu-CLAUDE.local.md` | `~/Desktop/ajcode/pv-pros/web-lightning-ui/CLAUDE.local.md` | Create (already git-ignored) |
| — | `~/.claude/RTK.md`, `contract-enforcement.md`, `quality-over-speed.md` | Delete from `~/.claude/` (copies stay in backup) |

## settings.json changes (full diff: compare backup with draft)
1. Add `"outputStyle": "Jackson"`.
2. Remove UserPromptSubmit `speak-style-inject.sh` and `speak-style-prompt.sh` (replaced by the output style).
3. Remove PostToolUse `handoff-touch.sh` (script is missing).
4. SessionStart node path: temporary fnm folder → `/opt/homebrew/bin/node`.
Kept unchanged: notifier hooks, gauntlet gate, speak-style-gate (blocks a `Follow-up:` with no `Fix:`), len-backstop (log only), stop-verify (dead-name sentinel), model, permissions, plugins.

## Where every old rule went
| Old section (old `~/.claude/CLAUDE.md` unless noted) | New home |
|---|---|
| Scope: "closer instructions beat this file" | Dropped: the docs say files are concatenated and neither overrides the other |
| Scope: "code beats docs" | Global → Verify |
| Start (read rubrix README / MANIFEST / dispatch) | WLU local |
| Session Continuity, active-card, handoffs, braindump template | WLU local |
| Vault-write receipts | Global → Vault edits |
| Never guess / evidence before assertion / facts only / cause vs symptom | Global → Verify |
| `[VV]`/`[NV]`, doubts must include fixes | Global → Verify |
| Skill-first check + REGISTRY logging | Dropped: the docs say skills load automatically when their description matches |
| never/always capture + process-refinement canon | Global → Changing things (one line; the MANIFEST hook-queue step dropped) |
| Open loops | Global → Ask before building; logging to active-card → WLU local |
| Pre-mortem, ask never assume | Global → Ask before building |
| TL authority, two-precedent rule | WLU local |
| Precedent first, options when no precedent, smallest change, read before edit | Global → Changing things |
| Self-describing names, document every folder, keep canon lean | Dropped from global: vault-maintenance rules; still in `verification-and-skills.md` |
| Research discipline | Global → Read fully |
| Explain: top-down, bullets, concrete values, before/after, term definitions | Output style |
| Explain: mermaid, user-action → data-flow → UI template | Dropped |
| Backtick discipline | Dropped: it served `rubrix-stop-verify.sh` Check 5, which is no longer in settings |
| Review triggers / Review Mode | Global → Reviews (compressed); skill names dropped |
| Testing defaults + pointers | WLU local |
| Skills list | Dropped (skills self-describe) |
| `contract-enforcement.md` stop gates | Global → Read fully, Changing things. "Name the old wrong answer before correcting" dropped: it conflicts with the speak-style ban on restating mistakes |
| `quality-over-speed.md` | Global → Read fully (short replies ≠ skip), Verify (don't soften) |
| `@RTK.md` import | Dropped: the RTK hook rewrites commands automatically |
| Speak-style spec (hook-injected) + Rubrix Voice style | Output style |
| `~/.gemini/GEMINI.md` rubrix contract: protected files | WLU local |

## Open decisions (not changed by these drafts)
1. Label conflict: global uses `[VV]/[NV]`; `jackson-richards/CLAUDE.md` uses `[Sourced]/[Inference]/[Judgment]/[Unverified]`. Pick one per project.
2. Memory: Cognee vs built-in auto memory (`MEMORY.md`).
3. `~/.claude/output-styles/rubrix-voice.md` (symlink into the vault) stays; it is unused once `Jackson` is active.
4. Model pinned to `claude-sonnet-4-6` in settings.
5. Gemini and Codex global files: separate later step.
