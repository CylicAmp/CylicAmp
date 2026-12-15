# CLASS: AUDIT
"""
Audit of "FARM 116-D -- Four-sheet monodromy and fourth-root asymmetry" (owner's message, 2026-12-15, computed in the owner's EGOR; word for
word in records/pasted_farm116d_fourth_root_as_given_2026_12_15.md). In the copy, "937^(k-1)" and "1873^(k-1)" are 9*37^(k-1) and
18*73^(k-1) (the multiplication sign was lost). R = [[13, 6], [2, 1]], K = R - 7I, t^2 = 48, lambda = 7 + t.

RESULTS -- every claim right:
  K^2 = 48 I; -48 = 26 mod 37 = 10^2, -48 = 25 mod 73 = 5^2; J = K/u has J^2 = -I, J^4 = I, det J = 1, JR = RJ at every level k = 1..8 (Hensel,
    2u a unit); {I, J, -I, -J} is cyclic of order 4. w^4 = z: once round z = 0 multiplies w by e^(2 pi i/4) = i.
  t = 14 at 37 (196 = 11 = 48 mod 37), t = 11 at 73 (121 = 48 mod 73); (7 + t)(7 - t) = 49 - 48 = 1; R (t + 6, 2) = (7 + t)(t + 6, 2) and
    det[(t + 6, 2), (6 - t, 2)] = 4t, exactly.
  FARM 115-D's identity R^9 + I = 2701 R^3 (R^3 + I) is exact over the integers (Cayley-Hamilton for R^3: trace 2702, det 1), det(R^3 + I) = 2704
    = 52^2, and 2701 = 37 x 73: trace(R^3) = 2702 = 1 mod p is the condition Phi_18(lambda) = lambda^6 - lambda^3 + 1 = 0, and p | 2701 picks out
    exactly 37 and 73. ord lambda = ord R = 18 p^(k-1) for k = 1..8 (R^9 + I = p x unit mod p^2, so R^18 is not I mod p^2).
  Centralizer: exhaustive over all p^4 matrices mod p, the matrices commuting with R are aI + bK (p^2 of them) and p - 1 = 36, 72 have det 1; at
    k = 2, (p - 1)p = 1,332 and 5,256 -- right, cyclic of order (p - 1)p^(k-1).
  Roots, exhaustive over all p^4 matrices mod p: X^4 = R has 0 solutions mod 37 and 4 in SL(2, F_73) (16 in GL(2, F_73)); X^2 = R has 2 in SL at
    both primes (4 in GL). The four printed matrices (7,51,17,51), (58,64,70,3), (15,9,3,70), (66,22,56,22) are exactly the four, det 1, X^4 = R.
  Lifted to k = 8: four roots at every level, each of order 72 x 73^(k-1) = (p - 1)p^(k-1) -- every fourth root GENERATES the centralizer; the four
    roots are X, XJ, -X, -XJ; X = aI + bK with a = (x + 1/x)/2, b = (x - 1/x)/(2t). Counts of x^d = lambda among all units mod p^k (k <= 3, d <= 12)
    = gcd(d, H) when 18 p^(k-1) | H/gcd(d, H), else 0 -- the paste's rule, on every case.
  Mixed modulus 2701 = 37 x 73: J exists (CRT, J^2 = -I mod 2701), no fourth root (it would reduce to one mod 37).
ADDED: the asymmetry in one line -- a fourth root exists exactly when 18 x 4 = 72 divides p - 1 (and a square root when 36 does):
  37 - 1 = 36 = 4 x 9, 36/4 = 9 and 18 does not divide 9; 73 - 1 = 72 = 8 x 9, 72/4 = 18. Root counts of X^d = R in SL(2, F_p), d = 1..12:
  37 -> 1, 2, 0, 0, 1, 0, 1, 0, 0, 2, 1, 0 and 73 -> 1, 2, 0, 4, 1, 0, 1, 0, 0, 2, 1, 0 (d = 4 is the only place they differ).
"496 successful assertions across 16 levels" counts audit.py's own assertions, which did not come with the message.
Prior art: 2701 = 37 x 73 = T(73) is z2701_37x73_qed.py (2026-09-22); FARM 115-D is not in the repository.
"""
from math import gcd

import numpy as np

R = ((13, 6), (2, 1))
K = ((6, 6), (2, -6))
I2 = ((1, 0), (0, 1))


def mul(X, Y, M):
    return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) % M for j in range(2)) for i in range(2))


def mpow(X, e, M):
    Y = ((1 % M, 0), (0, 1 % M))
    B = tuple(tuple(v % M for v in row) for row in X)
    while e:
        if e & 1:
            Y = mul(Y, B, M)
        B = mul(B, B, M)
        e >>= 1
    return Y


def red(X, M):
    return tuple(tuple(v % M for v in row) for row in X)


def lin(a, X, b, Y, M):
    return tuple(tuple((a * X[i][j] + b * Y[i][j]) % M for j in range(2)) for i in range(2))


def det(X, M):
    return (X[0][0] * X[1][1] - X[0][1] * X[1][0]) % M


def hensel(f, df, x, p, k):
    M = p
    for _ in range(1, k):
        M *= p
        x = (x - f(x) * pow(df(x), -1, M)) % M
    return x


# ---- exact identities ---------------------------------------------------------------------------------------------------------
assert mul(K, K, 10 ** 9) == ((48, 0), (0, 48)) and R[0][0] * R[1][1] - R[0][1] * R[1][0] == 1
R3 = mpow(R, 3, 10 ** 30)
R9 = mpow(R, 9, 10 ** 30)
assert R3 == ((2521, 1170), (390, 181)) and R3[0][0] + R3[1][1] == 2702 and 2702 == 14 ** 3 - 3 * 14
lhs = tuple(tuple(R9[i][j] + (i == j) for j in range(2)) for i in range(2))
R3pI = tuple(tuple(R3[i][j] + (i == j) for j in range(2)) for i in range(2))
rhs = tuple(tuple(2701 * v for v in row) for row in mul(R3, R3pI, 10 ** 30))
assert lhs == rhs                                                                                # R^9 + I = 2701 R^3 (R^3 + I)
assert R3pI[0][0] * R3pI[1][1] - R3pI[0][1] * R3pI[1][0] == 2704 == 52 ** 2 and 2701 == 37 * 73 == 73 * 74 // 2
assert [p for p in range(3, 3000) if all(p % q for q in range(2, int(p ** 0.5) + 1)) and (2702 - 1) % p == 0] == [37, 73]

U0 = {37: 10, 73: 5}
T0 = {37: 14, 73: 11}
for p in (37, 73):
    assert (U0[p] ** 2 + 48) % p == 0 and (T0[p] ** 2 - 48) % p == 0
    t = T0[p]
    v1, v2 = (t + 6, 2), (6 - t, 2)
    for v, lam in ((v1, 7 + t), (v2, 7 - t)):
        Rv = (13 * v[0] + 6 * v[1], 2 * v[0] + v[1])
        assert (Rv[0] - lam * v[0]) % p == 0 and (Rv[1] - lam * v[1]) % p == 0
    assert v1[0] * v2[1] - v2[0] * v1[1] == 4 * t                                               # exactly, over Z
    lam = 7 + t
    assert (lam ** 6 - lam ** 3 + 1) % p == 0 and (lam * (7 - t)) % p == 1                     # Phi_18(lambda) = 0, reciprocal pair
assert (-48) % 37 == 26 and (-48) % 73 == 25

# ---- exhaustive census mod p: centralizer, square and fourth roots -------------------------------------------------------------
CENSUS = {}
for p in (37, 73):
    b, c, d = (g.ravel() for g in np.meshgrid(np.arange(p), np.arange(p), np.arange(p), indexing="ij"))
    comm = sl_comm = r4 = r4sl = r2 = r2sl = 0
    roots4 = []
    for a in range(p):
        e00 = (a * a + b * c) % p
        e01 = (a * b + b * d) % p
        e10 = (c * a + d * c) % p
        e11 = (c * b + d * d) % p
        dt = (a * d - b * c) % p
        cm = ((13 * a + 2 * b - 13 * a - 6 * c) % p == 0) & ((6 * a + b - 13 * b - 6 * d) % p == 0) & \
             ((13 * c + 2 * d - 2 * a - c) % p == 0) & ((6 * c + d - 2 * b - d) % p == 0)       # XR = RX
        comm += int(cm.sum())
        sl_comm += int((cm & (dt == 1)).sum())
        q2 = (e00 == 13) & (e01 == 6) & (e10 == 2) & (e11 == 1)
        r2 += int(q2.sum())
        r2sl += int((q2 & (dt == 1)).sum())
        f00 = (e00 * e00 + e01 * e10) % p
        f01 = (e00 * e01 + e01 * e11) % p
        f10 = (e10 * e00 + e11 * e10) % p
        f11 = (e10 * e01 + e11 * e11) % p
        q4 = (f00 == 13) & (f01 == 6) & (f10 == 2) & (f11 == 1)
        r4 += int(q4.sum())
        hit = q4 & (dt == 1)
        r4sl += int(hit.sum())
        for i in np.nonzero(hit)[0]:
            roots4.append((a, int(b[i]), int(c[i]), int(d[i])))
    CENSUS[p] = (comm, sl_comm, r2, r2sl, r4, r4sl)
    if p == 73:
        ROOTS73 = sorted(roots4)
assert CENSUS[37] == (37 ** 2, 36, 4, 2, 0, 0) and CENSUS[73] == (73 ** 2, 72, 4, 2, 16, 4), CENSUS
PRINTED = [(7, 51, 17, 51), (58, 64, 70, 3), (15, 9, 3, 70), (66, 22, 56, 22)]
assert ROOTS73 == sorted(PRINTED)
for x in PRINTED:
    X = ((x[0], x[1]), (x[2], x[3]))
    assert det(X, 73) == 1 and mpow(X, 4, 73) == red(R, 73)

# ---- centralizer at k = 2: [[a, 3c], [c, a - 6c]], det a^2 - 6ac - 3c^2 ---------------------------------------------------------
for p in (37, 73):
    M = p * p
    cc = np.arange(M, dtype=np.int64)
    n = 0
    for a in range(M):
        n += int(((a * a - 6 * a * cc - 3 * cc * cc - 1) % M == 0).sum())
    assert n == (p - 1) * p, (p, n)

# ---- every level k = 1..8 ---------------------------------------------------------------------------------------------------------
KMAX = 8
LIFTED = {}
for p in (37, 73):
    for k in range(1, KMAX + 1):
        M = p ** k
        u = hensel(lambda z: z * z + 48, lambda z: 2 * z, U0[p], p, k)
        t = hensel(lambda z: z * z - 48, lambda z: 2 * z, T0[p], p, k)
        assert (u * u + 48) % M == 0 and (t * t - 48) % M == 0
        J = red(tuple(tuple(v * pow(u, -1, M) for v in row) for row in K), M)
        mI = red(((-1, 0), (0, -1)), M)
        assert mul(J, J, M) == mI and mpow(J, 4, M) == red(I2, M) and det(J, M) == 1 and mul(J, red(R, M), M) == mul(red(R, M), J, M)
        lam = (7 + t) % M
        D, H = 18 * p ** (k - 1), (p - 1) * p ** (k - 1)
        assert pow(lam, D, M) == 1 and all(pow(lam, D // q, M) != 1 for q in (2, 3) + ((p,) if k > 1 else ()))
        assert mpow(R, D, M) == red(I2, M) and all(mpow(R, D // q, M) != red(I2, M) for q in (2, 3) + ((p,) if k > 1 else ()))
        exists4 = (H // gcd(4, H)) % D == 0
        exists2 = (H // gcd(2, H)) % D == 0
        assert exists2 and exists4 == (p == 73)
        if p == 73:
            base = sorted(x for x in range(1, 73) if (pow(x, 4, 73) - (7 + T0[73])) % 73 == 0)
            assert len(base) == 4
            Xs = []
            for x0 in base:
                x = hensel(lambda z: pow(z, 4, M) - lam, lambda z: 4 * pow(z, 3, M), x0, p, k)
                assert pow(x, 4, M) == lam
                xi = pow(x, -1, M)
                aa = (x + xi) * pow(2, -1, M) % M
                bb = (x - xi) * pow(2 * t, -1, M) % M
                X = lin(aa, I2, bb, K, M)
                assert det(X, M) == 1 and mpow(X, 4, M) == red(R, M)
                assert mpow(X, H, M) == red(I2, M) and all(mpow(X, H // q, M) != red(I2, M) for q in (2, 3) + ((p,) if k > 1 else ()))
                Xs.append(X)
            assert len(set(Xs)) == 4
            phases = [red(I2, M), J, mI, mul(mI, J, M)]
            assert {mul(Xs[0], P, M) for P in phases} == set(Xs)                                # a torsor under {I, J, -I, -J}
            if k == 1:
                assert sorted(tuple(v for row in X for v in row) for X in Xs) == sorted(PRINTED)
            LIFTED[k] = len(Xs)
assert LIFTED == {k: 4 for k in range(1, KMAX + 1)}

# ---- the root-count rule, against every unit mod p^k (k <= 3), d = 1..12 ------------------------------------------------------
ROOTS = {}
for p in (37, 73):
    for k in (1, 2, 3):
        M = p ** k
        t = hensel(lambda z: z * z - 48, lambda z: 2 * z, T0[p], p, k)
        lam = (7 + t) % M
        D, H = 18 * p ** (k - 1), (p - 1) * p ** (k - 1)
        units = [x for x in range(1, M) if x % p]
        for dd in range(1, 13):
            cnt = sum(1 for x in units if pow(x, dd, M) == lam)
            g = gcd(dd, H)
            assert cnt == (g if (H // g) % D == 0 else 0), (p, k, dd, cnt)
            if k == 1:
                ROOTS[(p, dd)] = cnt
assert [ROOTS[(37, dd)] for dd in range(1, 13)] == [1, 2, 0, 0, 1, 0, 1, 0, 0, 2, 1, 0]
assert [ROOTS[(73, dd)] for dd in range(1, 13)] == [1, 2, 0, 4, 1, 0, 1, 0, 0, 2, 1, 0]
for p in (37, 73):
    assert ((p - 1) % 36 == 0) and (((p - 1) % 72 == 0) == (p == 73))                          # square roots: 36 | p - 1; fourth: 72 | p - 1

# ---- the mixed modulus 2701 -------------------------------------------------------------------------------------------------------
J37 = red(tuple(tuple(v * pow(10, -1, 37) for v in row) for row in K), 37)
J73 = red(tuple(tuple(v * pow(5, -1, 73) for v in row) for row in K), 73)
JM = tuple(tuple((J37[i][j] * 73 * pow(73, -1, 37) + J73[i][j] * 37 * pow(37, -1, 73)) % 2701 for j in range(2)) for i in range(2))
assert mul(JM, JM, 2701) == red(((-1, 0), (0, -1)), 2701) and det(JM, 2701) == 1
assert CENSUS[37][4] == 0                                                                         # no fourth root mod 37, so none mod 37^a 73^b

print("identities: K^2 = 48I; R^9 + I = 2701 R^3 (R^3 + I) exactly; det(R^3 + I) = 2704; trace R^3 = 2702, p | 2701 -> {37, 73}")
print("census mod p (all p^4 matrices): centralizer p^2, det 1:", CENSUS[37][1], CENSUS[73][1], "; X^2 = R:", CENSUS[37][2:4], CENSUS[73][2:4],
      "; X^4 = R:", CENSUS[37][4:], CENSUS[73][4:])
print("the four printed roots mod 73 right; k = 1..8: J^2 = -I, ord R = 18 p^(k-1), four roots at 73 of order 72*73^(k-1), torsor under J")
print("root counts d = 1..12 at 37:", [ROOTS[(37, dd)] for dd in range(1, 13)], "at 73:", [ROOTS[(73, dd)] for dd in range(1, 13)])
print("all assertions passed")
