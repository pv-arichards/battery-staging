# Reflection: the review train, 2026-11-05 to 2026-11-10

Asked by Jackson (2026-11-10): "so lets reflect on what went wrong on my adn your side so that we can start this over the right way ok?" Scope: his pick "Build sessions plus the small runs counted (Recommended)".
Skills followed: supermatt retro (with writing-for-agents), jx-logic-checking-hindsight-bias (hindsight session 54102fd1). Inputs: evidence/*.txt (fallback extract; the retro script refused the logs because their working folder changes mid-session, script lines 177-182), friction.md (fresh Sonnet reader, 270 events; it read long lines in part, so friction in the middle of a very long line may be missed), hindsight.md, small-runs.txt.
Ranked most severe first. Each item: what the record shows, its source, and the change that would stop it repeating.

## Agent side
1. **Things were built around a core that never finished one run.** On 2026-11-05 a real run showed "refuter cut off at the 40-helper cap; fixer/council/runner never ran" (B/memory/his-words-all.md line 12819). After that came the watcher, the gates, the Copilot step and copy-back (state.md "Completed"). Then four or more runs blocked the same way with 0 fixes (review.json files; his-words-all.md line 15801). The hindsight check keeps this lesson: the failure was on record, and the code's order made it certain. Change: before any add-on is built, one small real run must finish every station.
2. **A blocking question was dropped.** The 2026-11-05 question about that failure got no answer. The app's note said "do not re-ask", and the agent treated the matter as closed (his-words-all.md line 12819). Change: a blocker stays on the open list until it is answered, whatever a note says about re-asking.
3. **You often could not follow the questions.** 32 times (friction.md group 2; for example 78db649e:6280, a1302aac:1821). On 29 more you skipped the box and wrote a message instead (group 3). Change: each question gets one plain-words check before it is sent (the jx-query fairness step: "Could Jackson answer from the picker alone?").
4. **Failures came back, and named skills were skipped.** 22 times you called out the same failure returning (group 5; for example 78db649e:5191). 18 times you said invoked skills or rules were skipped (group 6; for example 78db649e:3704). Change: the skills you name are loaded and checked by script (check_named_skills.py) before work starts. That step was taken this session, but not every time before.
5. **Plans held untested facts, and money was spent before the cause was known.** The Task 0 draft said plans would fall back to the private folder when opened from Battery; the review found that wrong (findings R1-19, R1-27). A third full run was started after two runs had blocked the same way, with the counts already in hand (journal.jsonl of runs 06 and 07). Change: check every fact by command before drafting; after a blocked run, find the cause before spending on another.

## Your side (what the record shows, not character)
6. **The target kept moving while the train was being built.** 12 rule or option changes (group 7; for example a1302aac:1716). 11 times new scope was added mid-work (group 9). Where agent files live was set one way (78db649e:567, "put in jackson-richards/.claude for now") and later reversed (78db649e:4202). The outside reviewer was swapped twice (group 17). Change: freeze the done-list for one build piece, and note any later change for the next piece.
7. **The always-loaded rule files are large.** Battery AGENTS.md is 23,084 bytes with 32 rules; ~/.claude/CLAUDE.md is 5,723 bytes (wc). Every helper loads 37,909 characters of instructions (a helper log's "instructions" entry), and each critique adds a new rule (rule "A rule is a requirement"). The retro skill says these files "should be used incredibly sparingly, usually only for context pointers". Change: shrink them to pointers; move rules a script can check into scripts.
8. **The one-reason judge runs a whole second session on every reply.** It ran 84 times since 2026-11-09 (small-runs.txt). Each run is a separate `claude -p` session of about 18,000 tokens (two runs measured: 18,475 and 17,713). It is a Stop hook in your user settings (settings.json line 94). Its prompts also land in your saved words as if you wrote them (his-words-all.md line 15754). Change: decide whether it stays, and if it does, keep its prompts out of the saved-words file.

## Both sides
9. **Every plan review is a full train run, about 1.1 million tokens.** The rule "Plans pass review in three rounds at most" makes each round a train run, and the train's fixed shape (6 finders, double-checking before fixing, 40-helper limit) blocks on plans that raise about 20 findings. Measured: 1,088,246 and 1,111,893 tokens for the last two runs. Change: the review's size follows the size of the work (Anthropic's workflow guide: "Scale to what the user asked for").

## Lessons that did not survive the hindsight check
- "Should have predicted 54, 37 and 42 findings": those counts were not knowable before the reviews ran.
- "Should have known each helper loads the rule files": that was not known until it was measured on 2026-11-10.

## Not assigned to either side
45 stops or interrupts (group 1) and 23 status questions (group 4). The record alone does not show whose behaviour caused them.
