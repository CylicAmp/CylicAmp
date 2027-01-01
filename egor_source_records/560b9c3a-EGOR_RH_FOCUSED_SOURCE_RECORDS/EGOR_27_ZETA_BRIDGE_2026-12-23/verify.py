#!/usr/bin/env python3
"""EGOR 27-state CRT to 369 residue zeta bridge.
Exact tests use integer arithmetic. Numerical controls use numpy/mpmath.
"""
import hashlib, json, math, cmath, sys
from pathlib import Path
from itertools import product
from collections import Counter
import numpy as np
import mpmath as mp
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE/'sources'))
from egor_cyclotomic_spectral import adjacency_cayley, adjacency_cube, ROOTS
P=(7,37,73); N=math.prod(P); r=tuple(137%p for p in P)
states=list(product(range(3),repeat=3)); idx={v:i for i,v in enumerate(states)}
def label(n):
    return tuple((1,a,a*a%p).index(pow(n,(p-1)//3,p)) for p,a in zip(P,r))
def add(v,w,k=1):return tuple((a+k*b)%3 for a,b in zip(v,w))
hs={p:label(p) for p in (2,3,5)}
units=[n for n in range(1,N) if math.gcd(n,N)==1]
labels={n:label(n) for n in units}
assert len(units)==15552
assert set(Counter(labels.values()).values())=={576}
assert len(set(labels.values()))==27
# Multiplication induces the translations in the three-dimensional quotient.
for n in units:
    for p,h in hs.items():assert labels[p*n%N]==add(labels[n],h)
coords={v:tuple(sum(v[i]*hs[p][j] for i,p in enumerate((2,3,5)))%3 for j in range(3)) for v in states}
assert len(set(coords.values()))==27
I=np.eye(27,dtype=np.int64)
def T(h):
    M=np.zeros((27,27),dtype=np.int64)
    for v in states:M[idx[add(v,h)],idx[v]]=1
    return M
Ts={p:T(h) for p,h in hs.items()}
for t in Ts.values():assert np.array_equal(t@t@t,I) and np.trace(t)==0
for a,b in product(Ts.values(),repeat=2):assert np.array_equal(a@b,b@a)
A=sum((t+t.T for t in Ts.values()),np.zeros((27,27),dtype=np.int64))
order=[idx[coords[v]] for v in states]
orig=np.asarray(adjacency_cayley(),dtype=np.int64)
assert np.array_equal(A[np.ix_(order,order)],orig)
A_cube=np.array(adjacency_cube(),dtype=np.int64)
# Independent integer characteristic multiplicity trace check.
spectrum={6:1,3:6,0:12,-3:8}
power=I.copy()
for k in range(28):
    assert int(np.trace(power))==sum(m*e**k for e,m in spectrum.items())
    # Use object integers to avoid overflow at 6**27.
    if k<27:power=np.asarray(power,dtype=object)@np.asarray(A,dtype=object)
Pnum=(A-3*I)@A@(A+3*I)
assert np.array_equal(Pnum,6*np.ones((27,27),dtype=np.int64))
# Orbit decomposition for multiplication by 3.
seen=set();orbits=[]
for v in states:
    if v in seen:continue
    orbit=[v,add(v,hs[3]),add(v,hs[3],2)]
    assert len(set(orbit))==3
    seen.update(orbit);orbits.append(orbit)
assert len(orbits)==9
# Every CRT cyclotomic root is retained from original source.
assert len(ROOTS)==8 and all((n*n+n+1)%N==0 for n in ROOTS.values())
# Exact finite 369 identities for weight n^2 (cutoff 9N).
M=9*N
def finite(cut,condition):
    vec=[0]*27
    for n in range(1,cut+1):
        if math.gcd(n,N)==1 and condition(n):vec[idx[label(n)]]+=n*n
    return np.array(vec,dtype=object)
B=finite(M,lambda n:True); C=finite(M,lambda n:n%3!=0)
assert np.array_equal(B,C+9*Ts[3]@finite(M//3,lambda n:True))
F=[finite(M,lambda n,j=j:n%9==j) for j in (3,6,0)]
assert np.array_equal(F[2],81*(Ts[3]@Ts[3])@finite(M//9,lambda n:True))
assert np.array_equal(sum(F),9*Ts[3]@finite(M//3,lambda n:True))
# Numerical analytic continuation by Euler-Maclaurin for Hurwitz zeta.
# B_v(s)=N^(-s) sum_{a:label(a)=v} zeta(s,a/N).
# Direct 369 channel sums use modulus 9*N. Independent control: mpmath zeta.
mp.mp.dps=45
arr=np.array(units,dtype=np.int64)
classes=np.array([idx[labels[n]] for n in units],dtype=np.int64)
bern=[float(mp.bernoulli(2*k)/mp.factorial(2*k)) for k in range(1,13)]
def hurwitz_em(s,a,terms=64):
    a=np.asarray(a,dtype=np.float64)
    out=np.zeros(len(a),dtype=np.complex128)
    for n in range(terms):out+=np.exp(-s*np.log(a+n))
    x=a+terms; lx=np.log(x)
    out+=np.exp((1-s)*lx)/(s-1)+0.5*np.exp(-s*lx)
    rising=1+0j;length=0
    for k,b in enumerate(bern,1):
        while length<2*k-1:rising*=s+length;length+=1
        out+=b*rising*np.exp((-s-2*k+1)*lx)
    return out
def residue_vector(s,mod,res,terms=64):
    vals=np.exp(-s*math.log(mod))*hurwitz_em(s,res/mod,terms)
    return np.bincount(classes,weights=vals.real,minlength=27)+1j*np.bincount(classes,weights=vals.imag,minlength=27)
residues9={j:arr+N*((j-arr)*pow(N,-1,9)%9) for j in (3,6,0)}
results=[]
slist=[('control_4',4+0j),('control_offline_left',complex(.4,14.134725141734694)),('control_offline_right',complex(.6,14.134725141734694))]
slist += [(f'zero_{i}',complex(mp.zetazero(i))) for i in range(1,21)]
for name,s in slist:
    b=residue_vector(s,N,arr)
    b2=residue_vector(s,N,arr,128)
    direct={j:residue_vector(s,9*N,v) for j,v in residues9.items()}
    u=3**(-s)
    expected=complex(mp.zeta(s))*math.prod(1-p**(-s) for p in P)
    principal=sum(b); direct_principal=(Pnum@b/162)[0]*27
    err={"name":name,"s":[s.real,s.imag],
         "zeta_principal_error":abs(principal-expected),
         "principal_projector_error":abs(direct_principal-expected),
         "hurwitz_refinement_error":float(np.max(abs(b-b2))),
         "A9_vector_error":float(np.max(abs(direct[0]-u*u*(Ts[3]@Ts[3])@b))),
         "A369_vector_error":float(np.max(abs(direct[3]+direct[6]+direct[0]-u*Ts[3]@b))),
         "principal_369_cancellation":abs(sum(direct[3])+sum(direct[6])),
         "principal_A9_magnitude":abs(sum(direct[0])),
         "principal_magnitude":abs(principal),"full_vector_norm":float(np.linalg.norm(b)),
         "equilibrium_3":3*abs(u)**2}
    assert max(err[k] for k in ('zeta_principal_error','principal_projector_error','hurwitz_refinement_error','A9_vector_error','A369_vector_error'))<2e-10,err
    if name.startswith('zero_'):assert max(err['principal_369_cancellation'],err['principal_A9_magnitude'],err['principal_magnitude'])<2e-10,err
    results.append(err)
    print(name,'principal residual %.3e  vector 369 residual %.3e'%(err['zeta_principal_error'],err['A369_vector_error']),flush=True)
sources=[{'file':x.name,'sha256':hashlib.sha256(x.read_bytes()).hexdigest()} for x in sorted((BASE/'sources').iterdir()) if x.is_file()]
out={'modulus':N,'local_order3_roots':r,'unit_count':len(units),'state_count':27,'units_per_state':576,'translation_labels':hs,'basis_coordinates':{str(k):v for k,v in coords.items()},'order3_orbits':orbits,'spectrum':spectrum,'prime_root_count':len(ROOTS),'adjacency_match_entries':729,'unit_translation_checks':3*len(units),'principal_projector':'(A-3I)A(A+3I)/162 = J/27','direct_369_numeric_cases':results,'sources':sources}
(BASE/'results.json').write_text(json.dumps(out,indent=2))
print('PASS: all integer and numerical checks')
