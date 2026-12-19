"""EGOR OPTIMA v0.1: bounded, correctness-gated method/configuration search.
Only standard library. Every run creates a new receipt directory; no core writes.
"""
import argparse, hashlib, itertools, json, math, random, statistics, time, platform
from pathlib import Path
from collections import deque, Counter
from dataclasses import dataclass

def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def period_scan(x):
    q,m=x
    return next(i for i in range(1,m+1) if i*q%m==0)
def period_increment(x):
    q,m=x; r=q%m; i=1
    while r:r=(r+q)%m;i+=1
    return i
def period_gcd(x):
    q,m=x;return m//math.gcd(m,q)
def period_euclid(x):
    q,m=x;a,b=m,q
    while b:a,b=b,a%b
    return m//a
def shell_scan(x):
    L,d=x;return sum(any(v==0 or v==L-1 for v in p) for p in itertools.product(range(L),repeat=d))
def shell_strata(x):
    L,d=x;return sum(math.comb(d,k)*2**k*(L-2)**(d-k) for k in range(1,d+1))
def shell_power(x):
    L,d=x;return L**d-(L-2)**d
def shell_factor(x):
    L,d=x;return 2*sum(L**(d-1-k)*(L-2)**k for k in range(d))
# Orthogonal lattice edges, with blocked cells. Input is immutable.
def adjacent(p,L,blocked):
    for i,v in enumerate(p):
        for dv in (-1,1):
            if 0<=v+dv<L:
                q=p[:i]+(v+dv,)+p[i+1:]
                if q not in blocked:yield q

def bfs(start,L,blocked,goal=None,adj=None):
    d={start:0};q=deque([start])
    while q:
        p=q.popleft()
        if p==goal:break
        for v in (adj[p] if adj is not None else adjacent(p,L,blocked)):
            if v not in d:d[v]=d[p]+1;q.append(v)
    return d

def flood_each(x):
    L,d,blocks,goal,starts=x;b=set(blocks)
    return tuple(bfs(s,L,b,goal).get(goal,-1) for s in starts)
def flood_reverse(x):
    L,d,blocks,goal,starts=x;b=set(blocks);dist=bfs(goal,L,b)
    return tuple(dist.get(s,-1) for s in starts)
def flood_table(x):
    L,d,blocks,goal,starts=x;b=set(blocks)
    adj={p:tuple(adjacent(p,L,b)) for p in itertools.product(range(L),repeat=d) if p not in b}
    dist=bfs(goal,L,b,adj=adj);return tuple(dist.get(s,-1) for s in starts)
def flood_multitarget(x):
    # Generated variant of reverse search: stop as soon as every requested start is reached.
    L,d,blocks,goal,starts=x;b=set(blocks);pending=set(starts);dist={goal:0};q=deque([goal]);pending.discard(goal)
    while q and pending:
        p=q.popleft()
        for v in adjacent(p,L,b):
            if v not in dist:dist[v]=dist[p]+1;q.append(v);pending.discard(v)
    return tuple(dist.get(s,-1) for s in starts)
def configured_flood(precompute, early_stop):
    # Generate a reusable skill from two independent configuration options.
    def solve(x):
        L,d,blocks,goal,starts=x;b=set(blocks)
        table={p:tuple(adjacent(p,L,b)) for p in itertools.product(range(L),repeat=d) if p not in b} if precompute else None
        pending=set(starts);pending.discard(goal);dist={goal:0};q=deque([goal])
        while q and (pending or not early_stop):
            p=q.popleft()
            for v in (table[p] if table is not None else adjacent(p,L,b)):
                if v not in dist:dist[v]=dist[p]+1;q.append(v);pending.discard(v)
        return tuple(dist.get(s,-1) for s in starts)
    return solve

def flood_methods():
    # Cartesian configuration search: generate all four combinations, not just one preferred configuration.
    base=Method('forward search per start',flood_each,0,'')
    generated=tuple(Method(f'reverse flood | adjacency={"table" if table else "lazy"} | early_stop={early}',configured_flood(table,early),1+int(table)+int(early),'forward search per start') for table,early in itertools.product((False,True),repeat=2))
    bad=Method('fault: ignore walls',lambda x:tuple(sum(abs(a-b) for a,b in zip(s,x[3])) for s in x[4]),4,'reverse flood')
    return (base,*generated,bad)

def flood_oracle(x):
    # Independent layer expansion using coordinate distances, not BFS adjacency helper.
    L,d,blocks,goal,starts=x;free=set(itertools.product(range(L),repeat=d))-set(blocks)
    dist={goal:0};layer={goal};k=0
    while layer:
        k+=1;new={v for p in layer for i in range(d) for sign in (-1,1) for v in [tuple(a+(sign if j==i else 0) for j,a in enumerate(p))] if v in free and v not in dist}
        dist.update((v,k) for v in new);layer=new
    return tuple(dist.get(s,-1) for s in starts)
def period_oracle(x):
    q,m=x;return len({(i*q)%m for i in range(m)})
def shell_oracle(x):
    L,d=x;return sum(math.comb(d,j)*2**j*(L-2)**(d-j) for j in range(1,d+1))

@dataclass(frozen=True)
class Method:
    name:str; fn:object; generation:int; parent:str
@dataclass(frozen=True)
class Task:
    name:str; oracle:object; methods:tuple; train:tuple; holdout:tuple; repeats:int

def tasks(seed):
    r=random.Random(seed)
    # Separate parameter sets before search. All bounds explicit.
    train_p=tuple((r.randrange(1,90),m) for m in range(50,350,7))
    hold_p=tuple((r.randrange(1,400),m) for m in range(351,1300,23)) + ((0,37),(37,37),(-3,333),(3,1))
    train_s=tuple((L,d) for d in range(2,5) for L in (4,6,8,10))
    hold_s=tuple((L,d) for d in range(1,6) for L in (2,3,5,7))
    def mazes(split):
        result=[]
        for d in (2,3,4):
            L=6 if d<4 else 4
            cells=list(itertools.product(range(L),repeat=d)); goal=(L//2,)*d
            for density in ((.12,.25) if split=='train' else (.05,.40)):
                blocks=tuple(p for p in cells if p!=goal and r.random()<density)
                free=sorted(set(cells)-set(blocks)); starts=tuple(r.sample(free,min(24,len(free))))
                result.append((L,d,blocks,goal,starts))
        # Explicit disconnected holdout and start=goal.
        if split=='holdout':result.append((3,2,((1,0),(1,1),(1,2)),(0,0),((0,0),(2,2),(0,2))))
        return tuple(result)
    return (
        Task('SPORE transfer period',period_oracle,(Method('scan',period_scan,0,''),Method('incremental residue',period_increment,1,'scan'),Method('Euclidean algorithm',period_euclid,2,'incremental residue'),Method('gcd closed form',period_gcd,3,'Euclidean algorithm'),Method('fault: period off by one',lambda x:period_gcd(x)+1,3,'gcd closed form')),train_p,hold_p,80),
        Task('MICROMOUSE boundary census',shell_oracle,(Method('cell enumeration',shell_scan,0,''),Method('boundary strata',shell_strata,1,'cell enumeration'),Method('power difference',shell_power,2,'boundary strata'),Method('factored difference',shell_factor,3,'power difference'),Method('fault: double-count corners',lambda x:2*x[1]*x[0]**(x[1]-1),3,'boundary strata')),train_s,hold_s,1),
        Task('MICROMOUSE multi-start flood',flood_oracle,flood_methods(),mazes('train'),mazes('holdout'),1))

def batch(fn,cases):return tuple(fn(x) for x in cases)
def times(fn,cases,repeats,rounds=7):
    batch(fn,cases);out=[]
    for _ in range(rounds):
        t=time.perf_counter_ns()
        for _ in range(repeats):batch(fn,cases)
        out.append((time.perf_counter_ns()-t)/repeats)
    return out

def test(t,events):
    expected=batch(t.oracle,t.train); hold_expected=batch(t.oracle,t.holdout)
    rows=[];valid=[];inc=None;trajectory=[]
    for m in t.methods:
        # Correctness before performance. Exceptions fail closed.
        try:
            got=batch(m.fn,t.train);ok=got==expected;err=None
        except Exception as e:ok=False;err=repr(e);got=()
        row=dict(method=m.name,generation=m.generation,parent=m.parent,train_pass=ok,train_cases=len(t.train),train_matches=sum(a==b for a,b in zip(got,expected)),error=err)
        if ok:
            samples=times(m.fn,t.train,t.repeats);row.update(train_ns=samples,train_median_ns=statistics.median(samples));valid.append(m)
            if inc is None or row['train_median_ns']<inc['train_median_ns']:
                inc=row;trajectory.append(dict(method=m.name,median_ns=row['train_median_ns']))
        else:row['status']='QUARANTINE'
        rows.append(row)
    if not rows[0]['train_pass']:raise RuntimeError('baseline invalid')
    # Freeze selection BEFORE testing holdout. No holdout-driven reselection.
    chosen=min((r for r in rows if r['train_pass']),key=lambda r:r['train_median_ns']);winner=next(m for m in valid if m.name==chosen['method']);baseline=t.methods[0]
    base_ok=batch(baseline.fn,t.holdout)==hold_expected
    try:win_ok=batch(winner.fn,t.holdout)==hold_expected
    except Exception:win_ok=False
    if not base_ok:raise RuntimeError('baseline failed holdout')
    # Interleaved paired holdout measurements; reverse order each pair.
    btimes=[];wtimes=[]
    if win_ok:
        for i in range(9):
            for label,m in ([('base',baseline),('win',winner)] if i%2==0 else [('win',winner),('base',baseline)]):
                v=times(m.fn,t.holdout,t.repeats,1)[0];(btimes if label=='base' else wtimes).append(v)
    # Conservative threshold: >=5% faster in every measured pair, not a statistical guarantee.
    promoted=winner.name!=baseline.name and win_ok and all(w<=.95*b for b,w in zip(btimes,wtimes))
    bmed=statistics.median(btimes) if btimes else None;wmed=statistics.median(wtimes) if wtimes else None
    result=dict(task=t.name,train_cases=len(t.train),holdout_cases=len(t.holdout),candidates=rows,training_incumbents=trajectory,selected=winner.name,active=winner.name if promoted else baseline.name,promoted=promoted,holdout_pass=win_ok,holdout_base_ns=btimes,holdout_candidate_ns=wtimes,speedup=bmed/wmed if wmed else None,time_reduction_pct=100*(1-wmed/bmed) if wmed else None,capability_throughput_growth_pct=100*(bmed/wmed-1) if wmed else None,stop='finite candidate set exhausted',train_input_sha256=digest(t.train),holdout_input_sha256=digest(t.holdout),oracle_output_sha256=digest(hold_expected))
    events.append(result);return result

def file_hashes(p):return {str(x.relative_to(p)):hashlib.sha256(x.read_bytes()).hexdigest() for x in sorted(p.rglob('*')) if x.is_file() and '__pycache__' not in x.parts} if p else {}

class RecurrenceRegister:
    """Count actual externally submitted logical requests; internal benchmarking is not a request."""
    def __init__(self):self.counts=Counter();self.seen=set();self.eligible=set()
    def submit(self,task,request_id):
        if request_id in self.seen:return False
        self.seen.add(request_id);self.counts[task]+=1
        if self.counts[task]>=2 and task not in self.eligible:
            self.eligible.add(task);return True
        return False

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);ap.add_argument('--core',type=Path);ap.add_argument('--seed',type=int,default=20261219);args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=False);before=file_hashes(args.core);events=[]
    register=RecurrenceRegister()
    for t in tasks(args.seed):
        # Two separate demo workload requests trigger the optimizer, not the benchmark repetitions.
        request_a=(t.name,'request-A');request_b=(t.name,'request-B')
        t.methods[0].fn(t.train[0]);assert not register.submit(t.name,request_a)
        assert not register.submit(t.name,request_a)
        t.methods[0].fn(t.train[1]);assert register.submit(t.name,request_b)
        test(t,events)
        assert not register.submit(t.name,request_b)
    after=file_hashes(args.core);assert before==after
    # Permanent receipts, with a content chain excluding timing noise only from the separate identities of skills.
    chain='0'*64;ledger=[]
    for e in events:
        row={'previous':chain,'result':e};chain=digest(row);ledger.append({**row,'sha256':chain})
    report={'schema':'egor.optima.v0.1','seed':args.seed,'python':platform.python_version(),'tasks':events,'core_files_checked':len(before),'core_unchanged':before==after,'core_sha256_manifest':before,'ledger':ledger,'demo_logical_requests':dict(register.counts),'optimization_triggers':len(register.eligible),'rattle_required_growth_events':0,'accepted_skill_extensions':sum(e['promoted'] for e in events),'completed_sheds':0,'limitations':'Finite manually defined method families with generated flood configurations, test-only correctness, local latency measurements, no global maximum, no live integration, no arbitrary untrusted code execution.'}
    (args.out/'receipt.json').write_text(json.dumps(report,indent=2)+'\n');(args.out/'skills.json').write_text(json.dumps([{'task':e['task'],'active_method':e['active'],'grade':'FINITE_VERIFIED','configuration':e['selected'],'training_cases':e['train_cases'],'holdout_cases':e['holdout_cases'],'core_unchanged':True,'receipt_sha256':digest(e)} for e in events if e['promoted']],indent=2)+'\n')
    for e in events:print(e['task'], e['selected'], e['promoted'],round(e['speedup'],3) if e['speedup'] else None,round(e['time_reduction_pct'],3) if e['time_reduction_pct'] is not None else None,[(r['method'],r['train_pass'],round(r.get('train_median_ns',0))) for r in e['candidates']])
    print('Core files',len(before),'unchanged',before==after)
if __name__=='__main__':main()
