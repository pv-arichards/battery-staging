# Adversarial review of drafts/root-fix-plan-2026-11-04.md (version 1, 358 lines), 2026-11-04

Reviewer stance: assume the author is overconfident. No validation, no summary. Plan line numbers are from the current 358-line file.

## Reading depth (what this review did and did not do)

- Read in full: the plan; jackson-repeated-asks.md; instruction-load-audit; both research records; why-drafts-fail; guard-piece-1-spec.md lines 1-30; check3 lines 8-66; tools/predraft_check.py header, R1/P5 and exit code sections; ran the script on the plan.
- Spot-checked about 35 of the plan's cited lines against their content (not all 155). The cited lines in the research, audit, mods and asks files that I opened matched their claim text, except where noted below. Everything not listed as a finding was not found wrong, not proven right.
- NOT in the plan's seven sources but required by the project CLAUDE.md ("For hooks, follow the docs in hooks-build/research/source/", "Read HANDOFF.md in full"): I read targeted parts of hooks-build/research/source/hooks.md (grep/sed, not the whole 3,853 lines) and HANDOFF.md lines 100-125. Findings 2, 5 and 6 rest on those.
- Overlap: findings 3 and 8 repeat points already in checks/2026-11-04-root-fix-plan-atlas.md (items 1, 3, 7, 8) and -glean.md (items 4, 5, 6). The rest are not in those two receipts.

---

## WOULD CHANGE THE PLAN

### 1. Nothing tells Jackson when a check cannot run, and the plan offers "silently" as an option
- Plan lines: 48, 143, 171, 220, 300.
- Contract: "must not fail silently: when a check can't run, he is told."
- Evidence:
  - The only delivery path in the plan is the refusal text, which goes to the model (mods:59 "the model receives the text as an error result"). The model is the agent Jackson says hides failures (asks:27, row 15).
  - Part A line 48 tells him a checker "can be skipped when it crashes". B9 line 220 says it "never passes silently". The two disagree.
  - Line 300 asks him to pick among "block and tell you, let it through and tell you, or let it through silently". His own standing rule already decided this: project CLAUDE.md "Fail closed ... Never pass it, warn only"; audit:66 lists memory `fail-closed-means-tell-jackson`. Re-opening it as a question decides nothing for him and invites the one answer his rules forbid.
  - The documented user-facing channels are not used: `systemMessage` "Warning message shown to the user" (hooks-build/research/source/hooks.md:724, :1067) and `terminalSequence` for a desktop notification (hooks.md:724). His settings already have notifier hooks (audit:28-37).
- Fix: give every gate a direct-to-Jackson path (systemMessage plus the existing notifier) that fires on crash, timeout, and "could not run". Delete "silently" from the question. Rewrite Part A line 48 to say what happens, not that it can be skipped.

### 2. The fail-closed design uses the wrong mechanism, and the docs the project requires answer what the plan calls unknown
- Plan lines: 143, 171, 197 (piece two b), 220, 228-236 (B10), 167, 188.
- Evidence (all hooks.md, the project's own local copy):
  - Exit 1 and exit 127 let the action through: hooks.md:784, :867, :873 ("Exit code 1 ... is a non-blocking error ... If your hook is meant to enforce a policy, use exit 2"). Plan line 143 calls this "a likely reading ⁱⁿᶠ".
  - A timed-out PreToolUse command hook does not block (hooks.md:877-879). A wrapper that "turns any nonzero code into exit 2" cannot help when the wrapper is killed or never starts.
  - The documented fail-closed switch is `onFailure: "block"` (hooks.md:939-949, :969): "a PreToolUse failure blocks the tool call". The plan never mentions it. B7 line 171 and B9 line 220 promise timeouts block; the plan's mechanism cannot deliver that.
  - Matching the Agent tool is documented (hooks.md:1735). `session_id` is a common input field (hooks.md:732). So B10 items 1, 2 and 7, probes (a-exit codes) and (h), are answered locally, not unknown.
  - Hooks from every settings file, including `~/.claude/settings.json`, are held back in interactive sessions until the folder's trust dialog is accepted (hooks.md:4175). Cloud sessions do not read `~/.claude/settings.json` (hooks.md:251). Neither appears in B7. "Every project" (contract) is false for both.
- Fix: put `onFailure: "block"` on every gate; keep the wrapper only for internal timeout. Add "untrusted folder" and "cloud session" to B7 and to what Jackson is told. Cut probes the docs answer; keep only (c), (d), (e), (f) style probes that the docs leave open.

### 3. The ENFORCED review gate refuses only reviews that announce themselves, and passes form not truth
- Plan lines: 100, 111, 139-145, 217, 221.
- Evidence:
  - The trigger is the words "review, check or audit" plus a `DRAFT:` path the launching agent writes itself (line 141). The path that gets checked is not tied to the file the reviewer is told to read, so a brief can say `DRAFT: <old clean file>` and review a different one. The plan admits "words can be avoided" and still labels the row ENFORCED. Other routes skip the Agent matcher: resume and SendMessage continue pass through (check3:8, spec1 "resume pass-through"), forked skills have "no hook point" (spec1:25), the main agent reviewing its own draft (plan line 145 admits).
  - Stop-at-three is read from the draft's own title "version N" (script:501-521). Live check: three receipts now exist for this plan (atlas, glean, claims), and the script prints "0 receipt(s) in checks/ name this draft" because it matches the string `root-fix-plan-2026-11-04.md` in a receipt's first 60 lines (script:513) and the claims receipt omits the `.md`. Rename the draft or reword the receipt and the counter resets.
  - What the gate checks is form. P2 passes any citation whose line exists and is not blank (script behavior; drafts-fail:113 "does not prove they catch the real defects of other drafts"). From the plan's own source, drafts-fail:38-49, first-time findings that a script alone handles are quote or citation mismatch 147 and patch damage 31, which is 178 of 1,012 (17.6%). Cases left out (217) and the human-or-agent causes are not scriptable (drafts-fail:13).
  - No backtest: piece two acceptance (line 199) lists results on three drafts; nobody runs the script on the 95 receipts' drafts and counts how many of the 1,101 findings it would have flagged.
- Fix: label the row "ENFORCED for launches that carry a DRAFT line; the rest REMINDER". Have the hook scan the whole brief for every .md path under drafts/ and require each to pass. Key the counter on a lineage id the wrapper writes (a receipt file), not the title. Add a backtest of the script against the existing receipts before claiming any benefit.

### 4. Coverage of the 30 repeated complaints: 12 mapped, 2 set aside, 16 unmentioned, and the plan does not say so
- Plan lines: 115, 117, 45-48.
- Evidence: line 117 maps asks rows {2,6,13,26,27} + {13,27} + {8} + {4,6,7} + {1,5,14,16} = 12 distinct rows: 1, 2, 4, 5, 6, 7, 8, 13, 14, 16, 26, 27. Line 115 sets aside "walls of text, apologies, mistake reports" (rows 18 and 30). Unaddressed and unstated: 3 (bare minimum), 9 (wastes time), 10 (over his head), 11 (generic design), 12 (out of scope), 15 (lies, hides failures), 17 (question format), 19 (overcomplicates), 20 (yes-man), 21 (broken work), 22 (asks what he answered), 23 (words not visuals), 24 (broken paths), 25 (sidetracked), 28 (intern level), 29 (does not answer).
- Two mappings are unsupported:
  - Row 13 (does not use the skills he named) sits under causes 1 and 3, but no fix enforces skill use; audit:115 says the skill check "is not a hook" by Jackson's request. The skills-field preload (research:127) covers named helper types only.
  - Row 26 (alias, naming, privacy, commit trailers) sits under cause 1, but the only matching fix is a word check "on a helper's report" (line 101). It does not touch commits, tracked files or main-agent replies.
- Also missing: after this plan about four to six of the 131 rule units are enforced (model/effort guard, review gate, report words, session limit). Part A never says most of his complaints stay reminders (the heading "What this plan cannot promise", lines 45-48, omits it).
- Fix: add a 30-row table (complaint, fix, ENFORCED/REMINDER/NOT COVERED). State the enforced fraction in Part A in plain words.

### 5. Choices made for Jackson, and a rule with an exception hard-coded as a refusal
- Plan lines: 99, 109, 197, 247-248, 285-286, 300.
- Evidence:
  - Row 1 line 99 refuses every helper that is not Sonnet or Haiku. The built mod has no way to pass an Opus launch Jackson approved (spec1:6 "Opus needs Jackson's yes", spec1:25 "Not in this piece: Opus with Jackson's yes"). His memory note C4 (audit:92) says the same rule has an unresolved conflict: one note asks first, another allows Opus for adversarial checks with no ask. The plan builds the stricter reading in and also asks him "Bigger helper models" (line 255) as if open.
  - The plan's own source says a hook is for a rule with zero exceptions and rules with exceptions stay in CLAUDE.md (research:123, Q13 at research:47). "Must let me know" is an exception. The documented tool for this is `permissionDecision: "ask"`, which prompts him (hooks.md:1161, :1957-1962). The plan never uses it.
  - Piece two builds the wrapper's exit-2-on-anything behavior (line 197) before he answers "When a checker fails" (line 300).
  - 19 questions are issued at once. Line 285 justifies it with "This request asked for all independent questions together". That sentence is not in any of the five evidence files; the claims ledger already marks it unsupported (checks/2026-11-04-root-fix-plan-claims.json C84). His notes say one question per message (audit:85; plan line 127).
  - Fix four and the short list (lines 24-25, 126): the plan's own method (line 129) writes the short list from "answered items only", yet shrinking 131 units into "one short list" requires deciding which non-duplicate rules survive. No question asks that.
- Fix: add an "ask Jackson" path to the Opus guard, or label it REMINDER until he answers. Strip "This request asked ..." or source it. Add a question: which rules go on the short list. Do not build the wrapper's block behavior before line 300 is answered.

### 6. The plan ignores the project's mandated sources, and its mechanism choices lose to a documented one
- Plan lines: 64, 139, 153-157, 228-236.
- Evidence:
  - project CLAUDE.md: "Read HANDOFF.md in full before doing any work" and "For hooks, follow the docs in hooks-build/research/source/". B0 (lines 54-64) lists neither. HANDOFF.md §5 records that the earlier hook plugin "policies free-form prose with regex and heuristics" and "each adversarial review found new back doors", and that no live session ever ran it. The plan's "mechanical words" report check (line 101) repeats the approach without citing that failure.
  - `SubagentStart` hooks "can inject context into the subagent" via `additionalContext`, matcher by agent type including `Explore` and `Plan` (hooks.md:2549-2575, :298). That is a documented, settings-level route to put the short list in front of every helper, including the two that load no CLAUDE.md. The plan instead relies on a `tool.call` brief rewrite marked ⁱⁿᶠ (line 155), a skills field for named types, and a user-tier mod.
  - The live record cuts against the mod route: "a built-in plugin skips a user-tier mod's classic.Stop module hook" (mods:166, C46) and "what runs above a mod there can skip or change any of its hooks" (mods:183). Piece five (line 210) installs the model/effort guard as exactly that kind of user-tier mod.
  - `SubagentStop` receives `last_assistant_message` of the helper (hooks.md:2591). The plan's report check hangs on the `SubagentHandback` tool (line 157; mods:158 says that reading "is not confirmed by a probe"), so it covers only helpers that end through that tool.
- Fix: rebase B2/B5 on settings-level hooks from the local docs (SubagentStart context, SubagentStop last message, PreToolUse on Agent with `onFailure: "block"`). Add HANDOFF.md and hooks.md to B0. Cite the HANDOFF §5 failure when proposing any word check.

---

## COSTLY

### 7. Piece one and piece two contradict the plan's own promises
- Plan lines: 37, 41, 188-190, 196-200.
- Part A line 37: "I will not run any test without your yes." Line 41: pieces one and two "touch none of your files" and "start when you say go".
  - Piece two (line 196) says "Needs: nothing from Jackson", then edits `tools/predraft_check.py` and runs a selftest, wrapper tests and three draft runs. Those are tests on existing files, outside the "throwaway folder" the yes covers (line 291).
  - Piece one probes (f) "a user-tier mod loads in an ordinary session" and (g) "user-level settings hooks apply in a different project folder" cannot be done without writing user-level config. The acceptance (line 190) says the global settings file hashes the same before and after. Line 178 says user-level probing waits for piece three, which contradicts putting (f) and (g) in piece one.
  - "Throwaway tests" is "Needed before the first build piece" (line 292), yet "they start when you say go" (line 41) is a different trigger.
- Fix: say which yes starts what; move (f) and (g) to piece three, or run them with `CLAUDE_CONFIG_DIR`/`--settings` and say so; give piece two the same yes.

### 8. The session-limit refusal deadlocks and has a bypass
- Plan lines: 109, 165, 176, 222.
- "Refuse new edits and launches until a handoff file is saved": saving the handoff is an edit. The plan does not exempt it. A Write|Edit matcher (the one pattern shown, audit:35) is bypassed by Bash redirection, NotebookEdit and MCP file writers. The plan's own pre-mortem (line 176) guards only "mid-edit".
- Probe (h) "does a hook get a session id" is answered in hooks.md:732.
- Fix: define the exempt path, the exact tool matcher list, and a Bash write check; drop probe (h).

### 9. The parts for Jackson break the plain-words, no-codes, no-guesses contract
- Plan lines: 13, 14, 17, 30-31, 47, 273, 282, 288-303.
- Evidence (grep of lines 7-48 and 245-304):
  - Technical terms: "CLAUDE.md" (13), "global rules file", "settings file" (36, 258, 279, 282, 288), "gate wiring" (289, 295, 301), "brief" and "stop-at-three" and "ledger" (294), "program" repeatedly.
  - Codes: the capital labels ENFORCED and REMINDER (30-31), the `(mine: ...)` tags in questions (282, 288, 294, 297, 300, 303), and the raised marks ˢʳᶜ and ⁱⁿᶠ throughout Part A, while line 273 asks him whether those marks count as codes. Using them in Part A answers that question the way he has not.
  - Guesses and recommendations in his parts: three ⁱⁿᶠ lines (14, 17, 47); line 282 ("The plan would keep one short list ... Is that the home you want"); line 303 and 297 describe the plan's choice before asking; Part A lines 21-26 state six fixes as settled while B8 says everything after piece two is "not designed yet".
  - The script's own checks C1-C3 return 0 findings on all of this (script output at lines 328-330), so the "no codes, no banned words" gate cannot catch jargon. B1 row 6 says plain words cannot be scripted; the plan's pre-draft output nonetheless prints a clean C-block.
  - "One hundred thirty-one" spelled out in Part A dodges C3's numeral check without meeting the rule's intent ("i dont speak in numerals and codes", audit:98).
- Fix: rewrite Part A and the questions with no file names, no capital labels, no tags, no ⁱⁿᶠ guesses; move the rest to Part B. Make the claim "no codes" only after a human or agent read.

### 10. Several cited facts do not match what their citation says
- (a) Line 99 "Built and checked", evidence check3:14, :62. check3:62 is the closure verdict "SOUND", but the same file records a surviving mutation: `tool.call` `.catch` replaced with `next(e)` "SURVIVES, 12 pass" (check3:19) and says that catch is "untestable" and "ⁱⁿᶠ for this hook" (check3:22-24). Open gaps remain (tsc output not attached, location not stated; check3:31). The tool.call fail-closed path of the one ENFORCED fix that is built has never been shown to refuse.
- (b) Lines 13 and 72: "No helper gets memory notes or the output style ... and not what you said in chat". audit:15 says the output style does not shape a helper "except in a fork". mods:177 (C57): styles apply "to the main conversation and to a fork". spec1:11 says forks "always inherit" the parent's model, and the Agent tool's own description (this session) says a fork inherits the full conversation context. So a fork helper does get the chat (the second source is the tool description, not a file I could cite by line). Forks, resumes and workflow spawns also need pass-throughs (check3:8), so Fix 3's "launch refused when the brief lacks the block" (line 104) mishandles them.
- (c) Line 126: the global rules file "is the only place a rule reaches helpers". audit:9-12 shows the project CLAUDE.md and battery-harness AGENTS.md also load into helpers.
- (d) Line 74: "313 of 345 later-round findings repeat a kind already found" omits the next clause in drafts-fail:9: chance alone gives about 272, "so the repeat is real but modest". Excess over chance is 41 of 345 (12%), and with only 12 causes a repeat is nearly guaranteed. Part A line 16 states "Drafts fail review because the checks you wrote are only text" with ˢʳᶜ; drafts-fail:20 says cause labels are inference and research:120 (C21) says no source tests why findings return.
- (e) Lines 12 and 70: "one hundred twenty-nine of one hundred thirty-one rules". The 131 is a unit count: one unit per memory file, one per AGENTS.md section (audit:3), with 19 duplicate clusters (audit:81). It is not 131 distinct rules. audit:113 also counts only hooks that block; permission prompts (audit did not inspect permissions deny/ask; I found settings.json has no deny or ask list, and git commit/push are not in the allow list) are a human gate for the "git writes need Jackson's yes" rule in default mode.
- (f) Line 100 cites audit:35 for "a settings hook already blocks edits". audit:35 describes what gauntlet-gate.sh is configured to do. No source observed it block.
- Fix: correct each sentence, or mark it ⁱⁿᶠ and add the one-line check that would settle it.

### 11. The report check overclaims ENFORCED
- Plan lines: 101, 157.
- Reaches only helpers that end through `SubagentHandback` (mods:158). The block loop has an eight-continuation cap after which the turn ends anyway (mods:81 Q51, mods:163 C43); whether SubagentStop shares it is unknown. A banned phrase that the helper keeps repeating gets through on attempt nine. Neither limit appears in B7.
- Fix: label "ENFORCED for the first eight tries, only for helpers using SubagentHandback, only for the word list", and add the cap to B7; or move to REMINDER until probe (e) passes.

### 12. "ENFORCED for existence" of the judgment tables enforces almost nothing
- Plan lines: 113, 212.
- A gate that refuses blank cells is satisfied by "n/a". "A different agent" cannot be verified by a hook; the same main agent can fill both tables. drafts-fail:13 and :84 say the real causes (cases left out, 217 first-time) are not scriptable.
- Fix: relabel REMINDER, or require the table to be a receipt file with a helper's agent id written by the wrapper, plus the ledger-style spot check (claims ledger sampled by a second agent).

### 13. "The enforced set stays at four gates" is unsourced and false by the plan's own table
- Plan line: 172.
- B2 has at least six ENFORCED rows: model/effort guard (99), review gate (100/111), report check (101), block-presence refusal (104), session-limit refusal (109), table-existence refusal (113). "Four" is a chosen limit with no source and no `(mine)` tag (script M4 printed NOT RUN, line 322).
- Fix: count them, drop the number or tag it `(mine)` with a question.

### 14. The measurement cannot show whether anything worked
- Plan lines: 213, 224, 47.
- Baseline "704 corrections over 16 days (asks:9)": asks:9 says 16 days with corrections across a span 2026-06-09 to 2026-11-04 (148 calendar days); the corrections were found and the themes grouped "by a helper" with no stated rule for detecting a correction, so the count cannot be redone the same way. The plan was drafted on the day of his strongest complaint (asks:5), so any later period regresses toward calmer days. Corrections per day depends on how many days he works.
- Fix: write the detection rule, count per message and per complaint row (so each fix is tested against its own rows), and set the comparison window before looking.

### 15. The questions are not independent, and one can void every ENFORCED fix
- Plan lines: 208-211, 247, 249-303.
- Line 247 says "Nothing waits on another." The script's own M3 flags it now (current run: `M3 ... 1 WARN`, line 303 'judgment tables' points at 'change your settings'). The pasted output at lines 308-357 says 0 WARN; it is stale, as line 306 admits.
- "Blocking checks and the reach-you rule" (line 264) can come back "drop blocking". That would void fixes 1, 2, 3, 4 and 5. Piece three's needs list (line 208) and pieces five and six (210-211) omit it; only piece four lists it.
- Several questions bundle decisions: Gate scope has three, Old leftovers has four, Throwaway tests and counts has two, Suggested answers has two. A partial answer leaves the plan unable to proceed.
- Fix: split the bundles, add the blocking question to pieces three, five and six, and delete "nothing waits on another".

### 16. The script's "hollow pass" fix covers only NOT RUN, and the wrapper would hide the rest
- Plan lines: 197, 199.
- Current run: P5 and R1 print "looked 0" with zero fails and are not NOT RUN (script output rows P5, R1). Piece two (a) "fails when the core citation checks looked at nothing" targets NOT RUN (script:585). P5 does not tick on a pass, so it reports looked 0 even though marks existed (script:276-284).
- The wrapper (b) prints "only the failing lines and the result line". NOT RUN lines are not failing lines, so a reader of the wrapper output never sees which checks did nothing, which is the silent case the plan says it prevents.
- Fix: make "looked 0" the trigger in the script, not the NOT RUN string; have the wrapper print every NOT RUN and `looked 0` row.

---

## MINOR

### 17. Unknowns the plan says it will check are not in the piece that is meant to check them
- Lines 125 and 209. S8 (plan note says "web") and S10 (origin of extra skills) are "checked in piece four, not asked". Piece four's text (line 209) does not list them. audit:38 and audit:149 leave `session-start-tap.js` (a SessionStart hook of unknown output) unexplained. The plan adds SessionStart re-injection (line 110) with no check for interaction.
- Fix: add both checks and the tap script read to piece four's list.

### 18. "Each piece is under five files" (line 183)
- Piece one alone has a mod, a settings file, eight probe logs and hash files. No source; unmarked.
- Fix: drop the sentence or count them.

### 19. "Ten places" includes tensions and a flagged maybe
- Line 14, 71. audit:100 gives 6 direct and 4 tension; audit:98 says C10 is "possible ... ask Jackson". "Disagree in ten places" and "impossible to follow" (line 71) apply to the 6, not the 10.
- Fix: say six direct and four possible.

### 20. "The rules existed before almost every draft" rests on file modification times
- Line 74. drafts-fail:26 and :17 use `stat`/modified date. An edited receipt or rule file moves its date.
- Fix: say "by file date" in the plan, or use creation records.

### 21. Plan status
- The plan is version 1 and has been through three outside reviews already; R1 shows 0 because of finding 3. When the next version is written, the three-draft rule it enforces (line 111) will be undercounted for its own draft.
- Fix: write the receipts' names into the draft path convention, or key on the lineage id from finding 3.

---

## Not found wrong, so not listed

- The numbers 131, 19, 10, 6, 129 as copied from audit:20, :81, :100, :113; 1,101, 313, 345, 1,650, 5.6 percent, 3 of 5 / 4 of 5 / 2 of 25 / 19 of 25 as copied from drafts-fail:7-9, research:117, mods:175.
- The line numbers I opened in research, mods, audit, asks and drafts-fail point to the text the plan says they do. I did not open every one of the 155.
