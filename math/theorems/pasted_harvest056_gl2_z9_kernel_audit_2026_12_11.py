# CLASS: AUDIT
"""
Audit of the pasted "Structural Audit & Invariant Ledger: HARVEST 056" (owner's message, 2026-12-11; kept as given in records/pasted_harvest056_gl2_z9_kernel_as_given_2026_12_11.md).
Every group below is built by enumeration mod 9, not from the paste's formulas.

G = {X in GL_2(Z/9Z) : det X = +-1 mod 9}, K = kernel of reduction mod 3, C = <A, B, U, S> (the paste's Q_8 = <A, B> and S_3 = <U, S>).

RIGHT (re-run):
  * |GL_2(F_3)| = 48; |K| = 27 and every element of K has det 1 (1 + 3t is never 8 mod 9); K is elementary abelian, (I + 3Y)(I + 3Z) = I + 3(Y + Z) mod 9; reduction mod 3 maps G onto GL_2(F_3);
    |G| = 1296 = 27 x 48 = 36^2 (and |GL_2(Z/9Z)| = 3888, so G has index 3).
  * M = [[2, 4], [6, 8]]: M^2 = [[1, 4], [6, 7]], M^3 = -I, order 6 (as in pasted_even_metric_lattice_2x2_audit_2026_12_10.py). T = [[2, 7], [6, 8]]: T^2 = [[1, 7], [6, 7]], T^3 = -I, order 6.
    M and T are the same matrix mod 3, and M T^-1 = [[1, 3], [0, 1]] = lift(0, 1, 0) in K.
  * D = AB = [[11, 31], [46, 106]] = [[2, 4], [1, 7]], BA = [[70, 50], [71, 47]] = [[7, 5], [8, 2]] = -D, A^2 = B^2 = D^2 = -I; <A, B> = {+-I, +-A, +-B, +-D}, order 8.
  * C = <A, B, U, S> has order 48, C meets K only in I (so C is a complement and C = GL_2(F_3) mod 3), T is in C, Q_8 is normal in C, C has 13 elements of order 2, a subgroup of order 16 exists (Sylow);
    U^3 = I, S^2 = I, SUS = U^-1 = U^2, <U, S> has order 6 and meets Q_8 only in I, C = Q_8 <U, S>. The binary octahedral group (48 unit quaternions, built exactly over Q(sqrt 2)) has 1 element of order 2.
  * conjugation by C on K (coordinates lift(a, b, c) = [[1 + 3a, 3b], [3c, 1 - 3a]]): Q(a, b, c) = a^2 + bc mod 3 is constant on orbits; orbits 1 (Q = 0, zero), 8 (Q = 0, nilpotent), 12 (Q = 1, split),
    6 (Q = 2, nonsplit); stabilizers in C 48, 6, 4, 8; the four representatives of the table sit in those four orbits.
  * V^Q8 = 0 and V^C = 0 (only I in K commutes with A and B). Exactly 27 complements to K in G, found by enumerating all 27 x 27 lifts of two generators of C; they are the 27 K-conjugates of C,
    so all complements are conjugate and H^1(GL_2(F_3), sl_2(F_3)) = 0 (number of complements = |Z^1| = 27 = |B^1| = |V| / |V^C|).
  * Psi(a, b, c) = 40a + 45b + 36c mod 60: 40, 45, 36 are the CRT idempotents for 3, 4, 5; Psi maps {0, 1, -1}^3 one-to-one onto B_60 = {n : n^3 = n mod 60} (27 elements: any n mod 3,
    n mod 4 in {0, 1, 3}, n mod 5 in {0, 1, 4}); Psi(1, 0, -1) = 4 = 64 mod 60; lift(1, 0, -1) = [[4, 0], [6, 7]], det 28 = 1 mod 9, cube I.
  * the last line ("|G_45 meet K| = 3", generators not provided): HARVEST 045's group <S, J, B> mod 9 (S = [[0, 1], [1, 0]], J = [[0, 1], [8, 0]], B = [[1, 4], [4, 8]], generators in
    records/pasted_even_metric_lattice_2x2_as_given_2026_12_10.md) has order 48 and meets K in exactly 3 elements: I, lift(0, 1, 2) = [[1, 3], [6, 1]], lift(0, 2, 1) = [[1, 6], [3, 1]], both in the
    Q = 2 orbit; its image mod 3 has order 16. Right with those generators. (So G_45 is not a complement; C is.)
FAULTS THAT CHANGE A NUMBER (the final value of section 2C is right; two slips on the way cancel):
  1. det(T) = 16 - 42 = -26 = 1 (mod 9), not 8, so T^-1 = adj(T) = [[8, 2], [3, 2]]. The paste's T^-1 = [[1, 7], [6, 7]] is T^2 = -T^-1.
  2. [[2, 4], [6, 8]] [[1, 7], [6, 7]] = [[26, 42], [54, 98]] is right, but it reduces to [[8, 6], [0, 8]] mod 9 (26 = 8, 42 = 6, 98 = 8), not [[1, 3], [0, 1]].
     With the right T^-1: M T^-1 = [[28, 12], [72, 28]] = [[1, 3], [0, 1]], the paste's final value.
IN THE FILE ONLY (no number changes): F is not defined in the paste (read as GL_2(F_3) acting through C; |F| = 48 either way). In step 4 of section 5 the reason is H^1 = 0 for "all complements are
conjugate" and V^F = 0 for the count 27; the paste gives V^F = 0 for both. The CRT map is a bijection of sets (B_60 is not closed under addition).
"""
import itertools
from fractions import Fraction

m = 9
I = ((1, 0), (0, 1))
NEG_I = ((8, 0), (0, 8))


def mul(X, Y, mod=m):
    return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) % mod for j in range(2)) for i in range(2))


def det(X, mod=m):
    return (X[0][0] * X[1][1] - X[0][1] * X[1][0]) % mod


def red(X, mod):
    return tuple(tuple(v % mod for v in r) for r in X)


def neg(X):
    return tuple(tuple((-v) % m for v in r) for r in X)


def gen(gens, mul_=mul, one=I):
    S, frontier = {one}, [one]
    while frontier:
        nxt = []
        for g in frontier:
            for h in gens:
                y = mul_(g, h)
                if y not in S:
                    S.add(y)
                    nxt.append(y)
        frontier = nxt
    return S


def order(X):
    k, Y = 1, X
    while Y != I:
        Y, k = mul(Y, X), k + 1
    return k


def inv(X):
    d = det(X)
    di = pow(d, -1, m)
    return red(((X[1][1] * di, -X[0][1] * di), (-X[1][0] * di, X[0][0] * di)), m)


def lift(a, b, c):
    return red(((1 + 3 * a, 3 * b), (3 * c, 1 - 3 * a)), m)


def coords(k):          # k = lift(a, b, c), coordinates mod 3
    return ((k[0][0] - 1) // 3 % 3, k[0][1] // 3 % 3, k[1][0] // 3 % 3)


def Qform(abc):
    a, b, c = abc
    return (a * a + b * c) % 3


ALL9 = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(9), repeat=4)]

# ---- section 1: orders
GL3 = [X for X in itertools.product(itertools.product(range(3), repeat=2), repeat=2) if det(X, 3) != 0]
assert len(GL3) == 48 == (3 ** 2 - 1) * (3 ** 2 - 3)
GL9 = [X for X in ALL9 if det(X) % 3 != 0]
G = [X for X in GL9 if det(X) in (1, 8)]
assert (len(GL9), len(G), len(GL9) // len(G)) == (3888, 1296, 3) and 1296 == 27 * 48 == 36 ** 2
K = [X for X in G if red(X, 3) == I]
Kset = set(K)
assert len(K) == 27 and {det(k) for k in K} == {1}
for Y in itertools.product(range(3), repeat=4):             # det(I + 3Y) = 1 + 3(a + d) mod 9, never 8
    X = red(((1 + 3 * Y[0], 3 * Y[1]), (3 * Y[2], 1 + 3 * Y[3])), m)
    assert det(X) == (1 + 3 * (Y[0] + Y[3])) % 9 and det(X) != 8
assert sum(1 for Y in itertools.product(range(3), repeat=4) if (Y[0] + Y[3]) % 3 == 0) == 27
assert Kset == {lift(a, b, c) for a, b, c in itertools.product(range(3), repeat=3)}
for k1 in K:
    for k2 in K:
        a1, b1, c1 = coords(k1)
        a2, b2, c2 = coords(k2)
        assert mul(k1, k2) == lift(a1 + a2, b1 + b2, c1 + c2) == mul(k2, k1)
assert all(mul(mul(k, k), k) == I for k in K)
assert {red(X, 3) for X in G} == set(GL3)                    # reduction mod 3 is onto

# ---- section 2: M, T, M T^-1
M, T = ((2, 4), (6, 8)), ((2, 7), (6, 8))
assert mul(M, M) == ((1, 4), (6, 7)) and mul(mul(M, M), M) == NEG_I and order(M) == 6
assert mul(T, T) == ((1, 7), (6, 7)) and mul(mul(T, T), T) == NEG_I and order(T) == 6
assert det(M) == 1 and det(T) == 1 and 2 * 8 - 7 * 6 == -26                    # fault 1: det T = 1, not 8
Tinv = inv(T)
assert Tinv == ((8, 2), (3, 2)) and mul(T, Tinv) == I
PASTE_TINV = ((1, 7), (6, 7))
assert PASTE_TINV == mul(T, T) == neg(Tinv) and mul(T, PASTE_TINV) == NEG_I       # the paste's T^-1 is T^2 = -T^-1
raw = tuple(tuple(sum(M[i][k] * PASTE_TINV[k][j] for k in range(2)) for j in range(2)) for i in range(2))
assert raw == ((26, 42), (54, 98)) and red(raw, 9) == ((8, 6), (0, 8))               # fault 2: reduces to [[8, 6], [0, 8]]
assert mul(M, Tinv) == ((1, 3), (0, 1)) == lift(0, 1, 0) and lift(0, 1, 0) in Kset   # final value right
assert red(M, 3) == red(T, 3) and M != T

# ---- section 3: Q_8, C, S_3
A, B = ((3, 1), (8, 6)), ((2, 8), (5, 7))
D = mul(A, B)
assert D == ((2, 4), (1, 7)) and mul(B, A) == ((7, 5), (8, 2)) == neg(D)
assert mul(A, A) == mul(B, B) == mul(D, D) == NEG_I
Q8 = gen([A, B])
assert Q8 == {I, NEG_I, A, neg(A), B, neg(B), D, neg(D)} and len(Q8) == 8
U, S = ((8, 8), (1, 0)), ((0, 1), (1, 0))
assert mul(mul(U, U), U) == I and mul(S, S) == I and mul(mul(S, U), S) == inv(U) == mul(U, U)
S3 = gen([U, S])
assert len(S3) == 6 and S3 & Q8 == {I} and mul(U, S) != mul(S, U)
C = gen([A, B, U, S])
assert len(C) == 48 and C & Kset == {I} and {red(X, 3) for X in C} == set(GL3)
assert T in C and M not in C
assert all(mul(mul(c, q), inv(c)) in Q8 for c in C for q in Q8)               # Q_8 normal in C
assert {mul(q, s) for q in Q8 for s in S3} == C
invol = [c for c in C if c != I and mul(c, c) == I]
assert len(invol) == 13 and NEG_I in invol
x8 = [c for c in C if order(c) == 8]
syl = None
for x in x8:
    for y in invol:
        H = gen([x, y])
        if len(H) == 16:
            syl = H
            break
    if syl:
        break
assert syl is not None and Q8 < syl                                            # a Sylow 2-subgroup (order 16) contains Q_8

# binary octahedral group 2O, exactly: quaternion coefficients in Q(sqrt 2) as pairs (p, q) = p + q sqrt 2
def r2(p, q=0):
    return (Fraction(p), Fraction(q))


def radd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def rmul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def rneg(x):
    return (-x[0], -x[1])


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    s = lambda *t: (sum((u[0] for u in t), Fraction(0)), sum((u[1] for u in t), Fraction(0)))
    return (s(rmul(a1, a2), rneg(rmul(b1, b2)), rneg(rmul(c1, c2)), rneg(rmul(d1, d2))),
            s(rmul(a1, b2), rmul(b1, a2), rmul(c1, d2), rneg(rmul(d1, c2))),
            s(rmul(a1, c2), rneg(rmul(b1, d2)), rmul(c1, a2), rmul(d1, b2)),
            s(rmul(a1, d2), rmul(b1, c2), rneg(rmul(c1, b2)), rmul(d1, a2)))


Z, ONE, HALF, ISQ = r2(0), r2(1), r2(Fraction(1, 2)), r2(0, Fraction(1, 2))   # 1/sqrt 2 = sqrt 2 / 2
units = set()
for pos in range(4):
    for sg in (1, -1):
        v = [Z] * 4
        v[pos] = r2(sg)
        units.add(tuple(v))
for sg in itertools.product((1, -1), repeat=4):
    units.add(tuple(r2(Fraction(s, 2)) for s in sg))
for i, j in itertools.combinations(range(4), 2):
    for si, sj in itertools.product((1, -1), repeat=2):
        v = [Z] * 4
        v[i], v[j] = (r2(0, Fraction(si, 2)), r2(0, Fraction(sj, 2)))
        units.add(tuple(v))
assert len(units) == 48 and all(qmul(p, q) in units for p in units for q in units)
Q1 = (ONE, Z, Z, Z)
assert [p for p in units if p != Q1 and qmul(p, p) == Q1] == [(r2(-1), Z, Z, Z)]   # 2O: one element of order 2

# ---- section 4: orbits of C on K
seen, orbits = set(), []
for k in K:
    if k in seen:
        continue
    orb = {mul(mul(c, k), inv(c)) for c in C}
    seen |= orb
    orbits.append(orb)
assert sorted(len(o) for o in orbits) == [1, 6, 8, 12] and sum(len(o) for o in orbits) == 27
table = {}
for o in orbits:
    qs = {Qform(coords(k)) for k in o}
    assert len(qs) == 1
    rep = next(iter(o))
    stab = sum(1 for c in C if mul(mul(c, rep), inv(c)) == rep)
    assert stab * len(o) == 48
    table[len(o)] = (qs.pop(), stab)
assert table == {1: (0, 48), 8: (0, 6), 12: (1, 4), 6: (2, 8)}
orbit_of = {k: len(o) for o in orbits for k in o}
reps = {(0, 0, 0): 1, (0, 1, 0): 8, (1, 0, 0): 12, (0, 1, 2): 6}   # the table's X as (a, b, c), X = [[a, b], [c, -a]]
assert all(orbit_of[lift(*abc)] == size for abc, size in reps.items())
assert [sum(1 for abc in itertools.product(range(3), repeat=3) if Qform(abc) == q) for q in range(3)] == [9, 12, 6]
assert {orbit_of[k] for o in orbits for k in o} == {1, 6, 8, 12}
for o in orbits:                                                 # conjugation by all of G gives the same orbits (K is abelian)
    k = next(iter(o))
    assert {mul(mul(g, k), inv(g)) for g in G} == o

# ---- section 5: fixed points, complements, H^1
assert [k for k in K if mul(k, A) == mul(A, k) and mul(k, B) == mul(B, k)] == [I]     # V^Q8 = 0
assert [k for k in K if all(mul(k, c) == mul(c, k) for c in C)] == [I]                 # V^C = 0
pair = None
Cl = sorted(C)
for g1 in Cl:
    for g2 in Cl:
        if len(gen([g1, g2])) == 48:
            pair = (g1, g2)
            break
    if pair:
        break
g1, g2 = pair
complements = set()
for k1 in K:
    for k2 in K:
        H = gen([mul(g1, k1), mul(g2, k2)])
        if len(H) == 48 and H & Kset == {I}:
            complements.add(frozenset(H))
conjugates = {frozenset(mul(mul(k, c), inv(k)) for c in C) for k in K}
assert len(complements) == 27 == len(conjugates) and complements == conjugates
assert 27 // len([k for k in K if all(mul(k, c) == mul(c, k) for c in C)]) == 27        # |V| / |V^C|

# ---- section 6: the CRT map onto B_60
assert [(40 % 3, 40 % 4, 40 % 5), (45 % 3, 45 % 4, 45 % 5), (36 % 3, 36 % 4, 36 % 5)] == [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
B60 = [n for n in range(60) if (n ** 3 - n) % 60 == 0]
assert len(B60) == 27 and set(B60) == {n for n in range(60) if n % 4 in (0, 1, 3) and n % 5 in (0, 1, 4)}
psi = {(a, b, c): (40 * a + 45 * b + 36 * c) % 60 for a, b, c in itertools.product((0, 1, -1), repeat=3)}
assert sorted(psi.values()) == B60
assert all(v % 3 == a % 3 and v % 4 == b % 4 and v % 5 == c % 5 for (a, b, c), v in psi.items())
assert psi[(1, 0, -1)] == 4 == 64 % 60 and 40 - 36 == 4
L = lift(1, 0, -1)
assert L == ((4, 0), (6, 7)) and 4 * 7 - 0 * 6 == 28 and det(L) == 1 and mul(mul(L, L), L) == I and L in Kset
assert {lift(a, b, c) for (a, b, c) in psi} == Kset

# ---- the last line: G_45 = HARVEST 045's <S, J, B>
S45, J45, B45 = ((0, 1), (1, 0)), ((0, 1), (8, 0)), ((1, 4), (4, 8))
G45 = gen([S45, J45, B45])
assert len(G45) == 48 and set(G45) <= set(G)
meet = G45 & Kset
assert meet == {I, lift(0, 1, 2), lift(0, 2, 1)} == {I, ((1, 3), (6, 1)), ((1, 6), (3, 1))} and len(meet) == 3
assert {orbit_of[k] for k in meet - {I}} == {6} and {Qform(coords(k)) for k in meet - {I}} == {2}
assert len({red(X, 3) for X in G45}) == 16
assert M not in G45 and M not in C

print("|G| = 1296, |K| = 27, C = <A, B, U, S> a complement (13 involutions, 2O has 1); orbits 1 + 8 + 12 + 6 = 27; 27 complements, all K-conjugate; Psi onto B_60; |G_45 meet K| = 3")
print("faults: det T = 1 so T^-1 = [[8, 2], [3, 2]] (the paste's is T^2); [[26, 42], [54, 98]] = [[8, 6], [0, 8]] mod 9; the two cancel, M T^-1 = [[1, 3], [0, 1]]")
print("all assertions passed")
