"""Select a deployment mode separately from the primitive-operation objective."""
import argparse, json, statistics, time
from pathlib import Path
from evolve import Ledger, TASKS, cases, execute, oracle, digest

def bench(task,mode,inputs):
    start=time.perf_counter_ns()
    for _ in range(30):
        for x in inputs: execute(task,mode,x)
    return (time.perf_counter_ns()-start)/30

def calibrate(run):
    ledger=Ledger(run/'ledger'); seed=json.loads((run/'receipt.json').read_text())['seed']+20003; data=cases(seed); policies={}
    for task in TASKS:
        history=[r for r in ledger.rows if r['kind']=='PROMOTE' and r['task']==task];inputs=data[task][1]
        for r in history:
            assert all(execute(task,r['mode'],x)[0]==oracle(task,x) for x in inputs)
        samples={r['mode']:[] for r in history}; modes=list(samples)
        for i in range(9):
            for mode in (modes if i%2==0 else modes[::-1]): samples[mode].append(bench(task,mode,inputs))
        baseline=modes[0]; qualifying=[m for m in modes[1:] if all(a<=.95*b for a,b in zip(samples[m],samples[baseline]))]
        latency=min(qualifying,key=lambda m:statistics.median(samples[m])) if qualifying else baseline
        policies[task]={'latency':latency,'primitive_calls':modes[-1],'median_ns':{m:statistics.median(s) for m,s in samples.items()},'paired_samples_ns':samples,'cases':len(inputs),'threshold':'5% improvement in each of nine interleaved samples over composed version; otherwise retain baseline'}
    r={'schema':'egor.skill.routing.v0.1','ledger_head':ledger.rows[-1]['sha256'],'seed':seed,'policies':policies};r['sha256']=digest(r)
    with (run/'routing.json').open('x') as f:json.dump(r,f,indent=2);f.write('\n')
    print(json.dumps({k:{'latency':v['latency'],'primitive_calls':v['primitive_calls'],'median_ns':v['median_ns']} for k,v in policies.items()},indent=2))

def dispatch(run,task,x,objective):
    ledger=Ledger(run/'ledger'); r=json.loads((run/'routing.json').read_text());h=r.pop('sha256')
    if digest(r)!=h or r['ledger_head']!=ledger.rows[-1]['sha256']:raise ValueError('routing receipt mismatch')
    mode=r['policies'][task][objective]
    if not any(v['kind']=='PROMOTE' and v['task']==task and v['mode']==mode for v in ledger.rows):raise ValueError('unregistered mode')
    y,_=execute(task,mode,x)
    if y!=oracle(task,x):raise ValueError('runtime immune rejection')
    return y

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('run',type=Path);p.add_argument('--calibrate',action='store_true');p.add_argument('--task',choices=TASKS);p.add_argument('--input');p.add_argument('--objective',choices=['latency','primitive_calls'],default='latency');a=p.parse_args()
    if a.calibrate:calibrate(a.run)
    else: print(json.dumps(dispatch(a.run,a.task,json.loads(a.input),a.objective)))
