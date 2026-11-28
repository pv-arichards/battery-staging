# Move plan: this session folder (draft 1, 2026-11-10; improve-file-structure, nothing moved yet)

His words: "improve the file structure to ensure an agent has all that it needs in order to properly keep track of its session happenings and management for the purpose of deterring drift, token waste, and other processes that add friction to agent work" (2026-11-10); his pick "Folder plan first, then Task 0 (Recommended)" (REC, newest entry).
Short names: J = /Users/andre.richardson/Documents/jackson-richards; SF = J/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow; B = J/pv-arichards/battery-harness; REC = SF/memory/jackson-answers-record.md; TEMPLATE = the "session_template" in J/agent-workspace/agent-registry.json; NOTE = SF/research-notes/session-folder-friction-2026-11-10.md (the measurements).
Words: a **manifest** is the session's index file (session-manifest.json) that tells an agent where everything is; a **path contract** is a file path that another file or tool depends on, so moving the file breaks that tool; a **pointer** is a line saying where a file now lives.

## 1. Verdict: localized
The layout follows TEMPLATE ˢʳᶜ. The friction comes from four places, each measured in NOTE ˢʳᶜ: the index is stale, there is no live note of the current state, old handoffs sit beside the current one, and subagent folders lack their brief. The 152,119-byte answers file is the biggest read, but its path is a contract (below), so it is a decision for Jackson, not a move.

## 2. Candidates (stable IDs; benefit, cost, contract risk)
- **F1. Manifest kept current.** Add 05-context-size and 06-train-review-task0 to subagents[] (NOTE item 6); set last_activity at each update; add to outputs the run log J/checks/train-ledger.jsonl and the review folders (wf_) under ~/.claude/projects/... (NOTE item 8). Benefit: one file tells a new agent where everything is. Cost: edits to one JSON file. Contract risk: none known (the manifest is read by agents, not tools ⁱⁿᶠ: no tool reading it was found by `grep -rl session-manifest` over B/tools, B/.claude, ~/.claude/skills).
- **F2. A live "now" note in memory/ram.md** (mine). TEMPLATE calls ram.md "temporary"; today it holds only its heading (NOTE item 9). It would hold: current task and step, train run id and station, open questions to Jackson, last result, next action; rewritten (not appended) after each step, so it stays short. Benefit: an agent resuming reads one short file instead of the 9,000-byte handoff and the whole answers file. Cost: one write per step. Contract risk: none.
- **F3. Old handoffs to handoff/archive/.** Move HANDOVER-2026-11-09-2042.md (its own first line says SUPERSEDED) and SUPERSEDED-2026-11-09-1803-router-handoff.md; keep HANDOVER-2026-11-10-0003.md and COMPACT-PROMPTS.md in place. Benefit: the current handoff is the only one an agent sees at top level; PERF.md records the superseded handoff among about 26,000 chars re-attached after the last compact ˢʳᶜ. Contract: the manifest's handoff.earlier names the 1803 file (update it); B/docs/specs/2026-11-05-bat-code-review-workflow/state.md names only the 0003 file, which stays ˢʳᶜ.
- **F4. Each subagent folder gets tasks/brief.md** (TEMPLATE: "tasks/ (its brief and definition of done)") for 04, 05, 06 (NOTE item 7). Written from each folder's existing request.txt, criteria.txt or PERF.md header, with pointers, not copies. Benefit: a helper or successor learns the folder's job from one file. Cost: three small files. Contract risk: none (additions only).
- **Kept as is, with reasons:** the plan copy in 04 is byte-identical to plans/ but it is the reviewed snapshot the run log names as target (NOTE item 4), so it stays; the 3-word names of 04 and 06 stay, because the run log records those paths as root (renames would break the trace); empty reports/, user-prompts/, verification-receipts/ stay (TEMPLATE folders; receipts are in J/checks per the manifest).

## 3. Decision for Jackson (not planned past this line)
- **D1. The answers file.** jx-query and jx-prompt-refining name its path (B/.claude/skills/jx-query/SKILL.md, jx-prompt-refining/SKILL.md, and their ~/.claude/skills copies ˢʳᶜ). It starts as session 5793485b's record (2026-11-03) and holds sections from session cf6a3d03 (Squire) ˢʳᶜ. Options go to him in the question box after this plan passes review.

## 4. Move map (F3 only; F1, F2, F4 are edits or additions)
| From | To |
|---|---|
| SF/handoff/HANDOVER-2026-11-09-2042.md | SF/handoff/archive/HANDOVER-2026-11-09-2042.md |
| SF/handoff/SUPERSEDED-2026-11-09-1803-router-handoff.md | SF/handoff/archive/SUPERSEDED-2026-11-09-1803-router-handoff.md |

## 5. Sequence (each step small; one file per step)
1. Before anything: ask the session that owns SF (local_cf19b427) whether any helper is writing in SF; wait for its answer (mine: the parent session is still active in this folder).
2. F3: save shasum of the two files; move them; manifest handoff.earlier updated in the same step.
3. F1: manifest edits.
4. F2: write ram.md from the current state (station 3 of run 2026-11-10-232886ff, Task 0 revision next).
5. F4: three tasks/brief.md files.
6. Add the handoff/archive/ folder's purpose to TEMPLATE? No: TEMPLATE is in agent-registry.json, which its description says is append-only ˢʳᶜ; the folder's purpose goes in the manifest instead (mine).

## 6. Checks (each must fail before the step and pass after)
- Moved files: shasum after the move equals shasum before; nothing left at the old path.
- `grep -rn` for the two old handoff names over SF, B/docs and B/memory finds no live pointer except Jackson's saved words and the archived files.
- Manifest: `python3 -I -c "import json; json.load(open(...))"` passes; every path it names exists (`os.path.exists` over each listed path, a short script in SF/subagents/07-..., mine).
- ram.md is under 40 lines (mine) and names the run id and station that `train_ledger.py trace` shows.

## 7. How this fails, and the guard
| Fails if | Guard |
|---|---|
| The parent session is editing SF while files move | step 1 asks it first; moves are 2 files only |
| A tool reads a moved handoff by its old path | grep check in section 6; state.md names only the file that stays |
| ram.md goes stale like the manifest did | rewritten at each step; the handoff skill's ten-point check can read it (mine) |
| The answers file keeps growing and costing reads | D1 goes to Jackson; until then agents search it (grep) instead of reading it whole (mine) |

## 8. Picks of mine, each a line for him
The ram.md "now" note and its fields; the 40-line limit; the archive folder name; asking the parent session first; F1's added output pointers; grep-not-read for the answers file until D1.
