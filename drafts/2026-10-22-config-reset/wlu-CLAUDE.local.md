<!-- DRAFT. Target: /Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/CLAUDE.local.md -->
<!-- Already git-ignored via .git/info/exclude, so it stays personal and never reaches the team repo. Loads after the repo's CLAUDE.md (@AGENTS.md). -->
<!-- Holds the rubrix contract that used to sit in ~/.claude/CLAUDE.md. Vault root below = /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix -->

# Rubrix contract for WLU work

## Before any coding or mentorship task, read in order
1. `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/global/README.md`
2. `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/brocard/MANIFEST.md`
3. `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/brocard/CLAUDE.md` (dispatch table to the standard's files)

Full rule text: `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/global/config/rules/verification-and-skills.md`

## TL authority
- The TL (`rbaumgardner93`) is the final word on WLU code standards. Align fully; contradict only with an airtight sourced reason.
- A TL ruling overrides any other precedent. If two recent valid precedents disagree, show both and ask which to follow.

## Before editing WLU code
- A plan that cites Cortex and AGENTS.md must exist first (the gauntlet PreToolUse hook blocks edits without one). Use the `rubrix-plan` skill.
- Protected files — do not touch without explicit instruction: `package.json`, `pnpm-lock.yaml`, `tsconfig*.json`, `en-US.yaml`, `nx.json`, `.github/*`.

## Testing
- Follow local test precedent first.
- Query priority: `getByRole` → `getByLabelText` → `getByPlaceholderText` → `getByText` → `getByDisplayValue` → `getByAltText` → `getByTitle` → `getByTestId`.
- Testing rules: `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/brocard/workflow/pr-standards.md`
- Known failure modes (including the `import userEvent from` regression): `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/brocard/failures/catalog.md`

## Session continuity
- On `/clear`, `/compact`, or a new window: read the newest file in `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/session-memory/handoffs/` (`YYYY-MM-DD-session-handoff.md`, newest date wins), then follow its read order.
- Live state and open decisions: `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/session-memory/current-state/active-card.md`. Log anything awaiting Jackson there as soon as it comes up.
- New handoffs and braindumps follow `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/global/templates/braindump-template.md`.
