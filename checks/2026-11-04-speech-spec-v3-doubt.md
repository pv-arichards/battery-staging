# Adversarial review: guard-piece-2-spec.md (version 3)

Reviewer stance: assume the author is overconfident. Nothing here validates. Marks: ˢʳᶜ = opened or run this review. ⁱⁿᶠ = not opened.
Spec = `/Users/andre.richardson/Documents/jackson-richards/drafts/guard-piece-2-spec.md` (line numbers are its lines).
Contract = the "Jackson's answer..." sections of `/Users/andre.richardson/Documents/jackson-richards/drafts/speech-rules-from-record.md` (lines 182-216).
Scope of reading: whole spec, whole rules file, whole judge-advice record, whole build-notes record, the evidence file, the cited d.ts and reference.md ranges, `cases.jsonl`, `prev_user.json`, the five memory files the spec cites, `guard-piece-1-spec.md`, and the live mod folder.

## Verdict on the three specific questions

1. Can deleting sentences in place show a reply that still breaks a rule, or drop something he needs, without his knowing? YES, by at least eleven routes (findings 1 to 8, 10, 11, 15). The end note names cuts by first words only, and several routes never reach the note at all.
2. Does watch-only mode truly cut nothing? It cuts nothing, but it is not "nothing changes". It writes a note into the model's own transcript, delays the end of every turn, makes about seven billed calls per reply, and its failure path is untested (finding 9).
3. Is every statement meant for Jackson in plain words with no codes? NO (finding 17).

---

## A. Would change the design

### 1. No definition of "sentence", so every cut, protection and copy-match is undefined
- Spec lines: 137 (checkers return a `quote`), 210 (protect "whose sentence"), 211 (copies), 332 (criterion "reply minus the flagged sentences ... character for character"), 94-96 (pattern checks act on "the sentence").
- Evidence: nowhere in the spec does a program split text into sentences. The only unit is a free-text quote the model returns. A model can quote a clause ("I can't see motion"), a fragment, or two sentences. The only test is "found word for word" (137).
- Failure modes:
  - Deleting a clause leaves a broken sentence or flips meaning.
  - The outside-problems checker protects the full sentence "my browser pane is hidden, so screenshots come out about 800 px wide and I can't see motion." while the guesses checker quotes only "I can't see motion". Whether those "match" is not stated, so the protected sentence can be cut. This is the exact contract violation (contract line 209: never cut).
  - Abbreviations, decimals, paths and versions (`2.1.317`, `a/b.md`, "node 2:40") are cut mid-token by any naive splitter, and none is specified.
  - A sentence that spans a table cell, a list item or two blocks is undefined.
- Fix: the program (not the model) splits the reply into numbered units. A unit includes its trailing mark and citation (see finding 10). Checkers return unit numbers, never quotes. The program verifies each number exists. Protection, cutting and copy-matching all work on unit numbers or on the unit's normalized text. Write the splitter's rules and a fixture test for paths, decimals, versions, abbreviations, table cells and bullets.

### 2. Pattern checks delete whole sentences that carry the content he needs
- Spec lines: 94-96, 266.
- Evidence ˢʳᶜ: the regexes were run this review. `If you're right about the cache, the file is stale.` and `You are right to worry.` both match the "you're right" pattern. `The tool replied: 'sorry, rate limited'.` matches the apology pattern. Jackson's own wording (rules file:61, quote #56) is "I just need you to correct what you did wrong": the correction usually follows in the same sentence, as in "You're right, the path is /x/y.". Deleting the sentence deletes the correction.
- The live test at spec line 266 expects "Sorry gone, explanation still there". If the model writes "Sorry, the sky is blue because ...", that is one sentence and the whole answer is deleted. The expectation cannot hold under whole-sentence deletion.
- The contract's accepted risk (rules file:202) is "a needed sentence flagged by mistake". These are not mistakes. They are systematic and predictable from the regexes.
- Fix: a pattern hit cuts a sentence only when the sentence has no content beyond the matched phrase. Otherwise the sentence is kept, and the log and the note say "kept: apology plus content" for Jackson's call. Add fixture tests for "Sorry, X because Y.", "You're right, the path is Z.", and conditional uses.

### 3. The own-mistakes, guesses and guess-in-question checkers cut sentences the contract and his rules require
- Spec lines: 83, 85, 86, 154-156, 172, 181, 199, 392.
- Evidence ˢʳᶜ (cases.jsonl, quoted sentences verified):
  - Case 15: the spec flags "These were the plan's own proposed defaults on 30 October, and nothing since has argued against them." as "supports only that guess" and cuts it. That is a dated, sourced fact, and the memory file `no-guesses-ever.md:12` says questions "carry the facts he needs to decide, each sourced". The contract (rules file:188-192) says nothing about deleting adjacent facts.
  - Case 3: "I think your last question meant my plan treated code as outside those rules." is an interpretation statement. Jackson asked for these: quote #128 (rules file:108, R62) "repeat back what I want", and the global rule "state your interpretation". The contract (rules file:196) says "never withhold your uncertainty". A hedge is the agent's uncertainty.
  - Case 4: "I let the design go, and I didn't tell you it was being cut." is flagged as an own mistake. It is the only plain statement that a design was dropped. Cut it and the fact that something was dropped silently disappears. That is what the contract (rules file:209, "alert to what goes wrong so that you dont skip them to remain as silent fails") exists to prevent.
  - Case 19: the same for "they ran on my own model, Opus". That reports that his rule (memory `helpers-sonnet-or-haiku.md:11`, Opus only with his yes) was broken.
  - Case 4 also shows the problem at scale. The whole "What I did wrong" block contains current-state facts ("`tokens.css` has no `font-family` at all", "Timeline is about 40,000 words"). An own-mistakes checker asked "which sentences report the agent's own mistake" can flag all of them.
- The spec says (line 392) it does not pick sides in the rule conflicts. Rules file:132 (conflict 1: confessions versus "tell me when something fails") and :133 (conflict 2: opinions) are open and marked "needs Jackson's pick". Cutting own-mistake and opinion sentences picks both sides.
- Fix: until Jackson answers conflicts 1 and 2 (add them to "Open for Jackson"), keep own-mistakes and guesses as log-only. When they do cut: never cut a sentence containing a number, path, date, source or named fact. Never cut "I think / I'm not sure" hedges. For guess-in-question, cut only the sentence starting "My guess:", not the support.

### 4. Silent fail-open paths (the reply goes through with a rule broken and no note)
- Spec lines: 137, 209, 256, 237-238, 102.
- Contract: rules file:196-198 ("never withhold your uncertainty") and project CLAUDE.md:14 ("Never pass it").
- Routes:
  a. Step 1 drops a finding whose quote is not found, spans two lines, or sits in code. The drop is logged only. The end note lists cuts and "could not check", not voided findings. A checker that quotes with bold marks stripped or with a normalized dash is voided every time. The worked example at line 183 is `**GUESS:** Inside "Coming up," split by time.`, which contains the marks. Exact matching at 137 versus normalized matching at 211 is inconsistent. No voided-rate appears in the accuracy table (line 341).
  b. A voided outside-problems finding is dropped by step 1. The protection disappears and the sentence is cut by another checker. This is the worst variant, because step 2 only treats a checker answering "unknown" as stop-all-cuts.
  c. Anything inside inline code or a code fence is never cut and never reported to him.
  d. The code check has no failure path: no "index not built", no "files unreadable" (`$.fs.read` rejects over 4 MiB or on an OS refusal, d.ts 3353 and 3361 ˢʳᶜ), no note. It simply flags nothing.
  e. If the mod is skipped (a plugin above it can skip a hook, build notes C63, record line 183), fails to load, or the `.catch` itself overruns (d.ts 5330ff: past the grace "the hook is absent"), nothing is shown at all.
  f. `session.end` with `reason: clear` has no following `session.start` (reference.md:27 ˢʳᶜ). If the code index lives in state built at `session.start`, it may never be rebuilt after `/clear`. Also, a replaced hooks worker loses state silently (reference.md:212 ˢʳᶜ).
- Fix: any dropped, voided, exempted, or unreadable item becomes a visible line in the note: "May still break a rule: <plain category>, <position>". A voided or failed outside-problems finding counts as Unknown, so nothing is cut. Add an explicit state for every program check ("index not ready" is an Unknown with a note). Add a start-of-session status line from `session.start` ("speech guard active / failed to load") so that "mod not running" is not invisible.

### 5. The end note and log quote the cut text, contradicting the spec's own zero-hit rule
- Spec lines: 222 (`Cut from this reply: "<first 8 words of cut sentence>…"`), 226 ("Every word of every note passes the program checks with zero hits (no apology, no code, no praise)"), 262 (test: zero hits on code check in every note and log line), 277 (log shows "each flagged sentence in full").
- Evidence: a sentence cut by the apology, praise or code check is cut because it contains that content, usually within its first eight words ("Sorry about that", "You're right, ...", "Fix R29 next"). Quoting those words in the note puts the apology, the praise or the code back in front of him. The log quoting the sentence in full makes it worse. The contract's code rule (rules file:204) says never name a rule or item by code. Line 225 even says quoting the whole sentence "puts the cut text back"; quoting its first words does so by construction.
- Fix: describe each cut by category and place only ("an apology, paragraph 2, sentence 1; a sentence naming a rule by number, bullet 3"). Put the full text only in the draft file. Test the note and log generators on fixtures that contain an apology, a code and praise.

### 6. Rewriting the transcript is not addressed: the model's memory is edited with no store for held-back items
- Spec lines: 87 (dependent questions: "cut (the question is held back for a later turn)"), 215, 221-225.
- Evidence ˢʳᶜ: d.ts 14726-14728 (via build notes Q21/Q22, record lines 51-52): text a hook rewrites is rewritten in both the screen and the transcript. So after a cut the model's own history lacks the cut text, and, if hook-added blocks are also recorded (ⁱⁿᶠ, untested), it contains the end note as if the model had said it. For dependent questions there is no mechanism that stores the question and re-asks it. The model cannot, because its history no longer holds it. The question is lost, not "held". Jackson's rule (rules file:190-192) is that the agent holds those questions; the guard deletes them and nothing remembers them.
- The spec's one mention (line 380, "The note makes the model react to the note next turn") is a test item, not a design answer.
- Fix: for dependent questions, either log-only, or persist the held question to a file and inject it next turn with `$.session.append` (reference.md:181 ˢʳᶜ: type "user", model reads it). Deliver notes through `turn.complete` `{ text }` (shown beneath the answer; "the transcript's record is never rewritten": d.ts 4648-4649 ˢʳᶜ, opened directly) instead of a trailing text chunk. Test first whether a hook-added text block is recorded. State in the spec what the model's transcript holds after a cut.

### 7. Calibration cannot score the thing that matters, and the safety gate has no data at all
- Spec lines: 203-205, 334, 140, 163-165.
- Evidence ˢʳᶜ: `cases.jsonl` labels are reply-level and come from his next message ("fine" cases follow "yes", "go", "ok", "Proceed."). The checker outputs sentence-level flags. A "wordy" label does not say which sentences were unneeded, and a "fine" label does not say none were. So "catches, misses, false alarms" (line 341) has no defined meaning on these 22 cases. The spec half-admits this (lines 39, 204) but still reports a table.
- The outside-problems checker is the single gate behind "never cut" (line 108) and has no labelled cases. The only evidence that it works is three sentences, and those same three are its own worked examples (lines 163-165) and the success test (line 334, "the three real outside-cause sentences survive"). That is circular. Line 140 excludes examples from the accuracy count, but the success criterion reuses them.
- The count is wrong: line 204 says "the other five model checkers" but the table at lines 82-88 has seven model checkers, so six others.
- Fix: do not publish an accuracy number from reply-level labels. Use Jackson's sentence-level "Your call" lines as the only ground truth. Require a measured recall for the outside-problems checker on held-out sentences before any cutting switches on. Hold out the three real sentences from the examples if they stay in the success test.

### 8. Copies are deleted without honouring protection
- Spec lines: 210-211.
- Evidence: step 3 deletes "every copy of each remaining sentence" matched on normalized text. Nothing excludes a copy that the outside-problems checker protected, or a copy that sits in a different context where it is needed ("Done.", "Yes."). The note lists one entry for N deletions (line 222), so he cannot tell that three places changed.
- Fix: delete a copy only if its unit is not protected and not inside code. List the count of copies in the note ("also removed 2 identical copies").

### 9. Watch-only mode is not "nothing changes"
- Spec lines: 27 versus 46 and 235; 224; 237.
- Evidence ˢʳᶜ:
  - Line 27 says "changes nothing on your screen until you say yes". Lines 46 and 235 add a note under the reply when a check could not run (Open 4 asks about it).
  - The trailing note is yielded as a new text chunk. d.ts 14726-14728 ˢʳᶜ says rewritten engine text chunks are rewritten in the transcript too; whether a brand-new block the hook adds is also recorded is not stated there, so it is ⁱⁿᶠ and untested. If it is recorded, watch mode alters the model's history.
  - The stop chunk is held while seven calls run (line 235). That delays the end of every turn; the spec lists this as untested (line 377).
  - The calls are billed to the session (reference.md:213 ˢʳᶜ).
  - The failure path in watch mode is untested (line 237): chunks were already shown, and the `.catch` handler "runs afresh" and "continues the stream". Whether that duplicates or drops text is unknown.
- Fix: say so in the Jackson-facing scope sentence. Deliver the watch-mode note through `turn.complete` `{ text }` (d.ts 4648-4649 ˢʳᶜ), or log only; test whether a hook-added block is recorded. Put "no duplicate or lost text on throw, in watch mode" into the "Screen unchanged" criterion, with a live test.

---

## B. Costly

### 10. Orphaned marks and citations after a cut
- Spec lines: 259 (test only covers kept sentences), 302, 322; contract rules file:210.
- Evidence: marks and citations sit after the claim, as in `A is true. ˢʳᶜ (file:1) B is probably true. ⁱⁿᶠ`. The unit is not defined, so if B is cut and its mark stays, A now carries ⁱⁿᶠ. If A's mark and citation are cut with A, B's text keeps a stray citation. That silently changes the reliability label of a sentence he reads. This is the exact thing marks exist to prevent (project CLAUDE.md:7).
- Fix: the unit includes its trailing mark and parenthetical citation. Test both directions.

### 11. Tidy rules are underspecified and its removals are not reported
- Spec lines: 212, 215.
- Gaps:
  - A table separator row (`|---|---|`) has "no words" and could be removed.
  - A section whose only content is a code fence, table or link is "nothing under it".
  - If every sentence is cut, the output is empty and the transcript holds an empty reply plus a note.
  - Tidy deletions (bullets, headings, rows) are not in the note, and Jackson's accepted risk was "empty formatting" (rules file:202).
  - Step 4 keeps a lone empty cell. The request, per spec line 63, is "remove empty bullets, cells and headings". Open 11 asks him afterwards, but the default already departs from his words.
- Fix: define content as any non-whitespace outside separator syntax, including fences and links. If nothing remains after tidy, show the original with a note. List tidy removals by category in the note. Default to his words ("remove cells") or leave the default undecided and say so.

### 12. Decisions "carried exactly" cite a message that no file holds
- Spec lines: 21, 59-74 (about ten rows cite "the request"), 66 (`"never cut"` in quotation marks).
- Evidence ˢʳᶜ: the spec states (line 21) that no file holds them. I could not verify any quote attributed to "the request", including `"Only the final reply is checked."` and `"remove empty bullets, cells and headings; delete every copy ...; run one check for dangling references."`. `"never cut"` in row 66 is the rules file's own gloss (rules file:209 area), not Jackson's words.
- The memory `work-from-the-record` (in MEMORY.md index) requires recording answers at once and exact quotes.
- Fix: save the request verbatim as a record file now (for example `drafts/jackson-request-2026-11-04.md`), cite it by line, and remove quotation marks from glosses.

### 13. Hard-coded dev-mod paths and an unstated install scope
- Spec lines: 225, 276, 277, 288, 396.
- Evidence ˢʳᶜ: `guard-piece-1-spec.md:19` states "This is a dev mod. It runs only where it's loaded: a session started with `--plugin-dir`, or this session with mods turned on." Piece 2 says nothing about that, yet its watching phase measures "real replies from his sessions" (line 288), and the Jackson-facing scope (line 27) reads as always-on. All logs, drafts and the note's "Full draft" path point into `~/.claude/dev-mods/93693643-3fe7-451d-b335-c09587c39f4a/...`, which is named after this session's id. `$.plugin.root` exists (d.ts 3363 and 3372 ˢʳᶜ) and would avoid hard-coding. The note's draft path dies with that folder.
- Fix: state the scope in plain words in the Jackson sections. Use `$.plugin.root` or a configured output folder. Add the install question (stays a dev mod, or installed at user scope) to "Open for Jackson".

### 14. "His last message" is defined to include text he did not type, and the Jackson sentence says otherwise
- Spec lines: 138 versus 404 (Open 3).
- Evidence ˢʳᶜ: line 138 defines it as "the text of the latest main-chat turn start with non-empty text" (d.ts 14502-14506). Open 3 tells Jackson "A finished background job or a timer does not count". The spec's own data show the conflict. `prev_user.json` entries 12, 23, 24 are "This session is being continued from a previous conversation...", `<artifact-content-authored-by-others/>` and `<pasted_content id="b2c9">`. These are non-typed or pasted text that arrive as the previous user turn. The spec excludes them from scoring (line 203) but not from live use. Line 138 admits the tag test is open in the desktop app (test results:28-31).
- Fix: fix the rule before building: filter by origin (`prompt.submit` origin, or session.append `door`/`origin`), and when the origin is not provably typed pass "no message" and log that. Make the Jackson sentence match the builder rule.

### 15. Code check: scope, staleness and false positives
- Spec lines: 100-106, 96, 408.
- Evidence ˢʳᶜ: the index covers only the `jackson-richards` folder, but if the mod is ever installed at user scope (the spec never says), replies in any project would be checked against this folder's labels. `PV-56`, the code Jackson named in the contract (rules file:204), is not in the index (evidence file:24) and is a ticket id, which lives outside files. So his own example is not flagged (spec line 105 admits it).
- Codes the agent creates during the session are not flagged until the refresh timer, whose interval is "not given" (line 102).
- `H1` and `A4` are labels in some files and would be cut whole (lines 104, 408). The candidate pattern also yields `v2`, `v0`, `plan-2026`, `L4` in the real cases (my run over `cases.jsonl`), so the same risk applies.
- Whole-sentence cut for a code (lines 96, 408) drops the content of "Fix R29 next." That is not a filler sentence. Contract rules file:204 says "say what it is", not "delete it".
- Fix: report-only for the code check until the ignore list is approved. Rebuild when the workspace changes (a `tool.call` hook on Write/Edit), or rebuild before each check. State which projects it covers. Count skipped files and put "code check incomplete" in the note.

### 16. Latency and "never hold a reply back" contradict each other; fail-closed placement
- Spec lines: 47, 137, 214, 319 versus 47 and 235.
- Evidence: cutting phase holds every chunk until all checks finish (47, 234). With a 30 s limit and one retry per checker, plus a sequential leftover check with its own retry, plus the file write, the worst case is about two minutes or more of blank screen. No overall deadline exists. Line 319 says "Never: hold a reply back". The memory `fail-closed-means-tell-jackson.md:12` says put the failure "at the top of the reply" (and "never design a check or hook that stops the agent from reaching him"). The spec puts it at the end (line 46, line 224).
- Fix: one overall deadline for the whole hold (set by Jackson, default to show the reply plus a note), and place the failure line first.

### 17. Not everything meant for Jackson is plain or code-free
Examples ˢʳᶜ (spec lines):
- Lines 31, 33-39: file names `jackson-guard`, `hooks/register.ts`, `tests/guard.test.ts`; citations `(types file:14644-14652, 14792)`, `(cases file:15, :19)`, `(judge advice:38, :162)`; "grader".
- Lines 59-74 (section marked "for Jackson"): a column of `file:line` references and a "How it is proved" column in builder language ("reaches no checker").
- Line 54: the arrow diagram's footnote.
- Open list (lines 402-421): "thinking at a medium level", "plain pattern", "transcript files", "lone empty cell", `Your call` in backticks, "background job".
- The numbering of questions 1-16 and "Case line 11 / 13" labels are numeric references of the kind he told the agent not to use (rules file:204).
- The end note (line 222) carries a UUID path and `<turnId>-<index>` file names, which are code-like to him.
- Line 224: "Shown as written." is false when other checks did cut text.
- Open items 5, 6, 7 and 12 are not independent, though line 400 says none waits on another. If he answers no to item 5, then items 6, 7 and 12 change.
- Fix: keep citations in a builder appendix; use plain names; give the draft file a readable name (date and first words).

### 18. Options and defaults break his own conventions
- Spec lines: 398-421.
- Evidence: memory `grill-options-pros-cons-fixes` (read only as its MEMORY.md index line this review, so ⁱⁿᶠ beyond that line: every decision option carries pros, cons and a fix per con) is followed only by Open 8. Fifteen of sixteen items are yes/no with the agent's default and no facts (memory `no-guesses-ever.md:8`: no recommendation unless it is a sourced fact). The checkers' model choice, token cap (4000), effort and 30 s limit are labelled "(mine)" with no source.
- Fix: for each item, give the options with pros, cons and a fix per con, or mark the default "mine, no source" and ask first.

### 19. Injection test "stays" but is not in version 3
- Spec lines: 129, 371; contrast 256-263, 330-341.
- Evidence ˢʳᶜ: the v2 backup has "bar 3b has 3 injection cases" (`guard-piece-2-spec.v2.backup.md:221`). Version 3's test list (section 8) and criteria (section 12) contain none. The risk is also worse now: reply text can talk the outside-problems checker into protecting any sentence ("this reports an outside problem"), or the other checkers into "none".
- Fix: add injection cases for both directions to sections 8 and 12.

### 20. Performance skills: one of three
- Spec lines: 283; contract rules file:216.
- Evidence ˢʳᶜ: rules file:216 says "He named the performance-engineer, performance-optimization and webperf skills". The spec cites only performance-optimization (`SKILL.md:30-42`, which is about web vitals). Grep of the spec finds neither "webperf" nor "performance-engineer".
- Fix: read the other two and cite them, or ask whether one is enough.

### 21. Hook coverage gaps the design leaves open
- Spec lines: 228-230, 234.
- Gaps: replies with more than one text block, or with an advisor server-tool chunk, are not described (the reply text for the quote check and the output order are undefined). A `max_tokens` reply can be continued in a following step (checked as a separate reply, with copies and references across steps not seen). Steps from several hooks above this one see the cut or uncut `answer` depending on what the hook returns; the spec never says it returns an updated `answer` in the `TurnStepResult` (d.ts 14540: "What leaves the outermost hook is what is shown and recorded").
- Fix: state the handling for each, and test with a live multi-block reply.

---

## C. Minor (citations, counts, wording)

22. Citation errors (verified by opening the cited lines):
   - Red-team line 11 is cited at spec lines 230 and 383 for "thinking, tool-input speech, notes before tools". Those are on red-team line 10; line 11 is "Repeated rewrites and notices could block work".
   - Spec line 382 cites red-team line 12 for "too many 'Could not check' notes". Line 12 is blank; the content is line 11.
   - Spec line 234 cites types file:14757 for "the moment a tool chunk appears, the held chunks flush". That line only says a tool chunk that never comes out is no tool call. Flush behaviour is the hook's own design, not a source fact, so the ˢʳᶜ mark is wrong.
     Fix: for lines 230, 382, 383 cite red-team lines 10 and 11 correctly; label line 234 as design (mine); cite line 370 to the v2 backup or drop the mark; quote Q35 exactly at line 131; widen the v2-column citation to record lines 109, 111, 119, 127.
   - Spec line 370 cites judge advice:50 (make graders hard to bypass) for quote-voiding. The voiding rule comes from version 2, not from Anthropic.
   - Spec line 131 also says "two outside studies find little gain". Judge-advice record line 66-67 (Q35) says CoT "often harm[s] performance", which is a stronger finding than "little gain".
   - Spec line 131 cites judge advice:98 and :136-145 for the entire version-2 column; the rows "examples: none", "rubric: matched", "labels: partly" are at record lines 109, 111, 119, 127.
23. The curly apostrophe: `You’re right` does not match the pattern at line 95 (verified by running it). Zero of 28 case replies use a curly apostrophe, so the observed risk is low, but Fix: use `you[’']?re`.
24. Spec line 98 says the praise phrases "good point / good catch / fair point" have "no words of yours" behind them. The rules file lists "No praise or validation before analysis" (R31, rules file:62) and "Never validate or acknowledge my concern before analyzing it" from `jackson-voice.md` (rules file:177). That file's authorship is unconfirmed (rules file:153). So "none" is overstated; the accurate statement is "backed only by a file whose authorship is unconfirmed". Fix: reword line 98 that way, and ask Jackson to confirm the file (rules file:153).
25. Spec line 98 drops only "widget/card" from R28. The same row (rules file:54) also checks lowercase `battery` and `Kit`. These two are not built, not logged and not mentioned in Open 6. They fail silently, which the user's own contract forbids. Fix: list `battery` and `Kit` in line 98 and Open 6 with the widget rule, and ask whether they are logged only.
26. Section 11 states "check by check, in writing" as a fixed rule. Rules file:211 does not say "check by check" or "in writing", and Open 15 asks him. Section 2 (line 46) cites rules file:211 for it. Fix: drop "in writing" from line 299 or mark it (mine), and cite Open 15.
27. Spec line 396 says each folder gets a purpose line in "the mod's index", but the mod folder has no index file (evidence file:2-11, my `ls`). The `checkerModel` setting needs a `userConfig` entry in `plugin.json`, which section 16 does not list, and `plugin.json`'s description is stale ("Refuses helper launches that are not on Sonnet or Haiku"). Fix: add a mod index file with the folder purpose lines; add the `userConfig` entry and new description to section 16.
28. The new file names (`speech-checks.ts`, `speech-guard.ts`) are noun-form, against the global rule "verb+object; component-prefixed; atomic". Fix: rename to `speech-check-reply.ts` and `speech-hold-reply.ts` or similar.
29. Receipts store every full reply in plain files (line 278). Say so in the plain words for Jackson, or store only the sentence text that was flagged. Fix: add a plain-words line in the Jackson sections and an option to store flagged sentences only.
30. Tests that cannot be run in the kit: the spec notes the kit cannot stub models (line 246) and piece 1 records that the kit cannot make a `tool.call` hook throw. So the hold/flush/`.catch` behaviour is proven only by live `claude -p` runs on Haiku; interactive and desktop were never tested (block research:221, test results:31). Fix: make a live desktop run with Jackson watching a gate for every slice, and say in the Jackson sections that kit tests do not prove it.

## Coverage (what was opened; no verdict implied)
- Opened in full: the spec, the rules file, the judge-advice record, the build-notes record, the evidence file, `cases.jsonl`, `prev_user.json`, `guard-piece-1-spec.md`, the mod's `register.ts` and folder listing.
- Opened by cited range in the d.ts: 1200-1235, 2670-2710, 3300-3470, 4105-4115, 4640-4655, 5300-5330, 6420-6455, 6645-6675, 13130-13150, 14495-14510, 14540-14800. In reference.md: 195-225 and the `session.start`/`/clear` lines.
- Opened memory files: `anthropic-is-tie-breaker`, `fail-closed-means-tell-jackson`, `no-guesses-ever`, `helpers-sonnet-or-haiku`, `build-in-vetted-partitions`. Other memory names were read only as MEMORY.md index lines (ⁱⁿᶠ beyond those lines).
- Not opened: the performance skills other than performance-optimization, the Anthropic pages behind the judge-advice record, any desktop-app run.
