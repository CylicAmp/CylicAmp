import numpy as np, json, math
from pathlib import Path
L=1332; N=77232917
states=[((12+18*r)%37,3*pow(2,r,37)%37) for r in range(L)]
assert len(set(states))==L
assert all(((x+18)%37,2*u%37)==states[(r+1)%L] for r,(x,u) in enumerate(states))
assert len({(648*a+37*c)%L for a in range(37) for c in range(36)})==L
assert N%L==893 and states[N%L]==(28,35)
assert (pow(2,N,2701)-1)%2701==1244
for b in range(2,101): assert (2*b-1)*(b*b-b+1)==b**3+(b-1)**3
# Exact Mobius sieve and integrated prefix sums at triangular endpoints.
end=2*L-1; X=end*(end+1)//2
mu=np.ones(X+1,dtype=np.int8); mu[0]=0
prime=np.ones(X+1,dtype=bool); prime[:2]=False
for p in range(2,X+1):
 if prime[p]:
  mu[p::p]*=-1
  if p*p<=X: prime[p*p::p]=False; mu[p*p::p]=0
s=np.cumsum(mu,dtype=np.int64); R=np.cumsum(s,dtype=np.int64)-s
v=[int(R[n*(n+1)//2]) for n in range(end+1)]
for n in range(1,40):
 t=n*(n+1)//2; assert v[n]==sum((t-k)*int(mu[k]) for k in range(1,t+1))
rows=[]
for j in range(2):
 w=v[j*L:(j+1)*L]; E=sum(x*x for x in w); h=np.fft.fft(w,norm='ortho'); S=float(np.sum(abs(h)**2)); err=abs(S-E)/max(1,E)
 assert err<1e-12
 assert np.max(abs(np.fft.ifft(h,norm='ortho')-w)) < 1e-12*max(1,max(map(abs,w)))
 rows.append(dict(block=j,exact_energy=E,spectral_energy=S,relative_error=err))
# Negative control: energy conservation does not bound arbitrary inputs.
assert sum((2*x)**2 for x in v)==4*sum(x*x for x in v)
report=dict(status='PASS',orbit_states=L,spectral_indices=L,exponent_reduced=N%L,terminal_state=states[N%L],mersenne_mod_2701=1244,triangular_endpoints=len(v),max_integer=X,blocks=rows,scope='Exact integer arithmetic and floating-point Fourier checks; no asymptotic RH bound')
Path('results.json').write_text(json.dumps(report,indent=2)); print(json.dumps(report,indent=2))
