import json,re,collections,os,glob
rows=json.load(open('allrows.json'))
FOLD={'undefined-core-term':'E','underspecified-rule':'E','missing-required-section':'E','unstated-limitation':'E','unguarded-failure-mode':'E','missing-safeguard-step':'E',
 'no-intuitive-check-pass':'A','partial-fix':'K','prior-finding-not-applied':'K','unreviewed-fix':'B','typo-slip':'O','design-shape':'O','ordering-race':'O','minor-inefficiency':'O'}
NONDEF_CODES={'unsettled-source-gap','unrecorded-finding','reviewer-coverage-gap','known-limit-accepted','task-statement-only'}
NONDEF_RX=re.compile(r'not counted|not a defect|not a drafter defect|not spec defects|^candidates|reviewer limit|^acceptable|caveat, not a fail',re.I)
def tier(sev):
    s=str(sev).lower().strip()
    if s.startswith('none given'): return 'none'
    if re.search(r'non-blocking|not blocking|minor|\blow\b|small|cosmetic|nit\b|preference|nice-to-have|optional|note\b|info|housekeeping|wording',s) and not re.search(r'^fail',s) : return 'low'
    if re.search(r'blocking|blocker|^fail|\bhigh\b|must|fatal|serious|would change the design|required fix|wrong|not found|not sound|mismatch|false',s): return 'block'
    if re.search(r'medium|\bmed\b|should|costly|concern|defect|partly|partial|gap|missing|overstated|valid|unproven|nv\b|unverified|not verified|unchecked|beyond source|imprecise|paraphrase|label|no source|could-not-check|open|fix',s): return 'mid'
    return 'mid'
for i,f in enumerate(rows):
    c=str(f['cause']); 
    if c.startswith('NEW:'):
        k=c[4:]
        f['nondef']= k in NONDEF_CODES
        f['c']=FOLD.get(k,'O')
    else:
        f['c']=c; f['nondef']=False
    if NONDEF_RX.search(str(f.get('severity'))) or NONDEF_RX.search(str(f.get('cause_note'))): f['nondef']=True
    f['tier']=tier(f.get('severity'))
    f['idx']=i
json.dump(rows,open('clean.json','w'))
if __name__=='__main__':
    d=[f for f in rows if not f['nondef']]
    print('all',len(rows),'defects',len(d),'nondef',len(rows)-len(d))
    new=[f for f in d if f.get('is_new') is True]
    print('new-only',len(new),'repeat',sum(1 for f in d if f.get('is_new') is False),'unknown',sum(1 for f in d if f.get('is_new') is None))
    print(collections.Counter(f['tier'] for f in d))
    print('%-3s %5s %5s %5s %5s %5s'%('c','all','new','blk','blkm','rcpt'))
    for c in sorted({f['c'] for f in d},key=lambda c:-sum(1 for f in d if f['c']==c)):
        a=[f for f in d if f['c']==c]; n=[f for f in a if f.get('is_new') is True]
        b=[f for f in n if f['tier']=='block']; bm=[f for f in n if f['tier'] in('block','mid')]
        print('%-3s %5d %5d %5d %5d %5d'%(c,len(a),len(n),len(b),len(bm),len({f['receipt'] for f in n})))
