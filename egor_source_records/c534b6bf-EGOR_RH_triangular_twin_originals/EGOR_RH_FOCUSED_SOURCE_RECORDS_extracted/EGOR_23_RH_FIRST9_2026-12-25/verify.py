#!/usr/bin/env python3
"""23|232|323, GF(37), 369 and the first nine Riemann zeta zeros.
Requires mpmath 1.3.0 (pip install mpmath). Exact modular checks
and numerical analytic continuation checks are recorded separately.
"""
import json
from pathlib import Path
from collections import Counter
from math import gcd
import mpmath as mp
mp.mp.dps=50
P=37; N=9*P; M=(23,10,27)
U=tuple(range(1,P))
H=tuple(sorted({pow(3,6*j,P) for j in range(3)}))
K=tuple(sorted({pow(3,3*j,P) for j in range(6)}))
Q=tuple(sorted({pow(3,j,P) for j in range(18)}))
V=tuple(a for a in U if a not in Q)
chi=[0]+[1 if a in Q else -1 for a in U]
assert H==(1,10,26) and K==(1,10,11,26,27,36)
assert len(Q)==len(V)==18
assert Q==tuple(sorted({a*a%P for a in U}))
assert pow(3,18,P)==1 and all(pow(3,j,P)!=1 for j in range(1,18))
assert [232%P,323%P]==[10,27] and (23+232+323)%P==23
assert 23 in V and 10 in Q and 27 in Q
assert pow(3,3,P)==27 and pow(3,6,P)==26 and pow(3,9,P)==36
assert tuple(sorted({23*h%P for h in H}))==(6,8,23)
assert tuple(sorted({23*k%P for k in K}))==(6,8,14,23,29,31)
def cosets(group):
    out=[]; seen=set()
    for a in U:
        if a not in seen:
            c=tuple(sorted({a*h%P for h in group}));seen.update(c);out.append(c)
    return out
HC,KC,QC=cosets(H),cosets(K),cosets(Q)
assert [len(HC),len(KC),len(QC)]==[12,6,2]
# Exact group closure and character orthogonality on 36 units.
for a in U:
    for b in U:
        assert chi[a*b%P]==chi[a]*chi[b]
def triad(a,b):return (10*a+b,101*a+10*b,101*b+10*a)
assert all(sum(triad(a,b))%P==triad(a,b)[0]%P for a in range(1,10) for b in range(a+1,10))
pre3=tuple(a*pow(3,-1,P)%P for a in M)
pre9=tuple(a*pow(9,-1,P)%P for a in M)
assert pre3==(20,28,9) and pre9==(19,34,3)
def rs(s,m,r):return mp.power(m,-s)*mp.zeta(s,mp.mpf(r)/m)
def cstr(x):return [mp.nstr(mp.re(x),42),mp.nstr(mp.im(x),42)]
def mag(x):return mp.nstr(abs(x),42)
def eval_case(name,s):
    R={a:rs(s,P,a) for a in U}
    Z=(1-mp.power(P,-s))*mp.zeta(s)
    X=mp.fsum(R[a] for a in Q); Y=mp.fsum(R[a] for a in V)
    L=mp.dirichlet(s,chi)
    F=(2*X+Y)/18
    # Original triad projected to the 18-state orbits.
    Fdirect=mp.fsum(mp.fsum(R[a*pow(3,k,P)%P] for k in range(18))/18 for a in M)
    # CRT (37,9) lifts, unique positive residue modulo 333.
    D={}
    for j in (3,6,0):
        D[j]={a:rs(s,N,a+P*((j-a)*pow(P,-1,9)%9)) for a in U}
    u=mp.power(3,-s)
    e369=max(abs(mp.fsum(D[j][a] for j in (3,6,0))-u*R[a*pow(3,-1,P)%P]) for a in U)
    e9=max(abs(D[0][a]-u*u*R[a*pow(9,-1,P)%P]) for a in U)
    hvals=[mp.fsum(R[a] for a in group) for group in HC]
    kvals=[mp.fsum(R[a] for a in group) for group in KC]
    A3=mp.fsum(D[3].values()); A6=mp.fsum(D[6].values()); A9=mp.fsum(D[0].values())
    # Original three literal residue channels and local pair cancellation.
    pair=R[10]+R[27]; tri=R[23]+pair
    errs={
        'total_zeta':abs(X+Y-Z),
        'quadratic_L':abs(X-Y-L),
        'projector':abs(F-Fdirect),
        'triad_zeta_identity':abs(36*F-L-3*Z),
        'H_3_partition':abs(mp.fsum(hvals)-Z),
        'K_6_partition':abs(mp.fsum(kvals)-Z),
        '369_vector':e369,
        '9_vector':e9,
        '369_global':abs(A3+A6+A9-u*Z),
        '9_global':abs(A9-u*u*Z),
    }
    assert max(errs.values())<mp.mpf('1e-44'), (name,errs)
    if name.startswith('zero'):
        assert abs(X+Y)<mp.mpf('1e-43')
        assert abs(36*F-L)<mp.mpf('1e-43')
        assert abs(A3+A6)<mp.mpf('1e-43') and abs(A9)<mp.mpf('1e-43')
    out={
        'case':name,'s':cstr(s),'zeta_magnitude':mag(mp.zeta(s)),
        'residue_vector':{str(a):cstr(z) for a,z in R.items()},
        '369_crt_vector':{str(j):{str(a):cstr(z) for a,z in VEC.items()} for j,VEC in D.items()},
        'H3_coset_sums':[cstr(z) for z in hvals], 'K6_coset_sums':[cstr(z) for z in kvals],
        'Q18':cstr(X),'NQ18':cstr(Y),'quadratic_L':cstr(L),'projected_triad':cstr(F),
        'Q18_magnitude':mag(X),'NQ18_magnitude':mag(Y),'quadratic_L_magnitude':mag(L),
        'projected_triad_magnitude':mag(F),'mirror_residual':mag(X+Y),
        'local_R23_magnitude':mag(R[23]),'local_pair_magnitude':mag(pair),'local_triad_magnitude':mag(tri),
        'A3_plus_A6_residual':mag(A3+A6),'A9_magnitude':mag(A9),
        'identity_errors':{k:mp.nstr(v,42) for k,v in errs.items()},
    }
    print(name,mp.nstr(mp.im(s),16),'Q18',mp.nstr(abs(X),9),'NQ18',mp.nstr(abs(Y),9),'F',mp.nstr(abs(F),9),'mirror residual',mp.nstr(abs(X+Y),5),'local triad',mp.nstr(abs(tri),9),flush=True)
    return out
zs=[mp.zetazero(i) for i in range(1,10)]
out=[eval_case(f'zero_{i}',s) for i,s in enumerate(zs,1)]
out+= [eval_case(f'control_sigma_{x}',mp.mpc(x,mp.im(zs[0]))) for x in ('0.4','0.6')]
data={'precision_digits':mp.mp.dps,'mpmath_version':mp.__version__,'seed':{'prime':23,'IC':232,'NEG_H':323,'sum':578,'N':P,'residues':M},'H3':H,'K6':K,'Q18':Q,'NQ18':V,'H3_cosets':HC,'K6_cosets':KC,'wheel_3powers':[[k,pow(3,k,P)] for k in range(19)],'ord3':18,'preimage_3':pre3,'preimage_9':pre9,'cases':out}
Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2))
print('PASS: 9 zero cases and 2 off-line controls, all analytic identities and 369 vector checks.')
