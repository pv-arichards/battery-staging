# Brief: repoint rule pointers in ONE file (helper task)

Jackson's pick (2026-11-09): "Update all, add a check (Recommended)": every line-number pointer to a rules file (for example `B/AGENTS.md:63`, `AGENTS.md:91`) is replaced with the rule's heading name, because line numbers move each time the rules file changes. His words: "updating so that we're not keeping old references that confuses you on how to do your job."

You get exactly one file (named in your prompt). Do only this:

1. Copy the file first to /Users/andre.richardson/Documents/jackson-richards/backups/repoint-2026-11-09/ keeping its path below battery-harness (create folders with mkdir -p). Do not edit until the copy exists.
2. Find every pointer of the form `AGENTS.md:<number>` (with or without `B/` or `battery-harness/` before it) in the file.
3. For each pointer, work out which rules file and which rule it meant:
   - Which file: Battery's rules are /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md. Files under pv-engineering/squire-dashboard/ may mean Squire's rules, /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/AGENTS.md. Decide from the text; if unclear, do not guess (step 5).
   - Which rule: the line number referred to the rules file as it was when the pointing file was written. Read the sentence around the pointer, then confirm with an older copy of the rules file: `git -C /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness log --oneline -- AGENTS.md` and `git -C ... show <commit>:AGENTS.md` (reading git only; never write to git), and the dated copies in /Users/andre.richardson/Documents/jackson-richards/backups/ named AGENTS.md.before-* and squire-AGENTS.md.before-*. The rule is the `### ` heading the line sat under in that version.
   - Use the rule's CURRENT heading name (read the current rules file). Two renamed tonight: "No guess without a reason it could not be sourced" is now "Only tested, sourced facts"; "Plans pass review in three drafts at most" is now "Plans pass review in three rounds at most".
4. Replace the pointer with `AGENTS.md rule "<current heading>"` (keep any `B/` or `battery-harness/` prefix; for Squire's file write `Squire AGENTS.md rule "<heading>"`). Change nothing else in the file: no rewording, no other fixes.
5. Never edit text inside a quotation of Jackson's words. If you cannot establish the rule from both the sentence and an older copy, leave that pointer unchanged and report it as UNRESOLVED with what you checked. Do not guess.
6. Reply with: the file, the backup path, a table of each pointer (line, old text, new text, how you confirmed it: which older copy and heading), and any UNRESOLVED ones. Write nothing else anywhere.
