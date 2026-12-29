#!/usr/bin/env python3
"""Audit: gradient flow dissipation and triad contraction operator.

Source: owner paste, 2026-12-29.

Operator M = (1/8)[[7,1],[1,7]] applied to (y,z) with y+z conserved.
Starting from (2,3), total=5:
  Iter 0: (2, 3)        total=5
  Iter 1: (2.125, 2.875) total=5
  Iter 2: (2.21875, 2.78125) total=5
  Fixed point: (2.5, 2.5) total=5

Imbalance d_n = y_n - z_n contracts by 3/4 each step.
Quadratic energy F_n = (1/2)(y_n - z_n)^2 contracts by 9/16:
  F_{n+1} = (9/16) F_n

Eigenvalues: 1 (conserved, eigenvector (1,1)), 3/4 (contracting, (1,-1)).
M is doubly stochastic: row sums = column sums = 1.
"""
import sys
sys.path.insert(0, ".")
from fractions import Fraction
from functions import orbit_of

# --- Operator definition ---
# M = (1/8) * [[7, 1], [1, 7]]
# Row sums: (7+1)/8 = 1 -> doubly stochastic
assert (7 + 1) == 8
assert (1 + 7) == 8

def apply_M(y, z):
    return (7 * y + z) / 8, (y + 7 * z) / 8

# --- Iteration table ---
y0, z0 = Fraction(2), Fraction(3)
assert y0 + z0 == 5

y1, z1 = apply_M(y0, z0)
assert y1 == Fraction(17, 8)
assert z1 == Fraction(23, 8)
assert float(y1) == 2.125
assert float(z1) == 2.875
assert y1 + z1 == 5

y2, z2 = apply_M(y1, z1)
assert float(y2) == 2.21875
assert float(z2) == 2.78125
assert y2 + z2 == 5

# Fixed point
yf, zf = Fraction(5, 2), Fraction(5, 2)
assert apply_M(yf, zf) == (yf, zf)

# Conservation holds at every step
for _ in range(20):
    y0, z0 = apply_M(y0, z0)
    assert y0 + z0 == 5

# --- Imbalance contraction ---
y0, z0 = Fraction(2), Fraction(3)
d0 = y0 - z0  # -1
y1, z1 = apply_M(y0, z0)
d1 = y1 - z1  # -3/4
y2, z2 = apply_M(y1, z1)
d2 = y2 - z2  # -9/16

assert d1 / d0 == Fraction(3, 4)
assert d2 / d1 == Fraction(3, 4)

# General: d' = (7y+z)/8 - (y+7z)/8 = 6(y-z)/8 = (3/4)(y-z)
# So contraction ratio is exactly 3/4

# --- Quadratic energy dissipation ---
F0 = Fraction(1, 2) * d0 ** 2  # 1/2
F1 = Fraction(1, 2) * d1 ** 2  # 9/32
F2 = Fraction(1, 2) * d2 ** 2  # 81/512

assert F1 / F0 == Fraction(9, 16)
assert F2 / F1 == Fraction(9, 16)
assert Fraction(3, 4) ** 2 == Fraction(9, 16)

# --- Eigenvalue analysis ---
# [[7,1],[1,7]] has eigenvalues 8 (eigvec (1,1)) and 6 (eigvec (1,-1))
# M has eigenvalues 8/8=1 and 6/8=3/4
# lambda_1 = 1: conserved mode (total y+z)
# lambda_2 = 3/4: contracting mode (imbalance y-z)
# Spectral gap = 1 - 3/4 = 1/4

# --- Gradient flow structure ---
# F(y,z) = (1/2)(y-z)^2
# dF/dt = (y-z)(y'-z') = (y-z) * (3/4 - 1)(y-z) = -(1/4)(y-z)^2 = -(1/2)F
# In discrete form: F_{n+1} = (9/16) F_n, so F decreases monotonically
# F_{n+1} <= F_n iff 9/16 <= 1, which is true
assert Fraction(9, 16) < 1

# G(Psi) positive semidefinite ensures dF/dt <= 0
# Here G is effectively the spectral gap 1/4, which is positive

# --- GF(37) framework ---
# 9/16 in GF(37): 9 * 16^{-1} mod 37
inv16 = pow(16, -1, 37)
assert (9 * inv16) % 37 == 26
assert orbit_of(26) == "IC"  # 26 = MULT, the 137-map multiplier

# 3/4 in GF(37): 3 * 4^{-1} mod 37
inv4 = pow(4, -1, 37)
assert (3 * inv4) % 37 == 10
assert orbit_of(10) == "IC"

# Both contraction ratios land in IC (the identity/multiplicative orbit)

# Key values
assert orbit_of(5) == "CAS_EXT"   # conserved total
assert orbit_of(8) == "TESLA"     # denominator
assert orbit_of(9) == "SA_ST_A"   # numerator of energy ratio
assert orbit_of(16) == "SA_ST_A"  # denominator of energy ratio

# --- 1/137 connection ---
# 9/16 mod 37 = 26 = 137 mod 37
assert 137 % 37 == 26
assert (9 * inv16) % 37 == 137 % 37

print("All gradient flow equilibrium assertions passed.")
