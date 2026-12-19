"""EGOR external skill evolution: typed finite plan grammar; no eval or core writes."""
import argparse, hashlib, itertools, json, math, random, statistics, time
from pathlib import Path
from collections import Counter
import optima_parent as parent

ROOT=Path(__file__).resolve().parent

def digest(x): return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def filehash(p): return hashlib.sha256(p.read_bytes()).hexdigest()
PARENT_HASH=filehash(ROOT/'optima_parent.py')
TASKS=('shell_profile','period_batch')

def contract(task,x):
    if task=='shell_profile':
        if not isinstance(x,(list,tuple)) or len(x)!=2 or any(type(y)!=int for y in x): raise ValueError('integer width and dimension required')
        L,d=x
        if not (1<=L<=128 and 1<=d<=12): raise ValueError('outside declared domain')
    elif task=='period_batch':
        if not isinstance(x,(tuple,list)) or len(x)>10000: raise ValueError('batch required, max 10000')
        for p in x:
            if not isinstance(p,(tuple,list)) or len(p)!=2 or any(type(y)!=int for y in p) or p[1]<1 or p[1]>10**9 or abs(p[0])>10**12: raise ValueError('invalid modular input')
    else: raise ValueError('unknown task')

def oracle(task,x):
    contract(task,x)
    if task=='shell_profile':
        L,d=x
        # Independent stratum counting for each remaining subcube.
        return tuple(1 if w==1 else sum(math.comb(d,j)*2**j*(w-2)**(d-j) for j in range(1,d+1)) for w in range(L,0,-2))
    return tuple(m//math.gcd(q,m) for q,m in x)

def execute(task,mode,x):
    contract(task,x)
    if task=='shell_profile':
        L,d=x; widths=range(L,0,-2)
        if mode=='compose':
            return tuple(1 if w==1 else parent.shell_power((w,d)) for w in widths),2*(L//2)
        if mode=='reuse':
            powers=[w**d for w in widths]+[0]
            return tuple(a-b for a,b in zip(powers,powers[1:])),len(powers)-1
        if mode=='double_count':
            return tuple(2*d*w**(d-1) for w in widths),0
    elif task=='period_batch':
        if mode=='compose':return tuple(parent.period_gcd((q,m)) for q,m in x),len(x)
        if mode in ('reuse','normalize'):
            cache={};out=[]
            for q,m in x:
                key=(q%m,m) if mode=='normalize' else (q,m)
                if key not in cache:cache[key]=parent.period_gcd(key)
                out.append(cache[key])
            return tuple(out),len(cache)
        if mode=='bad_cache':
            cache={};out=[]
            for q,m in x:
                if m not in cache:cache[m]=parent.period_gcd((q,m))
                out.append(cache[m])
            return tuple(out),len(cache)
    raise ValueError('unknown plan')

def cases(seed):
    rng=random.Random(seed)
    shell_train=[(L,d) for L in range(12,49,4) for d in range(2,7)]
    shell_hold=[(L,d) for L in (1,2,3,5,7,11,17,31,64,127,128) for d in (1,3,7,12)]
    def batch(n):
        base=[(rng.randrange(-300,300),rng.randrange(1,600)) for _ in range(n)]
        return tuple((q+k*m,m) for q,m in base for k in (0,0,1,2,-1,7))
    period_train=[batch(n) for n in (10,15,22,30)]+[((1,12),(4,12),(1,12))]
    period_hold=[batch(n) for n in (7,19,31,50)]+[(),((0,1),(-3,333),(3,333),(666,333)),tuple((q,101) for q in range(50))]
    return {'shell_profile':(shell_train,shell_hold),'period_batch':(period_train,period_hold)}

class Ledger:
    def __init__(self,p):self.p=p; p.mkdir(parents=True,exist_ok=True); self.rows=self.read()
    def read(self):
        rows=[]; prev='0'*64
        for i,p in enumerate(sorted(self.p.glob('*.json')),1):
            row=json.loads(p.read_text()); payload={k:v for k,v in row.items() if k!='sha256'}
            if row['seq']!=i or row['prev']!=prev or digest(payload)!=row['sha256']:raise ValueError('ledger integrity failure')
            prev=row['sha256'];rows.append(row)
        return rows
    def append(self,event):
        row={'seq':len(self.rows)+1,'prev':self.rows[-1]['sha256'] if self.rows else '0'*64,**event};row['sha256']=digest(row)
        with (self.p/f'{row["seq"]:06d}.json').open('x') as f:json.dump(row,f,indent=2);f.write('\n')
        self.rows.append(row);return row
    def active(self,task):return next((r for r in reversed(self.rows) if r.get('task')==task and r['kind']=='PROMOTE'),None)
    def request(self,task,request_id):
        if any(r['kind']=='REQUEST' and r['task']==task and r['request_id']==request_id for r in self.rows):return False
        self.append({'kind':'REQUEST','task':task,'request_id':request_id})
        return sum(r['kind']=='REQUEST' and r['task']==task for r in self.rows)==2
    def dispatch(self,task,x):
        active=self.active(task)
        if not active:raise ValueError('no registered skill')
        result,_=execute(task,active['mode'],x)
        if result!=oracle(task,x):raise ValueError('runtime immune failure')
        return result

def evaluate(task,mode,inputs):
    outputs=[];cost=0
    for x in inputs:
        try:y,c=execute(task,mode,x); expected=oracle(task,x)
        except Exception as e:return {'pass':False,'error':repr(e)}
        if y!=expected:return {'pass':False,'witness':repr(x)[:1000],'observed':repr(y)[:300],'expected':repr(expected)[:300]}
        outputs.append(y);cost+=c
    return {'pass':True,'cases':len(inputs),'cost':cost,'outputs_sha256':digest(outputs)}

def timing(task,mode,inputs):
    samples=[]
    for _ in range(7):
        start=time.perf_counter_ns()
        for _ in range(10):
            for x in inputs:execute(task,mode,x)
        samples.append((time.perf_counter_ns()-start)/10)
    return statistics.median(samples)

def run(out,seed,core):
    out.mkdir(parents=True,exist_ok=False); before=parent.file_hashes(core); ledger=Ledger(out/'ledger'); report={}; data=cases(seed)
    for task in TASKS:
        assert not ledger.request(task,'A');assert not ledger.request(task,'A');assert ledger.request(task,'B')
        train,hold=data[task]; previous=None; modes=('compose','reuse','double_count') if task=='shell_profile' else ('compose','reuse','normalize','bad_cache')
        # Development rounds use fixed training workloads. Every selected descendant also passes a distinct, predeclared holdout.
        for mode in modes:
            training=evaluate(task,mode,train); verification=evaluate(task,mode,hold) if training['pass'] else None
            old=ledger.active(task); oldcost=old['training']['cost'] if old else None
            promote=training['pass'] and verification['pass'] and (old is None or (training['cost']<oldcost and verification['cost']<=old['holdout']['cost']))
            kind='PROMOTE' if promote else 'QUARANTINE' if not training['pass'] or not verification['pass'] else 'NO_GAIN'
            row=ledger.append({'kind':kind,'task':task,'mode':mode,'parent':old['sha256'] if old else PARENT_HASH,'generation':(old['generation']+1 if old else 1),'training':training,'holdout':verification,'scope':'finite verification; cost is exponent evaluations or gcd calls, not global runtime optimality','source_sha256':PARENT_HASH})
        active=ledger.active(task);base=next(r for r in ledger.rows if r['task']==task and r['kind']=='PROMOTE');
        report[task]={'created':base['mode'],'active':active['mode'],'generations':sum(r['kind']=='PROMOTE' and r['task']==task for r in ledger.rows),'train_cost_initial':base['training']['cost'],'train_cost_final':active['training']['cost'],'holdout_cost_initial':base['holdout']['cost'],'holdout_cost_final':active['holdout']['cost'],'holdout_raw_ns_initial':timing(task,base['mode'],hold),'holdout_raw_ns_final':timing(task,active['mode'],hold),'train_cases':len(train),'holdout_cases':len(hold)}
    # Fresh workloads, separate seed; actual persisted registry reload and dispatch.
    replay=Ledger(out/'ledger');fresh=cases(seed+10001);dispatches=0
    for task in TASKS:
        for x in fresh[task][1]:assert replay.dispatch(task,x)==oracle(task,x);dispatches+=1
        assert not replay.request(task,'B')
    # Independently enumerate small shell lattices and modular orbits, not shared closed forms.
    independent=0
    for L in range(1,8):
        for d in range(1,5):
            c=Counter(min(min(v,L-1-v) for v in p) for p in itertools.product(range(L),repeat=d));assert replay.dispatch('shell_profile',(L,d))==tuple(c[i] for i in range((L+1)//2));independent+=1
    for m in range(1,41):
        for q in range(-40,41):
            assert replay.dispatch('period_batch',((q,m),))==(len({i*q%m for i in range(m)}),);independent+=1
    malformed=0
    for task,x in [('shell_profile',(0,3)),('shell_profile',(3,True)),('period_batch',((1,0),)),('period_batch',((1.0,7),)),('period_batch',None),('unknown',(1,2))]:
        try:replay.dispatch(task,x)
        except ValueError:malformed+=1
        else:raise AssertionError('invalid accepted')
    # Check copied ledger tampering without altering original history.
    import shutil
    temp=out/'tamper_control';shutil.copytree(out/'ledger',temp);p=next(temp.glob('*.json'));r=json.loads(p.read_text());r['kind']='CORRUPTED';p.write_text(json.dumps(r));detected=False
    try:Ledger(temp)
    except ValueError:detected=True
    assert detected;shutil.rmtree(temp)
    assert before==parent.file_hashes(core)
    result={'schema':'egor.skill_evolution.v0.1','seed':seed,'tasks':report,'events':dict(Counter(r['kind'] for r in replay.rows)),'fresh_dispatches':dispatches,'independent_enumeration_cases':independent,'malformed_rejected':malformed,'tamper_detected':detected,'core_files_unchanged':len(before),'parent_sha256':PARENT_HASH,'source_sha256':filehash(Path(__file__)),'rattle_required':0,'sheds_completed':0,'ledger_head':replay.rows[-1]['sha256']}
    (out/'receipt.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--seed',type=int,default=20261219);p.add_argument('--core',type=Path);a=p.parse_args();run(a.out,a.seed,a.core)
