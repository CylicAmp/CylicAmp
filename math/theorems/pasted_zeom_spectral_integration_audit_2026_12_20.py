# CLASS: AUDIT
"""
Audit of the pasted document "ZEOM spectral integration -- 2026-12-19" (2026-12-20; it arrived with the owner's words "run the 1137
triangle through EGOR"). Source as given: records/pasted_zeom_spectral_integration_as_given_2026_12_20.md.

VERDICTS (right / wrong, with the number), every one re-run here
  A_eps = diag(0, eps, 1, 2, ..., 34) is 36 x 36 (2 + 34 entries); at eps = 0 the zero eigenvalue has multiplicity 2 -- right.
  PROVEN line: for Hermitian A and its spectral projector P_l, P_l A^k Omega = l^k P_l Omega -- right (A P_l = l P_l); checked exactly in
    rational arithmetic on a non-diagonal 36 x 36 control A = H diag(0, 0, 1, ..., 34) H (H a rational Householder reflection) for
    l = 0 and l = 3, k = 0 .. 3. Hence P_l K_m(A, Omega) = span(P_l Omega), dimension <= rank(P_l Omega) <= b -- right.
  rational projected-Krylov ranks for b = 1, 2, 4: 1, 2, 2 -- right (exact, on the diagonal control and on the Householder one).
  candidate bank: exact rank 10 at eps = 0, 12 at eps = 10^-10 -- right; Gram block [[1, 1], [1, 1 + eps^2]] -- right; its eigenvalues
    ((2 + eps^2) +- sqrt(4 + eps^4))/2 -- right, so the larger singular value is sqrt((2 + eps^2 + sqrt(4 + eps^4))/2) and, since the
    product of the two is sqrt(det) = eps, the smaller is eps over it -- right; the other eight are 1 -- right.
  truncated SVD, relative cutoffs 1e-8, 1e-12, 1e-15: eps = 0 -> rank 10, 10, 10 -- right; eps = 1e-10 -> 10, 12, 12 -- right (the small
    singular value is 7.07e-11 = 1e-10 / sqrt 2, 5.0e-11 of the largest).
  contour (midpoint rule, |z| = 0.5, 128 nodes) on the UNSCALED operator: the filter of eigenvalue l is 1 / (1 + (l/0.5)^128);
    two zeros -> 2.000000000000000, one zero at 0.6 -> 1.000000000073249, at 0.4999 -> 1.506400290478047, at 0.5001 -> 1.493600989312288
    -- all four right (the resolvent sum reproduces every printed digit; the closed form agrees to 1e-15). The "operator scaled to norm
    one" belongs to the Krylov baseline only: scaled by 1/34 the same contour would count 18.5002, not 2.
  "Floating-point b = 1 ... recovered 2 modes" (the discrepancy-ledger case) -- reproduced: a plain-Python b = 1 Arnoldi with double
    reorthogonalisation on A_0 / 34 never breaks down at the absolute 1e-12 threshold in 40 of 40 starts and captures both zero
    directions; in exact arithmetic the Krylov space has dimension 35 (35 distinct eigenvalues), the 36th vector is rounding noise.
  the three arXiv sources exist and match (checked 2026-12-20): 2612.20030 Kressner, Shao, "Sharp bounds for cluster robustness of
    randomized small-block Lanczos methods" (12 Dec 2026); 2612.26289 Wang, Guo, Xie, "Block SVQB-Cholesky QR Algorithms for
    Tall-Skinny Orthogonalization" (16 Dec 2026); 2612.19696 Chen, Ding, Li, Lin, "A Corrected Composite Contour Trace Estimator for
    Verifying Non-Hermitian Spectral Bounds" (12 Dec 2026).
  Faults that change a number: none.
  Needs the script ZEOM_Spectral_Control_Audit_2026_12_19.py (not in the paste): the b = 1 residual 1.10e-14, the b = 2 projector error
    4.29e-15 (both depend on its starting block), and the counts 50 passed / 46 + 2 initial.

CONNECTIONS (asserted below: the file exists and holds the line)
  egor_v29_modules_through_egor_2026_12_20.py   V29's spectral family is wheel.penrose_checks in igor_wheel_zeom_v28 (still missing),
                                                 a different synthetic 36 x 36: symbolic rank 33 at t = 0, 34 otherwise (here 34 and 35).
  the V29 record, spectral round 5: t = 1e-10, numeric rank 33 under a 1e-8 cutoff against symbolic 34 (PRECISION_LIMIT) -- the same
    effect as the candidate bank here: a 1e-10 direction dropped under a 1e-8 cutoff, kept under 1e-12.
"""
import json
import math
import random
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
PASTE = (ROOT / "records" / "pasted_zeom_spectral_integration_as_given_2026_12_20.md").read_text(encoding="utf-8")
for line in ("Control operator: A_epsilon = diag(0, epsilon, 1, 2, ..., 34).", "1.000000000073249 (true count 1)",
             "1.506400290478047 (true count 2)", "1.493600989312288 (true count 1)", "Rank 10 at cutoff 1e-8; rank 12 at 1e-12 and 1e-15"):
    assert line in PASTE, line
n = 36
DIAG = [0, 0] + list(range(1, 35))
assert len(DIAG) == n and DIAG.count(0) == 2 and len(set(DIAG)) == 35


# ---------- exact rational arithmetic ----------
def matmul(A, B):
    Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(row, col) if a and b) for col in Bt] for row in A]


def rank(M):
    M = [list(r) for r in M]
    rk, cols = 0, len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def eye(k):
    return [[Fr(int(i == j)) for j in range(k)] for i in range(k)]


v = [Fr((7 * i * i + 3 * i + 1) % 11 - 5) for i in range(n)]
vv = sum(x * x for x in v)
H = [[Fr(int(i == j)) - 2 * v[i] * v[j] / vv for j in range(n)] for i in range(n)]       # rational Householder: H = H^T = H^-1
assert matmul(H, H) == eye(n)
Dm = [[Fr(DIAG[i]) if i == j else Fr(0) for j in range(n)] for i in range(n)]
A = matmul(matmul(H, Dm), H)
assert all(A[i][j] == A[j][i] for i in range(n) for j in range(n))


def projector(lam):
    E = [[Fr(int(i == j and DIAG[i] == lam)) for j in range(n)] for i in range(n)]
    return matmul(matmul(H, E), H)


R = random.Random(20261219)
OMEGA = [[Fr(R.randint(-9, 9)) for _ in range(4)] for _ in range(n)]
for lam in (0, 3):
    P = projector(lam)
    assert matmul(P, P) == P and matmul(A, P) == [[lam * x for x in row] for row in P]
    Ak, PO = eye(n), matmul(P, OMEGA)
    for k in range(4):
        assert matmul(P, matmul(Ak, OMEGA)) == [[Fr(lam) ** k * x for x in row] for row in PO], (lam, k)
        Ak = matmul(Ak, A)


def projected_krylov_rank(Aop, P, b, m=4):
    blk = [row[:b] for row in OMEGA]
    K = [list(r) for r in blk]
    for _ in range(m - 1):
        blk = matmul(Aop, blk)
        K = [r + s for r, s in zip(K, blk)]
    return rank(matmul(P, K))


P0 = projector(0)
P0diag = [[Fr(int(i == j and DIAG[i] == 0)) for j in range(n)] for i in range(n)]
RANKS = {b: (projected_krylov_rank(Dm, P0diag, b), projected_krylov_rank(A, P0, b)) for b in (1, 2, 4)}
assert RANKS == {1: (1, 1), 2: (2, 2), 4: (2, 2)}


# ---------- candidate bank ----------
def bank(eps):
    X = [[0] * 12 for _ in range(n)]
    for k in range(10):
        X[k][k] = 1
    X[0][10], X[10][10], X[1][11], X[11][11] = 1, eps, 1, eps
    return X


assert rank([[Fr(x) for x in r] for r in bank(0)]) == 10 and rank([[Fr(x) for x in r] for r in bank(Fr(1, 10 ** 10))]) == 12
e = sp.symbols("epsilon", positive=True)
G = sp.Matrix([[1, 1], [1, 1 + e ** 2]])
X = sp.Matrix([[1, 1], [0, e]])                                                 # the e_1, e_1 + eps e_11 block, rows 1 and 11
assert sp.simplify(X.T * X - G) == sp.zeros(2, 2)
lp, lm = ((2 + e ** 2) + sp.sqrt(4 + e ** 4)) / 2, ((2 + e ** 2) - sp.sqrt(4 + e ** 4)) / 2
assert sp.simplify(lp + lm - G.trace()) == 0 and sp.simplify(sp.expand(lp * lm) - G.det()) == 0 and G.det() == e ** 2
big = sp.sqrt(lp)
assert sp.simplify(sp.sqrt(lm) - e / big) == 0
SV = {}
for eps in (0.0, 1e-10):
    s = np.linalg.svd(np.array(bank(eps), dtype=float), compute_uv=False)
    SV[eps] = [int((s > t * s[0]).sum()) for t in (1e-8, 1e-12, 1e-15)]
    assert int(np.isclose(s, 1.0, rtol=0, atol=1e-12).sum()) == 8
    b_ = math.sqrt((2 + eps ** 2 + math.sqrt(4 + eps ** 4)) / 2)
    assert abs(s[0] - b_) < 1e-15 and abs(s[1] - b_) < 1e-15
    if eps:
        assert abs(s[-1] - eps / b_) < 1e-15 and 4.99e-11 < s[-1] / s[0] < 5.01e-11     # SVD accuracy: about 1e-16 times the largest
assert SV == {0.0: [10, 10, 10], 1e-10: [10, 12, 12]}

# ---------- contour ----------
r_, N = 0.5, 128
Z = [complex(r_ * math.cos(2 * math.pi * (j + 0.5) / N), r_ * math.sin(2 * math.pi * (j + 0.5) / N)) for j in range(N)]


def contour(eigs):
    return sum((sum(z / (z - lam) for z in Z) / N).real for lam in eigs)


def closed(eigs):
    return sum(1 / (1 + (lam / r_) ** N) for lam in eigs)


CASES = {"two zeros": (0.0, 2.000000000000000), "0.6": (0.6, 1.000000000073249), "0.4999": (0.4999, 1.506400290478047),
         "0.5001": (0.5001, 1.493600989312288)}
for name, (moved, printed) in CASES.items():
    eigs = [0.0, moved] + list(range(1, 35))
    c, f = contour(eigs), closed(eigs)
    assert abs(c - printed) < 3e-15 and abs(f - printed) < 3e-15, (name, c, f)
    assert ("%.15f" % printed) in PASTE
assert abs(contour([x / 34 for x in DIAG]) - 18.5002384) < 1e-6                 # the scaled operator is not what was counted
assert round(closed([0.0, 0.4999] + list(range(1, 35)))) == 2 and round(closed([0.0, 0.5001] + list(range(1, 35)))) == 1


# ---------- floating-point b = 1 (pure Python: the same bits on every platform) ----------
D34 = [d / 34 for d in DIAG]


def dot(a, b):
    return math.fsum(x * y for x, y in zip(a, b))


def arnoldi1(v0, tol=1e-12):
    nv = math.sqrt(dot(v0, v0))
    Q = [[x / nv for x in v0]]
    while len(Q) < n:
        w = [d * x for d, x in zip(D34, Q[-1])]
        for _ in range(2):
            for q in Q:
                c = dot(q, w)
                w = [a - c * b for a, b in zip(w, q)]
        nw = math.sqrt(dot(w, w))
        if nw < tol:
            return Q
        Q.append([x / nw for x in w])
    return Q


FLOAT = []
for seed in range(40):
    Rs = random.Random(seed)
    Q = arnoldi1([2 * Rs.random() - 1 for _ in range(n)])
    g11, g22, g12 = (math.fsum(q[0] ** 2 for q in Q), math.fsum(q[1] ** 2 for q in Q), math.fsum(q[0] * q[1] for q in Q))
    tr, det = g11 + g22, g11 * g22 - g12 * g12
    lo = tr / 2 - math.sqrt(max(tr * tr / 4 - det, 0.0))
    FLOAT.append((len(Q), lo))
assert all(k == 36 and lo > 0.99 for k, lo in FLOAT)                             # both zero directions captured, every start

# ---------- connections ----------
REC = json.loads((ROOT / "records" / "supplied" / "egor_v29_physarum_recovery_2026_12_19" / "igor_physarum_audit_v29.json").read_text())
s5 = [x for x in REC["events"] if x["round"] == 5][0]
assert (s5["family"], s5["witness"]) == ("spectral", {"numeric_rank": 33, "precision_gate": "PRECISION_LIMIT", "symbolic_rank": 34})
V29M = (ROOT / "math" / "theorems" / "egor_v29_modules_through_egor_2026_12_20.py").read_text(encoding="utf-8")
assert '("penrose_checks", "spectral")' in V29M

print("ZEOM spectral controls: A_eps 36 x 36, zero multiplicity 2; P A^k Omega = l^k P Omega exact; projected Krylov ranks 1, 2, 2; bank "
      "rank 10 / 12, Gram [[1,1],[1,1+e^2]], small singular value eps / large; SVD ranks 10 10 10 and 10 12 12; contour 2.000000000000000, "
      "1.000000000073249, 1.506400290478047, 1.493600989312288 (unscaled operator); float b = 1 captures both zero modes in 40 of 40 starts")
