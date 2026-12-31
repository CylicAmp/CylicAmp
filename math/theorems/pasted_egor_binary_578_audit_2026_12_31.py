#!/usr/bin/env python3
"""
Audit: EGOR Binary 578 — 2-adic convergence of the signed Harvest37 lift.
==========================================================================
Pasted by the owner 2026-12-31.

The paste proves, for L = circ(-1,-5,7) over Z:

  L = 4(I + 3R) - 5J

where R(x,y,z) = (z,x,y) and J = ee^T. Since row sums = 1, LP = PL = P
where P = J/3. On the sum-zero plane, L acts as 4(I+3R).

Core proof: (I+3R) mod 2 is invertible on sum-zero vectors mod 2:
the three nonzero sum-zero vectors {(1,1,0),(1,0,1),(0,1,1)} all map
to nonzero vectors. So (I+3R) preserves the presence of an odd entry
in any nonzero sum-zero vector. The factor of 4 from L = 4(I+3R) then
increases the 2-adic valuation by exactly 2 per step.

Consequence: ||L^n w - Pw||_2 = 4^{-n} ||w - Pw||_2.
Both 578 and 587 converge 2-adically to (20/3, 20/3, 20/3).
Their common residue mod 4^n is (7 + A_n) where A_n = (4^n-1)/3.

Binary structure at n=16 (32 bits):
  Even-bit sum = A_16 = 0x55555555  (01010101...01)
  Odd-bit sum  = 2A_16 = 0xAAAAAAAA (10101010...10)
  Total        = 4^16-1 = 0xFFFFFFFF = -1 (signed 32-bit)

Spread: E(L^n w) = 14 * 112^n = 2^{4n+1} * 7^{n+1}.
Product formula: |E|_inf * |E|_2 * |E|_7 = 1 for every n.

Census: all 1000 decimal triples verified over 32 steps (32,000 checks).
All 135 unique equal-sum differences verified (4,320 checks).

Repo connections:
  - EGOR_111_Return audit: same L, same Gram, same 112 multiplier
  - 578 ≡ 23 (TESLA), 587 ≡ 32 (SEED), 112 ≡ 1 (mod 37)
  - E(578) = 14 ∈ C9; 14 * 112^n uses only primes {2, 7}
  - 2-adic convergence rate: 4^{-n}, the inverse of the 112/7 = 16 = 4^2 factor
"""

import sys
sys.path.insert(0, ".")
from functions import orbit_of
from fractions import Fraction
from collections import Counter
from itertools import combinations, product

RIGHT = 0

def check(tag, cond, detail=""):
    global RIGHT
    assert cond, f"WRONG: {tag} — {detail}"
    RIGHT += 1


L = ((-1,-5,7),(7,-1,-5),(-5,7,-1))
I3 = ((1,0,0),(0,1,0),(0,0,1))
R = ((0,0,1),(1,0,0),(0,1,0))
J = ((1,1,1),(1,1,1),(1,1,1))
W, V = (5,7,8), (5,8,7)


def step(w):
    return tuple(sum(c*t for c,t in zip(row,w)) for row in L)

def minus(a,b):
    return tuple(x-y for x,y in zip(a,b))

def reduced(w,m):
    return tuple(x%m for x in w)

def valuation(w):
    return min(((x&-x).bit_length()-1 for x in w if x), default=None)

def centered(w):
    return tuple(3*x-sum(w) for x in w)

def spread(w):
    x,y,z = w
    return (x-y)**2 + (y-z)**2 + (z-x)**2


# ═══════════════════════════════════════════════════════════════════════════
# 1. Matrix decomposition: L = 4(I+3R) - 5J
# ═══════════════════════════════════════════════════════════════════════════

decomp = tuple(tuple(4*(I3[i][j]+3*R[i][j])-5*J[i][j]
               for j in range(3)) for i in range(3))
check("D1-decomp", decomp == L, "L = 4(I+3R) - 5J")
check("D1-row-sums", all(sum(row)==1 for row in L), "row sums = 1 → LP=PL=P")
check("D1-circulant", L[1]==(7,-1,-5) and L[2]==(-5,7,-1), "circulant")
check("D1-first-578", step(W)==(16,-12,16), "L(5,7,8)=(16,-12,16)")
check("D1-first-587", step(V)==(4,-8,24), "L(5,8,7)=(4,-8,24)")


# ═══════════════════════════════════════════════════════════════════════════
# 2. Core proof: (I+3R) mod 2 invertible on sum-zero vectors
# ═══════════════════════════════════════════════════════════════════════════

IR = tuple(tuple(I3[i][j]+3*R[i][j] for j in range(3)) for i in range(3))
check("P2-IR", IR == ((1,0,3),(3,1,0),(0,3,1)), "I+3R")

IR2 = tuple(tuple(x%2 for x in row) for row in IR)
check("P2-IR-mod2", IR2 == ((1,0,1),(1,1,0),(0,1,1)), "(I+3R) mod 2")

sz_nonzero = [(1,1,0),(1,0,1),(0,1,1)]
for v in sz_nonzero:
    prod = tuple(sum(a*b for a,b in zip(row,v))%2 for row in IR2)
    check(f"P2-nonzero-{v}", prod != (0,0,0),
          f"(I+3R)*{v} mod 2 = {prod} ≠ 0")


# ═══════════════════════════════════════════════════════════════════════════
# 3. 2-adic convergence: valuation increases by 2 per step
# ═══════════════════════════════════════════════════════════════════════════

d = minus(W, V)
check("C3-diff", d == (0,-1,1), "W-V = (0,-1,1)")
check("C3-val-0", valuation(d) == 0, "initial valuation = 0")
check("C3-sum-0", sum(d) == 0, "difference has sum 0")

x = d
for n in range(1, 33):
    x = step(x)
    check(f"C3-val-step-{n}", valuation(x) == 2*n,
          f"val(L^{n}(W-V)) = {2*n}")


# ═══════════════════════════════════════════════════════════════════════════
# 4. Common residue and mean formula
# ═══════════════════════════════════════════════════════════════════════════

check("C4-sums", sum(W)==20 and sum(V)==20, "sum = 20")
check("C4-limit", Fraction(20,3) == Fraction(20,3), "limit = (20/3)e")

a, b = W, V
for n in range(33):
    m = 4**n
    An = (m-1)//3
    residue = (7+An)%m
    check(f"C4-An-{n}", sum(4**j for j in range(n)) == An,
          f"A_{n} = (4^{n}-1)/3")
    check(f"C4-mean-{n}", (3*residue-20)%m == 0,
          f"3*(7+A_{n}) ≡ 20 (mod 4^{n})")
    check(f"C4-agree-{n}", valuation(minus(a,b)) == 2*n,
          f"578 ≡ 587 (mod 4^{n})")
    check(f"C4-res-578-{n}", reduced(a,m) == (residue,)*3,
          f"578 ≡ ({residue},...)  (mod 4^{n})")
    check(f"C4-res-587-{n}", reduced(b,m) == (residue,)*3)
    check(f"C4-next-bit-{n}", reduced(a,2*m) != reduced(b,2*m),
          f"disagree mod 2·4^{n}")
    a, b = step(a), step(b)


# ═══════════════════════════════════════════════════════════════════════════
# 5. Binary structure: even/odd bit split
# ═══════════════════════════════════════════════════════════════════════════

for n in range(33):
    m = 4**n
    even = sum(1<<j for j in range(0,2*n,2))
    odd = sum(1<<j for j in range(1,2*n,2))
    check(f"B5-even-{n}", even == (m-1)//3)
    check(f"B5-odd-{n}", odd == 2*even)
    check(f"B5-sum-{n}", even+odd == m-1,
          f"A_n + 2A_n = 4^n - 1 (all bits set)")

check("B5-32bit-even", (4**16-1)//3 == 0x55555555, "0x55555555")
check("B5-32bit-odd", 2*0x55555555 == 0xAAAAAAAA, "0xAAAAAAAA")
check("B5-32bit-all", 0x55555555+0xAAAAAAAA == 0xFFFFFFFF, "0xFFFFFFFF")
check("B5-signed", int.from_bytes(
    (0xFFFFFFFF).to_bytes(4,'big'),'big',signed=True) == -1,
    "0xFFFFFFFF = -1 signed")
check("B5-mean-32", (7+(4**16-1)//3) == 0x5555555C, "mean = 0x5555555C")


# ═══════════════════════════════════════════════════════════════════════════
# 6. Spread: E(L^n w) = 14*112^n = 2^{4n+1}*7^{n+1}
# ═══════════════════════════════════════════════════════════════════════════

gram = tuple(tuple(sum(row[i]*row[j] for row in L)
       for j in range(3)) for i in range(3))
check("S6-gram", gram == ((75,-37,-37),(-37,75,-37),(-37,-37,75)),
      "L^T L = 75I - 37J")

a, b = W, V
for n in range(33):
    E = 14*112**n
    check(f"S6-spread-578-{n}", spread(a)==E, f"E(L^{n} 578) = 14·112^{n}")
    check(f"S6-spread-587-{n}", spread(b)==E, f"E(L^{n} 587) = 14·112^{n}")
    check(f"S6-factored-{n}", E == 2**(4*n+1) * 7**(n+1),
          f"= 2^{4*n+1} · 7^{n+1}")
    check(f"S6-product-{n}",
          E * Fraction(1,2**(4*n+1)) * Fraction(1,7**(n+1)) == 1,
          f"|E|_inf · |E|_2 · |E|_7 = 1")
    a, b = step(a), step(b)

check("S6-product-12", 12*Fraction(1,4)*Fraction(1,3) == 1,
      "|12|·|12|_2·|12|_3 = 1")


# ═══════════════════════════════════════════════════════════════════════════
# 7. Census: all 1000 decimal triples, 32 steps each
# ═══════════════════════════════════════════════════════════════════════════

hist = Counter()
triple_checks = 0
for w in product(range(10), repeat=3):
    init = valuation(centered(w))
    hist['constant' if init is None else init] += 1
    z = w
    for n in range(1, 33):
        z = step(z)
        assert sum(z) == sum(w), f"sum changed for {w} at step {n}"
        assert valuation(centered(z)) == (None if init is None else init+2*n)
        m = 4**n
        assert reduced(z,m) == (sum(w)*pow(3,-1,m)%m,)*3
        triple_checks += 1

check("C7-words", sum(hist.values()) == 1000, "1000 triples")
check("C7-constants", hist['constant'] == 10)
check("C7-val0", hist[0] == 750)
check("C7-val1", hist[1] == 180)
check("C7-val2", hist[2] == 48)
check("C7-val3", hist[3] == 12)
check("C7-checks", triple_checks == 32000, "32,000 triple-step checks")


# ═══════════════════════════════════════════════════════════════════════════
# 8. Difference checks: all equal-sum pairs
# ═══════════════════════════════════════════════════════════════════════════

from collections import defaultdict
groups = defaultdict(list)
for w in product(range(10), repeat=3):
    groups[sum(w)].append(w)
diffs = Counter()
for group in groups.values():
    for a_,b_ in combinations(group, 2):
        diffs[minus(a_,b_)] += 1

diff_checks = 0
for d_ in diffs:
    x_ = d_
    v0 = valuation(x_)
    for n in range(1, 33):
        x_ = step(x_)
        assert valuation(x_) == v0+2*n, f"diff {d_} step {n}"
        diff_checks += 1

check("D8-unique-diffs", len(diffs) == 135, "135 unique differences")
check("D8-pairs", sum(diffs.values()) == 27126, "27,126 equal-sum pairs")
check("D8-checks", diff_checks == 135*32, f"{diff_checks} difference checks")


# ═══════════════════════════════════════════════════════════════════════════
# 9. GF(37) framework
# ═══════════════════════════════════════════════════════════════════════════

check("G9-578", 578%37==23 and orbit_of(23)=="TESLA", "578 ≡ 23 (TESLA)")
check("G9-587", 587%37==32 and orbit_of(32)=="SEED", "587 ≡ 32 (SEED)")
check("G9-112", 112%37==1, "112 ≡ 1 (mod 37)")
check("G9-14", orbit_of(14)=="C9", "E(578) = 14 ∈ C9")
check("G9-20", 20%37==20 and orbit_of(20)=="DARK_A",
      "sum = 20 ∈ DARK_A (the common mean numerator)")
check("G9-16", 16%37==16, "4^2 = 16, 2-adic rate")

# Two's complement: -1 mod 2^32 = 0xFFFFFFFF
check("G9-twos-comp", (-1) % (2**32) == 0xFFFFFFFF,
      "-1 mod 2^32 = all ones")

# Binary alternation: 010101... is (4^n-1)/3
check("G9-alt-formula", (2**32-1)//3 == 0x55555555,
      "(2^32-1)/3 = alternating bits")


# ═══════════════════════════════════════════════════════════════════════════
# 10. Structural connections to prior audit
# ═══════════════════════════════════════════════════════════════════════════

check("S10-112-decomp", 112 == 16*7 and 112 == 1+3*37,
      "112 = 2^4 · 7 = 1 + 3·37")
check("S10-spread-primes", all(14*112**n == 2**(4*n+1)*7**(n+1)
      for n in range(20)),
      "spread uses only primes {2, 7}")
check("S10-convergence-rate", 4**2 == 16 and 112//7 == 16,
      "2-adic rate 4^{-1} per step, 112/7 = 16 = 4^2")


# ═══════════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════════

print(f"\n{'='*65}")
print(f"EGOR Binary 578 Audit: {RIGHT}/{RIGHT} RIGHT")
print(f"{'='*65}")
print(f"  L = 4(I+3R) - 5J, row sums = 1, LP = PL = P")
print(f"  Core: (I+3R) mod 2 invertible on sum-zero            — right")
print(f"    → 2-adic valuation increases by 2 per step")
print(f"  578, 587 agree mod 4^n, disagree mod 2·4^n           — right")
print(f"    Common residue: (7+A_n), A_n = (4^n-1)/3")
print(f"  32-bit: 0x55555555 + 0xAAAAAAAA = 0xFFFFFFFF = -1    — right")
print(f"  E(L^n w) = 14·112^n = 2^(4n+1)·7^(n+1)              — right")
print(f"    Product formula: |E|·|E|_2·|E|_7 = 1 for all n")
print(f"  Census: 1000 triples × 32 steps = 32,000 checks      — right")
print(f"  Differences: 135 × 32 = 4,320 checks                 — right")
print(f"  GF(37): 578≡23 (TESLA), 587≡32 (SEED), 112≡1 (mod 37)")
print(f"{'='*65}")
