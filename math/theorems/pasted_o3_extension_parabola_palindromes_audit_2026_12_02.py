# CLASS: AUDIT
"""
Pasted "Structural Audit & Mathematical Synthesis: Involutions, Parabolic Invariants & Palindromic Closures"
(2026-12-02), written on top of pasted_bloch_digit_sphere_audit_2026_12_02.py and the handoff audit. Every line re-run.

RIGHT:
  1. The digit data fix T(e_xi) = -e_xi (6 -> 4) and T(e_zeta) = e_zeta (5 -> 5); a linear T in O(3) then has
     T(e_eta) = +-e_eta. diag(-1, 1, 1) (det -1, z -> -conj z, i -> i) and diag(-1, -1, 1) (det +1, z -> -z, i -> -i)
     both fit; only a point off the real axis, such as z = i, separates them.
  2. (d - 5)^2 = 25 - P(d), zeta = (24 - P)/(26 - P), d zeta / dP = -2/(26 - P)^2. zeta(d) = zeta(e) exactly when
     (d - e)(10 - d - e) = 0. Fibres: P = 9 {1,9} 15/17, P = 16 {2,8} 4/5, P = 21 {3,7} 3/5, P = 24 {4,6} 0, P = 25 {5} -1.
     (zeta(P) is a Moebius map, so it is one-to-one on its whole domain; a nonzero derivative alone would not show that
     across the pole at P = 26. The result is right.)
  3. Root-7 palindromes aba: 2a + b in {7, 16, 25}; the ten are 151, 232 = 2^3 x 29, 313, 484 = 22^2, 565 = 5 x 113,
     646 = 2 x 17 x 19, 727, 808 = 2^3 x 101, 898 = 2 x 449, 979 = 11 x 89; primes 151, 313, 727; a = 8 is the only
     leading digit with two (b = 0 and b = 9, because 2 x 8 = 16 leaves 7). 808 has root 7, in F1 = {1, 4, 7};
     808 is row 1 of the 18-line matrix and 808 x 7 = 5656 = 101 x 56 (row 5), 5 + 6 + 5 + 6 = 22 -> 4.
  4. The reflected tuple starts 0, 2, 6, 8, 12, 18, 20, 26, ...; the O(3) sign is open on the digits; the height fibres
     are the mirror pairs and the singleton 5.

WRONG (each changes a result):
  1. "A naive lookup ... drops 898 while keeping 808": the handoff's list did the reverse -- it has 898 and lacks 808.
     That list is exactly what a lookup gives when b is taken as a digital-root value 1..9 (9 standing for 0): at a = 8
     it gives b = 9 (898) and never b = 0 (808).
  2. "Terminology correction (Lane 2): 'Prayer / Gematria Layer' -> 'Prior Probability / Discrete State Layer'": no layer
     is called "Prayer" (no file in the repo has the word). The typo was in the request sentence "my prayer conversation",
     meaning "my prior conversation". The gematria section (I AM = 23 = p9, pasted_unified_handoff_ledger_audit_2026_11_17.py)
     keeps its name; gematria is not a prior probability.
  3. "18 = |QR(37)| = (37 - 1)/2, confirming the quadratic residue count of F37": the arithmetic is right, but nothing is
     confirmed -- 37 has 18 quadratic residues because (37 - 1)/2 = 18, whatever offsets a 40-tuple contains. The 18 in
     the tuple is 186 - 168.

FALSIFICATION: any assertion failing.
"""
from fractions import Fraction as F

import sympy as sp
from sympy import factorint, isprime

# 1
xi, eta, ze = sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0]), sp.Matrix([0, 0, 1])
for T in (sp.diag(-1, 1, 1), sp.diag(-1, -1, 1)):
    assert T * xi == -xi and T * ze == ze and T.T * T == sp.eye(3)
assert sp.diag(-1, 1, 1).det() == -1 and sp.diag(-1, -1, 1).det() == 1
zi = sp.I
assert -sp.conjugate(zi) == sp.I and -zi == -sp.I

# 2
P = lambda d: d * (10 - d)
zeta = lambda d: F((d - 5) ** 2 - 1, (d - 5) ** 2 + 1)
assert all((d - 5) ** 2 == 25 - P(d) and zeta(d) == F(24 - P(d), 26 - P(d)) for d in range(1, 10))
p = sp.symbols("P")
assert sp.simplify(sp.diff((24 - p) / (26 - p), p) + 2 / (26 - p) ** 2) == 0
assert all((zeta(d) == zeta(e)) == ((d - e) * (10 - d - e) == 0) for d in range(1, 10) for e in range(1, 10))
FIB = {9: ({1, 9}, F(15, 17)), 16: ({2, 8}, F(4, 5)), 21: ({3, 7}, F(3, 5)), 24: ({4, 6}, 0), 25: ({5}, -1)}
assert all({d for d in range(1, 10) if P(d) == k} == s and F(24 - k, 26 - k) == z for k, (s, z) in FIB.items())

# 3
dr = lambda n: 1 + (n - 1) % 9
ROOT7 = [n for n in range(100, 1000) if str(n) == str(n)[::-1] and dr(n) == 7]
assert ROOT7 == [151, 232, 313, 484, 565, 646, 727, 808, 898, 979] and [n for n in ROOT7 if isprime(n)] == [151, 313, 727]
assert [factorint(n) for n in (232, 484, 565, 646, 808, 898, 979)] == [{2: 3, 29: 1}, {2: 2, 11: 2}, {5: 1, 113: 1},
        {2: 1, 17: 1, 19: 1}, {2: 3, 101: 1}, {2: 1, 449: 1}, {11: 1, 89: 1}]
assert sorted({2 * int(str(n)[0]) + int(str(n)[1]) for n in ROOT7}) == [7, 16, 25]
assert [a for a in range(1, 10) if sum(1 for n in ROOT7 if str(n)[0] == str(a)) == 2] == [8]
assert 808 * 7 == 5656 == 101 * 56 and dr(5656) == 4 and dr(808) == 7

# fault 1: which lookup reproduces the handoff's list
HANDOFF = [151, 232, 313, 484, 565, 646, 727, 898, 979]
assert [int(f"{a}{(7 - 2 * a) % 9 or 9}{a}") for a in range(1, 10)] == HANDOFF            # b as a root value 1..9
assert 808 not in HANDOFF and 898 in HANDOFF

# fault 3: 18 in the tuple is 186 - 168; the residue count is (37 - 1)/2 on its own
TUPLE = [0, 4, 10, 18, 24, 28, 30, 34, 40, 46, 48, 54, 58, 66, 70, 76, 84, 88, 90, 96, 100, 108, 114, 118, 124, 130,
         136, 138, 144, 150, 154, 156, 160, 166, 168, 174, 178, 180, 184, 186]
assert sorted(186 - h for h in TUPLE)[:8] == [0, 2, 6, 8, 12, 18, 20, 26] and 186 - 168 == 18
assert len({x * x % 37 for x in range(1, 37)}) == 18 == (37 - 1) // 2

if __name__ == "__main__":
    print("O(3) / parabola / palindrome paste: every number right")
    print("the handoff list lacks 808 (root-value lookup gives 898); no 'Prayer' layer exists; 18 confirms nothing about F37")
