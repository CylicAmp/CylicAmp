# CLASS: AUDIT
"""
Pasted "Mathematical Synthesis & Rigorous Invariant Analysis" (2026-12-02): the vertical coordinate of a qubit's
stereographic point, the half-turn R_pi against the antipodal map alpha on the sphere, and the nine digits placed on
the sphere by z = d - 5 in three blocks B0 = {1,2,3}, B1 = {4,5,6}, B2 = {7,8,9}. Every line re-run here.

RIGHT:
  zeta = (|z|^2 - 1)/(|z|^2 + 1) with z = c1/c0 = e^{i phi} tan(theta/2) gives zeta = -cos(theta) (symbolic check).
    With this projection z = 0 (the state |0>) sits at the south pole (0,0,-1). Convention only: the usual Bloch vector
    has <sigma_z> = cos(theta), |0> at the north pole, so this zeta is minus the usual vertical coordinate.
  R_pi(xi, eta, zeta) = (-xi, -eta, zeta): det +1, acts as z -> -z, fixed points z = 0 and z = infinity (the poles).
  alpha = -identity: det -1, acts as z -> -1/conj(z), no fixed points (|z|^2 = -1 has no solution).
  R_pi and alpha agree exactly on the equator zeta = 0.
  The table: all nine points, all R_pi and alpha images, every coordinate right; each point lies on the unit circle.
  Conclusions 1 and 3 right: at d = 4 and 6 (|z| = 1) the two maps give the same point; B0 and B2 lie in zeta > 0;
    B1 touches the equator at 4 and 6 and reaches the south pole at 5.
  Conclusion 2, "d = 5 is fixed by R_pi and sent to the north pole by alpha": right. The digit mirror d -> 10 - d is
    z -> -z on the digits, so it is not the antipodal map: right.

WRONG (changes a result): "r(d) = 10 - d strictly corresponds to the half-turn R_pi in SO(3)". All nine digit points have
  eta = 0. On that meridian the mirror sigma(xi, eta, zeta) = (-xi, eta, zeta) -- det -1, z -> -conj(z) -- gives exactly
  the same nine images as R_pi. The digits fix the map only on the meridian; whether it extends as a rotation or as a
  reflection is not decided by them.

CONNECTIONS (to work already in the repo):
  The ten-mirror map n -> 10 - n with orbits {1,9} {2,8} {3,7} {4,6} {5} (records/HANDOFF_2026_11_17_unified_as_given.md,
    section 5.4) is the pairing R_pi makes on the digit points; 5 is its fixed point, the south pole.
  The parabolic spear P(d) = d(10 - d) (parabolic_spear_audit.py, in the repo since 2026-10-06): 1 + z^2 = 26 - P(d), so
    zeta(d) = (24 - P(d)) / (26 - P(d)) and xi(d) = 2(d - 5) / (26 - P(d)). P(d) = P(10 - d) is why zeta is the same on
    each mirror pair.
  The points are the Pythagorean triples (2z, z^2 - 1, z^2 + 1): z = 2 -> (4, 3, 5), z = 3 -> (6, 8, 10) = 2 x (3, 4, 5),
    z = 4 -> (8, 15, 17).
  The blocks 123 | 456 | 789 are the rows of the owner's 3 x 3 grid (theorem_311_triad_lock_and_subgrid_map_gf37.py).

FALSIFICATION: any assertion failing.
"""
from fractions import Fraction as F

import sympy as sp

th = sp.symbols("theta", real=True)
z2 = sp.tan(th / 2) ** 2
assert sp.simplify((z2 - 1) / (z2 + 1) + sp.cos(th)) == 0                     # zeta = -cos(theta)


def P(z):
    """inverse stereographic map for real z (eta = 0): (xi, zeta)"""
    return F(2 * z, 1 + z * z), F(z * z - 1, z * z + 1)


TABLE = {1: (F(-8, 17), F(15, 17)), 2: (F(-3, 5), F(4, 5)), 3: (F(-4, 5), F(3, 5)), 4: (-1, 0), 5: (0, -1),
         6: (1, 0), 7: (F(4, 5), F(3, 5)), 8: (F(3, 5), F(4, 5)), 9: (F(8, 17), F(15, 17))}
for d, (xi, ze) in TABLE.items():
    assert P(d - 5) == (xi, ze) and xi ** 2 + ze ** 2 == 1
R_pi = lambda p: (-p[0], -p[1], p[2])
alpha = lambda p: (-p[0], -p[1], -p[2])
sigma = lambda p: (-p[0], p[1], p[2])                                             # mirror in the plane xi = 0
pt = {d: (TABLE[d][0], 0, TABLE[d][1]) for d in TABLE}

# the maps on the table
assert all(R_pi(pt[d]) == (-pt[d][0], 0, pt[d][2]) and alpha(pt[d]) == (-pt[d][0], 0, -pt[d][2]) for d in pt)
assert [d for d in pt if R_pi(pt[d]) == alpha(pt[d])] == [4, 6]                  # exactly where zeta = 0
assert R_pi(pt[4]) == alpha(pt[4]) == pt[6] == (1, 0, 0) and R_pi(pt[6]) == alpha(pt[6]) == pt[4]
assert R_pi(pt[5]) == pt[5] == (0, 0, -1) and alpha(pt[5]) == (0, 0, 1)
assert all(R_pi(pt[d]) == pt[10 - d] for d in pt)                                # the digit mirror is R_pi on the digits
assert all(alpha(pt[d]) != pt[10 - d] for d in pt if d not in (4, 6))            # and not alpha
assert all(pt[d][2] > 0 for d in (1, 2, 3, 7, 8, 9)) and [pt[d][2] for d in (4, 5, 6)] == [0, -1, 0]

# complex forms: R_pi is z -> -z, alpha is z -> -1/conj(z) (checked on real z), sigma is z -> -conj(z)
assert all(P(-z) == (-P(z)[0], P(z)[1]) for z in range(-6, 7))
assert all(P(F(-1, z)) == (-P(z)[0], -P(z)[1]) for z in range(-6, 7) if z != 0)
# determinants
assert sp.Matrix([[-1, 0, 0], [0, -1, 0], [0, 0, 1]]).det() == 1 and (-sp.eye(3)).det() == -1
assert sp.Matrix([[-1, 0, 0], [0, 1, 0], [0, 0, 1]]).det() == -1

# the fault: on the digit meridian the mirror sigma and the rotation R_pi agree
assert all(sigma(pt[d]) == R_pi(pt[d]) for d in pt)

# connections
spear = lambda d: d * (10 - d)
assert all(1 + (d - 5) ** 2 == 26 - spear(d) for d in range(1, 10))
assert all(TABLE[d] == (F(2 * (d - 5), 26 - spear(d)), F(24 - spear(d), 26 - spear(d))) for d in TABLE)
assert all(spear(d) == spear(10 - d) for d in range(1, 10))
assert [(2 * z, z * z - 1, z * z + 1) for z in (2, 3, 4)] == [(4, 3, 5), (6, 8, 10), (8, 15, 17)]

if __name__ == "__main__":
    print("Bloch / digit-sphere paste: every coordinate right; zeta = -cos(theta)")
    print("d -> 10 - d is z -> -z on the digits; on that meridian the mirror xi -> -xi gives the same images as R_pi")
