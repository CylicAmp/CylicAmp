#!/usr/bin/env python3
"""Reproducible prefix/suffix, 8-state Walsh cycle, and RH 3+1 audit."""
from itertools import combinations
from math import comb
from collections import Counter
from pathlib import Path
import json
import mpmath as mp
mp.mp.dps=50
def dr(n):return 0 if n==0 else 1+(n-1)%9
def prefix(n):return n//100+n%100
def unfold(a,b):return (10*a+b,101*a+10*b,101*b+10*a)
codes=[('UR',323),('BL',232),('UL',212),('BL',123)]
code_rows=[{'node':name,'code':n,'prefix':n//100,'suffix':n%100,'sum':prefix(n),'digital_root':dr(prefix(n)),'mod37':n%37} for name,n in codes]
assert [r['sum'] for r in code_rows]==[26,34,14,24]
assert sum(n for _,n in codes)==890
assert sum(r['sum'] for r in code_rows)==98
assert dr(881)==dr(890)==dr(98)==8
solutions=[]
for a,b in combinations(range(1,10),2):
    p,x,y=unfold(a,b)
    assert x+y==111*(a+b)
    assert prefix(x)+prefix(y)==12*(a+b)
    assert (p+x+y)%37==p%37
    if (prefix(x)+prefix(y)-p)%37==0:
        solutions.append({'pair':p,'IC':x,'NEG_H':y,'fold_IC':prefix(x),'fold_NEG_H':prefix(y),'fold_sum':prefix(x)+prefix(y),'mod37':p%37,'dr_sum':dr(prefix(x)+prefix(y))})
assert [r['pair'] for r in solutions]==[23,46,69]
# Binomial enumeration: n>34 cannot give 34 for 1<=k<=n-1,
# since the smallest interior coefficient is n.
assert [(n,k) for n in range(35) for k in range(n+1) if comb(n,k)==34]==[(34,1),(34,33)]
patterns=[''.join('0' if i in c else 'X' for i in range(5)) for c in combinations(range(5),3)]
assert len(patterns)==10
# Supplied eight states, row-major order.
states=[(0,0,0,0),(1,0,0,0),(0,0,1,0),(1,0,0,1),(0,0,1,1),(1,0,1,1),(0,1,1,1),(1,1,1,1)]
paths=[[0,1,3,5,7],[0,2,4,6,7]]
cycle=paths[0]+paths[1][-2:0:-1]
assert len(cycle)==8 and len(set(cycle))==8
diff=lambda x,y:sum(a!=b for a,b in zip(x,y))
assert all(diff(states[i],states[j])==1 for i,j in zip(cycle,cycle[1:]+cycle[:1]))
def walsh(v):
    a,b,c,d=v
    return a+b+c+d,a+b-c-d,a-b+c-d,a-b-c+d
def det(v):a,b,c,d=v;return a*d-b*c
walsh_rows=[]
for i,v in enumerate(states,1):
    S,R,C,D=walsh(v); k=sum(v)
    assert S*D-R*C==4*det(v)
    assert R*R+C*C+D*D==k*(4-k)
    walsh_rows.append({'state':i,'bits':''.join(map(str,v)),'S':S,'R':R,'C':C,'D':D,'determinant':det(v),'centered_energy':k*(4-k)/4})
assert Counter(map(sum,states))==Counter({0:1,1:2,2:2,3:2,4:1})
# Verify all 16 binary states and original transitions 4->5 through 8->9.
for mask in range(16):
    v=tuple((mask>>i)&1 for i in range(4))
    for a in range(4,9):
        x=tuple(a+t for t in v); S,R,C,D=walsh(x)
        assert S*D-R*C==4*det(x)
# Numerical RH inputs.
z={i:mp.zetazero(i) for i in range(8,13)}
g={i:mp.im(s) for i,s in z.items()}
Z={t:mp.siegelz(t) for t in range(47,58)}
occupancy=''.join('0' if any(t<=g[i]<t+1 for i in g) else 'X' for t in range(48,53))
assert occupancy=='00XX0'
assert [(t,t+1) for t in range(47,57) if Z[t]*Z[t+1]<0]==[(48,49),(49,50),(52,53),(56,57)]
def pairs(xs):return [b-a for a,b in combinations(xs,2)]
old=[g[i] for i in (9,10,11)]
all4=old+[g[12]]
dold=pairs(old); dnew=[g[12]-x for x in old]; dall=pairs(all4)
def strr(x):return mp.nstr(x,42)
def sumdist(xs,k):return mp.fsum(d**k for d in pairs(xs))
def cstr(z):return [strr(mp.re(z)),strr(mp.im(z))]
def sqdistance(xs):return mp.fsum(abs(b-a)**2 for a,b in combinations(xs,2))
def check_walsh(xs):
    S,R,C,D=walsh(xs)
    expected=sqdistance(xs)
    actual=abs(R)**2+abs(C)**2+abs(D)**2
    assert abs(expected-actual)<mp.mpf('1e-45')
    return {'S':cstr(S),'R':cstr(R),'C':cstr(C),'D':cstr(D),'pair_squared_total':strr(expected),'walsh_squared_total':strr(actual),'residual':strr(abs(expected-actual))}
for k in (1,2):
    assert abs(sumdist(all4,k)-sumdist(old,k)-mp.fsum(d**k for d in dnew))<mp.mpf('1e-45')
# Continue 23|232|323 projection from the earlier first-nine study.
Q={a*a%37 for a in range(1,37)}
chi=[0]+[1 if a in Q else -1 for a in range(1,37)]
F=[]
projection=[]
for i in (9,10,11,12):
    s=z[i]; R={a:mp.power(37,-s)*mp.zeta(s,mp.mpf(a)/37) for a in range(1,37)}
    X=mp.fsum(R[a] for a in Q); Y=mp.fsum(R[a] for a in range(1,37) if a not in Q)
    f=(2*X+Y)/18; L=mp.dirichlet(s,chi)
    E=(1-mp.power(37,-s))*mp.zeta(s)
    resid=abs(36*f-L-3*E)
    assert resid<mp.mpf('1e-44')
    F.append(f); projection.append({'zero':i,'F':cstr(f),'F_abs':strr(abs(f)),'X_abs':strr(abs(X)),'Y_abs':strr(abs(Y)),'zeta_identity_residual':strr(resid)})
out={'precision_digits':mp.mp.dps,'prefix_rows':code_rows,'raw_total':890,'separate_marker':881,'fold_total':98,'fold_preserving_pairs':solutions,'binomial_34_solutions':[[34,1],[34,33]],'patterns_5_choose_3':patterns,'matrix_states':walsh_rows,'path1':[i+1 for i in paths[0]],'path2':[i+1 for i in paths[1]],'cycle':[i+1 for i in cycle],'zero_ordinates':{str(i):strr(t) for i,t in g.items()},'hardy_Z':{str(t):strr(v) for t,v in Z.items()},'occupancy_48_53':occupancy,'old_distances':[strr(x) for x in dold],'new_distances':[strr(x) for x in dnew],'all_distances':[strr(x) for x in dall],'pair_statistics':{str(k):{'old':strr(sumdist(old,k)),'new':strr(mp.fsum(d**k for d in dnew)),'total':strr(sumdist(all4,k))} for k in (1,2)},'ordinate_walsh':check_walsh(all4),'projection':projection,'complex_projection_walsh':check_walsh(F)}
Path('results.json').write_text(json.dumps(out,indent=2))
print(json.dumps({k:v for k,v in out.items() if k not in ('matrix_states','prefix_rows','patterns_5_choose_3')},indent=2))
print('PASS: all specified arithmetic, state-cycle, projection and numerical tests')
