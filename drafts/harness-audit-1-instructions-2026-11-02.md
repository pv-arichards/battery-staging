# Harness audit 1 of 3: instruction files (2026-11-02)

Read-only audit. Every file below was opened this session. Labels: [Sourced] = from a file or command output opened this session; [Inference] = reasoning from those; [Judgment] = opinion; [Unverified] = not checked. Token estimate = bytes / 4. No secret, token or key was found in any file; none is copied here. (HANDOFF.md line 9 holds a work email address; see F43. It is not reproduced.)

## 1. What I opened, size, and when it loads

"Auto" = loaded into context without the assistant doing anything (the Claude Code docs copy in `hooks-build/research/source/memory.md` line 144 says all discovered CLAUDE.md files are concatenated from the filesystem root down to the working directory, and line 31 says MEMORY.md loads every session). "Told" = loads only because some file tells the assistant to read it.

| File | Bytes | ~Tokens | Loads |
|---|---|---|---|
| /Users/andre.richardson/.claude/CLAUDE.md | 17,314 | 4,329 | Auto, every session, every project |
| /Users/andre.richardson/.claude/output-styles/jackson-voice.md | 3,520 | 880 | Auto (settings.json `outputStyle` = "Jackson Voice") |
| /Users/andre.richardson/.claude/output-styles/rubrix-voice.md (symlink into the vault) | 969 | 242 | Not active; shown in style picker |
| /Users/andre.richardson/.claude/contract-enforcement.md | 1,110 | 278 | Told (global CLAUDE.md line 171) |
| /Users/andre.richardson/.claude/quality-over-speed.md | 2,684 | 671 | Told (global CLAUDE.md line 175) |
| /Users/andre.richardson/.claude/RTK.md | 964 | 241 | Not referenced by anything; not loaded |
| /Users/andre.richardson/.claude/rules/ | n/a | n/a | Does not exist |
| jackson-richards/CLAUDE.md | 2,046 | 512 | Auto in this project and in Squire sessions; excluded in Battery sessions (F29) |
| jackson-richards/HANDOFF.md | 16,826 | 4,207 | Told (CLAUDE.md line 3) |
| jackson-richards/PROFILE.md | 2,409 | 602 | Told (CLAUDE.md line 7, deep-learn skill) |
| jackson-richards/TASTE.md | 12,831 | 3,208 | Told (memory taste-baseline, Squire AGENTS.md line 111) |
| jackson-richards/EVIDENCE.md | 12,574 | 3,144 | Told (deep-learn Step 0) |
| jackson-richards/RESOURCES.md | 1,360 | 340 | Told (deep-learn Step 0) |
| jackson-richards/GLOSSARY.md (extra) | 309 | 77 | Nothing points to it |
| jackson-richards/.claude/skills/deep-learn/SKILL.md (extra) | 9,961 | 2,490 | On skill invocation |
| jackson-richards/.claude/skills/claims-verification/SKILL.md (extra) | 3,579 | 895 | On skill invocation |
| jackson-richards/deep-learn-SKILL.md (extra, stale copy) | 9,954 | 2,489 | Nothing |
| memory/MEMORY.md | 4,420 | 1,105 | Auto (30 index lines) |
| memory/ 30 topic files | 41,404 | 10,351 | On demand only (docs: topic files are read when relevant) |
| battery-harness/CLAUDE.md + AGENTS.md (extra) | 11 + 13,598 | 3,402 | Auto in Battery and Squire sessions |
| squire-dashboard/CLAUDE.md + AGENTS.md (extra) | 11 + 21,795 | 5,452 | Auto in Squire sessions |
| squire frontend/AGENTS.md, backend/AGENTS.md | 590, 493 | 271 | Auto only when working in those folders |
| squire-dashboard/.impeccable.md (extra) | 3,339 | 835 | Told |
| squire memory dir (7 notes + MEMORY.md 786 B) | 786 index | 197 | Auto (index) in Squire sessions |
| Vault files global CLAUDE.md sends it to (README 2,956; brocard MANIFEST 28,504; brocard CLAUDE.md 9,609; verification-and-skills 18,600; newest handoff 9,936; active-card 2,691) | 72,296 | 18,074 | Told |

Subfolder CLAUDE.md files in the project: 4 found (Battery root, squire-dashboard, frontend, backend). Each is 11 bytes, `@AGENTS.md`.

### Totals that load before the first word of a session [Sourced sizes, Inference on what loads]

| Session started in | Auto bytes | ~Tokens | Built from |
|---|---|---|---|
| jackson-richards (this project) | 27,300 | 6,825 | global 17,314 + project 2,046 + MEMORY.md 4,420 + Jackson Voice 3,520 |
| battery-harness | 34,443 | 8,611 | global + Battery AGENTS 13,598 + stubs + Voice; project CLAUDE.md excluded by Battery `.claude/settings.local.json` `claudeMdExcludes`; no MEMORY.md for this folder |
| squire-dashboard | 59,081 | 14,770 | global + jackson-richards CLAUDE.md + Battery AGENTS + Squire AGENTS 21,795 + stubs + Squire MEMORY index 786 + Voice |

### What the files then tell the assistant to read first [Sourced]

- Always (global lines 171, 175): 3,794 B.
- In this project (CLAUDE.md line 3 and 7): HANDOFF 16,826 + PROFILE 2,409 = 19,235 B.
- Any teach/explain request (deep-learn Step 0): skill 9,961 + RESOURCES 1,360 + EVIDENCE 12,574 = 23,895 B.
- Design work: TASTE 12,831 B.
- "WLU coding or mentorship task" (global line 11): 41,069 B, then handoff + active-card 12,627 B, then the 18,600 B rule file that 13 lines of the global file point to.
- Memory note read-everything-before-replying.md line 16: every file in the workspace, unbounded.

Worst case before the first reply is about 132,000 B (about 33,000 tokens), not counting read-everything. [Inference: sum of the above]

## 2. Findings

**49 findings (14 high, 21 med, 14 low)**

Severity key: HIGH = very likely a cause of repeated rule-breaking or a hard conflict. MED = adds load, confusion or drift. LOW = tidy-up.

---

### HIGH

**F01. HIGH. The global file is a WLU/Rubrix contract and loads into every project.**
- File: /Users/andre.richardson/.claude/CLAUDE.md lines 11, 13-15, 17, 19, 23-38, 81, 138-161.
- Excerpt: "This laptop is currently scoped to web-lightning-ui (WLU) work." Also line 19: "When Jackson begins work with a new team, additional project-scoped contracts will be added to this section. Leave open for that future adaptation." Memory note rubrix-deprecated-for-battery.md line 11: "Rubrix will be deprecated in favor of battery".
- Why: [Sourced] the Review Mode (lines 147-154), the Testing Defaults (getByRole order, lines 156-161), TL Authority (line 81), vault receipts (33-38), the vault resume rules (21-31) and 29 absolute vault paths (2,146 B) are WLU/Rubrix. [Inference] Most of the 17 KB applies to none of the work Jackson does now (Battery, Squire, learning workspace), yet it is "in force" every session. The file has no way to say "ignore for non-WLU projects"; line 11 says the laptop is scoped to WLU, which is no longer true.
- Fix: Cut the global file to a short universal core (name, voice, verify, git, helpers; target under 60 lines). Move the WLU/Rubrix material to a WLU-only file: `web-lightning-ui/CLAUDE.md` or `~/.claude/rules/wlu.md` with a `paths:` filter (docs: path-scoped rules load only when matching files are used, memory.md line 88). Delete line 19.

**F02. HIGH. A live Stop hook blocks the words the global file orders the assistant to use.**
- Files: /Users/andre.richardson/.claude/CLAUDE.md lines 14, 15, 17, 81, 161; /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/hooks/stop-verify.sh line 25; registered in /Users/andre.richardson/.claude/settings.json `hooks.Stop[0].hooks[3]`.
- Excerpt (hook): `hit=$(printf '%s\n' "$msg" | grep -ioE '\b(broker|brocard)\b' | head -1)` then it emits `{"decision":"block", ... "banned dead-name leak detected"}`. Excerpt (global line 14): "`.../components/brocard/MANIFEST.md` — anti-drift contract".
- Why: [Sourced] the hook blocks any final reply containing "broker" or "brocard". [Sourced] the global file requires reading brocard files, naming the `broker` skill, and ending vault edits with a receipt whose path contains `components/brocard/`. [Inference] Any reply that cites what it was told to read is blocked and re-written, which doubles token spend and reads as "the assistant keeps breaking rules". One source forbids what another source requires.
- Fix: Decide which side is canon. If Rubrix is deprecated, remove the global lines above and drop `stop-verify.sh` from settings.json; if Rubrix stays, delete the hook. Do not keep both.

**F03. HIGH. At least five different "canonical resume" sources, two of them months old.**
- Files: global CLAUDE.md lines 27-28; active-card.md (modified Jun 18 2026; its header reads "Latest checkpoint — RESUME HERE (15m ... 2026-06-16)"); newest vault handoff 2026-10-22-session-handoff.md; Squire memory squire-handoff-2026-11-02.md; Battery AGENTS.md line 71; jackson-richards CLAUDE.md line 3; jackson-richards/.claude/handoffs/LATEST.md.
- Excerpts: global line 27: "Read the newest handoff in `.../rubrix/session-memory/handoffs/` ... This is the canonical resume file." Squire memory: "After any reset, read `sq-private/notes/HANDOVER-2026-11-02.md` first". Battery line 71: "Save it in the project's private notes".
- Why: [Sourced] after `/clear` the global file sends the assistant to a 2026-10-22 handoff for the old `~/squire` folder and to a June WLU checkpoint, while Squire's own memory and Battery's rule say a different file wins. [Inference] The assistant "resumes" from state that is out of date, then contradicts what Jackson said last. Global line 25 also says to "treat the prior conversation as unbroken", which makes stale state worse.
- Fix: One resume pointer per project, written in that project's own CLAUDE.md or AGENTS.md. Delete global lines 21-31 (or scope them to WLU). Delete or archive active-card.md's June checkpoint.

**F04. HIGH. Required reading at the start of a task is large, stacked and likely to be skipped.**
- Files: global CLAUDE.md lines 11-15, 45, 171, 175; CLAUDE.md line 3 and 7; deep-learn SKILL.md lines 12-18; memory read-everything-before-replying.md line 16.
- Excerpt: "Before any WLU coding or mentorship task, read IN ORDER:" (three files, 41,069 B); "Skill-first check before every task"; "Before any analysis, review, or code: read `~/.claude/contract-enforcement.md`"; "Read HANDOFF.md in full before doing any work."
- Why: [Sourced] sizes in section 1: up to about 132,000 B before the first reply. [Inference] "mentorship" also matches the teaching work in this project (no definition), so ordinary teach requests can trigger the 41 KB WLU read. Under load the likely outcome is a partial read; the same files then say a partial read is "a broken deliverable" (contract-enforcement.md line 14), so the assistant is set up to fail its own rule.
- Fix: Put only 3 to 5 lines of must-know rules in auto-loaded files. Turn every "read X first" into a pointer with a trigger ("only when editing WLU code") and a size limit. Remove "mentorship" from line 11.

**F05. HIGH. "Read every file in the workspace" cannot be done and conflicts with other rules.**
- File: memory/read-everything-before-replying.md line 16; also line 21.
- Excerpt: "before the first substantive reply of a session, Read every file in the workspace in full (PROFILE, EVIDENCE, RESOURCES, both skills, all of hooks-build including research/source/*.md, all checks receipts, plugin code and tests)."
- Why: [Sourced] `hooks-build/research/source/hooks.md` alone is 3,853 lines (HANDOFF line 77); `checks/` has 98 files; the workspace also has `agent-workspace/`, `drafts/`, `pv-arichards/` (Squire `his-words-all.md` is 527,673 B). [Inference] The rule was written 2026-09-24 for a small folder and was never narrowed. It also conflicts with memory orchestrate-dont-do-hard-work.md line 16 ("Any reading ... goes to agents"), with quality-over-speed.md line 47 ("Targeted read acceptable when"), and with Battery line 83 ("Rethink anything wasteful"). Line 21 links two notes that do not exist (F36).
- Fix: Replace with a bounded rule: "Before the first reply, read the files the request names and the files CLAUDE.md names, in full; for anything else, read the part you need and say so." Delete the rest.

**F06. HIGH. Two incompatible instructions about how Jackson should be spoken to.**
- Files: global CLAUDE.md lines 115-118; jackson-richards CLAUDE.md lines 15, 24; Battery AGENTS.md lines 29-31; Jackson Voice lines 7, 43; PROFILE.md line 18; talk-simply.md line 8.
- Excerpts: global 115-116: "Treat Jackson as a technical peer in CS background ... Do NOT wrap explanations in 'imagine you're new' or 'in plain English' framing". Voice line 43: "TLDR layman's only speech." Battery line 31: "Write in plain, nontechnical words. Do not use jargon." Global line 118: `Term (one-line definition; concrete instance in our system)` versus CLAUDE.md line 15: "Idea first, word second. Explain in plain language, then give the field's term as a label for it."
- Why: [Sourced] one source says peer level and term-first with a definition in brackets; four say beginner level, plain words, and term last. [Inference] Whatever the assistant writes breaks one of them. The global file is also the oldest of these (the voice file and AGENTS rules are dated 2026-10-30 to 2026-11-02).
- Fix: Delete global lines 113-122 (the Term-definition rule). State once, in the Jackson Voice file: plain words first, term second as a label.

**F07. HIGH. Five rules each claim the first line of a reply.**
- Files: Jackson Voice lines 12, 14; gold-standard.md line 16; Battery AGENTS.md line 75; global CLAUDE.md line 149; /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/hooks/speak-style-gate.sh lines 41-47.
- Excerpts: Voice: "Lead with your position immediately." gold-standard: "every reply to a task-shaped prompt opens with the repeat-back (one to three sentences)". Battery: "stop and tell Jackson at the top of that same reply". Global: "Findings first. Summary second." Hook (log-only): `no "Bottom line:" lead on a %s-word reply`.
- Why: [Sourced] position, repeat-back, failure notice, findings and "Bottom line:" cannot all be first. CLAUDE.md line 23 ("no preamble") and line 26 ("Don't explain his own points back to him") argue against the repeat-back.
- Fix: Write one ordered rule in Jackson Voice, for example: 1) any failure notice, 2) position, 3) support. Delete the repeat-back from gold-standard.md or restrict it to "before building a plan, in plan files, not in chat".

**F08. HIGH. Required reply parts add up to more than any reply can carry.**
- Files: Jackson Voice lines 17, 21, 30-33; global CLAUDE.md lines 35-38, 47; Battery AGENTS.md lines 63, 67, 87; deep-learn SKILL.md lines 59, 89-92; gold-standard.md line 16.
- Excerpts: "Give confidence (low/medium/high) and what would change your mind." "Separate empirical claims from value judgments. Label which is which." "Always, before answering: check whether your last response drifted ... say so in one line." "End every message with a section titled 'Questions for you'." "END that response with a receipt".
- Why: [Sourced] each reply is asked to carry, at once: a confidence line, a per-claim label (F11), an empirical/value label, a drift line, "(mine)" marks, a vault receipt, a "Questions for you" section and a repeat-back, while also being "Terse and declarative, no filler" (CLAUDE.md line 23) and "TLDR" (Voice line 43). [Inference] Something is always dropped; Jackson sees that as a broken rule.
- Fix: Rank them. Keep: position first, plain words, one claim label scheme, "Questions for you" only when there are questions. Move the rest (drift line, confidence, empirical/value labels) to on-request only ("drift check" is already a command, Voice line 37).

**F09. HIGH. How to handle a correction is stated two opposite ways.**
- Files: Jackson Voice line 12; contract-enforcement.md line 16; gold-standard.md line 12; global CLAUDE.md line 111.
- Excerpts: Voice: "Use your mistakes as evidence of what you must correct in your processes versus telling me about them." contract-enforcement: "CORRECTION received: old wrong answer explicitly named before correction stated." global 111: "Correction from user: adapt immediately."
- Why: [Sourced] one says do not tell him about mistakes, the next says name the old wrong answer first, and gold-standard says log it and propose the fix for approval before applying.
- Fix: One rule: "On a correction: one line naming what was wrong, then the fix; log process failures in a file, not in chat." Remove the other two.

**F10. HIGH. Three question formats, and Battery contradicts itself.**
- Files: Battery AGENTS.md lines 39 and 87; interview-format.md line 15; questions-with-a-guess.md line 8; talk-simply.md line 8; grill-options-pros-cons-fixes.md line 15.
- Excerpts: Battery 39: "ask about every word ... one question per message". Battery 87: "End every message with a section titled 'Questions for you'. Put every question there and nowhere else ... short answer choices and a suggested default". interview-format: "ONE question per message ... HYPOTHESIS and CONFIDENCE ... each option at equal depth ... a hybrid ... recommendation". questions-with-a-guess: "short choices ... always end it with 'My guess: X'". grill: "Pros / Cons / Fix-for-each-con".
- Why: [Sourced] one question per message versus a plural "every question" section; a long form (interview-format, 2026-10-29) versus short forms (2026-10-31); a "suggested default" versus never-the-client.md line 8 ("Defaults in a question are suggestions he can overrule, never settled") versus "Do not make a decision that belongs to Jackson" (Battery 87).
- Fix: Pick one format, newest wins (2026-10-31): one question per message, short choices, "My guess" with a one-line reason, pros/cons/fix only when he must pick between designs. Delete interview-format.md and fix Battery 87 so it says "one question".

**F11. HIGH. Four or more claim-label schemes, none enforced.**
- Files: global CLAUDE.md line 47; jackson-richards CLAUDE.md lines 8-14; Jackson Voice line 21; Battery AGENTS.md lines 23, 63, 67; sources-only-no-training-data.md line 15; deep-learn SKILL.md lines 22-29.
- Excerpts: "Verified claim: `[VV]`. Not verified: `[NV]` before the claim." versus "**[Sourced]** ... **[Inference]** ... **[Judgment]** ... **[Unverified]**". Also "(mine)" and "(note)" (Battery), "[UNSOURCED]" (memory), "UNCHECKED" (CLAUDE.md line 17), confidence low/medium/high (Voice 17).
- Why: [Sourced] in this project both the global scheme and the project scheme load; the two do not map one to one ([VV] has no "inference"). [Sourced] no hook checks labels: `settings.json` registers speak-style-gate, len-backstop, stop-verify (word ban), check_commands_run.py and check_named_skills.py only; the deep-learn-guard plugin the HANDOFF relied on is not installed (installed_plugins.json: 0 matches; HANDOFF line 120 says it never ran live).
- Fix: Keep the project scheme ([Sourced]/[Inference]/[Judgment]/[Unverified]) for the learning workspace and "(mine)" for Squire; delete [VV]/[NV] from the global file. If labels matter, add a hook (F27) rather than another sentence.

**F12. HIGH. No priority order, and three files call themselves supreme.**
- Files: global CLAUDE.md lines 6, 81; quality-over-speed.md line 1; gold-standard.md description (line 3) and line 10; Battery AGENTS.md (none).
- Excerpts: global 6: "Closer repo/file instructions beat this file." global 81: "TL Authority (supreme, global ...)". QoS 1: "# Quality Over Speed — the supreme rule". gold-standard line 3: "supersedes softer phrasings in other memories"; line 10: "No exceptions."
- Why: [Sourced] Only the global file states a priority, and only for itself. No file ranks global CLAUDE.md, project CLAUDE.md, AGENTS.md, the output style, memory notes and skills against each other. Docs (memory.md line 144) say files are concatenated and later content is read last, with no override. [Inference] Where a project rule conflicts with "supreme", the assistant picks arbitrarily.
- Fix: Add one short ladder to the global file, for example: Jackson's message > project AGENTS.md/CLAUDE.md > Jackson Voice > global > memory notes > skills. Remove "supreme" and "no exceptions" wording.

**F13. HIGH. A new rule has no single home, and the capture rules conflict.**
- Files: global CLAUDE.md lines 54, 58-62; rubrix-deprecated-for-battery.md line 15; gold-standard.md line 12; helpers-sonnet-or-haiku.md ("Canon: Battery AGENTS.md"); Battery AGENTS.md line 19.
- Excerpts: global 54: "capture immediately to its canonical home; (2) queue a hook in `.../global/MANIFEST.md` §3.3". rubrix-deprecated: "don't move or extend rubrix rules into new homes". gold-standard #3: "The correction is proposed to him for approval before I apply it".
- Why: [Sourced] A "never/always" must go to the Rubrix vault MANIFEST (deprecated), or into Battery AGENTS.md (where the 2026-10-31 rules actually went), or into memory, or be proposed first. Rules live in at least six places: global CLAUDE.md, project CLAUDE.md, Battery AGENTS.md, Squire AGENTS.md (a copy), memory notes, skills. [Inference] This is why the same rule is restated in 3 places with different strength (F20, F21).
- Fix: State one destination rule in the global file: "Rules that apply to one project go in that project's AGENTS.md; rules for every project go in ~/.claude/CLAUDE.md; memory holds only facts about Jackson." Delete lines 51-62 as written.

**F14. HIGH. HANDOFF.md is a month stale yet must be read in full before any work.**
- Files: jackson-richards/CLAUDE.md line 3; HANDOFF.md lines 3, 49, 91, 120, 158, 166.
- Excerpts: CLAUDE.md: "Read `HANDOFF.md` in full before doing any work." HANDOFF line 158: "**Andre decides:** redesign to structured citations (recommended), or run the v0.5 live acceptance first." Line 120: "No live logged-in session has ever run these hooks."
- Why: [Sourced] dated 2026-09-24; it describes the Cowork-to-Claude-Code move, a hook plugin that is not installed (F11), a `check-claims` skill that is now `claims-verification`, and "open" decisions that Jackson has not touched since (current work is Battery/Squire and harness audits). [Inference] 16,826 B read first each session pulls the assistant toward hook-plugin work he has moved past, and its 16 rules duplicate CLAUDE.md "Always".
- Fix: Replace HANDOFF.md with a 20-line current-state file, or mark it archive and delete CLAUDE.md line 3. Keep only the rules that are not already in CLAUDE.md.

---

### MEDIUM

**F15. MED. Battery's rules are copied word for word into Squire's file and load twice in Squire sessions.**
- File: squire-dashboard/AGENTS.md lines 6-76 (12,926 B); battery-harness/AGENTS.md lines 21-87 (12,897 B).
- Excerpt: "Copied word for word from Battery's `AGENTS.md` ... because a parent folder's imports may be disabled in Claude Code".
- Why: [Sourced] the docs copy (memory.md line 144) says ancestor CLAUDE.md files are loaded and concatenated, and imports from user-written project files are followed. [Inference] a Squire session therefore holds the same 12.9 KB twice (Battery's, then Squire's copy), plus a drift test (`tools/test_battery_rules.py`) to keep the copy in sync. Duplicate text raises the chance that two near-identical rules are read as two rules.
- Fix: Delete the copy (Squire lines 5-76). If a parent import really is disabled in some tool, import it with one `@../../AGENTS.md` line instead of pasting.

**F16. MED. Memory notes repeat AGENTS.md rules, and they sit in the wrong project's memory.**
- Files: memory/helpers-sonnet-or-haiku.md, git-writes-need-jacksons-yes.md, plans-three-drafts-max.md, never-the-client.md, work-from-the-record.md, tests-prove-jacksons-asks.md, alias-only-tracked-files.md, figma-skills-first.md, talk-simply.md; Squire memory never-idle.md, never-reask.md, evidence-first.md, a11y-out-intuitive-design.md.
- Excerpt: helpers-sonnet-or-haiku.md: "Canon: Battery `AGENTS.md` rule 'Helpers run on Sonnet or Haiku'." git-writes: "Written into Battery's and Squire's `AGENTS.md`."
- Why: [Sourced] each is stated in the note, in Battery AGENTS.md and (for the Battery rules) again in Squire AGENTS.md; Squire sessions use a different memory folder (7 notes, 786 B index), so these 9 notes load in jackson-richards sessions, where they do not apply, and do not load in Squire sessions, where they do. Squire's own memory repeats four Squire AGENTS.md rules (lines 81-94).
- Fix: Delete the memory notes that say "written into AGENTS.md". Keep memory for facts only (name, preferences with no other home).

**F17. MED. Rules Jackson stated as global live only in project-scoped files.**
- Files: memory/no-coauthor-lines.md line 8; git-writes-need-jacksons-yes.md line 8 ("in any repository"); user-name-jackson.md; helpers-sonnet-or-haiku.md.
- Excerpt: "no `Co-Authored-By: Claude …` line and no `noreply@anthropic.com` in any commit message".
- Why: [Sourced] the global file has none of these; Battery AGENTS.md has the git rule but not the co-author rule; only Squire AGENTS.md line 122 has it. The harness attribution reminder tells the assistant to add a Co-Authored-By line unless a CLAUDE.md or memory rule says otherwise, so in WLU, Battery or any other folder the line gets added. [Inference]
- Fix: Add 3 lines to the global file: no co-author/attribution lines, git writes need his yes, call him Jackson.

**F18. MED. Iteration limits disagree (1, 3, or "until nothing new").**
- Files: HANDOFF.md line 56; Battery AGENTS.md line 59; plans-three-drafts-max.md lines 8, 10.
- Excerpts: HANDOFF: "Eight retry loops is 'way too many.' One revision, then stop." Battery: "If the third draft does not pass, stop and tell Jackson what is still open." and, in the same rule: "fix everything they find, and repeat until a full round finds nothing new."
- Why: [Sourced] a cap of 1, a cap of 3, and an uncapped loop sit in the same rule set (the last two inside one paragraph).
- Fix: One sentence: "Three drafts at most per plan; the pre-review scripted checks may repeat until clean, but do not count as drafts." Delete HANDOFF rule 11.

**F19. MED. Helper model rule conflicts.**
- Files: helpers-sonnet-or-haiku.md line 8; orchestrate-dont-do-hard-work.md line 18; gold-standard.md line 11.
- Excerpts: "Opus or stronger only after asking Jackson and getting a yes." versus "opus/high only for adversarial verification where a wrong verdict costs him."
- Why: [Sourced] one needs a yes, the other grants Opus without one.
- Fix: Delete the Opus clause from orchestrate-dont-do-hard-work.md (the 2026-10-31 rule is newer).

**F20. MED. The verify rule is stated at different strengths in 6 places.**
- Files: global CLAUDE.md lines 43, 46; contract-enforcement.md line 7; jackson-richards CLAUDE.md line 14; Battery AGENTS.md lines 23, 79; sources-only-no-training-data.md line 11; work-from-the-record.md line 8.
- Excerpts: global 46: "Every factual claim needs source: file+line, search result, command output, git output, or URL." CLAUDE.md 14: "A remembered source counts as [Unverified]." Battery 79: "Every sentence you give Jackson ... rests on evidence you opened this session." sources-only: "Do not use your training data for a single thing."
- Why: [Sourced] strengths run from "graded by cost of error" (global 43) to "every sentence" and "not a single thing". [Inference] The strongest wording cannot be followed (F31), so the assistant learns to treat all of them as soft.
- Fix: One sentence in Battery AGENTS.md and the global file: "Name the source you opened this session for each fact Jackson will rely on; mark the rest unchecked." Drop the other versions.

**F21. MED. "Ask, never assume" is in 9 places; one copy is under the wrong heading and is garbled.**
- Files: global CLAUDE.md lines 42, 77, 90; CLAUDE.md line 14 (via "Fetch a source"); Battery AGENTS.md line 39; memory ask-before-building.md, read-everything-before-replying.md line 19, sources-only-no-training-data.md, adversarial-collaborator.md line 19.
- Excerpt: global line 77 (under the "### Pre-mortem" heading): "Before starting ANY task that involves building, speccing, or planning: state your scope interpretation in one sentence and say 'copy that' only if Jackson confirms it."
- Why: [Sourced] line 77 is inside the Pre-mortem section though it is a different rule; "say 'copy that' only if Jackson confirms" does not say who says it. It also conflicts with Squire AGENTS.md line 82 ("When the next step needs nothing from him, do it"), because line 77 applies to ANY building task, with no exemption when the request is already clear.
- Fix: One rule, under its own heading: "If the request leaves what to build or how far to go unclear, ask first; otherwise proceed." Delete the other 8.

**F22. MED. Stale or non-resolving references in the global file.**
- File: /Users/andre.richardson/.claude/CLAUDE.md.
- Line 76: `agentic/wlu/rubrix/council/seats/auditor.md`: [Sourced] `agentic/wlu` does not exist; the file is at `agentic/rubrix/components/council/seats/auditor.md`.
- Line 90: `rubrix/config/rules/verification-and-skills.md`: [Sourced] does not resolve; real path is `agentic/rubrix/global/config/rules/verification-and-skills.md`.
- Lines 43 and 128: "Enforced by Check 9", "trip the rubrix Stop hook (`rubrix-stop-verify.sh` Check 5 ...)": [Sourced] that script exists in the vault (`agentic/rubrix/global/hooks/`), but settings.json registers a different `stop-verify.sh`; the rule file itself (verification-and-skills.md line 37) says to refer to a check by name, not position number.
- Lines 17, 81, 161: "`broker` skill": [Sourced] `~/.claude/skills/broker` is a dead symlink to `.../agentic/wlu/rubrix/broker`. Ten symlinks in `~/.claude/skills` are dead (broker, caveman-compress, self-improving-agent, phoenix-evals, eval-audit, eval-driven-dev, llm-obs-trace-rca, post-mortems-retrospectives, postmortem-writing, research-synthesize).
- Line 127: "per CODE/FIX format": [Sourced] no such format found in the vault rule files (grep of `agentic/rubrix/global` for "CODE/FIX": no hit).
- Line 154: `pr-review-toolkit:review-pr`, `code-review:code-review`: [Sourced] installed (installed_plugins.json) but settings.json `enabledPlugins` lists only frontend-design and figma. [Unverified] whether they still resolve.
- Line 45: `skill-creator` (bare name): [Sourced] no folder in `~/.claude/skills`; the plugin is `skill-creator@claude-plugins-official`, not enabled.
- Fix: Correct the two paths or delete the lines; remove "Check N" and `broker`; fix or delete the dead symlinks.

**F23. MED. Squire/Battery instruction files point at files that are not there.**
- Files and lines: Squire AGENTS.md line 105 `docs/specs/spec-later.md`; line 108 `workspace/research/record.md`; .impeccable.md line 3 `design/scene/SPEC.md`; Battery AGENTS.md line 13 "one `GLOSSARY.md` at the root, ADRs in `docs/adr/`"; TASTE.md lines 33-35, 45 `squire/HANDOFF.md`; Squire memory squire-handoff-2026-11-02.md `sq-private/tools/harvest-his-words.py` versus Squire AGENTS.md line 91 `../../tools/harvest_his_words.py`.
- Why: [Sourced] each checked with `ls`: spec-later.md, record.md, design/scene/SPEC.md, Battery GLOSSARY.md and docs/adr, and squire/HANDOFF.md (now `sq-private/notes/HANDOFF.md`) do not exist. Both harvest scripts do exist, with different names and paths. [Inference] The assistant is told to read files that are not there, and a "fail closed" rule (Battery 75) then says to stop and report, creating false alarms.
- Fix: Fix the six paths; pick one harvest script and delete the other.

**F24. MED. A self-made rule sits in the always-loaded Squire file.**
- File: squire-dashboard/AGENTS.md line 91.
- Excerpt: "(mine, common sense: added after the 2026-11-02 audit of his mid-turn messages found words missing from the specs; for Jackson to confirm or change.)"
- Why: [Sourced] never-the-client.md line 8 says a "(mine)" decision "is a placeholder to correct: stop, cut it out, and put it to Jackson as a question". The rule is in force every Squire session while still unapproved.
- Fix: Ask Jackson; if he says yes remove the "(mine ...)" tag, if no delete lines 90-91 and the "Before you start" lines that depend on it (115, 119).

**F25. MED. "Name the source with file and line" conflicts with "no file paths".**
- Files: Battery AGENTS.md line 23; global CLAUDE.md line 35-36; talk-simply.md line 8.
- Excerpts: "Name the source (file and line, command output, or link)." versus "No file paths, version numbers, tool names or extras unless he needs them to decide."
- Why: [Sourced] one requires paths in every claim; the other bans them from chat. talk-simply gives an exception ("unless he needs them to decide") that nothing defines.
- Fix: One line: "Put file and line in a short 'Sources' line at the end; keep the body in plain words."

**F26. MED. "check" and "review" each trigger more than one procedure.**
- Files: jackson-richards CLAUDE.md lines 7 and 27; claims-verification SKILL.md lines 2-3; deep-learn SKILL.md line 3; global CLAUDE.md lines 140-154; Jackson Voice lines 37-38.
- Excerpts: CLAUDE.md 7: "use the `deep-learn` skill ... 'wait' or 'check' request". CLAUDE.md 27: "'check' means an independent audit with a receipt." claims-verification: "Use when he types /claims-verification, says 'check'". Global: "Any message starting with `review` ... auto-invokes Review Mode". Voice: "When I type 'drift check', audit your last 3 responses".
- Why: [Sourced] "check" fires two skills (a lesson tutor and an auditor) and overlaps "drift check"; "review" fires WLU Review Mode (visual parity, test quality, "over-legacy carryover") on non-WLU work.
- Fix: "check" = claims-verification only; remove "check" from deep-learn's trigger list and CLAUDE.md line 7; scope Review Triggers to WLU.

**F27. MED. "Anything saved or built on gets checked by a separate agent" is unbounded and unenforced.**
- Files: jackson-richards CLAUDE.md line 17; HANDOFF.md lines 47-49; gold-standard.md line 22.
- Excerpt: "Anything saved or built on gets checked by a separate agent, which leaves a receipt in `checks/`." gold-standard: "they must be under the hook enforcement that fact-checks them".
- Why: [Sourced] `checks/` holds 98 files; no hook enforces receipts (the deep-learn-guard plugin is not installed, F11). "Saved or built on" has no boundary, so every file write qualifies. [Inference] It is either ignored or run on everything.
- Fix: Define the scope (for example: lessons, cheat sheets, evidence entries, audit reports) in one line, and install or write the hook that checks for the receipt; otherwise delete the "hook enforcement" claim.

**F28. MED. deep-learn conflicts with the voice rules and costs a lot per use.**
- File: .claude/skills/deep-learn/SKILL.md lines 14, 69, 71-91, 130.
- Excerpts: "**Tone:** warm, direct, and on his side." "Start every session with 2–3 recall questions on earlier topics before new material." A 13-part lesson shape. Step 0: read PROFILE, RESOURCES, EVIDENCE.
- Why: [Sourced] Voice line 16: "No praise or validation before analysis." CLAUDE.md line 23: "No filler, no preamble". Step 0 is 23,895 B for every teach request, even a "wait" (a re-pitch of one idea). [Inference] On a one-line "wait" the full read is skipped or the reply is delayed.
- Fix: Cut the lesson shape to the 5 parts Jackson uses; make Step 0 read only PROFILE.md unless writing a new lesson; remove the "warm" tone line.

**F29. MED. Project CLAUDE.md is switched off in Battery but on in Squire.**
- Files: battery-harness/.claude/settings.local.json; squire-dashboard/.claude/settings.json; jackson-richards/CLAUDE.md.
- Excerpt: `"claudeMdExcludes": ["/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md"]`.
- Why: [Sourced] the exclusion is in Battery only. [Inference] Squire is under Battery, but a Squire session starts from Squire's own settings, so the learning-workspace rules (claim labels, deep-learn, "check") load there and not in Battery. No file says this is intended.
- Fix: Add the same exclusion to Squire's settings, or better, move the "Talking to Jackson" section to the global file and shrink the project file to learning-workspace rules.

**F30. MED. The global file breaks its own "keep canon files lean" rule.**
- File: global CLAUDE.md line 93 and whole file.
- Excerpt: "Keep canon files lean — pointer, not prose; <500 lines, ≤15 rules".
- Why: [Sourced] 93 bullets; 29 repeated absolute paths (2,146 B); the same pointer "Full: .../verification-and-skills.md" appears 13 times; 10 uses of "canonical", 6 of "ALWAYS" and 23 of "never"/"NEVER" (emphasis inflation). The docs (memory.md line 88) say longer files reduce adherence.
- Fix: Reduce to the F01 core; define the vault path once.

**F31. MED. Rules that cannot be followed or checked.**
- Excerpts and files:
  - quality-over-speed.md line 3: "NEVER sacrifice quality, accuracy, or efficiency for anything."
  - gold-standard.md line 12: "Every junction where thought, logic or common sense lapsed is logged".
  - Jackson Voice line 36: "Approximate the count from the transcript." (every 4th response audit)
  - Jackson Voice line 20: "Hedge only where uncertainty is real."
  - global CLAUDE.md line 48: "No window-context fraction sold as the whole truth."
  - Battery AGENTS.md line 79: "Every sentence you give Jackson ... rests on evidence you opened this session."
  - Battery AGENTS.md line 83: "check it for waste".
  - sources-only-no-training-data.md line 11: "Do not use your training data for a single thing."
  - contract-enforcement.md line 8: "have I read every relevant source file in full" ("relevant" undefined).
- Why: [Inference] none has a test a hook or a reader could run; the assistant cannot count its own replies, cannot avoid using trained language ability, and cannot tell when "waste" begins. Unfollowable rules train the assistant that rules are optional.
- Fix: Replace each with a checkable form (for example: "End with a sources line listing each file opened"; "Run `drift check` only when Jackson types it").

**F32. MED. The "ready to compact" rule is a 3,449-character paragraph with ten conditions.**
- Files: Battery AGENTS.md line 71; Squire AGENTS.md lines 59 and 119.
- Excerpt: "Say 'ready to compact' only when all ten hold, and name any that are open: (1) a file of every message Jackson wrote is rebuilt ... (10) the active plan records every answer and every finished step."
- Why: [Sourced] one line holds the whole handoff procedure; condition 1 rebuilds a 527 KB words file, condition 4 needs a fresh reviewer, condition 6 needs a second reviewer. [Inference] Under context pressure this is the rule most likely to be done partly, and the global resume rules (F03) point elsewhere.
- Fix: Move it into the `jx-handoff` skill (which already exists) as a numbered checklist; leave a 2-line pointer in AGENTS.md.

**F33. MED. Jackson's name is wrong in living files, against his own rule.**
- Files: MEMORY.md lines 3, 6, 9, 11-14, 18; PROFILE.md line 1; .claude/skills/deep-learn/SKILL.md (about 20 uses); claims-verification SKILL.md (lines 3, 8, 68); EVIDENCE.md lines 218-226; RESOURCES.md; .impeccable.md lines 3, 8.
- Excerpt: user-name-jackson.md line 8: "Use Jackson in replies and in new or living rule files. Quoted history (his past words, older records) stays as written."
- Why: [Sourced] the skill that generates replies says "Andre" throughout, so every taught answer addresses him by his middle name.
- Fix: Replace "Andre" with "Jackson" in the two skills, PROFILE.md and the MEMORY.md index lines.

**F34. MED. Memory notes that are one-off facts or dated lists.**
- Files: squire-work-order.md lines 8-21; figma-skills-first.md line 8; taste-baseline.md.
- Excerpts: squire-work-order: "**Changed later 2026-10-31:** home-screen proof is now FIRST"; "`~/.claude/plans/tingly-riding-seal.md` still says `web/`"; "13 practice git folders in the temp scratch area". figma-skills-first: "personal account (andrerichards.dev), team on Professional, Full seat (whoami 2026-10-31)".
- Why: [Sourced] a priority list with patch notes is state, not memory; the account detail is a dated fact, and the note repeats Squire AGENTS.md line 113. taste-baseline.md only points at TASTE.md (that is correct as a pointer).
- Fix: Move squire-work-order.md into `sq-private/notes/` as a handoff; trim figma-skills-first.md to the rule; keep taste-baseline.md.

**F35. MED. deep-learn exists twice and the root copy points to a skill that no longer exists.**
- Files: jackson-richards/deep-learn-SKILL.md line 51; HANDOFF.md lines 44, 49, 91.
- Excerpt: "use the brief in `check-claims` Step 3" versus the live file: "use the brief in `claims-verification` Step 3".
- Why: [Sourced] `diff` shows that one line differs; `.claude/skills/check-claims/` does not exist. HANDOFF line 91 lists it as a real path. [Inference] anyone following HANDOFF types `/check-claims`, which fails.
- Fix: Delete the root copy; replace `check-claims` with `claims-verification` in HANDOFF.md (or retire HANDOFF, F14).

---

### LOW

**F36. LOW. Dangling memory links.** memory/read-everything-before-replying.md line 21: "Related: [[andre-learning-profile]], [[deep-learn-guard-status]]". [Sourced] neither note exists. Fix: delete the links.

**F37. LOW. Unresolvable "this session" examples.** Global CLAUDE.md line 56: "Examples already locked this session: never use `develop`; ... the 10-step Failure Remediation Protocol". Line 62: "SR-007". [Sourced] "this session" was 2026-06-01; "develop" is not explained; the protocol and SR-007 appear only in vault journals/RFCs, not in a rule file. Fix: delete line 56 and the SR-007 reference.

**F38. LOW. Placeholder left in the global file.** Line 19 (see F01). Fix: delete.

**F39. LOW. Jackson Voice has duplicates, meta text and merged headings.** /Users/andre.richardson/.claude/output-styles/jackson-voice.md lines 7, 24-26 vs 39-41, 43, 45-46, 48.
- Excerpts: line 7: "(pasted 2026-11-02)... His vocabulary rule ... 'was for non claude code chats' and is left out here." Lines 24-26 ("Update on new evidence ... When I push back, say which it was. If your answer shifts toward mine, state what caused the shift.") repeat lines 39-41. Line 43: "Tone & Communication Terse, declarative, no filler." Line 48: "For politics, give systemic analysis without false balance."
- Why: [Sourced] three restatements of one rule; headings merged into sentences ("Explanations Layman's terms first", "Career & Mindset Junior → Senior"); a politics rule irrelevant to coding; meta commentary loaded every session (880 tokens).
- Fix: Remove line 7 meta text, keep one copy of the push-back rule, restore headings, drop line 48.

**F40. LOW. rubrix-voice.md is offered but hooks still expect it.** /Users/andre.richardson/.claude/output-styles/rubrix-voice.md (symlink). speak-style-gate.sh lines 41-47 print `no "Bottom line:" lead` to stderr on any reply over 15 words, because the active style is Jackson Voice, not Rubrix Voice. [Sourced] log-only (comment lines 3-4 say form check demoted 9/10). Fix: delete the symlink and the two speak-style hooks, or add "Bottom line:" to Jackson Voice.

**F41. LOW. RTK.md is orphaned and its claims are stale.** /Users/andre.richardson/.claude/RTK.md lines 26-29: "All other commands are automatically rewritten by the Claude Code hook ... Refer to CLAUDE.md for full command reference." [Sourced] no RTK hook is registered in settings.json and global CLAUDE.md never mentions RTK; `rtk` is installed at /opt/homebrew/bin/rtk. Fix: delete RTK.md or add the hook.

**F42. LOW. PROFILE.md has four open intake questions from 2026-09-24.** Lines 51-56. [Sourced] global CLAUDE.md line 64: "Open loops never drop" — this one has sat five weeks. Fix: ask them one at a time or mark deferred.

**F43. LOW. Work email in HANDOFF.md and a company name in RESOURCES.md.** HANDOFF.md line 9; RESOURCES.md line 26. [Sourced] jackson-richards is not a git repository (`git rev-parse` failed), so alias-only-tracked-files.md line 8 does not apply today. [Inference] If this folder is ever tracked, both lines break that rule. Fix: replace with an alias before any commit.

**F44. LOW. TASTE.md grows and has stale "Open" rows.** Lines 3, 52-62. [Sourced] line 3: "never remove a line without his word"; lines 7 and 53-61 hold questions Jackson has since answered in the same section. File is not auto-loaded (loaded on design work only). Fix: move answered rows into the tables with a date; ask for approval to prune.

**F45. LOW. .claude/handoffs/LATEST.md is an empty auto-generated stub.** /Users/andre.richardson/Documents/jackson-richards/.claude/handoffs/LATEST.md ("_No DECISION: lines tagged this session_"). [Sourced] 1,239 B, dated 2026-10-30, opened with a plugin error message. [Inference] It competes with real handoffs as "newest". Fix: delete both files; turn off the SessionEnd hook that writes them.

**F46. LOW. GLOSSARY.md at the project root is mislabeled and unreferenced.** 309 B, titled "# Engineer Direction". [Sourced] deep-learn expects `<topic>/GLOSSARY.md` of terms he can use; nothing in CLAUDE.md points at this file. Fix: rename to ENGINEER-DIRECTION.md or move it into drafts/.

**F47. LOW. Possible large skill roster in context.** [Unverified] This auditor's prompt lists roughly 350 skills (many plugins, "synced"). Each name and description loads at session start. Not measured for the main session. Fix: in a main session, count with `/context`; disable plugins not used (settings.json `enabledPlugins`).

**F48. LOW. "Helper agents for small tasks" conflicts with built-in guidance.** Battery AGENTS.md line 51: "Hand small tasks, research and lookups to a Sonnet or Haiku helper instead of doing them yourself." [Inference] The harness advises doing a handful of tool calls inline; the user rule wins by design, but each spawn adds a brief to write and a result to check (Battery 43, 67). Fix: add "when it takes more than 3 tool calls".

**F49. LOW. gold-standard.md says "no exceptions" and then lists three.** Line 10 "No exceptions." and lines 19-22 "Rulings on the gray zones" (design documents drafted by an agent; small fixes by hand; replies by me). [Sourced] Fix: reword as "Exceptions: the three below."

---

## 3. Contradiction map (pairs that cannot both be followed)

| # | Side A | Side B | Finding |
|---|---|---|---|
| 1 | global line 115-116: peer level, no "plain English" framing | Voice line 43 / Battery 31: layman's only, no jargon | F06 |
| 2 | global line 118: term first, then definition | CLAUDE.md line 15: idea first, word second | F06 |
| 3 | Voice line 12: do not tell him about mistakes | contract-enforcement line 16: name the old wrong answer | F09 |
| 4 | Voice line 12: lead with position | gold-standard line 16: open with repeat-back | F07 |
| 5 | Battery line 39: one question per message | Battery line 87: every question in one section | F10 |
| 6 | interview-format: long equal-depth options | talk-simply / questions-with-a-guess: short choices | F10 |
| 7 | global line 47: [VV]/[NV] | CLAUDE.md line 8-12: [Sourced]/[Inference]/... | F11 |
| 8 | global stop hook (stop-verify.sh): block "brocard" | global lines 14-15, 35: use brocard paths | F02 |
| 9 | global line 54: queue a Rubrix hook | rubrix-deprecated note: do not extend Rubrix | F13 |
| 10 | global line 54: capture immediately | gold-standard #3: propose, wait for approval | F13 |
| 11 | helpers note: Opus needs his yes | orchestrate note: Opus allowed for verification | F19 |
| 12 | HANDOFF 56: one revision then stop | Battery 59: three drafts; and "repeat until nothing new" | F18 |
| 13 | Battery line 23: cite file and line | talk-simply: no file paths | F25 |
| 14 | global line 77: confirm scope before ANY build | Squire line 82: do not idle, just do it | F21 |
| 15 | global line 6 and QoS line 1: "supreme" | gold-standard: "no exceptions" | F12 |
| 16 | global line 27: canonical resume is the vault handoff | Squire memory / Battery 71: canonical is sq-private/notes | F03 |
| 17 | read-everything: read all, myself | orchestrate: reading goes to agents; QoS: targeted reads ok | F05 |
| 18 | deep-learn line 69: warm tone | Voice line 16: no praise or validation | F28 |

## 4. Duplicates and near-duplicates (same rule, different words or strength)

- Never guess / ask first: F21 (9 places).
- Verify and cite: F20 (8 places).
- Do not water down his request: Battery 33-35; adversarial-collaborator.md; optimize-time-never-dilutes-quality.md; quality-over-speed.md line 5-11.
- Helpers on Sonnet/Haiku, git writes, three drafts, never the client, work from the record, test his asks: Battery AGENTS.md, Squire AGENTS.md copy, and a memory note each (F15, F16).
- Accessibility out, never idle, never re-ask, evidence-first: Squire AGENTS.md lines 81-94 and four Squire memory notes (F16).
- Second-agent check: CLAUDE.md line 17; HANDOFF rules 6-7; deep-learn lines 39-61; claims-verification; Battery 43; gold-standard #1.
- Label scheme: CLAUDE.md lines 8-12; HANDOFF line 37-39 (adds "recognized experts, then communities"); deep-learn lines 22-35; EVIDENCE.md line 218. These four differ in source tiers.
- Jackson Voice lines 24-26 repeat lines 39-41 (F39).
- Taste: TASTE.md line 7 and inventive-layouts-not-generic.md; TASTE.md line 79 and Squire AGENTS.md line 94 (accessibility).

## 5. Where the files say which source wins

[Sourced] Only global CLAUDE.md lines 6-7 ("Closer repo/file instructions beat this file. Code beats docs when they conflict.") and line 165 ("User instructions beat skill guidance."). TASTE.md line 65 says newer rows win over older ones. Squire AGENTS.md line 104 says the home-screen spec wins over SPEC.md. gold-standard.md line 3 claims to supersede softer memory notes. Nothing orders project files against Jackson Voice, memory, or skills. See F12.

## 6. Cost at the start of every task and whether it will be skipped

See section 1 and F04. The costliest items, in order: the WLU/Rubrix read chain (41 KB + 12.6 KB + 18.6 KB), read-everything (unbounded), HANDOFF (16.8 KB), deep-learn Step 0 (23.9 KB), the per-task skill-first check (global line 45; a `find-skills` call each task), and the "ready to compact" ten-step test (Battery 71). [Inference] The first two are the ones most likely to be skipped under load; the files then punish the skip (contract-enforcement.md line 14 and 20).

## 7. Memory notes summary

- 30 topic files, 41,404 B; index 4,420 B (within docs limit of 200 lines / 25 KB; memory.md line 547).
- Duplicates of AGENTS.md: F16. Contradictions among notes: F19, F10, F07, F49. Notes that are one-off state: F34. Dangling links: F36. Name use: F33.
- Notes that no longer match files: gold-standard.md line 22 (hook enforcement does not exist), squire-work-order.md (plan path, "web/"), read-everything (workspace now much larger), rubrix-deprecated (still true, but the global file ignores it, F01).

## 8. What I could not check

- [Unverified] The Claude desktop app's non-code chat uses account Preferences and Project instructions stored on Anthropic's side; none are on disk, so I could not read them. Jackson Voice line 7 says a separate rule set exists "for non claude code chats".
- [Unverified] Which skills and plugins load into the main session's context (my prompt lists many; `enabledPlugins` lists two). Not measured; use `/context` in a live session.
- [Unverified] How the harness orders and de-duplicates the Squire session's ancestor files in practice. I relied on the docs copy (memory.md line 144) and file layout, not a live session.
- [Unverified] Whether the SessionStart hook in /Users/andre.richardson/.claude/.claude-manager/session-start-tap.js or plugin hooks inject extra instruction text (the script is minified; it records session IDs only on a quick read).
- Not opened in full: the vault files global CLAUDE.md points to (brocard MANIFEST 28,504 B, catalog.md 108,750 B, pr-standards.md, broker SKILL.md, global MANIFEST). I opened only README.md, active-card.md, the newest handoff head, the section headings of verification-and-skills.md and lines 56-66 of it. Findings about those files' content (beyond existence and size) are [Unverified].
- Not opened: Squire's `squire-design` SKILL.md (17,700 B) and `meeting-grounded-summary` SKILL.md, `jx-*` skills, the other Squire memory note bodies (only the index and one note), `HANDOVER-2026-11-02.md`, `docs/reference/SPEC.md`. Hooks, settings and permissions were read only where they changed instruction behavior (other auditors cover them).
- Not opened: the 98 files in `checks/`, `hooks-build/` sources, `agent-workspace/`.
- I did not test that any hook actually fires. The hook findings (F02, F40) come from reading the scripts and `settings.json`, not from running them.
