# Locked settings file: the facts, in plain words

Research record (every claim id below is in its record.md): /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/workspace/research/2026-11-09-managed-locked-settings-file-for-claude-/record.md
Claude Code version on this Mac: 2.1.319 (claim C0). Cost line: Sonnet helper, effort high.
Words: a "managed settings file" is the locked settings file only an administrator can change. A "hook" is a small program Claude Code runs before or after an action. A "sandbox" is a fence the operating system puts around commands. "sudo" is the Mac command that runs something with administrator power after you type the password. "JSON" is the plain-text format settings files use, with braces and quoted names. A "deny rule" is a line in settings that forbids an action. "Exit code 2" is the number a hook program returns to say "stop this action". A "matcher" is the part of a hook that says which tool names it applies to. A "symbolic link" is a shortcut file that points to another file.

## The big finding (read this first)
- This Mac already gets a locked settings policy from the company's claude.ai account (the "remote" one). Claude Code says so: "Managed settings (remote): loaded" (C10).
- Claude Code reads the remote one first and, by default, skips the file on disk when the remote one already carries any setting. The file then only counts for a few special settings (C11, C12, C13).
- So the file may be ignored here. Two bug reports on GitHub describe the same kind of problem (C14). Whether they are fixed is not known (C111).
- Fix paths are Jackson's to pick: item A below.

## 1. The file itself
- Path on a Mac: /Library/Application Support/ClaudeCode/managed-settings.json, same format as settings.json (C1).
- Who can write it: an administrator using sudo. The folder is owned by root and does not exist yet; Jackson is in the admin group (C2, C3).
- Another route on a Mac is a device-management profile; none for Claude Code exists on this Mac now (C4).
- It wins over user, project, local and command-line settings (C5).
- The Claude desktop app's Code tab reads it (C6).
- Changes load without a restart for most settings; a few settings only load at session start (C7).
- A file with broken JSON stops Claude Code from starting at all (C8).
- Check it worked: type /status and look for "Enterprise managed settings (file)" (C9).
- Desktop passes its own policy to Claude Code; once any locked source exists, Claude Code ignores that Desktop policy unless told to merge it (C15).
- The file may be a shortcut (symbolic link) to another file (C16).

## 2. Blocking writes to the plans folder and the memory folders
- Rule shape: Edit(path). It covers Write, Edit and NotebookEdit; a rule written as Write(path) or NotebookEdit(path) does not work with a path (C20).
- "~/" means the home folder; "//" means an absolute path; one leading "/" is NOT absolute (C21).
- The two rules: Edit(~/.claude/plans/**) and Edit(~/.claude/projects/*/memory/**) (C22). The "~" form was not run live; the "//" form with a "*" in the middle was (C23, C24).
- Live test results: Write, Edit, NotebookEdit and a shell redirect were all blocked (C23).
- The gap: a Python script run through Bash wrote into the "blocked" folder anyway (C25).
- What closes the gap: turn on the sandbox. With it on, the same Python write failed, and one deny rule feeds both layers (C26).
- A locked deny rule cannot be overridden by any allow rule or by a lower settings file (C27, C28).
- Extra option: autoMemoryEnabled false stops memory being read or written at all (C30).

## 3. Hooks in the locked file
- Same format as normal hooks (C40).
- PreToolUse can match Agent, Workflow and Skill by name (C40). A typed /slash command does not trigger PreToolUse; UserPromptExpansion catches that path (C41).
- Live test: the hook blocked a model-called Agent, a model-called Skill and a typed /probe (C42). Workflow was not run (C112).
- Exit code 2 blocks (C43). onFailure "block" makes a crashing, missing or timed-out hook block instead of let through (C44). Timeouts are in seconds; defaults 600 for command hooks (C45, C46).
- Hooks also fire inside helper agents' tool calls (C47).
- allowManagedHooksOnly true: only locked hooks run (C48); it also removes his status line and the /goal command (C49).
- His hooks in ~/.claude/settings.json that would stop: Stop (3), PermissionRequest, PreToolUse AskUserQuestion, UserPromptSubmit (2), SubagentStop, SessionStart (C50). His status line (Cognee) also stops (C51).
- battery-harness/.claude/settings.json does not exist; the two project settings files that do exist hold no hooks (C52).
- Cognee and other plugins' hooks stop unless the plugin is force-enabled in the locked file (C53).
- Testing that lock through --settings does not work (C54).

## 4. Limiting which models helpers may use
- Setting: availableModels, for example ["sonnet","haiku"] (C60). It limits subagents too, but it also limits the main session and his advisor model "opus" (C62).
- A blocked helper model is swapped for a fallback, not refused (C61).
- A helper started with no model argument inherits the main session's model (C65).
- One model for every helper: CLAUDE_CODE_SUBAGENT_MODEL plus CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1 (C66).
- A setting that limits only helpers to Sonnet-or-Haiku per task: not found (C67).

## 5. The stricter switches
- disableBypassPermissionsMode: blocks bypass mode only; it does not name auto mode (C70, C71).
- allowManagedPermissionRulesOnly: his many allow rules in the user file stop applying (C72). Whether it touches auto mode's own rules is unknown (C79).
- Sandbox on / failIfUnavailable / allowUnsandboxedCommands false: closes the Bash gap (C73, C74); network allow list starts empty, docker and open break (C75); hooks run outside it (C76). Effect on research.py's web calls: expected but untested (C77, C113).

## 6. Testing before install
- --settings can test deny rules, hooks and sandbox. It cannot set locked-only keys (C80).
- The locked-only keys can only be tested for real by installing on this Mac, then /status and /permissions (C81, C114).
- Check the JSON is valid before the sudo copy (C84).

## Questions for you (the NEEDS_JACKSON items; claim ids point to the facts on each side)
- A. How to deal with the remote policy that outranks the file (C90).
- B. allowManagedHooksOnly on or off (C91).
- C. allowManagedPermissionRulesOnly on or off (C92).
- D. How to limit helper models (C93).
- E. Sandbox on or off (C94).
- F. A hook that blocks Bash commands naming the plans or memory folders, or accept the gap (C95).
- G. disableBypassPermissionsMode on or off (C96).
- H. autoMemoryEnabled false as well as the deny rule (C97).
- I. Who runs the sudo install and where the hook scripts live (C98).
- J. parentSettingsBehavior merge for Desktop (C99).
- K. Link the file to a workspace file or not (C100).
- L. Redirect plans and memory into the workspace (plansDirectory, autoMemoryDirectory) instead of, or as well as, blocking them (C101).

Still unknown: whether blocking the plans folder breaks plan mode (C115); who administers the company claude.ai policy (C110); whether the two GitHub bug reports are fixed (C111); whether the Workflow tool name matches in practice (C112); how the sandbox affects research.py's web calls (C113); live results for the locked-only keys (C114).

Red-team note: the adversarial review ran only 2 of its 4 lenses (the attacker and auditor lenses failed twice); the two that ran agreed with the findings above (record, section Red team).
Checker note: the reviewer agent the research skill names (armoury-reviewer) does not exist on this Mac; that step was skipped, not replaced (record, section Checker step).
