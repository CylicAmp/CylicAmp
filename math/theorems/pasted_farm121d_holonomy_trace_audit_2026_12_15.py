# CLASS: AUDIT
"""
Audit of "FARM 121-D -- RSL holonomy trace and logarithm theorem" (pasted 2026-12-15, the owner's EGOR output; word for word in
records/pasted_farm121d_holonomy_trace_as_given_2026_12_15.md). Q = 2I - J (J = all-ones, 4 x 4), S_i = I - 2 e_i e_i^T Q, M_i = S_i S_i^T,
H_ab = M_1^a M_2^b M_1^-a M_2^-b, u = 7 + 4 sqrt3, q_0 = 0, q_1 = 1, q_(a+1) = 4 q_a - q_(a-1).

RESULTS -- every claim right:
  M_1, M_2 are integer matrices with det 1 and characteristic polynomial (x - 1)^2 (x^2 - 14x + 1): eigenvalues 1, 1, u, 1/u; each fixes a
    plane, both fix (0, 0, 1, -1), whose Q-norm is 4 > 0.
  q_a = (r^a - r^-a)/(r - 1/r), r = 2 + sqrt3, r^2 = u, and q_a^2 = (u^a + u^-a - 2)/12 -- exact in Q(sqrt3), a = -10..10.
  tr(H_ab) = (32 q_a^2 q_b^2 - 2)^2: the 25 certificate points a, b = 0..4, and all 225 pairs a, b = -7..7 -- right. The certificate argument is
    sound: M_1^a = P_1 + u^a P_u + u^-a P_(1/u) exactly (spectral projectors), so tr(H_ab) lies in span{u^(ja + kb) : j, k = -2..2}, and the 5 x 5
    Vandermonde in u^-2..u^2 has nonzero determinant.
  The 21 words 1 <= b <= a <= 6: chi_H = (x - 1)^2 (x^2 - t x + 1), t = tr H - 2, (H - I)(H^2 - tH + I) = 0, rank(H - I) = 2, H fixes (0,0,1,-1),
    and H^T Q H = Q -- the orthogonality the paste uses is there: S_i^T Q S_i = Q and Q^2 = 4I (Q^-1 = Q/4), so S_i^T and M_i preserve Q too.
    tr H >= 900 > 4 (a = b = 1: T = 30).
  The 21 discriminants: t^2 - 4 = d s^2 with d = 14, 254, 4094, 3598, 57598, 809998, 50174, 802814, 11289598, 157351934, 698894, 11182334,
    297262, 2191737854, 623030126, 9734398, 155750398, 2190239998, 30527078398, 425208326398, 5922408959998 (pairs in the order (1,1), (2,1),
    (2,2), (3,1), ...): all distinct, none 3, factorizations reconstruct; lambda = (t + s sqrt d)/2 > 1 has norm 1.
  The character-projection proof is right (g(u_j) = u_j^(chi_j(g)) > 0 for every embedding, character orthogonality, then unique factorization),
    shown exactly on the 2, 3, 6 control (units 3 + 2sqrt2, 2 + sqrt3, 5 + 2sqrt6 in Q(sqrt2, sqrt3), |G| = 4).
  Baker 1975, Theorem 2.1 is the statement used (MathWorld, Baker's Theorem, checked 2026-12-15); counts: 22 holonomy logs + log 37 + log 73 + i pi
    = 25, with 1: 26; C(25, 2) = 300; Schanuel on (1, i pi, 22 logs, log 37, log 73) gives e, pi, the 22 logs, log 37, log 73 = 26 numbers.
ADDED:
  d = 2 x squarefree(8 q_a^2 q_b^2 - 1) for every a, b >= 1, since t^2 - 4 = 2 (8 Q T)^2 (8 Q^2 - 1) with Q = q_a q_b, T = 32 Q^2 - 2. So every
    d is even and none is 3 for ALL a, b >= 1, not only on the grid (the paste claims d != 3 on the grid only).
  The 22 discriminants (the 21 and 3) are independent mod squares: F_2-rank 22 over 38 primes, so G = (Z/2)^22 -- stronger than the distinct
    characters the proof needs.
  The S_i are the four generators of the Apollonian group, Q = 2 Q_D with Q_D the Descartes form, and the S_i^T generate the dual group; S_i
    and S_i^T together generate the super-Apollonian group (Graham, Lagarias, Mallows, Wilks, Yan, arXiv math/0010298 and math/0010302), so every
    M_i and H_ab lies in it. Their (7.3) is the reason transposes preserve the form.
Parents FARM 114-D, 118-D, 120-D and audit.py did not come with the message; every claim above is re-run without them.
"""
import math

import sympy as sp

I4 = sp.eye(4)
Q = 2 * I4 - sp.ones(4, 4)


def e(i):
    v = sp.zeros(4, 1)
    v[i] = 1
    return v


S = [I4 - 2 * e(i) * e(i).T * Q for i in range(4)]
M1, M2 = S[0] * S[0].T, S[1] * S[1].T
M1i, M2i = M1.inv(), M2.inv()
x = sp.symbols("x")
s3 = sp.sqrt(3)
u = 7 + 4 * s3
r = 2 + s3

# ---- the generators -------------------------------------------------------------------------------------------------------------
assert S[0] == sp.Matrix([[-1, 2, 2, 2], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])                # the Apollonian reflection
assert Q * Q == 4 * I4
for i in range(4):
    assert S[i] * S[i] == I4 and S[i].T * Q * S[i] == Q and S[i] * Q * S[i].T == Q
v = sp.Matrix([0, 0, 1, -1])
for Mi, Mii in ((M1, M1i), (M2, M2i)):
    assert Mi.det() == 1 and Mii == Mii.applyfunc(lambda z: sp.Integer(int(z)))
    assert sp.expand(Mi.charpoly(x).as_expr() - (x - 1) ** 2 * (x ** 2 - 14 * x + 1)) == 0
    assert (Mi - I4).rank() == 2 and Mi * v == v and Mi.T * Q * Mi == Q
assert (v.T * Q * v)[0] == 4 and sp.expand(r ** 2 - u) == 0


def q(a):
    if a < 0:
        return -q(-a)
    y0, y1 = 0, 1
    for _ in range(a):
        y0, y1 = y1, 4 * y1 - y0
    return y0


for a in range(-10, 11):
    assert sp.simplify((r ** a - r ** -a) / (r - 1 / r) - q(a)) == 0
    assert sp.simplify(q(a) ** 2 - (u ** a + u ** -a - 2) / 12) == 0


def mp_(A, Ai, n):
    return A ** n if n >= 0 else Ai ** (-n)


def H(a, b):
    return mp_(M1, M1i, a) * mp_(M2, M2i, b) * mp_(M1, M1i, -a) * mp_(M2, M2i, -b)


# ---- the trace law ----------------------------------------------------------------------------------------------------------------
TR = {}
for a in range(-7, 8):
    for b in range(-7, 8):
        TR[(a, b)] = H(a, b).trace()
        assert TR[(a, b)] == (32 * q(a) ** 2 * q(b) ** 2 - 2) ** 2, (a, b)
assert len(TR) == 225
# spectral decomposition of M_1^a and the Vandermonde behind the 25-point certificate
P = {}
for lam in (1, u, 1 / u):
    others = [m for m in (1, u, 1 / u) if m != lam]
    num = sp.eye(4)
    for m in others:
        num = num * (M1 - m * I4) / (lam - m)
    P[lam] = num.applyfunc(sp.simplify)
for a in range(-3, 4):
    lhs = mp_(M1, M1i, a)
    rhs = (P[1] + u ** a * P[u] + u ** -a * P[1 / u]).applyfunc(sp.simplify)
    assert lhs == rhs
V = sp.Matrix(5, 5, lambda i, j: (u ** (j - 2)) ** i)
assert sp.simplify(V.det()) != 0

# ---- the 21 words ----------------------------------------------------------------------------------------------------------------
WORDS = [(a, b) for a in range(1, 7) for b in range(1, a + 1)]
assert len(WORDS) == 21
DS = []
for a, b in WORDS:
    h = H(a, b)
    t = h.trace() - 2
    assert sp.expand(h.charpoly(x).as_expr() - (x - 1) ** 2 * (x ** 2 - t * x + 1)) == 0
    assert ((h - I4) * (h * h - t * h + I4)).is_zero_matrix and (h - I4).rank() == 2
    assert h * v == v and h.T * Q * h == Q and h.det() == 1 and t + 2 >= 900
    D = t * t - 4
    f = sp.factorint(D)
    d = math.prod(p for p, k in f.items() if k % 2)
    s2 = D // d
    s = math.isqrt(s2)
    assert s * s == s2 and d * s * s == D and math.prod(p ** k for p, k in f.items()) == D
    assert all(sp.isprime(p) for p in f)
    lam = (t + s * sp.sqrt(d)) / 2
    assert sp.expand(lam * (t - s * sp.sqrt(d)) / 2) == 1 and lam > 1                         # norm one, > 1
    Qab = q(a) * q(b)
    m = 8 * Qab ** 2 - 1
    T = 32 * Qab ** 2 - 2
    assert t == T * T - 2 and D == 2 * (8 * Qab * T) ** 2 * m                                  # t^2 - 4 = 2 (8QT)^2 (8Q^2 - 1)
    assert d == 2 * math.prod(p for p, k in sp.factorint(m).items() if k % 2)
    DS.append(d)
assert DS == [14, 254, 4094, 3598, 57598, 809998, 50174, 802814, 11289598, 157351934, 698894, 11182334, 297262, 2191737854, 623030126,
              9734398, 155750398, 2190239998, 30527078398, 425208326398, 5922408959998]
assert len(set(DS)) == 21 and 3 not in DS and all(dd % 2 == 0 and dd > 1 for dd in DS)
ALLD = DS + [3]
primes = sorted({p for dd in ALLD for p in sp.factorint(dd)})
basis = []
for dd in ALLD:
    vv = sum(1 << primes.index(p) for p, k in sp.factorint(dd).items() if k % 2)
    for bv in basis:
        vv = min(vv, vv ^ bv)
    if vv:
        basis.append(vv)
assert (len(basis), len(primes)) == (22, 38)                                                    # independent mod squares

# ---- the character projection on the 2, 3, 6 control -----------------------------------------------------------------------------
s2_, s3_, s6_ = sp.sqrt(2), sp.sqrt(3), sp.sqrt(6)
UNITS = {2: 3 + 2 * s2_, 3: 2 + s3_, 6: 5 + 2 * s6_}
for dd, uu in UNITS.items():
    assert sp.expand(uu * (2 * uu.as_coeff_add()[0] - uu)) == 1                                # norm one
G = [(1, 1), (1, -1), (-1, 1), (-1, -1)]                                                       # signs on sqrt2, sqrt3
chi = {2: lambda g: g[0], 3: lambda g: g[1], 6: lambda g: g[0] * g[1]}
for g in G:
    for dd, uu in UNITS.items():
        img = uu.subs({s2_: g[0] * s2_, s3_: g[1] * s3_, s6_: g[0] * g[1] * s6_}, simultaneous=True)
        assert sp.simplify(img - uu ** chi[dd](g)) == 0 and img > 0
for j in UNITS:
    assert sum(chi[j](g) for g in G) == 0
    for k in UNITS:
        assert sum(chi[j](g) * chi[k](g) for g in G) == (4 if j == k else 0)
assert sp.Matrix([[chi[j](g) for j in UNITS] for g in G]).rank() == 3

# ---- the counts --------------------------------------------------------------------------------------------------------------------
N_HOL = len(DS) + 1
N_LOGS = N_HOL + 2 + 1
assert (N_HOL, N_LOGS, N_LOGS + 1, math.comb(N_LOGS, 2)) == (22, 25, 26, 300)
assert 2 + N_HOL + 2 == 26                                                                        # e, pi, 22 logs, log 37, log 73

print("M_i: (x-1)^2 (x^2 - 14x + 1), Q-orthogonal, fix (0,0,1,-1); Q^2 = 4I; S_1 the Apollonian reflection")
print("trace law right on all 225 pairs a, b = -7..7; spectral form and Vandermonde right")
print("21 words: charpoly, annihilator, rank 2, H^T Q H = Q; d =", DS)
print("d = 2 x squarefree(8 q_a^2 q_b^2 - 1), all even; 22 d's independent mod squares (rank 22); 2,3,6 control right; 25 logs, 300 pairs")
print("all assertions passed")
