"""tools/ultimate_algorithms.py: the owner's pasted "Ultimate Mathematical Algorithms" module, built so every routine exists and is right.
Each routine is compared with sympy / numpy. The last tests run the same checks on the paste as given (records/pasted_ultimate_algorithms_as_given
_2026_12_09.py) to show the checks can fail: the audit math/theorems/pasted_ultimate_algorithms_grok_audit_2026_12_09.py lists its ten faults."""
import importlib.util
import itertools
import math
import pathlib
import random
import subprocess
import sys
import time
import types

import numpy as np
import pytest
import sympy
from sympy.ntheory.primetest import is_strong_lucas_prp

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("ultimate_algorithms", ROOT / "tools" / "ultimate_algorithms.py")
UA = importlib.util.module_from_spec(_spec)
sys.modules["ultimate_algorithms"] = UA
_spec.loader.exec_module(UA)

M61 = 2 ** 61 - 1
PSP9 = 3825123056546413051            # A014233 a(9) = a(10) = a(11)
PSP12 = 318665857834031151167461      # a(12)
PSP13 = 3317044064679887385961981     # a(13)
SPSP_ROWS = [3215031751, 4759123141, 1122004669633, 2152302898747, 3474749660383, 341550071728321]


def same_roots(got, true, tol=1e-6):
    got, true = list(got), list(true)
    if len(got) != len(true):
        return False
    used = [False] * len(true)
    for g in got:
        for i, t in enumerate(true):
            if not used[i] and abs(g - t) < tol * (1 + abs(t)):
                used[i] = True
                break
        else:
            return False
    return True


@pytest.fixture(scope="module")
def prime():
    return UA.UltimatePrimalityTesting()


@pytest.fixture(scope="module")
def poly():
    return UA.UltimatePolynomialOperations()


@pytest.fixture(scope="module")
def mat():
    return UA.UltimateMatrixOperations()


# ---------------------------------------------------------------- cache and memo
def test_constructors_work():
    for cls in (UA.UltimatePrimalityTesting, UA.UltimatePolynomialOperations, UA.UltimateMatrixOperations, UA.PerformanceMonitor):
        assert cls() is not None
    with pytest.raises(ValueError):
        UA.UltimateCache(max_size=0)


def test_cache_lru_order_and_stats():
    c = UA.UltimateCache(max_size=2, ttl=3600)
    c.put("a", 1)
    c.put("b", 2)
    assert c.get("a") == 1                      # a is now the most recent
    c.put("c", 3)                               # evicts b
    assert c.get("b") is None and c.get("a") == 1 and c.get("c") == 3 and len(c) == 2
    c.put("a", 10)                              # overwrite does not grow the cache and refreshes recency
    c.put("d", 4)                               # evicts c (a was refreshed after c was read)
    assert c.get("c", "gone") == "gone" and c.get("a") == 10
    stats = c.get_stats()
    assert stats["cache_size"] == 2 and stats["hits"] == 4 and stats["misses"] == 2 and stats["hit_rate"] == pytest.approx(4 / 6)
    c.clear()
    assert len(c) == 0 and c.get("a") is None


def test_cache_ttl():
    c = UA.UltimateCache(max_size=4, ttl=0.02)
    c.put("k", 1)
    assert c.get("k") == 1
    time.sleep(0.06)
    assert c.get("k") is None and len(c) == 0


def test_cache_stores_none_values():
    c = UA.UltimateCache()
    c.put("k", None)
    sentinel = object()
    assert c.get("k", sentinel) is None


def test_memoize_lists_dicts_arrays_and_kwargs():
    calls = []

    @UA.ultra_memoize(maxsize=50, ttl=3600)
    def f(x, y=None):
        calls.append((x, y))
        return UA.UltimateResult(len(calls), 0.0, UA.UltimateComplexity.OPTIMAL, "f")

    a = f([1, 2, [3]], y={"k": [1]})
    b = f([1, 2, [3]], y={"k": [1]})
    assert len(calls) == 1 and b.cache_hits == 1 and a.result == b.result == 1
    f(np.arange(5)), f(np.arange(5))
    assert len(calls) == 2
    f(np.arange(5.0))                           # same numbers, other dtype: other key
    assert len(calls) == 3
    f([1, 2, [4]], y={"k": [1]})
    assert len(calls) == 4


def test_memoize_key_does_not_collide_where_hash_does():
    seen = []

    @UA.ultra_memoize(maxsize=50, ttl=3600)
    def g(n):
        seen.append(n)
        return UA.UltimateResult(n, 0.0, UA.UltimateComplexity.OPTIMAL, "g")

    assert hash(M61) == hash(0) and hash(7) == hash(7 + M61)       # Python hashes an int modulo 2^61 - 1
    assert g(0).result == 0 and g(M61).result == M61
    assert g(7).result == 7 and g(7 + M61).result == 7 + M61
    assert g(7.0).result == 7.0 and g(True).result is True and g(7).result == 7
    assert seen == [0, M61, 7, 7 + M61, 7.0, True]                 # each distinct argument computed once, 7 reused


def test_memoize_returns_copies_and_clears_cleanly():
    @UA.ultra_memoize(maxsize=2, ttl=3600)
    def h(n):
        return UA.UltimateResult({"v": [n]}, 0.0, UA.UltimateComplexity.OPTIMAL, "h")

    r = h(1)
    r.result["v"].append(99)                    # a caller edit must not reach the cache
    assert h(1).result == {"v": [1]}
    h(2)
    h.cache_clear()
    h(3), h(4)
    h(5)                                        # eviction after a clear: the paste raised KeyError here
    assert h.cache_info()["cache_size"] == 2


def test_memoized_methods_accept_lists_and_cache_per_instance(poly, mat):
    r1 = poly.ultimate_polynomial_roots([1.0, -3.0, 2.0])
    r2 = poly.ultimate_polynomial_roots([1.0, -3.0, 2.0])
    assert sorted(r1.result) == [1.0, 2.0] and r2.cache_hits is not None and r2.cache_hits > (r1.cache_hits or 0)
    m = mat.ultimate_matrix_decomposition([[1.0, 2.0], [3.0, 4.0]])
    assert m.result is not None and m.algorithm_name == "lu_decomposition"


def test_performance_monitor():
    pm = UA.PerformanceMonitor()
    assert pm.end_monitoring() == {}
    pm.start_monitoring()
    out = pm.end_monitoring()
    assert out["execution_time"] >= 0 and {"memory_delta", "cpu_usage", "peak_memory"} <= set(out)


def test_import_leaves_decimal_precision_alone():
    code = "import decimal, importlib.util, sys; before = decimal.getcontext().prec; " \
           "s = importlib.util.spec_from_file_location('m', %r); m = importlib.util.module_from_spec(s); sys.modules['m'] = m; " \
           "s.loader.exec_module(m); assert decimal.getcontext().prec == before == 28, decimal.getcontext().prec" % str(ROOT / "tools" / "ultimate_algorithms.py")
    assert subprocess.run([sys.executable, "-c", code], capture_output=True, text=True).returncode == 0


# ---------------------------------------------------------------- primality
def test_every_n_below_20000(prime):
    wrong = [n for n in range(-5, 20000) if prime.ultimate_primality_test(n).result != sympy.isprime(n)]
    assert wrong == []


def test_random_n_below_1e18_and_primes(prime):
    rng = random.Random(5)
    for _ in range(300):
        n = rng.randrange(2, 10 ** 18)
        assert prime.ultimate_primality_test(n).result == sympy.isprime(n), n
        q = sympy.nextprime(rng.randrange(10 ** 8, 10 ** 18))
        assert prime.ultimate_primality_test(q).result is True, q


def test_witness_rows_are_ascending_and_each_bound_is_a_composite_passing_its_own_row(prime):
    rows = UA._MR_ROWS
    assert [b for b, _ in rows] == sorted(b for b, _ in rows)
    for bound, ws in rows:
        assert not sympy.isprime(bound)
        assert all(prime._single_miller_rabin(bound, a) for a in ws)        # so the row cannot be exact beyond its bound
    for bound, ws in rows[:2]:                                              # least composite strong pseudoprime to the row, by brute force
        assert not any(not sympy.isprime(n) and all(prime._single_miller_rabin(n, a) for a in ws) for n in range(3, bound, 2))


def test_strong_pseudoprimes_are_composite(prime):
    for n in SPSP_ROWS + [PSP9, PSP12, PSP13, 2047, 1373653, 25326001]:
        assert not sympy.isprime(n)
        assert prime.ultimate_primality_test(n).result is False, n
    # the number the paste called prime: strong pseudoprime to base 2 and above 10^18
    assert prime.ultimate_primality_test(PSP9).algorithm_name == "deterministic_miller_rabin"
    assert prime.ultimate_primality_test(PSP13).algorithm_name == "baillie_psw"


def test_primes_around_the_limits(prime):
    for p in (M61, 2 ** 89 - 1, 2 ** 107 - 1, 2 ** 127 - 1, sympy.prevprime(PSP13), sympy.nextprime(PSP13)):
        assert sympy.isprime(p) and prime.ultimate_primality_test(p).result is True, p
    assert prime.ultimate_primality_test(M61).precision == 1.0
    big = prime.ultimate_primality_test(2 ** 127 - 1)
    assert big.algorithm_name == "baillie_psw" and big.precision is None          # no proof of Baillie-PSW is claimed


def test_baillie_psw_on_random_large_numbers(prime):
    rng = random.Random(1)
    for _ in range(150):
        n = rng.getrandbits(110) | 1
        assert prime._enhanced_baillie_psw(n).result == sympy.isprime(n), n
        p = sympy.nextprime(rng.getrandbits(110))
        assert prime._enhanced_baillie_psw(p).result is True


def test_baillie_psw_on_carmichael_and_square_inputs(prime):
    carmichael = [561, 1105, 1729, 2465, 2821, 6601, 8911, 41041, 825265, 321197185, 5394826801, 232250619601, 9746347772161]
    for n in carmichael + [(10 ** 20 + 39) ** 2, 3 ** 80, (2 ** 61 - 1) ** 2]:
        assert not sympy.isprime(n)
        assert prime._enhanced_baillie_psw(n).result is False, n


def test_low_certainty_branch_above_the_limit(prime):
    f = prime.ultimate_primality_test.__wrapped__
    random.seed(1)
    for n in (PSP13, 3 ** 80, PSP13 * PSP9):
        assert not sympy.isprime(n)
        assert f(prime, n, certainty=0.9).result is False
    r = f(prime, 2 ** 127 - 1, certainty=0.9)
    assert r.result is True and r.algorithm_name == "probabilistic_miller_rabin" and r.iterations == 10
    assert r.precision == pytest.approx(1 - 0.25 ** 10)


def test_input_validation(prime):
    for bad in (7.0, True, "7", None, 7 + 0j):
        with pytest.raises(TypeError):
            prime.ultimate_primality_test(bad)
    assert prime.ultimate_primality_test(np.int64(97)).result is True
    assert prime.ultimate_primality_test(-7).result is False and prime.ultimate_primality_test(1).result is False


def test_jacobi_symbol_matches_sympy(prime):
    rng = random.Random(2)
    for _ in range(3000):
        n = rng.randrange(1, 10 ** 30) | 1
        a = rng.randrange(-10 ** 30, 10 ** 30)
        assert prime._jacobi_symbol(a, n) == sympy.jacobi_symbol(a, n)
    assert prime._jacobi_symbol(3, 4) == 0 and prime._jacobi_symbol(3, -5) == 0 and prime._jacobi_symbol(5, 1) == 1


def test_strong_lucas_test_matches_sympy_on_every_odd_n(prime):
    wrong = [n for n in range(3, 30000, 2) if prime._enhanced_lucas_test(n) != bool(is_strong_lucas_prp(n))]
    assert wrong == []
    assert prime._enhanced_lucas_test(5459) is True and not sympy.isprime(5459)       # a strong Lucas pseudoprime: the test alone is not enough
    assert prime._single_miller_rabin(5459, 2) is False                              # base-2 Miller-Rabin catches it


def test_lucas_sequence_test_arguments(prime):
    assert prime._jacobi_symbol(5, 103) == -1 and prime._lucas_sequence_test(103, 1, -1) is True       # P = 1, Q = -1: D = 5
    assert prime._lucas_sequence_test(103, 1, -1, 104) is True
    with pytest.raises(ValueError):
        prime._lucas_sequence_test(103, 1, -1, 50)                                       # only the index n + 1 is defined
    with pytest.raises(ValueError):
        prime._lucas_sequence_test(101, 1, -1)                                           # Jacobi(5, 101) = 1: not a Selfridge pair for 101


# ---------------------------------------------------------------- polynomials
def test_quadratic_grid(poly):
    for a in (-3, -2, -1, 1, 2, 3):
        for b, c in itertools.product(range(-4, 5), repeat=2):
            r = poly.ultimate_polynomial_roots([float(a), float(b), float(c)])
            assert same_roots(r.result, np.roots([a, b, c])), (a, b, c, r.result)


def test_quadratic_without_cancellation(poly):
    r = poly.ultimate_polynomial_roots([1.0, -1e8, 1.0]).result
    small, big = sorted(r, key=abs)
    assert big == pytest.approx(1e8, rel=1e-14) and small == pytest.approx(1e-8, rel=1e-12)
    r = poly.ultimate_polynomial_roots([1.0, 1e8, 1.0]).result
    assert sorted(r) == pytest.approx(sorted([-1e8, -1e-8]), rel=1e-12)


def test_cubic_grid_all_kinds(poly):
    counts = {"three": 0, "one": 0, "repeated": 0}
    for a in (-3, -2, -1, 1, 2, 3):
        for b, c, d in itertools.product(range(-3, 4), repeat=3):
            disc = 18 * a * b * c * d - 4 * b ** 3 * d + b * b * c * c - 4 * a * c ** 3 - 27 * a * a * d * d
            counts["repeated" if disc == 0 else ("three" if disc > 0 else "one")] += 1
            r = poly.ultimate_polynomial_roots([float(a), float(b), float(c), float(d)], method="cardano")
            assert same_roots(r.result, np.roots([a, b, c, d]), 2e-3), (a, b, c, d, r.result)
            assert r.error_bound < 1e-12, (a, b, c, d, r.error_bound)
    assert counts == {"three": 374, "one": 1614, "repeated": 70}


def test_cubic_with_one_real_root_that_the_paste_got_wrong(poly):
    for coeffs in ([1.0, 0.0, 1.0, 1.0], [-7.0, 6.0, -7.0, -1.0]):
        r = poly.ultimate_polynomial_roots(coeffs, method="cardano").result
        assert same_roots(r, np.roots(coeffs)) and sum(1 for z in r if abs(complex(z).imag) > 1e-9) == 2


def test_cubic_special_forms(poly):
    for coeffs in ([1, 0, 0, 0], [1, 0, 0, -8], [1, -3, 3, -1], [2, 0, 0, 16], [1, 0, -3, 2], [1, 6, 12, 8], [1, 0, 0, 1e-30], [1e-30, 1, 1, 1]):
        r = poly.ultimate_polynomial_roots([float(c) for c in coeffs])
        assert same_roots(r.result, np.roots(coeffs), 1e-4), (coeffs, r.result, np.roots(coeffs))


def test_quartic_grid(poly):
    n = 0
    for a in (-2, -1, 1, 2):
        for b, c, d, e in itertools.product(range(-2, 3), repeat=4):
            r = poly.ultimate_polynomial_roots([float(a), float(b), float(c), float(d), float(e)], method="ferrari")
            assert same_roots(r.result, np.roots([a, b, c, d, e]), 2e-3), (a, b, c, d, e, r.result)
            assert r.error_bound < 1e-12, (a, b, c, d, e, r.error_bound)
            n += 1
    assert n == 2500


def test_quartic_special_forms_and_auto_routing(poly):
    r = poly.ultimate_polynomial_roots([1.0, 0.0, 0.0, 0.0, -1.0])
    assert r.algorithm_name == "polynomial_roots_ferrari" and len(r.result) == 4 and same_roots(r.result, [1, -1, 1j, -1j])
    assert all(abs(z + 1) < 1e-6 for z in poly.ultimate_polynomial_roots([1.0, 4.0, 6.0, 4.0, 1.0]).result)        # (x + 1)^4
    for coeffs in ([1, 0, 2, 0, 1], [1, -10, 35, -50, 24], [1, 0, 0, 0, 16], [3, 0, -12, 0, 9], [1, 0, 0, 5, 0], [1, 2, 3, 4, 5]):
        r = poly.ultimate_polynomial_roots([float(c) for c in coeffs])
        assert same_roots(r.result, np.roots(coeffs), 1e-4), (coeffs, r.result)


def test_degrees_5_to_20_through_the_companion_matrix(poly):
    rng = np.random.default_rng(7)
    for n in range(5, 21):
        for c in ([1.0] + [0.0] * (n - 1) + [-1.0], [1.0] + [0.0] * (n - 2) + [1.0, 1.0], [1.0] + list(rng.normal(size=n))):
            r = poly.ultimate_polynomial_roots(c)
            assert r.algorithm_name == "polynomial_roots_companion_matrix" and len(r.result) == n
            assert same_roots(r.result, np.roots(c), 1e-5), (n, c[:3])
            assert r.error_bound < 1e-9


def test_x5_minus_1_is_five_distinct_fifth_roots_of_unity(poly):
    r = poly.ultimate_polynomial_roots([1.0, 0, 0, 0, 0, -1.0])
    expected = [complex(math.cos(2 * math.pi * k / 5), math.sin(2 * math.pi * k / 5)) for k in range(5)]
    assert same_roots(r.result, expected, 1e-12) and r.numerical_stability > 14 and r.precision == 1e-15


def test_durand_kerner_high_degree_and_complex_coefficients(poly):
    rng = np.random.default_rng(11)
    cases = [[1.0] + list(rng.normal(size=d)) for d in (21, 25, 30, 40)] + [[1.0] + [0.0] * 20 + [-1.0]]
    cases.append([complex(x, y) for x, y in zip([1.0] + list(rng.normal(size=22)), [0.0] + list(rng.normal(size=22)))])
    for c in cases:
        r = poly.ultimate_polynomial_roots(c)
        assert r.algorithm_name == "polynomial_roots_durand_kerner" and len(r.result) == len(c) - 1
        assert same_roots(r.result, np.roots(c), 1e-5), len(c)
        assert r.error_bound < 1e-9
    a, b = poly.ultimate_polynomial_roots(cases[0]).result, poly.ultimate_polynomial_roots(cases[0]).result
    assert a == b                                                                      # seeded: the same input gives the same output


def test_complex_coefficient_cubic_and_quartic(poly):
    for coeffs in ([1, -1j, 2, 1 + 1j], [1j, 1, 0, -2], [1, 1j, 0, 0, 2], [2, 1, 1 - 1j, 0, 1j]):
        r = poly.ultimate_polynomial_roots(coeffs)
        assert same_roots(r.result, np.roots(coeffs), 1e-6), (coeffs, r.result)


def test_leading_and_trailing_zeros_and_degenerate_inputs(poly):
    assert same_roots(poly.ultimate_polynomial_roots([0, 0, 1.0, -3.0, 2.0]).result, [1, 2])
    assert same_roots(poly.ultimate_polynomial_roots([1.0, -3.0, 2.0, 0.0, 0.0]).result, [0, 0, 1, 2])
    assert poly.ultimate_polynomial_roots([5.0]).result == [] and poly.ultimate_polynomial_roots([]).result == []
    z = poly.ultimate_polynomial_roots([0, 0, 0])
    assert z.result == [] and z.error_bound == float("inf")
    assert poly.ultimate_polynomial_roots([2.0, 0.0]).result == [0.0]
    assert same_roots(poly.ultimate_polynomial_roots([0.0, 0.0, 3.0, -6.0]).result, [2.0])
    assert same_roots(poly.ultimate_polynomial_roots([1.0, 0.0, 1.0]).result, [1j, -1j])


def test_repeated_roots(poly):
    r = poly.ultimate_polynomial_roots([1, -3, 3, -1]).result                          # (x - 1)^3
    assert all(abs(z - 1) < 1e-4 for z in r) and len(r) == 3
    r = poly.ultimate_polynomial_roots([1, -9, 24, -20, 0, 0]).result                  # x^2 (x - 2)^2 (x - 5)
    assert same_roots(r, [0, 0, 2, 2, 5], 1e-5)


def test_method_names_and_failures_are_results_not_exceptions(poly):
    r = poly.ultimate_polynomial_roots([1.0, 2.0, 3.0], method="cardano")
    assert r.result == [] and r.algorithm_name == "polynomial_roots_failed" and r.error_bound == float("inf")
    assert poly.ultimate_polynomial_roots([1.0, 2.0, 3.0, 4.0], method="ferrari").result == []
    r = poly.ultimate_polynomial_roots([1.0, -6.0, 11.0, -6.0], method="durand_kerner")
    assert same_roots(r.result, [1, 2, 3]) and r.algorithm_name == "polynomial_roots_durand_kerner"
    r = poly.ultimate_polynomial_roots([1.0, -6.0, 11.0, -6.0], method="nothing_like_this")           # unknown names run the hybrid method
    assert same_roots(r.result, [1, 2, 3]) and r.algorithm_name == "polynomial_roots_nothing_like_this"
    r = poly.ultimate_polynomial_roots([1.0, -6.0, 11.0, -6.0], method="companion_matrix")
    assert same_roots(r.result, [1, 2, 3])
    r = poly.ultimate_polynomial_roots([1.0, -3.0, 2.0], method="analytical")
    assert sorted(r.result) == [1.0, 2.0]
    assert poly.ultimate_polynomial_roots([1.0, 2.0, 3.0, 4.0], method="analytical").result == []


def test_stability_score_orders_exact_near_and_wrong(poly):
    exact = poly._calculate_numerical_stability([1.0, -3.0, 2.0], [1.0, 2.0])
    near = poly._calculate_numerical_stability([1.0, -3.0, 2.0], [1.0 + 1e-12, 2.0])
    wrong = poly._calculate_numerical_stability([1.0, 0, 0, 0, 0, -1.0], [0j] * 5)
    assert exact == 16.0 and 11 < near < 13 and wrong == 0.0 and exact > near > wrong
    assert poly._calculate_numerical_stability([1.0, -3.0, 2.0], []) == 0.0
    assert poly._verify_roots([1.0, -3.0, 2.0], [1.0, 2.0], 1e-12) and not poly._verify_roots([1.0, -3.0, 2.0], [1.0, 3.0], 1e-3)


def test_newton_never_takes_a_worse_root(poly):
    c = [1.0, -3.0, 2.0]
    assert poly._refine_roots(c, [1.5], 1e-15)[0] in (1.0, 2.0) or abs(poly._horner_evaluation(c, poly._refine_roots(c, [1.5], 1e-15)[0])) <= 0.25
    start = [2.0000001, 1.0000001]
    for old, new in zip(start, poly._refine_roots(c, start, 1e-15)):
        assert abs(poly._horner_evaluation(c, new)) <= abs(poly._horner_evaluation(c, old))
    assert poly._horner_derivative(c, 2.0) == 1.0 and poly._horner_derivative([4.0], 3.0) == 0


# ---------------------------------------------------------------- matrices
def test_lu_reconstructs_PAQ(mat):
    rng = np.random.default_rng(3)
    for n in range(1, 10):
        for _ in range(30):
            A = rng.normal(size=(n, n))
            r = mat._ultimate_lu_decomposition(A.tolist())
            L, U = np.array(r.result["L"]), np.array(r.result["U"])
            P, Q = np.array(r.result["P"], dtype=int), np.array(r.result["Q"], dtype=int)
            assert sorted(P) == list(range(n)) and sorted(Q) == list(range(n))
            assert np.allclose(A[np.ix_(P, Q)], L @ U, atol=1e-9)
            assert np.allclose(np.tril(L), L) and np.allclose(np.diag(L), 1) and np.allclose(np.triu(U), U)
            assert r.result["condition_number"] == pytest.approx(np.linalg.cond(A, 1), rel=1e-8)


def test_lu_refuses_every_singular_matrix_including_rank_n_minus_1(mat):
    singular = ([[1.0, 2.0], [2.0, 4.0]], [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0], [7.0, 8.0, 9.0]], [[0.0]], [[0.0, 0.0], [0.0, 0.0]],
                [[1.0, 2.0, 3.0], [2.0, 4.0, 6.0], [1.0, 0.0, 1.0]], [[1.0] * 3] * 3, [[1.0, 0.0], [0.0, 0.0]])
    for A in singular:
        r = mat._ultimate_lu_decomposition(A)
        assert r.result is None and r.error_bound == float("inf"), A
    assert mat._ultimate_lu_decomposition([[5.0]]).result["U"] == [[5.0]]


def test_lu_with_a_badly_scaled_but_regular_matrix(mat):
    A = [[1e-13, 0.0], [0.0, 1e-13]]
    assert mat._ultimate_lu_decomposition(A).result is not None
    A = [[1e8, 1.0], [1.0, 1e-8]]                                                       # determinant 0 + rounding: scaled pivots decide
    r = mat._ultimate_lu_decomposition([[1.0, 1e8], [1.0, 0.0]])
    assert r.result is not None


def test_cholesky(mat):
    rng = np.random.default_rng(5)
    for n in range(1, 9):
        B = rng.normal(size=(n, n))
        A = B @ B.T + n * np.eye(n)
        r = mat._ultimate_cholesky_decomposition(A.tolist())
        L = np.array(r.result["L"])
        assert np.allclose(L @ L.T, A) and np.allclose(np.triu(L, 1), 0) and np.all(np.diag(L) > 0)
    for bad in ([[1.0, 2.0], [2.0, 1.0]], [[1.0, 2.0], [3.0, 4.0]], [[0.0]], [[1.0, 1.0], [1.0, 1.0]], [[-1.0]]):
        r = mat._ultimate_cholesky_decomposition(bad)
        assert r.result is None and r.error_bound == float("inf"), bad
    assert mat._ultimate_cholesky_decomposition([[4.0]]).result["L"] == [[2.0]]


def test_qr_with_column_pivoting(mat):
    rng = np.random.default_rng(6)
    for n in range(1, 9):
        for _ in range(20):
            A = rng.normal(size=(n, n))
            r = mat._ultimate_qr_decomposition(A.tolist())
            Q, R, P = np.array(r.result["Q"]), np.array(r.result["R"]), r.result["P"]
            assert sorted(P) == list(range(n)) and r.result["rank"] == n
            assert np.allclose(A[:, P], Q @ R, atol=1e-10) and np.allclose(Q.T @ Q, np.eye(n), atol=1e-10)
            assert np.allclose(np.tril(R, -1), 0) and np.all(np.diff(np.abs(np.diag(R))) <= 1e-12)
    for A, rank in (([[1.0, 2.0], [3.0, 6.0]], 1), ([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0], [7.0, 8.0, 9.0]], 2), ([[0.0, 0.0], [0.0, 0.0]], 0),
                    ([[1.0] * 4] * 4, 1)):
        r = mat._ultimate_qr_decomposition(A)
        Q, R, P = np.array(r.result["Q"]), np.array(r.result["R"]), r.result["P"]
        assert r.result["rank"] == rank and np.allclose(np.array(A)[:, P], Q @ R, atol=1e-10), A


def test_svd(mat):
    rng = np.random.default_rng(8)
    for n in range(1, 9):
        for _ in range(15):
            A = rng.normal(size=(n, n))
            r = mat._ultimate_svd_decomposition(A.tolist())
            U, S, Vt = np.array(r.result["U"]), np.array(r.result["S"]), np.array(r.result["Vt"])
            assert np.allclose(U @ np.diag(S) @ Vt, A, atol=1e-10)
            assert np.allclose(U.T @ U, np.eye(n), atol=1e-10) and np.allclose(Vt @ Vt.T, np.eye(n), atol=1e-10)
            assert np.allclose(S, np.linalg.svd(A, compute_uv=False), rtol=1e-10, atol=1e-12) and np.all(np.diff(S) <= 0)
            assert r.result["condition_number"] == pytest.approx(np.linalg.cond(A, 2), rel=1e-8)


def test_svd_rank_deficient_and_special(mat):
    for A, rank in (([[1.0] * 3] * 3, 1), ([[1.0, 2.0], [3.0, 6.0]], 1), ([[0.0, 0.0], [0.0, 0.0]], 0), ([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0], [7.0, 8.0, 9.0]], 2),
                    ([[3.0, 0.0], [0.0, -2.0]], 2), ([[2.0]], 1)):
        r = mat._ultimate_svd_decomposition(A)
        U, S, Vt = np.array(r.result["U"]), np.array(r.result["S"]), np.array(r.result["Vt"])
        n = len(A)
        assert r.result["rank"] == rank and np.allclose(U @ np.diag(S) @ Vt, A, atol=1e-10), A
        assert np.allclose(U.T @ U, np.eye(n), atol=1e-9), A
        assert np.allclose(S, np.linalg.svd(np.array(A), compute_uv=False), atol=1e-10)
        if rank < n:
            assert r.result["condition_number"] == float("inf")


def test_condition_number_helpers(mat):
    H = [[1.0 / (i + j + 1) for j in range(6)] for i in range(6)]
    assert mat._estimate_condition_number(H) == pytest.approx(np.linalg.cond(np.array(H), 1), rel=1e-6)
    assert mat._estimate_condition_number([[1.0, 2.0], [2.0, 4.0]]) == float("inf")
    assert mat._estimate_condition_number([[1.0]]) == 1.0
    assert mat._is_symmetric([[1.0, 2.0], [2.0, 1.0]]) and not mat._is_symmetric([[1.0, 2.0], [2.1, 1.0]]) and not mat._is_symmetric([[1.0, 2.0]])
    assert mat._is_positive_definite([[2.0, 1.0], [1.0, 2.0]]) and not mat._is_positive_definite([[1.0, 2.0], [2.0, 1.0]])
    assert not mat._is_positive_definite([[2.0, 1.0], [0.0, 2.0]])


def test_auto_dispatch(mat):
    well = [[4.0, 1.0], [2.0, 3.0]]
    assert mat.ultimate_matrix_decomposition(well).algorithm_name == "lu_decomposition"
    hilbert = [[1.0 / (i + j + 1) for j in range(8)] for i in range(8)]
    assert mat._estimate_condition_number(hilbert) > 1e6 and mat._is_positive_definite(hilbert)
    r = mat.ultimate_matrix_decomposition(hilbert)
    assert r.algorithm_name == "cholesky_decomposition"
    L = np.array(r.result["L"])
    assert np.allclose(L @ L.T, np.array(hilbert), atol=1e-12)
    ill = [[1.0, 2.0], [1.0, 2.0 + 1e-9]]
    r = mat.ultimate_matrix_decomposition(ill)
    assert r.algorithm_name == "qr_householder_decomposition" and r.result["rank"] == 2
    r = mat.ultimate_matrix_decomposition([[1.0, 2.0], [3.0, 6.0]])
    assert r.algorithm_name == "qr_householder_decomposition" and r.result["rank"] == 1
    indefinite_ill = [[1.0, 1.0], [1.0, 1.0 + 1e-9]]                                      # ill-conditioned, symmetric, positive definite
    assert mat.ultimate_matrix_decomposition(indefinite_ill).algorithm_name == "cholesky_decomposition"
    sym_indefinite = [[1e-9, 1.0], [1.0, 1e-9]]
    r = mat.ultimate_matrix_decomposition(sym_indefinite)
    assert r.algorithm_name == "lu_decomposition" and r.result is not None


def test_explicit_methods_and_failure_results(mat):
    A = [[4.0, 1.0], [1.0, 3.0]]
    assert mat.ultimate_matrix_decomposition(A, method="svd").algorithm_name == "svd_decomposition"
    assert mat.ultimate_matrix_decomposition(A, method="qr_householder").algorithm_name == "qr_householder_decomposition"
    assert mat.ultimate_matrix_decomposition(A, method="cholesky").algorithm_name == "cholesky_decomposition"
    assert mat.ultimate_matrix_decomposition(A, method="lu_pivoting").algorithm_name == "lu_decomposition"
    assert mat.ultimate_matrix_decomposition(A, method="ldl").algorithm_name == "lu_decomposition"
    for bad in ([], [[1.0, 2.0]], [[1.0, 2.0], [3.0]], [[1.0, float("nan")], [0.0, 1.0]], [[float("inf"), 0.0], [0.0, 1.0]]):
        r = mat.ultimate_matrix_decomposition(bad)
        assert r.result is None and r.error_bound == float("inf"), bad
    r = mat.ultimate_matrix_decomposition([[1.0, 2.0], [2.0, 4.0]], method="lu_pivoting")
    assert r.result is None and r.algorithm_name == "lu_decomposition"


def test_matrix_results_carry_resource_fields(mat):
    r = mat.ultimate_matrix_decomposition([[2.0, 1.0], [1.0, 2.0]], method="svd")
    assert r.memory_usage is not None and r.cpu_usage is not None and r.computation_time >= 0
    assert r.complexity is UA.UltimateComplexity.CUBIC and 0 < r.numerical_stability <= 1


# ---------------------------------------------------------------- the same checks on the paste as given: they can fail
def _as_given():
    src = (ROOT / "records" / "pasted_ultimate_algorithms_as_given_2026_12_09.py").read_text()
    mod = types.ModuleType("ult_as_given_for_tests")
    sys.modules[mod.__name__] = mod
    import decimal
    prec = decimal.getcontext().prec
    exec(compile(src, mod.__name__, "exec"), mod.__dict__)
    decimal.getcontext().prec = prec
    return mod


def test_the_checks_fail_on_the_paste_as_given():
    g = _as_given()
    with pytest.raises(TypeError):
        g.UltimatePrimalityTesting()
    p = object.__new__(g.UltimatePrimalityTesting)
    p.ultimate_primality_test(0)
    assert p.ultimate_primality_test(M61).result is not True                              # the paste: 2^61 - 1 called composite
    assert p.ultimate_primality_test.__wrapped__(p, PSP9).result is True                  # the paste: composite called prime
    y = object.__new__(g.UltimatePolynomialOperations)
    bad = y.ultimate_polynomial_roots.__wrapped__(y, (-7.0, 6.0, -7.0, -1.0)).result      # one real root and a complex pair
    assert not same_roots(bad, np.roots([-7, 6, -7, -1]))
    assert y.ultimate_polynomial_roots.__wrapped__(y, (1.0, 0, 0, 0, -1.0)).result == []
    assert not same_roots(y.ultimate_polynomial_roots.__wrapped__(y, (1.0, 0, 0, 0, 0, -1.0)).result,
                          [complex(math.cos(2 * math.pi * k / 5), math.sin(2 * math.pi * k / 5)) for k in range(5)], 1e-6)
    x = object.__new__(type("S", (g.UltimateMatrixOperations,), {"_estimate_lu_condition_number": lambda self, L, U: 1.0}))
    assert x._ultimate_lu_decomposition([[1.0, 2.0], [2.0, 4.0]]).result is not None      # the paste accepts a singular matrix


def test_the_built_module_passes_where_the_paste_fails(prime, poly, mat):
    assert prime.ultimate_primality_test(0).result is False and prime.ultimate_primality_test(M61).result is True
    assert prime.ultimate_primality_test(PSP9).result is False
    assert same_roots(poly.ultimate_polynomial_roots([-7.0, 6.0, -7.0, -1.0]).result, np.roots([-7, 6, -7, -1]))
    assert len(poly.ultimate_polynomial_roots([1.0, 0, 0, 0, -1.0]).result) == 4
    assert mat._ultimate_lu_decomposition([[1.0, 2.0], [2.0, 4.0]]).result is None
