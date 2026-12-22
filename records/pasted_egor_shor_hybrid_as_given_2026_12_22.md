Pasted 2026-12-22 (the block below is pasted material, kept as given; the owner's own sentence in that message is not stored).
Checked in math/theorems/pasted_egor_shor_hybrid_audit_2026_12_22.py (the code is re-run there, with -I -B, from a fresh directory).
The owner's messages with it, and the screenshots they came with, are not stored.

---

#!/usr/bin/env python3
"""EGOR Shor Hybrid — RSL integration, 2026-12-20.
Standalone reference implementation, exact-order classical mock, small integer tests.
No network, quantum execution, or automatic edits of original sources.
"""
from __future__ import annotations
import argparse, hashlib, itertools, json, math, random, time
from collections import OrderedDict, Counter
from dataclasses import dataclass, asdict
from pathlib import Path

@dataclass
class Cost:
    order_calls: int = 0
    oracle_mult: int = 0
    post_mult: int = 0
    gcd_calls: int = 0
    remainder_tests: int = 0
    cached_skips: int = 0
    reuse_factors: int = 0
    peak_slots: int = 0
    def score(self, weight):
        # Explicit illustrative operation weights, not a hardware model.
        return weight*self.order_calls + self.post_mult + self.gcd_calls + self.remainder_tests

@dataclass(frozen=True)
class Policy:
    name: str
    orbit_cap: int = 0
    projection_cap: int = 0
    memory_slots: int = 128
    basic: bool = False
    lazy: bool = False
    ladder: bool = False
    pre_gcd: bool = False

POLICIES = (Policy('divisor'), Policy('witness8',8), Policy('reuse4',0,4),
            Policy('reuse16',0,16), Policy('combined',8,8), Policy('combined32',32,16),
            Policy('lazy',lazy=True), Policy('ladder',lazy=True,ladder=True),
            Policy('lazy_precheck',lazy=True,pre_gcd=True),
            Policy('lazy_combined',8,8,lazy=True,ladder=True),
            Policy('ladder_precheck',lazy=True,ladder=True,pre_gcd=True),
            Policy('full',8,8,lazy=True,ladder=True,pre_gcd=True))
BASIC = Policy('basic',basic=True)

def iter_prime_factors(r,c):
    d=2
    while d*d<=r:
        c.remainder_tests+=1
        if r%d==0:
            yield d
            while True:
                c.remainder_tests+=1
                if r%d: break
                r//=d
        d=3 if d==2 else d+2
    if r>1: yield r

def prime_factors(r,c):
    return list(iter_prime_factors(r,c))

def modpow(a,e,n,c):
    z=1
    while e:
        if e&1: z=z*a%n; c.post_mult+=1
        e>>=1
        if e: a=a*a%n; c.post_mult+=1
    return z

class PowerLadder:
    """Shared squares are exact for one (base, modulus), with multiplication accounting."""
    def __init__(self,a,n,c): self.squares=[a%n]; self.n=n; self.c=c
    def pow(self,e):
        z=1; k=0
        while e:
            while len(self.squares)<=k:
                self.squares.append(self.squares[-1]**2%self.n); self.c.post_mult+=1
            if e&1: z=z*self.squares[k]%self.n; self.c.post_mult+=1
            e>>=1; k+=1
        return z

def gcd(a,n,c):
    c.gcd_calls+=1; return math.gcd(a,n)

def proper(g,n): return 1<g<n

def mock_order(a,n,c):
    c.order_calls+=1
    x=1
    for r in range(1,n+1):
        c.oracle_mult+=1; x=x*a%n
        if x==1: return r
    raise ValueError('base must be a unit')

class Controller:
    def __init__(self,n,policy):
        self.n=n; self.policy=policy; self.c=Cost()
        # Exact residues and explicit witness exponents; no lossy-key authority.
        self.failed=OrderedDict() # residue -> (generator, exponent, order)
        self.projections=OrderedDict() # (prime, residue) -> (generator, exponent, order)
    def put(self,table,key,value):
        limit=self.policy.memory_slots
        if limit<=0: return
        table[key]=value; table.move_to_end(key)
        # Shared cap across both tables. Evict projections first for exact failure cache.
        while len(self.failed)+len(self.projections)>limit:
            target=self.projections if self.projections else self.failed
            target.popitem(last=False)
        self.c.peak_slots=max(self.c.peak_slots,len(self.failed)+len(self.projections))
    def run(self,stream):
        n,c,p=self.n,self.c,self.policy
        for a in stream:
            a%=n
            if a in (0,1): continue
            g=gcd(a,n,c)
            if proper(g,n): return g
            if g!=1: continue
            if a in self.failed:
                c.cached_skips+=1; continue
            if p.pre_gcd:
                g=gcd(a-1,n,c)
                if proper(g,n): return g
            r=mock_order(a,n,c)
            if p.basic:
                if r%2==0:
                    x=modpow(a,r//2,n,c)
                    for y in (x-1,x+1):
                        g=gcd(y,n,c)
                        if proper(g,n): return g
                self.put(self.failed,a,(a,1,r)); continue
            # Complete prime-divisor filter. Only mark failure after all probes.
            obs=[]
            ladder=PowerLadder(a,n,c) if p.ladder else None
            for ell in (iter_prime_factors(r,c) if p.lazy else prime_factors(r,c)):
                exponent=r//ell; x=ladder.pow(exponent) if ladder else modpow(a,exponent,n,c)
                g=gcd(x-1,n,c)
                if proper(g,n): return g
                if g!=1: raise ValueError('inexact order')
                obs.append((ell,x,exponent))
            # Failed probes are themselves reusable, certified subgroup members.
            self.put(self.failed,a,(a,1,r))
            if p.orbit_cap:
                for _,x,e in obs: self.put(self.failed,x,(a,e,r))
                if r<=p.orbit_cap:
                    x=1
                    for k in range(1,r):
                        x=x*a%n; c.post_mult+=1
                        self.put(self.failed,x,(a,k,r))
            if p.projection_cap:
                # Compare equal-prime-order observations across failed bases.
                # gcd(x-y,N) certifies a partial agreement, without inversion or a new order query.
                # Also test xy-1 (inverse alignment). No merged failed-group cache.
                for ell,x,e in obs:
                    if ell==2 and n%2==1: continue # failed order-two projection is -1 mod odd N
                    prior=[(y,w) for (q,y),w in reversed(self.projections.items()) if q==ell]
                    for y,w in prior[:p.projection_cap]:
                        g=gcd(x-y,n,c)
                        if proper(g,n): c.reuse_factors+=1; return g
                        c.post_mult+=1; g=gcd(x*y%n-1,n,c)
                        if proper(g,n): c.reuse_factors+=1; return g
                    self.put(self.projections,(ell,x),(a,e,r))
        return None

def valid(g,n): return g is not None and proper(g,n) and n%g==0

def run(n,stream,p):
    ctl=Controller(n,p); g=ctl.run(stream)
    assert g is None or valid(g,n), (n,g,p)
    return g,ctl.c

def primes(lo,hi):
    return [x for x in range(lo,hi+1) if x>1 and all(x%d for d in range(2,math.isqrt(x)+1))]

def fixtures(lo,hi,repeats,seed):
    rng=random.Random(seed); out=[]
    for p,q in itertools.combinations(primes(lo,hi),2):
        n=p*q
        units=[a for a in range(2,n) if math.gcd(a,n)==1]
        for _ in range(repeats):
            # Uniform unit prefix, then a full suffix; same stream for all strategies.
            stream=rng.sample(units,len(units))
            out.append((n,stream))
    return out

def structured_fixtures(lo,hi):
    """Synthetic orbit-rich streams; harness uses p,q only to construct cases.
    The controller receives N and a stream, never p,q or the labels.
    Deliberately not evidence of random base-selection gains.
    """
    out=[]
    for p,q in itertools.combinations(primes(lo,hi),2):
        n=p*q
        for ell in (3,5,7):
            if (p-1)%ell or (q-1)%ell: continue
            # CRT construct x with nontrivial order ell in both coordinates.
            rp=next(x for x in range(2,p) if pow(x,ell,p)==1)
            rq=next(x for x in range(2,q) if pow(x,ell,q)==1)
            crt=lambda x,y: x+p*((y-x)*pow(p,-1,q)%q)
            a=crt(rp,rq); b=crt(rp,pow(rq,2,q))
            # b agrees with a on one component only; all these bases have equal local orders.
            inv=pow(a,ell-1,n); fallback=crt(1,rq)
            assert len({a,inv,b,fallback})==4
            assert all(pow(x,ell,n)==1 and math.gcd(x-1,n)==1 for x in (a,inv,b))
            assert valid(math.gcd(fallback-1,n),n)
            out.append((n,[a,inv,b,fallback,crt(p-1,1)]))
    return out

def summarize(cases,policy):
    totals=Counter(); success=0; started=time.perf_counter_ns()
    for n,stream in cases:
        g,c=run(n,stream,policy); success+=valid(g,n)
        totals.update({k:v for k,v in asdict(c).items() if k!='peak_slots'})
        totals['peak_slots']=max(totals['peak_slots'],c.peak_slots)
    return {'policy':policy.name,'trials':len(cases),'success':success,**totals,
            'elapsed_ns':time.perf_counter_ns()-started}

def score(row,weight):
    return weight*row['order_calls']+row['post_mult']+row['gcd_calls']+row['remainder_tests']

def select(train,hold,weight,threshold=.01):
    base=train['divisor']; best=min(train.values(),key=lambda r: (r['success']!=base['success'],score(r,weight),r['policy']!='divisor',r['policy']))
    b=hold['divisor']; h=hold[best['policy']]
    # Fixed threshold and disjoint holdout. Correct factor certificates, not identical factor orientation.
    gain=1-score(h,weight)/score(b,weight)
    accepted=(best['policy']!='divisor' and best['success']==base['success']==base['trials']
              and h['success']==b['success']==b['trials'] and gain>=threshold)
    return {'weight_per_order_call':weight,'training_choice':best['policy'],
            'holdout_weighted_reduction':gain,'accepted_for_fixture_model':accepted,
            'active_policy':best['policy'] if accepted else 'divisor'}

def validate_order(n,a,r):
    """Independent exact-order certificate checker for an externally supplied period.
    Costs are separate from the benchmark, which uses an exact-order mock.
    """
    if n<2 or r<1 or math.gcd(n,a)!=1 or pow(a,r,n)!=1: return False
    return all(pow(a,r//ell,n)!=1 for ell in prime_factors(r,Cost()))

def observer_controls():
    # PR94: complete orbit label plus phase, not digit sum alone.
    signatures=set(); lossy=set(); orbit_labels=set()
    for x,y,z,t in itertools.product(range(9),repeat=4):
        I=tuple(v%9 for v in (2*y-3*x,2*z-5*x,2*t-7*x)); S=(x+y+z+t)%9
        xx=(sum(I)-2*S)%9
        assert (xx,*tuple(5*(v+k*xx)%9 for v,k in zip(I,(3,5,7))))==(x,y,z,t)
        signatures.add((I,S)); orbit_labels.add(I); lossy.add(S)
    assert len(signatures)==6561 and len(orbit_labels)==729
    # PR106: exact nine-state selector observer from the recovered ledger.
    outputs=[]; sig={3:6,6:9,9:3}
    def rot(s,k): return s[-k:]+s[:-k] if k else s
    for a in (3,6,9):
        b=sig[a]; cc=sig[b]
        for k in range(3):
            s=rot(f'{b}{cc}{b}',k)+rot(f'{b}{a}{cc}',k); outputs.append(s)
            assert sum(map(int,s))%9==3
    assert len(set(outputs))==9 and len({int(s)%37 for s in outputs})==9
    pair_counts=Counter(len({(s[i],s[j]) for s in outputs}) for i,j in itertools.combinations(range(6),2))
    assert pair_counts=={9:3,6:9,3:3}
    # Collision control: x^r=1 does not establish cyclic subgroup membership.
    assert pow(2045,3,2701)==1 and 2045 not in {1,137,2563}
    assert validate_order(2701,137,3) and not validate_order(2701,137,6)
    assert validate_order(217,2,15) and not validate_order(217,2,30)
    assert not validate_order(217,7,15)
    register_candidates=[]
    for v in itertools.permutations(range(1,10)):
        if (sum(v[:3]),sum(v[3:6]),sum(v[6:]))!=(13,14,18): continue
        if (sum(v[::3]),sum(v[1::3]),sum(v[2::3]))!=(6,15,24): continue
        register_candidates.append(v)
    assert len(register_candidates)==3
    target=(1,5,7,2,4,8,3,6,9)
    assert [v for v in register_candidates if v[4]%2==0]==[target]
    assert [v for v in register_candidates if v[1]%2==1]==[target]
    return {'PR106_register_permutations':math.factorial(9),'PR106_exact_margin_candidates':len(register_candidates),'PR94_states':len(signatures),'PR94_orbits':len(orbit_labels),'PR94_sum_keys':len(lossy),
            'PR106_states':len(outputs),'PR106_pair_signature_histogram':dict(pair_counts),
            'false_membership_control':'passed','use':'lossless observer discipline; no digit-based Shor ranking'}

def regressions():
    # Exhaustive small-domain postprocessing comparison with independent local orders.
    checked=0
    for p,q in itertools.combinations(primes(3,31),2):
        n=p*q
        for a in range(2,n):
            if math.gcd(a,n)!=1: continue
            def local(m): return next(k for k in range(1,m) if pow(a,k,m)==1)
            expected=local(p)!=local(q)
            for policy in (POLICIES[0],*POLICIES[6:]):
                g,c=run(n,[a],policy); assert bool(g)==expected,(n,a,policy); checked+=1
    # Demonstrate the original failed-subgroup and product-reuse cases.
    cases=[(2701,[137,2563,2],'structured_skip'),(2701,[137,1395,2],'structured_reuse'),(217,[2],'odd_order')]
    results={}
    for n,stream,label in cases:
        results[label]={}
        for pol in (BASIC,*POLICIES):
            g,c=run(n,stream,pol); results[label][pol.name]={'factor':g,**asdict(c)}
    assert results['structured_skip']['witness8']['order_calls']==2
    assert results['structured_reuse']['reuse4']['order_calls']==2
    assert results['odd_order']['divisor']['factor'] in (7,31)
    ladder_checks=0
    for n in range(2,65):
        for a in range(n):
            ladder=PowerLadder(a,n,Cost())
            for e in (0,1,2,3,7,16,19,37,73,333):
                assert ladder.pow(e)==pow(a,e,n); ladder_checks+=1
    return {'local_order_checks':checked,'ladder_checks':ladder_checks,'controls':results,'observers':observer_controls()}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--out',default='results.json'); ap.add_argument('--repeats',type=int,default=16)
    args=ap.parse_args(); assert args.repeats>0
    reg=regressions()
    # Disjoint primes AND independent seeds. No evaluation feedback to training choices.
    train=fixtures(13,53,args.repeats,10694); hold=fixtures(59,97,args.repeats,157248369)
    # Randomize policy execution order to avoid a fixed order timing bias.
    order=list((BASIC,*POLICIES)); random.Random(94).shuffle(order)
    tr={p.name:summarize(train,p) for p in order}
    ho={p.name:summarize(hold,p) for p in reversed(order)}
    st=structured_fixtures(13,53); sh=structured_fixtures(59,97)
    sr={p.name:summarize(st,p) for p in order}; so={p.name:summarize(sh,p) for p in reversed(order)}
    for row in list(tr.values())+list(ho.values())+list(sr.values())+list(so.values()): assert row['success']==row['trials'],row
    report={'classification':'EXECUTED_CLASSICAL_EXACT_ORDER_MOCK', 'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'training_seed':10694,'holdout_seed':157248369,'repeats':args.repeats,
            'regressions':reg,'training':tr,'holdout':ho,'structured_training':sr,'structured_holdout':so,
            'structured_selection':[select({k:v for k,v in sr.items() if k!='basic'},so,w) for w in (10,100,1000,10000)],
            'selection':[select({k:v for k,v in tr.items() if k!='basic'},ho,w) for w in (10,100,1000,10000)],
            'cost_model':'order weight * calls + post modular multiplications + gcd calls + trial division remainder tests; mock oracle multiplications and time reported separately; not calibrated to hardware',
            'limitations':['finite toy semiprimes','no quantum circuit','bounded cache by entries, not bytes; ladder memory is O(log r) additional residues','no superiority claim versus modern Shor postprocessing','no model-training experiment']}
    Path(args.out).write_text(json.dumps(report,indent=2)+'\n'); print(json.dumps({'local_order_checks':reg['local_order_checks'],'training':tr,'holdout':ho,'structured_training':sr,'structured_holdout':so,
            'structured_selection':[select({k:v for k,v in sr.items() if k!='basic'},so,w) for w in (10,100,1000,10000)],'selection':report['selection']},indent=2))
if __name__=='__main__':main()
