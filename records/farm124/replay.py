"""Exact permanent lift of the neutral-boundary mirror family."""
from itertools import permutations, product
from math import prod
from collections import Counter
import json
P=list(permutations(range(3)))
def permanent(M): return sum(prod(M[i][p[i]] for i in range(3)) for p in P)
def determinant(M): return sum((-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))*prod(M[i][p[i]] for i in range(3)) for p in P)
def matrix(j): return [[1,2,3],[2,5,4],[3-j,1-11*j,6+15*j]]
def word(a,b): return 99*a+10*b+9
def root(x): return (x-1)%9+1
def decode(z):
    b=root(z); a=3*(z-10*b-9)%37
    return a,b
def lift(a,b): return (167*(word(a,b)-133))%333
rows=[]; signatures=set(); codes=set(); checks=0
for a,b in product(range(1,9),range(1,10)):
    n=word(a,b); r=int(str(n)[::-1]); z=n%333; j=lift(a,b)
    assert decode(z)==(a,b) and z not in codes
    assert (n%37,r%37) not in signatures
    assert permanent(matrix(j))%333==z and determinant(matrix(j))==-13
    codes.add(z); signatures.add((n%37,r%37))
    for aa,bb,jj in [(a,root(b+6),j+5*(root(b+6)-b)),(a,root(2*b),j+5*(root(2*b)-b)),(9-a,b,j+167*99*(9-2*a))]:
        assert jj%333==lift(aa,bb)
        assert permanent(matrix(jj))%333==word(aa,bb)%333
        assert determinant(matrix(jj))==-13
        checks+=1
    rows.append(dict(a=a,b=b,word=n,mirror=r,delta=n-r,signature=[n%37,r%37],code=z,j=j,permanent=permanent(matrix(j))))
for j in range(333):
    assert permanent(matrix(j))==133+2*j and determinant(matrix(j))==-13
assert len({permanent(matrix(j))%333 for j in range(333)})==333
print(json.dumps(dict(census=rows,distinct_codes=len(codes),distinct_signatures=len(signatures),transition_checks=checks,matrix_checks=333,examples=[r for r in rows if r['word'] in (584,485,178,871)]),indent=2,sort_keys=True))
