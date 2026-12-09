# CLASS: AUDIT
"""
Audit of the Python code in a pasted grok.com link (owner's message, 2026-12-09; the message is the link and nothing else, so there are no
owner math lines to quote and no owner numbers to run through gf37-audit). The link's q= parameter, percent-decoded, is the module
"ULTIMATE MATHEMATICAL ALGORITHMS ENHANCEMENT": UltimateCache, PerformanceMonitor, ultra_memoize, UltimatePrimalityTesting,
UltimatePolynomialOperations, UltimateMatrixOperations. The link ends inside _ultimate_qr_decomposition, so QR, SVD, Cholesky and the
condition-number helpers are not in it. The decoded text is kept unchanged in records/pasted_ultimate_algorithms_as_given_2026_12_09.py and
this file runs that file's own code.

Prior art in the repo: math/theorems/mr_witness_audit_2026_10_02.py (the Miller-Rabin witness bounds and psi_12 = 318665857834031151167461
= 399165290221 x 798330580441, the composite that passes witnesses 2..37) and math/theorems/pasted_egor_v6_pocklington_certification_built_2026_12_07.py
(certified primality). What stands as this file's own: the paste's code run end to end, each fault shown with the number that shows it, and a
repaired copy (the as-given text with one-line replacements) that passes every check the as-given text fails.

RIGHT (re-run, agrees with sympy / numpy):
  * the deterministic Miller-Rabin branch (n < 10^18): the 11-row witness table agrees with sympy.isprime on every n in 2..19999, on 600 random
    n < 10^18 and on the six strong pseudoprimes that mark the thresholds; each threshold is itself a composite strong pseudoprime to every
    witness in its row; 2047 and 1373653 are the least composite strong pseudoprimes to their rows (all n below them checked);
  * _jacobi_symbol equals sympy.jacobi_symbol on 5000 random (a, n);
  * the quadratic path, the cubic path when the cubic has three real roots (374 of 374), Durand-Kerner at degree 21, 25, 30 and x^21 - 1;
  * _ultimate_lu_decomposition gives P A Q = L U on 280 random matrices (n = 2..8), once the missing condition-number helper is supplied;
  * UltimateCache: TTL expiry and least-recently-used eviction.

FAULTS THAT CHANGE A RESULT (each is run on the as-given text; each is fixed by the replacement shown, and the fixed text is run again):
  F1 constructors: UltimateCache.__init__(max_size, ttl) is called as UltimateCache(maxsize=...) in UltimatePrimalityTesting,
     UltimatePolynomialOperations, UltimateMatrixOperations: all three raise TypeError, so none can be created.
  F2 memo key str(hash((args, kwargs))): (a) a list argument is unhashable, so every call of ultimate_polynomial_roots and
     ultimate_matrix_decomposition with a list (their documented type) raises TypeError; (b) hash(int) = n mod (2^61 - 1), so 2^61 - 1 shares
     a key with 0: after n = 0, the prime 2^61 - 1 is returned False from the cache (and 7 shares a key with 7 + 2^61 - 1).
  F3 the Lucas step is a placeholder that returns True, so for n >= 10^18 with the default certainty ("Baillie-PSW") the test is Miller-Rabin
     base 2 alone: 3825123056546413051 = 149491 x 747451 x 34233211 and psi_12 = 318665857834031151167461 are returned prime. With a
     LOWER certainty (0.9, the random Miller-Rabin branch) both are rejected 30 of 30 times, so asking for less certainty gives the right answer.
     The table row for 3825123056546413051 is unreachable: the gate is n < 10^18.
  F4 ultimate_polynomial_roots: degree 3 (Cardano) is wrong for 412 of the 1614 grid cubics that have one real root and a complex pair (the
     principal complex cube root of a negative real is used for v, so the starting points are not roots and Newton then collapses two of them onto
     one root); degree 4 (Ferrari) returns [] (stub); degrees 5..20 (companion matrix) return the diagonal of the matrix (stub), so x^5 - 1 gives
     five zeros; the same 32 test polynomials (x^n - 1 and x^n + x + 1, n = 5..20) are all wrong.
  F5 _ultimate_lu_decomposition loops k in range(n - 1), so the last pivot is never tested: a matrix of rank n - 1 returns L and U with a zero
     on the diagonal of U instead of the singular result (4 of 4 such matrices accepted; the rank n - 2 matrix is caught).
  F6 ultra_memoize's cache_clear clears the dict but not access_times / creation_times, so the next eviction raises KeyError.
  F7 importing the module runs getcontext().prec = 100: the decimal precision of the importing process goes from 28 to 100.
  F8 numerical_stability: exact roots and the five zeros for x^5 - 1 (residual 1) both score 1.0, while roots off by 1e-12 score about 13;
     precision in the result is the requested tolerance (1e-15), not the achieved one.

NOT SETTLED BY THE LINK: _estimate_condition_number, _estimate_lu_condition_number, _is_symmetric, _is_positive_definite,
_ultimate_cholesky_decomposition, _ultimate_svd_decomposition and _ultimate_qr_decomposition are called but defined after the cut, so
ultimate_matrix_decomposition(method="auto") raises AttributeError on the text as given and _ultimate_lu_decomposition raises it at its last
line. The LU check supplies a stub for _estimate_lu_condition_number and says so. Eleven imports are unused in the visible text (Callable,
Decimal, ProcessPoolExecutor, asyncio, cProfile, deque, field, gc, heapq, multiprocessing, np); the docstring's GPU, machine-learning, quantum
and arbitrary-precision features have no code in the visible text.
"""
import ast
import decimal
import functools
import itertools
import pathlib
import random
import sys
import time
import types

import numpy as np
import sympy
from sympy.ntheory.primetest import is_strong_lucas_prp

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = (ROOT / "records" / "pasted_ultimate_algorithms_as_given_2026_12_09.py").read_text()

M61 = 2**61 - 1
PSP_A = 3825123056546413051          # 149491 x 747451 x 34233211, strong pseudoprime to the first nine primes
PSP_B = 318665857834031151167461     # psi_12 = 399165290221 x 798330580441, strong pseudoprime to the first twelve primes
PREC_BEFORE = decimal.getcontext().prec
assert PREC_BEFORE == 28, PREC_BEFORE


def load(src, name):
    """Run source as a module; return (module, decimal precision just after the import), and put the precision back."""
    mod = types.ModuleType(name)
    mod.__file__ = name
    sys.modules[name] = mod
    exec(compile(src, name, "exec"), mod.__dict__)
    after = decimal.getcontext().prec
    decimal.getcontext().prec = PREC_BEFORE
    return mod, after


def bare(mod, cls, **extra):
    """An instance made without calling __init__ (the constructors are F1), with any stubbed helper methods."""
    klass = getattr(mod, cls)
    if extra:
        klass = type(cls + "Stub", (klass,), extra)
    return object.__new__(klass)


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


# ----------------------------------------------------------------------------------------------------------------------------------
# the checks: each takes a module and returns a measurement; "fault" checks return the size of the fault (0 = none)
# ----------------------------------------------------------------------------------------------------------------------------------
def f1_constructors_failing(mod):
    n = 0
    for cls in ("UltimatePrimalityTesting", "UltimatePolynomialOperations", "UltimateMatrixOperations"):
        try:
            getattr(mod, cls)()
        except TypeError:
            n += 1
    return n


def f2a_list_calls_failing(mod):
    n = 0
    for call in (lambda: bare(mod, "UltimatePolynomialOperations").ultimate_polynomial_roots([1.0, -3.0, 2.0]),
                 lambda: bare(mod, "UltimateMatrixOperations").ultimate_matrix_decomposition([[1.0, 2.0], [3.0, 4.0]], method="lu_pivoting")):
        try:
            call()
        except TypeError:
            n += 1
    return n


def f2b_prime_returned_composite(mod):
    """0 is asked first, then 2^61 - 1 (prime): the cached answer for 0 comes back. Returns 1 if the prime is called composite."""
    p = bare(mod, "UltimatePrimalityTesting")
    p.ultimate_primality_test(0)
    return int(p.ultimate_primality_test(M61).result is not True)


def f3_composites_called_prime(mod):
    p = bare(mod, "UltimatePrimalityTesting")
    f = p.ultimate_primality_test.__wrapped__          # the undecorated method: the memo is not what is tested here
    return sum(1 for n in (PSP_A, PSP_B) if f(p, n).result is True)


def f3_low_certainty_rejections(mod):
    p = bare(mod, "UltimatePrimalityTesting")
    f = p.ultimate_primality_test.__wrapped__
    random.seed(1)
    return sum(1 for _ in range(30) for n in (PSP_A, PSP_B) if f(p, n, certainty=0.9).result is False)


def cubic_grid(mod):
    """All a x^3 + b x^2 + c x + d with a in +-1..3 and b, c, d in -3..3 whose discriminant is not 0: returns
    {kind: (count, wrong)} for kind 'three real roots' and 'one real root and a complex pair'."""
    y = bare(mod, "UltimatePolynomialOperations")
    f = y.ultimate_polynomial_roots.__wrapped__
    out = {"three": [0, 0], "one": [0, 0]}
    for a in (-3, -2, -1, 1, 2, 3):
        for b, c, d in itertools.product(range(-3, 4), repeat=3):
            disc = 18 * a * b * c * d - 4 * b**3 * d + b * b * c * c - 4 * a * c**3 - 27 * a * a * d * d
            if disc == 0:
                continue
            kind = "three" if disc > 0 else "one"
            out[kind][0] += 1
            r = f(y, tuple(float(v) for v in (a, b, c, d)))
            if not same_roots(r.result, np.roots([a, b, c, d])):
                out[kind][1] += 1
    return {k: tuple(v) for k, v in out.items()}


def quartic_roots_returned(mod):
    y = bare(mod, "UltimatePolynomialOperations")
    return len(y.ultimate_polynomial_roots.__wrapped__(y, (1.0, 0.0, 0.0, 0.0, -1.0)).result)


def degree_5_to_20_wrong(mod):
    y = bare(mod, "UltimatePolynomialOperations")
    f = y.ultimate_polynomial_roots.__wrapped__
    wrong = total = 0
    for n in range(5, 21):
        for c in ((1.0,) + (0.0,) * (n - 1) + (-1.0,), (1.0,) + (0.0,) * (n - 2) + (1.0, 1.0)):     # x^n - 1 ; x^n + x + 1
            total += 1
            if not same_roots(f(y, c).result, np.roots(c)):
                wrong += 1
    return wrong, total


def quadratic_wrong(mod):
    y = bare(mod, "UltimatePolynomialOperations")
    f = y.ultimate_polynomial_roots.__wrapped__
    wrong = total = 0
    for a in (-3, -2, -1, 1, 2, 3):
        for b, c in itertools.product(range(-4, 5), repeat=2):
            total += 1
            if not same_roots(f(y, (float(a), float(b), float(c))).result, np.roots([a, b, c])):
                wrong += 1
    return wrong, total


def durand_kerner_wrong(mod):
    y = bare(mod, "UltimatePolynomialOperations")
    f = y.ultimate_polynomial_roots.__wrapped__
    rng = np.random.default_rng(11)
    polys = [(1.0,) + tuple(float(v) for v in rng.normal(size=deg)) for deg in (21, 25, 30)] + [(1.0,) + (0.0,) * 20 + (-1.0,)]
    random.seed(0)
    return sum(1 for c in polys if not same_roots(f(y, c).result, np.roots(c), 1e-5))


def stability_scores(mod):
    y = bare(mod, "UltimatePolynomialOperations")
    exact = y._calculate_numerical_stability((1.0, -3.0, 2.0), [1.0, 2.0])
    wrong = y._calculate_numerical_stability((1.0, 0, 0, 0, 0, -1.0), [0j] * 5)          # five zeros for x^5 - 1: residual 1
    near = y._calculate_numerical_stability((1.0, -3.0, 2.0), [1.0 + 1e-12, 2.0])
    return exact, wrong, near


def x5_minus_1(mod):
    y = bare(mod, "UltimatePolynomialOperations")
    r = y.ultimate_polynomial_roots.__wrapped__(y, (1.0, 0, 0, 0, 0, -1.0))
    return r.result, r.numerical_stability, r.precision


def lu_stub_mod(mod):
    return {"_estimate_lu_condition_number": lambda self, L, U: 1.0}


def lu_singular_accepted(mod):
    """Rank n - 1 matrices (must be refused) that come back as a decomposition, and whether the rank n - 2 control is refused."""
    x = bare(mod, "UltimateMatrixOperations", **lu_stub_mod(mod))
    rank_n_minus_1 = ([[1.0, 2.0], [2.0, 4.0]], [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0], [7.0, 8.0, 9.0]], [[0.0]],
                      [[1.0, 2.0, 3.0], [2.0, 4.0, 6.0], [1.0, 0.0, 1.0]])
    for A in rank_n_minus_1:
        assert np.linalg.matrix_rank(np.array(A)) == len(A) - 1
    accepted = sum(1 for A in rank_n_minus_1 if x._ultimate_lu_decomposition(A).result is not None)
    control_refused = x._ultimate_lu_decomposition([[1.0] * 3] * 3).result is None
    return accepted, control_refused


def lu_wrong(mod):
    x = bare(mod, "UltimateMatrixOperations", **lu_stub_mod(mod))
    rng = np.random.default_rng(3)
    wrong = total = 0
    for n in range(2, 9):
        for _ in range(40):
            A = rng.normal(size=(n, n))
            r = x._ultimate_lu_decomposition(A.tolist()).result
            L, U = np.array(r["L"]), np.array(r["U"])
            P, Q = np.array(r["P"], dtype=int), np.array(r["Q"], dtype=int)
            total += 1
            if not np.allclose(A[np.ix_(P, Q)], L @ U, atol=1e-9):
                wrong += 1
    return wrong, total


def lu_missing_helper_raises(mod):
    try:
        bare(mod, "UltimateMatrixOperations")._ultimate_lu_decomposition([[1.0, 2.0], [3.0, 4.0]])
    except AttributeError as e:
        return "_estimate_lu_condition_number" in str(e)
    return False


def cache_clear_raises_keyerror(mod):
    @mod.ultra_memoize(maxsize=2, ttl=3600)
    def sq(x):
        return x * x
    sq(1), sq(2)
    sq.cache_clear()
    sq(3), sq(4)
    try:
        sq(5)
    except KeyError:
        return True
    return False


def cache_semantics_wrong(mod):
    wrong = 0
    c = mod.UltimateCache(max_size=2, ttl=3600)
    c.put("a", 1)
    time.sleep(0.003)
    c.put("b", 2)
    time.sleep(0.003)
    c.get("a")
    time.sleep(0.003)
    c.put("c", 3)                                       # least recently used is b
    wrong += int(c.get("b") is not None or c.get("a") != 1 or c.get("c") != 3)
    t = mod.UltimateCache(max_size=2, ttl=0.01)
    t.put("k", 1)
    time.sleep(0.05)
    wrong += int(t.get("k") is not None)
    return wrong


def mr_wrong(mod):
    p = bare(mod, "UltimatePrimalityTesting")
    f = p.ultimate_primality_test.__wrapped__
    wrong = sum(1 for n in range(2, 20000) if f(p, n).result != sympy.isprime(n))
    rng = random.Random(5)
    for _ in range(300):
        n = rng.randrange(2, 10**18)
        wrong += int(f(p, n).result != sympy.isprime(n))
        q = sympy.nextprime(rng.randrange(10**8, 10**18))
        wrong += int(f(p, q).result is not True)
    for n in (3215031751, 4759123141, 1122004669633, 2152302898747, 3474749660383, 341550071728321):
        assert not sympy.isprime(n)
        wrong += int(f(p, n).result is not False)
    return wrong


def jacobi_wrong(mod):
    p = bare(mod, "UltimatePrimalityTesting")
    rng = random.Random(2)
    wrong = 0
    for _ in range(5000):
        n = rng.randrange(1, 10**30) | 1
        a = rng.randrange(-10**30, 10**30)
        wrong += int(p._jacobi_symbol(a, n) != sympy.jacobi_symbol(a, n))
    return wrong


def unused_and_undefined(src):
    tree = ast.parse(src)
    imported = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            imported |= {a.asname or a.name.split(".")[0] for a in n.names}
        if isinstance(n, ast.ImportFrom):
            imported |= {a.asname or a.name for a in n.names}
    used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    defined = {f.name for c in ast.walk(tree) if isinstance(c, ast.ClassDef) for f in c.body if isinstance(f, ast.FunctionDef)}
    called = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
              and isinstance(n.func.value, ast.Name) and n.func.value.id == "self"}
    return imported - used, called - defined


def code_without_docstrings(src):
    tree = ast.parse(src)
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef)) and n.body and isinstance(n.body[0], ast.Expr) \
                and isinstance(n.body[0].value, ast.Constant) and isinstance(n.body[0].value.value, str):
            n.body = n.body[1:] or [ast.Pass()]
    return ast.unparse(tree).lower()


# ----------------------------------------------------------------------------------------------------------------------------------
# 1. the as-given text
# ----------------------------------------------------------------------------------------------------------------------------------
GIVEN, PREC_GIVEN = load(SRC, "ult_as_given")

# the numbers behind F2b: Python hashes an int modulo 2^61 - 1
assert hash(M61) == 0 == hash(0) and hash(7) == hash(7 + M61) == 7
assert sympy.isprime(M61) and sympy.factorint(PSP_A) == {149491: 1, 747451: 1, 34233211: 1}
assert sympy.factorint(PSP_B) == {399165290221: 1, 798330580441: 1}
assert not sympy.isprime(PSP_A) and not sympy.isprime(PSP_B)
assert not is_strong_lucas_prp(PSP_A) and not is_strong_lucas_prp(PSP_B) and is_strong_lucas_prp(M61)

# right
mr_sets = [(2047, [2]), (1373653, [2, 3]), (9080191, [31, 73]), (25326001, [2, 3, 5]), (3215031751, [2, 3, 5, 7]), (4759123141, [2, 7, 61]),
           (1122004669633, [2, 13, 23, 1662803]), (2152302898747, [2, 3, 5, 7, 11]), (3474749660383, [2, 3, 5, 7, 11, 13]),
           (341550071728321, [2, 3, 5, 7, 11, 13, 17]), (3825123056546413051, [2, 3, 5, 7, 11, 13, 17, 19, 23])]
single = GIVEN.UltimatePrimalityTesting._single_miller_rabin
for th, ws in mr_sets:                          # every threshold is a composite that passes MR to all its own witnesses
    assert not sympy.isprime(th) and all(single(None, th, a) for a in ws), th
assert [th for th, _ in mr_sets] == sorted(th for th, _ in mr_sets)
for th, ws in mr_sets[:2]:                      # least composite strong pseudoprime to the row: checked below the threshold
    assert not any(not sympy.isprime(n) and all(single(None, n, a) for a in ws) for n in range(3, th, 2)), th
assert 10**18 < 3825123056546413051             # the gate is n < 10^18, so the last row is never used
assert mr_wrong(GIVEN) == 0
assert jacobi_wrong(GIVEN) == 0
assert quadratic_wrong(GIVEN) == (0, 6 * 81)
assert durand_kerner_wrong(GIVEN) == 0
assert lu_wrong(GIVEN) == (0, 280)
assert cache_semantics_wrong(GIVEN) == 0
grid = cubic_grid(GIVEN)
assert grid["three"] == (374, 0)                # three real roots: right

# faults
assert f1_constructors_failing(GIVEN) == 3
assert f2a_list_calls_failing(GIVEN) == 2
r = bare(GIVEN, "UltimatePolynomialOperations").ultimate_polynomial_roots((1.0, -3.0, 2.0))          # a tuple is hashable: right
assert sorted(r.result) == [1.0, 2.0] and r.algorithm_name == "polynomial_roots_analytical"
assert f2b_prime_returned_composite(GIVEN) == 1
assert f3_composites_called_prime(GIVEN) == 2
assert f3_low_certainty_rejections(GIVEN) == 60
assert grid["one"] == (1614, 412)
assert quartic_roots_returned(GIVEN) == 0
assert degree_5_to_20_wrong(GIVEN) == (32, 32)
roots5, stab5, prec5 = x5_minus_1(GIVEN)
assert all(abs(z) == 0 for z in roots5) and len(roots5) == 5          # five zeros; p(0) = -1
assert lu_singular_accepted(GIVEN) == (4, True)
assert cache_clear_raises_keyerror(GIVEN)
assert PREC_GIVEN == 100 and PREC_BEFORE == 28
exact, wrong5, near = stability_scores(GIVEN)
assert exact == 1.0 == wrong5 and 12.9 < near < 13.1 and stab5 == 1.0 and prec5 == 1e-15
assert lu_missing_helper_raises(GIVEN)
try:
    bare(GIVEN, "UltimateMatrixOperations").ultimate_matrix_decomposition((((1.0, 2.0), (3.0, 4.0))))
except AttributeError as e:
    assert "_estimate_condition_number" in str(e)
else:
    raise AssertionError("method auto reached a result without _estimate_condition_number")
unused, undefined = unused_and_undefined(SRC)
assert unused == {"Callable", "Decimal", "ProcessPoolExecutor", "asyncio", "cProfile", "deque", "field", "gc", "heapq", "multiprocessing", "np"}, unused
assert undefined == {"_estimate_condition_number", "_estimate_lu_condition_number", "_is_positive_definite", "_is_symmetric",
                     "_ultimate_cholesky_decomposition", "_ultimate_qr_decomposition", "_ultimate_svd_decomposition"}, undefined
code = code_without_docstrings(SRC)
for word in ("gpu", "quantum", "learn", "decimal("):
    assert word not in code, word

# ----------------------------------------------------------------------------------------------------------------------------------
# 2. the repaired copy: the as-given text with one replacement per fault. Each replacement removes its own fault and no other; all together
#    remove every fault while the right results stay right. The same check functions give 0 here, so they can come back negative.
# ----------------------------------------------------------------------------------------------------------------------------------
FIX = {
    "F1": [("UltimateCache(maxsize=", "UltimateCache(max_size=", 3)],
    "F2": [("key = str(hash((args, tuple(sorted(kwargs.items())))))", "key = repr((args, tuple(sorted(kwargs.items()))))", 1)],
    "F3": [("        return True  # Placeholder for full Lucas sequence algorithm",
            "        from sympy.ntheory.primetest import is_strong_lucas_prp\n        return is_strong_lucas_prp(n)", 1)],
    "F4cubic": [("u = (-q/2 + sqrt_disc)**(1/3)", "u = math.copysign(abs(-q/2 + sqrt_disc)**(1/3), -q/2 + sqrt_disc)", 1),
                ("v = (-q/2 - sqrt_disc)**(1/3)", "v = math.copysign(abs(-q/2 - sqrt_disc)**(1/3), -q/2 - sqrt_disc)", 1)],
    "F4quartic": [("        # This would be a placeholder for the complete implementation\n        return []",
                   "        return self._companion_matrix_method(coeffs)", 1)],
    "F4companion": [("        # For now, returning diagonal elements as approximation\n        return [matrix[i][i] for i in range(len(matrix))]",
                     "        return list(np.linalg.eigvals(np.array(matrix, dtype=complex)))", 1)],
    "F5": [("for k in range(n - 1):", "for k in range(n):", 1)],
    "F6": [("wrapper.cache_clear = lambda: cache.cache.clear()",
            "wrapper.cache_clear = lambda: (cache.cache.clear(), cache.access_times.clear(), cache.creation_times.clear())", 1)],
    "F7": [("getcontext().prec = 100", "pass", 1)],
    "F8": [("        if max_error == 0:\n            return 1.0", "        if max_error == 0:\n            return 17.0", 1),
           ("return max(0.0, 1.0 - math.log10(max_error + 1e-16))", "return max(0.0, -math.log10(max_error + 1e-16))", 1)],
}


def patched(keys):
    s = SRC
    for k in keys:
        for old, new, count in FIX[k]:
            assert s.count(old) == count, (k, old, s.count(old))
            s = s.replace(old, new)
    return s


# each single replacement clears its own fault
m, _ = load(patched(["F1"]), "ult_f1")
assert f1_constructors_failing(m) == 0 and all(getattr(m, c)() is not None for c in
                                              ("UltimatePrimalityTesting", "UltimatePolynomialOperations", "UltimateMatrixOperations"))
m, _ = load(patched(["F2"]), "ult_f2")
assert f2a_list_calls_failing(m) == 0 and f2b_prime_returned_composite(m) == 0
m, _ = load(patched(["F3"]), "ult_f3")
assert f3_composites_called_prime(m) == 0
m, _ = load(patched(["F4cubic"]), "ult_f4c")
assert cubic_grid(m) == {"three": (374, 0), "one": (1614, 0)}
m, _ = load(patched(["F4quartic", "F4companion"]), "ult_f4q")
assert quartic_roots_returned(m) == 4 and degree_5_to_20_wrong(m) == (0, 32)
m, _ = load(patched(["F5"]), "ult_f5")
assert lu_singular_accepted(m) == (0, True) and lu_wrong(m) == (0, 280)
m, _ = load(patched(["F6"]), "ult_f6")
assert not cache_clear_raises_keyerror(m)
m, prec = load(patched(["F7"]), "ult_f7")
assert prec == 28
m, _ = load(patched(["F8"]), "ult_f8")
e8, w8, n8 = stability_scores(m)
assert e8 > n8 > w8 and w8 == 0.0

# all replacements together: every fault gone, every right result still right
ALL = ["F1", "F2", "F3", "F4cubic", "F4quartic", "F4companion", "F5", "F6", "F7", "F8"]
FIXED, prec_fixed = load(patched(ALL), "ult_all_fixed")
assert prec_fixed == 28
assert f1_constructors_failing(FIXED) == 0 and f2a_list_calls_failing(FIXED) == 0 and f2b_prime_returned_composite(FIXED) == 0
assert f3_composites_called_prime(FIXED) == 0 and f3_low_certainty_rejections(FIXED) == 60
assert cubic_grid(FIXED) == {"three": (374, 0), "one": (1614, 0)}
assert quartic_roots_returned(FIXED) == 4 and degree_5_to_20_wrong(FIXED) == (0, 32)
assert lu_singular_accepted(FIXED) == (0, True) and not cache_clear_raises_keyerror(FIXED)
assert mr_wrong(FIXED) == 0 and jacobi_wrong(FIXED) == 0 and quadratic_wrong(FIXED) == (0, 6 * 81)
assert durand_kerner_wrong(FIXED) == 0 and lu_wrong(FIXED) == (0, 280) and cache_semantics_wrong(FIXED) == 0
for cls in ("UltimatePrimalityTesting", "UltimatePolynomialOperations", "UltimateMatrixOperations"):
    assert getattr(FIXED, cls)() is not None
rp = FIXED.UltimatePrimalityTesting()
assert rp.ultimate_primality_test(0).result is False and rp.ultimate_primality_test(M61).result is True
assert rp.ultimate_primality_test(PSP_A).result is False and rp.ultimate_primality_test(PSP_B).result is False

print("as given: constructors failing", f1_constructors_failing(GIVEN), "| list calls failing", f2a_list_calls_failing(GIVEN),
      "| 2^61-1 after 0 called composite", bool(f2b_prime_returned_composite(GIVEN)), "| composites called prime", f3_composites_called_prime(GIVEN),
      "| cubics wrong (one real root)", grid["one"], "| degree 5..20 wrong", degree_5_to_20_wrong(GIVEN),
      "| rank n-1 accepted", lu_singular_accepted(GIVEN)[0])
print("repaired copy: all of the above 0; Miller-Rabin, Jacobi, quadratic, Durand-Kerner, LU, cache unchanged and right")
print("all assertions passed")
