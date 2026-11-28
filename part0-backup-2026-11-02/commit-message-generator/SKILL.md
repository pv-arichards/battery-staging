---
name: commit-message-generator
description: Generate a conventional commit message from staged git changes. Use this skill whenever the user wants to commit, write a commit message, generate a commit message, or asks "what should my commit say", "commit this", "gen commit", "write a commit", "what's a good commit message", or similar. Also trigger when the user has staged files and is about to commit. Always invoke this skill before generating any commit message — do not free-hand a message without it.
---

# Smart Commit

Read the staged diff and generate a single-line commit message in `type(scope): description` format.

## Message format

```
type(scope): description
```

Rules:
- **Single line only.** No body, no bullets, no footers, no co-authors line.
- **Plain English.** No file names or code identifiers in the description unless they're the clearest possible word.
- **Imperative mood, lowercase, no period.**
- **type** — pick the one that best fits:
  - `feat` — new user-visible behavior
  - `fix` — corrects broken behavior
  - `refactor` — restructures without changing behavior
  - `test` — adds or updates tests only
  - `docs` — documentation only
  - `chore` — config, tooling, deps, non-src housekeeping
  - `style` — formatting, whitespace, no logic change
  - `perf` — performance improvement
- **scope** — infer from the dominant file path prefix:
  - `slices/board/` → `board`
  - `slices/admin/` → `admin`
  - `locale/` → `locale`
  - `slices/shared/` → `shared`
  - Multiple unrelated scopes → pick the one with the most changed lines

## Steps

1. Run `git diff --cached` to read staged changes.
2. Run `git status --short` to see which files are staged.
3. **If nothing is staged** (no lines in `git diff --cached`, no `M`/`A`/`D` with a leading space in status): stop immediately and tell the user — "Nothing is staged. Stage the files you want included, then run this again." Do not proceed.
4. Identify what changed — what was removed, what was added, and what behavior that represents.
5. Choose **type** and **scope** using the rules above.
6. Write a description: comma-chain the actual changes made — what was removed, added, or restructured. Describe the code change, not the branch goal or feature intent. Never say "migrate to X" when you can say "remove Y, add Z". Multiple distinct changes get comma-separated entries.
7. Output the message in a code block.

## Output

Print exactly this — nothing more:

```
git commit -m "type(scope): description"
```

Stop after the code block. Do not run the command. The user commits manually.

## Examples

```
git commit -m "fix(board): remove tooltipKey prop from info headers"
git commit -m "feat(board): add empty metrics fallback to TemplateEdit"
git commit -m "refactor(board): inline column defs, remove factory helpers"
git commit -m "test(board): add TemplateEdit save flow coverage"
git commit -m "chore(locale): add missing card scoring tab keys"
git commit -m "fix(shared): correct null guard in toast utility"
```
