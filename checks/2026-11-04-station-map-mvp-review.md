# Review: station map MVP spike (2026-11-04)
Reviewer: separate read-only agent. SIGN OFF: NO (two blocking items, both small).

## Evidence
1. Tests: `python3 -m unittest test_check_station_map` = 23 tests OK. `python3 -I check_station_map.py station-map.json` = exit 0. md5 of test file + 19 fixtures all match tests-md5-before.txt (20 of 20).
2. Quotes: all 7 cited .md lines and AGENTS.md lines 39/43/67/71 and plan-frozen line 91 opened. Text-match is true for all. Support judged:
 - Supports: Take the request (AGENTS:39, plan:91 "refined prompt"), Research ("Agents must have done some form of research", "source-driven development"), Write the plan (plan:91 "No agent should work without a plan", "spec-driven development", AGENTS:67), Challenge ("doubt-driven development", "reasoning skills"), Independent check (AGENTS:43), Hand back (AGENTS:71).
 - Does NOT support: Write the plan <- "## Phase 3: Clarifying Questions" (that is asking Jackson, i.e. Take the request). Challenge the plan <- "## Phase 4: Architecture Design" (design, not attacking a plan). 
 - Weak (heading only): "## Phase 1: Discovery", "## Phase 2: Codebase Exploration", "Phase 5: Implementation", "Phase 6: Quality Review", "Phase 7: Summary"; Build <- "The Carpathy discipline" (names a discipline, not a build step).
3. Placement: seed 20261104, random.sample(range(1,101),15) = items 1,3,27,30,42,48,50,64,70,76,80,81,84,89,95. Agreement 15 of 15. CAVEAT: not blind. I had printed the table before sampling; my picks were made from the "does" text but I had seen the answers. Treat as weakly independent. Items are short, so most placements are keyword-driven (read=Research, record in plan=Write the plan).
4. Counts re-run from the log: 162 update_plan calls, 204 mentions, 100 distinct; the 100 table rows equal the 100 distinct items in first-appearance order. Station tally (33/25/16/12/6/5/2/1) and jumps (37 back, 38 forward, 23 same; top jumps 10/8/4/3) recomputed from the table: match.
5. Work data: no work terms found. Unsourced: owner, exit_check, does, skills choices have no cited source (only "why" does). "helper on Sonnet" owner comes from memory notes, not cited. session-run-1 says placement was one reader, unchecked (disclosed).

## Blocking items
1. Two "why" quotes do not support their station (Phase 3 under Write the plan; Phase 4 under Challenge the plan). Fix: move Phase 3 to Take the request (or drop it), and drop or replace Phase 4 with a quote about attacking a plan (e.g. AGENTS:67 red-team line); rerun checker. Note the checker cannot catch this by design (text match only).
2. This review's placement check is not blind, and the run's 100 placements are one-reader. Fix: have a fresh agent place the 15 items from items+station "does" text only (table hidden) and record agreement.
