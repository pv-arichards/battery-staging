import json,collections,re,os,shutil
rows=json.load(open('clean2.json'))
D='/Users/andre.richardson/Documents/jackson-richards/drafts/'
C='/Users/andre.richardson/Documents/jackson-richards/checks/'
SR='\u02e2\u02b3\u1d9c'; IN='\u2071\u207f\u1da0'
names={'A':'Not run or opened first','E':'Cases left out','F':'Quote or citation does not match','J':'Draft contradicts itself','I':'Standing rule not applied','H':'Check that cannot fail','D':'His choice missing or silent','B':'Patch broke something else','K':'Earlier finding not applied','G':'New fact after drafting','C':'Undecided branch planned','O':'Other (one-offs)'}
d=[f for f in rows if not f['nondef']]
def stats(c):
    a=[f for f in d if f['c']==c]; n=[f for f in a if f.get('is_new') is True]
    return len(a),len(n),sum(1 for f in n if f['tier']=='block'),len({f['receipt'] for f in a})
def path(r):
    p=C+r
    return p if os.path.exists(p) else None
order=['A','E','F','J','I','H','D','B','K','G','C','O']
def Q(idx):
    f=rows[idx]; q=f['quote']
    assert f['quote'] in open(C+f['receipt'],encoding='utf-8').read(), idx
    return '"%s" (%s)'%(q.replace('|','\\|').replace('\n',' '),f['receipt'])
picks={'A':(787,143),'E':(735,368),'F':(592,843),'J':(38,820),'I':(320,389),'H':(367,590),'D':(28,1093),'B':(760,532),'K':(185,1067),'G':(33,5),'C':(605,989),'O':(283,967)}
rule={
'A':'Covered. plans-three-drafts-max: "run every command and check every fact"; work-from-the-record: no training data, follow official sources. Why it still happened: a reminder with nothing enforcing it, and too vague to act on ("every fact" has no list and no record of what was run). The scripts the rule names were session scratch files; the copy I opened (sq-private/tools/spec-checks/speccheck5-docs.py) opens one fixed spec path.',
'E':'No rule exists. Nearest: plans-three-drafts-max says "write the review checklist" before draft 1 but not what goes on it; the MEMORY.md index line "Read everything before replying" is about reading, not about listing every item a draft must cover (index line only, not opened).',
'F':'Covered. work-from-the-record: "Quote Jackson exactly, never shortened with \'...\'", and run the citation/quote scripts before review. Why it still happened: a reminder; no script is wired to run. Version 4 of the guard spec, written after the rule, still has 1 spliced quote and 8 ellipsis quotes (script output below).',
'J':'No rule exists. Nearest: "Rewrite each draft whole" (aimed at patch damage, not at checking the whole draft against itself).',
'I':'Covered by CLAUDE.md (cite, plain words, fail closed) and many memory index lines. Why it still happened: a reminder with nothing enforcing it. The rules are spread over more than 30 memory index lines; the drafter has no single list to carry. drafts/enforcement-mods-candidates.md (2026-11-04) lists 17 repeating rules a program could enforce and says "Nothing here is approved or built".',
'H':'Partly. CLAUDE.md (in its hooks bullet): "Tests must prove behavior in real use, not just pass."; index line "Tests prove Jackson\'s asks". Too vague: nothing says a check must be shown failing once, or that each criterion names its test.',
'D':'Covered. Index line "Never the client": mark self-made decisions (mine), then cut them and ask Jackson. Why it still happened: a reminder; marking depends on the drafter noticing a choice, and nothing compares the (mine) tags to the question list.',
'B':'Covered and it seems to work. plans-three-drafts-max: "Rewrite each draft whole". Patch damage was 12 of 44 on 2026-10-31 and is 31 of 1,012 first-time findings now (3%); the two counts use different coders and categories, so this is a rough comparison.',
'K':'Partly. "fix all, repeat until a full round finds nothing new" says fix everything but gives no table that maps each finding to where it was fixed.',
'G':'Not a drafter failure: the rule, fact or link changed after the draft was written. Do not add a check for these.',
'C':'Covered. plans-three-drafts-max: "Plan only to the next decision Jackson must make". Only 3 findings; the rule may be working. ⁱⁿᶠ',
'O':'One-offs; no common cause.'}
check={
'A':('SCRIPT + AGENT','Before the first draft, open every file and run every command the draft will lean on, and save each output to a file. SCRIPT part (predraft_check P1, P2, P5, P6): each cited path exists, each cited line exists and is not blank, each source mark has a file/line/run note, each claim of absence shows its search. AGENT part: a fresh agent opens every cite and answers "does this line say that, yes or no".'),
'E':('HUMAN/AGENT (script gives a hint only)','Before the first draft, write a coverage table: one row for every item in each source range the draft restates (every rule in a cited memory or skill range, every input case, every named type or event), with a "where the draft handles it" column. A different agent fills the column; a blank row is either covered or marked out of scope with a reason. SCRIPT hint (E1): lists cited .md ranges holding list items that the citing line does not echo. It cannot know the full set.'),
'F':('SCRIPT','Run predraft_check P3 (a quote directly followed by a citation must be in the cited lines; found elsewhere in the file counts as a defect) and P4 (no quote shortened with an ellipsis). P2 proves every cited line exists and is not blank.'),
'J':('SCRIPT + AGENT','Run predraft_check X1 to X5: every section reference, fail-rule reference and question name resolves; every receipt finding has a row in the "where it went" table; every success criterion is named elsewhere. AGENT: one reviewer reads the whole draft once for statements that disagree, with a list of numbers and names the draft uses in more than one place.'),
'I':('SCRIPT + AGENT','SCRIPT (C1 to C3, M1): in the parts marked for Jackson, no code-like labels, no file:line, no apology or "you\'re right", no lowercase battery, no Kit/WLU, no "Andre"; numerals and backticked text are listed. AGENT: a rules-applied table made before drafting, one row for each CLAUDE.md rule and each memory index line that touches the kind of draft, with where the draft follows it.'),
'H':('SCRIPT + AGENT','SCRIPT (X5, and the --selftest of this script): every success criterion is named in a build step or test. AGENT: for each check or test in the draft, say what input makes it fail; for code, a mutation run (break the guarded line, the test must go red). No mutation script exists in this tool yet.'),
'D':('SCRIPT + AGENT','SCRIPT (M1 to M4): every (mine: name) tag has an Open question of that name, every Open question says what it blocks, questions do not point at each other, and a number that looks like a chosen limit carries a source or a (mine) tag. AGENT: a decision sweep before drafting that lists every pick, default, name, order and cap.'),
'B':('SCRIPT','Rerun predraft_check after every edit, not only before review (the rounds line R1 counts drafts). Rewrite whole, as the rule says.'),
'K':('SCRIPT','Predraft_check X4: every numbered finding in the named receipt must have a row in the draft\'s "where it went" table. AGENT then opens the row\'s target and confirms the fix is there.'),
'G':('none','Nothing to check before drafting: the facts were not knowable then.'),
'C':('HUMAN/AGENT','Before drafting, list every branch that depends on an unanswered question; draft only the next decision.'),
'O':('none','')}
# ---- main md
out=[]
w=out.append
tot=len(rows); nd=len(d); new=sum(1 for f in d if f.get('is_new') is True); rep=sum(1 for f in d if f.get('is_new') is False); unk=sum(1 for f in d if f.get('is_new') is None)
w('# Why drafts keep failing on draft three, 2026-11-04')
w('')
w('Status: UNCHECKED. No separate agent has checked this file. ˢʳᶜ (project instructions:13, `/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md`)')
w('')
w('## In plain words')
w('')
w('- Nine helper agents read 99 review files from 2026-10-31 to 2026-11-04 and listed 1,114 problems. Thirteen were not real defects, so 1,101 count. ⁱⁿᶠ (helper reports; I counted their files with a script)')
w('- A review did not find fewer problems as drafts went on. Per review: round one 14.8, round two 14.6, round three 13.1, round four or later 12.4. ˢʳᶜ (counted from the helper files: 40 reviews in 11 review series)')
w('- The same kinds of mistake come back. Of 345 later-round problems, 313 were a kind already found in an earlier round of the same document. Chance alone would give about 272, so the repeat is real but modest. The bigger fact is that only a handful of kinds exist, and each one is found again in every round. ˢʳᶜ (computed)')
w('- Five kinds make up most of it: facts stated without opening or running the source (222 first-time), cases left out (217), quotes and citations that do not match their source (147), a draft that contradicts itself (122), and standing rules not followed (107). If you count only the problems the reviewers marked as blocking, the fifth kind changes: checks that cannot fail replace standing rules. ˢʳᶜ (computed)')
w('- Two of your written rules cover some of these: do every check before draft one, and stop at three drafts. Both are only text. Nothing runs them. The guard spec is now version 4, and the one rule that says stop at three did not stop it. The only live check I found that looks at claims in a reply is the one for shell commands; none looks at draft files. ˢʳᶜ (`~/.claude/settings.json` hook list; `check_commands_run.py` header)')
w('- I wrote `tools/predraft_check.py`. It runs the checks a program can do on a draft and on every file it cites. On the guard spec it finds 11 failures and 28 warnings. The failures are real: one spliced quote, eight shortened quotes, one criterion nothing points at, and the draft number. ˢʳᶜ (output below)')
w('- Two kinds cannot be fixed by a program: facts whose meaning must be read, and cases left out. For those the pre-draft step is a table filled by a different agent. ⁱⁿᶠ (my judgment from the cause counts)')
w('')
w('## Method and limits')
w('')
w('- Receipts: every file in `checks/` dated 2026-10-31 to 2026-11-04, by file name or modified date (the engineer-type-map files are modified 2026-11-03). That is 95 review files plus 4 that hold no findings (two answer-key files, a claims list, a clean pass). ˢʳᶜ (`ls`, `stat`)')
w('- Reading: nine Sonnet helpers (medium effort), 9 to 12 files each, wrote their findings as JSON in the scratchpad, copied to `drafts/why-drafts-fail-2026-11-04-data/`. I did not re-read all 99 files myself. I read the two memory files, the 2026-10-31 cause analysis, the guard spec, the speech-spec version 3 receipt, and about 120 sampled helper rows. ⁱⁿᶠ for anything in a receipt I did not open')
w('- Quotes: I checked every one of the 1,114 helper quotes against its receipt file: 1,107 are exact, 7 are not and none of the 7 is used here. Every quote below is a verbatim substring of its receipt. ˢʳᶜ (script)')
w('- Cause labels are the helpers\' reading of what the drafter did or skipped. Receipts rarely say why, so each label is an inference from the finding. I read about 120 rows across all causes and found the labels plausible; I did not re-code them. ⁱⁿᶠ Fix if it matters: have a second agent re-code a random 100 and compare.')
w('- Cleaning: 13 rows removed as not defects (checker limits, "not counted", a reviewer\'s own coverage gap). 22 one-off labels the helpers invented (42 rows) were folded into the 12 named causes (see data folder `clean.py`). Counts below use first-time findings as the main number; 60 repeats and 29 of unknown newness are in the "all" column only. ˢʳᶜ')
w('- Severity is the receipt\'s own label, grouped by me: high = blocking, blocker, fail, high, must-fix, fatal, serious, would change the design, wrong; 206 of 1,114 give no label. Grouping is mine, so a label like "FAIL (minor)" is placed with low. ⁱⁿᶠ')
w('')
w('## Hindsight check: what was knowable when the drafts were written')
w('')
w('- Both rule files were written 2026-10-31 at 17:10 and 17:25. Only one of the 95 review files is older than the first rule file. So the rules and the known causes existed before almost every draft reviewed. ˢʳᶜ (`stat`)')
w('- The 2026-10-31 analysis of the alias plan already named "not run or read first" as the top cause (24 of 44). It is still first today (222). It produced the two memory files; I found no hook or program that runs them. ˢʳᶜ (`review-causes-2026-10-31.md`; hook list) ⁱⁿᶠ for the AGENTS.md rules, which I did not open')
w('- Helpers marked 1,032 of 1,101 defects as knowable at draft time, 66 unclear, 3 not knowable. Their basis was the receipt text, not the drafter\'s own record, so this is the weakest number here. ⁱⁿᶠ')
w('- Lessons that do not survive: the 3 rows the helpers marked not knowable (status lines that went stale only once the final receipt existed; a handover file written before a later rule; a billing question that needs a real refresh to test). I wrote no check for them. The 66 unclear rows are unresolved; I also wrote no check for those. ˢʳᶜ (helper files)')
w('- The hindsight tool `pattern_check` rated my claim "LOW" because it compares word overlap between outcomes, not causes. It does not test the claim, so I tested it with counts instead (313 against 272 by chance). ˢʳᶜ (tool output; computed)')
w('')
w('## The cause table')
w('')
w('Counts: all = every defect; first-time = not a repeat of an earlier round; high = first-time and labelled blocking-level by the receipt; receipts = distinct files holding the cause (of 95).')
w('')
w('| Cause | all / first-time / high / receipts | Two findings, quoted | Existing rule and why it failed | Pre-draft check |')
w('|---|---|---|---|---|')
for c in order:
    a,n,b,r=stats(c)
    q1,q2=picks[c]
    chk=check[c]
    w('| **%s** | %d / %d / %d / %d | %s<br><br>%s | %s | **%s.** %s |'%(names[c],a,n,b,r,Q(q1),Q(q2),rule[c],chk[0],chk[1]))
w('')
w('Total: %d rows, %d defects, %d first-time, %d repeats, %d of unknown newness. ˢʳᶜ (`clean.py`)'%(tot,nd,new,rep,unk))
w('')
w('## Reading the table')
w('')
w('- **Top five by first-time count:** not run or opened first (222), cases left out (217), quote or citation does not match (147), draft contradicts itself (122), standing rule not applied (107). **Top five by high-severity count:** not run first (46), cases left out (27), contradicts itself (23), quote or citation (21), checks that cannot fail (19). Standing rules fall to seventh with 7. ˢʳᶜ (computed)')
w('- Why draft three: every round re-finds the same kinds, so the fix for round one\'s instance never closes the kind. Examples: the train spec had 15, 18, 21 and 18 findings in four reviews; the statement ledger had 39, 38, 29, 21, 28 and 12 in six semantic-audit rounds. ˢʳᶜ (helper files)')
w('- Rounds beyond three: train spec 4 reviews, home-screen spec 6, ledger 6, guard spec at version 4. The three-draft rule says "Draft 3 fails → stop and tell Jackson what is open." The rule is written for plans; the ledger is a record, so it may be outside the rule. ⁱⁿᶠ')
w('- Existing enforcement: Stop hooks run notifiers, a style gate, a length backstop, a dead-name leak detector (`stop-verify.sh`) and `check_commands_run.py` (shell commands in replies). A write gate checks that a plan cites Cortex and AGENTS.md before edits in one repo. I opened the headers of `gauntlet-gate.sh`, `speak-style-gate.sh`, `stop-verify.sh` and `check_commands_run.py`; none of the four checks citations, quotes or the draft count. I did not open `speak-style-len-backstop.sh`. ˢʳᶜ / ⁱⁿᶠ')
w('')
w('## The script')
w('')
w('`/Users/andre.richardson/Documents/jackson-richards/tools/predraft_check.py DRAFT.md` runs these checks on the draft and every file it cites, prints counts of items looked at (a check that looked at nothing prints NOT RUN, not a pass), and exits 1 on any failure. It has a `--selftest` that builds a draft with a known defect for each of 21 checks and requires each to fire. ˢʳᶜ (run: `SELFTEST: PASS (every check can fail)`)')
w('')
w('| Id | What it checks | Cause it targets |')
w('|---|---|---|')
for i,t,cz in [('P1','every absolute path exists (and warns on paths under /private/tmp)','not run first'),('P2','every `name:line` citation: file readable, line within the file, not blank','not run first, quote or citation'),('P3','a quote directly followed by a citation is inside the cited lines (near but outside is a warning; elsewhere in the file is a failure)','quote or citation'),('P4','no quote shortened with an ellipsis','quote or citation'),('P5','every source mark outside Part A has a file:line, path, URL or run note on its line','not run first'),('P6','a claim of absence marked as source-checked shows the search','not run first'),('M1','every (mine: name) tag has an Open question of that name','his choice'),('M2','every Open question says what it blocks','his choice'),('M3','Open questions do not point at each other','his choice'),('M4','a number that looks like a chosen limit has a source or (mine) tag','his choice'),('X1 to X3','section references, fail-rule references and question names resolve','contradicts itself'),('X4','every numbered finding of the named receipt has a row in the "where it went" table; the problem count matches','earlier finding not applied'),('X5','every success criterion is named elsewhere; build-step check lists name real criteria','checks that cannot fail'),('C1 to C3','in parts marked for Jackson: no code-like labels, no file:line, no apology/you\'re right, no lowercase battery, Kit, WLU, Andre; numerals and backticks are warnings','standing rule'),('R1','draft number: version 4 or more, or 3 or more reviews naming the draft, fails (the stop-at-three rule)','steps skipped'),('R2','status line present; a status other than UNCHECKED needs a newer receipt','steps skipped'),('E1','hint only: cited .md ranges with list items the citing line does not echo','cases left out')]:
    w('| %s | %s | %s |'%(i,t,cz))
w('')
w('Not checked by any script, so a person or agent must: whether a cited line means what the sentence says; whether anything was left out; whether two statements in different words disagree; whether a test would catch the fault it claims to. ⁱⁿᶠ')
w('')
w('### Changes made to the script after its first run')
w('')
w('The first run (kept as `predraft-check-guard-piece-2-spec-2026-11-04-run1-first-version-of-script.txt`) gave 29 failures; the final run gives 11. Each change removed a false alarm; none loosened a check on a real defect. ˢʳᶜ (both outputs)')
w('')
w('- Quote pairing: a quote whose first character is punctuation or space, or whose last is a space, is a mismatched pair of quote marks, not a quote. Removed false failures such as `". The only support is the voice file..."`.')
w('- A quote is tied to the citation within 25 characters after it (failure if it does not match) or within 90 characters (warning, because the citation may belong to another phrase). Moved own-wording quotes such as `"I do not know"` from failure to warning.')
w('- Matching ignores double-quote marks and the leading `*` of `.d.ts` comment lines. This cleared `"no great question"`; the source has those words inside inner quotes.')
w('- The literal `(mine: question name)` in the draft\'s own instructions is not a tag.')
w('- A build-step "Check:" list is cut at the first sentence end, so trailing prose is not read as check names.')
w('- "apologies" used as a topic word is a warning; an apology act is a failure.')
w('- Citation-hint check limited to `.md` sources (`.d.ts` comment lines looked like list items).')
w('- Added the "looked" column and NOT RUN, M4, and the selftest. After the first selftest M3 did not fire; the cause was that the first line of an Open block was dropped. Fixed and rerun.')
w('')
w('### Result on `drafts/guard-piece-2-spec.md` (version 4, 793 lines)')
w('')
w('Full output: `drafts/predraft-check-guard-piece-2-spec-2026-11-04.txt`. Exit code 1. ˢʳᶜ (run this session)')
w('')
w('Hand triage of the 11 failures:')
w('')
w('- Line 392: the quote "shown beneath the answer; the transcript\'s record is never rewritten" is spliced. The source (types file:4646-4651) reads "show it beneath the answer (a synopsis, a TL;DR line); the transcript\'s record is never rewritten." Real; the version 3 reviewer did not list it. ˢʳᶜ (opened both)')
w('- Lines 299, 301, 303: Jackson\'s own words shortened with "…". Real under the exact-quote rule. ˢʳᶜ')
w('- Lines 310, 311, 318, 337: text of agent replies shortened with "…". The rule is written for his words, so this is a judgment call. Line 407: a documentation sentence shortened with "…"; judgment call. ⁱⁿᶠ')
w('- Line 576: the criterion "No jargon check, no length cap" is named nowhere else. Real: no build step or test points at it. ˢʳᶜ')
w('- Line 1: draft number 4. Real: the stop-at-three rule. ˢʳᶜ')
w('')
w('Your examples: every (mine) tag has an Open question (0 missing of 26 tags). No code like T20 or D10 is in a part marked for Jackson (194 lines scanned; T20 and D10 appear only on line 251, in the builder part). All 21 distinct cited paths that were checked exist; seven of them live only under /private/tmp. All 219 citations resolve to a non-blank line. ˢʳᶜ (output)')
w('')
w('Selftest: all 21 checks fire on a known-bad draft, so none is a check that cannot fail. It proves the checks fire; it does not prove they catch the real defects of other drafts. ⁱⁿᶠ')
w('')
w('## Files')
w('')
w('- `/Users/andre.richardson/Documents/jackson-richards/tools/predraft_check.py`: the script.')
w('- `/Users/andre.richardson/Documents/jackson-richards/drafts/predraft-check-guard-piece-2-spec-2026-11-04.txt`: final output on the spec.')
w('- `/Users/andre.richardson/Documents/jackson-richards/drafts/predraft-check-guard-piece-2-spec-2026-11-04-run1-first-version-of-script.txt`: first run, kept.')
w('- `/Users/andre.richardson/Documents/jackson-richards/drafts/why-drafts-fail-2026-11-04-findings.md`: step 1, all 1,114 rows (receipt, finding, severity as given, first-time or repeat, cause).')
w('- `/Users/andre.richardson/Documents/jackson-richards/drafts/why-drafts-fail-2026-11-04-data/`: the helper JSON, the cleaned rows and `clean.py`, so the counts can be redone. Purpose: raw material for this file only.')
w('')
w('## Open')
w('')
w('- Nothing in this file is mine to decide for you. These are for you to answer, one at a time: should the script be wired to run automatically when a draft file is written (it would need a hook; I changed no settings), and should the three-draft rule stop apply to records like the ledger? ⁱⁿᶠ')
open(D+'why-drafts-fail-2026-11-04.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
# ---- appendix
ap=['# Step 1: every finding, 2026-10-31 to 2026-11-04','','Status: UNCHECKED. One row per helper-extracted finding. Severity is the receipt\'s own label. "new" = first appears in that receipt; "repeat" = the receipt re-lists an earlier one; "?" = the receipt does not say. "defect" = no means removed from the counts as not a defect. Cause is the helpers\' reading, folded into 12 named causes. ⁱⁿᶠ','','Companion to `/Users/andre.richardson/Documents/jackson-richards/drafts/why-drafts-fail-2026-11-04.md`.','','| # | receipt | finding | severity | new | defect | cause |','|---|---|---|---|---|---|---|']
for f in rows:
    nw={True:'new',False:'repeat',None:'?'}[f.get('is_new')]
    ap.append('| %d | %s | %s | %s | %s | %s | %s |'%(f['idx']+1,f['receipt'].replace('|','/'),f['finding'].replace('|','\\|').replace('\n',' '),str(f.get('severity')).replace('|','\\|').replace('\n',' '),nw,'no' if f['nondef'] else 'yes',names[f['c']]))
open(D+'why-drafts-fail-2026-11-04-findings.md','w',encoding='utf-8').write('\n'.join(ap)+'\n')
dd=D+'why-drafts-fail-2026-11-04-data/'
os.makedirs(dd,exist_ok=True)
for fn in ['findings%d.json'%i for i in range(1,10)]+['allrows.json','clean2.json','clean.py','mkmd.py']:
    shutil.copy(fn,dd+fn)
shutil.copy('run1.txt',dd+'predraft-run1-first.txt') if False else None
print('ok')
