# The rule the checker enforces (v0.6, option A chosen by Andre 2026-09-24)

One rule for every sentence of a reply. No labels, no opinions, no guessing. Everything below is a yes-or-no test a program can run. Definitions come from the v0.5 code where it already had them (`deep-learn-guard/scripts/guard.py`); an adversarial agent's stress test of the first draft is recorded at the bottom.

## Definitions (so the tests are black and white)

- **Sentence.** Text is split at `.` `!` `?` `;` followed by a space, after soft line breaks inside a paragraph are joined. Each heading, each table row (cells joined), each list item, and each code block that is not tagged with a programming language is its own sentence. Code blocks tagged with a programming language are skipped. HTML comments and tags are removed first, so a pointer hidden in a comment does not count.
- **Weight.** The count of letters and digits in the sentence after Unicode normalization, in any script, with URLs and pointers removed before counting.
- **Key words.** Words of four or more letters after removing a fixed stop-word list, URLs and pointers. Duplicates count once.
- **Question.** A sentence whose last non-quote, non-bracket character is `?`.
- **Under the workspace.** The pointer's real path, after resolving symlinks, starts with the workspace's real path.
- **Opened this session.** The main conversation (not a subagent) called a URL tool, the tool succeeded, the response has 200 or more letters of page text, and the response contains no refusal or error wording. The stored text is what the checker searches.

## The rule

1. **Every sentence with weight 40 or more must carry exactly one evidence pointer, or the reply fails.** Any sentence that contains a number, as digits or as a number word from a fixed list (one, two, ... ninety, hundred, thousand, million, and ordinals first through tenth), needs a pointer regardless of length. Pointers and URLs are removed from the sentence before digits are counted, so the digits inside `[E12]` or `file.py:44` never trigger the rule by themselves. Short sentences with no number pass. *(Decided by Andre 2026-09-24. Attacked before acceptance: spelled-out numbers and digits inside pointers were the two holes; both closed by the wording above.)*
2. **Three pointer kinds, each one the machine can open:**
   - **Web link.** Opened this session, as defined above.
   - **File and line**, written `path:line`, under the workspace, line within the file.
   - **Evidence id**, written `[E12]`, handed back by the checker after a tool call this session. The checker stores every tool result and injects one line: `Evidence E12 recorded.`
3. **The sentence must quote its evidence.** The sentence contains a span in quotation marks of at least six consecutive words, and that exact span appears in the pointed-at text (the page, the five lines around `path:line`, or the stored tool result). Whitespace and curly quotes are normalized; nothing else is. *(This replaces the v0.5 "half the key words appear somewhere on the page" test, which the skeptic agents beat by repeating words, by citing a 404 page whose text echoed the words, and by pointing at a file line that happened to share words. A six-word verbatim quote cannot be met by coincidence or repetition. What it still cannot catch: a sentence that quotes the evidence correctly and then states the opposite. The quote sits next to the claim, so Andre can see the inversion in one read.)*
4. **Short questions need no pointer. A question with weight 40 or more does.** A question is a sentence whose last non-quote, non-bracket character is `?`. *(Decided by Andre 2026-09-24: a long question can smuggle a claim, so it is treated like any long sentence.)*
5. **Receipts** in `checks/` keep the v0.5 rule, which already requires the verbatim quote: one table with Claim, Verdict, URL, Verbatim excerpt, Fix; every excerpt found verbatim on its live page; every claim's key words in its excerpt.
6. **A pointer that cannot be opened fails the reply.** Missing file, line out of range, page not opened this session, unknown evidence id, quote not found. Nothing passes by default.
7. **One revision, then the turn ends.** A failing reply is sent back once with the list of failing sentences. If the revision fails, the turn ends and the next prompt is told the reply was rejected.

## What this removes from v0.5

- The labels `[Sourced]` `[Inference]` `[Judgment]` `[Unverified]` and every check that looks for opinion words or reasoning words.
- The "half the key words" page test, replaced by the six-word quote.
- Any sentence that states something without evidence, recommendations included.

## What the machine checks and what it does not

- Checks: the pointer opens, the six-word quote is in it. Yes or no.
- Does not check: that the quote means what the sentence says. No deterministic test can. The quote is placed beside the claim so the reader can.
- **The model judge is removed** (decided by Andre 2026-09-24: it costs a model call on every reply and is the only non-deterministic check). Meaning is checked by the reader, with the quote beside the claim, and by a `check` receipt on demand.

## Where each rule lives in the hook lifecycle (decided by Andre 2026-09-24)

The end-of-turn hook is the canary, not the load-bearing wall. Rules are enforced as early as the lifecycle allows. When the end-of-turn check fires, that is a signal that an earlier hook needs tweaking, and every firing is logged with the rule that failed so the earlier hooks can be tuned from evidence.

| Moment | Hook | What it does under this rule | Why here |
|---|---|---|---|
| Session starts | SessionStart | Loads this rule and PROFILE.md as context. Reports how many canary firings the last sessions had, per rule. | The reply is shaped before the first word. |
| Every message | UserPromptSubmit | Re-states the rule in two sentences. Lists the evidence ids available so far with a short quote of each. If the previous reply was rejected, says which rule failed. | Keeps the rule and the quotable evidence in front of the writer on every turn. |
| Before a receipt is written | PreToolUse on Write or Edit into `checks/` | Parses the receipt from the tool input and denies the write if the table is malformed or a verdict is not allowed. | A bad receipt never reaches disk. |
| After every tool call | PostToolUse | Stores the result under an evidence id and injects `Evidence E<n> recorded: "<first words>"`. Records opened pages. Verifies a written receipt's quotes against live pages. | Hands the writer the exact text to quote while the work is happening. |
| Failed tool call | PostToolUseFailure | Logged. Never counts as evidence. | A failure is not a source. |
| Subagent starts | SubagentStart | Gives the subagent the rule and says its page opens do not count for the main conversation. | Same rule for helpers. |
| Reply finished | Stop | Runs the sentence test: pointer present, pointer opens, six-word quote found. One revision, then the turn ends. Logs every failing rule as a canary event. | Last line, fail closed. Its firings are the tuning signal for the rows above. |

Removed: MessageDisplay (display-only, fails open) and the prompt-hook judge (a model call per reply).

## Plan (numbered so a reply can cite "step N" against this file)

Each step ends with Andre's yes before the next starts. Each build step: one agent builds, a second agent audits in a fresh context against a backup, the orchestrator verifies the audit's citations and reruns tests and validator, Andre sees before and after.

1. **Remove the screen filter (MessageDisplay).** DONE 2026-09-24. Tests 88 to 77, all pass; validator passes; auditor passed after three leftover fixes; full v0.5 backup at `deep-learn-guard-v0.5-full.zip`.
2. **Decide the rule settings** in "The rule" above. DONE 2026-09-24: numbers need a pointer at any length; long questions need a pointer; the judge is removed; rules spread across the lifecycle with Stop as the canary.
3. **Build the rule into the checker**, in this order, each sub-step its own build-audit-verify-show cycle:
   - 3a. Evidence store: at PostToolUse, store every tool result under an id and inject `Evidence E<n> recorded: "<first words>"`. At UserPromptSubmit, list the ids available so far. DONE 2026-09-24: tests 77 to 86, all pass; validator passes; auditor passed all 10 checks including 8 simultaneous hook processes getting 8 distinct ids. Open for 3b: for a structured tool result (Bash returns stdout, stderr and flags as an object) the stored text and the head are the raw object dump, so 3b defines the stored text as the readable output (stdout then stderr for Bash; the text blocks for others).
   - 3b. Pointer parsing and the six-word quote test at Stop: web link, `path:line`, `[E<n>]`. Remove the four labels and the opinion-word and reasoning-word checks. Add the number rule and the long-question rule. Define the stored evidence text as readable output. Tests are written first by a separate agent from this file and the skeptic inputs; the builder may not edit them.
   - 3b-ii. Canary: log each failing rule by name at Stop; report the counts at SessionStart.
   - 3c. Tests for 3a and 3b, using the skeptic inputs recorded in `../checks/2026-09-24-v05-rereview.md` as regression cases.
   - 3d. Remove the judge. Add the PreToolUse receipt gate on writes into `checks/`.
   - 3e. Make the words match the code: DESIGN.md, ACCEPTANCE.md, `deep-learn-guard/rules/core.md`, `../CLAUDE.md`, `../.claude/skills/deep-learn/SKILL.md`. Version to 0.6.0. Rebuild `deep-learn-guard.zip`.
4. **Live test** in a real Claude Code session from the workspace folder, with the acceptance scenarios rewritten for the new rule, graded from the log the checker writes.
5. **Independent review** of v0.6 with a receipt in `../checks/`.
6. **The learning work the checker exists for:** the four intake questions in `../PROFILE.md`, then the first real lesson with a receipt.

## Stress test of the first draft (sonnet agent, adversarial, 2026-09-24)

12 ambiguous phrases (sentence, weight, key words, question, under the workspace, opened: all now defined above). 10 loopholes: short sentences under the threshold (rule 1, thresholds are Andre's call); claim inside a question (rule 4, Andre's call); heading, table cell, code block (covered by the sentence definition, as v0.5 already did); one claim split across two short sentences (open: only a lower threshold closes it); file line, evidence id, 404 page and repeated words that match on key words alone (closed by rule 3's verbatim quote). 10 missing cases: a question-only reply passes; a reply with no sentence over the threshold passes; quoting Andre's own message needs a pointer like any other sentence; a number the assistant computed itself needs an evidence id, so the computation must be run as a tool call; two contradicting sentences citing one id both pass the machine and only a reader catches it.
