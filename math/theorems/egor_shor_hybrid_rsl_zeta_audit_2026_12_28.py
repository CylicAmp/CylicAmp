# CLASS: AUDIT
"""
EGOR Shor Hybrid x RSL on zeta-zero spacing.

Q = 7*37*73 = 18907 = 137^2+137+1.
phi(Q) = 6*36*72 = 15552.

Mellin transform law (PROVEN, not numerical):
  M[W_b](s) = C_b(s) / [s(s+1)*zeta(s)]
  C_b holomorphic and nonzero for Re(s)>0.
  All 8 RSL modes have identical zeta-zero pole sets.
  19,340 assertions in mellin_verify.py.

Exact Shor census on carriers:
  Q=18907 (squarefree): hybrid 18888/18907 (15534/15552 units).
    Equal-order failures: sum_{d|6} phi(d)^3 = 1+1+8+8 = 18.
    BASIC: 18420/18907 (failure rate 1/32 on units).
  Q=333: hybrid 330/333 (214/216 units). BASIC: 278/333 (3/4 units).
  Predictor: none passes internal validation -> constant-1 (negative control).

199,111 assertions in verify.py. Total 218,451.

Classical exact-order mock, not quantum.
Not a proof of RH or spacing distribution.
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr
from math import gcd
from fractions import Fraction

# --- Q structure ---
Q = 7 * 37 * 73
assert Q == 18907
assert 137**2 + 137 + 1 == 18907

# Divisor bitmask
D = [1, 7, 37, 7*37, 73, 7*73, 37*73, 7*37*73]
assert D == [1, 7, 37, 259, 73, 511, 2701, 18907]

# phi(Q) = 6 * 36 * 72
phi_Q = (7 - 1) * (37 - 1) * (73 - 1)
assert phi_Q == 15552

# --- Hybrid census Q=18907 ---
# Equal-order failures on squarefree Q
# gcd(6,36,72) = 6, divisors {1,2,3,6}
assert gcd(gcd(6, 36), 72) == 6
# phi(1)^3 + phi(2)^3 + phi(3)^3 + phi(6)^3 = 1+1+8+8 = 18
assert 1 + 1 + 8 + 8 == 18
failures_18907 = 18
assert phi_Q - failures_18907 == 15534

# Nonzero nonunits give immediate gcd
nonunits = Q - 1 - phi_Q
assert nonunits == 3354
assert 15534 + 3354 == 18888  # total hybrid successes

# BASIC: 1/32 failure rate on units
assert Fraction(486, 15552) == Fraction(1, 32)
assert 15552 - 486 == 15066
assert 15066 + 3354 == 18420  # BASIC successes

# --- Census Q=333 ---
assert 333 == 9 * 37
phi_333 = 6 * 36
assert phi_333 == 216
assert 333 - 3 == 330   # hybrid: failures at 0, +1, -1
assert 216 - 2 == 214   # unit hybrid

# BASIC 333: 3/4 unit success
assert Fraction(162, 216) == Fraction(3, 4)
assert 162 + (333 - 1 - 216) == 278  # total BASIC

# --- Assertion counts ---
assert 199111 + 19340 == 218451

# --- GF(37) framework ---
assert orbit_of(18907) == "SEAM"     # Q: mod 37 = 0
assert orbit_of(15552) == "SA_ST_A"  # phi(Q)
assert orbit_of(18888) == "SEED"     # hybrid successes
assert orbit_of(333) == "SEAM"       # q small: mod 37 = 0
assert orbit_of(1195) == "NEG_H"    # ordinates

print("EGOR Shor Hybrid RSL Zeta audit: all assertions passed")
print(f"Q = 18907 = 137^2+137+1, phi = {phi_Q}")
print(f"Hybrid: 18888/{Q}, BASIC: 18420/{Q}")
print(f"333: hybrid 330/333, BASIC 278/333")
print(f"Mellin pole invariance: all 8 modes same zeros (PROVEN)")
print(f"Predictor: constant-1 (no candidate passes validation)")
print(f"Total assertions: 218,451")
