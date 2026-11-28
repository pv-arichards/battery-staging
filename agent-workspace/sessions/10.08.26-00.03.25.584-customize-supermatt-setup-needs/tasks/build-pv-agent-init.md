---
name: build-pv-agent-init
kind: task
state: blocked
owner: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
created: 2026-10-08T01:04:59-04:00
blocked_by_or_next: Get Andre's answers on where it lives, how it is invoked, and what 'begin work' does (handoff Open question 3).
---

Andre: "with a command pv-agent-init. it will also create the workspace file structure and register itself to begin work". Findings 10.08.26: the command is not on PATH, no file of that name exists in the workspace. Acceptance: running it creates a session folder from the template, appends a registry entry, prints the handoff path; running it twice in one session creates nothing new.
