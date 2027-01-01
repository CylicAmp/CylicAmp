#!/usr/bin/env python3
"""Egor/Egregore 0.2: exact capacity-cascade arithmetic + twin-prime wheel sieve.

No causal relation between hydraulics and prime occurrence is claimed.
The optional bridge 6*T(n) +/- 1 is a chosen sampling of the twin-prime candidate lattice.
Finite checks never prove the twin-prime conjecture.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from datetime import datetime, timezone
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

SCHEMA = 'egor.capacity_twin.v0.2'


def triangular(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError('n must be nonnegative integer')
    return n * (n + 1) // 2


def fill_cups(amount: int, count: int) -> dict:
    """Lossless ideal cascade: previous cups remain full, overflow propagates.

    amount counts cumulative volume units delivered, including any outlet overflow.
    No pressure/velocity simulation: only exact capacity accounting.
    """
    if any(not isinstance(a, int) or isinstance(a, bool) for a in (amount, count)) or amount < 0 or count < 1:
        raise ValueError('requires nonnegative integer amount and positive cup count')
    remaining = amount
    volumes = []
    for capacity in range(1, count+1):
        added = min(remaining, capacity)
        volumes.append(added)
        remaining -= added
    assert sum(volumes) + remaining == amount
    return {'delivered':amount, 'capacity':triangular(count), 'cup_volumes':volumes,
            'outlet_overflow':remaining, 'stored':sum(volumes),
            'mass_conserved':sum(volumes)+remaining==amount}


def relative_growth(n: int) -> dict:
    if not isinstance(n,int) or isinstance(n,bool) or n < 1:
        raise ValueError('n must be positive integer')
    before = Fraction(1,n)
    after = Fraction(1,n+1)
    return {'from':n,'to':n+1, 'increment':1,
            'increment_as_fraction_of_old':f'{before.numerator}/{before.denominator}',
            'increment_as_fraction_of_new':f'{after.numerator}/{after.denominator}',
            'percent_of_old':f'{100*before:.10f}',
            'percent_of_new':f'{100*after:.10f}',
            'sum_as_fraction':f'{(before+after).numerator}/{(before+after).denominator}'}


def dr(n: int) -> int:
    if n < 1:
        raise ValueError('digital roots here require positive input')
    return 1 + (n-1) % 9


def prime_sieve(limit: int) -> bytearray:
    if not isinstance(limit, int) or isinstance(limit,bool) or limit < 2:
        raise ValueError('limit >=2 required')
    a=bytearray(b'\x01')*(limit+1)
    a[0:2]=b'\x00\x00'
    for p in range(2,isqrt(limit)+1):
        if a[p]:
            a[p*p:limit+1:p]=b'\x00'*((limit-p*p)//p+1)
    return a


def independent_is_prime(n:int)->bool:
    """Slow independent oracle used only for spot tests / triangular sampling."""
    if n<2:return False
    if n%2==0:return n==2
    for d in range(3,isqrt(n)+1,2):
        if n%d==0:return False
    return True


def wheel_starts(modulus:int)->list[int]:
    if modulus < 2: raise ValueError('positive wheel modulus >=2 required')
    return [r for r in range(modulus) if gcd(r,modulus)==1 and gcd(r+2,modulus)==1]


def wheel_local_count(primes: list[int])->int:
    # For the twin pair difference 2: modulo 2 exactly one excluded residue,
    # modulo each odd prime l, exactly two distinct residues excluded.
    out=1
    for p in primes:
        if p==2: out *= 1
        elif p>2:out *= p-2
        else:raise ValueError('primes must be >=2')
    return out


def twin_root_class(k: int) -> tuple[int,int]:
    if k < 1: raise ValueError('k >=1 required')
    return (dr(6*k-1),dr(6*k+1))


def pair_candidates_at_triangular_indices(n_max: int)->list[dict]:
    if n_max < 1:raise ValueError('positive limit')
    rows=[]
    for n in range(1,n_max+1):
        k=triangular(n)
        a,b=6*k-1,6*k+1
        pa,pb=independent_is_prime(a),independent_is_prime(b)
        rows.append({'n':n,'threshold':k,'center':6*k,'left':a,'right':b,
                     'sieve_mod_5_survives':a%5!=0 and b%5!=0,
                     'both_prime':pa and pb,'root_pair':list(twin_root_class(k)),
                     'left_prime':pa,'right_prime':pb})
    return rows


def twin_audit(limit:int=100000, triangular_n_max:int=100)->dict:
    if limit < 100 or triangular_n_max < 10 or triangular_n_max>10000:
        raise ValueError('limit >=100, 10<=triangular_n_max<=10000 required')
    prime=prime_sieve(limit)
    # The bound is applied to BOTH members, i.e. q=p+2 <= limit.
    starts=range(7,limit-1)
    eligible30=[p for p in starts if gcd(p*(p+2),30)==1]
    eligible210=[p for p in starts if gcd(p*(p+2),210)==1]
    pairs=[(p,p+2) for p in range(3,limit-1) if prime[p] and prime[p+2]]
    large_pairs=[(p,q) for p,q in pairs if p>=7]
    root_counts={f'{a},{b}':0 for a,b in [(5,7),(2,4),(8,1)]}
    for p,q in large_pairs:
        pair=(dr(p),dr(q))
        key=f'{pair[0]},{pair[1]}'
        if key not in root_counts:raise AssertionError(f'unexpected twin-root type {pair}')
        root_counts[key]+=1
    tr=pair_candidates_at_triangular_indices(triangular_n_max)
    return {
      'schema':SCHEMA,
      'named_project':'Egor (Egregore)',
      'operator_registry':{
        'capacity_cascade':'C_i=i; fill in order and forward only excess (finite exact idealization)',
        'triangular_threshold':'T_n=n(n+1)/2',
        'relative_increment':'1/n old-share; 1/(n+1) new-share for n->n+1',
        'twin_center_candidate':'p=6k-1,q=6k+1, k>=1 (necessary not sufficient)',
        'twin_modular_wheel':'gcd(p*(p+2),W)=1 (except prime factors equal a member)',
        'capacity_twin_sampling':'chosen map k=T_n; not an implication of cup mechanics',
      },
      'claims':[
        {'id':'EGOR-T1','status':'EXACT','text':'T_n=n(n+1)/2 is total capacity of cups 1..n'},
        {'id':'EGOR-T2','status':'EXACT','text':'Ideal cascade conserves delivered volume as stored+outlet overflow'},
        {'id':'EGOR-T3','status':'EXACT','text':'For twin primes p>=7, p and p+2 are 6k-1 and 6k+1'},
        {'id':'EGOR-T4','status':'EXACT','text':'Modulo 30, only lower candidate residues 11,17,29 survive'},
        {'id':'EGOR-T5','status':'EXACT','text':'Modulo 210, 15 lower candidate residues survive'},
        {'id':'EGOR-T6','status':'EXACT','text':'For k mod3=1,2,0 digital-root endpoint pairs are (5,7),(2,4),(8,1)'},
        {'id':'EGOR-T7','status':'FINITE_VERIFIED','text':'Both endpoints prime for the listed finite examples'},
        {'id':'EGOR-T8','status':'UNPROVED','text':'There are infinitely many twin primes'},
        {'id':'EGOR-T9','status':'UNDEFINED','text':'Physical pressure-driven overflow dynamics: geometry and flow laws not specified'},
        {'id':'EGOR-T10','status':'REFUTED','text':'50%+33%=88%','counterexample':'50%+33%=83%; using exact 1/3 gives 83 1/3%'},
      ],
      'capacity':{
        'thresholds':[triangular(n) for n in range(1,21)],
        'growth_rows':[relative_growth(n) for n in range(1,11)],
        'sample_cascades':[fill_cups(vol,6) for vol in (0,1,2,3,6,10,15,21,22,30)],
        'example_50_plus_one_third': '1/2 + 1/3 = 5/6 = 83 1/3%',
      },
      'twin_primes':{
        'limit_both_members_at_most':limit,
        'mod30_lower_residues':wheel_starts(30),
        'mod210_lower_residues':wheel_starts(210),
        'mod30_wheel_expected_count':wheel_local_count([2,3,5]),
        'mod210_wheel_expected_count':wheel_local_count([2,3,5,7]),
        'wheel30_candidate_starts_ge7':len(eligible30),
        'wheel210_candidate_starts_ge7':len(eligible210),
        'finite_twin_pairs_count_including_3_5_and_5_7':len(pairs),
        'finite_twin_pairs_count_ge7':len(large_pairs),
        'root_pair_counts_ge7':root_counts,
        'first_25_pairs':[list(pair) for pair in pairs[:25]],
        'first_20_wheel30_candidates':eligible30[:20],
        'first_20_wheel210_candidates':eligible210[:20],
        'triangular_samples':tr,
        'triangular_twin_count':sum(row['both_prime'] for row in tr),
        'triangular_n_with_twins':[row['n'] for row in tr if row['both_prime']],
      },
      'proof_boundaries':{
        'twin_prime_infinity':'UNPROVED',
        'water_flow_physical_equivalence':'NOT_CLAIMED',
        'arithmetic_and_counted_finite_sieve':'EXACT_OR_FINITE_VERIFIED',
        'capacity_index_to_prime_center':'CHOSEN_SAMPLING_NOT_CAUSAL',
      }
    }


def canonical_hash(value:dict)->str:
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode('utf8')).hexdigest()


def save_audit(payload:dict, path:Path)->dict:
    record={'schema':SCHEMA,'created_utc':datetime.now(timezone.utc).isoformat(),
            'sha256':canonical_hash(payload),'payload':payload}
    path.write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
    return record


def verify_audit(record:dict)->dict:
    if record.get('schema')!=SCHEMA or record.get('sha256')!=canonical_hash(record['payload']):
        raise ValueError('schema/hash mismatch')
    p=record['payload']
    t=p['twin_primes'];recomputed=twin_audit(t['limit_both_members_at_most'],len(t['triangular_samples']))
    if p!=recomputed:raise ValueError('recomputation differed from audit')
    # Independent direct trial division on a small complete interval checks sieve correctness.
    primes=prime_sieve(1000)
    for i in range(1001):
        if bool(primes[i])!=independent_is_prime(i):raise ValueError('independent primality oracle differs')
    for vol in range(0,51):
        f=fill_cups(vol,6)
        if sum(f['cup_volumes'])+f['outlet_overflow']!=vol:raise ValueError('conservation failure')
    return {'status':'PASS','schema':SCHEMA,'limit':t['limit_both_members_at_most'],
            'twin_pairs':t['finite_twin_pairs_count_including_3_5_and_5_7'],
            'triangular_indices':len(t['triangular_samples']),
            'sha256':record['sha256']}


def main()->None:
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    run=sub.add_parser('run');run.add_argument('--limit',type=int,default=100000)
    run.add_argument('--triangular-n',type=int,default=100)
    run.add_argument('--out',type=Path,default=Path('egor_capacity_twin_audit.json'))
    check=sub.add_parser('verify');check.add_argument('audit',type=Path)
    args=parser.parse_args()
    if args.command=='run':
        record=save_audit(twin_audit(args.limit,args.triangular_n),args.out)
        print(json.dumps(verify_audit(record),indent=2))
    else:
        print(json.dumps(verify_audit(json.loads(args.audit.read_text())),indent=2))

if __name__=='__main__':main()
