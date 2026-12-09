"""tools/prime_curve_certificate.py: exact rational brackets of D(x) = L(x) - (pi(x) - 3) on [5, limit], checked against mpmath at 40 digits on a small range;
the full range to 10^5 is audited in math/theorems/pasted_farm024_prime_curve_extension_audit_2026_12_09.py."""
import importlib.util
import pathlib
import sys
from fractions import Fraction as Q

import mpmath as mp
import pytest
import sympy

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("prime_curve_certificate", ROOT / "tools" / "prime_curve_certificate.py")
PC = importlib.util.module_from_spec(_spec)
sys.modules["prime_curve_certificate"] = PC
_spec.loader.exec_module(PC)
fr = lambda x: mp.mpf(x.numerator) / x.denominator


@pytest.fixture(autouse=True)
def _forty_digits():
    """mpmath precision is process-global: set it for each test only, never at import (an import-time dps = 40 here made tests/test_power_tower.py fail in CI #760)."""
    with mp.workdps(40):
        yield


C = PC.PrimeCurve(1000)


def test_primes_start_at_the_anchor_and_count_165():
    assert C.primes[0] == 5 and C.primes[1:] == list(sympy.primerange(7, 1001)) and len(C.primes) == 166


def test_ln_and_reciprocal_brackets():
    for x in (Q(2), Q(5), Q(7), Q(1000), Q(12345, 7), Q(31415, 100), Q(999)):
        lo, hi = C.ln_bounds(x)
        assert fr(lo) <= mp.log(fr(x)) <= fr(hi) and hi - lo < Q(1, 10 ** 15)
        l, u = C.recip(x)
        assert l <= C.S / mp.log(fr(x)) <= u and u - l <= 2


def test_D_after_every_prime_contains_the_truth():
    li5 = mp.li(5)
    for k, p in enumerate(C.primes):
        lo, hi = C.D_after(k)
        assert fr(lo) <= mp.li(p) - li5 - k <= fr(hi) and hi - lo < Q(1, 10 ** 8)


def test_D_at_inside_and_between_primes():
    li5 = mp.li(5)
    for x in (Q(5), Q(6), Q(7), Q(8), Q(1000), Q(99999, 100), Q(12345, 13)):
        lo, hi = C.D_at(x)
        k = sum(1 for p in C.primes[1:] if p <= x)
        assert fr(lo) <= mp.li(fr(x)) - li5 - k <= fr(hi)


def test_extremes_to_1000():
    best = max(range(1, len(C.primes)), key=lambda k: C.D_before(k)[0])
    assert C.primes[best] == 967 and abs(C.D_before(best)[0] - Q("10.18625433746")) < Q(1, 10 ** 9)
    assert min(range(1, len(C.primes)), key=lambda k: C.D_after(k)[0]) == 1 and abs(C.D_after(1)[0] - Q("0.12246345596")) < Q(1, 10 ** 9)


def test_gap_classification_by_inequalities_matches_the_sign_of_the_change():
    cls = C.classify_gaps()
    assert not cls["unclassified"] and len(cls["increasing"]) + len(cls["decreasing"]) == 164
    li5 = mp.li(5)
    D = {p: mp.li(p) - li5 - k for k, p in enumerate(C.primes)}
    for p, q in cls["increasing"]:
        assert D[q] > D[p]
    for p, q in cls["decreasing"]:
        assert D[q] < D[p]


def test_a_broken_curve_is_detected():
    li5 = mp.li(5)
    for kw in (dict(err_scale=0), dict(floor_upper=True), dict(n_terms=6, drop_tail=True), dict(weights=(1, 2, 1))):
        c = PC.PrimeCurve(10000, **kw)
        assert any(not (fr(c.D_after(k)[0]) <= mp.li(p) - li5 - k <= fr(c.D_after(k)[1])) for k, p in enumerate(c.primes)), kw
    for kw in (dict(n_terms=6), dict(delta=Q(1, 10 ** 9))):               # looser but rigorous
        c = PC.PrimeCurve(10000, **kw)
        assert all(fr(c.D_after(k)[0]) <= mp.li(p) - li5 - k <= fr(c.D_after(k)[1]) for k, p in enumerate(c.primes)), kw
