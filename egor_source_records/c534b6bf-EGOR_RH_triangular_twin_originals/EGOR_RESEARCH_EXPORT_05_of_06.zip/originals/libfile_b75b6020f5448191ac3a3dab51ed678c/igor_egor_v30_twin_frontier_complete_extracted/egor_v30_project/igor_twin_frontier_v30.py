#!/usr/bin/env python3
"""Egor twin-center recursion and local correlation lab.

Pure integer arithmetic. All claims distinguished between arithmetic theorem,
finite verification, novel-to-Egor direction and externally unestablished novelty.
"""
from __future__ import annotations
import argparse, csv, json, hashlib
from pathlib import Path
from math import isqrt, prod, gcd

DEFAULT_PRIMES=(5,7,11,13,17)

def prime_sieve(limit):
    a=bytearray(b'\1')*(limit+1)
    a[:2]=b'\0\0'
    for i in range(2,isqrt(limit)+1):
        if a[i]: a[i*i:limit+1:i]=b'\0'*((limit-i*i)//i+1)
    return a

def is_prime_trial(n):
    if n<2:return False
    for p in range(2,isqrt(n)+1):
        if n%p==0:return False
    return True

def excluded_residues(p, levels):
    assert p>=5 and gcd(p,6)==1
    return sorted({(sgn*pow(6*(2**j),-1,p))%p for j in range(levels) for sgn in (-1,1)})

def forced_divisor_primes(levels, primes):
    return [p for p in primes if len(excluded_residues(p,levels))==p-1]

def multiplier_exclusions(multiplier, p, levels):
    # For factors divisible by p, 6*multiplier**j*k +- 1 is never 0 mod p.
    return sorted({(sgn*pow(6*pow(multiplier,j,p),-1,p))%p
                   for j in range(levels) if (multiplier**j)%p
                   for sgn in (-1,1)})

def multiplier_forced_primes(multiplier, levels, primes):
    return [p for p in primes if len(multiplier_exclusions(multiplier,p,levels))==p-1]

def overlap_factor(p,h):
    # k and k+h each correspond to 6k +- 1, roots computed over k.
    inv6=pow(6,-1,p)
    root={inv6%p,(-inv6)%p, (inv6-h)%p,(-inv6-h)%p}
    return p-len(root)

def small_primes(n):
    s=prime_sieve(n);return [p for p in range(5,n+1) if s[p]]

def bitset_for(indices, K):
    b=bytearray((K+8)//8)
    for k in indices: b[k>>3] |= 1<<(k&7)
    return int.from_bytes(b,'little')

def analyze(limit=3_000_000, max_h=120, max_levels=6, wheel_primes=DEFAULT_PRIMES):
    if limit < 1000 or max_h<1 or max_levels<2: raise ValueError('out of range')
    prime=prime_sieve(limit)
    K=(limit-1)//6
    tw=[k for k in range(1,K+1) if prime[6*k-1] and prime[6*k+1]]
    tw_set=set(tw)
    b=bitset_for(tw,K)
    # Small-prime wheel: the exact *candidate* residue filter, not a prime detector.
    valid=[k for k in range(1,K+1)
           if all(((6*k-1)%p and (6*k+1)%p) for p in wheel_primes)]
    w=bitset_for(valid,K)
    wheel=prod(wheel_primes)
    local_counts={str(h):prod(overlap_factor(p,h) for p in wheel_primes) for h in range(1,max_h+1)}
    # Exact CRT prediction for a complete wheel period.
    selected=[h for h in (1,2,3,5,7,10,15,30) if h<=max_h]
    for h in selected:
        direct=sum(all((6*k-1)%p and (6*k+1)%p and (6*(k+h)-1)%p and (6*(k+h)+1)%p
                       for p in wheel_primes) for k in range(wheel))
        assert direct == local_counts[str(h)], (h,direct,local_counts[str(h)])
    min_k=max(wheel_primes)+1
    correlations=[]
    for h in range(1,max_h+1):
        low=((1<<min_k)-1)
        domain=((1<<(K-h+1))-1)^low
        observed=((b & (b>>h)) & domain).bit_count()
        candidates=((w & (w>>h)) & domain).bit_count()
        correlations.append({'shift_k':h,'separation_midpoints':6*h,
                             'twin_pair_cooccurrences':observed,
                             'wheel_candidate_cooccurrences':candidates,
                             'wheel_period_hits':local_counts[str(h)],
                             'wheel_period':wheel,
                             'survival_ratio_exact':f'{observed}/{candidates}' if candidates else None})
    # Independent sieve-vs-trial checks on fixed arithmetic targets.
    check_k=[1,2,3,4,5,6,10,11,35,70,K//2,K-1,K]
    check_k=[x for x in check_k if 1<=x<=K]
    for k in check_k:
        assert (k in tw_set)==(is_prime_trial(6*k-1) and is_prime_trial(6*k+1)),k
    scale=[]
    test_primes=small_primes(101)
    for levels in range(1,max_levels+1):
        tops=K>>(levels-1)
        roots=[k for k in tw if k<=tops and all((k*(2**j)) in tw_set for j in range(1,levels))]
        forced=forced_divisor_primes(levels,test_primes)
        valid_exceptions=[k for k in roots if k>=20 and any(k%p for p in forced)]
        assert not valid_exceptions,(levels,valid_exceptions)
        examples=[]
        for k in roots[:7]:
            examples.append({'k':k,'midpoints':[6*k*2**j for j in range(levels)],
                             'prime_pairs':[[6*k*2**j-1,6*k*2**j+1] for j in range(levels)]})
        scale.append({'levels':levels,'roots_tested':tops,'observed_chains':len(roots),
                      'forced_divisor_primes_for_k_above_101':forced,
                      'examples':examples})
    multipliers=[]
    for a in range(2,13):
        cases=[]
        for lev in range(2,5):
            ceiling=K//a**(lev-1)
            roots=[k for k in tw if k<=ceiling and
                   all(k*a**j in tw_set for j in range(1,lev))]
            must=multiplier_forced_primes(a,lev,test_primes)
            assert all(k%p==0 for k in roots if k>=20 for p in must),(a,lev)
            cases.append({'levels':lev,'root_ceiling':ceiling,'count':len(roots),
                          'forced_divisors_for_k_above_101':must,'example_indices':roots[:5]})
        multipliers.append({'multiplier':a,'cases':cases})
    assert all(k%5==0 for k in (k for k in tw if k>=2 and 2*k<=K and 2*k in tw_set))
    assert all(k%35==0 for k in (k for k in tw if k>=2 and 4*k<=K and 2*k in tw_set and 4*k in tw_set))
    data={'schema':'igor.twin.frontier.v30','limit_inclusive':limit,'center_index_max':K,
          'twin_pairs_in_6k_lattice':len(tw),
          'exceptional_pair_3_5_excluded_from_6k_index':True,
          'precision':'unbounded Python integers; compact byte sieve; no floating-point primality',
          'wheel_primes':list(wheel_primes), 'wheel_period':wheel,
          'levels':scale,'correlations':correlations,'multiplier_exploration':multipliers,
          'theorem_checks':{'two_level_5_divides_k_k_ge_2':True,'three_level_35_divides_k_k_ge_2':True,
                            'crt_pair_correlation_spotchecked_shifts':selected,
                            'independent_trial_primality_indices':check_k},
          'novelty':{'internal':'new-to-Egor direction','external':'prior-art not established',
                     'no_infinite_twin_chain_claim':True}}
    return data

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--limit',type=int,default=3_000_000)
    parser.add_argument('--max-h',type=int,default=120)
    parser.add_argument('--levels',type=int,default=6)
    parser.add_argument('--out',default='igor_twin_frontier_v30_audit.json')
    parser.add_argument('--csv',default='igor_twin_frontier_v30_correlations.csv')
    parser.add_argument('--multipliers-csv',default='igor_twin_frontier_v30_multipliers.csv')
    args=parser.parse_args()
    data=analyze(args.limit,args.max_h,args.levels)
    Path(args.out).write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    with open(args.csv,'w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(data['correlations'][0]));wr.writeheader();wr.writerows(data['correlations'])
    with open(args.multipliers_csv,'w',newline='') as f:
        keys=['multiplier','levels','root_ceiling','count','forced_divisors_for_k_above_101','example_indices']
        wr=csv.DictWriter(f,fieldnames=keys);wr.writeheader()
        for a in data['multiplier_exploration']:
            for c in a['cases']:
                wr.writerow({'multiplier':a['multiplier'],**c})
    print('Twin pairs 6k +/- 1:',data['twin_pairs_in_6k_lattice'])
    for r in data['levels']:
        print(f"Levels {r['levels']}: {r['observed_chains']} chains, forced mod primes {r['forced_divisor_primes_for_k_above_101']}")
    print('CRT, trial-primality, forced-congruence checks: PASS')

if __name__=='__main__':main()
