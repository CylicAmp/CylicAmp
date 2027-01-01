#!/usr/bin/env python3
"""EGOR exact CRT/cyclotomic graph audit. Python standard library only."""
from itertools import product
from collections import Counter
from math import comb, prod

PRIMES=(7,37,73)
N=prod(PRIMES)

def roots_mod_prime(p):
    return tuple(x for x in range(p) if (x*x+x+1)%p==0)

def crt(residues, moduli=PRIMES):
    n=prod(moduli)
    return sum(a*(n//p)*pow(n//p,-1,p) for a,p in zip(residues,moduli))%n
ROOT_PAIRS=tuple(roots_mod_prime(p) for p in PRIMES)
ROOT_LABELS=tuple(product((0,1),repeat=3))
ROOTS={bits:crt(tuple(ROOT_PAIRS[i][b] for i,b in enumerate(bits))) for bits in ROOT_LABELS}

def adjacency_cayley():
    vertices=list(product(range(3),repeat=3))
    index={v:i for i,v in enumerate(vertices)}
    a=[[0]*27 for _ in range(27)]
    for i,v in enumerate(vertices):
        for axis in range(3):
            for step in (1,-1):
                w=list(v);w[axis]=(w[axis]+step)%3
                a[i][index[tuple(w)]]=1
    return a

def adjacency_cube():
    vertices=list(ROOT_LABELS)
    index={v:i for i,v in enumerate(vertices)}
    a=[[0]*8 for _ in range(8)]
    for i,v in enumerate(vertices):
        for axis in range(3):
            w=list(v);w[axis]^=1
            a[i][index[tuple(w)]]=1
    return a

def trace_powers(a,max_power):
    n=len(a)
    current=[[int(i==j) for j in range(n)] for i in range(n)]
    out=[]
    for _ in range(max_power+1):
        out.append(sum(current[i][i] for i in range(n)))
        current=[[sum(current[i][k]*a[k][j] for k in range(n))
                  for j in range(n)] for i in range(n)]
    return out

def verify_spectrum(a,expected):
    n=len(a)
    assert sum(expected.values())==n
    assert all(a[i][j]==a[j][i] for i in range(n) for j in range(n))
    assert all(a[i][i]==0 for i in range(n))
    traces=trace_powers(a,n)
    for k,t in enumerate(traces):
        assert t==sum(m*(e**k) for e,m in expected.items()),(k,t)
    return traces

def main():
    assert N==18907
    assert ROOT_PAIRS==((2,4),(10,26),(8,64)),ROOT_PAIRS
    assert len(ROOTS)==8 and len(set(ROOTS.values()))==8
    assert all((x*x+x+1)%N==0 for x in ROOTS.values())
    # Completeness: each prime permits exactly two roots and CRT is bijective.
    assert all(len(pair)==2 for pair in ROOT_PAIRS)
    # Each root label differs by one bit exactly when its CRT roots
    # differ at one prime and agree at the other two.
    for b,c in product(ROOT_LABELS,repeat=2):
        differing=sum(x!=y for x,y in zip(b,c))
        modular_differences=sum(ROOTS[b]%p != ROOTS[c]%p for p in PRIMES)
        assert differing==modular_differences
    cayley={6:1,3:6,0:12,-3:8}
    cube={3:1,1:3,-1:3,-3:1}
    ac=adjacency_cayley();aq=adjacency_cube()
    assert all(sum(row)==6 for row in ac)
    assert all(sum(row)==3 for row in aq)
    # Independent character-theoretic multiplicity counts.
    character_eigenvalues=Counter(6-3*sum(t!=0 for t in v)
                                  for v in product(range(3),repeat=3))
    assert dict(character_eigenvalues)==cayley
    cube_eigenvalues=Counter(3-2*sum(v)
                             for v in product((0,1),repeat=3))
    assert dict(cube_eigenvalues)==cube
    tc=verify_spectrum(ac,cayley)
    tq=verify_spectrum(aq,cube)
    assert tc[1]==tq[1]==0
    assert tc[2]==27*6 and tq[2]==8*3
    print('PASS: factorization, 8 CRT roots, graph adjacency, degrees,')
    print('      character spectra and all trace moments through n.')
    print('prime roots:',dict(zip(PRIMES,ROOT_PAIRS)))
    print('CRT roots (bit label -> residue):',sorted(ROOTS.items()))
    print('C3^3 spectrum:',cayley)
    print('Q3 spectrum:',cube)
    print('C3^3 characteristic polynomial: (x-6)(x-3)^6*x^12*(x+3)^8')
    print('Q3 characteristic polynomial: (x-3)(x-1)^3*(x+1)^3*(x+3)')
    print('C3^3 traces k=0..4:',tc[:5])
    print('Q3 traces k=0..4:',tq[:5])

if __name__=='__main__':
    main()
