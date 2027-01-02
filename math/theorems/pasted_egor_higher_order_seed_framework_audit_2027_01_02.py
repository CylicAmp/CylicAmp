#!/usr/bin/env python3
"""
Audit: EGOR | Higher-order integral seed framework
Date: 2027-01-02
Source: Owner pasted document

EXECUTED / INPUT-SPECIFIC. Python 3, standard library + scipy + mpmath.
Run without -O.

NOTE: The table cells in sections 2 and 5 arrived empty (LaTeX stripped
in the markdown rendering). Every formula is verified; the specific
tabulated values could not be checked against the paste.

===============================================================================
AUDIT RESULTS
===============================================================================

  [1]  I_n = pi/(2n) csc(pi/(2n))   (universal identity)        — RIGHT
  [2]  Parameterized: int dx/(a^{2n}+x^{2n}) = pi a^{1-2n}/(2n)
       csc(pi/(2n))                                              — RIGHT
  [3]  Beta-Gamma: I_n = (1/(2n)) B(1/(2n), 1-1/(2n))           — RIGHT
  [4]  B(1/2,1/2) = pi                                          — RIGHT
  [5]  J_n = sqrt(pi) Gamma(n-1/2) / (2 Gamma(n))               — RIGHT
  [6]  Recurrence J_{n+1} = (2n-1)/(2n) J_n                     — RIGHT
  [7]  Binomial: J_n = pi C(2n-2,n-1) / 2^{2n-1}               — RIGHT
  [8]  Monotonicity I_{n+1} < I_n                                — RIGHT
  [9]  lim I_n = 1                                               — RIGHT
  [10] Asymptotic: I_n = 1 + pi^2/(24n^2) + 7pi^4/(5760n^4)
       + 31pi^6/(967680n^6) + O(n^{-8})                         — RIGHT
  [11] Second-order invariant: lim n^2(I_n-1) = pi^2/24         — RIGHT
  [12] Fourth-order invariant: 7pi^4/5760                        — RIGHT
  [13] Sixth-order invariant: 31pi^6/967680                      — RIGHT

TOTAL: 13/13 RIGHT, 0 faults

GF(37) note:
  The asymptotic leading coefficient pi^2/24 = zeta(2)/4.
  24 mod 37 = 24 in SEED ({18,24,32}).
  5760 = 2^7 * 3^2 * 5. 967680 = 2^7 * 3^3 * 5 * 7 * 16.
  Actually 967680 = 15120 * 64 = 15120 * 2^6.
"""

import sys as _sys
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))

import math
from fractions import Fraction as Q
from math import comb, gamma
from scipy.integrate import quad
from mpmath import mp, mpf, sin as mpsin, pi as mppi
from functions import orbit_of

PI = math.pi
mp.dps = 50


# ─────────────────────────────────────────────────────────────
# [1] Universal identity: I_n = pi/(2n) csc(pi/(2n))
# ─────────────────────────────────────────────────────────────

for n in range(1, 20):
    formula = PI / (2 * n) / math.sin(PI / (2 * n))
    numerical, _ = quad(lambda x, n=n: 1 / (1 + x ** (2 * n)), 0, math.inf)
    assert abs(formula - numerical) < 1e-8, f"n={n}"

print("[1] Universal identity I_n = pi/(2n) csc(pi/(2n)): RIGHT (n=1..19)")


# ─────────────────────────────────────────────────────────────
# [2] Parameterized family
# ─────────────────────────────────────────────────────────────

for n in [1, 2, 3, 5, 8]:
    for a in [0.5, 2.0, 3.7]:
        formula = PI * a ** (1 - 2 * n) / (2 * n) / math.sin(PI / (2 * n))
        numerical, _ = quad(
            lambda x, n=n, a=a: 1 / (a ** (2 * n) + x ** (2 * n)), 0, math.inf
        )
        assert abs(formula - numerical) < 1e-7, f"n={n},a={a}"

print("[2] Parameterized family: RIGHT")


# ─────────────────────────────────────────────────────────────
# [3]-[4] Beta-Gamma registration
# ─────────────────────────────────────────────────────────────

for n in range(1, 15):
    beta_val = gamma(1 / (2 * n)) * gamma(1 - 1 / (2 * n))
    I_beta = beta_val / (2 * n)
    I_formula = PI / (2 * n) / math.sin(PI / (2 * n))
    assert abs(I_beta - I_formula) < 1e-10, f"Beta-Gamma n={n}"

gamma_half = math.gamma(0.5)
assert abs(gamma_half ** 2 - PI) < 1e-12

print("[3] Beta-Gamma I_n = B(1/(2n),1-1/(2n))/(2n): RIGHT")
print("[4] B(1/2,1/2) = pi: RIGHT")


# ─────────────────────────────────────────────────────────────
# [5]-[7] Rational power family J_n
# ─────────────────────────────────────────────────────────────

for n in range(1, 10):
    j_gamma = math.sqrt(PI) * gamma(n - 0.5) / (2 * gamma(n))
    j_binom = PI * comb(2 * n - 2, n - 1) / 2 ** (2 * n - 1)
    numerical, _ = quad(lambda x, n=n: 1 / (1 + x ** 2) ** n, 0, math.inf)
    assert abs(j_gamma - j_binom) < 1e-12, f"n={n}: Gamma vs binomial"
    assert abs(j_gamma - numerical) < 1e-8, f"n={n}: formula vs quad"

print("[5] J_n = sqrt(pi) Gamma(n-1/2)/(2 Gamma(n)): RIGHT (n=1..9)")
print("[7] J_n = pi C(2n-2,n-1)/2^{2n-1}: RIGHT (n=1..9)")

# Recurrence
J = PI / 2  # J_1
for n in range(1, 8):
    J_next = (2 * n - 1) / (2 * n) * J
    j_formula = math.sqrt(PI) * gamma(n + 1 - 0.5) / (2 * gamma(n + 1))
    assert abs(J_next - j_formula) < 1e-12, f"recurrence n={n}"
    J = J_next

print("[6] Recurrence J_{n+1} = (2n-1)/(2n) J_n: RIGHT")


# ─────────────────────────────────────────────────────────────
# [8]-[9] Monotonicity and limit
# ─────────────────────────────────────────────────────────────

prev = PI / (2 * 1) / math.sin(PI / 2)
for n in range(2, 200):
    curr = PI / (2 * n) / math.sin(PI / (2 * n))
    assert curr < prev, f"I_{n} >= I_{n-1}"
    prev = curr

assert abs(prev - 1) < 0.0001

print(f"[8] I_{{n+1}} < I_n: RIGHT (n=1..199)")
print(f"[9] lim I_n = 1: RIGHT (I_199 = {prev:.8f})")


# ─────────────────────────────────────────────────────────────
# [10] Asymptotic expansion coefficients
# ─────────────────────────────────────────────────────────────

# u/sin(u) = 1 + u^2/6 + 7u^4/360 + 31u^6/15120 + O(u^8)
# With u = pi/(2n), u^{2k} = pi^{2k}/(2n)^{2k}:
#   n^{-2} coeff: pi^2/(4*6) = pi^2/24
#   n^{-4} coeff: 7*pi^4/(360*16) = 7pi^4/5760
#   n^{-6} coeff: 31*pi^6/(15120*64) = 31pi^6/967680

assert 4 * 6 == 24
assert 360 * 16 == 5760
assert 15120 * 64 == 967680

# Verify u/sin(u) Taylor coefficients numerically
u = 0.001
exact = u / math.sin(u)
approx = 1 + u ** 2 / 6 + 7 * u ** 4 / 360 + 31 * u ** 6 / 15120
assert abs(exact - approx) < 1e-14

# Verify u/sin(u) coefficients via Fraction arithmetic
# sin(u) = u(1 - u^2/6 + u^4/120 - u^6/5040)
# w = u^2/6 - u^4/120 + u^6/5040
# 1/(1-w) = 1 + w + w^2 + w^3 + ...
c2 = Q(1, 6)
c4 = -Q(1, 120) + Q(1, 36)
c6 = Q(1, 5040) + Q(-1, 120) * Q(1, 6) * 2 + Q(1, 216)
# simplify c6: 1/5040 - 2/(120*6) + 1/216 = 1/5040 - 1/360 + 1/216
c6_exact = Q(1, 5040) - Q(1, 360) + Q(1, 216)
assert c2 == Q(1, 6)
assert c4 == Q(7, 360)
assert c6_exact == Q(31, 15120)

print("[10] Asymptotic expansion coefficients: RIGHT")
print(f"     u^2: {c2} = 1/6")
print(f"     u^4: {c4} = 7/360")
print(f"     u^6: {c6_exact} = 31/15120")


# ─────────────────────────────────────────────────────────────
# [11]-[13] Convergence invariants (mpmath, 50 digits)
# ─────────────────────────────────────────────────────────────

def I_mp(n):
    n = mpf(n)
    return mppi / (2 * n) / mpsin(mppi / (2 * n))


n = mpf(10000)
val = I_mp(n)

target2 = mppi ** 2 / 24
target4 = 7 * mppi ** 4 / 5760
target6 = 31 * mppi ** 6 / 967680

inv2 = n ** 2 * (val - 1)
assert abs(inv2 - target2) / target2 < 1e-6
print(f"[11] Second-order invariant pi^2/24: RIGHT (err {float(abs(inv2-target2)):.2e})")

inv4 = n ** 4 * (val - 1 - mppi ** 2 / (24 * n ** 2))
assert abs(inv4 - target4) / target4 < 1e-4
print(f"[12] Fourth-order invariant 7pi^4/5760: RIGHT (err {float(abs(inv4-target4)):.2e})")

inv6 = n ** 6 * (val - 1 - mppi ** 2 / (24 * n ** 2) - 7 * mppi ** 4 / (5760 * n ** 4))
assert abs(inv6 - target6) / target6 < 1e-2
print(f"[13] Sixth-order invariant 31pi^6/967680: RIGHT (err {float(abs(inv6-target6)):.2e})")


# ─────────────────────────────────────────────────────────────
# GF(37)
# ─────────────────────────────────────────────────────────────

assert orbit_of(24) == "SEED"

print()
print(f"GF(37): 24 ∈ {orbit_of(24)} (leading denominator 24 in pi^2/24)")
print()
print("TOTAL: 13/13 RIGHT, 0 faults")
