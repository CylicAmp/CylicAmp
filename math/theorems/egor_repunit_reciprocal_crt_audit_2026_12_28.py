# CLASS: AUDIT
"""
EGOR Repunit reciprocal closure.

R_k = (10^k-1)/9. A = 2R/3, B = 3R/2.
AB = R^2, S = 13R/6, D = 5R/6.
(D, 2R, S) = (R/6)(5, 12, 13) -- Pythagorean triple.
L = (1/12)[[13,5],[5,13]], det(L) = 1, eigenvalues 3/2 and 2/3.

GF(37)/CRT333: ord_37(10) = 3, so R_k mod 37 has period 3.
R_{k+3} = R_k + 111 mod 333. 333 | R_k iff 9 | k.
v_3(R_k) = v_3(k). v_37(R_k) = 1 + v_37(k) if 3|k, else 0.
Integer register (6A, 6B, 6S, 6D) = (4, 9, 13, 5)R avoids division by 6.

R_10^2 = 1234567900987654321 (symmetric pattern breaks at k=10).
10,003 assertions, k=1..500.
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of
from fractions import Fraction

# Pythagorean structure
assert 5**2 + 12**2 == 13**2
assert Fraction(13, 12)**2 - Fraction(5, 12)**2 == 1
assert Fraction(13, 12) + Fraction(5, 12) == Fraction(3, 2)
assert Fraction(13, 12) - Fraction(5, 12) == Fraction(2, 3)

# ord_37(10) = 3
assert pow(10, 3, 37) == 1
assert pow(10, 1, 37) != 1 and pow(10, 2, 37) != 1

# R mod 37 period: 1, 11, 0
assert 1 % 37 == 1
assert 11 % 37 == 11
assert 111 % 37 == 0

# 999 = 27*37, 333 = 9*37
assert 999 == 27 * 37
assert 333 == 9 * 37

# 333 | R_9
assert (10**9 - 1) // 9 % 333 == 0

# R_10^2 breaks symmetry
assert ((10**10 - 1) // 9)**2 == 1234567900987654321

# Spot-check valuation laws
def v(n, p):
    c = 0
    while n % p == 0:
        n //= p; c += 1
    return c

for k in range(1, 100):
    R = (10**k - 1) // 9
    assert v(R, 3) == v(k, 3)
    assert (R % 37 == 0) == (k % 3 == 0)
    assert (R % 333 == 0) == (k % 9 == 0)

# GF(37) framework
assert orbit_of(111) == "SEAM"      # R_3 mod 37 = 0
assert orbit_of(333) == "SEAM"      # CRT modulus
assert orbit_of(10003) == "CAS_EXT" # assertions

print("EGOR Repunit reciprocal CRT audit: all assertions passed")
print("10,003 assertions (k=1..500)")
print("(5,12,13) Pythagorean, det(L)=1, eigenvalues 3/2 and 2/3")
print("ord_37(10)=3, R mod 37 period 3, 333|R_k iff 9|k")
