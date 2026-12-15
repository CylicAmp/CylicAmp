"""certified_compare.py -- FARM 098's certified comparator (EGOR RSL, Lemmas 74-76), built from the pasted description of 2026-12-15
(records/pasted_farm098_certified_ranking_as_given_2026_12_15.md; FARM 098's own Python package did not come with the message).

compare(p, q, A, B) -> (sign of p^A - q^B, pathway, precision bits), for integers p, q >= 1 and A, B >= 1, without forming p^A or q^B.

Pathways, tried in this order (the paste's six names):
  unit carrier            p = 1 or q = 1
  equal base              p = q: compare A, B
  equal exponent          A = B: compare p, q
  exact root equality     Lemma 74: g = gcd(A, B), u = A/g, v = B/g; p^A = q^B iff p = t^v and q = t^u for one integer t
  direct dominance        p > q and A > B, or p < q and A < B
  certified interval      Lemmas 75-76: enclose A ln p and B ln q with integer arithmetic and outward rounding at P fractional bits,
                          P = 32, 64, 128, ... until the two intervals are disjoint. Equality was excluded by Lemma 74, so A ln p != B ln q
                          and the loop ends.

Lemma 75 enclosure: k = floor(log2 x), z = (x - 2^k)/(x + 2^k) in [0, 1/3); ln x = k ln 2 + 2 sum_j z^(2j+1)/(2j+1); after M terms
0 <= remainder <= (9/4) z^(2M+1)/(2M+1). ln 2 = 2 artanh(1/3) by the same series (z = 1/3 exactly; 1/(1 - z^2) = 9/8, so the 9/4 bound still holds).
"""
from math import gcd

MAX_BITS = 1 << 22                     # a loop that reaches this means equality slipped past Lemma 74: stop loudly


def iroot(x, k):
    """floor(x^(1/k)) for integers x >= 0, k >= 1."""
    if x < 2 or k == 1:
        return x
    if k >= x.bit_length():
        return 1                         # 2^k > x
    r = 1 << ((x.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * r + x // r ** (k - 1)) // k
        if y >= r:
            break
        r = y
    while r ** k > x:
        r -= 1
    while (r + 1) ** k <= x:
        r += 1
    return r


def exact_equal(p, q, A, B):
    """Lemma 74: p^A == q^B without forming either power."""
    g = gcd(A, B)
    u, v = A // g, B // g
    t = iroot(p, v)
    if t ** v != p:
        return False
    if t == 1:
        return q == 1
    if u > q.bit_length():               # t^u >= 2^u > q
        return False
    return t ** u == q


def _artanh2(num, den, W):
    """Integers (lo, hi) with lo / 2^W <= 2 artanh(num/den) <= hi / 2^W, for 0 <= num/den <= 1/3."""
    if num == 0:
        return 0, 0
    zl = (num << W) // den
    zh = -((-num << W) // den)
    z2l = zl * zl >> W
    z2h = -((-zh * zh) >> W)
    tl, th, sl, sh, j = zl, zh, 0, 0, 0
    while True:
        d = 2 * j + 1
        if 9 * th < 4 * d:               # the remainder bound (9/4) z^d / d is below one unit: stop and add it
            sh += 1
            break
        sl += tl // d
        sh += -(-th // d)
        tl = tl * z2l >> W
        th = -((-th * z2h) >> W)
        j += 1
    return 2 * sl, 2 * sh


_LN2 = {}


def ln2(W):
    if W not in _LN2:
        _LN2[W] = _artanh2(1, 3, W)
    return _LN2[W]


def ln_enclosure(x, W):
    """Integers (lo, hi) with lo / 2^W <= ln x <= hi / 2^W (Lemma 75). Worked at W + G bits (G guard bits cover the rounding of every
    series term and the factor k on ln 2) and rounded outward to W, so the enclosure is a few units of 2^-W wide at any W."""
    if x < 1:
        raise ValueError("x must be a positive integer")
    k = x.bit_length() - 1
    G = W.bit_length() + x.bit_length().bit_length() + 4
    a, b = _artanh2(x - (1 << k), x + (1 << k), W + G)
    l2l, l2h = ln2(W + G)
    return (k * l2l + a) >> G, -((-(k * l2h + b)) >> G)


def compare(p, q, A, B, start_bits=32):
    """(sign of p^A - q^B, pathway, bits) -- bits is the interval precision used, 0 when no interval was needed."""
    if min(p, q, A, B) < 1:
        raise ValueError("p, q, A, B must be integers >= 1")
    if p == 1 or q == 1:
        return (0 if p == q else (-1 if p == 1 else 1)), "unit carrier", 0
    if p == q:
        return (A > B) - (A < B), "equal base", 0
    if A == B:
        return (p > q) - (p < q), "equal exponent", 0
    if exact_equal(p, q, A, B):
        return 0, "exact root equality", 0
    if (p > q and A > B) or (p < q and A < B):
        return (1 if p > q else -1), "direct dominance", 0
    P = start_bits
    while P <= MAX_BITS:
        pl, ph = ln_enclosure(p, P)
        ql, qh = ln_enclosure(q, P)
        if A * ph < B * ql:
            return -1, "certified interval", P
        if B * qh < A * pl:
            return 1, "certified interval", P
        P *= 2
    raise RuntimeError("no separation by %d bits: equality not detected" % MAX_BITS)
