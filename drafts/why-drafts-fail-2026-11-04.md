# Why drafts keep failing on draft three, 2026-11-04

Status: UNCHECKED. No separate agent has checked this file. ˢʳᶜ (project instructions:13, `/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md`)

## In plain words

- Nine helper agents read 99 review files from 2026-10-31 to 2026-11-04 and listed 1,114 problems. Thirteen were not real defects, so 1,101 count. ⁱⁿᶠ (helper reports; I counted their files with a script)
- A review did not find fewer problems as drafts went on. Per review: round one 14.8, round two 14.6, round three 13.1, round four or later 12.4. ˢʳᶜ (counted from the helper files: 40 reviews in 11 review series)
- The same kinds of mistake come back. Of 345 later-round problems, 313 were a kind already found in an earlier round of the same document. Chance alone would give about 272, so the repeat is real but modest. The bigger fact is that only a handful of kinds exist, and each one is found again in every round. ˢʳᶜ (computed)
- Five kinds make up most of it: facts stated without opening or running the source (222 first-time), cases left out (217), quotes and citations that do not match their source (147), a draft that contradicts itself (122), and standing rules not followed (107). If you count only the problems the reviewers marked as blocking, the fifth kind changes: checks that cannot fail replace standing rules. ˢʳᶜ (computed)
- Two of your written rules cover some of these: do every check before draft one, and stop at three drafts. Both are only text. Nothing runs them. The guard spec is now version 4, and the one rule that says stop at three did not stop it. The only live check I found that looks at claims in a reply is the one for shell commands; none looks at draft files. ˢʳᶜ (`~/.claude/settings.json` hook list; `check_commands_run.py` header)
- I wrote `tools/predraft_check.py`. It runs the checks a program can do on a draft and on every file it cites. On the guard spec it finds 11 failures and 28 warnings. The failures are real: one spliced quote, eight shortened quotes, one criterion nothing points at, and the draft number. ˢʳᶜ (output below)
- Two kinds cannot be fixed by a program: facts whose meaning must be read, and cases left out. For those the pre-draft step is a table filled by a different agent. ⁱⁿᶠ (my judgment from the cause counts)

## Method and limits

- Receipts: every file in `checks/` dated 2026-10-31 to 2026-11-04, by file name or modified date (the engineer-type-map files are modified 2026-11-03). That is 95 review files plus 4 that hold no findings (two answer-key files, a claims list, a clean pass). ˢʳᶜ (`ls`, `stat`)
- Reading: nine Sonnet helpers (medium effort), 9 to 12 files each, wrote their findings as JSON in the scratchpad, copied to `drafts/why-drafts-fail-2026-11-04-data/`. I did not re-read all 99 files myself. I read the two memory files, the 2026-10-31 cause analysis, the guard spec, the speech-spec version 3 receipt, and about 120 sampled helper rows. ⁱⁿᶠ for anything in a receipt I did not open
- Quotes: I checked every one of the 1,114 helper quotes against its receipt file: 1,107 are exact, 7 are not and none of the 7 is used here. Every quote below is a verbatim substring of its receipt. ˢʳᶜ (script)
- Cause labels are the helpers' reading of what the drafter did or skipped. Receipts rarely say why, so each label is an inference from the finding. I read about 120 rows across all causes and found the labels plausible; I did not re-code them. ⁱⁿᶠ Fix if it matters: have a second agent re-code a random 100 and compare.
- Cleaning: 13 rows removed as not defects (checker limits, "not counted", a reviewer's own coverage gap). 22 one-off labels the helpers invented (42 rows) were folded into the 12 named causes (see data folder `clean.py`). Counts below use first-time findings as the main number; 60 repeats and 29 of unknown newness are in the "all" column only. ˢʳᶜ
- Severity is the receipt's own label, grouped by me: high = blocking, blocker, fail, high, must-fix, fatal, serious, would change the design, wrong; 206 of 1,114 give no label. Grouping is mine, so a label like "FAIL (minor)" is placed with low. ⁱⁿᶠ

## Hindsight check: what was knowable when the drafts were written

- Both rule files were written 2026-10-31 at 17:10 and 17:25. Only one of the 95 review files is older than the first rule file. So the rules and the known causes existed before almost every draft reviewed. ˢʳᶜ (`stat`)
- The 2026-10-31 analysis of the alias plan already named "not run or read first" as the top cause (24 of 44). It is still first today (222). It produced the two memory files; I found no hook or program that runs them. ˢʳᶜ (`review-causes-2026-10-31.md`; hook list) ⁱⁿᶠ for the AGENTS.md rules, which I did not open
- Helpers marked 1,032 of 1,101 defects as knowable at draft time, 66 unclear, 3 not knowable. Their basis was the receipt text, not the drafter's own record, so this is the weakest number here. ⁱⁿᶠ
- Lessons that do not survive: the 3 rows the helpers marked not knowable (status lines that went stale only once the final receipt existed; a handover file written before a later rule; a billing question that needs a real refresh to test). I wrote no check for them. The 66 unclear rows are unresolved; I also wrote no check for those. ˢʳᶜ (helper files)
- The hindsight tool `pattern_check` rated my claim "LOW" because it compares word overlap between outcomes, not causes. It does not test the claim, so I tested it with counts instead (313 against 272 by chance). ˢʳᶜ (tool output; computed)

## The cause table

Counts: all = every defect; first-time = not a repeat of an earlier round; high = first-time and labelled blocking-level by the receipt; receipts = distinct files holding the cause (of 95).

| Cause | all / first-time / high / receipts | Two findings, quoted | Existing rule and why it failed | Pre-draft check |
|---|---|---|---|---|
| **Not run or opened first** | 240 / 222 / 46 / 72 | "The Acceptance numbers in both research files are wrong (49 of 52 citations)." (2026-11-02-independent-read.md)<br><br>"lists Battery's uncommitted files as 6 items; `git status` in battery-harness also shows untracked `.DS_Store`" (2026-11-02-fail-closed-check.md) | Covered. plans-three-drafts-max: "run every command and check every fact"; work-from-the-record: no training data, follow official sources. Why it still happened: a reminder with nothing enforcing it, and too vague to act on ("every fact" has no list and no record of what was run). The scripts the rule names were session scratch files; the copy I opened (sq-private/tools/spec-checks/speccheck5-docs.py) opens one fixed spec path. | **SCRIPT + AGENT.** Before the first draft, open every file and run every command the draft will lean on, and save each output to a file. SCRIPT part (predraft_check P1, P2, P5, P6): each cited path exists, each cited line exists and is not blank, each source mark has a file/line/run note, each claim of absence shows its search. AGENT part: a fresh agent opens every cite and answers "does this line say that, yes or no". |
| **Cases left out** | 234 / 217 / 27 / 64 | "Related-list occupations in the computer and data groups are missing." (engineer-type-map-task-02-check.md)<br><br>"Only the final message is checked. Text between tool calls, Write/Edit content, commit messages and subagent prompts reach Jackson or the record unchecked" (2026-11-02-evidence-first-redteam.md) | No rule exists. Nearest: plans-three-drafts-max says "write the review checklist" before draft 1 but not what goes on it; the MEMORY.md index line "Read everything before replying" is about reading, not about listing every item a draft must cover (index line only, not opened). | **HUMAN/AGENT (script gives a hint only).** Before the first draft, write a coverage table: one row for every item in each source range the draft restates (every rule in a cited memory or skill range, every input case, every named type or event), with a "where the draft handles it" column. A different agent fills the column; a blank row is either covered or marked out of scope with a reason. SCRIPT hint (E1): lists cited .md ranges holding list items that the citing line does not echo. It cannot know the full set. |
| **Quote or citation does not match** | 155 / 147 / 21 / 55 | "Not exact. P:17 reads "i dont want any redundant skills anymore on this system as a goal"." (2026-11-04-train-spec-2-review-a.md)<br><br>"arXiv abstract page lists no venue." (2026-11-04-research-enforcement-limits-check.md) | Covered. work-from-the-record: "Quote Jackson exactly, never shortened with '...'", and run the citation/quote scripts before review. Why it still happened: a reminder; no script is wired to run. Version 4 of the guard spec, written after the rule, still has 1 spliced quote and 8 ellipsis quotes (script output below). | **SCRIPT.** Run predraft_check P3 (a quote directly followed by a citation must be in the cited lines; found elsewhere in the file counts as a defect) and P4 (no quote shortened with an ellipsis). P2 proves every cited line exists and is not blank. |
| **Draft contradicts itself** | 129 / 122 / 23 / 49 | "A368 and A364 read against each other." (2026-11-02-spec-final-review.md)<br><br>"Fit rule contradicts itself, and departs from the approved design without saying so" (2026-11-03-research-plan-check.md) | No rule exists. Nearest: "Rewrite each draft whole" (aimed at patch damage, not at checking the whole draft against itself). | **SCRIPT + AGENT.** Run predraft_check X1 to X5: every section reference, fail-rule reference and question name resolves; every receipt finding has a row in the "where it went" table; every success criterion is named elsewhere. AGENT: one reviewer reads the whole draft once for statements that disagree, with a list of numbers and names the draft uses in more than one place. |
| **Standing rule not applied** | 126 / 107 / 7 / 46 | "Short: FAIL. Word counts: AI engineer 858, AI ops 967, MLOps 796; the approved example is 396." (2026-11-04-three-choices-check.md)<br><br>"AGENTS line 27 (Battery rule, copied) says one question per message." (2026-11-02-handoff-check.md) | Covered by CLAUDE.md (cite, plain words, fail closed) and many memory index lines. Why it still happened: a reminder with nothing enforcing it. The rules are spread over more than 30 memory index lines; the drafter has no single list to carry. drafts/enforcement-mods-candidates.md (2026-11-04) lists 17 repeating rules a program could enforce and says "Nothing here is approved or built". | **SCRIPT + AGENT.** SCRIPT (C1 to C3, M1): in the parts marked for Jackson, no code-like labels, no file:line, no apology or "you're right", no lowercase battery, no Kit/WLU, no "Andre"; numerals and backticked text are listed. AGENT: a rules-applied table made before drafting, one row for each CLAUDE.md rule and each memory index line that touches the kind of draft, with where the draft follows it. |
| **Check that cannot fail** | 90 / 85 / 19 / 44 | "Claims and evidence are never bound. Haiku extracts "claims" and matches them to log excerpts" (2026-11-02-evidence-first-redteam.md)<br><br>"nothing checks the merged skill still carries them" (2026-11-04-train-spec-2-review-a.md) | Partly. CLAUDE.md (in its hooks bullet): "Tests must prove behavior in real use, not just pass."; index line "Tests prove Jackson's asks". Too vague: nothing says a check must be shown failing once, or that each criterion names its test. | **SCRIPT + AGENT.** SCRIPT (X5, and the --selftest of this script): every success criterion is named in a build step or test. AGENT: for each check or test in the draft, say what input makes it fail; for code, a mutation run (break the guarded line, the test must go red). No mutation script exists in this tool yet. |
| **His choice missing or silent** | 76 / 70 / 18 / 38 | "The page-menu reference picture clashes with older answers, and nothing says which wins" (2026-11-02-spec-final-review.md)<br><br>"This is a call for Jackson (it decides whether row 125 can make type 9 poor)." (engineer-type-map-task-07-quality.md) | Covered. Index line "Never the client": mark self-made decisions (mine), then cut them and ask Jackson. Why it still happened: a reminder; marking depends on the drafter noticing a choice, and nothing compares the (mine) tags to the question list. | **SCRIPT + AGENT.** SCRIPT (M1 to M4): every (mine: name) tag has an Open question of that name, every Open question says what it blocks, questions do not point at each other, and a number that looks like a chosen limit carries a source or a (mine) tag. AGENT: a decision sweep before drafting that lists every pick, default, name, order and cap. |
| **Patch broke something else** | 35 / 31 / 5 / 19 | "their abstract does not define it." (2026-11-02-design-research-recheck.md)<br><br>"S04 note says "see S18, S25" and S17 note says "Contradicts S25"." (2026-11-02-ledger-check.md) | Covered and it seems to work. plans-three-drafts-max: "Rewrite each draft whole". Patch damage was 12 of 44 on 2026-10-31 and is 31 of 1,012 first-time findings now (3%); the two counts use different coders and categories, so this is a rough comparison. | **SCRIPT.** Rerun predraft_check after every edit, not only before review (the rounds line R1 counts drafts). Rewrite whole, as the rule says. |
| **Earlier finding not applied** | 5 / 0 / 0 / 3 | "#1 only partly fixed: stage 4 checks nothing, and mid-turn chat text before the last tool call is still unchecked until Stop (G2 only half says so)." (2026-11-02-stage-map-check-2.md)<br><br>"The diff file has no header and the copy is not named (review A B4, unfixed)." (2026-11-04-train-spec-3-review.md) | Partly. "fix all, repeat until a full round finds nothing new" says fix everything but gives no table that maps each finding to where it was fixed. | **SCRIPT.** Predraft_check X4: every numbered finding in the named receipt must have a row in the draft's "where it went" table. AGENT then opens the row's target and confirms the fix is there. |
| **New fact after drafting** | 4 / 4 / 1 / 3 | "The plan records two later events the spec does not carry; one spec sentence is now untrue." (2026-11-02-spec-final-review.md)<br><br>"Two addresses redirect (UIE to centercentre; interaction-design.org to ixdf.org)." (2026-11-02-design-research-final.md) | Not a drafter failure: the rule, fact or link changed after the draft was written. Do not add a check for these. | **none.** Nothing to check before drafting: the facts were not knowable then. |
| **Undecided branch planned** | 3 / 3 / 0 / 3 | "the spec fully designs steps that depend on unanswered decisions" (2026-11-04-train-spec-2-review-a.md)<br><br>"gives no way to run the real count without printing work names" (handoff-check-squire-2026-11-04.md) | Covered. plans-three-drafts-max: "Plan only to the next decision Jackson must make". Only 3 findings; the rule may be working. ⁱⁿᶠ | **HUMAN/AGENT.** Before drafting, list every branch that depends on an unanswered question; draft only the next decision. |
| **Other (one-offs)** | 4 / 4 / 0 / 4 | "Line 704 (A233) has a double space ("pointed at  —")." (2026-11-02-independent-read-2.md)<br><br>""Finished <new>" beside "Most recent refresh: <old dash.generated>"" (2026-11-04-squire-refresh-status-review.md) | One-offs; no common cause. | **none.**  |

Total: 1114 rows, 1101 defects, 1012 first-time, 60 repeats, 29 of unknown newness. ˢʳᶜ (`clean.py`)

## Reading the table

- **Top five by first-time count:** not run or opened first (222), cases left out (217), quote or citation does not match (147), draft contradicts itself (122), standing rule not applied (107). **Top five by high-severity count:** not run first (46), cases left out (27), contradicts itself (23), quote or citation (21), checks that cannot fail (19). Standing rules fall to seventh with 7. ˢʳᶜ (computed)
- Why draft three: every round re-finds the same kinds, so the fix for round one's instance never closes the kind. Examples: the train spec had 15, 18, 21 and 18 findings in four reviews; the statement ledger had 39, 38, 29, 21, 28 and 12 in six semantic-audit rounds. ˢʳᶜ (helper files)
- Rounds beyond three: train spec 4 reviews, home-screen spec 6, ledger 6, guard spec at version 4. The three-draft rule says "Draft 3 fails → stop and tell Jackson what is open." The rule is written for plans; the ledger is a record, so it may be outside the rule. ⁱⁿᶠ
- Existing enforcement: Stop hooks run notifiers, a style gate, a length backstop, a dead-name leak detector (`stop-verify.sh`) and `check_commands_run.py` (shell commands in replies). A write gate checks that a plan cites Cortex and AGENTS.md before edits in one repo. I opened the headers of `gauntlet-gate.sh`, `speak-style-gate.sh`, `stop-verify.sh` and `check_commands_run.py`; none of the four checks citations, quotes or the draft count. I did not open `speak-style-len-backstop.sh`. ˢʳᶜ / ⁱⁿᶠ

## The script

`/Users/andre.richardson/Documents/jackson-richards/tools/predraft_check.py DRAFT.md` runs these checks on the draft and every file it cites, prints counts of items looked at (a check that looked at nothing prints NOT RUN, not a pass), and exits 1 on any failure. It has a `--selftest` that builds a draft with a known defect for each of 21 checks and requires each to fire. ˢʳᶜ (run: `SELFTEST: PASS (every check can fail)`)

| Id | What it checks | Cause it targets |
|---|---|---|
| P1 | every absolute path exists (and warns on paths under /private/tmp) | not run first |
| P2 | every `name:line` citation: file readable, line within the file, not blank | not run first, quote or citation |
| P3 | a quote directly followed by a citation is inside the cited lines (near but outside is a warning; elsewhere in the file is a failure) | quote or citation |
| P4 | no quote shortened with an ellipsis | quote or citation |
| P5 | every source mark outside Part A has a file:line, path, URL or run note on its line | not run first |
| P6 | a claim of absence marked as source-checked shows the search | not run first |
| M1 | every (mine: name) tag has an Open question of that name | his choice |
| M2 | every Open question says what it blocks | his choice |
| M3 | Open questions do not point at each other | his choice |
| M4 | a number that looks like a chosen limit has a source or (mine) tag | his choice |
| X1 to X3 | section references, fail-rule references and question names resolve | contradicts itself |
| X4 | every numbered finding of the named receipt has a row in the "where it went" table; the problem count matches | earlier finding not applied |
| X5 | every success criterion is named elsewhere; build-step check lists name real criteria | checks that cannot fail |
| C1 to C3 | in parts marked for Jackson: no code-like labels, no file:line, no apology/you're right, no lowercase battery, Kit, WLU, Andre; numerals and backticks are warnings | standing rule |
| R1 | draft number: version 4 or more, or 3 or more reviews naming the draft, fails (the stop-at-three rule) | steps skipped |
| R2 | status line present; a status other than UNCHECKED needs a newer receipt | steps skipped |
| E1 | hint only: cited .md ranges with list items the citing line does not echo | cases left out |

Not checked by any script, so a person or agent must: whether a cited line means what the sentence says; whether anything was left out; whether two statements in different words disagree; whether a test would catch the fault it claims to. ⁱⁿᶠ

### Changes made to the script after its first run

The first run (kept as `predraft-check-guard-piece-2-spec-2026-11-04-run1-first-version-of-script.txt`) gave 29 failures; the final run gives 11. Each change removed a false alarm; none loosened a check on a real defect. ˢʳᶜ (both outputs)

- Quote pairing: a quote whose first character is punctuation or space, or whose last is a space, is a mismatched pair of quote marks, not a quote. Removed false failures such as `". The only support is the voice file..."`.
- A quote is tied to the citation within 25 characters after it (failure if it does not match) or within 90 characters (warning, because the citation may belong to another phrase). Moved own-wording quotes such as `"I do not know"` from failure to warning.
- Matching ignores double-quote marks and the leading `*` of `.d.ts` comment lines. This cleared `"no great question"`; the source has those words inside inner quotes.
- The literal `(mine: question name)` in the draft's own instructions is not a tag.
- A build-step "Check:" list is cut at the first sentence end, so trailing prose is not read as check names.
- "apologies" used as a topic word is a warning; an apology act is a failure.
- Citation-hint check limited to `.md` sources (`.d.ts` comment lines looked like list items).
- Added the "looked" column and NOT RUN, M4, and the selftest. After the first selftest M3 did not fire; the cause was that the first line of an Open block was dropped. Fixed and rerun.

### Result on `drafts/guard-piece-2-spec.md` (version 4, 793 lines)

Full output: `drafts/predraft-check-guard-piece-2-spec-2026-11-04.txt`. Exit code 1. ˢʳᶜ (run this session)

Hand triage of the 11 failures:

- Line 392: the quote "shown beneath the answer; the transcript's record is never rewritten" is spliced. The source (types file:4646-4651) reads "show it beneath the answer (a synopsis, a TL;DR line); the transcript's record is never rewritten." Real; the version 3 reviewer did not list it. ˢʳᶜ (opened both)
- Lines 299, 301, 303: Jackson's own words shortened with "…". Real under the exact-quote rule. ˢʳᶜ
- Lines 310, 311, 318, 337: text of agent replies shortened with "…". The rule is written for his words, so this is a judgment call. Line 407: a documentation sentence shortened with "…"; judgment call. ⁱⁿᶠ
- Line 576: the criterion "No jargon check, no length cap" is named nowhere else. Real: no build step or test points at it. ˢʳᶜ
- Line 1: draft number 4. Real: the stop-at-three rule. ˢʳᶜ

Your examples: every (mine) tag has an Open question (0 missing of 26 tags). No code like T20 or D10 is in a part marked for Jackson (194 lines scanned; T20 and D10 appear only on line 251, in the builder part). All 21 distinct cited paths that were checked exist; seven of them live only under /private/tmp. All 219 citations resolve to a non-blank line. ˢʳᶜ (output)

Selftest: all 21 checks fire on a known-bad draft, so none is a check that cannot fail. It proves the checks fire; it does not prove they catch the real defects of other drafts. ⁱⁿᶠ

## Script output on the guard spec (verbatim)

```
predraft_check.py  2026-11-04 20:43:11
draft: /Users/andre.richardson/Documents/jackson-richards/drafts/guard-piece-2-spec.md (793 lines, sha256 d6463190d6bc1fa0)

id   check                                                 FAIL  WARN  PASS  looked
P1   cited absolute paths exist                               0     1    21      22
P2   cited file:line exists and is not blank                  0     0   219     219
P3   quoted words are at the cited line                       1     4    13      18
P4   no quote shortened with an ellipsis                      8     0     0       8
P5   ˢʳᶜ mark has a locator                                   0     8     0       8
P6   absence claims show the search                           0     2     0       2
M1   every (mine) tag has an Open question                    0     0     0      26
M2   every Open question says what it blocks                  0     0     0      14
M3   Open questions are independent                           0     1     0      15
M4   chosen limits carry a source or (mine)                   0     3     0      10
X1   section references resolve                               0     0     0      85
X2   fail-rule references resolve                             0     0     0      20
X3   question names resolve                                   0     0     0      29
X4   every receipt finding has a row                          0     0     1       1
X5   criteria are used and defined                            1     0     0      17
C1   no codes in Jackson parts                                0     0     0     194
C2   no banned words in Jackson parts                         0     1     0     195
C3   no file:line, backticks or numerals in Jackson parts     0     8     0     202
R1   draft number within 3                                    1     0     0       1
R2   status and receipt                                       0     0     0       1
E1   cited lists echoed (hint only)                           0     0     0      15

TOTAL: 11 FAIL, 28 WARN

[WARN] P1 line 5: 7 cited paths live under /private/tmp (lost on reboot or cleanup); copy the evidence into the workspace before relying on it: guard-piece-2-spec.v3.backup.md; guard-spec-evidence-2026-11-04.txt; guard-spec-evidence-v4-2026-11-04.txt; cases.jsonl; split.py; reference.md
[WARN] P3 line 219: quote with a citation nearby is not in the cited file (own wording, or the cite belongs to another phrase); read it: "I do not know"
[WARN] P3 line 250: quote with a citation nearby is not in the cited file (own wording, or the cite belongs to another phrase); read it: "label check unknown"
[WARN] P3 line 320: quote with a citation nearby is not in the cited file (own wording, or the cite belongs to another phrase); read it: "I think your last question meant my plan treated code as out"
[FAIL] P3 line 392: quote directly followed by a citation, but the words are not in the cited lines (altered or wrong source): "shown beneath the answer; the transcript's record is never rewritten"
[WARN] P3 line 392: quote with a citation nearby is not in the cited file (own wording, or the cite belongs to another phrase); read it: "the guard note could not be built; see the log"
[FAIL] P4 line 299: quote is shortened with an ellipsis (rule: exact quotes, never '...'): "Break it up into partitions so that you are working on a small chunk, "
[FAIL] P4 line 301: quote is shortened with an ellipsis (rule: exact quotes, never '...'): "So you're creating one mod that controls what models sub-agents are op"
[FAIL] P4 line 303: quote is shortened with an ellipsis (rule: exact quotes, never '...'): "None of this is sounding like a plan…"
[FAIL] P4 line 310: quote is shortened with an ellipsis (rule: exact quotes, never '...'): "**The mistake:** I started the three readers…"
[FAIL] P4 line 311: quote is shortened with an ellipsis (rule: exact quotes, never '...'): "**Fixed it:** the page now copies the saved list…"
[FAIL] P4 line 318: quote is shortened with an ellipsis (rule: exact quotes, never '...'): "**Storyboard:** your Figma storyboard sets the name in Source Sans 3 B"
[FAIL] P4 line 337: quote is shortened with an ellipsis (rule: exact quotes, never '...'): "…do I leave them, or will you delete them?"
[FAIL] P4 line 407: quote is shortened with an ellipsis (rule: exact quotes, never '...'): "a user-role row the person does not see as typed … the model reads it"
[WARN] P5 line 452: ˢʳᶜ mark with no file:line, path, URL or run note on the same line: - Marks: a reply full of ˢʳᶜ and ⁱⁿᶠ, a path and a backtick command comes through intact; 
[WARN] P5 line 532: ˢʳᶜ mark with no file:line, path, URL or run note on the same line: - Keep every ˢʳᶜ and ⁱⁿᶠ mark, path and backtick command on sentences that stay.
[WARN] P5 line 668: ˢʳᶜ mark with no file:line, path, URL or run note on the same line: - `hooks/speech-check-reply.ts` (pure functions), `hooks/speech-hold-reply.ts` (the step h
[WARN] P5 line 717: ˢʳᶜ mark with no file:line, path, URL or run note on the same line: - Sonnet. Gain: in an older test on a different rule it wrongly flagged 2 of 25 fine repli
[WARN] P5 line 718: ˢʳᶜ mark with no file:line, path, URL or run note on the same line: - Haiku. Gain: may be faster and cheaper. ⁱⁿᶠ Cost: in that test it wrongly flagged 19 of 
[WARN] P5 line 719: ˢʳᶜ mark with no file:line, path, URL or run note on the same line: - Another model you name. Anything above Sonnet needs your yes. ˢʳᶜ
[WARN] P5 line 749: ˢʳᶜ mark with no file:line, path, URL or run note on the same line: **Voice file.** Is the long block of standing rules in your output-style file yours? It is
[WARN] P5 line 776: ˢʳᶜ mark with no file:line, path, URL or run note on the same line: **Marked guesses.** A sentence that carries the unsourced mark ⁱⁿᶠ says it is a guess. You
[INFO] P5 line 15: Part A carries 12 ˢʳᶜ marks; their locators must be in B1 (11 rows). Script cannot match them one to one.
[WARN] P6 line 90: absence claim marked ˢʳᶜ without the search that shows it: - Labels that are not in any file, such as a ticket number like the one you named, are not
[WARN] P6 line 534: absence claim marked ˢʳᶜ without the search that shows it: - Say things to him in plain words, with no codes, no file:line and no technical terms. ˢʳ
[INFO] M1 line 0: (mine) tags by question: builder picks=16, code folders=1, examples=8, notes position=1
[WARN] M3 line 734: Open question 'scope' points at question 'code folders'; the section says none waits on another
[WARN] M4 line 326: a number that looks like a chosen limit has no source and no (mine) tag: | 15, 8 | "My guess: 5 minutes, shown, icons." | flag |
[WARN] M4 line 330: a number that looks like a chosen limit has no source and no (mine) tag: | 15, 5 | "Idle time before the screen fades: 5 minutes / other?" | none: options, no pick
[WARN] M4 line 648: a number that looks like a chosen limit has no source and no (mine) tag: | Cap on his message given to the Unneeded check | the first 4000 characters |
[FAIL] X5 line 576: criterion 'no jargon check, no length cap' is named nowhere else (no build step or test points at it)
[WARN] C2 line 97: banned phrase (apology or 'you're right') in a Jackson part: apologies
[WARN] C3 line 21: numerals in a Jackson part (3): ## What changed since version 3
[WARN] C3 line 95: numerals in a Jackson part (3): - The quotes of your decisions that version 3 credited to "your messag
[WARN] C3 line 717: numerals in a Jackson part (2,25): - Sonnet. Gain: in an older test on a different rule it wrongly flagge
[WARN] C3 line 718: numerals in a Jackson part (19,25): - Haiku. Gain: may be faster and cheaper. ⁱⁿᶠ Cost: in that test it wr
[WARN] C3 line 723: numerals in a Jackson part (15): - 15 seconds. Gain: short wait. Cost: slow checks fail more often. ⁱⁿᶠ
[WARN] C3 line 724: numerals in a Jackson part (30): - 30 seconds. Gain: fewer failures. Cost: a long wait in cutting. Fix:
[WARN] C3 line 725: numerals in a Jackson part (60): - 60 seconds. Gain: almost no failures. Cost: a very long wait. Fix: s
[WARN] C3 line 787: numerals in a Jackson part (3): **Original message.** The quotes of your decisions that version 3 cred
[INFO] R1 line 1: title says version 4; 1 receipt(s) in checks/ name this draft: 2026-11-04-speech-spec-v3-doubt.md
[FAIL] R1 line 1: this is draft 4. Rule (plans-three-drafts-max): a plan passes review in 3 drafts at most; draft 3 failing means stop and tell Jackson what is open
[INFO] R2 line 3: status UNCHECKED (correct while no separate agent has checked this version)
[INFO] E1 line 159: cites doubt file:110-114, which holds 4 list items; 3 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 419: cites test results:5-10, which holds 6 list items; 4 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 427: cites block research:20-22, which holds 3 list items; 1 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 661: cites rules file:134-141, which holds 8 list items; 8 show no word echoed on this line (check nothing was left out)

RESULT: FAIL (do not send to review)
```

## Files

- `/Users/andre.richardson/Documents/jackson-richards/tools/predraft_check.py`: the script.
- `/Users/andre.richardson/Documents/jackson-richards/drafts/predraft-check-guard-piece-2-spec-2026-11-04.txt`: final output on the spec.
- `/Users/andre.richardson/Documents/jackson-richards/drafts/predraft-check-guard-piece-2-spec-2026-11-04-run1-first-version-of-script.txt`: first run, kept.
- `/Users/andre.richardson/Documents/jackson-richards/drafts/why-drafts-fail-2026-11-04-findings.md`: step 1, all 1,114 rows (receipt, finding, severity as given, first-time or repeat, cause).
- `/Users/andre.richardson/Documents/jackson-richards/drafts/why-drafts-fail-2026-11-04-data/`: the helper JSON, the cleaned rows and `clean.py`, so the counts can be redone. Purpose: raw material for this file only.

## Open

- Nothing in this file is mine to decide for you. These are for you to answer, one at a time: should the script be wired to run automatically when a draft file is written (it would need a hook; I changed no settings), and should the three-draft rule stop apply to records like the ledger? ⁱⁿᶠ
