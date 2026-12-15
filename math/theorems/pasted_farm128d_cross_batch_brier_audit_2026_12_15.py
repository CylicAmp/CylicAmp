# CLASS: AUDIT
"""
Audit of "FARM 128-D -- Correlation-free ensemble scoring" (pasted 2026-12-15 with "run the skills through EGOR", the owner's EGOR RSL
output; word for word in records/pasted_farm128d_cross_batch_brier_as_given_2026_12_15.md). The copy lost its inline symbols; read from the
display formulas: Y ~ Bernoulli(p) the outcome, Q_i the probability from batch i (mean of M members), E Q_i = q, Var Q_i = v, B batches.

RESULTS -- every claim that can be re-run is right:
  1. B_x = (Q_1 - Y)(Q_2 - Y), batches independent of each other and of Y: E B_x = q^2 - 2pq + p = p(1 - p) + (q - p)^2 -- right, exact on
     81 configurations (B = 2 is U_2), with members perfectly correlated, independent, and a 1/2-correlated mixture.
  2. U_B = 2/(B(B - 1)) sum_(i<j) (Q_i - Y)(Q_j - Y) = (Qbar - Y)^2 - s_Q^2/B -- right, an identity in the B + 1 variables (sympy, B = 2..7),
     and on every enumerated outcome.
  3. Var U_B = p(1 - p)(1 - 2q)^2 + 4vR/B + 2v^2/(B(B - 1)), R = p(1 - p) + (q - p)^2 -- right, exact (Fractions) on 81 configurations,
     B = 2, 3, 4. Derivation: with c = q - Y and e_i = Q_i - q, U_B = c^2 + 2c ebar + W, W = mean of e_i e_j over pairs; the three parts are
     uncorrelated, Var c^2 = p(1 - p)(1 - 2q)^2, Var(2c ebar) = 4Rv/B, Var W = v^2/(B(B - 1)/2).
  4. The benchmark (p = q = 1/2, so R = 1/4 -- the only calibrated p that gives the 0.250000 column; B = 4, M = 64): re-run here with seed 128,
     100,000 cases per correlation, members correlated rho through a mixture (all equal with probability rho, else independent): the mean
     is within 4 standard errors of 1/4 at rho = 0, 0.1, 0.5, 1, and the sample variance within 3% of the formula. The paste's four measured
     scores 0.250183, 0.250044, 0.248970, 0.249837 sit at z = 1.85, 0.16, -1.76, -0.19 standard errors from 1/4, taking 3,600,000/36 =
     100,000 cases per comparison -- right, all inside 2.
  5. Dependent batches: E U_B - R = 2/(B(B - 1)) sum_(i<j) Cov(Q_i, Q_j) -- right, exact on a shared-draw mixture (every pair Cov = lambda v)
     and on the duplicate control: one batch duplicated (Q_B = Q_1) gives bias 2v/(B(B - 1)), = v at B = 2 -- the value the copy lost.
ADDED:
  The mean is correlation-free; the spread is not: v = q(1 - q)(1/M + rho(1 - 1/M)), so at the benchmark the standard deviation of one U_4 is
    0.0313, 0.0852, 0.1855, 0.2700 for rho = 0, 0.1, 0.5, 1 -- 8.6 times wider at rho = 1 than at rho = 0.
  With binary members, U over the m members is (i/m - y)^2 - i(m - i)/(m^2(m - 1)) (i members forecasting the event), checked for m = 2..10.
PRIOR ART (Ferro, "Fair scores for ensemble forecasts", Q. J. R. Meteorol. Soc. 140: 1917-1923, 2014, doi 10.1002/qj.2270; author's copy
  empslocal.ex.ac.uk/people/staff/ferro/Publications/ferro2013.pdf, read 2026-12-15):
  eq. (3), "Ferro (2007) and Ferro et al. (2008) proposed an adjusted Brier score as an unbiased estimator for the score that would be
    obtained as the ensemble size increases to infinity": s_ij = (i/m - j)^2 - i(m - i)/(m^2(m - 1)) -- the pair-average above. So U_B is
    this adjusted Brier score with the B batches as the members; with perfectly correlated batches (Q_i = 0 or 1) it is eq. (3) exactly.
    Ferro: (3) "is therefore fair for ensembles with pairwise uncorrelated members, not only independent members".
  eq. (6), Example 2 -- members with known correlation c: s_ij = (i/m - j)^2 - (1 + cm/(1 - c)) i(m - i)/(m^2(m - 1)), expectation
    p^2 - 2pq + q (Ferro's letters; q^2 - 2pq + p here) -- checked exactly below for m = 2..5. That is FARM 127-D's setting (known
    correlation). Ferro: "no one (non-trivial) scoring rule is fair for all exchangeable ensembles"; perfectly dependent members leave "no
    non-trivial scoring rules that are fair".
  What FARM 128-D adds beyond Ferro 2014: independent batches turn any internal dependence into independent members for eq. (3); batch
    probabilities in [0, 1] in place of binary members; the exact variance law (3.); the covariance bias identity (5.) for dependent batches.
  References as Ferro lists them: Ferro CAT. 2007. Comparing probabilistic forecasting systems with the Brier score. Weather and
    Forecasting 22: 1076-1088, doi 10.1175/WAF1034.1. Ferro CAT, Richardson DS, Weigel AP. 2008. On the effect of ensemble size on the
    discrete and continuous ranked probability scores. Meteorol. Appl. 15: 19-24, doi 10.1002/met.45.
Not re-run: "91,908 exact arithmetic checks", "216 exact configurations", "36/36", "3/3 SHA-256" count audit.py's own work, which did not come
with the message. FARM 127-D is not in the repository; the table's 127-D column is not checked.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

import numpy as np
import sympy as sp


# ---- 2. the identity, symbolically --------------------------------------------------------------------------------------------
for B in range(2, 8):
    Qs = sp.symbols("Q1:%d" % (B + 1))
    Y = sp.Symbol("Y")
    UB = sp.Rational(2, B * (B - 1)) * sum((Qs[i] - Y) * (Qs[j] - Y) for i in range(B) for j in range(i + 1, B))
    Qb = sum(Qs) / B
    s2 = sum((x - Qb) ** 2 for x in Qs) / (B - 1)
    assert sp.expand(UB - ((Qb - Y) ** 2 - s2 / B)) == 0, B

# ---- 1, 3, 5. exact expectations and variances ---------------------------------------------------------------------------------


def dist_perfect(q):
    return {F(0): 1 - q, F(1): q}


def dist_binom(q, M):
    return {F(k, M): comb(M, k) * q ** k * (1 - q) ** (M - k) for k in range(M + 1)}


def dist_mix(q, M, rho):
    d = {}
    for part, wt in ((dist_binom(q, M), 1 - rho), (dist_perfect(q), rho)):
        for k, pr in part.items():
            d[k] = d.get(k, 0) + wt * pr
    return d


def U(vals, y):
    B = len(vals)
    return F(2, B * (B - 1)) * sum((vals[i] - y) * (vals[j] - y) for i in range(B) for j in range(i + 1, B))


NCONF = 0
for p in (F(1, 4), F(1, 2), F(2, 3)):
    for q in (F(1, 5), F(1, 2), F(3, 4)):
        for d in (dist_perfect(q), dist_binom(q, 3), dist_mix(q, 3, F(1, 2))):
            assert sum(d.values()) == 1 and sum(k * w for k, w in d.items()) == q
            v = sum(k * k * w for k, w in d.items()) - q * q
            R = p * (1 - p) + (q - p) ** 2
            for B in (2, 3, 4):
                EU = EU2 = Edup = Eshared = 0
                lam = F(1, 3)
                for draw in product(d.items(), repeat=B):
                    w = 1
                    for _, wi in draw:
                        w *= wi
                    vals = [k for k, _ in draw]
                    for y, wy in ((0, 1 - p), (1, p)):
                        u = U(vals, y)
                        Qb = sum(vals) / B
                        assert u == (Qb - y) ** 2 - sum((x - Qb) ** 2 for x in vals) / (B - 1) / B
                        EU += w * wy * u
                        EU2 += w * wy * u * u
                        Edup += w * wy * U(vals[:-1] + [vals[0]], y)                      # batch B duplicates batch 1
                        Eshared += (1 - lam) * w * wy * u                                  # independent with probability 1 - lambda
                for k, wk in d.items():                                                    # all batches one shared draw, probability lambda
                    for y, wy in ((0, 1 - p), (1, p)):
                        Eshared += lam * wk * wy * (k - y) ** 2
                assert EU == R, (p, q, B)                                                  # 1: unbiased, any internal correlation
                assert EU2 - EU * EU == p * (1 - p) * (1 - 2 * q) ** 2 + 4 * v * R / B + F(2, B * (B - 1)) * v * v, (p, q, B)
                assert Edup - R == F(2, B * (B - 1)) * v                                    # 5: one duplicated pair
                assert Eshared - R == lam * v                                               # 5: every pair Cov = lambda v
                if B == 2:
                    assert Edup - R == v
                NCONF += 1
assert NCONF == 81

# ---- 4. the benchmark ------------------------------------------------------------------------------------------------------------
B, M, N = 4, 64, 100000
assert F(1, 2) * (1 - F(1, 2)) + 0 == F(1, 4)
rng = np.random.default_rng(128)
SD = {}
for rho in (0.0, 0.1, 0.5, 1.0):
    Y = (rng.random(N) < 0.5).astype(float)
    K = rng.binomial(M, 0.5, size=(N, B)) / M
    Z = (rng.random((N, B)) < 0.5).astype(float)
    Q = np.where(rng.random((N, B)) < rho, Z, K)
    D = Q - Y[:, None]
    Uv = (D.sum(1) ** 2 - (D ** 2).sum(1)) / (B * (B - 1))
    v = 0.25 * (1 / M + rho * (1 - 1 / M))
    var = 4 * v * 0.25 / B + 2 * v * v / (B * (B - 1))
    SD[rho] = var ** 0.5
    assert abs(Uv.mean() - 0.25) < 4 * (var / N) ** 0.5, rho
    assert abs(Uv.var(ddof=1) / var - 1) < 0.03, rho
PASTE = {0.0: 0.250183, 0.1: 0.250044, 0.5: 0.248970, 1.0: 0.249837}
Z_PASTE = {rho: round((m - 0.25) / (SD[rho] / (3600000 / 36) ** 0.5), 2) for rho, m in PASTE.items()}
assert Z_PASTE == {0.0: 1.85, 0.1: 0.16, 0.5: -1.76, 1.0: -0.19}, Z_PASTE
assert all(abs(z) < 2 for z in Z_PASTE.values())
assert [round(SD[r], 4) for r in (0.0, 0.1, 0.5, 1.0)] == [0.0313, 0.0852, 0.1855, 0.27] and round(SD[1.0] / SD[0.0], 1) == 8.6

# ---- the binary-member form -----------------------------------------------------------------------------------------------------
for m in range(2, 11):
    for i in range(m + 1):
        x = [F(1)] * i + [F(0)] * (m - i)
        for y in (0, 1):
            assert U(x, y) == (F(i, m) - y) ** 2 - F(i * (m - i), m * m * (m - 1))

# ---- prior art: Ferro 2014, eq. (6) -- known member correlation c (FARM 127-D's setting) --------------------------------------------
# binary members, Pr(x = 1) = q, corr c (all equal with probability c, else independent), outcome Pr(y = 1) = p:
# s = (i/m - j)^2 - (1 + c m/(1 - c)) i(m - i)/(m^2 (m - 1)) has expectation q^2 - 2pq + p (Ferro's p^2 - 2pq + q, letters swapped)
for m in range(2, 6):
    for q in (F(1, 5), F(1, 2), F(3, 4)):
        for c in (F(0), F(1, 4), F(1, 2)):
            pi = {i: (1 - c) * comb(m, i) * q ** i * (1 - q) ** (m - i) for i in range(m + 1)}
            pi[0] += c * (1 - q)
            pi[m] += c * q
            for p in (F(1, 4), F(2, 3)):
                E6 = sum(pi[i] * ((1 - p) * ((F(i, m) - 0) ** 2 - (1 + c * m / (1 - c)) * F(i * (m - i), m * m * (m - 1)))
                                  + p * ((F(i, m) - 1) ** 2 - (1 + c * m / (1 - c)) * F(i * (m - i), m * m * (m - 1)))) for i in range(m + 1))
                assert E6 == q * q - 2 * p * q + p, (m, q, c, p)

print("U_B = (Qbar - Y)^2 - s^2/B: identity for B = 2..7; E U_B = R and the variance law exact on", NCONF, "configurations")
print("benchmark re-run (seed 128): mean within 4 SE at rho = 0, .1, .5, 1; paste's measured z =", Z_PASTE)
print("dependent batches: bias = mean pair covariance; one duplicate = 2v/(B(B-1)); SD of U_4 =", [round(SD[r], 4) for r in SD])
print("all assertions passed")
