#!/usr/bin/env python3
"""
Audit: EGOR Unified Bridge — base-10 modular arithmetic, recurrences, substitutions.
====================================================================================
Pasted by the owner 2026-12-31 (synthesis document).

The paste unifies the session's work: (+4/−5) wrap, mirror sums, 142857/333
closures, 123–246–369 matrix, split-pair mod 99, Fibonacci/Tribonacci words.

Key claims:
1.  10^3 − 1 = 999 = 3^3 × 37 is the structural root.
2.  (+4) on {1..9} visits all 9 states (gcd(4,9)=1), cycle from 5:
    5→9→4→8→3→7→2→6→1→5.
3.  Reversal: 10a+b vs 10b+a, gap = 9(a−b). DR preserved.
4.  54+57 = 111. Scale by 7: 378+399 = 777. Preserves 0 mod 37, DR 3.
5.  999,999 = 7 × 142,857 = 27 × 37 × 1001.
    142,857 = 429 × 333. All 6 rotations ≡ 0 mod 37, 0 mod 333.
    Rotations mod 21 visit {3,6,9,12,15,18} (all nonzero multiples of 3).
6.  100 ≡ 1 mod 99, 1000 ≡ 1 mod 999. Split-pair: 9999→99+99=198≡0 mod 99.
7.  42 = 2·3·7. 42·2^k never ≡ 0 mod 333 (one factor of 3, need two; no 37).
8.  Tribonacci Pisano: π_T(9) = 39, π_T(333) = 18,291.
    Seed (123,246,369) compresses both by factor 3: periods 13 and 6,097.
9.  123 = 3 × 41.

Repo connections:
  - EGOR_1248_Cuts: block sums via 10a+b ≡ a+b mod 9, 999 = 27×37
  - EGOR_1248_Doubling: D^6=id on {1..9}, 999≡0 mod 37
  - EGOR_Binary_578: 2-adic convergence of Harvest37 lift
  - EGOR_111_Return: L = circ(−1,−5,7), 112 = 1+3×37
"""

import sys
sys.path.insert(0, ".")
from functions import orbit_of
from itertools import combinations

RIGHT = 0

def check(tag, cond, detail=""):
    global RIGHT
    assert cond, f"WRONG: {tag} — {detail}"
    RIGHT += 1


def r(n):
    return 1 + (n - 1) % 9


# ═══════════════════════════════════════════════════════════════════════════
# 1. Core factorization: 999 = 3^3 × 37
# ═══════════════════════════════════════════════════════════════════════════

check("F1-999", 999 == 3**3 * 37)
check("F1-10cubed", 10**3 - 1 == 999)
check("F1-999999", 999999 == 7 * 142857)
check("F1-999999b", 999999 == 27 * 37 * 1001)
check("F1-1001", 1001 == 7 * 11 * 13)
check("F1-142857", 142857 == 429 * 333)
check("F1-333", 333 == 9 * 37)


# ═══════════════════════════════════════════════════════════════════════════
# 2. (+4 / −5) wrap on {1..9}
# ═══════════════════════════════════════════════════════════════════════════

check("W2-gcd", __import__('math').gcd(4, 9) == 1, "gcd(4,9) = 1")
check("W2-equiv", 4 % 9 == (-5) % 9, "+4 ≡ −5 mod 9")

cycle = []
x = 5
for _ in range(9):
    cycle.append(x)
    x = r(x + 4)
check("W2-cycle", cycle == [5, 9, 4, 8, 3, 7, 2, 6, 1],
      f"got {cycle}")
check("W2-return", r(1 + 4) == 5, "returns to start")
check("W2-all9", sorted(cycle) == list(range(1, 10)), "visits all 9")


# ═══════════════════════════════════════════════════════════════════════════
# 3. Mirror pairs and reversal
# ═══════════════════════════════════════════════════════════════════════════

for a in range(1, 10):
    for b in range(0, 10):
        check(f"M3-mod9-{a}{b}", (10*a + b) % 9 == (a + b) % 9)

for a in range(1, 10):
    for b in range(1, 10):
        check(f"M3-rev-{a}{b}", (10*a + b) - (10*b + a) == 9*(a - b))


# ═══════════════════════════════════════════════════════════════════════════
# 4. Scaling: 54+57=111, ×7 → 378+399=777
# ═══════════════════════════════════════════════════════════════════════════

check("S4-sum", 54 + 57 == 111)
check("S4-scale", 54*7 == 378)
check("S4-scale2", 57*7 == 399)
check("S4-sum7", 378 + 399 == 777)
check("S4-mod37-111", 111 % 37 == 0)
check("S4-mod37-777", 777 % 37 == 0)
check("S4-dr111", r(1 + 1 + 1) == 3)
check("S4-dr777", r(7 + 7 + 7) == 3)
check("S4-mod7", 777 % 7 == 0)


# ═══════════════════════════════════════════════════════════════════════════
# 5. 142857 rotations
# ═══════════════════════════════════════════════════════════════════════════

s = "142857"
rotations = [int(s[i:] + s[:i]) for i in range(6)]
check("R5-count", len(rotations) == 6)
check("R5-multiples", sorted(rotations) == sorted(k * 142857 for k in range(1, 7)))

for i, rot in enumerate(rotations):
    check(f"R5-mod37-{i}", rot % 37 == 0)
    check(f"R5-mod333-{i}", rot % 333 == 0)

mod21 = sorted(rot % 21 for rot in rotations)
check("R5-mod21", mod21 == [3, 6, 9, 12, 15, 18],
      f"nonzero multiples of 3 mod 21")


# ═══════════════════════════════════════════════════════════════════════════
# 6. Congruences: 100 ≡ 1 mod 99, 1000 ≡ 1 mod 999
# ═══════════════════════════════════════════════════════════════════════════

check("C6-100", 100 % 99 == 1)
check("C6-1000", 1000 % 999 == 1)
check("C6-9999-split", 99 + 99 == 198)
check("C6-198-mod99", 198 % 99 == 0)
check("C6-10a+b",
      all((10*a + b) % 9 == (a + b) % 9 for a in range(1,10) for b in range(10)))

for N in [7512, 4875, 9999]:
    a, b = divmod(N, 100)
    check(f"C6-split-{N}", N % 99 == (a + b) % 99,
          f"N≡a+b mod 99: {N}≡{a}+{b}={a+b}")


# ═══════════════════════════════════════════════════════════════════════════
# 7. 42·2^k never ≡ 0 mod 333
# ═══════════════════════════════════════════════════════════════════════════

check("N7-42", 42 == 2 * 3 * 7)
check("N7-333", 333 == 3**2 * 37)

def v3(n):
    """3-adic valuation"""
    if n == 0:
        return float('inf')
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v

for k in range(200):
    val = 42 * 2**k
    check(f"N7-k{k}", val % 333 != 0)
    if k < 5:
        check(f"N7-v3-{k}", v3(val) == 1, "exactly one factor of 3")


# ═══════════════════════════════════════════════════════════════════════════
# 8. Tribonacci Pisano periods
# ═══════════════════════════════════════════════════════════════════════════

def trib_pisano(m):
    a, b, c = 0, 0, 1
    for period in range(1, 100000):
        a, b, c = b, c, (a + b + c) % m
        if (a, b, c) == (0, 0, 1):
            return period
    return None

pi9 = trib_pisano(9)
check("T8-pi9", pi9 == 39, f"π_T(9) = {pi9}")

pi333 = trib_pisano(333)
check("T8-pi333", pi333 == 18291, f"π_T(333) = {pi333}")

a, b, c = 123 % 9, 246 % 9, 369 % 9
start = (a, b, c)
for period in range(1, 1000):
    a, b, c = b, c, (a + b + c) % 9
    if (a, b, c) == start:
        break
check("T8-compressed-9", period == 13, f"compressed period mod 9 = {period}")
check("T8-factor-9", 39 // 13 == 3, "compression factor = 3")

a, b, c = 123 % 333, 246 % 333, 369 % 333
start = (a, b, c)
for period in range(1, 100000):
    a, b, c = b, c, (a + b + c) % 333
    if (a, b, c) == start:
        break
check("T8-compressed-333", period == 6097, f"compressed period mod 333 = {period}")
check("T8-factor-333", 18291 // 6097 == 3, "compression factor = 3")

check("T8-123", 123 == 3 * 41)


# ═══════════════════════════════════════════════════════════════════════════
# 9. GF(37) framework on key values
# ═══════════════════════════════════════════════════════════════════════════

gf37 = [
    (111, 0, "SEAM"), (333, 0, "SEAM"), (999, 0, "SEAM"),
    (142857, 0, "SEAM"), (777, 0, "SEAM"),
    (42, 5, "CAS_EXT"), (54, 17, "NQR17"), (57, 20, "DARK_A"),
]
for val, mod37, orb in gf37:
    check(f"G9-{val}", val % 37 == mod37)
    if mod37 > 0:
        check(f"G9-orb-{val}", orbit_of(mod37) == orb,
              f"{val} mod 37 = {mod37} ∈ {orb}")


# ═══════════════════════════════════════════════════════════════════════════
# 10. Structural identities (table cross-checks)
# ═══════════════════════════════════════════════════════════════════════════

check("T10-dr-preserve",
      all(r(10*a + b) == r(a + b) for a in range(1,10) for b in range(0,10)),
      "DR(10a+b) = DR(a+b)")

check("T10-dr3-dr6",
      all(r(r(a) + r(b)) == r(9) for a in range(100,1000) for b in range(100,1000)
          if r(a)==3 and r(b)==6 and a < 103 and b < 106),
      "DR 3 + DR 6 → DR 9")

check("T10-42-84-mod21", (42 + 84) % 21 == 0, "42+84 = 126 ≡ 0 mod 21")

check("T10-cross-sums",
      42 + 12 == 54 and 21 + 24 == 45,
      "cross-sums from paste")

check("T10-99-mod37", 99 % 37 == 25)
check("T10-99-orbit", orbit_of(25) == "SA_ST_B")


# ═══════════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════════

print(f"\n{'='*65}")
print(f"EGOR Unified Bridge Audit: {RIGHT}/{RIGHT} RIGHT")
print(f"{'='*65}")
print(f"  999 = 3^3 × 37, 999999 = 7×142857 = 27×37×1001       — right")
print(f"  (+4/−5) cycle visits all 9 states, gcd(4,9) = 1       — right")
print(f"  Mirror reversal gap = 9(a−b), DR preserved             — right")
print(f"  54+57=111, ×7→777: 0 mod 37, DR 3, 0 mod 7            — right")
print(f"  142857 rotations: all 0 mod 37, 0 mod 333              — right")
print(f"    mod 21 set = {{3,6,9,12,15,18}}                       — right")
print(f"  100≡1 mod 99, 1000≡1 mod 999, split-pair works         — right")
print(f"  42·2^k never 0 mod 333 (v₃=1 always)                   — right")
print(f"  π_T(9)=39, π_T(333)=18291                              — right")
print(f"    Seed (123,246,369) compresses both by 3: 13 and 6097 — right")
print(f"  GF(37): 111,333,999,142857,777 all SEAM (≡0)           — right")
print(f"{'='*65}")
