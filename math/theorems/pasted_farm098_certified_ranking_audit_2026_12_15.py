# CLASS: AUDIT
"""
Audit of the pasted "EGOR RSL -- FARM 098: Certified recursive ranking" (owner's message, 2026-12-15, sent with "run FARM 091 through EGOR"; computed in
FARM / EGOR RSL, the owner's tools; kept word for word in records/pasted_farm098_certified_ranking_as_given_2026_12_15.md -- its inline symbols were
dropped in the copy). The comparator is built from the paste's description as tools/certified_compare.py (FARM 098's own package did not come with the
message) and every lemma and table is run against it here, with exact integers or mpmath as the independent truth.

RIGHT:
  * Lemma 74: p^A = q^B iff p = t^v and q = t^u (g = gcd(A, B), u = A/g, v = B/g). Proof right: p^A = q^B gives p^u = q^v (g-th roots of positive
    integers), and with gcd(u, v) = 1 every prime exponent e of p satisfies u e = v f, so v | e, u | f, same quotient. Checked against exact powers for
    every p, q <= 64 and A, B <= 12 (589,824 cases, 1,068 equal).
  * Lemma 75: 2^k <= p < 2^(k+1) gives 0 <= z < 1/3; ln p = k ln 2 + 2 artanh z is the series as written; the remainder after M terms is at most
    2 z^(2M+1) / ((2M+1)(1 - z^2)) <= (9/4) z^(2M+1)/(2M+1) because 1/(1 - z^2) <= 9/8 -- right, and at z = 1/3 exactly, so ln 2 = 2 artanh(1/3)
    is enclosed by the same bound (the paste does not say how ln 2 is enclosed; this is how). Checked with mpmath on z = 0 .. 1/3, M = 0 .. 24.
  * Lemma 76: with equality removed by Lemma 74, A ln p != B ln q, the enclosures shrink as the precision doubles, and the loop ends -- right; no case
    below needed more than 8,192 bits.
  * the tables add up: 9,216 + 4,000 + 2,420 + 1,000 + 30 + 1 = 16,667; pathways 5,669 + 5,096 + 2,602 + 1,481 + 1,203 + 616 = 16,667;
    (16,667 - 5,669) / 16,667 = 65.99%. A 694-bit integer has 209 digits (2^693 and 2^694 - 1 both have 209), so "694-bit carrier" and "209-digit
    carriers" agree.
  * the adversarial column, read as (2^k +- 1)^1 against 2^k, precision doubling from 32 bits: k = 16 32 128 512 1024 2048 4096 need exactly 32 64 256
    1024 2048 4096 8192 bits with this build -- every row of the paste's table; all 30 cases (15 values of k, minus and plus) right. Over all 15 k
    the bits needed are the first of 32, 64, 128, ... above k (k = 24 needs 32, k = 3,072 needs 4,096), so "2k" is the paste's rows, not a rule.
ADDED (this build, its own datasets, seed 98 -- the paste's seed and grids are not given, so its pathway counts are not compared):
  * 0 wrong out of 16,666 (pathways: interval 5,599, dominance 5,557, root equality 2,439, unit 1,472, equal exponent 890, equal base 709): exhaustive p, q in 1..12, A, B in 1..8 (9,216 = 12 x 12 x 8 x 8, against exact powers); 4,000 random (p, q <= 10^6,
    A, B <= 300, exact); 2,420 constructed equalities (p = t^v, q = t^u); 1,000 enormous exponents (A, B up to 10^40, against mpmath at 1,200 bits
    with a margin check); 30 adversarial. 1,000 enclosures of ln x (x up to 10^60, 200 bits) all contain mpmath's ln x and are at most 2 units of
    2^-200 wide; ln 2 at 32 .. 8,192 bits is 1 unit wide (guard bits, then outward rounding).
  * outside prior art: Lemma 74 is the classical "x^m = y^n with gcd(m, n) = 1 forces x = t^n, y = t^m"; the Lemma 75 series is Gregory's series for
    ln((1 + z)/(1 - z)) (1668); an exact zero test followed by interval refinement is the standard way exact-real comparison is made to terminate.
NOT IN THE MESSAGE (named once in the reply): FARM 097's two carriers and exponents -- the 210-digit threshold, the 8.67 MB figure (694 E / 8 bytes:
  exponent E = 100,000 gives 8.675 MB) and the "original 209-digit carriers" test need them. The repo's FARM 094 (2026-12-10) is "First-principle
  hunting" (twin pairs at 182 / 246); it has no Fourier diamond, so the "FARM 094 Fourier diamond" of the next seed is another file.

FALSIFICATION: any assertion failing.
"""
import pathlib
import random
import sys
from fractions import Fraction
from math import gcd

import mpmath

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.certified_compare import compare, exact_equal, iroot, ln_enclosure  # noqa: E402

PASTE_TESTS = {"exhaustive": 9216, "random": 4000, "equalities": 2420, "enormous": 1000, "adversarial": 30, "original": 1}
PASTE_PATHS = {"certified interval": 5669, "direct dominance": 5096, "exact root equality": 2602, "unit carrier": 1481,
               "equal exponent": 1203, "equal base": 616}
PASTE_ADV = {16: 32, 32: 64, 128: 256, 512: 1024, 1024: 2048, 2048: 4096, 4096: 8192}

# ---- the paste's own arithmetic ----------------------------------------------------------------------------------------------
assert sum(PASTE_TESTS.values()) == 16667 == sum(PASTE_PATHS.values())
assert round(100 * (16667 - PASTE_PATHS["certified interval"]) / 16667, 2) == 65.99
assert len(str(2 ** 693)) == len(str(2 ** 694 - 1)) == 209
assert 694 * 10 ** 5 == 8 * 8675000
assert 9216 == 12 * 12 * 8 * 8 == 96 ** 2

# ---- Lemma 74 against exact powers -------------------------------------------------------------------------------------------
eq = 0
for p in range(1, 65):
    for q in range(1, 65):
        for A in range(1, 13):
            pa = p ** A
            for B in range(1, 13):
                truth = pa == q ** B
                assert exact_equal(p, q, A, B) == truth, (p, q, A, B)
                eq += truth
assert eq == 1068
for x in range(1, 3000):
    for k in range(1, 14):
        r = iroot(x, k)
        assert r ** k <= x < (r + 1) ** k

# ---- Lemma 75: z in [0, 1/3), the remainder bound, ln 2 at z = 1/3 --------------------------------------------------------------
for x in range(1, 10 ** 5):
    k = x.bit_length() - 1
    z = Fraction(x - 2 ** k, x + 2 ** k)
    assert 0 <= z < Fraction(1, 3)
mpmath.mp.prec = 400
for zf in [Fraction(i, 60) for i in range(0, 21)]:                # 0 .. 1/3 inclusive
    z = mpmath.mpf(zf.numerator) / zf.denominator
    for M in range(25):
        rem = 2 * mpmath.atanh(z) - 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(M))
        assert 0 <= rem <= mpmath.mpf(9) / 4 * z ** (2 * M + 1) / (2 * M + 1) * (1 + mpmath.mpf(2) ** -300)
rng = random.Random(98)
mpmath.mp.prec = 800
for _ in range(1000):
    x = rng.randint(1, 10 ** 60)
    lo, hi = ln_enclosure(x, 200)
    v = mpmath.log(x) * mpmath.mpf(2) ** 200
    assert lo <= v <= hi and hi - lo <= 2
mpmath.mp.prec = 9000
for W in (32, 64, 128, 256, 512, 1024, 2048, 4096, 8192):
    lo, hi = ln_enclosure(2, W)
    assert lo <= mpmath.log(2) * mpmath.mpf(2) ** W <= hi and hi - lo <= 1

# ---- the comparator: five families, 0 wrong ------------------------------------------------------------------------------------
wrong, used, maxbits = 0, {}, 0


def run(p, q, A, B, truth):
    global wrong, maxbits
    s, path, bits = compare(p, q, A, B)
    used[path] = used.get(path, 0) + 1
    maxbits = max(maxbits, bits)
    wrong += s != truth


def sgn(x):
    return (x > 0) - (x < 0)


n_ex = 0
for p in range(1, 13):
    for q in range(1, 13):
        for A in range(1, 9):
            for B in range(1, 9):
                run(p, q, A, B, sgn(p ** A - q ** B))
                n_ex += 1
assert n_ex == PASTE_TESTS["exhaustive"]
for _ in range(PASTE_TESTS["random"]):
    p, q, A, B = rng.randint(1, 10 ** 6), rng.randint(1, 10 ** 6), rng.randint(1, 300), rng.randint(1, 300)
    run(p, q, A, B, sgn(p ** A - q ** B))
for _ in range(PASTE_TESTS["equalities"]):
    t = rng.randint(2, 10 ** 4)
    while True:
        u, v = rng.randint(1, 40), rng.randint(1, 40)
        if gcd(u, v) == 1:
            break
    g = rng.randint(1, 50)
    run(t ** v, t ** u, g * u, g * v, 0)
mpmath.mp.prec = 1200
for _ in range(PASTE_TESTS["enormous"]):
    p, q = rng.randint(2, 10 ** 9), rng.randint(2, 10 ** 9)
    A, B = rng.randint(1, 10 ** 40), rng.randint(1, 10 ** 40)
    d = A * mpmath.log(p) - B * mpmath.log(q)
    assert abs(d) > mpmath.mpf(2) ** -900 * (A + B) * 30                # far above mpmath's error at 1,200 bits
    run(p, q, A, B, sgn(d))
KS = [8, 16, 24, 32, 48, 64, 96, 128, 192, 256, 512, 1024, 2048, 3072, 4096]
adv = {}
for k in KS:
    for sign in (-1, 1):
        s, path, bits = compare(2 ** k + sign, 2, 1, k)
        used[path] = used.get(path, 0) + 1
        wrong += s != sign
        assert path == "certified interval"
        adv.setdefault(k, set()).add(bits)
assert 2 * len(KS) == PASTE_TESTS["adversarial"]
assert all(adv[k] == {PASTE_ADV[k]} for k in PASTE_ADV)                  # every row of the paste's precision table
assert all(adv[k] == {min(32 << i for i in range(20) if 32 << i > k)} for k in KS)   # the first of 32, 64, 128, ... above k
maxbits = max([maxbits] + [b for k in KS for b in adv[k]])
total = sum(used.values())
assert total == 16667 - PASTE_TESTS["original"] and wrong == 0
assert maxbits == 8192
assert used == {"certified interval": 5599, "direct dominance": 5557, "exact root equality": 2439, "unit carrier": 1472,
                "equal exponent": 890, "equal base": 709}

print("Lemma 74: %d equal cases among p, q <= 64, A, B <= 12, all detected; Lemma 75 bound and 1,000 enclosures right" % eq)
print("comparator: %d comparisons, %d wrong, max interval precision %d bits" % (total, wrong, maxbits))
print("pathways (this build's datasets):", dict(sorted(used.items(), key=lambda kv: -kv[1])))
print("adversarial (2^k +- 1 vs 2^k):", {k: sorted(adv[k])[0] for k in KS})
print("all assertions passed")
