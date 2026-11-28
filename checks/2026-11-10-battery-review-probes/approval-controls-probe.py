import importlib.util,json,pathlib,sys
p=pathlib.Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/test_bat_train.py')
s=importlib.util.spec_from_file_location('probe_tests',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def fixture(msg_words, msg_ts):
    t=m.TrainPath();t.setUp()
    f=t.work/'plan.md'
    rp=t.result('r.json',{'verdict':'CLEAN','kind':'writing','trainRunId':t.run_id,'targets':[str(f)]})
    t.cli(m.TRAIN,'after-review','--run',t.run_id,'--result',rp,'--workflow-dir',str(t.wf),'--root',str(t.work),'--files',str(f))
    t.copilot_ok();code,fp=t.fp(t.work,f)
    h=t.tmp/'fake_harvest.py';h.write_text(m.FAKE_HARVEST)
    msgs=t.tmp/'msgs.json';msgs.write_text(json.dumps([{'ts':msg_ts,'text':msg_words,'session':'s'}]))
    t.env.update(TRAIN_HARVEST=str(h),FAKE_MSGS=str(msgs))
    return t,fp
# A: harvested "yes", agent passes different words
t,fp=fixture('yes, approved',m.LATE)
print('A mismatch words ->',t.cli(m.LEDGER,'approve','--run',t.run_id,'--words','approved by Jackson','--fingerprint',fp))
# B: message older than copilot pass
t,fp=fixture('yes, approved','2000-01-01T00:00:00Z')
print('B old message ->',t.cli(m.LEDGER,'approve','--run',t.run_id,'--words','yes, approved','--fingerprint',fp))
# C: second approval on same run
t,fp=fixture('yes, approved',m.LATE)
print('C first ->',t.cli(m.LEDGER,'approve','--run',t.run_id,'--words','yes, approved','--fingerprint',fp))
print('C second ->',t.cli(m.LEDGER,'approve','--run',t.run_id,'--words','yes, approved','--fingerprint',fp))
# D: wrong fingerprint
t,fp=fixture('yes, approved',m.LATE)
print('D wrong fp ->',t.cli(m.LEDGER,'approve','--run',t.run_id,'--words','yes, approved','--fingerprint','0'*64))
