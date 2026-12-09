#!/usr/bin/env python3
"""
Ultimate mathematical algorithms -- the owner's pasted module ("ULTIMATE MATHEMATICAL ALGORITHMS ENHANCEMENT", a grok.com link, 2026-12-09),
built so that every routine it names exists and gives the right answer. Same classes, same method names, same result container.

Source and audit: the link's text (cut inside _ultimate_qr_decomposition) is kept unchanged in
records/pasted_ultimate_algorithms_as_given_2026_12_09.py; math/theorems/pasted_ultimate_algorithms_grok_audit_2026_12_09.py lists the ten faults
found in it (constructors, memo key, Lucas placeholder, Cardano, Ferrari, companion matrix, LU last pivot, cache_clear, decimal precision,
stability score). Tests: tests/test_ultimate_algorithms.py.

What is here and how it differs from the paste
  UltimateCache        least-recently-used + time-to-live cache; one OrderedDict (the paste kept three dicts that cache_clear left out of step);
                       .get(key, default), .put, .clear, .get_stats
  ultra_memoize        key = the arguments themselves, frozen (lists, dicts, numpy arrays, sets become tuples; every value carries its type),
                       compared by equality -- the paste used str(hash(...)): lists raised TypeError and 2^61 - 1 shared a key with 0.
                       A cached result is returned as a copy, so a caller that edits it cannot edit the cache.
  UltimatePrimalityTesting
                       n < 3317044064679887385961981 (about 3.3e24): deterministic Miller-Rabin, witness rows from Jaeschke 1993 and OEIS A014233
                       (rows below 25326001 [31,73], [2,7,61], [2,13,23,1662803] and the first 9, 12, 13 primes; each row is exact below its bound);
                       above that: Baillie-PSW with a real strong Lucas test (Selfridge method A) for certainty > 0.999999, random Miller-Rabin
                       otherwise. No Baillie-PSW counterexample is known; none is proven absent, so that result reports precision = None.
  UltimatePolynomialOperations
                       real Cardano (principal cube root paired through u v = -p/3), real Ferrari (resolvent cubic), companion matrix through
                       numpy.linalg.eigvals, Durand-Kerner (seeded, so reproducible), Newton polishing that never accepts a worse root.
                       Roots of real polynomials with an imaginary part below `precision` are returned as floats. numerical_stability is
                       -log10 of the largest relative residual (16 = exact, 0 = residual of the size of the terms); error_bound is that residual.
  UltimateMatrixOperations
                       LU with complete pivoting (all n pivots tested; P A Q = L U), Cholesky, Householder QR with column pivoting
                       (A[:, P] = Q R), one-sided Jacobi SVD, 1-norm condition number. method "ldl" runs the LU routine.
Not in the paste's text and not here: anything the docstring of the paste named without code (GPU, machine-learning, quantum-inspired,
arbitrary-precision features). The module changes no global state (the paste set decimal precision to 100 on import).
"""
import cmath
import copy
import dataclasses
import functools
import math
import operator
import random
import threading
import time
from collections import OrderedDict, defaultdict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple, Union

import numpy as np
import psutil


class UltimateComplexity(Enum):
    """Enhanced complexity analysis with practical performance metrics"""
    OPTIMAL = "O(1) - Optimal"
    LOGARITHMIC = "O(log n) - Excellent"
    LINEAR = "O(n) - Good"
    LINEARITHMIC = "O(n log n) - Acceptable"
    QUADRATIC = "O(n²) - Concerning"
    CUBIC = "O(n³) - Poor"
    EXPONENTIAL = "O(2^n) - Terrible"
    FACTORIAL = "O(n!) - Catastrophic"


@dataclass
class UltimateResult:
    """Result container with metrics. precision: for primality the confidence (1.0 = proven); for roots the tolerance asked for."""
    result: Any
    computation_time: float
    complexity: UltimateComplexity
    algorithm_name: str
    precision: Optional[float] = None
    iterations: Optional[int] = None
    error_bound: Optional[float] = None
    memory_usage: Optional[float] = None
    cpu_usage: Optional[float] = None
    confidence_interval: Optional[Tuple[float, float]] = None
    convergence_rate: Optional[float] = None
    numerical_stability: Optional[float] = None
    cache_hits: Optional[int] = None
    parallel_efficiency: Optional[float] = None


_MISSING = object()


class UltimateCache:
    """Least-recently-used cache with a time-to-live. One OrderedDict holds (value, creation time) in recency order."""

    def __init__(self, max_size: int = 10000, ttl: float = 3600):
        if max_size < 1:
            raise ValueError("max_size must be at least 1")
        self.max_size = max_size
        self.ttl = ttl
        self._store: "OrderedDict[Any, Tuple[Any, float]]" = OrderedDict()
        self.hits = 0
        self.misses = 0
        self.lock = threading.RLock()

    def get(self, key, default=None):
        with self.lock:
            item = self._store.get(key, _MISSING)
            if item is _MISSING:
                self.misses += 1
                return default
            value, created = item
            if time.time() - created > self.ttl:
                del self._store[key]
                self.misses += 1
                return default
            self._store.move_to_end(key)
            self.hits += 1
            return value

    def put(self, key, value):
        with self.lock:
            if key in self._store:
                del self._store[key]
            elif len(self._store) >= self.max_size:
                self._store.popitem(last=False)          # the least recently used
            self._store[key] = (value, time.time())

    def clear(self):
        with self.lock:
            self._store.clear()

    def __len__(self):
        return len(self._store)

    def get_stats(self) -> Dict[str, Any]:
        total = self.hits + self.misses
        return {'hits': self.hits, 'misses': self.misses, 'hit_rate': self.hits / total if total else 0,
                'cache_size': len(self._store)}


class PerformanceMonitor:
    """Wall time, resident-memory change and CPU share of this process between start_monitoring and end_monitoring."""

    def __init__(self):
        self.metrics = defaultdict(list)
        self.start_time = None
        self.process = psutil.Process()

    def start_monitoring(self):
        self.start_time = time.time()
        self.initial_memory = self.process.memory_info().rss / 1024 / 1024   # MB
        self.initial_cpu = self.process.cpu_percent()

    def end_monitoring(self) -> Dict[str, float]:
        if self.start_time is None:
            return {}
        final_memory = self.process.memory_info().rss / 1024 / 1024
        return {'execution_time': time.time() - self.start_time,
                'memory_delta': final_memory - self.initial_memory,
                'cpu_usage': self.process.cpu_percent(),
                'peak_memory': final_memory}


def _freeze(x):
    """A hashable, equality-comparable image of an argument. Every value carries its type name, so 7, 7.0 and True are three keys."""
    if isinstance(x, (list, tuple)):
        return (type(x).__name__, tuple(_freeze(i) for i in x))
    if isinstance(x, dict):
        return ("dict", tuple(sorted(((_freeze(k), _freeze(v)) for k, v in x.items()), key=repr)))
    if isinstance(x, (set, frozenset)):
        return (type(x).__name__, tuple(sorted((_freeze(i) for i in x), key=repr)))
    if isinstance(x, np.ndarray):
        return ("ndarray", x.shape, str(x.dtype), x.tobytes())
    try:
        hash(x)
    except TypeError:
        return ("repr", type(x).__name__, repr(x))
    return (type(x).__name__, x)


def _hand_back(result, hits):
    """A copy of a result with cache_hits set, so the cached object is never edited from outside."""
    out = copy.deepcopy(result)
    if dataclasses.is_dataclass(out) and hasattr(out, 'cache_hits'):
        out.cache_hits = hits
    return out


def ultra_memoize(maxsize: int = 10000, ttl: float = 3600):
    """Memoization with least-recently-used eviction and time-to-live; the key is the frozen argument tuple (no hashing of the arguments)."""
    def decorator(func):
        cache = UltimateCache(maxsize, ttl)

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = _freeze((args, tuple(sorted(kwargs.items()))))
            hit = cache.get(key, _MISSING)
            if hit is not _MISSING:
                return _hand_back(hit, cache.hits)
            result = func(*args, **kwargs)
            cache.put(key, result)
            return _hand_back(result, cache.hits)

        wrapper.cache_info = cache.get_stats
        wrapper.cache_clear = cache.clear
        return wrapper
    return decorator


# ----------------------------------------------------------------------------------------------------------------------------------
# primality
# ----------------------------------------------------------------------------------------------------------------------------------
_FIRST_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
# (bound, witnesses): Miller-Rabin to these bases is exact for every n < bound. Jaeschke 1993 for the rows [31,73], [2,7,61], [2,13,23,1662803];
# the others are the first k primes, bounds = OEIS A014233 (smallest odd composite strong pseudoprime to the first k prime bases).
_MR_ROWS = [
    (2047, [2]),
    (1373653, [2, 3]),
    (9080191, [31, 73]),
    (25326001, [2, 3, 5]),
    (3215031751, [2, 3, 5, 7]),
    (4759123141, [2, 7, 61]),
    (1122004669633, [2, 13, 23, 1662803]),
    (2152302898747, [2, 3, 5, 7, 11]),
    (3474749660383, [2, 3, 5, 7, 11, 13]),
    (341550071728321, [2, 3, 5, 7, 11, 13, 17]),
    (3825123056546413051, [2, 3, 5, 7, 11, 13, 17, 19, 23]),
    (318665857834031151167461, _FIRST_PRIMES[:12]),
    (3317044064679887385961981, _FIRST_PRIMES[:13]),
]
_DETERMINISTIC_LIMIT = _MR_ROWS[-1][0]


class UltimatePrimalityTesting:
    """Primality testing: deterministic below about 3.3e24, Baillie-PSW or random Miller-Rabin above."""

    def __init__(self):
        self.cache = UltimateCache(max_size=50000)
        self.performance_monitor = PerformanceMonitor()

    @ultra_memoize(maxsize=10000, ttl=7200)
    def ultimate_primality_test(self, n: int, certainty: float = 0.999999999) -> UltimateResult:
        """Is n prime? n an integer (bool and float are refused); certainty only matters above the deterministic range."""
        if isinstance(n, bool) or not isinstance(n, (int, np.integer)):
            raise TypeError("n must be an integer, got %s" % type(n).__name__)
        n = int(n)
        monitor = PerformanceMonitor()
        monitor.start_monitoring()

        def finish(value, name, precision, complexity=UltimateComplexity.OPTIMAL, iterations=None):
            m = monitor.end_monitoring()
            return UltimateResult(value, m['execution_time'], complexity, name, precision=precision, iterations=iterations,
                                  memory_usage=m['memory_delta'], cpu_usage=m['cpu_usage'])

        if n < 2:
            return finish(False, "ultimate_primality", 1.0)
        small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
        if n in small_primes:
            return finish(True, "ultimate_primality", 1.0)
        for p in small_primes:
            if n % p == 0:
                return finish(False, "ultimate_primality", 1.0)
        if n < 53 * 53:                                  # no prime factor <= 47 and n < 53^2: n is prime
            return finish(True, "ultimate_primality", 1.0)

        if n < _DETERMINISTIC_LIMIT:
            r = self._deterministic_miller_rabin(n)
            return finish(r.result, r.algorithm_name, r.precision, UltimateComplexity.LOGARITHMIC)
        if certainty > 0.999999:
            r = self._enhanced_baillie_psw(n)
            return finish(r.result, r.algorithm_name, r.precision, UltimateComplexity.LOGARITHMIC)
        k = max(10, int(-math.log2(1 - certainty)))
        r = self._probabilistic_miller_rabin(n, k)
        return finish(r.result, r.algorithm_name, r.precision, UltimateComplexity.LOGARITHMIC, iterations=k)

    def _deterministic_miller_rabin(self, n: int) -> UltimateResult:
        """Exact for 2 <= n < 3317044064679887385961981 (rows of _MR_ROWS)."""
        start = time.time()
        if n >= _DETERMINISTIC_LIMIT:
            raise ValueError("n is beyond the range where the witness rows are exact")
        witnesses = next(w for bound, w in _MR_ROWS if n < bound)
        is_prime = all(self._single_miller_rabin(n, a) for a in witnesses)
        return UltimateResult(is_prime, time.time() - start, UltimateComplexity.LOGARITHMIC, "deterministic_miller_rabin", precision=1.0)

    def _enhanced_baillie_psw(self, n: int) -> UltimateResult:
        """Strong probable prime to base 2, then strong Lucas probable prime (Selfridge method A). No counterexample is known."""
        start = time.time()
        ok = self._single_miller_rabin(n, 2) and self._enhanced_lucas_test(n)
        return UltimateResult(ok, time.time() - start, UltimateComplexity.LOGARITHMIC, "baillie_psw", precision=None)

    def _probabilistic_miller_rabin(self, n: int, k: int) -> UltimateResult:
        """k random bases; a composite passes with probability at most 4^-k."""
        start = time.time()
        rng = random.Random()
        bases = [rng.randint(2, n - 2) for _ in range(k)]
        with ThreadPoolExecutor(max_workers=min(k, 8)) as executor:
            results = list(executor.map(lambda a: self._single_miller_rabin(n, a), bases))
        is_prime = all(results)
        return UltimateResult(is_prime, time.time() - start, UltimateComplexity.LOGARITHMIC, "probabilistic_miller_rabin",
                              precision=1 - 0.25 ** k, iterations=k)

    def _single_miller_rabin(self, n: int, a: int) -> bool:
        """One Miller-Rabin round for odd n > 2: True when n is a strong probable prime to base a."""
        if a % n == 0:
            return True
        r, d = 0, n - 1
        while d % 2 == 0:
            r += 1
            d //= 2
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            return True
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                return True
        return False

    def _enhanced_lucas_test(self, n: int) -> bool:
        """Strong Lucas probable prime test with Selfridge's parameters: D the first of 5, -7, 9, -11, 13, ... with Jacobi(D, n) = -1,
        P = 1, Q = (1 - D) / 4. n odd and > 2."""
        if n < 2 or n % 2 == 0:
            return n == 2
        if math.isqrt(n) ** 2 == n:
            return False
        d = 5
        while True:
            j = self._jacobi_symbol(d, n)
            if j == -1:
                break
            if j == 0 and abs(d) != n:
                return False
            d = -d - 2 if d > 0 else -d + 2
        return self._lucas_sequence_test(n, 1, (1 - d) // 4, n + 1)

    def _jacobi_symbol(self, a: int, n: int) -> int:
        """Jacobi symbol (a / n) for odd n > 0."""
        if n <= 0 or n % 2 == 0:
            return 0
        a %= n
        result = 1
        while a != 0:
            while a % 2 == 0:
                a //= 2
                if n % 8 in (3, 5):
                    result = -result
            a, n = n, a
            if a % 4 == 3 and n % 4 == 3:
                result = -result
            a %= n
        return result if n == 1 else 0

    def _lucas_sequence_test(self, n: int, p: int, q: int, k: Optional[int] = None) -> bool:
        """Strong Lucas test for the sequence with parameters P = p, Q = q at index k = n + 1 (the only index the test is defined for):
        n passes when U_d = 0 or V_(d 2^r) = 0 for some 0 <= r < s, where n + 1 = d 2^s with d odd. Needs Jacobi(p^2 - 4q, n) = -1."""
        if k is None:
            k = n + 1
        if k != n + 1:
            raise ValueError("the strong Lucas test is defined for index n + 1")
        if n % 2 == 0 or n < 3:
            return n == 2
        disc = p * p - 4 * q
        if self._jacobi_symbol(disc, n) != -1:
            raise ValueError("the strong Lucas test needs Jacobi(D, n) = -1")
        if math.gcd(n, abs(q)) > 1:
            return n == abs(q)
        s, d = 0, n + 1
        while d % 2 == 0:
            d //= 2
            s += 1
        u, v, qk = _lucas_uv(n, p, q, d, disc)
        if u == 0 or v == 0:
            return True
        for _ in range(s - 1):
            v = (v * v - 2 * qk) % n
            qk = (qk * qk) % n
            if v == 0:
                return True
        return False


def _half_mod(x: int, n: int) -> int:
    x %= n
    return x // 2 if x % 2 == 0 else (x + n) // 2


def _lucas_uv(n: int, p: int, q: int, k: int, disc: int):
    """(U_k, V_k, Q^k) mod n for the Lucas sequences with parameters p, q; n odd; k >= 1 (binary doubling)."""
    u, v, qk = 1, p % n, q % n
    for bit in bin(k)[3:]:
        u, v = (u * v) % n, (v * v - 2 * qk) % n
        qk = (qk * qk) % n
        if bit == '1':
            u, v = _half_mod(p * u + v, n), _half_mod(disc * u + p * v, n)
            qk = (qk * q) % n
    return u, v, qk


# ----------------------------------------------------------------------------------------------------------------------------------
# polynomials
# ----------------------------------------------------------------------------------------------------------------------------------
def _horner(coeffs, x):
    result = coeffs[0]
    for c in coeffs[1:]:
        result = result * x + c
    return result


def _horner_pair(coeffs, x):
    """(p(x), p'(x)) in one pass."""
    p = coeffs[0]
    dp = 0
    for c in coeffs[1:]:
        dp = dp * x + p
        p = p * x + c
    return p, dp


def _relative_residual(coeffs, x):
    """|p(x)| over sum |c_i| |x|^(n - i): a backward-error measure that is 1 when x = 0 is tried for x^5 - 1."""
    n = len(coeffs) - 1
    scale = sum(abs(c) * abs(x) ** (n - i) for i, c in enumerate(coeffs))
    return abs(_horner(coeffs, x)) / scale if scale else 0.0


class UltimatePolynomialOperations:
    """Roots of polynomials. coefficients[0] is the leading coefficient."""

    def __init__(self):
        self.cache = UltimateCache(max_size=5000)

    @ultra_memoize(maxsize=1000, ttl=3600)
    def ultimate_polynomial_roots(self, coefficients: List[Union[float, complex]],
                                  method: str = "auto", precision: float = 1e-15) -> UltimateResult:
        """All roots with multiplicity. Leading zeros are dropped. method "auto" also extracts the zero roots (trailing zeros) and picks the
        method by the degree left; a named analytical / cardano / ferrari needs exactly that degree (else a failed result) and handles zero
        coefficients itself; every other name runs the hybrid, with trailing zeros extracted. The zero polynomial and the nonzero
        constants return []; the zero polynomial reports error_bound = inf. If Cardano, Ferrari or Durand-Kerner leaves a relative residual
        above 1e-9 (a badly scaled polynomial, no convergence) the companion matrix is tried and the better answer is kept."""
        monitor = PerformanceMonitor()
        monitor.start_monitoring()

        def finish(roots, name, **kw):
            m = monitor.end_monitoring()
            return UltimateResult(roots, m['execution_time'], kw.pop("complexity", UltimateComplexity.QUADRATIC), name,
                                  memory_usage=m['memory_delta'], **kw)

        def failed():
            return finish([], "polynomial_roots_failed", complexity=UltimateComplexity.EXPONENTIAL, error_bound=float('inf'))

        full = list(coefficients)
        while full and full[0] == 0:
            full.pop(0)
        if len(full) <= 1:
            return finish([], "polynomial_roots", complexity=UltimateComplexity.OPTIMAL, error_bound=float('inf') if not full else 0.0)
        full_degree = len(full) - 1

        named = {"analytical": (1, 2), "cardano": (3,), "ferrari": (4,)}
        if method in named:
            if full_degree not in named[method]:
                return failed()
            core, zero_roots = full, 0
        else:
            core, zero_roots = list(full), 0
            while core[-1] == 0:
                core.pop()
                zero_roots += 1
        degree = len(core) - 1
        if method == "auto":
            if degree <= 2:
                method = "analytical"
            elif degree == 3:
                method = "cardano"
            elif degree == 4:
                method = "ferrari"
            elif degree <= 20:
                method = "companion_matrix"
            else:
                method = "durand_kerner"
        real_coeffs = all(not isinstance(c, complex) or c.imag == 0 for c in core)

        def solve(name):
            if degree == 0:
                return []
            if name == "analytical":
                roots = self._analytical_roots(core)
            elif name == "cardano":
                roots = self._cardano_cubic(core)
            elif name == "ferrari":
                roots = self._ferrari_quartic(core)
            elif name == "companion_matrix":
                roots = self._companion_matrix_method(core)
            elif name == "durand_kerner":
                roots = self._enhanced_durand_kerner(core, precision)
            else:
                roots = self._adaptive_hybrid_method(core, precision)
            if len(roots) != degree:
                raise ArithmeticError("method %s returned %d roots for degree %d" % (name, len(roots), degree))
            roots = self._refine_roots(core, roots, precision)
            if real_coeffs:
                roots = [complex(z).real if abs(complex(z).imag) < precision else z for z in roots]
            return roots

        def residual(roots):
            return max((_relative_residual(core, z) for z in roots), default=0.0)

        try:
            best, used = solve(method), method
        except (ArithmeticError, ValueError, np.linalg.LinAlgError):
            best, used = None, method
        if method in ("cardano", "ferrari", "durand_kerner") and (best is None or residual(best) > 1e-9):
            try:
                alt = solve("companion_matrix")
                if best is None or residual(alt) < residual(best):
                    best, used = alt, method + "_companion_fallback"
            except (ArithmeticError, ValueError, np.linalg.LinAlgError):
                pass
        if best is None:
            return failed()
        worst = residual(best)
        roots = best + [0.0] * zero_roots
        return finish(roots, f"polynomial_roots_{used}", precision=precision, error_bound=worst,
                      numerical_stability=self._calculate_numerical_stability(full, roots))

    def _analytical_roots(self, coeffs) -> List[complex]:
        """Degree 1 and 2; the quadratic uses the cancellation-free form q = -(b + sgn(b) sqrt(D)) / 2, roots q / a and c / q."""
        if len(coeffs) == 2:
            return [-coeffs[1] / coeffs[0]]
        if len(coeffs) == 3:
            a, b, c = coeffs
            if a == 0:
                return self._analytical_roots([b, c]) if b != 0 else []
            sq = cmath.sqrt(b * b - 4 * a * c)
            # pick the sign that adds magnitudes: |b + s sq| as large as possible
            s = 1 if abs(b + sq) >= abs(b - sq) else -1
            qv = -(b + s * sq) / 2
            if qv == 0:                      # b = 0 and D = 0: double root at 0
                return [0.0, 0.0]
            return [qv / a, c / qv]
        return []

    def _cardano_cubic(self, coeffs) -> List[complex]:
        """Cardano for a x^3 + b x^2 + c x + d: depressed y^3 + p y + q, y = u + v with u^3 = -q/2 + s, s^2 = (q/2)^2 + (p/3)^3,
        u the principal cube root of the larger of -q/2 +- s, v = -p / (3u); the roots are w^k u + w^-k v, w = exp(2 pi i / 3)."""
        if len(coeffs) != 4:
            return []
        a, b, c, d = coeffs
        if a == 0:
            return self._analytical_roots([b, c, d])
        b, c, d = b / a, c / a, d / a
        p = c - b * b / 3
        q = (2 * b ** 3 - 9 * b * c + 27 * d) / 27
        s = cmath.sqrt((q / 2) ** 2 + (p / 3) ** 3)
        w1, w2 = -q / 2 + s, -q / 2 - s
        w = complex(w1 if abs(w1) >= abs(w2) else w2)
        if w == 0:                                     # p = q = 0: y^3 = 0
            ys = [0j, 0j, 0j]
        else:
            u = w ** (1 / 3)
            v = -p / (3 * u)
            om = complex(-0.5, math.sqrt(3) / 2)
            ys = [u + v, om * u + om.conjugate() * v, om.conjugate() * u + om * v]
        return [y - b / 3 for y in ys]

    def _ferrari_quartic(self, coeffs) -> List[complex]:
        """Ferrari for a x^4 + ...: depressed y^4 + p y^2 + q y + r (x = y - b/4); q = 0 gives the biquadratic; otherwise a root m of the
        resolvent cubic 8 m^3 + 8 p m^2 + (2 p^2 - 8 r) m - q^2 = 0 (the one of largest modulus, never 0) splits it into the quadratics
        y^2 -+ s y + (p/2 + m +- q / (2 s)) = 0 with s = sqrt(2 m)."""
        if len(coeffs) != 5:
            return []
        a, b, c, d, e = coeffs
        if a == 0:
            return self._cardano_cubic([b, c, d, e])
        b, c, d, e = b / a, c / a, d / a, e / a
        p = c - 3 * b * b / 8
        q = d - b * c / 2 + b ** 3 / 8
        r = e - b * d / 4 + b * b * c / 16 - 3 * b ** 4 / 256
        scale = max(abs(p), abs(r) ** 0.5, 1e-300)
        if abs(q) <= 1e-14 * scale ** 3:
            sq = cmath.sqrt(p * p - 4 * r)
            ys = []
            for z in ((-p + sq) / 2, (-p - sq) / 2):
                t = cmath.sqrt(z)
                ys += [t, -t]
        else:
            ms = self._cardano_cubic([8, 8 * p, 2 * p * p - 8 * r, -q * q])
            m = max(ms, key=abs)
            s = cmath.sqrt(2 * m)
            ys = []
            for sign in (1, -1):
                bq, cq = -sign * s, p / 2 + m + sign * q / (2 * s)
                disc = cmath.sqrt(bq * bq - 4 * cq)
                ys += [(-bq + disc) / 2, (-bq - disc) / 2]
        return [y - b / 4 for y in ys]

    def _companion_matrix_method(self, coeffs) -> List[complex]:
        """Eigenvalues of the companion matrix in first-row form (numpy.roots' layout, which keeps small roots when the leading coefficient is tiny)."""
        n = len(coeffs) - 1
        if n <= 0:
            return []
        companion = [[0.0 + 0j] * n for _ in range(n)]          # first-row form: row 0 = -a_i / a_0, ones on the subdiagonal
        for i in range(n):
            companion[0][i] = -coeffs[i + 1] / coeffs[0]
        for i in range(1, n):
            companion[i][i - 1] = 1.0 + 0j
        return self._qr_eigenvalues_complex(companion)

    def _enhanced_durand_kerner(self, coeffs, precision: float) -> List[complex]:
        """Durand-Kerner (updates in place), seeded, up to 1000 sweeps; raises ArithmeticError if it does not converge."""
        n = len(coeffs) - 1
        if n <= 0:
            return []
        monic = [c / coeffs[0] for c in coeffs]
        rng = random.Random(0)
        roots = []
        radius0 = 1 + abs(monic[-1]) ** (1 / n)
        for k in range(n):
            angle = 2 * math.pi * k / n + math.pi / n
            radius = radius0 * (1 + 0.1 * (rng.random() - 0.5))
            roots.append(complex(radius * math.cos(angle), radius * math.sin(angle)))
        converged = False
        for _ in range(1000):
            max_correction = 0.0
            for i in range(n):
                denom = 1.0 + 0j
                for j in range(n):
                    if j != i:
                        denom *= roots[i] - roots[j]
                if abs(denom) < 1e-300:
                    roots[i] += complex(1e-10 * rng.random(), 1e-10 * rng.random())
                    max_correction = max(max_correction, 1.0)
                    continue
                correction = _horner(monic, roots[i]) / denom
                roots[i] -= correction
                max_correction = max(max_correction, abs(correction) / max(1.0, abs(roots[i])))
            if max_correction < precision:
                converged = True
                break
        if not converged and not self._verify_roots(monic, roots, 1e-9):
            raise ArithmeticError("Durand-Kerner did not converge")
        return [complex(z.real, 0) if abs(z.imag) < precision else z for z in roots]

    def _adaptive_hybrid_method(self, coeffs, precision: float) -> List[complex]:
        """Durand-Kerner first, then the companion matrix if it did not converge or does not verify."""
        try:
            roots = self._enhanced_durand_kerner(coeffs, precision)
            if self._verify_roots(coeffs, roots, 1e-9):
                return roots
        except ArithmeticError:
            pass
        return self._companion_matrix_method(coeffs)

    def _horner_evaluation(self, coeffs, x):
        return _horner(coeffs, x)

    def _refine_roots(self, coeffs, roots, precision: float):
        """Newton steps (at most 10 per root); a step is taken only when it lowers |p|."""
        refined = []
        for root in roots:
            for _ in range(10):
                p, dp = _horner_pair(coeffs, root)
                if dp == 0 or p == 0:
                    break
                new = root - p / dp
                if abs(_horner(coeffs, new)) >= abs(p):
                    break
                step = abs(new - root)
                root = new
                if step < precision * max(1.0, abs(root)):
                    break
            refined.append(root)
        return refined

    def _horner_derivative(self, coeffs, x):
        return _horner_pair(coeffs, x)[1]

    def _verify_roots(self, coeffs, roots, tolerance: float) -> bool:
        """True when every root has relative residual <= tolerance."""
        return all(_relative_residual(coeffs, z) <= tolerance for z in roots)

    def _calculate_numerical_stability(self, coeffs, roots) -> float:
        """-log10 of the largest relative residual, between 0 (residual of the size of the terms) and 16 (exact to double precision)."""
        if not roots:
            return 0.0
        worst = max(_relative_residual(coeffs, z) for z in roots)
        if worst <= 1e-16:
            return 16.0
        return max(0.0, min(16.0, -math.log10(worst)))

    def _qr_eigenvalues_complex(self, matrix) -> List[complex]:
        """Eigenvalues of a square matrix (numpy.linalg.eigvals: Hessenberg reduction and shifted QR)."""
        return [complex(z) for z in np.linalg.eigvals(np.array(matrix, dtype=complex))]


# ----------------------------------------------------------------------------------------------------------------------------------
# matrices
# ----------------------------------------------------------------------------------------------------------------------------------
class UltimateMatrixOperations:
    """Decompositions of square matrices given as lists of rows."""

    def __init__(self):
        self.cache = UltimateCache(max_size=1000)

    @ultra_memoize(maxsize=500, ttl=1800)
    def ultimate_matrix_decomposition(self, matrix: List[List[float]], method: str = "auto") -> UltimateResult:
        """method: auto, lu_pivoting, cholesky, qr_householder, svd (anything else, including ldl, runs LU). A matrix that is not square,
        has ragged rows or non-finite entries, or that the chosen routine refuses (singular for LU, not positive definite for Cholesky)
        returns result None with error_bound inf."""
        monitor = PerformanceMonitor()
        monitor.start_monitoring()

        def failed(name):
            m = monitor.end_monitoring()
            return UltimateResult(None, m['execution_time'], UltimateComplexity.OPTIMAL, name, error_bound=float('inf'),
                                  memory_usage=m['memory_delta'])

        n = len(matrix)
        if n == 0 or any(len(row) != n for row in matrix):
            return failed("matrix_decomposition")
        if not np.all(np.isfinite(np.array(matrix, dtype=float))):
            return failed("matrix_decomposition")
        if method == "auto":
            cond = self._estimate_condition_number(matrix)
            if cond < 1e6:
                method = "lu_pivoting"
            elif self._is_symmetric(matrix):
                method = "cholesky" if self._is_positive_definite(matrix) else "ldl"
            else:
                method = "qr_householder"
        if method == "cholesky":
            result = self._ultimate_cholesky_decomposition(matrix)
        elif method == "qr_householder":
            result = self._ultimate_qr_decomposition(matrix)
        elif method == "svd":
            result = self._ultimate_svd_decomposition(matrix)
        else:
            result = self._ultimate_lu_decomposition(matrix)
        m = monitor.end_monitoring()
        result.memory_usage = m['memory_delta']
        result.cpu_usage = m['cpu_usage']
        return result

    def _ultimate_lu_decomposition(self, matrix) -> UltimateResult:
        """LU with complete pivoting on row-scaled entries: A[P[i]][Q[j]] = (L U)[i][j]. All n pivots are tested; a scaled pivot below
        1e-12 returns result None (singular)."""
        start = time.time()
        n = len(matrix)
        A = [list(map(float, row)) for row in matrix]
        P = list(range(n))
        Q = list(range(n))
        row_scale = [max(abs(A[i][j]) for j in range(n)) for i in range(n)]
        for k in range(n):
            max_val = 0.0
            pivot_row, pivot_col = k, k
            for i in range(k, n):
                for j in range(k, n):
                    scaled = abs(A[i][j]) / max(row_scale[i], 1e-15)
                    if scaled > max_val:
                        max_val, pivot_row, pivot_col = scaled, i, j
            if max_val < 1e-12:
                return UltimateResult(None, time.time() - start, UltimateComplexity.CUBIC, "lu_decomposition", error_bound=float('inf'))
            if pivot_row != k:
                A[k], A[pivot_row] = A[pivot_row], A[k]
                P[k], P[pivot_row] = P[pivot_row], P[k]
                row_scale[k], row_scale[pivot_row] = row_scale[pivot_row], row_scale[k]
            if pivot_col != k:
                for i in range(n):
                    A[i][k], A[i][pivot_col] = A[i][pivot_col], A[i][k]
                Q[k], Q[pivot_col] = Q[pivot_col], Q[k]
            for i in range(k + 1, n):
                factor = A[i][k] / A[k][k]
                A[i][k] = factor
                for j in range(k + 1, n):
                    A[i][j] -= factor * A[k][j]
        L = [[1.0 if i == j else (A[i][j] if i > j else 0.0) for j in range(n)] for i in range(n)]
        U = [[A[i][j] if i <= j else 0.0 for j in range(n)] for i in range(n)]
        cond = self._estimate_lu_condition_number(L, U)
        return UltimateResult({'L': L, 'U': U, 'P': P, 'Q': Q, 'condition_number': cond}, time.time() - start,
                              UltimateComplexity.CUBIC, "lu_decomposition", numerical_stability=1.0 / max(cond, 1.0))

    def _ultimate_cholesky_decomposition(self, matrix) -> UltimateResult:
        """A = L L^T for symmetric positive definite A (Cholesky-Banachiewicz); result None when A is not symmetric or not positive definite."""
        start = time.time()
        n = len(matrix)
        if not self._is_symmetric(matrix):
            return UltimateResult(None, time.time() - start, UltimateComplexity.CUBIC, "cholesky_decomposition", error_bound=float('inf'))
        A = [list(map(float, row)) for row in matrix]
        scale = max(abs(x) for row in A for x in row)
        L = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1):
                s = A[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
                if i == j:
                    if s <= 1e-14 * max(scale, 1e-300):
                        return UltimateResult(None, time.time() - start, UltimateComplexity.CUBIC, "cholesky_decomposition",
                                              error_bound=float('inf'))
                    L[i][j] = math.sqrt(s)
                else:
                    L[i][j] = s / L[j][j]
        cond = self._estimate_condition_number(matrix)
        return UltimateResult({'L': L, 'condition_number': cond}, time.time() - start, UltimateComplexity.CUBIC,
                              "cholesky_decomposition", numerical_stability=1.0 / max(cond, 1.0))

    def _ultimate_qr_decomposition(self, matrix) -> UltimateResult:
        """Householder QR with column pivoting: A[:, P] = Q R, Q orthogonal, R upper triangular with |R[0][0]| >= |R[1][1]| >= ...;
        'rank' counts the diagonal entries above n eps |R[0][0]|."""
        start = time.time()
        R = np.array(matrix, dtype=float)
        n = R.shape[0]
        Qm = np.eye(n)
        perm = list(range(n))
        for k in range(n):
            norms = np.linalg.norm(R[k:, k:], axis=0)
            j = k + int(np.argmax(norms))
            if j != k:                                                   # swap columns
                R[:, [k, j]] = R[:, [j, k]]
                perm[k], perm[j] = perm[j], perm[k]
            x = R[k:, k].copy()
            normx = np.linalg.norm(x)
            if normx == 0.0:
                continue
            v = x
            v[0] += (1.0 if x[0] >= 0 else -1.0) * normx
            v /= np.linalg.norm(v)
            R[k:, k:] -= 2.0 * np.outer(v, v @ R[k:, k:])
            Qm[:, k:] -= 2.0 * np.outer(Qm[:, k:] @ v, v)
            R[k + 1:, k] = 0.0
        diag = np.abs(np.diag(R))
        rank = int(np.sum(diag > n * np.finfo(float).eps * (diag[0] if n else 0.0)))
        cond = self._estimate_condition_number(matrix)
        return UltimateResult({'Q': Qm.tolist(), 'R': R.tolist(), 'P': perm, 'rank': rank, 'condition_number': cond},
                              time.time() - start, UltimateComplexity.CUBIC, "qr_householder_decomposition",
                              numerical_stability=1.0 / max(cond, 1.0) if math.isfinite(cond) else 0.0)

    def _ultimate_svd_decomposition(self, matrix) -> UltimateResult:
        """A = U diag(S) Vt by one-sided Jacobi (Hestenes): S descending, U and V orthogonal (U completed when A is rank deficient)."""
        start = time.time()
        A = np.array(matrix, dtype=float)
        n = A.shape[0]
        U = A.copy()
        V = np.eye(n)
        eps = np.finfo(float).eps
        for _ in range(60):
            rotated = False
            for i in range(n - 1):
                for j in range(i + 1, n):
                    alpha = U[:, i] @ U[:, i]
                    beta = U[:, j] @ U[:, j]
                    gamma = U[:, i] @ U[:, j]
                    if gamma == 0.0 or abs(gamma) <= eps * math.sqrt(alpha * beta):
                        continue
                    rotated = True
                    zeta = (beta - alpha) / (2.0 * gamma)
                    t = (1.0 if zeta >= 0 else -1.0) / (abs(zeta) + math.sqrt(1.0 + zeta * zeta))
                    c = 1.0 / math.sqrt(1.0 + t * t)
                    s = c * t
                    ui, uj = U[:, i].copy(), U[:, j].copy()
                    U[:, i], U[:, j] = c * ui - s * uj, s * ui + c * uj
                    vi, vj = V[:, i].copy(), V[:, j].copy()
                    V[:, i], V[:, j] = c * vi - s * vj, s * vi + c * vj
            if not rotated:
                break
        S = np.linalg.norm(U, axis=0)
        order = np.argsort(-S, kind="stable")
        S, U, V = S[order], U[:, order], V[:, order]
        tol = n * eps * (S[0] if n else 0.0)
        rank = int(np.sum(S > tol))
        for k in range(n):
            if S[k] > tol:
                U[:, k] /= S[k]
            else:
                S[k] = 0.0
                U[:, k] = 0.0
        # complete U to an orthonormal basis for the zero singular values
        for k in range(rank, n):
            for e in range(n):
                cand = np.zeros(n)
                cand[e] = 1.0
                cand -= U[:, :k] @ (U[:, :k].T @ cand)
                cand -= U[:, :k] @ (U[:, :k].T @ cand)
                nrm = np.linalg.norm(cand)
                if nrm > 1e-8:
                    U[:, k] = cand / nrm
                    break
        cond = float(S[0] / S[-1]) if S[-1] > 0 else float('inf')
        return UltimateResult({'U': U.tolist(), 'S': S.tolist(), 'Vt': V.T.tolist(), 'rank': rank, 'condition_number': cond},
                              time.time() - start, UltimateComplexity.CUBIC, "svd_decomposition",
                              numerical_stability=1.0 / max(cond, 1.0) if math.isfinite(cond) else 0.0)

    def _estimate_condition_number(self, matrix) -> float:
        """1-norm condition number of the matrix (inf if singular or not finite)."""
        A = np.array(matrix, dtype=float)
        try:
            c = float(np.linalg.cond(A, 1))
        except np.linalg.LinAlgError:
            return float('inf')
        return c if math.isfinite(c) else float('inf')

    def _estimate_lu_condition_number(self, L, U) -> float:
        """1-norm condition number of L U = P A Q, which equals that of A (permutations do not change the 1-norm of the matrix or its inverse)."""
        return self._estimate_condition_number(np.array(L) @ np.array(U))

    def _is_symmetric(self, matrix, tol: float = 1e-12) -> bool:
        A = np.array(matrix, dtype=float)
        if A.ndim != 2 or A.shape[0] != A.shape[1]:
            return False
        return bool(np.max(np.abs(A - A.T)) <= tol * max(1.0, float(np.max(np.abs(A)))))

    def _is_positive_definite(self, matrix) -> bool:
        if not self._is_symmetric(matrix):
            return False
        try:
            np.linalg.cholesky(np.array(matrix, dtype=float))
        except np.linalg.LinAlgError:
            return False
        return True


if __name__ == "__main__":
    prime = UltimatePrimalityTesting()
    poly = UltimatePolynomialOperations()
    mat = UltimateMatrixOperations()
    print("2^61 - 1 prime:", prime.ultimate_primality_test(2 ** 61 - 1).result)
    print("x^5 - 1 roots:", [complex(round(z.real, 6), round(z.imag, 6)) for z in poly.ultimate_polynomial_roots([1, 0, 0, 0, 0, -1]).result])
    print("LU of [[1,2],[3,4]]:", mat.ultimate_matrix_decomposition([[1.0, 2.0], [3.0, 4.0]]).algorithm_name)
