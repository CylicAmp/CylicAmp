# CLASS: AUDIT
"""
The owner's IGOR run (2026-12-04, "Ontology architecture test", the owner's tool, so the owner's results): symbolic
operators learned mod 37 (squaring, reversal, complement, doubling), the cosine attention kernel K_ij = cos(theta_i -
theta_j), theta_i = 2 pi i / m, on m = 9, 37, 73, 333, the Moebius branch (mu^2 = |mu|, square-free counts, coprime pairs).
Every number given is RIGHT (re-run below):
  candidates 30 + 30 + 174 + 30 = 264;
  K has m^2 entries (81, 1,369, 5,329, 110,889), rank 2, eigenvalues m/2 twice (4.5, 18.5, 36.5, 166.5), trace m;
  K^2 = (m/2) K, so P = (2/m) K has P^2 = P;
  mu(n)^2 = |mu(n)| for n = 1..2000;
  square-free up to 37, 73, 333, 1000, 2000: 24, 46, 204, 608, 1,215; coprime ordered pairs: 863, 3,319, 67,631, 608,383,
  2,433,175.

BUILT ON THE REPO:
  Why rank 2 and K^2 = (m/2)K: K = U U^T with U the m x 2 matrix of the points (cos theta_i, sin theta_i) on the circle, and
    U^T U = (m/2) I. K is the Gram matrix of points in one plane -- the same fact as the digit sphere's points on one great
    circle fixing only a 2-plane (pasted_o3_extension_parabola_palindromes_audit_2026_12_02.py).
  Difference kernel against product kernel: cos(2 pi i j / m) (a product, the real part of the DFT matrix) has rank (m+1)/2
    for odd m (9 -> 5, 37 -> 19); the repo's ZEOM cosine operator, built on cos(2 pi d_i d_j / 81) with weights, has full rank
    36 (records/HANDOFF_UNIFIED_2026_12_02.md section 11.4). cos(theta_i - theta_j) keeps one frequency; a product kernel
    keeps them all.
  Moebius counts: square-free up to N = sum mu(d) [N/d^2] and coprime pairs = sum mu(d) [N/d]^2; both shares tend to 6/pi^2.
    IGOR's 863 (up to 37) and 608,383 (up to 1000) are the same numbers the repo got independently today
    (pasted_coprime_probability_built_2026_12_04.py); 608/1000 and 608,383/10^6 both sit at 0.608.
  The four operators by 37, as the repo has them: doubling is one 36-cycle (2 is a primitive root); squaring is 2-to-1 onto
    the 18 squares, which are 6 whole 137-orbits (harvest_built_on_owner_work_2026_12_04.py); complement x -> 37 - x is 18
    pairs (the negation antipode, orbit_negation_duality_gf37.py).
MISSING (blocks the transfer checks 76/76 and 1,660/1,660): the recovered expressions (the column is blank in the paste),
  the new seeds (the section is blank), and the executed Python and log (not attached).

FALSIFICATION: any assertion failing.
"""
from math import isqrt

import numpy as np
from sympy import mobius

assert 30 + 30 + 174 + 30 == 264
for m, ev in ((9, 4.5), (37, 18.5), (73, 36.5), (333, 166.5)):
    th = 2 * np.pi * np.arange(m) / m
    K = np.cos(th[:, None] - th[None, :])
    U = np.stack([np.cos(th), np.sin(th)], axis=1)
    w = np.sort(np.linalg.eigvalsh(K))[::-1]
    assert K.size == m * m and np.linalg.matrix_rank(K) == 2 and np.allclose(w[:2], ev) and np.allclose(w[2:], 0, atol=1e-8)
    assert np.allclose(K, U @ U.T) and np.allclose(U.T @ U, m / 2 * np.eye(2)) and np.allclose(K @ K, m / 2 * K)
    P = 2 / m * K
    assert np.allclose(P @ P, P) and abs(np.trace(K) - m) < 1e-9
for m in (9, 37):
    i = np.arange(m)
    assert np.linalg.matrix_rank(np.cos(2 * np.pi * np.outer(i, i) / m)) == (m + 1) // 2

assert all(int(mobius(n)) ** 2 == abs(int(mobius(n))) for n in range(1, 2001))
sqf = lambda N: sum(int(mobius(d)) * (N // (d * d)) for d in range(1, isqrt(N) + 1))
cop = lambda N: sum(int(mobius(d)) * (N // d) ** 2 for d in range(1, N + 1))
assert [sqf(N) for N in (37, 73, 333, 1000, 2000)] == [24, 46, 204, 608, 1215]
assert [cop(N) for N in (37, 73, 333, 1000, 2000)] == [863, 3319, 67631, 608383, 2433175]
assert sqf(37) == sum(1 for n in range(1, 38) if all(n % (k * k) for k in range(2, 7)))

x, c = 1, 0
while True:
    x, c = 2 * x % 37, c + 1
    if x == 1:
        break
assert c == 36 and len({y * y % 37 for y in range(1, 37)}) == 18 and sum(1 for y in range(1, 37) if y < 37 - y) == 18

if __name__ == "__main__":
    print("IGOR run: every number right; K = U U^T (points on a circle), K^2 = (m/2)K; Moebius counts match the repo's 6/pi^2 run")
