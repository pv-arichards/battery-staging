# Independent first-repair verification

- Specification: **FAIL**. A successful check saved before a target edit can still authorize the edited target, even when the same check now fails. Fresh isolated CLI reproduction below. ˢʳᶜ
- Engineering quality: **PARTIAL**. The failure/missing-proof guards work at the workflow boundary, but the check proof has no identity for the bytes tested. Full existing suites belong to the separate verification worker and are not claimed here. ˢʳᶜ
- Applied skill: `/Users/andre.richardson/.codex/plugins/cache/openai-curated-remote/codex-engineering-guardrails/1.1.1/skills/code-verification/SKILL.md`, including `references/verification-matrix.md`, read this session. ˢʳᶜ
- Scope: read-only source/test review and isolated probes; only this receipt was added. No production edits, installs, git writes, or live Copilot/user approval actions. ˢʳᶜ

## Finding: successful test proof is not tied to tested file bytes

**High severity; high confidence.** `workflow.js` / `finish` emits `check` containing only required, command, ran, exitCode. `bat_train.py` / `after_review` calculates the target fingerprint when importing the saved result, rather than comparing it with an identity captured at test time. `check_clean_review` checks the saved fields, with no tested-content identity. `train_ledger.py` / `result_files_gap` calls that same field validator. Thus the stored fingerprint can describe changed bytes that never passed the recorded check. ˢʳᶜ

The isolated reproduction ran a real content test: initial result 0; save built CLEAN proof; change target; identical content test result 1. `after-review` nevertheless returned `(0, 'NEXT: copilot')`. With the existing test helper's stand-in Copilot PASS and harvested approval message, `approve` returned success and wrote one approval row. The real content failure is direct execution evidence; the later steps prove local approval control flow with stand-in inputs, not live Copilot or actual user approval. ˢʳᶜ

Smallest remediation direction: capture a content identity with the actual successful check and compare it before accepting/replaying the review and before final approval; invalidate proof whenever the checked content differs. No remediation was implemented. This direction follows the observed gap between the captured test status and the later fingerprint. ˢʳᶜ

## Requirement and risk mapping

| Requirement/risk | Evidence read or run | Result |
|---|---|---|
| Failed check cannot yield completed built CLEAN | Existing harness probe, exitCode 3 | BLOCKED; five independent finder calls. ˢʳᶜ |
| Missing runner cannot yield completed built CLEAN | Existing harness probe, null reply | BLOCKED; proof ran false and exitCode null. ˢʳᶜ |
| Passing check retains independent review | Existing harness probe, exitCode 0 | CLEAN; five independent finder calls. ˢʳᶜ |
| Successful repair and recheck remain covered | `workflow.test.js` test named `repair: a failed test may be repaired and rechecked successfully`; inspected `fixCause`, `noteRoundCheck`, `afterGate` | Static/test-design evidence only in this worker; suite execution delegated elsewhere. ˢʳᶜ |
| Writing path retained | `check_clean_review` writing early return; writing regression test | Static/test-design evidence only in this worker. ˢʳᶜ |
| Old recorded PASS cannot replay missing proof | `after_review` validates CLEAN before `earlier_row`; saved-review tests and `result_files_gap` validator | Static/test-design evidence only in this worker. ˢʳᶜ |
| Changed current files cannot use prior successful proof | Real content test and CLI reproduction below | FAIL. ˢʳᶜ |

## Exact target and baseline

Compared the three portable patches in `/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/17-proof-run/`: `repair-workflow.patch`, `repair-routing.patch`, `repair-verdicts.patch`. Opened all three. Current `workflow.js` and `reference/verdicts.md` match the companion portable final files byte-for-byte. Current `workflow.test.js` differs from its companion only at the four installation-path expressions, replacing absolute scratch paths with relative installed paths. ˢʳᶜ

Reviewed one source file per read, plus its changed tests/callers: workflow.js (`finish`, `checkArgs`, `noteRoundCheck`, `startRoundCheck`, `findRound`, `fixCause`, `afterGate`); bat_train.py (`after_review`, `check_clean_review`, replay/record/fingerprint callers); train_ledger.py (`result_files_gap`, trace checks); changed workflow/routing/ledger tests and verdict reference. ˢʳᶜ

SHA256 captured this turn:

```text
workflow.js 75ac91ec27ae13dc6f8f7d6edceafa6e937d10626a073db52c3473a3799f14fa
tests/workflow.test.js 79db3c6ed0fc6db3859424e2abf03837b41939fd4447a1a26beead180845a2ac
reference/verdicts.md 4b1872f16b5cb4abd9be9c308426153e8e1c330f2190387b7c52a0d564797323
tools/bat_train.py d423beccb64ee1eb62aa46610715a14d3f21d590c8128a3cf1a32d1c36c93922
tools/train_ledger.py 5a9a50ba45c77d418c7e196d2dc026ed2bf85978295a3caba770d91e0204970c
tools/test_bat_train.py fc5265729c82b054bfb1bd06f9bd02572ef449012403e20e7174ee170162f5e6
tools/test_train_ledger.py d6859d6832e338d22beb563a05f67e7c60437a0acd95ed9a9f480b7edeb1cb2d
```

## Reproduce changed-content acceptance

Executed from workspace with `python3 -I -` and the following program; process status 0. It creates only the existing helper's isolated temporary fixture. It does not touch the production ledger. ˢʳᶜ

```python
import importlib.util,json,pathlib,subprocess,sys
p=pathlib.Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/test_bat_train.py')
s=importlib.util.spec_from_file_location('probe_tests',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
t=m.TrainPath();t.setUp()
f=t.work/'plan.md'
f.write_text('pass\n')
check=subprocess.run([sys.executable,'-I','-c','import pathlib,sys;sys.exit(pathlib.Path(sys.argv[1]).read_text() != "pass\\n")',str(f)])
r={'verdict':'CLEAN','kind':'built','fix':True,'check':{'required':True,'command':'content check','ran':True,'exitCode':check.returncode},'trainRunId':t.run_id,'targets':[str(f)]}
rp=t.result('saved-before-edit.json',r)
f.write_text('broken after successful test\n')
now=subprocess.run([sys.executable,'-I','-c','import pathlib,sys;sys.exit(pathlib.Path(sys.argv[1]).read_text() != "pass\\n")',str(f)])
print('original_check=',check.returncode,'current_check=',now.returncode)
print('after_review=',t.cli(m.TRAIN,'after-review','--run',t.run_id,'--result',rp,'--workflow-dir',str(t.wf),'--root',str(t.work),'--files',str(f)))
t.copilot_ok();code,fp=t.fp(t.work,f)
h=t.tmp/'fake_harvest.py';h.write_text(m.FAKE_HARVEST)
msgs=t.tmp/'msgs.json';msgs.write_text(json.dumps([{'ts':m.LATE,'text':'yes, approved','session':'s'}]));t.env.update(TRAIN_HARVEST=str(h),FAKE_MSGS=str(msgs))
print('approve=',t.cli(m.LEDGER,'approve','--run',t.run_id,'--words','yes, approved','--fingerprint',fp))
print('approval_rows=',sum(row.get('kind')=='approval' for row in t.rows()))
print('fixture=',t.tmp)
```

Observed output:

```text
original_check= 0 current_check= 1
after_review= (0, 'NEXT: copilot')
approve= (0, 'approved 2026-11-10-e9589577')
approval_rows= 1
fixture= /var/folders/5n/ljx_sq2j0rz6pk1kjk_5rnnw0000gn/T/tmpgu0y1c3k
```

## Test quality and limits

The new workflow tests exercise the real workflow in its existing stand-in runtime, with explicit BLOCKED/CLEAN assertions; routing tests execute actual CLI programs against isolated ledgers and cover malformed fields, missing evidence, report-only code, writing, legacy replay and saved-result approval. Their expected refusal/success outcomes express the stated behavior rather than recomputing the production algorithm. ˢʳᶜ

The added saved-approval tests replace result content and update its saved hash, then check field validity. They do not capture a successful check's target bytes and change those bytes before initial import. The fresh negative probe above covers that missing case and fails the requirement. ˢʳᶜ

No claim here establishes live helper execution, live Copilot behavior, actual user approval, or an overall suite pass. Full-suite execution is deliberately left to the separate verification worker. Source inspected and hashes describe the state above; edits after those hashes require a fresh check. ˢʳᶜ
