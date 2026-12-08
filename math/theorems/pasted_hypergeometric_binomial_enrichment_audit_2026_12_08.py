# CLASS: AUDIT
"""
The owner's pasted "PROVEN (NUMERICAL WORK VERIFICATION)" (2026-12-08, from the owner's own tool): an enrichment test of k = 235
successes in n = 600 draws, a hypergeometric and a binomial version, critical values, power, point densities, likelihood ratios.
The owner's lines this file checks:
  "Hypergeometric: k_crit = 231 (alpha = 0.046688; prev = 0.056058). Binomial: k_crit = 232 (alpha = 0.046890; prev = 0.055757)."
  "Power at p_alt = 235/600 (0.391667): Hypergeometric (M_alt = 2350) at k = 231: 0.653406. Binomial at k = 232: 0.614063."
  "P(X=235 | H0, hyper) = 0.004095363  P(X=235 | H0, binom) = 0.004821007  P(X=235 | H1, hyper) = 0.035155161
   P(X=235 | H1, binom) = 0.033351279"
  "Hypergeometric Bayes Factor: Lambda = 8.5841. Binomial Bayes Factor: Lambda = 6.9179."
  "An observation of k = 235 favors the enrichment alternative over the uniform null by a likelihood ratio between 6.92:1 and 8.58:1."
  "A single-hypothesis replication run requires k >= 231 (hypergeometric) or k >= 232 (binomial) to achieve alpha <= 0.05."

THE MODEL, recovered from the owner's numbers (the paste does not state it): n = 600 draws; null success rate p0 = 0.353 = 353/1000, i.e.
  M0 = 2118 successes in a population of N = 6000; alternative p_alt = 235/600 = 47/120, i.e. M_alt = 2350 of 6000. Pinned: among M0 in
  2000..2200 only 2118 gives alpha = 0.046688 and prev = 0.056058 (hypergeometric), and the binomial alpha 0.046890 and prev 0.055757 are
  matched by p0 = 0.353 and by no p0 within 0.0001 of it.

RIGHT, every number (exact integer arithmetic, rounded to the digits the paste gives): critical values 231 (hypergeometric) and 232
  (binomial) with alpha 0.046688 / 0.046890 and the previous k's 0.056058 / 0.055757; powers 0.653406 / 0.614063; the four point densities;
  the two ratios 8.5841 / 6.9179; the replication thresholds. The finite population is why they differ: the hypergeometric variance is the
  binomial's times (N - n)/(N - 1) = 5400/5999, so its density at 235 is higher under H1 (0.035155 against 0.033351, ratio 1.0541 =
  1/sqrt(0.90015)) and lower under H0 (0.004095 against 0.004821) because 235 sits farther from the null mean in standard deviations.

ONE LABEL THAT CHANGES HOW THE NUMBER IS READ: 8.5841 and 6.9179 are MAXIMUM likelihood ratios, not Bayes factors. The alternative p_alt =
  235/600 is the observed rate, so it is the best-fitting alternative; the ratio is largest exactly there (checked on a grid) and every
  Bayes factor, an average of the ratio over a prior for p, is at most 6.9179. With the prior spread over the whole range the Bayes factor
  favors the null: uniform on (0, 1) gives 0.3451, uniform on (p0, 1) gives 0.5208. It is above 1 only for a prior that is narrow around
  the data: uniform on (p0, p0 + w) gives 2.5166 at w = 0.02, 4.7753 at w = 0.06 (the peak is 4.8064 at w = 0.0558), 1.1231 at w = 0.3,
  and crosses 1 at w = 0.3369 (the prior uniform on (0.353, 0.690)); below 1 for w >= 0.34.
  The statements "favors the alternative by 6.92:1 to 8.58:1" is right for the point alternative 235/600 chosen after the data; as a Bayes
  factor it needs the prior stated.
  (The power at p_alt is likewise "if the true rate equals the observed 235/600": right as that what-if.)

BUILT ON THE REPO: no earlier file in the repo has this test (searched: 0.353, 235/600, 2118, hypergeometric, Bayes factor, k_crit). The
  repo's null-first rule is the same discipline: CLAUDE.md "never interpret a deviation until the reference distribution has been
  independently established" -- here the reference is p0 = 0.353, and the paste does not say what 0.353 is; the checks do not need it.

FALSIFICATION: any assertion failing.
"""
from fractions import Fraction as F
from math import comb, sqrt

from scipy import stats

n, N, M0, MA = 600, 6000, 2118, 2350
P0, PA = F(353, 1000), F(47, 120)
assert F(M0, N) == P0 and F(MA, N) == PA and F(235, 600) == PA and float(PA) == 0.39166666666666666


def hyp_pmf(k, M):
    return F(comb(M, k) * comb(N - M, n - k), comb(N, n))


def bin_pmf(k, p):
    return comb(n, k) * p ** k * (1 - p) ** (n - k)


def tails(pmf):
    """t[k] = P(X >= k) exactly."""
    t, run = [F(0)] * (n + 2), F(0)
    for k in range(n, -1, -1):
        run += pmf(k)
        t[k] = run
    return t


H0h, H1h = tails(lambda k: hyp_pmf(k, M0)), tails(lambda k: hyp_pmf(k, MA))
H0b, H1b = tails(lambda k: bin_pmf(k, P0)), tails(lambda k: bin_pmf(k, PA))
r6 = lambda x: round(float(x), 6)
r9 = lambda x: round(float(x), 9)
kh = next(k for k in range(n + 1) if H0h[k] <= F(5, 100))
kb = next(k for k in range(n + 1) if H0b[k] <= F(5, 100))

# ---- critical values, alpha, previous k
assert kh == 231 and kb == 232
assert r6(H0h[kh]) == 0.046688 and r6(H0h[kh - 1]) == 0.056058 and H0h[kh - 1] > F(5, 100)
assert r6(H0b[kb]) == 0.046890 and r6(H0b[kb - 1]) == 0.055757 and H0b[kb - 1] > F(5, 100)

# ---- the model is pinned by the owner's numbers
hit = []
for M in range(2100, 2140):
    t = sum(hyp_pmf(k, M) for k in range(231, n + 1))
    t_prev = t + hyp_pmf(230, M)
    if r6(t) == 0.046688 and r6(t_prev) == 0.056058:
        hit.append(M)
assert hit == [2118]
for p_near in (F(3529, 10000), F(3531, 10000)):
    assert r6(sum(bin_pmf(k, p_near) for k in range(232, n + 1))) != 0.046890

# ---- power
assert r6(H1h[kh]) == 0.653406 and r6(H1b[kb]) == 0.614063

# ---- point densities and likelihood ratios
d0h, d0b, d1h, d1b = hyp_pmf(235, M0), bin_pmf(235, P0), hyp_pmf(235, MA), bin_pmf(235, PA)
assert (r9(d0h), r9(d0b), r9(d1h), r9(d1b)) == (0.004095363, 0.004821007, 0.035155161, 0.033351279)
assert round(float(d1h / d0h), 4) == 8.5841 and round(float(d1b / d0b), 4) == 6.9179
assert 6.92 < float(d1b / d0b) + 0.003 and float(d1h / d0h) < 8.585                          # "between 6.92:1 and 8.58:1"

# ---- why the two versions differ: the finite-population factor
var_h = n * float(P0) * (1 - float(P0)) * (N - n) / (N - 1)
var_b = n * float(P0) * (1 - float(P0))
assert abs(var_h / var_b - 5400 / 5999) < 1e-12 and abs(float(d1h / d1b) - 1 / sqrt(5400 / 5999)) < 5e-3
assert float(d0h) < float(d0b) and float(d1h) > float(d1b)
assert abs(stats.hypergeom.var(N, M0, n) - var_h) < 1e-9

# ---- the ratio is the MAXIMUM likelihood ratio, at the observed rate; a Bayes factor needs a prior
lr = lambda p: float(bin_pmf(235, F(p).limit_denominator(10 ** 6)) / d0b)
grid = [0.20 + i * 0.0001 for i in range(4001)]
best = max(grid, key=lambda p: float(stats.binom.pmf(235, n, p)))
assert abs(best - 235 / 600) < 1.1e-4 and abs(lr(PA) - 6.917907) < 1e-6
assert all(float(stats.binom.pmf(235, n, p)) / float(d0b) <= float(d1b / d0b) + 1e-12 for p in grid)
m0 = float(d0b)
assert round(1 / 601 / m0, 6) == 0.345134                                                  # uniform (0, 1)
beta = lambda a, b: stats.beta.cdf(b, 236, 366) - stats.beta.cdf(a, 236, 366)
bf = lambda lo, hi: (1 / 601) * beta(lo, hi) / (hi - lo) / m0                                # uniform (lo, hi)
assert round(bf(0.353, 1.0), 6) == 0.520756
assert [round(bf(0.353, 0.353 + w), 4) for w in (0.02, 0.06, 0.3)] == [2.5166, 4.7753, 1.1231]
assert bf(0.353, 0.353 + 0.33) > 1 > bf(0.353, 0.353 + 0.34)
assert abs(bf(0.353, 0.353 + 0.0558) - 4.8064) < 1e-3 and max(bf(0.353, 0.353 + w / 10000) for w in range(100, 6470, 5)) < 4.8064 + 1e-3
assert all(bf(0.353, 0.353 + w / 100) <= float(d1b / d0b) for w in range(1, 65))              # no Bayes factor exceeds the maximum ratio
assert max(bf(0.353, 0.353 + w / 1000) for w in range(1, 647)) < float(d1b / d0b)

# ---- replication thresholds
assert H0h[231] <= F(5, 100) < H0h[230] and H0b[232] <= F(5, 100) < H0b[231]

if __name__ == "__main__":
    print("enrichment test right: k_crit 231 / 232, alpha 0.046688 / 0.046890, power 0.653406 / 0.614063, ratios 8.5841 / 6.9179 "
          "(the maximum ratio: Bayes factors 0.3451 uniform(0,1), 0.5208 uniform(p0,1), at most 6.9179)")
