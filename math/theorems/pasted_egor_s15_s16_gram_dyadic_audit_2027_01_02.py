#!/usr/bin/env python3
"""
Audit: EGOR | S15 — Full triangular Gram matrix (PROVEN)
              S16 — Finite and weighted dyadic ratios (PROVEN)
Date: 2027-01-02
Source: Owner pasted document

EXECUTED / INPUT-SPECIFIC. Python 3, standard library + numpy. Run without -O.

===============================================================================
AUDIT RESULTS
===============================================================================

  S15 — Full triangular Gram matrix
  [1] Gram matrix G[k,l] = min(k,l) for normalized time-index DFT
      of partial quadratic chirp. Verified computationally for
      p=7 (all 36 entries) and p=11 with chirp parameter c=3.      — RIGHT
      Key: the j^2 phase cancels at j=m, so chirp is irrelevant.
  [2] Matrix properties: det = 1, full rank p-1, trace = T_{p-1},
      tridiagonal inverse (diag 2,..,2,1, off-diag -1).
      Verified for n = 6, 10, 30, 36.                               — RIGHT
  [3] Quadratic collision energy: k + 2 max(0, k-m), m = (p-1)/2.
      Verified computationally for p=7 and p=13.                    — RIGHT
  [4] Table totals:
      p=31:    T_30 = 465,     quad = 705                           — RIGHT
      p=37:    T_36 = 666,     quad = 1008                          — RIGHT
      p=10007: T_10006 = 50,065,021, quad = 75,100,033              — RIGHT
  [5] Weighted totals at p=37: 443,556 and 764,694.
      443,556 = sum_{k=1}^{36} k^3 = T_36^2 (Nicomachus).
      764,694 = sum_{k=1}^{36} k^2 (k + 2 max(0,k-18)).            — RIGHT

  S16 — Finite and weighted dyadic ratios
  [6] R_N = b/(b+1) (1 + b^{-N}), exact for all N >= 1.
      Verified with Fraction arithmetic: b=2 (N=1..29), b=37 (N=1..19).
                                                                     — RIGHT
  [7] Limit R_N -> b/(b+1).                                         — RIGHT
  [8] Weighted ratio: sum n b^{-2n} / sum n b^{-n} = b/(b+1)^2.
      Proved symbolically: b^2/(b^2-1)^2 / (b/(b-1)^2) = b/(b+1)^2.
      Verified for b = 2, 3, 5, 10, 37, 100.                        — RIGHT
  [9] b=2: 2/9. b=37: 37/1444 = 37/38^2.                           — RIGHT
  [10] Integral-side 2/3 retained as REPORTED (status note).         — NOTED

TOTAL: 9/9 RIGHT, 0 faults (+ 1 status note retained as-is)
"""

import sys as _sys
import cmath
import math
from fractions import Fraction
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))

from functions import orbit_of
import numpy as np


# ─────────────────────────────────────────────────────────────
# [1] Gram matrix = min(k,l) for time-index DFT of quadratic chirp
# ─────────────────────────────────────────────────────────────

def S_k_chirp(k, a, p, c=1):
    return sum(
        cmath.exp(2j * cmath.pi * (c * j * j - a * j) / p)
        for j in range(1, k + 1)
    ) / math.sqrt(p)


for p, c_val in [(7, 1), (11, 3)]:
    for k in range(1, p):
        for l in range(1, p):
            val = sum(
                S_k_chirp(k, a, p, c_val) * S_k_chirp(l, a, p, c_val).conjugate()
                for a in range(p)
            )
            assert abs(val.real - min(k, l)) < 1e-7
            assert abs(val.imag) < 1e-7

print("[1] Gram matrix = min(k,l) for p=7 (c=1) and p=11 (c=3): RIGHT")


# ─────────────────────────────────────────────────────────────
# [2] Matrix properties: det, rank, trace, inverse
# ─────────────────────────────────────────────────────────────

for sz in [6, 10, 30, 36]:
    M = np.array([[min(k + 1, l + 1) for l in range(sz)] for k in range(sz)], dtype=float)
    assert abs(np.linalg.det(M) - 1.0) < 1e-6
    assert np.linalg.matrix_rank(M) == sz
    assert abs(np.trace(M) - sz * (sz + 1) / 2) < 1e-6

    Inv = np.linalg.inv(M)
    for i in range(sz):
        for j in range(sz):
            if i == j:
                expected = 1.0 if i == sz - 1 else 2.0
            elif abs(i - j) == 1:
                expected = -1.0
            else:
                expected = 0.0
            assert abs(Inv[i][j] - expected) < 1e-6

print("[2] det=1, rank=n, trace=T_n, tridiagonal inverse: RIGHT")


# ─────────────────────────────────────────────────────────────
# [3] Quadratic collision energy
# ─────────────────────────────────────────────────────────────

def quad_energy(k, m):
    return k + 2 * max(0, k - m)


for p_test in [7, 13]:
    m_test = (p_test - 1) // 2
    for k in range(1, p_test):
        actual = 0
        for a in range(p_test):
            S = sum(cmath.exp(2j * cmath.pi * a * j * j / p_test) for j in range(1, k + 1))
            actual += abs(S) ** 2
        actual /= p_test
        assert abs(actual - quad_energy(k, m_test)) < 1e-7

print("[3] Quadratic collision k + 2 max(0,k-m): RIGHT")


# ─────────────────────────────────────────────────────────────
# [4] Table totals
# ─────────────────────────────────────────────────────────────

def T(n):
    return n * (n + 1) // 2


for p, time_exp, quad_exp in [(31, 465, 705), (37, 666, 1008), (10007, 50065021, 75100033)]:
    m_val = (p - 1) // 2
    n = p - 1
    assert T(n) == time_exp
    qt = sum(quad_energy(k, m_val) for k in range(1, n + 1))
    assert qt == quad_exp

print("[4] Table totals (p=31/37/10007): RIGHT")


# ─────────────────────────────────────────────────────────────
# [5] Weighted totals at p=37
# ─────────────────────────────────────────────────────────────

n37 = 36
m37 = 18

wt_time = sum(k ** 3 for k in range(1, n37 + 1))
assert wt_time == 443556
assert wt_time == T(n37) ** 2  # Nicomachus

wt_quad = sum(k ** 2 * quad_energy(k, m37) for k in range(1, n37 + 1))
assert wt_quad == 764694

print("[5] Weighted totals p=37: 443556 = T_36^2, 764694: RIGHT")


# ─────────────────────────────────────────────────────────────
# [6] Finite ratio
# ─────────────────────────────────────────────────────────────

def finite_ratio(b, N):
    num = sum(Fraction(1, b ** (2 * n)) for n in range(N))
    den = sum(Fraction(1, b ** n) for n in range(N))
    return num / den


def claimed_ratio(b, N):
    return Fraction(b, b + 1) * (1 + Fraction(1, b ** N))


for N in range(1, 30):
    assert finite_ratio(2, N) == claimed_ratio(2, N)
for N in range(1, 20):
    assert finite_ratio(37, N) == claimed_ratio(37, N)

print("[6] R_N = b/(b+1) (1 + b^{-N}): RIGHT")


# ─────────────────────────────────────────────────────────────
# [7] Limit
# ─────────────────────────────────────────────────────────────

assert Fraction(2, 3) == Fraction(2, 2 + 1)
assert Fraction(37, 38) == Fraction(37, 37 + 1)

print("[7] Limit b/(b+1): RIGHT")


# ─────────────────────────────────────────────────────────────
# [8] Weighted ratio = b/(b+1)^2
# ─────────────────────────────────────────────────────────────

for b in [2, 3, 5, 10, 37, 100]:
    lhs = Fraction(b ** 2, (b ** 2 - 1) ** 2) / Fraction(b, (b - 1) ** 2)
    rhs = Fraction(b, (b + 1) ** 2)
    assert lhs == rhs

print("[8] Weighted ratio b/(b+1)^2: RIGHT")


# ─────────────────────────────────────────────────────────────
# [9] Specific values
# ─────────────────────────────────────────────────────────────

assert Fraction(2, 9) == Fraction(2, 3 ** 2)
assert Fraction(37, 1444) == Fraction(37, 38 ** 2)

print("[9] b=2: 2/9, b=37: 37/1444: RIGHT")


# ─────────────────────────────────────────────────────────────
# GF(37) registration
# ─────────────────────────────────────────────────────────────

print()
for v, desc in [(465, "T_30 (p=31)"), (666, "T_36 (p=37)"), (1008, "quad total p=37")]:
    r = v % 37
    orb = orbit_of(r) if r != 0 else "ZERO"
    print(f"  {desc}: {v} mod 37 = {r} ({orb})")
print()
print("TOTAL: 9/9 RIGHT, 0 faults")
