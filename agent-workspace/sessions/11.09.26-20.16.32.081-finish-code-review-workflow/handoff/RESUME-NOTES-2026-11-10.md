# Resume notes, 2026-11-10 (companion to HANDOVER-2026-11-10-1754.md)
<!-- Written by a helper (Sonnet) to close the gaps in J/checks/2026-11-10-handoff-1754-coldstart-r1.md. "C<n>" = that receipt's item numbers in its section C (it runs C1 to C33; the brief that ordered these notes numbered them 1 to 26 and some labels differ). Every claim is marked ˢʳᶜ (opened this session) or ⁱⁿᶠ with a fix. Choices that are the helper's own are marked (mine). -->

Short names: J = /Users/andre.richardson/Documents/jackson-richards; B = J/pv-arichards/battery-harness; SF = J/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow; W3 = SF/subagents/17-proof-run (trial 1 files; the earlier smoke run is in SF/subagents/12-proof-run); S = SF/subagents/10-build-answer-key-scorer; M = SF/subagents/15-build-meaning-check; L = SF/subagents/11-build-loop-find-check; LOGS = /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards; TP = B/docs/specs/2026-11-05-bat-code-review-workflow/trial-plan.md. Log times are UTC (Z); file times are local: 12:57:48Z = 07:57:48 local.

## 1. Tools (C1)
- The main session (the one Jackson types into) has the Workflow tool and the question box (AskUserQuestion). Helpers started with the Agent tool have neither. ˢʳᶜ
- Evidence: in LOGS/7d33f5ad-a930-48d8-9df5-fa97477ed1c6.jsonl (the proof-run session), 327 records of type "assistant", none from a helper; they hold 7 tool_use blocks named Workflow and 8 named AskUserQuestion (counted by the snippet in section 2). ˢʳᶜ
- The 12 helper logs of that session (LOGS/7d33f5ad-.../subagents/agent-*.jsonl) hold only Bash 116, SubagentHandback 13, Read 6, Write 5 calls; none is a Workflow or AskUserQuestion call. ˢʳᶜ Absence of calls is not proof of absence of the tool; the skill B/.claude/skills/jx-query/SKILL.md, table "Your level decides where the question goes", says a helper "has no question picker". ˢʳᶜ The helper that wrote these notes also had neither tool in its own list. ˢʳᶜ
- If a tool is absent in the main session: stop, and tell Jackson at the top of that reply what failed, the cause you found, and options (B/AGENTS.md "### Fail closed; nothing fails silently"; jx-query: "If AskUserQuestion is not among your tools at the coordinator level, stop the work that depends on the answer and tell Jackson plainly that the picker is missing. Do not fall back to a list in the reply."). ˢʳᶜ
- The proof-run session called both tools directly; its two ToolSearch calls loaded other tools (a decision-matrix set and SendMessage), not these. ˢʳᶜ

## 2. Worked calls (C2)
How a Workflow call looks: the tool takes two fields, `scriptPath` (full path to the script) and `args` (an object the script reads). Launch returns at once with a task id and a run id; the result comes later as a task-notification message (a user-side message holding `<result>` JSON, `<diagnostics>` and `<usage>`). ˢʳᶜ

(a) loop.js, trial 1. Call ids and times: set 1 toolu_01FaawP4Mu9HXQ1k6YhXoq1U 12:56:04Z, set 2 toolu_01BWWaKoJcNsGfucfQvwhquC 12:56:10Z, set 3 toolu_0181mnKVZkNYA7iX6PZX8iDJ 12:56:14Z. Set 3's input, long text shortened ("..."):
```
{"scriptPath": "SF/subagents/11-build-loop-find-check/loop.js"   (full path in the real call),
 "args": {"targets": ["release-plan.md"], "context": ["request.txt", "criteria.txt"],
   "files": {"release-plan.md": ["# Release plan: search page update", "", "## Goal", ... 21 lines],
             "request.txt": ["Check this release plan for problems."],
             "criteria.txt": ["Every release date in the plan falls on a Tuesday, Wednesday or Thursday.", ... 7 lines]},
   "maxAgents": 10}}
```
- Launch results gave run ids: set 1 wf_51528fb2-dee, set 2 wf_1cb102e5-66d, set 3 wf_56c558cb-a85. ˢʳᶜ
- Full args for set 3 and set 2 equal W3/t1-known-fail-writing-loop-args.json and W3/t1-known-fail-loop-args.json (compared by script: True, True). Built by `python3 -I W3/build_args.py <set> W3/t1-<set>-loop-args.json`. ˢʳᶜ
- WARNING, set 1 (found while writing these notes; HANDOVER Open Question 10): the call's args do NOT equal W3/t1-known-pass-loop-args.json. 13 lines differ (slugify.js line 8; slugify.test.js lines 12 to 23): the call record carried two real accented characters (U+0300) where the practice files and that args file hold the six-character text written in words as "backslash, u, 0, 3, 0, 0" (`od -c` of T/known-pass/slugify.js line 8 shows a backslash then `u0300`). So set 1's finders judged text that differs from the practice files. ˢʳᶜ Checked again this session (python, parsed values): the assistant record of call toolu_01FaawP4Mu9HXQ1k6YhXoq1U (12:56:04.474Z) holds 2 accent characters and 13 differing lines; the finder log of find:slugify.test.js (LOGS/7d33f5ad-.../subagents/workflows/wf_51528fb2-dee/agent-a5a24fea4c914166b.jsonl) holds 2 accent characters and no six-character text. ˢʳᶜ NOT CONFIRMED: where the change happened. The same log holds a second record of the same call (type api-request-blob) that, parsed, equals the args file (0 accent characters, 0 differing lines). Fix: ask Jackson whether it matters for his ruling; the compare script below catches the first kind. Sets 2 and 3 compare SAME (below).

How the result was saved (the agent did it by hand, one Bash call per set, right after its notification): a heredoc `cat > W3/t1-<set>-result.json <<'EOF' {"runId": ..., <the <result> fields>, "usage": {"agent_count": N, "subagent_tokens": N, "duration_ms": N}} EOF`, then a JSON parse check, then plan step 3 (`score_review.py --candidates ...`). Set 3 at 12:56:39Z, set 2 at 12:57:00Z, set 1 via a scratch raw file then a rewrite (section 3). ˢʳᶜ Each run's journal: LOGS/7d33f5ad-.../subagents/workflows/wf_<id>/journal.jsonl (one result line per helper) plus agent-*.jsonl (helper transcripts); the notification's `<diagnostics>` names the journal path. ˢʳᶜ

(b) meaning.js (the grader, also called the meaning check). Stage C set 2: toolu_01ACUFyFojc7Dfxw9QR1YnGT 12:40:23Z, run wf_ae8aeafc-54a:
```
{"scriptPath": "SF/subagents/15-build-meaning-check/meaning.js"   (full path in the real call),
 "args": {"maxAgents": 4,
   "pairs": [{"key": "3ad9a225f61c...", "set": "known-fail", "item": "M1", "fault": "the broken code never trims the dashes at the start and end, ...",
              "not_this": "a finding only about the tests (that is N1)", "path": "slugify.js", "line": 7, "problem": "The code never trims ... [273 chars]"},
             {... item "N1", path "slugify.test.js", line 10 ...}]}}
```
- maxAgents = 2 x the pair count (plan step 4). The pairs list is exactly the "pairs" list of the file the scorer printed: stage C W3/reference-known-fail-pairs.json (compared: True) and W3/reference-known-fail-writing-pairs.json (True; call toolu_013wx2RbXYh4RBpLy1ZJaXVj, maxAgents 6, run wf_8d2a0fe0-782); stage B W3/steady-pairs.json (True; calls toolu_01EaSeLhEWyuFbZsjSbKvPMM 12:35:35Z and toolu_01XquvPq3K2spqPPLDxYPQpU 12:35:42Z, maxAgents 8, runs wf_f46dd5be-eda and wf_2560b7f4-3cb). For trial 1 the pairs files are W3/t1-<set>-pairs.json (section 4). ˢʳᶜ
- Saving: stage B run 1 was typed by hand into W3/steady-run1-meaning.json (python heredoc, 12:36:13Z) and later checked equal to its journal; run 2 and stage C were rebuilt from the journal: `python3 -I W3/from_journal.py LOGS/7d33f5ad-.../subagents/workflows/<run id> <run id> <subagent_tokens> <out.json>` (its header: rebuilds a meaning.js result from a journal, first calls only, fails if any second call exists). Prefer this: no retyping. Then `test ! -e W3/<name>-receipts.json && python3 -I M/receipts.py ...`. ˢʳᶜ

Snippet to pull calls from a session log (read-only; it also lives at /private/tmp/claude-501/-Users-andre-richardson--claude-spares-spare-2XTaLU/7f7d73dd-04c4-47c9-8796-04836842107d/scratchpad/pull_workflow_calls.py, a temp folder, so the copy here is the one to keep):
```
# python3 -I pull_workflow_calls.py <session log .jsonl>
import json, sys
def short(v, n=160):
    if isinstance(v, str): return v if len(v) <= n else v[:n] + "... [%d chars]" % len(v)
    if isinstance(v, dict): return {k: short(x, n) for k, x in v.items()}
    if isinstance(v, list): return [short(x, n) for x in v[:6]] + (["... [%d items]" % len(v)] if len(v) > 6 else [])
    return v
recs = [json.loads(l) for l in open(sys.argv[1])]; calls = {}; res = {}; n = {}
for i, r in enumerate(recs):
    c = (r.get("message") or {}).get("content")
    if not isinstance(c, list): continue
    for b in c:
        if r.get("type") == "assistant" and b.get("type") == "tool_use" and b["name"] in ("Workflow", "AskUserQuestion"):
            calls[b["id"]] = (r.get("timestamp"), b["name"], b["input"])
        if r.get("type") == "user" and b.get("type") == "tool_result": res[b["tool_use_id"]] = b.get("content")
for tid, (ts, name, inp) in calls.items():
    n[name] = n.get(name, 0) + 1
    print("==", ts, name, tid); print("  input:", json.dumps(short(inp), ensure_ascii=False))
    if name == "Workflow" and tid in res: print("  launch result:", json.dumps(res[tid], ensure_ascii=False)[:300])
print("COUNTS", n)
```
(Run on the proof-run log it printed COUNTS {'AskUserQuestion': 8, 'Workflow': 7}. ˢʳᶜ)

Guard against the accent fault (mine, proposal; HANDOVER Pitfalls & Gotchas):
- Cause: the six-character text "backslash, u, 0, 3, 0, 0" is turned into one accent mark whenever it is typed inline into a tool call or a prompt. ˢʳᶜ Shown in J/checks/2026-11-10-handoff-1754-coldstart-r2.md items C2 and E1 (a command typed with it searched for the wrong character and found nothing). That it happened inside the Workflow tool for set 1 is ⁱⁿᶠ: see the NOT CONFIRMED in the WARNING line above. Fix: the compare below.
- Never paste file text into a call by hand; have the args built by script from the args file (loop: `python3 -I W3/build_args.py <set> W3/t1-<set>-loop-args.json`; grader: build W3/t1-<set>-meaning-args.json from the pairs file by script, tested in scratch on set 3's pairs: `python3 -I -c "import json,sys;p=json.load(open(sys.argv[1]))['pairs'];json.dump({'maxAgents':2*len(p),'pairs':p},open(sys.argv[2],'w'))" <pairs file> <out file>` gave maxAgents 4 and 2 pairs). NOT CONFIRMED: whether the Workflow tool can take its args from a file; every worked call above carries them inline, and I could not read the tool's own field list. Fix: after the launch, always run the compare.
- After every launch, read the call back from the session log and compare it with the args file by script. Save this as compare_call_to_args.py in a new workspace folder made for it (mine; not in W3, which holds the trial 1 files, and not only in a temp folder; the copy I tested sat in a temp folder and will not last):
```
# python3 -I compare_call_to_args.py <session log .jsonl> <tool_use id> <args file .json>
import json, sys
log, tid, argsf = sys.argv[1:4]
want = json.load(open(argsf, encoding="utf-8"))
for line in open(log, encoding="utf-8"):
    d = json.loads(line)
    if d.get("type") != "assistant":
        continue
    for b in (d.get("message") or {}).get("content") or []:
        if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("id") == tid:
            got = b["input"]["args"]
            got = json.loads(got) if isinstance(got, str) else got
            print("SAME" if got == want else "DIFFER")
            sys.exit(0 if got == want else 1)
sys.exit("call not found: " + tid)
```
  Tested this session on the trial 1 loop calls: set 1 (toolu_01FaawP4Mu9HXQ1k6YhXoq1U vs W3/t1-known-pass-loop-args.json) DIFFER, exit 1; set 2 (toolu_01BWWaKoJcNsGfucfQvwhquC) SAME; set 3 (toolu_0181mnKVZkNYA7iX6PZX8iDJ) SAME; an unknown id exits with "call not found". ˢʳᶜ A DIFFER stops the run: do not score it; tell Jackson. The new session's own log is in LOGS under its own session id.
- For searches for backslash text use the printf form (typing the text itself is turned into the accent mark): `Q="$(printf '\134')u0300"; grep -c -F "$Q" <file>`. ˢʳᶜ (r2 receipt C2: it returned counts where the typed form returned 0).
- Real scriptPath values for the worked calls (the short "SF/..." above is not usable as written): /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/11-build-loop-find-check/loop.js and /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/15-build-meaning-check/meaning.js (both exist; checked). ˢʳᶜ
- Who launches: the main session; everything after the launch goes to a helper (mine; Open Question 13).

## 3. Why the three results were rewritten at 07:57:48 (C12)
- The task notification shows `>` as `&gt;` inside the result text (journal check: 0 lines hold "-&gt;", 1 holds "->"), so the set 1 result, typed from the notification, could not be trusted as exact text. ˢʳᶜ
- The agent unescaped it and compared each finding with the journal; the check printed two "NOT IN JOURNAL" lines (the two findings on slugify.test.js line 14) and "all finding texts match the journal: False". Its Bash description: "Save set 1 result, unescaped and verified against journal". Cause of the two remaining differences: ⁱⁿᶠ (the fix script matches after normalising accented letters, which suggests accent storage; fix: diff the old raw file in the session scratchpad against the journal if it matters). ˢʳᶜ
- Then it wrote W3/fix_texts_from_journal.py (header: "Replaces each finding's problem text in a saved loop result with the exact text from the run journal (matched by path, line and the first 30 characters), and fails if any finding has no single match") and ran it on all three results. Bash description: "Replace finding texts with exact journal texts for all 3 sets". Output: "texts from journal; unmatched: 0" and exit=0 three times, at 12:57:48Z. ˢʳᶜ
- Journals used: LOGS/7d33f5ad-.../subagents/workflows/wf_51528fb2-dee (set 1), wf_1cb102e5-66d (set 2), wf_56c558cb-a85 (set 3), each journal.jsonl. ˢʳᶜ
- Effect: the two pairs files (sets 2 and 3) were written (12:56:39Z and 12:57:00Z) before this rewrite. The scratch preview in section 4 shows their keys unchanged, so the texts the keys cover did not change. ˢʳᶜ

## 4. Step 3 in scratch (mine, proposal, not Jackson's) (C3)
This is a proposal to confirm with Jackson (HANDOVER Open Question 11): the plan's own step 3 ("Proof run, draft 4", step 3) writes straight to W3/t1-<set>-pairs.json, overwriting the existing files with `>`. This one writes elsewhere first. The new folder W3/scratch-t1-recheck/ exists only for this recheck (documented here; delete it after). Run in this order, one set at a time:
```
SF=<full path>; W3=$SF/subagents/17-proof-run; S=$SF/subagents/10-build-answer-key-scorer; R=$W3/scratch-t1-recheck; mkdir $R
for s in known-pass known-fail known-fail-writing; do
  python3 -I $S/score_review.py --candidates $S/answer-key.json $s $W3/t1-$s-result.json > $R/t1-$s-pairs.json 2> $R/t1-$s-pairs.err; echo exit=$? >> $R/t1-$s-pairs.err; done
```
- Compare the new "pairs" list for sets 2 and 3 with the existing W3/t1-known-fail-pairs.json and W3/t1-known-fail-writing-pairs.json (set 1 has no old file).
- Same: the existing files stand; copy set 1's new pairs file to W3/t1-known-pass-pairs.json and its .err to W3/t1-known-pass-pairs.err (the .err copy is mine). Differ: stop and tell Jackson before any file in W3 outside the scratch folder is overwritten. Go on to the grader only if each exit is 0 and each pairs file parses as JSON with a "pairs" list (plan step 3).
- Disclosure: the brief for these notes said run no tests. I ran the three commands above once, writing only to my own scratch folder (/private/tmp/claude-501/-Users-andre-richardson--claude-spares-spare-2XTaLU/7f7d73dd-04c4-47c9-8796-04836842107d/scratchpad/recheck/), reading W3 and creating nothing in it (count of "scratch" names in W3: 0). Result: all three exit 0; set 2 pairs (M1 slugify.js line 7) equal the old file; set 3 pairs (M2 line 16, M3 line 15) equal the old file; set 1 has an empty "pairs" list. ˢʳᶜ This is a preview, not the proposal carried out (that folder is temporary and nothing was copied). Re-run it; do not trust this line.
- Facts about the three saved results, not a score: set 1 kept 2 findings and knocked 3 (the plan: "Set 1: no items; any finding fails it"); set 2 kept the M1 finding and knocked the N1 finding with reason "quote does not match the real line" (the plan names this risk, "Quotes", under "Risks found by reading loop.js"); set 3 kept 2 findings (Friday release, no owner at step 4), none about watching errors. Score only with the scorer. ˢʳᶜ

## 5. Where the proof run stands, stage by stage (C9, C10, C11)
Stop rule (plan, "Cost"): "if it is more than 10% above 76,000 per call the new totals go to Jackson before stage C". 76,000 x 1.10 = 83,600.
- A, meaning.js change (effort high, reason before verdict): done. Red 23/27, green 27/27, scorer 83 OK, receipts 26 OK (plan, stage A "Done 2026-11-10"). Receipt J/checks/2026-11-10-p3a-meaning-review.md, first line PASS. ˢʳᶜ
- B, steadiness rerun: both runs complete true; verdicts as expected (M2 same, M3 line 17 same, M3 line 15 same, N2 not_same); scores identical (FOUND M2, FOUND M3, REPEAT M3, MISSED N2, EXTRA, exit 1, as the plan expected). Receipt J/checks/2026-11-10-p3b-steadiness-receipt.md, first line PASS. Per call: 299,137 / 4 = 74,784 (run wf_f46dd5be-eda); 299,158 / 4 = 74,790 (wf_2560b7f4-3cb). Both below 83,600 (and below 76,000): stop rule did not fire. Answer field order measured verdict-first in 8 of 8 (W3/steady-field-order.txt). ˢʳᶜ
- C, reference run (sets 2 and 3): all 5 verdicts same; set 2 PASS exit 0, set 3 PASS exit 0 (W3/reference-*-score.txt). Receipt J/checks/2026-11-10-p3c-reference-wording-review.md, first line PASS. Per call: 149,599 / 2 = 74,800 (wf_ae8aeafc-54a); 224,363 / 3 = 74,788 (wf_8d2a0fe0-782). Both below 83,600: did not fire. ˢʳᶜ
- D, his check of verdicts: DROPPED by his pick. Plan's last lines: "Jackson (2026-11-10): "Run it now (Recommended)" - stage D dropped (replaces "Reference verdicts only"); trial 1 starts." The plan body still lists D as a step; ignore it. The page was built and its reviewer receipt J/checks/2026-11-10-p3d-calibration-page-review.md has first line PASS; he marked no verdicts (S/progress.md: "This test example just sucks. It makes no sense."). ˢʳᶜ
- Trial 1: three loop runs complete true and saved (W3/t1-known-pass-result.json, W3/t1-known-fail-result.json, W3/t1-known-fail-writing-result.json); unscored; plan steps 3 to 9 left; no J/checks receipt for trial 1 exists. Frozen check: `cd W3 && shasum -a 256 -c frozen-shas.txt` printed 17 of 17 OK this session. ˢʳᶜ

## 6. Cost (C5). Tokens; every number from the file named
| Item | Tokens | Source and arithmetic |
|---|---|---|
| Trial 1 loop runs, spent | 1,007,471 | "usage" in the three W3/t1-*-result.json: 474,225 (6 calls) + 307,220 (4) + 226,026 (3) |
| Stages B and C grader runs, spent | 972,257 | W3/cost-notes.md: 299,137 + 299,158 + 149,599 + 224,363 |
| Trial 1 grader still to run (estimate) | 224,377 (ceiling 448,754) | 3 pairs (set 2: 1, set 3: 2; section 4) x 74,792 (stage C: 373,962 / 5 calls). Ceiling: maxAgents 2 + 4 = 6 calls |
| Trial 1 three checkers (estimate) | 246,693 to 334,419 | cost-notes.md: lowest 82,231 x 3 to highest 111,473 x 3 (the plan rounds to 246,000 to 334,000) |
| Trial 1 left, total (estimate) | 471,070 to 558,796 (ceiling 695,447 to 783,173) | 224,377 + checkers; ceiling uses 448,754 |
| Trials 2 and 3, plan's own rate (estimate) | 4,120,000 to 4,300,000 | plan: 2,060,000 to 2,150,000 per trial, x 2; rests on set 3's cost only (plan: "inf: arithmetic from set 3 only") |
| Trials 2 and 3, cross-check (mine, estimate) | 2,957,082 to 3,132,534 | trial 1 as it is now: 1,007,471 + 471,070 = 1,478,541 to 1,007,471 + 558,796 = 1,566,267, x 2; assumes the loops and pair counts repeat |
| Still to spend, all trials pass | 4,591,070 to 4,858,796 (plan rate); 3,428,152 to 3,691,330 (cross-check) | trial 1 left + trials 2 and 3 |

- Only if Jackson asks for a rerun: set 1's loop run cost 474,225 tokens (W3/t1-known-pass-result.json, "usage"; HANDOVER Open Question 10). It is not in the table above. ˢʳᶜ
- The plan's "Still to spend in all ... about 7,320,000 to 8,640,000" is out of date: it counts stages B to D (1,144,000 to 2,198,000) although B and C have run (972,257 above), D is dropped, and trial 1's loops are spent. ˢʳᶜ
- Two session totals exist and are different: HANDOVER's "Helper tokens this session" (3,335,491, the sum of 16 usage lines of session 7f7d73dd; the figure replaces the old "about 2.5 million"; the sum is checked, the 16 figures are the coordinator's and not rechecked here) and S/progress.md's "Spent this session: 2,316,556 tokens" (session 7d33f5ad). ˢʳᶜ Estimates are not measured for sets 1 and 2 grader/loop repeats; fix: the report after trial 1 gives the measured figures.

## 7. Spend limit (C6)
- The last text record of LOGS/7d33f5ad-...jsonl (12:57:48.476Z, model "<synthetic>"): "You've hit your individual spend limit · ask your admin for a higher limit". The final record is a cost-state record with totalCostUSD 23.545660345; what it covers is NOT CONFIRMED (fix: ask Jackson if the figure matters). ˢʳᶜ
- Whether the limit still applies is known only to Jackson (HANDOVER "Open Questions" 7). Do not infer it.
- First spend after the compact is small on purpose (mine): the grader on 3 pairs, about 224,377 tokens (section 6). If a call is refused with that message, stop and tell Jackson (B/AGENTS.md "Fail closed"). Each step saves its output to a file before the next step starts (HANDOVER "Pitfalls & Gotchas"). ˢʳᶜ

## 8. Words used (C25, C27, C28, C30, C31)
- Practice set: one small folder with planted mistakes, reviewed by the loop (plan "Facts gathered" 1). Set 1 = known-pass (correct code), set 2 = known-fail (broken code), set 3 = known-fail-writing (the release memo, release-plan.md). Folders: B/.claude/skills/jx-audit-tree-shake/tests/targets/<name>. ˢʳᶜ
- Planted mistake (M): a mistake put there on purpose. M1 set 2: code never trims dashes. M2 set 3: memo releases on a Friday. M3 set 3: nobody in charge online after Thursday's small release. Near-miss (N): the same trouble seen from another side. N1 set 2: tests never test trimming. N2 set 3: memo never says to watch errors after Friday's big release. Key item: one of these five entries in S/answer-key.json (set, id, allowed file and lines, required words, fault text, "not this" text). Set 1 has none. ˢʳᶜ
- Pairs: (key item, finding) matches that the word lists allow, printed as JSON by `score_review.py --candidates`; the grader judges each. ˢʳᶜ
- Scorer output words: FOUND = key item matched on an allowed line with the right words and a "same" verdict. MISSED = no finding filled it. NOT CHECKED = word match with no saved verdict; the set cannot pass. REPEAT = a leftover finding with a "same" verdict for an item already found: no credit, no penalty. EXTRA = a finding that fills nothing. PASS only when every item is FOUND and nothing is EXTRA (S/score_review.py docstring). ˢʳᶜ
- Frozen files: the 17 files hashed in W3/frozen-shas.txt (meaning.js, loop.js, score_review.py, answer-key.json, the practice files and their request/criteria files); they must not change between stages and trials; any change stops and goes to Jackson (plan stage B). ˢʳᶜ
- Reference run (stage C): one perfect hand-written result per set (sets 2 and 3), run through the real grader and scorer; each must PASS (plan stage C). ˢʳᶜ
- Jury: a vote by several separate AI helpers on one question; here the false-credit fix, run on his /supermatt:jury command; its verdict was "reframe" and he picked "Jury reframe (Recommended)" (S/progress.md, Task 3; plan "Smoke run result"). ˢʳᶜ
- Pieces (plan "Pieces"): 1 = answer key and scorer; 1b = the scorer change that adds the grader gate and receipts; 2 = loop.js (find and check); 2b = the fix and re-check half, not yet planned; 3 = the proof run. Stages A to D = the four jobs before trial 1 (section 5). Trial N = all 3 sets run side by side; 3 trials, all must pass.
- Three different checkers: (1) the loop's checker helpers inside loop.js (one Sonnet per file-and-line group; keep or knock down a finding); (2) the grader, meaning.js, also called "the meaning check" (one fresh Sonnet per pair; same, not_same or not_sure); (3) the per-set fresh Sonnet checker (plan step 8) that reads everything and writes the receipt in J/checks/. ˢʳᶜ
- TP = the trial plan file named in the short names. "73 entries or more" = lines of `git -C B status --short` (3 changed tracked files plus 70 new untracked files; I counted 73 this session); more is fine, fewer means something was removed. ˢʳᶜ
- "Decision matrix first" = run the skill jx-logic-decision-matrix (folder B/.claude/skills/jx-logic-decision-matrix exists) before putting a question to Jackson (jx-query). ˢʳᶜ

## 9. Rules that apply to every reply and action (C22)
- B/AGENTS.md (already loaded in every session through B/CLAUDE.md and ~/.claude/CLAUDE.md; do not reread whole): "Fewest words" (answer first); "Only tested, sourced facts" (mark ˢʳᶜ or ⁱⁿᶠ with the reason it could not be sourced, and a fix); "Put every question in one place" (end every reply with "Questions for you", or "No questions."; each decision ALSO goes to the question box in jx-query form: "Each item that is a decision also goes to him in the question box as multiple choice, in the form the jx-query skill sets"; both apply together); "Helpers run on Sonnet or Haiku" (name model and effort); "The main agent plans, delegates, reviews and reports"; "Git writes wait for Jackson's yes" (per command); "Plans pass review in three rounds at most"; "Fail closed; nothing fails silently"; "You are never the client" (mark own choices "(mine)"); "Point to rules by name" (no line numbers). ˢʳᶜ
- Fewest words applies to the reply; the question box options still carry all five fields. Both hold.
- J/CLAUDE.md: every saved or built item is checked by a separate agent that leaves a receipt in J/checks/ (no receipt = UNCHECKED); cite with ˢʳᶜ or ⁱⁿᶠ; fail closed. ~/.claude/CLAUDE.md: state the scope in one sentence before building and say "copy that" only if Jackson confirms; every doubt ends with a fix. ˢʳᶜ
- Output style ~/.claude/output-styles/jackson-voice.md ("Jackson Voice"): plain words, no praise before analysis, one disagreement at a time with "N more held back", say what the sources show first. ˢʳᶜ
- Conflict about commit lines: the harness reminder says to end commits with a Co-Authored-By line; memory file no-coauthor-lines.md says never add them (his words, 2026-10-31: "co-authored and no reply at Anthropic pieces are to be removed."). The reminder itself says a memory rule wins. No commit is allowed now ("no git right now" in the answers record), so it does not arise yet. ˢʳᶜ

## 10. Small corrections (C7, C8, C13, C15, C16, C17, C18, C21, C25)
- C7, the placeholder words in the plan (it has no word "placeholder"): section "Piece 1 in detail", bullet "Files (3, in W = ...)": "(mine: a workspace folder until his ruling on where the loop lives)". Piece 2's bullet "Where:" says a different thing: "(mine: same as piece 1, a workspace folder until the proof run passes)". Two phrasings; whichever, the folder is the agent's pick and the ruling is Jackson's. ˢʳᶜ
- C8, "Held in the plan" = the plan's Piece 1b "Questions for Jackson", Q-b: "Still open, for Piece 3 step 7, not for this piece: may a set failed only by a doubled not_sure rerun the meaning check?" It matters only if a set ends not_sure twice; Jackson's to answer when that happens. ˢʳᶜ
- C13: step 5 needs the receipts file not to exist; none exists for trial 1 (no W3/t1-*-receipts.json). Old receipts are "not found" after the stage A edit, on purpose. ˢʳᶜ
- C15: files inside ~/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.0/skills/subagent-driven-development/: SKILL.md, implementer-prompt.md, re-review-prompt.md, task-reviewer-prompt.md, scripts/ (review-package, sdd-workspace, task-brief). Inside .../verification-before-completion/: SKILL.md. ˢʳᶜ
- C16, which answers-record entries are this work's (SF/memory/jackson-answers-record.md): entries naming session 7f7d73dd (6), 7d33f5ad (11) or 686910ba (26). a1302aac is this folder's first session (SF/session-manifest.json) but no entry in the record names it (0 hits for "session a1302aac"): NOT CONFIRMED that entries name it. dbd0ca46 (75 entries) and f8bf541e (7, KITT deck) were called other work in the brief; I sampled three dbd0ca46 entries (review copies, enforcement, web pages): the first two read like review-train work, so NOT CONFIRMED that all are other work. Fix: ask Jackson, or read each dbd0ca46 entry before leaning on it. Other labels also appear (2c8d82a4, 5793485b, 8bf5c726, bd4e2d23, cf6a3d03). ˢʳᶜ
- C17: HANDOVER "Repository State" times: most commands ran at 17:54; the full train test set at about 18:05.
- C18, the research script check named in HANDOVER: B/.claude/skills/jx-research/scripts/research.py (exists). Command form from the skill (SKILL.md step 9, "run it as `python3 -I <script> ...`"): `python3 -I B/.claude/skills/jx-research/scripts/research.py check SF/workspace/research/2026-11-10-are-the-seven-gaps-reported-in-the-batte`. Not run by me. ˢʳᶜ
- C21: the supermatt qa companion files TERMINAL.md and BROWSER.md sit beside the qa SKILL.md named in HANDOVER "Important Files" (folder .../3d8c2b82-...71a9b085-.../eb9bad6a-.../skills/qa/). They are unread (SF/research-notes/cherry-picks-2026-11-10.md, "Not read in this pass"); read them when the run-the-program cherry-pick is planned. ˢʳᶜ
- Good helper briefs to copy: M/task-p3a-brief.md, M/task-1b-3-brief.md, M/task-1b-4-brief.md, W3/task-p3d-brief.md, S/1b/task-1b-2a-brief.md (and 1b-1, 1b-2b, 1b-2c, final-fix-brief.md). ˢʳᶜ
- C25: W3 here = 17-proof-run; the older SF/subagents/12-proof-run holds the smoke run (smoke-set3-*) and drift-audit-2026-11-10.md; the plan's task-p3a brief lives in M. ˢʳᶜ

## 11. If the grader answers not sure (round 2 gap list, item 11; the "C<n>" labels elsewhere in these notes are round 1's)
- What the plan says (plan, "Piece 1b in detail", Flow step 2; his Q-b answer "Second fresh checker (Recommended)"): on not_sure the grader starts one more fresh Sonnet checker for that pair in the same run, under the same maxAgents cap; "the second answer decides: same gives credit, not_same or not_sure gives none; both answers are saved". ˢʳᶜ
- What meaning.js does (M/meaning.js, top-of-file notes and function judgePair): the second call is made inside the same run, labeled judge2:<key>, and counts against maxAgents; when the cap is reached the pair goes to notRun ("not run: helper limit reached"); an unusable answer goes to failed; complete is false whenever notRun or failed holds anything. With maxAgents = 2 x pairs there is room for one second call per pair. So a not_sure does not make you launch a second run: the saved result holds both answers ("first" and "second") for that pair. ˢʳᶜ
- What the scorer does with it: the deciding answer is the second when there is one (S/score_review.py, the receipt check: "verdict" must equal the second answer's word); credit only for exactly "same" (plan, Flow step 4: "anything else removes it"). ˢʳᶜ Whether a set failed only by a doubled not_sure may rerun the grader is Jackson's (HANDOVER Open Question 4); until he answers, report and stop (plan, Steps item 9: "No rerun without his yes").
- Which script rebuilds a result from a journal: W3/from_journal.py. It takes four values: the journal folder (the wf_<id> folder that holds journal.jsonl), the run id, the subagent_tokens figure from the notification's usage, and the output file. It reads journal.jsonl (a "started" line with the label judge:<key> and a "result" line per call) and writes {runId, verdicts (key, verdict, first answer, second null), notRun [], failed [], complete true, usage {agent_count, subagent_tokens}}. It stops with a message and writes nothing when a label does not start with "judge:" (a second call is labeled judge2:) or a first verdict is not_sure; its header says "first calls only; fails if any second call exists". It always writes notRun and failed empty and complete true, so use it only when the notification itself says complete true. ˢʳᶜ
- NOT CONFIRMED: any script that rebuilds a result holding second answers. I looked: the files in W3 and M (from_journal.py is the only one that reads a meaning journal; fix_texts_from_journal.py works on loop results). So after a not_sure the route is the hand route of section 2 (type the result from the notification), and the notification shows ">" as "&gt;" (section 3). Fix (mine, proposal): unescape each reason, then compare each answer with its journal line by script, as section 3 did for set 1; or ask Jackson whether a small change to from_journal.py (it is not in the frozen list) is allowed.
