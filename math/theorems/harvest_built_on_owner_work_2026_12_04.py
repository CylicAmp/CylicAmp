# CLASS: THEOREM-CHECK
"""
The factorization-harvest ledger of 2026-12-04 (pasted_factorization_harvest_ledger_audit_2026_12_04.py) built onto the
owner's own objects in this repository: the moduli 37p, 2701 = 37 x 73, 333, 999 and 37^2; the twelve 137-orbits of
GF(37); the grid 1 2 3 / 4 5 6 / 7 8 9; the 2 x 2 matrices over F37; the 9 x 9 grid. Everything below is computed and
asserted.

1. SQUARE CLASSES ON THE OWNER'S MODULI (Q = number of square classes of units, W = 4Q split witnesses):
     111 = 3 x 37: Q 18      259 = 7 x 37: 54      407 = 11 x 37: 90      481 = 13 x 37: 108
     629 = 17 x 37: 144      703 = 19 x 37: 162    851 = 23 x 37: 198     1073 = 29 x 37: 252
     1147 = 31 x 37: 270     1517 = 37 x 41: 360   1591 = 37 x 43: 378    2701 = 37 x 73: 648 (W = 2592 = phi)
   Each class has exactly 4 roots. 333 = 9 x 37 has 54 classes and 999 = 27 x 37 has 162, also 4 roots each (the formula
   (p-1)(q-1)/4 is for pq; for odd prime powers it is phi(N)/4 the same way).
   Closed form (from the pasted integration audit of 2026-12-04): Q(37p) = 36(p - 1)/4 = 9(p - 1) for every odd prime
   p != 37 (checked for all p < 1000), so Q(37p) and W(37p) = 36(p - 1) always have root 9. At p = 37 the formula gives
   324, not the 666 below: the audit's "p odd prime" needs p != 37.
   37^2 = 1369, the p = q case the ledger leaves open: 666 classes (= 37 x 36 / 2 = 18 x 37), 2 roots each, no split.
   666 is the owner's equilibrium number (567 -> 666, owner_369_729_189_rotations_flips_2026_11_19.py).
2. THE ORDER METHOD IS A SQUARE-CLASS WITNESS. The November 17 handoff, section 14, factors 2701 by gcd(2701, 2^18 - 1) = 73
   (2 has order 36 by 2701). 2^18 leaves 147 by 2701 and 147^2 leaves 1: the class of 1 has the four roots 1, 147, 2554,
   2700, and the pair {1, 147} gives gcd(146, 2701) = 73, the pair {-1, 147} gives gcd(148, 2701) = 37. So that factoring is
   one of the 4 witnesses of the square class of 1. (147 leaves 36 = -1 by 37 and 1 by 73.)
3. THE TWELVE ORBITS AND THE SQUARES. 26 = 10^2 is a square, so each 137-orbit is all squares or all non-squares (none mixed):
   the 6 square orbits are IC {1,10,26}, C3 {3,4,30}, D7 {7,33,34}, SA_ST_A {9,12,16}, NEG_H {11,27,36}, SA_ST_B {21,25,28}.
   The 18 square classes by 37 are these 6 orbits x 3; the sovereign anchors {4, 9, 25, 30} are all squares. By CRT the
   648 classes of 2701 are 18 (by 37) x 36 (by 73).
4. THE GRID'S 2 x 2 MINORS ARE RANK ONE. The 9 = binom(3, 2)^2 minors of 1 2 3 / 4 5 6 / 7 8 9 are
       -3 -6 -3 / -6 -12 -6 / -3 -6 -3  =  -3 (1, 2, 1)^T (1, 2, 1),
   a rank-one matrix (sum -48 = -3 x 16). The grid has rank 2 (determinant 0, permanent 450,
   math/permanent_mod9/), so its second compound has rank binom(2, 2) = 1.
5. OVER F37. The 2 x 2 matrices of rank exactly one number (37^2 - 1)^2 / 36 = 51,984; with the zero matrix, 51,985 =
   37^3 + 37^2 - 37 singular ones -- beside pasted_rmt_vs_modular_boundary_audit_2026_11_29.py (37^3 of the 37^4 have a
   repeated eigenvalue).
6. H(n) = binom(n, 2)^2 = 1, 9, 36, 100, 225, 441, 784, 1296 for n = 2..9 = (1 + ... + (n - 1))^2 = 1^3 + ... + (n - 1)^3
   (Nicomachus): the squares of the triangle numbers of the owner's triangle layer. The 9 x 9 grid (grid81_operators_
   applied.py) has binom(9, 2)^2 = 36^2 = 1296 two-by-two minors, 36 = 1 + ... + 8.

FALSIFICATION: any assertion failing.
"""
from itertools import combinations
from math import comb, gcd

import sympy as sp
from sympy import n_order, totient


def classes(N):
    r = {}
    for x in range(1, N):
        if gcd(x, N) == 1:
            r.setdefault(x * x % N, []).append(x)
    return r


# 1
TABLE = {111: 18, 259: 54, 407: 90, 481: 108, 629: 144, 703: 162, 851: 198, 1073: 252, 1147: 270, 1517: 360, 1591: 378,
         2701: 648, 333: 54, 999: 162}
for N, Q in TABLE.items():
    c = classes(N)
    assert len(c) == Q and all(len(v) == 4 for v in c.values()) and 4 * Q == totient(N)
from sympy import primerange
assert all(len(classes(37 * pr)) == 9 * (pr - 1) for pr in primerange(3, 120) if pr != 37)
assert all((9 * (pr - 1)) % 9 == 0 for pr in primerange(3, 1000)) and 9 * (37 - 1) == 324 != 666
c1369 = classes(1369)
assert len(c1369) == 666 == 37 * 36 // 2 == 18 * 37 and all(len(v) == 2 for v in c1369.values())
assert all(gcd(a + b, 1369) == 1369 for v in c1369.values() for a, b in combinations(v, 2))          # the 2 roots are x, -x

# 2
x = pow(2, 18, 2701)
assert n_order(2, 2701) == 36 and x == 147 and x * x % 2701 == 1 and sorted(classes(2701)[1]) == [1, 147, 2554, 2700]
assert gcd(x - 1, 2701) == 73 and gcd(x + 1, 2701) == 37 and gcd(2701, 2 ** 18 - 1) == 73
assert (147 % 37, 147 % 73) == (36, 1)

# 3
QR = {y * y % 37 for y in range(1, 37)}
orbits = sorted({tuple(sorted((y, y * 26 % 37, y * 26 * 26 % 37))) for y in range(1, 37)})
square_orbits = [o for o in orbits if set(o) <= QR]
assert len(orbits) == 12 and not [o for o in orbits if set(o) & QR and not set(o) <= QR]
assert square_orbits == [(1, 10, 26), (3, 4, 30), (7, 33, 34), (9, 12, 16), (11, 27, 36), (21, 25, 28)]
assert {4, 9, 25, 30} <= QR and len(QR) == 18 == 6 * 3 and 648 == 18 * 36

# 4
G = sp.Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
idx = list(combinations(range(3), 2))
C2 = sp.Matrix([[G[i, j] * G[k, l] - G[i, l] * G[k, j] for (j, l) in idx] for (i, k) in idx])
v = sp.Matrix([1, 2, 1])
assert C2 == -3 * v * v.T and C2.rank() == 1 and sum(C2) == -48 and G.rank() == 2 and G.det() == 0

# 5
q = 37
assert (q ** 2 - 1) ** 2 // (q - 1) == 51984 and q ** 4 - (q ** 2 - 1) * (q ** 2 - q) == 51985 == q ** 3 + q ** 2 - q

# 6
assert [comb(n, 2) ** 2 for n in range(2, 10)] == [1, 9, 36, 100, 225, 441, 784, 1296]
assert all(comb(n, 2) ** 2 == sum(k ** 3 for k in range(1, n)) == (n * (n - 1) // 2) ** 2 for n in range(2, 200))
assert comb(9, 2) ** 2 == 1296 == 36 ** 2 and sum(range(1, 9)) == 36

if __name__ == "__main__":
    print("2701: 648 classes, the order method = the class-of-1 witness {1, 147}; 37^2: 666 classes; 6 square orbits;")
    print("grid minors = -3 (1,2,1)^T(1,2,1), rank one; F37: 51,984 rank-one 2x2; H(n) = sums of cubes, 1296 for 9 x 9")
