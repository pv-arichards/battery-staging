# Adversarial review: train-mvp-spec.md, draft 3 (piece 1 only), 2026-11-04

Artifact: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/train-mvp-spec.md` (67 lines, read in full).
Also read in full: draft-2 receipts `checks/2026-11-04-train-spec-2-review-a.md` and `-review-b.md`, Battery `AGENTS.md`. Opened and checked against the spec: s5.txt lines 127, 248-252, 306, 311, 312, 440, 627, 629, 631, 1158; s2.txt lines 48, 156, 169-182, 300-312, 340, 352-353; skills.md:941; plan file P lines 131-170; `incremental-diff.txt` (36 lines); the live skill links.
Reviewer: fresh, read-only except this receipt. Date 2026-11-04. S = `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research`; W = S/prep/research-records/2026-11-04-according-to-anthropic-s-official-docs-w/sources.
Not checked (stated so nothing reads as passed): the Workflow tool is not available to this reviewer, so `scriptPath` and `agentType` are unverified here too. I could not find the bundled workflow-authoring skill on disk (`find / -type d -name "workflow-authoring*"` returned nothing), so line 22's `journal.jsonl` / `agent-<id>.jsonl` claims are unverified by me. The Claude app's bundled Claude Code version was not checked.

## Verdict: FAIL. 4 blocking, 8 should-fix, 6 minor.

## What holds (checked, so it is not re-litigated)
- Every saved-page quote in lines 17-20 is exact: s5.txt:306, :311 (quoted part), :627, :631, :127, :250 (bullet at :250 under the note at :248), skills.md:941. No false ˢʳᶜ found on a saved page.
- Scope is piece 1 only; pieces 2-5 are one line each, as AGENTS.md "Plans pass review" requires.
- Draft 2's false claim (`definition-of-done.md` "inside that add-on") is gone from the spec.
- Helper models and effort are named (Haiku low for probes; Sonnet medium and high for builders and reviewer), as AGENTS.md "Helpers run on Sonnet or Haiku" requires.
- Facts the spec marks as off-page are marked: `agentType` and `scriptPath` (line 21). Line 24's "32 links" is true: `find ~/.claude/skills -maxdepth 1 -type l -lname '*battery-harness*'` returns 32 (58 links in all, 70 entries).
- Quotes in "His decisions" (line 9) are all present in P (P:131, :140, :165, :166, :167, :168, :170).
- `~/.claude/agents/` and `B/.claude/agents/` do not exist now, so the restart rule (s5.txt:250) does apply.

## BLOCKING

### B1. Self-made choices are not marked (mine), and the spec's own legend says they are. Draft 2's failure recurs.
- Line 4: "(mine) = my choice, listed under Open questions." `grep -o "(mine)"` finds it once: in that legend. Open question 2 writes "mine: keep" in a different form. Open questions list two items. AGENTS.md "You are never the client" and the contract both require the mark "the moment you write it".
- Unmarked picks I can name: narrowing the work to piece 1 only (Jackson's "Copy that", P:170, confirmed the whole-train scope; no answer in P approves piece-1-only); the three helpers and the add-on test; names `zz-probe`, `probe-with`, `probe-control`, `probe-addon`; `tools: Read`; `omitClaudeMd: true`; Haiku and `low`; marker length 32; folder `S/prep/train-2/`; two Sonnet-medium helpers for test and check; Sonnet-high reviewer; the choice of the incremental-implementation sentence as the add-on test; one sample run; "restart" as the way to load.
- Fix: tag each with (mine) where written, list every one under Open questions with a default, and either ask Jackson to confirm the piece-1-only scope or mark it (mine). Per his rule, a (mine) decision is a placeholder to cut and ask.

### B2. Criterion 2 can pass without proving anything, and the log it depends on is not located from a saved page.
- Criterion 2 (line 37): "log shows any tool call ... Fails on any tool call." If the log files are missing, empty, not found, or not matched to a helper, "no tool call" is true and the criterion passes. The spec never says the check fails when it cannot find or read the logs. Fail-closed (project CLAUDE.md "Fail closed"; AGENTS.md) requires the opposite.
- Where the logs are: line 22 relies on the bundled workflow-authoring skill ("`<transcriptDir>/journal.jsonl` ... `agent-<id>.jsonl`"). That text is not on a saved page (grep for `journal.jsonl`, `transcriptDir` over W and S/sources: no hits). Line 22 does not say so (line 21 does for the other two facts). The only saved page that names a log place says something different: s5.txt:1158, `~/.claude/projects/{project}/{sessionId}/subagents/agent-{agentId}.jsonl`, for Agent-tool subagents. The spec does not say which applies, or how an `agent-<id>` file is tied to probe-with versus probe-control.
- Reporting channel: s5.txt:440 says a background helper keeps `SubagentHandback` "for a subagent that reports through it", whatever `tools` lists. If workflow helpers answer that way, every log holds one tool call and "any tool call at all" fails every run; if the author then allows that one, the allowed set is undefined, which is a hole. The spec does not say which.
- Fix: (a) the check requires exactly three non-empty logs, each containing its own delegation prompt and its returned answer, else FAIL "log missing"; (b) say how a log maps to a helper (for example the prompt text carries the helper's name); (c) define the allowed tool names as a short list (the reporting tool only, if that is how helpers return), all else fails; cite s5.txt:440; (d) save the bundled skill's text into S/sources and cite it, or mark line 22 ⁱⁿᶠ and add a pre-run `find` that locates one real log; (e) a null or empty answer (`agent()` returns null on stop or API error, s2.txt:305) counts as FAIL, not as "NONE".

### B3. Criteria 3 and 4 can be passed without proving what they claim.
- Criterion 4 (line 38): "probe-with's marker ... can only come from its own helper file, so a fallback to a general helper fails criterion 1." Not so. If the name does not resolve and a general helper runs, it has the `Skill` tool, and `zz-probe` is linked in `~/.claude/skills/` (line 27); it can invoke it and return the marker. Only criterion 2 stops that. Also a fallback for probe-control returns NONE (passes 1) and a fallback for probe-addon answers from training (passes 3). So "all three found by name" is shown for probe-with only, and only with criterion 2 working (B2).
- Criterion 3: the spec admits a model "could know it from training". `npm test` and `npm run build` appear in the diff at `incremental-diff.txt` lines 6, 16, 17 (the agent-protocols side) and are the common default wording; the question "the sentence ... about what to run after implementing" is also ambiguous between the line-193 sentence and the line-204 checklist (`npm test`). The failure rule (line 51) lets this weak result decide which skill names later pieces may use. A pass here does not show the `plugin:skill` form loads: s5.txt:306/:627 do not say that form is accepted (silent), and s5.txt:631 says a missing name is skipped silently.
- Fix: for add-on names, have the main session pick a random heading (or line) in the live copy at run time, not written in the spec, and require the helper to quote the text under it verbatim; check against the file. Add the same random-position idea nowhere else it is not needed. For criterion 4, plant a per-helper marker in each helper's own body (the file text itself, not a skill) and require each helper to return its own marker, so each name's resolution is proven; keep criterion 2 as the guard against the Skill-tool route.
- Also state that this checks a single sample from Haiku at low effort: repeat probe-with and probe-control three times, or say a FAIL can be flakiness, not a loading fault.

### B4. A step that needs Jackson is not named: approval to start the workflow.
- Contract: "every step that needs Jackson named." s2.txt:48 "Claude Code asks whether to allow the workflow. Select Yes"; s2.txt:171-177: in Auto mode "First launch only", in Manual or accept-edits "Every run"; bypass and `claude -p` do not ask. The spec's step 4 ("I run the probe") does not name this. Under `claude -p` or the Agent SDK a `Workflow` allow rule is needed (s2.txt:180-182), a settings change that needs his yes under Battery's rules.
- Also unnamed: Jackson has to start the session again after the restart (step 3), losing this conversation. No resume file is named (AGENTS.md "Ready to hand off"): which file, in P or a handoff, carries the state so the next session runs step 4.
- Fix: make step 4 "Jackson answers the workflow prompt (permission mode decides whether it appears, s2.txt:171-177)"; add the resume file to step 3.

## SHOULD-FIX

### S1. Line 22 mixes saved-page and unsaved-source facts without saying so. Fix: mark line 22's three facts as "not on a saved page" like line 21, or save the bundled skill text first. Note s2.txt:340 mentions "agent type" in a workflow cache sentence: weak support for `agentType`; cite it as such.

### S2. The failure of criterion 4 is not diagnosable (line 50). Two independent unknowns are tested together: whether links are followed (his "In Battery, linked") and whether a workflow `agent()` resolves custom helpers at all. If the run fails, the spec retests with copies, which cannot tell the two apart. Fix: run the same three helpers once through the Agent tool (documented path, s5.txt:1158) and once through the workflow; or create one helper as a real file first; then a failure points at one cause.

### S3. Version check missing (draft 2 review B, repair 5, unfixed). `omitClaudeMd` needs v2.1.271 or later (s5.txt:311); line 18 omits both that and the two exceptions (managed policy files still load; same line). Which Claude Code runs the workflow is not stated: the CLI printed 2.1.316 in review A, but the app's bundled version is unchecked. Fix: record both versions before the run. Also s5.txt:312 says effort levels depend on the model; the spec does not show that `low` applies to Haiku. Fix: cite or test.

### S4. Pre-run grep for the marker in other injected sources is missing (review B, repair 4). Fix: before the run, grep the random token across all CLAUDE.md files, AGENTS.md, MEMORY.md and the managed policy path; require zero hits. Also the marker passes through the main session when the builder prints it; do not let it be quoted in any prompt the workflow script sends.

### S5. No commands (draft 2 review A S8, recurs). The spec names no exact command to: generate the marker, run `check_probe.py`, start the workflow, run the test file, take the fingerprint, or hash for the final step. AGENTS.md "Check it before you say it": run every command as given. Fix: add a Commands list, run before sign-off.

### S6. Tests do not trace to Jackson's asks, and `check_probe.py` has no negative cases (AGENTS.md "Test what Jackson asked for"; project CLAUDE.md "Tests must prove behavior in real use"). Fix: map each criterion to a quoted decision ("Helpers in the runs" P:168; "In Battery, linked" P:167) or label it (mine); require test fixtures for: a log containing a Read call (must FAIL), a missing log (FAIL), the control returning the marker (FAIL), probe-with returning null (FAIL), a marker with one character changed (FAIL).

### S7. The diff file has no header and the copy is not named (review A B4, unfixed). Line 38 says "line 193 of that copy"; `incremental-diff.txt` starts at `3c3` with no file names. Fix: put the two full paths and md5 in the file's first line; cite the agent-protocols copy by full path in the spec.

### S8. Plain-words rule (AGENTS.md; review A S12, recurs). Undefined jargon: "preload", "fingerprint", "registry", "marker", "omitClaudeMd", "agentType", "scriptPath", "journal". Contradiction: Boundaries say "back up nothing (no existing file changes)" and also "record his answers in P" (an existing file, P). Step 2 says "four links" without saying 3 agent files + the `zz-probe` skill link (line 27). Fix: explain each term once in plain words, reword the P line, say what the four links are.

## MINOR
1. Line 25 and Boundaries line 54: "Never: ... touch his settings" but the Workflow allow rule (B4) may be needed; resolve in the same question.
2. Line 66 (piece 5) carries ˢʳᶜ facts about later pieces; AGENTS.md says later steps stay one line. Cut to one line.
3. Header line 6 "Skills followed" lists seven skills; no step shows where each was used. Drop or map.
4. Criterion 3's line number (193) is checked only in the live copy; copy may drift (add-ons update). Freeze a snapshot with md5, as review B asked.
5. `probe-run.js` should say it needs `export const meta` first and no `Date`/`Math.random` (s2.txt:321, :324); not mentioned.
6. Open question 2 default "keep" leaves a throwaway skill (`zz-probe`) in `~/.claude/skills` for every session; its description appears in every session's list. State that cost, or default to delete.

## Draft-2 recurrence check (piece-1 scope only)
- Review B B1 (preload proof foolable): repairs 1 (random body marker) and 2 (Read only, any call fails) are in; 3 (log located) NOT in; 4 (grep other sources) NOT in; 5 (version) NOT in; the silent-skip hole and wrong launcher are addressed (criteria 1, 3; workflow path). Net: B2 and S3, S4 above.
- Review A item 8 (unmarked self-made choices): recurs, B1.
- Review A B4 (placeholder paths): recurs in part, S7.
- Review A S12 (plain words): recurs, S8.
- Review B B2 (undocumented launcher): handled honestly (line 21 marks it, the test is the point), but see S2 for the confound.
- Review A item 27a (home-folder links in Ask-first): partly fixed (step 2 names links), see S8.

## RESULT: FAIL
