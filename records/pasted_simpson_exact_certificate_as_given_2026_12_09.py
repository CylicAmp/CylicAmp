# AS GIVEN: the owner's message of 2026-12-09, a Python file and nothing else (no words). Unchanged below this header. Run from this folder it writes
# harvest022_exact_extrema.json next to itself (kept as records/harvest022_exact_extrema.json). Audit: math/theorems/pasted_simpson_exact_certificate_audit_2026_12_09.py
"""Exact rational Simpson certificate on [5,1000]. Python 3 standard library.
No floating point in certificate generation or verification.
"""
from fractions import Fraction as Q
from math import isqrt
from decimal import Decimal, localcontext
from pathlib import Path
import json

H=8                  # one Simpson panel of width 1/H
S=10**12             # fixed-point scale for reciprocal bounds
N=16
START, END=5,1000
DEN=6*H*S
# f''''(x) <= 88/x**4 since ln(x)>1 for x>=5.
# Sum over left endpoints a=5+i/H: <= 5**(-4)+H/(3*5**3).
ERR=Q(88,2880*H**5)*(Q(1,5**4)+Q(H,3*5**3))

def log_series(z,n):
    total=Q(0); term=z
    for i in range(n):
        total+=2*term/(2*i+1)
        term*=z*z
    return total,total+2*term/((2*n+1)*(1-z*z))

def bounds(x):
    k=0
    while x>=2:
        x/=2; k+=1
    a,b=log_series((x-1)/(x+1),N)
    c,d=log_series(Q(1,3),N)
    return a+k*c,b+k*d

def independent_bounds(x):
    # Direct powers rather than recurrence; tighter independent enclosure.
    k=0
    while x>=2:
        x/=2; k+=1
    def series(z):
        a=sum((2*z**(2*i+1)/(2*i+1) for i in range(20)),Q(0))
        return a,a+2*z**41/(41*(1-z*z))
    a,b=series((x-1)/(x+1)); c,d=series(Q(1,3))
    return a+k*c,b+k*d

def floor(x): return x.numerator//x.denominator

def ceil(x): return -floor(-x)

def verify_point(x,lo,hi,l,u,ref=None):
    a,b=independent_bounds(x) if ref is None else ref
    assert 0<lo<=a<=b<=hi, ('log bracket',x)
    # Exact directed rounding relative to the *claimed* enclosure.
    assert l==floor(S/hi) and u==ceil(S/lo), ('rounding',x)
    assert Q(l,S)<=1/b<=1/a<=Q(u,S), ('reciprocal bracket',x)

def fmt(x):
    with localcontext() as ctx:
        ctx.prec=35
        return str(Decimal(x.numerator)/Decimal(x.denominator))

def run():
    primes=[n for n in range(7,END) if all(n%d for d in range(2,isqrt(n)+1))]
    assert len(primes)==165
    prime_set=set(primes)
    points=[]; mutants={}
    for j in range(2*H*START,2*H*END+1):
        x=Q(j,2*H); lo,hi=bounds(x); l,u=floor(S/hi),ceil(S/lo)
        ref=independent_bounds(x)
        verify_point(x,lo,hi,l,u,ref)
        if 'dropped_log_tail' not in mutants and lo<ref[0]:
            try: verify_point(x,lo,lo,l,u,ref)
            except AssertionError: mutants['dropped_log_tail']=str(x)
        if 'floor_upper_rounding' not in mutants and floor(S/lo)!=u:
            try: verify_point(x,lo,hi,l,floor(S/lo),ref)
            except AssertionError: mutants['floor_upper_rounding']=str(x)
        points.append((l,u))
    # f is decreasing and convex. Simpson has nonnegative error because f''''>0.
    # The exact weighted lower sum minus ERR <= integral <= exact weighted upper sum.
    lower=upper=0; rows=[]; count=0
    def verify_panel(weights):
        assert weights==(1,4,1), 'invalid Simpson weights'
    for name,weights in [('right_sum_as_upper',(0,0,6)),('left_sum_as_lower',(6,0,0))]:
        try: verify_panel(weights)
        except AssertionError: mutants[name]='panel weights'
    weights=(1,4,1); verify_panel(weights)
    for i in range(0,len(points)-2,2):
        lower+=sum(w*points[i+j][0] for j,w in enumerate(weights))
        upper+=sum(w*points[i+j][1] for j,w in enumerate(weights))
        x=Q(START)+Q(i+2,2*H)
        if x.denominator==1 and int(x) in prime_set:
            count+=1
            lo=Q(lower,DEN)-ERR-count; hi=Q(upper,DEN)-count
            rows.append((int(x),lo,hi))
    endlo=Q(lower,DEN)-ERR-count; endhi=Q(upper,DEN)-count
    assert count==165
    # Isolate minimum post-jump and maximum pre-jump, including endpoints.
    minrow=min(rows,key=lambda r:r[1]); maxrow=max(rows,key=lambda r:r[2])
    pmin,ml,mh=minrow; pmax,Ml,Mh=maxrow
    assert all(mh<lo for p,lo,hi in rows if p!=pmin)
    assert all(Ml>hi for p,lo,hi in rows if p!=pmax)
    assert 0<ml and endlo>0 and endhi<Ml+1
    assert Q('10.18625')<Ml+1<Mh+1<Q('10.18626')
    assert pmin==7 and pmax==967
    def verify_band(c,post_offset=0):
        assert all(lo>=post_offset and hi+1<c for _,lo,hi in rows)
        assert 0<=endlo and endhi<c
    verify_band(11)
    for name,args in [('constant_10',(10,)),('shifted_post_jump_test',(11,1))]:
        try: verify_band(*args)
        except AssertionError: mutants[name]='prime-count inequality'
    assert len(mutants)==6
    report={'domain':[START,END],'primes':count,'grid_points':len(points),
      'quadrature_error_upper':fmt(ERR),'quadrature_error_exact':str(ERR),
      'minimum_post_jump':{'prime':pmin,'lower':fmt(ml),'upper':fmt(mh),'lower_exact':str(ml),'upper_exact':str(mh)},
      'supremum_pre_jump':{'prime':pmax,'lower':fmt(Ml+1),'upper':fmt(Mh+1),'lower_exact':str(Ml+1),'upper_exact':str(Mh+1)},
      'D_at_1000':[fmt(endlo),fmt(endhi)],
      'max_prime_bracket_width':fmt(max(hi-lo for _,lo,hi in rows)),
      'mutants_rejected':mutants,'least_integer_constant':11}
    path=Path(__file__).with_name('harvest022_exact_extrema.json')
    path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
if __name__=='__main__': run()
