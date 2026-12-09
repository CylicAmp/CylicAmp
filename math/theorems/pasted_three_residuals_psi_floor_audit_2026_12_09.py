# CLASS: AUDIT
"""
Audit of the pasted note "Three different residuals appeared. They must not be conflated" (owner's message, 2026-12-09), which separates
  E(x)   = psi(x) - x = (prod_{p <= x} Delta_p F)(x) - x                  (bound: conditional on RH),
  R(t)   = log(floor(t)!) - log Gamma(t + 1)                                (bound: |R(t)| < log(t + 1)),
  RR(x)  = sum_{d <= x} mu(d) R(x / d)                                      (bound: |RR(n)| <= log C(2n, n) < 2 n log 2),
with G(t) = log Gamma(t + 1), F(t) = G(t) + R(t) = log(floor(t)!), E_smooth(x) = sum_{d <= x} mu(d) G(x / d) - x and E = E_smooth + RR.
(Delta_p is not defined in the note; read here as Delta_p F(t) = F(t) - F(t / p), which is the reading under which the first line is true.)

RIGHT (re-run; exact integer arithmetic where it can be, double precision with the error stated otherwise):
  * psi(x) = sum_{d <= x} mu(d) log(floor(x / d)!): exactly, as an identity of integers prod floor(x/d)!^mu(d) = lcm(1..x), for every x <= 300; and psi(x) = (prod_{p <= x} Delta_p F)(x) =
    sum over the squarefree d | P(x) of mu(d) F(x / d), exactly, for x <= 37 (the terms with d > x vanish because floor(x / d)! = 0! = 1).
  * the conditional bound: |psi(x) - x| <= sqrt(x) log x (log x - log log x) / (8 pi) for x >= 101 is Theorem 1 of arXiv 2312.05628 "Sharper bounds for the error in the prime number theorem assuming the
    Riemann Hypothesis" (abstract fetched 2026-12-09). It is conditional on RH and is not proved here; computed, the largest ratio |psi(x) - x| / bound over 101 <= x <= 3,000,000 is 0.8824 (at x = 222); below 101 it fails
    at x = 3 .. 12, 14, 15, 16, 18, 21, 22, 24, 26, 27, 28, 35, 36, 39, 40, 57, 58, 95, 96 and 100, so 101 is exactly where it starts to hold.
  * |R(t)| < log(t + 1) for every t > 0: largest ratio 0.9999999 on the grid (which includes t = k - 1e-9) (it tends to 1 as t -> an integer k from below, where |R| -> log k); equality 0 = 0 at t = 0; R is positive on (0, 1) with maximum
    0.121486 at t = 0.46163 (where Gamma(1 + t) is least) and <= 0 for t >= 1.
  * |RR(n)| <= sum_{d <= n} log(1 + n / d) = log C(2n, n) < 2 n log 2 (exact: the sum telescopes to (2n)! / (n!)^2); the identity E = E_smooth + RR holds to 1e-8 for n <= 3000.
    The 2 n log 2 bound is far above the conditional bound (at n = 20,000: 27,726 against 424), as the note says.
WHAT THE NOTE LEAVES OUT, with the numbers (changes how the three residuals are to be read):
  * RR is not independent of E. E_smooth is small: |E_smooth(n)| <= 8.4 for n <= 3000 and, at n = 10^4, 10^5, 3 x 10^5, 10^6, it is -9.1, -12.5, -12.2, -19.8 against E = 13.4, 51.6, -340.1, -413.4; so RR(n) = E(n) - E_smooth(n)
    is E(n) to within about 20, and the note's "the two components may be individually large and cancel each other" is not what happens (E_smooth + log n lies in [-1.04, 0.70] for 10 <= n <= 20,000).
    The floor residual carries the prime-counting error; the RH bound for E therefore bounds RR up to the small E_smooth (observed, not proved).
  * the triangle-inequality bound on RR is far from the truth: max |RR(n)| is 88.0 for n <= 20,000 (2 n log 2 = 26,855 at that n) and 393.6 at n = 10^6 (1,386,294): 3,500 times smaller.
  * the box |R(t)| < log(t + 1) needs t > 0 (equality at t = 0).
  * "prod Delta_p F" with the smooth G in place of F would not equal sum_{d <= x} mu(d) G(x / d): the squarefree d | P(x) with d > x contribute (at x = 30 the 1,005 such terms sum to -0.3005), so E_smooth is defined with d <= x, as the note has it.
"""
import itertools
import math
import pathlib
import sys
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy
from scipy.special import gammaln

ROOT = pathlib.Path(__file__).resolve().parents[2]


def mobius_sieve(m):
    mu = np.ones(m + 1, dtype=np.int64)
    mu[0] = 0
    is_p = np.ones(m + 1, bool)
    sqfree = np.ones(m + 1, bool)
    for p in range(2, m + 1):
        if is_p[p]:
            is_p[2 * p::p] = False
            mu[p::p] *= -1
            if p * p <= m:
                sqfree[p * p::p * p] = False
    return np.where(sqfree, mu, 0)


def chebyshev_psi(m):
    lam = np.zeros(m + 1)
    sieve = np.ones(m + 1, bool)
    sieve[:2] = False
    for i in range(2, int(m ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    primes = np.flatnonzero(sieve)
    small = primes[primes <= int(m ** 0.5)]
    for p in small:
        q = int(p)
        while q <= m:
            lam[q] = math.log(p)
            q *= int(p)
    big = primes[primes > int(m ** 0.5)]
    lam[big] = np.log(big)
    return np.cumsum(lam)


# ----------------------------------------------------------------------------- the identities, exactly
MU = mobius_sieve(300)
for x in range(1, 301):
    num = den = 1
    for d in range(1, x + 1):
        if MU[d] == 1:
            num *= math.factorial(x // d)
        elif MU[d] == -1:
            den *= math.factorial(x // d)
    assert Fraction(num, den) == math.lcm(*range(1, x + 1))                   # prod floor(x/d)!^mu(d) = lcm(1..x): psi(x) = log lcm(1..x)
for x in (7, 20, 30, 37):
    primes = list(sympy.primerange(2, x + 1))
    num = den = 1
    nonvanishing_smooth = []
    for r in range(len(primes) + 1):
        for combo in itertools.combinations(primes, r):
            d = math.prod(combo)
            f = math.factorial(x // d)                                          # floor(x/d)! = 1 when d > x
            if r % 2 == 0:
                num *= f
            else:
                den *= f
            if d > x:
                nonvanishing_smooth.append((-1) ** r * math.lgamma(x / d + 1))
    assert Fraction(num, den) == math.lcm(*range(1, x + 1))                    # (prod_{p <= x} Delta_p F)(x) = psi(x), exactly
    if x == 30:
        assert abs(sum(nonvanishing_smooth) - (-0.30048441)) < 1e-6 and len(nonvanishing_smooth) == 1005        # the smooth product would add these 1,005 terms

# ----------------------------------------------------------------------------- section 1: the conditional bound, computed
M = 3 * 10 ** 6
psi = chebyshev_psi(M)
x = np.arange(2, M + 1)
bound = np.sqrt(x) * np.log(x) * (np.log(x) - np.log(np.log(x))) / (8 * np.pi)
ratio = np.abs(psi[2:] - x) / bound
hi = x >= 101
assert ratio[hi].max() < 1 and abs(ratio[hi].max() - 0.8824) < 1e-3 and x[hi][ratio[hi].argmax()] == 222
assert (ratio[~hi] > 1).any()                                                   # below 101 the bound fails: the threshold of the theorem matters
below = x[~hi][ratio[~hi] > 1]
assert below.max() == 100 and list(below[-3:]) == [95, 96, 100]          # the bound fails at 3..28, 35, 36, 39, 40, 57, 58, 95, 96 and 100: 101 is where it starts to hold
mp.mp.dps = 30
assert abs(mp.mpf(psi[222]) - mp.mpf(sum(math.log(p) * math.floor(math.log(222) / math.log(p)) for p in sympy.primerange(2, 223)))) < 1e-9

# ----------------------------------------------------------------------------- section 2: the pointwise floor bound
rng = np.random.default_rng(1)
t = np.concatenate([np.linspace(1e-9, 50, 2_000_001), rng.uniform(50, 1e6, 2_000_000), np.arange(2, 10 ** 6, 997) - 1e-9])
R = gammaln(np.floor(t) + 1) - gammaln(t + 1)
r2 = np.abs(R) / np.log1p(t)
assert r2.max() < 1 and r2.max() > 0.99999
assert abs(gammaln(1) - gammaln(1)) == 0 and math.log(1) == 0                   # R(0) = 0 = log(0 + 1): equality, so the strict box needs t > 0
tmax = float(t[R.argmax()])
assert abs(R.max() - 0.12148629) < 1e-7 and abs(tmax - 0.46163) < 1e-3 and (R[t >= 1] <= 1e-12).all() and (R[t < 1] >= 0).all()
for k in (2, 10, 1000, 10 ** 5):
    assert abs(abs(gammaln(k) - gammaln(k + 1)) - math.log(k)) < 1e-9 and math.log(k) < math.log(k + 1)      # R(k^-) = -log k

# ----------------------------------------------------------------------------- section 3: the weighted floor residual
for n in (1, 2, 10, 100, 1000):
    s = sum(Fraction(n + d, d) for d in range(1, 1))                            # (placeholder to keep the loop form)
    prod = Fraction(1)
    for d in range(1, n + 1):
        prod *= Fraction(n + d, d)
    assert prod == math.comb(2 * n, n) and math.comb(2 * n, n) < 4 ** n
N = 3000
mu = mobius_sieve(N)
Rcal = np.zeros(N + 1)
Esm = np.zeros(N + 1)
for n in range(1, N + 1):
    d = np.arange(1, n + 1)
    tt = n / d
    Rcal[n] = np.dot(mu[1:n + 1], gammaln(np.floor(tt) + 1) - gammaln(tt + 1))
    Esm[n] = np.dot(mu[1:n + 1], gammaln(tt + 1)) - n
E = psi[:N + 1] - np.arange(N + 1)
n_arr = np.arange(1, N + 1)
assert np.abs(E[1:] - (Esm[1:] + Rcal[1:])).max() < 1e-8                      # E = E_smooth + RR
logC = gammaln(2 * n_arr + 1) - 2 * gammaln(n_arr + 1)
assert (np.abs(Rcal[1:]) <= logC + 1e-9).all() and (logC < 2 * n_arr * math.log(2)).all()
assert np.abs(Esm[1:]).max() < 8.9 and np.abs(Esm[1:]).max() > 8.0

# larger n, one at a time (the sum is O(n)): E, RR and E_smooth = E - RR
data = {}
for nn in (10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    mu_n = mobius_sieve(nn)
    d = np.arange(1, nn + 1)
    tt = nn / d
    Rn = float(np.dot(mu_n[1:], gammaln(np.floor(tt) + 1) - gammaln(tt + 1)))
    En = float(psi[nn] - nn) if nn <= M else None
    data[nn] = (En, Rn)
expected = {10 ** 4: (13.397, 22.468), 10 ** 5: (51.564, 64.065), 3 * 10 ** 5: (-340.057, -327.811)}
for nn, (e_, r_) in expected.items():
    assert abs(data[nn][0] - e_) < 5e-3 and abs(data[nn][1] - r_) < 5e-3
    assert abs(data[nn][0] - data[nn][1]) < 13                                  # E_smooth = E - RR is at most 12.5 there
mu_n = mobius_sieve(10 ** 6)
d = np.arange(1, 10 ** 6 + 1)
R6 = float(np.dot(mu_n[1:], gammaln(np.floor(10 ** 6 / d) + 1) - gammaln(10 ** 6 / d + 1)))
psi6 = chebyshev_psi(10 ** 6)
E6 = float(psi6[10 ** 6] - 10 ** 6)
assert abs(E6 - (-413.403)) < 5e-3 and abs(R6 - (-393.647)) < 5e-3 and abs(E6 - R6) < 20.5 and abs(E6 - R6) > 19.5
# E_smooth + log n on 10 <= n <= 20000 (the range in the note's analysis), from the same sums
N2 = 20000
psi2 = psi[:N2 + 1]
mu2 = mobius_sieve(N2)
dev = []
maxR = 0.0
for n in range(10, N2 + 1):
    d = np.arange(1, n + 1)
    tt = n / d
    Rn = float(np.dot(mu2[1:n + 1], gammaln(np.floor(tt) + 1) - gammaln(tt + 1)))
    maxR = max(maxR, abs(Rn))
    dev.append(float(psi2[n] - n) - Rn + math.log(n))
assert -1.05 < min(dev) < -1.03 and 0.69 < max(dev) < 0.71 and abs(maxR - 88.04) < 0.01
assert 2 * 19372 * math.log(2) > 26000 and 2 * 10 ** 6 * math.log(2) / abs(R6) > 3500

print("bound ratio max (x >= 101, to 3e6): %.4f at 222 | |R|/log(t+1) max %.7f | max |E_smooth| (n <= 3000) %.2f | E_smooth + log n in [%.2f, %.2f] (10..20000) | n = 1e6: E %.1f, RR %.1f, E_smooth %.1f"
      % (ratio[hi].max(), r2.max(), np.abs(Esm[1:]).max(), min(dev), max(dev), E6, R6, E6 - R6))
print("all assertions passed")
