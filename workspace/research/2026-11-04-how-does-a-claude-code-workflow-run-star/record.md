# Research record
QUESTION: How does a Claude Code workflow run start a named helper (agentType) and where does it keep each helper's log; does a preloaded skill's text appear there?
SUCCESS: Each answer quoted from a saved Anthropic page, or marked UNKNOWN
STARTED: 2026-11-04T19:41:12

## Search log
(one line per search: query | date | opened | blocked | stopped)

## Quotes
(forms of the quote and claim lines: see SKILL.md step 6)

## Claims

MODE: Quick-to-thorough, main agent. Red team by hand (outside service needs Jackson's yes).

Search log:
- save code.claude.com/docs/en/agent-sdk/typescript.md (Workflow tool reference, pointed to by workflows.md) | 2026-11-04 | opened | - | -
- save code.claude.com/docs/en/workflows.md (current) | 2026-11-04 | opened | - | -
- save code.claude.com/docs/llms.txt (docs index) to find other workflow pages | 2026-11-04 | opened | - | -
- save agents.md, claude-directory.md; grep for agentType / subagent type in workflow context | 2026-11-04 | opened | - | stopped, dry: no public page names agent()'s agentType option

## Quotes
Q1 S1 line 3561 "Path to a workflow script file on disk, such as the `scriptPath` a previous run returned. Takes precedence over `script` and `name`."
Q2 S1 line 4509 "Directory where subagent transcripts are written during execution"
Q3 S2 line 303 "`agent()` spawns one subagent, `pipeline()` runs one per item in a list"

## Claims
C1 FACT [Q1]: The Workflow tool takes a scriptPath to a script file on disk, which overrides an inline script or a name.
C2 FACT [Q2]: Each run reports a transcriptDir, the folder where its helpers' transcripts are written while it runs.
C3 FACT [Q3]: In a workflow script, each agent() call starts one helper.
C4 UNKNOWN []: Whether agent() can name a custom helper file (agentType). No saved public Anthropic page says so; Claude Code's own bundled workflow-authoring skill says it can, but that skill is not a file that can be saved and quoted here.
C5 UNKNOWN []: Whether a helper's preloaded skill text, or proof of it, appears in its transcript in the transcriptDir. Only a live run can show it.
