"""SDIA reference controller: deterministic, offline, simulated tool routing."""
import argparse, json, os, tempfile
from pathlib import Path

NAMES = ['goal.json','capabilities.json','gaps.json','curriculum.json','plan.json','experience.jsonl','principles.json','evaluation.json','memory-manifest.json','next-goal.json']
TRAIN = [('memory please','ram'),('disk please','disk'),('no memory','none')]
TEST = [('show memory','ram'),('show disk','disk'),('no disk','none'),('weather','none')]

def route(text, rules):
    words = text.lower().split()
    if 'no' in words: return 'none'
    return next((rules[w] for w in words if w in rules), 'none')

def evaluate(cases, rules):
    rows = [{'input':q,'expected':e,'actual':route(q,rules)} for q,e in cases]
    return {'correct':sum(r['expected']==r['actual'] for r in rows),'total':len(rows),'rows':rows}

def atomic(path, value):
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,'w') as f:
            json.dump(value,f,ensure_ascii=False,indent=2); f.flush(); os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def stage(n, s):
    a=s['artifacts']; rules=s['rules']
    if n==1: return {'goal':'route simulated read-only RAM/disk requests','threshold':4,'allowed':['ram','disk','none']}
    if n==2: return evaluate(TRAIN,rules)
    if n==3: return {'gaps':[r for r in a['capabilities.json']['rows'] if r['actual']!=r['expected']]}
    if n==4: return {'examples':TRAIN,'method':'learn token-to-tool mapping from labeled examples'}
    if n==5: return {'steps':['extract positive token mappings','reject ambiguous mappings','evaluate independent cases']}
    if n==6: return {'examples':a['curriculum.json']['examples'],'executed':True}
    if n==7:
        candidate=dict(rules)
        for q,e in a['experience.jsonl']['examples']:
            if e=='none': continue
            word=q.split()[0]
            if word in candidate and candidate[word]!=e: raise ValueError('conflicting mapping')
            candidate[word]=e
        return {'candidate':candidate,'negation':'no','scope':'synthetic English token routing'}
    if n==8:
        report=evaluate(TEST,a['principles.json']['candidate']); report['baseline']=evaluate(TEST,rules)['correct']; report['passed']=report['correct']>=a['goal.json']['threshold']; return report
    if n==9:
        if not a['evaluation.json']['passed']: raise ValueError('unvalidated candidate')
        return {'rules':a['principles.json']['candidate'],'validated_on':'fixed synthetic fixture','version':1}
    if n==10: return {'decision':'stop','reason':'pilot goal reached; no authorized additional goal'}
    raise ValueError('invalid stage')

def run(root, budget=10):
    root=Path(root); root.mkdir(parents=True,exist_ok=True); p=root/'checkpoint.json'
    s=json.loads(p.read_text()) if p.exists() else {'version':1,'next':1,'rules':{},'artifacts':{},'spent':0,'status':'running'}
    if s['version']!=1: raise ValueError('checkpoint version mismatch')
    if budget<0: raise ValueError('negative budget')
    for _ in range(budget):
        n=s['next']
        if s['status']!='running': break
        result=stage(n,s); s['artifacts'][NAMES[n-1]]=result; s['spent']+=1
        if n==8 and not result['passed']: s['status']='blocked'
        elif n==10: s['status']='stop'
        else: s['next']=n+1
        if n==9: s['rules']=result['rules']
        atomic(p,s)
    # Artifacts are embedded in one atomic checkpoint, avoiding cross-file inconsistency.
    return s

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--state',default='sdia-state'); parser.add_argument('--budget',type=int,default=10); args=parser.parse_args(); s=run(args.state,args.budget); print(json.dumps({'status':s['status'],'next':s['next'],'spent':s['spent'],'evaluation':s['artifacts'].get('evaluation.json')},ensure_ascii=False,indent=2))
