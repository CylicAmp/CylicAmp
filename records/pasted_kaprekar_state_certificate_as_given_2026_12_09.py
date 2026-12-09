# AS GIVEN: the owner's message of 2026-12-09, a Python file and a stray `p` on the last line (kept; it raises NameError after the checks pass). Unchanged below this header.
# Audit: math/theorems/pasted_kaprekar_state_certificate_audit_2026_12_09.py
"""Exhaustive decimal Kaprekar certificate, retaining leading zeroes."""
from collections import Counter

def gaps(n):
    a,b,c,d = sorted(map(int, f'{n:04d}'), reverse=True)
    return a-d,b-c

def K(n):
    u,v = gaps(n)
    return 999*u+90*v

def transition(u,v):
    return gaps(999*u+90*v)

states = [(u,v) for u in range(1,10) for v in range(u+1)]
rank = {(6,2):0}
for level in range(1,7):
    rank.update({s:level for s in states if s not in rank and rank.get(transition(*s)) == level-1})
assert len(rank)==54
assert transition(6,2)==(6,2)
for s in states:
    if s != (6,2):
        assert rank[transition(*s)]==rank[s]-1
hist = Counter()
for n in range(10000):
    digits=sorted(f'{n:04d}')
    assert K(n)==int(''.join(reversed(digits)))-int(''.join(digits))
    if len(set(digits))==1:
        assert K(n)==0
        continue
    m=n
    for t in range(8):
        if m==6174:
            hist[t]+=1
            break
        assert K(m)%37 == (16*gaps(m)[1])%37
        m=K(m)
    else:
        raise AssertionError(n)
assert [hist[i] for i in range(8)]==[1,383,576,2400,1272,1518,1656,2184]
print('Rank rows (u=1..9, v=0..u):')
for u in range(1,10):print(u, [rank[u,v] for v in range(u+1)])
print('Convergence histogram:', sorted(hist.items()))
print('All checks passed.')

p
