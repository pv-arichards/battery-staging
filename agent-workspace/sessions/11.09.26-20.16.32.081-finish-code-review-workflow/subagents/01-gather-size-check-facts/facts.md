# Facts for the size check (facts only: no plan, no design, no recommendation)

Helper: Sonnet, effort medium. W = this folder. B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness.
R = B/workspace/research/2026-11-09-how-can-agents-be-made-to-split-work-int (hooks page = R/sources/s1.txt, 4311 lines; claims = R/record.md).
Nothing was installed, no git write, no settings change. Only files written are in W.

## 1. Python: function lengths with only the `ast` module
- F1.1 A script using only Python's built-in `ast` module (the standard parser that turns code into a tree) lists every function and method with `lineno` and `end_lineno` and flags any over a limit. Script: W/proto_py_funcs.py. Run on Python 3.14.4 (W/test-1.txt line 1).
- F1.2 It was run read-only on B/tools/train_watcher.py (719 lines). Result: 52 functions and methods found, 0 over 40 lines (W/test-1.txt, lines "total functions/methods: 52" and "over 40 lines: 0"). So the saved list of functions over 40 lines is empty.
- F1.3 Longest functions found: decide_pre lines 552-589 = 38 lines; process 626-655 = 30; append_ledger 194-216 = 23 (W/test-1.txt "--- all ---" table).
- F1.4 Counting method: end_lineno - lineno + 1, so decorators are not counted if lineno starts at `def`, and blank and comment lines inside the body ARE counted. Nested functions are listed too (the script walks into them). (Stated from the script text, W/proto_py_funcs.py.)
- F1.5 Source for the claim that ast gives these fields: R/record.md claim C19 (quote Q37, Python docs).

## 2. JavaScript (B/.claude/skills/jx-audit-tree-shake/workflow.js, 1032 lines)
- F2.1 node is available: v22.23.4 at /Users/andre.richardson/.local/state/fnm_multishells/32788_1794189552898/bin/node (W/test-2.txt lines 1-2).
- F2.2 eslint is NOT installed. `npx --no-install eslint --version` printed "npx canceled due to missing packages" and exited 1 (W/test-2.txt; the line "npx eslint real exit=1"). There is no package.json and no node_modules in B (W/test-2.txt). `which eslint acorn esprima` found none. Installed nothing.
- F2.3 `node --check` on workflow.js exited 0 (it parses). The file starts with `export const meta` (workflow.js line 1) and has a top-level `return` (lines 1029-1031), so a parser must be told it is a module and that `return` outside a function is allowed.
- F2.4 Without installing anything, node carries its own copy of the acorn parser (a JavaScript parser). It can be loaded only with the flag `--expose-internals` (acorn 8.16.0, W/test-2.txt). Prototype W/proto_js_funcs.cjs uses it with `sourceType: 'module'` and `allowReturnOutsideFunction`. The flag name says "internals", so Node does not document it as a stable interface (UNKNOWN whether it stays in later Node versions; looked in: only ran it, did not search Node docs).
- F2.5 Prototype result on workflow.js: 286 functions (declarations, function expressions and arrow functions), 0 over 40 lines (W/test-3.txt). At a 25-line limit, 6 are over: lines 150-185 = 36, 910-947 = 38, 999-1027 = 29, 445-472 = 28, 538-564 = 27, 655-680 = 26 (W/test-3b.txt).
- F2.6 Other parsers exist on this machine but are inside other programs' folders, not installed for this project: acorn and esprima under /Users/andre.richardson/.cursor/extensions/ritwickdey.liveserver-5.7.9/node_modules, esprima under /opt/homebrew/lib/node_modules/@banditsoftware/lks, typescript under "/Applications/Visual Studio Code.app/Contents/Resources/app/extensions/node_modules" (W/test-2.txt, last lines). Relying on another app's private folder is a choice for Jackson; not tested.
- F2.7 ESLint's own rule `max-lines-per-function` has default max 50 (R/record.md C14, Q30), not available here (F2.2).

## 3. Markdown plan sections
- F3.1 A script can split a Markdown file at headings and count lines per section. Prototype W/proto_md_sections.py. Run read-only on B/docs/specs/2026-11-09-skill-router-restart/plan.md (87 lines): 9 headings, 0 sections over 100 lines (W/test-4.txt). The whole plan is 87 lines, so the top heading section "with sub-sections" is 87 (under 100).
- F3.2 In that plan, the tasks are NOT headings. Heading "## 3. Tasks" is one section of 17 lines (W/test-4.txt row L42) holding Task 1 to Task 9 as bold paragraphs, each paragraph being a single very long line (plan.md lines 42-58; the Accept: lines are 398 to 1285 characters long, W/test-5b.txt). So "one section = one task" is not how this plan file is laid out, and a count of lines per heading says nothing about one task's size here. A task-per-line unit would be 1 line.
- F3.3 The same long-line layout holds in B/docs/specs/2026-11-06-skill-router/plan.md (333 lines, 73 lines containing "Accept:", lengths up to 1785 characters, W/test-5b.txt).
- F3.4 Forms of "done-point" actually present in the 34 .md files at depth 2 under B/docs/specs (counts are lines matching, W/test-5.txt; samples W/test-5b.txt):
  - `Accept:` inline label, one per task paragraph (skill-router/plan.md 73 lines; skill-router-restart/plan.md 5; plan-draft-1/2 4 each). Each task paragraph has one `Accept:` and also `Check:`, `Needs:` and `Size:` labels (skill-router-restart/plan.md lines 42-58 as quoted above).
  - `- Done when:` bullet (skill-map-research/pieces.md 36 lines, e.g. lines 74 and 81; walkthrough.md 7).
  - `- [x]` / `- [ ]` checkbox bullets (bat-anti-sycophancy/plan.md 13, e.g. lines 21-23; bat-code-review-workflow/task_plan.md 9).
  - `- Acceptance:` bullet followed by sub-items (bat-code-review-workflow/todo.md, 4 lines, lines 7 and 15).
  - `- Done:` in task_plan.md lines 167-168 is a progress note (work finished), not a done-point of a task.
  - `Check:` command label (inline, with a shell command), present in the same plans as Accept:.
- F3.5 No single form covers all plans. Whether "a done-point" for the 3-per-task limit is Accept:, Check:, Done when:, checkbox bullets, or several of these: NEEDS_JACKSON (N1).

## 4. What a hook receives (source: R/sources/s1.txt)
- F4.1 Every event gets the common fields as JSON on stdin (s1.txt lines 735-785): session_id, prompt_id, transcript_path ("Path to conversation JSON"), cwd, scratchpad_dir, permission_mode, effort, hook_event_name, plus agent_id and agent_type when the hook fires inside a subagent (lines 750-755). transcript_path and cwd are file/folder paths of the session, not of the work being launched.
- F4.2 PreToolUse adds `tool_name`, `tool_input`, `tool_use_id` (s1.txt line 1774). The `tool_input` fields depend on the tool (line 1799); the page has per-tool tables for Bash, PowerShell, Write, Edit, Read, Glob, Grep, WebFetch, WebSearch, Agent, AskUserQuestion, ExitPlanMode (headings at lines 1801-1963).
- F4.3 Agent (s1.txt lines 1923-1931): tool_input fields are `prompt` (string, "The task for the agent to perform"), `description`, `subagent_type`, `model` (optional). All text. No file path field and no size. A file path reaches the hook only if it is written inside the `prompt` text.
- F4.4 Workflow: the page lists `Workflow` as a matchable tool name (s1.txt line 1755) but has NO table of its tool_input fields. UNKNOWN. Looked in: s1.txt (headings listed in F4.2; grep for tool_input, lines 775-2486). R/record.md C32 reached the same result and also lists S6 and S7 as checked. Source for the answer: a real hook log of one Workflow call (not run here).
- F4.5 Skill: the page names the tool as matchable by PreToolUse ("a `PreToolUse` hook matching the `Skill` tool fires only when Claude calls the tool", s1.txt line 1577) but has NO table for its tool_input fields. UNKNOWN. Looked in: s1.txt (grep 'Skill`' found lines 1577 and 1755 context only).
- F4.6 UserPromptExpansion (s1.txt lines 1573-1622): matches on `command_name` (line 1579). Besides the common fields it receives `expansion_type` (slash_command or mcp_prompt), `command_name`, `command_args`, `command_source`, and the original `prompt` string (line 1583); the example is at lines 1591-1598 (e.g. "prompt": "/example-skill arg1 arg2"). It is text only, no file path of the skill's files. It can block the expansion with `decision: "block"` or exit 2 (lines 1600-1612; exit-2 table row at line 1006: "Blocks the expansion").
- F4.7 UserPromptExpansion covers typed `/skillname`, which bypasses PreToolUse (s1.txt line 1577).
- F4.8 Files by file path: only Write, Edit and Read have `tool_input.file_path`, always absolute (s1.txt lines 1778-1781). Not Agent, Workflow (unknown) or Skill (unknown).
- F4.9 @-referenced files in a prompt do not trigger a PreToolUse hook (s1.txt line 1757 warning).
- F4.10 Also from the record: PreToolUse exit 2 blocks (R/record.md C3); hooks in managed settings cannot be disabled by user settings (C5); a hook on Agent fires inside subagents too (C13). Unknowns kept from the record: C30 (exit 2 in auto/bypassPermissions mode) and C31 (hook on Agent for agents a Workflow script spawns) are still UNKNOWN; I did not test them (no live session, no settings change allowed).

## 5. The review script's own size gate (B/.claude/skills/jx-audit-tree-shake/workflow.js)
- Line 4 (meta whenToUse): inputs include "maxLines (whole number, 1 or more)" and "optionally ... pieceLines".
- Line 168: `if (!Number.isInteger(a.maxLines) || a.maxLines < 1) return 'maxLines: required, a whole number, 1 or more';`
- Line 165: `if (a.pieceLines !== undefined && !(typeof a.pieceLines === 'number' && a.pieceLines > 0)) return 'pieceLines: must be a positive number';`
- Line 280: `const pl = Math.max(50, A.pieceLines || 300);` (default 300, minimum 50)
- Lines 289-294: for each distinct target file, `lineSum += t.lines; total += Math.max(1, Math.ceil(t.lines / pl));` then `if (lineSum > A.maxLines) overLines = true; else if (total > 200) tooLarge = true;`
- Line 1029: `if (badArgs) return finish('BLOCKED', badArgs);`
- Line 1030: `if (overLines) return finish('BLOCKED', 'work too large for the cap: ' + lineSum + ' lines against maxLines ' + A.maxLines);`
- Line 1031: `if (tooLarge) return finish('BLOCKED', 'work too large for one run: more than 200 pieces at ' + pl + ' lines each');`
- F5.1 The caller supplies maxLines (it has no default in the script: line 168 requires it). The gate counts total file lines per run, summed over targets; it does not measure function length (matches R/record.md C22).

## NEEDS_JACKSON
- N1 (F3.4, F3.5) Which line(s) in a plan count as a "done-point" for the 3-per-task limit: `Accept:`, `Check:`, `Done when:`, checkbox bullets, `Acceptance:` sub-items, or a mix.
- N2 (F3.2, F3.3) What a "plan section" is for the 100-line limit, given Jackson's plans put a whole task on one long line under a "## Tasks" heading: a heading section, a bold task paragraph, or a task of a counted number of characters instead of lines.
- N3 (F2.2, F2.4, F2.6) How the JavaScript check gets a parser, given eslint is not installed: node's built-in acorn via the `--expose-internals` flag (undocumented), a parser inside another app's folder, or something installed (installing needs his yes).
- N4 (F1.4) Whether blank lines and comment lines count in the 40-line limit (the prototype counts every line from `def` to end).

## Files in W
facts.md, proto_py_funcs.py, proto_js_funcs.cjs, proto_md_sections.py, proto_forms.sh, test-1.txt (py run), test-2.txt (node, eslint), test-3.txt and test-3b.txt (js run), test-4.txt (md run), test-5.txt and test-5b.txt (done-point forms).
