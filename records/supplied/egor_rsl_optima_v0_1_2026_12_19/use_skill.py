"""Read a promoted skill from the outward registry and execute it with a fresh oracle check.
Raw kernel timings in the receipt do not include this independent check.
"""
import json,sys
from pathlib import Path
from optima import tasks,digest

def run_skill(run_dir,task_name,x):
    root=Path(run_dir);receipt=json.loads((root/'receipt.json').read_text());skills=json.loads((root/'skills.json').read_text())
    t=next(t for t in tasks(receipt['seed']) if t.name==task_name)
    s=next(s for s in skills if s['task']==task_name)
    e=next(e for e in receipt['tasks'] if e['task']==task_name)
    if not e['promoted'] or s['receipt_sha256']!=digest(e) or s['active_method']!=e['active']:raise ValueError('inconsistent skill record')
    # Prototype bounds prevent uncontrolled work. Validate types before invoking the method.
    if task_name.startswith('SPORE'):
        q,m=x
        if type(q) is not int or type(m) is not int or not 1<=m<=10000:raise ValueError('invalid period domain')
    elif 'boundary' in task_name:
        L,d=x
        if type(L) is not int or type(d) is not int or not 2<=L<=64 or not 1<=d<=12:raise ValueError('invalid boundary domain')
    else:
        L,d,blocks,goal,starts=x
        if type(L) is not int or type(d) is not int or not 2<=L<=16 or not 2<=d<=4 or L**d>65536:raise ValueError('invalid maze domain')
        def valid(p):return type(p) is tuple and len(p)==d and all(type(z) is int and 0<=z<L for z in p)
        if not all(valid(p) for p in (*blocks,goal,*starts)) or goal in blocks or any(p in blocks for p in starts):raise ValueError('invalid maze endpoints')
    m=next(m for m in t.methods if m.name==s['active_method'])
    y=m.fn(x)
    if y!=t.oracle(x):raise ArithmeticError('immune rejection: independent result mismatch')
    return {'status':'FINITE_VERIFIED','task':task_name,'method':m.name,'result':y}

if __name__=='__main__':
    root=Path(sys.argv[1]);tests=[('SPORE transfer period',(3,333)),('MICROMOUSE boundary census',(64,6)),('MICROMOUSE multi-start flood',(3,2,((1,0),(1,1),(1,2)),(0,0),((0,0),(2,2),(0,2))))]
    results=[run_skill(root,k,x) for k,x in tests]
    assert [r['result'] for r in results]==[111,64**6-62**6,(0,-1,2)]
    print(json.dumps(results,indent=2))
