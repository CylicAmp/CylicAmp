#!/usr/bin/env python3
"""Exact four-character mod-37 projection combined with the 27 cubic channels."""
from math import gcd
from collections import Counter
from itertools import product
from pathlib import Path
import json
N=18907; primes=(7,37,73); roots=(4,26,64)
log={pow(2,k,37):k for k in range(36)}
assert len(log)==36
H9={a for a in log if log[a]%4==0}
H12={a for a in log if pow(a,12,37)==1}
assert H9=={1,7,9,10,12,16,26,33,34}
assert H9&H12=={1,10,26}
moduli=(3,3,3,4)
def label(n):
    return tuple((1,r,r*r%p).index(pow(n,(p-1)//3,p)) for p,r in zip(primes,roots))+(log[n%37]%4,)
units=[n for n in range(1,N) if gcd(n,N)==1]
labels={n:label(n) for n in units}
counts=Counter(labels.values())
assert len(counts)==108 and set(counts.values())=={144}
h=label(3); assert h==(2,2,0,2)
def shift(v,k=1):return tuple((a+k*b)%m for a,b,m in zip(v,h,moduli))
for n in units:
    assert labels[(3*n)%N]==shift(labels[n])
    x=labels[n]
    assert (x==(0,0,0,0))==(pow(n,2,7)==1 and n%37 in {1,10,26} and pow(n,24,73)==1)
seen=set(); cycles=[]
for v in counts:
    if v in seen:continue
    cycle=[shift(v,k) for k in range(6)]
    assert len(set(cycle))==6 and shift(v,6)==v
    seen.update(cycle);cycles.append(cycle)
assert len(cycles)==18 and len(seen)==108
result={'H9_mod37':sorted(H9),'H12_mod37':sorted(H12),'intersection_H3':sorted(H9&H12),'channels':108,'units_per_channel':144,'kernel_size':counts[(0,0,0,0)],'multiplication_by_3_label':h,'multiplication_by_3_order':6,'cycle_count':len(cycles),'unit_checks':len(units),'cycles':cycles}
Path(__file__).with_name('quartic_results.json').write_text(json.dumps(result,indent=2))
print('PASS:',len(units),'units;',len(counts),'channels of',next(iter(counts.values())),'units;',len(cycles),'six-cycles; H9 intersect H12 =',sorted(H9&H12))
