# CLASS: AUDIT
"""
Audit of "EGOR RSL -- FARM 132-D Audit & Mathematical Ledger" (pasted 2026-12-15 on its own, the owner's EGOR output; word for word in
records/pasted_farm132d_braid_linking_mod8_as_given_2026_12_15.md). B_3 -> SL_2(Z): sigma_1 -> A = [[1,1],[0,1]], sigma_2 -> B = [[1,0],[-1,1]]
(the reduced Burau representation at t = -1). A word is read left to right; sigma_j^(+-1) swaps the strands at positions j, j+1 and adds +-1
to the crossing count v of both strands; a strand f with p(f) = f is a singleton component, and lk = v_f / 2.

RESULTS:
  132.1 right: A B A = B A B; the state (rho mod 8, permutation, v mod 8) closes on exactly 384 states with 384 x 4 = 1,536 edges, one state
    per matrix -- (p, v mod 8) is a function of rho mod 8; |SL_2(Z/8)| = 384 by count of all 4,096 matrices; 192 states have exactly one
    fixed strand (two components) = 3 transpositions x 64. lk = v_f/2 with v_f even.
    One wrong step in the order proof: "2^(3k-2)(1 - 1/2^2) x 2" is 192 at k = 3, not 384; the right expression is 2^(3k)(1 - 1/2^2)
    = 3 x 2^(3k-2) = 384 (the end of the paste's line).
  132.2 right: the 128 states fixing strand 2 are exactly c = 0 mod 2 (and then a odd); on all 128, v_2/2 = -c/2 + 2 [c = 0 mod 4 and
    a = 3 mod 4] mod 4. Conjugation w' = C^-1 w C with C_0 = sigma_1 sigma_2, C_1 = sigma_2 moves the singleton to strand 2 and keeps
    lk mod 4, on every two-component state with singleton 0 or 1.
  132.3 right: beta = sigma_1, gamma = sigma_1 sigma_1^-L sigma_2^L, L = lcm(2, N): rho equal mod N, writhe 1 and 1, lk 0 and L/2, and
    L/2 = 0 mod 4 exactly when 8 | N -- replayed for N = 1..256 from the crossing counts of the actual words (both directions).
  132.4.1 the bound |M_ij| <= F_(L+1) is right and sharp: the largest entry over all words of length <= L is F_(L+1) for L = 0..12
    (exhaustive). Typo in the proof: "(u_0, v_0) = (1, 0) = (F_2, F_1)" -- F_1 = 1, so (1, 0) = (F_1, F_0). With (F_2, F_1) the written
    induction ends at F_(L+2); with (F_1, F_0) the same induction ends at F_(L+1), the claim.
  132.4.2 right: [-F, F] holds 2F + 1 integers, distinct mod N when N > 2F.
  132.4.3 right for braids, wrong for words: rho(Z) = -I for Z = (sigma_1 sigma_2)^3, rho(Z^2) = I, e(Z^2) = 12; all 2,688 words of
    length <= 8 with rho = I have writhe 0 and are the trivial braid (full Burau at generic t is I; Burau is faithful on B_3, see
    burau_braid_gf37.py). So (rho, e) determines the BRAID. It does not determine the WORD: sigma_1 sigma_2 sigma_1 and
    sigma_2 sigma_1 sigma_2 have length 3, the same rho and writhe 3.
  Source matrix W = [[-41, -15], [-30, -11]]: det 1, W mod 8 = [[7,1],[2,5]], c = 2 -> lk = -1 = 3 mod 4 -- right; written as a braid word
    and its crossings counted directly, lk = v_2/2 = 3 mod 4 as well.
Prior art: 1 -> <Delta^4> -> B_3 -> SL_2(Z) -> 1 with Delta^2 = (sigma_1 sigma_2)^3 = the paste's Z generating the center, is standard
  (e.g. arXiv 2204.13660, which states the sequence); 132.4.3's kernel is that sequence. Linking number = half the signed inter-component
  crossings is the usual definition. Repo: burau_braid_gf37.py (Burau faithful for B_3).
Not re-run: "14,437 assertions" counts audit.py's own checks, which did not come with the message.
"""
from fractions import Fraction
from itertools import product
from math import gcd

N8 = 8
A = ((1, 1), (0, 1))
B = ((1, 0), (-1, 1))
Ai = ((1, -1), (0, 1))
Bi = ((1, 0), (1, 1))
GEN = {(0, 1): A, (1, 1): B, (0, -1): Ai, (1, -1): Bi}                      # (position j, sign)
I2 = ((1, 0), (0, 1))


def mul(X, Y, m=None):
    Z = tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return Z if m is None else tuple(tuple(z % m for z in r) for r in Z)


def word_data(word):
    """word = list of (j, s); returns rho (integer), permutation p (p[pos] = strand), crossing vector v (by strand), writhe."""
    M, p, v = I2, [0, 1, 2], [0, 0, 0]
    for j, s in word:
        M = mul(M, GEN[(j, s)])
        v[p[j]] += s
        v[p[j + 1]] += s
        p[j], p[j + 1] = p[j + 1], p[j]
    return M, tuple(p), tuple(v), sum(s for _, s in word)


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


# ---- 132.1: the braid relation and the state graph mod 8 ------------------------------------------------------------------------
assert mul(mul(A, B), A) == mul(mul(B, A), B) == ((0, 1), (-1, 0))
start = (I2, (0, 1, 2), (0, 0, 0))
seen = {start: None}
frontier = [start]
edges = 0
while frontier:
    nxt = []
    for M, p, v in frontier:
        for (j, s), G in GEN.items():
            p2 = list(p)
            v2 = list(v)
            v2[p2[j]] = (v2[p2[j]] + s) % N8
            v2[p2[j + 1]] = (v2[p2[j + 1]] + s) % N8
            p2[j], p2[j + 1] = p2[j + 1], p2[j]
            st = (mul(M, G, N8), tuple(p2), tuple(v2))
            edges += 1
            if st not in seen:
                seen[st] = None
                nxt.append(st)
    frontier = nxt
STATES = list(seen)
BYM = {}
for M, p, v in STATES:
    assert M not in BYM, M                                                       # one (p, v) per matrix: the factoring
    BYM[M] = (p, v)
SL8 = [M for M in (((a, b), (c, d)) for a, b, c, d in product(range(8), repeat=4)) if (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % 8 == 1]
assert len(SL8) == 384 == len(STATES) == len(BYM) and set(BYM) == set(SL8)
assert edges == 384 * 4 == 1536
TWO = [M for M, (p, v) in BYM.items() if sum(p[i] == i for i in range(3)) == 1]
assert len(TWO) == 192 == 3 * (384 // 6)
assert all(v[i] % 2 == 0 for M, (p, v) in BYM.items() for i in range(3) if p[i] == i)       # v_f even
k = 3
assert 2 ** (3 * k - 2) * Fraction(3, 4) * 2 == 192 != 384 == 2 ** (3 * k) * Fraction(3, 4) == 3 * 2 ** (3 * k - 2)

# ---- 132.2: the residue formula on the 128 label-2 states, and the conjugations ------------------------------------------------
FIX2 = [M for M, (p, v) in BYM.items() if p[2] == 2]
assert len(FIX2) == 128 and set(FIX2) == {M for M in SL8 if M[1][0] % 2 == 0}
for M in FIX2:
    a, c = M[0][0], M[1][0]
    assert a % 2 == 1
    lk = (BYM[M][1][2] // 2) % 4
    assert lk == (-(c // 2) + 2 * (c % 4 == 0 and a % 4 == 3)) % 4, M


def inv8(M):
    (a, b), (c, d) = M
    return ((d % 8, -b % 8), (-c % 8, a % 8))


C = {0: mul(A, B), 1: B}
NCONJ = 0
for M in TWO:
    p, v = BYM[M]
    f = [i for i in range(3) if p[i] == i][0]
    if f == 2:
        continue
    M2 = mul(mul(inv8(tuple(tuple(x % 8 for x in r) for r in C[f])), M, 8), C[f], 8)
    p2, v2 = BYM[M2]
    assert p2[2] == 2 and (v2[2] // 2) % 4 == (v[f] // 2) % 4, (M, f)
    NCONJ += 1
assert NCONJ == 128                                                                  # 192 two-component states, 64 with singleton 2

# ---- 132.3: the modulus replay ----------------------------------------------------------------------------------------------------
for N in range(1, 257):
    L = 2 * N // gcd(2, N)
    Mb, pb, vb, eb = word_data([(0, 1)])
    Mg, pg, vg, eg = word_data([(0, 1)] + [(0, -1)] * L + [(1, 1)] * L)
    assert all((Mb[i][j] - Mg[i][j]) % N == 0 for i in range(2) for j in range(2)) and eb == eg == 1
    assert pb[2] == 2 and pg[2] == 2 and vb[2] == 0 and vg[2] == L
    assert ((vg[2] // 2 - vb[2] // 2) % 4 == 0) == (N % 8 == 0), N

# ---- 132.4.1: the Fibonacci bound, exhaustive and sharp --------------------------------------------------------------------------
layer, allm, MAXE = {I2}, {I2}, [1]
for L in range(1, 13):
    layer = {mul(M, G) for M in layer for G in GEN.values()}
    allm |= layer
    MAXE.append(max(abs(x) for M in allm for r in M for x in r))
assert MAXE == [fib(L + 1) for L in range(13)], MAXE
assert (1, 0) != (fib(2), fib(1)) and (1, 0) == (fib(1), fib(0))                             # (u_0, v_0) = (F_1, F_0)
ub = [(fib(2), fib(1))]                                                                     # the bounds as labelled: (F_2, F_1)
ut = [(fib(1), fib(0))]                                                                     # the bounds labelled right
for L in range(1, 13):
    ub.append((ub[-1][0] + ub[-1][1], ub[-1][0]))
    ut.append((ut[-1][0] + ut[-1][1], ut[-1][0]))
assert all(ub[L][0] == fib(L + 2) and ut[L][0] == fib(L + 1) == MAXE[L] for L in range(13))  # F_(L+2) as labelled, F_(L+1) right

# ---- 132.4.3: kernel, writhe, words ------------------------------------------------------------------------------------------------
Zw = [(0, 1), (1, 1)] * 3
MZ, pZ, vZ, eZ = word_data(Zw)
assert MZ == ((-1, 0), (0, -1)) and eZ == 6 and word_data(Zw * 2)[0] == I2 and word_data(Zw * 2)[3] == 12
assert word_data(Zw * 2)[2][2] == 8                                                          # Z^2 adds 8 to v_2: lk + 4


def burau(word, t):
    S = {(0, 1): ((-t, 1), (0, 1)), (1, 1): ((1, 0), (t, -t)), (0, -1): ((-1 / t, 1 / t), (0, 1)), (1, -1): ((1, 0), (1, -1 / t))}
    M = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)))
    for g in word:
        M = mul(M, S[g])
    return M


T1, T2 = Fraction(1000003), Fraction(7, 3)
for g, ginv in (((0, 1), (0, -1)), ((1, 1), (1, -1))):
    assert mul(burau([g], T1), burau([ginv], T1)) == ((1, 0), (0, 1))
    assert burau([g], Fraction(-1)) == GEN[g]                                              # t = -1 is the paste's rho
NKER = NTRIV = 0
letters = list(GEN)
for n in range(1, 9):
    for wd in product(letters, repeat=n):
        M, p, v, e = word_data(wd)
        if M == I2:
            NKER += 1
            assert e % 12 == 0
            if e == 0:
                NTRIV += 1
                assert burau(wd, T1) == burau(wd, T2) == ((1, 0), (0, 1))                # the trivial braid
assert NKER == NTRIV == 2688                                                             # every one: writhe 0, trivial braid
w1, w2 = [(0, 1), (1, 1), (0, 1)], [(1, 1), (0, 1), (1, 1)]
assert w1 != w2 and word_data(w1)[0] == word_data(w2)[0] and word_data(w1)[3] == word_data(w2)[3] == 3

# ---- the source matrix W -------------------------------------------------------------------------------------------------------------
W = ((-41, -15), (-30, -11))
assert W[0][0] * W[1][1] - W[0][1] * W[1][0] == 1
W8 = tuple(tuple(x % 8 for x in r) for r in W)
assert W8 == ((7, 1), (2, 5)) and W8 in FIX2 and (BYM[W8][1][2] // 2) % 4 == 3 == (-(2 // 2)) % 4


def to_word(M):
    """A word in sigma_1^(+-1), sigma_2^(+-1) with rho = M (Euclid on the first column, then A^x and Z for -I)."""
    ops = []
    while M[1][0] != 0:
        a, c = M[0][0], M[1][0]
        if abs(a) >= abs(c):
            q = a // c
            M = mul(((1, -q), (0, 1)), M)                                        # A^-q M
            ops.append(((0, 1), q))                                              # undo with A^q on the left
        else:
            q = c // a
            M = mul(((1, 0), (-q, 1)), M)                                        # B^q M  (B^q = [[1,0],[-q,1]])
            ops.append(((1, -1), q))                                             # undo with B^-q on the left
    word = []
    if M[0][0] == -1:
        word = Zw[:]
        M = mul(((-1, 0), (0, -1)), M)
    x = M[0][1]
    word += [(0, 1 if x > 0 else -1)] * abs(x)
    for (j, s), q in reversed(ops):
        word = [(j, s if q > 0 else -s)] * abs(q) + word
    return word


Ww = to_word(W)
MW, pW, vW, eW = word_data(Ww)
assert MW == W and pW[2] == 2 and (vW[2] // 2) % 4 == 3, (MW, pW, vW)

print("132.1: 384 states, 1,536 edges, one (p, v mod 8) per matrix; 192 two-component; the order step 2^(3k-2)(3/4)2 = 192, not 384")
print("132.2: formula right on all 128 label-2 states; conjugation by sigma_1 sigma_2 / sigma_2 right on", NCONJ, "states")
print("132.3: replay N = 1..256 right; 132.4: max entry = F_(L+1) for L <= 12 (typo in the proof: (F_2, F_1) for (F_1, F_0));", NKER,
      "kernel words to length 8, writhe 0 mod 12; (rho, e) fixes the braid, not the word")
print("W: lk = 3 mod 4 from the formula, the state graph and a braid word of length", len(Ww))
print("all assertions passed")
