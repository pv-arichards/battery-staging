---
name: enforce-handoff-via-hooks
kind: backorder
state: queued
owner: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
created: 2026-10-08T01:04:59-04:00
blocked_by_or_next: Research and propose a hook design; Andre approves before building.
---

Make the handoff a direct pass by enforcement, not promise. Claude Code hooks docs list PreCompact (exit code 2 blocks compaction), PostCompact, SessionStart with a `compact` source, and SessionEnd. Sketch: PreCompact refuses until handoff/handoff.md is newer than the newest task change; SessionStart (compact, startup, resume) injects handoff.md verbatim; SessionEnd sets manifest status and archives the transcript. Hookify's rule events I opened are bash|file|stop|prompt|all, so a custom script is likely. Andre's rule: the receiving agent consumes the predecessor's handoff and derives no summary of its own.
