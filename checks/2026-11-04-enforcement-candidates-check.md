# Check receipt: enforcement-mods-candidates.md

Date: 2026-11-04
File checked: /Users/andre.richardson/Documents/jackson-richards/drafts/enforcement-mods-candidates.md (not edited)
Checker: Sonnet 5.5 (claude-sonnet-5-5), independent
Verdict: FAIL (fail closed). The mod-API headline claims hold. Four table rows have source or feasibility defects, and 9 repeated rules are missing.

Sources opened this session:
- the draft
- all 33 memory files in /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory/
- /private/tmp/claude-501/bundled-skills/2.1.317/c086c29eb71461efb88e6c9785c31212/plugin-authoring/{types/claude-code.d.ts, reference.md, examples/tool-call.ts}
- /Users/andre.richardson/.claude/output-styles/jackson-voice.md

## 1. Rows vs memory files

All memory file names cited in the table exist. Quotes tested as exact substrings (grep -F):

| Row | Quote | Result |
|---|---|---|
| 1 | "You are not the client" | PASS (never-the-client.md) |
| 2 | "any write commands to anything to git i must approve" | PASS |
| 3 | "launch any agents other than Haiku or Sonnet ... you must let me know" | PASS with note. Both fragments are verbatim; the "..." joins two sentences. work-from-the-record.md says never shorten a quote with "...". |
| 4 | "co-authored and no reply at Anthropic pieces are to be removed" | PASS |
| 5 | "dont say. youre right"; "i dont speak in numerals and codes" | PASS (talk-simply.md) |
| 5 | "never hear you apologize" | COULD-NOT-CHECK (chat only). Not load-bearing. |
| 6 | "in as few words as possible" | PASS |
| 7 | "I'm not seeing you source anything" | COULD-NOT-CHECK (chat only). Not load-bearing. The rule itself is in project CLAUDE.md ("Cite everything"), which exists. |
| 8 | "Do not use your training data for a single thing" | PASS (sources-only-no-training-data.md) |
| 9 | "Read HANDOFF.md in full before doing any work" | FAIL. Not in read-everything-before-replying.md or any memory file. It is project CLAUDE.md's own sentence (with backticks around HANDOFF.md), not Jackson's words. His words in that file are "You don't get the option to choose what you do and do not do." The memory rule is also much wider (read every workspace file in full), so the row's mod (required files read) needs that file list. |
| 10 | "use the skills to guide what you do" | PASS (figma-skills-first.md). But follow-invoked-skill-exactly.md is a different rule (run an invoked skill on his words as written, no substitute draft). It is not "load a skill before the work", so that citation does not fit the row. |
| 11 | "continue to be suggestive like this" | PASS. interview-format.md asks for a different shape (hypothesis and confidence first, equal-depth options, hybrid, a short recommendation) and never says "My guess:". A check that blocks any question without "My guess" could conflict with it. |
| 12 | "Battery is to be capitalized"; "its KITT not Kit" | PASS |
| 13 | "any file that is tracked must alias what's in the alias map" | PASS (the quote continues "for those same words") |
| 14 | "Mark any decision that you create as yours" | PASS |
| 15 | "Whatever I agreed upon is what these tests are to ensure" | PASS |
| 16 | "It should not take you more than 3 at the extreme" | PASS |
| 17 | `jackson-voice.md` / "His standing rules" | FAIL on location. The file is not in the memory folder. It is /Users/andre.richardson/.claude/output-styles/jackson-voice.md. The listed rules (position first, confidence, no praise, evidence vs pressure) do match its lines 12-26, 39-41. drafts/voice-enforcer-plan.md exists. "His standing rules" is not a quote. |

Other statements in the draft that I could not verify:
- "I launched 4 helpers with no effort set" (row 3): session transcript, not checkable.
- "the same kind of text check that leaked in v0.5": no matching entry found. hooks-build/SELF-AUDIT.md mentions v0.5 only for a backup zip. UNVERIFIED.
- "read in full this session" (Sources line): not checkable.

## 2. Mod-API claims

- `tool.call` can deny: PASS. d.ts 13768-13776 (`deny: string`, "Refuses the call: the model receives the text as an error result"); examples/tool-call.ts:6-9.
- PromptOrigin "no hook sets one": PASS. d.ts 9373 reads "`next(e)` passes it on as received; an answer may leave it out; no hook sets one." `e.origin.kind` is read at d.ts 9368-9369. d.ts 9375-9385 says the `composer` tag is stamped only for the user's own gesture, and a channel the engine cannot attest "arrives as `unclassified`". That supports the draft's open risk about the desktop app. Remote-control messages are tagged `bridge`, so "from him" must name which kinds count.
- `$.model.complete` exists: PASS. d.ts 2704; reference.md line 213 (always resolves a result; `isAnswered`, `text`, `usage`).
- `turn.step` can hold text: PARTLY. The documented parts are that a text chunk can be rewritten or dropped (d.ts 14724-14733) and that the hook is an async generator (reference.md lines 28-30). Buffering the whole reply and then releasing or replacing it is not documented. It is the likely use of that API, but I did not find it stated. UNPROVEN. reference.md line 30: "a hook that fails mid-stream is left where it stood." That matches the draft's crash risk.

## 3. Feasibility of "What the mod does"

Visible to `tool.call` (the event gives the tool name plus its arguments, d.ts 13732; `agentId` is set in a subagent):
- Agent `model`, `effort`, `subagent_type`: d.ts 17319, 17321, 17317. PROVEN. The `model` enum is sonnet|opus|haiku|fable, so row 3 must also refuse "fable", not only "Opus". Omitted model is visible as absent.
- Bash `command` text: d.ts 17515. PROVEN.
- Skill `skill`: d.ts 18033. PROVEN.
- Read `file_path`, `offset`, `limit`, `pages`: d.ts 17854-17860. PROVEN. Partial reads are detectable.
- Read errors: example tool-call.ts:16 shows `ran.isError`, so a failed read can be excluded.
- Write `file_path` and `content`: d.ts 18175-18177. Edit `file_path`: d.ts 17603. WebFetch and WebSearch exist as tools (d.ts 18123, 18131).
- MCP tools (Figma) match by name: d.ts 3340, 6209. The exact Figma tool names were not checked.
- `$.store` keeps values across sessions (d.ts 3484), so per-session tracking must reset at `session.start`.

Per row:
1. UNPROVEN. Write and Edit are visible. "A spec he approved exists" and "build commands" are not decidable by the API. Some store flag has to be set from his message, and the draft does not say how.
2. PROVEN for seeing `git` in Bash. UNPROVEN that a program can tell his last message approved that exact command; that needs a rule or judge. Compound commands, `git -C`, and git run from scripts are not covered.
3. PROVEN for Agent calls. UNPROVEN for Workflow-script agents: the Workflow tool takes `script` as a string (d.ts 18142), so model and effort sit inside script text. The memory rule names them ("In Workflow scripts set model and effort on every agent() call").
4. PROVEN for the Bash `command`. The `gh pr create` body and the `--body` text are also in `command`. The memory also bans the PR line "Generated with Claude Code"; the row omits it.
5. PROVEN if text can be held (see item 2, UNPROVEN). A phrase can split across chunks, so the whole reply must be buffered first.
6. The line cap is checkable. "Unless he asks for more" needs the judge or a flag.
7. "Factual paragraph" is not program-decidable. Move that part to the judge.
8. UNPROVEN and probably not feasible as written. CLAUDE.md's ˢʳᶜ is a bare mark with no source named, so a mod cannot tell which file a mark cites. Reads through `cat` in Bash are not visible as reads. Fix is to change the citation format to include the source, or drop the program layer.
9. PROVEN for Read calls. The list of "required files" is not in any source the draft cites.
10. PROVEN (Skill and MCP calls visible). Skill name strings, e.g. "figma:figma-use", are not checked against a tool-call log.
11. Counting "?" is feasible. See the row 11 note on interview-format.
12. Feasible for replies. "Prose vs path" is a heuristic. The memory rule also covers docs and agent files, so Write/Edit `content` would need checking too; the row does not say so.
13. UNPROVEN. Which files a `git add .` or `commit` includes needs a git call. `$.process.spawn` is mentioned (reference.md line 29), but no example resolves staged files.
14. PROVEN (judge via `$.model.complete`).
15. Write `content` is visible. What counts as a test file and a "source line" per test is a heuristic. The draft already says "partly".
16. UNPROVEN. The memory rule counts drafts and says "Draft 3 fails → stop". The draft counts "checker runs on one plan file", which the memory does not define.
17. Not checked here (depends on drafts/voice-enforcer-plan.md).

## 4. Repeated rules missing from the list

Present in memory files, not in the table:
1. user-name-jackson: call him Jackson, not Andre (quoted history exempt). Program-checkable. Clearest omission.
2. work-from-the-record: absolute paths in every command (Bash `command` text is visible). Row 8 cites this file only for training data.
3. taste-baseline: read TASTE.md before any visual design (same read-tracking pattern as row 9). The draft lists the file under "can't enforce".
4. inventive-layouts-not-generic: load `frontend-design:frontend-design` and `design-skills:design-elevation` before proposing a layout (same pattern as row 10). Also listed under "can't enforce".
5. gold-standard / orchestrate-dont-do-hard-work: substantive work goes to subagents, and Jackson never grades his own build. Edits and Writes with no `agentId` are visible. Reply opens with a repeat-back (judge).
6. gold-standard ruling: design documents (rule files, specs, plans) are drafted by an agent, not written in the main thread.
7. anthropic-is-tie-breaker: on a source conflict follow Anthropic and say so. Judge only.
8. anthropic-is-tie-breaker: write what to look for, how to score it and how to merge before any research search. Judge or order check.
9. optimize-time-never-dilutes-quality and adversarial-collaborator: no silent cuts or scope changes; stop and say so first. Judge only.
Also glean-words-are-not-andres (label pasted Glean text) and never-the-client (search the record before asking) are judge-only and absent.

## Summary of required fixes
- Row 9: replace the quote with Jackson's words from read-everything-before-replying.md, or cite CLAUDE.md as the source.
- Row 17: point to /Users/andre.richardson/.claude/output-styles/jackson-voice.md; drop "His standing rules" as a quote.
- Row 10: remove follow-invoked-skill-exactly from the citation, or split it into its own rule.
- Row 3: add "fable" to the refused models; say how Workflow-script agents are covered.
- Rows 1, 2, 8, 13, 16: mark as UNPROVEN what the API does not show (approval detection, citation-to-source mapping, staged-file resolution, definition of a draft).
- Mark the `turn.step` hold as UNPROVEN where it is first used, not only in the spike note.
- Add the missing rules above.
