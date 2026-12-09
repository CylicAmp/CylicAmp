# AS GIVEN: the owner's message of 2026-12-09, a Python file and nothing else (no words). Unchanged below this header. Run from this folder it writes
# harvest021_prime_curve.csv next to itself (kept as records/harvest021_prime_curve.csv). Audit: math/theorems/pasted_log_integral_envelope_certificate_audit_2026_12_09.py
"""Exact rational certificate for the anchored logarithmic-integral envelope."""
from fractions import Fraction as Q
from math import isqrt
import csv
from pathlib import Path

N=12
H=8
S=10**8

def atanh_log_bounds(z):
    power=z
    total=Q(0)
    for i in range(N):
        total += 2*power/(2*i+1)
        power *= z*z
    return total, total+2*power/((2*N+1)*(1-z*z))

LOG2=atanh_log_bounds(Q(1,3))

def log_bounds(x):
    k=0
    while x>=2:
        x/=2
        k+=1
    lo,hi=atanh_log_bounds((x-1)/(x+1))
    return lo+k*LOG2[0],hi+k*LOG2[1]

def reciprocal_bounds(x):
    lo,hi=log_bounds(x)
    lower=S/hi; upper=S/lo
    return lower.numerator//lower.denominator, -(-upper.numerator//upper.denominator)

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def certify():
    primes=[p for p in range(7,1000) if prime(p)]
    assert len(primes)==165
    prime_set=set(primes)
    low=high=count=0
    prev_lo,prev_hi=reciprocal_bounds(Q(5))
    den=H*S
    rows=[]
    for j in range(5*H+1,1000*H+1):
        cur_lo,cur_hi=reciprocal_bounds(Q(j,H))
        low+=cur_lo; high+=prev_hi
        prev_lo,prev_hi=cur_lo,cur_hi
        if j%H==0 and j//H in prime_set:
            p=j//H; count+=1
            # maximum error immediately after jump, minimum immediately before
            assert low>count*den, (p,'upper')
            assert high<(count-1+11)*den, (p,'lower')
            rows.append((p,count,low,high,den))
    assert high<(count+11)*den
    assert count==165
    return rows,(low,high,den)

if __name__=='__main__':
    rows,end=certify()
    path=Path(__file__).with_name('harvest021_prime_curve.csv')
    with path.open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['prime','count','L_lower_numerator','L_upper_numerator','common_denominator']); w.writerows(rows)
    print('Certified: L(x)-11 < pi(x)-3 <= L(x) for all real x in [5,1000].')
    print('Prime rows:',len(rows),'L(1000) bounds:',end[0]/end[2],end[1]/end[2])
    print('Largest certified deficit upper bound at jump:',max(1+r[3]/r[4]-r[1] for r in rows))
    print(path)
