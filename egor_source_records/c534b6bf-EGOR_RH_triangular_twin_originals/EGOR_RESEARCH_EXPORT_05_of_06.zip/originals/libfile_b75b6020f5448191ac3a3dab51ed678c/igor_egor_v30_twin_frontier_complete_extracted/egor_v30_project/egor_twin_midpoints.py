#!/usr/bin/env python3
"""Egor v0.3: deterministic twin-prime midpoint / 6k / CRT-wheel audit.

Proof scope:
- EXACT modular constraints for genuine twin primes.
- FINITE_VERIFIED first-99 table via trial division independent of old sieve.
- PRIME-INFINITUDE remains UNPROVED.

This code treats the user-supplied centers as audit input, never as a primality oracle.
"""
from __future__ import annotations
import argparse, csv, hashlib, json
from collections import Counter
from datetime import datetime, timezone
from math import isqrt, prod
from pathlib import Path

SCHEMA='egor.twin_midpoints.v0.3'


def prime(n: int) -> bool:
    if n < 2: return False
    if n % 2 == 0: return n == 2
    for d in range(3,isqrt(n)+1,2):
        if n % d == 0: return False
    return True


def first_twins(count: int) -> list[tuple[int,int]]:
    if count < 1: raise ValueError('count must be positive')
    result=[]; p=3
    while len(result)<count:
        if prime(p) and prime(p+2): result.append((p,p+2))
        p += 2
    return result


def digital_root(n:int)->int:
    if n<1: raise ValueError('positive integer expected')
    return 1+(n-1)%9


def local_k(prime_q:int)->dict:
    if prime_q<5 or not prime(prime_q):
        raise ValueError('local prime q must be >=5')
    inv=pow(6,-1,prime_q)
    forbidden=sorted({inv%prime_q,(-inv)%prime_q})
    allowed=[j for j in range(prime_q) if j not in forbidden]
    assert len(allowed)==prime_q-2
    for j in forbidden:
        assert (6*j-1)%prime_q==0 or (6*j+1)%prime_q==0
    return {'q':prime_q,'inverse_6':inv,'forbidden_k_residues':forbidden,
            'allowed_k_residues':allowed, 'allowed_count':len(allowed),
            'density_num':prime_q-2,'density_den':prime_q}


def wheel(qs:tuple[int,...])->dict:
    if len(set(qs))!=len(qs) or any(q<5 or not prime(q) for q in qs):
        raise ValueError('distinct primes >=5 required')
    mod=prod(qs)
    valid=[k for k in range(mod) if all((6*k-1)%q and (6*k+1)%q for q in qs)]
    expected=prod(q-2 for q in qs)
    assert len(valid)==expected,(len(valid),expected)
    return {'filter_primes':list(qs),'k_period':mod,'allowed_residues_count':len(valid),
            'forbidden_residues_count':mod-len(valid), 'density_fraction':f'{len(valid)}/{mod}',
            'allowed_residues_sample':valid[:40], 'first_20_positive_k':valid[:20] if valid[0]>0 else valid[1:21]}


def read_user_csv(path:Path)->list[tuple[int,int,int,int]]:
    with path.open(newline='',encoding='utf-8') as fh:
        rows=list(csv.DictReader(fh))
    for expected,col in [('index','index'),('p','p'),('middle','middle'),('q','q')]:
        if not rows or col not in rows[0]:
            raise ValueError('missing '+expected)
    return [(int(r['index']),int(r['p']),int(r['middle']),int(r['q'])) for r in rows]


def audit(user_rows:list[tuple[int,int,int,int]])->dict:
    expected=first_twins(len(user_rows))
    rec=[]
    for i,(idx,p,m,q) in enumerate(user_rows):
        if idx!=i+1:raise AssertionError(f'index mismatch at {i+1}: {idx}')
        if (p,q)!=expected[i]:raise AssertionError(f'twin mismatch at row {idx}: provided {(p,q)} != recomputed {expected[i]}')
        if m!=p+1 or m!=q-1:raise AssertionError(f'midpoint mismatch at row {idx}')
        quotient,remainder=divmod(m,3)
        if idx!=1 and (remainder!=0 or m%6!=0 or quotient%2!=0):
            raise AssertionError('violates 6k midpoint theorem')
        k=m//6 if m%6==0 else None
        rec.append({'index':idx,'primes':[p,q],'middle':m,
                    'groups_of_3':quotient,'leftover_mod_3':remainder,
                    'groups_of_3_even':quotient%2==0,
                    'groups_of_6':k,'middle_mod_6':m%6,
                    'middle_root':digital_root(m),
                    'prime_product':p*q, 'product_digital_root':digital_root(p*q),
                    'endpoint_sum':p+q, 'endpoint_sum_digital_root':digital_root(p+q),
                    'endpoint_roots':[digital_root(p),digital_root(q)],
                    'k_mod_3':None if k is None else k%3,
                    'k_mod_5':None if k is None else k%5,
                    'product_mod_36':p*q%36})
    assert len(rec)>=2
    rest=rec[1:]
    adjacency=[]
    for prev,next_ in zip(rec,rec[1:]):
        if next_['middle']-prev['middle']==6:
            quadruplet=[prev['primes'][0],prev['primes'][1],next_['primes'][0],next_['primes'][1]]
            assert all(prime(x) for x in quadruplet)
            adjacency.append({'first_pair_index':prev['index'],'midpoints':[prev['middle'],next_['middle']],
                              'quadruplet':quadruplet, 'first_k_mod_5':None if prev['groups_of_6'] is None else prev['groups_of_6']%5})
    for adjacent in adjacency:
        assert adjacent['first_k_mod_5']==2 or adjacent['quadruplet'][0]==5
    counter_k5=Counter(r['k_mod_5'] for r in rest)
    counter_k3=Counter(r['k_mod_3'] for r in rest)
    assert set(counter_k5).issubset({0,1,2,3}) and counter_k5.get(1,0)==1
    assert rest[0]['middle']==6 and rec[0]['middle']==4
    assert all(row['product_digital_root']==8 for row in rest)
    return {
      'schema':SCHEMA,
      'records':rec,
      'counts':{
        'rows':len(rec), 'special_midpoint_4':sum(r['middle']==4 for r in rec),
        'ordinary_centers_divisible_by_6':sum(r['middle']%6==0 for r in rest),
        'ordinary_groups_of_3_even':sum(r['groups_of_3_even'] for r in rest),
        'ordinary_product_root_8':sum(r['product_digital_root']==8 for r in rest),
        'k_mod_5':{str(k):counter_k5.get(k,0) for k in range(5)},
        'k_mod_3':{str(k):counter_k3.get(k,0) for k in range(3)},
        'ordinary_center_divisible_by_12':sum(r['middle']%12==0 for r in rest),
        'adjacent_twin_midpoint_gaps_of_6':len(adjacency),
        'all_pairs_prime_by_trial_division':True,
        'matched_computed_first_N_twin_pairs':True,
      },
      'consecutive_gap_6_events':adjacency,
      'residue_operators':{
        'center':'m=6k', 'left_prime_candidate':'6k-1', 'right_prime_candidate':'6k+1',
        'groups_of_3':'m/3=2k',
        'endpoints_sum':'(6k-1)+(6k+1)=12k',
        'prime_product_digital_root':'8 for all pairs of form 6k-1,6k+1',
        'prime_product':'(6k-1)(6k+1)=36k^2-1',
        'prime_product_mod_36':'35 for all ordinary twin-prime pairs',
        'micro_macro':'6k=2*(3k)=3*(2k)',
        'digital_roots_k_mod_3':{
          '0':{'center':9,'endpoints':[8,1]},
          '1':{'center':6,'endpoints':[5,7]},
          '2':{'center':3,'endpoints':[2,4]},
        },
        'local_divisibility':'For q>=5 prime, k not congruent to +/-inv_mod_q(6) except if q equals an endpoint.'},
      'q_local_filters':[local_k(q) for q in (5,7,11,13)],
      'wheel_stages':[wheel(tuple((5,7,11,13)[:i])) for i in range(1,5)],
      'dispositions':{
        'all_but_3_5_midpoints_divisible_by_6':'EXACT_THEOREM',
        'first_99_match':'FINITE_VERIFIED',
        'composite_candidates_exist':'EXACT_COUNTEREXAMPLE_23_25',
        'each_filter_primes_excludes_2_of_q_k_residues':'EXACT_THEOREM',
        'adjacent_midpoint_quadruplet_restriction':'EXACT_THEOREM',
        'infinitely_many_twin_primes':'OPEN',
        'water_equilibrium_causes_prime_locations':'NOT_ESTABLISHED',
      },
    }


def digest(payload:dict)->str:
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def save(aud:dict,path:Path)->None:
    envelope={'schema':SCHEMA,'timestamp_utc':datetime.now(timezone.utc).isoformat(),
              'sha256':digest(aud),'payload':aud}
    path.write_text(json.dumps(envelope,indent=2)+'\n',encoding='utf-8')


def verify(path:Path, csv_path:Path)->dict:
    stored=json.loads(path.read_text(encoding='utf-8'))
    if stored['schema']!=SCHEMA or stored['sha256']!=digest(stored['payload']):
        raise AssertionError('audit schema/hash mismatch')
    fresh=audit(read_user_csv(csv_path))
    if stored['payload']!=fresh:raise AssertionError('audit mismatch vs independent recomputation')
    return {'status':'PASS','pairs':len(fresh['records']),
            'special_rows':fresh['counts']['special_midpoint_4'],
            'divisible_by_6_rows':fresh['counts']['ordinary_centers_divisible_by_6'],
            'gap_6_events':fresh['counts']['adjacent_twin_midpoint_gaps_of_6'],
            'wheel_final':fresh['wheel_stages'][-1]['allowed_residues_count'],
            'sha256':stored['sha256']}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,default=Path('twin_midpoints_user_99.csv'))
    parser.add_argument('--output',type=Path,default=Path('egor_twin_midpoint_audit.json'))
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    if args.verify:print(json.dumps(verify(args.output,args.input),indent=2)); return
    aud=audit(read_user_csv(args.input))
    save(aud,args.output)
    print(json.dumps(verify(args.output,args.input),indent=2))

if __name__=='__main__':main()
