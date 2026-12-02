# CLASS: AUDIT
"""
Full audit of the November 17 unified handoff (EGOR / Number-Flow / Michael Primes / ZEOM), stored as given in
records/HANDOFF_2026_11_17_unified_as_given.md, for the merged handoff records/HANDOFF_UNIFIED_2026_12_02.md.

Run 2026-11-30 to 2026-12-02: four sections audited in parallel with exact arithmetic, each fault re-checked by a second
pass that tried to refute it. 638 checks right (Sections 1-7: 192; 8-9: 165; 10-13: 76; 14-19 and Appendix B: 205).

FAULTS (each changes a value; each asserted below):
  1. Sec 6: root-7 palindromes aba are ten, not nine -- 808 is missing (primes 151, 313, 727 unchanged).
  2. Sec 9.4: h -> 186 - h of the 40-tuple starts 0, 2, 6, 8, 12, 18, 20, 26 -- the stated prefix leaves out 18.
  3. Sec 11.1: the arm-symmetric sector of the weight-6 tree is three-dimensional (12, 0, -12), not two (3 + 2 + 2 = 7).
  4. Sec 19.4: T(x) = rho(x + 8) gives 47 -> 1, 167 -> 4, 79 / 178 / 412 -> 6 (stated 2, 5, 3).
  5. Sec 19.4: by Sec 9.6's own emirp definition the 51 Mersenne exponents contain 8 emirps (13, 17, 31, 107, 1279, 9941,
     3021377, 13466917); {13, 31} are only those whose reversal is also an exponent. 52 exponents are known; the 52nd,
     136,279,841, has root 5, so root 5 counts 12.
  6. Sec 19.2: the twin-prime root table is right for every k >= 1; at k = 0 the last two roots are 0, not 9.
  7. Sec 19.4: "repeating 12 has root 2": 12 repeated k times has root 3, 6 or 9, never 2.
CONFLICTS WITH THE REPO (the repo's value asserted below):
  8. Sec 11.1 / 16 call the coefficient 3240 a fault. 3240 is right for the owner's EGOR tree B = [[3,3,9,9],[6,0,0,0],
     [0,0,0,6]]: det = lambda (lambda^2 - 36)(lambda^4 - 216 lambda^2 + 3240), roots +-4.0271 and +-14.1344
     (owner_egor_tree_complex_spectrum_audit_2026_11_16.py). The weight-6 star tree of Sec 11.1 is a different matrix.
  9. Sec 8.2 "core Michael prime: p mod 333 in {1, 10, 64}". The owner's test file (michael_prime_crt.py) defines nine
     other classes {31, 43, 94, 142, 154, 205, 253, 265, 316}; below 10000 the two give 21 and 47 primes, none shared.
 10. Sec 3: 39 and 336 from 3333 -- in the owner's lines 39 = 3 + 3 + 33 and 336 = 3 + 333 (owner_3333_cuts_and_repeats_
     2026_11_17.py); the handoff builds the same values by concatenating block digit sums.
 (Langton mask, Lemma 2, Lemma 1 versions, tau: in records/HANDOFF_UNIFIED_2026_12_02.md section 0.2, with files.)

FALSIFICATION: any assertion failing.
"""
import math
from fractions import Fraction as F

import sympy as sp
from sympy import factorint, isprime, primepi

dr0 = lambda n: 0 if n == 0 else 1 + (n - 1) % 9
ds = lambda n: sum(map(int, str(n)))

# ---- a sample of the 638 right checks ----
assert 1 + 100 + 100 ** 2 + 100 ** 3 == 1010101 == 101 * 73 * 137 and 1111 == 11 * 101
assert all(dr0((10 * a + b) * 1010101) == dr0(1111 * dr0(a + b)) for a in range(10) for b in range(10))
assert 3 + 7 + 3 + 1 + 3 == 17 and primepi(17) == 7 and ds(17) == 8 and 1111 * 17 == 18887 and dr0(18887) == 5
assert [ds(int(c)) for c in ("3333",)] == [12] and primepi(37) + primepi(73) + primepi(137) == 66 == 33 + 33
T = lambda n: 1021 + 101 * n
Fn = lambda n: 31 + 2 * n
assert all(T(n) + T(9 - n) == 2951 == 13 * 227 and Fn(n) + Fn(9 - n) == 80 for n in range(1, 9)) and sum(map(T, range(1, 9))) == 11804
assert 0 + 50 + 501 + 501 + 50 == 1102 and dr0(1102) == 4
assert pow(297, 2, 999) == 297 and pow(703, 2, 999) == 703 and 297 * 703 % 999 == 0 and pow(137, -1, 999) == 824
assert 2701 ** 2 - 2701 == 7292700 == 300 * 24309 == 100 * 72927 and [2701 % m for m in (333, 657, 999)] == [37, 73, 703]
units = [u for u in range(333) if math.gcd(u, 333) == 1]
dist = {}
for u in units:
    dist[sp.n_order(u, 333)] = dist.get(sp.n_order(u, 333), 0) + 1
assert dist == {1: 1, 2: 3, 3: 8, 4: 4, 6: 24, 9: 18, 12: 32, 18: 54, 36: 72}
core = [p for p in sp.primerange(2, 20001) if p % 333 in (1, 10, 64)]
assert len(core) == 35 and core[:4] == [397, 1009, 1063, 1999] and core[-1] == 18379
orb, x = [], 1
while True:
    orb.append(x)
    x = 33 * x % 37
    if x == 1:
        break
assert orb == [1, 33, 16, 10, 34, 12, 26, 7, 9]
x, cyc = 6, []
for _ in range(6):
    cyc.append(x)
    x = (x ** 3 + 33) % 37
assert cyc == [6, 27, 32, 19, 10, 34] and x == 6
assert 19191919 == 19 * 73 * 101 * 137 and 191919191 == 43 * 733 * 6089
assert 2911920929938947956965974983992 == 2 ** 3 * 367 * 10799 * 926425417 * 99135573636559
G = [a for a in range(1, 77) if math.gcd(a, 77) == 1]
cov = F(sum(dr0(a) * sp.n_order(a, 77) for a in G), 60) - F(sum(map(dr0, G)), 60) * F(sum(sp.n_order(a, 77) for a in G), 60)
assert len(G) == 60 and cov == F(-2041, 600)

# ---- fault 1 ----
root7 = [n for n in range(100, 1000) if str(n) == str(n)[::-1] and dr0(n) == 7]
assert len(root7) == 10 and 808 in root7 and [n for n in root7 if isprime(n)] == [151, 313, 727]
# ---- fault 2 ----
TUP = [0, 4, 10, 18, 24, 28, 30, 34, 40, 46, 48, 54, 58, 66, 70, 76, 84, 88, 90, 96, 100, 108, 114, 118, 124, 130, 136,
       138, 144, 150, 154, 156, 160, 166, 168, 174, 178, 180, 184, 186]
assert len(set(TUP)) == 40 and sorted(186 - h for h in TUP)[:8] == [0, 2, 6, 8, 12, 18, 20, 26]
assert all(len({h % p for h in TUP}) < p for p in sp.primerange(2, 200))       # admissible (right)
# ---- fault 3 ----
A = sp.zeros(7, 7)
for i, j in [(0, 1), (0, 2), (0, 3), (1, 4), (2, 5), (3, 6)]:
    A[i, j] = A[j, i] = 6
l = sp.symbols("l")
assert sp.expand(A.charpoly(l).as_expr() - l * (l ** 2 - 36) ** 2 * (l ** 2 - 144)) == 0
S = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 1, 0], [0, 1, 0], [0, 0, 1], [0, 0, 1], [0, 0, 1]])  # arm-symmetric basis
Q = S.T * S
Sym = Q.inv() * S.T * A * S                                                         # A restricted to the symmetric sector
assert A * S == S * Sym and sorted(Sym.eigenvals()) == [-12, 0, 12] and S.rank() == 3
# ---- fault 4 ----
assert [dr0(x + 8) for x in (47, 167, 79, 178, 412)] == [1, 4, 6, 6, 6]
# ---- fault 5 ----
MERS = [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423, 9689, 9941, 11213,
        19937, 21701, 23209, 44497, 86243, 110503, 132049, 216091, 756839, 859433, 1257787, 1398269, 2976221, 3021377,
        6972593, 13466917, 20996011, 24036583, 25964951, 30402457, 32582657, 37156667, 42643801, 43112609, 57885161,
        74207281, 77232917, 82589933, 136279841]
rev = lambda n: int(str(n)[::-1])
assert len(MERS) == 52 and all(isprime(p) for p in MERS)
assert [p for p in MERS[:51] if isprime(rev(p)) and rev(p) != p] == [13, 17, 31, 107, 1279, 9941, 3021377, 13466917]
assert [p for p in MERS[:51] if rev(p) in MERS and rev(p) != p] == [13, 31]
assert [p for p in MERS if isprime(rev(p)) and rev(p) != p][-1] == 136279841 and isprime(148972631)      # 9 with the 52nd (ledger t985)
counts51 = {r: sum(1 for p in MERS[:51] if dr0(p) == r) for r in range(1, 10)}
assert counts51 == {1: 11, 2: 9, 3: 1, 4: 8, 5: 11, 6: 0, 7: 5, 8: 6, 9: 0} and dr0(136279841) == 5
# ---- fault 6 ----
rows = lambda k: ((dr0(6 * k - 1), dr0(6 * k + 1)), dr0(dr0(6 * k - 1) + dr0(6 * k + 1)), dr0(6 * k), dr0(12 * k))
TABLE = {0: ((8, 1), 9, 9, 9), 1: ((5, 7), 3, 6, 3), 2: ((2, 4), 6, 3, 6)}
assert all(rows(k) == TABLE[k % 3] for k in range(1, 3000))
assert dr0(6 * 0) == 0 and dr0(12 * 0) == 0
# ---- fault 7 ----
assert {dr0(int("12" * k)) for k in range(1, 50)} == {3, 6, 9}
# ---- conflict 8 ----
B = sp.Matrix([[3, 3, 9, 9], [6, 0, 0, 0], [0, 0, 0, 6]])
AB = sp.zeros(7, 7)
AB[:3, 3:], AB[3:, :3] = B, B.T
assert sp.expand(AB.charpoly(l).as_expr() - l * (l ** 2 - 36) * (l ** 4 - 216 * l ** 2 + 3240)) == 0
assert abs(math.sqrt((216 + math.sqrt(216 ** 2 - 4 * 3240)) / 2) - 14.1344384835) < 1e-9
# ---- conflict 9 ----
OWNER = (31, 43, 94, 142, 154, 205, 253, 265, 316)
mine = [p for p in sp.primerange(2, 10001) if p % 333 in OWNER]
theirs = [p for p in sp.primerange(2, 10001) if p % 333 in (1, 10, 64)]
assert len(mine) == 47 and len(theirs) == 21 and not set(mine) & set(theirs)
# ---- conflict 10 ----
assert 3 + 3 + 33 == 39 and 3 + 333 == 336 and int("3" + str(ds(333))) == 39

if __name__ == "__main__":
    print("Nov 17 handoff: 638 checks right; 7 faults and 3 repo conflicts asserted")
