from pathlib import Path
from math import gcd, log
from collections import Counter
import json, numpy as np
import mpmath as mp
from scipy.special import zeta
from sympy import primerange
M=333; X=1000000
A={pow(2,i,9):i for i in range(6)}; B={pow(2,i,37):i for i in range(36)}
U=[x for x in range(M) if gcd(x,M)==1]
def coord(x):
    a,b=A[x%9],B[x%37];return (b-a)%6,b%4
cells={(j,k):[x for x in U if coord(x)==(j,k)] for j in range(6) for k in range(4)}
assert all(len(v)==9 for v in cells.values())
assert all(coord(x*y%M)==tuple((a+b)%m for a,b,m in zip(coord(x),coord(y),(6,4))) for x in U for y in U)
assert all(coord(2*x%M)==(coord(x)[0],(coord(x)[1]+1)%4) for x in U)
assert all(coord(-x%M)==((coord(x)[0]+3)%6,(coord(x)[1]+2)%4) for x in U)
H={pow(12,i,37) for i in range(9)}
assert all((x%37 in H)==(coord(x)[1]==0) for x in U)
for x in U: assert (37*(x%9)+297*(x%37))%M==x
old=json.loads((Path(__file__).parents[1]/'p34/results.json').read_text())
for j in range(6):
    s=set(sum([cells[j,k] for k in range(4)],[])); c=Counter((y-x)%M for x in s for y in s)
    assert [c[d] for d in range(M)]==old['autocorrelation'][j]
P=list(primerange(2,X+1)); count=np.zeros((6,4),dtype=np.int64); powers=np.zeros((6,4),dtype=np.int64); weight=np.zeros((6,4))
excluded=0.; total=0.; pp=0
for p in P:
    if gcd(p,M)==1: count[coord(p)]+=1
    n=p
    while n<=X:
        w=log(p)/n**2; total+=w;pp+=1
        if gcd(p,M)==1: powers[coord(n)]+=1;weight[coord(n)]+=w
        else: excluded+=w
        n*=p
assert int(count.sum())==len(P)-2
assert int(powers.sum())+sum(1 for p in (3,37) for k in range(1,30) if p**k<=X)==pp
# Independent analytic channel evaluation via Hurwitz zeta and its derivative at s=2.
mp.mp.dps=35
hz=np.array([float(mp.zeta(2,mp.mpf(x)/M))/M**2 for x in U]); dhz=np.array([float(mp.diff(lambda s: mp.zeta(s,mp.mpf(x)/M),2))/M**2-log(M)*v for x,v in zip(U,hz)])
F=np.array([[np.exp(2j*np.pi*(h*coord(x)[0]/6+t*coord(x)[1]/4)) for x in U] for h in range(6) for t in range(4)])
L=F@hz; Lp=F@dhz; analytic=(-Lp/L).reshape(6,4)
trunc=np.fft.ifft2(weight)*24
err=float(np.max(np.abs(analytic-trunc)))
bound=(log(X)+1)/X
assert err<bound
recon=np.fft.fft2(analytic).real/24
assert np.max(np.abs(recon-weight))<bound
zeta_ld=float(-mp.diff(mp.zeta,2)/mp.zeta(2)); removed=sum(log(p)/(p*p-1) for p in (3,37))
assert abs(analytic[0,0].real+removed-zeta_ld)<1e-12
assert abs(total-zeta_ld)<bound
# P14 core exact decomposition in the refined channel partition.
michael={str(x):coord(x) for x in (1,10,64)}
r=dict(modulus=M,cutoff=X,source='CyclicAmp unified handoff Dec 2: CRT-333 and four spectral channels; P14 Michael filter; P34 autocorrelations',cell_sizes={f'{j},{k}':len(v) for (j,k),v in cells.items()},cells={f'{j},{k}':v for (j,k),v in cells.items()},group_law_checks=len(U)**2,old_correlation_entries_replayed=6*M,prime_counts=count.tolist(),prime_power_counts=powers.tolist(),total_primes=len(P),total_prime_powers=pp,weighted_prime_powers=weight.tolist(),analytic_cell_weights=recon.tolist(),channel_tail_bound=bound,max_channel_error=err,max_cell_error=float(np.max(abs(recon-weight))),principal_channel=float(analytic[0,0].real),excluded_euler_terms=removed,zeta_log_derivative=zeta_ld,finite_total=total,michael_cells=michael,analytic_channels=[{'h':h,'t':t,'real':float(analytic[h,t].real),'imag':float(analytic[h,t].imag)} for h in range(6) for t in range(4)])
Path(__file__).with_name('results.json').write_text(json.dumps(r,indent=2))
print(json.dumps({k:v for k,v in r.items() if k not in ('cells','cell_sizes','analytic_channels','weighted_prime_powers','analytic_cell_weights')},indent=2))
