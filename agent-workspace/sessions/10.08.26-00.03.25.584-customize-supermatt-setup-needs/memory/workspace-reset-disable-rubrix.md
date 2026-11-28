---
name: workspace-reset-disable-rubrix
description: Andre, 2026-10-08: agent-workspace is a from-scratch reset of Claude Code; rubrix is to be disabled and scraped for parts later. Not done yet; timing and scope are unanswered.
metadata:
  type: project
---

Andre, 2026-10-08: "make another note: this is serving as a reset to claude code to do things the right way from scratch which means rubrix needs to be disabled and scraped for parts later"

**Why:** He is rebuilding how agents work in this workspace from scratch. Rubrix (the harness under `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix`) is the old way. Its useful pieces are to be salvaged later, not carried forward as authority.

**How to apply:**
- Status: NOT done. Nothing was disabled, moved or deleted. Rubrix still loads today: `~/.claude/settings.json` registers at least two UserPromptSubmit hooks that run rubrix scripts (`speak-style-inject.sh`, `speak-style-prompt.sh`), and `~/.claude/CLAUDE.md` has a "Start" section that routes to rubrix files.
- Build new structure in `agent-workspace/`. Do not add new dependencies on rubrix files.
- "Disabled" and "scraped for parts later" are two separate steps. Do not start either without Andre's instruction.
- Unanswered: when to disable, and exactly what "disabled" covers (the hooks, the global CLAUDE.md sections, the vault).

