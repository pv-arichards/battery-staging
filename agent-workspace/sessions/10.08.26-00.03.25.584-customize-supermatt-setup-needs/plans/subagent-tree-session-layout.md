---
type: plan
name: subagent-tree-session-layout
task: build-agent-workspace-template
status: Andre's design adopted. My hybrid recommendation is withdrawn: Andre flagged it as biased toward what is convenient for me.
written_at: 2026-10-08T02:00:13-04:00
---

# Subagent tree

Andre, 10.08.26: "subs register within their main agents list[] of subs so the family of workers stay nested together on a tree of tasks. subs will nest their folders with the main parent agent. it also needs dirs for its research and memory so it stores its task list so it stays aligned with the definition of done throughout its work."

## Andre's design, as I read it (details marked [confirm] are mine)
- A subagent registers in its main agent's `subagents[]` list (in the main agent's session-manifest.json). The family stays together as a tree of tasks.
- A subagent's folder nests inside its parent's folder: `subagents/<NN>-<four-hyphen-words>/` [confirm the folder name].
- Each subagent has its own research directory (`research-notes/`), its own memory (`memory/ram.md` temporary, `memory/rom.md` permanent) and `tasks/`, which stores its task list and its definition of done so it stays aligned with it throughout the work [confirm: a `tasks/definition-of-done.md` written by the parent at spawn].
- Open: does a subagent also get `handoff/` for its direct pass to the parent? Does it get `plans/`?
- Done 10.08.26 (Andre: yes): the 22 earlier subagents are nested under `subagents/`. Task `retro-nest-earlier-subagents`.

## Why my recommendation was withdrawn
I wrote the options myself and recommended the one that cost me least. Andre's gold standard says design documents are drafted by an agent, not by me. Proposed mechanism, for his approval: options and recommendations come from a fresh agent given only his criteria; I audit; the recommendation must name the option that costs me the most and say why it was or was not chosen.

## Facts that still hold
This session ran 26 subagents: the 22 earlier ones and the 4 template checkers (count of Agent launches that ran, from the transcript).
