# CLASS: AUDIT
"""
Audit of the pasted "FARM 091 -- contraction falsification and aligned block criterion" (owner's message, 2026-12-14; computed in FARM, the owner's
tool; kept word for word in records/pasted_farm091_block_criterion_as_given_2026_12_14.md). The FARM 089 / 090 files and the C++ / Python sources the
paste names did not come with the message; every number below is recomputed here from the definitions in the paste (numpy, about 7 s).

THE FUNCTION. The paste's recurrence makes a3 multiplicative with a3(p^k) = 1, -1, 0 for k = 0, 1, 2 mod 3, so its local factor is (1 - x)/(1 - x^3),
sum a3(n) n^-s = zeta(3s)/zeta(s), and a3 = mu * (indicator of cubes) -- the paste's "cube convolution". S3(x) = sum_{n <= x} a3(n)
= sum_{d <= x^(1/3)} M(x/d^3), M the Mertens function (checked below at every 9^R).

RIGHT (re-run at N = 9^8 = 3^16 = 43,046,721):
  * the multiplicative-valuation sieve and the cube convolution of mu agree on all 43,046,721 coefficients; d^3 <= N for exactly 350 values of d
    (350^3 = 42,875,000, 351^3 = 43,243,551), so no coefficient has more than 350 terms and 16 bits are enough; the recurrence a(np) is checked for
    p = 2, 3, 5, 7 over every n <= N/p.
  * S = -913; V = sum_{n <= N} S3(n)^2 = 48,103,850,629,684; W = V/N^2 = 0.025959701313070887; at level 7 V = 365,129,104,116 and W = 0.01596067739106577;
    the rise is 62.6478668606021910...%, so the paste's 62.64786686060219 is the correctly rounded value.
  * the nine children (length 9^7): local energies 105,392,899,408,103, cross term -86,065,403,912,368, squared offsets 28,776,355,133,949; their sum is V.
  * E_r / N^2 for r = 0..8; the largest is 0.04832006445585794, at r = 7.
  * "monotone W is false": W(9^R) for R = 1..8 is 0.1728 0.0943 0.0815 0.0417 0.0320 0.0259 0.0160 0.0260 -- six falls, then a rise at R = 8.
  * the theorem (RH iff D_R = O(9^(eps R)) for every eps > 0), both directions:
      necessity: under RH M(y) = O(y^(1/2 + delta)), so |S3(x)| <= sum_d (x/d^3)^(1/2 + delta) = O(x^(1/2 + delta)) (the d-sum converges); then every
        T^2 = O(N^(1 + 2 delta)) and E_r <= L (N/L) O(N^(1 + 2 delta)).
      sufficiency: the base-9 digits d_r of n < N give the prefix [1, n] as d_r aligned blocks at scale r -- at most 8 per scale, at most 8R in all;
        block (r, j) is used by exactly (8 - j mod 9) L values of n, at most 8L (enumerated for R = 1..5 below); Cauchy-Schwarz gives
        S3(n)^2 <= 8R sum of the block squares; n = N adds S3(N)^2 = E_R/N, which is below the paste's E_R, so the paste's bound is right
        (E_R/N is the sharper first term); then (1 + 64R^2) N^2 D_R.
      the Mellin step: V(x) = O(x^(2 + eps)) gives, by Cauchy-Schwarz on dyadic ranges, sum |S3(n)| n^(-sigma-1) < infinity for sigma > 1/2 + eps/2;
        partial summation then makes sum a3(n) n^-s converge there, so zeta(3s)/zeta(s) is analytic in Re s > 1/2; zeta(3s) has no zero in Re s > 1/3,
        so zeta(s) has none in Re s > 1/2. (FARM 089's own text did not come with the message; this is the standard argument and it gives RH.)
  * the correlation identity E_r / L = sum a3^2 + 2 sum_h sum_(same block) a3(n) a3(n+h): checked exactly at r = 1 and r = 2 over all of N.
ADDED:
  * sum a3(n)^2 = the number of nonzero coefficients = 31,457,091 (negative 15,729,002, zero 11,589,630, positive 15,728,089); density 0.7307663,
    against zeta(3)/zeta(2) = 0.7307630, the density forced by the local factors (1 - p^-2)/(1 - p^-3).
  * max |S3(n)| for n <= N is 2,880.
  * at N = 9^8 every scale has sum_j T^2 below N (largest 40,370,187 = 0.938 N, at r = 6): the paste's stronger target sum_j T^2 <= C N^(1 + eps) is met
    here with C = 1, eps = 0 -- one N, no bound for all N.
  * outside prior art: the decomposition-plus-Cauchy-Schwarz counting is the dyadic chaining of the Rademacher-Menshov inequality (Rademacher 1922,
    Menshov 1923), here in base 9 and summed over all prefixes instead of maximised.
CONNECTS: owner_rh_route_vs_alpoge_2026_12_13.py -- the owner's K_37 energy E(x) = O(x^(1 + eps)) iff GRH mod 37; FARM 091 is the same shape (the energy
  of a prefix sum, bounded iff RH) for zeta(3s)/zeta(s). pasted_rh_four_pillars_audit_2026_11_29.py (von Koch); explicit_formula.py (Mobius inversion).

FALSIFICATION: any assertion failing.
"""
import math
from fractions import Fraction

import numpy as np

R = 8
N = 9 ** R
CLAIM = {
    "S": -913,
    "V": 48103850629684,
    "W": 0.025959701313070887,
    "rise_pct": 62.64786686060219,
    "local": 105392899408103,
    "cross": -86065403912368,
    "offset": 28776355133949,
    "maxE": 0.04832006445585794,
    "maxE_r": 7,
    "cube_terms": 350,
}


def primes_upto(m):
    s = np.ones(m + 1, bool)
    s[:2] = False
    for i in range(2, math.isqrt(m) + 1):
        if s[i]:
            s[i * i::i] = False
    return [int(p) for p in np.nonzero(s)[0]]


SMALL = primes_upto(math.isqrt(N))          # a number <= N has at most one prime factor above sqrt(N), to the first power
IDX = np.arange(N + 1, dtype=np.int32)

# Mobius: small primes by sieve, the one large prime by the cofactor left over
mu = np.ones(N + 1, np.int8)
mu[0] = 0
prod = np.ones(N + 1, np.int32)
for p in SMALL:
    mu[p::p] *= -1
    mu[p * p::p * p] = 0
    prod[p::p] *= p
mu[prod < IDX] *= -1

# a3 by the multiplicative valuation rule: a3(p^k) = 1, -1, 0 for k = 0, 1, 2 mod 3
a = np.ones(N + 1, np.int8)
a[0] = 0
prod[:] = 1
for p in SMALL:
    k, pk = 1, p
    while pk <= N:
        prod[pk::pk] *= p
        if k % 3 in (0, 1):                 # sign flips at k = 1, 3, 4, 6, 7, ...: -1 exactly when v_p = 1 mod 3
            a[pk::pk] *= -1
        k, pk = k + 1, pk * p
    m = N // (p * p)
    v = np.zeros(m, np.int8)                # v_p(t) for n = p^2 t
    q = p
    while q <= m:
        v[q - 1::q] += 1
        q *= p
    view = a[p * p::p * p]
    view[(v % 3) == 0] = 0                  # v_p(n) = 2 + v_p(t) = 2 mod 3
a[prod < IDX] *= -1                         # the large prime, exponent 1
del prod, IDX

# independently: cube convolution of mu
conv = np.zeros(N + 1, np.int16)
d = 1
while d ** 3 <= N:
    c = d ** 3
    conv[c::c] += mu[1:N // c + 1]
    d += 1
assert d - 1 == CLAIM["cube_terms"] and 350 ** 3 <= N < 351 ** 3
assert np.array_equal(conv, a), "valuation sieve and cube convolution disagree"
del conv

# the paste's recurrence, every n <= N/p
for p in (2, 3, 5, 7):
    K = N // p
    lhs, an = a[p::p], a[1:K + 1]                       # a(np), a(n) for n = 1..K
    assert len(lhs) == K
    coprime = np.ones(K, bool)
    coprime[p - 1::p] = False
    exact1 = ~coprime
    exact1[p * p - 1::p * p] = False
    assert np.array_equal(lhs[coprime], -an[coprime])  # p does not divide n: a(np) = -a(n)
    assert not lhs[exact1].any()                       # v_p(n) = 1: a(np) = 0
    K3 = N // p ** 3                                   # v_p(n) >= 2, n = p^2 t: a(p^3 t) = a(t)
    assert np.array_equal(a[p ** 3::p ** 3][:K3], a[1:K3 + 1])
for k in range(26):
    assert a[2 ** k] == (1, -1, 0)[k % 3]
for k in range(17):
    assert a[3 ** k] == (1, -1, 0)[k % 3]
assert a[N] == -1                                       # N = 3^16, 16 = 1 mod 3

# prefix sums and the Mertens identity S3(x) = sum_d M(x/d^3)
S = np.cumsum(a, dtype=np.int64)
M = np.cumsum(mu, dtype=np.int64)
for RR in range(1, R + 1):
    x = 9 ** RR
    assert int(S[x]) == sum(int(M[x // e ** 3]) for e in range(1, math.isqrt(x) + 1) if e ** 3 <= x)
del M, mu

assert int(S[N]) == CLAIM["S"]
V = int(np.dot(S[1:], S[1:]))
assert V == CLAIM["V"]
assert V / N ** 2 == CLAIM["W"]
assert int(np.abs(S).max()) == 2880

LEVEL_V = [14, 619, 43301, 1794964, 111542240, 7302914755, 365129104116, 48103850629684]
LEVEL_S = [-1, -5, -7, -24, -117, -102, -447, -913]
W = []
for RR in range(1, R + 1):
    x = 9 ** RR
    VR = int(np.dot(S[1:x + 1], S[1:x + 1]))
    assert VR == LEVEL_V[RR - 1] and int(S[x]) == LEVEL_S[RR - 1]
    W.append(Fraction(VR, x * x))
assert all(W[i + 1] < W[i] for i in range(6)) and W[7] > W[6]   # six falls, then the rise: monotone W is false
rise = (W[7] / W[6] - 1) * 100
assert float(rise) == CLAIM["rise_pct"]                 # the exact rise, correctly rounded
assert float(W[6]) == 0.01596067739106577

# nine children
L7 = 9 ** 7
loc = cross = off = 0
for i in range(9):
    O = int(S[i * L7])
    blk = S[i * L7 + 1:(i + 1) * L7 + 1] - O
    loc += int(np.dot(blk, blk))
    cross += 2 * O * int(blk.sum())
    off += L7 * O * O
assert (loc, cross, off) == (CLAIM["local"], CLAIM["cross"], CLAIM["offset"])
assert loc + cross + off == V

# block energies E_r = L sum_j T_{r,j}^2
E, SQ, MAXT = [], [], []
for r in range(R + 1):
    L = 9 ** r
    T = np.diff(S[::L])
    assert len(T) == N // L
    SQ.append(int(np.dot(T, T)))
    MAXT.append(int(np.abs(T).max()))
    E.append(L * SQ[-1])
assert MAXT == [1, 8, 37, 96, 249, 606, 1810, 2944, 913]
best = max(range(R + 1), key=lambda r: E[r])
assert best == CLAIM["maxE_r"] and E[best] / N ** 2 == CLAIM["maxE"]
assert E[R] == N * CLAIM["S"] ** 2                       # the top scale is S3(N)^2 times N
assert max(SQ) == SQ[6] == 40370187 and all(q < N for q in SQ)   # sum_j T^2 < N at every scale, at this N

# counts and the forced density zeta(3)/zeta(2)
neg, zero, pos = int((a < 0).sum()), int((a[1:] == 0).sum()), int((a > 0).sum())
assert (neg, zero, pos) == (15729002, 11589630, 15728089) and neg + zero + pos == N
assert SQ[0] == neg + pos == 31457091
zeta3 = sum(1 / n ** 3 for n in range(1, 200001)) + 1 / (2 * 200000 ** 2)
assert abs((neg + pos) / N - zeta3 / (math.pi ** 2 / 6)) < 1e-5

# correlation identity at r = 1, 2, all of N
A = a[1:]
for r in (1, 2):
    L = 9 ** r
    B = A.reshape(-1, L)
    corr = 0
    for h in range(1, L):
        corr += int((B[:, :-h] * B[:, h:]).sum(dtype=np.int64))
    assert SQ[r] == SQ[0] + 2 * corr

# the sufficiency bound at N = 9^8 (both first terms)
assert Fraction(V) <= Fraction(E[R], N) + 64 * R * sum(E[:R]) <= E[R] + 64 * R * sum(E[:R]) <= (1 + 64 * R * R) * max(E)

# the decomposition lemma, every prefix, R = 1..5
for RR in range(1, 6):
    n_ = 9 ** RR
    Sl = [int(s) for s in S[:n_ + 1]]
    Es = [9 ** r * sum((Sl[(j + 1) * 9 ** r] - Sl[j * 9 ** r]) ** 2 for j in range(n_ // 9 ** r)) for r in range(RR + 1)]
    use = [[0] * (n_ // 9 ** r) for r in range(RR + 1)]
    for n in range(n_):
        at = k = tot = sq = 0
        for r in range(RR - 1, -1, -1):
            L = 9 ** r
            dig = (n // L) % 9
            assert dig <= 8                                 # at most 8 blocks at a scale
            for _ in range(dig):
                T = Sl[at + L] - Sl[at]
                use[r][at // L] += 1
                tot, sq, k, at = tot + T, sq + T * T, k + 1, at + L
        assert at == n and tot == Sl[n] and k <= 8 * RR and tot * tot <= k * sq
    for r in range(RR):
        L = 9 ** r
        assert use[r] == [(8 - j % 9) * L for j in range(n_ // L)]
        assert max(use[r]) <= 8 * L
    assert not any(use[RR])
    VR = sum(s * s for s in Sl[1:])
    assert Fraction(VR) <= Fraction(Es[RR], n_) + 64 * RR * sum(Es[:RR]) <= Es[RR] + 64 * RR * sum(Es[:RR]) <= (1 + 64 * RR * RR) * max(Es)

print("FARM 091 at N = 9^8: S = %d, V = %d, W = %r; rise %.11f%%; children %d + %d + %d = V; max E_r/N^2 = %r at r = %d"
      % (S[N], V, V / N ** 2, float(rise), loc, cross, off, E[best] / N ** 2, best))
print("W(9^R), R = 1..8:", " ".join("%.4f" % float(w) for w in W))
print("sum_j T^2 by scale:", SQ, " max |T|:", MAXT)
print("counts: negative %d, zero %d, positive %d; max |S3| = 2880" % (neg, zero, pos))
print("all assertions passed")
