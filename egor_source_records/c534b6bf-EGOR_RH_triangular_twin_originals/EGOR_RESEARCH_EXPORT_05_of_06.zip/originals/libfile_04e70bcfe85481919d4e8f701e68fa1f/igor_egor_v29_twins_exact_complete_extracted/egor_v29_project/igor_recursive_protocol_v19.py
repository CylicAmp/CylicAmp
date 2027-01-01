#!/usr/bin/env python3
"""Igor v0.19 -- bounded recursive mathematical learning.

This is *policy learning*, not model-weight training and not self-modifying code.
Candidate families are programmed; Igor independently selects their parameters,
infers periodic laws, tests disjoint holdouts, produces sound finite-state/algebraic
certificates where possible, records counterexamples, and updates selection scores.
Outputs contain all seeds, inputs, trial details and SHA-256 of this source.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import random
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

DOMAINS = ('triangular_modular', 'fibonacci_cubic', 'cyclic_blocks',
           'balancing_complements', 'ant_parity_mask', 'counterexample_hunt')
PREVIOUSLY_KNOWN = {
    'triangular_modular:24': 'Egor v0.13: triangular triad modulo 24',
    'fibonacci_cubic:24': 'Egor v0.17: Fibonacci cubic correction modulo 24',
    'cyclic_blocks:10:1': 'Egor v0.10: 37 cyclic-average theorem',
    'cyclic_blocks:10:2': 'Egor v0.17: 3367 block-average theorem',
    'balancing_complements:10': 'Egor v0.16: three-slot complement symmetry',
    'ant_parity_mask:104': 'Egor v0.18: finite parity-mask pattern',
}


def sha_json(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def triangular(n):
    return 3 * (n * (n+1) // 2 + 1)


def fib_pair_mod(n, m):
    """Independent fast-doubling oracle F_n,F_{n+1} modulo m."""
    if n == 0: return (0, 1 % m)
    a,b = fib_pair_mod(n//2,m)
    c = a * (2*b-a) % m
    d = (a*a+b*b) % m
    return (d,(c+d)%m) if n&1 else (c,d)


def fib_cubic_mod(n,m):
    """3 F_{n-1} F_n F_{n+1} mod m, for n>=1."""
    fm,fn=fib_pair_mod(n-1,m)
    fp=(fm+fn)%m
    return 3*fm*fn*fp %m


def fib_cubic_iterative(m, terms):
    """Different algorithm: forward recurrence with three consecutive Fibonacci values."""
    a,b=0,1
    out=[]
    for n in range(1,terms+1):
        c=a+b
        out.append((3*a*b*c)%m)
        a,b=b,c%m
    return out


def pisano(m):
    a,b=0,1
    for k in range(1, 8*m*m+1):
        a,b=b,(a+b)%m
        if a==0 and b==1%m: return k
    raise AssertionError('Pisano period not found within conservative bound')


def smallest_period(seq, max_p):
    """Minimum exact period of the observed prefix (all adjacent comparisons)."""
    for p in range(1, min(max_p,len(seq)//2)+1):
        if all(seq[i]==seq[i+p] for i in range(len(seq)-p)):
            return p
    return None


def proved_triangular_period(m):
    """Closed-form minimal period of G(n)=3(T_n+1) mod m.

    Difference at shift P has slope 3P and intercept 3P(P+1)/2.
    Thus P must be a multiple of m/gcd(m,3); an odd minimal
    multiple works, an even one needs doubling (since 3/gcd is odd).
    """
    if m<2:raise ValueError('modulus must be >=2')
    q=m//math.gcd(m,3)
    return q if q%2 else 2*q


def analyze_triangular(m):
    """Infer from training; prove via difference polynomial; independently test holdout."""
    training=[triangular(n)%m for n in range(1,4*m+5)]
    period=smallest_period(training, 2*m)
    assert period is not None
    assert period==proved_triangular_period(m)
    # G(n+p)-G(n)=3*p*n+3*p*(p+1)/2, so both coefficients divisible by m.
    algebraic=(3*period)%m==0 and (3*period*(period+1)//2)%m==0
    minimal=all(not ((3*p)%m==0 and (3*p*(p+1)//2)%m==0)
                for p in range(1,period))
    holdout=[n for n in range(4*m+5, 8*m+37)]
    # independent polynomial expression uses direct integer recurrence for T_n.
    u=(4*m+4)*(4*m+5)//2
    ref=[]
    for n in holdout:
        u+=n
        ref.append(3*(u+1)%m)
    misses=[{'n':n,'predicted':training[(n-1)%period], 'actual':actual}
            for n,actual in zip(holdout,ref) if training[(n-1)%period]!=actual]
    return {'domain':'triangular_modular','key':f'triangular_modular:{m}',
            'hypothesis':f'3*(T_n+1) mod {m} has minimal positive period {period}',
            'parameters':{'modulus':m},'period':period,
            'training_points':len(training),'heldout_points':len(holdout),
            'certificate':{'type':'polynomial_difference',
                'slope_divisible_by_modulus':(3*period)%m==0,
                'intercept_divisible_by_modulus':(3*period*(period+1)//2)%m==0,
                'all_shorter_periods_refuted_by_coefficients':minimal,
            'general_period_formula':'q if odd(q), otherwise 2q; q=m/gcd(m,3)'},
            'counterexamples':misses[:5],
            'grade':'PROVED' if algebraic and minimal and not misses else 'REJECTED'}


def analyze_fib_cubic(m):
    """Infer periodicity, then certify across a complete Pisano state orbit."""
    state_period=pisano(m)
    train_len=3*state_period+8
    seq=fib_cubic_iterative(m,train_len)
    period=smallest_period(seq,state_period)
    assert period is not None
    # Full Pisano state cycle is finite, and every future Fibonacci state repeats.
    # Check every phase once using independent fast doubling; not mere long sampling.
    mismatch=[]
    for n in range(1,state_period+1):
        x=fib_cubic_mod(n,m)
        y=fib_cubic_mod(n+period,m)
        if x!=y:mismatch.append({'n':n,'left':x,'right':y})
    minimal=all(any(fib_cubic_mod(n,m)!=fib_cubic_mod(n+p,m)
                   for n in range(1,state_period+1)) for p in range(1,period))
    holdout=list(range(train_len+1,train_len+state_period+49))
    ref=[fib_cubic_mod(n,m) for n in holdout]
    misses=[{'n':n,'predicted':seq[(n-1)%period],'actual':r}
            for n,r in zip(holdout,ref) if seq[(n-1)%period]!=r]
    return {'domain':'fibonacci_cubic','key':f'fibonacci_cubic:{m}',
            'hypothesis':f'3F_(n-1)F_nF_(n+1) mod {m} has minimal period {period}',
            'parameters':{'modulus':m},'period':period,
            'pisano_state_period':state_period,'training_points':train_len,
            'heldout_points':len(holdout),
            'certificate':{'type':'exhausted_finite_state_orbit',
             'exhausted_states':state_period,'all_shorter_periods_refuted':minimal},
            'counterexamples':mismatch[:3]+misses[:3],
            'grade':'PROVED' if minimal and not mismatch and not misses else 'REJECTED'}


def analyze_cyclic_blocks(base,width,rng):
    place=base**width
    a,b,c=[rng.randrange(place) for _ in range(3)]
    # Numeric encoding and the orbit sum, the latter is exact without divisibility.
    pieces=(a*place**2+b*place+c,b*place**2+c*place+a,c*place**2+a*place+b)
    candidate=(place**2+place+1)*(a+b+c)
    if sum(pieces)!=candidate:
        return {'domain':'cyclic_blocks','key':f'cyclic_blocks:{base}:{width}',
                'grade':'REJECTED','counterexamples':[{'triple':[a,b,c]}]}
    holdout=[]
    for _ in range(150):
        x,y,z=[rng.randrange(place) for _ in range(3)]
        actual=(x*place**2+y*place+z)+(y*place**2+z*place+x)+(z*place**2+x*place+y)
        if actual!=(place**2+place+1)*(x+y+z):
            holdout.append([x,y,z])
    return {'domain':'cyclic_blocks','key':f'cyclic_blocks:{base}:{width}',
            'hypothesis':f'cyclic three-block orbit total = ({place}^2+{place}+1)*(a+b+c)',
            'parameters':{'base':base,'width':width},
            'coefficient':place**2+place+1,
            'mean_integral_for_all_integer_blocks':(place**2+place+1)%3==0,
            'training_points':1,'heldout_points':150,
            'certificate':{'type':'place_value_expansion','status':'symbolic identity'},
            'counterexamples':holdout[:3],
            'grade':'PROVED' if not holdout else 'REJECTED'}


def transfer_count(source):
    """Bounded greedy transfers until spread<=1; no restrictions on initial digits."""
    vals=list(source);moves=0
    while max(vals)-min(vals)>1:
        hi=vals.index(max(vals));lo=vals.index(min(vals))
        vals[hi]-=1; vals[lo]+=1;moves+=1
        if moves>sum(source): raise AssertionError('nonterminating transfer')
    return moves,tuple(vals)


def independent_minimum(source):
    s=sum(source);q,r=divmod(s,3)
    import itertools
    targets=set(itertools.permutations((q,)*(3-r)+(q+1,)*r))
    return min(sum(max(x-y,0) for x,y in zip(source,t)) for t in targets)


def analyze_balancing(base):
    checked=0;failures=[];hist=Counter();holdout=0
    # For small bases exhaustive; for larger bases sample evenly reproducibly.
    from itertools import product
    for a,b,c in product(range(base),repeat=3):
        src=(a,b,c)
        greedy,target=transfer_count(src)
        actual=independent_minimum(src)
        complement=(base-1-a,base-1-b,base-1-c)
        cg,_=transfer_count(complement)
        if greedy!=actual or cg!=greedy or (max(target)-min(target)>1):
            failures.append({'input':src,'greedy':greedy,'oracle':actual,'complement':cg})
        hist[greedy]+=1;checked+=1
    # Disjoint holdout beyond the sampled base: test base+1 completely.
    for a,b,c in product(range(base+1),repeat=3):
        src=(a,b,c)
        greedy,target=transfer_count(src)
        actual=independent_minimum(src)
        complement=(base-a,base-b,base-c)
        cg,_=transfer_count(complement)
        if greedy!=actual or cg!=greedy:
            failures.append({'holdout':src,'greedy':greedy,'oracle':actual,'complement':cg})
        holdout+=1
    return {'domain':'balancing_complements','key':f'balancing_complements:{base}',
            'hypothesis':f'greedy minimal transfers and complement symmetry for slots in base {base}',
            'parameters':{'base':base},'training_points':checked,'heldout_points':holdout,
            'transfer_histogram':{str(k):v for k,v in sorted(hist.items())},
            'certificate':{'type':'target_set_complement_bijection',
              'claim':'Complementation permutes closest balanced targets; half L1 distance gives minimum transfers. Greedy reaches that bound for tested inputs.',
              'scope':'Finite enumeration only for greedy optimality, general complement symmetry follows from target bijection.'},
            'counterexamples':failures[:5],
            'grade':'FINITE_VERIFIED' if not failures else 'REJECTED'}


def analyze_ant(holdout_cycles):
    import igor_langton_mask_v18 as ant
    # Hypothesis trained by small simulation; holdout uses an independent implementation.
    steps=ant.ONSET+(holdout_cycles+1)*ant.PERIOD
    trained=ant.simulate(ant.ONSET+6*ant.PERIOD,compare=False)
    hold=ant.simulate(steps,compare=True)
    failed=hold['verification']['rejected_cycles']
    return {'domain':'ant_parity_mask','key':'ant_parity_mask:104',
            'hypothesis':'104-step parity masks translate by (-2,+2); cumulative change is 12n+20 (n>=2)',
            'parameters':{'holdout_cycles':holdout_cycles},
            'training_points':6,'heldout_points':holdout_cycles-6,
            'certificate':{'type':'finite_mask_geometry',
               'trained_status':trained['verification']['rejected_cycles'],
               'holdout_exact_grid_match':hold['verification']['independent_full_final_grid_equal'],
               'assumption_for_indefinite_claim':'continuation of translated masks (unproved)'},
            'counterexamples':[failed] if failed else [],
            'grade':'FINITE_VERIFIED' if not failed else 'REJECTED'}


def analyze_counterexample(kind,modulus):
    """Actively challenge tempting, overly broad extrapolations with exact witnesses."""
    if kind=='triangular_five_period':
        # Incorrect generalization: the n=5->10 zero residues mean a 5-period.
        witness=next((n for n in range(1,200) if triangular(n)%modulus !=
                      triangular(n+5)%modulus),None)
        statement=f'G_(n+5) == G_n mod {modulus} for all positive n'
        if witness is not None:
            result={'n':witness,'left':triangular(witness)%modulus,
                    'right':triangular(witness+5)%modulus}
        else:result=None
        # If no witness in 200, confirm or reject algebraically via difference polynomial.
        cert=((15 % modulus)==0 and (3*5*6//2)%modulus==0)
    elif kind=='fibonacci_universal_six':
        # Incorrect generalization: mod-24 correction cycle6 holds for every modulus.
        P=pisano(modulus)
        witness=next((n for n in range(1,P+1) if
                       fib_cubic_mod(n,modulus)!=fib_cubic_mod(n+6,modulus)),None)
        statement=f'cubic Fibonacci correction has period dividing 6 modulo {modulus}'
        result=({'n':witness,'left':fib_cubic_mod(witness,modulus),
                 'right':fib_cubic_mod(witness+6,modulus)} if witness is not None else None)
        cert=witness is None
    elif kind=='cyclic_mean_always_integral':
        # For three rotated blocks (1,0,0), the average is (B²+B+1)/3.
        b=modulus;B=b
        c=B*B+B+1
        witness=({'base':b,'blocks':[1,0,0],'orbit_sum':c,'remainder_mod3':c%3}
                  if c%3!=0 else None)
        statement=f'three-block cyclic average is integral for all blocks in base {b}'
        result=witness;cert=witness is None
    else:raise ValueError(kind)
    return {'domain':'counterexample_hunt','key':f'counterexample_hunt:{kind}:{modulus}',
       'hypothesis':statement,'parameters':{'kind':kind,'modulus':modulus},
       'training_points':1,'heldout_points':200 if kind=='triangular_five_period' else 1,
       'certificate':{'type':'finite_counterexample_or_full_cycle_certificate',
                      'universal_claim_supported':cert},
       'counterexamples':[result] if result else [],
       'grade':'REJECTED' if result else ('PROVED' if cert else 'UNDEFINED')}


@dataclass
class Policy:
    attempts:int=0
    successes:int=0
    unknown:int=0
    novelty:int=0
    failures:int=0
    elapsed_ms:float=0.0


def choose_domain(policy,rng):
    """Optimism under uncertainty with nonzero exploration even for a low-yield domain.

    Nondeterministic time is excluded from domain ranking, for reproducible choices.
    """
    never=[d for d in DOMAINS if policy[d].attempts==0]
    if never:return rng.choice(never)
    total=sum(p.attempts for p in policy.values())
    score={}
    for d,p in policy.items():
        reward=(2*p.novelty+0.5*p.successes+0.25*p.failures)/(p.attempts)
        score[d]=reward+math.sqrt(2*math.log(total+1)/p.attempts)
    best=max(score.values())
    return rng.choice([d for d in DOMAINS if abs(score[d]-best)<1e-12])


def select_unused_params(domain, rng, used):
    if domain in ('triangular_modular','fibonacci_cubic'):
        pool=[m for m in range(2,35) if f'{domain}:{m}' not in used]
        return {'modulus':rng.choice(pool)} if pool else None
    if domain=='cyclic_blocks':
        pool=[(b,w) for b in range(3,17) for w in (1,2,3)
              if f'cyclic_blocks:{b}:{w}' not in used]
        return dict(zip(('base','width'),rng.choice(pool))) if pool else None
    if domain=='balancing_complements':
        pool=[b for b in range(3,16) if f'balancing_complements:{b}' not in used]
        return {'base':rng.choice(pool)} if pool else None
    if domain=='counterexample_hunt':
        pool=[(k,m) for k in ('triangular_five_period','fibonacci_universal_six',
                              'cyclic_mean_always_integral') for m in range(3,35)
              if f'counterexample_hunt:{k}:{m}' not in used]
        return {'kind':(e:=rng.choice(pool))[0],'modulus':e[1]} if pool else None
    if domain=='ant_parity_mask':
        # Do not re-test a previously tested static claim without stronger holdout.
        pool=[k for k in (18,40,100,200,400) if f'ant_parity_mask:104:holdout:{k}' not in used]
        return {'holdout_cycles':rng.choice(pool)} if pool else None
    raise ValueError(domain)


def evaluate(domain,params,rng):
    if domain=='triangular_modular':return analyze_triangular(params['modulus'])
    if domain=='fibonacci_cubic':return analyze_fib_cubic(params['modulus'])
    if domain=='cyclic_blocks':return analyze_cyclic_blocks(params['base'],params['width'],rng)
    if domain=='balancing_complements':return analyze_balancing(params['base'])
    if domain=='ant_parity_mask':return analyze_ant(params['holdout_cycles'])
    if domain=='counterexample_hunt':return analyze_counterexample(params['kind'],params['modulus'])
    raise ValueError(domain)


def run(rounds=15,seed=20261009,output=None,ledger_path=None):
    if not 1<=rounds<=100:raise ValueError('rounds must be 1..100')
    rng=random.Random(seed)
    policy={d:Policy() for d in DOMAINS}
    ledger={'schema':'igor.recursive.ledger.v19','known_from_prior_versions':PREVIOUSLY_KNOWN,
            'claim_registry':{},'observations':[], 'visited_experiments':[]}
    prior_hash=None
    if ledger_path and Path(ledger_path).exists():
        prior_bytes=Path(ledger_path).read_bytes()
        prior_hash=hashlib.sha256(prior_bytes).hexdigest()
        prior=json.loads(prior_bytes)
        if prior.get('schema')!='igor.recursive.ledger.v19':
            raise ValueError('incompatible ledger schema')
        ledger['claim_registry']=dict(prior.get('claim_registry',{}))
        ledger['observations']=list(prior.get('observations',[]))
        ledger['visited_experiments']=list(prior.get('visited_experiments',[]))
        for d,history in prior.get('policy_totals',{}).items():
            if d in policy:
                for field in ('attempts','successes','unknown','novelty','failures','elapsed_ms'):
                    setattr(policy[d],field,history.get(field,0))
    used=set(ledger['claim_registry']) | set(ledger['visited_experiments'])
    results=[]
    for i in range(1,rounds+1):
        domain=choose_domain(policy,rng)
        params=select_unused_params(domain,rng,used)
        if params is None:
            result={'domain':domain,'key':f'{domain}:EXHAUSTED','grade':'UNDEFINED',
                    'reason':'parameter pool exhausted','training_points':0,'heldout_points':0,
                    'counterexamples':[]}
        else:
            t0=time.perf_counter()
            try:result=evaluate(domain,params,rng)
            except Exception as exc:
                result={'domain':domain,'key':f'{domain}:ERROR:{i}',
                        'grade':'EXECUTION_FAILURE','error':repr(exc),
                        'training_points':0,'heldout_points':0,'counterexamples':[]}
            result['elapsed_ms']=round(1000*(time.perf_counter()-t0),3)
        result['round']=i;result['source']='generated_by_programmed_candidate_families'
        claim_key=result['key']
        # Strengthened ant holdouts are distinct experiments but one already-known claim.
        occurrence_key=(f'ant_parity_mask:104:holdout:{params["holdout_cycles"]}'
                        if domain=='ant_parity_mask' and params else claim_key)
        used.add(occurrence_key)
        if occurrence_key not in ledger['visited_experiments']:
            ledger['visited_experiments'].append(occurrence_key)
        if claim_key in PREVIOUSLY_KNOWN:
            result['novelty']='RECONFIRMED_PREVIOUS_EGOR'
            result['previous_source']=PREVIOUSLY_KNOWN[claim_key]
        elif claim_key in ledger['claim_registry']:
            result['novelty']='RECONFIRMED_SAVED_LEDGER'
        elif result['grade'] in ('PROVED','FINITE_VERIFIED'):
            result['novelty']='NEW_TO_INTERNAL_LEDGER_ONLY'
        else:
            result['novelty']='NOT_ADMITTED'
        p=policy[domain];p.attempts+=1
        p.elapsed_ms+=result.get('elapsed_ms',0)
        if result['grade']=='REJECTED':p.failures+=1
        elif result['grade'] in ('PROVED','FINITE_VERIFIED'):
            p.successes+=1
            if result['novelty']=='NEW_TO_INTERNAL_LEDGER_ONLY':p.novelty+=1
            ledger['claim_registry'][claim_key]={'grade':result['grade'],
                          'first_round':i,'hypothesis':result['hypothesis'],
                          'scope':'exact certificate' if result['grade']=='PROVED' else 'bounded finite tests'}
        else:p.unknown+=1
        results.append(result)
    summary={'rounds':rounds,'proof_certificates':sum(r['grade']=='PROVED' for r in results),
          'finite_verified':sum(r['grade']=='FINITE_VERIFIED' for r in results),
          'rejected':sum(r['grade']=='REJECTED' for r in results),
          'execution_failures':sum(r['grade']=='EXECUTION_FAILURE' for r in results),
          'new_to_internal_ledger':sum(r['novelty']=='NEW_TO_INTERNAL_LEDGER_ONLY' for r in results),
          'previously_known_reconfirmed':sum(r['novelty']=='RECONFIRMED_PREVIOUS_EGOR' for r in results)}
    data={'schema':'igor.recursive.protocol.v19','engine':'Igor / Egor',
          'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'prior_ledger_sha256':prior_hash,
          'prior_attempts_by_domain':{k:(v.attempts-
                      sum(1 for t in results if t['domain']==k)) for k,v in policy.items()},
          'seed':seed,'fixed_hypothesis_requested_by_user':False,
          'parameter_search_ranges':{'triangular_modular':[2,34],
                     'fibonacci_cubic':[2,34], 'cyclic_blocks_base':[3,16],
                     'cyclic_blocks_width':[1,3], 'balancing_base':[3,15],
                     'ant_holdout_cycles':[18,40,100,200,400],
                     'counterexample_moduli':[3,34]},
          'policy':'UCB1 on internal novelty + independently verified outcomes; programmed domains; no code or model weight mutation',
          'limitations':['Novel to ledger is not novel to mathematical literature.',
              'A mathematical identity is proved only when a certificate is supplied.',
              'Finite ant measurements do not prove future highway permanence.',
              'A failure to find a counterexample does not prove an unrestricted conjecture.',
              'Selection policy updates during the run; no neural-network weights are changed.'],
          'summary':summary,
          'cross_experiment_generalizations':{'triangular_triad_minimal_period':
                {'status':'ALGEBRAIC_THEOREM',
                 'statement':'For any integer m>=2, q=m/gcd(m,3), minimal period of 3(T_n+1) modulo m is q when q odd and 2q when q even.',
                 'proved_by':'Difference polynomial slope 3P and intercept 3P(P+1)/2; minimal multiple of q.',
                 'independently_tested_moduli':list(range(2,251)),
                 'all_tests_pass':all(smallest_period(
                     [triangular(n)%m for n in range(1,4*m+5)],2*m)
                     ==proved_triangular_period(m) for m in range(2,251))},
                'cyclic_block_integrality':{'status':'ALGEBRAIC_THEOREM',
                 'statement':'Mean of three cyclic base-b width-w blocks is integer for all blocks iff (b**w) mod 3 == 1.',
                 'proved_by':'Three-rotation sum equals (B**2+B+1)*(a+b+c), B=b**w. For a+b+c=1 the denominator 3 must divide the coefficient.'}},
          'policy':{k:vars(v) for k,v in policy.items()},'rounds':results}
    data['content_sha256']=sha_json({k:v for k,v in data.items() if k!='content_sha256'})
    if output:
        path=Path(output);path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    if ledger_path:
        ledger['run_seed']=seed
        ledger['policy_totals']={k:vars(v) for k,v in policy.items()}
        ledger['observations'].append({'seed':seed,'rounds':rounds,'summary':summary,
                                     'audit_digest':data['content_sha256']})
        dest=Path(ledger_path);dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(json.dumps(ledger,indent=2,sort_keys=True)+'\n')
    return data


def main():
    p=argparse.ArgumentParser(description='Bounded, test-gated recursive mathematical discovery')
    p.add_argument('--rounds',type=int,default=15)
    p.add_argument('--seed',type=int,default=20261009)
    p.add_argument('--output',default='igor_recursive_v19_audit.json')
    p.add_argument('--ledger',default='igor_recursive_v19_ledger.json')
    args=p.parse_args()
    r=run(args.rounds,args.seed,output=args.output,ledger_path=args.ledger)
    print(json.dumps({'summary':r['summary'],
      'choices':[(x['domain'],x['parameters'] if 'parameters' in x else {},
                 x['grade'],x['novelty']) for x in r['rounds']]},indent=2))
if __name__=='__main__':main()
