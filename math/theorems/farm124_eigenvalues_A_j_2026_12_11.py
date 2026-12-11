# CLASS: COMPUTATION
"""
The owner, 2026-12-11: "run the eigenvalues of the A_j matrices" -- A_j = [[1,2,3],[2,5,4],[3 - j, 1 - 11j, 6 + 15j]] from FARM 124
(pasted_farm124_permanent_lift_audit_2026_12_11.py: permanent 133 + 2j, determinant -13).

CHARACTERISTIC POLYNOMIAL: p_j(L) = L^3 - (12 + 15j) L^2 + (24 + 137j) L + 13 -- trace 12 + 15j, determinant -13, and the sum of the three principal 2 x 2 minors
  1 + (-3 + 18j) + (26 + 119j) = 24 + 137j. So p_j(L) = p_0(L) + j L (137 - 15L), p_0(L) = L^3 - 12L^2 + 24L + 13.
THREE REAL EIGENVALUES FOR EVERY j: every p_j takes the same values at L = 0 and L = 137/15 (where L(137 - 15L) = 0): p_j(0) = 13 > 0 and
  p_j(137/15) = p_0(137/15) = -23392/3375 < 0. So each A_j has one negative eigenvalue, one between 0 and 137/15, and one above 137/15 (sign changes); their product
  is the determinant -13. The discriminant of p_j is 4223025 j^4 - 1873472 j^3 - 265446 j^2 + 75384 j + 45549, positive with no real root (so the three are distinct);
  its leading coefficient is 4223025 = 2055^2 = (15 x 137)^2.
NO RATIONAL EIGENVALUE for integer j: a rational root of p_j would divide 13, and p_j(1) = 26 + 122j, p_j(-1) = -24 - 152j, p_j(13) = 494 - 754j,
  p_j(-13) = -4524 - 4316j are never 0 for integer j -- so p_j is irreducible over Q for every integer j.
AS j GROWS: the negative eigenvalue is about -13/(137 j), the middle one tends to 137/15 = 9.1333..., the largest is about 15j + 43/15 (the trace minus the other two).
  j = 0: -0.44090, 3.18585, 9.25505; j = 1: -0.07968, 9.04878, 18.03090; j = 8 (where permanent = determinant by 9): -0.01159, 9.12667, 122.88492.
  The four words' histories: j = 36 (871), 59 (584), 176 (485), 189 (178) -- table for every j = 0..332 in records/farm124_eigenvalues_A_j_2026_12_11.csv.

FALSIFICATION: any assertion failing.
"""
import pathlib
from fractions import Fraction

import mpmath as mp
import sympy as sp

ROOT = pathlib.Path(__file__).resolve().parents[2]
j, L = sp.symbols("j L")
A = sp.Matrix([[1, 2, 3], [2, 5, 4], [3 - j, 1 - 11 * j, 6 + 15 * j]])
p = sp.expand(A.charpoly(L).as_expr())
assert sp.expand(p - (L ** 3 - (12 + 15 * j) * L ** 2 + (24 + 137 * j) * L + 13)) == 0
minors = [sp.expand(A.extract([a, b], [a, b]).det()) for a, b in ((0, 1), (0, 2), (1, 2))]
assert minors == [1, 18 * j - 3, 119 * j + 26] and sp.expand(sum(minors)) == 137 * j + 24
assert sp.expand(A.trace()) == 15 * j + 12 and sp.expand(A.det()) == -13
p0 = L ** 3 - 12 * L ** 2 + 24 * L + 13
assert sp.expand(p - p0 - j * L * (137 - 15 * L)) == 0
assert p.subs(L, 0) == 13 and sp.simplify(p.subs(L, sp.Rational(137, 15))) == sp.Rational(-23392, 3375)
D = sp.expand(sp.discriminant(p, L))
assert sp.Poly(D, j).all_coeffs() == [4223025, -1873472, -265446, 75384, 45549] and 4223025 == 2055 ** 2 == (15 * 137) ** 2
assert sp.Poly(D, j).count_roots() == 0 and D.subs(j, 0) == 45549 > 0                       # no real root, positive: distinct real eigenvalues
assert [sp.expand(p.subs(L, v)) for v in (1, -1, 13, -13)] == [122 * j + 26, -152 * j - 24, 494 - 754 * j, -4316 * j - 4524]
assert all(Fraction(-c0, c1).denominator != 1 for c1, c0 in ((122, 26), (-152, -24), (-754, 494), (-4316, -4524)))   # never zero at an integer j

mp.mp.dps = 30
def eig(jj):
    r = sorted(mp.polyroots([1, -(12 + 15 * jj), 24 + 137 * jj, 13], maxsteps=200, extraprec=60), key=lambda z: mp.re(z))
    assert all(abs(mp.im(z)) < mp.mpf(10) ** -20 for z in r)
    return [mp.re(z) for z in r]
rows = []
for jj in range(333):
    a, b, c = eig(jj)
    assert a < 0 < b < mp.mpf(137) / 15 < c and abs(a * b * c + 13) < mp.mpf(10) ** -18 and abs(a + b + c - (12 + 15 * jj)) < mp.mpf(10) ** -18
    rows.append((jj, a, b, c))
assert [round(float(x), 5) for x in rows[0][1:]] == [-0.4409, 3.18585, 9.25505]
assert [round(float(x), 5) for x in rows[1][1:]] == [-0.07968, 9.04878, 18.0309]
assert [round(float(x), 5) for x in rows[8][1:]] == [-0.01159, 9.12667, 122.88492]
for jj in (-10 ** 6, -400, -1, 1000, 10 ** 6):
    a, b, c = eig(jj)
    assert a < 0 < b < mp.mpf(137) / 15 < c                                                    # the bracket holds for negative j too
big = eig(10 ** 6)
assert abs(big[0] * 10 ** 6 + mp.mpf(13) / 137) < 1e-6 and abs(big[1] - mp.mpf(137) / 15) < 1e-5 and abs(big[2] - 15 * 10 ** 6 - mp.mpf(43) / 15) < 1e-5
OUT = ROOT / "records" / "farm124_eigenvalues_A_j_2026_12_11.csv"
text = "j,permanent,determinant,eig_negative,eig_middle,eig_largest\n" + "".join(f"{jj},{133 + 2 * jj},-13,{mp.nstr(a, 15)},{mp.nstr(b, 15)},{mp.nstr(c, 15)}\n" for jj, a, b, c in rows)
if OUT.exists():
    assert OUT.read_text() == text
else:
    OUT.write_text(text)
print("A_j: charpoly L^3 - (12+15j)L^2 + (24+137j)L + 13; three real eigenvalues for every j (bracketed by 0 and 137/15); irreducible over Q for integer j; table j = 0..332")
print("all assertions passed")
