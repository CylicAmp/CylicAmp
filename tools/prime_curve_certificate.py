#!/usr/bin/env python3
"""prime_curve_certificate.py -- exact rational certificate for the anchored prime curve D(x) = L(x) - (pi(x) - 3), L(x) = integral of dt / ln t from 5 to x,
on [5, limit]. Python 3 standard library; no floating point in the certified quantities (floats only choose how many Simpson panels to use; every choice is re-checked exactly).

Built for "FARM 024 -- Extending the bounded prime curve" (pasted 2026-12-09), whose certificate file was not in the paste; it extends the exact computations of
math/theorems/pasted_simpson_exact_certificate_audit_2026_12_09.py (harvest022) from 10^3 to 10^5 by the same lemma, with panels chosen per gap between consecutive primes.

Method.
  ln x for a rational x >= 1: halve below 2, 2 atanh z with z = (x - 1) / (x + 1) <= 1/3, N terms and a geometric tail bound (lower = partial sum, upper = partial sum + tail);
  ln 2 the same way at z = 1/3. 1/ln x is rounded outward at scale S: integers l <= S / ln x <= u.
  Simpson on each interval between consecutive primes [a, b] with m panels of width w = (b - a) / m. f = 1/ln t has f'''' = 2 (3 L^3 + 11 L^2 + 18 L + 12) / (t^4 L^5) > 0 (L = ln t) and
  f'''' <= 88 / t^4 for t >= e, so  S_upper >= integral >= S_lower - ERR,  ERR = m * w^5 / 2880 * 88 / a^4 (the error of one panel is w^5 / 2880 f''''(xi); a is the left end of the interval).
  m is the least integer with ERR <= delta (default 10^-12). Cumulative sums are rounded outward to multiples of 10^-20.
  D after the jump at the k-th prime >= 7 (k = 1, 2, ...) is L(p_k) - k; D before the jump is that plus 1; D rises between primes and drops by 1 at each prime, so its sup is at a prime
  (before the jump) or at the right end of the domain, and its least value at a prime after the jump.

    python3 tools/prime_curve_certificate.py [limit]      builds the curve and prints the headline brackets
"""
import math
import sys
from fractions import Fraction as Q
from typing import Dict, List, Optional, Sequence, Tuple

T = 10 ** 20          # cumulative sums are kept as integers over T, rounded outward


def _floor(x: Q) -> int:
    return x.numerator // x.denominator


def _ceil(x: Q) -> int:
    return -((-x.numerator) // x.denominator)


def primes_from_5(limit: int) -> List[int]:
    """5 followed by the primes 7 .. <= limit (the anchor and the primes counted by pi(x) - 3)."""
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [5] + [n for n in range(7, limit + 1) if sieve[n]]


class PrimeCurve:
    """Certified brackets of L at every prime up to `limit` and of D anywhere in [5, limit]. Mutation switches (all default off) exist only so the audit can show its checks can fail."""

    def __init__(self, limit: int, delta: Q = Q(1, 10 ** 12), n_terms: int = 18, scale: int = 10 ** 15, weights: Tuple[int, int, int] = (1, 4, 1),
                 err_scale: int = 1, floor_upper: bool = False, drop_tail: bool = False):
        self.limit, self.delta, self.N, self.S, self.weights = limit, delta, n_terms, scale, weights
        self.err_scale, self.floor_upper, self.drop_tail = err_scale, floor_upper, drop_tail
        self.primes = primes_from_5(limit)
        self._ln: Dict[Q, Tuple[Q, Q]] = {}
        self._rec: Dict[Q, Tuple[int, int]] = {}
        self.log2 = self._series(Q(1, 3))
        self.nodes = 0
        self.cum_lo: List[int] = [0]          # cumulative L bounds at primes[k], as integers over T (index 0: the anchor 5, L = 0)
        self.cum_hi: List[int] = [0]
        self.gap_int: List[Tuple[Q, Q]] = [(Q(0), Q(0))]   # bracket of the integral over [primes[k-1], primes[k]]
        for k in range(1, len(self.primes)):
            lo, hi = self.integral(Q(self.primes[k - 1]), Q(self.primes[k]))
            self.gap_int.append((lo, hi))
            self.cum_lo.append(self.cum_lo[-1] + _floor(lo * T))
            self.cum_hi.append(self.cum_hi[-1] + _ceil(hi * T))

    # ---- ln and 1/ln
    def _series(self, z: Q) -> Tuple[Q, Q]:
        total, term = Q(0), z
        for i in range(self.N):
            total += 2 * term / (2 * i + 1)
            term *= z * z
        tail = Q(0) if self.drop_tail else 2 * term / ((2 * self.N + 1) * (1 - z * z))
        return total, total + tail

    def ln_bounds(self, x: Q) -> Tuple[Q, Q]:
        """lo <= ln x <= hi for a rational x >= 1."""
        if x in self._ln:
            return self._ln[x]
        y, k = x, 0
        while y >= 2:
            y /= 2
            k += 1
        a, b = self._series((y - 1) / (y + 1))
        out = (a + k * self.log2[0], b + k * self.log2[1])
        self._ln[x] = out
        return out

    def recip(self, x: Q) -> Tuple[int, int]:
        """Integers l <= S / ln x <= u (outward rounding)."""
        if x in self._rec:
            return self._rec[x]
        lo, hi = self.ln_bounds(x)
        upper = self.S / lo
        out = (_floor(self.S / hi), _floor(upper) if self.floor_upper else _ceil(upper))
        self._rec[x] = out
        return out

    # ---- quadrature
    def panels(self, a: Q, b: Q) -> int:
        """Least m with m * w^5 / 2880 * 88 / a^4 <= delta, w = (b - a) / m (checked exactly)."""
        g = b - a
        m = max(1, math.ceil((float(88 * g ** 5 / (2880 * self.delta * a ** 4))) ** 0.25))
        while m > 1 and self.err(a, g, m - 1) <= self.delta:
            m -= 1
        while self.err(a, g, m) > self.delta:
            m += 1
        return m

    @staticmethod
    def err(a: Q, g: Q, m: int) -> Q:
        return Q(88) * g ** 5 / (2880 * m ** 4 * a ** 4)

    def integral(self, a: Q, b: Q) -> Tuple[Q, Q]:
        """lo <= integral from a to b of dt / ln t <= hi, for rationals 5 <= a < b."""
        g = b - a
        m = self.panels(a, b)
        w_l, w_m, w_r = self.weights
        sum_l = sum_u = 0
        for i in range(2 * m + 1):
            l, u = self.recip(a + g * i / (2 * m))
            wt = w_l if i == 0 else (w_r if i == 2 * m else (w_m if i % 2 else w_l + w_r))
            sum_l += wt * l
            sum_u += wt * u
            self.nodes += 1
        h = g / m / 6 / self.S
        return h * sum_l - self.err_scale * self.err(a, g, m), h * sum_u

    # ---- D
    def L_at_prime(self, k: int) -> Tuple[Q, Q]:
        return Q(self.cum_lo[k], T), Q(self.cum_hi[k], T)

    def D_after(self, k: int) -> Tuple[Q, Q]:
        """Bracket of D(primes[k]) (after the jump at the k-th prime >= 7; k = 0 is the anchor 5, D = 0)."""
        lo, hi = self.L_at_prime(k)
        return lo - k, hi - k

    def D_before(self, k: int) -> Tuple[Q, Q]:
        lo, hi = self.D_after(k)
        return lo + 1, hi + 1

    def D_at(self, x: Q) -> Tuple[Q, Q]:
        """Bracket of D(x) for a rational 5 <= x <= limit (x need not be prime)."""
        k = max(i for i, p in enumerate(self.primes) if p <= x)
        lo, hi = self.L_at_prime(k)
        if x > self.primes[k]:
            a, b = self.integral(Q(self.primes[k]), x)
            lo, hi = lo + a, hi + b
        return lo - k, hi - k

    # ---- gaps
    def classify_gaps(self) -> Dict[str, List[Tuple[int, int]]]:
        """Consecutive primes (p, q) with p >= 7 by the inequalities: g >= ln q (upper bound of ln q) -> increasing; g <= ln p (lower bound) -> decreasing; else unclassified."""
        out = {"increasing": [], "decreasing": [], "unclassified": []}
        for k in range(1, len(self.primes) - 1):
            p, q = self.primes[k], self.primes[k + 1]
            g = q - p
            if g >= self.ln_bounds(Q(q))[1]:
                out["increasing"].append((p, q))
            elif g <= self.ln_bounds(Q(p))[0]:
                out["decreasing"].append((p, q))
            else:
                out["unclassified"].append((p, q))
        return out


if __name__ == "__main__":
    lim = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    c = PrimeCurve(lim)
    best = max(range(1, len(c.primes)), key=lambda k: c.D_before(k)[0])
    lo, hi = c.D_before(best)
    print("limit", lim, "primes >= 7:", len(c.primes) - 1, "nodes", c.nodes, "| sup D before a jump at p =", c.primes[best], "in [%s, %s]" % (float(lo), float(hi)))
