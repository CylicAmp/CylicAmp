# CLASS: AUDIT
"""
Audit of the pasted "EGOR RSL -- FARM 099: Certified Fourier diamond" (owner's message, 2026-12-15; computed in FARM / EGOR RSL, the owner's tools;
kept word for word in records/pasted_farm099_certified_fourier_diamond_as_given_2026_12_15.md -- its inline symbols were dropped in the copy).
Every number is recomputed from the paste's definitions; FARM 099's package did not come with the message.

DEFINITION (fixed by the paste's own rows): S(n) = sum_{k<=n} a3(k), T = S(N), b_n = 2S(n) - T, z_j = e^(pi i j/N), B_j = sum_{n<=N} b_n z_j^n,
L_N = (1/N) sum_{odd j <= sqrt N} |B_j|^2, and the table's column is L_N / N^2 = (1/N^3) sum |B_j|^2 (N = 9 gives 0.1620042894...).

RIGHT:
  * Lemma 77: for odd j, z_j^N = -1, so (1 - z_j) B_j = b_1 z + sum_{n=2..N} (b_n - b_(n-1)) z^n - b_N z^(N+1) = (2 - T) z + 2 sum_{n>=2} a3(n) z^n + T z
    = 2 sum_{n<=N} a3(n) z^n = 2 A_N(j/2N), A_N(t) = sum a3(n) e^(2 pi i n t). So |B_j|^2 = |A_N(j/2N)|^2 / sin^2(pi j/2N): the sine denominator is
    gone. Checked at 60 digits for every odd j < 2N at N = 9 and 81, and every odd j <= 27 at N = 729.
  * the table, all seven levels: L_N/N^2 = 0.1620042895, 0.0248496022, 0.0695007066, 0.0300774004, 0.0650980655, 0.0369003638, 0.0351529796 for
    N = 9 .. 9^7, each inside its interval (FFT of length 2N, float64, against direct sums; levels 1-3 also at 60 digits).
  * the rebounds: level 2 -> 3 is 0.0248 -> 0.0695 and level 4 -> 5 is 0.0301 -> 0.0651, with disjoint intervals; so monotone contraction is wrong.
  * Lemma 79: with |f - f^| <= E/Q as a complex modulus, Q^2 |f|^2 = |w + delta|^2 (w = r + it, |delta| <= E) is at most C + 2E|w| + E^2 <= C + d and
    at least (|w| - E)^2 >= C - 2E|w| >= C - d, and at least 0, because |w| <= |r| + |t|. Checked on 200,000 random cases, exactly.
  * section 5: 8x^3 - 6x - 1 = 0 is 4x^3 - 3x = 1/2, i.e. cos 3t = 1/2 with x = cos t; the roots are cos(pi/9) = 0.93969, cos(7 pi/9) and
    cos(13 pi/9) = cos(5 pi/9); the largest is cos(pi/9). 27 + 19,683 = 19,710 (the "exhaustive sequence tests"); 243 = 3^5. The algebraic oracle,
    rebuilt here (each energy reduced to p0 + p1 x + p2 x^2 with rational p, x enclosed by rational bisection), agrees with the FFT energy on all 27
    three-cell and all 19,683 nine-cell sequences.
  * 20/27: exactly 7 of the 27 three-cell sequences have an energy that does not change with the root (lag sums R_1 = R_2 = 0), so 20 is the most a
    corrupted root can be caught on -- the paste's count.
  * THE GATE: L_{9^r} = O(9^((2+eps) r)) for every eps > 0 is equivalent to RH. The paste carries this from FARM 094, which did not come; this proof is
    self-contained, on top of FARM 091 (audited 2026-12-14):
      twisted Parseval: the odd j in 1 .. 2N-1 are the N roots of z^N = -1, so the sum over them of |B_j|^2 is N sum b_n^2; B_(2N-j) = conj(B_j).
      RH => gate: L_N <= (1/2) sum b_n^2 <= 4V(N) + N T^2 = O(N^(2+eps)), since V = sum S^2 = O(N^(2+eps)) and T = O(N^(1/2+eps)) under RH.
      gate => RH: for sqrt N < j < N, |1 - z_j| = 2 sin(pi j/2N) >= 2j/N, so |B_j| <= N |A_N(j/2N)| / j < sqrt N |A_N(j/2N)|; with
        sum_j |A_N(j/2N)|^2 = N sum a3^2 that part is at most N^2 sum a3^2, and |B_N| = |A_N(1/2)| <= N; so sum b_n^2 <= 2 L_N + 2N sum a3^2 + N
        <= 2 L_N + 3N^2. Then the first 9^r terms of level r + 1 give 9^(r/2) |T_(r+1) - T_r| <= sqrt(sum_(n<=9^r) (2S(n) - T_(r+1))^2)
        + sqrt(sum_(n<=9^r) (2S(n) - T_r)^2) = O(9^((r+1)(1+eps))), so T_r = O(9^(r(1/2+eps))); then V(9^r) <= (sum b^2 + N T^2)/2
        = O(9^(r(2+eps))), and FARM 091 (V grows with N; the Mellin step) gives RH.
      Every inequality is checked at N = 9 .. 9^7.
ADDED:
  * 19 of the 19,683 nine-cell sequences have a root-free energy (unreduced Chebyshev values, the reading the 20/27 count needs); a corrupted root that
    moves the energy past the enclosure is seen on the other 19,664. The paste's 192 of 243 (79%) says its corruption was small enough to stay inside
    the enclosure on 51 of its sample; the corruption itself is not in the message.
  * T at the levels: -1, -5, -7, -24, -117, -102, -447 (= FARM 091's S3(9^R)); V(9^r) as in FARM 091.
  * D = 6 ceil(log2 2N) at N = 9 .. 9^7: 30, 48, 66, 84, 102, 126, 144.
NOT IN THE MESSAGE: the fixed-point scale Q, the stage count s, the scale M and the radix-3 code (Lemma 78's radius E = 3 + 2D + s(4D + 6) needs them);
  the corruption of section 5; FARM 094's Fourier-diamond file (the repo's FARM 094 of 2026-12-10 is "First-principle hunting").
CONNECTS: pasted_farm091_block_criterion_audit_2026_12_14.py (the same a3, S3, V; the gate reduces to FARM 091's criterion);
  tools/certified_compare.py (FARM 098's interval doubling, which Lemma 78 reuses); egor_farm091_through_egor_2026_12_15.py (the levels 9^r).

FALSIFICATION: any assertion failing.
"""
import itertools
import math
import random
from fractions import Fraction

import mpmath
import numpy as np

R = 7
N = 9 ** R
TABLE = {1: (0.16200408, 0.16200450), 2: (0.02484938, 0.02484982), 3: (0.06949876, 0.06950265), 4: (0.03007558, 0.03007922),
         5: (0.06509102, 0.06510511), 6: (0.03689110, 0.03690962), 7: (0.03513978, 0.03516618)}
LEVEL_T = [-1, -5, -7, -24, -117, -102, -447]
LEVEL_V = [14, 619, 43301, 1794964, 111542240, 7302914755, 365129104116]    # pasted_farm091_block_criterion_audit_2026_12_14.py


def primes_upto(m):
    s = np.ones(m + 1, bool)
    s[:2] = False
    for i in range(2, math.isqrt(m) + 1):
        if s[i]:
            s[i * i::i] = False
    return [int(p) for p in np.nonzero(s)[0]]


# a3 to 9^7 by the valuation rule (as in the FARM 091 audit)
IDX = np.arange(N + 1, dtype=np.int32)
a = np.ones(N + 1, np.int8)
a[0] = 0
prod = np.ones(N + 1, np.int32)
for p in primes_upto(math.isqrt(N)):
    k, pk = 1, p
    while pk <= N:
        prod[pk::pk] *= p
        if k % 3 in (0, 1):
            a[pk::pk] *= -1
        k, pk = k + 1, pk * p
    m = N // (p * p)
    v = np.zeros(m, np.int8)
    q = p
    while q <= m:
        v[q - 1::q] += 1
        q *= p
    view = a[p * p::p * p]
    view[(v % 3) == 0] = 0
a[prod < IDX] *= -1
del prod, IDX
S = np.cumsum(a, dtype=np.int64)

# ---- the table, Parseval, and the gate's inequalities at every level -------------------------------------------------------------
VAL, SB2 = {}, {}
for r in range(1, R + 1):
    n_ = 9 ** r
    T = int(S[n_])
    assert T == LEVEL_T[r - 1]
    bi = 2 * S[1:n_ + 1] - T                                             # integers
    b = bi.astype(np.float64)
    x = np.zeros(2 * n_)
    x[1:n_ + 1] = b
    F = np.fft.fft(x)                                                    # |F[j]| = |B_j| (b real)
    low = np.arange(1, math.isqrt(n_) + 1, 2)
    Lsum = float(np.sum(np.abs(F[low]) ** 2))
    VAL[r] = Lsum / n_ ** 3
    lo, hi = TABLE[r]
    assert lo + 1e-12 < VAL[r] < hi - 1e-12, (r, VAL[r])
    nn = np.arange(1, n_ + 1)
    for j in (1, int(low[-1])):                                          # FFT against a direct sum
        Bd = np.sum(b * np.exp(1j * np.pi * j * nn / n_))
        assert abs(abs(Bd) ** 2 - abs(F[j]) ** 2) <= 1e-9 * abs(Bd) ** 2
    sb2 = int(np.dot(bi, bi))
    SB2[r] = sb2
    allodd = np.arange(1, 2 * n_, 2)
    assert abs(float(np.sum(np.abs(F[allodd]) ** 2)) - n_ * sb2) <= 1e-9 * n_ * sb2      # twisted Parseval
    Ssum = S[1:n_ + 1]
    V = int(np.dot(Ssum, Ssum))
    assert V == LEVEL_V[r - 1]
    LN = Lsum / n_
    nz = int(np.count_nonzero(a[1:n_ + 1]))
    assert LN <= sb2 / 2 * (1 + 1e-12) and sb2 <= 4 * 2 * V + 2 * n_ * T * T                 # RH => gate, the two steps
    assert sb2 <= 2 * LN * (1 + 1e-12) + 2 * n_ * nz + n_ <= 2 * LN * (1 + 1e-12) + 3 * n_ ** 2   # gate => sum b^2
    assert 2 * V <= sb2 + n_ * T * T                                                           # V from sum b^2 and T
    if r >= 2:                                                                                 # 9^(r/2) |T_r - T_(r-1)| bound
        m_ = 9 ** (r - 1)
        Tp = LEVEL_T[r - 2]
        lhs = math.sqrt(m_) * abs(T - Tp)
        part = 2 * S[1:m_ + 1] - T
        rhs = math.sqrt(int(np.dot(part, part))) + math.sqrt(SB2[r - 1])
        assert lhs <= rhs and int(np.dot(part, part)) <= sb2
assert VAL[3] > VAL[2] and VAL[5] > VAL[4] and VAL[6] < VAL[5] and VAL[7] < VAL[6]
assert TABLE[2][1] < TABLE[3][0] and TABLE[4][1] < TABLE[5][0]                               # the rebounds' intervals are disjoint
assert [round(VAL[r], 10) for r in range(1, 8)] == [0.1620042895, 0.0248496022, 0.0695007066, 0.0300774004, 0.0650980655, 0.0369003638, 0.0351529796]
assert [6 * math.ceil(math.log2(2 * 9 ** r)) for r in range(1, 8)] == [30, 48, 66, 84, 102, 126, 144]
assert [(2 * 9 ** r - 1).bit_length() for r in range(1, 8)] == [5, 8, 11, 14, 17, 21, 24]      # the ceilings, by integers

# ---- 60 digits: levels 1-3 and Lemma 77 --------------------------------------------------------------------------------------------
mpmath.mp.dps = 60
for r in (1, 2, 3):
    n_ = 9 ** r
    T = int(S[n_])
    bl = [2 * int(S[n]) - T for n in range(1, n_ + 1)]
    al = [int(a[n]) for n in range(1, n_ + 1)]
    js = range(1, 2 * n_, 2) if r < 3 else range(1, 28, 2)
    tot = mpmath.mpf(0)
    for j in js:
        z = mpmath.expjpi(mpmath.mpf(j) / n_)
        zn, B, A = mpmath.mpf(1), mpmath.mpc(0), mpmath.mpc(0)
        for n in range(n_):
            zn *= z
            B += bl[n] * zn
            A += al[n] * zn
        assert abs((1 - z) * B - 2 * A) < mpmath.mpf(10) ** -45                          # Lemma 77
        assert abs(abs(B) ** 2 - abs(A) ** 2 / mpmath.sin(mpmath.pi * j / (2 * n_)) ** 2) < mpmath.mpf(10) ** -35
        if j <= math.isqrt(n_):
            tot += abs(B) ** 2
    assert abs(tot / n_ ** 3 - VAL[r]) < 1e-14 and TABLE[r][0] < tot / n_ ** 3 < TABLE[r][1]

# ---- Lemma 79, exactly, on random cases ----------------------------------------------------------------------------------------
rng = random.Random(99)
for i in range(200000):
    r_, t_ = rng.randint(-10 ** 6, 10 ** 6), rng.randint(-10 ** 6, 10 ** 6)
    if i % 50 == 0:
        r_, t_ = rng.randint(-5, 5), rng.randint(-5, 5)                   # near 0, where max(0, .) matters
    E = rng.randint(1, 1000)
    K = 1000 * E
    while True:
        d1, d2 = rng.randint(-K, K), rng.randint(-K, K)
        if d1 * d1 + d2 * d2 <= K * K:
            break
    C, d = r_ * r_ + t_ * t_, 2 * E * (abs(r_) + abs(t_)) + E * E
    val = (1000 * r_ + d1) ** 2 + (1000 * t_ + d2) ** 2                    # 10^6 Q^2 |f|^2
    assert 10 ** 6 * max(0, C - d) <= val <= 10 ** 6 * (C + d)

# ---- section 5: the cubic, the oracle, the censuses --------------------------------------------------------------------------------
mpmath.mp.dps = 30
roots = sorted(mpmath.polyroots([8, 0, -6, -1]), key=lambda z: mpmath.re(z))
assert all(abs(mpmath.im(z)) < 1e-25 for z in roots)
assert abs(roots[-1] - mpmath.cos(mpmath.pi / 9)) < 1e-25
assert abs(roots[0] - mpmath.cos(7 * mpmath.pi / 9)) < 1e-25 and abs(roots[1] - mpmath.cos(5 * mpmath.pi / 9)) < 1e-25
assert 27 + 19683 == 19710 and 3 ** 3 == 27 and 3 ** 9 == 19683 and 3 ** 5 == 243


def reduce_cubic(c):
    """c: coefficients of a polynomial in x (low first) -> (p0, p1, p2) mod 8x^3 - 6x - 1."""
    c = list(c)
    for deg in range(len(c) - 1, 2, -1):                                 # x^deg = x^(deg-3) (6x + 1)/8
        h = c[deg]
        if h:
            c[deg] = 0
            c[deg - 2] += h * Fraction(6, 8)
            c[deg - 3] += h * Fraction(1, 8)
    return tuple((c + [0, 0, 0])[:3])


CHEB = [[Fraction(1)], [Fraction(0), Fraction(1)]]
for mm in range(2, 25):                                                   # T_m = 2x T_(m-1) - T_(m-2)
    nxt = [Fraction(0)] + [2 * c for c in CHEB[-1]]
    for i_, c in enumerate(CHEB[-2]):
        nxt[i_] -= c
    CHEB.append(nxt)
COSR = [reduce_cubic(t) for t in CHEB]                                    # cos(m pi/9) = T_m(cos(pi/9)), reduced
xl, xh = Fraction(9, 10), Fraction(1)
for _ in range(60):                                                       # rational bisection for the largest root
    xm = (xl + xh) / 2
    if 8 * xm ** 3 - 6 * xm - 1 < 0:
        xl = xm
    else:
        xh = xm
assert xl < Fraction(mpmath.nstr(mpmath.cos(mpmath.pi / 9), 25)) < xh


def census(n_):
    js = [j for j in range(1, math.isqrt(n_) + 1) if j % 2]
    seqs = np.array(list(itertools.product((-1, 0, 1), repeat=n_)), dtype=np.int64)
    Sx = np.cumsum(seqs, axis=1)
    bx = 2 * Sx - Sx[:, -1:]
    X = np.zeros((len(seqs), 2 * n_))
    X[:, 1:n_ + 1] = bx
    fft_energy = np.sum(np.abs(np.fft.fft(X, axis=1)[:, js]) ** 2, axis=1)
    agree = root_free = 0
    for row, fe in zip(bx.tolist(), fft_energy):
        Rd = [sum(row[i] * row[i + dd] for i in range(n_ - dd)) for dd in range(n_)]
        p = [Fraction(0)] * 3
        coef = {}
        for j in js:
            p[0] += Rd[0]
            for dd in range(1, n_):
                kk = (9 // n_) * j * dd                                    # cos(pi j dd / n_) = T_kk(x)
                coef[kk] = coef.get(kk, 0) + 2 * Rd[dd]
                for i_ in range(3):
                    p[i_] += 2 * Rd[dd] * COSR[kk][i_]
        lo_e = min(p[0] + p[1] * xx + p[2] * xx * xx for xx in (xl, xh)) - abs(p[2]) * (xh - xl) ** 2
        hi_e = max(p[0] + p[1] * xx + p[2] * xx * xx for xx in (xl, xh)) + abs(p[2]) * (xh - xl) ** 2
        agree += float(lo_e) - 1e-9 <= fe <= float(hi_e) + 1e-9
        root_free += all(c == 0 for c in coef.values())
    return len(seqs), agree, root_free


assert census(3) == (27, 27, 7)                                           # 27/27, and 27 - 7 = 20 can show a corrupted root
assert census(9) == (19683, 19683, 19)

print("L_N/N^2, N = 9 .. 9^7:", [round(VAL[r], 10) for r in range(1, 8)], "-- each inside the paste's interval")
print("rebounds at levels 3 and 5; Lemma 77 at 60 digits; Lemma 79 on 200,000 cases; twisted Parseval and the gate's inequalities at every level")
print("oracle: 27/27 and 19,683/19,683 agree with the FFT; root-free energies: 7 of 27 (so 20/27 is the maximum), 19 of 19,683")
print("all assertions passed")
