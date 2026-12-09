# CLASS: AUDIT
"""
Audit of the pasted report "FARM 024 -- Extending the bounded prime curve" (owner's message, 2026-12-09; the formulas lost their symbols in the paste and are read from
the report's own text). Its certificate files ("FARM 024 -- Adaptive rational certificate", "Computed results ledger") are not in the paste, so the exact computation was
rebuilt: tools/prime_curve_certificate.py (exact rational brackets of D at every prime to 10^5 by Simpson per gap between primes, the lemma f'''' <= 88 / x^4 of
pasted_simpson_exact_certificate_audit_2026_12_09.py) and this file checks every claim against it and against mpmath (45 digits).

THE REPORT'S CLAIMS (D(x) = integral from 5 to x of dt / ln t - (pi(x) - 3)), each checked:
  1. Table. 5-1,000: 165 primes (excluding 2, 3, 5), sup D 10.186254 at 967, least integer bound 11. 5-10,000: 1,226, 22.941889 at 8,597, 23. 5-100,000: 9,589, 54.436443 at 88,789, 55.
     Theorem 0 <= D(x) < 55 on [5, 100000]. The minimum after a jump stays at p = 7.
  2. First failure of the constant 11: between the consecutive primes 1259 and 1277; the point x* with D(x*) = 11 has 1274.471013784 < x* < 1274.471014858;
     11.353641074 <= D(1277^-) <= 11.353641152.
  3. Evolution: for consecutive primes p < q, g = q - p: D(q) = D(p) + integral from p to q of dt / ln t - 1, and, 1/ln t being strictly decreasing, g / ln q - 1 < D(q) - D(p) < g / ln p - 1;
     so g >= ln q gives D(q) > D(p), g <= ln p gives D(q) < D(p), and ln p < g < ln q needs further evaluation.
  4. All 9,588 gaps (the primes 7 .. 99,991) are classified: 3,820 increasing, 5,768 decreasing, 0 unclassified.
  5. Even gaps. If e^(2k) < p < q < e^(2k+2): g <= 2k gives D(q) < D(p), g >= 2k + 2 gives D(q) > D(p); no even gap lies between; rows k = 1..5: (<= 2, >= 4), (<= 4, >= 6), (<= 6, >= 8), (<= 8, >= 10), (<= 10, >= 12).

RESULT: RIGHT on every line, no fault changes a number.
  * Certified (exact rational arithmetic, brackets 8e-10 wide at the supremum) and equal to the mpmath values: the three counts 165, 1226, 9589; sup D 10.18625434 at 967, 22.94188856 at 8597,
    54.43644304 at 88789 (each extremal prime certified: its lower bound exceeds the upper bound of every other prime and of D at the right end of the domain); least integers 11, 23, 55;
    D >= 0 (least value after a jump 0.12246345596 at p = 7, nearest rival p = 13 at 0.76196, also certified).
  * First failure: D(p^-) < 11 at every prime p <= 1259 (the largest is 10.3734, at p = 1213), D(1277^-) = 11.3536411488 (certified bracket inside the report's), the crossing x* = 1274.47101385009 lies in the report's
    bracket, certified by D(1274.471013784) < 11 < D(1274.471014858). The next prime to exceed 11 before a jump is 1361 (11.0456).
  * Gaps: 3,820 / 5,768 / 0, exactly, by the inequalities on rational bounds of ln; the same split by the sign of the certified integral minus 1 on each gap; the closest any gap comes to its threshold is
    6.1e-4 (g = 10 at (22003, 22013): ln 22013 = 9.99945). The identity and both bounds hold on all 9,588 gaps.
  * Bands: every pair of consecutive primes (7 .. 99,991) inside one band e^(2k) < p < q < e^(2k+2) (k = 1..5, membership certified; five pairs straddle an edge) obeys the thresholds, no exceptions; the
    rows of the table are 2k and 2k + 2; k = 0 holds only the pair (5, 7), increasing.
  * The proof of 3 and 5 is two lines (checked here as logic and on the data): ln p > 2k >= g gives g < ln p; ln q < 2k + 2 <= g gives g > ln q.
NOTES, not faults: (a) the table's constants are not a global bound: sup D / (sqrt(x) / ln x) = 2.23, 2.11, 1.98 at 10^3, 10^4, 10^5, so the least integer bound keeps growing; and the sign of pi(x) - li(x) changes
infinitely often (Littlewood 1914; Wikipedia "Skewes's number", fetched 2026-12-09), so 0 <= D fails for some larger x (none is known; the first sign change is beyond the computed range). The report's
"a global RH-strength bound remains unproved" is right and the finite theorem is stated for [5, 100000] only. (b) The report says no mutation suite was run; the null-control here (real mutants of the
certificate: the quadrature term dropped, a floor in place of the upper rounding, the series tail dropped with few terms, Simpson weights 1, 2, 1) is below. (c) "HARVEST 023" is not in the record.
(d) The gap (2, 3) has g = 1 with ln 2 < 1 < ln 3 (unclassifiable); the report's gaps start at 7.
"""
import importlib.util
import math
import pathlib
import sys
from fractions import Fraction as Q

import mpmath as mp

ROOT = pathlib.Path(__file__).resolve().parents[2]


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


PC = load("prime_curve_certificate_for_audit", "tools/prime_curve_certificate.py")
mp.mp.dps = 45
fr = lambda x: mp.mpf(x.numerator) / x.denominator


def true_D_after(curve):
    li5 = mp.li(5)
    return [mp.li(p) - li5 - k for k, p in enumerate(curve.primes)]


def bracket_failures(curve, truth):
    return sum(1 for k in range(len(curve.primes)) if not (fr(curve.D_after(k)[0]) <= truth[k] <= fr(curve.D_after(k)[1])))


# ----------------------------------------------------------------------------- the certified curve to 10^5
C = PC.PrimeCurve(100000)
P = C.primes
assert P[0] == 5 and P[1] == 7 and P[-1] == 99991 and len(P) - 1 == 9589
truth = true_D_after(C)
assert bracket_failures(C, truth) == 0                                            # the exact brackets contain the 45-digit truth at all 9,590 points
assert max(C.D_after(k)[1] - C.D_after(k)[0] for k in range(len(P))) < Q(2, 10 ** 8)

CLAIM = {1000: (165, "10.186254", 967, 11), 10000: (1226, "22.941889", 8597, 23), 100000: (9589, "54.436443", 88789, 55)}
sup_data = {}
for X, (n, sup_claim, p_ext, least_int) in CLAIM.items():
    ks = [k for k in range(1, len(P)) if P[k] < X]
    assert len(ks) == n
    before = {k: C.D_before(k) for k in ks}
    best = max(ks, key=lambda k: before[k][0])
    end_lo, end_hi = C.D_at(Q(X))
    assert P[best] == p_ext
    assert all(before[k][1] < before[best][0] for k in ks if k != best) and end_hi < before[best][0]          # certified: the extremal prime and the end point are below it
    lo, hi = before[best]
    assert abs(lo - Q(sup_claim)) < Q(5, 10 ** 7) and abs(hi - Q(sup_claim)) < Q(5, 10 ** 7)                    # the six printed decimals
    assert hi < least_int and lo > least_int - 1                                                                  # the least integer constant
    after = {k: C.D_after(k) for k in ks}
    kmin = min(ks, key=lambda k: after[k][0])
    assert P[kmin] == 7 and after[kmin][0] > 0 and all(after[k][0] > after[kmin][1] for k in ks if k != kmin)    # 0 < D after every jump; least at 7
    assert end_lo > 0
    sup_data[X] = (lo, hi, P[best])
assert sup_data[100000][0] > 54 and sup_data[100000][1] < 55
k13 = P.index(13)
second = min((k for k in range(2, len(P))), key=lambda k: C.D_after(k)[0])
assert second == k13 and all(C.D_after(k)[0] > C.D_after(k13)[1] for k in range(2, len(P)) if k != k13)       # p = 13 is the nearest rival of p = 7, certified
assert C.D_after(k13)[0] > Q(76, 100) and C.D_after(k13)[1] < Q(77, 100) and abs(C.D_after(1)[0] - Q("0.1224634559")) < Q(1, 10 ** 8)    # p = 7: 0.12246345596; p = 13: 0.76196
# growth of the constant (not a fault): sup D against sqrt(x) / ln x
for X, (lo, hi, p) in sup_data.items():
    ratio = mp.mpf(float(lo)) / (mp.sqrt(X) / mp.log(X))
    assert {1000: (2.2, 2.3), 10000: (2.1, 2.2), 100000: (1.97, 2.0)}[X][0] < ratio < {1000: (2.2, 2.3), 10000: (2.1, 2.2), 100000: (1.97, 2.0)}[X][1]

# ----------------------------------------------------------------------------- first failure of the constant 11
k1277, k1259 = P.index(1277), P.index(1259)
assert k1277 == k1259 + 1
assert all(C.D_before(k)[1] < 11 for k in range(1, k1277))                       # every prime before 1277 stays under 11 before its jump
assert C.D_before(k1277)[0] > 11 and k1259 > 0 and C.D_after(k1259)[1] < 11
top = max(range(1, k1277), key=lambda k: C.D_before(k)[0])
assert P[top] == 1213 and Q(103733, 10 ** 4) < C.D_before(top)[0] < C.D_before(top)[1] < Q(103734, 10 ** 4)      # the largest before 1277: 10.3734 at p = 1213 (then 1009: 10.2771, 967: 10.1863)
lo77, hi77 = C.D_before(k1277)
assert Q("11.353641074") <= lo77 and hi77 <= Q("11.353641152")                  # the report's bracket for D(1277^-)
assert abs(truth[k1277] + 1 - mp.mpf("11.3536411488")) < mp.mpf(10) ** -9
x_lo, x_hi = Q("1274.471013784"), Q("1274.471014858")
assert P[k1259] < x_lo < x_hi < P[k1277]
assert C.D_at(x_lo)[1] < 11 < C.D_at(x_hi)[0]                                    # D is increasing between primes, so x* is unique and inside
mp.mp.dps = 45
count = k1259
xstar = mp.findroot(lambda x: mp.li(x) - mp.li(5) - count - 11, 1274.5)
assert fr(x_lo) < xstar < fr(x_hi) and abs(xstar - mp.mpf("1274.47101385009")) < mp.mpf(10) ** -10
first_over_11 = [P[k] for k in range(1, len(P)) if C.D_before(k)[0] > 11][:3]
assert first_over_11 == [1277, 1361, 1399]
assert Q(110456, 10 ** 4) < C.D_before(P.index(1361))[0] < Q(110457, 10 ** 4)

# ----------------------------------------------------------------------------- the gap classification
cls = C.classify_gaps()
assert (len(cls["increasing"]), len(cls["decreasing"]), len(cls["unclassified"])) == (3820, 5768, 0)
assert len(cls["increasing"]) + len(cls["decreasing"]) == len(P) - 2 == 9588
inc, dec = set(cls["increasing"]), set(cls["decreasing"])
margin = None
for k in range(1, len(P) - 1):
    p, q = P[k], P[k + 1]
    g = q - p
    lo_i, hi_i = C.gap_int[k + 1]                                                # bracket of the integral over [p, q]
    assert Q(g) / C.ln_bounds(Q(q))[1] - 1 < hi_i - 1 and lo_i - 1 < Q(g) / C.ln_bounds(Q(p))[0] - 1      # g / ln q - 1 < integral - 1 < g / ln p - 1 (certified)
    if (p, q) in inc:
        assert lo_i - 1 > 0                                                      # D(q) - D(p) = integral - 1 > 0, by the certified integral itself
        m = g - C.ln_bounds(Q(q))[1]
    else:
        assert (p, q) in dec and hi_i - 1 < 0
        m = C.ln_bounds(Q(p))[0] - g
    if margin is None or m < margin[0]:
        margin = (m, p, q, g)
assert margin[1:] == (22003, 22013, 10) and Q(61, 10 ** 5) < margin[0] < Q(62, 10 ** 5)
# the same split by the sign of D(q) - D(p) in 45-digit arithmetic, and the identity
truth_next = {P[k]: truth[k] for k in range(len(P))}
true_split = [0, 0]
for k in range(1, len(P) - 1):
    p, q = P[k], P[k + 1]
    delta = truth[k + 1] - truth[k]
    assert abs(delta - ((mp.li(q) - mp.li(p)) - 1)) < mp.mpf(10) ** -35
    true_split[0 if delta > 0 else 1] += 1
assert true_split == [3820, 5768]

# ----------------------------------------------------------------------------- even gaps in one logarithmic band
band_pairs, straddling = {}, 0
floor_half = lambda x: (x / 2).numerator // (x / 2).denominator
for k in range(1, len(P) - 1):
    p, q = P[k], P[k + 1]
    g = q - p
    assert g % 2 == 0
    lo_p, hi_p = C.ln_bounds(Q(p))
    lo_q, hi_q = C.ln_bounds(Q(q))
    j = floor_half(lo_p)
    assert j == floor_half(hi_p) and lo_p > 2 * j                                # p > e^(2j), certified; j is the band of p
    if hi_q < 2 * j + 2:                                                         # q < e^(2j+2), certified: the pair is inside one band
        band_pairs.setdefault(j, []).append((p, q, g))
        if g <= 2 * j:
            assert (p, q) in dec
        else:
            assert g >= 2 * j + 2 and (p, q) in inc                              # g is even: g <= 2j or g >= 2j + 2, nothing in between
    else:
        assert lo_q > 2 * j + 2                                                  # certified: q is past the band edge, the pair straddles it
        straddling += 1
assert sorted(band_pairs) == [1, 2, 3, 4, 5] and straddling == 5                 # the edges e^2, e^4, e^6, e^8, e^10 are each straddled once (e^12 > 10^5)
assert sum(len(v) for v in band_pairs.values()) + straddling == 9588
for j, pairs in band_pairs.items():
    dec_gaps = [g for _, _, g in pairs if g <= 2 * j]
    inc_gaps = [g for _, _, g in pairs if g >= 2 * j + 2]
    assert len(dec_gaps) + len(inc_gaps) == len(pairs) and dec_gaps and inc_gaps
    assert max(dec_gaps) <= 2 * j and min(inc_gaps) >= 2 * j + 2                 # the report's rows (<= 2k, >= 2k + 2)
# k = 0: the pair (5, 7) lies in e^0 < 5 < 7 < e^2 = 7.389: g = 2 >= 2k + 2, increasing: D(7) - D(5) = 0.1225 > 0
assert C.D_after(1)[0] > 0 and 2 >= 2 * 0 + 2 and C.ln_bounds(Q(7))[1] < 2

# ----------------------------------------------------------------------------- null-control: real mutants of the certificate (limit 10,000), judged against the 45-digit truth
MUT = {
    "quadrature term dropped": dict(err_scale=0),
    "floor in place of the upper rounding": dict(floor_upper=True),
    "series tail dropped, 6 terms": dict(n_terms=6, drop_tail=True),
    "Simpson weights 1, 2, 1": dict(weights=(1, 2, 1)),
}
SOUND = {"series tail kept, 6 terms": dict(n_terms=6), "delta 1e-9": dict(delta=Q(1, 10 ** 9))}                # looser, still rigorous: must pass


def broken(kw):
    c = PC.PrimeCurve(10000, **kw)
    return bracket_failures(c, true_D_after(c)) > 0


caught = {label: broken(kw) for label, kw in MUT.items()}
assert all(caught.values()), caught
assert not any(broken(kw) for kw in SOUND.values())
assert not broken({})

print("sup D: 1000 ->", float(sup_data[1000][0]), "(p=967) | 10000 ->", float(sup_data[10000][0]), "(p=8597) | 100000 ->", float(sup_data[100000][0]), "(p=88789)",
      "| first failure of 11 at 1277, x* in [1274.471013784, 1274.471014858] | gaps 3820 / 5768 / 0 | closest gap margin", float(margin[0]),
      "| nodes", C.nodes, "| mutants caught", len(caught), "of", len(caught))
print("all assertions passed")
