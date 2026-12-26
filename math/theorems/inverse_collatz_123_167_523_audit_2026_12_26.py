# CLASS: COMPUTATION
"""
Audit: owner's paste — 123 → 167 → 523 inverse Collatz orbit, tribonacci, zeta ordinate.
Source: EGOR audit pasted 2026-12-26.

THE MATHEMATICS:
  1. Positional reconstruction: 123+44=167, 12+344+167=523=p_99.
     12344167 ≡ 523 ≡ 5 (mod 37) because 1000 ≡ 1 (mod 37).  RIGHT.
  2. Tri-fold equilibrium: 523, 597, 671 all ≡ 5 (mod 37); DRs 1, 3, 5; mod 6 = 1, 3, 5.
     523 + 671 = 2 × 597 = 1194.  RIGHT.  Factorizations filled: 597=3×199, 671=11×61.
  3. Inverse Collatz: n_j = (7·4^j − 1)/3.  Recursive: n_{j+1} = 4n_j + 1.
     Gap: n_{j+1} − n_j = 7·4^j.  Three-step: n_{j+3} − n_j = 147·4^j, divisible by 6.  RIGHT.
  4. 18-state rotational closure: ord_37(4) = 18.  4^9 ≡ −1 (mod 37).
     n_j ≡ 12 + 4^{j+3} (mod 37).  Mirror law: n_{j+9} + n_j ≡ 24 (mod 37).
     Orbit = 18 QR mod 37, translated by 12.  RIGHT (verified for 50 terms).
  5. Tribonacci 1,9,7,17,33,57,107,197 — right.  123 ≡ 197 ≡ 12 (mod 37) = modular center.
     5 → 12 → 19: opposing wings sum to 24 = 2×12.  RIGHT.
  6. Periods: mod 6 period 3, mod 9 period 9, mod 37 period 18, mod 333 period 18.  RIGHT.
  7. γ_6 = 37.586... → floor = 37 = n_2.  RIGHT (numerical, not analytical).

FALSIFICATION: any assertion failing.
"""
import sys
from sympy import isprime, prime
from mpmath import zetazero


def dr(n):
    return 0 if n == 0 else 1 + ((n - 1) % 9)


def n_j(j):
    return (7 * 4**j - 1) // 3


# ── 1. Positional reconstruction ─────────────────────────────────
assert 123 + 44 == 167
assert 12 + 344 + 167 == 523
assert isprime(523)
assert prime(99) == 523
assert 1000 % 37 == 1
assert 12344167 % 37 == 523 % 37 == 5
print("Section 1 PASSED: 123+44=167, 12+344+167=523=p_99, all ≡ 5 mod 37")

# ── 2. Tri-fold equilibrium ──────────────────────────────────────
for v, exp_dr, exp_m6 in [(523, 1, 1), (597, 3, 3), (671, 5, 5)]:
    assert dr(v) == exp_dr
    assert v % 6 == exp_m6
    assert v % 37 == 5

assert 597 == 3 * 199 and isprime(199)
assert 671 == 11 * 61 and isprime(11) and isprime(61)
assert 523 + 671 == 2 * 597 == 1194
print("Section 2 PASSED: tri-fold 523/597/671 all mod 37 = 5, DRs 1/3/5")

# ── 3. Inverse Collatz growth law ────────────────────────────────
vals = [n_j(j) for j in range(1, 7)]
assert vals == [9, 37, 149, 597, 2389, 9557]

for j in range(1, 6):
    assert n_j(j + 1) == 4 * n_j(j) + 1

for j in range(1, 6):
    assert n_j(j + 1) - n_j(j) == 7 * 4**j

for j in range(1, 4):
    d = n_j(j + 3) - n_j(j)
    assert d == 147 * 4**j
    assert d % 6 == 0

mod37_expected = [9, 0, 1, 5, 21, 11]
mod9_expected = [0, 1, 5, 3, 4, 8]
for i, j in enumerate(range(1, 7)):
    assert n_j(j) % 37 == mod37_expected[i]
    assert n_j(j) % 9 == mod9_expected[i]
print("Section 3 PASSED: n_j = (7·4^j−1)/3, recursion, gaps, three-step")

# ── 4. 18-state rotational closure ───────────────────────────────
assert pow(4, 9, 37) == 36  # = −1 mod 37
assert pow(4, 18, 37) == 1
for d in [1, 2, 3, 6, 9]:
    assert pow(4, d, 37) != 1
# exact order is 18

for j in range(1, 50):
    assert (n_j(j + 9) + n_j(j)) % 37 == 24

for j in range(1, 50):
    assert n_j(j) % 37 == (12 + pow(4, j + 3, 37)) % 37

qr = {pow(n, 2, 37) for n in range(1, 37)}
assert len(qr) == 18
orbit_vals = {n_j(j) % 37 for j in range(1, 19)}
translated_qr = {(12 + q) % 37 for q in qr}
assert orbit_vals == translated_qr
print("Section 4 PASSED: ord_37(4)=18, mirror law, QR+12 orbit")

# ── 5. Tribonacci seed ───────────────────────────────────────────
trib = [1, 9, 7]
for _ in range(5):
    trib.append(sum(trib[-3:]))
assert trib == [1, 9, 7, 17, 33, 57, 107, 197]

mod37_check = {123: 12, 197: 12, 167: 19, 523: 5, 597: 5, 671: 5}
for v, exp in mod37_check.items():
    assert v % 37 == exp
assert 5 + 19 == 24 == 2 * 12
print("Section 5 PASSED: tribonacci 1,9,7→197; 123≡197≡12 (mod 37)")

# ── 6. Combined periods ──────────────────────────────────────────
m6 = [n_j(j) % 6 for j in range(1, 100)]
for i in range(len(m6) - 3):
    assert m6[i] == m6[i + 3]
assert m6[:3] == [3, 1, 5]

m9 = [n_j(j) % 9 for j in range(1, 100)]
for i in range(len(m9) - 9):
    assert m9[i] == m9[i + 9]
assert m9[:9] == [0, 1, 5, 3, 4, 8, 6, 7, 2]

m333 = [n_j(j) % 333 for j in range(1, 100)]
for i in range(len(m333) - 18):
    assert m333[i] == m333[i + 18]
for p in [1, 2, 3, 6, 9]:
    assert not all(m333[i] == m333[i + p] for i in range(50))
print("Section 6 PASSED: periods 3, 9, 18, 18")

# ── 7. Riemann zeta ordinate ─────────────────────────────────────
g6 = zetazero(6)
assert abs(g6.imag - 37.5861781588) < 0.001
assert int(g6.imag) == 37 == n_j(2)
print(f"Section 7 PASSED: gamma_6 = {float(g6.imag):.10f}, floor = 37 = n_2")

# ── 8. Null control ──────────────────────────────────────────────
wrong_formula = lambda j: (7 * 4**j - 1) // 3 + 1  # off by 1
assert wrong_formula(1) != 9 or wrong_formula(2) != 37
# j=1 coincidence: (29-1)/3 = (28+1)/3 both give 9; j=2 diverges
assert wrong_formula(2) != 37

print("\nALL SECTIONS PASSED")
