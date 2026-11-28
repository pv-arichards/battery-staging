# Review receipt: handover and compact prompts, 2026-11-04

Reviewer: fresh helper (read both files in full; read-only except this receipt).
Files reviewed (md5 at review time):
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/memory/HANDOVER-2026-11-04-1721.md` acec39ef26f0f7000727bf684b16690e
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/memory/COMPACT-PROMPTS.md` b545eabc81633b5907177e226b36e851

## Result: PASS (0 blocking, 5 should fix, 3 minor)

Every path exists, every command runs, every quote marked exact is exact, every spot-checked fact matches. The should-fix items are gaps a fresh agent would hit, not wrong statements.

## Check 1: paths. PASS
- 20 paths tested with `[ -e ]`; all exist (plan record, his-words-all.md, harvest tool, spec, station-map.json, hooks.md, s2.txt, s5.txt, backup settings, both check files, AGENTS.md, memory note, settings.json, .claude.json).
- `...` expands to `.../battery-harness/docs/specs/2026-11-03-skill-map-research`; train-mvp-spec.md, prep/spike/station-map.json, prep/research-records/2026-11-04-according-to-anthropic-s-official-docs-w/sources/, sources/hooks.md all exist.
- The find command from the handover returned 5 results (`wc -l` = 5). md5 of each: 21e4a919013e299ad6e97ff42b7d7f1c x5. Matches. The five paths match items 1 to 5 (the `~g2` one is item 3; the spaced Application Support one is item 5).
- `train-mvp-plan.md` is gone (`find` returned nothing), as stated.

## Check 2: commands. PASS
- Five-copies find: runs, 5 results.
- Harvest: `python3 -I tools/harvest_his_words.py <scratch file>` ran (12 s): "1599 messages; read 1107 of 1107 logs". Handover says 1598; the one extra is the message sent after the handover (diff shows only the 22:19 message added). Not an error. I wrote to a scratch path, not the real file.
- Station-map tests: `python3 -m unittest test_check_station_map` in prep/spike: "Ran 23 tests ... OK". With `-I`: "FAILED (errors=1)", which matches the "must run without -I" pitfall.
- `claude plugin validate <copy 1 dir>`: exit 0, "Validation passed with warnings", exactly 3 "without quotes" hook warnings plus 1 separate icon warning. Matches the pitfall.
- Running servers: PID 2003 on 127.0.0.1:8017, 8787 (PID 14333), 8788 (PID 66803), 5177 (node 66870) all listening.

## Check 3: quotes. PASS
`grep -F` on his-words-all.md, each count 1:
- Objective (full 427-character message at line 10054, whole message, spacing "misunderstandings . Just" intact)
- "Yes, try it" (line 9990), "Fix the handoff hooks" (9994), "Files, then restart" (10002), "Runs between sign-offs" (10034), "Yes, hand off" (10062), "use glean" (10030)
- "Turn off the hook that I never asked for" (10014): exact, but a partial quote. His message continues "that . /reasoning-services:reasoning-guide ..." (see minor 1).
- Anthropic quotes: "holds the loop, the branching, and the intermediate results itself" s2.txt:30; "No mid-run user input" and "For sign-off between stages, run each stage as its own workflow" both s2.txt:352.

## Check 4: facts. PASS
- s2.txt:352 and s5.txt:250 (new agents folder needs restart) and s5.txt:311 (`omitClaudeMd`) say what the handover says.
- PID 2003: parent 1 (launchd), started Thu Oct 22 01:43:04 2026, runs `.../local-agent-mode-sessions/71a9b085.../3d8c2b82.../rpm/plugin_016acmMnwMu4UBCJpqAdBUXV/scripts/claude-observer.py serve --port` (8017 per lsof). The script path exists.
- Folder dates (`ls -ld`): app 71a9b085/3d8c2b82 Oct 25 02:35; app 3cae0860/5b5b8580 Nov 4 02:56. Match.
- `~/.claude.json` oauthAccount: accountUuid prefix 3cae0860, organizationUuid prefix 5b5b8580. This session's env `CLAUDE_CODE_ACCOUNT_UUID` / `CLAUDE_CODE_ORGANIZATION_UUID` start with the same prefixes. Match.
- Git (read-only): branch `chore/setup-supermatt-10x`, last commit `199f636`; modified AGENTS.md, README.md, docs/agents/issue-tracker.md; untracked as listed (also `.enola/`, `jx-practice/`, `pv-engineering/`, `.DS_Store`, not named but covered by "many untracked").
- Hook removal: current `~/.claude/settings.json` has 0 `check_named_skills` references; diff against the backup shows the hook block removed. AGENTS.md line 75 and memory index line 37 match the "Fail closed" claims.
- Anthropic loading.md (fetched this session, https://code.claude.com/docs/en/plugins/loading.md): confirms synced/ = plugins synced from claude.ai; terminal sync downloads and removes ones turned off; `syncClaudeAiPlugins: false` stops downloads and moves synced plugins to `~/.claude/plugins/.trash/`. The handover claim holds.
- Hook shape: copy 1 hooks.json has 3 hooks, `node ${CLAUDE_PLUGIN_ROOT}/scripts/<name>.js`, no `args`. Match.
- `node`: PATH node is the fnm per-shell path; `/opt/homebrew/bin/node` also exists (symlink). "Unverified" stays accurate.
- Not re-verified by me (would mean reading work-account data): "work email and org name were found only in app folder 71a9b085/3d8c2b82". Handover already marks the "work" label as inferred.

## Check 5: work data. PASS
Read both files by hand and grepped for `@`, URLs, `.com`, `.org`, WLU, Squire, solemn, Gallant. No work email, no company name, no colleague names, no other people's emails. Only opaque 8-character account/org id prefixes (71a9b085, 3d8c2b82, 5b5b8580, 3cae0860); no full UUIDs. "Glean" is a vendor tool name, not a company. Files sit under untracked `memory/` (git shows `?? memory/`, not ignored), so see should-fix 5.

## Check 6: can a fresh agent resume from it alone?
Mostly yes: objective, four decisions, evidence, stops, carried and not-carried permissions, open questions, next steps, state recheck are all there. Gaps below.

## Should fix (5)
1. **Open Question 2 lists two routes; the docs give a third, narrower one.** loading.md "Control which synced plugins load": `claude plugin disable <name>@synced` saves `"<name>@synced": false` in user `enabledPlugins` (one plugin only). The handover says "per documented routes" and names only claude.ai off and `syncClaudeAiPlugins` false. Fix: add the per-plugin route to Open Question 2, and note the doc says Cowork copies are downloaded into the session's own environment (relevant to copy 5, undocumented for deletion).
2. **loading.md is cited but not saved in the repo.** `syncClaudeAiPlugins` appears in no saved source (grep across jackson-richards found only the handover); install.md is saved at `.../sources/install.md:296`, loading.md is not. Fix: save the page under `.../sources/loading.md` and cite the path in "The five copies" section.
3. **The fresh agent is not told to read AGENTS.md.** The After prompt and handover do not point to `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md`. It holds the rules the handover relies on but does not restate: end every message with "Questions for you" (each with short choices and a suggested default), helpers on Sonnet or Haiku with model and effort named, plain words, sign-off before presenting. The root `jackson-richards/CLAUDE.md` loads instead if the session starts there, and it points to an old `HANDOFF.md` (Sep 24). Fix: add "Read battery-harness/AGENTS.md in full" as step 1 of the After prompt and handover Next Steps, and give the first question's wording with choices (Yes still use / No / Not sure; suggested default: ask him plainly) in plain words, not the third-person "Does Jackson still use...".
4. **Settings differ from the backup by more than the hook.** `diff` of the sorted-JSON backup and current settings.json shows `advisorModel` "sonnet" in the backup and "opus" now, besides the removed hook. The handover says only the hook was removed and lists "settings changes" as ask-first. Cause unknown (ⁱⁿᶠ). Fix: note it in the handover as seen-not-caused-by-this-session, or ask Jackson whether he changed it.
5. **"Recheck open pull requests" has no working command.** `gh pr list` in battery-harness fails: remote is `pv-arichards/solemn`, GraphQL "Could not resolve to a Repository", while AGENTS.md says tickets live in `pv-arichards/battery`. Fix: put the working command (or "no PR tooling works here; ask Jackson") in the handover, and add the validate command (`claude plugin validate <copy dir>`) which the pitfalls name but never give.

## Minor (3)
1. "Turn off the hook that I never asked for" is a partial quote of his message (the rest lists skill names). AGENTS.md says never shorten a quote. Fix: add "(message continues)" or quote in full.
2. "Short ids: org_account" is right for the synced names but the app-folder path (copy 5, and the folder dates line) is account/org. Fix: say so. Also two app folders not named exist: 71a9b085/5b5b8580 (Oct 25, the pair behind synced copies 2 and 3) and 3cae0860/3d8c2b82 (Jun 19). Fix: list them as unchecked.
3. Running `python3 tools/check_named_skills.py --help` prints a hook-style `{"decision": "block"...}` JSON (reads stdin). The handover does not name that command, but AGENTS.md says to run it by hand with `--text`. Fix if used: give the exact `--text` form.

## Not done
Did not read the work account folders (private data), so "found only in 71a9b085/3d8c2b82" is unchecked by me.
