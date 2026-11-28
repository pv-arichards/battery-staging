import importlib.util,json,pathlib,sys
p=pathlib.Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/test_bat_train.py')
s=importlib.util.spec_from_file_location('probe_tests',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
for words in sys.argv[1:]:
    t=m.TrainPath();t.setUp()
    f=t.work/'plan.md'
    r={'verdict':'CLEAN','kind':'writing','trainRunId':t.run_id,'targets':[str(f)]}
    rp=t.result('r.json',r)
    print('after_review=',t.cli(m.TRAIN,'after-review','--run',t.run_id,'--result',rp,'--workflow-dir',str(t.wf),'--root',str(t.work),'--files',str(f)))
    t.copilot_ok();code,fp=t.fp(t.work,f)
    h=t.tmp/'fake_harvest.py';h.write_text(m.FAKE_HARVEST)
    msgs=t.tmp/'msgs.json';msgs.write_text(json.dumps([{'ts':m.LATE,'text':words,'session':'s'}]))
    t.env.update(TRAIN_HARVEST=str(h),FAKE_MSGS=str(msgs))
    print('WORDS=',repr(words))
    print('approve=',t.cli(m.LEDGER,'approve','--run',t.run_id,'--words',words,'--fingerprint',fp))
    print('approval_rows=',sum(row.get('kind')=='approval' for row in t.rows()))
    print('fixture=',t.tmp)
